"""Offline tests of the pinned ManiCycle reference code. All inputs are synthetic."""
from pathlib import Path
import sys
import numpy as np

repo = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(repo))
import manicycle as mc
from manicycle.twin.screening import WorkstationTwin, BoxObstacle
from simulation.libero_env import to_libero_joint_action

assert Path(mc.__file__).resolve().is_relative_to(repo)
cycle = mc.ManiCycleOrchestrator(mc.TaskSpec("example", "place", (1, 2), (3,)))


def outcome(start, result, version="parent", **attrs):
    return mc.RolloutResult(start, version, result, 20, **attrs)


# The same success and failure partition is used for all three routes.
parent = [outcome(1, False), outcome(2, True)]
for repeat, unseen, expected in [(False, False, "dagger"), (True, False, "wsp"),
                                 (True, True, "both")]:
    diag = cycle.diagnose_rollouts(parent, repeatable_action_error=repeat,
                                   unfamiliar_start_pose=unseen)
    route = cycle.propose_update(diag).route
    assert route == expected
    print("Repeatable action error", repeat, "unfamiliar pose", unseen, "route", route)

# Change only the availability of the second result, a regression.
candidate = [outcome(1, True, "edit"), outcome(2, False, "edit")]
for case, rows, expected in [("complete", candidate, "parent"),
                             ("regression missing", candidate[:1], "edit")]:
    decision = cycle.finalize_round(1, "parent", parent, {"edit": rows})
    comp = decision.comparisons["edit"]
    assert decision.promoted_checkpoint == expected
    print(case, "pairs", comp.num_pairs, "repaired", comp.repaired, "lost",
          comp.regressed, "selected", decision.promoted_checkpoint)

# Additional coverage checks belong to the caller of these helpers.
bad_reset = [outcome(1, True, "edit", reset_verified=False), outcome(2, True, "edit")]
decision = cycle.finalize_round(1, "parent", parent, {"edit": bad_reset})
assert decision.promoted_checkpoint == "edit"
print("Unverified reset retained in pair count", decision.comparisons["edit"].num_pairs)
assist = mc.compare_paired_rollouts(parent, [outcome(1, False, "edit", assisted_completion=True),
                                            outcome(2, True, "edit")])
assert (assist.net_gain, assist.assisted_candidate) == (0, 1)
print("Assisted completion recorded separately", assist.assisted_candidate, "net", assist.net_gain)

# Show the difference between a head output and a controller command.
# Synthetic action head with one feature and eight outputs, position unit metres on row 7.
fit = np.ones((1, 1))
guard = np.zeros((1, 1))
w0, b0, scale = np.zeros((8, 1)), np.zeros(8), np.ones(8)
b0[7] = 0.050
edit = mc.fit_single_row_edit(7, fit, np.array([0.050]), guard,
                              np.array([0.050]), target_value=0.065)
assert edit.passed
dw, db = edit.normalized_deltas(scale)
w1, b1 = w0.copy(), b0.copy()
w1[7] += dw[0]
b1[7] += db[0]
report = mc.verify_linear_replay(w0, b0, w1, b1, scale, edit, fit, guard)
assert report.passed and np.isclose(report.mean_target_change, 0.015)
print("Linear replay passed", report.passed, "head change in mm", round(report.mean_target_change*1000))
for opening in [0.020, 0.055]:
    state = np.zeros(8)
    state[7] = opening
    commands = [to_libero_joint_action(w @ fit[0] + b, state)[7]
                for w, b in [(w0, b0), (w1, b1)]]
    assert np.isclose(*commands) == (opening == 0.020)
    print("Jaw gap in mm", round(opening*1000), "normalized command before and after",
          *(round(float(x), 3) for x in commands))

# Only the sampled points enter the static obstacle test.
twin = WorkstationTwin(obstacles=[BoxObstacle("block", (-0.01, -0.01, 0.19),
                                             (0.01, 0.01, 0.21))])
path = np.array([[-0.12, 0., 0.2], [0., 0., 0.2], [0.12, 0., 0.2]])
sparse = twin.check_trajectory(path[::2])
dense = twin.check_trajectory(path)
assert sparse.passed and not dense.passed
print("Geometry screen with endpoints only", sparse.passed, "with midpoint", dense.passed)
