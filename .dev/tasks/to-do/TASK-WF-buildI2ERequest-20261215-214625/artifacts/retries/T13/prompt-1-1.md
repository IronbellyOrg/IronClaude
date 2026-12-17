Review one task for spec compliance.

Task brief: ## Task 13: Fill `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2e.md`

Fill the result file (a stub exists, with placeholder markers for each section) section by section from the ledger and the logs: where it is; per ref, what changed and the number of disagreements each independent read found, in order, with the last read marked; the three smaller items; the tests kept or added; the test and lint output with the failures named; the open code questions of the verification's section 8 (the six new ones, each re-checked against the code, and the builder's 24 of `result-build-i2d.md` carried over and marked as carried, with question 14 answered as keep) plus the two items of Task 2 and Task 8 that name a code difference; deviations with reasons; and what is not verified (including the M2 test and the 11 older unpinned sentences not done, and the code comments at `state.py:597, 947`, `qa.py:85`, `iterplan.py:2500` and `review.py:6, 400` that are code, not text). The words "pushed" and "committed" are not written in it, except in the one line Task 14 writes after the push (B1).

Acceptance criteria:
- `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2e.md` holds no placeholder marker, its first status line reads `Status: complete` for the work of this plan, and each ref with a finding has its read counts in order with the last read marked.
- The open code questions section lists every question with the code line it rests on, and no code file outside `tests/` was changed.
- The file holds no em dash, no size number written as a limit and neither of the words "pushed" and "committed" anywhere except in the one line Task 14 writes after the push (B1).

Depends on: Task 12

AC ids: T13.AC1, T13.AC2, T13.AC3 (in source order, one per acceptance bullet)
Global constraints: - `S` below means `src/superclaude/skills/sc-iteration-plan-protocol`. The ledger is `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md` (a stub exists, first line `Status: STUB`). The verification is `.dev/brainstorms/20261209-iteration-planning-skill/verification-planning-3.md` (sections 2, 7 and 8). The brief is `.dev/brainstorms/20261209-iteration-planning-skill/build-i2e-brief.md`; where it differs from this plan, the brief wins.
- Fix the TEXT, never the code. Editable: the refs under `S/refs/`, `S/SKILL.md`, `S/data/error-codes.json` (every error-row edit is made in the `SKILL.md` table and in the JSON together, because a test compares them both ways), `src/superclaude/commands/iteration-plan.md`, `docs/user-guide/commands.md`, the two design copies `docs/designs/sc-iteration-plan.md` and `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` (patched in place by hand, only where a sentence there states what the text now corrects), and tests. The only Python files that may change are tests. If a text disagrees with code that looks wrong against the design, change neither and put the question in `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2e.md` under the heading "Open code questions for the design owner".
- A cited line of the verification is a lead, not a fact. Each task re-reads the cited code lines itself, records in the ledger whether the item holds, and fixes only what holds. A report that does not hold is recorded with the reason and left alone. A statement the code does not show is deleted or written as "not stated", never guessed. A claim about a message, exit code or wave is read at the raise site, not copied from another ref.
- No size number anywhere as a limit. A count may appear only as a measured fact. Where a value lives in `S/data/*.json` or in a code constant, name the key or the constant and never copy the number. "Three review rounds" stays (it is the review engine's own cap).
- The independent read loop, which every task that edits a text runs. Edit the text. Then spawn a fresh read-only `reflect-reviewer` agent (a new agent for every read, never a continued one). Its prompt names only the file to read and the code files and functions the file names, and asks it to read every row, cell and sentence against the whole function it names and list each place where the text omits a condition the code enforces, states a condition the code does not enforce, or misstates a value, order, count, exit code, wave, error code or file (mark an omission COMPLETE-CLAIMING when the text reads as the whole rule; give text line, code line and what is wrong; say what it compared and found equal). The prompt never holds the task's notes, the verification's tables, earlier reads or a list of what changed. Wording that changes no condition is a note. The task re-reads the code line itself for each reported disagreement and fixes the text of each one that holds. Any edit of the text after a read, however small, means a new fresh read. The text is done only when its latest read came after its latest edit and reported no Blocking disagreement. Do not stop at three reads if the last read still finds one; stop only when a read finds none, or when five reads in a row each still find some, and then write down exactly what is left and why. The reader prompt files are saved next to the ledger entries' evidence under `./artifacts/` of this package.
- Ledger entry per text, appended stub-first to the ledger: the text, the code read, then one line per event in order ("edit", "read k: sha256 of the file the reader was given, N disagreements reported, H held" (M2) with each held one as text line, code line, what the text said, what the code does, what changed), a mark on the read that was last, and what is left. The first line of the ledger changes from `Status: STUB` to `Status: complete` only in the last task that appends to it. A text edit forced after Task 11 (by a failing test or sweep in Task 12 or Task 13) reopens the read loop for that text and the ledger entry before that task finishes (M6).
- A task that changes or removes a sentence that a test pins updates that pin in the same task (the pinned phrase lists and their paired negatives keep failing when the phrase is removed) and runs the file's tests before it finishes. The ClickUp skill's tests import eight names from `tests/skills/test_iteration_plan_protocol.py`: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`. Each stays importable with the same meaning.
- Never run a live GitHub or ClickUp write; never write to GitHub except pushing the branch. Never stage anything under `.claude/` (edit `src/`, run `make sync-dev`, then `make verify-sync`). Do not edit a finished plan package or the I-2d package. Plain English, no em dashes, no wide dashes in the skill text. `uv run` only; ruff is pinned at 0.15.20.
Start sha: f2863c3a28e8e59ef3aa326c4098e3441ef60000
Diff against the start snapshot: 
diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2e.md b/.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2e.md
index 7d117d1f4..b79cfeca5 100644
--- a/.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2e.md
+++ b/.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2e.md
@@ -1,6 +1,6 @@
 # Result of the I-2e build run: iteration planning skill, the 33 sentences the third verification found
 
-Status: filled in; the id of the work commit is added at the end by the last step.
+Status: complete for the work of this plan (the id of the work commit is added at the end by the last step).
 
 ## Where it is
 
@@ -81,13 +81,13 @@ All run at the end of Task 12 from the work area, after the last text edit and t
 | `uv run --with ruff==0.15.20 ruff check src/ tests/` | exit 0, "All checks passed!" | `t12-ruff.log` |
 | `ruff format --check src/ tests/` | exit 0, 1335 files already formatted | `t12-ruff.log` |
 | `uv run pytest` on `tests/skills/test_worker_contract.py`, `tests/skills/test_turn_end_marker.py`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/commands/test_iteration_plan_command.py`, `tests/skills/iteration_plan`, `tests/hooks/test_iterplan_guard_lists.py`, `tests/hooks/test_iterplan_worker_guard.py`, `tests/docs` | exit 0: 3854 passed, 3 skipped, 0 failed, in 302 s (the first run, before the intake.md fix below, was 3852 passed, 3 skipped: `t12-tests-first-run.log`) | `t12-tests.log` |
-| size-limit sweep (A: the 788 lines this increment added under `src/`, `docs/`, the design-spec and `tests/`; B: the skill folder, the command, both design copies and the two protocol tests) | A: no hit. B: only old design lines that this increment did not add (the review engine's own three rounds, configured team-file values, the watcher's own rate), each judged in the log. No em dash or en dash in an added line | `t12-size-sweep.log` |
+| size-limit sweep (A: every line this increment added under `src/`, `docs/`, the design-spec and `tests/` (788 of them); B: the skill folder, the command, both design copies and the two protocol tests) | A: no hit. B: only old design lines that this increment did not add (the review engine's own three rounds, configured team-file values, the watcher's own rate), each judged in the log. No em dash or en dash in an added line | `t12-size-sweep.log` |
 | hash proof, `/tmp/i2e/finalcheck.sh` | 23 of 23 OK, `bad=0`, after the intake.md fix and its reads | `t12-final-hash-check.log` |
 | `git diff --name-only 5459518ef` | 46 files, no path under `.claude/`, no `.py` outside `tests/` | `t11-diff-names.log` |
 
 Failures, named: the final run has none, so no base-commit comparison was needed (`t12-failures.log`). Two earlier, expected failure sets happened during the run and are not on the base: (1) after Task 8, two command tests (`test_boundaries_match_the_skill_will_do_and_will_not_do`, `test_changing_one_boundary_bullet_fails`) failed until Task 9 copied the skill's Will Do and Will Not bullets into the command; (2) during Task 11, 938 pin test cases failed while 18 phrases were stale after text edits, until the pin pass reworded them. The 3 skipped tests are skip marks of the repository's own test files (one is in `tests/docs/test_branch_protection_rulesets.py`); this run did not change them and did not look into why they are skipped.
 
-**A defect found by the Task 12 review.** The first size sweep used a pattern without "characters" and found nothing. The reviewer found `refs/intake.md` line 18 (and its pin) writing "at least 3 characters", a number copied from the constant `RE_QUOTE` in `lib/rulings.py:29`. Both now name the constant. That edit reopened the read loop for `intake.md`: read 7 found two more omissions (the empty folders of the run folder, and that `--amend` replaces `config.lock.json` and moves the config hash), edit 8 fixed them with two new pins, and read 8 found none. The sweep was re-run with the wider pattern over both scopes and the logs of Task 12 were made again.
+**A defect found by the Task 12 review.** The first size sweep used a pattern without "characters" and found nothing. The reviewer found `refs/intake.md` line 18 (and its pin) writing a minimum length in characters, a number copied from the constant `RE_QUOTE` in `lib/rulings.py:29`. Both now name the constant. That edit reopened the read loop for `intake.md`: read 7 found two more omissions (the empty folders of the run folder, and that `--amend` replaces `config.lock.json` and moves the config hash), edit 8 fixed them with two new pins, and read 8 found none. The sweep was re-run with the wider pattern over both scopes and the logs of Task 12 were made again.
 
 `ruff check` over `probe-i2e` passes. `ruff check` over `probe-i2d` still reports its one old F541 (finished I-2d package, not edited).
 
@@ -132,7 +132,31 @@ None of these changed any code. Each says what the text now states (so the text
 
 **C. Design copies kept as they are (design text, not corrected; see Deviations):** `docs/designs/sc-iteration-plan.md` and `design-spec.md` keep three sentences of the install-folder paragraph that differ from the code: "every later verb of that run refuses" (the code: `status`, `status --final` and the not-built verbs do not), "the config file the run was started with" (after `intake --amend --config` the hashed file is the one named last), and the omission that `__pycache__` folders and `.pyc` files are not hashed. They also keep "3 rounds" (that is the review engine's own default cap, which stays: question 14 of I-2d is answered, keep "three rounds").
 
-**D. The 24 questions of `result-build-i2d.md`, "Open questions for the design owner":** carried over unchanged; the verifier spot-checked 12, 17, 18, 21 and 24 against the code and they hold. Question 14 (the count of three review rounds) now has its answer: it is the review engine's own cap (`lib/qa.py:123-125`, the ledger's `cap_reviews`), not a skill size cap, so keep it. Question 2 (`E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT` and `E-ITER-HAND-EDIT-UNVERIFIED` are raised nowhere) was confirmed; the three rows say so.
+**D. CARRIED, the 24 questions of `result-build-i2d.md` ("Open questions for the design owner"), numbered as there.** Carried over, not re-opened by this run. The verifier spot-checked 12, 17, 18, 21 and 24 against the code and they hold; this run's reads re-read the code lines of the others where a text sentence rests on them.
+- I-2d 1: task id format; `<feature id>-<person id>` can join two pairs to one id; the config loader refuses every such config (`lib/config.py:430-439`) and `build map` fails with a problem (`lib/workmap.py:310-317`). Keep, or change the join.
+- I-2d 2: `E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT` and `E-ITER-HAND-EDIT-UNVERIFIED` are raised nowhere (confirmed by the reads; the three rows say so). Build the checks or retire the codes.
+- I-2d 3: a run closed with `status --final` cannot be resumed; `--final` releases the lock and nothing recreates it (`lib/closeout.py:478-490`, `lib/state.py:204-208`).
+- I-2d 4: `E-ITER-CYCLE` is raised at wave 3 only (`lib/themes.py:300-304`); a wave 7 lane cycle fails `build map` with a message and no code.
+- I-2d 5: MAP-13 and MAP-14 skip the light profile's `shared-scope` exclusion (`lib/mapcheck.py:270-283`).
+- I-2d 6: the candidate check of a `person` ruling is dead code (`lib/rulings.py:160-166`; same as item 8 above).
+- I-2d 7: `record_acceptance` of the review ledger has no caller in `scripts/`.
+- I-2d 8: the light ceiling has no end check.
+- I-2d 9: the design-check script still pins 37 codes (`design-checks/check_design_vs_requirements.py`, `added-by-design.json`); both should say 38 or be retired.
+- I-2d 10: MAP-2 and `select` read the issue state from different files (`lib/selection.py:337-348`, `lib/mapcheck.py:59`; see item 7 above).
+- I-2d 11: a `person` ruling does not mark wave 5 stale although `select` reads it in rule 15 (`data/vocabulary.json:382-396`).
+- I-2d 12: `NEXT wave=` is documented and printed nowhere (`lib/state.py:597, 947`, `lib/qa.py:85`; see item 30 above).
+- I-2d 13: a third `apply --approved` turns settled stories into drift: the first repeat reads an `approved` row as `already-correct`, the next repeat finds that row not `verified` and reads the story's rows as `drift`, so wave 11 cannot end (`lib/apply.py:478, 693-719`, `lib/state.py:901`).
+- I-2d 14: the review engine's three rounds are stated in the texts. ANSWERED: keep "three rounds"; it is the review engine's own cap (`lib/qa.py:123-125`, the ledger's `cap_reviews`), not a size limit of the skill.
+- I-2d 15: `pairs` run again after a links review round overwrites the filled link reports with no refusal (`iterplan.py:1280-1283, 1963-1965`, `lib/state.py:640-659`).
+- I-2d 16: after a links review round has started, a link report cannot be edited at all (`lib/links.py:311`, `lib/cards.py:356-364`).
+- I-2d 17: with no open in-scope issue, `prepare` writes no `manifest.tsv`, so `check cards` always fails and wave 2 never ends (`iterplan.py:935-936`, `lib/cards.py:375-376`).
+- I-2d 18: an `--at` time with no UTC offset passes `ruling approve` and crashes `apply --approved` (same as item 10 above; `iterplan.py:2262`, `lib/apply.py:74-79`).
+- I-2d 19: a run whose `record.md` lacks the wave 12 line can report `outcome: complete` while wave 12 never ended (`lib/closeout.py:227, 250-261`, `lib/state.py:596-604`).
+- I-2d 20: `pull` and `live` turn a board item cut off after one page into exit 1 while the same code carries exit 3 where it is raised (`iterplan.py:685-694, 1750-1756`).
+- I-2d 21: wave 1 can end after a failed `ongoing`, because the file is written before the row count check (`iterplan.py:757-768`, `lib/state.py:782-789`).
+- I-2d 22: messages that say more than the code does: the `E-ITER-GH-AUTH` message (`lib/intake.py:57`, same as item 11 above), `lib/config.py:3` (refusals carry a key path, but `iterplan.py:311` prints only the message), and the review wait line (`lib/review.py:410`) that says to run a new round at the cap where `prepare qa` refuses one (`lib/qa.py:136-138`).
+- I-2d 23: `E-ITER-GH-READ` cases and `E-ITER-REPO-REFUSED` and `E-ITER-WRITER` inside an `apply` row end the row `failed` with exit 1, not as a stop with exit 3 or 4 (`lib/apply.py:395-402`); decide whether a refusal of the wrapper should stop the run.
+- I-2d 24: `brief` raises `E-ITER-WORKER-STALLED` (exit 4) when no `HOME` is set, through the model list it reads (`lib/brief.py:108-125`). Catch it there, or accept.
 
 ## Deviations, with reasons
 

Note: the ledger .dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md (section ## tests (Task 10) holds a table of the pinned items) is left out of this diff to keep it readable; read it from disk.

Note: the test files under tests/ (pin lists) are left out of this diff; Task 11 changes no test except the pin pass whose log and ledger rows are in the package artifacts (t11-tests.log, t11-pin-probe.log) and the ledger part file drift-sweep-i2e-final/pins.md.


Codegraph context
index_state: fresh
checked_at: 2026-12-15T21:51:35Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: this task changes skill text and test pin lists, no code symbol, so no dependent outside the diff was listed.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
