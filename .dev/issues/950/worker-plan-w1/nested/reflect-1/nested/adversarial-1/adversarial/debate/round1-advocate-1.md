# Round 1: advocate for Variant 1 (analyzer card)

Plan = /home/coder/workspaces/worktrees/IronClaude/issue-950/.dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-045225/TASK-WF-planWorkPackageW-20261201-045225.md (cited as P:line). I re-read every cited line.

## 1. Steelman of Variant 2
V2 reads the plan against the source and its own Constraints, and finds four places where the plan disagrees with itself.
- The source says the hook "logs would-block decisions" (source.md:1). The plan has every row `allow` (P:24, P:51, P:58).
- Task 1 says the file-off run leaves `$HOME/.claude/state` absent (P:41), yet the mode file lives under that folder.
- The row schema logs the `CLAUDE_CODE_SESSION_ID` value (P:51), while the privacy rule bans every environment value (P:23, P:59).
- Task 5 names "every field" without listing them.
V2 is concise and its cites are accurate. Three of its four items are real tensions inside the plan text. Its "no defect" call on C-006 is defensible: the mutation checks name concrete targets.

## 2. Strengths of Variant 1
- It found the one defect that makes a named acceptance line impossible and that I could prove from code, not only from plan prose (C-001).
- Its evidence cites code lines: fixture, `_copy_scripts`, `overall`, `assert ok`. I re-verified them (see C-001).
- It grades by consequence. The "throwaway copy" and "baseline passed" findings are Medium and the `stat` point is a Note, so it does not inflate.
- It lists what it checked and found sound (line numbers, Makefile order, merge loop). That lets a reader trust the plan where it is right.

## 3. Critique of Variant 2 (plan-line evidence)
- V2 missed C-001. It states the installer and the Stop assertion "have assigned tasks" (Checked section) but never opened the test fixture. Task 3's line P:78 claims `test_case_3_unrelated_events_preserved` keeps passing without edit, and P:131 requires `uv run pytest tests/cli tests/hooks` to pass. Both are false (C-001 below). A 0.93 self-confidence with no code read is overstated.
- V2 F1 asks for "an explicit decision" before execution. P:24 already raises exactly that: "stated so the owner can reject them", and the source itself excludes W4, the package that holds block causes. The plan cannot deliver a would-block row without W2 to W4 resolvers (P:24). The gap is disclosed, not hidden.
- V2 F4 treats Task 5 as read in isolation. Nothing in the source or the plan says tasks are reviewed alone. P:99 says "Depends on: Task 4" and Task 4 depends on Task 2, where the schema sits (P:51). That is form, not a missing deliverable.
- V2 F3's fix says "remove or except". The concrete test at P:101 and P:59 uses markers on `ORCA_AGENT_HOOK_TOKEN` and `CLAUDE_CODE_FOO`, so the test itself passes with the schema. Only the prose sentence is overbroad.

## 4. Grades I hold

| ID | Grade | Evidence | Confidence |
|---|---|---|---|
| C-001 | Blocking (Decision) | `tests/cli/test_install_hooks.py:45-108`: the fixture patches the source locators (lines 119-131) but not `_FRESHNESS_SCRIPTS`, and writes only 18 fake scripts, ending at `run-ledger-record.sh`. `install_hooks.py:269-282` appends "source missing" to `failed`, and `:247` makes `overall = success_settings and not failed`. `test_case_3` does `assert ok, msg` (about line 211). So P:77 (Task 3 pytest passes), P:78 ("keep passing without edit"), P:119 ("No existing test ... edited") and P:131 cannot be met as written. The fix edits the fixture. | 0.9 |
| C-002 | Medium | The source clause conflicts with the source's own W4 exclusion. The plan discloses the difference and asks the owner (P:24). I concede it is arguable as Missing, since no would-block row exists at all. But the plan's goal (P:15) and the exit checks in source.md do not require one. | 0.6 |
| C-003 | Blocking (Decision-class), conceded to V2 | P:41 says "The same for ..." the file-off case, meaning `$HOME/.claude/state` does not exist afterwards. The mode file path is `$HOME/.claude/state/worker-stop/mode` (P:36), so the setup creates the folder. Taken literally, that line cannot be met. Task 4 (P:89, P:94) has it right, since it asserts only the absence of `decisions.jsonl` for file-off. So the fix is one sentence in Task 1. | 0.65 |
| C-004 | Blocking (Decision-class), conceded in part | P:51 logs a valid `CLAUDE_CODE_SESSION_ID` value as `env_session_id`. P:23 says "never their values", and P:59 says "no environment variable value appears anywhere in the log". A real Claude session sets that variable, so the rule as written cannot hold. The test at P:59 and P:101 passes because its markers sit on other variables. Held at Blocking because the privacy rule is a named quoted rule, but this is the weakest of the three Blockings. | 0.55 |
| C-005 | Note | The schema is in Task 2 (P:51) and Task 5 depends on it transitively. No plan or source line requires standalone tasks. | 0.8 |
| C-006 | Medium | P:94: "Removing the handle test ... a throwaway copy" leaves no file in the diff, so a reviewer cannot check it. The executor can still do it, and P:94's trailing clause names what is observable. Not a Note, since the line cannot be checked, and not Blocking. | 0.6 |
| C-007 | Medium | P:131 asserts "the same folders passed before the change". V1 reports the brief's baseline covered only two files and part of `tests/hooks`; I could not read the brief, so I rely on V1's report. A pre-existing failure would be blamed on this change. | 0.55 |
| C-008 | Note | P:51 uses `stat -c %s` and `%Y`. The repo already uses GNU `stat -c` (`launch-level-pre-push.sh:34`, per V1). It needs one sentence for the failed-read case. | 0.85 |

## Concessions
- V2 is right on C-003 and, in substance, on C-004. A merged card would be stronger with those.
- V1 should have caught C-003 and C-004, but it covered the code-side risks that V2 never looked at.
- Net: V1's Blocking (C-001) is the only one proven from running code paths. V2's Blockings are plan-internal, and two of them are one-line wording fixes.
