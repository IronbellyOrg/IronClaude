# Reflect report: pre-execution review of plan TASK-WF-remediationSourc-20261201-051840 (issue 970)

```yaml
contract_version: 1.9.0
status: partial                # forced by the dropped-citation rule: the validator dropped 1 citation (G-1 below); it was corrected in this report before release
mode: pre
tier_reached: 2
confidence_calibrated: 0.82    # mean of the three blind-calibrated reviewer cards (0.78, 0.84, 0.83); the Tier 1 card scored 0.78
citations_total: 145           # the validator's own tally (about 145); approximate
citations_revalidated: 143     # the validator's own tally (about 143); approximate
citations_dropped: 1           # sample-count
citations_dropped_extrapolated: 1   # round(1 x 145 / 143)
citations_inferred: 4          # claims tagged [INFERRED]: B1 (the inference about line 528), D3, N1, N2
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
coverage_pct: null
coverage_pct_union: 0.8667
user_decision_required: true   # B1 waits for the owner's choice of branch (a) or (b)
needs_human_decision: false    # the one grounding gap (G-1) is closed by the correction in this report; see Limits for the template rule this departs from
regression_present: false      # UC-1: no completed work exists to regress
verdict: refactor
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 143`: size of the re-Read sample (at most citations_total, 145); the validator re-read nearly every citation and could not give exact counts.
> - `citations_dropped: 1`: drops observed in the sample only. This is the field that gates promotion (§14.5.2 condition 6a; promotion applies to post-execution runs only, so it does not apply to this pre-execution review).
> - `citations_dropped_extrapolated: 1`: population-level estimate, `round(1 x 145 / 143)`. Recording-only.
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## Summary

**Verdict: refactor the plan before running it.** The fix itself is sound and the plan's tests are well built. Three Blocking findings (problems that would make the plan fail or pass wrongly) and three Medium findings stand, plus six Notes. This is an advisory review; it changed nothing in the plan.

What is sound, checked against the real files: all 15 early-exit pipelines in settle.sh match the plan's line numbers; the plan's red-first predictions hold at bash level (a probe of the old pipe pattern, run in bash alone on a 180 KB table shaped like the evidence table, refused 100 of 100 times for the first file of each of the ten PRs, which sit from the very start to about nine tenths of the table, and 0 of 100 times for the very last file; the here-string form never refused; `.dev/reflect/pre-remediationSourc-20261201052421/artifacts/probe-sigpipe-offsets.md:9-21`; it was not run through the real test harness, `:23`); the links test input really is about 147 KB because the reference extractor does not remove duplicates (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:229-241`); and the already-closed path returns before any verdict is read (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:791-798`, `:812`).

The three blockers:

- **B1, an unseen test breaks.** Task 4 rewrites settle.sh line 616, but the exact text of that line is a key in a table in `tests/skills/test_worker_contract.py:3586-3590`. After the rewrite two tests there fail (`:3639-3648`). The plan may not edit that file and runs only the closeout tests until its last task, so the failure would first appear at the final full test run.
- **B2, a red gate can count as done.** Task 8's acceptance (plan line 123) accepts "the exact failure" in the gate log, while the spec (`source.md:25`) says the gates pass. B1's failure would satisfy that bullet.
- **B3, nothing checks types.** The spec asks for no new type errors (`source.md:31`); `make lint` runs ruff only (`Makefile:48-50`) while mypy is configured (`pyproject.toml:209`).

**Decision needed on B1 (nobody on the review panel could make it alone).** There are two ways out and each departs from one spec line: (a) edit the one table row in `tests/skills/test_worker_contract.py`, which departs from the "Files" list at `source.md:30`; (b) leave line 616 as it is, which departs from `source.md:16`, which prescribes the 616 rewrite. My recommendation is (a). The issue, as this run's summary of it records, asks for the early-closing pipe to be removed at line 586 "and at the other 14 early-exit pipelines" (`.dev/issues/970/issue-summary.md:11`, a summary of the issue, not its text), and line 616 is one of the 14, whereas the "Files" list came from this run's diagnosis, not from the issue's author. Choosing (a) costs one edited row in one extra file and keeps the issue's request whole. If you choose (b) instead, the audit table in the PR body must show line 616 as "kept: its text is pinned by the write-verb test".

## Findings

| id | grade | category | claim (one line) | citations (file:line, re-Read) | consequence if corrected | exact plan change | grounded or [INFERRED] | source variants |
|---|---|---|---|---|---|---|---|---|
| B1 | Blocking (Decision) | dependency | Task 4 rewrites settle.sh line 616, whose exact text is a key in WRITE_VERB_CLASSIFICATION in tests/skills/test_worker_contract.py, a file the plan may not edit. After Task 4, test_every_write_verb_hit_is_classified and test_classification_table_has_no_stale_entries fail. The failure first shows at Task 8's full uv run pytest gate, because Task 4 runs only the closeout test files. Both ways out depart from a spec line (invariant probe INV-002), so the choice is the owner's: editing the table row departs from source.md:30 (the change is limited to the Files list, source.md:14-20, which omits that test file); leaving line 616 unconverted departs from source.md:16, which prescribes the 616 rewrite. | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:616; tests/skills/test_worker_contract.py:2203-2207 (AUDIT_ROOTS includes src/superclaude/skills), :2211-2213 (WRITE_VERB_RE matches gh api), :2264 (the key is line.strip()), :3586-3590 (the pinned key, its text at :3589), :3639-3648 (the two tests); plan:21, :24, :73, :77, :119, :123, :124; source.md:14-20, :16, :30; docs/designs/sc-closeout.md:528 | Task 4 carries a recorded decision; with either branch the Task 8 gate can pass, and the spec line departed from is on record. | (1) Add a Constraints bullet after plan:24, in the same form as the Option A/B line: "Line 616 and the write-verb table: the issue owner records branch (a) or (b) before Task 4. Either branch departs from one spec line, and the record names it." (2) Only if the owner records branch (a), recommended because docs/designs/sc-closeout.md:528 lists this table among the files to edit, one new row for each line of the skill's files that the write-verb audit matches, and [INFERRED] a rewritten line needs its row rewritten; this branch departs from source.md:30: add tests/skills/test_worker_contract.py to plan:21 and plan:124; in plan:73 put the gh api capture on its own line and replace the key at tests/skills/test_worker_contract.py:3589 with that line's exact stripped text; add to plan:77 that `uv run pytest tests/skills/test_worker_contract.py -k "write_verb or classification"` passes. (3) Only if the owner records branch (b), which departs from source.md:16: remove line 616 from plan:73, :76 and :79, and mark its row of the Task 8 audit table (plan:119) "kept: its text is pinned by the write-verb test". Neither branch is a change the plan author can make alone. | grounded (orchestrator-verified; re-read in this merge) | Variant 3 (F1, with its Round 2 branch wording). Not raised by Variant 1 (its card checked only the output of line 616) or Variant 2. Invariant probe: INV-001 (no other outside check breaks), INV-002 (the owner decision). |
| B2 | Blocking (Decision) | wrong-claim | Task 8's acceptance accepts a gate log showing "the exact failure" and requires a note only when the failure is not caused by this change, so a failure caused by this change (B1 is one) still satisfies the bullet, while source.md:25 says the gates pass. | plan:123; source.md:25 | A red gate can no longer be recorded as done; B1's failure would stop Task 8. | Replace plan:123 with "./artifacts/t8-gates.log shows uv run pytest, make lint, make verify-sync and bash -n on settle.sh each passing. A failure not caused by this change is logged together with the same failure on the commit before this change, and stops the task for the owner's decision. A failure caused by this change is fixed before the task is done." | grounded | Variant 2 (QA-2). |
| B3 | Blocking (Missing) | coverage-gap | source.md:31 asks for no new lint or type errors; the plan's checks run make lint, which runs the architecture check and ruff only, and no step checks types, although mypy is a dev dependency with a [tool.mypy] section. | source.md:31; Makefile:48-50; pyproject.toml:55, :209-211; plan:42, :53, :92, :101, :119, :123 | The type-error half of source.md:31 gets observable evidence. | Add to Task 8's gate list (plan:119) and acceptance (plan:123): "uv run mypy tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py, run on the commit before this change and after it; t8-gates.log shows no error in the after-run that the before-run lacks. If mypy cannot check these files, the log says why, and the owner accepts that statement in place of the run." | grounded | Variant 2 (QA-3). |
| D1 | Medium | dependency | Task 8 lists only "Depends on: Task 7", yet its body consumes the Task 6 log and its full uv run pytest gate runs the Task 5 and Task 6 tests; Task 7 depends only on Task 4 and Task 6 has no dependency line, so neither Task 5 nor Task 6 is an ancestor of Task 8. | plan:85, :94-96, :107, :117, :119 | Scheduling by the dependency lines keeps the order the prose already assumes; no decision changes. | plan:117 becomes "Depends on: Task 5, Task 6, Task 7". | grounded | Variant 1 (A1), Variant 2 (QA-4). |
| D2 | Medium | unpassable-check | Task 4's acceptance and caller list name lines 783, 1044, 812 and 1193 by their numbers before the edit, but Task 4's own edits turn line 616 into up to three statements and line 783 into two, so on separate lines those numbers point at other text and the literal check fails a correct edit; Task 3's check and caller list (which also names line 787) drift the same way if lines 285 and 286 are joined. | plan:64, :67, :73, :76, :79; src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:285-288, :616, :783 | The acceptance bullets stop failing correct edits; each site stays identified by the code the plan quotes. | At plan:64, :67, :76 and :79 add "(line numbers as before Task 3)" after the numbers, and identify each site by the code quoted in the task body; for example plan:76 reads "The ten sites quoted above (lines 130, 139, 304, 559, 572, 583, 595, 616, 783 and 1044 as before Task 3) read as specified ...". Optional, from Variant 1: edit from the bottom of the file up. | grounded | Variant 3 (F2), Variant 1 (A2). Dissent: Variant 2 holds Note. |
| D3 | Medium | unpassable-check | Task 1's fallback (5 or 6 extra PRs, or the 4-extra minimum) gives no PR numbers, while the cases cite PRs #36, #39 and #43; numbered from 35 as in the 9-extra build, a 5 or 6 PR fixture stops at 39 or 40 and a 4 PR one at 38, so last_file_of_last_pr, and with 4 extras also middle_pr, cite PRs the fixture lacks. | plan:30, :32 | A smaller fixture still runs every named case. | Append to plan:30: "Any smaller fixture keeps PRs 36, 39 and 43, with 39 between other extra PRs and 43 last, and every cited path is taken from the fixture actually built." | grounded for the plan text; [INFERRED] that the fallback would be numbered from 35 | Variant 2 (QA-1). |
| N1 | Note | other | Task 5's old-script check says only that the scan "reports the status-consuming sites" and states no expected set; the count depends on the pattern: 13 lines when an early-exit reader anywhere after printf on the line counts, 10 when only the reader directly after printf counts (lines 130, 139 and 559 drop out), and a pattern keyed on `printf '%s\n'` also misses line 304, which uses `printf '%s'`. Lines 616 and 783 have command writers and never match. | plan:87, :91; src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:130, :139, :140, :285, :286, :288, :304, :559, :572, :583, :586, :595, :1044 | The old-script log can be checked against a stated list; no decision changes. | Append to plan:91: "The log lists the exact old-script lines found. With a pattern that counts an early-exit reader anywhere after printf on the line, they are 130, 139, 140, 285, 286, 288, 304, 559, 572, 583, 586, 595 and 1044 (13); a narrower pattern is logged with its own list and the reason." | grounded for the sites; the count for a given pattern is [INFERRED] until the pattern is written | Variant 1 (A3), Variant 2 (wording position: the plan says neither "only" nor a count); invariant probe INV-004. |
| N2 | Note | coverage-gap | The Task 8 follow-up list omits that the fix and the SIGPIPE measurements were exercised only on bash 5.2.37. | plan:119; .dev/reflect/pre-remediationSourc-20261201052421/artifacts/probe-sigpipe-offsets.md:5, :23 | The PR body states the tested bash version; no check depends on it, because a here-string starts no writer process. | Add to the follow-ups in plan:119: "the fix and the SIGPIPE measurements were run only on bash 5.2.37". | grounded (the behaviour on other versions is [INFERRED]) | Variant 3 (F3). |
| N3 | Note | other | Task 6's test uses os.access with X_OK, but tests/commands/test_closeout_command.py imports only re and Path. | plan:96; tests/commands/test_closeout_command.py:6-7 | The executor adds the import without a lint round trip. | In plan:96, after "os.access with X_OK", add "(add import os to the file's imports)". | grounded | Variant 1 (A4). |
| N4 | Note | other | Task 7 does not say where the old-script copy of the skill folder goes; under ./artifacts it would be staged with .dev/tasks and commit a second, stale settle.sh. The gates are unaffected: ruff excludes .dev/ and pytest collects only tests/. | plan:109; pyproject.toml:108-109, :179-180 | No stale copy of settle.sh is staged. | In plan:109, after "a copy of the skill directory made from git show of the commit before this change", add "written to a private mktemp directory outside the repository and removed afterwards, never under ./artifacts". | grounded | Variant 3 (F4). |
| N5 | Note | other | Task 5's scan reads one line at a time, so a printf pipeline continued onto the next line would be missed; settle.sh has none today (the continued pipelines at 127-128 and 203-204 are not fed by printf, and 285-286 is split at the or-operator with each pipe on one line). | plan:87; src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:127-128, :203-204, :285-286 | The limit is written where the next editor of the test will see it. | Append to plan:87: "The test docstring states that the scan reads one line at a time and would miss a printf pipeline continued onto the next line." | grounded | Variant 3 (F5). |
| N6 | Note | wrong-claim | plan:30 says a tenth extra PR "makes the evidence step set truncated=yes"; in the harness it does not: settle.sh asks the search for --limit 10, the fake gh pr list returns rows[:limit], make_world lists the target PR 34 first and leaves the timeline empty, and add_extra_pr appends, so a tenth extra PR is cut off, the candidate count stays 9 and truncated stays no. The instruction itself is harmless. | plan:30; src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:888, :912-918; tests/skills/test_closeout_protocol.py:197-201, :1130, :1133-1140, :2174 | The plan's stated reason matches what the harness does; the fixture does not change. | In plan:30 replace "a tenth extra PR must not be added because it makes the evidence step set truncated=yes" with "a tenth extra PR must not be added: settle.sh asks the search for at most 10 pull requests (settle.sh line 888), so with the target listed first a tenth extra PR would be left out of the evidence without notice". | grounded (orchestrator-verified) | None of the three variants; invariant probe INV-003 with orchestrator verification. |

## Recommendations

All plan lines below are lines of `.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-051840/TASK-WF-remediationSourc-20261201-051840.md`.

### Recommendation R-001: Record the line 616 decision and make Task 4 carry it

- **File:** the plan (lines 21, 24, 73, 77, 119 and 124); and, if branch (a) is chosen, `tests/skills/test_worker_contract.py` (line 3589).
- **Change:** add a Constraints bullet after plan line 24 that records branch (a) or (b). For branch (a): add `tests/skills/test_worker_contract.py` to plan lines 21 and 124, put the `gh api` capture of line 616 on its own line in plan line 73, replace the key at `tests/skills/test_worker_contract.py:3589` with that line's exact stripped text, and add the pinned-table test run to plan line 77. For branch (b): remove line 616 from plan lines 73, 76 and 79 and mark its audit row in plan line 119 "kept: its text is pinned by the write-verb test".
- **Verifier:** `uv run pytest tests/skills/test_worker_contract.py -k "write_verb or classification" -v` passes after Task 4 under either branch.
- **Linked finding(s):** B1
- **Priority:** P0

### Recommendation R-002: Make Task 8 require passing gates

- **File:** the plan (line 123).
- **Change:** replace the bullet with the wording in finding B2: all four gates pass; a failure not caused by this change is logged next to the same failure on the commit before this change and stops the task for the owner; a failure caused by this change is fixed first.
- **Verifier:** re-read plan line 123; `t8-gates.log` shows each of `uv run pytest`, `make lint`, `make verify-sync` and `bash -n` passing.
- **Linked finding(s):** B2
- **Priority:** P0

### Recommendation R-003: Add a type check to Task 8

- **File:** the plan (lines 119 and 123).
- **Change:** add `uv run mypy tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py` to the gate list, run on the commit before this change and after it; the log shows no after-run error that the before-run lacks; if mypy cannot check these files the log says why and the owner accepts that statement.
- **Verifier:** `t8-gates.log` holds both mypy runs.
- **Linked finding(s):** B3
- **Priority:** P0

### Recommendation R-004: Make Task 8 depend on Tasks 5, 6 and 7

- **File:** the plan (line 117).
- **Change:** `Depends on: Task 7` becomes `Depends on: Task 5, Task 6, Task 7`.
- **Verifier:** re-read plan line 117.
- **Linked finding(s):** D1
- **Priority:** P1

### Recommendation R-005: Say that the line numbers in Tasks 3 and 4 are the numbers before the edit

- **File:** the plan (lines 64, 67, 76 and 79).
- **Change:** add "(line numbers as before Task 3)" after the numbers and identify each site by the code quoted in the task body.
- **Verifier:** re-read plan lines 64, 67, 76 and 79.
- **Linked finding(s):** D2
- **Priority:** P1

### Recommendation R-006: Keep PRs 36, 39 and 43 in any smaller fixture

- **File:** the plan (line 30).
- **Change:** append "Any smaller fixture keeps PRs 36, 39 and 43, with 39 between other extra PRs and 43 last, and every cited path is taken from the fixture actually built."
- **Verifier:** `uv run pytest tests/skills/test_closeout_protocol.py -k large -v` runs all seven new cases whichever fixture size is used.
- **Linked finding(s):** D3
- **Priority:** P1

### Recommendation R-007: Apply the six wording and follow-up fixes

- **File:** the plan (lines 30, 87, 91, 96, 109 and 119).
- **Change:** name the expected old-script hit set in Task 5 (N1, line 91); add the bash 5.2.37 follow-up (N2, line 119); add `import os` to the Task 6 text (N3, line 96); say where the old-script copy of the skill folder goes (N4, line 109); state the line-at-a-time limit of the scan in the test docstring (N5, line 87); correct the stated reason for "no tenth extra PR" (N6, line 30).
- **Verifier:** re-read the six lines; none changes a task's result.
- **Linked finding(s):** N1, N2, N3, N4, N5, N6
- **Priority:** P2

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/troubleshoot/bug-closeout-settle-refuses-verdict-20261201042925/REPORT.md | source.md:3 | none (best: Constraints) (share 0.24, none) |
| INF-002 | The fix reads the table without a writer process (a here-string) at settle.sh line 586 and at the four sibling pipelines whose status is tested in an if (lines 140, 285, 286, 288). | source.md:9 | Task 3 (share 0.70, containment) |
| INF-003 | pipefail stays on, with no set -e and no blanket "\|\| true". | source.md:9 | Constraints (share 0.86, containment) |
| INF-004 | The issue also lists ten assignment-form early-exit pipelines (lines 130, 139, 304, 559, 572, 583, 595, 616, 783, 1044). They do not cause the refusal (the captured value stays correct and the status is unused) and are converted as behavior-neutral hygiene inside the issue's stated scope. | source.md:10 | Task 4 (share 0.69, containment) |
| INF-005 | Regression tests use evidence tables far above the failure threshold and must fail on the old script and pass on the fixed one. | source.md:11 | none (best: Task 1) (share 0.50, none) |
| INF-006 | The plugin delivery parity item of the issue is an owner decision (Option A: record and pin the absence of a plugin mirror, the default; Option B: add a mirror with a byte-parity test). | source.md:11 | Constraints (share 0.71, containment) |
| INF-007 | src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh: the five status-consuming pipelines (line 586 required; lines 140, 285, 286, 288 same defect class) become here-string reads, for example if ! grep -Fxq -- "F$TAB$num$TAB$f" <<<"$table"; then at line 586. | source.md:16 | Task 3 (share 0.83, containment) |
| INF-008 | The ten assignment-form sites (awk exit at 304, 572, 583, 595; head -n 1 at 130, 139, 559, 1044) become here-strings. | source.md:16 | Task 4 (share 0.80, containment) |
| INF-009 | The two sites whose writer is a command (616 gh api, 783 jq) capture the output first and take the first line with parameter expansion; line 616 keeps its tr -d '\r' step. | source.md:16 | Task 4 (share 0.74, containment) |
| INF-010 | No comment text may contain a dash character, "/home/", "src/superclaude" or any word banned by the source-scan tests. | source.md:16 | Constraints (share 0.67, containment) |
| INF-011 | tests/skills/test_closeout_protocol.py: new tests placed after test_verdict_with_cited_facts_that_are_in_the_evidence_passes. | source.md:17 | Task 1 (share 0.92, containment) |
| INF-012 | A helper builds 9 extra merged PRs of 100 unique paths of about 200 characters (about 185 KB, unmeasured; fall back to at least 70 KB; the 35 KB with 4 extra PRs case already observed to fail is the minimum red-first case). | source.md:17 | Task 1 (share 0.81, containment) |
| INF-013 | A parametrized accept test cites the first file under the target PR, a file in a middle PR, a target-plus-linked pair, and the last file (over-fix guard). | source.md:17 | Task 1 (share 0.87, containment) |
| INF-014 | A refusal test with the same big table uses an absent file, a listed path cut by one character, and a file listed only under another PR, with exit code 1, why=no_verdict and zero writes. | source.md:17 | Task 1 (share 0.92, containment) |
| INF-015 | A links test runs run_issue with --issue 12 and a PR body of many references (state CLOSED, closing=False) and expects links=closing how=already_closed; a second case with body "#12 " followed by many "#7 " expects links=refs so line 288 is covered. | source.md:17 | Task 2 (share 0.96, containment) |
| INF-016 | A static scan test asserts no "grep -q" pipe fed by printf remains (pattern chosen when written: any flag group containing q or --quiet; exempt grep with a file argument at lines 163, 169, 173, 183, 320; run it on the fixed script and confirm zero hits). | source.md:17 | Task 5 (share 0.74, containment) |
| INF-017 | tests/commands/test_closeout_command.py: test_closeout_has_no_plugin_mirror (Option A, default) with direct assertions, not inside an is_dir check: the canonical settle.sh exists and is executable; plugins/superclaude/skills holds no sc-closeout directory; plugins/superclaude/commands holds no closeout.md. | source.md:18 | Task 6 (share 0.89, containment) |
| INF-018 | The docstring says that if a mirror is added this test must be replaced by a byte-parity test over scripts/settle.sh. | source.md:18 | Task 6 (share 0.91, containment) |
| INF-019 | docs/designs/sc-closeout.md: optional one-line "Not changed" note near the plugin mirror rows. | source.md:19 | Task 6 (share 0.79, containment) |
| INF-020 | The .claude mirror copies are produced by make sync-dev and are never staged. | source.md:20 | Constraints (share 0.89, containment) |
| INF-021 | Run the new accept cases on the UNFIXED script first and record which fail; then apply the fix and rerun; the three early-position cases are predicted to fail before and pass after, and the last-file case passes in both states. | source.md:24 | Task 1 (share 0.72, containment) |
| INF-022 | uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py -v passes; then uv run pytest, make lint, make verify-sync and bash -n on src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh pass. | source.md:25 | Task 8 (share 0.85, containment) |
| INF-023 | make build-plugin runs and the plugin copy of settle.sh, if any, is compared byte for byte with the canonical script; a missing plugin script is reported and resolved by the owner decision, never counted as a pass. | source.md:26 | Task 6 (share 0.60, containment) |
| INF-024 | Replay the saved PR #964 evidence and verdict through the fixed script in an isolated harness with fake commands and no live writes, recording the evidence table size first; if the live artifacts cannot be recovered, reconstruct the PR and file records and label the replay as reconstructed. Retain the old-script and fixed-script results. | source.md:27 | Task 7 (share 0.87, containment) |
| INF-025 | The existing test_verdict_cites_only_facts_in_the_evidence case a_file_the_pr_does_not_list, the existing truncated-list case at tests/skills/test_closeout_protocol.py lines 2265 to 2271, test_settle_script_source_scan and test_scripts_hold_none_of_the_forbidden_commands stay green. | source.md:28 | Constraints (share 0.91, containment) |
| INF-026 | Put a 15-row audit table in the pull request body (site, form, status consumed or not, input size class, decision) stating plainly that the ten assignment-form sites are not the cause, and state the plugin parity decision and that existing installs get the fix only after superclaude update or superclaude install --force. | source.md:29 | Task 8 (share 0.94, containment) |
| INF-027 | The change is limited to the files listed under Files | source.md:30 | none (best: Task 8) (share 0.50, none) |
| INF-028 | No new lint or type errors introduced | source.md:31 | none (best: Task 1) (share 0.50, none) |
| INF-029 | Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411. | source.md:46 | Pipeline Hardening (share 0.92, containment) |
| INF-030 | The plan must carry the missing proofs as acceptance criteria: a fix-applied replay through settle.sh issue that returns code 0 and ISSUE settled; the large-table positive, sibling-negative and mixed fixtures failing before and passing after the fix; and an independent review of the fixed script (the sc:workflow pre-review, the sc:implement final review and sc:reflect in post mode). | source.md:47 | Pipeline Hardening (share 0.84, containment) |

Postscript: the evidence-validator re-read all 30 rows against `source.md` and dropped none; the quotes are verbatim from the cited lines (INF-029 keeps the em dash that `source.md:46` holds).

## Coverage and tier decision

- **Requirement extraction.** The spec (`.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-051840/source.md`) has no labelled requirement IDs (Pass 1 found 0), so every row is inferred (Pass 2: 30 rows, each with a quote and a spec line). The parsed-only `coverage_pct` is therefore null.
- **Coverage.** 26 of 30 rows match a single plan item by the word-overlap rule: `coverage_pct_union` 0.8667 (the shares were counted by hand by the requirements-analyst agent, not by a script). The 4 unmatched rows are INF-001 (the goal line), INF-005 ("must fail on the old script and pass on the fixed one"), INF-027 ("limited to the files listed under Files") and INF-028 ("No new lint or type errors introduced"). Reading them against the plan: INF-001, INF-005 and INF-027 are covered in substance and only worded differently; INF-028 is covered for lint and not for types, which is finding B3. `S_dev_density` is 4 / 30 = 0.1333 (union).
- **Tier decision.** Tier 2 was forced before any confidence score mattered: the spec has far more inferred than labelled requirements (30 against 0), which forbids stopping at Tier 1 (flag `coverage_degraded: parsed-sparse`), and the plan touches 3 domains (code, tests, docs), which also escalates (tier rule 4). Record: `.dev/reflect/pre-remediationSourc-20261201052421/artifacts/tier_decision.yaml`. The Tier 1 card scored 0.78 with the blind calibrator (`.dev/reflect/pre-remediationSourc-20261201052421/calibration/t1-calibration.md`).
- **Structural signals.** 8 tasks, 3 domains.
- **Input integrity.** The input-tree hash was recomputed before synthesis and matched the Wave 0 snapshot (13 files, `bfcd940b77bc2c6d5f89388c5d061fe4c5de2d77f44f2b792803191d6ac28101`), so `input_drift_detected` is false.

## Reviewers, calibration and debate

| Reviewer | Lens | Model class requested | Model it reported | Findings (grades as first given) | Calibrated C |
|---|---|---|---|---|---|
| 1 | analyzer | sonnet | claude-gw-tier1b[1m] | 4 (1 Medium, 3 Note) | 0.78 |
| 2 | qa | haiku | "OpenAI GPT-family model; exact model identifier is not exposed" | 4 (3 Blocking, 1 Medium) | 0.84 |
| 3 | refactorer | opus | claude-gw-tier1a[1m] | 5 (2 Blocking, 1 Medium, 2 Note) | 0.83 |

- **Independence.** Each card was calibrated blind (without the reviewer's own confidence) by a separate calibrator of model class opus. The three reviewers already use opus, sonnet and haiku, so the calibrator cannot be of a different class: `calibrator_diversity: degraded`. All models run through one gateway: `t2_vendor_diversity: single`, so the independence claim is "ensemble pressure applied", not "self-confirmation removed". Reviewer 2 reported a model family that does not match the class requested; the requested class is what is recorded.
- **Debate** (`.dev/reflect/pre-remediationSourc-20261201052421/adversarial/adversarial/debate-transcript.md`). Standard depth: three advocates in Round 1, sequential rebuttals in Round 2, no Round 3. After Round 2 all 20 diff points had a majority position and 18 were unanimous (convergence 100% by the majority rule, threshold 80%). That number says the advocates agree with each other; B1, B3 and N6 are stronger because the orchestrator read the files itself. Grades moved in the debate: Variant 1's "no Blocking finding" was withdrawn after B1; Variant 3's line-drift finding fell from Blocking to Medium; Variant 2's fallback-fixture finding fell from Blocking to Medium.
- **Invariant probe** (`.dev/reflect/pre-remediationSourc-20261201052421/adversarial/adversarial/invariant-probe.md`). An independent fault-finder found no HIGH item. It confirmed that the pinned table is the only outside check on the 15 converted lines (INV-001), added that both ways out of B1 depart from a spec line (INV-002, Medium, now part of B1), and found that the plan's reason for "no tenth extra PR" is not what the harness does (INV-003, N6).
- **Base selection.** Variant 3 is the base of the merged register, chosen by the debate-wins tiebreaker (7 wins against 6), not by score: Variant 2 scored 0.8598 and Variant 3 0.8578, a margin of 0.002 (`.dev/reflect/pre-remediationSourc-20261201052421/adversarial/adversarial/base-selection.md`). The base only sets the layout; the register holds all 12 findings either way.
- **Merge and checks.** The merge applied 16 of 17 planned changes in full and 1 in part, re-cited 8 citations, removed 2 and corrected 3 claims; 59 internal references resolved and none broke (`.dev/reflect/pre-remediationSourc-20261201052421/adversarial/adversarial/merge-log.md`). `merged-verdict.yaml` is at `.dev/reflect/pre-remediationSourc-20261201052421/adversarial/merged-verdict.yaml` with `merge_method: adversarial`.

## Grounding Gaps

### Gap G-1

- **Hunk ref:** `docs/designs/sc-closeout.md:528`, as cited in finding B1 (the exact plan change, step 2)
- **Evidence missing:** the draft said line 528 "names this table as a file to update when the skill's lines change". The evidence-validator re-read the line: it lists `tests/skills/test_worker_contract.py` and the table `WRITE_VERB_CLASSIFICATION` among the files to edit, "one new row for each line of the new skill's files that the write-verb audit matches", and says nothing about later edits to the skill.
- **Why not classifiable:** the claim went one step beyond the cited line. Its own line numbers for the table (1948 to 3074) are also stale; the table is at `tests/skills/test_worker_contract.py:3586-3648`.
- **Next evidence needed:** none; the claim was corrected in B1 in this report and in `adversarial/merged-output.md` to what the line says, with the extra step tagged `[INFERRED]`. The recommendation for branch (a) does not rest on this line; it rests on `tests/skills/test_worker_contract.py:3586-3590` and `:3639-3648`.

## Inferred-claim audit

- `citations_inferred: 4`
- Inferred-fraction: `4 / 145` = 0.03

The WARN threshold (more than 20 citations and more than half inferred) is not reached.

## Limits

- **Nothing was run.** No reviewer, advocate, validator or the orchestrator ran a test or the script itself. The one measurement is the bash probe (bash 5.2.37 only, 180 KB table, `.dev/reflect/pre-remediationSourc-20261201052421/artifacts/probe-sigpipe-offsets.md:23`); the 185 KB fixture was not built through the real fake-gh harness, and other bash versions were not exercised.
- **Not checked:** whether mypy already reports errors in the two test files before the change (finding B3 asks for a before and after run); whether the Task 7 replay file can import the test harness from outside `tests/`.
- **Counts are approximate.** `citations_total`, `citations_revalidated` and the sample-count come from the validator's own tally ("about 145" and "about 143"); they are not a script's output.
- **Status departs from one template rule.** The report template says a non-empty Grounding Gaps section makes the header status `needs_human_decision`. This report uses `partial` (the dropped-citation rule) and `needs_human_decision: false` because G-1 is already corrected and needs no one's input. A reader who applies the template rule literally should read the status as `needs_human_decision`; the open human decision in this report is B1, flagged as `user_decision_required: true`.
- **Independence is partial.** The calibrator and the debate share model classes with the reviewers and all run through one gateway (`calibrator_diversity: degraded`, `t2_vendor_diversity: single`). Reviewer 2's reported model does not match the class requested.
- **The base is a near tie.** Variant 2 scored 0.002 higher than Variant 3 on the combined score; Variant 3 was chosen by the tiebreaker. The base only fixes the layout of the merged register.
- **Report-level facts rest on the files.** B1, B3 and N6 rest on the orchestrator's own reading of the files; the other rows rest on the reviewers' reading and the advocates' agreement, and every cited line was re-read by the merge executor and again by the validator.
- **This review is advisory.** It changed nothing in the plan. Plan changes are made only by the workflow's remediation step, and only for the Blocking findings.
