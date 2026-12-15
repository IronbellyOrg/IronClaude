74c13df6023e12aa4ea7f7753456cdcc594577a6
Review one task for spec compliance.

Task brief: 
## Task 13: Independent read loop for `refs/select.md` and `refs/map.md`

Depends on: Task 7, Task 8

Reads: `.dev/brainstorms/20261215-pr1326-strip/evidence/verification-planning-2.md` (table B items B4, B5, B6; table U items MS-D1, MS-D2, MS-D5, MS-D13) as hypotheses to check against this branch's code.

Create `.dev/brainstorms/20261215-pr1326-strip/drift-sweep.md` stub-first (header, a `## Questions for the design owner` section, a table `ref | round | matters | notes | fixed | left` and one section per ref and per other group of Tasks 14 to 16). Then run the independent read loop of the constraints for `<skill>/refs/select.md` (against the whole of the rules function in `<skill>/scripts/lib/selection.py`, the overlay functions and `<skill>/scripts/lib/rulings.py` for the ruling kinds it names) and `<skill>/refs/map.md` (against every `map_<n>` of `<skill>/scripts/lib/mapcheck.py`, the runner at the bottom of that file, and `lanes_for` and `sort_tuple` in `<skill>/scripts/lib/workmap.py`). The writer of these two refs (Tasks 7 and 8) fixes each `matters` item the fresh reader lists, in the text and never in the code; the next fresh reader reads again; at most 3 reads per ref. Each reader also checks that every rule or check number, reason word and id of the ref table is present and that no sentence of the ref states something the code contradicts, such as an include lifting the older-iteration rule when the code returns at once (selection rule 3), or a guarantee that holds only for issues still in. Save the raw reply of each read as the constraints say. Record in the ledger for each ref and each read the count of `matters` items and of notes, what was fixed and what is left.

Acceptance criteria:
- [T13.AC1] `./artifacts/t13-reads.md` and the ledger table hold one row per read for `select.md` and one per read for `map.md`, each with its `matters` count and notes count, and the last read of each ref has `matters` 0 or the ref has had 3 reads and the ledger lists exactly what is left and why.
- [T13.AC2] Each table B or U item named under Reads is marked in the ledger as `holds here and fixed`, `does not hold on this branch (with the code line)` or `left (with the reason)`.
- [T13.AC3] `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (log `./artifacts/t13-test.log`).
Global constraints: 
- Every path below is relative to the repo root. The skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/`, written `<skill>/` in this plan. Edit only the `src/` side and the docs and tests named; a later task syncs the project copies with `make sync-dev`, and no file inside the project's `.claude` folder is ever edited by hand or staged.
- The ready patch is `.dev/brainstorms/20261215-pr1326-strip/i2b-i2c-skill.patch` (I-2b plus I-2c, made on the I-2 branch). It is a starting point for the files that exist here, never the truth: apply a group of files with `git apply --3way --include=<path>` for each path of the group, then read every hunk against THIS branch's code. The code of this branch differs from the code the patch's author read; `.dev/brainstorms/20261215-pr1326-strip/i1-vs-i2-code.diff` lists the differences (`-` lines are this branch, `+` lines are I-2).
- Local copies of the audit and the builder evidence are in `.dev/brainstorms/20261215-pr1326-strip/evidence/`: `audit-result.md` (section 4 is the change list), `revised-design.md`, `result-build-i2b.md`, `result-build-i2c.md`, `drift-sweep-i2c.md`, `verification-planning.md` and `verification-planning-2.md`. Each task below names the evidence file it reads. No task reads a file outside the repo.
- Bring nothing that exists only on I-2: the board write (`apply`, `ready-check`, wave 11), their text in refs, the tests `test_apply.py`, `test_approved_guard.py`, `test_ready_check.py`, `test_wave_11_end.py`, and any error code or data cell that only I-2 has. Where a patch table names such a thing, write what this branch has instead.
- No size number may be written as a limit, a cap, a ceiling or a budget for a file anywhere. A number may appear only as a measured fact. The words `ceiling` and `budget` stay where they name real rules (the light-profile share ceiling, the worker turn budget).
- Every report or ledger file a task writes is created stub-first (header and section skeleton, then filled section by section).
- Plain English, no em dashes. Use `uv run` for every Python command. The ruff version is pinned to `0.15.20` (`uv run --with ruff==0.15.20 ruff ...`).
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` must stay importable from `tests/skills/test_iteration_plan_protocol.py` with the same meaning.
- The design page `docs/designs/sc-iteration-plan.md` is patched in place, never re-copied from another file.
- Tests that go red on purpose between tasks: `tests/skills/test_iteration_plan_protocol.py` asserts 37 codes (line 259) and reads the two refs Task 4 deletes, and `tests/commands/test_iteration_plan_command.py` lists its sections exactly (`SECTIONS`, line 19). Both stay red from Task 3 and Task 11 until Task 17 and Task 18 rewrite them; every acceptance criterion before those tasks therefore runs only the test files it names. The other test files stay green after every task.
- Ref text is written from this branch's code, never copied. The patch supplies structure and wording to start from, but every table row and every sentence of every ref (and the code-behaviour sentences and the error table of `SKILL.md`) is written or re-written from the whole function it names, and the writer notes the code lines read in the task's reads file. `.dev/brainstorms/20261215-pr1326-strip/evidence/verification-planning-2.md` (tables B and U) lists wrong or incomplete cells that an independent read found in the later branch's refs; each item there is a hypothesis to check against THIS branch's code (its line numbers are I-2 lines), and a hit is fixed in the text, never in the code.
- Independent read loop (Tasks 13 to 16). For each ref a fresh `reflect-reviewer` agent that did not write the text (one agent per ref per round, started with the Agent tool, read-only) is given the ref path and the code files and functions it names, and is told to read every table row, cell and sentence against the whole function and list each disagreement: a condition, outcome, code, wave, exit or refusal the code has that the text omits or misstates, or a statement the code contradicts. It grades each as `matters` (changes a condition, outcome or code a person or script acts on) or `note` (wording only); the reader's own grades map to these: Blocking and Medium are `matters`, Note is `note`. The raw reply of every reader is saved under `./artifacts/`, one file per ref per read, named `t<task number>-<ref>-read<n>.md`. The writer fixes every `matters` item in the text and a new fresh reader reads again; the loop stops at a read with no `matters` item or after 3 reads of that ref, and what is left is written down. The count of `matters` items and of notes of each read is recorded per ref in `.dev/brainstorms/20261215-pr1326-strip/drift-sweep.md`. A reviewer is never told the previous counts.
- Stop rule of the read loop (B2). When a read shows the code itself is wrong against the design, keep the code, record the conflict as a question for the design owner in the ledger (`## Questions for the design owner`) and in the task's result, mark that item `stopped`, and never write text that says the violation is correct. A change of an `exit` cell of `<skill>/data/error-codes.json` to or from 5, or of the `when` or `effect` of a code whose exit is 5, is a behaviour change (the driver builds its wait list and its `DECISION NEEDED:` line from those cells in `closeout.py`) and goes to that questions section instead of being made.
- No live GitHub or ClickUp write. Do not touch the ClickUp skill, the I-2 branch or any finished plan package under `.dev/tasks/done/`.
Start sha: 74c13df6023e12aa4ea7f7753456cdcc594577a6
Diff against the start snapshot: read the file /tmp/impl-diffs/T13.diff (385 lines): it holds `git diff 74c13df6023e12aa4ea7f7753456cdcc594577a6` over the task's touched files (new files in full, evidence logs under ./artifacts of the package included, the ledger and the retry folders excluded)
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
