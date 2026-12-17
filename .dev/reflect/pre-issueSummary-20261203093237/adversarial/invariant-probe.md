# Invariant probe (Round 2.5)

Code is `scripts/worktree_cleanup.py` (cited as `:N`). Plan is `TASK-WF-issueSummary-20261203-092429.md` (cited as `plan:N`). Nothing was run. Git's behavior is taken from its documentation.

| ID | Category | Assumption | Status | Severity | Evidence |
|---|---|---|---|---|---|
| INV-001 | sufficiency_challenge | A save under a reason always writes the patch and bundle. | UNADDRESSED | HIGH | The early return at :2348-2361 sends back an older folder when `.dev` files are already held. `_folder_digests` (:2148-2162) reads only `files/` and the archive, so the patch is never counted. Running `archive --as` and then `retire --as` reaches this return. The result has no patch digest, so the restore guard has nothing to compare. D1 cites only :2304 and :2495. |
| INV-002 | state_variables | `--not --remotes` means "pushed". | UNADDRESSED | HIGH | The script never fetches the source repo: the only fetch it may run is in the evidence clone (:408-413). A stale remote-tracking ref for a branch deleted on GitHub counts as pushed, so nothing is bundled. `git branch -d` (:2642) can still delete the branch, because it counts as merged into that stale upstream. After that, the only copy is the stale ref. |
| INV-003 | interaction_effects | Making `pr` optional only touches `folder_name` and `_manifest`. | UNADDRESSED | MEDIUM | The commit subject reads `pr.merged_at` and `pr.number` (:2415-2417). The resulting AttributeError is not caught (:2982, :3154). `_publish_pending_commits` requires the `archive(` prefix (:2246). D9 cites only :2100-2113. |
| INV-004 | guard_conditions | A keep at rule 3 under a reason is a verdict. | UNADDRESSED | MEDIUM | `decide` marks any rule-3 keep as unread when `i.after` is None (:1812-1816). `after` is set only for a merged pull request (:2868-2870), so under a reason a kept worktree becomes "failed" with exit 69. |
| INV-005 | guard_conditions | The new git verbs fit `Runner._check_git`. | UNADDRESSED | MEDIUM | Read shapes have no working-folder rule (:345-350); only the evidence verbs pin it (:408). A bundle made with `--not --remotes` lists prerequisite commits, so `bundle verify` must run in the worktree. Runner knows `evidence_dir` but not the partial folder. `restore` needs the realpath key that `_check_xargs` uses (:514-516) and `GIT_LITERAL_PATHSPECS`, which is set only for xargs (:563-564). |
| INV-006 | collection_boundaries | The restore list is separate from the clean list. | UNADDRESSED | LOW | Both lists use the one `saved_paths` set (:260, :516). Registering tracked paths widens what `git clean` accepts. |
| INV-007 | collection_boundaries | The patch and bundle pass the evidence push. | UNADDRESSED | MEDIUM | The archive is split at 85 MiB (:64, :2083) to stay under GitHub's file size limit. The patch and bundle are not split, so a large bundle is refused and the worktree is never retired. |
| INV-008 | state_variables | Task 2's command-line test fits `processes_inside`. | UNADDRESSED | MEDIUM | `processes_inside(scan, path)` takes no `proc_root` (:1201). It is reached from the pure `decide` through `_rule6` (:1762). `ProcScan.unreadable` holds only (pid, command) (plan:44), so the command line is read later, at rule time, from the real `/proc`. Tests would therefore read real processes. |
| INV-009 | count_divergence | Every `ignored_dev` path is saved. | UNADDRESSED | LOW | Task 1 files `.superclaude/**/__pycache__` under `ignored_dev`, because that check runs before the build-name check (:973-975). The archive filters these files out (:2302), so they are not in the digests and step 4 does not clear them (:2588-2593). `git worktree remove` then deletes them without asking. Losing bytecode is harmless, but `node_modules` and `.venv` under `.superclaude` are saved, which bloats the copy. |
| INV-010 | guard_conditions | `git worktree remove` without `--force` succeeds after the restore. | ADDRESSED | LOW | Rule 5 still keeps untracked files outside `.dev` (plan:77). A file that appears after the save is caught by the state compare in step 3 (:2547-2549). Ignored files do not block the removal. |
| INV-011 | interaction_effects | A failed removal leaves the work in place. | UNADDRESSED | MEDIUM | The restore runs before steps 4 and 5. If step 5 refuses (:2610-2614), for example for D12's renamed path, the edits are already gone and nothing rolls back. Recovery depends on a patch that is not yet checked with `git apply --check`. What `orca worktree rm` does to a dirty worktree is still unproven (`.dev/brainstorms/20261120-pr686-unify/debates/Q02/VERDICT.md:71`). |
| INV-012 | sufficiency_challenge | `--as abandoned` can reach a removal. | UNADDRESSED | MEDIUM (decision) | Issue numbers are taken from the branch and folder names (:1511-1514). Branches are named `issue-<N>`, and rule 4 keeps any open issue (:1723-1727, plan:21). An abandoned attempt whose issue is still open is therefore always kept. |

## Summary

- 12 assumptions checked: 1 ADDRESSED, 11 UNADDRESSED.
- By severity: 2 HIGH (INV-001, INV-002), 7 MEDIUM, 3 LOW.
- Sufficiency is refuted. Applying the consensus fixes does not make `retire --as <label> --apply` safe and working:
  - INV-001 skips the patch on the archive-then-retire path.
  - INV-002 lets a stale ref decide which commits count as pushed.
  - INV-004 turns rule-3 keeps into exit 69.
  - INV-012 blocks the common abandoned case.
- Each of these needs its own plan line.
