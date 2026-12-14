# Issue 795 relevancy: PR window 3 (merged 2026-12-02 plus all open PRs)

Analyst: pr-window-3. Method: /sc:analyze --focus architecture --depth deep --format report. Report-only; no source edit, no GitHub write.

## 1. Slice covered

28 pull requests scanned on 2026-12-02 (title, body, full changed-file list; diff grep for open PRs and for every PR whose files or body touched closeout, the coordinator or the observer).

- Merged on 2026-12-02 (19): 1036, 1039, 1046, 1048, 1052, 1054, 1055, 1056, 1058, 1060, 1063, 1064, 1067, 1068, 1070, 1071, 1072, 1075, 1079.
- Open (9): 951, 952, 953, 1034, 1065, 1069, 1073, 1074, 1076.
- File lists: read in full. PR 1079 (597 files) and PR 1069 (126 files) were read with `gh api .../pulls/N/files --paginate` because the first query capped at 100. No file path in any of the 28 PRs matches `report-entry`, `report_entry`, `orchestrator` (as a CLI path), `milestone`, `dashboard` or `agent-work-report`.
- Keywords searched in bodies and diffs: report entry, `superclaude orchestrator`, `name="orchestrator"`, milestone, observer, dashboard, closeout, coordinator, 795, 716, agent-work-report.

Baseline facts read from `integration` (via `gh api .../contents/...?ref=integration`, 2026-12-02):
- `src/superclaude/cli/main.py:559-600` registers `eval`, `swarm`, `recommend`, `init-lite`, `reflect`, `issue-watch`, `issue-pipeline`, `sweep`, `review`, `observe`, `estimate`; no `orchestrator` group. `src/superclaude/cli/` has no `orchestrator` package.
- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1138` probes `superclaude orchestrator report-entry --help` and prints `why=surface_absent` when it fails (`:1139`); `:1143` calls `superclaude orchestrator report-entry --key "$key" --closed` and maps first word `moved` / `already_closed` / `no_entry` (`:1148-1159`).
- `docs/designs/sc-closeout.md:375` (first-word contract, UNVERIFIED in the design) and `:631` (open question U1) match the lines 795 cites.

## 2. Overlaps found

No PR in this slice duplicates or conflicts with any part of 795 (S02-F19, S04-F33, S07-F8, S08-F11, the `--closed` contract, or the command group). Two are adjacent on the consumer side; the rest are unrelated.

| PR | State | What it did | 795 part touched | Class |
|---|---|---|---|---|
| 1046 | merged | `fix(closeout)`: every settle step, including `entry`, now needs `--pr` and refuses a pull request whose `mergedAt` is empty (`why=not_merged`) before the `superclaude orchestrator report-entry` call (settle.sh on integration `:1107`, `:1121-1133`; new token in `docs/designs/sc-closeout.md`). Test `test_entry_without_the_report_command_is_surface_absent` still expects `surface_absent`. | The `--closed` first-word contract (caller side). It does not build the command; it adds a precondition before the call and confirms `surface_absent` is still the expected result today. | adjacent |
| 1039 | merged | `fix(plugin)`: byte-copy resync of six closeout plugin files (`plugins/superclaude/skills/sc-closeout-protocol/...`) after PR 1029. No `report-entry` line in its diff. | Same caller (`settle.sh` mirror); no behavior change to the entry step. | adjacent (mirror only) |
| 1060 | merged | Records the Orca `run-use` test result; body says "closeout and observer with several Runs" are not tested. | None of 795's parts; mentions closeout and observer only as untested Orca conditions. | unrelated |
| 953 | open (draft) | Test isolation for issue 313; moves observer owner-acceptance tests to `acceptance/observe_owner/` and replaces working-record inputs. No allowlist, `recommend` or `suggested` change in diff. | S04-F33 observer only by name; no entry-field or allowlist change. | unrelated |
| 1065 | open | Coordinator rule WC-18 (peer coordinator read-only question) in `src/superclaude/core/WORKER-CONTRACT.md` and `HOW-WE-WORK.md`. No `report-entry`/milestone line in diff. | Coordinator area, not entries or milestones. | unrelated |
| 1056 | merged | Plan package for issue 725 (same feature as 1065). | none | unrelated |
| 1036 | merged | `feat(sweep)`: groups settled workers with no contract in the sweep report (`src/superclaude/cli/sweep/probes.py`, `report.py`). The sweep report is not the work report. | none | unrelated |
| 1076 | open | RP-14 "closeout record" for issue 1011/549 (review-panel transition doc), a name collision with sc-closeout. No `report-entry` line. | none | unrelated |
| 1071 | merged | Plan for issue 1004; its `closeout-comment.md` artifact is a prose comment, not sc-closeout. | none | unrelated |
| 1079 | merged | Gap coverage of issue 761 (`.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md` plus 596 `.dev/tasks` files). Cites #716 C1/C4 (#782, #785); the gap document has no mention of #795, C14, report entry or milestone (grep on integration copy, no match). | none | unrelated |
| 1048, 1052, 1054, 1055, 1058, 1063, 1064, 1067, 1068, 1070, 1072, 1075 | merged | Review-panel, eval, Orca run-use procedure and diffgate work. No path or diff/body line matched the keywords. | none | unrelated |
| 951, 952, 1034, 1069, 1073, 1074 | open | Adversarial scoring, push guard (952 touches `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, no entry lines), `/sc:issue --create` screening, issue-watch W11 replay (`src/superclaude/cli/issue_watch/*`), reflect panel engine, review cross-caller check. No diff line matched `report-entry`, `superclaude orchestrator`, `name="orchestrator"` or milestone. | none | unrelated |

## 3. Explicit answer: `superclaude orchestrator` group and `report-entry`

- **Does any PR in this slice add a `superclaude orchestrator` command group?** No. None of the 28 PRs adds a file under `src/superclaude/cli/orchestrator*`, and no diff of an open PR adds `name="orchestrator"` or an `add_command` for it. Integration's `main.py:559-600` still has no such group.
- **Does any PR touch `report-entry`?** Only as a caller, never as an implementation. PR 1046 (merged) edits `settle.sh cmd_entry` so the not-merged gate runs before the existing `superclaude orchestrator report-entry --help` probe and `--key <key> --closed` call; PR 1039 (merged) mirrors that file into the plugin copy. Neither creates the command, its entry files, its milestones or its template.

## 4. What remains of 795

From this slice, all of 795 remains unbuilt:
- The `superclaude orchestrator` command group (not on integration, `main.py:559-600`).
- `report-entry`: create at claim, update only at the named milestones (S07-F8, S08-F11), remove/move at close, with the five fields through the template (S04-F33) and session links derived from `session_id` at render time (S02-F19 watch-out).
- The `--closed` first-word contract (`moved`, `already_closed`, `no_entry`, exit 0). Its only consumer, `settle.sh:1138-1159`, is already built and waiting; until the command exists every closeout prints `ENTRY escalated ... why=surface_absent` (`settle.sh:1139`).
- The observer allowlist part of S04-F33: the `observe` group exists (`main.py:596`) but no PR in this slice adds an entry-field allowlist to it.
- All four "Done when" tests (fixture run, five-field entry, chatter write count, `--closed` contract).

795 is still relevant.

## 5. Suggested edits to 795 from this slice

1. Under the `--closed` contract line, add the caller's precondition from PR 1046: closeout calls `report-entry --closed` only after it has confirmed the pull request merged (`settle.sh entry` now takes `--pr` and refuses `not_merged` first). So `report-entry --closed` never needs its own merged check for the closeout path, and the command must accept a call that carries only `--key` and `--closed` (no result files), as `docs/designs/sc-closeout.md:681` (row 2) already says.
2. Add the exact consumer location so the builder can test against it: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1138-1159` on integration (probe with `--help`, call, first-word mapping), plus the existing fake at `tests/skills/test_closeout_protocol.py:396-401`, which a real command should replace or match.
3. Optional: note that the `--help` probe at `settle.sh:1138` is how closeout detects the command, so `superclaude orchestrator report-entry --help` must exit 0 once the group exists.

No edit is needed to drop or narrow any part: nothing in this slice built any of it.

## 6. Codegraph

Codegraph: index_state=fresh, checked_at=2026-12-02T17:03:05Z; degraded: graph:truncated (the `orchestrator` symbol search hit its 20-row limit)

Note: the index is of this Coordinator worktree, not of `integration`. It found `report_entry` only in the test fake `tests/skills/test_closeout_protocol.py:396` (confirmed by Read) and no `orchestrator` CLI group (only `cli/eval/orchestrator.py` and `cli/audit/tool_orchestrator.py`, which are unrelated). Integration facts above come from `gh api` reads of the `integration` branch, not from the graph.
