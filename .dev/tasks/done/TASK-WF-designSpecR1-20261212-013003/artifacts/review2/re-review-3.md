review: 3 of 3

Re-review of the owner-ordered repair of M4 to M25 (surgical route, scoped to the changed lines and the repaired findings). Saved by the orchestrator from the reflect-reviewer agent's messages (the reviewer cannot write files); the messages are joined in order and nothing else is changed.

- CANDIDATE: /home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/TASK-WF-designSpecR1-20261212-013003.md (sha256 d96b3fb7d0139f7ffd72cafdfffd42050d7ad7f9da9da68126f7b4a12a629391)
- BASELINE: /home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/tasks/archive/TASK-WF-designSpecR1-20261212-012405/TASK-WF-designSpecR1-20261212-012405.md (sha256 9bb6b5fab57a08b18c52cc117a89fafbc68465d8f0a7de080537ab157def530d)
- PRIOR: /home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/tasks/archive/TASK-WF-designSpecR1-20261212-012405/artifacts/review1/re-review-2.md and /home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/reflect/pre-designSpecR1-20261211191346/adversarial/merged-output.md
- Diff: /home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/review2/diff-w.txt

## Part A (M4 to M25, one line each; message 1)

- M4 applied: Constraints line 28 and Task 1 line 36 add the "PR body notes" section, and the Task 11 acceptance at line 275 checks it.
- M5 applied: lines 27, 193 and 205 split the probe table into three `unknown` reviewer rows and two `not applicable` CI cells.
- M6 applied: Task 1 line 48 extends the `test_fold_state_is_plain_data` key set and both docstring field lists. The `set(state) == {` assertion exists at `tests/pr_submit/test_merge_guard.py:462`.
- M7 applied: Task 2 line 74 and Task 5 line 138 add the two CI corners and the `ci_vacuous` rule.
- M8 applied. Task 4 line 113 covers the script header, which has the stale text at `scripts/set-draft-state.sh:6`. Task 10 line 237 covers the `pr-submit.md:55` options row. Task 11 line 257 covers `models.py:37-40` and `fsm.py:41-42`. Constraints line 23 allows the comment-only edit.
- M9 applied: Task 4 line 117 adds the `pr create`, `pr list --head` and comment-post handlers to `FakeGh`. Task 7 lines 171 and 182 assert on the call log.
- M10 applied: Task 5 line 136 adds the `original_is_draft` override that `create_draft()` sets to `false`. The line 138 smoke test reaches `RECONCILE created_draft_confirmed`.
- M11 applied: Task 5 line 136, Task 8 line 193 and the Task 6 line 153 assertion all cover the retried ready (`purpose` final).
- M12 applied: Task 6 line 151 removes the release step from `full_cycle`, and line 159 says its grep hit is not allowed. Task 11 line 261 drops it from its own deletions. `full_cycle` is called only at `test_merge_guard_scenarios.py:499` and `:934`, and both are covered.
- M13 applied: Task 7 line 173 says the scenario drives real code and does not count as a check of the yes/unknown/no rule.
- M14 applied: Task 8 line 191 adds `test_worker_contract.py`, and line 207 adds the `-k "classified or stale"` run.
- M15 applied: Task 8 line 197 adds both tests with their sentences. Line 195 uses the M23 wording instead of the M15 wording, which is equivalent and keeps the backticked lower-case pins valid.
- M16 applied: Task 8 depends on Task 7 (line 189). Line 193 states the result with no artifact path, and line 197 adds the pin.
- M17 applied: `RETRY_RELEASE` is defined in Task 8 line 193, and Task 7 line 171 adds the crash-then-changed-evidence scenario.
- M18 applied: Task 9 line 224 runs "in full" with `test_codex_reviews.py` and `test_cosmos_protocol.py`. Task 10 line 244 adds `test_cosmos_protocol.py`.
- M19 applied: Task 11 line 263 names the scanned files, primitives and docs only.
- M20 applied: the locator at line 46 is now `== "released"` next to a `guard_status(` call.
- M21 applied: line 74 says "8 for checkpoint". The source table at `source.md:165-172` has 8 condition lines.
- M22 applied: the line 202 node ids all exist as `def` lines in `tests/pr_submit/test_merge_guard_protocol.py`. Every named test was grepped (the 18 in the acceptance list, `test_release_runs_after_publication_and_before_reply_resolve_and_retrigger`, `test_resume_below_ordinal_3_reports_and_does_not_reconcile` and `test_only_a_failed_or_incomplete_read_halts_at_engage`), and none is missing.
- M23 applied: the line 195 rule now bans only back-ticked upper-case tokens other than `OPEN` and `GuardAction` names.
- M24 applied: Task 8 line 197 scopes the `| 3 |` lookup or anchors it on `| 3 | `RECONCILE` |`.
- M25 applied: Task 11 line 259 adds the section comment near line 596. `test_merge_guard.py:596` does name `release_decision`.

## Part B (new defects; message 2, part 1 of 2)

I found no Blocking defect.

Check 1 (Constraints vs tasks): the `fsm.py` comment-only allowance (line 23) matches Task 11 (lines 255 and 257). The probe-cell rule (line 27) matches Task 8 (lines 193 and 205). The "PR body notes" section is in Constraints, Task 1 and the Task 11 acceptance. The only slips are R1, R2 and R4.

Check 2 (Task 4 and Task 10 edits). The script header at `src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh` lines 6 to 23 has the Purpose, Usage and Output lines Task 4 names. Line 6 holds the stale "while a fix cycle runs" text. `src/superclaude/commands/pr-submit.md:55` is the options row Task 10 names, with the same stale text. No test pins either text (grepped tests for "fix cycle runs", "held as a draft while" and "turns a PR into a draft": no hit on these two files). The diff has no hunk outside an M id, so nothing else drifted.

Check 3 (Task 6 and Task 11, `full_cycle`). Task 6 line 151 removes the release step of `full_cycle`. Line 159 says the `run.release(cycle)` line is gone and is not an allowed hit. Task 11 line 261 now deletes only `Guarded.release`, the old `decide_resume` and the direct `release_decision` call near line 279. That call is inside `Guarded.release` in `tests/pr_submit/test_merge_guard_scenarios.py`, so nothing is owned twice and nothing is orphaned. `full_cycle` is called only at scenarios lines 499 (`test_acceptance_trace_event_order`, rewritten in Task 6) and 934 (the legacy-fold test, which does not depend on a release). The Task 6 grep still lets the retained old-log rebind test and the `Guarded.release` definition through, as before.

Check 4 (Task 8).
- Depends on: Task 3, 4 and 7 (line 189). `ci-fix-bound.md` exists before Task 8 runs.
- Edit list: the ref, `test_merge_guard_protocol.py` and `test_worker_contract.py` (line 191). Acceptance line 207 runs `-k "classified or stale"`, which matches `test_every_write_verb_hit_is_classified` and `test_classification_table_has_no_stale_entries`.
- Node ids (line 202): all exist in `tests/pr_submit/test_merge_guard_protocol.py`; also found `test_fold_state_is_plain_data`, `test_guard_status_mapping`, `test_failed_engage_reports_unavailable` in `test_merge_guard.py`. No named test is missing.
- Can the acceptance be met at the end of Task 8 without a later fix? Yes. `test_the_calls_are_written_with_keyword_arguments_that_match_the_signature` requires only the required keywords of `resume_decision` to be written, and `applied_edits`, `target_sha` and `cycle_id` have defaults (`merge_guard.py:537-539`), so the ref passes before and after Task 11. `test_resume_row_4_sends_a_ci_cycle_to_the_ci_wait_and_not_to_the_re_trigger` needs `## 7. Resume` and the row 4 text, which Task 8 keeps. The constraint at line 195 matches the scanner at `test_merge_guard_protocol.py:211`.

Check 5 (Task 9 and Task 10 runs). Task 9 line 224 runs seven files in full. The command-file and user-guide pins in `test_merge_guard_protocol.py` read files Task 9 does not edit, so they still pass on the old text, and Task 10 updates them. `test_codex_reviews.py` and `test_cosmos_protocol.py` exist. Of the seven test files these runs name, only `test_merge_guard_protocol.py` and `test_static_grep.py` refer to the ref or the module, so no other pin breaks when Task 8 changes the ref. Task 10 line 244 runs six files and adds `test_cosmos_protocol.py`; it edits no SKILL.md, so `test_codex_reviews.py` is not needed there.

Check 6 (stale-phrase list). The plan never tells Task 8, 9 or 10 to write "while a fix cycle runs" into a scanned file. Live hits today in scanned files, each in text a task rewrites: `SKILL.md:241` (Task 9 flag row), `SKILL.md:306` ("once per cycle id", the Wave 3 guard bullet, Task 9), `refs/merge-guard.md:1` and `:51` (Task 8), `commands/pr-submit.md:55` and `:85` (Task 10), `docs/user-guide/flags.md:184` (Task 10). `merge_guard.py` has no hit. The one place the plan does write the phrase is Task 4's script header (R3), which is outside the scan list.

Check 7 (format). Zero checkbox or numbered-list lines. The REQ ids appear only on `Covers:` lines (lines 50, 76, 99, 119, 140, 155, 175, 199, 221, 241, 267). The schema `workflow-plan/1.2` and the field set are unchanged. Only the slug changed, as the diff shows.

New findings (all origin changed, all Note, none blocking), first two:

R1. Task 1 (line 48) now requires updating the `RunLog.rebuild_state` docstring in `src/superclaude/pr_submit/run_log.py`, but its Edit line (line 38) lists only `merge_guard.py` and three test files. The task text names the owner, so only the file list is wrong. Quote: "`RunLog.rebuild_state` (in `src/superclaude/pr_submit/run_log.py`) updated to name them".

R2. `fsm.py` is in the zero `gh`/`git` token set (`tests/pr_submit/test_static_grep.py:47`, `CORE_PURE_FILES`). Constraints line 22 lists only `merge_guard.py`, `state-machine.md` and `loop-guard.md`, and Task 11 (line 255) does not warn that the new `fsm.py` comment must avoid both words. Quote: "`src/superclaude/pr_submit/fsm.py` (one comment only)".


## Part B, rest (message 3, part 2 of 2, the last part)

R3 (changed, Note). Task 4 (line 113) tells the executor to write "the guard holds the PR as a draft from create or attach until the final decision, not while a fix cycle runs" in the header of an installed script. That is the exact phrase Task 11's stale-text test (line 263) calls stale. It passes only because the script is not in that test's scan list. Quote: "not while a fix cycle runs".

R4 (changed, Note). The "PR body notes" section is demanded by Task 1's body (line 36) and checked in Task 11's acceptance (line 275), but not in Task 1's own acceptance list (lines 53 to 58). Task 1 can be accepted without it, and the gap shows only at the end. Quote: "A not-landed 1153 is not a stop (see Constraints)."

R5 (changed, Note). Task 2 (line 74) tests that a CI payload with a wrong head and one with no required list "reach the core as `ci_green_sha` `None`". The core only sees the derived value, so this repeats the "each required fact set to `None`" test. The real derivation test is in Task 5 (line 138). Quote: "both reach the core as `ci_green_sha` `None`".

## Follow-up candidates (Medium and Note never fail the review)

1. R2: add `fsm.py` to the purity-set sentence in Constraints and Task 11.
2. R1: add `src/superclaude/pr_submit/run_log.py` to Task 1's Edit line.
3. R4: add the "PR body notes" check to Task 1's acceptance.
4. R3: keep the phrase out of the script header, or add the script to the Task 11 scan list.
5. R5: drop or reword the Task 2 clause.
6. Task 11's stale-phrase test should normalise line breaks. The refs wrap at about 100 characters, and the matching phrases wrapped in `fsm.py` and `models.py` are outside the scan list.

verdict: PASS
scoped PASS: changed lines + prior findings; 0 critical or major finding(s) deferred, demoted or withdrawn

What the reviewer covered: the whole candidate and the 138-line diff. All 22 repairs (M4 to M25) are applied. Part B items 1 to 7 were checked against the real files: the named tests under `tests/pr_submit/` (all exist), `merge_guard.py` signatures, the script header, `fsm.py`, `models.py`, `test_static_grep.py`, the scenarios helpers and `source.md` tables 4.3 to 4.5. No command was run and no file was edited.

## Findings block

```findings-v1
{"id":"R1","severity":"MINOR","blocking":false,"category":"plan-consistency","anchor":"the field lists in the docstrings of `fold_draft_guard` and of `RunLog.rebuild_state` (in `src/superclaude/pr_submit/run_log.py`) updated to name them","refs":["TASK-WF-designSpecR1-20261212-013003.md:38","TASK-WF-designSpecR1-20261212-013003.md:48"],"claim":"Task 1 requires a run_log.py docstring edit but its Edit line does not list run_log.py."}
{"id":"R2","severity":"MINOR","blocking":false,"category":"constraint-gap","anchor":"`src/superclaude/pr_submit/fsm.py` (one comment only)","refs":["tests/pr_submit/test_static_grep.py:47","TASK-WF-designSpecR1-20261212-013003.md:22"],"claim":"fsm.py is in the zero gh/git-token purity set, but Constraints and Task 11 do not say the comment rewrite must avoid those words."}
{"id":"R3","severity":"MINOR","blocking":false,"category":"consistency","anchor":"the guard holds the PR as a draft from create or attach until the final decision, not while a fix cycle runs","refs":["TASK-WF-designSpecR1-20261212-013003.md:113","TASK-WF-designSpecR1-20261212-013003.md:263"],"claim":"Task 4 tells the executor to write the exact phrase that Task 11's stale-text test calls stale into an installed script outside its scan list."}
{"id":"R4","severity":"MINOR","blocking":false,"category":"acceptance-coverage","anchor":"A not-landed 1153 is not a stop (see Constraints).","refs":["TASK-WF-designSpecR1-20261212-013003.md:36","TASK-WF-designSpecR1-20261212-013003.md:53","TASK-WF-designSpecR1-20261212-013003.md:275"],"claim":"The PR body notes section is required by Task 1's body but checked only in Task 11's acceptance, not in Task 1's."}
{"id":"R5","severity":"MINOR","blocking":false,"category":"test-value","anchor":"a CI payload whose head differs from the wait SHA and one with no required list both reach the core as `ci_green_sha` `None`","refs":["TASK-WF-designSpecR1-20261212-013003.md:38","TASK-WF-designSpecR1-20261212-013003.md:138"],"claim":"The core takes only the derived value, so this Task 2 test repeats the required-fact-None test; the derivation is tested in Task 5."}
```
