364a6181b3f9d835cd6284914e30e828a16460b2
Review one task for spec compliance.

Task brief: ## Task 10: Pin every corrected condition in the three doc test files with a paired negative

Edit `tests/skills/test_iteration_plan_protocol.py` (`REF_PHRASES`, `SKILL_PHRASES`, `MAP_CONDITIONS`, `SELECT_CONDITIONS`, `ASSIGN_PHRASES` and the error-table both-ways test), `tests/commands/test_iteration_plan_command.py` (`CORRECTED_SENTENCES`, `COMMAND_ONLY_SENTENCES`, `GUIDE_ONLY_SENTENCES`) and `tests/skills/test_iteration_plan_return_contract.py`. For each item of Tasks 1 to 9 that the ledger marks held and changed, add a key phrase that states the condition (not a word that stays when the condition is dropped), found in the final text, with a paired negative that removes the phrase from a copy and expects the check to fail. The tests change; the refs, `SKILL.md`, the command and the guide do not (if a phrase cannot be pinned as written, the test is adjusted, and the text is edited only through a new read per the loop rule). Do not add the wave-and-exit-against-code test of the verification's M2, and do not add pins for the 11 older unpinned sentences of its section 3 (outside this increment); both are named as not done in the result file.

Acceptance criteria:
- Every held and changed item has a pinned phrase with a paired negative; a script that removes each new phrase from a scratch copy of the skill folder, one per run, and runs the protocol test files shows each removal caught by a failing test, and its log is saved under `./artifacts/t10-pin-probe.log` (the scratch copy lives outside the repository and every file of it is compared with the working tree afterwards; no backup file is left in the skill folder).
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/skills/test_iteration_plan_return_contract.py -q` passes.
- The eight ClickUp names are still defined in `tests/skills/test_iteration_plan_protocol.py` and import with the same meaning, checked by an import line saved in `./artifacts/t10-clickup-names.log`.
- `uv run --with ruff==0.15.20 ruff check tests/` and `uv run --with ruff==0.15.20 ruff format --check tests/` pass.

Depends on: Task 9

AC ids: T10.AC1, T10.AC2, T10.AC3, T10.AC4 (in source order, one per acceptance bullet)
Global constraints: - `S` below means `src/superclaude/skills/sc-iteration-plan-protocol`. The ledger is `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md` (a stub exists, first line `Status: STUB`). The verification is `.dev/brainstorms/20261209-iteration-planning-skill/verification-planning-3.md` (sections 2, 7 and 8). The brief is `.dev/brainstorms/20261209-iteration-planning-skill/build-i2e-brief.md`; where it differs from this plan, the brief wins.
- Fix the TEXT, never the code. Editable: the refs under `S/refs/`, `S/SKILL.md`, `S/data/error-codes.json` (every error-row edit is made in the `SKILL.md` table and in the JSON together, because a test compares them both ways), `src/superclaude/commands/iteration-plan.md`, `docs/user-guide/commands.md`, the two design copies `docs/designs/sc-iteration-plan.md` and `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` (patched in place by hand, only where a sentence there states what the text now corrects), and tests. The only Python files that may change are tests. If a text disagrees with code that looks wrong against the design, change neither and put the question in `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2e.md` under the heading "Open code questions for the design owner".
- A cited line of the verification is a lead, not a fact. Each task re-reads the cited code lines itself, records in the ledger whether the item holds, and fixes only what holds. A report that does not hold is recorded with the reason and left alone. A statement the code does not show is deleted or written as "not stated", never guessed. A claim about a message, exit code or wave is read at the raise site, not copied from another ref.
- No size number anywhere as a limit. A count may appear only as a measured fact. Where a value lives in `S/data/*.json` or in a code constant, name the key or the constant and never copy the number. "Three review rounds" stays (it is the review engine's own cap).
- The independent read loop, which every task that edits a text runs. Edit the text. Then spawn a fresh read-only `reflect-reviewer` agent (a new agent for every read, never a continued one). Its prompt names only the file to read and the code files and functions the file names, and asks it to read every row, cell and sentence against the whole function it names and list each place where the text omits a condition the code enforces, states a condition the code does not enforce, or misstates a value, order, count, exit code, wave, error code or file (mark an omission COMPLETE-CLAIMING when the text reads as the whole rule; give text line, code line and what is wrong; say what it compared and found equal). The prompt never holds the task's notes, the verification's tables, earlier reads or a list of what changed. Wording that changes no condition is a note. The task re-reads the code line itself for each reported disagreement and fixes the text of each one that holds. Any edit of the text after a read, however small, means a new fresh read. The text is done only when its latest read came after its latest edit and reported no Blocking disagreement. Do not stop at three reads if the last read still finds one; stop only when a read finds none, or when five reads in a row each still find some, and then write down exactly what is left and why. The reader prompt files are saved next to the ledger entries' evidence under `./artifacts/` of this package.
- Ledger entry per text, appended stub-first to the ledger: the text, the code read, then one line per event in order ("edit", "read k: sha256 of the file the reader was given, N disagreements reported, H held" (M2) with each held one as text line, code line, what the text said, what the code does, what changed), a mark on the read that was last, and what is left. The first line of the ledger changes from `Status: STUB` to `Status: complete` only in the last task that appends to it. A text edit forced after Task 11 (by a failing test or sweep in Task 12 or Task 13) reopens the read loop for that text and the ledger entry before that task finishes (M6).
- A task that changes or removes a sentence that a test pins updates that pin in the same task (the pinned phrase lists and their paired negatives keep failing when the phrase is removed) and runs the file's tests before it finishes. The ClickUp skill's tests import eight names from `tests/skills/test_iteration_plan_protocol.py`: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`. Each stays importable with the same meaning.
- Never run a live GitHub or ClickUp write; never write to GitHub except pushing the branch. Never stage anything under `.claude/` (edit `src/`, run `make sync-dev`, then `make verify-sync`). Do not edit a finished plan package or the I-2d package. Plain English, no em dashes, no wide dashes in the skill text. `uv run` only; ruff is pinned at 0.15.20.
Start sha: 364a6181b3f9d835cd6284914e30e828a16460b2
Diff against the start snapshot: 
diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md
index 5087e5214..01c0f0043 100644
--- a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md
+++ b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md
@@ -740,3 +740,82 @@ Events in order, each copy:
 LAST READ: read 3 in both copies (after edit 2, which is the last edit; files unchanged since), no disagreement that holds in the patched sentence. Order: last edit (edit 2), then last read (read 3).
 
 LEFT: none for the patched sentence. Three sentences of the same paragraph differ from the code and are left as the design's own wording (not corrected in this task, named in the result file): "every later verb of that run refuses", "the config file the run was started with", and the unmentioned skip of __pycache__ and .pyc.
+
+## tests (Task 10)
+
+Changed in this task: tests only (`tests/skills/test_iteration_plan_protocol.py`: `REF_PHRASES`, `SKILL_PHRASES`, `MAP_CONDITIONS`, `SELECT_CONDITIONS`; no ref, `SKILL.md`, data file, command, guide or design copy was touched). Base of the comparison with the workers' pins: commit `5459518ef`.
+
+Items: 32 listed from Tasks 1 to 9. 31 are held and changed (the 13 of the verification's table F, F1 to F13, and 18 reader or small items); 1 does not hold and needs no pin (`refs/intake.md` line 28, `E-ITER-RULING-INVALID` through `rulings.add`: `amend` gives the call fixed valid arguments, so the ledger section `intake.md` marks it DOES NOT HOLD). The two design copies are patched by hand and have no test, so they carry no pin. Of the 31: 13 were already fully pinned by the workers (F5, F6, F7, F8, F9, F10, F11, F13, the links boundary rules, approve.md line 7, the `E-ITER-REPO-REFUSED` row, the board-item spill, the `E-ITER-CONFIG-INVALID` guards); 5 were partly pinned and got the missing condition from this task (F4, the select Stops sentence, review.md line 19, apply.md lines 20 and 30, the skill name of publish.md and return-contract.md); 13 had no pin and got one or more (F1, F2, F3, F12, the approver-only list, select rule 8, review.md line 5, cards.md line 5, intake.md line 5, apply.md line 35, return-contract.md line 3, the `E-ITER-WRITE-FAILED` and `E-ITER-WRITE-DRIFT` rows, `E-ITER-NOT-A-PERSON-SESSION`). This task added 30 phrases; the table lists those 30 and 30 phrases the workers added.
+
+Lists and negatives: every list I added to already has a parametrized paired negative that removes the phrase from a copy and expects the check to fail, so no negative was added. `REF_PHRASES`: `test_a_corrected_sentence_dropped_from_a_ref_fails_the_ref_check`. `SKILL_PHRASES`: `test_a_corrected_sentence_dropped_from_the_skill_file_fails_the_check`. `MAP_CONDITIONS`: `test_a_condition_dropped_from_a_map_row_fails_the_map_check`. `SELECT_CONDITIONS`: `test_a_condition_dropped_from_a_selection_row_fails_the_rule_check`. The command lists (`CORRECTED_SENTENCES`, `COMMAND_ONLY_SENTENCES`, `GUIDE_ONLY_SENTENCES`): `test_a_corrected_sentence_dropped_from_the_command_fails` and `test_a_corrected_sentence_dropped_from_the_user_guide_fails`. The error-table both-ways test compares `SKILL.md` with `data/error-codes.json` and does not notice a consistent edit of both, so each changed row has a `SKILL_PHRASES` phrase that is an exact substring of the row's cell text. `tests/skills/test_iteration_plan_return_contract.py` holds no phrase list: the sentences of `refs/return-contract.md` are pinned in `REF_PHRASES["return-contract.md"]`.
+
+Not done, by the plan: the wave-and-exit-against-code test of the verification's M2, and pins for the 11 older unpinned sentences of its section 3.
+
+Legend: F1 `map.md` dependency ruling edge; F2 `map.md` Stops; F3 MAP-17 exemption; F4 `check qa` stall on the review path against the cards path; F5 `E-ITER-KIND-NOT-APPROVED` and `E-ITER-NOT-APPROVED` rows; F6 close order; F7 stopped run held by another session; F8 `--amend-config` baseline; F9 `accept-findings` wording in the guide; F10 `unknown` and `no` of the approver rule; F11 `worker --end-check` with no wave check; F12 `E-ITER-GH-READ` in the cards Stops; F13 team file in the `E-ITER-OVERWRITE-REFUSED` row.
+
+| item | text | list | pinned phrase (first 80 characters) | pinned by |
+|---|---|---|---|---|
+| F1 | refs/map.md | REF_PHRASES[map.md] | `` but only when the value has fully the form of a story key such as `ABC-12`: a va `` | new (Task 10) |
+| approver-only list | refs/map.md | REF_PHRASES[map.md] | `` Only the approver can record `include`, `move`, `theme-owner`, `branch-role`, `p `` | new (Task 10) |
+| F2 Stops, run not found | refs/map.md | REF_PHRASES[map.md] | `` `E-ITER-RUN-NOT-FOUND` (exit 2): no run folder (or a folder without `state.json` `` | new (Task 10) |
+| F2 Stops, config invalid | refs/map.md | REF_PHRASES[map.md] | `` `E-ITER-CONFIG-INVALID` (exit 2): a `config.lock.json` that is readable but brea `` | new (Task 10) |
+| F2 Stops, table refusal exit 1 | refs/map.md | REF_PHRASES[map.md] | `` has another header than its schema, has a row of the wrong width or a cell outsi `` | new (Task 10) |
+| F2 Stops, overwrite refused | refs/map.md | REF_PHRASES[map.md] | `` `E-ITER-OVERWRITE-REFUSED` (exit 4): only when the run already holds a stop, bec `` | new (Task 10) |
+| F2 Stops, route and owner codes | refs/map.md | REF_PHRASES[map.md] | `` No code of this wave raises `E-ITER-ROUTE-MISSING` or `E-ITER-NO-OWNER` `` | workers (Tasks 1 to 9) |
+| F3 MAP-17 fixed set | refs/map.md | MAP_CONDITIONS | `` The exemption is a fixed set of exact texts, each only in the shortened form the `` | new (Task 10) |
+| F3 MAP-17 other text not exempt | refs/map.md | MAP_CONDITIONS | `` Any other text the build shortens is not exempt `` | new (Task 10) |
+| select Stops, config invalid | refs/select.md | REF_PHRASES[select.md] | `` are each `E-ITER-RUN-NOT-FOUND` (exit 2); a `config.lock.json` that parses but f `` | workers (Tasks 1 to 9) |
+| select Stops, run locked | refs/select.md | REF_PHRASES[select.md] | `` `E-ITER-RUN-LOCKED` (exit 4: the run has no lock, or another session holds it) `` | new (Task 10) |
+| select Stops, table header exit 1 | refs/select.md | REF_PHRASES[select.md] | `` stops with exit 1 and `E-ITER-USAGE`, because the table and key errors carry no  `` | new (Task 10) |
+| select rule 8, open exactly | refs/select.md | SELECT_CONDITIONS | `` whose child has the state `open` exactly `` | new (Task 10) |
+| select rule 8, unknown child | refs/select.md | SELECT_CONDITIONS | `` a child that neither file holds is not counted as open `` | new (Task 10) |
+| select rule 8, MAP-2 differs | refs/select.md | SELECT_CONDITIONS | `` the two are not the same test and the text does not make them agree `` | new (Task 10) |
+| F4 review path | refs/review.md | REF_PHRASES[review.md] | `` `check qa` raises `E-ITER-WORKER-STALLED` (exit 4) for a report that fails whene `` | workers (Tasks 1 to 9) |
+| F4 review path, not the cards path | refs/review.md | REF_PHRASES[review.md] | `` This is not the cards path of `refs/cards.md`, where a restart after `--take-ove `` | new (Task 10) |
+| F4 cards path, replaced row | refs/cards.md | REF_PHRASES[cards.md] | `` On the cards path (wave 2) the one replacement is counted by a `replaced` row of `` | workers (Tasks 1 to 9) |
+| F4 cards path, restart after take-over | refs/cards.md | REF_PHRASES[cards.md] | `` A restart after `--take-over` therefore does not use up the one replacement a st `` | workers (Tasks 1 to 9) |
+| F4 SKILL.md line 47 | SKILL.md | SKILL_PHRASES | `` gives it for a failed report when two worker ids have ever held the round stub,  `` | new (Task 10) |
+| F4 SKILL.md WORKER-STALLED row | SKILL.md | SKILL_PHRASES | `` a replacement worker also failed (`worker --end-check` finds a `replaced` row fo `` | workers (Tasks 1 to 9) |
+| F12 cards step 1 | refs/cards.md | REF_PHRASES[cards.md] | `` (a read that still fails after `TRIES` of `lib/gh.py` tries ends the call with ` `` | new (Task 10) |
+| F12 cards Stops | refs/cards.md | REF_PHRASES[cards.md] | `` `E-ITER-GH-READ` (exit 3, from `prepare` only: the comments of an issue could no `` | new (Task 10) |
+| review.md:5 no receipt or file | refs/review.md | REF_PHRASES[review.md] | `` when there is no `plan-writes` receipt with status ok, or `apply-plan.tsv` is mi `` | new (Task 10) |
+| review.md:5 no live read | refs/review.md | REF_PHRASES[review.md] | `` or when there is no live read at all, or the newest live read is not the one `pl `` | new (Task 10) |
+| review.md:19 resolved_check | refs/review.md | REF_PHRASES[review.md] | `` a row counts as open here when its status is `open`, `regressed` or `resolved_ch `` | new (Task 10) |
+| review.md:19 brief lists plan rows only | refs/review.md | REF_PHRASES[review.md] | `` so a `links:<id>` token for a row of the links review is one `brief` never lists `` | workers (Tasks 1 to 9) |
+| cards.md:5 project copy | refs/cards.md | REF_PHRASES[cards.md] | `` a project copy of the worker agent (under `--root`) that is not byte for byte th `` | new (Task 10) |
+| links.md:5 boundary rules | refs/links.md | REF_PHRASES[links.md] | `` a key is not seen directly after a word character or a hyphen, and `#<number>` i `` | workers (Tasks 1 to 9) |
+| F10 no before unknown | refs/intake.md | REF_PHRASES[intake.md] | `` `no` when the writer's account is not a user, before the daily branch is looked  `` | workers (Tasks 1 to 9) |
+| F10 failed listing stops intake | refs/intake.md | REF_PHRASES[intake.md] | `` any other failure of it, a failed listing of the approvers folder included, stop `` | workers (Tasks 1 to 9) |
+| intake.md:5 list not complete | refs/intake.md | REF_PHRASES[intake.md] | `` This list is not complete: `_read_json`, `load` and `validate` in `lib/config.py `` | new (Task 10) |
+| approve.md:7 key missing and opened issue | refs/approve.md | REF_PHRASES[approve.md] | `` a planned key the earlier read lacks (only when the comparison is with a project `` | workers (Tasks 1 to 9) |
+| apply.md:20 blocked word | refs/apply.md | REF_PHRASES[apply.md] | `` A story with an open blocker, or whose blocker list could not be read, is listed `` | new (Task 10) |
+| apply.md:30 ready-check exit 1 | refs/apply.md | REF_PHRASES[apply.md] | `` exits 1 with `E-ITER-WATCH-NOT-READY` for any story in its skipped list, a `bloc `` | workers (Tasks 1 to 9) |
+| apply.md:35 unbuilt verbs | refs/apply.md | REF_PHRASES[apply.md] | `` the verbs `prepare place` and `prs` (each exits 2 saying it is not built, and be `` | new (Task 10) |
+| F6 close order | refs/return-contract.md | REF_PHRASES[return-contract.md] | `` with the block of the run as it stands, before any file of the close is changed. `` | workers (Tasks 1 to 9) |
+| F7 handoffs | refs/handoffs.md | REF_PHRASES[handoffs.md] | `` A run this session does not hold gives `E-ITER-RUN-LOCKED`, exit 4, whether or n `` | workers (Tasks 1 to 9) |
+| F7 refresh | refs/refresh.md | REF_PHRASES[refresh.md] | `` A verb that needs the run lock gives the stop code `E-ITER-OVERWRITE-REFUSED`, e `` | workers (Tasks 1 to 9) |
+| skill name pattern, publish.md | refs/publish.md | REF_PHRASES[publish.md] | `` accepts `publish_skill` only as `none` or a skill name that matches `RE_SKILL` o `` | workers (Tasks 1 to 9) |
+| skill name pattern, return-contract.md | refs/return-contract.md | REF_PHRASES[return-contract.md] | `` the config loader accepts `clickup_skill` only as `none` or a skill name that ma `` | new (Task 10) |
+| return-contract.md:3 stop before any run | refs/return-contract.md | REF_PHRASES[return-contract.md] | `` The block of a stop before any run also has `outcome: stopped`, `published` null `` | new (Task 10) |
+| F5 KIND-NOT-APPROVED, approval line | SKILL.md | SKILL_PHRASES | `` so no `approved` row reaches the guard in that case and it cannot give this code `` | workers (Tasks 1 to 9) |
+| F5 KIND-NOT-APPROVED, blocked-by kind | SKILL.md | SKILL_PHRASES | `` but the plan builder makes no row of that kind, so nothing this version builds c `` | workers (Tasks 1 to 9) |
+| F5 NOT-APPROVED | SKILL.md | SKILL_PHRASES | `` so the guard cannot give this code inside an `apply` row in this version) `` | workers (Tasks 1 to 9) |
+| F11 end check no wave check | SKILL.md | SKILL_PHRASES | `` `worker --end-check` makes none of these checks and has no check of the wave num `` | workers (Tasks 1 to 9) |
+| F11 WORKER-STALLED wave cell | SKILL.md | SKILL_PHRASES | `` \| `E-ITER-WORKER-STALLED` \| 2-4, 9, 10 (`brief`), any wave for `worker --take-ov `` | workers (Tasks 1 to 9) |
+| F13 OVERWRITE-REFUSED team file | SKILL.md | SKILL_PHRASES | `` (the skill's `scripts/`, `data/` and `templates/` folders, the worker agent copy `` | workers (Tasks 1 to 9) |
+| REPO-REFUSED, wrapper refusals | SKILL.md | SKILL_PHRASES | `` the gh wrapper refuses a call that is not a read or one of the closed writes of  `` | workers (Tasks 1 to 9) |
+| REPO-REFUSED, placeholder to set_approved | SKILL.md | SKILL_PHRASES | `` a placeholder (`{owner}`, `{repo}`, `:owner` or `:repo`), a URL in a read, `--ho `` | workers (Tasks 1 to 9) |
+| board item spill | SKILL.md | SKILL_PHRASES | `` or the field values of a board item for an issue of a configured repository spil `` | workers (Tasks 1 to 9) |
+| CONFIG-INVALID internal guards | SKILL.md | SKILL_PHRASES | `` two internal-argument guards also raise it, an empty or non-text `gh` read call  `` | workers (Tasks 1 to 9) |
+| WRITE-FAILED, count rule | SKILL.md | SKILL_PHRASES | `` (a story that the rule counts is not in its target Iteration, as after a drifted `` | new (Task 10) |
+| WRITE-DRIFT, count rule takes over | SKILL.md | SKILL_PHRASES | `` (a drifted `iteration` row leaves its story out of the target Iteration, so the  `` | new (Task 10) |
+| WRITE-DRIFT, repeat run and watcher piece | SKILL.md | SKILL_PHRASES | `` `refs/apply.md` also lists the drift cases of a repeat run and of a watcher piec `` | new (Task 10) |
+| NOT-A-PERSON-SESSION | SKILL.md | SKILL_PHRASES | `` (the command file stops the session, not the driver: no driver code raises it) `` | new (Task 10) |
+| F8 amend-config baseline | command and guide | CMD:CORRECTED_SENTENCES | `` an edit that changes no value (spacing, key order) loads nothing and moves no ba `` | workers (Tasks 1 to 9) |
+| F8 no baseline before a wave | command and guide | CMD:CORRECTED_SENTENCES | `` before any worker wave has started there is no baseline, so nothing stops and th `` | workers (Tasks 1 to 9) |
+| F9 accept-findings, guide | guide | CMD:GUIDE_ONLY_SENTENCES | `` which may be followed by `without <kind>[,<kind>]` (drops write kinds), `no-publ `` | workers (Tasks 1 to 9) |
+| F9 links review at cap, guide | guide | CMD:GUIDE_ONLY_SENTENCES | `` for a links review at its cap, only the rows the line names are checked `` | workers (Tasks 1 to 9) |
+
+Mutation probe: `.dev/brainstorms/20261209-iteration-planning-skill/probe-i2e/probe.py` (adapted from the I-2d probe). It takes as added every phrase that is in a list now and not in the same list at `5459518ef` (a phrase that replaced an older one included) in the protocol test, the command test and the return-contract test, plus two named sentences (the default run root sentence of `refs/intake.md` and the "wait codes print no block" sentence of `refs/return-contract.md`). It removes each from a scratch copy outside the repository, runs the test file against the scratch copy, and counts the mutation as caught only when the one test that owns the list fails too. Log: `.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/t10-pin-probe.log`. Result: 133 mutations (131 added phrases: REF_PHRASES 92, SKILL_PHRASES 21, CORRECTED_SENTENCES 8, SELECT_CONDITIONS 4, MAP_CONDITIONS 3, GUIDE_ONLY_SENTENCES 3; plus the 2 named), 133 caught, 0 not caught. The return-contract test file holds no phrase list, so 0 phrases came from it. The 15 files changed in the scratch copy equal the working tree byte for byte (0 differences), and the skill folder holds no `.orig` or `.bak` file (`find src -name '*.orig' -o -name '*.bak'` prints nothing).
+
+Results: `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/skills/test_iteration_plan_return_contract.py -q`: 915 passed. `uv run --with ruff==0.15.20 ruff check tests/` and `ruff format --check tests/`: pass. The eight ClickUp names import (`artifacts/t10-clickup-names.log`).
diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/probe-i2e/probe.py b/.dev/brainstorms/20261209-iteration-planning-skill/probe-i2e/probe.py
new file mode 100644
index 000000000..8f7ed2c22
--- /dev/null
+++ b/.dev/brainstorms/20261209-iteration-planning-skill/probe-i2e/probe.py
@@ -0,0 +1,207 @@
+"""Mutation probe of the I-2e run (Task 10).
+
+For every key phrase that this run added to a phrase list of the three doc test files (compared with the same file at the base
+commit 5459518ef: a phrase that replaced an older one counts as added), and for the named extra sentences below, take the phrase
+out of a SCRATCH COPY of its file (every occurrence), run the matching test file against the scratch copy and record the first
+failing test, or "not caught". A mutation counts as caught only when the one test that owns the phrase list also fails (so a
+phrase that happens to break some other test is still reported). Nothing in the working tree is touched: the scratch copy
+lives in a private temporary folder outside the repository, and the last lines compare every file the probe changed in the
+scratch copy with the working tree, byte for byte, and look for a backup file in the skill folder.
+
+usage: uv run python probe.py <log file>
+"""
+
+from __future__ import annotations
+
+import ast
+import filecmp
+import os
+import re
+import shutil
+import subprocess
+import sys
+import tempfile
+from pathlib import Path
+
+ROOT = Path(__file__).resolve().parents[4]
+BASE = "5459518ef"
+SK_REL = "src/superclaude/skills/sc-iteration-plan-protocol"
+CMD_REL = "src/superclaude/commands/iteration-plan.md"
+GUIDE_REL = "docs/user-guide/commands.md"
+PROTO = "tests/skills/test_iteration_plan_protocol.py"
+CMDT = "tests/commands/test_iteration_plan_command.py"
+RETT = "tests/skills/test_iteration_plan_return_contract.py"
+
+REFS_TEST = "test_the_sentences_the_drift_sweep_corrected_are_still_in_their_refs"
+# phrase list of the protocol test -> (file relative to the skill, the one test that checks the list)
+PROTO_LISTS = {
+    "SKILL_PHRASES": ("SKILL.md", REFS_TEST),
+    "MAP_CONDITIONS": ("refs/map.md", "test_the_map_checks_of_the_ref_are_the_checks_of_the_code"),
+    "SELECT_CONDITIONS": ("refs/select.md", "test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code"),
+    "SELECT_RULING_PHRASES": ("refs/select.md", "test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code"),
+    "SELECT_TEXT_PHRASES": ("refs/select.md", "test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code"),
+    "ASSIGN_PHRASES": ("refs/assign.md", "test_the_assign_rules_of_the_ref_are_the_assign_rules_of_the_data"),
+}
+CMD_TEST = "test_the_corrected_sentences_are_in_the_command_and_the_user_guide"
+# phrase list of the command test -> the files the phrase is taken out of, one mutation each
+CMD_LISTS = {
+    "CORRECTED_SENTENCES": [CMD_REL, GUIDE_REL],
+    "COMMAND_ONLY_SENTENCES": [CMD_REL],
+    "GUIDE_ONLY_SENTENCES": [GUIDE_REL],
+}
+# sentences the verifications found unpinned or that the text must keep, whether or not they are new in a list
+NAMED = [
+    ("default run root sentence of refs/intake.md", "refs/intake.md",
+     "`~/.local/state/superclaude/iteration-plan/runs` when the file names none"),
+    ("wait codes print no block, refs/return-contract.md", "refs/return-contract.md",
+     "prints one `DECISION NEEDED:` line and no block"),
+]
+
+
+def string_items(node: ast.AST) -> list[str]:
+    """Every string constant of a list, tuple or dict of lists."""
+    if isinstance(node, ast.Dict):
+        return [s for v in node.values for s in string_items(v)]
+    if isinstance(node, (ast.List, ast.Tuple)):
+        return [e.value for e in node.elts if isinstance(e, ast.Constant) and isinstance(e.value, str)]
+    return []
+
+
+def phrase_rows(source: str, kind: str) -> set[tuple[str, str, str]]:
+    """(list name, file relative to the repository, phrase) for every phrase of every list of one test file."""
+    out: set[tuple[str, str, str]] = set()
+    for node in ast.parse(source).body:
+        if not isinstance(node, (ast.Assign, ast.AnnAssign)):
+            continue
+        target = node.targets[0] if isinstance(node, ast.Assign) else node.target
+        name = getattr(target, "id", "")
+        value = node.value
+        if value is None:
+            continue
+        if kind == "proto":
+            if name == "REF_PHRASES":
+                for key, items in zip(value.keys, value.values):
+                    out |= {(name, f"{SK_REL}/refs/{key.value}", s) for s in string_items(items)}
+            elif name in PROTO_LISTS:
+                out |= {(name, f"{SK_REL}/{PROTO_LISTS[name][0]}", s) for s in string_items(value)}
+        elif kind == "cmd":
+            if name in CMD_LISTS:
+                for rel in CMD_LISTS[name]:
+                    out |= {(name, rel, s) for s in string_items(value)}
+        elif kind == "ret" and re.search(r"PHRASES|SENTENCES|CONDITIONS", name):
+            out |= {(name, f"{SK_REL}/refs/return-contract.md", s) for s in string_items(value)}
+    return out
+
+
+def added_rows() -> list[tuple[str, str, str, str]]:
+    """(list name, test file, file to mutate, phrase) for every phrase in a list now and not in the same list at the base."""
+    rows: list[tuple[str, str, str, str]] = []
+    for test, kind in ((PROTO, "proto"), (CMDT, "cmd"), (RETT, "ret")):
+        base = subprocess.run(
+            ["git", "show", f"{BASE}:{test}"], cwd=ROOT, capture_output=True, text=True, check=True
+        ).stdout
+        now = (ROOT / test).read_text(encoding="utf-8")
+        old = phrase_rows(base, kind)
+        for name, rel, phrase in sorted(phrase_rows(now, kind) - old):
+            rows.append((name, test, rel, phrase))
+    return rows
+
+
+def expected_test(test: str, name: str) -> str | None:
+    if test == PROTO:
+        return REFS_TEST if name == "REF_PHRASES" else PROTO_LISTS[name][1]
+    if test == CMDT:
+        return CMD_TEST
+    return None
+
+
+def main(log: Path) -> int:
+    rows = [(n, t, rel, ph, expected_test(t, n)) for n, t, rel, ph in added_rows()]
+    for label, rel, ph in NAMED:
+        rows.append((f"NAMED {label}", PROTO, f"{SK_REL}/{rel}", ph, None))
+    bk = Path(tempfile.mkdtemp(prefix="ironclaude-probe."))
+    try:
+        scr = bk / "tree"
+        for rel in (
+            SK_REL,
+            "src/superclaude/agents/iterplan-worker.md",
+            "src/superclaude/hooks/scripts/iterplan-worker-guard.sh",
+            CMD_REL,
+            GUIDE_REL,
+            "tests/__init__.py",
+            "tests/skills/__init__.py",
+            PROTO,
+            CMDT,
+            "tests/skills/test_coordinator_protocol.py",
+        ):
+            src, dst = ROOT / rel, scr / rel
+            dst.parent.mkdir(parents=True, exist_ok=True)
+            if src.is_dir():
+                shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__"))
+            else:
+                shutil.copy2(src, dst)
+        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(scr)}
+
+        def run(test: str, only: str | None) -> str | None:
+            cmd = ["uv", "run", "--project", str(ROOT), "pytest", test, "-q", "--tb=no", "-p", "no:cacheprovider"]
+            cmd += ["-k", only] if only else ["-x"]
+            r = subprocess.run(cmd, cwd=scr, env=env, capture_output=True, text=True)
+            m = re.search(r"^FAILED (\S+)", r.stdout, re.M)
+            if m:
+                return m.group(1).split("::", 1)[1]
+            return None if r.returncode == 0 else f"(run error, rc={r.returncode}) {r.stdout[-200:]!r}"
+
+        lines = []
+        for test in (PROTO, CMDT):
+            base = run(test, None)
+            lines.append(f"baseline on the scratch copy, {test}: {'passes' if base is None else 'FAILS: ' + base}")
+            if base is not None:
+                log.write_text("\n".join(lines) + "\n", encoding="utf-8")
+                return 2
+        ret = [r for r in rows if r[1] == RETT]
+        lines.append(f"phrases added to a list of {RETT}: {len(ret)} (that file holds no phrase list of its own)")
+        touched: set[str] = set()
+        per_list: dict[str, list[int]] = {}
+        caught = missed = 0
+        for name, test, rel, ph, only in rows:
+            target = scr / rel
+            original = target.read_text(encoding="utf-8")
+            short = f"[{name}] {rel.removeprefix(SK_REL + '/')} :: {ph[:70]}"
+            if ph not in original:
+                lines.append(f"PHRASE NOT IN THE FILE  {short}")
+                missed += 1
+                per_list.setdefault(name, [0, 0])[1] += 1
+                continue
+            touched.add(rel)
+            target.write_text(original.replace(ph, ""), encoding="utf-8")
+            try:
+                own = run(test, only) if only else "(no single owner test)"
+                first = run(test, None)
+            finally:
+                target.write_text(original, encoding="utf-8")
+            counts = per_list.setdefault(name, [0, 0])
+            if first is None or (only and own is None):
+                missed += 1
+                counts[1] += 1
+                lines.append(f"NOT CAUGHT  first failing: {first}  owner test: {own}  {short}")
+            else:
+                caught += 1
+                counts[0] += 1
+                lines.append(f"caught by {first}  {short}")
+        lines.append(f"total={len(rows)} caught={caught} not_caught={missed}")
+        for name, (c, m) in sorted(per_list.items()):
+            lines.append(f"  {name}: caught={c} not_caught={m}")
+        same = [rel for rel in sorted(touched) if filecmp.cmp(scr / rel, ROOT / rel, shallow=False)]
+        lines.append(f"{len(same)} of the {len(touched)} files the probe changed in the scratch copy equal the working tree byte for byte")
+        differ = sorted(touched - set(same))
+        lines += [f"DIFFERS FROM THE WORKING TREE: {rel}" for rel in differ]
+        backups = [str(p) for p in (ROOT / SK_REL).rglob("*") if p.suffix in (".orig", ".bak")]
+        lines.append(f"backup files in the skill folder: {len(backups)}")
+        log.write_text("\n".join(lines) + "\n", encoding="utf-8")
+        return 0 if missed == 0 and not differ and not backups else 1
+    finally:
+        shutil.rmtree(bk, ignore_errors=True)
+
+
+if __name__ == "__main__":
+    sys.exit(main(Path(sys.argv[1])))
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index 014489d92..d6c8baad3 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -345,6 +345,11 @@ SELECT_CONDITIONS = {
         "only rule 15 can still put it out (rule 16 leaves an owner-added issue in)",
         "(other iteration, carried over, milestone, held outside the team",
     ],
+    "8": [
+        "whose child has the state `open` exactly",
+        "a child that neither file holds is not counted as open",
+        "the two are not the same test and the text does not make them agree",
+    ],
     "12": [
         "a line of `open-questions` with exactly three parts separated by a vertical bar"
     ],
@@ -453,6 +458,8 @@ MAP_CONDITIONS = {
     "MAP-17": [
         "a repository the config names",
         "a fenced worker text that ends in `...` before its closing sign",
+        "The exemption is a fixed set of exact texts, each only in the shortened form the build wrote",
+        "Any other text the build shortens is not exempt",
     ],
     "MAP-20": [
         "or `2026-12-12T05:56`",
@@ -738,6 +745,7 @@ REF_PHRASES: dict[str, list[str]] = {
         "`yes` when the writer's account id is on a list that was read, `no` when every list was read and the id is on none, and `unknown` when no list file exists there or a list could not be read and the id is on none of the others",
         "a verb that opens a run takes the group and other permission bits off an older, wider folder",
         "(adding, removing or reordering a repository entry is refused too)",
+        "This list is not complete: `_read_json`, `load` and `validate` in `lib/config.py` hold every refusal, among them a team file that is not a regular file or not valid JSON",
         "(leave `--run` out when the stop came before any run)",
         "a name that does not resolve only makes a watched repository not watcher-ready",
         "so the folder is closed to other local users and every file in it is private to the owner",
@@ -812,6 +820,9 @@ REF_PHRASES: dict[str, list[str]] = {
         "The replacement puts the stub back to what the driver wrote and marks the earlier job `replaced`",
         "(only a call that exits 0 or 1 does; a call that stops with exit 2 or higher carries no wave and is not counted) exited 0 and every `cards/batch-*.md` reads `Status: complete`",
         "On the cards path (wave 2) the one replacement is counted by a `replaced` row of that stub in `workers.tsv`, and by nothing else",
+        "a project copy of the worker agent (under `--root`) that is not byte for byte the user-level copy or the shipped copy, whichever of the two exists (so also when neither exists; the shipped copy exists only in a checkout of this project)",
+        "(a read that still fails after `TRIES` of `lib/gh.py` tries ends the call with `E-ITER-GH-READ`, exit 3; see Stops)",
+        "`E-ITER-GH-READ` (exit 3, from `prepare` only: the comments of an issue could not be read from GitHub after `TRIES` of `lib/gh.py` tries",
     ],
     "themes.md": [
         "refuses (exit 1) until wave 2 has ended",
@@ -908,6 +919,10 @@ REF_PHRASES: dict[str, list[str]] = {
         "so a `links:<id>` token for a row of the links review is one `brief` never lists but `ruling approve` accepts",
         "a token is refused unless its row is open or regressed, blocking and counted as `other`, and the review of its target is at its cap, state `escalate`",
         "`check qa` raises `E-ITER-WORKER-STALLED` (exit 4) for a report that fails whenever two or more worker ids have ever held the round stub, in any state; it never looks for a `replaced` row",
+        "This is not the cards path of `refs/cards.md`, where a restart after `--take-over` does not use up the one replacement",
+        "when there is no `plan-writes` receipt with status ok, or `apply-plan.tsv` is missing, or `apply-plan.tsv` was edited by hand after `plan-writes` wrote it",
+        "or when there is no live read at all, or the newest live read is not the one `plan-writes` read",
+        "a row counts as open here when its status is `open`, `regressed` or `resolved_check`",
     ],
     "approve.md": [
         "it needs the snapshot (`keys.tsv`) and the manifest, selection, assignment and themes files",
@@ -963,6 +978,8 @@ REF_PHRASES: dict[str, list[str]] = {
         "keep their text with each run of whitespace folded to one space, so they hold no tab or line break",
         "(an issue already approved, or whose approval cannot be read, is journaled `drift` before the guard runs)",
         "This holds for the first repeat only: an earlier run's `approved` row that was itself settled as `already-correct` is not `verified`, so on a third and later `apply --approved` the story's `trigger-label`, `pipeline` and `status` rows and its `approved` row read as `drift` (the issue is already approved), the call exits 1 with `E-ITER-WRITE-DRIFT` and wave 11 does not end",
+        "A story with an open blocker, or whose blocker list could not be read, is listed in the same skipped list with this skill's word `blocked`",
+        "the verbs `prepare place` and `prs` (each exits 2 saying it is not built, and belongs to no wave)",
     ],
     "return-contract.md": [
         "Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped",
@@ -985,6 +1002,8 @@ REF_PHRASES: dict[str, list[str]] = {
         "`verified` counts as written, `already-correct` as unchanged, `skipped-closed` as closed, `restricted` as restricted, and `drift` and `failed` both as mismatches; `left-alone` and `intent` count nowhere",
         "(once, whatever `clickup_skill` holds and whether or not that skill is installed, and only when the run lock exists)",
         "with the block of the run as it stands, before any file of the close is changed. Then, only when the run lock exists",
+        "The block of a stop before any run also has `outcome: stopped`, `published` null and `stop` set to the code",
+        "the config loader accepts `clickup_skill` only as `none` or a skill name that matches `RE_SKILL` of `lib/config.py`",
     ],
     "refresh.md": [
         "`pull --refresh` and `pairs --new` need `--run`",
@@ -1089,6 +1108,12 @@ REF_PHRASES: dict[str, list[str]] = {
         "the start line names it only when the story has no `hard` or `planned-order` prerequisite of the same owner",
         "a `partial` edge adds a note and, when the other story has another owner, a start check",
         "`build map` fails with exit 1 and no error code (the problem names both pairs)",
+        "Only the approver can record `include`, `move`, `theme-owner`, `branch-role`, `pipeline`, `release-status`, `launch`, `assignee-remove`, `feature` and `task-merge`",
+        "but only when the value has fully the form of a story key such as `ABC-12`: a value of another form is ignored without a message",
+        "`E-ITER-RUN-NOT-FOUND` (exit 2): no run folder (or a folder without `state.json`, or a path that leaves the run folder), a run without `config.lock.json`",
+        "`E-ITER-CONFIG-INVALID` (exit 2): a `config.lock.json` that is readable but breaks a rule of the config",
+        "has another header than its schema, has a row of the wrong width or a cell outside its closed list, and a broken key rule, are also reported with `E-ITER-USAGE`, but with exit 1",
+        "`E-ITER-OVERWRITE-REFUSED` (exit 4): only when the run already holds a stop, because neither verb checks a file it writes",
     ],
     "select.md": [
         "It refuses (exit 1) unless wave 4 ended, and when an issue has no card; a refusal, like a failed accounting, writes no `plan/selection.tsv` but still adds a record line and a failed receipt",
@@ -1103,6 +1128,8 @@ REF_PHRASES: dict[str, list[str]] = {
         "a card's `hard-depends-on` token or a `dependency` ruling value counts only when it has the form of a story key",
         "`plan/buckets.md` (the themes and their dependencies), `plan/link-dependencies.tsv`, `blocked-by.tsv`",
         "and only when the Iteration write is switched on in the config and the issue is open in the live read",
+        "`E-ITER-RUN-LOCKED` (exit 4: the run has no lock, or another session holds it)",
+        "stops with exit 1 and `E-ITER-USAGE`, because the table and key errors carry no code of their own",
     ],
     "assign.md": [
         "the receipt of the call lists such owner and repository pairs",
@@ -1245,6 +1272,11 @@ SKILL_PHRASES: list[str] = [
     "or `approval-brief.md` is missing or was built for another plan code",
     "`superclaude --version` does not run",
     "the run has no lock, or a new run folder name already exists",
+    "gives it for a failed report when two worker ids have ever held the round stub, in any state, so after `prepare qa` is run again, or a restart after `worker --take-over`, the first failed report already stops it, with no replacement: that is the review path (`refs/review.md`)",
+    "(the command file stops the session, not the driver: no driver code raises it)",
+    "(a story that the rule counts is not in its target Iteration, as after a drifted `iteration` row)",
+    "(a drifted `iteration` row leaves its story out of the target Iteration, so the run ends as `E-ITER-WRITE-FAILED`, unless the rule does not count that story)",
+    "`refs/apply.md` also lists the drift cases of a repeat run and of a watcher piece after this run approved its story",
 ]
 
 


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
