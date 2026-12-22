"""Check the published condition counts and timings for two simulation studies."""
import argparse
import csv
import hashlib
import io
from pathlib import Path
import urllib.request


def inputs(local):
    manifest = Path(__file__).with_name('clock-inputs.tsv')
    tables = {}
    with manifest.open(encoding='utf-8') as f:
        for item in csv.DictReader(f, delimiter='\t'):
            if local:
                raw = (local / item['name']).read_bytes()
            else:
                with urllib.request.urlopen(item['url'], timeout=40) as stream:
                    raw = stream.read()
            if hashlib.sha256(raw).hexdigest() != item['sha256']:
                raise ValueError(f"Unexpected content for {item['name']}")
            if item['name'].endswith('.csv'):
                tables[item['key']] = list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))
    return tables


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--local', type=Path, help='directory containing the pinned inputs')
    data = inputs(cli.parse_args().local)
    for key, point in [('plate-sync', '0.125_synchronous_0'), ('plate-async', '0.125_continuous_50')]:
        row, = [r for r in data[key] if r['point'] == point]
        n, total = int(row['successes']), int(row['episodes'])
        print(f"VLALagBench {point}: {n}/{total} ({100*n/total:.1f}%)")
    for r in data['timing']:
        if not r['task'] and r['stack'] in ('bw:flashrt_bf16', 'bw:flashrt_nvfp4'):
            print(f"{r['stack']}: median model {r['median_model_ms']} ms")
    for key in ('sync', 'async'):
        selected = [r for r in data[key] if 'nvfp4' in r['stack']]
        aggregate, = [r for r in selected if not r['task']]
        points = [r for r in selected if r['task']]
        total = sum(int(r['episodes']) for r in points)
        if total != int(aggregate['episodes']) or any(int(r['episodes']) != 200 for r in points):
            raise ValueError(f"Condition counts disagree for {key}")
        # Recover integer successes from each reported fraction at N=200.
        def count(column):
            n = sum(round(int(r['episodes']) * float(r[column])) for r in points)
            if abs(n / total - float(aggregate[column])) > 0.000051:
                raise ValueError(f"Pooled success disagrees for {key}, {column}")
            return n
        a, b = count('reference_success'), count('stack_success')
        print(f"FlashRT {key}: BF16 {a}/{total} ({100*a/total:.2f}%), NVFP4 {b}/{total} ({100*b/total:.2f}%), "
              f"delta {100*(b-a)/total:.2f} pp, published CI [{aggregate['ci_low_pts']}, {aggregate['ci_high_pts']}]")
    for task in ('grasping', 'pushing'):
        for clock in (306, 612, 918):
            row, = [r for r in data['hil'] if r['configuration'] == f'cpu1984_gpu{clock}' and r['task'] == task]
            print(f"VLA-HIL {task} GPU {clock} MHz: {float(row['successes']):.0f}/{float(row['episodes']):.0f}, "
                  f"inference {float(row['inference_ms']):.1f} ms, observation to action {float(row['obs_to_action_ms']):.1f} ms")


if __name__ == '__main__':
    main()
