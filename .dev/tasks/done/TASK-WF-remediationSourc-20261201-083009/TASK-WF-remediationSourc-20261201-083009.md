---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261201-083009
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Correct the blocking-recall numerator and document the missing joint-report inputs (issue 890)

Source: ./source.md
Goal: Blocking recall counts only covered defects that the answer key marks blocking, in both archived analysis scripts, with regression tests; the missing stronger-panel inputs are documented without claiming they are lost or rebuilt; archived figures stay unchanged.

## Constraints

- All paths are under `.dev/eval-workspaces/tasklist-review-panel/` unless stated otherwise.
- Do not edit `20261116-severity-test/results/metrics.json`, `20261116-severity-test/results/report.md`, `20261116-severity-test/RESULTS.md`, `20261116-levers-report/REPORT.md` or `20261116-levers-report/metrics.json`: restating archived figures needs the owner's approval, which is not yet given.
- Do not change `src/superclaude/cli/review/data/review-default.json` or `review-panel.wonsol.json`.
- Change only the blocking-recall numerator. Found fraction, matched rows, wrong blockers, timing, bootstrap settings and the exclusion of documents with no blocking defects keep their present behaviour.
- Never write that the joint report was rebuilt, and never write that the missing inputs are permanently lost; the correct wording is that they are absent from the repository and loss is not established.
- Run Python through UV only (`uv run ...`).

## Phase 1: Correct the joint report

## Task 1: Count only answer-key blocking defects in joint_report.py

In `20261116-levers-report/joint_report.py`, next to the loop that builds `n_items` and `n_blk` (lines 38-43), also keep a per-document set of ground-truth item IDs whose `blocking_in_implement` is true (for example `blk_ids[d.name]`). In `collect()` (line 97), set `blk` to the size of the intersection of `set(s["gt_covered_blocking"])` with `blk_ids[doc]` instead of `len(s["gt_covered_blocking"])`. Leave `agg()` (line 147) and every other field unchanged, so a document with no blocking defects is still left out of `blocking_found_fraction`.

Acceptance criteria:
- A covered ID that is not blocking in the answer key, an unknown ID and a repeated ID add nothing to `blk`.
- `agg()` output keys and every non-recall value are unchanged for the same inputs.
- The three existing tests in `20261116-levers-report/tests/test_joint_report.py` still pass.

## Task 2: Add a mixed blocking and non-blocking test for joint_report.py

Depends on: Task 1

In `20261116-levers-report/tests/test_joint_report.py`, add a test that builds a small answer key where some IDs are blocking and some are not (the existing `make()` marks GT1 to GT3 blocking, GT4 to GT10 not), writes score files whose `gt_covered_blocking` mixes blocking IDs, a non-blocking ID, an unknown ID and a repeated ID, runs `joint_report.py` through the existing `run()` helper, and asserts `blocking_found_fraction` in `m["views"]["as_run"]` equals the hand-computed intersection value. Include a second document with no blocking defects and assert it does not change the value. Keep the three existing tests as they are.

Acceptance criteria:
- `uv run pytest .dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/tests/test_joint_report.py` passes with four tests.
- The new test fails when Task 1's change is reverted (the old numerator gives a larger value).

## Phase 2: Correct the severity analysis

## Task 3: Count only answer-key blocking defects in analyze_s.py

In `20261116-severity-test/analyze_s.py`, next to the loop at lines 22-27, also keep a per-document set of blocking item IDs. In the run record at line 45, set `blk` to the size of the intersection of `set(s["gt_covered_blocking"])` with that document's blocking-ID set. Leave `agg()` (lines 59-68), the gates (lines 78-87) and the report writer unchanged.

Acceptance criteria:
- On the committed data (`--scoring results/scoring --runs results/runs --gt ../20261114-recipe-ledger/holdout-gt`, written to a temporary output directory, not to `results/`), `blocking_fraction` is 0.058 for S and 0.025 for Z0 (rounded to three places); the old values were 0.117 and 0.075.
- Gates G1, G2 and G4 still pass, G3 still fails, and the decision text still reads `DO NOT ADOPT: failed G3 found fraction`, the same as in the archived `results/metrics.json`.
- `results/metrics.json`, `results/report.md` and `RESULTS.md` are not modified.

## Task 4: Add a regression test for analyze_s.py

Depends on: Task 3

Create `20261116-severity-test/tests/test_analyze_s.py`. Following the style of `20261116-levers-report/tests/test_joint_report.py` (a `make()` fixture builder, `subprocess.run([sys.executable, "-I", ...])`, invented data only), build a temporary answer key, `scoring/labels.tsv` with `first` rows, `score.json` files and `runs/` folders for arms `z0` and `s` (run names like `sev1-z0-D1-r1`, `sev1-s-D1-r1`) over one document with blocking defects and one without. Assert that `blocking_fraction` in the written `metrics.json` counts only blocking IDs (mixed, unknown and repeated IDs), that the no-blocking document is excluded from that mean, and that `found_fraction`, `wrong_per_run`, `matched_total` and the gate results do not depend on the change.

Acceptance criteria:
- `uv run pytest .dev/eval-workspaces/tasklist-review-panel/20261116-severity-test/tests/test_analyze_s.py` passes.
- The test fails when Task 3's change is reverted.
- The test writes only under pytest's temporary directory.

## Phase 3: Document the missing joint-report inputs

## Task 5: List the six required source sets in run-joint.sh

In `20261116-levers-report/run-joint.sh`, add a comment block under the shebang line stating that the script needs, under `../20261114-recipe-ledger/`, these folders that are not in the repository: `scoring-stronger`, `scoring-stronger-sole2`, `scoring-stronger-wonder1`, `scoring-stronger-sonsol`, `scoring-stronger-wonsol`, `scoring-stronger-emsol2`, the matching `runs-stronger*` and `runs-stronger*-invalid` folders (each scoring folder holds `labels.tsv` and `<label>/score.json`; each run folder holds `<run>/run.json` and `timing.json`), plus the narrative `20261116-stronger-panel/EXPERIMENT-REPORT.md` and `20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json` that the reports cite. State that the full report cannot be rebuilt from the repository until those are restored, and that their permanent loss is not established. Do not change any command line in the script.

Acceptance criteria:
- Every `--source` line of the script is matched by a named folder in the comment (6 stronger sets, each with scoring, runs and invalid-runs).
- `bash -n 20261116-levers-report/run-joint.sh` reports no syntax error.
- The executable lines of the script are byte-identical to before.

## Task 6: Add the not-rebuildable note to READING.md

In `20261116-levers-report/READING.md`, add a short section titled "Rebuilding this report" saying in plain words: the published tables were produced by `joint_report.py` from score and run files; six stronger-panel input sets are not in the repository (named in `run-joint.sh`), so the 0.432 versus 0.188 comparison and the bootstrap results can be read as archived text but cannot be reproduced here; do not describe the report as rebuilt; the blocking-recall column of the severity rows was computed with the pre-correction numerator (see `20261116-severity-test/RECALL-CORRECTION.md`). Do not change any figure elsewhere in the file.

Acceptance criteria:
- The new section exists once and contains no claim that the inputs are permanently lost or that the report was rebuilt.
- No existing number in `READING.md` is altered.

## Phase 4: Record the correction for the owner

## Task 7: Write the proposed restatement for owner approval

Create `20261116-severity-test/RECALL-CORRECTION.md` stating: the defect (numerator counted every covered ID that the panel graded blocking, not only IDs the answer key marks blocking; `analyze_s.py` and `joint_report.py`); the old and corrected values (S 0.117 to 0.058, Z0 0.075 to 0.025, from 10 runs per arm on the two documents with blocking defects, HO-2 and HO-3); that G1, G2 and G4 pass, G3 fails and the severity rule stays not adopted; that the archived outputs still show the old values and will be restated only after the owner approves; and that approval is not known yet. Do not touch the archived outputs.

Acceptance criteria:
- The file names all four numbers, the unchanged gate outcome and the pending approval.
- `git diff` shows no change to `results/metrics.json`, `results/report.md`, `RESULTS.md`, levers `REPORT.md` or levers `metrics.json`.
