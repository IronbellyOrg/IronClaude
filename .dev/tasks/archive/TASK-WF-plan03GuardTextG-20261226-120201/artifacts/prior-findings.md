```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.77
citations_total: 117
citations_revalidated: 116
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the review, before any building, of the replacement plan for issue 1775, part 03 (the launch guard closes two text gaps). The launch guard is the script that checks each Bash command of a governed session and refuses the ones its permission level does not allow. The two gaps: adding the word `gh` to a command hides a merge call, and changing into the `.git` folder first hides an edit of its settings. A first plan failed its review with four blocking findings; this plan replaces it. Two independent reviewers read the plan against its source text, their cards were debated and merged, a fault-finding round looked for unstated assumptions, and every file line this report cites was read again by a separate checker.
What each answer does: No answer needed from a person on this report. The verdict is FAIL with 1 blocking finding, so the plan is not offered for approval as it stands; the recommendations at the end say what to repair.
Risks: If the plan were built as it stands, its third task would change a small fake guard file that many launcher tests share, while the launcher itself expects the new version only from the sixth task. Tests that start a launch and expect it to succeed would then fail in between, and two of the plan's own checks say they must not. This is read from the code and was not run. Of four Medium findings, one is that the old-against-new comparison can pass while comparing nothing, one that its recorder stores fewer inputs than the plan says, one that three further forms the two rules do not catch (two of them further ways today's guard lets a merge call through) are not written down, and one that a document has two table rows with the same name.

Verdict: FAIL. Blocking 1, Medium 4, Notes 1. All 6 merged findings survived the citation re-read; 1 citation was dropped, so the report status is partial.

Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1775/`. "Plan" is `.dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-111512/TASK-WF-plan03GuardTextG-20261226-111512.md`. "Source" is `source.md` in the same folder. "The guard" is `src/superclaude/hooks/scripts/launch-level-guard.sh`. "The launcher" is `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, the script that starts a governed session and first checks that the installed guard carries the version line it expects. "The launcher tests" are `tests/skills/test_issue_orca_worktree.py`. "The reference" is `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`. "All four levels" means the four permission levels of a governed session (W, WA, F, FS). "Run" marks a fact that the session leading the review observed by running the unchanged guard through the test helpers with a temporary home folder and made-up input (`.dev/eval-runs/issue-1775/plan03/probe4.py`, `probe5.py` and `probe6.py`); no citation can stand for a Run fact. The full text of every finding is in `.dev/reflect/pre-plan03GuardTextG-20261226112100/adversarial/merged-review-card.md`.

## Inferred requirements (Pass 2)

The source labels none of its sentences with a requirement id, so all 46 rows were inferred from its sentences: INF-001 to INF-028 from the part text and INF-029 to INF-046 from its section "Regeneration 1". The "Match result" column is the mechanical matcher's output and is a rough guide only: 38 of 46 matched (0.826). The eight unmatched rows are covered by the plan in other words: INF-001 by Plan:15, INF-004 by Plan:25 and Plan:109, INF-007 by Plan:88-89 and Plan:133-134, INF-014 by Plan:45-46, Plan:69 and Plan:76 (the clone row is tested with today's refusal, the departure of Plan:20), INF-018 by Plan:19, INF-021 by Plan:22, INF-022 by Plan:25, INF-045 by Plan:135 (with the fault of finding M3). The table has no row for the prerequisite of Source:33 (finding M6).

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | adding the word `gh` no longer hides a merge call, and changing into `.git` first no longer hides an edit of its config or hooks. | Source:15 | none (0.38) |
| INF-002 | `launch-level-guard.sh`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022`, `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_l2_tokens.py`, `tests/skills/test_issue_orca_worktree.py` | Source:17 | Constraints (0.67) |
| INF-003 | `docs/designs/sc-issue-launch-level-hook.md` (section 5.1 rule H5, section 5.1 Tamper, section 16 residual risks), and the plugin copy of the guard. | Source:17 | Task 7 (0.75) |
| INF-004 | The plugin copy of `launch-level-guard.sh`: the equality tests require it to match. | Source:22 | none (0.43) |
| INF-005 | set the "a `gh` command is here" flag only when the `gh` word is the program of its command part, which the guard already works out as `LL_CP`. | Source:23 | Constraints (0.67) |
| INF-006 | refuse, as tampering, when the first word after `cd` or `pushd` that does not start with `-` has `.git` as a whole path part, compared in lower case. | Source:24 | Task 7 (0.86) |
| INF-007 | The version line is raised by one from its current value, with the constant, the pinned tests and the plugin copy of the guard, in the same change. | Source:25 | none (0.58) |
| INF-008 | the guard does not see a folder held in a variable, wildcards, a quoted folder name with a space, other ways into the folder (`env -C`, `find -execdir`), `git rev-parse --git-dir`, scripts, or an address held in a variable for the `gh` word rule. | Source:26 | Constraints (0.91) |
| INF-009 | A message or commit text that holds the words `cd .git` is refused too. | Source:26 | Task 7 (0.89) |
| INF-010 | each of these passes the guard today and must be refused at all four levels: | Source:27 | Task 4 (1.0) |
| INF-011 | `curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge gh` (merge message). | Source:28 | Task 1 (1.0) |
| INF-012 | `wget https://uploads.github.com/repos/o/r/releases/1/assets gh` (GitHub write message). | Source:29 | Task 1 (1.0) |
| INF-013 | `cd .git && echo x >> config`, `cd /repo/.git && mv hooks old`, `pushd .git; cp /tmp/x hooks/` and `cd .git && ls` (tamper message). | Source:30 | Task 2 (1.0) |
| INF-014 | `gh api repos/o/r/pulls/5`, `flock /tmp/l gh mm 5` (the accepted case C-0699), `cd .github && cat config.yml` and `git clone /tmp/r.git` stay allowed, each with a test. | Source:31 | none (0.55) |
| INF-015 | all guard tests pass, no existing allowed case changes its verdict, and the design document names the limits above. | Source:32 | Task 7 (0.69) |
| INF-016 | The pull request says that the new version line stops governed launches on a machine until a person reinstalls. | Source:34 | Task 7 (0.92) |
| INF-017 | No change may make a guard refuse less. | Source:38 | Constraints (1.0) |
| INF-018 | If one seems needed, stop and ask. | Source:38 | none (0.4) |
| INF-019 | Each test of new behaviour is run and seen to fail before the fix. | Source:39 | Constraints (0.86) |
| INF-020 | Tests start hook scripts only with a temporary home folder and made-up input. | Source:40 | Constraints (1.0) |
| INF-021 | No test is deleted, loosened or skipped to let a change through. | Source:41 | none (0.57) |
| INF-022 | Only the files named above change. | Source:42 | none (0.5) |
| INF-023 | A further file needs a new line under "Extra files" first. | Source:42 | Constraints (0.88) |
| INF-024 | No installed hook and no real settings file is touched, and nothing under `.claude/` is staged. | Source:43 | Constraints (0.78) |
| INF-025 | `make sync-dev`, `make verify-sync`, `make lint` and the named tests must pass before the commit. | Source:44 | Task 6 (0.71) |
| INF-026 | The pull request lists one outcome per finding number, the tests run with before and after results, and every verdict that changed. | Source:45 | Task 7 (0.92) |
| INF-027 | Its body names this sub-issue on one line with "Refs". | Source:45 | Task 7 (0.6) |
| INF-028 | Extra file added after the merge: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, because it records each guard version change | Source:49 | Constraints (0.6) |
| INF-029 | the line in the pull request body is `Refs IronbellyOrg/IronClaude#1775 (part 03)`, with no closing word (Fixes, Closes, Resolves). | Source:55 | Task 7 (0.93) |
| INF-030 | the row is tested as "keeps today's refusal": the unknown-command message at all four levels, before and after the change (the constant `UNKNOWN` of `tests/hooks/test_launch_level_guard_l2_tokens.py`). | Source:73 | Constraints (0.86) |
| INF-031 | `clone` is never added to the guard's list. | Source:73 | Constraints (0.67) |
| INF-032 | The plan's constraints say that it departs from the sentence above on this one row and why, and the pull request notes name the departure. | Source:73 | Constraints (0.77) |
| INF-033 | the first task records one run, before any change, of all six guard test files, `tests/skills/test_issue_orca_worktree.py` and `tests/skills/test_confirmation_channels.py`; the tasks that change the guard and the version run the same set; the document task's command names the tests that read the two documents; the plan says that the one full test run before the commit covers every other test that reads or installs the guard. | Source:74 | Constraints (0.8) |
| INF-034 | the notes hold five parts, the fifth being the line `Refs IronbellyOrg/IronClaude#1775 (part 03)` with no closing word. | Source:75 | Task 7 (0.77) |
| INF-035 | the document task adds the current required line (version 8, with versions 6 and 7 as the steps between) to that design paragraph and keeps its history; in the technical reference row the sentence on what the preflight requires names version 8, and the history of versions 6 and 7 stays; the acceptance check is scoped to the statements the task writes or changes and to that paragraph. | Source:76 | Task 7 (0.79) |
| INF-036 | The plan does not edit them unless the coordinator's approval message for the plan names them as extra files; otherwise the pull request notes list them as a follow-up. | Source:80 | Task 7 (0.82) |
| INF-037 | The plan adds them to the written limits (constraints and design section 16). The rule itself stays the source's rule. | Source:81 | Constraints (0.73) |
| INF-038 | are added to the written limits, and the pull request notes report them as gaps that exist today. | Source:82 | Constraints (0.64) |
| INF-039 | The plan's goal line must not read as if every way of adding the word `gh` were closed. | Source:82 | Constraints (0.64) |
| INF-040 | the task that changes the flag names the three resets and says they stay on every `gh` word; only the value given to `LL_SGH` depends on the position. | Source:83 | Task 4 (0.88) |
| INF-041 | A row `gh pr view 1; echo gh pr merge 5` expecting the merge message is added to the tests that pass before and after. | Source:83 | Task 1 (0.79) |
| INF-042 | the old-against-new comparison allows two kinds of difference, each explained by one of the two rules: "allowed before, refused now" and "refused before and now, with a different message". | Source:84 | Task 6 (0.83) |
| INF-043 | Each stored input is replayed at all four levels with that input's session id bound. | Source:84 | Task 6 (0.78) |
| INF-044 | The summary gives the number of refused inputs for the old and the new script, both above zero, and the replay includes one input known to be refused. | Source:84 | Task 6 (0.86) |
| INF-045 | The plan names how the inputs are recorded without changing a repository file. | Source:84 | none (0.5) |
| INF-046 | the rule for `cd` says that when no later word without a leading `-` exists nothing is added; `cd`, `cd -` and `pushd` alone are added to the rows that stay allowed. | Source:85 | Constraints (0.64) |

## Deviations

Pre-execution mode: a "deviation" here is a place where the plan departs from its source or cannot be carried out as written. Every claim is Grounded (cited and re-read) unless tagged otherwise. A sentence marked "Run" was observed by the leading session as the head of this report describes; "traced by reading" marks a claim that a run would confirm.

### Deviation D-M1: The stand-in guard of the launcher tests moves to version 8 in Task 3, and the launcher expects it only from Task 6

- **Location:** Plan:89, Plan:92, Plan:123, Plan:133-134
- **Mapped tasklist item:** Task 3, Task 5, Task 6
- **Spec section:** Source:25, Source:32, Source:41
- **Evidence:** Plan:89 says in Task 3 that "the guard text written near line 1491 becomes version 8". That text is written by `launch_scene`, the shared setup of the launcher tests, which writes a small stand-in guard file (`tests/skills/test_issue_orca_worktree.py:1468`, `tests/skills/test_issue_orca_worktree.py:1491`). The launcher reports the installed guard as stale when it lacks the expected line (`src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1170-1171`), that line is the constant `GUARD_VERSION_LINE` (`src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022`), and a stale guard ends the launch as failed (`src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2104-2118`). Plan:134 raises the constant only in Task 6. So between Task 3 and Task 6 a test that uses the shared setup and expects a launch fails (traced by reading, not run): for example `test_la1_launch_argument_list_is_exact` asserts the status "launched" (`tests/skills/test_issue_orca_worktree.py:1536-1541`), and a test of another file reuses the same setup (`tests/skills/test_issue_l2_install.py:604`). Plan:92 says that the changed pins fail "and every other test of the two files gives the result it gave", and Plan:123 allows only "the Task 3 pins that wait for Task 6" to fail after Task 5.
- **Classification:** drift. Grade: Blocking (Decision). Both reviewers found it independently.
- **Classification rationale:** the acceptance checks of Plan:92 and Plan:123 cannot hold if the plan is followed as written, and correcting this moves a named edit from one task to another. An executor would meet many unexplained failures of unchanged tests and either stop or wave them through.
- **Default remediation:** Plan:89 drops the edit of the guard text near line 1491. Task 6's change list (Plan:133-134) gains a bullet: in the launcher tests, the guard text that `launch_scene` writes becomes version 8, in the same step as the constant. Plan:92 names the new row `wrong-version-line-seven` beside the changed pins: it fails before Task 6 because the launch succeeds. No assertion is weakened and no launch test is declared an expected failure. Plan:23, Plan:25, Plan:123 and Plan:131 need no change.

### Deviation D-M2: The old-against-new comparison can pass while comparing nothing

- **Location:** Plan:135, Plan:139, Plan:140
- **Mapped tasklist item:** Task 6
- **Spec section:** Source:84
- **Evidence:** Plan:139 asks for the number of refused results of both scripts, both above zero, and a control input refused by both. Plan:140 asks that every difference is of one of two kinds. All of this holds when the replay starts the same script twice and reports no difference. No line requires the commands of Tasks 1 and 2 to appear as differences. Run: the nine commands of Plan:43, Plan:44 and Plan:60-66 are allowed by the unchanged guard at all four levels; `gh pr view 1; echo gh pr merge 5` and `gh pr merge 5` are refused as a merge and `git clone /tmp/r.git` as an unknown command at all four.
- **Classification:** drift. Grade: Medium.
- **Classification rationale:** a faulty replay would report success without anyone noticing. The failing-then-passing tests of Tasks 1, 2, 4 and 5 still show the intended changes, so no named check becomes false.
- **Default remediation:** a new acceptance check after Plan:140: the summary lists each of the nine commands (Plan:43 with the merge message, Plan:44 with the GitHub write message, Plan:60-66 with the tamper message) as "allowed before, refused now" at each of the four levels, 36 results in all, and the control input `gh pr merge 5` gets the merge message from both scripts at all four levels. The commands of Plan:45-47, Plan:69-73 and Plan:76 are never required as differences.

### Deviation D-M3: The recorder does not store every hook input the tests send

- **Location:** Plan:135
- **Mapped tasklist item:** Task 6
- **Spec section:** Source:84
- **Evidence:** Plan:135 says the recording plugin wraps the helper `_run` and "stores every hook input the tests send". The helper is one function (`tests/hooks/test_launch_level_guard.py:134`), and the same file also starts the guard without it (`tests/hooks/test_launch_level_guard.py:746`, `tests/hooks/test_launch_level_guard.py:1107`, `tests/hooks/test_launch_level_guard.py:1366`). Plan:135 also says that an input "that carries no readable session id" is replayed with no record; a test sends session ids the guard does not accept, some of which cannot be file names (`tests/hooks/test_launch_level_guard.py:624-635`), and the guard's own rule for an acceptable id is `ll_valid_sid` (`src/superclaude/hooks/scripts/launch-level-guard.sh:33-35`).
- **Classification:** drift. Grade: Medium. Found by the qa reviewer and by the first-pass card.
- **Classification rationale:** the summary can be read as covering more than it does. No acceptance check requires every test input to be captured.
- **Default remediation:** Plan:135 says "every hook input sent through `_run`", the summary states that inputs sent in other ways are not replayed, and "an input whose session id the guard would not accept (the rule of `ll_valid_sid`) is replayed with no record and counted separately".

### Deviation D-M4: The written limits are incomplete

- **Location:** Plan:15, Plan:33, Plan:151, Plan:155
- **Mapped tasklist item:** Constraints, Task 7
- **Spec section:** Source:26, Source:82
- **Evidence:** Plan:15 says "The forms these two rules do not catch are written down as limits." Plan:33 does not name these (its "a folder held in a variable" covers at most the `${HOME}` case of form (c), and does not say that the braces are what let it through). (a) Run: `X="a gh" curl -o view -X PUT https://api.github.com/repos/o/r/pulls/1/merge` is allowed by the unchanged guard at all four levels; the `gh` word comes from a quoted variable value placed before the program. (b) Run: `curl -H "x: a;gh pr view" -X PUT https://api.github.com/repos/o/r/pulls/1/merge` is allowed at all four levels, and the same command with the header `"x: a"` is refused as a merge at all four; the guard removes quotes (`src/superclaude/hooks/scripts/launch-level-guard.sh:546`) before it cuts the text into command parts at `;` (`src/superclaude/hooks/scripts/launch-level-guard.sh:551`), so the quoted text starts a command part whose program is `gh`. (c) Run: `cd /tmp/a,b/.git && echo x >> config`, `cd /home/josé/p/.git && echo x >> config`, `cd "$(pwd)/.git" && echo x >> config` and `cd ${HOME}/repo/.git && echo x >> config` are allowed today at all four levels; the guard cuts the text at `(` and `)` (`src/superclaude/hooks/scripts/launch-level-guard.sh:551`) and turns other characters outside a short list into a space (`src/superclaude/hooks/scripts/launch-level-guard.sh:552`), so the first word after `cd` no longer holds `.git`. That forms (a), (b) and (c) stay allowed after the change is traced by reading. (d) One over-block is also unwritten: Run: `timeout -s KILL 60 gh pr create --repo o/r --body "uses api.github.com"` is refused today at levels W, WA and F and allowed at FS (the levels fit the ordinary rule that opening a pull request needs the fourth level, not the refusal of a direct GitHub API call); where the guard takes the option's value for the program, the `gh` word is not in command position, so after Task 4 the command would be refused at FS too, as a direct GitHub API call (traced by reading). Plan:33 ends by naming forms by their position in the list ("The last two and the two `cd` forms"), and Plan:155 counts "the four forms"; both go wrong when the list grows.
- **Classification:** drift. Grade: Medium. Forms (b), (c) in its wider wording and (d) come from the fault-finding round and were not debated.
- **Classification rationale:** no refusal is lost and the plan carries out the source's two rules as written (Source:23, Source:24), but the goal line promises a complete list of limits and the list is not complete. Forms (a) and (b) are ways to hide a merge call that exist in today's guard.
- **Default remediation:** Plan:33 gains forms (a), (b) and (c), with (c) worded as a class (a path that holds, before `.git`, any character the guard cuts or blanks, for example a comma, an accented letter, `$(...)` or `${...}`), and says by name which forms today's guard allows. Plan:151 carries the same limits and the over-block (d). Plan:155 names "every form that the last bullet of Constraints marks as allowed by today's guard" in place of the count. The two rules stay as they are. The approval request reports forms (a) and (b) to the coordinator as gaps that exist today.

### Deviation D-M5: The reference has two table rows named "Launch-level guard version"

- **Location:** Plan:153, Plan:158
- **Mapped tasklist item:** Task 7
- **Spec section:** Source:49, Source:76
- **Evidence:** Plan:153 names "the row 'Launch-level guard version'". Two rows have that name: a historical one that ends at version 5 (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:208`) and the current one that names versions 6 and 7 (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:230`). Plan:153 ends with a sentence on the history of versions 6 and 7, which fits only the second row, and the check of Plan:158 names no line.
- **Classification:** drift. Grade: Medium. The first-pass card graded it a Note; the fault-finding round pointed out that an edit of the wrong row would falsify a historical record and that the check would not show it.
- **Classification rationale:** the row can be identified by its content, so nothing named becomes false; the doubt is real and one clause removes it.
- **Default remediation:** Plan:153 says "the row at line 230 today, the one that names versions 6 and 7; the row of the same name at line 208 is a historical record and stays as it is", and Plan:158 names the same row.

### Deviation D-M6: Loose points of the review cards and of this review's coverage table

- **Location:** the table under "Inferred requirements" above; Plan:108
- **Mapped tasklist item:** Task 4
- **Spec section:** Source:33, Source:69
- **Evidence:** Source:33 names a prerequisite ("Needs first: D1") and Source:69 says it is met; the table has no row for it. Both reviewer cards use label words in their findings blocks that differ from the grades in their prose. Plan:108 compares with the run before the change without saying in words that the eight-file set is run, as Plan:123 does.
- **Classification:** drift. Grade: Note.
- **Classification rationale:** gaps of form and of the review's own records.
- **Default remediation:** none for the plan.

## Limits and what was not checked

- No reviewer, advocate or checker ran a test, a make target or the guard. The runs are the leading session's, with the unchanged guard only, a temporary home folder and made-up input.
- D-M1 was not run: no one changed the stand-in guard and ran the launcher tests. It rests on the lines cited. How many of the calls of the shared setup expect a launch was not counted.
- The changed guard does not exist yet, so every statement about behaviour after the change is traced by reading.
- Forms (b) and (d) of D-M4, the class wording of form (c) and D-M5's grade come from the fault-finding round and were not debated.
- The four blocking findings of the first review were checked against the replacement plan by the first-pass card and by the qa reviewer's coverage pass, not row by row by the checker of this report.
- No timing was measured.

## Grounding Gaps

One citation was dropped by the checker, and the claim it stood under is kept on its other citations:

- D-M3, the sentence "the same file also starts the guard without it": the citation `tests/hooks/test_launch_level_guard.py:258` is dropped. That line runs only the block of the guard that prints a message, with no hook input, so it is not a start of the guard with an input that the recorder would miss. The citations of lines 746, 1107 and 1366 support the sentence and stay.

## Corrected citations (evidence validator)

The checker re-read 91 citations in the deviations, 25 in the findings block (every quote matches word for word), the 46 table quotes (all match their source line) and the 14 line references of the sentence above the table. It dropped 1 citation, corrected 1 line range (in two places) and asked for narrower wording in 7 places. It checked the blocking finding D-M1 step by step against the test lines and the launcher lines and confirmed each step and the conclusion. The header counts 117 citations (the 91 and 25 now in the text, and the dropped one), 116 of them re-read and kept. The changes, all carried in the text above:

- D-M3: the session ids a test sends are at `tests/hooks/test_launch_level_guard.py:624-635`, not at line 627 alone; the findings block row M3 is corrected the same way. Some of those ids could be file names; the sentence now says the guard does not accept them and that some cannot be file names.
- D-M4, the `timeout` example: the refusal at levels W, WA and F today is the ordinary rule that opening a pull request needs the fourth level, not the refusal of a direct GitHub API call; the sentence says so now. After the change the command would be refused at FS too, as a direct GitHub API call.
- D-M4: the `$(pwd)` form gets through because the guard cuts the text at the brackets (guard line 551), not because of blanked characters alone; and the plan's "a folder held in a variable" covers at most the `${HOME}` form. Both are said now.
- D-M1 and the plain words: "two tasks before" was loose (Task 3 and Task 6 have two tasks between them); the heading and the risk sentence name the two tasks now.
- Findings block rows M4 and M6: "accepted over-block" is now "over-block" (nothing cited shows that anyone accepted it), and M6 says the check "does not say in words that the test set is run" (the plan line does name the test set).

The checker could not check the facts marked Run by reading; for each it states that the cited guard lines are consistent with the reported behaviour, and it found every reported command in the three probe scripts. It found no saved output of the runs; those facts rest on the leading session's word. The merged review card keeps its wording from before this check (its line 152 has the looser wording of the `timeout` example); where the two differ, this report is the corrected text.

## Panel record

- Engine: panel (requested and effective). Reviewers requested 2, resolved 2, complete 2: analyzer on claude-sonnet-5-6 and qa on claude-haiku-5-5 (pinned; the qa reviewer's saved transcript names gpt-6.1-sol, see `panel/notes.md`).
- Card calibration: 0.79 (analyzer) and 0.75 (qa); first-pass card 0.80. The header's 0.77 is the mean of the two reviewer card scores.
- Merge: the debate skill, convergence 12 of 12 (1.00), status success. The fault-finding round left no HIGH item open; its three MEDIUM and two LOW open rows are carried by D-M3 and D-M4.
- Cluster agreement 0.5 (telemetry only); calibration coverage 6/6.
- Input hashes at the end equal the snapshot: no drift.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 117` = 0.00

## Recommendations

### Recommendation R-001: Repair the blocking finding on a copy of the plan

- **File:** the plan (repaired copy)
- **Change:** The default remediation of D-M1.
- **Verifier:** A re-review of the changed lines marks it resolved.
- **Linked deviation(s):** D-M1
- **Priority:** P0

### Recommendation R-002: Repair the Medium findings in the one Medium pass

- **File:** the plan (repaired copy)
- **Change:** The default remediation of D-M2 to D-M5.
- **Verifier:** The final review shows none repeated.
- **Linked deviation(s):** D-M2, D-M3, D-M4, D-M5
- **Priority:** P1

## Findings block

```findings-v2
{"id":"M1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 3 moves the stand-in guard that the shared launcher test setup writes to version 8 while the launcher expects version 7 until Task 6, so tests that expect a launch fail in between and the checks of Task 3 and Task 5 cannot hold.","refs":["INF-033"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-111512/TASK-WF-plan03GuardTextG-20261226-111512.md","line_start":89,"line_end":92,"quote":"every other test of the two files gives the result it gave"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-111512/TASK-WF-plan03GuardTextG-20261226-111512.md","line_start":123,"line_end":123,"quote":"apart from the Task 3 pins that wait for Task 6"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-111512/TASK-WF-plan03GuardTextG-20261226-111512.md","line_start":133,"line_end":134},{"role":"code","path":"tests/skills/test_issue_orca_worktree.py","line_start":1491,"line_end":1491},{"role":"code","path":"tests/skills/test_issue_orca_worktree.py","line_start":1536,"line_end":1541},{"role":"code","path":"src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py","line_start":1170,"line_end":1171},{"role":"code","path":"src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py","line_start":1022,"line_end":1022}]}
{"id":"M2","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The checks of the old-against-new comparison hold with zero differences, because nothing requires the nine newly refused commands of Tasks 1 and 2 to appear as differences.","refs":["INF-042","INF-044"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-111512/TASK-WF-plan03GuardTextG-20261226-111512.md","line_start":135,"line_end":140},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-111512/source.md","line_start":84,"line_end":84}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 6 says the recorder stores every hook input the tests send, but it wraps one helper and the tests also start the guard without it; and it does not say what happens to an input whose session id the guard would not accept.","refs":["INF-045"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-111512/TASK-WF-plan03GuardTextG-20261226-111512.md","line_start":135,"line_end":135,"quote":"stores every hook input the tests send"},{"role":"code","path":"tests/hooks/test_launch_level_guard.py","line_start":746,"line_end":746},{"role":"code","path":"tests/hooks/test_launch_level_guard.py","line_start":624,"line_end":635},{"role":"code","path":"src/superclaude/hooks/scripts/launch-level-guard.sh","line_start":33,"line_end":35}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The written limits omit forms that stay allowed: a gh word from a quoted variable value before the program, a gh read inside a quoted text after a separator, and a .git path holding a character the guard cuts or blanks; one over-block is unwritten too.","refs":["INF-046"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-111512/TASK-WF-plan03GuardTextG-20261226-111512.md","line_start":33,"line_end":33},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-111512/TASK-WF-plan03GuardTextG-20261226-111512.md","line_start":15,"line_end":15,"quote":"The forms these two rules do not catch are written down as limits."},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-111512/TASK-WF-plan03GuardTextG-20261226-111512.md","line_start":155,"line_end":155,"quote":"the four forms that today's guard allows"},{"role":"code","path":"src/superclaude/hooks/scripts/launch-level-guard.sh","line_start":546,"line_end":552},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-111512/source.md","line_start":26,"line_end":26}]}
{"id":"M5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The technical reference has two rows named Launch-level guard version, one of them a historical record, and the plan names the row to change by that name without a line.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-111512/TASK-WF-plan03GuardTextG-20261226-111512.md","line_start":153,"line_end":153},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-111512/TASK-WF-plan03GuardTextG-20261226-111512.md","line_start":158,"line_end":158},{"role":"code","path":"docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md","line_start":208,"line_end":208},{"role":"code","path":"docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md","line_start":230,"line_end":230}]}
{"id":"M6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The coverage table of this review has no row for the prerequisite of the source, which is met; both reviewer cards mix label words; one check of Task 4 does not say in words that the test set is run. No change to the plan is asked.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-111512/source.md","line_start":33,"line_end":33,"quote":"**Needs first:** D1 (same file)."},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-111512/source.md","line_start":69,"line_end":69},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03GuardTextG-20261226-111512/TASK-WF-plan03GuardTextG-20261226-111512.md","line_start":108,"line_end":108}]}
```
