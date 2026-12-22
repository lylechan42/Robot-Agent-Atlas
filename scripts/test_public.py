"""Check navigation, bilingual releases and accidental private references offline."""
import ipaddress
import re
import unittest
from urllib.parse import parse_qsl, unquote, urlsplit

from catalog import DATA, ROOT, UPDATES, get_json, load_network, read_table, snapshots
from render_graph import report_previews


def public_source(value):
    """Catch private address literals and credential-bearing links without network access."""
    url = urlsplit(value)
    host = (url.hostname or '').rstrip('.')
    if url.scheme != 'https' or url.username is not None or not host:
        return False
    try:
        if not ipaddress.ip_address(host).is_global:
            return False
    except ValueError:
        if '.' not in host or host.endswith(('.local', '.lan', '.internal', '.corp', '.localhost')):
            return False
    protected = {'access_token', 'private_token', 'api_key', 'token', 'password', 'x-amz-signature'}
    return not any(key.casefold() in protected for key, _ in parse_qsl(url.query))


class PublicEditionTest(unittest.TestCase):
    def test_documentation_links_resolve_inside_the_project(self):
        docs = [*ROOT.glob('*.md'), ROOT / 'scripts/clustering/README.md', ROOT / 'scripts/graph/DESIGN.md']
        for folder in (DATA, UPDATES, ROOT / 'docs', ROOT / '.github'):
            docs.extend(folder.rglob('*.md'))
        for doc in docs:
            for link in re.findall(r'\]\(([^\s)]+)\)', doc.read_text(encoding='utf-8')):
                url = urlsplit(link)
                if url.scheme or url.netloc:
                    self.assertTrue(public_source(link), doc.name)
                elif url.path:
                    target = (doc.parent / unquote(url.path)).resolve()
                    self.assertTrue(target.is_relative_to(ROOT) and target.exists(), (doc.name, url.path))

    def test_snapshot_reports_have_both_editions(self):
        for path in UPDATES.glob('*/network.json'):
            records = load_network(path.parent)['records']
            english = report_previews(records, 'en')
            chinese = report_previews(records, 'zh')
            self.assertEqual(english.keys(), chinese.keys())
            for key, report in english.items():
                self.assertNotEqual(report['summary'], chinese[key]['summary'])
                self.assertTrue(public_source(report['url']))
                self.assertTrue(public_source(chinese[key]['url']))
        with self.assertRaisesRegex(ValueError, 'Invalid report path'):
            report_previews([{'report': '../outside'}], 'en')

    def test_public_references_in_data_and_generated_pages(self):
        paths = [*ROOT.glob('research-graph*.html')]
        for folder in (DATA, UPDATES):
            paths.extend(p for p in folder.rglob('*') if p.suffix in {'.json', '.tsv', '.txt', '.log', '.md'})
        for path in paths:
            text = path.read_text(encoding='utf-8')
            if re.search(r'(?i)file:/{2,}|(?:^|[\s"\x27])/(?:home|Users|private|root)/', text):
                self.fail(f'Local path in {path.relative_to(ROOT)}')
            for link in re.findall(r'\bhttps?://[^\s"<>\x27)）]+', text):
                if link == 'http://www.w3.org/2000/svg':
                    continue
                if not public_source(link):
                    self.fail(f'Check the source address in {path.relative_to(ROOT)}')

    def test_matching_shortlists_and_histories(self):
        rows = list(read_table(DATA / 'paper-reviews.tsv', ['id', 'grade', 'source']))
        selected = [row for row in rows if row['grade'] in ('S', 'A')]
        latest = snapshots()[-1]
        for tag, suffix in (('', '_en'), ('-zh', '')):
            guide = (DATA / f'reading{tag}.md').read_text(encoding='utf-8')
            page = (ROOT / f'research-graph{tag}.html').read_text(encoding='utf-8')
            reports = get_json(page, 'reports')
            self.assertEqual(reports, report_previews(load_network(latest)['records'], 'zh' if tag else 'en'))
            for row in selected:
                for key in ('why', 'finding', 'boundary', 'next'):
                    if row[key + suffix] not in guide:
                        self.fail(f"Missing {key} for {row['id']} in reading{tag}.md")
            for entry in read_table(latest / 'reassessments.tsv', ['node_id', 'reason', 'reason_en']):
                if entry['reason' + suffix] not in guide:
                    self.fail(f"Missing reassessment for {entry['node_id']} in reading{tag}.md")
