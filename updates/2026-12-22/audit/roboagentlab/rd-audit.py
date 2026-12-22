"""Aggregate RoboAgentLab R&D turns without emitting text, identifiers or media.

Requires Python 3.10+ and PyArrow. Use --local with a directory containing files
at the relative paths in rd-inputs.tsv. Otherwise fetch versioned public files.
No repository code, recorded commands, or patches are run.
"""
import argparse
from collections import Counter, defaultdict
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
from urllib.request import urlopen

import pyarrow.parquet as pq


# Syntactic filters, not judgments that a file changed or tests passed.
EDIT = {'Edit', 'Write', 'apply_patch', 'append_to_file', 'write_file'}
COMMAND = {'Bash', 'exec_command', 'exec', 'shell'}
TEST_WORDS = re.compile(r'\b(pytest|unittest|jest|vitest|npm test|pnpm test|bun test)\b')
EVIDENCE_FIELDS = ('repository_url', 'base_commit', 'patch', 'test_result_json')


def inputs(local):
    records = {}
    with Path(__file__).with_name('rd-inputs.tsv').open(encoding='utf-8') as stream:
        for row in csv.DictReader(stream, delimiter='\t'):
            name = row['file']
            if local:
                raw = (local / name).read_bytes()
            else:
                with urlopen(row['url'], timeout=180) as response:
                    raw = response.read()
            if hashlib.sha256(raw).hexdigest() != row['sha256']:
                raise ValueError(f'Unexpected digest for {name}')
            records[name] = raw
    return records


def archive_identity(files):
    identities = {}
    for name, raw in files.items():
        if not name.endswith('.jsonl.gz'):
            continue
        before = len(identities)
        with gzip.GzipFile(fileobj=io.BytesIO(raw)) as stream:
            for line in stream:
                archived = json.loads(line)
                if archived['id'] in identities:
                    raise ValueError('Duplicate archive ID')
                identities[archived['id']] = archived['content_sha256']
        print(name, len(identities) - before)
    return identities


def events(messages):
    """Match IDs strictly within one turn, requiring the call to precede its result."""
    counts = Counter()
    pending = {}
    opened = set()
    returned = set()
    after_edit = set()
    for msg in messages:
        role = msg['role']
        counts[role] += 1
        if role == 'tool':
            key = msg['tool_call_id']
            if key not in pending:
                counts['orphan'] += 1
                continue
            name = pending.pop(key)
            counts['matched'] += 1
            returned.add(name)
            if key in after_edit:
                counts['test_marker_return'] += 1
        for call in msg['tool_calls'] or []:
            name, key = call['name'], call['id']
            if not key or key in opened:
                raise ValueError('Missing or ambiguous call ID within a turn')
            opened.add(key)
            counts['calls'] += 1
            counts['edit'] += name in EDIT
            if returned & EDIT and name in COMMAND and TEST_WORDS.search(call['arguments'] or ''):
                after_edit.add(key)
            pending[key] = name
    counts['missing'] = len(pending)
    counts['test_marker_after_edit'] = len(after_edit)
    return counts


def summarize(rows, archive, manifest):
    counts, row_hits = Counter(), Counter()
    sources, sessions, calls_by_session = Counter(), Counter(), Counter()
    media, media_status, nulls = Counter(), Counter(), Counter()
    labels = {k: Counter() for k in ['outcome', 'lerobot_status', 'tools_status', 'trajectory_unit']}
    normalized, groups = {}, defaultdict(list)
    for batch in rows:
        for r in batch.to_pylist():
            counts['rows'] += 1
            provenance = json.loads(r['provenance_json'])
            if r['id'] in normalized or r['id'] != provenance['id']:
                raise ValueError('Duplicate row or broken provenance')
            normalized[r['id']] = provenance['content_sha256']
            for k in labels:
                labels[k][r[k]] += 1
            for k in EVIDENCE_FIELDS:
                nulls[k] += r[k] is None
            counts['tool_definitions_present'] += bool(json.loads(r['tools_json']))
            sources[r['source']] += 1
            m = r['messages']
            ev = events(m)
            counts.update(ev)
            row_hits.update(k for k, v in ev.items() if v)
            counts['empty_rows'] += not m
            counts['multiple_user_rows'] += ev['user'] > 1
            counts['fully_matched_rows_with_calls'] += bool(ev['calls'] and not ev['missing'] and not ev['orphan'])
            sid = r['session_id']
            if sid:
                sessions[sid] += 1
                calls_by_session[sid] += ev['calls']
            digest = hashlib.sha256(r['messages_json'].encode('utf-8')).digest()
            groups[digest].append((sid, len(m) == 1 and m[0]['role'] == 'user'))
            refs = r['media_refs']
            counts['has_images'] += bool(refs)
            media_status[r['media_status']] += 1
            for image, ref in zip(r['images'], refs, strict=True):
                if not image['path'].endswith(ref):
                    raise ValueError('Mismatched image path')
                counts['embedded_image_bytes'] += bool(image['bytes'])
                media[ref] += 1
    if normalized != archive:
        raise ValueError('Archive ID and provenance content hash differ')
    if counts['rows'] != manifest['rows'] or counts['has_images'] != manifest['rows_with_images']:
        raise ValueError('Unexpected manifest totals')
    if media_status != manifest['media_status_counts'] or set(media) != set(manifest['images']):
        raise ValueError('Unexpected media counts or references')
    print('Archive IDs and declared provenance hashes matched:', len(archive))
    print('Rows by source:', dict(sorted(sources.items())))
    for key, vals in labels.items():
        print(key, dict(sorted(vals.items())))
    print('Null structured fields:', dict(nulls))
    print('Rows with recorded tool definitions:', counts['tool_definitions_present'])
    print('Declared LeRobot episodes:', manifest['lerobot_episodes'])
    print('Media rows, references, unique paths, inline bytes-bearing entries:',
          counts['has_images'], media.total(), len(media), counts['embedded_image_bytes'])
    print('Media status:', dict(sorted(media_status.items())))
    print('Images checked by reference against manifest only. Image bytes were not fetched.')
    top, size = sessions.most_common(1)[0]
    print('Distinct nonempty session IDs, unassigned rows, rows and calls in largest session ID:',
          len(sessions), counts['rows'] - sessions.total(), size, calls_by_session[top])
    repeat = [cluster for cluster in groups.values() if len(cluster) > 1]
    cross = [c for c in repeat if len({sid for sid, _ in c if sid}) > 1]
    print('Exact messages_json unique strings, repeated groups, affected rows, user-only affected rows:',
          len(groups), len(repeat), sum(map(len, repeat)), sum(u for c in repeat for _, u in c))
    print('Repeat groups and rows across different nonempty session IDs:', len(cross), sum(map(len, cross)))
    print('Empty, no assistant, multiple user rows:',
          counts['empty_rows'], counts['rows'] - row_hits['assistant'], counts['multiple_user_rows'])
    print('Calls, matched returns, missing returns, orphan returns:',
          counts['calls'], counts['matched'], counts['missing'], counts['orphan'])
    print('Rows with calls, at least one match, every call matched:',
          row_hits['calls'], row_hits['matched'], counts['fully_matched_rows_with_calls'])
    for key in ['edit', 'test_marker_after_edit', 'test_marker_return']:
        print(key, 'events and rows:', counts[key], row_hits[key])
    print('Test markers in later command arguments after an edit-tool return are only textual cues.')
    print('Matching returns do not establish execution success, patch acceptance or robot behavior.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local', type=Path)
    files = inputs(parser.parse_args().local)
    archive = archive_identity(files)
    data = pq.ParquetFile(io.BytesIO(files['data/train-00000-of-00001.parquet']))
    columns = [key for key in data.schema_arrow.names if key != 'native_records_json']
    summarize(data.iter_batches(batch_size=64, columns=columns), archive, json.loads(files['manifest.json']))


if __name__ == '__main__':
    main()
