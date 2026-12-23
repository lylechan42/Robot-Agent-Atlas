import unittest

from screen import parse_feed, queues


def entry(key, version, title='Study', first='2026-01-01'):
    return (f'<entry><id>http://arxiv.org/abs/{key}v{version}</id>'
            f'<published>{first}T12:30:00Z</published><updated>2026-12-21T14:28:12Z</updated>'
            f'<title>{title}</title></entry>')


def feed(*items):
    return ('<feed xmlns="http://www.w3.org/2005/Atom">' + ''.join(items) + '</feed>').encode()


class ScreeningTest(unittest.TestCase):
    def test_latest_version_scope_and_review_state(self):
        raw = feed(entry('2601.12345', 10), entry('2601.12345', 9), entry('2601.54321', 2),
                   entry('2601.70000', 1), entry('2601.80000', 1), entry('2412.11111', 5, first='2024-12-28'))
        reviews = {key: {'source': f'https://arxiv.org/html/{key}v2#table1', 'next_en': 'Check the budget.'}
                   for key in ('2601.12345', '2601.54321')}
        new, revised = queues(parse_feed(raw), reviews, {'2601.80000'})
        self.assertEqual(len(new), 1)
        self.assertIn('2601.70000v1', new[0])
        self.assertEqual(len(revised), 1)
        self.assertIn('2601.12345v10', revised[0])
        self.assertIn('Check the budget.', revised[0])

    def test_preprint_keeps_the_original_project_id(self):
        reviews = {'project-id': {'source': 'https://arxiv.org/html/2601.12345v1#S1',
                                  'next_en': 'Recheck the paired comparison.'}}
        self.assertEqual(queues(parse_feed(feed(entry('2601.12345', 1))), reviews, set()), ([], []))
        new, revised = queues(parse_feed(feed(entry('2601.12345', 2))), reviews, set())
        self.assertEqual(new, [])
        self.assertEqual(len(revised), 1)
        self.assertIn('Recheck the paired comparison.', revised[0])

    def test_invalid_responses_do_not_look_like_empty_searches(self):
        for invalid in (b'<html/>', b'<!DOCTYPE feed><feed/>', feed('<entry><title>Error</title></entry>')):
            with self.assertRaises(ValueError):
                parse_feed(invalid)
        self.assertEqual(parse_feed(feed()), {})

    def test_titles_stay_inside_one_line_of_markdown(self):
        title = 'Text\n` @someone [link](anything)'
        new, _ = queues(parse_feed(feed(entry('2601.12345', 1, title))), {}, set())
        self.assertEqual(len(new[0].splitlines()), 1)
        self.assertNotIn('@someone', new[0])
        self.assertEqual(new[0].count('`'), 2)
