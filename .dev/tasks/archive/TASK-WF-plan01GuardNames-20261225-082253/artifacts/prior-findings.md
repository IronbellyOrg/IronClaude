```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.57
citations_total: 78
citations_revalidated: 78
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the second review, before any building, of the plan for sub-issue 1816 of issue 1775 (make the launch guard and the worktree hook recognise the second program name `orca-ide`). The plan under review is the rebuilt one. Two independent reviewers read it against its source text, their cards were debated and merged, a fault-finding round looked for unstated assumptions, and every cited file line was read again by a separate checker.
What each answer does: No answer needed from a person on this report. The verdict is FAIL with 5 blocking findings, so the plan is repaired by the workflow's own repair route before it is offered for approval. Three points go to the coordinator with the approval question: who brings the newest shared branch into this branch (the worker may not merge), whether `make sync-dev` may run in this checkout, and a yes for one class of command that the guard refuses today and allows after the change.
Risks: If the plan were built as it stands, the lint check would fail, the worker would be told to do a merge the guard refuses, two tasks would require a test file that cannot pass at that point, the sync checks could be skipped, and one guard verdict would become less strict without anyone having agreed to it. The status is `partial` because the debate ended with two serious fault-finding items it had not handled (both are carried into the findings) and because the checker corrected 6 of 78 citations. No citation and no finding was dropped.

Verdict: FAIL. Blocking 5, Medium 2, Notes 4. All 11 merged findings survived the citation re-read.

Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1775/`. "Plan" is `.dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md`. "Source" is `source.md` in the same folder. "Guard" is `src/superclaude/hooks/scripts/launch-level-guard.sh`. "Worktree hook" is `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`. The full text of every finding is in `.dev/reflect/pre-plan01GuardNames-20261225072146/adversarial/merged-review-card.md`; where this report and that card differ, this report is right, because it carries the checker's corrections.

## Inferred requirements (Pass 2)

The source has no labelled requirement ids, so all 43 rows were inferred from its sentences. The "Match result" column is the mechanical matcher's output and is a rough guide only: 38 of 43 matched (0.8837). No inferred row was dropped by the checker.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | The two fixed names are accepted at guard lines 600 and 645 and at line 145 of the worktree hook. | Source:28 | Constraints (0.64) |
| INF-002 | Accepting the second name adds a group, so line 650 reads the shifted group in the same commit. | Source:29 | none (0.5) |
| INF-003 | The guard's version line goes from 6 to 7, in the script and in `GUARD_VERSION_LINE`. | Source:30 | Task 1 (0.78) |
| INF-004 | The refusal text of the worktree hook names the program the caller used, or both names. | Source:31 | none (0.56) |
| INF-005 | The sentence of forbidden words in the two worker instruction templates gains `orca-ide`. | Source:32 | Constraints (0.62) |
| INF-006 | The two changed scripts are copied unchanged over the plugin scripts of the same name. | Source:33 | Task 6 (0.67) |
| INF-007 | The pull request lists the forms that become refused on a host where the program is `orca-ide`: a message with `--to`, a line break, a `$` in the quoted text, and verbs outside the allowed list. | Source:35 | Constraints (0.89) |
| INF-008 | a program name held in a variable or written with a wildcard is not seen (this is already so today), and only the two fixed names are known. | Source:36 | Task 5 (0.75) |
| INF-009 | The existing lists of allowed and refused `orca` commands run a second time with the program name replaced by `orca-ide`, through one shared `ORCA_NAMES = ("orca", "orca-ide")`. | Source:38 | Task 1 (0.81) |
| INF-010 | Run the second pass at one launch level, not four, to keep the suite fast. | Source:38 | Task 1 (0.67) |
| INF-011 | A parity test: the same message body sent with `orca` and with `orca-ide` gets the same refusal. | Source:39 | Task 1 (0.89) |
| INF-012 | A combined test: `orca-ide worktree create --agent claude --prompt x` passes the worktree hook alone and is refused by the launch guard for a governed worker, the same as the `orca` form. | Source:40 | Task 1 (0.79) |
| INF-013 | The blocked cases of the worktree hook run with `orca-ide` and with `/usr/local/bin/orca-ide`. | Source:41 | Task 1 (0.86) |
| INF-014 | the worker's own `send`, `ask` and `worker_done` forms with `orca-ide` stay allowed when the message text does not hold the word `orca-ide`. | Source:42 | Task 1 (1.0) |
| INF-015 | `cat notes/orca-ide.md` and `orca-idex status` are not treated as Orca. | Source:42 | Task 1 (0.83) |
| INF-016 | `uv run pytest tests/hooks tests/skills/test_issue_orca_worktree.py -q` passes. | Source:43 | Task 6 (0.86) |
| INF-017 | The plugin equality tests named under "Settled" pass. | Source:43 | Task 2 (0.6) |
| INF-018 | Undoing only the line 645 change makes the `orca-ide` message tests fail. | Source:43 | Constraints (0.78) |
| INF-019 | Undoing only the line 650 change makes every allowed worker message test fail, for `orca` too. | Source:43 | Constraints (0.75) |
| INF-020 | The pull request must say that every machine needs `superclaude install --force` before its next governed launch. | Source:45 | Constraints (0.82) |
| INF-021 | No change may make a guard refuse less. | Source:49 | Constraints (1.0) |
| INF-022 | Each test of new behaviour is run and seen to fail before the fix. | Source:50 | none (0.57) |
| INF-023 | Tests start hook scripts only with a temporary home folder and made-up input. | Source:51 | Constraints (0.89) |
| INF-024 | No test is deleted, loosened or skipped to let a change through. | Source:52 | none (0.57) |
| INF-025 | Only the files named above change. | Source:53 | none (0.5) |
| INF-026 | No installed hook and no real settings file is touched, and nothing under `.claude/` is staged. | Source:54 | Constraints (0.78) |
| INF-027 | `make sync-dev`, `make verify-sync`, `make lint` and the named tests must pass before the commit. | Source:55 | Task 6 (0.71) |
| INF-028 | The pull request lists one outcome per finding number, the tests run with before and after results, and every verdict that changed. | Source:56 | Constraints (0.75) |
| INF-029 | Its body names this sub-issue on one line with "Refs". | Source:56 | Constraints (0.8) |
| INF-030 | `docs/designs/sc-issue-launch-level-hook.md` (section 5.1, Escape), `docs/user-guide/freshness-hooks.md:54-55`, the version row in `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` | Source:17 | Task 5 (0.89) |
| INF-031 | Any test that pins those two template lines: it must move with them. | Source:26 | Constraints (0.83) |
| INF-032 | So both template files are approved extra files. | Source:70 | Constraints (1.0) |
| INF-033 | Line 93 is the one sentence that changes in that file. | Source:71 | Constraints (0.8) |
| INF-034 | Running `make sync-dev` therefore needs the coordinator's yes, asked with the plan approval. | Source:73 | Constraints (0.73) |
| INF-035 | Fix: state the yes above, change the one sentence in each template, and search the tests for each sentence before changing it. | Source:77 | Constraints (0.6) |
| INF-036 | Fix: run all these lists a second time, at one launch level, with rows built by one helper that rewrites every separate word `orca` to `orca-ide`. | Source:78 | Task 1 (0.8) |
| INF-037 | Fix: write every new or changed test expectation before any script change, run all touched test files once, and save that failing output. | Source:79 | Task 1 (0.8) |
| INF-038 | Fix: run them after the last change to a file under `src/superclaude/`, only with the coordinator's yes (see above), and stop and ask when either fails for a reason outside this sub-issue's files. | Source:80 | Task 6 (0.74) |
| INF-039 | A governed worker passes that text through a file. | Source:84 | Constraints (0.83) |
| INF-040 | An edit in the guard above line 696 must add and remove no lines. | Source:85 | Constraints (1.0) |
| INF-041 | All three must name both programs, and `BLOCK_MESSAGE` in `tests/hooks/test_require_orca_worktree_agent.py` (lines 31 to 37, compared exactly) changes with them. | Source:86 | Task 1 (0.67) |
| INF-042 | The test keeps its name; only what it asserts changes. | Source:87 | Constraints (0.67) |
| INF-043 | M11: the full test run before the commit must be named: `make test`, with its output saved. | Source:92 | Constraints (0.75) |

## Deviations

Pre-execution mode: a "deviation" here is a place where the plan departs from its source or cannot be carried out as written. Every claim is Grounded (cited and re-read) unless tagged otherwise. Nothing was run; "traced by reading" marks a claim that a run would confirm.

### Deviation D-M1: A required import is unused in one test file and makes the lint check fail

- **Location:** Plan:45, Plan:72, Plan:180, Plan:25
- **Mapped tasklist item:** Task 1, Task 6
- **Spec section:** Source:55
- **Evidence:** Plan:45 "The other three test files import both"; `tests/skills/test_issue_orca_worktree.py` gets only version edits (Plan:72); `pyproject.toml:194` selects the F rule group and `tests/` is not excluded; `Makefile:63-65` lints the whole checkout (verified by evidence-validator)
- **Classification:** drift. Grade: Blocking (Decision).
- **Classification rationale:** The `make lint` check of Task 6 cannot pass as written, and its repair would edit a test file after Task 1, which Plan:25 forbids.
- **Default remediation:** Import the names only into files that run the lists a second time, and only the names each file uses.

### Deviation D-M2: The plan orders a merge that the worker may not do, and the branch update lacks its follow-up steps

- **Location:** Plan:32-33
- **Mapped tasklist item:** Constraints
- **Spec section:** n/a (the coordinator's task text for part 2 orders the update)
- **Evidence:** Guard:723-724 classify a merge and Guard:962 denies it at every launch level; `.dev/issues/1775/launch-prompt.md:7` "Never merge anything"; `tests/cli/test_verify_sync_hooks.py:75-83` and `:157-158` run `make verify-sync` on the real checkout inside the full test run (verified by evidence-validator)
- **Classification:** drift. Grade: Blocking (Decision).
- **Classification rationale:** The step cannot be done by a governed worker, so the full run after it never happens as written. Checker correction: after a branch update only source files that have generated copies (skills, agents, commands, hooks) can differ from those copies, not documents or tests.
- **Default remediation:** (a) Do not order the worker to merge; the coordinator rules on the route with the plan approval: the coordinator updates the branch, or the worker runs fetch and rebase while the branch is not yet on the remote. (b) After any update, run `make sync-dev` and `make verify-sync` again, under the yes that D-M4 needs, before the full test run. (c) After any update, confirm each named line by its text and confirm the guard's version line read 6 before this plan's change; if not, stop and ask. (d) Say where the update sits among the closing steps of the launch text, name the file that holds the repeated full run's output, and say that a failed repeated run means no push.

### Deviation D-M3: Tasks 2 and 5 require a test file to pass that cannot pass until Task 6

- **Location:** Plan:100-103, Plan:159-160, Plan:168
- **Mapped tasklist item:** Task 2, Task 5, Task 6
- **Spec section:** Source:33
- **Evidence:** `tests/skills/test_release_testing_baselines.py:45-61` and `:86-98` compare every plugin file with its source and reject differences not in the saved baseline; `docs/testing/release/plugin-drift.md:15-64` lists neither guard; six test functions (nine runs) fail between Task 2 and Task 6; the seven tests that read the plugin copies have "plugin" in their names (lines 111, 116, 125, 129, 145, 168, 176) (verified by evidence-validator; traced by reading)
- **Classification:** drift. Grade: Blocking (Decision).
- **Classification rationale:** Two acceptance checks cannot pass at the point where the plan puts them, even when the work is correct.
- **Default remediation:** Run that file with `-k "not plugin"` in Tasks 2 and 5, add the whole file to the checks of Task 6 after the scripts are copied, and keep "Do not change the saved baseline to accommodate temporary differences."

### Deviation D-M4: The plan accepts a written reason in place of passing sync checks

- **Location:** Plan:172-180
- **Mapped tasklist item:** Task 6
- **Spec section:** Source:55, Source:73, Source:80
- **Evidence:** Source:55 requires `make sync-dev` and `make verify-sync` to pass before the commit; Plan:172 and Plan:180 accept a recorded reason; with the two scripts changed and the generated copies not refreshed, `Makefile:279-294` reports a difference and `tests/cli/test_verify_sync_hooks.py:158` fails inside the full run (verified by evidence-validator; traced by reading)
- **Classification:** drift. Grade: Blocking (Decision).
- **Classification rationale:** A required gate before the commit can be skipped, and the skip path cannot pass the plan's own full test run.
- **Default remediation:** With no yes, Task 6 stays open and the worker asks.

### Deviation D-M5: One class of command is refused today and allowed after the guard edit

- **Location:** Plan:20, Plan:33
- **Mapped tasklist item:** Task 2, Constraints
- **Spec section:** Source:35, Source:49
- **Evidence:** Example: `orca-ide orchestration send --body "orca orchestration send"`. Today Guard:600 skips the first word but matches the word inside the quoted text (quotes are stripped first), Guard:628 sets the send flag, the pattern at Guard:645 does not match a command that starts with the second name, and Guard:678 marks it for refusal. After Task 2, Guard:600 and Guard:645 accept the second name and the call is allowed, as the first-name form is today (verified by evidence-validator and by the orchestrator's own reading; traced by reading, not run)
- **Classification:** drift. Grade: Blocking (Safety).
- **Classification rationale:** Source:35 says the change "only refuses more" and Plan:20 says no change may make a guard refuse less; both are untrue for this class. Checker correction: Source:49 and Plan:20 say "stop and ask" (the coordinator); the requirement of the owner's own yes comes from the coordinator's task text for part 2 ("a change that makes any guard refuse less needs the owner's own yes first"), which the source does not repeat.
- **Default remediation:** The plan names this class, stops before Task 2 until a yes for exactly this class is on record (asked with the plan approval, with the guard lines), adds one test in Task 1 that pins this command's verdict under both names, and lists the class under "every verdict that changed" in the pull request text.

### Deviation D-M6: Some existing lists get no second run with the second program name

- **Location:** Plan:49-51
- **Mapped tasklist item:** Task 1
- **Spec section:** Source:38
- **Evidence:** left out: the refused completion-message list `tests/hooks/test_launch_level_guard_worker.py:216-231` and rows `tests/hooks/test_launch_level_guard.py:3484-3486`, `:3699-3700`, `:4609`, `:3453` (verified by evidence-validator)
- **Classification:** drift. Grade: Medium.
- **Classification rationale:** Checker correction to the merged card: these rows do not all pass before and after the fix. Rows 219-222 of the worker test file, and rows 3484, 3699-3700 and 4609 of the main test file, are refused with the first name and allowed today with the second, so their second run would fail before the fix. It stays Medium because the same forms are already in the second pass through other rows (worker test lines 140, 150, 151, 172; main test lines 3278-3280).
- **Default remediation:** Add these lists and rows to the second run, in the saved failing run of Task 1.

### Deviation D-M7: The second pass of blocked worktree commands does not say it compares the refusal text

- **Location:** Plan:47-51, Plan:77
- **Mapped tasklist item:** Task 1
- **Spec section:** Source:41
- **Evidence:** 28 of the 30 blocked rows are rewritten; only `tests/hooks/test_require_orca_worktree_agent.py:95` and `:98` are blocked already; line 133 compares the refusal text exactly (verified by evidence-validator)
- **Classification:** drift. Grade: Medium.
- **Classification rationale:** An exit-code-only check would let two rows pass before the fix, a small weakness of the failing-first proof.
- **Default remediation:** Say that the second pass of blocked rows compares the refusal text, as the existing blocked-row test does.

### Deviation D-M8: The stop-and-ask rule does not say a further file is then written into the sub-issue text

- **Location:** Plan:21, Plan:134
- **Mapped tasklist item:** Constraints, Task 4
- **Spec section:** Source:26, Source:53
- **Evidence:** Plan:21 and Plan:134 stop and ask; Source:26 and Source:53 also require the file or test to be written into the sub-issue text first (verified by evidence-validator)
- **Classification:** drift. Grade: Note.
- **Classification rationale:** The stop is there; only the recording step is unstated.
- **Default remediation:** Add the recording step to both places.

### Deviation D-M9: Task 3 does not say the line count of the worktree hook stays the same

- **Location:** Plan:116-118
- **Mapped tasklist item:** Task 3
- **Spec section:** n/a
- **Evidence:** Plan:116-118 give no line-count rule for the comment edits (verified by evidence-validator)
- **Classification:** drift. Grade: Note.
- **Classification rationale:** Line numbers the plan names could shift; no test pins them.
- **Default remediation:** Say the comment edits add and remove no lines.

### Deviation D-M10: The document-reading tests are not rerun after Task 5

- **Location:** Plan:157-160
- **Mapped tasklist item:** Task 5
- **Spec section:** n/a
- **Evidence:** Plan:157-160 run only the baseline test after the document edits (verified by evidence-validator)
- **Classification:** drift. Grade: Note.
- **Classification rationale:** A break would show only in a later run.
- **Default remediation:** Rerun the document-reading tests after Task 5.

### Deviation D-M11: Some commands the plan orders cannot be typed by a governed worker as written

- **Location:** Plan:33, Plan:134
- **Mapped tasklist item:** Constraints, Task 4
- **Spec section:** n/a
- **Evidence:** Guard:563, Guard:599 and Guard:600 refuse a shell command whose text holds the words the Task 4 search looks for (verified by evidence-validator)
- **Classification:** drift. Grade: Note.
- **Classification rationale:** The worker sees a clear refusal and can use the search tool. Checker corrections: read-only forms such as `orca status` are allowed (Guard:624-625), so not every use of the word is refused; a commit message passed from a file is not in the command text, so only a message typed inline must avoid the word.
- **Default remediation:** Name the search tool in Task 4 and say the commit message is passed from a file.

## Corrected citations (evidence validator)

No citation and no finding was dropped. Six of 78 citations were corrected, all carried in the blocks above:

- D-M5, Source:49: the line says "stop and ask"; it does not name the owner.
- D-M6, four citations (`test_launch_level_guard_worker.py:216-231`, `test_launch_level_guard.py:3484-3486`, `:3699-3700`, `:4609`): several of these rows fail before the fix; the merged card said they pass before and after.
- D-M11, Guard:600: read-only forms pass.

Zero dropped citations is treated as suspicious by this protocol's own rule. The checker's reply shows it did re-read: it corrected six citations, found four overstated sentences in the merged card, and wrote its own three-line trace of the D-M5 command.

## Panel record

- Engine: panel (requested and effective). Reviewers requested 2, resolved 2, complete 2: analyzer on claude-sonnet-5-6 and qa on claude-haiku-5-5 (pinned; both self-reports named a different model, see `panel/notes.md`).
- Card calibration: 0.83 (analyzer) and 0.30 (qa); first-pass card 0.80. The header's 0.57 is the mean of the two reviewer card scores. The qa card's 0.30 came with the calibrator's note that it would be 0.83 if its main finding (D-M3) were confirmed against the test file; the debate, the fault-finding round and the checker all confirmed it by reading.
- Merge: the debate skill, convergence 14 of 15 (0.93), status partial because two HIGH fault-finding items (INV-006, INV-013) stayed unaddressed in the debate; the merge carried them into D-M5 and D-M2. Unresolved debate point: the grade of C-007 (set to Medium, D-M7).
- Cluster agreement 0.6198 (telemetry only); calibration coverage 9/9; all 9 reviewer findings kept.
- Input hashes at the end equal the snapshot: no drift.
- Nothing was run: no test, no make target, no hook.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 78` = 0.00

## Recommendations

### Recommendation R-001: Repair the five blocking findings on a copy of the plan

- **File:** the plan (repaired copy)
- **Change:** The default remediation of D-M1 to D-M5.
- **Verifier:** A re-review of the changed lines marks each of the five resolved.
- **Linked deviation(s):** D-M1, D-M2, D-M3, D-M4, D-M5
- **Priority:** P0

### Recommendation R-002: Put three questions to the coordinator with the plan approval

- **File:** the approval question
- **Change:** Ask who updates the branch (D-M2), whether `make sync-dev` may run in this checkout (D-M4), and for a yes on the one class of command that becomes allowed (D-M5).
- **Verifier:** The approval reply answers all three.
- **Linked deviation(s):** D-M2, D-M4, D-M5
- **Priority:** P0

### Recommendation R-003: Repair the two Medium findings in the one Medium pass

- **File:** the plan (repaired copy)
- **Change:** The default remediation of D-M6 and D-M7.
- **Verifier:** The final review shows neither repeated.
- **Linked deviation(s):** D-M6, D-M7
- **Priority:** P1

## Findings block

```findings-v2
{"id":"M1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 1 makes three test files import the name list and the rewrite helper, one of them uses neither, so the unused-import rule fails the make lint check of Task 6 and the repair would edit a test file after Task 1.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":45,"line_end":45},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":72,"line_end":72},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":180,"line_end":180},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":25,"line_end":25}]}
{"id":"M2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"The plan orders the worker to merge origin/integration before the commit, but the launch guard refuses git merge at every launch level, so the branch update and the full test run after it cannot be done as written.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":32,"line_end":33}]}
{"id":"M3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Tasks 2 and 5 require the whole release-baseline test file to pass while the changed source guard differs on purpose from its plugin copy until Task 6, and that file rejects the temporary difference.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":100,"line_end":103},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":159,"line_end":160},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":168,"line_end":168}]}
{"id":"M4","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 6 accepts a recorded reason for skipping both sync commands although the source requires both to pass before the commit, and the skip path cannot pass the plan's own full test run.","refs":["INF-027","INF-034","INF-038"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":172,"line_end":180},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/source.md","line_start":55,"line_end":55},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/source.md","line_start":73,"line_end":73},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/source.md","line_start":80,"line_end":80}]}
{"id":"M5","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"After Task 2 a send or ask call typed with orca-ide whose quoted text holds the words of a send or ask call under orca goes from refused to allowed, so a guard refuses less although the plan and the source say it only refuses more and order a stop and ask.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":20,"line_end":20},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":33,"line_end":33},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/source.md","line_start":35,"line_end":35},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/source.md","line_start":49,"line_end":49}]}
{"id":"M6","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The second pass leaves out the refused completion-message list and four small groups of rows in the main guard test file, though the source says the existing lists run again with orca-ide, and several of those rows would fail before the fix.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":49,"line_end":51},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/source.md","line_start":38,"line_end":38}]}
{"id":"M7","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The plan does not say that the second pass of blocked rows compares the refusal text, and a check of the exit code only would let two of the 28 rewritten rows pass before the fix.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":47,"line_end":51},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":77,"line_end":77}]}
{"id":"M8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The plan stops and asks on a further file or template-pinning test but does not say that the file or test is then written into the sub-issue text before it is changed.","refs":["INF-025","INF-031"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":21,"line_end":21},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":134,"line_end":134},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/source.md","line_start":26,"line_end":26},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/source.md","line_start":53,"line_end":53}]}
{"id":"M9","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 3 rewords header comments without requiring the line count to stay the same, so the line numbers it names could shift.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":116,"line_end":118}]}
{"id":"M10","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 5 edits documents that tests read but its check runs only the baseline test, so a break in the document-reading tests would show only in a later run.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":157,"line_end":160}]}
{"id":"M11","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The installed guard refuses the Task 4 search as a shell command and refuses a commit message typed inline that holds the first program name as a separate word, and the plan covers only the pull request text.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":33,"line_end":33},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-071659/TASK-WF-plan01GuardNames-20261225-071659.md","line_start":134,"line_end":134}]}
```
