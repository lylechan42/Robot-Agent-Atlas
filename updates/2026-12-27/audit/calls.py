"""Recount public robot trial CSVs with Python 3.11. Pass their directory as argv[1]."""
from collections import Counter, defaultdict
import csv
from pathlib import Path
from statistics import median
import sys


def records(folder, filename):
    with (folder / filename).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def flips(first, second):
    assert first.keys() == second.keys()
    print("  gains", sum(second[k] and not first[k] for k in first),
          "losses", sum(first[k] and not second[k] for k in first))


def pickups(folder):
    histories = []
    for experiment in ('six-003', 'memory-001', 'lift-six-001', 'grasp-six-001'):
        rows = records(folder, f'duplex-robot-harness-baseline_evidence_{experiment}_episodes.csv')
        assert len(rows) == 6
        passed = {(int(r["layout"]), r["target"]): r["passed"] == 'True' for r in rows}
        assert {k[0] for k in passed} == set(range(6))
        assert all((float(r["lift_mm"]) >= 100) == (r["passed"] == 'True') for r in rows)
        print(experiment, sum(passed.values()), "of 6. Median time including failures",
              round(median(float(r.get("wall_s") or r["seconds"]) for r in rows), 3))
        if histories:
            flips(histories[-1], passed)
        histories.append(passed)
    print('Direct to full')
    flips(histories[0], histories[-1])
    print('Commands on successful full trials',
          [int(r['policy_actions']) for r in rows if r['passed'] == 'True'])
    print('Full failure, grasps requested, started, observation timeouts',
          [(r['target'], r['grasp_commands'], r['started_grasps'], r['observation_timeouts'])
           for r in rows if r['passed'] != 'True'])


def goals(folder):
    trials = defaultdict(dict)
    records_csv = records(folder, 'Goal4Manip-results_r2_5ep_episodes.csv')
    assert len(records_csv) == 4800
    for row in records_csv:
        cell = trials[row['model'], row['epoch'], row['experiment']]
        key = row['task'], int(row['layout_id'])
        assert key not in cell and row['success'] in ('0', '1')
        cell[key] = int(row['success'])
    assert len(trials) == 24
    for cell in trials.values():
        assert len(cell) == 200 and len(set(task for task, _ in cell)) == 10
        assert set(Counter(task for task, _ in cell).values()) == {20}
    points = records(folder, 'checkpoints.csv')
    for model in ('pi05', 'openwam'):
        successes = {}
        for row in points:
            if row['model'] != model or row['epoch'] != '5' or row['tasks_complete'] != '10':
                continue
            cell = trials[model, '5', row['experiment']]
            counts = Counter(task for (task, key), ok in cell.items() if ok)
            successes[row['experiment']] = cell
            print(model, row['experiment'], 'loss', row['action_loss'], 'total', sum(counts.values()),
                  'of 200, tasks with any success', len(counts), 'top two', counts.most_common(2))
        assert len(successes) == 4
        print("Final to subtask on matched task and layout IDs")
        flips(successes['exp14_r2final'], successes['exp12_r2subtask'])


if __name__ == '__main__':
    inputs = Path(sys.argv[1])
    pickups(inputs)
    goals(inputs)
