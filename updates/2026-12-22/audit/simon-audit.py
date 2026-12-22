"""Read outcome metadata from the SIMON authors' fixed public project page.

No JavaScript execution, motion replay, human relabeling or model inference.
The online-learning task counts below use the site's own selected units.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
from urllib.request import urlopen


def sessions(local):
    manifest = Path(__file__).with_name('simon-inputs.tsv')
    with manifest.open(encoding='utf-8', newline='') as stream:
        for row in csv.DictReader(stream, delimiter='\t'):
            if local:
                buf = (local / row['file']).read_bytes()
            else:
                with urlopen(row['url'], timeout=45) as response:
                    buf = response.read()
            if hashlib.sha256(buf).hexdigest() != row['sha256']:
                raise ValueError(f"Unexpected input digest for {row['file']}")
            text = buf.decode('utf-8')
            name = re.search(r'"tag": "([^"]+)"', text)[1]
            summary = json.JSONDecoder().raw_decode(text.split('"summary": ', 1)[1])[0]
            # Scripts contain non-JSON motion code. Parse only the trial delimiters,
            # public scoring labels and object estimates without importing the scripts.
            trials = re.split(r'"id": "t\d+", "n": \d+, ', text)[1:]
            yield name, summary, trials


def recount(local):
    poses = {}
    for name, summary, trials in sessions(local):
        counted, wins, operator = 0, 0, []
        for i, trial in enumerate(trials, start=1):
            votes = list(re.finditer(r'"success": (true|false), "by": "([^"]+)"', trial))
            if len(votes) != 1:
                raise ValueError(f'Ambiguous outcome for {name} trial {i}')
            vote = votes[0]
            flags = trial[vote.end():vote.end()+520]
            if name in ('with_prior', 'without_prior'):
                objects = json.JSONDecoder().raw_decode(trial.split('"objects": ', 1)[1])[0]
                poses.setdefault(name, []).append((objects['soda'], objects['tray']))
            elif name == 'fridge':
                # Table IV scores fetch separately from door opening.
                if re.search(r'"stage": "([^"]+)"', flags)[1] != 'full':
                    continue
            elif re.search(r'"partial": (true|false)', flags)[1] == 'true':
                continue
            counted += 1
            if vote[1] == 'true':
                wins += 1
                if vote[2] == 'operator':
                    operator.append(i)
        if (wins, counted) != (summary['success'], summary['layouts']):
            raise ValueError(f'Counts disagree with site for {name}')
        print(f'{name}: {wins}/{counted}, {len(trials)} listed trials incl. other stages, operator credits {operator}')
        if name in ('with_prior', 'without_prior'):
            print('  excluding operator credits', wins - len(operator), 'of', counted)
            print('  input tokens per credited success', round(summary['tokens_total']/wins))
    a, b = poses['with_prior'], poses['without_prior']
    if len(a) != len(b):
        raise ValueError('Different trial counts')
    print('Same recorded can and tray coordinates at equal trial index', sum(x == y for x, y in zip(a, b)), 'of', len(a))
    print('Pose estimates cannot establish exact physical initial-state matching.')
    print('Table IV uses ten slots per task. Book has nine full attempts. Flower adds an unfilmed tenth attempt. See Appendix H.')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--local', type=Path, help='directory with inputs named as in simon-inputs.tsv')
    recount(p.parse_args().local)
