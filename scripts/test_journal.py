"""Offline publication checks for the bilingual research journal."""
from datetime import date
import json
import unittest

from catalog import ROOT, UPDATES, get_json, load_network, snapshots
from graph.journal import INDEX, journal, render_body


class JournalTest(unittest.TestCase):
    def test_bilingual_index_and_links(self):
        latest = snapshots()[-1]
        network = load_network(latest)
        nodes = {node['id'] for node in network['records']}
        links = {r['report'].removeprefix('updates/') for r in network['records'] if 'report' in r}
        source = json.loads(INDEX.read_text(encoding='utf-8'))
        expected = [r['path'] for r in source]
        self.assertEqual(len(set(expected)), len(expected))
        self.assertTrue(links.issubset(expected))
        for lang, suffix in (('en', ''), ('zh', '-zh')):
            page = (ROOT / f'research-graph{suffix}.html').read_text(encoding='utf-8')
            index, body = journal(latest.name, lang)
            self.assertEqual(index, get_json(page, 'journal-data'))
            self.assertEqual([item['key'] for item in index], expected)
            self.assertNotIn('@@', page)
            self.assertIn(body, page)
            self.assertNotIn('](', body)
            for row in index:
                self.assertIn(row['node'], nodes)
                self.assertIn(f'<template id="note-{row["key"]}">', body)
                self.assertTrue(row['title'] and row['heading'])
                self.assertLessEqual(date.fromisoformat(row['date']), date.fromisoformat(latest.name))
                path = UPDATES / (row['key'] + suffix + '.md')
                if 'comparison' in row:
                    chart = row['comparison']
                    text = path.read_text(encoding='utf-8')
                    for value in chart['values']:
                        self.assertIn(str(value), text, path.name)

    def test_historical_snapshot_does_not_include_future_notes(self):
        for day in ['2026-12-19', '2026-12-20', '2026-12-21', '2026-12-22']:
            index, body = journal(day, 'en')
            self.assertTrue(all(row['date'] <= day for row in index))
            self.assertNotIn('id="note-2026-12-23/', body)

    def test_markup_and_link_safety(self):
        src = UPDATES / '2026-12-23/brief.md'
        note = render_body(['<script>example</script>', '**[Source](https://example.org)**',
                            '| A | B |', '| --- | --- |', '| 0 | 1 |'], src, {})
        self.assertIn('&lt;script&gt;', note)
        self.assertNotIn('<script>', note)
        self.assertIn('<strong><a href=', note)
        self.assertIn('rel="noopener noreferrer"', note)
        self.assertIn('<td>1</td>', note)
        for link in ['javascript:example', '//example.org', '../../../outside.md', 'missing.md']:
            with self.subTest(link=link), self.assertRaises(ValueError):
                render_body([f'[Source]({link})'], src, {})
