# Issue 1674, parts 07 and 08 (one joined plan): step scripts, code export, freeze, trial on 3 packages, then the scored run and the result

## In plain words

Background: issue 1674 is an experiment that gives every saved review finding one recorded answer. Parts 01 to 04 are merged; parts 05 and 06 are in pull request 1954. This joined plan covers part 07 (the experiment's own plan file, the step scripts that join the parts, the code export, the freeze by hash, and a trial on 3 packages that are never scored) and part 08 (the scored run on 30 packages and the result). These are the first parts with real model calls.
What each answer does: No answer needed. This is the source of a plan. The plan it produces goes to the coordinator for approval; no model call and no paid call is made before the coordinator's own word.
Risks: the counted size is at its limit (1,640 of 2,000 lines used, 360 left for this plan). The trial may show a fault in a prompt, a parser or the reading of saved session records; at most 2 rounds of fixes are allowed and no pass-rule number may change because of trial results. A change to a frozen file after the freeze voids every scored call.

## What to build and run

All files go into `.dev/eval-workspaces/exp-finding-followups/`. The work orders are `.dev/issues/1674/sub-issues/07-plan-runner-pilot-freeze.md` and `.dev/issues/1674/sub-issues/08-scored-run-and-result.md`; build and run what they list, with the owner's cuts and the readings below. Full rules: `.dev/brainstorms/20261225-140602-finding-followups-experiment/merged-requirements.md` (sections 2.7, 2.9, 2.10, 2.12, 2.13, 3.1, 3.4; FR-18 to FR-23; NFR-1 to NFR-7; D7, D8) and `design-spec.md` in the same folder (sections 3, 5 and 7).

- Part 07, built without any model call: `PLAN.md`, `freeze.py`, `steps.py` (see cut f), `test_freeze.py`, `test_steps.py`, and the binding repair of `score.write_result` below.
- Part 07, with model calls, only after the coordinator's word: one proving helper call, the trial on packages 31 to 33 of `cases.json`, at most 2 rounds of fixes, the projection for both stages written into `PLAN.md`, then `freeze.json`.
- Part 08, only after part 07 is merged and the coordinator's word is given on the written projection: the scored run in two stages of 15 packages, `result.json` and `result.md`.

Build on the existing files of the folder and write no second copy of a rule: `schema.py`, `notes.py`, `issues.py` (`fetch`, `write_snapshot`, `known_match`), `answer.py` (`build_packet`, `check_reply`), `drafts.py` (`apply_serious`, `join`, `write_drafts`), `collect.py` (`collect_call`, `load_reply`), `readers.py` (`select`, `sections`, `packets`, `rating_rows`, `check_packets`, `check_row`), `score.py` (`outcome`, `write_rows`, `write_result`). Existing files are edited only where this source says so.

## Order of the work (one plan, two pull requests)

1. Tasks that build code and `PLAN.md`. No network, no model call.
2. Stop point A: report to the coordinator; the trial starts only on the coordinator's own word.
3. Trial tasks: proving call, export check, known-match check, answering calls, reader calls, fixes (at most 2 rounds), projection, freeze.
4. Submit of part 07 (outside the tasks, by the launch prompt's submit steps): full test run, report, one commit that holds the code, `PLAN.md`, `freeze.json` and `.dev/tasks`, push, pull request with `Refs IronbellyOrg/IronClaude#1674 (part 07)`. A fix that the review of that pull request asks for in a frozen file is followed by a new freeze before any scored call.
5. Stop point B: part 07 merged, and the coordinator's word on the projection (run time and number of calls). The plan package stays in `.dev/tasks/to-do/` between stop point A and the end; the same `/sc:implement` command is run again to continue.
6. Scored-run tasks of part 08, then the submit of part 08 with `Refs IronbellyOrg/IronClaude#1674 (part 08)`. No closing word with the issue number in any text (coordinator's fold-in rule 2 of 2026-12-25).

Between the freeze and the last scored call the branch takes in no newer commit of the development branch (NFR-5). The coordinator is told this at stop point B, because only the coordinator can move the branch.

## Rules that stay

- Tests are written first and must fail before the code exists. Tests use made-up repositories, records and replies in a pytest temporary directory; no test uses the network, starts a model or reads a real session record. Nothing is posted to GitHub and no GitHub issue is created. No installed command, skill, agent or hook changes; no file under `src/`, `tests/` or `.claude/` changes.
- Owner answer on the size limit, his words in chat to the coordinator, 2026-12-26 08:45 UTC: "code only with cuts". The 2,000-line limit (NFR-1) stays and counts only code and prompt files; test files, plans (`PLAN.md` included) and result files do not count. Counted so far: 1,640 (`issues.py` 138, `notes.py` 306, `schema.py` 55, `answer.py` 253, `prompts/answer.md` 43, `drafts.py` 185, `collect.py` 120, `readers.py` 165, `prompts/reader.md` 30, `score.py` 345). Aims for this plan: `freeze.py` at most 180, `steps.py` at most 150, changes to already counted files at most 30 net; 360 in all. The plan records the counted lines after every code task. If the total looks set to pass 2,000, the work stops and the coordinator is told before anything more is built; trial fixes count too.
- Cut d: no resume after a failed model call and no second send. A scored call that returned nothing or whose reply is rejected is recorded once as failed with its reason and counts toward the "incomplete" limits. In the trial, which is not scored, a call may be made again only as part of one of the 2 fix rounds.
- Cut f: no single runner with a command-line parser, and no file `run.py`. `steps.py` holds one plain function per step of design-spec section 5 (`cases`, `snapshot`, `export`, `answer_packets`, `collect`, `check_answers`, `reader_packets`, `check_packets`, `freeze`, `verify`, `score`) and one last line that calls the function named as the first argument. It holds no rule of its own. `PLAN.md` lists every step a session starts by hand, in order, with the exact command.
- Cut g: only `result.md` and `result.json` are committed by part 08. `answers.csv`, `ratings.csv`, `usage.csv`, `drafts-worth-filing.md`, packets, drafts and raw replies stay in the git-ignored `local/` folder and are listed with their sha256 in `result.json`.
- Model seats: answering model Sonnet 5.6 (helper `decide-seat-claude-sonnet-5-6`); readers GPT 6.1 Sol (`decide-seat-gpt-6-1-sol`) and Grok 4.7 (`decide-seat-grok-4-7`); one seat each, never two seats for one model; no GLM 5.4 and no Opus anywhere. Owner, relayed by the coordinator, 2026-12-25: "Opus 5.6 should be avoided in general with sonnet 5.6 being the go to"; 2026-12-23: "remove glm 5.4 from all testing."; 2026-12-12 rule that scorers, arms and cases are frozen by hash before any scored call and that a later change means running again, never rescoring.
- Who starts the calls: the worker session starts every helper by name, one packet per call, at most 5 at a time (NFR-6). This is the coordinator's condition for parts 07 and 08 as recorded in the worker's handoff notes; the coordinator's exact words are not in this file, so the plan approval must confirm it. No script starts a model or an agent session (FR-22).
- Smallest test first (owner, 2026-12-24): the trial is 3 packages; one answering call is timed before the other two are made.
- Generated logs and evidence over 1,000 lines stay out of git; `uv run superclaude evidence check --range origin/integration...HEAD` must pass before each commit.
- The test command is `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q`, the lint command `uv run ruff check .dev/eval-workspaces/exp-finding-followups/`. `.dev/tasks/` is always staged. No task commits or pushes.

## Binding requirements carried over from parts 03 to 06

1. Binding (coordinator, 2026-12-26 22:01 UTC, reported to the owner): a failed second `write_result` call into the same folder must not remove an earlier good result set. Either every call gets an empty folder, or the earlier complete set is kept until all three new files have passed their scan. A test proves it. `write_result` gets its first caller in this plan (`steps.score`).
2. Every `drafts.write_drafts` call gets its own folder.
3. Nothing leaves `local/` unmasked: `result.md` and `result.json` are written only through `score._write` (masked, then scanned). A step that cannot get a file through the scan stops, prints the kind of hit and never the text, and leaves the earlier files as they were.
4. Reply files, packets, drafts and rows stay below the experiment's own `local/`; no step copies one out.

## Readings the plan must state as its own (each is confirmed or changed at plan approval)

- R1, the freeze check of FR-19. The requirement says "the working folder equals the pool commit outside `.dev/`". That cannot hold: the pool commit `74166bceb2` is an ancestor of the branch and 287 files outside `.dev/` differ from it today. Reading: `freeze.json` records the commit the freeze was made on and the git tree of that commit without `.dev/`; the check passes when the tracked files outside `.dev/` are unchanged against that tree and the sha256 of every frozen file matches. The export is checked apart: its list of files with their sha256 is frozen and compared.
- R2, the cited path in a reader packet (`readers.py:82`, final review note of parts 05 and 06). Requirement 2.7 hides from the readers the answer, its reason, which step made the item, whether it is a control, the notes file path and the other reader's ratings. It does not hide a package name. Reading: the cited path is shown as it is, also when it is a single cited `.dev/` file whose path holds a package name; the stricter sentence of the plan of parts 05 and 06 is given up, and `PLAN.md` says so under its limits.
- R3, the export (FR-23). Built by `freeze.py` from git objects of the pool commit (never from the working folder) into `<system temporary directory>/exp-1674-export/`, with the single cited `.dev/` files and `issues/` (index and one file per issue from the snapshot). A cited notes file, `progress.md` or review file is never copied.
- R4, what is frozen: `PLAN.md`, `pass-rule.json`, both prompts, every code file and test file of the folder, `cases.json`, every answering packet of stages 1 and 2, the issue snapshot, the export file list, and for each of the three helpers the sha256 of the definition file that is loaded (project copy `.claude/agents/<name>.md` first, else `~/.claude/agents/<name>.md`), the requested model and effort, and the served model seen in the trial. The freeze is refused when a frozen file is missing, when a scored reply exists, or when a gate of "Ready to freeze when" (sub-issue file 07) is not recorded as met.
- R5, a served model name. If the trial shows that a helper is served under another spelling than `pass-rule.json` holds (for example for Grok 4.7), the spelling in `pass-rule.json` is corrected before the freeze. That is a name, not a pass-rule number; no number changes.
- R6, what the trial must also try and write down (follow-ups of the earlier reviews): a search pattern with braces such as `{/etc,x}/*` against the leak check (`collect.py:76`); how the helpers' search tool treats an absolute pattern; a reader answer of `no` or `n/a` in `serious` or `secret_text`; `item` given as text; mask markers and the form of an issue number in a reply. A fault found counts as one of the 2 fix rounds.
- R7, the text a reader wrote as concern or trigger goes unmasked into a check packet. Packets never leave `local/`, so this stays as it is and is named under the limits in `PLAN.md`.
- R8, the projection. After the trial, `PLAN.md` gets the measured tokens and time per call and the projected number of calls and run time for stage 1 and stage 2. It is written before the freeze (the file is frozen) and reported to the coordinator at stop point B.
- R9, after a change to a frozen file: old scored outputs move to `local/void-<n>/`, a new freeze is made, all scored calls run again, and `result.md` lists every voided run (FR-20). No step rescores old replies.
- R10, the acceptance checks of part 08 (sub-issue file 08, checks 1 to 8) are the acceptance criteria of the scored-run tasks. Check 7 is read with cut g and this plan's files: the diff lists only the experiment folder and `.dev/tasks/`.

## Notes from earlier reviews that this plan may take up only if they cost no counted line beyond the aims

`wall_seconds` on Python 3.10 with a time ending in `Z`; a lone surrogate character in a reply; `load_reply` on a missing file; a field over 131,072 characters (F2.2); only the count of findings not assessed is printed (F2.4); the result does not say which control counts are errors (F3.1); a stopped run does not print the unparsed count of each stage 2 package (F3.2). Each one not taken up is named under the limits in `PLAN.md`.

## Added for the rebuilt plan (after the first review, 2026-12-27)

The first plan built from this source (package `TASK-WF-planSource0708-20261226-235736`) failed its review with 12 blocking findings, 6 Medium findings and 1 Note. The review report is `.dev/reflect/pre-planSource0708-20261227000400/REPORT.md`; its section "Fix texts" holds the agreed sentences. The rebuilt plan must repair every blocking finding and must not repeat the Medium findings and the Note. "Usage row" below means the saved row of one collected call, with its status (`valid` or a `failed:` reason).

Blocking findings to fix:

- Q1. The collector writes a reply file also for a rejected reply. The answer check scores a reply only when the usage file of the stage holds exactly one row for the call and its status is `valid`; it uses no reply when that one row has a `failed:` status; when the row is missing or there is more than one, the step stops, names the package and writes nothing. `collect` skips a call that already has a usage row and writes that row last. `collect` commands are run one at a time, and the answer check only after every call of the stage has its usage row.
- Q2. One problem may count only once over both stages: the answer check of stage 2 joins the rows of both stages, writes drafts for the groups of stage 2 only and saves the rows of stage 2 only; the reader packets are built from the answer rows of every stage.
- Q3. A void (moving the outputs of a run aside after a frozen file changed) also moves the packets, `freeze.json` and the two public result files, and leaves only the issue snapshot; it moves only what exists. Every fix round of the trial runs the void first and builds the packets again.
- Q4. `steps.py` gets a step `void`. `verify` fails when no freeze exists, a `collect` of stage 1 or 2 stops without a freeze, and the freeze is refused when a usage file of stage 1 or 2 exists (not: a reply file).
- Q5. `result.md` lists every voided run: `score.write_result` takes an optional list of voided runs and prints one more block for it; each void folder is marked as holding a scored call or not.
- Q6. A step `decide` loads the saved rows of stage 1 and says whether stage 2 may start.
- Q7. The call id is built from the role and the packet name; the check goes to the reader who did not raise the concern, with that reader's model; the item and the checking reader of each check packet are saved; a failed reader call writes its usage row and no rating row.
- Q8. `score` asks the writer about both public texts first and replaces neither file when one is flagged; a test puts the hit on the last public file alone.
- Q9. The size check before a commit also runs `uv run superclaude evidence check --staged`, with the files to check staged.
- Q10. The public `result.json` is written without indentation, and a test builds it for a made-up run of 30 packages and 300 calls, finds at most 200,000 bytes and passes it through the real scan.
- Q11. A row file that does not exist reads as no rows; tests run `score` with stage 1 rows only and with no ratings file.
- Q12. The acceptance check names both limits of NFR-1, 1,000 lines and 200,000 bytes, counted for the two result files with the output in the evidence.

Medium findings and the Note, which the rebuilt plan must not repeat:

- Q13. The end-to-end check also asserts the saved rating rows and the check row.
- Q14. A check tests that a changed, added or removed export file is named.
- Q15. The step `export` does not run the freeze check first, so a lost export can be built again.
- Q16. `verify` takes optional served model names.
- Q17. The freeze checks its gates before the missing files.
- Q18. The known-match check of the trial gets one exact command line, and the test of the command lines in `PLAN.md` is narrowed to `steps.py` command lines.
- N1. `PLAN.md` says under its limits that a "batch" voided by a leak is the one call that leaked.

Size: the review estimates about 40 counted lines for all fixes (not measured). The three aims are restated so that they still add up to 360: `freeze.py` at most 180, `steps.py` at most 160, changes to already counted files at most 20 net. The stop rule stays: if the total looks set to pass 2,000, the work stops and the coordinator is told.

Readings added by the review (each is confirmed or changed at plan approval):

- R11, a second edit of `score.py`. This source names for `score.py` only the repair of `write_result` (binding requirement 1). The optional list of voided runs of Q5 goes beyond that; it is this plan's reading of R9.
- R12, the public `result.json` is one long line (Q10). It then meets the limit of 1,000 lines by its form, and the limit of 200,000 bytes is the one that binds. A person reads `result.md`.
- R13, a "batch" voided by a leak is the one call that leaked, because each call gets one packet (N1).
- R14, after a void in the scored run, the fix, its test and the new `freeze.json` are committed with part 08 beside the two result files of cut g, and are named in the report to the coordinator.

## Revision 1

- Replaces package: TASK-WF-planSource0708-20261227-011800 (archived under .dev/tasks/archive/TASK-WF-planSource0708-20261227-011800/)
- Review report: .dev/reflect/pre-planSource0708-20261227012300/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-planSource0708-20261227-023545 (archived under .dev/tasks/archive/TASK-WF-planSource0708-20261227-023545/)
- Review report: .dev/reflect/rereview-planSource0708-20261227024500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-planSource0708-20261227-024613 (archived under .dev/tasks/archive/TASK-WF-planSource0708-20261227-024613/)
- Review report: .dev/reflect/rereview-planSource0708-20261227025500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 4

- Replaces package: TASK-WF-planSource0708-20261227-025559 (archived under .dev/tasks/archive/TASK-WF-planSource0708-20261227-025559/)
- Review report: .dev/reflect/revise-planSource0708-20261227064227/revision-findings.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
