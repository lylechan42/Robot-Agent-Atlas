"""RoboRAS v2, Tables 2–3 plus two independent synthetic checks of the public core.

Usage: python3 -IB covariance-audit.py 2612.12589v2.html core/manifold_core.py
Dependencies: lxml, NumPy, SciPy, opencv-python. No robot SDK, devices or original captures.
Only the standalone math module at af4e386d1d536855fa72247562b06811b9031a9d is imported.
"""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import re
import sys

from lxml import html
import numpy as np
from scipy.stats import chi2


def verify(path, expected):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != expected:
        raise ValueError(f'Unexpected version: {path.name}')
    return raw


def paper_tables(path):
    raw = verify(path, '2c1a33e600e6dc9d3cf6b70932a784181af5afd9f886bf66cc80322e672d8093')
    doc = html.fromstring(raw, parser=html.HTMLParser(encoding='utf-8'))
    for node in doc.xpath('//annotation'):
        node.drop_tree()  # suppress duplicate TeX, retaining the visible MathML

    def rows(table):
        for row in doc.get_element_by_id(table).xpath('.//tr')[-4:]:
            yield [' '.join(c.text_content().split()) for c in row.xpath('./td|./th')]

    def count(n, label):
        # Infer a numerator only if a single integer matches to the displayed precision.
        hits = [k for k in range(n + 1) if f'{100*k/n:.1f}%' == label]
        if len(hits) != 1:
            raise ValueError(f'Ambiguous percentage {label} out of {n}')
        return hits[0]

    print('Table 2, nominal 90% coverage. Implied counts given the denominators and one-decimal rounding.')
    independent, adjusted, total = 0, 0, 0
    for name, naive, _, calibrated, _ in rows('S4.T2.5'):
        n = int(re.search(r'\((\d+)', name).group(1))
        low, high = count(n, naive), count(n, calibrated)
        print(f'{name}: {low}/{n} -> {high}/{n}')
        independent += low
        adjusted += high
        total += n
    print(f'Pooled: {independent}/{total} ({100*independent/total:.3f}%) -> '
          f'{adjusted}/{total} ({100*adjusted/total:.3f}%)')
    print('Pooling mixes platforms and measurements. No original case-level outcomes were used.')
    print('Table 3, relative decrease vs direct truncation from displayed entries (position, orientation)')
    for name, variance, before, after in rows('S4.T3.5'):
        a, b = map(float, before.split('/'))
        c, d = map(float, after.split('/'))
        print(f'{name}: {100*(1-c/a):.1f}% {100*(1-d/b):.1f}%, captured variance {variance}')


def centered(n, variance):
    # Construct n six-dimensional centered examples of sample covariance variance*I.
    eye = np.eye(n, 6)
    q, _ = np.linalg.qr(eye - eye.mean(axis=0))
    return np.sqrt((n - 1) * variance) * q


def check_pose_groups(core, n, reps):
    # Unit pose covariance and unit measurement variance. One pose contains
    # reps measurements of each of six coordinates. No camera geometry implied.
    # The fitted per-pose correction has sample covariance (1 + 1/reps)*I.
    j = np.tile(np.eye(6), (reps, 1))
    residuals = [j @ x for x in centered(n, 1 + 1/reps)]
    result = core.compute_godambe_covariance(
        [j]*n, [j]*n, residuals, [1.0]*n, [1.0]*n, np.zeros((6, 6)), ['cam']*n
    )
    np.testing.assert_allclose(result['Sigma_b']['cam'], np.eye(6), atol=1e-10)
    # Variance of a grand mean of independent noise plus a shared offset per pose.
    predicted = 1/n + 1/(n*reps)
    np.testing.assert_allclose(result['V_godambe'], predicted*np.eye(6), atol=1e-10)
    np.testing.assert_allclose(result['V_laplace'], np.eye(6)/(n*reps), atol=1e-10)
    print(f'{n} x {reps}: {result["V_laplace"][0,0]:.6f} vs {result["V_godambe"][0,0]:.6f}')


def check_holdout(core):
    n = 32
    # For G=I the nuisance fit projects out a shared six-axis translation in
    # residual space. The scale statistic then has an explicit solution.
    eye = np.eye(6)
    sensor_var = 1/64
    errors = centered(n, 4 + sensor_var)
    dof = 6*n - 6
    expected = np.sqrt((errors**2).sum() / chi2.ppf(0.05, dof) - sensor_var)

    def projected_bound(shift):
        report = core.evaluate_holdout_calibration(
            [eye]*n, errors + shift, [sensor_var*eye]*n, 0.1*eye, eye, seed=7
        )
        return report['kappa_chi2_max']

    baseline, shifted = projected_bound(0.), projected_bound(np.arange(6)*0.25)
    assert baseline == shifted == round(expected, 4)
    print('Projected upper scale, shift 0 vs shared shift:', baseline, shifted)


if __name__ == '__main__':
    report, source = map(Path, sys.argv[1:])
    paper_tables(report)
    verify(source, 'f5944d01548b6642fe1e6bf5f0f159abbe0f789840f142db60be4c826cb34aff')
    spec = spec_from_file_location('checked_math_core', source)
    core = module_from_spec(spec)
    spec.loader.exec_module(core)
    print('Synthetic linear model only. Independent poses x repeats per axis: '
          'variance assuming independence vs pose-aware variance')
    for n, reps in [(12, 4), (12, 64), (192, 4)]:
        check_pose_groups(core, n, reps)
    check_holdout(core)
