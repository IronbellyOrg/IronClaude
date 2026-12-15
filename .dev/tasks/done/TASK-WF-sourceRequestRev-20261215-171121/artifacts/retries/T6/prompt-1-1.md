be19806c547d849d2835f4827801379c28b9497a
Review one task for spec compliance.

Task brief: 
## Task 6: Align `intake.md`, `snapshot.md`, `publish.md`, `handoffs.md`, `refresh.md`, `return-contract.md` and the scaffold `apply.md`

Depends on: Task 1, Task 4

Reads: `.dev/brainstorms/20261215-pr1326-strip/evidence/drift-sweep-i2c.md` (the sections for these seven refs).

Apply the patch's hunks for these seven refs under `<skill>/refs/` (each with `--include`), resolving the conflicts in `apply.md` and `return-contract.md`: `apply.md` is a scaffold on this branch (wave 11 is not built), so keep its scaffold body and only remove or reword text that cites a requirements file or an I-2-only behaviour; `return-contract.md` must list only the stops that print no result block on THIS branch and name `E-ITER-USAGE` among them. In `intake.md` write how the run folder is found for `--resume` and `--status` as in Task 4. Read each changed sentence of `intake.md` against `<skill>/scripts/lib/intake.py` and `scripts/iterplan.py`, of `snapshot.md` against `scripts/lib/snapshot.py` (this branch's version), of `publish.md`, `handoffs.md` and `refresh.md` against their scaffold behaviour in `iterplan.py` (the "not built in this version" reply), and of `return-contract.md` against `scripts/lib/closeout.py` and `scripts/lib/planrecord.py`. Record in `./artifacts/t6-reads.md` (created stub-first) one line per ref: the code read and any change.

Acceptance criteria:
- [T6.AC1] `refs/apply.md`, `refs/publish.md`, `refs/handoffs.md` and `refs/refresh.md` still say their wave is not built in this version (`grep -n -i "not built" <skill>/refs/apply.md <skill>/refs/publish.md <skill>/refs/handoffs.md <skill>/refs/refresh.md` shows a hit in each, saved as `./artifacts/t6-notbuilt.log`), and `grep -n -i -E "ready-check|apply --approved|board write" <skill>/refs/apply.md <skill>/refs/publish.md <skill>/refs/handoffs.md <skill>/refs/refresh.md` hits only sentences that say the write is not built.
- [T6.AC2] `refs/return-contract.md` names `E-ITER-USAGE`, and every `E-ITER-` code it names exists in `<skill>/data/error-codes.json` (grep output compared with the data file, saved as `./artifacts/t6-codes.log`).
- [T6.AC3] `./artifacts/t6-reads.md` has one line for each of the seven refs, and `grep -n -E "REQ [0-9]|\bDV[0-9]+\b|\bD[0-9]{2}\b|design section" <skill>/refs/intake.md <skill>/refs/snapshot.md <skill>/refs/publish.md <skill>/refs/handoffs.md <skill>/refs/refresh.md <skill>/refs/return-contract.md <skill>/refs/apply.md` finds nothing.
- [T6.AC4] `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (log `./artifacts/t6-test.log`).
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
Start sha: be19806c547d849d2835f4827801379c28b9497a
Diff against the start snapshot: read the file /tmp/impl-diffs/T6.diff (228 lines): it holds `git diff be19806c547d849d2835f4827801379c28b9497a` over the task's touched files (new files in full, evidence logs under ./artifacts of the package included, the ledger and the retry folders excluded)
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
