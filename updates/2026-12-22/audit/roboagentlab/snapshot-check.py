"""Run a contact replay against a pinned local RoboAgentLab checkout. No task or policy."""
import hashlib
import importlib.util
from pathlib import Path
import sys

import mujoco as mj
import numpy as np

path = Path(sys.argv[1]) / 'services/pi_embodied_services/utils/sim_snapshot.py'
assert hashlib.sha256(path.read_bytes()).hexdigest() == '242b1e0ee20aed30e5439ad65d977e498615ce1fb2a899468d487aa635d7e1e6'
spec = importlib.util.spec_from_file_location('sim_snapshot', path)
snap = importlib.util.module_from_spec(spec)
spec.loader.exec_module(snap)

xml = """<mujoco>
  <option timestep="0.002"/>
  <default><geom friction=".25 .005 .0001"/></default>
  <worldbody>
    <geom type="plane" size="2 2 .1"/>
    <body pos="0 0 .08">
      <joint type="slide" axis="1 0 0"/>
      <joint type="slide" axis="0 0 1"/>
      <geom type="box" size=".04 .04 .04" mass="1"/>
    </body>
  </worldbody>
</mujoco>"""


def trial(force):
    model = mj.MjModel.from_xml_string(xml)
    data = mj.MjData(model)
    mj.mj_step(model, data, nstep=200)
    assert data.ncon
    state = snap.take_mujoco(model, data)
    fixture = snap.take_model(model)

    def branch(push):
        snap.put_model(model, fixture)
        snap.put_mujoco(model, data, state)
        data.xfrc_applied[1, 0] = push
        trace = []
        for _ in range(100):
            mj.mj_step(model, data)
            trace.append(np.r_[data.time, data.qpos, data.qvel, data.xpos.ravel(), data.ncon])
        return np.stack(trace)

    right, left, replay = branch(force), branch(-force), branch(force)
    assert right[-1, 1] > 0 > left[-1, 1]
    np.testing.assert_array_equal(right, replay)
    # Friction is a different fixture, outside the snapshot contract.
    model.geom_friction[:, 0] = .75
    drift = branch(force)
    assert not np.allclose(right[:, 1], drift[:, 1])
    print(f'{force} N | final x [m] {right[-1,1]:.6f} {left[-1,1]:.6f} {replay[-1,1]:.6f}'
          f' | max abs replay delta {np.max(np.abs(replay-right)):.2g}'
          f' | changed friction x [m] {drift[-1,1]:.6f}')


print('MuJoCo', mj.__version__, 'NumPy', np.__version__)
for amplitude in (4, 6, 8, 10):
    trial(amplitude)
