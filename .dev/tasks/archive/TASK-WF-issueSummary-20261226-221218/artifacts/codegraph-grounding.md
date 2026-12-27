# Codegraph grounding for TASK-WF-issueSummary-20261226-221218

## Run state

- index_state: fresh
- checked_at: 2026-12-26 (one readiness check for this run, through the MCP status tool)
- access: mcp
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-775
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-775
- cli_version: 1.6.2 (equals the pin)
- graph tokens: none
- Note: the lookups of this run were confirmed with Grep and Read at commit f27d78e63 (branch `ironbelly/issue-775`, 291 commits behind `origin/integration` on 2026-12-26; in the watcher only `launch.py` and one line of `docs/designs/issue-watcher.md` differ). Line numbers are leads; the symbol names decide.

## Resolved symbols

| Symbol | File and line | What it is |
|---|---|---|
| `once_command` | `src/superclaude/cli/issue_watch/cli.py:133-157` | runs one cycle, prints `cycle:` and `exit:`, exits with the cycle's code |
| `_EXIT_CRASH` | `src/superclaude/cli/issue_watch/cli.py:39` | exit code 1 for an exception out of the cycle |
| `build_deps` | `src/superclaude/cli/issue_watch/cli.py:66` | builds the cycle's dependencies from the config |
| `CycleResult` | `src/superclaude/cli/issue_watch/cycle.py:915-927` | frozen result of one cycle |
| `_examine` | `src/superclaude/cli/issue_watch/cycle.py:1687` | per-candidate checks; the cancel rule is the `predicates.unchanged_since` call at `:1745-1752` followed by `raise _Skip(why)` |
| `run_cycle` | `src/superclaude/cli/issue_watch/cycle.py:2339` | entry point of the cycle |
| `Deadline` | `src/superclaude/cli/issue_watch/cycle.py:868` | the 240 s limit of one run |
| `GH_TIMEOUT_S` | `src/superclaude/cli/issue_watch/cycle.py:37` | 20 s per GitHub call |
| `_rate_stop` | `src/superclaude/cli/issue_watch/cycle.py:1189` | records the hour's wait after a rate limit |
| `PROMPTS_FILE`, `read_prompts`, `_remember_prompt` | `src/superclaude/cli/issue_watch/cycle.py:2395`, `:2403`, `:2414` | the existing small JSON file beside `dispatch.json` (mode 0600, temporary file then rename); the pattern the new notes file copies |
| `ADVANCE_MARKER_PREFIX` | `src/superclaude/cli/issue_watch/predicates.py:17` | style of a hidden marker comment |
| `ApprovalResult.approval_event_id` | `src/superclaude/cli/issue_watch/predicates.py:198-204` | numeric id of the approval event |
| `unchanged_since` | `src/superclaude/cli/issue_watch/predicates.py` | the cancel rule (unchanged by this plan) |
| `argv_comments` | `src/superclaude/cli/issue_watch/github.py:336` | argument list of a comments read |
| `CallBudget` | `src/superclaude/cli/issue_watch/github.py:698` | call budget of typed reads |
| `advance_marker_comments` | `src/superclaude/cli/issue_watch/github.py:1485` | paged marker read the notice read copies |
| `approval_events` | `src/superclaude/cli/issue_watch/github.py:1565` | read of the `Approved` field events |
| `StoreDoc.next_permitted_at` | `src/superclaude/cli/issue_watch/record.py:121-126` | the stored wait after a rate limit |
| `FileStore.load`, `FileStore.disabled` | `src/superclaude/cli/issue_watch/record.py:501`, `:574` | store read and the off switch |
| `set_next_permitted` | `src/superclaude/cli/issue_watch/record.py:1269` | sets the stored wait |
| `REASON_TABLE` | `src/superclaude/cli/issue_watch/audit.py:28` | closed reasons; `edited_after_approval` at `:74`; "warning" rows at `:121-127` |
| `stderr_fallback` | `src/superclaude/cli/issue_watch/audit.py:694` | crash record of the cycle (not to be copied for the step) |
| `REPORT_WORDS` | `src/superclaude/cli/issue_pipeline/discover.py:48-56` | closed words of a `report` row (seven today) |
| `claims`, `build`, `_report_key` | `src/superclaude/cli/issue_pipeline/discover.py:274`, `:443`, `:439` | the listing the coordinator reads at each wake |
| `pending_list_command` | `src/superclaude/cli/issue_pipeline/cli.py:1059-1123` | prints the listing as one JSON line |
| `RULES` | `tests/issue_watch/test_module_boundaries.py:51-120` | allowed imports per watcher module; `cli` at `:105-119` |
| `_WRITER_MODULES`, `_WRITE_SIGN` | `tests/issue_watch/test_security_invariants.py:1179-1195` | the only files that may write to GitHub |

## Dependents

- `CycleResult`: built only inside `cycle.py`; read by `once_command` (`cli.py:137-157`), by `dispatch.py` through the child's printed lines (not the object), and by `tests/issue_watch/test_cycle.py` and `tests/issue_watch/test_cli.py`. New fields need empty defaults so every existing construction keeps working.
- `once_command`: started by the timer and by `dispatch.py` as a child process that reads the `launched:` and `attempted:` lines (`cli.py:147-151`) and kills the child after `CHILD_TIMEOUT_S = 255.0` (`dispatch.py:55`).
- `REPORT_WORDS`: pinned by `tests/issue_pipeline/test_discover.py:847-870` (count of seven and the exact set) and its row shape by `tests/issue_pipeline/test_pending_list_cli.py:38-48` (`"report": {"issue", "word"}`); named in `src/superclaude/core/WORKER-CONTRACT.md:459` ("a `report` row is told to the owner and starts nothing") and the Wake order at `:498`; `tests/skills/test_worker_contract.py` pins contract text.
- `discover.py` read-only rule: `tests/issue_pipeline/test_discover.py:873-927` forbids, in the source of `discover.py` itself, process and network imports, writer calls (`replace`, `write_text`, `rename` and others) and the HTTP write words.
- `REASON_TABLE`: pinned by `tests/issue_watch/test_audit.py`; `src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json` may list reasons (search for `edited_after_approval`).
- Texts that say the watcher never writes to GitHub: `docs/designs/issue-watcher-setup.md:310`, `docs/designs/issue-watcher.md:76` and `:1002`, the module headers `src/superclaude/cli/issue_watch/repo_init.py:3` and `src/superclaude/cli/issue_pipeline/complete.py:5-6`; the call count and worst case at `docs/designs/issue-watcher-setup.md:893` and `docs/designs/issue-watcher.md:676`.

## Pre-check

Run 2026-12-26 with Grep, Read and one directory listing (no new readiness check).

- Task 1: the record it starts from exists (`.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041024/artifacts/t1-owner-decisions.md`); rows FU-13 and FU-14 were added to the guide by pull request 1797.
- Task 2: `src/superclaude/cli/issue_watch/notice.py` and `tests/issue_watch/test_notice.py` do not exist yet (both are created by the task); every other named file and symbol exists.
- Task 3: all named files and symbols exist. Not confirmed: whether `run_cycle` creates its own `Deadline` (the task says how to handle either case).
- Task 4: all named files and symbols exist; `tests/issue_pipeline/test_discover.py` imports `cycle` and `record` from the watcher, and no test restricts which watcher modules `discover.py` may import.
- Task 5: all named files exist; `tests/docs` exists.
- Dependents no task names: `docs/designs/issue-watcher-chain-map.md`, `docs/designs/issue-watcher-live-test.md` and `docs/designs/issue-watcher-status-pipelines.md` mention `pending-list`; Task 5 covers them only through its search for the closed report words.
- Count: 5 tasks checked, 0 missing files other than the 2 the plan creates, 1 unconfirmed point, 1 group of unnamed dependents.
