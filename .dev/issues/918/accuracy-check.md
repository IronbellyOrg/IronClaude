## Accuracy check for #918

**Verdict:** out_of_date

Checked against `origin/integration` at 806810a3a (fetched 2026-12-03), and the pull requests merged since the issue was opened (about 101 returned by the scout from the default branch; list truncated: no). The scout read `origin/master`; the issue says PRs go to `integration`, so `integration` (455 commits ahead of `master`, 8 behind) was checked as well. The issue's core defect (the contract names the wrong source) is still true. The surrounding facts about the watcher changed.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "The contract's adoption bullet says the stage and level are the `Stage:` and `Level:` lines of `next-steps.md`" (RC1) | still true | `src/superclaude/core/WORKER-CONTRACT.md:394` (bullet "Adopt from sources that exist after a `--pipeline none` claim") on origin/integration |
| 2 | "The claim writes that file only at Wave 5 ... a claim that stops earlier leaves no file" | still true | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:98-103` (Wave 5 step 2 writes `next-steps.md` with `Stage:` and `Level:`); Wave 6 (claim marker comment) at line 113 |
| 3 | "The contract never names the true source (the kept claim line)" (RC2) | still true, and the contract leans on the claim file in a second place | `WORKER-CONTRACT.md:402` (H3) refuses on a mismatch with "the `Level:` line of the claim's `next-steps.md`" and says "the claim's own file is the source"; `grep launch-prompts` in the contract: no match |
| 4 | "Level is Project field Pipeline, stage is Status; mapping in `launch.py`: `STAGE_OF_STATUS`, `PIPELINE_ARGS`" (F3) | still true | `src/superclaude/cli/issue_watch/launch.py:55` (`STAGE_OF_STATUS`), `:82` (`PIPELINE_ARGS`), claim line built at `:207-210` |
| 5 | "The kept claim line is in `launch-prompts.json` (`_remember_prompt`, `cycle.py:1385-1397`)" | changed (line numbers) | `src/superclaude/cli/issue_watch/cycle.py:1785` (`PROMPTS_FILE = "launch-prompts.json"`), `:1804` (`_remember_prompt`), call at `:1450` |
| 6 | "`status_report` lists an `unknown` entry under `retry` only when `entry.state == "unknown" and entry.operation_id and entry.launch_cwd` (line 1446)" (RC3) | still true (line moved) | `cycle.py:1915`; `status_report` at `:1864`; the retry argv also needs `AUTO_RETRY_ALLOWED` false and an allowed prompt (`launch.py:107`, `:48`) |
| 7 | "`stale` needs `updated_at` older than 24 hours (`STALE_AGE_S = 86400`, `cycle.py:46`)" | still true | `cycle.py:46`; `_is_stale` at `:1766-1774` |
| 8 | "`unknown` is not permanent ... clears when the claim marker comment appears (T-10)"; "the watcher never relaunches an `unknown` launch" | changed | PR #1069 (W11, 2026-12-02) added a gated one-time replay of an `unknown` launch: `cycle.py:795` (`_recover_unknown`), `:1470-1520` (replay and T-10 claim). Whether an entry with no operation id (as 534) is eligible was not checked |
| 9 | "Orca gave no operation id for 534" | changed (cause fixed upstream) | PR #1092 "read the operation id at `result.operationId`" (2026-12-02); a launch that lost its id for that reason is fixed for new launches |
| 10 | "The ship gate is open: `GOVERNED_LEVELS_ALLOWED = True` (`launch.py:48` on master)" | still true (line moved) | `launch.py:67` on origin/integration |
| 11 | "The adoption bullet is line 302 on master (F11)" | changed | line 394 on origin/integration |
| 12 | "A plan package is mentioned: TASK-WF-buildSpec-20261201-051709"; scout: "no tracked files found" | scout wrong; package is for another issue | The package exists at `.dev/tasks/archive/TASK-WF-buildSpec-20261201-051709/` on origin/integration (also copied in 10 local worktrees), but its `source.md` is "Build spec for issue 899: carry an issue's acceptance criteria to reflect". It is not a plan for #918 |
| 13 | "Tests pin the adoption bullet" (G3 target `tests/skills/test_worker_contract.py`) | still true | `tests/skills/test_worker_contract.py:4266` and `:4780` read the `- **Adopt from sources` bullet |
| 14 | "Four decisions D1 to D4 are open and unanswered" | not re-checked against chat; the issue comment still shows OPEN | first comment on issue 918 |
| 15 | "Issues 772 and 774 repeat the old 'closed' ship-gate text" | not checked | Not known yet |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1069 | feat(issue-watch): gated one-time replay of an unknown launch (W11) and Implement re-arm repair (#819) | `src/superclaude/cli/issue_watch/cycle.py`, `launch.py` | Changes the "never relaunched" wording; a gated replay now exists. The contract fix (G1, G2) must say this |
| #1092 | fix(issue-watch): read the operation id at result.operationId; record the live test Part A (#819) | `src/superclaude/cli/issue_watch/` | Fewer `unknown` entries lack an operation id, so Part B (status for no-id entries) matters less |
| #1097 | docs(issue-watch): record the retry live test, Part B (#819) | `docs/designs/issue-watcher-live-test.md` | Record only |
| #1116 | docs(issue-watch): record the U2 PASS from a normal watcher launch (#819) | `docs/designs/issue-watcher-live-test.md`, `docs/designs/issue-watcher-setup.md` | Record only |
| #1094 line of work (4ceb8105f, 4550efe30) | coordinators read only their own project | `src/superclaude/core/WORKER-CONTRACT.md` | Same file as the planned edit; line numbers moved, merge conflict risk |
| #980 line of work (49014b66e) | worker-terminal asks reach the coordinator or the owner | `src/superclaude/core/WORKER-CONTRACT.md` | Same file; may change how the coordinator asks the owner when no source exists |

<!-- sc:issue:accuracy-check -->
