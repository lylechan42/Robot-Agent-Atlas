"""Evidence-triggered reviews. Build a work list, never infer a reading priority."""
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import date
from urllib.parse import urlsplit

from catalog import (BUDGET, SHORTLIST_LIMIT, SHORTLIST_START, TRACK_FROM, decisions,
                     load_network, get_snapshot, read_table)

SCOPE = 'trigger_id related_ids rationale'.split()
REVIEW = 'node_id triggers before after date reason reason_en source locator'.split()
EXPORT = ['snapshot', 'name', *REVIEW]
MONTHLY = '@monthly'
PORTFOLIO = '@scope'
SHORTLIST = '@shortlist'
COMPETITION = 'node_id before after peer_id question question_en reason reason_en'.split()


def trigger_name(key, nodes, lang):
    if key == SHORTLIST:
        return '优先阅读复评' if lang == 'zh' else 'Shortlist review'
    if key == MONTHLY:
        return '月度校准' if lang == 'zh' else 'Monthly calibration'
    if key == PORTFOLIO:
        return '全库复评' if lang == 'zh' else 'Full collection review'
    return nodes.get(key, {}).get('name', key)


def by_key(path, columns):
    if not path.is_file():
        return {}
    rows = {}
    for r in read_table(path, columns):
        key = r[columns[0]]
        if not key or key in rows:
            raise ValueError(f'{path} has a duplicate or empty {columns[0]} value {key!r}')
        rows[key] = r
    return rows


def write_rows(path, columns, rows, append=False):
    header = not append or not path.exists() or path.stat().st_size == 0
    needs_newline = not header and not path.read_bytes().endswith((b'\n', b'\r'))
    with path.open('a' if append else 'w', encoding='utf-8-sig', newline='') as f:
        if needs_newline:
            f.write('\n')
        writer = csv.DictWriter(f, columns, delimiter='\t', lineterminator='\n')
        if header:
            writer.writeheader()
        writer.writerows(rows)


@dataclass
class Audit:
    issues: list = field(default_factory=list)
    scope: dict = field(default_factory=dict)
    events: list = field(default_factory=list)
    covered: dict = field(default_factory=dict)
    current: dict = field(default_factory=dict)
    significance: dict = field(default_factory=dict)
    comparisons: dict = field(default_factory=dict)

    def check(self):
        if self.issues:
            raise ValueError('Incomplete reassessments\n' + '\n'.join(self.issues))

    def localized(self, lang, nodes):
        result = defaultdict(dict)
        for key, row in self.comparisons.items():
            suffix = '' if lang == 'zh' else '_en'
            result[key]['competition'] = dict(peer=row['peer_id'], date=row['snapshot'],
                                               question=row['question' + suffix], reason=row['reason' + suffix])
        for key, note in self.significance.items():
            result[key]['significance'] = note['significance' if lang == 'zh' else 'significance_en']
        for r in self.events:
            entry = {k: r[k] for k in ('snapshot', 'date', 'before', 'after', 'source', 'locator')}
            entry['reason'] = r['reason' if lang == 'zh' else 'reason_en']
            entry['triggers'] = [
                {'id': t, 'name': trigger_name(t, nodes, lang)}
                for t in r['triggers'].split()
            ]
            result[r['node_id']].setdefault('history', []).append(entry)
        return result


def relations(graph, previous, nodes, changes, notes, official, old_graph=(), approved=None):
    """Collect direct comparisons and study/resource links, including reverse links.

    Graph offsets belong only to this batch. A citation or topic match is a
    discovery hint, never sufficient to establish dependence on another result.
    """
    hard = {k: set() for k in changes}
    hints = defaultdict(set)

    def relate(a, b, mapping):
        if a in changes and b in previous and previous[b]['type'] == 'paper':
            mapping[a].add(b)
        if b in changes and a in previous and previous[a]['type'] == 'paper':
            mapping[b].add(a)

    for k in changes:
        if k in previous and previous[k]['type'] == 'paper':
            hard[k].add(k)
    for k, n in nodes.items():
        # Preserve the former comparison even if the new edition replaces it.
        for peer in (previous.get(k, {}).get('peer_id'), notes.get(k, {}).get('peer_id'), n.get('peer_id')):
            if peer:
                relate(k, peer, hard)
        for ledger in (official, approved or {}):
            if ledger.get(k, {}).get('decision') == 'attach':
                relate(k, ledger[k]['work_id'], hard)
    for dataset, table in ((graph, nodes), (old_graph, previous)):
        if not dataset:
            continue
        if [n['id'] for n in dataset] != list(table):
            raise ValueError('Graph and catalog order differ during the relationship check')
        for n in dataset:
            for offset, label in n.get('resources', []):
                if not isinstance(offset, int) or not 0 <= offset < len(dataset):
                    raise ValueError(f"Resource index out of range for {n['id']}")
                # A directory includes hundreds of entries without changing their findings.
                link = hints if label == 'Catalogue entry' else hard
                relate(n['id'], dataset[offset]['id'], link)
            for offset in n.get('o', []):
                if not isinstance(offset, int) or not 0 <= offset < len(dataset):
                    raise ValueError(f"Citation index out of range for {n['id']}")
                relate(n['id'], dataset[offset]['id'], hints)
    for trigger in changes:
        topic = notes.get(trigger, {}).get('topic')
        if topic:
            hints[trigger].update(k for k, r in notes.items()
                                  if k in previous and r.get('topic') == topic and k != trigger)
        hints[trigger] -= hard[trigger]
    return hard, hints


def shortlist_reviews(folder, old, current, active, changes, audit, prepare):
    """Check editorial choices against the slate in force before this review."""
    if folder.name < str(SHORTLIST_START):
        return set()
    high = {'S', 'A'}
    counts = Counter(current.values())
    counts['S + A'] = counts['S'] + counts['A']
    for name, limit in {**BUDGET, 'S + A': SHORTLIST_LIMIT}.items():
        if counts[name] > limit:
            audit.issues.append(f'{folder.name} {name} has {counts[name]} entries, limit {limit}. '
                                'Compare substitutes and record any displaced entries.')

    # An earlier release on this date already admitted some of today's papers.
    before = dict(old)
    for k in current:
        row = active[k]
        if row['snapshot'] == folder.name and 'initial_priority' in row:
            before[k] = row['initial_priority']
    reset = folder.name == str(SHORTLIST_START)
    if reset:
        before.update({k: g for k, g in current.items() if k not in before and g in high})
    needed = {k for k, g in current.items() if (g in high or before.get(k) in high)
              and (reset or before.get(k) != g or k in changes)}
    path = folder / 'competition.tsv'
    rows = by_key(path, COMPETITION)
    missing = needed - rows.keys()
    if prepare and missing:
        write_rows(path, COMPETITION, [dict(node_id=k, before=before.get(k, 'new'), after=current[k])
                                      for k in sorted(missing)], append=True)
        rows = by_key(path, COMPETITION)

    affected = set()
    for k in sorted(needed | rows.keys()):
        prefix = f'{folder.name}/competition.tsv {k} '
        row = rows.get(k, {})
        if k not in current or not ({before.get(k), current[k]} & high):
            audit.issues.append(prefix + 'expected a current or former S/A study')
            continue
        if k in before:
            affected.add(k)
        if not all(row.get(col) for col in COMPETITION):
            audit.issues.append(prefix + 'supply a competitor, question and comparative reason in both languages')
            continue
        if (row['before'], row['after']) != (before.get(k, 'new'), current[k]):
            audit.issues.append(prefix + 'grades disagree with the decision ledger')
        peer = row['peer_id']
        # During the reset and on exit, direct the reader to a retained alternative.
        # Later entrants can challenge an incumbent that they displace in this batch.
        if not reset and current[k] == 'S' and before.get(k) != 'S':
            valid = before.get(peer) == 'S'
        elif not reset and current[k] == 'A' and before.get(k) not in high:
            valid = before.get(peer) in high
        else:
            valid = current.get(peer) in high
        if peer == k or not valid or peer not in current:
            audit.issues.append(prefix + 'choose another eligible priority study as peer')
            continue
        if peer in before:
            affected.add(peer)
        audit.comparisons[k] = dict(row, snapshot=folder.name)
    return affected


def scope_for_batch(folder, hard, hints, old, nodes, audit, prepare, latest, *, originals):
    path = folder / 'impact.tsv'
    rows = by_key(path, SCOPE)
    missing = [t for t in hard if t not in rows]
    if prepare and missing:
        write_rows(path, SCOPE, [dict(trigger_id=t, related_ids=' '.join(sorted(hard[t])))
                                 for t in missing], append=True)
        rows = by_key(path, SCOPE)
    # Freeze the cohort at review time. Later additions on the same day are
    # ordinary intake unless explicitly included in this review.
    if PORTFOLIO in rows:
        hard[PORTFOLIO] = set(old)
    unexpected = rows.keys() - hard.keys()
    if unexpected:
        audit.issues.append(f'{path} has triggers outside this batch {sorted(unexpected)}')
    required = defaultdict(set)
    for t, direct in hard.items():
        row = rows.get(t, {})
        selected = set(row.get('related_ids', '').split())
        issues = []
        if not row.get('rationale'):
            issues.append('Explain the selected comparisons or why none apply')
        if direct - selected:
            issues.append('Missing direct links to ' + ' '.join(sorted(direct - selected)))
        eligible = old.keys() | originals.keys() if t in (PORTFOLIO, SHORTLIST) else old.keys()
        if selected - eligible:
            issues.append('Expected previously graded papers ' + ' '.join(sorted(selected - eligible)))
        for k in (selected | direct) & eligible:
            required[k].add(t)
        if issues:
            audit.issues.append(f'{folder.name}/impact.tsv {t} ' + ', '.join(issues))
        if latest:
            candidates = (hints[t] & old.keys() & nodes.keys()) - selected
            ordered = sorted(candidates, key=lambda k: ('SABC'.index(old[k]), k))
            audit.scope[t] = {
                'reviewed': sorted(selected | direct),
                'rationale': row.get('rationale', ''),
                'leads': [f"{nodes[k]['name']} ({k}, {old[k]})" for k in ordered],
            }
    return required


def review_batch(folder, day, nodes, required, old, current, audit, prepare, latest):
    path = folder / 'reassessments.tsv'
    rows = by_key(path, REVIEW)
    missing = sorted(required.keys() - rows.keys())
    if prepare and missing:
        write_rows(path, REVIEW, [dict(node_id=k, before=old[k], triggers=' '.join(sorted(required[k])))
                                  for k in missing], append=True)
        rows = by_key(path, REVIEW)
    unexpected = rows.keys() - required.keys()
    if unexpected:
        audit.issues.append(f'{path} has reassessments without triggers {sorted(unexpected)}')
    for k, triggers in sorted(required.items()):
        r = rows.get(k, {})
        problems = []
        if not all(r.get(f) for f in REVIEW):
            problems.append('Missing decision, date, bilingual reason or evidence locator')
        if r:
            if set(r['triggers'].split()) != triggers:
                problems.append('Expected triggers ' + ' '.join(sorted(triggers)))
            if r['before'] != old[k] or r['after'] != current.get(k):
                problems.append(f"Reassessment must match adopted decisions {old[k]} → {current.get(k, 'pending')}")
            if r['date'] and date.fromisoformat(r['date']) < day:
                problems.append('Reassessment predates this batch')
            src = urlsplit(r['source'])
            if src.scheme != 'https' or not src.hostname:
                problems.append('Missing valid source link')
        if problems:
            audit.issues.append(f'{folder.name}/reassessments.tsv {k} ' + ', '.join(problems))
            continue
        event = dict(r, snapshot=day.isoformat(), name=nodes.get(k, {}).get('name', k))
        audit.events.append(event)
        if latest:
            audit.current[k] = event


def check_intake(day, previous, nodes, changes, approved, active, audit):
    old = {k: r['priority'] for k, r in approved.items()
           if r['decision'] == 'adopt' and k in previous and previous[k]['type'] == 'paper'}
    current = {k: r['priority'] for k, r in active.items() if r['decision'] == 'adopt'}
    if old.keys() - nodes.keys():
        audit.issues.append(f'{day} missing previously graded papers {sorted(old.keys() - nodes.keys())}')
    for k, row in nodes.items():
        if k not in previous:
            if changes.get(k) != 'added':
                audit.issues.append(f'{day} missing added flag for {k}')
        else:
            if row['type'] != previous[k]['type'] or changes.get(k) == 'added':
                audit.issues.append(f'{day} existing node has an inconsistent type or update flag {k}')
            version_changed = (k in old and k in current and
                               approved[k]['source'].split('#')[0] != active[k]['source'].split('#')[0])
            if k not in changes and (previous[k]['evidence_url'] != row['evidence_url'] or version_changed):
                audit.issues.append(f'{day} evidence changed, mark as revised {k}')
        if row['type'] == 'paper' and (k not in current or
                                      (k in changes and active[k]['snapshot'] != day.isoformat())):
            audit.issues.append(f'{day} missing adoption for this batch {k}')
    return old, current


def graph_data(folder, audit):
    path = folder / 'network.json'
    if not path.is_file():
        audit.issues.append(f'Missing graph for checking resource links {path}')
        return []
    return load_network(folder)['records']


def compare_published(folder, approved, audit):
    """Do not let edits to an old ledger silently rewrite a published timeline."""
    exported = folder / 'paper-reviews.tsv'
    if exported.exists():
        grades = {r['id']: r['grade'] for r in read_table(exported, ['id', 'grade'])}
        live = {k: r['priority'] for k, r in approved.items() if r['decision'] == 'adopt'}
        if grades != live:
            audit.issues.append(f'{folder.name} published grades differ from the ledger. Append changes to a new batch')
    published = folder / 'rating-history.tsv'
    if published.exists() and list(read_table(published, EXPORT)) != audit.events:
        audit.issues.append(f'{folder.name} published reassessments differ from the recorded history')


def audit_updates(folder, history, *, prepare=False):
    """Replay dated batches so skipping a previous review cannot clear it."""
    audit = Audit()
    end, catalog, _ = get_snapshot(folder)
    if end < TRACK_FROM:
        return audit
    notes = by_key(folder / 'edition.tsv', ['node_id', 'peer_id'])
    significance = history.with_name('significance.tsv')
    fields = ['snapshot', 'node_id', 'significance', 'significance_en']
    for r in read_table(significance, fields) if significance.exists() else ():
        if date.fromisoformat(r['snapshot']) <= end:
            if catalog.get(r['node_id'], {}).get('type') != 'paper':
                raise ValueError(f"Historical contribution refers to a missing paper {r['node_id']}")
            if not (r['significance'] and r['significance_en']):
                raise ValueError(f"Supply both translations of the historical contribution for {r['node_id']}")
            audit.significance[r['node_id']] = r
    baseline = folder.parent / str(TRACK_FROM)
    if not baseline.is_dir():
        audit.issues.append(f'Missing reassessment baseline {baseline}')
        return audit
    prev_day, previous, _ = get_snapshot(baseline)
    approved, _ = decisions(history, prev_day)
    compare_published(baseline, approved, audit)
    prev_folder = baseline
    for batch in sorted(folder.parent.glob('????-??-??')):
        stamp = date.fromisoformat(batch.name)
        if not TRACK_FROM < stamp <= end:
            continue
        latest = stamp == end
        day, nodes, changes = get_snapshot(batch)
        active, _ = decisions(history, day)
        old, current = check_intake(day, previous, nodes, changes, approved, active, audit)
        old_graph = graph_data(prev_folder, audit) if changes else []
        graph = graph_data(batch, audit) if changes else []
        hard, hints = relations(graph, previous, nodes, changes, notes if latest else {},
                                active, old_graph, approved)
        if (prev_day.year, prev_day.month) != (day.year, day.month):
            hard[MONTHLY] = {k for k, grade in old.items() if grade == 'S'}
            hints[MONTHLY] = {k for k, grade in old.items() if grade == 'A'}
        start = len(audit.issues)
        # Both kinds of portfolio review can revisit an admission made earlier today.
        selected = shortlist_reviews(batch, old, current, active, changes, audit, prepare and latest)
        if selected:
            hard[SHORTLIST] = selected
        portfolio = by_key(batch / 'impact.tsv', SCOPE).get(PORTFOLIO, {})
        included = set(portfolio.get('related_ids', '').split()) | selected
        originals = {}
        for k in current:
            r = active[k]
            if r['snapshot'] != batch.name:
                continue
            if k in included and changes.get(k) == 'added':
                originals[k] = r.get('initial_priority', current[k])
            elif 'initial_priority' in r:
                audit.issues.append(f'{stamp} same-day regrade for {k} requires intake in {PORTFOLIO} or {SHORTLIST}')
        required = scope_for_batch(batch, hard, hints, old, nodes, audit, prepare and latest, latest,
                                   originals=originals)
        scoped = len(audit.issues) == start
        for k in old.keys() - required.keys():
            if current.get(k) != old[k] or active[k]['snapshot'] == day.isoformat():
                audit.issues.append(f'{stamp} new decision for {k} lacks a trigger and reassessment')
        review_batch(batch, day, nodes, required, old | originals, current, audit, prepare and latest and scoped, latest)
        if not latest:
            compare_published(batch, active, audit)
        if len(audit.issues) == start:
            audit.covered.update({t: stamp.isoformat() for t in changes})
        prev_day, previous, approved, prev_folder = day, nodes, active, batch
    return audit
