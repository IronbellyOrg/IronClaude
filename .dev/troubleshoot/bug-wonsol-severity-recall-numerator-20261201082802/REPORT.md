---
status: partial
tier_reached: 1
confidence: 0.9
generated: 2026-12-01T08:30:00Z
---

# Troubleshoot report: issue 890, blocking recall numerator and unrebuildable joint report

## Run limits (read first)
- Tier 1 only, run inline by the orchestrator. The documentation-grounding branches, the diagnosability audit, the separate confidence-calibrator agent and the separate evidence-validator agent were NOT spawned. Citations below were checked by re-reading the files in this session. Status is therefore `partial`, not `success`.
- Codegraph and Augment were not used (unavailable per the issue analysis); Read/Grep only.

## Summary
Both defects in the issue are real and current. The severity script and the joint report divide the count of defects covered by panel-blocking findings by the answer key's blocking count, without checking that the covered defects are blocking in the answer key. Separately, six stronger-panel input sets plus a narrative report and a lens file are absent on disk.

## Diagnosis
1. Numerator defect (observed, reproduced). `analyze_s.py:45` sets `blk=len(s["gt_covered_blocking"])` and `analyze_s.py:64` divides it by `n_blk` (built at `analyze_s.py:27` as a count only). `joint_report.py:97` and `joint_report.py:147` do the same, with `n_blk` from `joint_report.py:43`. A covered defect that the answer key does not mark blocking therefore raises recall.
2. Reproduction (read-only, `/tmp/890-recall-check.py`, committed scores and answer keys): arm S 10 runs, current 0.1167, corrected 0.0583; arm Z0 10 runs, current 0.075, corrected 0.025; 5 covered IDs on blocking documents are not blocking in the answer key. Answer key blocking sets: HO-2 = GT1..GT4, HO-3 = GT1..GT6, HX-1 and HX-3 = none (excluded from the mean).
3. Gates G1 to G4 read wrong-blocker counts, matched rows, found fraction and timing; none reads `blocking_fraction`. The correction does not change G1/G2/G4 pass, G3 fail or non-adoption.
4. Missing inputs. `run-joint.sh` needs `scoring-stronger`, `-sole2`, `-wonder1`, `-sonsol`, `-wonsol`, `-emsol2` and the matching `runs-stronger*` and `runs-stronger*-invalid` folders under `20261114-recipe-ledger/`. A bounded search of /home/coder, /tmp, /mnt, /srv, /opt (names `scoring-stronger*`, `runs-stronger*`, `EXPERIMENT-REPORT.md`, `lenses-wonsol.json`) and of the Claude session logs under `~/.claude/projects` (text `scoring-stronger-wonsol`) found nothing. Permanent loss is NOT established: other machines, backups and the owner's own copies were not searched.

## Proposed fix (plan route; nothing applied by hand)
- Add per-document blocking-ID sets and count `set(covered) & blocking_ids` in `analyze_s.py` and `joint_report.py`; keep every other measure, the zero-blocker exclusion and the bootstrap settings.
- Add a mixed blocking/non-blocking regression test for both (extend `tests/test_joint_report.py`; add one for the severity script).
- Do NOT rewrite `results/metrics.json`, `results/report.md`, `RESULTS.md` or levers `REPORT.md` figures until the owner approves; record old and new values and the open approval in the result file.
- Document in `run-joint.sh` the six required source sets and that the joint report is not rebuildable from the repository today; do not call the inputs permanently lost.

## Risk and rollback
Low. Two archived analysis scripts and one test file; revert by `git revert`. Production panel files stay untouched.

## Next steps
- Run `/sc:workflow` plan (below), then the user runs `/sc:implement` on it.
- Owner decision pending: approve restating the archived severity figures (S 0.117 to 0.058, Z0 0.075 to 0.025).
- Owner decision pending: ask whoever ran the stronger-panel test for copies of the six input sets.

## Grounding gaps
Documentation grounding and diagnosability audit skipped (inline Tier 1). Independent calibration and validation agents not spawned.
