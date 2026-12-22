"""Check export source-ID coverage. Requires PyArrow, policy-inputs.tsv and policy-sources.tsv.

Reads one default interactions parquet and seven flywheel.json descriptors.
Does not infer links by file-name similarity, timestamps or task names.
"""
import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from urllib.request import urlopen

import pyarrow as pa
import pyarrow.parquet as pq


def selected_files(local, filename, suffix):
    with Path(__file__).with_name(filename).open(encoding='utf-8') as stream:
        for row in csv.DictReader(stream, delimiter='\t'):
            if not row['file'].endswith(suffix):
                continue
            if local:
                raw = (local / row['file']).read_bytes()
            else:
                with urlopen(row['url'], timeout=90) as response:
                    raw = response.read()
            if hashlib.sha256(raw).hexdigest() != row['sha256']:
                raise ValueError('Source digest changed: ' + row['file'])
            yield row['file'], raw


def check(local):
    episodes = {}
    by_source = {}
    for filename, raw in selected_files(local, 'policy-sources.tsv', '__meta__flywheel.json'):
        doc = json.loads(raw)
        source_id, = doc['source_episode_ids']
        assert source_id and doc['episode_count'] == 1
        name = filename.split('__')[1]
        episodes[name] = source_id
        if source_id in by_source:
            assert by_source[source_id] == doc['frame_count']
        by_source[source_id] = doc['frame_count']
        print(name, doc['robot'], doc.get('env_id') or doc.get('task_name') or doc.get('task')
              or doc.get('suite'), doc['frame_count'])
    assert len(episodes) == 7 and episodes['xpolicy_eef'] == episodes['xpolicy_joint']
    print('Export tables', len(episodes), 'unique source episode IDs', len(by_source),
          'sum of frame counts once per ID', sum(by_source.values()))
    (_, raw), = selected_files(local, 'policy-inputs.tsv', 'train-00000-of-00001.parquet')
    fields = ['id', 'session_id', 'turn_id', 'messages_json', 'native_records_json', 'provenance_json']
    matches = Counter()
    data = pq.ParquetFile(pa.BufferReader(raw))
    for batch in data.iter_batches(columns=fields, batch_size=16):
        for row in batch.to_pylist():
            for key in fields:
                matches[key] += any(source_id in (row[key] or '') for source_id in by_source)
    print('Rows with any literal source ID in', data.metadata.num_rows, 'rows by field', dict(matches))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local', type=Path)
    check(parser.parse_args().local)
