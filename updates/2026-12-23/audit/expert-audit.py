"""Audit DeployBench Expert Dataset v1. Python 3.10, PyArrow 24, NumPy, PyAV 15.

Run with expert-inputs.tsv next to this file. --local reads matching paths
from an existing cache. Otherwise fetch the listed inputs into temporary storage.
Only aggregate metadata and checks are emitted. No upstream programs are run.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from urllib.request import urlopen

import av
import numpy as np
import pyarrow.parquet as pq


CAMERAS = ['observation.images.' + name for name in ('overhead', 'wrist_l', 'wrist_r')]
ACTION = [arm + '.' + x for arm in ('left', 'right') for x in ('x', 'y', 'z', 'qw', 'qx', 'qy', 'qz', 'grip')]
STATE = [f'robot/{arm}/joint{i}' for arm in ('left', 'right') for i in range(1, 7)] + ['left.opening', 'right.opening']


def check_file(root, row, download):
    dest = root / row['file']
    if download:
        dest.parent.mkdir(parents=True, exist_ok=True)
        with urlopen(row['url'], timeout=120) as response:
            dest.write_bytes(response.read())
    if hashlib.sha256(dest.read_bytes()).hexdigest() != row['sha256']:
        raise ValueError(f"Unexpected digest for {row['file']}")
    return dest.stat().st_size


def video_frames(path, length):
    with av.open(str(path)) as stream:
        track, = stream.streams.video
        assert (track.codec_context.name, track.width, track.height) == ('h264', 320, 240)
        assert track.average_rate == 30
        decoded = 0
        for frame in stream.decode(video=0):
            assert frame.pts * frame.time_base * 30 == decoded
            decoded += 1
        assert decoded == length
        return decoded


def sample(folder, i, ep):
    table = pq.read_table(folder / f'data/chunk-000/file-{i:03d}.parquet')
    n = ep['length']
    assert set(table.column_names) == {'action', 'observation.state', 'timestamp', 'frame_index',
                                         'episode_index', 'index', 'task_index'}
    assert table.num_rows == n
    for field, want in [('episode_index', i), ('index', np.arange(n) + ep['dataset_from_index']),
                        ('frame_index', np.arange(n)), ('task_index', 0)]:
        assert np.all(table[field].to_numpy() == want)
    np.testing.assert_allclose(table['timestamp'].to_numpy(), np.arange(n) / 30, atol=1e-7, rtol=1e-6)
    for field, size in [('observation.state', 14), ('action', 16)]:
        x = np.asarray(table[field].to_pylist(), dtype=np.float32)
        assert x.shape == (n, size) and np.isfinite(x).all()
        for op in ('min', 'max', 'mean'):
            np.testing.assert_allclose(getattr(x, op)(axis=0), ep[f'stats/{field}/{op}'], atol=1e-5, rtol=1e-5)
        if field == 'action':
            for start in (3, 11):
                np.testing.assert_allclose(np.linalg.norm(x[:, start:start+4], axis=1), 1, atol=1e-5)
    return n


def audit_task(folder):
    info = json.loads((folder / 'meta/info.json').read_text())
    stats = json.loads((folder / 'meta/stats.json').read_text())
    card = (folder / 'README.md').read_text()
    episodes = pq.read_table(folder / 'meta/episodes/chunk-000/file-000.parquet').to_pylist()
    task, = pq.read_table(folder / 'meta/tasks.parquet').to_pylist()
    n = len(episodes)
    assert n == info['total_episodes'] and info['splits'] == {'train': f'0:{n}'}
    assert info['codebase_version'] == 'v3.0' and info['robot_type'] == 'i2rt_yam_bimanual'
    assert info['fps'] == 30 and info['features']['action']['names'] == ACTION
    assert info['features']['observation.state']['names'] == STATE
    assert all(info['features'][c]['shape'] == [240, 320, 3] for c in CAMERAS)
    assert all(k not in episodes[0] for k in ('seed', 'success', 'successes', 'events', 'end', 'attempts'))
    assert f'Seeds | 100–{99+n}' in card and f'Episodes | {n}' in card
    revision = re.search(r'Collection revision \| `([0-9a-f]{40})`', card)[1]
    lengths = []
    pos = 0
    for i, ep in enumerate(episodes):
        size = ep['length']
        assert ep['tasks'] == [task['__index_level_0__']] and task['task_index'] == 0
        assert (ep['episode_index'], ep['data/chunk_index'], ep['data/file_index']) == (i, 0, i)
        assert ep['dataset_from_index'] == pos and ep['dataset_to_index'] == pos + size
        assert ep['stats/frame_index/min'] == [0] and ep['stats/frame_index/max'] == [size-1]
        assert ep['stats/timestamp/min'] == [0] and ep['stats/timestamp/max'] == [(size-1)/30]
        for c in CAMERAS:
            key = 'videos/' + c + '/'
            assert (ep[key+'chunk_index'], ep[key+'file_index']) == (0, i)
            assert ep[key+'from_timestamp'] == 0 and ep[key+'to_timestamp'] == size/30
        pos += size
        lengths.append(size)
    assert info['total_frames'] == pos and f'Control steps | {pos:,}' in card
    assert pos - lengths[-1] < 5 * 3600 * 30 <= pos
    for field in ('observation.state', 'action'):
        assert all(ep[f'stats/{field}/count'] == [ep['length']] for ep in episodes)
        assert stats[field]['count'] == [pos]
        avg = np.average([ep[f'stats/{field}/mean'] for ep in episodes], weights=lengths, axis=0)
        np.testing.assert_allclose(avg, stats[field]['mean'], atol=1e-6)
    tested = sum(sample(folder, i, episodes[i]) for i in (0, n//2, n-1))
    frames = sum(video_frames(folder / f'videos/{c}/chunk-000/file-000.mp4', lengths[0]) for c in CAMERAS)
    print(folder.name, n, pos, f'{pos/108000:.6f}', min(lengths), int(np.median(lengths)), max(lengths),
          lengths.count(18000), tested, frames, sep='\t')
    return n, pos, tested, frames, revision


def run(root, download):
    with Path(__file__).with_name('expert-inputs.tsv').open(encoding='utf-8') as stream:
        rows = list(csv.DictReader(stream, delimiter='\t'))
    with ThreadPoolExecutor(max_workers=4) as pool:
        size = sum(pool.map(lambda r: check_file(root, r, download), rows))
    tasks = sorted({r['file'].split('/')[0] for r in rows if r['file'].endswith('/meta/info.json')})
    assert len(tasks) == 6
    print('Inputs checked', len(rows), 'bytes', size)
    print('config\tepisodes\tsteps\thours\tmin_steps\tmedian_steps\tmax_steps\tsteps_eq_18000_episodes\tsampled_steps\tdecoded_images')
    results = [audit_task(root / task) for task in tasks]
    episodes, steps, sampled, frames, revisions = zip(*results)
    revision, = set(revisions)
    print('Episodes', sum(episodes), 'control steps', sum(steps), 'hours', f'{sum(steps)/108000:.6f}')
    print('Numeric samples (first, middle, last episode per config):', sum(sampled), 'steps')
    print('Video samples (first episode per config, three views):', sum(frames), 'decoded images')
    print('Collector revision from cards only:', revision)
    print('No outcomes inferred. Decoded timestamps do not prove correct action-to-image alignment.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local', type=Path)
    args = parser.parse_args()
    if args.local:
        run(args.local, False)
    else:
        with TemporaryDirectory() as tmp:
            run(Path(tmp), True)
