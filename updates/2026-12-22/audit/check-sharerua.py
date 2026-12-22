"""Recount published source catalogs, labels and score cells. Requires PyArrow.

Run with --local to read the 12 pinned inputs by manifest name, or omit it
to read public files from Hugging Face. No model, converter or policy runs.
"""
import argparse
import csv
import gzip
import hashlib
import io
import json
from collections import Counter
from pathlib import Path
from urllib.request import urlopen

import pyarrow.parquet


def inputs(local):
    with Path(__file__).with_name('sharerua-inputs.tsv').open(encoding='utf-8') as f:
        data = {}
        for item in csv.DictReader(f, delimiter='\t'):
            name = item['file']
            if local:
                content = (local / name).read_bytes()
            else:
                with urlopen(item['url'], timeout=60) as response:
                    content = response.read()
            if hashlib.sha256(content).hexdigest() != item['sha256']:
                raise ValueError(f'Unexpected source digest for {name}')
            data[name] = content
    return data


def catalog(data, source):
    archive = data[source + '-catalog.jsonl.gz']
    manifest = json.loads(data[source + '-manifest.json'])
    if hashlib.sha256(archive).hexdigest() != manifest['catalog_sha256']:
        raise ValueError(f'Catalog and manifest disagree for {source}')
    rows = [json.loads(line) for line in gzip.decompress(archive).splitlines()]
    if len(rows) != sum(p['records'] for p in manifest['pairs']):
        raise ValueError(f'Missing episodes in {source}')
    episodes = {r['episode_id']: r for r in rows}
    if len(episodes) != len(rows):
        raise ValueError(f'Repeated episode ID in {source}')
    print(source, len(rows), 'source outcomes', dict(Counter(r['outcome'] for r in rows)))
    return episodes


def robocurve(data):
    episodes = catalog(data, 'robocurve')
    labels = [json.loads(line) for line in data['robocurve-annotations.jsonl'].splitlines()]
    if len({r['episode_id'] for r in labels}) != len(labels):
        raise ValueError('Duplicate identifier in the annotation set')
    evidence = Counter()
    tasks = Counter()
    fallback = Counter()
    for r in labels:
        source = episodes[r['episode_id']]
        if source['outcome'] != 'partial' or r['success'] is not False:
            raise ValueError('Label does not describe an incomplete episode')
        grade = r['progress_evidence']['grade_ref']
        evidence[grade] += 1
        tasks[source['task']] += 1
        if grade == 'result.score':
            fallback[source['task']] += 1
    print('Verified partial labels', len(labels), 'tasks', len(tasks), 'grade sources', dict(evidence))
    print('Numeric grade only, by task', dict(fallback))
    success = json.loads(data['robocurve-real-eval_submission.json'])
    print('Success adapter, declared post-cap count only', success['dataset_meta']['declared_total_episodes'])


def agp(data):
    episodes = catalog(data, 'agent-as-policy-sim')
    metadata = json.loads(data['agent-as-policy-sim-eval_submission.json'])
    if metadata['training_eligible'] or metadata['dataset_split'] != 'eval':
        raise ValueError('Changed adapter use')
    blocks = Counter()
    lines = data['agp-upstream.md'].decode().splitlines()
    for line in lines:
        fields = [x.strip().strip(chr(96)) for x in line.split('|')]
        if len(fields) == 8 and fields[3] in {'collect', 'eval', 'evaluated'} and fields[5]:
            blocks[fields[3]] += int(fields[5].replace(',', ''))
    if sum(blocks.values()) != sum(r['outcome'] == 'success' for r in episodes.values()):
        raise ValueError('Source card counts disagree with the OAR catalog')
    print('Success candidates by upstream split before caps, source card', dict(blocks))
    table = pyarrow.parquet.read_table(io.BytesIO(data['agp-results.parquet']), use_threads=False)
    for r in table.to_pylist():
        rate = 100 * r['first_success'] / r['episodes']
        if round(rate, 1) != r['success_rate_pct']:
            raise ValueError(r['counted_in'])
        print(r['counted_in'], r['rows_in'], f"{r['first_success']}/{r['episodes']}",
              f'{rate:.1f}%', 'partial sample' if r['partial'] else 'reported cell')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local', type=Path)
    source_files = inputs(parser.parse_args().local)
    robocurve(source_files)
    agp(source_files)
