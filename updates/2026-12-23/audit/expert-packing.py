"""Additional Box Packing check. Reuse expert-inputs.tsv. No count here measures task success."""
import argparse
import csv
import hashlib
import io
from pathlib import Path
from urllib.request import urlopen

import numpy as np
import pyarrow.parquet as pq


def read(entry, root):
    if root is None:
        with urlopen(entry['url'], timeout=120) as response:
            raw = response.read()
    else:
        raw = (root / entry['file']).read_bytes()
    if hashlib.sha256(raw).hexdigest() != entry['sha256']:
        raise ValueError(entry['file'])
    return raw


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local', type=Path)
    args = parser.parse_args()
    with Path(__file__).with_name('expert-scope.tsv').open() as handle:
        for row in csv.DictReader(handle, delimiter='\t'):
            read(row, args.local)  # Check the four cited documents, without executing their contents.
    print('Box Packing only. Counts are grip-command transitions, not confirmed grasps or accepted boxes.')
    print('episode\tsteps\tleft_nonpositive_to_positive\tright_nonpositive_to_positive')
    with Path(__file__).with_name('expert-inputs.tsv').open() as handle:
        for row in csv.DictReader(handle, delimiter='\t'):
            if not row['file'].startswith('box-packing/data/'):
                continue
            table = pq.read_table(io.BytesIO(read(row, args.local)))
            episode, = table['episode_index'].unique().to_pylist()
            # left.grip, right.grip in the ordering checked by expert-audit.py
            grip = np.array(table['action'].to_pylist())[:, [7, 15]]
            counts = ((grip[:-1] <= 0) & (grip[1:] > 0)).sum(axis=0)
            print(episode, len(grip), *counts, sep='\t')


if __name__ == '__main__':
    main()
