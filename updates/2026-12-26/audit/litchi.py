"""Count registered LitchiSim demo names in a pinned, recursive GitHub tree. No simulation is run."""
from pathlib import PurePosixPath, Path
import json
import sys

tree = json.loads(Path(sys.argv[1]).read_text())
assert tree['sha'] == '8a1ebfb2f9700fc3b281536a64f3bebf31aad751' and not tree['truncated']
paths = set()
for item in tree['tree']:
    p = PurePosixPath(item['path'])
    if item['type'] != 'blob' or p.parts[:2] != ('LitchiSim', 'demos'):
        continue
    if len(p.parts) in (4, 5) and p.name in ('run.py', 'scene.py'):
        directory = p.parent.relative_to('LitchiSim/demos')
        if all(not part.startswith(('.', '_')) for part in directory.parts):
            paths.add(str(directory))
print('Candidate directories', len(paths))
skip = {'industrial/wrap_and_solder_wire_leads', 'special/ego_workbench'}
print('Registry exclusions found', sorted(skip & paths))
paths -= skip
assert len({PurePosixPath(p).name for p in paths}) == len(paths)
print('Distinct registry names', len(paths))
