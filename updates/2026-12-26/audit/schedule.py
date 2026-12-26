"""Count released evaluation schedules. This does not replay policies or load training data."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys


def rpent(root):
    manifest = json.loads((root / 'manifest.json').read_bytes())
    total = valid = 0
    for suite, meta in manifest['benchmarks'].items():
        data = (root / meta['file']).read_bytes()
        assert sha256(data).hexdigest() == meta['sha256']
        rows = [json.loads(row) for row in data.splitlines()]
        keys = {r['query_id'] for r in rows}
        assert len(rows) == len(keys) == meta['count']
        invalid = set(meta.get('known_upstream_invalid', []))
        assert invalid <= keys
        kept = len(keys - invalid)
        assert kept == meta.get('valid_count', len(rows))
        total += len(rows)
        valid += kept
        print(suite, len(rows), 'scheduled', kept, 'accepted by manifest')
        if suite == 'libero':
            states = [json.loads(r['answer']) for r in rows]
            starts = {(x['suite'], x['task'], x['init_state_id']) for x in states}
            assert len(starts) == 200
            assert all(x['init_state_id'] == x['seed'] for x in states)
            print('Standard LIBERO initial state IDs', sorted({s for _, _, s in starts}))
            for end in (39, 49):
                print('Test keys in numerical range 0 through', end,
                      sum(0 <= s <= end for _, _, s in starts))
    assert (total, valid) == (manifest['total_episodes'], manifest['valid_episodes'])
    print('RPent totals', total, valid)


def openeta(root):
    for name in ('fullbench438', 'ood72'):
        roster = json.loads((root / (name + '.json')).read_bytes())
        tasks = roster['tasks']
        assert len({t['variant'] for t in tasks}) == len({t['slot_idx'] for t in tasks}) == len(tasks)
        assert all(len(t['seeds']) == roster['group_size'] for t in tasks)
        keys = [(t['variant'], s) for t in tasks for s in t['seeds']]
        print(name, len(tasks), 'variants', len(keys), 'calls', len(set(keys)), 'distinct pairs')
        print('Distinct seeds per variant', sorted(Counter(len(set(t['seeds'])) for t in tasks).items()))
        print('Assigned variants by harness', sorted(Counter(t['harness'] for t in tasks).items()))


if __name__ == '__main__':
    rpent(Path(sys.argv[1]))
    openeta(Path(sys.argv[2]))
