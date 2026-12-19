# Analysis for #718: report views (deep, read-only)

Scope: the paths the issue touches that exist on `origin/integration` (6cc2e8291) today. Tools: Grep, Read and Bash `ls`; codegraph and auggie were not called, so results come from text search only.

## What exists today

| Area | Finding |
|---|---|
| Report skill (`agent-work-report`) | Absent from `src/superclaude/skills/`. Removed by PR #700. Archive tag `archive/pr-684-agent-work-report` exists on origin. Only `.dev/tasks/to-do/TASK-TECHREF-observer-sweep-dashboard-20261120-040203/` research text mentions it. |
| `report-entry` command | Does not exist. `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1037` checks `superclaude orchestrator report-entry --help` and escalates `why=surface_absent`. `refs/settle.md:99` (U1) says the first-word contract (`moved`, `already_closed`, `no_entry`) is written nowhere. `SKILL.md:21` names it as the way a work report entry is settled. |
| Daily pipeline, `exclude.py`, page server | Not in `src/`. Described only in `.dev/brainstorms/20261120-pr686-unify/techref/OBSERVER-SWEEP-DASHBOARD-TECHNICAL-REFERENCE.md` (lines 799, 809, 823). |
| Observer / dashboard | Live code in `src/superclaude/cli/observe/` (adapter, collector, commands) from the #409 line of PRs (#503, #514, #577, #586, #592, #598, #708). Owner rules: question text stays on screen only (#598). This is the place a D2 display of links would sit, but #409 and #706 own it. |
| Coordinator entry writer (C14, C8 of #716) | Not built. SPEC.md:65 calls the coordinator design text. D2 should display that one record. |

## Item by item

| Item | Status | Blocker | Smallest next step when un-parked |
|---|---|---|---|
| D1 daily run skips issues that have an entry | Held by owner (2026-11-22) | Skill not restored (#720); safety fix #719; entry writer from #716 C14 | After the restore, add the three tests in the issue text against the restored `exclude.py`. Do not retire the daily report without a separate owner decision (it is the re-listing surface for a waiting owner go, OA-25a). |
| D2 entry shows assignee, coordinator and worker links | Held by owner | Same, plus #716 C14/C8 | Render one record; test a live and a dead worker. Re-check that the supported Orca link form is `orca://session/<id>` before claiming click-to-open. |
| D3 where report state lives | Not pursued (owner 2026-11-22) | Owner decision, not code | None. FR-46 (SPEC.md:257) still requires dropping `"person": "clayphi"` and a per-user state path if the skill returns. |
| D4 IronFlow copy kept in step | Not pursued | External repo, never read; owner go and the no-upstream rule | None. |

## Risks

1. Security: the archived page server serves the whole state folder (settings with ClickUp ids, action log). It is only reachable by a restore, so #719 is a merge gate of #720, not of this issue.
2. Duplicate writers: building D2 before #716 C14 would create a second entry format.
3. Documentation drift: line numbers cited in the issue for the techref (for example line 891) have moved; re-read before quoting.
4. Decision drift: #720 asks for D3/D4 answers, the later owner comment on #718 says not pursued. The later comment wins.

## Not checked

The IronFlow copy; the archive tag's file contents (not checked out); DECISIONS.md decision count (42 vs 43); tracked-versus-local status of `.dev/implement/reference-our-research-a-3463b8ef/sections/`.
