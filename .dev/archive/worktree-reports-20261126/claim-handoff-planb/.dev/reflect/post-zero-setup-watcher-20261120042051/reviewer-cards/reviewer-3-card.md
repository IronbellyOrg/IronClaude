# Reviewer card 3 (refactorer: drift and safety)
reviewer_model_class: claude-gw-tier1a (Claude, large tier)
self_reported_confidence: 0.7

## Per-task verdicts
- T1 | met | none | src/superclaude/cli/issue_watch/cycle.py:1025 (`project_check`); complete.py:38-39 imports `ALLOWED_STATUSES` instead of copying it
- T2 | met | none | docs/designs/issue-watcher-setup.md:189
- T3 | met (value times later removed by R36) | none | src/superclaude/cli/issue_watch/github.py:99-117
- T4 | met [INFERRED] | none | .dev/tasks/done/TASK-WF-requirements-20261119-143917-2/progress.md:10 (ledger only, artifact not read; retired by R36)
- T4a | met | necessary (loader refuses `labels.approval`) | github.py:70-75, predicates.py:17-22, cycle.py:248-254
- T5 | withdrawn by R36 | none | github.py:118-121
- T6 | met [INFERRED] | none | docs/designs/issue-watcher-status-pipelines.md:79 (only this line read)
- T7 | met | none | cycle.py:1100-1104, cycle.py:1147-1151
- T8 | met | none | cycle.py:1031-1036, launch.py:48, audit.py:84
- T9 | met | none | cli.py:220-224, cycle.py:268-274, first_run.py:187-190
- T10 | met | drift (Note: stale template header) | src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:20, :53-62, :2
- T11 | met | none | src/superclaude/core/WORKER-CONTRACT.md:245, :296, :299
- T12 | met | none (see the advisory gap in Notes) | src/superclaude/cli/issue_pipeline/complete.py:342-424
- T13 | met | none | src/superclaude/hooks/scripts/launch-level-guard.sh:10, :455, :665-666, :777, :802, :815; plugin mirror :10, :665, :777
- T14 | met | none | src/superclaude/cli/issue_pipeline/cli.py:226-260, WORKER-CONTRACT.md:301
- T15 | met [partly INFERRED] | none | issue_pipeline/cli.py:434-436, github.py:201-220
- T16 | met | none | cycle.py:276-278, issue_pipeline/cli.py:442-446
- T17 | met | none | src/superclaude/cli/issue_watch/defaults.py:102-149
- T18 | met | none | src/superclaude/cli/issue_watch/repos.py:106-144
- T19 | met | none | src/superclaude/cli/issue_watch/generate.py:192-285
- T20 | met | none | src/superclaude/cli/issue_watch/repo_init.py:93-147
- T21 | met | none | src/superclaude/cli/issue_watch/first_run.py:125-252
- T22 | met [INFERRED] | none | dispatch.py:96-97 reads the `launched:` and `attempted:` lines (cli.py `once` output not read)
- T23 | partially | drift | dispatch.py:398 (the 270 s cap only stops new children from starting)
- T24 | met | none | dispatch.py:269-304, :441-446
- T25 | met | none | issue_watch/cli.py:432-518
- T26 | partially | regression | docs/designs/issue-watcher-setup.md:77, :94, :176, :182, :574, :721; docs/designs/issue-watcher.md:138
- T27 | met | none | docs/designs/issue-watcher-zero-setup-coder-handoff.md:23, :28, :65
- T28 | met | none | .dev/releases/backlog/issue-watcher-zero-setup/requirements.md:57 (R31 marked "withdrawn by R36")
- R36 pass | met | none | predicates.py:120-127 (no value-time fields left), github.py:120, WORKER-CONTRACT.md:245, issue-watcher-status-pipelines.md:79, issue-watcher-setup.md:191, issue-watcher.md:966; Grep finds no `value_changed_after`, `status_changed_at` or `pipeline_changed_at` in src or tests

## Deviations
1. docs/designs/issue-watcher-setup.md:721 (with :77, :94, :176, :182, :574) and docs/designs/issue-watcher.md:138 | regression | **Blocking (Decision).** Affected action: an operator follows the runbook's manual fallback or approves an issue by hand. Line 721 says "The manual commands of sections 2 to 5 remain valid as a fallback". Those sections are not valid now:
   - The example config (:77) and both config tables (setup :94, design :138) still give `labels.approval` the default `issue-watch:approved`. The loader now rejects any `labels.approval` value other than the field's pseudo label, with `config_invalid` (cycle.py:251-254).
   - Steps :176 and :182 and the rule at :574 still tell approvers to add the label `issue-watch:approved`. That label never approves any more (issue-watcher.md:962, the R35 Constraint).
   - The two sections contradict each other (setup :191 and :717 say to set the `Approved` field).
   - Both failures fail closed: no launch happens, so this is not a Safety finding. But an operator who follows the doc never gets a working approval.
   - Fix: rewrite sections 2, 5, 6 and 13 for the `Approved` field, drop the `labels.approval` rows, and correct line 721.
2. src/superclaude/cli/issue_watch/dispatch.py:398 | drift | **Medium.** Task 23 asks for a "total loop cap 270 seconds". The code only stops starting children after 270 s, and each child may run 255 s (:53, :316). A sweep can therefore run about 525 s, past the 5-minute cron tick. The overlap is caught by `flock -n` (handoff :23) and the loop lock (dispatch.py:153-171), so the next tick is skipped, not doubled. docs/designs/issue-watcher.md:950 describes the code's behaviour, not the plan's. Fix: pass `min(CHILD_TIMEOUT_S, remaining time)` to each child, or get an owner ruling that "stops starting" is the intended meaning.
3. src/superclaude/cli/issue_watch/cycle.py:248-254 | necessary | Refusing a `labels.approval` key is needed so that a hand-written config cannot bring label approvals back (R35). The rationale is stated inline in the error message. Risk: Task 16 says the host's hand-written config "stays valid", and that is unverified (see Grounding gaps). Fix: check the host config before release.
4. /tmp/zero-setup-post.diff:1-741 | drift | **Note.** The changeset includes `.dev/reflect/pre-planDecision6BFo-*` and `.dev/troubleshoot/bug-sc-task-recommended-20261117175857/REPORT.md`. No task touches them. Fix: leave them out of this commit.
5. src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:2-6 | drift | **Note.** The header still says "Four blocks" and names only common, worktree, full and submit. The file now has ten blocks (:11-53). Fix: update the header comment.
6. Missed reuse | drift | **Note.**
   - complete.py:92 has its own `_REPO` pattern instead of `github.valid_repo` (github.py:201-212). The two disagree: `valid_repo` accepts a repo name that starts with `.` or `_` (for example `.github`), `complete` refuses it with `refused:bad_repo`.
   - The `_json`/`_ok` helpers are written three times: generate.py:131-140, repo_init.py:43-55, complete.py:193-209.
   - dispatch.py:190-200 and :247-257 repeat the same atomic-write code.
   - dispatch.py:46 imports the private `generate._projects`.
   - The launch-account warning test is written twice: cli.py:220-224 and first_run.py:187-190.
   - Fix: one shared helper module. This is optional.

## Grounding gaps
- I did not read the host's hand-written `/home/coder/.config/superclaude/issue-watch.json`, which is outside the brief's file list. If it has a `labels.approval` key it is now `config_invalid`, which would contradict Task 16's "stays valid".
- Not verified line by line:
  - Tests: test_security_invariants.py scope, test_dispatch.py, test_first_run.py and the T7 test counts.
  - The T6 design-note table, beyond its line 79.
  - The T22 `once` output in cli.py.
  - The T15 argv threading in github.py and reads.py, beyond `valid_repo`.
  - The T4 and T3 artifacts.
- For the reply shape of `GET orgs/<owner>/issue-fields`, repo_init.py:14-16 marks it `[UNVERIFIED]` itself. I did not verify it.
- Most of the 12359-line diff was not read hunk by hunk. I used it for the file list and the setup.md hunk only (:843-902).

## Notes
- **Safety scan: clean.**
  - `subprocess` is used only in runner.py:10 and :91.
  - GitHub writes happen only in complete.py (:123-127 mutation, :382-393 POST) and repo_init.py (:72-84 and :116 label create).
  - generate.py only reads: every REST call is `--method GET` (:92, :98, :120), plus one GraphQL query.
  - The guard's `ISSUE` class and the `.config/superclaude` tamper token are in the source and in the plugin mirror.
  - No `gh` write or `issue-pipeline complete` call is in the launch prompt (launch-prompt.md:20, :62).
- **Removed rule still stated in docs:** apart from the label-approval text in Deviation 1, no doc or contract text in src or docs still states R31. WORKER-CONTRACT.md:245 and :296 and worker-brief.txt:17 are reworded for R36.
- **Advisory correctness gaps (non-gating, raised for triage):**
  1. The approval field name is configurable in one place but fixed in another. defaults.py:139-144 lets the defaults file set `approval_field` and `approval_option`, and repo_init.py:138-146 and the dispatch precheck honour them. But github.py:72-74 and the event parser at :904 hard-code `APPROVAL_FIELD_NAME` / `APPROVAL_FIELD_VALUE`. A custom field name passes every precheck and then never approves anything. It fails closed.
  2. complete.py:149-151 checks only the key names of the result file and ignores its `outcome:` value. If the coordinator passes `--outcome succeeded` for a result file that says `failed`, the Status still moves to In review.
  3. dispatch.py:206-207 builds the config path from the Orca repo name before generate.py:198 validates that name, and repos.py:86-87 does not validate it either. A local Orca name containing `../` would point outside `issue-watch.d`. The name comes from the user's own Orca registry, so the risk is low.
  4. The temporary files written at dispatch.py:194-195 and :251-252 are opened without `O_NOFOLLOW`. The other new writers in this changeset use it (generate.py:183, first_run.py:90, dispatch.py:163).
  5. generate.py:260 runs `chmod 0o700` on an `issue-watch.d` folder that may already exist.

Not checked: the test bodies, and whether the host's live config still loads. Main risk: the runbook's manual fallback now gives a config the loader rejects and approval steps that never count.

```yaml
calibration:
  calibrator_class: opus
  calibrator_diversity: degraded
  self_reported_confidence: 0.70
  calibrated_confidence: 0.90
```
