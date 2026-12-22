"""Verify the hosted site and offline copies from the same input files."""
import re
import struct
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote

from catalog import ROOT
from pages import EN, ZH, SITE, REPO, online_page, stage


class PagesTest(unittest.TestCase):
    def test_pages_contains_only_the_reader_and_cover(self):
        with TemporaryDirectory() as tmp:
            target = Path(tmp)
            stage(target, 'a' * 40)
            self.assertEqual({p.name for p in target.iterdir()}, {'index.html', EN, ZH, 'social.png'})
            self.assertEqual((target / EN).read_bytes(), (target / 'index.html').read_bytes())
            header = (target / 'social.png').read_bytes()[:24]
            self.assertEqual(header[:8], b'\x89PNG\r\n\x1a\n')
            self.assertEqual(struct.unpack('>II', header[16:24]), (1280, 640))
            with self.assertRaisesRegex(ValueError, 'empty directory'):
                stage(target, 'main')

    def test_audit_links_are_local_offline_and_pinned_online(self):
        rev = '1' * 40
        for name, other in [(EN, ZH), (ZH, EN)]:
            base = (ROOT / name).read_text(encoding='utf-8')
            live = online_page(name, rev)
            self.assertEqual(live.split('</head>')[1].replace(f'{REPO}/blob/{rev}/', ''), base.split('</head>')[1])
            self.assertIn(f'content="{SITE}social.png"', live)
            self.assertIn(f'href="{other}#journal/', base)
            self.assertNotRegex(live, 'href="updates/')
            self.assertIn(f'href="{REPO}/blob/{rev}/updates/', live)
            icon = re.search(r'href="data:image/svg\+xml,([^"]+)"', base)[1]
            self.assertEqual(unquote(icon), (ROOT / 'docs/mark.svg').read_text(encoding='utf-8').strip())
            for path in re.findall(r'class="local-file" href="([^"]+)"', base):
                self.assertTrue((ROOT / path).is_file(), path)

    def test_revision_is_a_commit_or_main(self):
        with self.assertRaises(ValueError):
            online_page(EN, 'branch/../../head')
