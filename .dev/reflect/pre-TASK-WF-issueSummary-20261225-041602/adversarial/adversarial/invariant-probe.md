# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | interaction_effects | The agreed repair for ignored secret files (pack tracked files only, or scan for secrets first) fits the rule that packing removes the originals. | UNADDRESSED | HIGH | Plan line 73 removes originals, line 128 requires packed items gone from the working tree, and line 123 runs `git add -A`. Ignored files in a packed item are then either deleted unarchived (git history cannot restore them) or left behind, failing line 128; a scan hit has no stated outcome, because the skip list (lines 73, 80) covers only paths tests or hooks read. |
| INV-002 | state_variables | "Append to, or refuse, an existing period archive" is a complete repair for a second packing run. | UNADDRESSED | MEDIUM | Refusing leaves later items of that period never packed. Appending needs rules lines 73-82 lack: index append, a new 100 MB split check, and a crash between read-back and removal that leaves an archive plus originals. Period assignment rests on the undefined finish date (F12, graded Medium). |
| INV-003 | guard_conditions | Narrowing F2 to stashes is safe because the "clean" definition covers commits on no branch. | UNADDRESSED | HIGH | The pattern the advocate cited, `HEAD --not --remotes` (`worktree_cleanup.py:383, 394-395`, bundle at 412), sees only commits reachable from the current commit. A commit on another local branch, or left behind when the checkout moves back to the recorded commit, is missed by both check and bundle. The test at plan line 159 passes anyway. Line 417 already uses `--all --reflog` for nested repositories. Git behaviour unrun. |
| INV-004 | state_variables | The `.dev` state read once still holds at removal, and the two-step removal cannot stop halfway. | UNADDRESSED | MEDIUM | Plan line 152 specifies one read for rules, save and removal. Line 154 removes the `.dev` checkout first, then the worktree unforced. Lines 159-163 hold no re-read before removal and no case where the worktree removal fails after `.dev` is gone. The F5 repair adds an observation, not this ordering. |
| INV-005 | sufficiency_challenge | The move's preflight lists cover every unsaved `.dev` state in existing checkouts. | UNADDRESSED | HIGH | Plan line 264 lists untracked and ignored files and open branches' commits. Staged-but-uncommitted and modified tracked `.dev` files are in neither list (searched lines 262-276), yet line 26 makes staged, uncommitted `.dev/tasks` the normal state of every worktree. Task 7's merge case (line 139) covers only a committed change. F9 and F15 (Medium) do not cover this. |
| INV-006 | sufficiency_challenge | Task 5's ignore and size guarantees for archives still hold after the move. | UNADDRESSED | MEDIUM | The re-include rule and hook exclusion (line 104) live in this repository's files. After Task 15, archives are governed by the template ignore rules (lines 185, 191), whose content nothing checks (F14), in a folder never named (F12). If the template ignores `*.zip`, a later pack commits deletions without the archive; line 274 checks only the seven old archives. |
| INV-007 | guard_conditions | Fixing included config files (F7) closes the sweep's program-start hole. | UNADDRESSED | MEDIUM | Plan line 198 gives the new `.dev` read only the prefix `git --no-optional-locks -C <path> -c core.fsmonitor=false`, without `--ignore-submodules=all`. A submodule nested inside `.dev` has its own config, which the inspection never reads; `probes.py:105-117` and `1674-1680` say that flag is what closes this. Line 203 pins only index 0. |
| INV-008 | collection_boundaries | Every selection splits into parts of at most 100 MB, and every run selects something. | UNADDRESSED | MEDIUM | Lines 73, 81 and 113 split a period into parts but give no rule for one item over the limit, so line 113 cannot hold. Task 6 (lines 128-129) requires an archive and fewer files, with no rule when the recorded packing age selects nothing. |
| INV-009 | count_divergence | The merged review's counts match the consensus. | UNADDRESSED | LOW | Seven `.tgz` files exist (2026-W44 to W50) and `*.zip` is at `.gitignore:150`, as the plan says. But Variant 1's findings block (lines 67-68) still marks F8 and F9 blocking, and F2's claim (line 61) names detached-HEAD commits, so a merge reads nine blocking findings, not six or seven. `diff-analysis.md` line 9 counts one shared assumption, line 70 two. |

## Summary

- **Total findings**: 9
- **ADDRESSED**: 0
- **UNADDRESSED**: 9
  - HIGH: 3
  - MEDIUM: 5
  - LOW: 1

## Notes

- The fault-finder ran no git behaviour test and did not open `round-1.md`, `variant-2-original.md` or `remediate.py` (its own closing line); its git claims come from knowledge of git.
- Orchestrator check of INV-005: plan line 264 lists untracked and ignored files and open branches' commits, and names no modified or staged tracked file; plan line 26 keeps `.dev/tasks/` staged. The observation holds on those lines.
- Orchestrator check of INV-007: plan line 198 gives the new read the prefix `git --no-optional-locks -C <path> -c core.fsmonitor=false` and keeps `--ignore-submodules=all` only on the existing call. The observation holds on that line.
- INV-009 (counts): the merged card regrades F8 and F9 as not blocking and keeps F2 at full scope because of INV-003, so its counts differ from Variant 1's findings block on purpose.
