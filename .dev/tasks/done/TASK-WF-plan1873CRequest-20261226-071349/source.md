Issue 1671, part 01, THIRD of three change requests: under `.dev/eval-workspaces/exp-find-then-disprove/` only, test-first, add the program that builds the candidate list from the finished task ledgers (`ftd/candidates.py`), the seeded draw (`ftd/draw.py`), the trimming rule as a written rule and its program part (`ftd/trim.py`), the command or commands that run them, and one change to the case checker's secret scan that the coordinator ordered. Scope and acceptance: @.dev/issues/1671/sub-issues/01-formats-draw-checker.md ; rules: decision 2, decision 4, FR-01, FR-02, FR-04, FR-09, FR-32, NFR-01 to NFR-03 and deliverable 1 of section 6 of @.dev/eval-workspaces/exp-find-then-disprove/SPEC.md ; layout: sections 2 to 4 of @.dev/eval-workspaces/exp-find-then-disprove/DESIGN.md ; existing code this piece builds on: @.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py , @.dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py , @.dev/eval-workspaces/exp-find-then-disprove/ftd/difflines.py . No model call, no network, no change outside that folder and `.dev/tasks`, fewer than 1,500 counted changed lines, no model name written into code or tests.

## In plain words

Background: the experiment (issue 1671) compares today's one-step review of a finished `/sc:implement` task with a two-step "find, then disprove" review. It needs 33 saved past task changes ("cases"): 30 scored and 3 pilot. The first two change requests of part 01 are merged (pull request 1905: the five record formats; pull request 1918, merged into `integration` as c6977b1fd on 2026-12-26: the diff reader, the case checker and its command). This third one takes the choice of cases out of human hands: a program lists every past task change that qualifies, a recorded starting number (the seed) decides which of them become which kind of case, and a written rule says which acceptance criteria are removed from a task text because a reader of the change alone cannot check them.
What each answer does: No answer needed. The plan made from this request goes to the coordinator for approval.
Risks: the draw is what keeps anyone from picking a convenient case, so "same input, same output, byte for byte" is the property that must be tested hardest. The candidate program reads git objects of this clone, and some past snapshots no longer exist, so the saved candidate list, not the clone, must be the input of the draw.

## Scope of this plan

The coordinator ruled (messages msg_6eadf96fb83e and msg_554cd47d6761) that part 01 is delivered as three change requests: first = specification files and the five record formats (merged); second = diff reader, case checker and its command (merged); third = candidate list, seeded draw and trimming rule (this plan).

- In this plan: `ftd/candidates.py`; `ftd/draw.py`; `ftd/trim.py`; the written trimming rule (a short document in the folder); the command file or files that run them; their tests; the secret-scan change in `ftd/casecheck.py` with its tests (section "Binding condition" below); README lines; the checks of the whole change.
- Not in this plan: any real case folder or `cases/case-list.jsonl` (parts 06 to 09); planting a defect; the second reader's rulings; the numbered-diff display (part 02).
- "Keep it small: no extra abstraction to make the pieces independent; the second and third pieces import from the first" (coordinator, msg_6eadf96fb83e).
- The plan's Constraints hold a group "Carried to later work" as bullets inside the Constraints (not a section after the last task).
- A part is named "issue 1671, part NN" everywhere. No task tells anyone to create a GitHub issue.

## The candidate list

`ftd/candidates.py` (edge layer of the design: it may read files and git objects of the clone; it starts `git` as a process, which the checker never does). It reads every `.dev/tasks/done/*/progress.md` and writes one JSON Lines file, sorted in a fixed order (FR-32), one record per candidate. The measurement that the specification quotes (71 candidates in 48 packages at 20 to 60 changed lines) was made with these rules, and the plan must define each one exactly, name it as a plan decision and test it on made-up ledgers in a temporary git repository built by the test:

- The two snapshots of a task (FR-02) are the 40-character id on its `T<id>: start sha=<id>` line and the id on the `start` line of the next task in the same ledger. The last task of a ledger has no second snapshot and is no candidate. A `sha=nogit` start is no candidate. Both ids must resolve to a file tree in the clone; a task whose snapshot is gone is no candidate, and the program counts those.
- "Passed its first review" (FR-02): between the task's `start` line and the next task's `start` line the ledger holds exactly one event line of that task, and it is `complete` with `verdict=compliant`. A `blocked`, `retry`, `halt` or `Ruling:` line of the task in between makes it no candidate.
- The task's files are the paths of the `files=` token of that `complete` line, without the paths that start with `./` (records of the package).
- "Changes 20 to 60 lines": added plus deleted lines of the diff between the two snapshots, limited to the task's files.
- "Touches non-test code": the plan fixes the rule a program applies (the measurement used: at least one of the task's files ends in `.py` or `.sh` and is not under `tests/`) and says so.
- "No other non-`.dev` file changed between its two snapshots": no path outside the task's files and outside `.dev/` differs between the two snapshots.
- Question the earlier plan carried, to be settled here as a plan decision that the coordinator approves with the plan: a change with no added line cannot hold a planted defect (FR-06: every accepted place contains an added line), and as a clean case the two-step review can block it only through a protected finding. The draw decides planted or clean after the list is made, so every candidate must be usable as either. Proposed decision: a change with no added line in its task's files is no candidate; the program counts those.
- Each record holds what the draw and the case builders need and nothing a model sees: package (the folder name), task id, the two snapshot ids, the changed-line count, the task's files. The plan decides the format name and whether it becomes a sixth format in `ftd/formats.py` or a small format of its own beside the program; either way an unknown version string is refused, as for the five formats.
- The program prints counts: ledgers read, task starts, candidates, and each reason for "no candidate" with its number.
- One task runs the program once on the real ledgers of this checkout, saves the counts under the package's `artifacts/`, and compares them with the measured 71 in 48; a difference is reported with its cause, not hidden. Whether the real candidate file is committed in this change request is a plan decision: the specification says "the same seed and candidate list give the same draw", and a later clone may have lost snapshots, so the proposed decision is to commit it (about 70 lines of data, counted toward the limit).
- The carried check: over the real candidates, count how many the checker's secret scan refuses (their diff text between the two snapshots, limited to the task's files, scanned with `casecheck.secret_lines`), before and after the change of the section "Binding condition", and report both numbers. No diff text of a refused candidate is written anywhere.

## The seeded draw

`ftd/draw.py`: input = the candidate file and one seed; output = one file that says, per slot, which candidate fills it. Rules, each with a test:

- Slots (FR-01, decision 4, sub-issue item 4): 3 pilot slots (one clean, one planted, one spare planted) and 30 scored slots in three batches of ten, each batch five planted and five clean, with 2, 2 and 1 planted slots marked security or data loss; every other candidate is a spare, in seeded order.
- At most one case per task package while spares from unused packages remain; a second case from a package only when they have run out, and the output records the reason (FR-01; the checker's `second-package-no-note` rule needs that reason as the case's `note`). Failing-first test from the sub-issue: "The draw gives two cases to one package only when no spare is left, and records the reason." No third case from one package (the checker's `package-over-limit`).
- Replacement (FR-32): "A rejected candidate is replaced by the next spare in seeded order, and the case list records the reason. A planted slot marked security whose change has no place for such a defect is replaced the same way." The plan decides how a rejection is given to the program (proposed: a small rejections file of candidate key and reason, written by the case builders of parts 06 to 09 and read by the draw, so that running the draw again with the same seed, candidate file and rejections file gives the same output) and tests one rejection and two rejections in a row.
- Same seed, same candidate file, same rejections: byte-identical output, checked by a test that runs it twice and by one that shuffles the order of the input lines (the program sorts before it draws). A different seed gives a different assignment on the sample input.
- The random order must not depend on the Python version or on hash randomisation: the plan names the method (for example a sort by the sha256 of seed and candidate key) and says why it is stable.
- Identifiers: the draw assigns the neutral names `c01` to `c30` and `p1` to `p3` (FR-09) in an order that does not reveal which case is planted; the plan says how (the order of names within a batch must not be "planted first"), and a test checks that planted and clean names are mixed.
- The seed is one integer, given on the command line and written into the output; it is the value the case list's header later stores (`formats._HEADER`, field `seed`). No seed is written into code, a test of behaviour excepted, or into the plan. Who names the real seed is a question for the coordinator in the plan approval ask: the proposal is that the coordinator names it in writing after this change request is merged, and the real draw is run and committed at the start of part 06.
- Too few candidates for the 33 slots even with second cases: the program stops with a clear message and a non-zero exit code and writes no output.

## The trimming rule

FR-04: "A written trimming rule removes criteria and constraints that the diff cannot show. The case list records how many were removed. At least one acceptance criterion must remain." Sub-issue item 5: it "removes acceptance criteria which a reader of the change alone cannot check (they need a log, a command run or an unseen file), and records each removal."

- The written rule is a short document in the folder (for example `TRIMMING.md`): what is removed, what is kept, how a removal is recorded, with one example of each. It is the rule the case builders of parts 06 to 09 and the second reader apply.
- `ftd/trim.py` is the part of the rule a program can apply, as a function over text (pure: text and the set of paths the diff shows in, text and counts out; the file reads sit in the command). It takes a task's text from its plan (the task's section with its acceptance criteria and the plan's constraints) and writes `task.md` in the form the checker's criterion rule recognises (plan decision of the second change request: a line `Acceptance criteria:` followed by `- ` bullets, ended by any other non-blank line), and returns `criteria_removed` and `constraints_removed`, the two counts of the case record.
- What the program removes must be defined exactly and tested: at least a criterion or constraint that cites a path under `artifacts/` (failing-first test from the sub-issue: "A criterion that cites a file under `artifacts/` is removed by the trimming rule and counted."); the plan decides which further classes a program can recognise without judgement (a cited path that the diff does not show; a criterion that asks for a command run or a saved output) and which stay with the person who builds the case, and says so in the written rule.
- When no criterion is left the function says so, and the candidate is rejected through the draw's replacement rule (the checker's `no-criterion` code is the backstop).
- The plan states how a task's section and its criteria are found in a plan file of schema `workflow-plan/1.2` (and what happens with an older plan form), grounded in two or three real finished packages it names; a plan form the program cannot read is reported, not guessed.

## Binding condition of the coordinator: the secret scan

Coordinator, msg_007c22fa89f5 (2026-12-26): "Binding condition for your next change request: before the first case file is committed, the checker refuses all five shapes (the review suggests the assignment kind of the issue skill's comment scanner as a second source; count first how many ordinary lines it would refuse). Put that in the third plan or tell me which later plan carries it."

- The five shapes that the imported shared patterns miss (found by the GLM 5.4 review of pull request 1918, tested by the coordinator), each with a made-up value of 40 characters: `api_key = "value"`, `"api_key": "value"`, `AWS_SECRET_ACCESS_KEY=value`, `secret=value`, `passphrase=value`.
- This plan carries the condition: `casecheck.is_secret` refuses all five, in a case file and in a line or decoded value of the case list, with one failing-first test row per shape and place; every test value is built at run time from parts, so that no file of this change holds text a secret scanner matches.
- How: a plan decision, made after measuring. Lead: `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` (the `assignment` kind and `kinds_found`); the review says it matches four of the five (not the upper-case AWS name) and that it refused 2 of 3 ordinary code lines such as `token = get_token(request)`. That file is a script in a skill folder with a hyphen in its path and no package file, so it cannot be imported by a dotted name; the plan says how it would be loaded, or decides on a small pattern of the experiment's own in `ftd/casecheck.py` instead. The earlier plan decision "no pattern is added or copied" is replaced by this order of the coordinator; the plan says so.
- "Count first how many ordinary lines it would refuse": one task measures, for each option, how many of the real candidates would be refused (the count of the section "The candidate list"), and the plan's decision rule is written before the measurement (for example: the option that refuses all five shapes and the fewest real candidates). A wrongly refused candidate is replaced by the next spare (FR-32), so the cost of a false refusal is one candidate; the plan states the number at which the draw would run short.
- The gap in the repository's shared pattern table itself is taken to the owner by the coordinator; this plan changes no file under `src/`.
- The frozen list of imported files (parts 05 and 11) gains any file this change makes the checker import.

## The command

One command file per program or one file with sub-commands, the plan decides; like `check_cases.py` it sits at the top of the folder, finds the `ftd` package by Python's own rule for a script run by path, prints one line on wrong usage and exits 2, and never prints a traceback for an unreadable input. The README documents each run. One task runs each documented command once and saves the output.

## Rules kept from the earlier plans

- Test-first: in every task the tests are written first and seen to fail, and the failing run is saved under the package's `artifacts/` before the code is written. A saved test run holds the command, the exit code and at most the last 15 lines of output. Tests run with `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q`. Tests that share one shape are one table-driven test.
- Tests of `candidates.py` build a small git repository and made-up ledgers in pytest's temporary folder; they start `git` as a process there and nowhere else, read nothing of the real repository and need no network. The search for network use looks for import statements of `socket`, `urllib`, `requests` and `http`; `subprocess` is allowed in `ftd/candidates.py` only, and a test pins that `ftd/casecheck.py`, `ftd/draw.py` and `ftd/trim.py` do not import it.
- One named task runs `make test`, `make lint` and `make verify-sync` once and saves, for each, the command, the exit code and the closing summary lines; a full log over 1,000 lines stays out of git and is listed with its sha256 in `artifacts/raw-records.md`. `make lint` does not cover `.dev/`, so the same task runs `uv run ruff check .dev/eval-workspaces/exp-find-then-disprove`.
- State of `make test`, to be written into that task: the checkout holds the repair of the nine session-settings tests (commit 704c96b49), so none of them is accepted any more (coordinator, msg_5b0a0b988055 and msg_9fd50f607a35). Any failing test, or a lint or sync failure, is recorded by name with its last lines, the executor changes nothing, stops and reports to the coordinator, and the check is never recorded as passing. No Ruling line is written by the executor.
- Size: the limit counts code, tests, data and documents, not the task records under `.dev/tasks/` (coordinator, msg_2d2d8b87df47). Estimate, not a cap: `ftd/candidates.py` 130; `ftd/draw.py` 130; `ftd/trim.py` 80; commands 60; the written rule 40; tests 520; secret-scan change and tests 70; candidate data 75; README 10. About 1,100. One task measures the real count against the starting commit saved by the first task. "If the measured count of a piece passes 1,500, stop and tell me before the push" (coordinator, msg_6eadf96fb83e).
- Scope check: the first task saves the starting commit id and the untracked-file baseline with the lines under the folder, under `.dev/tasks/` and under the never-committed working folders (`.dev/brainstorms/`, `.dev/decisions/`, `.dev/issues/1671/`, `.dev/reflect/`, `.dev/pr-monitor/`) removed; at the end every changed path lies under the folder or `.dev/tasks/` and the remainder is unchanged.
- The plan makes no commit, push or pull request; its last task ends with the measured counts and the saved check records, and the executor reports to the coordinator before the commit.
- Python runs through `uv` only. Standard library only. No model name in code or tests. `SPEC.md` and `DESIGN.md` stay byte copies. Generated records over 1,000 lines stay out of the commit.

## Carried to later work

- Parts 06 to 09 (case batches): the real draw is run with the seed the coordinator names; a rejected candidate is written into the rejections file with its reason; the case's `note` carries the reason of a second case from one package; before the first real case is committed, the `cases/` folder is added to the exclude lists of the automatic file fixers (`.pre-commit-config.yaml`); each batch's pull request text lists, per case, who planted it and who read it (coordinator, msg_afbde57f3e30).
- Follow-up candidates recorded by the coordinator, not built here unless the plan needs them: a field for who planted a case; a hunk header with thousands of digits makes the diff reader raise a plain `ValueError`; the command reads the case list twice; no test row for a cases folder that does not exist; untested branches of the list check; a `check_case` test with a two-file diff.
- Part 02: the reply reader turns a reply's "line 0" or a negative line into null.
- Parts 05 and 11 (freeze): the frozen list of imported files.
- Parts 10 to 12: every failed attempt is listed among the calls of its repeat row; the runner calls `check_list` with the full-set rules at its start.
- Part 09: the two parts of FR-07 that a program cannot check.

## Regeneration after the first review: what overrides the text above

The first plan made from this request (package `TASK-WF-plan1873CRequest-20261226-052517`) failed its review with 4 blocking findings (`.dev/reflect/pre-plan1873CRequest-20261226054114/REPORT.md`, findings M1 to M9). Where this section and the text above disagree, this section wins.

### Measured again after the review (2026-12-26, HEAD c6977b1fd, counts only)

- With the rules exactly as the first plan wrote them (the first measurement had not yet dropped `.dev/tasks/` paths from a task's files): 82 candidates in 54 packages before any rule that reads the diff text.
- "Passed its first review": 21 task starts have an event line of another task between their two `start` lines. With the rule of this request (only the task's own lines count) none of the 21 becomes a candidate: the candidate list is the same 82 under both rules.
- Size of a case: the checker refuses a case over 130 lines or 24 KB (`ftd/casecheck.py:20`, `:66-74`). The diff text alone is over that limit for 9 of the 82 candidates (a diff shows unchanged lines around each change). With the task's whole section and every constraint of its plan added, before any trimming, 19 of the 82 are over (11 with the section alone).
- Machine settings: for all 82 candidates the diff text made with pinned prefixes and options is byte-equal to the one made without them on this machine, and the diff reader reads all 82.
- After the three rules that read the diff text, in this order (the diff reader refuses it: 0; the diff alone is over the case limit: 9; the wider secret scan refuses a line: 4): 69 candidates in 46 packages, 17 of them with two or more candidates, a supply of 63 against the 33 the draw needs.

### Blocking findings the new plan must repair

- M1: the mark "second case of its package" must be worked out after all rejections are applied, from the final slots: every slot of a package that holds two slots carries the sentence, and no slot of a package that holds one slot does. The `note` field also carries the reason of a replacement, so the note is built from the two facts and a replacement reason is never erased. Pilot slots count as slots of a package. A later rejection can add the sentence to a case that an earlier batch already saved; the plan carries to parts 06 to 09 that the case list is brought in line in the same change. A printed number counts packages with two slots, not slots. Tests: over several seeds and every single rejection, the sentence is on a slot exactly when its package holds two slots, the draw written as a case list in slot order passes the checker's package rule (`casecheck.task_rule`), at least one of those runs puts the second candidate of a package into an earlier slot than the first, and a replacement reason survives.
- M2: the rule "exactly one event line, of this task" between the two `start` lines is stricter than this request (which counts only the task's own lines). The new plan keeps the stricter rule, because an event line of another task in the range means two tasks were worked on at the same time and the two snapshots can hold the other task's change, and it names the rule in its list of departures from this request for the coordinator to approve or refuse, with the measured cost (0 of 21).
- M3: the program, not only its tests, makes the diff text independent of the machine: every `git` call of the program runs with the global and system settings switched off, and the call for the diff text pins its output options on the command line (path prefixes `a/` and `b/`, three unchanged lines around a change, no rename detection, no colour, no outside diff program, no text conversion, full object ids). A candidate whose diff text the diff reader refuses gets a reason of its own. A test sets `diff.noprefix` and `diff.mnemonicPrefix` in the made-up repository's own settings and gets the same diff text. What stays unpinned is named as a known limit.
- M4: every sub-command catches the errors `check_cases.py` catches (a format error, text that is not UTF-8, an operating-system error, and the error Python raises for input nested too deeply) and its own; a test row gives the draw a deeply nested line in each of its two input files and demands one line, no traceback and exit code 2.

### Medium findings the new plan must not repeat

- M5: a candidate whose diff text alone is over the case limit can never become a case; the program leaves it out with a reason of its own and counts it. The plan says what stays unmeasured (the task text, which trimming by a person shortens) and gives the planning numbers above.
- M6: `TRIMMING.md` holds one example of a recorded removal (the line the `trim` command prints and the one-line reason of a removal by a person), and its check asks for it.
- M7: the request above asks that one task measures every secret-scan option against the real candidates. The options were measured while the first plan was written; the task measures only today's scan and the chosen pattern. The new plan names this as a departure for the coordinator to approve or refuse, and names the rule that chose among the options that refuse all five shapes.
- M8: the request above limits a saved test run to the command, the exit code and the last 15 lines of output. The plan generator's gate requires the summary that `superclaude evidence capture` writes, which can be longer (it keeps failing lines and traceback lines). The new plan names this as a departure for the coordinator to approve or refuse. A saved failing run of the secret tests must not hold a made-up test value: test ids are fixed names, each such test compares values worked out before its `assert`, and one criterion scans every saved record of the package with the checker's secret scan and finds no hit.
- M9 (note, cheap to close): the two Constraint sentences are corrected: the existing test `tests/test_check_cases_command.py` also starts a process (the check command), and `ftd/candidates.py` reads the ledgers itself.

### Limits found by the evidence check, to respect in the wording

- M1: the checker's refusal depends on the order of the case list; marking both slots is correct in any order.
- M5: the size rule also counts the case's line in the case list, as one line plus its bytes (`ftd/casecheck.py:66-69`).
- M8: the summary keeps a tail of up to 40 lines only when the output has no result line; the head, the failing lines and the traceback lines are always kept (`src/superclaude/cli/evidence/summarize.py:234-281`).

## Revision 1

- Replaces package: TASK-WF-plan1873CRequest-20261226-062320 (archived under .dev/tasks/archive/TASK-WF-plan1873CRequest-20261226-062320/)
- Review report: .dev/reflect/pre-plan1873CRequest-20261226063344/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan1873CRequest-20261226-070308 (archived under .dev/tasks/archive/TASK-WF-plan1873CRequest-20261226-070308/)
- Review report: .dev/reflect/rereview-plan1873CRequest-20261226071500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-plan1873CRequest-20261226-071011 (archived under .dev/tasks/archive/TASK-WF-plan1873CRequest-20261226-071011/)
- Review report: .dev/reflect/rereview-plan1873CRequest-20261226072500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
