"""Compare a graded preview with the same batch's graph, evidence and review ledger."""
import re
from collections import Counter, defaultdict
from datetime import date
from urllib.parse import urlsplit

from catalog import TRACK_FROM, decisions, get_json, index_by_id, load_network, localized_records, read_table
from reassessment import EXPORT, audit_updates, by_key, trigger_name


def require(ok, message):
    if not ok:
        raise ValueError(message)


def match(row, expected, context):
    for field, value in expected.items():
        require(row.get(field) == value, f'{context} mismatch in {field}')


def check_baseline(nodes, papers, ledger, citations):
    require(len(nodes) == 610 and len(papers) == 461 and citations == 1046,
            'Unexpected 2026-12-20 graph size or citation count')
    initial = [r for r in read_table(ledger, ['snapshot', 'decision']) if r['snapshot'] == str(TRACK_FROM)]
    require(len(initial) == 468 and all(r['decision'] == 'proposal' for r in initial[:7]),
            'Initial proposal or decision count changed')
    for key, expected in [('grade', dict(S=20, A=60, B=147, C=234)), ('depth', dict(L1=1, L2=458, L3=2))]:
        require(Counter(r[key] for r in papers.values()) == expected, f'Initial {key} distribution changed')
    for key in ('source_sha256', 'finding', 'finding_en'):
        require(len({r[key] for r in papers.values()}) == 461, f'Duplicate initial {key}')


def check_history(folder, prev, curation, day, papers):
    ledger = curation / 'decisions.tsv'
    events = list(read_table(folder / 'rating-history.tsv', EXPORT))
    audit = audit_updates(prev, ledger)
    audit.check()
    require(events == audit.events, 'rating-history.tsv differs from the dated reassessments')

    significance = {}
    path = curation / 'significance.tsv'
    if path.is_file():
        for r in read_table(path, ['snapshot', 'node_id', 'significance', 'significance_en']):
            if date.fromisoformat(r['snapshot']) <= day:
                require(r['node_id'] in papers and r['significance'] and r['significance_en'],
                        f"Invalid historical contribution for {r['node_id']}")
                significance[r['node_id']] = r

    history = defaultdict(list)
    for r in events:
        key, stamp = r['node_id'], date.fromisoformat(r['snapshot'])
        context = f'{key} on {stamp}'
        require(key in papers and TRACK_FROM < stamp <= day and date.fromisoformat(r['date']) >= stamp,
                f'Invalid history ID or date for {context}')
        require(all(r[f] for f in EXPORT) and urlsplit(r['source']).scheme == 'https'
                and urlsplit(r['source']).hostname, f'Incomplete history for {context}')
        require(not history[key] or history[key][-1]['snapshot'] < r['snapshot'],
                f'Duplicate or out-of-order history for {context}')
        history[key].append(r)
    for key, records in history.items():
        require(records[-1]['after'] == papers[key]['grade'], f'Stale final grade for {key}')
    return history, significance, audit.comparisons


def check_paper(key, paper, node, decision, edition, significance):
    require(edition['peer_id'] != key and edition['peer_id'] in decision['compare'],
            f'Invalid comparison for {key}')
    src = urlsplit(decision['source'])
    require(src.scheme == 'https' and src.hostname and decision['locator']
            and decision['source'].split('#')[0] == edition['evidence_file'].split('#')[0]
            and decision['locator'] == edition['locator'] and edition['sections']
            and re.fullmatch(r'[0-9a-fA-F]{64}', edition['sha256']), f'Invalid evidence for {key}')
    match(paper, dict(name=node['name'], title=edition['title'] or edition['catalog_title'],
                      grade=decision['priority'], depth=decision['depth'], axis=decision['axis'],
                      comparison=decision['compare'], source=decision['source'], location=decision['locator'],
                      supporting_code=edition['code_url'], kind=edition['source_kind'],
                      source_sha256=edition['sha256'], source_sections=edition['sections']),
          f'paper-reviews.tsv {key}')
    match(node, dict(priority=paper['grade'], depth=paper['depth'], review_axis=paper['axis'],
                     peer_id=edition['peer_id'], review_source=paper['source'],
                     review_locator=paper['location'], source_kind=paper['kind']), f'communities.tsv {key}')
    for suffix, source in [('', decision), ('_en', edition)]:
        fields = {'why': 'delta', 'boundary': 'limit', 'next': 'next'}
        values = {dst + suffix: source[src + suffix] for dst, src in fields.items()}
        values['finding' + suffix] = edition['finding' + suffix]
        require(all(values.values()), f'Empty review text for {key} {suffix}')
        values['significance' + suffix] = significance.get('significance' + suffix, '')
        match(paper, values, f'paper-reviews.tsv {key}')
        for field, reference in [('rationale', 'why'), ('finding', 'finding'), ('boundary', 'boundary')]:
            match(node, {field + suffix: paper[reference + suffix]}, f'communities.tsv {key}')


def check_note(note, paper, edition, records, nodes, suffix, context):
    match(note, dict(priority=paper['grade'], depth=paper['depth'], axis=paper['axis'],
                     source=paper['source'], locator=paper['location'], peer=edition['peer_id'],
                     codeUrl=paper['supporting_code'], kind=paper['kind'], name=edition['display_name'],
                     title=edition['title'], finding=paper['finding' + suffix], delta=paper['why' + suffix],
                     limit=paper['boundary' + suffix], next=paper['next' + suffix]), context)
    require(note.get('significance', '') == paper['significance' + suffix], f'{context} significance')
    entries = note.get('history', [])
    require(len(entries) == len(records), f'{context} incorrect number of reassessments')
    for item, record in zip(entries, records):
        expected = {f: record[f] for f in ('snapshot', 'date', 'before', 'after', 'source', 'locator')}
        match(item, dict(expected, reason=record['reason' + suffix]), f"{context} {record['snapshot']}")
        triggers = item['triggers']
        require([t['id'] for t in triggers] == record['triggers'].split(), f'{context} triggers')
        for t in triggers:
            key = t['id']
            name = trigger_name(key, nodes, 'en' if suffix else 'zh')
            require(t['name'] == name, f'{context} trigger label for {key}')


def check(folder, prev, curation):
    prev, curation = prev.resolve(), curation.resolve()
    nodes = index_by_id(read_table(folder / 'communities.tsv', ['id', 'name', 'type', 'priority', 'depth']))
    papers = index_by_id(read_table(folder / 'paper-reviews.tsv', ['id', 'grade', 'depth']))
    require(nodes and papers and set(papers) == {k for k, n in nodes.items() if n['type'] == 'paper'},
            'Paper IDs differ between communities.tsv and paper-reviews.tsv')
    day = date.fromisoformat(prev.name)
    network = load_network(prev)
    ledger = curation / 'decisions.tsv'
    official, _ = decisions(ledger, day)
    require({k for k, r in official.items() if r['decision'] == 'adopt'} == set(papers),
            f'Paper IDs disagree with adopted decisions as of {day}')
    edition = by_key(prev / 'edition.tsv', ['node_id', 'peer_id'])
    history, significance, comparisons = check_history(folder, prev, curation, day, papers)
    for k, paper in papers.items():
        require(k in edition and edition[k]['peer_id'] in papers, f'Missing evidence or peer for {k}')
        check_paper(k, paper, nodes[k], official[k], edition[k], significance.get(k, {}))

    for filename, suffix in [('research-graph-zh.html', ''), ('research-graph.html', '_en')]:
        page = (folder / filename).read_text(encoding='utf-8')
        original = localized_records(network, 'en' if suffix else 'zh')
        old_edges = network['edges']
        for key in ('citations', 'analysis'):
            require(get_json(page, key) == network[key], f'{filename} modified {key}')
        data, edges = get_json(page, 'dataset')
        require(edges == old_edges and len(data) == len(original) == len(nodes), f'{filename} graph changed')
        require(page.count('id="rn-reviews"') == 1, f'{filename} expected exactly one review dataset')
        notes = get_json(page, 'reviews')
        require(notes.keys() == papers.keys(), f'{filename} review IDs changed')
        reports = get_json(page, 'reports')
        require(reports.keys() == {r['report'] for r in original if 'report' in r},
                f'{filename} does not cover all linked research notes')
        for path, report in reports.items():
            url = urlsplit(report['url'])
            require(url.scheme == 'https' and url.hostname and url.username is None
                    and all(report.get(key) for key in ('title', 'summary', 'label')),
                    f'{filename} has an incomplete research note for {path}')
        citations = sum(len(n['o']) for n in data)
        if day == TRACK_FROM and {'2611.18359', '2612.16207', 'supersonic-2026'} <= papers.keys():
            check_baseline(nodes, papers, ledger, citations)
        for x, y, (k, row) in zip(data, original, nodes.items()):
            context = f'{filename} {k}'
            require(x['id'] == y['id'] == k and x['type'] == y['type'] == row['type'], f'{context} ID or type')
            if row['type'] != 'paper':
                require(x == y and not row['priority'] and not row['depth'], f'{context} resource changed')
                continue
            for key in ('o', 'urls', 'resources', 'sets', 'd', 'v', 'date', 'report'):
                require(x.get(key) == y.get(key), f'{context} modified {key}')
            match(x, dict(priority=row['priority'], depth=row['depth'],
                          name=edition[k]['display_name'] or y['name'], t=edition[k]['title'] or y['t']), context)
            row = comparisons.get(k)
            expected = (dict(peer=row['peer_id'], date=row['snapshot'], question=row['question' + suffix],
                             reason=row['reason' + suffix]) if row else None)
            require(notes[k].get('competition') == expected, f'{context} incorrect shortlist comparison')
            check_note(notes[k], papers[k], edition[k], history.get(k, []), nodes, suffix, context)
    count = sum(map(len, history.values()))
    print(f'Verified both pages for {day}, {len(papers)} papers, {len(nodes)-len(papers)} resources, '
          f'{citations:,} citations and {count} reassessments.')
