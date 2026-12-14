## Accuracy check for #698

**Verdict:** out_of_date

Checked against `origin/master` at e20e8cce6, and the pull requests merged since the issue was opened (102, list truncated: no).

The two problems the issue describes still exist. The out-of-date parts are line numbers, the guard's match list, and the statement that the guard only blocks `release-worker` and `adopt-` words.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "`launch-level-guard.sh` lines 441 to 444" read the command text for `release-worker`, `issue-pipeline ... adopt-` | changed (lines moved, match list wider) | `src/superclaude/hooks/scripts/launch-level-guard.sh:455` now also matches `release_worker`, `issue-pipeline*record-*`, `issue_pipeline*release*`, `issue_pipeline*approval_record*`, and `complete` forms (`issue-pipeline complete`, `issue_pipeline.complete`, `issue_pipeline/complete.py`, `import ... complete`, `complete.run`). Commits 2ea524514 and 471f10511; PRs #700, #851, #856. |
| 2 | A worker can build the call from pieces (`"re" + "lease-worker"`) or import the Click group and call `issue_pipeline_group.main([...])`, so the text never appears | still true | Guard comment at lines 448-454 says "Best effort, not a control ... Not matched: names built from strings (getattr, importlib with a split name)". The new `*issue_pipeline*release*` pattern needs the words `issue_pipeline` and `release` in the text, so a split-string or `issue_pipeline_group.main(["release-worker", ...])` built from pieces is still not caught in every form. Not exercised (read-only). |
| 3 | `release-worker` creates `sessions/<session_id>.ok` (`release.py` lines 38 to 66) | still true | `src/superclaude/cli/issue_pipeline/release.py:38` (`release`), `:59` writes `sessions/<session_id>.ok`. |
| 4 | The command does not check that an approval exists (`cli.py` lines 200 to 214) | still true (lines moved) | `src/superclaude/cli/issue_pipeline/cli.py:201-215`: `release_worker_command` calls `release.release(session_id, store)` only; the docstring says "after its plan approval is recorded" but nothing enforces it. |
| 5 | The worker holds the same GitHub login as the owner (`issue-pipeline-fu1.md` line 32) | still true (line moved) | `docs/designs/issue-pipeline-fu1.md` section 4 "Risk stated once (Decision 4, accepted)", near line 32. PRs #735 and #754 edited this file but kept the statement. |
| 6 | `_is_allowed_actor` (`stage_predicates.py` lines 130 to 137) accepts an assignee login OR an approvers-file account id | still true | `src/superclaude/cli/issue_pipeline/stage_predicates.py:130-138`, unchanged. Call sites now at lines 180 and 208-209 (same as the issue). |
| 7 | `assignee_is_host_login` (line 300) is only reported (`cli.py` line 322), never enforced | still true (cli line moved) | `stage_predicates.py:300` sets it; `cli.py:371` reports it in the output. No enforcement found. |
| 8 | The watcher is switched off (`enabled: false`) | not re-verified | PR #851 "Open issue watcher ship gate after launch-level observations" and #856 changed watcher and guard files; the current deployed state needs the coordinator's check. |
| 9 | Both distributed hook copies carry the guard | still true | `plugins/superclaude/hooks/scripts/launch-level-guard.sh` and the `src/` copy are identical (`diff -q` printed nothing). |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #700 | Restore issue pipeline after rollback | `src/superclaude/cli/issue_pipeline/`, both guard copies, tests | Restored the code the issue talks about; the findings apply to it. |
| #735 | One coordinator per project, not per host | `docs/designs/issue-pipeline-fu1.md`, worker contract, tests | Docs shifted; the same-login risk statement stays. |
| #754 | Drop person-opened from coordinator descriptions | `docs/designs/issue-pipeline-fu1.md` and two docs | Wording only. |
| #851 | Open issue watcher ship gate after launch-level observations | both guard copies, tests, watcher and protocol files | Guard text changed (new `complete` patterns, comment calls it "best effort, not a control"); core bypass remains. |
| #856 | Release: ship gate and launch-level observations | both guard copies | Release merge of the same guard change. |
| (commit 2ea524514) | issue-pipeline brief, cli, complete, reads, stage_predicates, worker-brief | `src/superclaude/cli/issue_pipeline/` | Adds `complete.py` (guarded by the new pattern); `stage_predicates.py` has a 4-line change that leaves `_is_allowed_actor` unchanged. |

<!-- sc:issue:accuracy-check -->
