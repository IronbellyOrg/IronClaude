# HC2 Contract Ledger

Status: **PASS** for the inventory discoverable from this host and this repo (every live consumer found is classified; the sibling sweep is done). Limits are in the last section.

Contract token: `terminal-is-the-project-coordinator` (how a component decides that a Claude terminal, a Run or a session is "the project's coordinator").

Discovery: Grep for `COORD-|ORCH-|discover_project_run|project_run_from_reply|_names_project|OBJECTIVE_PREFIX` over `src/superclaude/*.py` (21 hits, read in this run); `codegraph_callers` (index fresh, pending-resolution warning, so graph rows are leads) for `project_run_from_reply` (10 callers) and `discover_project_run` (4 callers); a Read of `/usr/local/bin/coordinator-ensure` (164 lines); `Grep` of the tab-record writer and reader in ccsession; semantic search (Augment, one query) for Run binding code.

| contract_token | role | component_path | discovery_method | classification | unreachability_proof |
|---|---|---|---|---|---|
| terminal-is-the-project-coordinator | consumer | /usr/local/bin/coordinator-ensure:65 `live_sessions` (counts every connected Claude terminal of the worktree; no title or kind filter) | exact Read | classified | n/a |
| terminal-is-the-project-coordinator | evaluator | /usr/local/bin/coordinator-ensure:71-77 (other-coordinator title test, `contains` and case-sensitive on `ORCH-<name>` / `COORD-<name>`; live title is `COORD-Ironclaude-2`) | exact Read | classified | n/a |
| terminal-is-the-project-coordinator | consumer | /usr/local/bin/coordinator-ensure:113 (branch must equal `refs/heads/Coordinator`; early `return 0` skips the session part when Orca renamed the branch) | exact Read | classified | n/a |
| terminal-is-the-project-coordinator | producer | /usr/local/bin/coordinator-ensure:155 (`orca agent launch`) and :102 (`orca worktree create`) | exact Read, producers.md | classified | n/a |
| terminal-is-the-project-coordinator | producer | src/superclaude/cli/asks/net.py:44 (`--fresh-session` automation in the Coordinator worktree; disabled here) | Grep | classified | n/a |
| terminal-is-the-project-coordinator | transformer/producer | src/superclaude/skills/ccsession-tag/ccsession:791 (tab record writer: session id, folder, terminal handle) | Grep + Read | classified | n/a |
| terminal-is-the-project-coordinator | consumer | src/superclaude/skills/ccsession-tag/ccsession:813-839 `orca_tab_reopen` and ccsession-orca:164-190 (reopen only a plain relaunch of a known tab) | Read | classified | n/a |
| terminal-is-the-project-coordinator | evaluator | src/superclaude/cli/asks/relay.py:231-241 `_names_project` (Run objective prefix `COORD-<name>`, boundary anchored, case-sensitive) | Read | classified | n/a |
| terminal-is-the-project-coordinator | consumer | src/superclaude/cli/asks/relay.py:244-267 `discover_project_run`, and its caller src/superclaude/cli/asks/commands.py:51 `_resolve_run` | Read, codegraph_callers | classified | n/a |
| terminal-is-the-project-coordinator | consumer | src/superclaude/cli/coord_watch/target.py:66 `find_coordinator_run` (calls `project_run_from_reply`) | codegraph_callers, Grep | classified | n/a |
| terminal-is-the-project-coordinator | consumer | src/superclaude/cli/sweep/ledger.py:75-83 (links a worktree to a Run only through a worker's `resource.worktreeId`) | Augment search, Read by the system-architect worker | classified | n/a |
| terminal-is-the-project-coordinator | evaluator (planned) | the new verb: title or prompt check before recording (CH-07), and the `create` guard (CH-01) | refactor-plan.md | classified (to be built; must reuse one rule, see sweep) | n/a |
| terminal-is-the-project-coordinator | consumer | `/home/coder/workspaces/Coder` template copy `templates/VSCode-AIDev02/image/bin/coordinator-ensure`: same sha256 prefix as the installed script (tier1-observation O3) | sibling scan by hash | classified (identical to the installed script) | n/a |

## Sibling and duplicate-evaluator sweep
Three evaluators decide "is this the coordinator" with different rules: the script's title test (`contains`, case-sensitive, terminals), `relay._names_project` (prefix with boundary, case-sensitive, Run objectives) and the verb's planned check. Sibling pipelines that use the answer: the script's per-project loop (:159-163), the ask relay (`asks/commands.py:51`), the change watcher (`coord_watch/target.py:66`), and the sweep ledger. The plan must give the verb one named rule (documented in the verb) and a test that the live title `COORD-Ironclaude-2` is handled the same way by the verb and by the script's old test (the old test did not match it).

## Limits (stated)
The Coder repo was not read apart from the template-copy hash; the Coder test file with the fake Orca was not read (it is a test, not a live consumer). Two Coder tests named in the earlier run's doc-context.md (test-82) cannot be enumerated from here. Graph rows are leads (pending-resolution warning), so the codegraph caller lists may be short; the Grep list above is the floor.
