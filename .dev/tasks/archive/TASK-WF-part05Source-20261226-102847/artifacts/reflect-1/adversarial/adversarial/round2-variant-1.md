## Response to criticisms

Files used (short names below):
- **plan:** `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`
- **source:** `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md`
- **installer:** `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_mcp.py`

1. **"The third blocker is over-graded." Conceded: Medium.** The message about the replaced key is stated at plan:152, so nothing required is missing. None of the source's listed tests (source:141-158) checks it.
2. **"'Read after the add always suppresses the message' is overstated." Partly conceded.** It holds when the new entry is written to the user's settings, which is the default (`src/superclaude/cli/main.py:322`, installer:1111). With `--scope local` or `project`, a read of the user's entry does not see the new one. The defect stays: the plan never says to read before the removal.
3. **"No fix for the false message or the single settings location." Conceded.** Repairs are below.
4. **"The stored shape of the gateway entry was not examined." Conceded.** The card said so. The plan's grounding file (`artifacts/codegraph-grounding.md:71`) says no real entry was read.
5. **"The dry-run point is half checked." Conceded.** My Round 1 line "the count holds" was also incomplete: it checked only one of the two dry-run tests.

## Checks of the other side's new claims

**(a) The dry-run cases of the key-leak test pass on today's code: right.** In a dry run the value is masked to `***` (installer:1282-1292) and no add is run. The older-entry dry run returns even earlier (installer:1188-1193). If the test is split into cases, plan:164 ("the others failing") is literally false for those cases. Plan:27 gives the executor a way to report that, so it is Medium.

**(b) `tests/recommend/test_plugin_eval.py` calls the changed check without a fake: right, but minor.** Lines 24-36 reach `check_mcp_server_installed` through `plugin_eval.py:49`, with no fake. No task runs that file, but the full run before the first commit does (plan:28). It already starts the real `claude` today, and it should still pass. No plan finding.

**(c) 15 call sites become 14 after Task 3: right.** I counted 15 calls of `_run_command`. Task 3 removes the one at installer:554. No acceptance check uses the number, so it is a Note.

**(d) "Without a shell" is untrue on Windows: right.** Plan:111 keeps `cmd /c` there, and `cmd` is a shell. Plan:15 and the changelog sentence at plan:205 say otherwise. It is a Note (wording).

**(e) The two Tavily test helpers do not isolate the settings folder: partly right.** Neither does (test file lines 60-74 and 171-194). Only the second reaches the new read, because the first reports no older entry.

**My own side's claim about the real settings file: true only outside the plan's prefix.** The prefix at plan:25 removes `CLAUDE_CONFIG_DIR` and sets a throwaway `HOME`, so it already prevents this for runs on this machine that use it. Plain runs by another contributor would still read their file. Three tests are affected (lines 197, 262, 321), not the whole 197-344 range. The read changes nothing and the repaired message never prints the value.

## Updated per-point positions

| Point | Final grade | Agree with other side | Reason |
|---|---|---|---|
| S-001 card layout | Not a plan finding | Yes on effect | It is about the cards. |
| C-001 search check against the required test | **Blocking (Decision)** | Yes | Plan:137 and plan:166 cannot both hold. |
| C-002 proof can read leftover files | **Blocking (Decision)** | Yes | Plan:49 needs `proof-b` started in the second run, and the first run's file can fake that. This decides whether Task 5 is built. |
| C-003 replaced-key message unchecked, read order unstated | Medium | Yes | The behaviour is stated; the order and the test are not. |
| C-004 the message can be false | Medium | Yes | Source:68 limits it to an entry with a typed key. |
| C-005 `local` settings location unproven | Medium | Yes on grade, no on repair | Source:54 chose the user's settings on purpose, so disclose the gap instead of widening the proof. |
| C-006 folder-wide test run has no owner | Medium | Yes | Source:128 requires it, and no task records its result. |
| C-007 rows missing from the review's coverage record | Not a plan finding | Yes in substance | The plan delivers both obligations. |
| C-008 dry-run cases and failure count | Medium | Yes | See (a). The fresh dry run also never checks "is not set". |
| C-009 stored shape of the gateway entry | Medium | Yes | Unverified, and the tests write the same guess. A wrong guess fails loudly and loses nothing. |
| X-001 number of blocking findings | Two (C-001, C-002) | Yes | Both FAIL verdicts stand. |
| A-001 key-change findings depend on the proof succeeding | Not a separate finding | Yes (qualify) | Fix the plan now. The proof, test-run and gateway findings apply either way. |
| A-002 gateway entry has `type` and `url` | Covered by C-009 | Yes (qualify) | A working guess, not a fact. |
| Extra: test settings folder | Medium | No (they say Note) | Source:162 asks for a temporary home in every test, and this is test behaviour, not wording. |

## Final repair texts

**C-001, replace the first clause of plan:166.** Both sides have the same command; I take theirs with its short reason.
> With `proof: succeeded`: `grep -rn --include='*.py' "prompt_for_api_key" src/` prints nothing (the tests may name the removed function)

Keep the rest of the line.

**C-002, add a bullet between plan:44 and plan:45.** I take theirs: it also says what a missing file means.
> - Start each stand-in with its own name as the first argument. Before each of the two runs, delete the files `proof-a` and `proof-b` in the scratch folder. A file that does not exist after a run means that server was not started in that run.

**C-003 and C-004, replace plan:152.** Theirs, plus the case where the read fails.
> - After a successful add of a keyed server the step also prints "keep `NAME` exported wherever Claude Code starts". Before removing an older entry that `claude mcp get` reports in the user's settings, it reads that entry with `read_user_mcp_entry` and keeps only a yes or no: does its `env` hold a non-empty value for `NAME` other than the text `${NAME}`? After a successful add it prints "the stored key was replaced by a reference to `NAME`" only on yes. For an older entry of another or unrecognised scope, or when the read failed, it prints "the older registration was replaced by one that refers to `NAME`". The old value is never printed or put into a command.

**Add after plan:142.** Their fake is better than mine: deleting the entry on `remove` catches any late read. This is the only added test; without it the read order has no check.
> - `test_replaced_typed_key_is_reported` (both servers): the variable is set, `claude mcp get` reports an older command in the user's settings, the entry in `.claude.json` holds `NAME` = `made-up-old-value` in its `env`, and the fake deletes that entry on `remove`. The result is `True`; the output holds "the stored key was replaced by a reference to" and "exported wherever Claude Code starts", and not `made-up-old-value`. A second case whose old entry has no `NAME` does not print "stored key was replaced".

**C-008, replace the end of plan:140** (from "once with no entry"). I take mine: it keeps both cases in one test.
> once with no entry and once with an older entry, both inside the one test: exit code 0, the output holds `TAVILY_API_KEY is not set`, and no `add` and no `remove` was recorded.

**Replace plan:164** (merged with the new test).
> - With `proof: succeeded`: `./artifacts/t5-failing.md` is the summary of one run of the nine tests above on the code before the fix. `test_up_to_date_keyed_server_is_left_alone`, the dry-run cases of `test_key_from_the_environment_never_reaches_a_command` and the no-key case of `test_replaced_typed_key_is_reported` are guards and pass; the others fail.

**C-005, in plan:31 replace "and say what was not checked".** Smaller than either side's third stand-in server, and adds no work the source did not ask for.
> and say what was not checked, including, with `proof: succeeded`, that the reference was proven only for the user's settings and not for `--scope local`

**C-006, add after plan:182.** Theirs, with the task range matching plan:182.
> - `./artifacts/t6-acceptance.md` quotes the coordinator's log of `uv run pytest tests/cli -k "mcp or gateway or codegraph" -q`, run after Tasks 2 to 6 with `TAVILY_API_KEY=made-up-value-1`, and it passes. If the log has not arrived, the file says so and names the command that was sent.

**C-009, add after plan:46.** Theirs, moved after the two proof runs so that a server with nothing listening cannot disturb them. It stays because it checks an assumption a required behaviour rests on.
> - Then, in the same scratch user settings, run `claude mcp add --scope user --transport sse proof-sse http://localhost:9400/sse` twice. Record the stored entry's keys and values, and the second call's exit code and error text.

**Add "Depends on: Task 1" to Task 2, and append to plan:72:**
> If Task 1 recorded other keys or another "already exists" text, use the recorded ones. If Task 1 did not run, the task's notes and the pull request say that the stored form of the entry was not checked.

**Test settings folder, append to plan:161.** One fixture instead of changing helper signatures.
> `tests/cli/test_install_mcp_tavily.py` also gets an autouse fixture that sets `HOME` and `CLAUDE_CONFIG_DIR` to folders under `tmp_path`.

**Notes (optional wording):**
- plan:15 and plan:205: add "on macOS and Linux" to the "without a shell" sentences.
- plan:103: "It has 15 call sites today, 14 once Task 3 is done".

## Remaining disagreements

- **Test settings folder:** I grade it Medium with a one-fixture repair; they grade it a Note with no repair.
- **`--scope local` repair:** they (and my own Round 1) add a third stand-in server. I now prefer one disclosure sentence. The risk left open: if Claude Code does not fill in the reference for `local`, that server gets no working key while the installer reports success.
- **Card layout and coverage record:** label differences only, with no effect on the plan.
- **No disagreement** on the two blocking defects or the FAIL verdict.

One limit of the repaired message: an old `local` or `project` entry with a typed key gets the neutral sentence, not the source's wording, because the installer cannot read those entries. I ran no tests or commands and did not check how the real Claude Code program stores, expands or starts servers.
