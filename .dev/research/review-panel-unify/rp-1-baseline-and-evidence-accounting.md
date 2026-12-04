# RP-1 record: baseline gate suite and evidence accounting (issue 997)

Written 2026-12-02 by the `/sc:implement` run of `TASK-WF-implementIssue99-20261202-040829`. Evidence files sit in that package's `artifacts/` folder (`ga-run.log`, `deletion-before.txt`, `deletion-after.txt`, `shadow-runs-fates.md`, `890-lost-files.md`). Nothing was deleted, moved, merged or cherry-picked; nothing was posted to GitHub.

## 1. The G-A gate (definition)

G-A is the gate run from the repository root, in this order:

1. `make sync-dev`
2. `make verify-sync`
3. `make lint`
4. `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`
5. `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` (must print at least 38)

`make sync-dev` is first because `.gitignore` line 127 is `.claude/*`: the `.claude/` copies the tests read are generated from `src/superclaude/` and are not tracked, so a fresh checkout has stale or missing copies until `make sync-dev` runs; `make verify-sync` is only meaningful after it.

## 2. First run

- Integration commit: `0a1a8f8de` (volatile: it moves with every merge; at write time `origin/integration` is `0a1a8f8de`). HEAD of this worktree equalled `origin/integration` when the gate ran.
- PR 953: OPEN. PR 951: OPEN (read with `gh pr view ... --repo IronbellyOrg/IronClaude --json state`; a merge of either changes the gate counts).
- Step 1 `make sync-dev`: exit 0 (`ga-run.log:10`).
- Step 2 `make verify-sync`: exit 0, "All components in sync." (`ga-run.log:223-224`).
- Step 3 `make lint`: exit 0, "All checks passed!" (`ga-run.log:380-381`).
- Step 4 pytest: exit 0, `1325 passed, 1 skipped, 5 warnings in 53.61s` (`ga-run.log:494-495`): zero failures, zero errors.
- Step 5: `tests/cli/reflect/test_verdict_mapping.py` has 38 `def test_` lines (`ga-run.log:497`), the required minimum.
- Result: **the baseline gate passed** on clean integration. No failing test ids to carry forward. RP-2 onward may use "all of G-A passes" and, if a later run fails for a reason outside its change, "no new failures against this record".

## 3. Contract-version test

- New test: `test_every_accepted_contract_version_has_a_passing_recorded_example` in `tests/cli/reflect/test_panel_contract_lint.py`. It lints a copy of `panel_lint_legacy` (1.8.0) and the same copy with `contract_version: 1.9.0` plus `finding_counts` (1.9.0), asserts both lint clean, and asserts the exercised versions equal `set(CONTRACT_VERSIONS)`; it fails if a version is added to `CONTRACT_VERSIONS` without an example here. 17 lines added to that one file; `src/` untouched.
- Tests it builds on (same file): `test_constant_sizes_and_load_bearing_import` (the `CONTRACT_VERSIONS` import and its pinned value), `test_p1_legacy_fixture_passes`, `test_a_1_9_0_contract_with_finding_counts_passes`, `test_a_recorded_1_8_0_contract_passes_with_or_without_finding_counts`, `test_f3_f4_contract_version`.
- Run: `tests/cli/reflect/test_panel_contract_lint.py` 42 passed; with `test_verdict_mapping.py` 80 passed (`ga-run.log` lines 500-528). `test_verdict_mapping.py` is unchanged.
- Correction to the plan's premise: the plan says only `panel_lint_legacy` is a recorded 1.8.0 fixture. For the **panel lint** that is true (it is the only run directory with a `return-contract.yaml` the lint reads). But two verdict-mapping fixtures also carry `contract_version: "1.8.0"` (`autofixable_drift_both.yaml`, `autofixable_drift_plan.yaml`) and one carries `"1.9.0"` (`tolerant_unknown_field.yaml`); they feed the verdict mapping tests, not the panel lint. The 1.9.0 example in the new test is therefore built from the 1.8.0 fixture, as the existing 1.9.0 test does; there is no recorded 1.9.0 panel run directory.

## 4. The commits on `origin/ironbelly/shadow-runs` not in integration

13 commits, re-derived (the plan expected 13). Fate for every row is `landed under another hash`; no row proposes a drop and no row needs a PR. Per-file notes, the 34 missing paths by name with their `done/` or `archive/to-do/` counterparts, and the deleted paths are in `shadow-runs-fates.md`.

| # | Hash | Subject | Files (A/M/D) | Identical | Differing | Missing | Fate | Evidence |
|---|---|---|---|---|---|---|---|---|
| 1 | `9874d63fb` | fix(reflect): shadow steps pin the card model, write merged-verdict.yaml, require the schema in the reviewer brief | 0/4/0 | 1 | 3 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x1 |
| 2 | `c2e3347d3` | fix(reflect): reviewer brief names the exact findings heading | 0/2/0 | 0 | 2 | 0 | landed under another hash | both touched files are older revisions: their blobs equal integration's versions at fc4b22402 (#581); integration edited them later in f2904292e |
| 3 | `792cf8c52` | docs(reflect): shadow-run evidence, troubleshoot report and the 5x3 model-combination experiment | 1289/0/0 | 1289 | 0 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x1289 |
| 4 | `50d4d2b9d` | docs(review-panel): tech-research run 1 report, research, synthesis, debates and QA for the unified Review Panel | 186/0/0 | 186 | 0 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x186 |
| 5 | `ad8f57560` | docs(review-panel): tech-research run 2 report, research, synthesis, debates and QA for the unified Review Panel | 534/0/0 | 534 | 0 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x534 |
| 6 | `f33c467b8` | docs(blocker-classification): per-stage plan packages, stage 0 to 4 reflect reviews, program evidence | 408/0/0 | 375 | 11 | 22 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x375; all 22 missing paths have a counterpart under `.dev/tasks/done/` or `.dev/tasks/archive/to-do/` on integration (listed below) |
| 7 | `6a148a1ec` | docs(blocker-classification): cuts debate, 54 tasks in 5 plans trimmed to 19 in 4, open questions rewritten | 276/20/11 | 282 | 4 | 10 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x282; all 10 missing paths have a counterpart under `.dev/tasks/done/` or `.dev/tasks/archive/to-do/` on integration (listed below) |
| 8 | `80f8f73fa` | docs(blocker-classification): record owner approval of the plugin twin copy | 0/1/0 | 0 | 1 | 0 | landed under another hash | its one added line (owner approval of the plugin twin copy) is present byte-for-byte in integration's OPEN-QUESTIONS.md, last changed by 64e8eacf2 (#582) |
| 9 | `7f87ad9f7` | docs(blocker-classification): record owner approval of the open-question recommendations | 0/1/0 | 0 | 1 | 0 | landed under another hash | its blob equals integration's version at fc4b22402 (#581); integration edited the file later in 64e8eacf2 (#582) |
| 10 | `9a8149af3` | docs(blocker-classification): stage 0 done (inventory, regrade, control test, spec errata) and stage 1 plan regenerated | 36/2/0 | 37 | 1 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x37 |
| 11 | `bccc449dc` | feat(review): add safety-scan command and print-only follow-up paragraph (issue 552 stage 1) | 18/5/5 | 18 | 5 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x18 |
| 12 | `58f8b9857` | docs(blocker-classification): archive superseded stage 1 package, record stage 0 and 1 results, bar citing the regrade as evidence in stage 3 | 3/4/3 | 4 | 1 | 2 | landed under another hash | 64e8eacf2 feat(review): consequence-based review rule, fixcheck command and rf-qa rewrites (issue 552 stage 3) (#582) x4; all 2 missing paths have a counterpart under `.dev/tasks/done/` or `.dev/tasks/archive/to-do/` on integration (listed below) |
| 13 | `8994079e8` | docs(blocker-classification): handover note for stage 3, planning session closed | 0/1/0 | 1 | 0 | 0 | landed under another hash | 64e8eacf2 feat(review): consequence-based review rule, fixcheck command and rf-qa rewrites (issue 552 stage 3) (#582) x1 |

A "drop" of the branch, if the owner wants one, is a separate decision and needs the owner's typed go; this record proposes none.

## 5. Files issue 890 reports lost

| Item | Path or pattern | Mark | Where found, or what was searched |
|---|---|---|---|
| File 1 | `.dev/eval-workspaces/tasklist-review-panel/20261116-stronger-panel/EXPERIMENT-REPORT.md` | lost | see "Places searched" |
| File 2 | `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json` | lost | see "Places searched" |
| Folders 1 | `scoring-stronger*` | lost | see "Places searched" |
| Folders 2 | `runs-stronger*` | lost | see "Places searched" |

All four are `lost`: none is on any ref, in any worktree or in the backup folders (places and commands in `890-lost-files.md`). PR 1014 (merged remediation plan) and PR 1033 (local-only marks) are linked there. No comment was made on issue 890.

## 6. Deletion check

`git worktree list` and `git branch -a` were saved before the gate (`deletion-before.txt`) and compared again at the end of the run. They are **not** identical. The differences, from this run's final comparison:

```
--- before
+++ after
@@ -4 +3,0 @@
-/home/coder/workspaces/worktrees/IronClaude/issue-590         6bb6e7f1b [ironbelly/issue-590]
@@ -7 +6 @@
-/home/coder/workspaces/worktrees/IronClaude/issue-755-runuse  b1296cfc8 [ironbelly/issue-755-runuse]
+/home/coder/workspaces/worktrees/IronClaude/issue-755-runuse  fa7449470 [ironbelly/issue-755-runuse]
--- before
+++ after
@@ -45 +44,0 @@
-+ ironbelly/issue-590
@@ -347,0 +347 @@
+  remotes/origin/ironbelly/issue-755-runuse
```

None was made by this run, which issued only read-only git commands (plus its own `refs/superclaude/implement/*` pin refs, which are not branches): PR 1036 (`ironbelly/issue-590`) merged at 2026-12-02T02:01:41Z and its worktree was removed afterwards; the `issue-755-runuse` worktree committed and pushed from its own session (reflog and tip `fa7449470`). Detail and checks: `deletion-after.txt`. The shadow-runs tip `8994079e8` and its 13 commits are unchanged, and the issue-997 worktree is unchanged. The literal "before equals after" check therefore does not hold in the shared repository; the scoped check does.

## 7. Ready to post (text only; posted only after the owner's typed go)

For issues 997 and 992:

> RP-1 baseline: the G-A gate passed on clean integration (0a1a8f8de; sync-dev, verify-sync and lint clean; 1325 passed, 1 skipped; test_verdict_mapping.py has 38 tests; PR 953 and PR 951 still open). Added `test_every_accepted_contract_version_has_a_passing_recorded_example` to `tests/cli/reflect/test_panel_contract_lint.py` (17 lines). All 13 commits on `origin/ironbelly/shadow-runs` are accounted for as landed under another hash (their 34 missing `to-do/` paths sit under `done/` or `archive/to-do/` on integration); no drop proposed. The two files and two folder patterns issue 890 reports lost are lost everywhere that was searched. Nothing was deleted, merged, cherry-picked or posted. Record: `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md`.
