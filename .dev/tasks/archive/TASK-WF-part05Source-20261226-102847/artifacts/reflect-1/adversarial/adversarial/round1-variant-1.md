## Position summary

Variant 1 is the better card: it found the proof that can pass on leftover files, which variant 2 missed and which decides whether the key change is built at all. It over-grades its third finding (the unchecked "stored key was replaced" message), so the plan has two blocking defects, not variant 1's three or variant 2's one.

Files referred to below:
- **Plan:** `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`
- **Source:** `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md`
- **Code:** `/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_mcp.py`

## Steelman of variant 2

At its strongest, variant 2 says that only one thing in the plan makes correct work impossible: a text search that rejects the test the same task requires. Everything else is a gap in what gets recorded, so it should not fail the plan on its own or start a fix round.

It gets several things right:
- It states the search defect precisely (plan 137 against 166), and notes that a test cannot check that a function is gone without naming it.
- It caught a real gap that variant 1 missed: nobody owns the result of the source's folder-wide test run (source 128, plan 28 and 182).
- It is disciplined about grades: its two other findings are marked non-blocking.

## Strengths claimed

1. **The proof can report success wrongly (variant 1, second finding).** Plan 42 has each stand-in server write a file named after itself. Plan 45-46 runs them twice, and no step clears the files. Plan 49 needs `proof-b` to be "started in the run with the variable unset", and the first run's file already exists. If Claude Code starts nothing in the second run, the record still looks like success. That is the exact thing source 52 asks to disprove ("an unset variable does not stop other servers from loading"). Plan 23 also allows the coordinator to run the commands and return a log, so the executor may never watch the run.
2. **The "stored key was replaced" message has no check.** Source 68 requires it. None of the eight tests (plan 135-142) and no acceptance criterion (164-168) mentions it.
3. **The same message can be false.** Today a user can register without a key (code 702-706). Plan 152 still says a stored key was replaced. It also says so when the old entry is in project or local settings, which `read_user_mcp_entry` (code 744-757) does not read.
4. **The `local` setting location is never proven.** The proof registers only in the user's settings (plan 43), while the one changed line (code 1238) serves every location.
5. **The search defect** is found with a one-line fix.

## Weaknesses identified in variant 2

1. **It missed the leftover-file defect.** It says it checked "the proof-failure branch", but not whether the proof measures anything.
2. **It missed both message problems.** "All 18 source-listed tests have corresponding task instructions" is true, but the source also requires behaviour that none of those 18 tests covers (source 68).
3. **Its third finding is not a plan defect.** It says so itself: "a coverage-record defect, not missing implementation work". It belongs to the review's own records and should be dropped from the plan findings.
4. **Its search fix is loose.** "Definitions and calls in product code" is not a command anyone can run. The criterion needs an exact one.

## Concessions

- **Variant 1's third finding is over-graded.** The behaviour is written at plan 152, so it is not absent in substance. "The user's own old entry" also implies reading it before removal, although it does not say so. It is a real gap in the checks: Medium.
- **Variant 1 missed the folder-wide run.** Variant 2 is right there.
- **Variant 1 did not raise the unverified stored shape of the gateway entry**, and said it did not check it.
- **Variant 1's fifth finding is narrower than it reads.** Source 80 says Claude Code's guide already describes these references for a project's `.mcp.json`. The real gap is `local` only.
- **Variant 1's labels are inconsistent.** It says "medium" in the text and `MINOR` in the findings block.

## Per-point positions

| Point | Winner | Grade on the plan | Reason |
|---|---|---|---|
| S-001 card layout | Variant 1, slightly | Note | A "Fix" line per finding helps a reviser. No plan effect. |
| C-001 search check against the test | Both (variant 1's fix is closer) | **Blocking (Decision)** | The acceptance check at 166 cannot pass with the test at 137. |
| C-002 proof reuses output files | Variant 1 | **Blocking (Decision)** | The first line of the proof record decides whether the key change is built. |
| C-003 replaced-key message unchecked | Variant 1 for raising it | Medium | Behaviour is in the plan; test and read order are not. |
| C-004 message can be false | Variant 1 | Medium | Contradicts source 68 ("with a typed key"). No later step rests on it. |
| C-005 proof covers one setting location | Variant 1 | Medium | Only `local` is neither proven nor documented. |
| C-006 folder-wide run has no owner | Variant 2 | Medium | The command is sent (28), but no criterion or pull-request list (31) takes its result. |
| C-007 coverage record rows | Variant 1 (silent) | Not a plan finding | The plan delivers both obligations. |
| C-008 "seven of eight fail" | Variant 1 | Medium (for the weak assertion only) | The count holds. See below. |
| C-009 stored shape of the gateway entry | Neither | Medium | Unverified. Record it in Task 1. See below. |
| X-001 count of blocking findings | Neither | Two blocking | Both verdicts of FAIL are right. The count is 2. |

**C-008: the plan's count holds.** `test_dry_run_names_the_missing_variable` is one test with two cases. The older-entry case fails today because code 1188-1193 returns without naming the variable, so the test fails. The other six non-guard tests also fail on today's code. The count would break only if someone split the two cases into separate test cases, because today's fresh-install preview already names the variable (code 1226-1229). The real weakness is that the fresh-install case never checks the new "is not set" text.

**C-009: what the plan should do.**
- The comparison on `type` and `url` (plan 66, 72) is unconfirmed. The plan's own grounding file says so (`/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/artifacts/codegraph-grounding.md:71`: "no real entry was read"), and the plan text does not.
- Task 1 already runs the real program in a throwaway profile, so one more command there records the shape.
- Medium, not blocking: the assumption may well be right, and nothing is lost if it is wrong.
- The first-pass card overstates the effect. A first install succeeds on the add's exit code without reading the entry (plan 72). Only a rerun that answers "already exists" would report a false failure.

## Shared assumptions

- **A-001 (findings on the key change matter only if the proof succeeds): QUALIFY.** The findings apply only when Task 5 is built (plan 129). The plan is reviewed before the proof runs, so they keep their grades now. The leftover-file finding is not conditional, because it affects the proof itself. The search check is conditional (plan 166, "With `proof: succeeded`").
- **A-002 (the stored gateway entry has `type` = `sse` and `url`): QUALIFY.** It is plausible and unverified. The only `"type": "sse"` sample in the tests (`/home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli/test_install_retired_mcp.py:162`) holds a `command`, not a `url`, so it proves nothing. The guard test writes the assumed shape and cannot catch a wrong one.

## Extra points

- **E-1 (can a key leak):** I found no leak with a successful proof. The command holds `NAME=${NAME}` (plan 151), the value is never read into it, and the re-register line prints only command and arguments (code 1184-1186). With a failed proof the key stays on the command line, which the plan states as open (22).
- **E-2 (can a working entry be deleted):** An unset variable deletes nothing, because the readiness check comes before removal (148). A failed add after removal does lose the old entry. The source accepts that (69) and the plan reports it (153). No finding.
- **E-3 (failed or unrun proof):** Consistent (22, 129, 168, 192, 197, 205). Task 8's dependency on Task 5 is met by the "not built" note. No finding.
- **E-4 (Windows):** `cmd /c` stays (111). The workflows in the repository run only on Ubuntu. Two Task 4 tests expect exit codes 127 and 126 with no Windows skip. Note; not run on Windows.
- **E-5 (other callers of the command runner):** All 15 callers are inside the installer file and read the exit code. The `except FileNotFoundError` lines (158, 170, 188) become unused but harmless. No finding.
- **One more, small:** plan 152 adds a read of the user's settings for a replaced entry. The re-register tests in `/home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli/test_install_mcp_tavily.py` (197-344) set no temporary home, so outside the plan's test prefix they would read the developer's real `~/.claude.json`. Source 162 requires a temporary home for every test. Medium.

## Repair texts

**1. Search check (Blocking). Replace the first clause of plan 166:**
> With `proof: succeeded`: `grep -rn --include='*.py' "prompt_for_api_key" src/` prints nothing, and no line of `src/superclaude/cli/install_mcp.py` puts the value of a key variable into a command or an echoed line.

The `--include` also keeps compiled cache files from matching.

**2. Leftover files (Blocking). Insert between plan 45 and 46:**
> - Before the second run, delete every file the stand-ins wrote in the first run, so that a file present after the second run was written by the second run.

**3. Replaced-key message (both Medium findings). Replace plan 152:**
> - For a keyed server, the old entry is read with `read_user_mcp_entry` before any removal. After a successful add the step prints "keep `NAME` exported wherever Claude Code starts". When an older entry was replaced: if `claude mcp get` reported the user's settings and the entry read before the removal held a value for `NAME` that is not empty and not the reference text, it also prints "the stored key was replaced by a reference to `NAME`"; if that entry held no value or the reference text, it prints neither sentence about replacement; if the old entry was in another location or could not be read, it prints "the older registration was replaced by one with a reference to `NAME`". The old value is never printed.

**Add after plan 138, and change "eight" to "nine" on line 164:**
> - `test_replaced_typed_key_is_reported`: the variable is set, the user's entry in `.claude.json` holds `made-up-value-2` for it, the removal and the add succeed, and the fake add rewrites the entry to hold the reference text. The result is `True`; the output holds "the stored key was replaced by a reference to" and "exported wherever Claude Code starts", and not `made-up-value-2`. With an old entry that holds no value for the variable, the output does not hold "stored key was replaced".

**4. Local setting location. Insert after plan 43:**
> - Register a third stand-in, `proof-c`, with `--scope local` from the scratch folder and the same environment pair, and record what it wrote in the run with the variable set. This does not change the first line. If it did not receive the value, ask the coordinator before Task 5 is built.

**5. Folder-wide run. Add to Task 6's acceptance criteria after plan 182, and add the file to the pull-request list on plan 31:**
> - `./artifacts/t6-folder-run.md` holds the coordinator's log of `uv run pytest tests/cli -k "mcp or gateway or codegraph" -q`, run after Tasks 2 to 6 with `TAVILY_API_KEY=made-up-value-1`; every selected test passes and none is named `live`. If the log has not arrived, the file says so and names the command that was sent.

**6. Dry-run assertion. Replace the end of plan 140:**
> once with no entry and once with an older entry, both inside the one test: exit code 0, the output holds `TAVILY_API_KEY is not set`, and no `add` and no `remove` was recorded.

**7. Gateway entry shape. Insert after plan 43:**
> - In the same scratch profile, run `claude mcp add --scope user --transport sse airis-mcp-gateway http://localhost:9400/sse` (nothing needs to listen there) and copy the stored entry into `./artifacts/t1-proof.md` under the heading `sse entry`. This does not change the first line.

**Add `Depends on: Task 1` to Task 2, and append to plan 72:**
> The keys `type` and `url` are an assumed stored shape that no file of the repository shows. When `./artifacts/t1-proof.md` records another shape, the comparison and the test entries use the recorded one. When it records none, the pull request lists the shape as not checked.

**8. Test home. Append to plan 161:**
> `_patch_already_installed` also sets `HOME` and `CLAUDE_CONFIG_DIR` to folders under `tmp_path`.

**Not checked:** I ran no tests or commands, did not observe how the real Claude Code program stores or starts servers, and did not open the source's coverage record behind variant 2's third finding.
