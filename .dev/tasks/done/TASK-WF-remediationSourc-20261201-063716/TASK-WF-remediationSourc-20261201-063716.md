---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261201-063716
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Stop settle.sh from refusing a listed file when the evidence table is large (issue 970)

Source: ./source.md
Goal: A valid closeout verdict that cites a file the evidence lists is accepted whatever the size of the parsed evidence table, a file that is not listed is still refused with no writes, pipefail stays on, and the regression tests fail on the old script and pass on the fixed one.

## Constraints

- Keep set -u -o pipefail at src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh line 34. Do not add set -e, and do not add a blanket "|| true".
- Text in settle.sh, comments included, must hold no em dash, no en dash, no "/home/", no "src/superclaude" and none of the words banned by test_settle_script_source_scan and test_scripts_hold_none_of_the_forbidden_commands in tests/skills/test_closeout_protocol.py.
- Edit only src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh, tests/skills/test_closeout_protocol.py, tests/commands/test_closeout_command.py, tests/skills/test_worker_contract.py (one row, Task 4) and, optionally, docs/designs/sc-closeout.md. The .claude mirror copies come from make sync-dev and are never staged.
- The new tests build their evidence with the existing fake gh harness (Scratch, make_world, add_extra_pr); nothing writes to a real GitHub issue, report entry or Orca task.
- The existing tests that must stay green: test_settle_script_source_scan, test_scripts_hold_none_of_the_forbidden_commands, test_verdict_cites_only_facts_in_the_evidence (case a_file_the_pr_does_not_list), test_verdict_with_cited_facts_that_are_in_the_evidence_passes (it holds the existing truncated-list case) and every test in tests/commands/test_closeout_command.py.
- Plugin delivery parity follows Option A (record and pin the absence of a plugin mirror) unless the issue owner records Option B; the plan does not add a plugin copy.
- Line 616 and the write-verb table: branch (a) is recorded. The line 616 conversion stays, because the issue asks for all 15 pipelines, and the one pinned row for that line in tests/skills/test_worker_contract.py (WRITE_VERB_CLASSIFICATION, key text at line 3589) is replaced with the new line text. This departs from the Files list of ./source.md, which omits that test file. If the issue owner prefers branch (b), line 616 is kept as it is: remove it from Task 4 and mark its row of the Task 8 audit table 'kept: its text is pinned by the write-verb test', before Task 4 starts.

## Phase 1: Write the failing tests first

## Task 1: Add the large-table accept and refuse tests to tests/skills/test_closeout_protocol.py

Add the new tests to tests/skills/test_closeout_protocol.py after test_verdict_with_cited_facts_that_are_in_the_evidence_passes (about line 2280), reusing make_world, add_extra_pr, cites, issue_with_verdict, verdict_text and _no_write_and_refused. Add a helper that calls make_world and then add_extra_pr for 9 extra merged PRs numbered 35 to 43, each with exactly 100 unique paths of about 200 characters (for example f"pkg{n}/" + "d" * 180 + f"/f{i:03d}.py"), so the parsed evidence table is about 185 KB; a tenth extra PR must not be added because it makes the evidence step set truncated=yes. Paths must not contain a comma or a semicolon. If building that table is slow or the harness limits it, use at least 70 KB (5 or 6 extra PRs); the 4-extra-PR table of about 35 KB that the probe already showed refused is the minimum red-first case.

Add test_verdict_accepts_a_listed_file_when_the_evidence_table_is_large, parametrized with four cases: target_first (cites PR #34: a.py), middle_pr (cites the first path of PR #39), target_and_linked (cites PR #34: a.py, b.py and the first path of PR #36 with PR #36 given as a linked_pr in the checked list), and last_file_of_last_pr (cites the last path of PR #43; this case is the over-fix guard and passes before and after the fix). Each case expects exit code 0, how=closed_now, the two writes issue comment then issue close, and no "verdict refused" on stderr.

Add test_verdict_still_refuses_an_unlisted_file_when_the_evidence_table_is_large, parametrized with three cases: an absent file zzz.py, a listed path with its last character cut off, and a file that is listed only under another PR; each uses _no_write_and_refused (exit code 1, why=no_verdict, zero writes) and asserts stderr is not empty. Before adding a case with a path that holds a space or another unusual character, read VERDICT_AWK (settle.sh lines 389 to 522) and EVIDENCE_TABLE_AWK (lines 524 to 535) and add that case only if both accept such a path; otherwise leave it out and say so in the test docstring. Do not add a truncated-list case: the existing case at lines 2265 to 2271 covers it.

Run the new tests on the UNFIXED settle.sh before any script edit and write the output to ./artifacts/t1-unfixed-run.log with a one-line note of which cases failed. Before any edit to the two test files, run uv run mypy tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py and write the output to ./artifacts/t1-mypy-before.log.

Acceptance criteria:
- tests/skills/test_closeout_protocol.py holds test_verdict_accepts_a_listed_file_when_the_evidence_table_is_large with the four named cases and test_verdict_still_refuses_an_unlisted_file_when_the_evidence_table_is_large with the three named cases, and no existing test is edited.
- ./artifacts/t1-unfixed-run.log records the run on the unfixed script: target_first, middle_pr and target_and_linked fail with exit code 1, why=no_verdict and "verdict refused" on stderr (predicted; the log records what actually happened), last_file_of_last_pr passes, and all three refusal cases pass.
- The table size of the helper is recorded in the log in bytes, with the fallback size used if the 185 KB build was not used.
- make lint reports no new error for tests/skills/test_closeout_protocol.py.

## Task 2: Add the many-references links tests to tests/skills/test_closeout_protocol.py

Depends on: Task 1

Add test_links_stay_closing_when_the_pr_body_holds_many_references to tests/skills/test_closeout_protocol.py, next to the tests of Task 1. It builds the world with make_world(scratch, state="CLOSED", closing=False, body="Fixes #12\n" + "#7 " * 21000), runs run_issue(scratch, "--issue", "12") and expects links=closing and how=already_closed through _expect_line. The explicit --issue 12 is required: without it find_issue takes candidates from the body references and escalates (several_issues at settle.sh lines 279 to 281, or a lookup failure at line 266) before the line 285 to 288 checks run. Add a second case in the same test with body="#12 " + "#7 " * 21000 expecting links=refs, so the refs check at line 288 is covered. Before the script fix the predicted result of both cases is links=none because the early-exit grep at lines 286 and 288 returns status 141; run the tests on the UNFIXED script and write the output to ./artifacts/t2-unfixed-run.log, noting the actual result.

Acceptance criteria:
- tests/skills/test_closeout_protocol.py holds the links test with both body variants and an explicit run_issue(scratch, "--issue", "12") call.
- ./artifacts/t2-unfixed-run.log records the unfixed-script result of both cases; if the prediction links=none does not hold, the log says what happened and the test is adjusted until it fails for the right reason on the unfixed script.
- make lint reports no new error for tests/skills/test_closeout_protocol.py.

## Phase 2: Fix settle.sh

## Task 3: Replace the five status-consuming pipelines in src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh

Depends on: Task 2

Edit these five lines of src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh so the input reaches grep through a here-string and no printf writer process exists. Line 586: if ! grep -Fxq -- "F$TAB$num$TAB$f" <<<"$table"; then (the reported failure). Line 140: replace "! printf '%s\n' "$known" | grep -Fxq -- "$why"" with "! grep -Fxq -- "$why" <<<"$known"". Lines 285 and 286: if grep -Fxq -- "$ISSUE_N" <<<"$cl_nums" || grep -Fxq -- "closing $ISSUE_N" <<<"$body_lines"; then. Line 288: elif grep -Fxq -- "refs $ISSUE_N" <<<"$body_lines"; then. Keep every other character of those lines, the surrounding braces and the exit status logic unchanged. Here-strings already exist at lines 611 and 782 as precedent. Do not touch line 34. Add no comment text, or only comment text that obeys the Constraints.

Acceptance criteria:
- Lines 140, 285, 286, 288 and 586 of settle.sh no longer contain "printf" feeding grep, line 34 still reads set -u -o pipefail, and bash -n on settle.sh reports no error.
- Re-running the Task 1 and Task 2 tests on the fixed script: every accept case and both links cases pass, every refusal case still passes; the output is written to ./artifacts/t3-fixed-run.log.
- test_settle_script_source_scan and test_scripts_hold_none_of_the_forbidden_commands pass.
- Callers still work: verdict_load is called at line 812, find_issue at line 787 and cmd_check at line 1193 (the only call sites, per ./artifacts/codegraph-grounding.md), and the existing tests in tests/skills/test_closeout_protocol.py for the issue, check and verdict steps pass.

## Task 4: Convert the ten assignment-form early-exit sites in src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh

Depends on: Task 3

These ten sites do not cause the refusal (the captured value is correct and the status is unused), so each conversion must give byte-identical output. Edit each named line explicitly. Line 130: build the value from a here-string and read all input, line=$(grep -E "^$item " <<<"$input" | sed -n 1p). Line 139: why=$(tr ' ' '\n' <<<"$line" | sed -n 's/^why=//p' | sed -n 1p). Line 304: hit=$(awk -F'\t' -v l="$login" '$1 == l {print $2; exit}' <<<"$PERM_CACHE") (the original printf had no trailing newline and the here-string adds one blank record; an empty key cannot match a non-empty login, so the result is unchanged). Line 559: err=$(grep '^ERR ' <<<"$out" | sed -n 1p). Lines 572, 583 and 595: feed "$table" to the existing awk program by here-string instead of printf, keeping the awk program text including exit unchanged. Line 616: capture the gh api output first (name=$(gh api "users/$login" --jq .name </dev/null 2>/dev/null)), then keep only its first line with parameter expansion (name=${name%%$'\n'*}) and strip carriage returns (name=${name//$'\r'/}), so the former tr -d '\r' step is preserved. Put the gh api capture on its own line, and replace the key text at tests/skills/test_worker_contract.py line 3589 (the old text of line 616) with that capture line's exact stripped text, keeping the row's value unchanged. Line 783: PR_TITLE=$(jq -r '.title // ""' <<<"$PRJ") followed by PR_TITLE=${PR_TITLE%%$'\n'*}. Line 1044: word=$(sed -n 1p <<<"$out" | awk '{print $1}'). For every site check that empty input, input with no match, a missing trailing newline and an empty first line give the same result as before, and that no here-string or comment adds a banned word or dash. Then run make sync-dev (stage src/ only, never the .claude copies).

Acceptance criteria:
- The ten lines 130, 139, 304, 559, 572, 583, 595, 616, 783 and 1044 read as specified above, bash -n reports no error, and set -u -o pipefail at line 34 is unchanged.
- The whole closeout test files pass: tests/skills/test_closeout_protocol.py and tests/commands/test_closeout_command.py, output in ./artifacts/t4-closeout-run.log.
- uv run pytest tests/skills/test_worker_contract.py -k "write_verb or classification" -v passes, output in ./artifacts/t4-worker-contract-run.log: test_every_write_verb_hit_is_classified and test_classification_table_has_no_stale_entries both pass with the replaced row.
- make sync-dev has run and make verify-sync passes.
- Callers still work: line 130 and 139 are inside cmd_check (called at line 1193), 559 inside verdict_load (812), 572, 583 and 595 inside verdict_load, 304 inside the permission lookup used by the marker gate, 616 inside merger_name, 783 inside the issue step, 1044 inside the entry step; the tests of those steps (check, marker gate, issue, entry) pass unchanged.

## Phase 3: Guard tests and the plugin decision

## Task 5: Add the static early-exit-pipe scan test to tests/skills/test_closeout_protocol.py

Depends on: Task 4

Add test_settle_script_has_no_early_exit_pipe_from_printf to tests/skills/test_closeout_protocol.py next to test_settle_script_source_scan. It reads SETTLE text and fails for any non-comment line in which a printf writer is piped into an early-exit reader: grep with any flag group containing q or --quiet, head with -n or a number, or awk whose program holds exit. It must not flag grep with a file argument (lines 163, 169, 173, 183 and 320 of settle.sh) or command-writer pipelines that remain. The test text and docstring must not contain an em dash, an en dash or any banned word of the source scans if the test file is also scanned by them.

Acceptance criteria:
- The test passes on the fixed settle.sh with zero hits.
- Running the same pattern against the old script text (git show of the commit before this change, for example HEAD:src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh) reports the status-consuming sites, and the result is written to ./artifacts/t5-old-script-scan.log.
- make lint reports no new error for tests/skills/test_closeout_protocol.py.

## Task 6: Record the plugin parity decision with a pin test in tests/commands/test_closeout_command.py

Add test_closeout_has_no_plugin_mirror to tests/commands/test_closeout_command.py after test_boundaries_match_the_skill_will_do_and_will_not_do (about line 114), using ROOT (line 9). The test name contains "plugin" so that pytest -k plugin selects it. Use direct assertions, not checks inside an is_dir branch (the model test tests/cli/test_issue_body_templates.py lines 78 to 97 can pass vacuously): assert the canonical src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh exists and is executable (os.access with X_OK); assert plugins/superclaude/skills holds no directory whose name starts with sc-closeout; assert plugins/superclaude/commands holds no closeout.md. The docstring states that plugins/superclaude/ is a hand-maintained partial mirror, that the closeout skill ships through superclaude install and superclaude update, and that if a mirror is ever added this test must be replaced by a byte-parity test over scripts/settle.sh. The design document docs/designs/sc-closeout.md already records this decision at line 530 ("Not changed, and why: ... the plugin mirror holds no command or skill of this kind beyond the routing guide copy"), and tests/commands/test_routing_plugin_parity.py line 38 already pins the routing guide copy. Optionally append one clause to the line 530 sentence saying that test_closeout_has_no_plugin_mirror pins the absence; add nothing else to that document. Then run make build-plugin and compare any plugin copy of settle.sh byte for byte with the canonical script; if no plugin copy exists, write that finding to ./artifacts/t6-build-plugin.log and do not count it as a parity pass. Record in the same log that plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md line 297 advertises /sc:closeout although the plugin ships no closeout command.

Acceptance criteria:
- uv run pytest tests/commands/test_closeout_command.py -k plugin passes, and all other tests in that file still pass.
- ./artifacts/t6-build-plugin.log holds the make build-plugin result, the byte comparison result or the statement that no plugin settle.sh exists, and the HOW-WE-WORK.md line 297 finding.
- make lint reports no new error for tests/commands/test_closeout_command.py.

## Phase 4: Evidence for the pull request

## Task 7: Replay the PR 964 verdict through the old and the fixed script in an isolated harness

Depends on: Task 4

Look for the saved evidence.md and verdict of the PR 964 closeout (the evidence step prints a dir= value under a private temporary directory); if they exist, use them. If they cannot be recovered, reconstruct the PR 964 records with the fake gh harness: a merged target PR 964 and its linked PR records, with the files tests/skills/test_model_alias_policy.py and docs/reference/model-aliases.md listed under PR 964 among enough other file records to put the parsed table above the 17.6 KB failure step, and a done verdict citing those two files; label the replay as reconstructed. Write the replay as a pytest file at ./artifacts/t7-replay.py (task-owned evidence, not added to the repository suite) that runs the old script (a copy of the skill directory made from git show of the commit before this change) and the fixed script through the same harness with no live writes. Record the evidence table size first. Write the outcome to ./artifacts/t7-replay.md.

Acceptance criteria:
- ./artifacts/t7-replay.md states whether the artifacts were recovered or reconstructed, the evidence table size in bytes, the old-script result (expected: refusal with why=no_verdict) and the fixed-script result (expected: ISSUE settled) for both cited files, and that no live GitHub, issue or Orca write happened.
- ./artifacts/t7-replay.py runs with uv run pytest and its result matches the table in t7-replay.md.

## Task 8: Write the pull request body material in ./artifacts/t8-pr-body.md and record the gate results

Depends on: Task 7

This task also needs the Task 6 results (./artifacts/t6-build-plugin.log), which exist before Task 7 in plan order. Write ./artifacts/t8-pr-body.md with: a 15-row audit table with the columns site, form, status consumed or not, input size class, decision (rows for lines 140, 285, 286, 288 and 586, which consume their pipeline status, and for lines 130, 139, 304, 559, 572, 583, 595, 616, 783 and 1044, which do not), stating plainly that the ten assignment-form sites are not the cause; the plugin parity decision (Option A recorded and pinned, Option B documented as the alternative, the parity item stays open until the issue owner records A or B); the fact that existing installs get the fix only after superclaude update or superclaude install --force; the unfixed and fixed results of the new tests from ./artifacts/t1-unfixed-run.log and ./artifacts/t3-fixed-run.log; the PR 964 replay result from ./artifacts/t7-replay.md; and the follow-ups (the find | head -5 pipe at src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh line 126 under set -euo pipefail; distinguishing grep status 1 from 2 or a failed here-string write; the HOW-WE-WORK.md line 297 gap). Run the whole gate list and write the results to ./artifacts/t8-gates.log: uv run pytest, make lint, make verify-sync and bash -n on settle.sh, and uv run mypy tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py, run once at the start of Task 1 before any edit (output in ./artifacts/t1-mypy-before.log) and once now.

Acceptance criteria:
- ./artifacts/t8-pr-body.md exists with the 15-row audit table, the plugin decision, the install propagation fact, the test and replay results and the follow-ups.
- ./artifacts/t8-gates.log shows uv run pytest, make lint, make verify-sync and bash -n on settle.sh each passing. A failure not caused by this change is logged together with the same failure on the commit before this change, and stops the task for the owner's decision. A failure caused by this change is fixed before the task is done.
- ./artifacts/t8-gates.log holds the mypy run of the gate list, and it shows no error that ./artifacts/t1-mypy-before.log lacks; if mypy cannot check these files, the log says why and the owner accepts that statement in place of the run.
- The files changed by this plan are limited to src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh, tests/skills/test_closeout_protocol.py, tests/commands/test_closeout_command.py, tests/skills/test_worker_contract.py (one row), optionally docs/designs/sc-closeout.md, and the files of this package.

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked or advisory closure, spec section 5.4.)
- The closure stays NOT PROVEN until the proofs below exist: a fix-applied replay through settle.sh issue that returns code 0 and ISSUE settled (Task 7), the large-table positive, sibling-negative and mixed cases failing before and passing after the fix (Tasks 1, 2 and 3), and an independent review of the fixed script (the pre-review of this plan, the final review by sc:implement and sc:reflect in post mode).
