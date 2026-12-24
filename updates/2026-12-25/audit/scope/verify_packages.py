"""Check the local V1.0 archives against mcps.json and their internal source lists."""
import csv
from hashlib import sha256
import json
from pathlib import Path
import sys
from zipfile import ZipFile


def audit(root):
    releases = json.loads((root / 'mcps.json').read_text())
    if len(releases) != 8 or len({r['id'] for r in releases}) != 8:
        raise ValueError('Expected eight distinct environments in the V1.0 index')
    for info in releases:
        name = info['id']
        path = root / (name + '.zip')
        if sha256(path.read_bytes()).hexdigest() != info['sha256']:
            raise ValueError(f'Archive digest mismatch for {name}')
        with ZipFile(path) as archive:
            manifest, = [p for p in archive.namelist() if p.endswith('/VALIDATION.json')]
            meta = json.loads(archive.read(manifest))
            if (meta['platform'], meta['release_label']) != (name, info['version']):
                raise ValueError(f'Unexpected package name or version for {name}')
            src = manifest.removesuffix('VALIDATION.json') + 'src/'
            for rel, digest in meta['python_source_sha256'].items():
                if sha256(archive.read(src + rel)).hexdigest() != digest:
                    raise ValueError(f'Source digest mismatch for {name} {rel}')
            # These are the publisher's check results, separate from the hash checks.
            review = meta['current_review']
            yield [
                name, meta['date_local'], len(meta['python_source_sha256']),
                review['transport']['tools'], review['required_capability_matches'],
                review['requirement_profiles_checked'], int(review['native_simulator_exercised']),
                int(review['complete_skill_episode_rerun']), int(review['external_perception_inference_tested']),
                int(review['fresh_host_installation_tested']), info['sha256'],
                'https://robot-opensauce.com' + info['archive'],
            ]


if __name__ == '__main__':
    stream = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    stream.writerow(('environment review_date verified_source_files tools matched profiles '
                     'native_simulator_exercised complete_skill_episode_rerun '
                     'external_perception_inference_tested fresh_host_installation_tested sha256 url').split())
    stream.writerows(audit(Path(sys.argv[1])))
