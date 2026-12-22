"""Exercise graph updates without changing the collection."""
import csv
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from review import generate
from catalog import COLUMNS, UPDATES


class ReviewTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name) / '2026-12-20'
        self.folder.mkdir()
        self.history = self.folder / 'history.tsv'
        (self.folder / 'communities.tsv').write_text(
            'id\tname\ttype\tevidence_url\tupdate_20261220\n'
            'x\tPaper X\tpaper\thttps://example.org/x\trevised\n'
            'y\tCode Y\tcode\thttps://example.org/y\tadded\n'
            'z\tPaper Z\tpaper\thttps://example.org/z\tadded\n')
        self.history.write_text('\t'.join(COLUMNS)+'\n')

    def add(self, key, action, grade, day=20, **kwargs):
        stamp = f'2026-12-{day}'
        r = dict(date=stamp, snapshot=stamp, node_id=key, work_id=key, decision=action,
                 axis='Agent', priority=grade, depth='L2', compare='baseline', delta='finding',
                 limit='limit', source='https://example.org/'+key, locator='Table 1', next='check')
        with self.history.open('a', newline='') as stream:
            csv.DictWriter(stream, COLUMNS, delimiter='\t').writerow(r | kwargs)

    def run_review(self):
        return generate(self.folder, self.history)

    def test_preserve_grade_on_revision_and_pending_change(self):
        self.add('x','adopt','A',19)
        self.assertIn('Updated, awaiting review', self.run_review()[1])
        self.add('x','proposal','S')
        _, body = self.run_review()
        self.assertIn('Current grade A · L2', body)
        self.assertIn('S 0 · A 1', body)
        self.add('x','adopt','S')
        report, body = self.run_review()
        self.assertIn('S 1 · A 0', body)
        self.assertIn('0 proposed', report)
        self.assertEqual(len(self.history.read_text().splitlines()),4)

    def test_one_work_one_slot(self):
        self.add('x','adopt','S',depth='L1')
        self.add('y','attach','',work_id='x',depth='L3')
        self.add('z','exclude','')
        report, body = self.run_review()
        self.assertIn('1 adopted',report)
        self.assertIn('Attached to Paper X',body)
        self.assertIn('S · L1',body)
        self.assertIn(' · Excluded',body)
        self.assertIn('C 0',body)

    def test_high_priority_needs_evidence_boundary(self):
        self.add('x','proposal','A',limit='')
        with self.assertRaisesRegex(ValueError,'limits'):
            self.run_review()

    def test_mapping_disagreement(self):
        (self.folder/'mapping.tsv').write_text('id\ttype\taction\nx\tpaper\tadded\n')
        with self.assertRaisesRegex(ValueError,'Update flags'):
            self.run_review()

    def test_open_items_carry_until_reviewed(self):
        self.add('x', 'adopt', 'A', 19)
        tomorrow = self.folder.parent / '2026-12-21'
        tomorrow.mkdir()
        text = (self.folder/'communities.tsv').read_text()
        (tomorrow/'communities.tsv').write_text(
            text.replace('20261220', '20261221').replace('revised', '').replace('added', ''))
        body = generate(tomorrow, self.history)[1]
        self.assertIn('Open from earlier batches · 3', body)
        self.assertIn('2026-12-20 · Review needed · [Paper X]', body)
        self.add('x','adopt','A',21)
        body = generate(tomorrow, self.history)[1]
        self.assertIn('Open from earlier batches · 2', body)
        self.assertNotIn('Review needed · [Paper X]', body)

    def test_priority_precedes_depth(self):
        self.add('x','proposal','A',depth='L4')
        self.add('z','proposal','S',depth='L1')
        _, body = self.run_review()
        self.assertLess(body.index('### [Paper Z]'),body.index('### [Paper X]'))

    def test_two_actual_graph_formats(self):
        self.add('x','proposal','A')
        old = generate(UPDATES/'2026-12-19', self.history)[0]
        new = generate(UPDATES/'2026-12-20', self.history)[0]
        self.assertIn('454 papers · 25 updates · 0 adopted · 0 proposed',old)
        self.assertIn('461 papers · 42 updates · 0 adopted · 1 proposed',new)
