"""Run only the reviewed, digest-pinned _bucket_stats function from each revision."""
import ast
from hashlib import sha256
from pathlib import Path
import sys
from typing import Any


def summary(root, revision, digest):
    raw = (root / (revision + '-metrics.py')).read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError('Input does not match the inspected metrics.py')
    f, = [n for n in ast.parse(raw).body if isinstance(n, ast.FunctionDef) and n.name == '_bucket_stats']
    env = {'__builtins__': {fn.__name__: fn for fn in (list, dict, str, float, len, sum)}, 'Any': Any}
    exec(compile(ast.Module(body=[f], type_ignores=[]), 'metrics.py', 'exec'), env)
    return env['_bucket_stats']


def check(root):
    before = summary(root, '07d7b560', 'bf438b50c12c75cf027cef47980cce34ab9e4af78b51ca8084c699e0936020e0')
    after = summary(root, '3e8ffcc2', 'a1a6f9ea44d304d45aed252407b5dbcd0a0f30331de5d7d42110712095354d1e')
    rows = [{'status':'complete', 'success': bool(i), 'instruction_following_score': i} for i in [0,100]]
    mixed = rows + [{'status':'complete', 'success':False}, {'status':'pending'}]
    for case in [rows, mixed]:
        a,b = before(case), after(case)
        print('Synthetic rows',len(case), 'before',a, 'after',b)
        assert a['if_score'] == 5000 and b['if_score'] == 50 and b['if_count'] == 2
        assert a | {'if_score':50} == b
    for f in ('selection.json','runner.py','instruction_components.py'):
        a,b = [(root / (s + '-' + f)).read_bytes() for s in ('07d7b560','3e8ffcc2')]
        assert a == b
        print(f,'unchanged',sha256(a).hexdigest())


if __name__ == '__main__':
    check(Path(sys.argv[1]))
