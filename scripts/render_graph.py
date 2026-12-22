"""Publish the review layer into both standalone reading copies, without changing the network."""
import json
import re
from urllib.parse import quote

from catalog import HERE, ROOT, DATA, decisions, get_snapshot, load_network, localized_records, read_table
from reassessment import EXPORT, audit_updates, write_rows
from graph.journal import journal

ASSETS = HERE / 'graph'


def build_reviews(folder, audit, history):
    day, nodes, _ = get_snapshot(folder)
    official, _ = decisions(history, day)
    langs = {}
    for row in read_table(folder / 'edition.tsv',
                          'node_id peer_id source_kind sha256 title catalog_title display_name code_url sections delta_en limit_en next_en finding finding_en locator evidence_file'.split()):
        key = row['node_id']
        if key in langs:
            raise ValueError(f'Duplicate translation for {key}')
        langs[key] = row
        if key in nodes and row['display_name']:
            nodes[key]['name'] = row['display_name']
    records = []
    localized = {'zh': {}, 'en': {}}
    past = {lang: audit.localized(lang, nodes) for lang in localized}
    for key, node in nodes.items():
        if node['type'] != 'paper':
            continue
        d = official.get(key)
        en = langs.get(key)
        if not d or d['decision'] != 'adopt' or not en:
            raise ValueError(f'Missing grade or translation for {key}')
        if d['locator'] != en['locator'] or d['source'].split('#')[0] != en['evidence_file'].split('#')[0]:
            raise ValueError(f'Outdated evidence version or location in edition.tsv for {key}')
        peer = en['peer_id']
        if peer == key or peer not in nodes or nodes[peer]['type'] != 'paper' or peer not in d['compare']:
            raise ValueError(f'Check comparison for {key}')
        if not d['source'].startswith('https://'):
            raise ValueError(f'Invalid source for {key}')
        for lang, reviews in localized.items():
            review = {field: d[field] for field in ('priority','depth','axis','locator','source')}
            review.update(past[lang].get(key, {}))
            review.update(peer=peer, kind=en['source_kind'],codeUrl=en['code_url'],
                          finding=en['finding'] if lang=='zh' else en['finding_en'],
                          title=en['title'],name=en['display_name'])
            if not review['finding'] or not en['sha256'] or not en['sections']:
                raise ValueError(f'No primary evidence for {key}')
            for field in ('delta', 'limit', 'next'):
                value = d[field] if lang=='zh' else en[field+'_en']
                if not value:
                    raise ValueError(f'Missing {field} for {key}')
                review[field] = value
            reviews[key] = review
        node.update(priority=d['priority'], depth=d['depth'], review_axis=d['axis'], peer_id=peer,
                    rationale=d['delta'], rationale_en=en['delta_en'], review_source=d['source'],
                    review_locator=d['locator'], source_kind=en['source_kind'],finding=en['finding'],boundary=d['limit'],finding_en=en['finding_en'],boundary_en=en['limit_en'])
        records.append(dict(
            id=key, name=node['name'], title=en['title'] or en['catalog_title'], grade=d['priority'],
            depth=d['depth'], axis=d['axis'], comparison=d['compare'], why=d['delta'],
            finding=en['finding'], boundary=d['limit'], next=d['next'],
            source=d['source'], location=d['locator'], supporting_code=en['code_url'],
            why_en=en['delta_en'], finding_en=en['finding_en'], boundary_en=en['limit_en'],
            next_en=en['next_en'], kind=en['source_kind'], source_sha256=en['sha256'],
            source_sections=en['sections'],
            significance=localized['zh'][key].get('significance',''),
            significance_en=localized['en'][key].get('significance','')))
    records.sort(key=lambda r: ('SABC'.index(r['grade']),r['name'].casefold()))
    return nodes, localized, records


def cluster_summary(network, lang):
    info = network.get('stats')
    if not info:
        return ''
    results = info['stats']
    groups, counts = results['default'][:2]
    runs = sum(counts.values())
    quality = format(info['quality'], '.3f')
    if lang == 'zh':
        observed = '、'.join(f'{n} 次得到 {k} 簇' for k,n in counts.items())
        return f'分辨率 1 下运行 {runs} 次，最高模块度为 {quality}，对应 {groups} 簇。{observed}。'
    observed = ', '.join(f'{k} groups in {n} runs' for k,n in counts.items())
    return f'ran {runs} times at resolution 1. Peak modularity was {quality} with {groups} communities. Results included {observed}.'


def report_previews(graph, lang):
    """Keep the opening paragraph and first public source available offline."""
    reports = {}
    for key in sorted({node['report'] for node in graph if 'report' in node}):
        if not re.fullmatch(r'updates/\d{4}-\d{2}-\d{2}/[a-z0-9-]+', key):
            raise ValueError(f'Invalid report path: {key}')
        path = ROOT / (key + ('-zh.md' if lang == 'zh' else '.md'))
        heading, lead, links, *_ = path.read_text(encoding='utf-8').split('\n\n')
        source = re.search(r'\[([^\]]+)\]\((https://[^\s)]+)\)', links)
        if not heading.startswith('# ') or not lead.strip() or not source:
            raise ValueError(f'Expected a title, summary and public source in {path}')
        reports[key] = dict(title=heading[2:], summary=lead, label=source[1], url=source[2])
    return reports


def render(network, lang, reviews, nodes, day):
    graph = localized_records(network, lang)
    if [x['id'] for x in graph] != list(nodes) or any(x['type'] != nodes[x['id']]['type'] for x in graph):
        raise ValueError('Graph order or type differs from catalog')
    for node in graph:
        if node['type'] != 'paper':
            continue
        row = reviews[node['id']]
        node.update(priority=row['priority'], depth=row['depth'])
        if len(node.get('parts', [])) != 3:
            node['note'] = row['finding']
        for key, value in [('name',row['name']),('t',row['title'])]:
            if value and node[key] != value:
                node['alias'] = list(dict.fromkeys([*node['alias'], node[key]]))
                node[key] = value
    index, articles = journal(day, lang)
    payload = {
        'dataset': [graph, network['edges']],
        'analysis': network['analysis'],
        'citations': network['citations'],
        'reviews': reviews,
        'reports': report_previews(graph, lang),
        'journal-data': index,
    }
    blocks = []
    for key, value in payload.items():
        data = json.dumps(value, ensure_ascii=False, separators=(',',':')).replace('<', r'\u003c')
        blocks.append(f'<script type="application/json" id="rn-{key}">{data}</script>')
    def asset(name):
        return (ASSETS / name).read_text(encoding='utf-8')

    template = asset('app.html').replace('@@METHOD@@', asset(lang + '.html'))
    template = template.replace('@@ARM@@', asset('arm.svg'))
    template = re.sub(r'\[\[([^|\]\n]+)\|([^\]\n]+)\]\]', lambda m: m[2 if lang == 'zh' else 1], template)
    tokens = {
        'ICON': quote((ROOT / 'docs/mark.svg').read_text(encoding='utf-8').strip(), safe=''),
        'DATE': str(day),
        'PAPERS': str(len(reviews)),
        'RESOURCES': str(len(nodes)-len(reviews)),
        'CLUSTERS': cluster_summary(network, lang),
        'STYLES': '\n'.join(map(asset, ('base.css', 'grades.css', 'library.css', 'journal.css'))),
        'SCRIPTS': '\n'.join(map(asset, ('interface.js', 'library.js', 'journal.js', 'graph.js'))),
        'ARTICLES': articles,
        'GRAPH_DATA': '\n'.join(blocks),
    }
    return re.sub(r'@@([A-Z_]+)@@', lambda m: tokens[m[1]], template)


def build(snapshot, dest, *, history=DATA/'decisions.tsv'):
    if snapshot.resolve() == dest.resolve():
        raise ValueError('Use a separate preview directory to preserve the original snapshot')
    audit = audit_updates(snapshot, history)
    audit.check()
    nodes, reviews, records = build_reviews(snapshot, audit, history)
    network = load_network(snapshot)
    outputs = {}
    for lang, name in [('en','research-graph.html'),('zh','research-graph-zh.html')]:
        outputs[name] = render(network, lang, reviews[lang], nodes, snapshot.name)
    dest.mkdir(parents=True,exist_ok=True)
    write_rows(dest/'rating-history.tsv', EXPORT, audit.events)
    fields = list(dict.fromkeys(k for row in nodes.values() for k in row))
    write_rows(dest/'communities.tsv', fields, nodes.values())
    write_rows(dest/'paper-reviews.tsv', list(records[0]), records)
    for name, doc in outputs.items():
        (dest/name).write_bytes(doc.encode('utf-8'))
    return audit
