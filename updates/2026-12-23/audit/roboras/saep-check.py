"""Numerical checks of RoboRAS af4e386. Pass a local source root. Run as python -IB.

Tests projection on an independent synthetic linear workspace and samples the
published calibration artifact. No hardware, simulator, generated policy or
external asset is used. Only the three listed numerical modules are loaded.
"""
from collections import Counter
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
from types import SimpleNamespace

import numpy as np
from scipy.spatial.transform import Rotation

root = Path(sys.argv[1])
dr = root / 'dr_collect'
pkg = dr / 'packages/rp121-calib1204/fast/package'
cfg_file = pkg / 'config/dr_main5_config.json'
runtime_file = pkg / 'scene/calibration/runtime_model.json'


def require(path, expected):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(f'Unexpected revision: {path.name}')
    return raw


def module(path, name, expected):
    require(path, expected)
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


cfg = json.loads(require(cfg_file, '589f84fa28ee77c238f6ad1a112154459a185512cbac1b0498ade47e6026b4e4'))
base = require(runtime_file, '601ab4d9e40f2087f1fc5933363c5b9ca6f53d854df01cc70ac00480e97e9133')
core = module(root / 'core/manifold_core.py', 'manifold_core',
              'f5944d01548b6642fe1e6bf5f0f159abbe0f789840f142db60be4c826cb34aff')
sampler = module(pkg / 'code/calib_dr16_r6.py', 'calib_dr16_r6',
                 '3372c5e11815e130f735766bc97edfe9a1e1235c97bce243ec78de5c8cdb2144')
driver = module(dr / 'mj_code/saep_dr.py', 'saep_dr',
                '2059df3ee4adbfa5933cc392038daa8afe3e4b7d5561c3a442d609ae5cdca1dd')


def projection():
    # A 49-D synthetic centered-coordinate problem. First 16 coordinates are
    # simulator knobs. No fit to the unreleased real measurements is implied.
    rng = np.random.default_rng(73)
    J = rng.normal(size=(100, 12, 49))
    J[:, :, 16:] += 0.8 * J[:, :, np.arange(33) % 16]
    weights = np.linspace(1, 3, len(J))
    mean = rng.normal(size=49)
    mat = rng.normal(size=(49, 49))
    cov = mat @ mat.T / len(mean)
    fit = core.s2r_orthogonal_equivalent_projection(list(J), list(J[:, :, :16]), mean, cov,
                                                  weights=weights, reg_eps=0.)
    # Independent stacked weighted least squares vs upstream normal equations.
    def reference(w):
        stack = (J * np.sqrt(w[:, None, None] / w.sum())).reshape(-1, 49)
        knobs = stack[:, :16]
        K = np.linalg.lstsq(knobs, stack[:, 16:], rcond=None)[0]
        return stack, np.column_stack([np.eye(16), K])

    stack, full = reference(weights)
    np.testing.assert_allclose(fit['K'], full, atol=1e-11)
    np.testing.assert_allclose(fit['theta_eff_hat'], full @ mean, atol=1e-11)
    v = full @ cov @ full.T
    np.testing.assert_allclose(fit['Sigma_eff'], v, atol=1e-11)
    E = stack - stack[:, :16] @ full
    np.testing.assert_allclose(stack[:, :16].T @ E, 0, atol=1e-11)
    assert fit['pythagorean_trace_err'] < 1e-9
    changed = reference(weights[::-1])[1]
    assert np.linalg.norm(full - changed) > 0.01
    print('Synthetic 49 -> 16: mean, covariance, orthogonality and trace checks passed')
    print('Synthetic only: relative change in K_psi under reversed pose weights',
          round(np.linalg.norm(full - changed) / np.linalg.norm(full[:, 16:]), 5))


def transform(delta):
    t = np.eye(4)
    t[:3, :3] = Rotation.from_rotvec(delta[:3]).as_matrix()
    t[:3, 3] = delta[3:6]
    return t


def runtime_probe():
    # A lightweight holder for the shipped runtime_model, not a USD session.
    original = json.loads(base)
    for group in ['G1', 'G2', 'G3', 'G4', 'G5']:
        c = sampler.CalibDR16(cfg_file, group)
        rt = SimpleNamespace(model=json.loads(base), N=np.eye(4))
        record = c.sample(142)
        entry = driver.sample(142, group, config_path=cfg_file)
        assert entry['cameras']['head_camera']['source'] == 'point_estimate'
        c.apply_model(rt, record)
        for arm, row in record['arms'].items():
            current = entry['arms'][arm]
            assert current['dynamic']['source'] == 'point_estimate'
            d, b = np.array(row['delta16']), np.array(row['b6'])
            np.testing.assert_array_equal(d, current['delta16'])
            np.testing.assert_array_equal(b, current['b6'])
            if group == 'G1':
                assert not d.any() and not b.any()
            old = original['layer_frozen']['arms'][arm]
            new = rt.model['layer_frozen']['arms'][arm]
            zero = slice(*old['layout']['zero'])
            np.testing.assert_allclose(new['x'][zero], np.array(old['x'][zero]) + d[6:10])
            np.testing.assert_allclose(new['T_link_camera'],
                                       np.array(old['T_link_camera']) @ transform(d[10:]) @ transform(b))
            np.testing.assert_allclose(rt.model['candidate_bases'][arm],
                                       transform(d[:6]) @ original['candidate_bases'][arm])
    print('Groups G1..G5: driver and geometry draws agree, runtime base/zero/mount checks passed')
    print('Bundled config: head and dynamics at point estimates')
    assert not cfg.get('dynamic') and not cfg.get('head_camera')
    # An optional path, tested with invented covariance, without changing the supplied package.
    test = {'arms': {'left': {'cov_dyn': (np.eye(30)*1e-5).tolist()}}}
    dyn = driver._sample_dynamic_arm('left', 142, test)
    assert dyn['source'] == 'posterior_coupled'
    model = SimpleNamespace(fast=np.ones(6), slow=np.ones(6), amax=np.ones(6), vmax=np.ones(6),
                            delay=np.full(6, .011))
    adjusted = driver.controller_params(model, dyn, sim_dt=.004)
    assert (adjusted['delay'] >= 0).all()
    np.testing.assert_allclose(adjusted['delay'] / .004, np.rint(adjusted['delay'] / .004))
    for name in ('fast', 'slow', 'vmax', 'amax'):
        assert (adjusted[name] > 0).all() and not np.allclose(adjusted[name], 1)
    print('Synthetic optional 30x30 dynamics: positive scales and 4 ms delay grid passed')


def samples(n=20000):
    c = sampler.CalibDR16(cfg_file, 'G5')
    draws = np.empty((2, n, 22))
    for seed in range(n):
        record = c.sample(seed)
        for i, s in enumerate(('left','right')):
            a = record['arms'][s]
            draws[i, seed, :] = a['delta16'] + a['b6']
    doubled = driver.sample(0, 'G5', gamma=2., config_path=cfg_file)
    for i, side in enumerate(('left', 'right')):
        a = cfg['groups']['G5'][side]
        diag = cfg['diagnostics'][side]
        tags = Counter(key.split('[')[0].split(':')[0] for key in diag['names_73'])
        assert (sum(tags.values()), tags['board']+tags['session'], len(diag['psi_labels'])) == (73, 24, 33)
        K, mu = np.array(diag['K']), np.array(diag['mu_psi'])
        kappa = cfg['kappa_max'][side]
        shift = np.array(a['shift'])
        cov, b = np.array(a['cov_theta']), np.array(a['cov_b'])
        np.testing.assert_allclose(K @ mu, shift, atol=1e-12)
        np.testing.assert_allclose(kappa**2 * np.array(diag['Sigma_b_hat']) + diag['Sigma_rem'], b, atol=1e-12)
        np.testing.assert_allclose(np.sqrt(cov.diagonal()) * 1000, diag['Sigma_eff_sd_x1e3'], atol=1e-9)
        pair = doubled['arms'][side]
        np.testing.assert_allclose(np.array(pair['delta16'])-shift, 2*(draws[i, 0, :16]-shift))
        np.testing.assert_array_equal(pair['b6'], draws[i, 0, 16:])
        print(side, 'workspace samples', len(diag['workspace']['samples']), 'K', K.shape, 'kappa', kappa)
        print('K mu, camera covariance, geometry SD and gamma checks passed')
        # The declared residual is not identical to subtracting the two diagnostic arrays.
        np.testing.assert_allclose(kappa**2 * np.array(diag['Sigma_b_hat']),
                                   cfg['groups']['G4'][side]['cov_b'], atol=1e-12)
        gap = np.array(diag['psi_hat']) - diag['psi_s'] - mu
        affected = Counter(key.split('[')[0] for key,g in zip(diag['psi_labels'], gap) if abs(g)>1e-10)
        old = json.loads(base)['layer_frozen']['arms'][side]
        print('non-matching psi entries', dict(affected), 'models diagnostic/runtime',
              diag['package_model'], old['model'])
        change = K @ gap
        idx = np.argmax(np.abs(change))
        print('If using psi_hat minus psi_s literally: largest shift change',
              diag['theta_labels'][idx], round(1000*change[idx],4), 'mrad or mm')
        print('shift in mrad/mm ordered base, zero J2..5, wrist', (1000*shift).round(4).tolist())
        print('G5 marginal SD in mrad/mm', (1000*np.sqrt(cov.diagonal())).round(4).tolist())
        for group in ('G2','G4','G5'):
            q = np.array(cfg['groups'][group][side]['cov_theta'])
            print(group, 'J2 SD mrad', round(1000*np.sqrt(q[6,6]),4))
        x = draws[i, :, :16]
        for label,data,C,m in [('geometry',x,cov,shift),('wrist residual',draws[i,:,16:],b,np.zeros(6))]:
            sd = np.sqrt(C.diagonal())
            err = np.max(abs((data.mean(axis=0)-m)/sd))
            diff = np.linalg.norm(np.cov(data.T)-C)/np.linalg.norm(C)
            assert err < .05 and diff < .06
            print(label, 'max standardized mean error', round(err,5), 'relative covariance error', round(diff,5))
        assert diag['theta_labels'][11:14:2] == ['cam_ry', 'cam_tx']
        rho = cov[11,13] / np.sqrt(cov[11,11]*cov[13,13])
        emp = np.corrcoef(x[:,11], x[:,13])[0,1]
        assert abs(rho-emp)<.015
        print('cam_ry vs cam_tx correlation target/draw', round(rho,5), round(emp,5))
        # A synthetic 0.5 m optical-axis lever arm. Isolate the mount block;
        # no b, hand, intrinsics, contact, visibility or policy in this metric.
        g = np.zeros(16)
        g[11], g[13] = .5, 1.
        print('Illustrative mount-only x SD (mm), joint vs independent margins',
              round(1000*np.sqrt(g@cov@g),4), round(1000*np.sqrt(g@np.diag(cov.diagonal())@g),4))
    print('G5 seed count per arm:', n)


projection()
runtime_probe()
samples()
