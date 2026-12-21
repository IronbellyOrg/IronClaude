# Remediation: Troubleshoot Report (relay allowlist treats unrelated sibling folders as the same project)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/troubleshoot/bug-relay-allowlist-still-treats-unrelated-20261220221718/REPORT.md

## Summary

`own_project_keys` in src/superclaude/cli/asks/relay.py (lines 174-199) builds the set of allowed Claude project folders from every directory under `Path(root).parent` instead of from the sweep's project scope, so the set depends on which checkout runs the relay. A scratch reproducer fails 3 of 3: from a main-checkout root a foreign project's ask is kept, from a worktree root the project's own main-checkout ask is dropped, and the two key sets differ. The fix derives the keys from `project_scope(Path(root))` (root, main checkout, worktree folder, plus the real child directories of the worktree folder), adds no import, leaves src/superclaude/cli/sweep/scope.py unchanged, and keeps `_in_project` (keyless `orca:` rows) untouched. The same helper serves `own_project_asks`, `expired_asks` and the `scanned_keys` argument of `store.observe`, so one edit fixes all three. Rows already stored under a foreign key are not migrated and no key filter is added to `_scan`, `send` or `pending_relays`.

## Files

- src/superclaude/cli/asks/relay.py : replace the body of `own_project_keys` (lines 187-199) so the keys come from `project_scope(Path(root))`: the raw `_project_key(root)`, the key of each folder in `scope.folders`, and the key of each real child directory of `scope.worktree_folder` (an `OSError` is skipped); drop the `Path(root).parent` listing; keep the comment that the folder encoding is lossy and keys are compared against real folders, never by prefix; update the docstrings at lines 175-177 and 205-206. `project_scope` is already imported at line 32.
- tests/asks/test_asks.py : rewrite `test_only_the_destination_projects_asks_are_kept` (lines 71-101) with a real `.git` pointer layout (a main checkout with `.git/worktrees/issue-980`, and `root/.git` holding `gitdir: <main>/.git/worktrees/issue-980`) so the sibling worktree ask stays kept; add the new tests listed under Acceptance.

## Acceptance

- REQ-1238001: `own_project_asks` takes its own-project decision from the sweep's project scope, so `own_project_keys` is equal from the main checkout and from a worker worktree of the project, and the worker root keeps the main checkout's ask.
- REQ-1238002: a test shows that, from the main checkout, a worker ask from `<tmp>/worktrees/<Project>/<worker>` is kept and an ask from another project's folder (a sibling folder with its own `.git` directory, and a worker folder under `worktrees/OtherProject`) is dropped.
- REQ-1238003: asks of `orca:` rows with no project key keep their current behaviour (kept with no key; a transcript row with no key stays dropped; with no root only `orca:` rows are kept).
- New tests also cover: a look-alike folder `IronClaude-tools` beside the main checkout and under `worktrees` is dropped; a main checkout with a `.git` directory but no `worktrees/<name>` folder does not raise and yields the scope-folder keys; a root with no `.git` and a root with a malformed `.git` pointer keep only their own key; a stored row under a foreign key stays pending after `relay.check` from the main root with an empty complete scan while an own-key row closes; a symlinked root gives the same keys as its real path; an externally linked worktree keeps its root, main and worktree-folder children keys and none of its folder neighbours.
- Run `uv run pytest tests/asks tests/lifecycle/test_launch_paths.py tests/sweep/test_relay_contract.py tests/sweep/test_scope.py tests/engine/test_import_boundaries.py -q` and the repository's own test and lint commands from the Makefile (`make test`, `make lint`); they pass, and the only existing test whose outcome changes is the rewritten one.
- The change is limited to the files listed under Files.
- No new lint or type errors introduced.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/troubleshoot/bug-relay-allowlist-still-treats-unrelated-20261220221718/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/troubleshoot/bug-relay-allowlist-still-treats-unrelated-20261220221718/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/troubleshoot/bug-relay-allowlist-still-treats-unrelated-20261220221718/tier1-hypothesis.md
- Tier 2 cards: tier2-root-cause-analyst-hypothesis.md, tier2-quality-engineer-hypothesis.md (full test impact map and ten edge cases), tier2-system-architect-hypothesis.md in the same directory
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/troubleshoot/bug-relay-allowlist-still-treats-unrelated-20261220221718/impact/impact.md (own_project_keys: 3 production dependents; own_project_asks: 2 production dependents; index stale, leads only)
- Scratch reproducer (not a project test): /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/troubleshoot/bug-relay-allowlist-still-treats-unrelated-20261220221718/repro_1238.py
- Issue summary: /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/issues/1238/issue-summary.md

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure, spec section 5.4 L411.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261220-223431 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261220-223431/)
- Review report: .dev/reflect/pre-remediationSourc-20261220223628/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
