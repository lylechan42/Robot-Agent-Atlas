"""Exercise the staged update and release gate using disposable graph snapshots."""
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from catalog import COLUMNS, TRACK_FROM, decisions, get_json, read_table
from reassessment import REVIEW, SCOPE, audit_updates, by_key, write_rows
from render_graph import build
from review import generate


class ReassessmentTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.history = self.root / 'decisions.tsv'
        self.out = self.root / 'preview'
        self.base = str(TRACK_FROM)
        self.day = '2026-12-21'
        self.peers = {'a': 'b', 'b': 'a', 'c': 'a'}
        self.edition()
        for k, grade in [('a', 'S'), ('b', 'B'), ('c', 'A')]:
            self.decide(self.base, k, grade)
        self.initial = self.snapshot(self.base, {}, links={'repo': ['a']})

    def edition(self):
        edition = []
        for k, peer in self.peers.items():
            edition.append(dict(node_id=k, peer_id=peer, title=k, catalog_title=k,
                                display_name=k, source_kind='paper', sha256='1'*64, sections='3',
                                code_url='', delta_en='Analysis', limit_en='Boundary', next_en='Next',
                                finding='发现', finding_en='Finding', locator='Table 1',
                                evidence_file='https://example.org/'+k, topic='skill'))
        write_rows(self.root / 'edition.tsv', list(edition[0]), edition)

    def decide(self, day, key, grade, action='adopt', source=None):
        row = dict(date=day, snapshot=day, node_id=key, work_id=key, decision=action,
                   axis='Simulation', priority=grade, depth='L2', compare=self.peers[key],
                   delta='判断', limit='限制', source=source or 'https://example.org/'+key, locator='Table 1', next='复现')
        write_rows(self.history, COLUMNS, [row], append=True)

    def snapshot(self, day, changes, links=None, extra=()):
        folder = self.root / day
        folder.mkdir(exist_ok=True)
        ids = [*self.peers, 'repo', *extra]
        field = 'update_' + day.replace('-', '')
        nodes, graph = [], []
        for k in ids:
            kind = 'paper' if k in self.peers else 'code'
            row = dict(id=k, name=k, type=kind, evidence_url='https://example.org/'+k,
                       peer_id=self.peers.get(k, ''), **{field: changes.get(k, '')})
            nodes.append(row)
            refs = [[ids.index(peer), 'Code for this paper'] for peer in (links or {}).get(k, [])]
            graph.append(dict(id=k, name=k, type=kind, t=k, alias=[], o=[], resources=refs))
        write_rows(folder/'communities.tsv', list(nodes[0]), nodes)
        network = dict(records=graph, zh={}, edges=[], citations={},
                       analysis=dict(names=[], nodes=[{} for _ in graph]))
        (folder/'network.json').write_text(json.dumps(network))
        (folder/'edition.tsv').write_bytes((self.root/'edition.tsv').read_bytes())
        return folder

    def prepare(self, folder, related=None):
        audit_updates(folder, self.history, prepare=True)
        scope = by_key(folder/'impact.tsv', SCOPE)
        for key, r in scope.items():
            r['rationale'] = '核对同题工作的验收条件'
            if related and key in related:
                r['related_ids'] = related[key]
        write_rows(folder/'impact.tsv', SCOPE, scope.values())
        audit_updates(folder, self.history, prepare=True)
        return by_key(folder/'reassessments.tsv', REVIEW)

    def complete(self, folder, rows, grades=None):
        for k, r in rows.items():
            r.update(date=folder.name[-10:], after=(grades or {}).get(k, r['before']),
                     reason='独立验收条件有变', reason_en='Different test conditions',
                     source='https://example.org/test', locator='Table 2')
        write_rows(folder/'reassessments.tsv', REVIEW, rows.values())

    def test_release_history_multiple_sources_proposal_and_promotions(self):
        self.peers['d'] = 'a'
        self.edition()
        new = self.snapshot(self.day, {'repo': 'revised', 'd': 'added'}, links={'repo': ['b']})
        self.decide(self.day, 'd', 'A')
        self.decide(self.day, 'a', 'A', 'proposal')
        with self.assertRaisesRegex(ValueError, 'impact.tsv'):
            build(new, self.out, history=self.history)
        self.assertFalse(self.out.exists())
        rows = self.prepare(new)
        self.assertEqual(set(rows), {'a', 'b'})
        self.assertEqual(rows['a']['triggers'], 'd repo')
        self.assertNotIn('Impact checked', generate(new, self.history)[1])
        self.complete(new, rows, {'b': 'S'})
        with self.assertRaisesRegex(ValueError, 'adopted decisions'):
            build(new, self.out, history=self.history)
        self.decide(self.day, 'b', 'S')
        audit_updates(new, self.history, prepare=True).check()
        build(new, self.out, history=self.history)
        records = list(read_table(self.out/'rating-history.tsv', REVIEW))
        self.assertEqual([(r['node_id'], r['before'], r['after']) for r in records],
                         [('a', 'S', 'S'), ('b', 'B', 'S')])
        for page, reason in [('research-graph.html', 'Different test conditions'),
                             ('research-graph-zh.html', '独立验收条件有变')]:
            data = get_json((self.out/page).read_text(), 'reviews')
            self.assertEqual(data['a']['priority'], 'S')
            self.assertNotIn('history', data['d'])
            self.assertEqual(data['b']['history'][0]['reason'], reason)
            self.assertEqual([t['id'] for t in data['a']['history'][0]['triggers']], ['d','repo'])
        _, report = generate(new, self.history)
        self.assertIn('1 changed, 1 unchanged', report)
        self.assertIn('Impact checked', report)
        self.assertIn('Different test conditions', report)
        self.assertNotIn('独立验收条件有变', report)
        self.assertIn('**Evidence** Finding', report)
        self.assertIn('**Limits** Boundary', report)
        _, chinese = generate(new, self.history, lang='zh')
        self.assertIn('评级变化 1 篇，复评维持 1 篇', chinese)
        self.assertIn('已核对评级影响', chinese)
        self.assertIn('独立验收条件有变', chinese)
        self.assertIn('**原文证据** 发现', chinese)
        self.assertNotIn('Different test conditions', chinese)

    def test_modified_paper_needs_renewal_and_both_directions(self):
        new = self.snapshot(self.day, {'a': 'revised'})
        self.decide(self.day, 'a', 'A', 'proposal')
        rows = self.prepare(new)
        self.assertEqual(set(rows), set('abc'))
        self.complete(new, rows)
        with self.assertRaisesRegex(ValueError, 'adoption for this batch'):
            audit_updates(new, self.history).check()
        self.decide(self.day, 'a', 'A')
        self.complete(new, rows, {'a':'A'})
        audit_updates(new, self.history).check()
        for field, value in [('reason',''), ('reason_en',''), ('source','javascript:alert(1)'),
                             ('before','C'), ('triggers','other'), ('date', self.base)]:
            with self.subTest(field=field):
                bad = rows.copy()
                bad['b'] = rows['b'] | {field: value}
                write_rows(new/'reassessments.tsv', REVIEW, bad.values())
                with self.assertRaisesRegex(ValueError, 'reassessments.tsv b'):
                    audit_updates(new, self.history).check()

    def test_skip_and_orphan_decision_cannot_pass(self):
        new = self.snapshot(self.day, {'repo': 'revised'})
        self.prepare(new, {'repo':''})
        later = self.snapshot('2026-12-23', {})
        with self.assertRaisesRegex(ValueError, 'Missing direct links to a'):
            audit_updates(later, self.history).check()
        rows = self.prepare(new, {'repo':'a'})
        self.complete(new, rows)
        self.decide(self.day, 'c', 'S')
        with self.assertRaisesRegex(ValueError, 'lacks a trigger'):
            audit_updates(later, self.history).check()

    def test_portfolio_includes_intake_without_rewriting_its_first_grade(self):
        self.peers['d'] = 'a'
        self.edition()
        new = self.snapshot(self.day, {'d': 'added'})
        self.decide(self.day, 'd', 'B')
        self.decide(self.day, 'd', 'A', 'regrade')
        with self.assertRaisesRegex(ValueError, 'requires intake'):
            audit_updates(new, self.history).check()
        write_rows(new/'impact.tsv', SCOPE, [
            dict(trigger_id='@scope', related_ids='a b c d', rationale='Full review')])
        rows = self.prepare(new)
        self.assertEqual(rows['d']['before'], 'B')
        self.complete(new, rows, {'d': 'A'})
        audit = audit_updates(new, self.history)
        audit.check()
        self.assertEqual(audit.current['a']['triggers'], '@scope d')
        self.assertEqual(audit.localized('zh', {})['d']['history'][0]['triggers'][0]['name'], '全库复评')
        self.assertEqual(audit.localized('en', {})['d']['history'][0]['after'], 'A')
        self.prepare(new, {'@scope': 'a b d'})
        with self.assertRaisesRegex(ValueError, 'Missing direct links to c'):
            audit_updates(new, self.history).check()

    def test_portfolio_is_closed_to_later_intake(self):
        self.peers['d'] = 'a'
        self.edition()
        new = self.snapshot(self.day, {'d': 'added'})
        self.decide(self.day, 'd', 'B')
        write_rows(new/'impact.tsv', SCOPE, [
            dict(trigger_id='@scope', related_ids='a b c', rationale='Earlier full review')])
        rows = self.prepare(new)
        self.assertEqual(set(rows), {'a', 'b', 'c'})
        self.complete(new, rows)
        audit_updates(new, self.history).check()
        self.decide(self.day, 'd', 'B', 'regrade')
        with self.assertRaisesRegex(ValueError, 'different initial adoption'):
            audit_updates(new, self.history)

    def test_monthly_and_history_persist_without_repeating(self):
        new = self.snapshot('2027-01-08', {})
        rows = self.prepare(new, {'@monthly':'a c'})
        self.assertEqual(set(rows), {'a', 'c'})
        self.complete(new, rows)
        later = self.snapshot('2027-01-12', {})
        audit = audit_updates(later, self.history)
        audit.check()
        self.assertEqual(len(audit.events), 2)
        self.assertFalse(audit.current)
        self.assertEqual(audit.localized('en', {})['a']['history'][0]['triggers'][0]['name'],
                         'Monthly calibration')
        self.prepare(new, {'@monthly':'c'})
        with self.assertRaisesRegex(ValueError, 'Missing direct links to a'):
            audit_updates(later, self.history).check()

    def test_unlinked_resource_requires_scope_and_allows_manual_match(self):
        new = self.snapshot(self.day, {'other':'added'}, extra=['other'])
        audit = audit_updates(new, self.history, prepare=True)
        with self.assertRaisesRegex(ValueError, 'why none apply'):
            audit.check()
        self.assertFalse(self.prepare(new))
        audit_updates(new, self.history).check()
        rows = self.prepare(new, {'other':'b'})
        self.assertEqual(set(rows), {'b'})
        self.complete(new, rows)
        audit_updates(new, self.history).check()

    def test_no_retroactive_peer_or_stale_translation(self):
        new = self.snapshot(self.day, {'b':'revised'})
        self.decide(self.day, 'b', 'B')
        rows = self.prepare(new)
        self.complete(new, rows)
        build(new, self.out, history=self.history)
        self.peers['c'] = 'b'
        self.edition()
        later = self.snapshot('2026-12-22', {})
        audit_updates(new, self.history).check()
        stale = later/'edition.tsv'
        stale.write_text(stale.read_text().replace('https://example.org/a', 'https://example.org/v2'))
        with self.assertRaisesRegex(ValueError,'Outdated evidence'):
            build(later, self.out, history=self.history)

    def test_unmarked_addition(self):
        new = self.snapshot(self.day, {}, extra=['x'])
        with self.assertRaisesRegex(ValueError, 'missing added flag'):
            audit_updates(new, self.history).check()

    def test_historical_contribution_survives_demotion_and_rewrite_is_detected(self):
        contribution = dict(snapshot=self.base, node_id='a', significance='早期对照',
                            significance_en='Early control')
        write_rows(self.root/'significance.tsv', list(contribution), [contribution])
        new = self.snapshot(self.day, {'repo': 'revised'})
        self.decide(self.day, 'a', 'B')
        rows = self.prepare(new)
        self.complete(new, rows, {'a':'B'})
        build(new, self.out, history=self.history)
        data = get_json((self.out/'research-graph.html').read_text(), 'reviews')
        self.assertEqual(data['a']['priority'], 'B')
        self.assertEqual(data['a']['significance'], 'Early control')
        for filename in ['rating-history.tsv','paper-reviews.tsv']:
            (new/filename).write_bytes((self.out/filename).read_bytes())
        later = self.snapshot('2026-12-24', {})
        audit_updates(later, self.history).check()
        rows['a']['reason'] = '事后覆盖'
        write_rows(new/'reassessments.tsv', REVIEW, rows.values())
        with self.assertRaisesRegex(ValueError, 'published reassessments'):
            audit_updates(later, self.history).check()

    def test_refresh_preserves_grade_and_original_reassessment(self):
        self.decide(self.day, 'b', 'B')
        self.decide(self.day, 'b', 'A', 'regrade')
        source = 'https://example.org/b-v2#results'
        self.decide(self.day, 'b', 'A', 'refresh', source)
        active, _ = decisions(self.history, TRACK_FROM.replace(day=21))
        self.assertEqual((active['b']['priority'], active['b']['initial_priority'],
                          active['b']['source']), ('A', 'B', source))
        original, _ = decisions(self.history, TRACK_FROM)
        self.assertEqual(original['b']['source'], 'https://example.org/b')

    def test_refresh_needs_current_adoption_and_new_document(self):
        self.decide(self.day, 'b', 'B', 'refresh', 'https://example.org/v2')
        with self.assertRaisesRegex(ValueError, 'same adopted grade'):
            decisions(self.history, TRACK_FROM.replace(day=21))

    def test_refresh_rejects_change_of_locator_only(self):
        self.decide(self.day, 'b', 'B')
        self.decide(self.day, 'b', 'B', 'refresh', 'https://example.org/b#table')
        with self.assertRaisesRegex(ValueError, 'different source document'):
            decisions(self.history, TRACK_FROM.replace(day=21))

    def test_refresh_cannot_change_grade(self):
        self.decide(self.day, 'b', 'B')
        self.decide(self.day, 'b', 'A', 'refresh', 'https://example.org/v2')
        with self.assertRaisesRegex(ValueError, 'same adopted grade'):
            decisions(self.history, TRACK_FROM.replace(day=21))

    def test_multiple_final_grades_in_one_batch(self):
        new = self.snapshot(self.day, {'a': 'revised'})
        self.decide(self.day, 'a', 'B')
        self.decide(self.day, 'a', 'A')
        with self.assertRaisesRegex(ValueError, 'one adopted grade'):
            audit_updates(new, self.history)
