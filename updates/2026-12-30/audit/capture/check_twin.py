"""Read the five ForceTwin asset contracts and evaluate their joint callbacks.

Run on timengelbracht/forcetwin-assets at revision
3fbeaf1842ada03bc2d388cb4592feb058a77f6c using Python with NumPy.
This test does not run a simulation or verify the paper's physical results.
"""
import json
from pathlib import Path
import re
import sys

import numpy as np

root = Path(sys.argv[1])
sys.path.insert(0, str(root))
from forcetwin_mechanism import Mechanism

manifest = json.loads((root / "manifest.json").read_text())
assert set(manifest) == {"drawer", "oven", "sliding_door", "metal_door", "wood_door"}
print("asset kind inertia friction viscous midpoint passive_effort_at_rest units")
for key, meta in sorted(manifest.items()):
    folder = root / "objects" / key
    stage = (folder / (key + ".usda")).read_text()
    sidecar = key + ".mechanism.json"
    assert f'forcetwin:mechanism_sidecar = "{sidecar}"' in stage
    assert 'forcetwin:mechanism_mode = "runtime"' in stage
    model = Mechanism.load(folder / sidecar)
    assert model.kind == meta["kind"]
    for param in ("inertia", "friction", "viscous"):
        field = re.search(r"double forcetwin:" + param + r" = (\S+)", stage)
        assert float(field.group(1)) == getattr(model, param) == meta[param]
    q = np.repeat(np.linspace(meta["q_lower"], meta["q_upper"], 3), 3)
    v = np.tile([-0.25, 0.0, 0.25], 3)
    passive = model.joint_effort(q, v)
    assert np.isfinite(passive).all()
    # Positive and negative velocities exercise both learned damping branches.
    residual = model.inverse_dynamics(q, v, 0.5) + passive
    base = model.friction * np.sign(v) + model.viscous * v + 0.5 * model.inertia
    np.testing.assert_allclose(residual, base, atol=1e-9, rtol=0)
    units = "rad,Nm" if model.kind == "revolute" else "m,N"
    print(key, model.kind, *(f"{x:.6g}" for x in
          (model.inertia, model.friction, model.viscous, q[4], passive[4])), units)
