## Accuracy check for #755

**Verdict:** out_of_date

Checked against `origin/integration` at 2eba2d81f, and the pull requests merged since the issue was opened (107, list truncated: no).

The issue's main problem (no written Run rule in the coordinator contract) is still true. Two supporting claims changed: the code search for `run-create`/`run-use` now also finds a new hook, and the sweep now has a Run ledger that lists every Run's workers and tasks.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "`WORKER-CONTRACT.md` (section 4) says to wait on 'one Run inbox' but has no rule on when to create a Run, when to reuse one, or how many a coordinator may hold." | still true | `src/superclaude/core/WORKER-CONTRACT.md:110` (only "one Run inbox" wording); grep for `run-create`, `run-current`, `run-list`, `run-use` in the file finds nothing. PRs #855, #933, #965, #966 changed the file but added no Run rule. |
| 2 | "Search of `src/superclaude` for `run-create` / `run-use` finds only the observer and sweep code, which never bind." | changed | A new PostToolUse hook, `src/superclaude/hooks/scripts/run-ledger-record.sh:4-43`, matches `orchestration run-create` and `worker-start` and records the new Run id through `superclaude sweep ledger --add`. It reads and records; it does not block or bind. Also `src/superclaude/cli/observe/adapter.py:43-44` and `observe/commands.py:94` (docs text). Source: PR #907 and commit f71fed3a8 (sweep ledger). |
| 3 | `src/superclaude/cli/sweep/probes.py:49-60`: "the allowlist is 10 read-only Orca commands. It reads workers and tasks of one Run and does not read messages. It needs a list-all-Runs command added." | still true for `probes.py`; changed for the sweep as a whole | `probes.py:49-60` is unchanged: 10 templates, `run-current` only, no message read, no `run-list`. But `src/superclaude/cli/sweep/ledger.py:310-347` (`build_ledger`) now calls `run-list`, `worktree list`, `task-list` and `worker-list` for every non-legacy Run, outside `probes`. So listing all Runs exists; reading every Run's messages still does not. |
| 4 | `src/superclaude/cli/observe/commands.py:75,491`: the observer's question list "reads one named Run only". | still true | `observe/commands.py:75` ("--questions needs --run <runId>: it reads the questions of one named Run only"), `:491-492`. |
| 5 | "A session can read one Run's inbox at a time ... `consumer_fenced` ... 'This caller is bound to Run ...'." | Not known yet (Orca behaviour, not in this repo) | Nothing in the repo contradicts it; it was not re-tested (the issue forbids creating Runs in a live session). |
| 6 | "Orca's own skill text ('bind one Run') ... does not say one Run per project or per task." | Not known yet | Orca's guide is outside this repo; not re-read here. |
| 7 | "`orca orchestration run-list` shows 59 earlier Runs ..." | Not known yet | Live Orca state; not read (read-only job on code and GitHub). |
| 8 | Done-when 3: "A test or check keeps the rule from being dropped." | still open | `tests/skills/test_worker_contract.py` has no match for `run-create`, `run-current`, `run-list` or `run-use`. The backlog comment's line reference `:18-25` is stale; the `RULE_PHRASES` table starts at line 25. |
| 9 | Done-when 4 (`run-use` switch test with disposable workers) and 5 (owner decision on the three Runs). | still open | No file or merged PR in the scout lists carries either result. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #907 | run ledger (`ironbelly/run-ledger`) | `src/superclaude/cli/sweep/ledger.py`, `src/superclaude/hooks/scripts/run-ledger-record.sh`, `docs/user-guide/run-ledger.md` | Partly addresses the visibility gap: the sweep can list every Run's workers and tasks and sees a new Run at once. It does not read messages and sets no Run policy. |
| #855 | dashboard response counts as a person's confirmation | `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/core/HOW-WE-WORK.md` | Touches the contract; no Run rule added. |
| #933 | bound API-error continuation to verified idle halts | `src/superclaude/core/WORKER-CONTRACT.md` | Touches the contract; no Run rule added. |
| #965 | S13 hook cap reached row and sweep sentence | `src/superclaude/core/WORKER-CONTRACT.md` | Touches the contract; no Run rule added. |
| #966 | turn prompt suggestions off in worker worktrees | `src/superclaude/core/WORKER-CONTRACT.md` | Touches the contract; no Run rule added. |

<!-- sc:issue:accuracy-check -->
