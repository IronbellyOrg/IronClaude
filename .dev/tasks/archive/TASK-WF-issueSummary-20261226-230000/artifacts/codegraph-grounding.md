# Codegraph grounding for TASK-WF-issueSummary-20261226-230000

## Run state

- index_state: fresh
- checked_at: 2026-12-26 (the one readiness check of this run, made through the MCP status tool before the first plan of the run was written; not repeated for this regenerated plan)
- access: mcp
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-775
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-775
- cli_version: 1.6.2 (equals the pin)
- graph tokens: none
- Note: every lookup below was confirmed with Grep and Read at commit f27d78e63 (branch `ironbelly/issue-775`, 291 commits behind `origin/integration` on 2026-12-26; in the watcher only `launch.py` and one line of `docs/designs/issue-watcher.md` differ). Line numbers are leads; the symbol names decide.
- This package replaces `TASK-WF-issueSummary-20261226-221218`, whose grounding file lists the same symbols; the rows marked "new" were added for the repairs of the review `.dev/reflect/pre-issue-775-20261226222351/REPORT.md`.

## Resolved symbols

| Symbol | File and line | What it is |
|---|---|---|
| `once_command` | `src/superclaude/cli/issue_watch/cli.py:133-157` | runs one cycle, prints `cycle:` and `exit:` (and `launched:`, `attempted:`) on standard output, exits with the cycle's code; its crash path prints `issue-watch: cycle_crashed: <class>` to the error stream at `:138-144` |
| `build_deps` | `src/superclaude/cli/issue_watch/cli.py:66-78` | builds the cycle's dependencies; `host=socket.gethostname()` at `:77` |
| `CycleResult` | `src/superclaude/cli/issue_watch/cycle.py:915-927` | frozen result of one cycle; already carries `cycle_id` |
| `_Cycle.__init__` (new) | `src/superclaude/cli/issue_watch/cycle.py:1044-1052` | creates `self.cycle_id` and `self.deadline = Deadline(deps.clock)` (`:1048`), so the cycle owns its 240 s limit today |
| `_Cycle._warn` (new) | `src/superclaude/cli/issue_watch/cycle.py:1114-1125` | builds a warning line with `audit.warning_line(ts, host=self.deps.host, login=self.login, cycle_id, dry_run, reason, **fields)` |
| `_rate_stop` | `src/superclaude/cli/issue_watch/cycle.py:1189-1194` | records the hour's wait and stops with reason `rate_limit_clamped` |
| `_rearm`, `_undo_rearm` (new) | `src/superclaude/cli/issue_watch/cycle.py:1655-1685` | a re-arm of a claimed issue can be undone, which leaves the stored entry on the older approval |
| `_examine` | `src/superclaude/cli/issue_watch/cycle.py:1687` | per-candidate checks; the cancel rule is the `predicates.unchanged_since` call at `:1745-1752` followed by `raise _Skip(why)`; a claimed issue moved to Implement is re-armed at `:1697-1712` |
| `run_cycle` | `src/superclaude/cli/issue_watch/cycle.py:2339-2347` | entry point, `_Cycle(deps, dry_run).run()` |
| `Deadline`, `GH_TIMEOUT_S` | `src/superclaude/cli/issue_watch/cycle.py:868`, `:37` | the 240 s limit of one run; 20 s per GitHub call |
| `PROMPTS_FILE`, `read_prompts`, `_remember_prompt` | `src/superclaude/cli/issue_watch/cycle.py:2395`, `:2403`, `:2414` | the existing small JSON file beside `dispatch.json` (mode 0600, temporary file then rename); the pattern the notes file copies |
| `ADVANCE_MARKER_PREFIX` | `src/superclaude/cli/issue_watch/predicates.py:17` | style of a hidden marker comment |
| `ApprovalResult.approval_event_id` | `src/superclaude/cli/issue_watch/predicates.py:198-204` | numeric id of the approval event |
| `unchanged_since` | `src/superclaude/cli/issue_watch/predicates.py` | the cancel rule (unchanged by this plan) |
| `argv_comments`, `CallBudget`, `advance_marker_comments`, `approval_events` | `src/superclaude/cli/issue_watch/github.py:336`, `:698`, `:1485`, `:1565` | the reads the notice step builds on |
| approval event id (new) | `src/superclaude/cli/issue_watch/github.py:1317` | `id=int(created.timestamp())`: the id of an `Approved` field event is its time in whole seconds, so ids order by time |
| `Entry.approval_event_id` (new) | `src/superclaude/cli/issue_watch/record.py:86` | `int | None` |
| `StoreDoc.next_permitted_at` | `src/superclaude/cli/issue_watch/record.py:121-126` | the stored wait after a rate limit |
| `FileStore.load`, `save`, `lock`, `disabled` | `src/superclaude/cli/issue_watch/record.py:501`, `:524`, `:534`, `:574` | store read, write, lock (a context manager) and the off switch |
| `set_next_permitted` | `src/superclaude/cli/issue_watch/record.py:1269` | pure function on a loaded store document |
| `REASON_TABLE` | `src/superclaude/cli/issue_watch/audit.py:28` | closed reasons; `edited_after_approval` at `:74`; "warning" rows at `:121-127` |
| `AuditLog.append` (new) | `src/superclaude/cli/issue_watch/audit.py:243-258` | writes `audit.jsonl` in the state directory; raises `OSError` on a short write |
| `_COMMON`, `_TYPES` (new) | `src/superclaude/cli/issue_watch/audit.py:376`, `:415-422` | every audit line needs `kind`, `ts`, `host`, `login`, `cycle_id`, `dry_run`, `reason`; `login` may be null |
| `warning_line`, `stderr_fallback` | `src/superclaude/cli/issue_watch/audit.py:651`, `:694` | builder of a warning line; crash record of the cycle (not used for the step) |
| `REPORT_WORDS` | `src/superclaude/cli/issue_pipeline/discover.py:48-56` | closed words of a `report` row (seven today) |
| `claims`, `_report_key`, `build` | `src/superclaude/cli/issue_pipeline/discover.py:274`, `:439`, `:443-497` | the listing; `build` takes no clock today and refuses at `:459-473` |
| `pending_list_command` | `src/superclaude/cli/issue_pipeline/cli.py:1059-1123` | prints the listing as one JSON line |
| contract section (new) | `src/superclaude/core/WORKER-CONTRACT.md:457`, `:474`, `:497`, `:498` | opening sentence of "Issue pipeline duties" (claimed issues only); "where the run note is stored is not defined in code"; the "Run note" bullet; the "Wake order" bullet |
| `RULES` | `tests/issue_watch/test_module_boundaries.py:51-120` | allowed imports per watcher module; `cli` at `:105-119` |
| `_WRITER_MODULES`, `_WRITE_SIGN` | `tests/issue_watch/test_security_invariants.py:1179-1195` | the only files that may write to GitHub |

## Dependents

- `CycleResult`: built only inside `cycle.py`; read by `once_command`, by `dispatch.py` through the child's printed lines (not the object), and by `tests/issue_watch/test_cycle.py` and `tests/issue_watch/test_cli.py`. New fields need defaults so every existing construction keeps working.
- `run_cycle` and `_Cycle.__init__`: called by `once_command` and by the tests of `tests/issue_watch/`; the new deadline argument is optional so those callers stay unchanged.
- `once_command`: started by the timer and by `dispatch.py` as a child process that reads only the child's standard output (`dispatch.py:344-346`; the `launched:` and `attempted:` lines) and kills the child after `CHILD_TIMEOUT_S = 255.0` (`dispatch.py:55`). The sweep sets its account-wide wait only on `cycle: rate_limited` (`dispatch.py:488-493`).
- `REPORT_WORDS`: pinned by `tests/issue_pipeline/test_discover.py:847-870` (count of seven and the exact set) and its row shape by `tests/issue_pipeline/test_pending_list_cli.py:38-48`; named in `src/superclaude/core/WORKER-CONTRACT.md:459` and the Wake order at `:498`.
- `build`: called by `pending_list_command` and by `tests/issue_pipeline/test_discover.py`; the new `now` argument is optional.
- Contract text: `tests/skills/test_worker_contract.py:5784-5800` pins fragments of the opening sentence of the duties section ("--pipeline <level> --stage <stage>", "(any level)", the Ready alternative); the plan leaves that sentence unchanged.
- `discover.py` read-only rule: `tests/issue_pipeline/test_discover.py:873-927`.
- `REASON_TABLE`: pinned by `tests/issue_watch/test_audit.py`; `src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json` may list reasons (search for `edited_after_approval`).
- Texts that say the watcher never writes to GitHub: `docs/designs/issue-watcher-setup.md:310`, `docs/designs/issue-watcher.md:31`, `:76` and `:1002`, the module headers `src/superclaude/cli/issue_watch/repo_init.py:3` and `src/superclaude/cli/issue_pipeline/complete.py:5-6`; the call count and worst case at `docs/designs/issue-watcher-setup.md:893` and `docs/designs/issue-watcher.md:676`.

## Pre-check

Run 2026-12-26 with Grep and Read (no new readiness check).

- Task 1: the record it starts from exists (`.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041024/artifacts/t1-owner-decisions.md`).
- Task 2: `src/superclaude/cli/issue_watch/notice.py` and `tests/issue_watch/test_notice.py` do not exist yet (both are created by the task); every other named file and symbol exists.
- Task 3: all named files and symbols exist. Confirmed this time: the cycle creates its own deadline (`cycle.py:1048`), and the cycle's warning lines carry the own login in the `login` key (`cycle.py:1114-1125`).
- Task 4: all named files and symbols exist; `build` takes no clock today (`discover.py:443-448`).
- Task 5: all named files exist; `docs/designs/issue-watcher.md:31` holds "Writes to GitHub of any kind (NG-2), Project writes (NG-3)"; a search of `docs/` for `worktree-too-large` finds nothing, so the plan has no task text built on it.
- Dependents no task names: `docs/designs/issue-watcher-chain-map.md`, `docs/designs/issue-watcher-live-test.md` and `docs/designs/issue-watcher-status-pipelines.md` mention `pending-list` without listing its report words.
- Count: 5 tasks checked, 0 missing files other than the 2 the plan creates, 0 unconfirmed points, 1 group of unnamed dependents.
