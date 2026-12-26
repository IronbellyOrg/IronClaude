| id | source | matched tasks | method | citation | best ratio | constraints ratio | best task | quote |
|---|---|---|---|---|---|---|---|---|
| REQ-1853001 | parsed | [4, 5] | exact |  | 0 |  |  |  |
| REQ-1853005 | parsed | [6, 7] | exact |  | 0 |  |  |  |
| REQ-1853007 | parsed | [1, 2] | exact |  | 0 |  |  |  |
| REQ-1853008 | parsed | [5] | exact |  | 0 |  |  |  |
| REQ-1853009 | parsed | [4, 5, 6] | exact |  | 0 |  |  |  |
| REQ-1853006 | parsed | [7] | exact |  | 0 |  |  |  |
| REQ-1853010 | parsed | [7] | exact |  | 0 |  |  |  |
| REQ-1853002 | parsed | [7] | exact |  | 0 |  |  |  |
| REQ-1853003 | parsed | [7] | exact |  | 0 |  |  |  |
| REQ-1853004 | parsed | [7] | exact |  | 0 |  |  |  |
| INF-001 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:17 | 0.44 | 1.0 | 1 | the fix may not make any command allowed that either guard refuses today. |
| INF-002 | inferred | [4] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:23 | 1.0 | 0.25 | 4 | Line 10: `# launch-level-guard-version: 6` becomes `# launch-level-guard-version: 7`. |
| INF-003 | inferred | [4] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:24 | 0.88 | 0.38 | 4 | Line 584: add `LL_PN=orca-ide` to the assignments on the line that sets `LL_SA=0`. |
| INF-004 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:24 | 0.5 | 0.62 | 1 | Do not use the name `LL_SI`: the script already uses it as a word index. |
| INF-005 | inferred | [4] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:25 | 1.0 | 0.57 | 4 | Line 600: the case label `orca)` becomes `orca \| orca-ide)`. |
| INF-006 | inferred | [4] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:26 | 1.0 | 0.45 | 4 | Line 628: becomes `'orchestration send' \| 'orchestration ask') LL_SA=1; [ "$b" = orca ] && LL_PN=orca ;;` with its comment kept. |
| INF-007 | inferred | [4] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:27 | 1.0 | 0.4 | 4 | Line 645: the literal word `orca` inside the pattern `LL_RE_CALL` becomes `${LL_PN}`. |
| INF-008 | inferred | [4] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:28 | 0.82 | 0.64 | 4 | No other line of the launch guard changes. The count of one sed and four tr stays. |
| INF-009 | inferred | [5] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:32 | 1.0 | 0.4 | 5 | Line 145: the condition becomes `b == "orca" \|\| b ~ /^\$/ \|\| (b == "orca-ide" && !isorca[o])`. The body in braces does not change. |
| INF-010 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:33 | 0.5 | 0.75 | 7 | The refusal text is pinned by a test and stays as it is (coordinator's decision for this issue). |
| INF-011 | inferred | [5] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:37 | 0.83 | 0.83 | 5 | must be byte-for-byte equal to the source files after the change. |
| INF-012 | inferred | [6] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:41 | 0.67 | 0.67 | 6 | `GUARD_VERSION_LINE` becomes the version 7 line. The pre-push hook version on the next line stays 6 |
| INF-013 | inferred | [3] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:42 | 0.6 | 0.3 | 3 | the pinned line becomes version 7. The loop of old stamps at line 4931 gains `"6"`. |
| INF-014 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:42 | 0.5 | 1.0 | 1 | The test names stay as they are, including `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` |
| INF-015 | inferred | [3] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:43 | 0.62 | 0.5 | 3 | one more case is added to the same list in which the installed guard reads version 6 and the claim is refused as stale with the reinstall hint. |
| INF-016 | inferred | [7] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:44 | 1.0 | 0.43 | 7 | Each sentence is updated to version 7 and says what version 7 adds (the name `orca-ide`). Sentences about the pre-push hook version stay. |
| INF-017 | inferred | [7] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:45 | 1.0 | 0.46 | 7 | are updated to say that `orca-ide` is now seen by both guards (issue 1853) and that `orca-dev` and `orca.cmd` are still not seen. |
| INF-018 | inferred | [7] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:46 | 0.71 | 0.14 | 7 | account for every hit: changed, or left with a stated reason. |
| INF-019 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:50 | 0.53 | 0.6 | 7 | the new tests are written and run before any script line changes, and the failing run is saved as evidence under the plan's artifacts folder. |
| INF-020 | inferred | [1] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:54 | 0.8 | 0.5 | 1 | the `orca-ide` form of every call that the existing lists refuse under `orca`, in three shapes |
| INF-021 | inferred | [1] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:54 | 0.67 | 0.39 | 1 | Prefer a name-swapped re-run of the existing refuse lists (a helper that replaces the program word) over hand-copied rows, and assert refusal wherever the `orca` row is refused. |
| INF-022 | inferred | [2] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:55 | 0.69 | 0.54 | 2 | In `tests/hooks/test_require_orca_worktree_agent.py`: `orca-ide worktree create --name x`, its path form, `sudo orca-ide worktree create --name x`, and a name-swapped re-run of the existing blocked list. |
| INF-023 | inferred | [1] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:60 | 1.0 | 1.0 | 1 | `orca-ide orchestration send --body "orca orchestration send"`. |
| INF-024 | inferred | [1] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:63 | 1.0 | 0.83 | 1 | `orca-ide orchestration send --body "orca orchestration send" --subject "orca-ide orchestration send"` |
| INF-025 | inferred | [1] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:64 | 0.75 | 0.88 | 1 | Two calls in one command, one under each name, in both orders |
| INF-026 | inferred | [2] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:65 | 1.0 | 1.0 | 2 | In the worktree guard: `orca worktree create() orca-ide status`. |
| INF-027 | inferred | [1] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:69 | 0.82 | 0.27 | 1 | `orca-ide orchestration send --from term_1 --type heartbeat --subject alive` and the matching ask. |
| INF-028 | inferred | [1] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:70 | 1.0 | 0.47 | 1 | `orca orchestration send --from term_1 --type heartbeat --subject alive --body "use orca-ide orchestration send"` and the same with `orca-ide` as the program word. |
| INF-029 | inferred | [1] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:71 | 1.0 | 1.0 | 1 | `orca orchestration send --body "orca orchestration send"` |
| INF-030 | inferred | [2] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:72 | 1.0 | 0.75 | 2 | `orca-ide status`, `orca-ide worktree create --name x --agent claude --prompt t`. |
| INF-031 | inferred | [1] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:73 | 0.67 | 0.33 | 1 | Lookalikes: `orca-idex agent launch`, `cat notes/orca-ide.md`, `orca-idex worktree create --name x`. |
| INF-032 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:75 | 0.5 | 0.83 | 1 | Not pinned either way, on purpose: commands with an empty `()` between two calls that are allowed today and stay allowed |
| INF-033 | inferred | [1] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:77 | 0.75 | 0.42 | 1 | Timing: one row in `tests/hooks/test_launch_level_guard_worker.py` with many `orca-ide` words, under the same time limit as the existing rows. |
| INF-034 | inferred | [1] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:79 | 0.64 | 0.55 | 1 | here it is turned around: the `orca` form is allowed and the `orca-ide` form is refused. Its rewrite of `BLOCK_MESSAGE` is dropped. |
| INF-035 | inferred | [7] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:98 | 0.75 | 1.0 | 7 | Never staged: anything under `.claude/` (it is generated by `make sync-dev`) and anything under `.dev/issues/`. |
| INF-036 | inferred | [1] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:104 | 0.76 | 0.65 | 1 | Both guards refuse the `orca-ide` form, bare and with a path, of every call they refuse under `orca` in the tests' lists; `orca-ide worktree create` without `--agent` is refused. |
| INF-037 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:106 | 0.55 | 0.45 | 7 | shows no command that was refused and is now allowed; the comparison output is saved under the plan's artifacts folder. |
| INF-038 | inferred | [1] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:107 | 0.73 | 0.55 | 1 | The new tests failed before the script change (saved output) and pass after it. |
| INF-039 | inferred | [6] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:108 | 0.88 | 0.38 | 6 | `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py tests/hooks/test_require_orca_worktree_agent.py tests/skills/test_issue_orca_worktree.py` passes. |
| INF-040 | inferred | [6] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:110 | 0.8 | 0.4 | 6 | The claim-time check accepts an installed guard at version 7 and refuses one at version 6 with the reinstall hint. |
| INF-041 | inferred | [7] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:111 | 0.8 | 0.7 | 7 | `make sync-dev` was run after the source edits, and `make verify-sync`, `make lint` and `make test` pass. |
| INF-042 | inferred | [7] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:111 | 1.0 | 0.55 | 7 | A test that fails for a reason unrelated to this change is recorded with evidence that it fails the same way on the base commit. |
| INF-043 | inferred | [7] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:112 | 0.6 | 0.4 | 7 | The change is limited to the files listed under Files. |
| INF-044 | inferred | [7] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:113 | 0.8 | 0.2 | 7 | No new lint or type errors introduced. |
| INF-045 | inferred | [7] | containment | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:115 | 0.89 | 0.21 | 7 | The plan's log records, for the pull request text, the notice that after the merge every machine must run `superclaude install --force` before its next supervised launch. |
| INF-046 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:119 | 0.54 | 0.85 | 7 | The names `orca-dev` and `orca.cmd` and any name set in the environment variable `ORCA_CLI_COMMAND` stay unseen by both guards. |
| INF-047 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:155 | 0.5 | 1.0 | 2 | pipeline_hardening_verdict: blocked |
| INF-048 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:156 | 0.5 | 1.0 | 4 | waiver_status: none |

parsed_total=10 parsed_matched=10
union_total=58 union_matched=48
inferred_count=48 invalid_quotes=0
unmapped_union=INF-001,INF-004,INF-010,INF-014,INF-019,INF-032,INF-037,INF-046,INF-047,INF-048
