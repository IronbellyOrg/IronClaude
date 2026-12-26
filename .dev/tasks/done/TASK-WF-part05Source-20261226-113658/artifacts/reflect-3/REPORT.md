review: final, outside the 4-review cap

## In plain words

Background: this is the final check of the work plan for issue 1766, part 05 (make the setup of Claude Code's helper servers report honestly and keep keys out of commands), after ten smaller faults were repaired.
What each answer does: No answer needed.
Risks: nothing was run. Whether the real Claude Code program fills in a `${NAME}` reference is still unknown until the plan's proof step runs.

## Evidence block

Long lines are quoted in part; each quote is an exact piece of the line.

BEFORE (baseline)
```text
< slug: TASK-WF-part05Source-20261226-112955
< The table of places and dependents is in `./artifacts/codegraph-grounding.md`.
< --owner TASK-WF-part05Source-20261226-102847 -- <command>
< the passing run `./artifacts/t6-passing.md`, the by-hand result `./artifacts/t4-byhand.md`
< and say what was not checked.
< a task that finds another open change on the same lines stops and asks the coordinator first.
< With `not run` it holds the reason and the coordinator's answer in the coordinator's own words.
< The dry-run path (`:261-265`) is not changed.
< (they replace `check_mcp_server_installed` by a fake, `./artifacts/codegraph-grounding.md` lists the places).
< It has 15 call sites (listed in `./artifacts/codegraph-grounding.md`); none of them is edited.
< (both servers): the variable is not set and `claude mcp get` shows an older command.
< exit code 0, the output names the variable, and no `add` and no `remove` was recorded.
< except when `read_user_mcp_entry` shows that the user's own old entry already held the reference text.
< The tests that use the two helpers keep their assertions.
< the eight tests above on the code before the fix, and shows `test_up_to_date_keyed_server_is_left_alone` passing and the others failing.
```

AFTER (candidate)
```text
> slug: TASK-WF-part05Source-20261226-113658
> The table of places and dependents is in `.dev/tasks/archive/TASK-WF-part05Source-20261226-102847/artifacts/codegraph-grounding.md`.
> --owner <this package's id> -- <command>
> the folder-wide run `./artifacts/t6-acceptance.md` (write "not run" when no log has arrived)
> that the reference was proven only for a server in the user's settings, not for `--scope local` or `--scope project`.
> so a key typed into one of them by hand would be printed. It stays a follow-up, and the pull request text says so.
> run `claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse` twice.
> With `succeeded` or `failed` it also holds the stored `proof-sse` entry, or says why none was stored
> the comparison and the test entries use the recorded ones.
> This task ships whatever the record's first line says.
> a fake, `.dev/tasks/archive/TASK-WF-part05Source-20261226-102847/artifacts/codegraph-grounding.md` lists the places
> listed in `.dev/tasks/archive/TASK-WF-part05Source-20261226-102847/artifacts/codegraph-grounding.md`
> each with the variable unset and with it set to an empty string
> both inside the one test: exit code 0, the output holds `TAVILY_API_KEY is not set`
> `test_replaced_typed_key_is_reported` (both servers), three cases, the variable set in each.
> keeps only one of three answers: typed key
> `tests/cli/test_install_mcp_tavily.py` also gets an autouse fixture that sets `HOME` and `CLAUDE_CONFIG_DIR` to folders under `tmp_path`.
> the nine tests above on the code before the fix.
> `./artifacts/t6-acceptance.md` quotes the coordinator's log
```

## Findings

There is no blocking finding and no Medium finding. There are two Notes.

**F1 (origin=changed).** Note: the new proof step records the keys and values of a second test entry, including its type `sse` and its address (plan lines 48 and 54). The unchanged check on line 55 says "The record holds no value other than the made-up one". Read literally, the two clash. The check is plainly about keys and variable values, so no one would build anything different.

**F2 (origin=changed).** Note: the gateway task now reads the proof record (plan line 74) but has no "Depends on: Task 1" line, and its phase heading still says "Honest results that need no proof" (line 58). No wrong outcome follows. The executor ignores dependency lines and runs tasks in file order (`/home/coder/.claude/skills/sc-implement-protocol/SKILL.md:100` and `:118`), so the proof task runs first.

## Follow-up candidates

F1 and F2 above, both wording only.

## What I covered

- Each quoted line was found again by text search: the AFTER lines in the candidate and the BEFORE lines in the baseline.
- The test counts match their criteria: nine tests in the keyed-server task and seven in the gateway task.
- The file names for the proof record and the folder-wide run agree between the tasks that write them and the pull request instructions.
- The archived table of code places exists, and lists both the 15 call sites and the test fakes.
- Lines 1184-1192 of `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_mcp.py` do print the older command, arguments or headers, as the new text says.
- I walked each new keyed-server test against the current code to see whether it passes or fails before the fix. The criterion on plan line 167 is right.
- I checked the new replaced-key message and the new temporary-home fixture against the existing Tavily and command-line tests and the relevant part of the registry tests. I found nothing that would break.
- The `--owner` option exists in `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/evidence/cli.py:301`.

## What I did not check

- The two sha256 values, and I ran no test or command.
- The diff itself: I used the saved one.
- How the real Claude Code program behaves. If its second add of the same name exited 0, the gateway task has no instruction for that case. I did not raise it, because nothing shows the program does that.

Delivery: I tried to send this report to `team-lead` as a message, and the session's launch guard hook blocked it. I did not try another route, so this reply is the only copy.

verdict: PASS

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "The record holds no value other than the made-up one", "refs": [], "claim": "Note: read literally, the record check forbids the entry type and address that the new proof step tells the executor to record."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the comparison and the test entries use the recorded ones", "refs": [], "claim": "Note: the gateway task reads the proof record without a stated dependency on the proof task, although file order still runs the proof first."}
```
