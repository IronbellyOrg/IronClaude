<!-- Lite issue body (a handoff or backlog task with one or a few small decisions). Copy to a temporary file, fill every placeholder (REQUIRED unless it says OPTIONAL) and keep every heading. Write "N/A: not known: <what was searched>" for a part you could not find out, and "N/A: <reason>" for a part with nothing to say; never guess. Priority, the plan and Done when are never N/A. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions: use Lite for simple, low-scope work (the factors and the tier table are in ~/.claude/ISSUE-TIERS.md). -->

**TL;DR.** Issue 950 (closed 2026-12-11) left one piece undone: the worker Stop hook only logs and never blocks, so a worker that ends its turn without `worker_done` or an `ask` is still caught only by the coordinator. The owner decided on 2026-12-11 to build the dormant block path now (default stays `log`), with a 24-hour trial period before the switch to `enforce`.

**Priority.** Medium: planned feature with a working workaround (the coordinator's screen watch and sweep catch a silent worker).

| Decision (OPTIONAL) | Options (reply code) | Agent's pick (authority) |
|---|---|---|
| D1: When does the block path get built? | `D1-a` build it now, shipped dormant (it can only fire when the owner sets mode `enforce`; default stays `log`), plus a `would_block` field in the log so a log window shows what blocking would have done; `D1-b` wait until the log has enough rows, then decide; `D1-c` leave it | `D1-a` (Owner answer 2026-12-11: build now) |
| D2: Who flips to `enforce`? | `D2-a` the owner or a named maintainer, after a window the owner sets; `D2-b` never automatically | `D2-a` (carried from the 950 design, section 11, answer 1; Owner answer 2026-12-01; Owner answer 2026-12-11: the trial period is 24 hours) |

## What was tried
- VERIFIED: Issue 950 shipped the log-only hook with one-source identity (PRs 965, 981, 1131). The hook `src/superclaude/hooks/scripts/worker-stop-guard.sh` is registered for Stop, prints nothing in any mode, and always exits 0. `enforce` is only parsed and logged; `tests/hooks/test_worker_stop_guard.py::test_enforce_mode_never_blocks` pins this.
- VERIFIED (live probe 2026-12-08, one throwaway worker per case, hook installed in log mode): the hook subprocess reaches `orca` (17 of 17 rows `orca_exit` 0). A worker that stops while its row is `dispatched` is logged identity `yes` with task and dispatch ids. After `worker_done`, or after `worker-abandon`, the row is `completed` or `failed` and the hook reads `row_not_open` and allows. Full notes: `.dev/issues/950/probe-results-agent.md` in worktree `/home/coder/workspaces/worktrees/IronClaude/issue-950-wp` (uncommitted).
- VERIFIED (log on the coordinator host, 2026-12-10 20:47Z to 2026-12-11 18:15Z, newest three files only): 1339 rows, all `orca_exit` 0, median 667 ms, 95th percentile 789 ms, max 2020 ms; 1336 `no_row`, 2 `row_not_open`, 1 `open_dispatch` (task_e6f1657edcd3, a real worker stop at 00:42:25Z).
- VERIFIED: the log never records a would-block marker; `signals.settled`, `fenced`, `pending_ask` and `interrupt` are always `unknown`.
- UNVERIFIED: whether Orca sets `completed` at `worker_done` or at the coordinator's ack; whether a Stop can reach a still-open row that is already fenced; transcript completeness at Stop time (the design left it GATED).

## Relevant files and links
- Closed issue: https://github.com/IronbellyOrg/IronClaude/issues/950 (closing note says no tracking issue exists for blocking). Re-check: `gh issue view 950 --repo IronbellyOrg/IronClaude --json state,closedAt`.
- Hook: `/home/coder/workspaces/worktrees/IronClaude/issue-950-wp/src/superclaude/hooks/scripts/worker-stop-guard.sh`; tests `tests/hooks/test_worker_stop_guard.py`, `test_worker_stop_guard_identity.py`, `test_worker_stop_guard_registration.py`.
- Design: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/950/worker-design/design-report.md` (K1 to K11, E1 to E8, B1 and B2, cap of 2 blocks per dispatch, section 11 decisions). Re-check: `ls` that path.
- Contract: `src/superclaude/core/WORKER-CONTRACT.md` WC-14 and rows S6, S13.
- Host install on the coordinator machine: `~/.claude/hooks/worker-stop-guard.sh` plus one Stop entry; backup `~/.claude/settings.json.bak.20261208T185517Z`. Re-check: `jq '.hooks.Stop|length' ~/.claude/settings.json`.
- Branch `ironbelly/issue-950-wp` is 77 commits behind `origin/integration` (checked 2026-12-11): rebase before any change. Re-check: `git rev-list --count HEAD..origin/integration`.

## Done when
- [ ] With mode `enforce`, an identified active worker whose row is open and that stops without `worker_done` or a pending `ask` is blocked once with a short coordinator-directed instruction, at most 2 blocks per dispatch; proof: new tests in `tests/hooks/test_worker_stop_guard*.py` pass with `uv run pytest tests/hooks tests/cli -q`.
- [ ] Person sessions, coordinators, subagents, settled or fenced workers, `stop_hook_active`, and any Orca error, timeout or missing CLI are allowed in `enforce`; proof: one test per case.
- [ ] Mode `log` (the default) prints nothing and logs a `would_block` field; the kill switch (file `off` beats env `enforce`) is re-tested with the block path live; proof: the mode tests.
- [ ] `make lint`, `make sync-dev` and `make verify-sync` pass; PR opened with `/sc:pr-submit --monitor 3` against IronbellyOrg/IronClaude, base `integration`; not merged by the author.
- [ ] The enforce flip itself is NOT part of this issue; it waits for a 24-hour log trial period after this ships, then the owner or a named maintainer flips it (D2).

## Pick-up note
- Do not set `enforce`, create a mode file, or install anything under `~/.claude` without the owner's typed go in chat.
- Rebase onto `origin/integration` first (never force push). Build against the CURRENT hook; the 2026-12-03 narrowing removed transcript reading, so the allow rules use Orca rows only: settled and fenced both read as a non-open row, and the S6 handoff is detected by `stat` of the dispatch's handoff file, not by transcript.
- The plan has more than 3 tasks, so run `/sc:workflow` then `/sc:reflect` before `/sc:implement`.
- Stage the evidence notes under `.dev/issues/950/` with the change; never stage anything under `.claude/` except `.claude/settings.json`.

<!-- issue-template: lite -->


## Planner notes (added by the worker, not part of the posted issue)

- Current hook, on `origin/integration` at 07f379055: `/home/coder/workspaces/worktrees/IronClaude/issue-950-wp/src/superclaude/hooks/scripts/worker-stop-guard.sh` (version 2). Identity comes only from `orca orchestration worker-list` (open status `dispatched`). It prints nothing, always exits 0, logs `decision: "allow"`.
- Tests today: `tests/hooks/test_worker_stop_guard.py`, `test_worker_stop_guard_identity.py`, `test_worker_stop_guard_registration.py`; `test_enforce_mode_never_blocks` must be rewritten (enforce now blocks).
- Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.dev/issues/950/probe-results-agent.md`, `next-steps-agent.md` (draft plan, steps 2 to 5), and the design report `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/950/worker-design/design-report.md` (cap of 2 per dispatch, reserve before print, reason templates in section 4.6).
- Constraints from the owner's 2026-12-03 narrowing: no transcript reading; Orca rows and `stat` only; anything uncertain allows.
- Block rule: identity yes AND mode enforce AND no allow rule matched. Allow rules: `stop_hook_active`, `agent_id`, mode off, no handle, row not open (settled or fenced), cap of 2 reached, S6 handoff file newer than the dispatch start (found by `stat` only). A pending `ask` cannot be seen without the transcript: say so in the plan and keep the cap of 2 as the bound.
- Log field `would_block` (true or false) in every row where identity is yes; also logged in `log` mode, where nothing is printed.
- Blocks are counted per dispatch id with an atomic file create under `~/.claude/state/worker-stop/`; no rename, no lock; a failed reservation allows.
- Not in scope: the enforce flip, the StopFailure retry hook, the cap_reached row writer, installing anything under `~/.claude`.
- Branch is `ironbelly/issue-950-wp` (kept; the PR head is that branch).

## Revision 1: findings of the first review to fix (added by the worker, not part of the posted issue)

The first plan for this issue (archived as `.dev/tasks/archive/TASK-WF-issueBody-20261211-182839/`) was reviewed on 2026-12-11; the report is `.dev/reflect/pre-issue1305-20261211183411/REPORT.md` and the merged findings are in `.dev/reflect/pre-issue1305-20261211183411/adversarial/merged-verdict.yaml`. The new plan must fix the blocking findings and must not repeat the defects of the other findings.

Blocking findings to fix:
- M1 (needs the owner): the plan leaves out the S6 handoff `stat` allow rule that the pick-up note names. The hook has no way to find the handoff file: the worker-list row has no report folder and WC-15 has a worker write a handoff file after every `Command:` line. The new plan states the omission in Constraints as an open owner decision, sent to the coordinator as a line starting `DECISION NEEDED:` with three options (accept the drop; add a coordinator-written marker file `~/.claude/state/worker-stop/s6/<dispatch_id>` that the hook checks with `stat`, as a second change; leave the plan blocked), and says that implementation starts only after the owner answers. Recommendation to the owner: accept the drop.
- M2: the invalid-mode-file test cannot run with the variable `SUPERCLAUDE_WORKER_STOP_GUARD=enforce`, because the resolver (worker-stop-guard.sh lines 77 to 80) lets a non-empty variable win over any file value except `off`. That one case runs with the variable unset and expects mode `log` and reason `mode_invalid`.
- M3: one rule for a reservation slot, used by both the build task and the cap test task: a slot is taken when `mkdir` fails and the path exists (file, directory or symlink); the next slot is tried; both taken is `cap_reached`; `reserve_failed` only when the path does not exist after the failure, or the blocks folder is unusable. A regular file in slot `.1` therefore makes the first stop use slot `.2` (logged `blocks` 2) and the second stop `cap_reached`.
- M4: the last task runs `uv run pytest tests/hooks tests/cli -q`, the full proof named in Done when, not two named files.

Findings that counted toward the route (defects the new plan must not repeat):
- M5: the build task must create the state folder and the `blocks` folder (`mkdir -p`, symlink-checked) before the slot `mkdir`; they are otherwise created only inside `wsg_append`, after the decision.
- M6: staging of `.dev/issues/950`, `.dev/issues/1305` and `.dev/tasks` must be a step with a check that nothing under `.claude/` is staged.
- M7: the trial rule "zero would-block rows on a non-worker" cannot fail (`would_block` is null unless identity is yes). Use: distinct `dispatch_id` with `would_block` true, each capped at 2; flag a `dispatch_id` whose would-block rows carry more than one `session_id`; cross-check the times against the recorded `worker_done`.
- M8: a headless `claude` child that a worker starts can inherit `ORCA_TERMINAL_HANDLE` (src/superclaude/cli/pipeline/process.py lines 178 to 180 remove only `CLAUDECODE` and `CLAUDE_CODE_ENTRYPOINT`) and spend the worker's cap. The docs task names this limit (tagged as inferred in part) and the trial rule of M7 checks for it.
- M9: the `_run` helper of tests/hooks/test_worker_stop_guard_identity.py links tools with `symlink_to` and raises when called twice in one folder; new tests write their own helper that links the tools once and runs one stop per call; each repetition of a parallel test uses a fresh home or dispatch id.
- Notes: deleting the mode file returns to `log` only when the variable is not `enforce`; the open-row block tests go in the identity test file and `test_enforce_mode_never_blocks` (no `orca` on its path, so identity is unknown) stays; the script, header and block reason contain no `orca orchestration <word>` other than `worker-list`; the `freshness-hooks.md` bullet runs to line 80. From the invariant probe: the docs task also greps `log-only` and `version 2`; one cap test sends a stop with `stop_hook_active` true after a block (it allows and is not counted).

## Revision 2: owner rulings of 2026-12-11 (typed in the coordinator's chat, relayed to the worker; added by the worker)

- Ruling A on M1 (19:10Z): the dropped S6 detection is accepted. The hook gets no `stat` of a handoff file. A worker the coordinator told to write its handoff and stop may be blocked once or twice (the cap of 2 per dispatch still holds), then it stops. The worker contract and the coordinator steps do not change. The pick-up line about `stat` is superseded; the plan records the ruling and M1 is settled by it.
- Owner addition (comment on issue 1305 at 19:12Z, https://github.com/IronbellyOrg/IronClaude/issues/1305#issuecomment-7631757012): the guard also serves as a low-risk stop guard. The fixed block message says "yes, carry on" only for writing or updating the worker's own report, notes or result files inside its worktree, as its instructions already say, and for read-only checks (reading files, `git status` or `git log`, running tests). For anything else it says to use `ask` and wait (commits, pushes, deletes, installs, writes outside the worktree, anything sent to an outside service). The hook still reads Orca rows only, reads no transcript and judges no question. It never answers a Claude Code permission prompt and never approves a merge. The cap of 2 blocks per dispatch and the 24-hour trial still apply. A wider risk check belongs to issue 1140.
- New Done-when item: a test shows the block message carries the fixed low-risk "yes" text and the `ask` instruction for everything else.
- Owner order (19:13Z): if the review of this plan passes, build it; on a pass the coordinator sends `/sc:implement` for the package. No commit, no push and nothing under `~/.claude` before that.
