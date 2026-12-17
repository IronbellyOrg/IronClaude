# Coverage matrix (UC-1, Step 1B.0; containment threshold 0.6, deterministic)

Pass 1 (labeled IDs by ID_REGEX outside fenced code): 0 parsed rows [].
Pass 2 (inferred, quote-pinned and checked against the cited spec line): 30 rows.

| Row | Source | Spec line | Best task | Ratio | Match | Verbatim quote |
|---|---|---|---|---|---|---|
| INF-001 | inferred | source.md:31 | Task 1 | 0.8 | containment -> Task 1 | The coordinator never runs closeout unprompted. |
| INF-002 | inferred | source.md:33 | Task 1 | 0.909 | containment -> Task 1 | the coordinator tells the person: work done, pull request `<N>` up and green, agent idle. |
| INF-003 | inferred | source.md:33 | Task 1 | 1.0 | containment -> Task 1 | the coordinator also saves the pull request number from the `pull_request:` line in its run note for that issue |
| INF-004 | inferred | source.md:33 | Task 1 | 0.917 | containment -> Task 1 | the "merge asked" mark is keyed by pull request number, so an earlier number's mark never applies to the new one. |
| INF-005 | inferred | source.md:34 | Task 1 | 0.909 | containment -> Task 1 | the coordinator runs `branch-landed.sh <PR>` once (read-only, F2). On `MERGED` it asks the person |
| INF-006 | inferred | source.md:34 | Task 1 | 1.0 | containment -> Task 1 | `CLOSED` it tells the person once that the pull request was closed without a merge and sets the mark; `NONE` it tells the person once that GitHub cannot find that pull request and sets the mark |
| INF-007 | inferred | source.md:34 | Task 1 | 1.0 | containment -> Task 1 | On yes, in chat, it runs `/sc:closeout <N>` under that issue's grant row. |
| INF-008 | inferred | source.md:42 | Task 1 | 0.875 | containment -> Task 1 | if the person says "merged" and the token is not `MERGED`, the token wins and the coordinator reports the difference |
| INF-009 | inferred | source.md:48 | Task 1 | 1.0 | containment -> Task 1 | Copies `issue.remaining[]` and `issue.handback_text` into its run note at once |
| INF-010 | inferred | source.md:49 | Task 1 | 1.0 | containment -> Task 1 | Checks that the worktree still exists (`orca worktree list`) and that its agent is idle |
| INF-011 | inferred | source.md:50 | Task 1 | 1.0 | containment -> Task 1 | writes the criteria to `<worktree>/.dev/issues/<N>/remaining.md` and sends the agent one closed instruction |
| INF-012 | inferred | source.md:51 | Task 1 | 1.0 | containment -> Task 1 | Sets the run note to "remaining sent" with the pull request number, so a repeated closeout result sends nothing more. |
| INF-013 | inferred | source.md:53 | Task 1 | 1.0 | containment -> Task 1 | It never covers another plan, another issue, a frozen plan, or any push, merge or pull request |
| INF-014 | inferred | source.md:53 | Task 1 | 0.5 | none | The implementer records this ruling as an owner record in the contract (scope, quoted words, date). |
| INF-015 | inferred | source.md:55 | Task 1 | 0.929 | containment -> Task 1 | `partial` (an escalated item) is reported to the person with the fixed sentences copied as they are and nothing else runs; `stopped` is reported with its stop code. |
| INF-016 | inferred | source.md:61 | Task 1 | 1.0 | containment -> Task 1 | If it is pinned, the coordinator tells the person to unpin it and asks nothing until then |
| INF-017 | inferred | source.md:62 | Task 1 | 1.0 | containment -> Task 1 | It runs `/sc:worktrees list` for that worktree. |
| INF-018 | inferred | source.md:63 | Task 1 | 1.0 | containment -> Task 1 | It asks once, naming both steps |
| INF-019 | inferred | source.md:64 | Task 1 | 0.625 | containment -> Task 1 | Archive counts as a success when it prints a `VERIFIED` line or when it prints `nothing to save` |
| INF-020 | inferred | source.md:65 | Task 6 | 0.8 | containment -> Task 6 | For a `left_open` result it asks nothing: the issue stays open and the worktree is reused for D3. |
| INF-021 | inferred | source.md:67 | Task 3 | 0.929 | containment -> Task 3 | `src/superclaude/commands/worktrees.md` must say the coordinator may run the command and pass `--apply` after the person's yes in chat |
| INF-022 | inferred | source.md:71 | Task 1 | 1.0 | containment -> Task 1 | add a bullet **Post-merge finish** that states D1 to D4 |
| INF-023 | inferred | source.md:79 | Task 1 | 0.667 | containment -> Task 1 | Add the same limits to the **Never** bullet (line 327) |
| INF-024 | inferred | source.md:79 | Task 4 | 0.667 | containment -> Task 4 | Edit `HOW-WE-WORK.md:365` to say the coordinator may ask the person to run or confirm these steps |
| INF-025 | inferred | source.md:79 | Task 4 | 0.833 | containment -> Task 4 | copy that file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` |
| INF-026 | inferred | source.md:79 | Task 1 | 0.857 | containment -> Task 1 | Keep the never-as-worker list (line 23) unchanged |
| INF-027 | inferred | source.md:83 | Task 6 | 0.75 | containment -> Task 6 | add tests that pin each required phrase, each with a mutation that removes it and must fail |
| INF-028 | inferred | source.md:94 | Task 8 | 1.0 | containment -> Task 8 | Update `tests/commands/test_worktrees_command.py` for the new rule |
| INF-029 | inferred | source.md:94 | Task 4 | 0.875 | containment -> Task 4 | `tests/core/test_how_we_work_worktree_policy.py` must pass with the mirror equal to its source |
| INF-030 | inferred | source.md:98 | Task 1 | 0.667 | containment -> Task 1 | Check on paper that: a finished, green pull request produces one notice |

coverage_pct (parsed only): null (parsed_total is 0)
coverage_pct_union: 0.9667
unmapped_requirements_union: ['INF-014']
S_dev_density: 0.0333
