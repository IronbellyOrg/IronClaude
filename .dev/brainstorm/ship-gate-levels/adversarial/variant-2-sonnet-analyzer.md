# Variant 2 (analyzer): per-level runtime guard checks

Spot-checks I verified against the real files: `launch.py:48` (constant is False, docstring forbids a config key or env var); `cycle.py:1031-1037` (single gate in `_examine`, skip reason `level_gated`, only for pipelines other than None/"None"); `cycle.py:1143-1153` (`_launch` re-reads via `_revalidate`, builds the prompt from the re-read item, no second gate check); `tests/hooks/test_launch_level_observations.py:79-110` (`_GATE_ITEMS` = OB-H1 items 1 and 5, OB-H2, OB-H3; one boolean; every observation skipped); `orca_worktree.py:992-1011` and `:1773-1790` (IR-4 `enforcement_preflight` runs before `publish_pending` and refuses with W-ENFORCEMENT-ABSENT; it states it sees only the claim process). Also `IR7_REFUSE = False` at line 859. Not re-read: `~/.claude/hooks/launch-level-guard.sh`, the design docs, `first_run.py`, `audit.py` (UNVERIFIED here, taken from the context file).

## Recommendation

Replace the boolean with two layers, per level, for Worktree and Full only:

1. **Authority (code, reviewed):** `GOVERNED_LEVELS_ALLOWED: bool` becomes `OPEN_LEVELS: frozenset[str]` in `launch.py`, starting empty, then `{"Worktree"}`, then `{"Worktree","Full"}` in separate reviewed commits, each commit un-skipping that level's observations. "Full Submit" is never in the set (a test pins this).
2. **Runtime check (fail closed):** `launch.guard_ready(level)` runs in `_examine` where the gate sits now, and again after `_revalidate` in `_launch`. A level in `OPEN_LEVELS` launches only if the check passes; a failure ends `level_guard_absent` (new skip reason, audit class "skip", no failure counter).

The runtime check can only close a level, never open one. That is the honest steelman and its limit.

## Steelman of the runtime check

It catches what a constant cannot: a host where the guard was deleted, downgraded (version line missing), made non-executable, deregistered from `settings.json`, or where jq or uv vanished after the code shipped. A constant reviewed on one machine says nothing about the machine running the watcher tonight. The check also gives per-level behaviour (Worktree needs the grid at W; Full needs the COMMIT block verified at F) and shrinks the dead window between claim-time IR-4 and the watcher decision, since a bad host is refused before any Orca call and before the claim session creates a worktree.

What it cannot prove: `~/.config/superclaude` and `~/.claude/state` are writable by the same user the agent runs as. A check that reads a file there proves only that the file says so. A launched agent, or an earlier session, could write a forged "ready" marker, rewrite `settings.json`, or edit the hook. So the check must not read a status flag from those folders. It may only inspect first-hand facts: the hook file exists, is executable, contains the exact `GUARD_VERSION_LINE`, matches a SHA-256 pinned in code, and `settings.json` registers it for the right matchers. A same-user writer can still change the file and the code-pinned hash would then fail (closed), but a writer who replaces the hook AND is never checked between checks, or who edits it after the check, is undetected. It also cannot prove the agent Orca starts uses this HOME or settings (OB-H2), that a subagent payload carries the parent session id (OB-H1 item 1), or that self-started turns are wrapped (item 5). Those need observation, not inspection.

## Why not the alternatives

- **Keep one boolean, flip it:** opens Full Submit and ungoverned hosts together; no per-host protection. Rejected.
- **Config key or env var switch:** forbidden; the config folder is not tamper-protected.
- **Runtime check as the only switch (no code constant):** a same-user write could open a level. Rejected; that is why layer 1 stays.
- **Rely on IR-4 alone:** it runs only in the claim session, after the watcher has already spent a launch and a retry slot, and it says it cannot see the agent's environment.

## Evidence that must pass first (per level)

Worktree: OB-H1 item 1 (parent `session_id` in subagent payloads), item 5 (self-started turns wrapped), OB-H2 (effective registrations for a launched agent), OB-H3 on a test issue: agent stops at the implement boundary, a person unlocks it. Full adds: OB-H3 Full leg (git commands logged, COMMIT blocked at F, push/PR/issue write/escape/tamper refused) and the design 19.5 L2 pre-push observation on a disposable bare remote. Decide the doc drift first: `issue-watcher-status-pipelines.md:19` says Full makes one local commit, the guard and `launch-prompt.md` say none (UNVERIFIED which the owner intended; shipped behaviour is no commit). Fix the doc.

## Confinement of the launched agent

Mechanically blocked by the guard hook at Worktree and Full (per context file, UNVERIFIED by me this run): commit, push, PR, `/sc:pr-submit`, merge, main/master pushes, gh issue/label/project writes, orca/claude/tmux/ccsession escapes, tamper paths (`.claude/state`, settings, hooks, `.config/superclaude`, `.git/config`), `issue-pipeline complete|release-worker` (best effort). L2 pre-push refuses main/master pushes. Only prompt text: no `/sc:implement` or `/task` at Worktree, report only via `.dev/issues/<N>/result.md`, `git status --short` at Full end. Local Edit/Write of source is not gated (O-8). Identity loss fails open for ungoverned callers. The watcher check adds no confinement; it only decides whether to launch.

## Tests that prove it

- `test_launch_level_observations.py`: replace `_gate_may_be_open` with a per-level form keyed to each level's own observation list; fail if a level is in `OPEN_LEVELS` while its items are pending; fail if "Full Submit" is ever present.
- `test_cycle.py`: per level, level open + guard missing / wrong version / wrong hash / jq missing ends `level_guard_absent` with no Orca call and no store write; dry run reports no `would_launch`; a check that passes in `_examine` and fails after `_revalidate` still stops; Full Submit always `level_gated`.
- `test_first_run.py`, `test_audit.py`: `ship_gate` prints per-level state; new reason maps to ("skip", 0).
- A test that the check reads no file under `~/.config/superclaude` or `~/.claude/state` as a status source.

## Exact files a later change touches

`/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/launch.py`, `.../cycle.py`, `.../first_run.py`, `.../audit.py`; tests `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_watch/test_cycle.py`, `test_first_run.py`, `test_audit.py`, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/hooks/test_launch_level_observations.py`; docs `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher-status-pipelines.md` (line 19, 104) and `sc-issue-launch-level-hook.md` (19.8). `orca_worktree.py` stays unchanged.

## Risks and UNVERIFIED

- `launch.py` imports only stdlib, runner and `_ORCA_CLIS` (design 5.3), so `guard_ready` must duplicate IR-4 logic or the design must allow an import of the claim script (UNVERIFIED; duplication can drift, add a parity test).
- The hash pin breaks on every legitimate guard upgrade; release process must update it (UNVERIFIED how installs are versioned).
- Check-then-launch gap: the check sees the watcher's HOME and PATH, not the agent's.
- Every OB item is unrun; no real governed session has been observed. Owner must accept running them on a test issue (open question) before any `OPEN_LEVELS` commit.
- The guard grid, L2 limits LIM-1..20 and settings registrations were not re-read by me.
