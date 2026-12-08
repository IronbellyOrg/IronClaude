---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261201-085242
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# WC-9: bounded index.lock wait before a worker reports blocked (issue 446)

Source: ./source.md
Goal: A worker that finds a git `index.lock` waits about 10 seconds in four re-checked steps before it reports `blocked`, never touches the lock, and reports the real lock path and its age; the contract test and the technical reference say the same thing.

## Constraints

- Change only the three files named in the tasks. `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` never mention `index.lock`, so leave them alone.
- `src/superclaude/core/WORKER-CONTRACT.md` has no copy under `plugins/` or `.claude/`; it is the only place to edit the rule. Do not touch `src/superclaude/skills/sc-git-protocol/` (its lock refusal stays as it is) and add no lock manager, helper retry or Orca patch.
- Keep every existing WC-9 git-write restriction and the WC-5 mapping of a blocked worker to a failed outcome unchanged.
- Do not lengthen the bound for long hooks and do not add environment changes to Orca calls.

## Phase 1: Canonical rule

## Task 1: Replace the immediate index-lock block in WC-9 with a bounded wait

In `src/superclaude/core/WORKER-CONTRACT.md`, WC-9 (the bullet list starting at the line `- **WC-9. No outward action from a worker; local commits only by grant.**`), the last sentence of the last sub-bullet reads `A worker that finds `index.lock` in its worktree reports `blocked` with the path.` Remove that sentence from the sub-bullet about `/sc:implement`'s private-index snapshots and add one new sub-bullet directly before that sub-bullet, still inside WC-9, so the private-index sub-bullet stays the last sub-bullet of WC-9, that states these requirements in plain words:

- A worker that finds `index.lock` in its worktree does not report `blocked` at once. It waits 1, then 2, then 3, then 4 seconds (about 10 seconds in all), checks again after each wait and carries on as soon as the lock is gone.
- If the lock is still there after the fourth wait, the worker reports `blocked` with the lock's actual path (the path git itself reports for that worktree; a linked worktree keeps its index outside a literal `.git/` folder) and its age taken from the file's modification time. The age is a hint and not proof that a writer crashed.
- The worker never deletes, moves or edits the lock. The wait is not raised for long hooks, and no environment change is added to Orca calls.

Leave the line carrying the heading phrase `No outward action from a worker; local commits only by grant` intact, because the contract test looks for `WC-9` on that same line.

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` contains, inside WC-9, the exact phrases `waits 1, then 2, then 3, then 4 seconds`, `about 10 seconds`, `actual path`, `age from its modification time`, `never deletes, moves or edits the lock`, `checks again after each wait`, `as soon as the lock is gone`, `not raised for long hooks` and `no environment change is added to Orca calls`, and no longer contains the sentence `reports `blocked` with the path.`
- WC-9's existing sub-bullets on the local-commit grant, `git add` and `--no-verify` are unchanged, the private-index sub-bullet loses only its last sentence (the old `index.lock` sentence) and stays the last sub-bullet of WC-9, and the WC-5 line that maps `blocked` to `--outcome failed` is unchanged.
- `uv run pytest tests/skills/test_worker_contract.py` still passes after this task alone.

## Phase 2: Regression coverage

## Task 2: Pin the new WC-9 phrases in the contract test

Depends on: Task 1

In `tests/skills/test_worker_contract.py`, extend the `"WC-9"` entry of the `RULE_PHRASES` table (currently `("WC-9", ["No outward action from a worker; local commits only by grant"])`, near line 124). Keep the existing heading phrase first, because `_check_rule` requires the first phrase on the line that carries `WC-9`, and append every phrase listed in Task 1's acceptance criteria (nine in all) after it. The existing parametrized tests `test_contract_states_rule` and `test_rule_check_fails_when_rule_removed` already run every entry of that table, so the new phrases get both a positive check and a mutation-negative check without new test code.

Acceptance criteria:
- `RULE_PHRASES["WC-9"]` lists the heading phrase first and the nine phrases from Task 1's acceptance criteria after it, each written exactly as it appears in `src/superclaude/core/WORKER-CONTRACT.md`.
- `uv run pytest tests/skills/test_worker_contract.py -k "WC-9"` passes, including `test_rule_check_fails_when_rule_removed[WC-9]`.
- Removing any one new phrase from a copy of the contract makes `_check_rule(text, "WC-9")` raise `AssertionError`.

## Task 3: Add a test that the old immediate-block wording is gone and the lock is never mutated

Depends on: Task 2

In `tests/skills/test_worker_contract.py`, next to `test_contract_states_rule`, add one small test that reads the contract through `_contract()` and asserts that the sentence `reports `blocked` with the path.` is absent from WC-9 and that the phrase `never deletes, moves or edits the lock` appears in the WC-9 section only (the text from the WC-9 heading line up to the next line that starts with `- **WC-`). Add a mutation-negative companion in the same style as `test_rule_check_fails_when_rule_removed`, using the existing `_patched_copy(tmp_path, monkeypatch, text)` helper, that puts the old sentence back and expects the new test's check function to raise `AssertionError`.

Acceptance criteria:
- A new test function in `tests/skills/test_worker_contract.py` fails when the old sentence is put back into the contract, and passes on the contract as edited in Task 1.
- The companion test using `_patched_copy` demonstrates that failure.
- `uv run pytest tests/skills/test_worker_contract.py` passes in full, and `make lint` reports no new ruff finding for the test file.

## Phase 3: Technical reference wording

## Task 4: Align the technical reference's repeated lock sentence

Depends on: Task 1

In `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, the `Local-commit grant` bullet (line 713, one long line) contains the sentence `A worker that finds `index.lock` in its worktree reports `blocked` with the path (`:45`).` Replace it with a sentence that gives the same four facts as the new WC-9 sub-bullet: the 1, 2, 3, 4 second waits (about 10 seconds), the continue-when-gone rule, the actual path plus age from modification time on `blocked`, and the rule that the worker never deletes, moves or edits the lock. Leave the rest of that line and the other mentions of `WC-9` in the document (lines 190, 320, 712 and 1361) as they are unless they repeat the old immediate-block rule; a search of the file shows `index.lock` appears only on line 713.

Acceptance criteria:
- `grep -n "index.lock" docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` shows one hit, on the edited line, and it no longer says `reports `blocked` with the path`.
- The edited sentence names the same wait schedule, bound, path-and-age report and no-mutation rule as `src/superclaude/core/WORKER-CONTRACT.md`.
- No other line of the document changes in this task.

## Phase 4: Citation upkeep

## Task 5: Re-point the WC-9 line citations in the technical reference to the edited contract

Depends on: Task 4

The same line 713 and its neighbour line 712 cite `src/superclaude/core/WORKER-CONTRACT.md` by line number (`:41-45`, `:42-45`, `:43`, `:44`, `:45`, `:46`, `:59`). Task 1 adds lines inside WC-9, which moves the lines after it. Read the edited contract, then update only the citations that belong to WC-9 and to the sentences this change touches (the local-commit grant, the `git add` rule, the new lock sub-bullet and the WC-5 line cited as `:59`) so each points at the line where that text now is. Do not renumber citations for unrelated rules, and do not rewrite any other text on those lines.

Acceptance criteria:
- Each updated citation is checked against `src/superclaude/core/WORKER-CONTRACT.md` after Task 1 by reading the cited line.
- `make sync-dev` followed by `make verify-sync` report no drift (no file under `src/superclaude/` that this plan changes has a `.claude/` copy, so nothing new is staged under `.claude/`).
- `git diff --stat` lists only `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` outside `.dev/`.
