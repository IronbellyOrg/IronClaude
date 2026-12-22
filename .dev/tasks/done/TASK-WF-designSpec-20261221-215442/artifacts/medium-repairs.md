# Medium repairs ordered by the coordinator (2026-12-21)

Order: coordinator message msg_ea0c1c448787 (owner standing order of 2026-12-14: fix blockers and mediums surgically, always validate). The repair tool `remediate.py medium-ids` could not read F6 to F13 (the review report has no findings block), so the worker read the report by hand and edited the plan one finding per edit. Baseline text: `.dev/issues/1347/worker-spec/plan/TASK-WF-designSpec-20261221-215442.md` (sha256 186bed48d880634294714c9a14810a47e96cb033e8d75c139a182eac4a77bbff). Source of the findings: `.dev/reflect/pre-designSpec-20261221210928/REPORT.md` lines 181 to 300, and note H1 of `.dev/issues/1347/worker-spec/nested/reflect-4/REPORT.md`.

| Id | Where | What changed in the plan |
|---|---|---|
| F6 | Task 3 | Names `tests/engine/fake_modules.py` and the fields it must pass through (per-row rule and notes, extra sources); default payload unchanged. |
| F7 | Task 11 | The gh argv is a list literal in `probes.py`; `gh` joins `VERBS`; `probes.py` joins the scanned files; one self-test on the real file text plus a worse literal. |
| F8 | Tasks 3, 4, 11 and Constraints | Start state opt-out bullets added; the reading note lists Tasks 3 to 8, 11 and 12 and says why Task 9 uses the other opt-out. |
| F9 | Task 13 | The start-up read sentence is in addition to the per-wake read (`WORKER-CONTRACT.md` lines 165 and 167 kept); `orchestrator-mode.md` checked. |
| F10 | Task 14 | `sweep-engine.md` lines 164 and 165 added; a date search acceptance line added. |
| F11 | Task 4 | Every carrier of `sources` listed, `_health_only` copies it through, absent = default, wrong type = invalid; two state tests and one `_health_only` test. |
| F12 | Task 5 | The `held_at` branch sits after the terminal-ask guard; a held row entering an ask stays frozen; one test. |
| F13 | Task 7 | An unusable payload with no state file does not count and is shown as `input_unusable` by the status view; one test. |
| H1 (Note) | Task 5 | `OBLIGATION_KINDS` gains `pr_new` and `inbox_new`; one retry-rebuild test. |

Second round, after the first repair re-review (`.dev/issues/1347/worker-spec/nested/reflect-5/REPORT.md`, FAIL because of K1):

| Id | Where | What changed in the plan |
|---|---|---|
| K1 (blocking) | Task 11 | The F7 repair no longer scans all of `probes.py` (it holds the `_git` list literal); the gh argv is the list literal returned by `gh_pr_list_argv(repo)` and the static check reads that function alone; the acceptance line was rewritten. |
| K2 | Task 3 | The stand-in sentence adds per-row `lifecycle` and clean `sources` entries. |
| K3, K4 | Task 13 | The start-up read sentence no longer refers to a per-wake read; only the engine status clause of lines 165 and 167 is kept untouched. |
| K5, K6 | Task 7, Task 14 | Citation `module.py` lines 68 to 72; rg pattern `(since or from) 2026-12-15`. |
| M1 to M4 | Tasks 11, 14, 3 | A test that the gh process start uses `gh_pr_list_argv` and `check_gh` first; line 170 named; stand-in line range 287 to 323; `sources` added to, not replacing, the `incomplete` entry. Applied as small edits after the second repair re-review. |

Verification: plan gate checks (no numbered or checkbox lines, no REQ id outside `Covers:`, no `LC-`, no absolute paths, Start state forms exact) run on the edited plan after each round. Reports: `.dev/issues/1347/worker-spec/nested/reflect-5/REPORT.md` (FAIL, K1) and `.dev/issues/1347/worker-spec/nested/reflect-6/REPORT.md` (PASS). The plan digest in `return-contract.yaml` was refreshed with `remediate.py mark --review-digest` after the last edit.
