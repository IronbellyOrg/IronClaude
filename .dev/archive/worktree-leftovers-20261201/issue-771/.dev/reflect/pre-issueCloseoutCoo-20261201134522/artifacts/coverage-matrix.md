# UC-1 coverage matrix: plan vs spec (issue 771)

Spec: `source.md` (`.dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-134126/source.md`). Every requirement is INFERRED (the spec has no requirement ids).
Plan: `TASK-...md` = `.dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-134126/TASK-WF-issueCloseoutCoo-20261201-134126.md`. Task 1 text block is plan lines 35-40.
Results: mapped-ok, mapped-partial, UNMAPPED.

| Row | Quote | Citation | Plan location | Result |
|---|---|---|---|---|
| INF-001 | the coordinator first saves that number in its run note for the issue | source.md:34 | TASK-...md:36 (Task 1, Saved number and notice) | mapped-ok |
| INF-002 | the save never waits for `complete`: a refused `complete` (for example with no grant row) does not lose the number. | source.md:34 | TASK-...md:36 (Task 1); Task 6 phrase at :107 | mapped-ok |
| INF-003 | `result.done` keeps the same line and is the fallback if the run note has no number. | source.md:34 | TASK-...md:36 (Task 1); Task 6 phrase at :107 | mapped-ok |
| INF-004 | a `pull_request: none` line never replaces one. | source.md:34 | TASK-...md:36 (Task 1); Task 6 phrase at :107 | mapped-ok |
| INF-005 | Every mark below is keyed by pull request number, so an earlier number's marks never apply to the new one. | source.md:34 | TASK-...md:35 and :36 (Task 1: "keyed by pull request number, never by issue alone", "A later completion ... replaces the saved number") | mapped-ok |
| INF-006 | The notice keys on the saved number, never on `result.md`. | source.md:36 | TASK-...md:36 (Task 1); Task 6 `notice` at :108 | mapped-ok |
| INF-007 | so the notice is sent once per pull request number | source.md:36 | TASK-...md:36 (notice-sent mark) and :35 (marks keyed by number) | mapped-ok |
| INF-008 | green means at least one check and every `bucket` is `pass` or `skipping` | source.md:36 | TASK-...md:36 (Task 1) | mapped-ok |
| INF-009 | the read is tried again at the next wake (once per wake, never in a loop) | source.md:36 | TASK-...md:36 (Task 1: "runs once per wake and never in a loop ... tried again at the next wake") | mapped-ok |
| INF-010 | No notice is sent for a number whose merge check already read `MERGED` or `CLOSED`. | source.md:36 | TASK-...md:36 (Task 1) | mapped-ok |
| INF-011 | the coordinator tells the person: work done, pull request `<N>` up and green, agent idle. | source.md:36 | TASK-...md:36 (Task 1: "tells the person that the work is done, names the pull request and says the agent is idle") | mapped-partial: the message text omits "up and green"; green is only a send condition |
| INF-012 | the coordinator runs `branch-landed.sh <PR>` once (read-only, F2) | source.md:37 | TASK-...md:37 (Task 1, Merge check) | mapped-ok |
| INF-013 | On `MERGED` it asks the person: "Pull request `<N>` merged. Run `/sc:closeout <N>`?" and sets the "merge asked" mark in the run note. | source.md:37 | TASK-...md:37 (Task 1) | mapped-ok |
| INF-014 | On yes, in chat, it runs `/sc:closeout <N>` under that issue's grant row. | source.md:37 | TASK-...md:37 (Task 1: yes in chat, grant row, no grant row means nothing runs) | mapped-ok |
| INF-015 | `OPEN` no action and no mark (asked again at a later wake); `CLOSED` it tells the person once that the pull request was closed without a merge and sets the mark; | source.md:37 | TASK-...md:37 (Task 1) | mapped-ok |
| INF-016 | `NONE` it tells the person once that GitHub cannot find that pull request and sets the mark (so it is not repeated at the next wake); `UNKNOWN` no action, retried at a later wake | source.md:37 | TASK-...md:37 (Task 1) | mapped-ok |
| INF-017 | until the owner approves A5, no agent in scope writes a pull request number, so step 1's notice and step 2's merge check stay dormant. | source.md:39 | TASK-...md:36 (Task 1: "Until amendment A5 is approved ... stay dormant"); Task 6 `notice` at :108 | mapped-ok |
| INF-018 | A bare "merged" never starts it. | source.md:41 | TASK-...md:37 (Task 1: "Only the person's yes in chat starts `/sc:closeout <PR>`") | mapped-ok |
| INF-019 | if the person says "merged" and the token is not `MERGED`, the token wins and the coordinator reports the difference. | source.md:47 | TASK-...md:37 (Task 1); Task 6 `tokens` at :109; Task 7 mutation at :147 | mapped-ok |
| INF-020 | Copies `issue.remaining[]` and `issue.handback_text` into its run note at once | source.md:53 | TASK-...md:38 (Task 1, Not-done result) | mapped-ok |
| INF-021 | If the worktree is gone or the agent is busy, it tells the person and sends nothing | source.md:54 | TASK-...md:38 (Task 1); Task 6 `not_done` at :111; Task 7 mutation at :148 | mapped-ok |
| INF-022 | invoke `/sc:workflow` to write a plan for the unmet criteria, and then execute that plan with `/sc:implement` without stopping for a separate plan approval | source.md:55 | TASK-...md:38 (Task 1); Task 6 `not_done` at :111 | mapped-ok |
| INF-023 | The criteria are named by file path, never pasted into the instruction (F11). | source.md:55 | TASK-...md:38 (Task 1: "names the file and never carries issue text or the criteria") | mapped-ok |
| INF-024 | Sets the run note to "remaining sent" with the pull request number, so a repeated closeout result sends nothing more. | source.md:56 | TASK-...md:38 (Task 1) | mapped-ok |
| INF-025 | it applies only to the instruction D3 sends, only for the unmet criteria of the closeout result that was just copied into `remaining.md`, and only once per closeout result | source.md:58 | TASK-...md:38 (Task 1); Task 6 `exception_limits` at :112 | mapped-ok |
| INF-026 | It never covers another plan, another issue, a frozen plan, or any push, merge or pull request | source.md:58 | TASK-...md:38 (Task 1); Task 6 :112; Task 7 mutation at :135 | mapped-ok |
| INF-027 | The implementer records this ruling as an owner record in the contract (scope, quoted words, date). | source.md:58 | TASK-...md:38 (Task 1: quoted answer 2, date 2026-12-01, scope) | mapped-ok |
| INF-028 | `partial` (an escalated item) is reported to the person with the fixed sentences copied as they are and nothing else runs; `stopped` is reported with its stop code. | source.md:60 | TASK-...md:39 (Task 1, Other closeout results) | mapped-ok |
| INF-029 | the coordinator sets a "cleanup pending" mark in the run note (keyed by pull request number) and runs two checks, in this order | source.md:66 | TASK-...md:40 (Task 1, Cleanup); order pinned by Task 6 at :106 | mapped-ok |
| INF-030 | While either check fails it asks nothing about deleting: it tells the person what to do (post the comment, or unpin), and it never unpins and never works around the check | source.md:66 | TASK-...md:40 (Task 1); Task 6 `cleanup` at :113 | mapped-ok |
| INF-031 | the person is told when a cause is first recorded or changes, never at every wake. | source.md:66 | TASK-...md:40 (Task 1) | mapped-ok |
| INF-032 | at every later wake, for an issue with a "cleanup pending" mark, the coordinator repeats the two checks (read-only, once per wake) | source.md:66 | TASK-...md:40 (Task 1); Task 6 :113; Task 7 mutation at :142 | mapped-ok |
| INF-033 | If the worktree no longer exists, it clears the mark and tells the person. | source.md:66 | TASK-...md:40 (Task 1: "when the worktree no longer exists it clears the mark and tells the person") | mapped-ok |
| INF-034 | `list` only reads and removes nothing, so it may run before the question; the coordinator reports the decision row. | source.md:67 | TASK-...md:40 (Task 1: `list` "which only reads", reports the decision row); archive-never-before-yes pinned at :113 | mapped-ok |
| INF-035 | Only a yes in chat for that exact worktree allows either command. Any other answer, or none, keeps the worktree and runs neither. | source.md:68 | TASK-...md:40 (Task 1); Task 6 :113; Task 7 mutation at :137 | mapped-ok |
| INF-036 | Asking clears the "cleanup pending" mark, so the question is asked once. | source.md:68 | TASK-...md:40 (Task 1); Task 6 :113 | mapped-ok |
| INF-037 | Archive counts as a success when it prints a `VERIFIED` line or when it prints `nothing to save` | source.md:69 | TASK-...md:40 (Task 1); Task 6 :113; Task 7 mutation at :138 | mapped-ok |
| INF-038 | Any other archive result, such as an error or a failed check against GitHub, stops the run and nothing is removed. | source.md:69 | TASK-...md:40 (Task 1); Task 7 mutation at :139 | mapped-ok |
| INF-039 | runs exactly `/sc:worktrees retire <worktree> --apply`, never `prune`, never any other flag | source.md:69 | TASK-...md:40 (Task 1); Task 6 :113 | mapped-ok |
| INF-040 | a "keep" from the script wins over the yes. | source.md:69 | TASK-...md:40 (Task 1: "a keep from the script wins over the yes") | mapped-ok |
| INF-041 | For a `left_open` result it asks nothing: the issue stays open and the worktree is reused for D3. It sets no "cleanup pending" mark. | source.md:70 | TASK-...md:40 (Task 1, last sentence); Task 6 :113 | mapped-ok |
| INF-042 | `src/superclaude/commands/worktrees.md` must say the coordinator may run the command and pass `--apply` after the person's yes in chat | source.md:72 | TASK-...md:66-72 (Task 3); Task 8 at :159 | mapped-ok |
| INF-043 | The worker boundary does not change: a dispatched worker still never runs it. | source.md:72 | TASK-...md:68 and :76 (Task 3 keeps the never-as-worker sentence and `Run as a dispatched worker`); Task 8 :159 | mapped-ok |
| INF-044 | add a bullet **Post-merge finish** that states D1 to D4 | source.md:76 | TASK-...md:32-35 (Task 1, placed after Completion, before Run note) | mapped-ok |
| INF-045 | start closeout or cleanup without the person's yes; send a not-done instruction with issue text in it. | source.md:85 | TASK-...md:55 (Task 2); Task 7 at :130 | mapped-ok |
| INF-046 | Keep the never-as-worker list (line 23) unchanged: both commands stay on it. | source.md:85 | TASK-...md:21 (Constraints), :44 (Task 1 AC); Task 7 at :131 | mapped-ok |
| INF-047 | Edit `HOW-WE-WORK.md:365` to say the coordinator may ask the person to run or confirm these steps | source.md:85 | TASK-...md:83 (Task 4: "(the coordinator may, after the person's yes)") | mapped-ok |
| INF-048 | copy that file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | source.md:85 | TASK-...md:83 and :86 (Task 4, mirror and `cmp`); level table untouched at :87 | mapped-ok |
| INF-049 | the coordinator never merges, pushes, moves a Status or removes anything without those steps. | source.md:83 | TASK-...md:35 (Task 1 lead-in) | mapped-ok |
| INF-050 | names `branch-landed.sh` with `MERGED` as the only token that leads to a question, and `CLOSED`, `OPEN`, `NONE`, `UNKNOWN` as report-only. | source.md:91 | TASK-...md:109 (Task 6 `tokens`) | mapped-ok |
| INF-051 | A mutation that keys the notice on `result.md`, that drops the mark, or that drops the checks read must fail. | source.md:92 | TASK-...md:108 (Task 6 `notice`) and :144-146 (Task 7) | mapped-ok |
| INF-052 | a mutation that keys the mark by issue alone must fail | source.md:93 | TASK-...md:133 (Task 7) | mapped-ok |
| INF-053 | (a mutation that reads only `result.md` must fail) | source.md:93 | TASK-...md:134 (Task 7) | mapped-ok |
| INF-054 | (a mutation that deletes "reports the difference" must fail) | source.md:93 | TASK-...md:147 (Task 7) | mapped-ok |
| INF-055 | (a mutation that widens it to another plan or a push must fail) | source.md:94 | TASK-...md:135 (Task 7) | mapped-ok |
| INF-056 | are pinned by their own phrases (a mutation that deletes that clause must fail) | source.md:95 | TASK-...md:148 (Task 7); phrase at :111 | mapped-ok |
| INF-057 | checks the order of all of those steps, not only the question onward | source.md:96 | TASK-...md:106 (Task 6 six ordering markers, Lessons first) | mapped-ok |
| INF-058 | (a mutation that drops the re-check, or that asks while pinned or while the Lessons comment is missing, must fail) | source.md:96 | TASK-...md:140-143 (Task 7) | mapped-ok |
| INF-059 | A mutation that runs `archive` before the question, or after a no or no answer, must fail. | source.md:97 | TASK-...md:136-137 (Task 7) | mapped-ok |
| INF-060 | A mutation that asks the delete question while the worktree is pinned, or that has the coordinator unpin it, must fail. | source.md:98 | TASK-...md:140-141 (Task 7); caught by Task 6 `cleanup` at :113 | mapped-ok |
| INF-061 | A mutation that stops on `nothing to save`, or that goes on after an error, must fail. | source.md:99 | TASK-...md:138-139 (Task 7) | mapped-ok |
| INF-062 | the never-as-worker list still holds `/sc:closeout` and `/sc:worktrees`, and Full Submit still excludes merge. | source.md:100 | TASK-...md:131 (Task 7) | mapped-ok |
| INF-063 | `tests/core/test_how_we_work_worktree_policy.py` must pass with the mirror equal to its source. | source.md:102 | TASK-...md:86 (Task 4 AC), :169-173 (Task 9) | mapped-ok |
| INF-064 | Update `tests/commands/test_worktrees_command.py` for the new rule | source.md:102 | TASK-...md:159-163 (Task 8; "archive still writes without apply" stays pinned by the existing phrase kept at :76) | mapped-ok |
| INF-065 | a finished, green pull request produces one notice, at whichever wake first finds the saved number, an idle agent and green checks | source.md:106 | TASK-...md:149 (Task 7 walkthrough test) | mapped-ok |
| INF-066 | a pull request with failing or pending checks sends none until they are green | source.md:106 | TASK-...md:149 (Task 7) | mapped-ok |
| INF-067 | a merged pull request produces one question and a second wake asks nothing | source.md:106 | TASK-...md:149 (Task 7: `MERGED` asks once, the mark) | mapped-ok |
| INF-068 | a closed-unmerged pull request ends in one report with no closeout | source.md:106 | Rule at TASK-...md:37 (Task 1) and :109 (Task 6); no group for it in the Task 7 walkthrough test at :149 | mapped-partial: rule and phrase pins exist, but the walkthrough test has no closed-unmerged group |
| INF-069 | a not-done verdict writes `remaining.md`, sends one instruction and a repeat sends nothing | source.md:106 | Rule at TASK-...md:38 (Task 1) and :111 (Task 6); the Task 7 walkthrough test at :149 lists only "missing worktree or busy agent sends nothing" | mapped-partial: the write-one-instruction-and-repeat-sends-nothing case has no walkthrough group |
| INF-070 | a missing worktree or busy agent sends nothing | source.md:106 | TASK-...md:149 (Task 7) | mapped-ok |
| INF-071 | a missing grant row stops before closeout | source.md:106 | TASK-...md:149 (Task 7) | mapped-ok |
| INF-072 | a "no" or silence to the archive-and-delete question keeps the worktree and runs neither archive nor retire (only `list` has run) | source.md:106 | TASK-...md:149 (Task 7) | mapped-ok |
| INF-073 | a yes for one worktree never covers another | source.md:106 | TASK-...md:149 (Task 7: `for that exact worktree`) | mapped-ok |
| INF-074 | wake 3 (after the merge) finds the number in the run note, reads `MERGED`, asks once, and a later wake asks nothing | source.md:106 | TASK-...md:149 (Task 7: saved number, fallback, `OPEN`, `MERGED`, the mark) | mapped-ok |
| INF-075 | the person gets an unpin notice and no delete question, and after the person unpins it the next wake asks the delete question once | source.md:106 | TASK-...md:149 (Task 7) | mapped-ok |
| INF-076 | archive prints `nothing to save`, the run counts it as success, and `retire --apply` still runs | source.md:106 | TASK-...md:149 (Task 7 "nothing to archive still reaches `retire`") | mapped-ok |
| INF-077 | the run note now holds B and A's mark stays attached to A, and when B merges the next wake asks once for B | source.md:106 | TASK-...md:149 (Task 7: mark keyed by number, later completion replaces the number) | mapped-ok |

Summary: rows=77, mapped-ok=74, mapped-partial=3, unmapped=0, coverage_pct_union=100.0

Note (not a coverage gap): plan line 37 (Task 1 Merge check) adds "after the `claim-status` read of step 1 of the Wake order has succeeded", which source.md does not state. The plan's own constraint at line 19 says not to add a rule the design does not state.
