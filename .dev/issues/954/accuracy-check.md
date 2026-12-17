## Accuracy check for #954

**Verdict:** current

Checked against `origin/integration` at 6edf3355e, and the pull requests merged since the issue was opened (140, list truncated: no).

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "No `superclaude contract` command group exists yet; this is new code." | still true | `src/superclaude/cli/main.py` registers eval, swarm, recommend, init-lite, reflect, issue-watch, issue-pipeline, sweep, asks, review, observe, estimate (lines 559-604); no `contract` group. `git grep 'contract keep'` on origin/integration finds no code. |
| 2 | "git does not ignore it today, so add an ignore rule" (`.dev/run-contracts/`) | still true | `.gitignore` on origin/integration has no `run-contracts` rule. |
| 3 | "The inspected checkout skips absent candidates; add the removed-worktree reason and the checked fallback" | partly changed | `src/superclaude/cli/sweep/probes.py:2001` already defines `WORKTREE_GONE_REASON = "worktree removed: contract gone"` (commit 12e440692, issue 766). It is used only by `_outside_reason` (lines 2004-2012) for a path outside the allowed roots whose worker worktree is gone. `_read_contracts` still treats a candidate that does not exist as `"absent"` and skips it (lines 2030-2040), so the reason is not shown for a removed worktree whose path is inside the root. The fallback by dispatch id does not exist. |
| 4 | "the contract reader looks in the sweep root's `.dev/run-contracts/` by the row's dispatch id" | still true (not built) | No reference to `run-contracts` in `src/`, `tests/` or `docs/` on origin/integration. |
| 5 | `WORKER-CONTRACT.md`: "coordinator opens contracts after `worker_done` ... and removes children after admit/merge" | still true | `src/superclaude/core/WORKER-CONTRACT.md:292`: after admit the coordinator merges, then runs `orca worktree rm`. Line 129: `worker_done` is checked against Task ID and Dispatch ID. No `contract keep --check` gate text yet. |
| 6 | `probes.py` "discovers brief-named candidate paths" (report folder and relative paths) | still true | `probes.py:1240-1264` (`_CONTRACT_PATH_RE`, `_contract_candidates`, `relative_contract_paths`, issue 766). |
| 7 | Sweep modules `models.py`, `classify.py`, `report.py`, `commands.py`, `scope.py` and tests `tests/sweep/test_probes_allowlist.py`, `test_classify.py`, `test_readonly.py`, `test_report.py`; `tests/cli/` exists | still true | Files listed under `src/superclaude/cli/sweep/` on origin/integration; `tests/cli` present. `tests/sweep/test_probes_allowlist.py:2559-2570` tests `WORKTREE_GONE_REASON`. |
| 8 | "Orca's outcome ... not independent proof" (sweep must not finish a row from it alone) | still true | No code change found that finishes a row from Orca's outcome alone; not re-verified line by line. |
| 9 | Measurements (194 of 195 lost, 759 dispatch ids, 12 of 162 worktrees) | Not re-measured | Supplied draft's figures; this check did not re-run them. |
| 10 | Related issue numbers #766, #771, #881, #800, #755, #786, #716, #590, #534, #895, #937, #945, #948 | Not verified | Not checked on GitHub in this pass. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1178 | Sweep latest.json with history and observer integration | `src/superclaude/cli/sweep/commands.py`, `report.py` | Touches sweep output the new kept-copy label must flow through; does not add the feature. |
| #1177 | Stop sends and advances for a changed issue | `src/superclaude/core/WORKER-CONTRACT.md` | Edits the same contract file Step 2 changes; merge-conflict risk only. |
| #1165 | Write standing orders into worker contract | `src/superclaude/core/WORKER-CONTRACT.md` | Same file, text risk only. |
| #1135 | Validate worker contracts in the sweep | `sweep/classify.py`, `models.py`, `probes.py`, `report.py` | Same sweep modules; re-read before implementing Step 3. |
| #1124 | Add coordinator protocol skeleton | `WORKER-CONTRACT.md`, `skills/sc-coordinator-protocol/refs/return-contract.md` | New coordinator protocol files that may need the keep-at-admit rule. |
| #1119 | Read only the project of sweep root | `sweep/commands.py`, `models.py`, `probes.py`, `report.py`, `scope.py` | Changes the sweep root scope that the copy-path trust check ("inside the sweep root") depends on. |
| #1036 | Show settled workers with no contract read as their own group | `sweep/probes.py`, `report.py`, `src/superclaude/commands/sweep.md` | Adjacent: the group of settled workers with no contract is what this issue aims to reduce. |
| #1012 | Post-merge finish rule and worktrees route | `WORKER-CONTRACT.md`, `src/superclaude/commands/worktrees.md` | Removal order text in the same area. |

None of these PRs implements the issue; line numbers and surrounding text in the sweep files and `WORKER-CONTRACT.md` have moved since the draft.

<!-- sc:issue:accuracy-check -->
