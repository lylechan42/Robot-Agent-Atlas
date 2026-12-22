"""Audit the fixed RoboAgentLab policy split and seven LeRobot export tables.

Requires PyArrow. Read only public data, without executing any dataset loader.
Default fetches the pinned 34 files (~281 MB) into temporary storage.
--local expects files under the flat names in policy-inputs.tsv.
Images and video are not fetched. The audit checks image references against
the publication manifest, not the contents or retrievability of media files.
"""
import argparse
import csv
import hashlib
import json
import math
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

import pyarrow.parquet as pq


def checked_files(directory, fetch):
    paths = {}
    with Path(__file__).with_name('policy-inputs.tsv').open(encoding='utf-8') as f:
        for row in csv.DictReader(f, delimiter='\t'):
            dest = directory / row['file']
            if fetch:
                with urlopen(row['url'], timeout=120) as response, dest.open('wb') as out:
                    for chunk in iter(lambda: response.read(1024 * 1024), b''):
                        out.write(chunk)
            digest = hashlib.sha256()
            with dest.open('rb') as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                    digest.update(chunk)
            if digest.hexdigest() != row['sha256']:
                raise ValueError('Input differs from recorded revision: ' + row['file'])
            paths[row['file'].replace('__', '/')] = dest
    return paths


def load_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def check_publication(files, manifest):
    entries = {obj['path']: obj for obj in manifest['files']}
    assert len(entries) == len(manifest['files'])
    stale = []
    for name, path in files.items():
        if name == 'manifest.json':
            continue
        if hashlib.sha256(path.read_bytes()).hexdigest() != entries[name]['sha256']:
            stale.append(name)
    print('Inputs', len(files), 'bytes', sum(x.stat().st_size for x in files.values()))
    print('Inputs with a different hash in the author manifest:', sorted(stale))
    assert stale == ['README.md']
    for path, record in manifest['images'].items():
        assert record['sha256'] == entries[path]['sha256'] == Path(path).stem
        assert record['bytes'] == entries[path]['bytes']


def read_tool_result(message):
    for part in message['content'] or []:
        if part['type'] != 'text' or not part['text']:
            continue
        try:
            value = json.loads(part['text'])
        except json.JSONDecodeError:
            # Preserve the distinction between machine-readable and free text.
            continue
        if isinstance(value, dict):
            yield value


def check_turns(source, manifest):
    columns = ['id', 'source', 'trajectory_unit', 'session_id', 'turn_id', 'model',
               'messages', 'tools_json', 'tools_status', 'images', 'media_refs',
               'media_status', 'outcome', 'repository_url', 'base_commit', 'patch',
               'test_result_json', 'provenance_json', 'lerobot_status']
    ids, pairs, sessions, contents = set(), set(), set(), set()
    roles, tools, missing, flags = Counter(), Counter(), Counter(), Counter()
    fields = {k: Counter() for k in ('source', 'trajectory_unit', 'outcome', 'media_status',
                                    'lerobot_status', 'tools_status')}
    claims, labels, claim_matches = Counter(), Counter(), Counter()
    image_paths, times, models, languages = Counter(), Counter(), Counter(), Counter()
    fig13 = [('10:09:35', '10:10:05', '10:10:39', '10:11:22', '10:12:14', '10:12:24'),
             ('10:19:14', '10:19:46', '10:20:08', '10:20:13', '10:20:45', '10:20:50')]
    fig_counts = [0, 0]
    cues = ('pickcube-v1', 'pushcube-v1', 'stackcube-v1', '908d969e8')
    for batch in pq.ParquetFile(source).iter_batches(batch_size=12, columns=columns):
        for r in batch.to_pylist():
            ids.add(r['id'])
            sessions.add(r['session_id'])
            pairs.add((r['session_id'], r['turn_id']))
            contents.add(load_provenance_hash(r))
            for field, counts in fields.items():
                counts[r[field]] += 1
            for field in ('turn_id', 'model', 'repository_url', 'base_commit', 'patch', 'test_result_json'):
                flags['missing ' + field] += not r[field]
            flags['empty tool schema'] += json.loads(r['tools_json']) == []
            models[r['model']] += 1
            refs = r['media_refs']
            image_paths.update(refs)
            assert len(set(refs)) == len(refs)
            assert {img['path'].split('@main/')[1] for img in r['images']} == set(refs)
            assert all(img['bytes'] is None for img in r['images'])
            assert bool(refs) == (r['media_status'] == 'recovered')
            messages = r['messages']
            row_times = {m['timestamp'][11:19] for m in messages}
            times.update(m['timestamp'][:10] for m in messages)
            for i, panel in enumerate(fig13):
                fig_counts[i] += set(panel).issubset(row_times)
            text = ' '.join(part['text'] or '' for m in messages for part in m['content'] or []).lower()
            for cue in cues:
                flags[cue] += cue in text
            calls, replies, row_tasks, finishes = {}, {}, set(), []
            for index, m in enumerate(messages):
                roles[m['role']] += 1
                for c in m['tool_calls'] or []:
                    assert c['id'] and c['id'] not in calls
                    calls[c['id']] = (index, c['name'])
                    tools[c['name']] += 1
                    if c['name'] == 'finish':
                        status = json.loads(c['arguments'])['status']
                        finishes.append((c['id'], status))
                        claims[status] += 1
                if m['role'] != 'tool':
                    continue
                ref = m['tool_call_id']
                assert ref in calls and ref not in replies and calls[ref][0] < index
                assert m['name'] in (None, calls[ref][1])
                flags['unnamed tool reply'] += m['name'] is None
                replies[ref] = m
                for result in read_tool_result(m):
                    if isinstance(result.get('task_language'), str):
                        row_tasks.add(result['task_language'])
            missing.update(calls[k][1] for k in calls.keys() - replies.keys())
            flags['turns with unpaired calls'] += bool(calls.keys() - replies.keys())
            flags['turns with calls'] += bool(calls)
            flags['turns with finish'] += bool(finishes)
            labels[len(row_tasks)] += 1
            languages.update(row_tasks)
            # Use a strict JSON subpopulation with both fields, never the top-level outcome.
            for ref, status in finishes:
                if ref not in replies:
                    continue
                for result in read_tool_result(replies[ref]):
                    episode = result.get('episode_status')
                    if (type(result.get('requested_success')) is not bool or
                            not isinstance(episode, dict) or type(episode.get('eval_success')) is not bool):
                        continue
                    assert len(finishes) == 1
                    assert (status == 'success') == result['requested_success']
                    assert result['success'] == episode['eval_success']
                    claim_matches[(status, episode['eval_success'])] += 1
    assert len(ids) == len(pairs) == len(contents) == manifest['rows'] == pq.ParquetFile(source).metadata.num_rows
    assert set(image_paths) == set(manifest['images']) and len(image_paths) == manifest['unique_images']
    print('Unique ids, session ids, (session, turn) keys, provenance hashes:',
          len(ids), len(sessions), len(pairs), len(contents))
    for field, counts in fields.items():
        print(field, counts.most_common())
    print('Message date range, UTC', min(times), max(times), 'roles', roles.most_common())
    print('Rows by distinct task_language strings in JSON tool responses', sorted(labels.items()),
          'distinct strings', len(languages))
    print('Model field distinct incl. null', len(models), 'top raw tags', models.most_common(9))
    print('Image references, unique paths, declared bytes', sum(image_paths.values()), len(image_paths),
          sum(item['bytes'] for item in manifest['images'].values()))
    print('Tool calls', sum(tools.values()), 'tool messages', roles['tool'], 'most used', tools.most_common(12))
    print('Calls without matching tool reply in same turn', missing.most_common())
    print('Field counts and case-insensitive message text mentions', sorted(flags.items()))
    print('Rows covering all six figure 13 message clock seconds, A2/A3', fig_counts)
    print('finish argument counts across all calls', sorted(claims.items()))
    print('finish with requested_success and episode_status.eval_success', sum(claim_matches.values()))
    print('Structured subset (requested status, returned eval_success) counts', sorted(claim_matches.items()))


def load_provenance_hash(row):
    provenance = json.loads(row['provenance_json'])
    assert provenance['id'] == row['id']
    return provenance['content_sha256']


def check_exports(files, manifest):
    links = pq.ParquetFile(files['lerobot/agent-links.parquet'])
    assert links.metadata.num_rows == manifest['execution_agent_path_links']
    print('Agent links', links.metadata.num_rows, links.schema_arrow.names)
    counts = 0
    views = {}
    inventory = load_json(files['lerobot/inventory.json'])
    validation = {r['name']: r for r in load_json(files['lerobot/validation-report.json'])}
    for r in inventory:
        name = r['name']
        root = 'lerobot/' + name + '/'
        info = load_json(files[root + 'meta/info.json'])
        table = pq.read_table(files[root + 'data/chunk-000/file-000.parquet'],
                              columns=['index', 'frame_index', 'episode_index', 'task_index',
                                       'timestamp', 'action', 'observation.state'])
        frames = table.num_rows
        assert frames == r['frames'] == info['total_frames'] == validation[name]['frames']
        assert r['episodes'] == info['total_episodes'] == 1
        assert r['fps'] == info['fps']
        assert pq.ParquetFile(files[root + 'meta/episodes/chunk-000/file-000.parquet']).metadata.num_rows == 1
        assert pq.ParquetFile(files[root + 'meta/tasks.parquet']).metadata.num_rows == info['total_tasks']
        assert set(table['task_index'].to_pylist()) <= set(range(info['total_tasks']))
        assert table['frame_index'].to_pylist() == table['index'].to_pylist() == list(range(frames))
        assert set(table['episode_index'].to_pylist()) == {0}
        timestamps = table['timestamp'].to_pylist()
        assert all(abs(t - i / r['fps']) < 1e-5 for i, t in enumerate(timestamps))
        dims = []
        for k in ('action', 'observation.state'):
            dim = info['features'][k]['shape'][0]
            assert all(len(v) == dim and all(math.isfinite(z) for z in v) for v in table[k].to_pylist())
            dims.append(dim)
        counts += frames
        views[name] = timestamps
        print(name, 'frames', frames, 'Hz', r['fps'], 'action/state dims', dims, r['outcome'])
    assert counts == manifest['execution_frames'] and len(inventory) == manifest['execution_exports']
    assert views['xpolicy_joint'] == views['xpolicy_eef']
    print('Export frames incl. two views of XPolicy', counts,
          'excluding second XPolicy view', counts - len(views['xpolicy_eef']))


def run(directory, fetch):
    files = checked_files(directory, fetch)
    manifest = load_json(files['manifest.json'])
    check_publication(files, manifest)
    check_turns(files['data/train-00000-of-00001.parquet'], manifest)
    check_exports(files, manifest)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local', type=Path)
    args = parser.parse_args()
    if args.local:
        run(args.local, False)
    else:
        with TemporaryDirectory() as root:
            run(Path(root), True)
