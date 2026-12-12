# Remediation: Troubleshoot Report (no tab-map entry is written for new Orca sessions)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-no-tab-map-root-cause-remediate-20261211012927/REPORT.md

## Summary

New Orca sessions are no longer entered in the tab map because the writer, ccsession --orca-tab-session (function orca_tab_session), takes longer than the 5 second limit its hooks run under, so it is killed before it writes the file. Claude Code's own record shows the hooks timing out at 5.0 seconds. The writer takes 5.9 to 6.6 seconds on a copy of the real 1126-entry map, and the time grows roughly in proportion to the number of entries. The writer scans every existing tab file before it writes its own: each file costs a head process plus a glob over all project folders (session_saved), and the own-entry write comes last (ccsession lines 764 to 772 in src/superclaude/skills/ccsession-tag/ccsession).

## Files

- src/superclaude/skills/ccsession-tag/ccsession: change only the function orca_tab_session. Write the own entry first, under the lock, before any scan. Replace the per-file duplicate check with one grep -lxF -- "$session" over the tab files and remove the hits other than the own file. Move the dead-session prune to a separate step that runs at most once per N minutes (a stamp file in the tabs folder, checked with find -mmin) and is one pass: list transcript ids with one ls, list entry ids with one head -q -n1, compare with sort and comm. Keep the tab file format (session id, launch folder, terminal handle) unchanged. Do not change session_saved or orca_tab_reopen.
- tests/unit/test_ccsession_tag.py: add regression tests next to test_orca_tab_record_follows_the_launch_folder_and_worktree (around line 2739), using the helpers that file already has.

## Acceptance

- With a generated tab map of 1500 entries and 700 project folders, ccsession --orca-tab-session finishes well inside the 5 second hook limit and the own tab file exists.
- A run that is stopped after it took the lock still leaves the own entry, because the own entry is written before any scan.
- A tab file on another pane that holds the same session id is removed; a dead entry (its session has no transcript) is removed by the prune; the prune does not run again while its stamp file is fresh.
- Existing ccsession tests still pass (uv run pytest tests/unit/test_ccsession_tag.py).
- The change is limited to the files listed under Files
- No new lint or type errors introduced
- The repo copy of the skill is the source of truth: after editing, make sync-dev and make verify-sync agree, and nothing under .claude/ is staged.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-no-tab-map-root-cause-remediate-20261211012927/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-no-tab-map-root-cause-remediate-20261211012927/audit.log
- Observation (captured measurements): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-no-tab-map-root-cause-remediate-20261211012927/tier1-observation.md
- Impact report (Grep only, the graph does not index bash): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-no-tab-map-root-cause-remediate-20261211012927/impact/impact.md
- Hypothesis card (chosen): none (Tier 1 inline; see REPORT.md Grounding Gaps)

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261211-014553 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261211-014553/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reflect/pre-remediationSourc-20261211014731/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
