"""Compare the two default splits. Never print any row, content, session or image ID."""
import csv
from hashlib import sha256
import json
from pathlib import Path
import sys

import pyarrow.parquet as pq


def read(kind, root):
    with Path(__file__).with_name(kind + '-inputs.tsv').open() as f:
        record, = [r for r in csv.DictReader(f, delimiter='\t')
                   if r['url'].endswith('/data/train-00000-of-00001.parquet')]
    path = Path(root) / record['file']
    assert sha256(path.read_bytes()).hexdigest() == record['sha256']
    return pq.read_table(path, columns=['id', 'source', 'session_id', 'turn_id',
                                      'provenance_json', 'media_refs']).to_pylist()


def sessions(rows):
    return {(r['source'], r['session_id']) for r in rows if r['session_id']}


def count(rows, keys):
    return sum((r['source'], r['session_id']) in keys for r in rows)


policy, rd = read('policy', sys.argv[1]), read('rd', sys.argv[2])
both = sessions(policy) & sessions(rd)
print('Shared (source, session) keys, affected Policy and RD turns:', len(both), count(policy, both), count(rd, both))
for field in ('id', 'session_id', 'turn_id'):
    sets = [{r[field] for r in rows if r[field]} for rows in (policy, rd)]
    print(field, 'unique in each, shared:', len(sets[0]), len(sets[1]), len(set.intersection(*sets)))
hashes = [{json.loads(r['provenance_json'])['content_sha256'] for r in rows} for rows in (policy, rd)]
images = [{Path(p).name for r in rows for p in r['media_refs']} for rows in (policy, rd)]
print('Shared provenance content hashes and image basenames:', len(set.intersection(*hashes)), len(set.intersection(*images)))
# Our deterministic row split is a diagnostic only. Both releases supply train only.
for kind, data in [('Policy', policy), ('RD', rd)]:
    ordered = sorted(data, key=lambda r: sha256(r['id'].encode()).digest())
    n = round(len(ordered) / 5)
    test, train = ordered[:n], ordered[n:]
    print(kind, 'diagnostic test rows, missing session, session also in train:',
          n, sum(not r['session_id'] for r in test), count(test, sessions(train)))
