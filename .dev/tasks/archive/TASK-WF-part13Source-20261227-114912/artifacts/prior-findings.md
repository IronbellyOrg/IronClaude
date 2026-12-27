review: 3 of 4

VERDICT: PASS

The reviewer's card is below. F12 (Medium, from review 2) was left for the Medium pass and is still open in the candidate.

## Findings

F12, Medium: the refusal text "a command longer than 64 KB" (script lines 116 to 118) would be false for a command refused because it ran out of time. Fix: reword it in the script and in the design's message table, which the tests read, to cover both cases.

F15, Medium: the plan's evidence owner names the replaced package. Fix: use this package's id.


No blocking findings. One Medium and one Note are below. I ran nothing, so every timing and test result here comes from reading the code.

**Earlier blockers**

Plan lines refer to `/home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-part13Source-20261227-114026/TASK-WF-part13Source-20261227-114026.md`.

| Id | What it was | State |
|---|---|---|
| F7 | Short commands had no time limit | **Resolved.** The size condition is gone (plan:39), the plan says it replaces the source's 8192-byte figure, and the 1,000-word `git add` input is a test (plan:33). |
| F8 | The copy of the script under `plugins/` was updated too late, so a test failed | **Resolved** (plan:40, plan:63). |
| F9 | The tests could not reach `timeout` or `bash` | **Resolved** (plan:38-39). |
| F10 | The five-command case was over the 64 KB cap | **Resolved.** It is now about 60,100 bytes and should fail before the change, because it scans the long text five times (plan:33). |
| F11 | The long-path case could not fail | **Resolved.** `env git worktree add x` is refused only if the guard still reads `env` correctly (plan:56). |

**What running every command in the second copy of the script touches**

"Script" is `src/superclaude/hooks/scripts/launch-level-guard.sh`. "Test file" is `tests/hooks/test_launch_level_guard.py`.

- **Count of helper programs:** the test expecting one `sed` and four `tr` runs (test file:2194-2216) still holds, because the first copy stops before either runs.
- **Tests with their own tool folder:** the missing-tool test (test file:4929-4944) and `tests/hooks/test_launch_level_guard_with_identity.py:53` have no `timeout`, so they classify directly as before.
- **Modified copies of the script:** the fault-injection copies (test file:274-281) fail before the second copy would start.
- **Parts run on their own:** the tests that cut out the message printer or the text clean-up block do not reach the new code.
- **Speed limits:** the large-command, many-`orca`-words and long-input tests gain only the first copy's read and parse time. I expect them to stay inside their limits.
- **New cases:** each can pass after the change. The forced-deadline case and the five-command case can also fail before it. Dropping the old "100 bytes is allowed" check is right, since short commands now run under the limit too.

**Findings**

**F15. Medium: the plan files its test output under the replaced package's name.**
- **Evidence:** plan:23 says `--owner TASK-WF-part13Source-20261227-113357`, but plan:6 names this package `...-114026`. The implement rules say the owner is the package's own id (`/home/coder/.claude/skills/sc-implement-protocol/refs/evidence.md:5`).
- **Effect:** the full test output is stored in the archived package's folder. The captures still run, because that value only names the storage folder (`src/superclaude/cli/evidence/cli.py:301`).
- **Fix:** change it to `TASK-WF-part13Source-20261227-114026`.

**F16. Note: the test helper will now require `timeout`.**
- **Evidence:** test file:120-123 stops with an error when a listed tool is missing.
- **Effect:** on a machine without `timeout`, every test using that helper would fail. The automated test workflows run on Ubuntu, so they are not affected.
- **Fix:** none needed.

| Status | Result |
|---|---|
| DONE | Reviewed the repaired plan. All five earlier blockers are resolved. Nothing was changed. |
| NEXT | The plan can go on to its next step. Correcting the package name at plan:23 is a one-line fix. |

I did not re-raise the earlier Medium about the refusal message wording, and I did not check timing under heavy machine load. The 4-second limit leaves about 1 second for the first copy's own work before the 5-second cutoff.

## Findings block

```findings-v1
{"prior":"F7","status":"resolved"}
{"prior":"F8","status":"resolved"}
{"prior":"F9","status":"resolved"}
{"prior":"F10","status":"resolved"}
{"prior":"F11","status":"resolved"}
{"id":"F12","severity":"MAJOR","blocking":false,"category":"other","anchor":"LL-BIG","refs":[],"claim":"The refusal text says longer than 64 KB for a command that only ran out of time."}
{"id":"F15","severity":"MAJOR","blocking":false,"category":"other","anchor":"--owner TASK-WF-part13Source-20261227-113357","refs":[],"claim":"The evidence owner names the replaced package."}
```
