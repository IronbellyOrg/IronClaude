# Codegraph grounding: TASK-WF-foldDiffgate2-20261201-230039 (regeneration of TASK-WF-foldDiffgate-20261201-215521)

## Run state

- One readiness check per run: it was made for the first package of this run (index_state fresh, checked_at 2026-12-01T22:02:59Z, worktree_root and projectPath `/home/coder/workspaces/worktrees/IronClaude/issue-877`, access mcp, 0 changes since index). It is not repeated for the regeneration. The branch was fast-forwarded to `ca3435a9b` afterwards, so any graph row would be a lead only; none was used.
- graph tokens: none recorded. The files this change edits and the plan itself are Markdown, which codegraph does not index; every lookup below used Grep and Read at `ca3435a9b`.

## Resolved symbols (re-read at the new base)

- `src/superclaude/commands/spec-panel.md`: `## Review Loop` at line 256; bullet 5 is line 262, bullet 6 is line 263; `## Review-loop prompts (hard gate)` at line 266; `## Unattended mode` at line 453; `--unattended` on lines 23, 260, 457, 461 (4 lines).
- `plugins/superclaude/commands/spec-panel.md`: bullets 5 and 6 are lines 260 and 261 (text identical to the source copy); hard gate at line 264; no `## Unattended mode`; `--unattended` on line 258 only (1 line). Bullets 1 to 4 and 7 have the same sha256 in both copies.
- `src/superclaude/rules/prompts/document_review_loop_prompts.md` line 66: the `fixmap-v1` block (actions `applied` or `rejected`); not edited.
- Archive reading (intent only, nothing copied): `.dev/experiments/346-validation/phase5/final-bundle/builds/diffgate/source/spec-panel-diffgate.md` lines 260, 261 and 271.

## Dependents (tests that read the two command files; confirmed by Read in the earlier run, unchanged files at the new base)

- `tests/skills/test_spec_panel_review_loop.py` (both copies): seven single-line bullets in order; no `src/superclaude` string in the section; pins `resolved|open|regressed`, `origin=changed|unchanged`, `verdict: PASS`, `byte size before and after`, `Reviser brief`, the cap texts, the precedence sentence.
- `tests/skills/test_review_loop_extension.py` (both copies): bullet 5 keeps `each keeps its id from the prior report`, `deferred or withdrew`, `cannot match to a prior id with certainty, counts as open`, `` `scoped PASS: changed lines + prior blockers` `` (both backticks), `whole-document assurance needs a separate, labelled first review`, `never start a fourth review`; bullet 6 keeps `prefers deleting or narrowing to adding`, `byte size before and after`, `bytes added and deleted per finding id` and holds no `<number> bytes|words` budget; the section holds none of the words parser, script, state machine, transcript, asynchronous.
- `tests/skills/test_review_severity_mapping.py` (both copies): bullet 6 contains `listing only blocking finding ids`.
- `tests/skills/test_review_severity_rule.py`: tracks `pragmatic.md`; its `_tracked_text` runs `git ls-files` with `check=True` (lines 35-44), which is why a baseline replay needs a real git clone.
- `tests/skills/test_spec_panel_stoprule.py` (new on `integration` since pull request 1035): reads a frozen fixture copy, not the live command; unaffected.

Unnamed dependents: none found.

## Pre-check

Run at 2026-12-01T23:01Z with Grep, Glob and Read (no codegraph call; the files are Markdown or listed by name):

- Every path the plan names exists except the one it creates: the two command files, the four pinned-bullet test files, `src/superclaude/rules/prompts/document_review_loop_prompts.md`, the findings file, the archive source, `uv.lock` (ignored and untracked, as Task 5 says), `Makefile` with targets `lint` (line 48), `sync-dev` (109) and `verify-sync` (166), `tests/review`, `tests/commands`, `tests/recommend`, `tests/core`, and `.dev/issues/877/blocker.md`. `tests/skills/test_spec_panel_diffgate_fold.py` is absent, as Task 3 expects.
- Line facts the tasks rely on: `src/superclaude/commands/spec-panel.md` line 23 is the second usage line and contains `[--unattended]`; line 459 is the Contract bullet of `## Unattended mode` and contains no `--unattended`, so deleting it is a real mutation of the pinned section that the line count would not see.
- Dependents of the touched symbols not named by any task: none found.
- Not checked by this pre-check: the clone method of Task 5 (`uv run --frozen` inside a clone) was not run; Task 5 runs it only when a pytest failure needs a base replay.
