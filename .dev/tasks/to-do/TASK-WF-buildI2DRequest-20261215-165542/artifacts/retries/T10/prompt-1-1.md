930c61786f1bba5e0c578f680fdd303294c83e47
Review one task for spec compliance.

Task brief: ## Task 10: Read `S/refs/snapshot.md` against `snapshot.py` and fix every disagreement

Depends on: Task 9

Edit `S/refs/snapshot.md`. Code to read: `S/scripts/lib/snapshot.py`. No row of the verification names this ref, so the decision rests on the independent read. Run the independent read of the Constraints on `S/refs/snapshot.md`, fix, repeat. Add phrases with paired negatives to `REF_PHRASES` under the `snapshot.md` key for each condition added. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- The ledger section for `snapshot.md` records each independent read's disagreement count (at most three reads) and what changed, or says that no read reported a disagreement that matters and what each read compared.
- Every disagreement that held is fixed in `S/refs/snapshot.md` from `snapshot.py`, with a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

AC ids: T10.AC1; T10.AC2; T10.AC3
T10.AC1: The ledger section for `snapshot.md` records each independent read's disagreement count (at most three reads) and what changed, or says that no read reported a disagreement that matters and what each read compared.
T10.AC2: Every disagreement that held is fixed in `S/refs/snapshot.md` from `snapshot.py`, with a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
T10.AC3: No `.py` file outside `tests/` changed.
Global constraints: - `S/` means `src/superclaude/skills/sc-iteration-plan-protocol/`; the refs are `S/refs/<name>.md`, the code is `S/scripts/iterplan.py` and `S/scripts/lib/*.py`, the data is `S/data/*.json`. The command is `src/superclaude/commands/iteration-plan.md`. The protocol test is `tests/skills/test_iteration_plan_protocol.py`.
- Fix the text, never the code. The only Python files that may change are under `tests/`. If a ref disagrees with the code and the code looks wrong against the design, change neither and write the question under "Open questions for the design owner" in `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2d.md` (a stub exists).
- The verifier's rows are in `.dev/brainstorms/20261209-iteration-planning-skill/verification-planning-2.md`, section 3: table B (B1 to B16, re-read by the verifier) and table U (reviewer-reported, ids MS-, AL-, IA-). The editing task re-reads the code line of every row it owns and decides whether a table U row holds; a row that holds is fixed, a row that does not is recorded with the reason. A claim about a message, exit code or wave is read at the raise site. A statement the code does not show is deleted or written as "not stated", never guessed.
- No size number anywhere as a limit. A count may appear only as a measured fact. A value that lives in `S/data/*.json` (a deadline, a batch size, `quiet_seconds`) is named by its data key and never copied into a ref.
- Do not edit a finished package under `.dev/tasks/done/` or `.dev/tasks/archive/`. Do not touch the ClickUp skill or pull request 1326's branch. The ClickUp skill's tests import eight names from the protocol test: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`; each stays importable with the same meaning.
- Never run a live GitHub or ClickUp write. Never stage anything under `.claude/`: edit `src/`, run `make sync-dev`, then `make verify-sync`. `.dev/tasks` is staged. Use `uv run`; ruff is pinned at 0.15.20 (`uv run --with ruff==0.15.20 ruff check src/ tests/` and `ruff format --check src/ tests/`). Plain English, no em dashes, stub-first for every new file.
- Design files: where a design sentence states what a corrected ref or error row says, patch `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` and `docs/designs/sc-iteration-plan.md` in place with the same edit, by hand, never by re-copy.
- The independent read, for every ref task below (a new fresh read-only `reflect-reviewer` agent for each read, never a continued one). Its prompt names only the file to read and the code files and functions the task lists for that file, and asks it to read every row, cell and sentence of the file against the whole function it names and list each place where the text omits a condition the code enforces, states a condition the code does not enforce, or misstates a value, order, count, exit code, wave, error code or file, with the text line, the code line and what is wrong, and to say what it compared and found equal. The prompt must not hold the editing task's notes, the verification file or its tables, earlier reads or a list of what was changed. The editing task re-reads the code line of each reported disagreement itself and fixes the ones that hold, in the table or sentence the read named. It repeats with a new agent on the corrected file, three reads at most per ref, until a read finds no disagreement that matters. A disagreement matters when it is a rule table or rule sentence that omits or misstates a condition the code enforces, or a wrong value, order, exit code, wave or error code; wording that changes no condition is a note and never blocks. After the third read it stops and writes down what is left.
- The ledger is `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md` (a stub exists, first line `Status: STUB`). Each ref task appends one section stub-first and then fills it: the ref, the code read, the number of disagreements each read reported, how many held, for each one that held the text line, the code line, what the text said, what the code does and what changed, what was left after the last read and why. Task 17 sets the first line to `Status: complete`.
- Tests: each condition added to a table or rule sentence gets a named key phrase in the protocol test (`MAP_CONDITIONS`, `SELECT_CONDITIONS`, `ASSIGN_PHRASES`, `REF_PHRASES`, `SKILL_PHRASES`, or the both-ways error-table check) with a paired negative that removes the phrase from a copy and fails. The phrase states the condition and is not a word that stays when the condition is dropped.
Start sha: 930c61786f1bba5e0c578f680fdd303294c83e47
Diff against the start snapshot: 
diff --git a/tmp/i2d/startcopy-.dev_brainstorms_20261209-iteration-planning-skill_drift-sweep-i2d.md b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
index 261621144..c8812d11d 100644
--- a/tmp/i2d/startcopy-.dev_brainstorms_20261209-iteration-planning-skill_drift-sweep-i2d.md
+++ b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
@@ -181,13 +181,15 @@ Disagreements reported by read 1: 5, by read 2: 5, by read 3: 0 (three reads). A
 
 Fixes made from the notes part of read 2: the title-word clause now says four or more letters or digits, not all digits; the identifier clause now names its character set; "nothing is written" after a failed preflight now says no plan file is written (a record line and a receipt are still written).
 
-Left after the last read (notes only): an adjustment whose text starts on the line after the colon passes because the pattern's whitespace takes the line break (`links.py:233-250`); the gate-word window is 40 characters in both branches; `#<number>` is not seen after a word character, slash or another `#`; the path extension is one to six letters or digits; `pairs --new` exits 2 as not built; `apply links` first reruns the full `check links` content check; a wave 4 rerun goes stale when `cards/batch-*.md`, `plan/buckets.md` or `plan/theme-additions/*` change; worker-filled report lines are cut by the worker text cap and the gate-word test sees only the cut text; the gate label "G4 links and G5 synthesis review" is the label of `SKILL.md:94` (the `ledger_gate` docstring names G5 and G10).
+Fixes made after the QA review of this task (not one of the three independent reads; no independent read followed them): the gate sentence now says the verb comes before the noun in the first branch and that the participle branch has the same kind of short stretch (`links.py:33-34`); a sentence says `pairs` itself marks any wave 4 worker record that is `started` or `filled` abandoned whenever one exists (`iterplan.py:1282-1283`); a sentence gives the `waiting`, `why` and `file` output and the deadline rule of the flip (`iterplan.py:1410-1421`, `state.py:754-759`); the one-line adjustment sentence says an indented continuation line after text fails and that text on an indented line after the form's colon passes (`links.py:219-220, 233`); a phrase pins the dry run's "writes no plan file". The "left" note about the adjustment is therefore replaced by the text.
+
+Left after the last read (notes only): an unindented line after the field label `adjustment:` is not joined to it (`links.py:219`); the gate-word window is 40 characters in both branches; `#<number>` is not seen after a word character, slash or another `#`; the path extension is one to six letters or digits; `pairs --new` exits 2 as not built; `apply links` first reruns the full `check links` content check; a wave 4 rerun goes stale when `cards/batch-*.md`, `plan/buckets.md` or `plan/theme-additions/*` change; worker-filled report lines are cut by the worker text cap and the gate-word test sees only the cut text; the gate label "G4 links and G5 synthesis review" is the label of `SKILL.md:94` (the `ledger_gate` docstring names G5 and G10).
 
 ## refs/review.md (Task 7)
 
 Code read: `scripts/lib/qa.py`, `scripts/lib/review.py`, `scripts/lib/brief.py` (`parse_line`), `rulings.py`, `workers.py`, `state.py` (`ends_4`, `ends_9`, `check_overwrite`), `apply.py` (`check_approved`), `data/qa-reads.json`, `data/vocabulary.json`, `data/error-codes.json`, the `prepare qa`, `check qa`, `brief`, `ruling approve` and `worker` verbs of `scripts/iterplan.py`, and the engine commands under `src/superclaude/cli/review/` (`merge`, `ledger revise`, `defer`, `verdict`).
 
-Verification rows owned: none of table B names this ref; the table U rows reported for it (the cap wait, the `check qa` refusals, `accept-findings`) were re-read here and held where listed below.
+Verification rows owned: B7 (the `check qa` refusal list at `review.md:10`, `review.py:38-196`, `iterplan.py:2025-2052`): held, fixed. AL-D25 (a member that cannot be read back counts as unreadable), AL-D26 (`accept-findings` takes `<target>:<id>` and needs the target's state `escalate`) and AL-D27 (the cap also trips on ESCALATE and the plan cap check runs first): held, fixed.
 
 Disagreements reported by read 1: 7, by read 2: 1, by read 3: 1 (three reads). All 9 held.
 
@@ -203,6 +205,68 @@ Disagreements reported by read 1: 7, by read 2: 1, by read 3: 1 (three reads). A
 | 2 | 19 | `iterplan.py:2152-2158, 2144, 2294`, `review.py:312-315` | `E-ITER-REVIEW-STALE` also when the plan review is blocked | a blocked review always gives `E-ITER-REVIEW-CAP` first, so the case never reaches the stale refusal | clause removed, sentence added |
 | 3 | 19 | `review.py:312-319`, `iterplan.py:2147-2164, 2295-2308` | the plan review "went stale" refusal covers the cap case | the staleness test runs only when the last verdict is PASS; at the cap only the plan code and `plan-writes` checks catch a later change | clause added |
 
+Fixes made after the QA review of this task (a model review that is not one of the three independent reads): the three length numbers of the `check qa` list (id, claim and anchor length) are replaced by what `check_finding` allows, because the plan forbids a size number as a limit; the not-valid-JSON clause has its own pinned phrase; the findings heading is stated as any level and any letter case; the row-ownership sentence above was wrong and is corrected. The review engine's round cap (three rounds, `CAP` in the engine, `cap_reviews` in a ledger) is kept as written: it is a count of review rounds the user's own rule sets, not a size of the plan. This is listed in the result file as a point for Clay to confirm.
+
 Fixes made from the notes part of read 3: the end condition of wave 4 now names the states `pass` and `accepted-at-cap`. Read 2 notes (the exact-line format check of `ruling approve`) were added to the list of earlier checks.
 
-Left after the last read (notes only): `refuse_while_blocking` runs in every loop state and also counts strict rows of the links review and rows whose status is `resolved_check` or `deferred`; `plan_stale` also fires when no `plan-writes` receipt with status ok exists; the findings heading may be any level from 1 to 6 in any letter case, and a missing candidate or plan hash line in the stub fails `check qa`; the `DECISION NEEDED` line of the cap lists rows in status `open`, `regressed` or `resolved_check`; `brief` also refuses with exit 1 when there is no map.
+Fixes made after the second and third QA reviews of this task (not independent reads; no independent read followed them): the stub-hash refusal now says a missing hash fails too, the order prefix of the `prepare qa` preflight sentence has its own phrase, the defer step is its own sentence that starts once the approval is recorded, the not-valid-JSON clause has its own phrase, and the findings heading is stated as any level and any letter case. The design files (`docs/designs/sc-iteration-plan.md:615, 782`) say the cap trips on ESCALATE "with rows still blocking"; the code trips on ESCALATE alone (`qa.py:125`). That is looser than the ref and is handled with the design copies in Task 15.
+
+Left after the last read (notes only): `refuse_while_blocking` runs in every loop state and also counts strict rows of the links review and rows whose status is `resolved_check` or `deferred`; `plan_stale` also fires when no `plan-writes` receipt with status ok exists; the `DECISION NEEDED` line of the cap lists rows in status `open`, `regressed` or `resolved_check`; `brief` also refuses with exit 1 when there is no map.
+
+## refs/cards.md (Task 8)
+
+Code read: `scripts/lib/cards.py` (all), `scripts/lib/workers.py` (all), `scripts/lib/state.py` (`quiet_status`, `check_overwrite`, `worker_started`, `check_install`, `refuse_if_stopped`, `hold`, `take_over`, `ends_2`), the `prepare`, `check cards` and `worker` verbs of `scripts/iterplan.py`, `data/thresholds.json`, `data/vocabulary.json`, `data/error-codes.json`, `templates/card-file.md`, `templates/prompts/prompt-card.md`.
+
+Verification rows owned: the table U rows for this ref (the copied quiet-time number, the scope of "only other keys", the extra `check cards` refusals, the batching rule, the replacement id pattern and the extra preflight causes): all held and fixed. No table B row names this ref. Text lines are the lines of the ref before the fix of that read.
+
+Disagreements reported by read 1: 3, by read 2: 0 (two reads; the last found none that matters). All 3 of read 1 held. The first edit pass (before read 1) made the changes of the pre-read list: the copied number `90 seconds` is gone (the text names `quiet_seconds`); the `check cards` order and every card refusal were written out; the batching rule, the overwrite order, the replacement rules and the end-check order were added.
+
+| read | text line | code | what the text said | what the code does | what changed |
+|---|---|---|---|---|---|
+| 1 | 5, 7, 9 | `workers.py:419-429`, `iterplan.py:1030-1040, 1054-1068`, `state.py:640-659` | a stub "a worker started" is refused, and the deadline runs from "the worker started" | the row is `started` from the moment `prepare` registers the worker, so a second plain `prepare` is refused at once and the deadline clock starts at registration; a stub whose workers are all `abandoned` or `replaced` is overwritten without `--rebuild` | three sentences rewritten |
+| 1 | 7 | `cards.py:303-311` | a gate other than `none` must carry its text | the word before the colon must also be a word of `card_gate_kinds` | clause added |
+| 1 | 5 | `cards.py:25-26, 62-75, 117` | `prepare` reads the issue and its comments | the body and the comments are cut at fixed lengths; a worker never sees the rest and `check cards` does not check that a linked comment exists | clause added |
+
+Fixes made from the notes part of read 1: `open-questions` may be `none` and the leading dash is optional; the machine lines only have to be present; the end check stops the wave, and only the installed-file stop marks the run stopped; a restart after `--take-over` does not use up the one replacement; a stub already replaced once is refused with `E-ITER-WORKER-STALLED` (exit 4), not exit 2. From read 2 (an observation, not a disagreement): with no open in-scope issue no `manifest.tsv` exists, so wave 2 never ends; a sentence says so.
+
+Fixes made after the QA review of this task (a model review that is not one of the independent reads): the replacement id rule now says the id is also limited in length (by `register_worker`, no number copied); the preflight list now holds the front matter that is not wrapped by `---` lines, the missing `hooks` key and the copy that cannot be read; the deadline sentence now says the clock starts at the current worker's registration (`prepare` or a replacement) and that a stub with no `started` or `filled` row has none; four added conditions got their own phrases (the overlap item form, the question kind, the group order, the first-line flip). No independent read followed these fixes; the second QA review of the task read them and found no disagreement.
+
+Left after the last read (notes only): the first failing worker reported by the end check is the guard-log fault when a worker has both faults; every worker line is cut by the worker text cap and the characters backtick, angle bracket and square bracket are replaced when a filled file is parsed; `why` names the reset only when the first waiting file is the reset one.
+
+## refs/intake.md (Task 9)
+
+Code read: `scripts/lib/intake.py` (all), `scripts/lib/config.py` (`load`, `validate`, the amend lists), `scripts/lib/branches.py`, `scripts/lib/gh.py` (`auth_status`), `scripts/lib/rulings.py` (`add`, the `branch-role` check), `scripts/lib/state.py` (`create_run`, `open_run`, `tighten`, `hold`, `refuse_if_stopped`, `ends_0`), `scripts/lib/closeout.py` (`NO_BLOCK`, `WAIT_CODES`, `prints_block`), the `intake`, `status` and `ruling add` verbs of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.
+
+Verification rows owned: B14 (intake prints no result block, `status --stop <code>` does; with `--run` a `--config` on the command line wins): held, fixed. IA-D27 to D32 (the config refusals, the approver rule results, the watcher-ready conditions, a malformed identity file, umask and run folder permissions, `intake --run` re-reading everything): held, fixed. IA-D37 (a relative `run_root` is taken from the folder the command runs in): held, fixed. M10 (the default run root sentence was pinned by no test): a phrase now pins it with its neighbours. Text lines are the lines of the ref before the fix of that read.
+
+Disagreements reported by read 1: 1, by read 2: 0 (two reads; the last found none that matters). The one of read 1 held. The first edit pass (before read 1) made the changes of the rows above.
+
+| read | text line | code | what the text said | what the code does | what changed |
+|---|---|---|---|---|---|
+| 1 | 6 | `intake.py:53-59`, `gh.py:353-358` | `gh` is signed in "with the scopes this skill needs" | only `gh auth status` is run; no scope is read, and the same code covers `gh` missing or timing out | sentence rewritten |
+
+Fixes made from the notes part of read 1: the per-repository order (unreadable, owner, rename, node id, then the fork parent after the loop); the `DECISION NEEDED:` line names every open repository and role; `E-ITER-OVERWRITE-REFUSED` joined the stop list (`intake --run` on a stopped run).
+
+Left after the last read (notes only): a non-user writer account gives approver rule `no` before any list is read, even when its id is on a list; the writer's own access comes from the repository's `push` flag and a failed access read of another person is recorded as `unknown` and not as a difference; the milestones and the organization issue fields are also read (a failure is `E-ITER-GH-READ`); a failed read of the approver directory listing stops with `E-ITER-GH-READ` and is not `unknown`; an empty `branches` object beside an identity file is accepted; `E-ITER-RUN-LOCKED` also arises from another session's lock; `--run` without `--config` falls back to the install default when the run has no `facts.json`; adding or removing a repository entry is refused too; a failing `intake --run` prints no `dir=`.
+
+## refs/snapshot.md (Task 10)
+
+Code read: `scripts/lib/snapshot.py` (`pull`, `write_pull`, `read_open_issues`, `read_pulls`, `live_open_count`, `read_board`, `read_blocked_by`, `board_rows`, `ongoing_rows`, `carryover_rows`, `pr_link`, `branch_matches`, `read_branches`, `closeout_note`), `scripts/iterplan.py` (`_pull`, `_carryover`, `_ongoing`, `_no_snapshot`, `_main`), `scripts/lib/state.py` (`ends_1`, `hold`, `refuse_if_stopped`), `scripts/lib/gh.py`, `scripts/lib/keys.py`, `scripts/lib/intake.py` (`pick_iteration`), `scripts/lib/tables.py`, `data/tsv-schemas.json`, `data/error-codes.json`.
+
+Verification rows owned: none (no row of table B or U names this ref). The task asked for an independent read and for the three codes the reader needs (`E-ITER-RUN-LOCKED`, `E-ITER-RUN-NOT-FOUND`, `E-ITER-OVERWRITE-REFUSED`); the ref already lists all three.
+
+Disagreements reported by read 1: 0 (one read; it found none that matters, so no edit was made and no second read was run). No row table: nothing changed.
+
+Left after the last read (notes only): a blocker read that fails after three tries is recorded as `unknown` and does not stop the run; the page-spill check applies only to board items that are issues of a configured repository; `E-ITER-RUN-NOT-FOUND` also arises from a missing run folder or `state.json` and from a missing `config.lock.json`; a key table or schema refusal in `pull` prints as `E-ITER-USAGE` with exit 1; the head-branch clause for pull requests uses the same `-` or end-of-name rule as remote branches; `carryover` also gives `E-ITER-SNAPSHOT-COUNT` when `board.tsv` is missing.
+
+## refs/approve.md (Task 12)
+
+Code read: `scripts/iterplan.py` (`_live`, `_plan_writes`, `_brief`, `_ruling_approve`, `_approve`), `scripts/lib/live.py`, `scripts/lib/writeplan.py`, `scripts/lib/brief.py`, `scripts/lib/review.py` (`loop_state`, `blocking_rows`, `refuse_while_blocking`, `open_decision_rows`, `acceptance_problems`), `scripts/lib/qa.py` (`plan_stale`), `scripts/lib/rulings.py`, `scripts/lib/state.py` (`plan_inputs`, `ends_10`), `data/release-pieces.json`, `data/thresholds.json`, `data/error-codes.json`, `data/vocabulary.json`, `templates/build/approval-brief.md`.
+
+Verification rows owned: B2 (the `E-ITER-REVIEW-CAP` wait also counts an unreadable row, `review.py:23-28, 233-268`): held, fixed. B15 (the `E-ITER-LIVE-DRIFT` line carries the count and the first difference only; the full list is in the receipt and `live/<stamp>.json`, `iterplan.py:1770-1780`): held, fixed. IA-D40, the part for `approve.md:10` (links review rows also count at the cap): held, fixed (the `handoffs.md` part is in Task 13).
+
+Disagreements reported by read 1: 0 (one read; it found none that matters). The first edit pass (before read 1) made the changes of the rows above.
+
+Fixes made from the notes part of read 1: the comparison of `apply-plan.tsv` with a fresh plan is stated after the review checks (it comes last in `brief`); a changed map also changes the plan code, so an old line gets `E-ITER-APPROVAL-STALE` first.
+
+Left after the last read (notes only): a story that is already approved, or whose approval cannot be read, is never counted or deferred by the trigger-label cap although it lacks the label (the next bullet says such a story gets no label row).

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
