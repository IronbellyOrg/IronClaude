## Accuracy check for #706

**Verdict:** current

Checked against `origin/master` at e20e8cce6 (fetched), the working tree of this checkout, and the pull requests merged since the issue was opened (200, list truncated: yes). The issue body was already corrected on 2026-12-03 and still matches the code. One small drift: the issue cites WC-11 at line 49 of the worker contract, and the rule text is now at line 47 (the bare WC-11 mentions are at lines 24, 42, 47, 94, 98, 117). This does not change the verdict.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "its JSON is still `schema_version` 1 (`src/superclaude/cli/sweep/models.py`, `JSON_SCHEMA_VERSION = 1`)" | still true | `src/superclaude/cli/sweep/models.py:18`; used at `src/superclaude/cli/sweep/report.py:621`. PR #1119 touched models.py and did not bump it. |
| 2 | "no use of the sweep report as a source" (observer code) | still true | Grep for `sweep` and `schema_version` under `src/superclaude/cli/observe/` finds no match. |
| 3 | "no per-session summary, no issue or pull request links, no named steps, no way to open a session" | still true | No observer file was changed by any PR in scout.md; the changed-file lists contain only `cli/sweep/` and docs. |
| 4 | "the synthetic fixtures include 80 rows over 8 Runs (`base`) and the `make_rows` test helper builds 50, 80 and 100 rows over 5, 8 and 10 Runs (`tests/observe/test_fixtures.py`)" | still true | `tests/observe/test_fixtures.py:157` (base fixture), `:289-292` (`make_rows(50, 5)`, pairs (50,10), (100,8), (80,5)). |
| 5 | "Fixtures already exist for uneven ownership, shared-unmapped, historical, duplicate-out-of-order, missing-fields and source-loss (`src/superclaude/cli/observe/fixtures/`)" | still true | `uneven.json`, `shared-unmapped.json`, `historical.json`, `duplicate-out-of-order.json`, `missing-fields.json`, `source-loss.json` all present. |
| 6 | "The sweep has changed since this issue was written (Run ledger in #907, finished-worker classification in #937, contract path fixes in #945 and #948, settled-worker group in #1036)" | still true | PRs #937, #945, #948, #1036 touch `cli/sweep/{classify,models,probes,report}.py` per scout.md. Newer PRs #1117 (`sweep/asks.py`) and #1119 (sweep project scope: commands, models, probes, report, scope; WORKER-CONTRACT.md; orchestrator-mode.md) are not named in the issue; they add to the "recheck which dimensions are still missing" step. |
| 7 | "`docs/user-guide/orchestrator-mode.md` (child-worktree bullet) still lacks the parallel-experiment case, which rule WC-11 ... (line 49) already states" | still true, line number drifted | The bullet at `docs/user-guide/orchestrator-mode.md:24` names only `/sc:implement`, other writers and local commits. `src/superclaude/core/WORKER-CONTRACT.md:47` holds the "experiment" wording (line 49 is no longer the rule). PR #1119 changed both files and did not add the case. |
| 8 | "`docs/user-guide/observer.md` (line 47) still says a frozen worker carries the frozen marker" | still true | `docs/user-guide/observer.md:47`. Code: `FROZEN_MARKER` is "fixture mode only" at `src/superclaude/cli/observe/view.py:126`. |
| 9 | "the `e` key row (line 103) and Files table (line 123) do not say that two exports in the same second overwrite each other (`record_path()` and `write_atomic()`)" | still true | `docs/user-guide/observer.md:103` and `:123`; `src/superclaude/cli/observe/export.py:247-250` builds the name from `view.meta.generated_at` and `:257-274` uses `os.replace`. |
| 10 | "no commit under `src/superclaude/cli/observe/` or `tests/observe/` has added any of items 2 to 6 since" | still true | None of the PRs or commits selected in scout.md touches `cli/observe/` or `tests/observe/`. The full lists were not re-read in full; the lists are truncated at 200 PRs. |
| 11 | "#718 ... was closed as not planned on 2026-12-02"; "#727", "#726" ruling of 2026-11-22 | not checked here | These are GitHub state claims outside the code; they were not read in this check. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1119 | Sweep project scope | `src/superclaude/cli/sweep/{commands,models,probes,report,scope}.py`; `src/superclaude/core/WORKER-CONTRACT.md`; `docs/user-guide/orchestrator-mode.md` | Changes the sweep output that item 1 must recheck; moved WC-11 text (line 49 to 47); did not fix the guide bullet. |
| #1117 | Ask marker settlement | `src/superclaude/cli/sweep/asks.py` | Sweep data source for item 1 changed; no observer effect. |
| #1036 | Settled worker group | `src/superclaude/cli/sweep/{probes,report}.py` | Already named in the issue; sweep now shows settled workers, which the observer lists as "no source: settled". |
| #948 | Contract paths and removed worktrees | `src/superclaude/cli/sweep/{models,probes}.py` | Already named in the issue; item 1 recheck. |
| #945 | Relative contract paths | `src/superclaude/cli/sweep/{classify,models,probes}.py` | Already named in the issue; item 1 recheck. |
| #937 | Finished workers and large Runs | `src/superclaude/cli/sweep/{classify,probes,report}.py` | Already named in the issue; item 1 recheck. |
| #708 | Observer and orchestrator guides | `docs/user-guide/observer.md`; `docs/user-guide/orchestrator-mode.md` | Source of the three guide fixes; they remain open. |

<!-- sc:issue:accuracy-check -->
