"""Build the two offline reading copies and review exports, or check for drift."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from catalog import DATA, ROOT, snapshots
from graph.verify_release import check
from render_graph import build
from review import write_lists


def export(check_only):
    snapshot = snapshots()[-1]
    with TemporaryDirectory() as path:
        preview = Path(path)
        audit = build(snapshot, preview)
        check(preview, snapshot, DATA)
        write_lists(preview, snapshot, DATA/'decisions.tsv', audit)
        stale = []
        for src in sorted(preview.iterdir()):
            target = (ROOT if src.suffix == '.html' else DATA) / src.name
            if target.exists() and target.read_bytes() == src.read_bytes():
                continue
            if check_only:
                stale.append(str(target.relative_to(ROOT)))
            else:
                target.write_bytes(src.read_bytes())
                print('Updated', target.relative_to(ROOT))
        if stale:
            raise ValueError('Run python3 scripts/build.py to refresh ' + ', '.join(stale))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Verify tracked files without modifying them.')
    args = parser.parse_args()
    try:
        export(args.check)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
