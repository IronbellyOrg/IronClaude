# Reviewer card 1 (analyzer, spec compliance)
reviewer_model_class: claude-gw-tier1b (Claude, large context)
self_reported_confidence: 0.6

I read the code directly for T1, T3, T4a, T5, T7, T8, T9, T12, T13, T19, T21, T22, T23, T24, T25 and R36. For T2, T6, T10, T11, T14 to T18, T20, T26 and T27 I read little or none of the live file. Those rows are tagged `[INFERRED]` and come from the ledger and the passing test run in the brief. Details are under Grounding gaps.

## Per-task verdicts
T1 | met | none | src/superclaude/cli/issue_watch/predicates.py:300 (`ALLOWED_STATUSES` = Research, Spec, Plan, Debug) and :311 (`project_check` tests membership). `complete.py:39` imports the constant instead of copying it.
T2 | met [INFERRED] | none | The ledger cites docs/designs/issue-watcher.md:15. I did not read it.
T3 | met, as changed by R36 | authorized | src/superclaude/cli/issue_watch/github.py:99-121 reads Status and Pipeline names, with no value times. The comment at :120 says R36 removed them. A "null Pipeline parses to None" check was not read.
T4 | met, then retired by R36 | authorized | docs/designs/issue-watcher.md:966 says the observation is kept as history and decides nothing. `.dev/tasks/done/TASK-WF-requirements-20261119-143917-2/artifacts/t4-updatedat-observation.md` exists (Glob).
T4a | met | none | github.py:123-149 (`APPROVAL_EVENTS_QUERY`, with no mutation); predicates.py:22 (`APPROVAL_FIELD_LABEL`), :199-216 (merge and drop REST events); cycle.py:56; github.py:72-74 (reread adds the pseudo label). `github.py` has no `mutation` or POST. The only `--method` hits are at lines 281 and 350, and the file's own comment at :155 says every REST path call carries `--method GET`. I did not open those two lines.
T5 | superseded by R36 | authorized | `value_changed_after`, `status_changed_at` and `pipeline_changed_at` appear nowhere in src, tests or plugins. The one docs hit, docs/designs/issue-watcher.md:966, explains the removal. cycle.py:1014-1028 shows `unchanged_since`, then `project_check`, with no value-time call. This matches the amendment's "Remove" and "Keep" lists.
T6 | met [INFERRED] | none | Not read. Ledger cites docs/designs/issue-watcher-status-pipelines.md:67.
T7 | met | none | launch.py:33-37 (`PROMPT_PATTERN`) and :112-133 (`build_claim_prompt` raises `ValueError` on any other input). cycle.py:1143-1153 builds the prompt only after `_revalidate` returns the reread item. cycle.py:1100-1104 compares the examined Status and Pipeline with the reread ones. The order inside `_revalidate` at :1062-1104 is approval reread, `project_check`, then comparison, which fits R36.
T8 | met | none | launch.py:48 (`GOVERNED_LEVELS_ALLOWED = False`); cycle.py:1031-1036 (`level_gated` raised before `_launch`, and a Pipeline of `None` or empty passes); audit.py:84 (`level_gated` row).
T9 | partially | drift (Note) | cli.py:220-224 prints `approver_is_launch_account` only when the account is also absent from `approval_excluded_ids`. The task says to print it whenever the approvers file holds the account. `excluded_ids` is passed to `approval_of` at cycle.py:1083.
T10 | met [INFERRED] | none | launch-prompt.md carries the "without `--fix`" Debug text for the worktree level and the "with `--fix`" text for Full (lines 48 and 51) and the result-file step (:54). It has no `gh issue` or `issue-pipeline complete`. The `--stage` plumbing is in the SKILL.md and claim.md diff hunks. I did not read the tests.
T11 | met [INFERRED] | none | WORKER-CONTRACT.md:245 has the new push sentence, already reworded for R36. :295-299 give the duties, `--repo`, `label-before-plan` and the rule that the plan-hash row is never made from claim-time fields. brief.py in the diff has stage and route rows with no `--fix`. I did not read the tests.
T12 | met | none | complete.py:51-60 (outcomes, and an `END_STATUS` table with all four mapping to In review); :342-424 (validate, then read items before any write, then marker check by the runner's own login via `_marker_present`, then POST comment, then compare-and-set move only from `ALLOWED_STATUSES`). Line 362 asserts the result marker never contains `CLAIM_MARKER`. The module docstring states the read-then-write window.
T13 | met | none | The guard diff hunks for plugins/superclaude/hooks/scripts/launch-level-guard.sh and src/superclaude/hooks/scripts/launch-level-guard.sh carry identical blob ids (`536ccaefe..1e36b607a`, diff lines 1260 and 5098), so the mirror is byte identical. Both guards have version 2 at line 10, and the live files show the same lines 455, 665, 777, 802 and 815. In the src guard, `issue`/`label`/`project` writes map to class `ISSUE` at :665, read verbs stay allowed at :663-664, and `ISSUE` is in the class loop at :802 and the deny table at :815. The anchored `complete` pattern is at :455 and `*.config/superclaude*` at :777. I did not read the version stamp in `orca_worktree.py` or its test pins.
T14 | met [INFERRED] | none | WORKER-CONTRACT.md:301 names the verb, the grant row, one closed word and "only `succeeded` moves the Status". I did not read the `cli.py` verb or its tests.
T15 | met [INFERRED] | none | The ledger cites github.py:262 and test_stage_status.py:646. `repo=cfg.repo` is passed to every `github.*` call I saw in cycle.py (:989, :1005, :1012, :1023, :1063, :1093). I did not read the `String!` variable test or the usage-error test.
T16 | met [INFERRED] | none | cycle.py:989 onward threads `cfg.repo`, and dispatch.py:283 calls `check_origin(..., config.repo)`. The config `repo` key and `stage-status --config` defaulting were not read.
T17 | met [INFERRED] | none | Not read.
T18 | met [INFERRED] | none | Not read. dispatch.py:43-49 imports it.
T19 | met | none | generate.py:192-285. It never overwrites (`_write_new` with `O_EXCL`, `os.link` for the config). It writes mode 600 files and an absolute `state_dir` per repo. It discards the launch account from approvers at :239-241 and writes `enabled: false`. It validates with `cycle.load_config` and `validate_approvers` before keeping the file. Project handling: none gives `no_project`, several use the defaults map or `project_ambiguous`.
T20 | partially verified | none | repo_init.py:90 is `gh api --method GET orgs/<owner>/issue-fields`, and the label create is at :76. The names do not appear as literals in the file. I did not read the create/present logic or the tests.
T21 | met | none | first_run.py:125-252 runs config, label, init_state, dry_run, lock and restart in that order. A failed step leaves `enabled: false` and writes `first-run.txt`, and :163-169 reports the ship gate. :187-190 writes the launch-account warning. :136-137 leaves an enabled repo alone.
T22 | met | none | cli.py:140-143 prints `launched: N` and `attempted: N`. cycle.py:1202 sets `attempted_issue` only on an unknown outcome.
T23 | met | none | dispatch.py:52-53 (270 s cap, 255 s child kill); :385-456 (rotation, stop after a `launched:` or `attempted:` line, killed child stops the loop only when `_opened_this_sweep` is true); :365-367 (a failed repo list gives `ok=False`, not an empty clean result); :411-417 (generate then first-run for a repo with no config).
T24 | met | none | dispatch.py:441-446 (plain `rate_limited` writes `account-rate-wait.json`); :360-363 (a stored wait stops the whole sweep); :269-304 (`_precheck` with distinct reasons, and nothing is created); :406-410 (dry run only reports `would_generate`).
T25 | partially | drift (Note) | cli.py:432-518. The `run-all` command takes `--dry-run`, which takes no lock (:507-511). A held lock exits 75 (:512-514), and a config problem exits 2. Unhealthy children also give exit 1 (:422-423), which the task does not list. I did not run `run-all --help`.
T26 | met [INFERRED] | none | docs/designs/issue-watcher.md:960-966 documents R35 and R36. I did not read the `grep -c` terms.
T27 | met [INFERRED] | none | Not read. Ledger cites docs/designs/issue-watcher-zero-setup-coder-handoff.md:43.
T28 | partially | drift (Note) | requirements.md:57 (R31 withdrawn) and :62 (R36 built). Row R11 at :42 still reads "built" with the old two-label wording after R35 replaced the approval label. The R6, R9, R10, R17, R20 and R21 rows read decided (Coder repo) or open. The Built and tested row at :70 still cites `.dev/tasks/to-do/...progress.md`, but the package is now in `done/`.
R36 | met | none | The R36 pass removed all code and test hits for the value-time rule (Grep). The edit rule at cycle.py:1014 and the examined-versus-reread comparison at :1100-1104 are kept. WORKER-CONTRACT.md:245 has lost the "later than the last Project change" words. docs/designs/issue-watcher.md:966 states the rule and its safety effect. I did not read docs/designs/issue-watcher-status-pipelines.md:79 or :83.

## Constraints checked
- `github.py` stays read-only (Constraint 24). The writers are `complete.py` (POST at :382-392, GraphQL mutation at :404-422) and `repo_init.py` (a `create` at :76). I saw no mutation or POST in `github.py`.
- The ship gate is closed (Constraint 28).
- The guard mirror is byte identical, with version 2 in both.
- No "orchestrator" wording in the live docs/designs/issue-watcher*.md files (Grep: no match). Added diff lines containing it are inside unrelated `.dev/reflect` artifacts; see Deviations 4.

## Deviations
1. src/superclaude/cli/issue_watch/cli.py:220-224 | drift (Note) | The warning is suppressed when the launch account is listed in `approval_excluded_ids`. Task 9 says to print it whenever the approvers file holds the account. | Keep it, or print it always and add a separate "excluded" note.
2. src/superclaude/cli/issue_watch/cli.py:422-423 | drift (Note) | `run-all` exits 1 when a child fails or is killed. Task 25 lists only 0, 2 and 75. Exit 1 is already in the existing `_EXIT_*` set. | Record exit 1 in the docs, or fold it into 0.
3. /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:42 and :70 | drift (Note) | R11 still names the label `issue-watch:approved` as required, which R35 replaced with the `Approved` issue field. The ledger path at :70 is the old `to-do` path. | Edit the R11 text and the path.
4. /tmp/zero-setup-post.diff lines 1-741 | drift (Note) | The diff includes 21 untracked files from earlier sessions: `.dev/reflect/pre-planDecision6BFo-*` and `.dev/troubleshoot/bug-sc-task-recommended-*`. They are not part of this plan. They contain "orchestrator" wording. | Leave them out of the commit for this work.
5. github.py:99-121, predicates.py (`ProjectItem`), tests | authorized | Task 3's value-time reads, the t3 and t4 acceptance criteria and all of Task 5 are intentionally gone under R36. This is not a regression. | None.

No regressions found.

## Grounding gaps
- T2, T6, T10, T11, T14, T15, T16, T17, T18, T26 and T27 were not checked line by line. Their verdicts come from the ledger, the passing tests in the brief and the diff hunks I read.
- I did not read the acceptance tests for any task, so "met on paper only" is not ruled out. I saw only what the live code does.
- The `orca_worktree.py` version-stamp constant and its three test pins were not read.
- I did not run `uv run superclaude issue-watch run-all --help` (no command execution is allowed).
- I did not read docs/designs/issue-watcher-status-pipelines.md:79 or :83, so I cannot confirm the R36 rewording there.
- I did not open github.py lines 281 and 350, so I cannot confirm both `--method` flags are GET.

## Notes
- The safety effect that the amendment states plainly still stands: with R31 gone, only the closed ship gate (cycle.py:1031-1036) stops a Pipeline raised after approval. The owner should decide on re-approval before the gate is opened.
- `complete.py:400-401` returns `completed` when the Status is already at In review. That keeps a second call harmless and fits the idempotency intent. It is not a deviation.
- The ledger (`progress.md:61`) records a `FINAL: pass` line and an `ARCHIVE: start` line with no archive-done line. The folder is already under `done/`. This is only a ledger-form note.

```yaml
calibration:
  calibrator_class: opus
  calibrator_diversity: degraded
  self_reported_confidence: 0.60
  calibrated_confidence: 0.70
```
