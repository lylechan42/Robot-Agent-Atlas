// Synthetic outcomes passed through the real report writer and memory gate. No robot jobs.
import assert from 'node:assert/strict';
import { mkdtempSync, mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const root = join(process.argv[2], 'packages/embodied/src/infra');
const load = (name) => import(pathToFileURL(join(root, name + '.ts')));
const { makeArtifact, writeArtifact } = await load('records');
const { buildReport, reportRecord } = await load('eval-report');
const { propose, decide, current, readRevision } = await load('gate');
const { loadSuites } = await load('modules/suites');
const suites = loadSuites();
const store = mkdtempSync(join(process.argv[3], 'gate-'));

function check(label, before, after, expected, override = {}, useSeedInPath = true) {
    const [parent, candidate] = [0, 1].map(index => {
        const a = makeArtifact('memory', { label, index }, { pipeline: 'evo/memory' });
        writeArtifact(store, a);
        return a;
    });
    const gate = { type: 'parent_vs_candidate', suite: 'libero',
                   regressions_suite: 'libero-pro', episodes: 2, threshold: 0.5 };
    const revision = propose(store, { kind: 'memory', parent: parent.id,
        candidate: candidate.id, gate }, { suites: suites.map(s => s.id) });

    function report(a, regression, outcomes) {
        const out = mkdtempSync(join(store, 'results-'));
        const suite = regression ? 'libero_spatial_swap' : 'libero_spatial';
        for (const [task, status] of outcomes.entries()) {
            const row = { robot: 'libero', suite, task, seed: 0, status, claimed: 'success',
                terminated: true, model: 'demo-a', planner: 'model', params: { 'max-turns': '30' },
                modules: ['mem/history', 'env/libero', 'act/tools'],
                context_version: { git_commit: 'fixture', git_dirty: false, memory_digest: a.digest },
                ...(!regression && a === candidate ? override : {}) };
            const dir = join(out, suite + '_t' + task + '_s' + (useSeedInPath ? row.seed : 0));
            mkdirSync(dir);
            writeFileSync(join(dir, 'result.json'), JSON.stringify(row));
        }
        const spec = suites.find(s => s.id === (regression ? 'libero-pro' : 'libero'));
        const record = reportRecord(out, buildReport(out, spec), [a.id]);
        writeArtifact(store, record);
        return record.id;
    }
    const evidence = [report(parent, false, [ok, fail]), report(candidate, false, [ok, ok]),
                      report(parent, true, before), report(candidate, true, after)];
    if (expected instanceof RegExp) {
        assert.throws(() => decide(store, revision.id, evidence), expected);
        assert.equal(readRevision(store, revision.id).decision, 'pending');
        console.log(label, 'pending', expected.source);
    } else {
        const verdict = decide(store, revision.id, evidence);
        assert.equal(verdict.decision, expected);
        assert.equal(current(store, 'memory', parent.id).head === candidate.id, expected === 'accepted');
        console.log(label, verdict.decision, verdict.reason);
    }
}

const ok = 'success', fail = 'failure';
console.log('Node', process.version, 'synthetic results only');
check('Preserved', [ok, fail], [ok, fail], 'accepted');
check('Swapped', [ok, fail], [fail, ok], 'accepted');
check('Lost', [ok, ok], [fail, ok], 'rejected');
check('Other seeds', [ok, ok], [ok, ok], /different episodes/, { seed: 1 });
check('Other model', [ok, ok], [ok, ok], /different compositions/, { model: 'demo-b' });
check('Incomplete', [ok, ok], ['env_error', ok], /invalid episodes.*env_error/);
check('Same cell paths, changed seed field', [ok, ok], [ok, ok], 'accepted', { seed: 1 }, false);
