# Issue 1775, part 01 remainder: the places that still name only `orca`, and two small points from the part 02 final review

## In plain words

Background: The Orca program is installed as `orca` on some machines and as `orca-ide` on others. Part 01 of issue 1775 taught two guards the second name; issue 1853 delivered most of it. Four small text places still name only `orca`. The coordinator ordered on 2026-12-26 (20:48 UTC, point 6) that this remainder is its own small step with a quick plan on branch `ironbelly/issue-1775-p02`, that it names `tests/issue_pipeline/test_brief.py` openly, and that it covers the second line of the worktree hook's refusal text. At 21:31 UTC the coordinator also put two remarks of the part 02 final review into this step: a few more words in the limit comment of the stop guard, and one missing assert line.

What each answer does: No answer needed. This is the source text of a plan.

Risks: Only comments, message text, documents and tests change. No condition of any guard changes. A wrong edit of the worktree hook's refusal text would break the exact-text test of that hook, which is why that test is changed first and seen to fail.

## Facts read at commit a419ac2aaa with the part 02 changes in the work tree

1. `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` line 53 (the `Report:` line) lists the words a message may not hold: "orca, tmux, screen, ccsession, install_hooks, git, gh or issue-pipeline". `orca-ide` is not in it. This template has no copy under `plugins/`.
2. `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`:
   - header lines 4, 30 and 35 to 37 state the rule for `orca` only;
   - line 349 is the condition `[ "$WORD" = "orca" ] || exit 0` (the scanner already reports `orca` for both program names since issue 1853);
   - the refusal text is the heredoc at lines 351 to 357: line 352 names only `orca worktree create`, and line 353 is `Use: orca worktree create --name <name> --agent claude --prompt "<task>"`;
   - the script has no version line.
   The plugin copy `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh` is byte-equal today; `tests/cli/test_install_hooks.py` lines 911 to 919 (`test_require_orca_worktree_agent_script_is_packaged_listed_and_mirrored`) pins that.
3. `tests/hooks/test_require_orca_worktree_agent.py` lines 32 to 39 hold `BLOCK_MESSAGE`, the exact refusal text. `tests/hooks/test_require_orca_worktree_agent_governed.py` line 55 checks only that the text starts with `ORCA WORKTREE BLOCK:`.
4. `tests/issue_pipeline/test_brief.py` reads the template (line 15, `TEMPLATE`). Its test at lines 126 to 135 compares built briefs with the template and allows only characters the template holds; its test at lines 567 to 580 reads the `Report:` line. No test there holds the forbidden-words sentence today.
5. `docs/user-guide/freshness-hooks.md` lines 54 and 55 say the hook blocks `orca worktree create`, with no second name. Line 97 of the same file still says the stop guard script is at version 3 and names only `orca`.
6. `docs/designs/sc-issue-launch-level-hook.md` line 178 (section 5.1, rule Escape) starts with the program word `orca` only; `orca-ide` appears in this document only on line 36.
7. `src/superclaude/hooks/scripts/worker-stop-guard.sh` lines 150 to 153 hold the comment that starts with `shortcut:`. It names an `orca` that hangs (about 1 second left for `orca-ide`) and an `orca` that ignores the stop signal (no call at all). It does not name an `orca` that answers its pages slowly, which also leaves no call. `tests/hooks/test_worker_stop_guard_identity.py` has `test_script_states_the_limit_of_asking_orca_first`, which checks that comment.
8. `tests/hooks/test_worker_stop_guard_identity.py` lines 621 to 627, `test_neither_showing_an_open_task_keeps_the_result_of_orca`, asserts the calls of `orca` but not that `orca-ide` was asked.

## What changes

A. Worker brief template (fact 1): `orca-ide` is added to the list of words on line 53, right after `orca`. A new test in `tests/issue_pipeline/test_brief.py` asserts that the `Report:` line of a built brief holds the word `orca-ide` in that list; it is written and seen to fail first. The existing tests of that file stay unchanged and green.

B. Worktree hook text (facts 2 and 3):
   - Refusal text line 352 names both forms: the command runs `orca worktree create` (or `orca-ide worktree create`) without `--agent`.
   - Refusal text line 353, the `Use:` line (the second line of the refusal text), says that the same form holds with `orca-ide` as the program name.
   - Header lines 4, 30 and 35 to 37 say `orca` or `orca-ide` where they state the rule.
   - Line 349 and every other condition stay byte for byte as they are. The hook refuses exactly the same calls as before.
   - `BLOCK_MESSAGE` in `tests/hooks/test_require_orca_worktree_agent.py` is changed to the new text first, and the test file is seen to fail on it before the script changes. This is the one existing expected value that changes; it is a text pin, not a verdict. No row of the blocked and allowed tables changes.
   - The plugin copy is replaced by a byte copy of the changed script.
   - The script has no version line, so none is raised.

C. Documents (facts 5 and 6):
   - `docs/user-guide/freshness-hooks.md` lines 54 and 55 name both program names. Line 97 is corrected to stop guard script version 4 and to both names (a follow-up of part 02 that sits in the same file; the coordinator's rule of 19:20 UTC: "If part 02 touches those files anyway, fix those lines there and say so in the pull request text").
   - `docs/designs/sc-issue-launch-level-hook.md` line 178: the rule Escape names `orca` or `orca-ide` as the program word.

D. Two points of the part 02 final review (facts 7 and 8), ordered by the coordinator at 21:31 UTC:
   - The `shortcut:` comment also names an `orca` that answers its pages slowly as a case that leaves no call for `orca-ide`. The test of that comment is extended to look for those words, first, and seen to fail.
   - `test_neither_showing_an_open_task_keeps_the_result_of_orca` gains the line `assert calls[IDE] == [ARGS_FIRST]`. It is expected to pass at once, because the behaviour exists; that is said in the build record.
   - No behaviour of the stop guard changes, so its version line stays 4.

## Files that may change (and no others)

- `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`
- `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`
- `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh` (byte copy only)
- `src/superclaude/hooks/scripts/worker-stop-guard.sh` (the `shortcut:` comment only)
- `docs/user-guide/freshness-hooks.md`
- `docs/designs/sc-issue-launch-level-hook.md`
- `tests/issue_pipeline/test_brief.py`
- `tests/hooks/test_require_orca_worktree_agent.py`
- `tests/hooks/test_worker_stop_guard_identity.py`

## Checks

- Focused test files: `tests/issue_pipeline/test_brief.py`, `tests/hooks/test_require_orca_worktree_agent.py`, `tests/hooks/test_require_orca_worktree_agent_governed.py`, `tests/hooks/test_worker_stop_guard_identity.py`, `tests/hooks/test_worker_stop_guard.py`.
- The worker's launch guard refuses every shell command that holds the name of the test file that pins the plugin copy (handoff 10). The worker shows byte equality with `cmp` on the two script paths and names the one test for the coordinator to run.
- `bash -n` on both changed scripts, `make sync-dev`, `make verify-sync`, `make lint` and the format check.
- A search that the old one-name refusal sentence no longer stands in `src/` and `plugins/` outside the places listed as not changed below.

## Not changed, listed as follow-up

- Old release records under `docs/testing/` quote the former refusal text; they are records of past runs.
- Five other places that name only `orca worktree create`: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` line 296, `docs/developer-guide/technical-architecture.md` line 83, `src/superclaude/core/CLAUDE.md` line 62, `src/superclaude/skills/ccsession-tag/README.md` line 429, `src/superclaude/cli/install_hooks.py` line 81.
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` has no sentence of forbidden message words; nothing is added there.

## Rules that apply

- No change may make a guard refuse less. If one seems needed, stop and ask.
- Each test of new text is run and seen to fail before the change, except the one assert of point D that is named as passing at once.
- Tests start hook scripts only with a temporary home folder and made-up input.
- No test is deleted, loosened or skipped to let a change through.
- Only the files named above change.
- No installed hook and no real settings file is touched, and nothing under `.claude/` is staged. No installed primitive gains a `src/superclaude/` path.
- While building only the named test files run. No full test run, no commit, no push and no pull request is part of the plan; each needs the coordinator's word.
- The pull request notes list what changed per place, the tests with before and after results, the one changed expected text, that no refusal verdict changed, that a machine gets the new scripts only when its hooks are installed again (a person's step), and the follow-up list. The body carries the line `Refs IronbellyOrg/IronClaude#1775 (parts 01 and 02)` and no closing word with the issue number. No issue is created.

## Revision 1

- Replaces package: TASK-WF-part01RemainderS-20261226-230048 (archived under .dev/tasks/archive/TASK-WF-part01RemainderS-20261226-230048/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/reflect/pre-part01RemainderS-20261226230600/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
