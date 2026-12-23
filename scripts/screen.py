"""Collect a short arXiv reading queue. No reviews, snapshots or ratings are written."""
import argparse
import re
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

from catalog import DATA, decisions, read_table, snapshots

ATOM = '{http://www.w3.org/2005/Atom}'
TOPICS = ('robot agent', 'embodied agent', 'robot learning', 'sim-to-real', 'self-evolution')
QUERY = 'cat:cs.RO AND (' + ' OR '.join(f'all:"{topic}"' for topic in TOPICS) + ')'
ENDPOINT = 'https://export.arxiv.org/api/query?' + urlencode({
    'search_query': QUERY, 'sortBy': 'lastUpdatedDate', 'sortOrder': 'descending', 'max_results': 100,
})
MAX_BYTES = 2 * 1024 * 1024


def fetch():
    request = Request(ENDPOINT, headers={
        'User-Agent': 'Robot-Agent-Atlas/1.0 (https://github.com/lylechan42/Robot-Agent-Atlas)',
        'Accept': 'application/atom+xml',
    })
    with urlopen(request, timeout=40) as response:
        return response.read(MAX_BYTES + 1)


def parse_feed(raw):
    if len(raw) > MAX_BYTES or b'<!DOCTYPE' in raw.upper():
        raise ValueError('Unexpected XML size or document type')
    feed = ET.fromstring(raw)
    if feed.tag != ATOM + 'feed':
        raise ValueError('Expected an Atom feed')
    latest = {}
    for item in feed.findall(ATOM + 'entry'):
        link = item.findtext(ATOM + 'id', '').strip()
        match = re.fullmatch(r'https?://arxiv\.org/abs/(\d{4}\.\d{5})v([1-9]\d*)', link)
        first = date.fromisoformat(item.findtext(ATOM + 'published', '')[:10])
        if first < date(2025, 1, 1):
            continue
        title = ' '.join(item.findtext(ATOM + 'title', '').split())
        if not match or not title:
            raise ValueError('Missing versioned arXiv ID or title. Check the API response.')
        changed = date.fromisoformat(item.findtext(ATOM + 'updated', '')[:10])
        key, version = match[1], int(match[2])
        if key not in latest or latest[key][0] < version:
            latest[key] = (version, changed, title)
    return latest


def queues(entries, reviews, reserved):
    # A project first published outside arXiv keeps its original Atlas ID.
    by_source = {}
    for review in reviews.values():
        source_id = re.match(r'https://arxiv\.org/(?:abs|html|pdf)/(\d{4}\.\d{5})v\d+\b', review['source'])
        if source_id:
            by_source[source_id[1]] = review
    new, revised = [], []
    for key, (version, changed, title) in sorted(entries.items(), key=lambda item: item[1][1], reverse=True):
        if key in reserved:
            continue
        ref = f'{key}v{version}'
        # Titles are external text. Keep them inside a code span, even in a public Actions summary.
        safe_title = title.replace('`', "'").replace('@', '＠')
        row = f'- [{ref}](https://arxiv.org/abs/{ref}) · {changed} · `{safe_title}`'
        prior = reviews.get(key) or by_source.get(key)
        if prior is None:
            new.append(row)
        else:
            old = re.search(r'/' + re.escape(key) + r'v(\d+)\b', prior['source'])
            if old and version > int(old[1]):
                revised.append(row + f"\n  - [Reviewed v{old[1]}]({prior['source']}) · {prior['next_en']}")
    return new, revised


def report(raw):
    snapshot = snapshots()[-1].name
    official, pending = decisions(DATA / 'decisions.tsv', date.fromisoformat(snapshot))
    reserved = set(pending) | {k for k, row in official.items() if row['decision'] in ('exclude', 'attach')}
    reviews = {r['id']: r for r in read_table(DATA / 'paper-reviews.tsv', ['id', 'source', 'next_en'])}
    entries = parse_feed(raw)
    new, revised = queues(entries, reviews, reserved)
    stamp = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    lines = ['# Robot Agent Atlas reading queue', '',
             f'Generated {stamp} against the {snapshot} snapshot.',
             f'This [arXiv](https://arxiv.org/) cs.RO sample contains {len(entries)} distinct IDs first submitted since 2025.',
             'The search covers selected topics and prioritizes recently updated records. Coverage is incomplete.',
             'An unlisted ID may be a backfill. Verify relevance, versions and the closest prior result before review.']
    for label, rows in (('Newer versions of reviewed papers', revised), ('IDs outside the review table', new)):
        lines.extend(['', f'## {label} ({len(rows)})', '', *(rows or ['None in this sample.'])])
    return '\n'.join(lines)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--feed', type=Path, help='Read a saved Atom response instead of sending a request.')
    args = parser.parse_args()
    try:
        print(report(args.feed.read_bytes() if args.feed else fetch()))
    except (ET.ParseError, ValueError, OSError) as exc:
        parser.error(str(exc))
