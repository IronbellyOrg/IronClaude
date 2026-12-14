# Variant 1 (architect, smallest per-level change of the code-constant gate)

Spot-checks against real files (all verified this session): `launch.py:48` (constant, docstring, `PIPELINE_ARGS`, `PROMPT_PATTERN`); `cycle.py:1031-1037` (single gate in `_examine`); `cycle.py:1143-1153` plus `_revalidate` at 1100-1104 (prompt built from the re-read item, which must match the examined Status and Pipeline); `tests/hooks/test_launch_level_observations.py:79-110` (`_GATE_ITEMS`, `_gate_may_be_open`, all items skipped); the end of `~/.claude/hooks/launch-level-guard.sh` (class:level case grid, then default deny `LL-BROKEN`).

## Recommendation

Replace the boolean with a code constant naming the open levels:

`GOVERNED_LEVELS_OPEN: frozenset[str] = frozenset()` in `launch.py`, replacing `GOVERNED_LEVELS_ALLOWED`.

The `cycle.py` check becomes: gated when the pipeline is not None/"None" and not in `GOVERNED_LEVELS_OPEN`. Open in two separate reviewed commits: first `{"Worktree"}`, later `{"Worktree", "Full"}`. "Full Submit" is never added. A test asserts it is absent, and `build_claim_prompt` is untouched. Still a code constant: no config key, no environment variable. Each commit that adds a level also un-skips that level's observations, so the existing rule ("the gate opens in the commit that runs the observations") holds per level.

## Why not the alternatives

- Flip the boolean: opens Full Submit too, and the coupling test forces all observations at once. Rejected, it breaks the "Full Submit stays closed" constraint.
- Config key or environment variable: the config folder is not tamper-protected (design decision, stated in the constant's docstring). Rejected.
- A signed or recorded "observation passed" file the watcher reads: that is a switch outside the reviewed commit, and a person or agent could write it. More code, new trust surface. Rejected.
- Second gate in `build_claim_prompt`: not needed. `_revalidate` pins Status and Pipeline to the examined values, so one check before `_launch` covers the prompt. UNVERIFIED that no other caller builds a governed prompt (not grepped for callers).

## Evidence that must pass first (per level)

All items are currently `pytest.skip` (verified). Run on a disposable test issue, results recorded in the commit.

- Worktree: OB-H1 item 1 (subagent payloads carry the parent session id; otherwise a subagent is an ungoverned caller, since identity loss fails open), OB-H1 item 5 (self-started turns wrapped), OB-H2 (effective hook registrations seen by a launched agent), OB-H3 Worktree part (agent stops and a person unlocks). The stricter reading in `claim.md:136` and design 104 asks for item 1, H2 and H3 before any governed claim; use it.
- Full: everything above, plus the OB-H3 Full part (agent runs, git commands logged, commit/push/PR blocked, tree left uncommitted). Also decide the docs drift ("Full = one local commit") before the run, otherwise the observation has no agreed expected result.
- Full Submit: nothing is run; stays closed.

## Confinement of the launched agent

Mechanically blocked (guard grid, verified at its end): at W, WA and F, COMMIT, PUSH, SUBMIT and SKILL are denied. At every level including FS, these are denied: push forms, pushes to main/master, merge, `gh` writes, issue/label/project writes, unknown commands, MCP calls, escape (orca, claude, tmux, `/sc:issue`), tamper and oversized calls. Anything not matched falls to default deny.

Only prompt text (`templates/launch-prompt.md`, UNVERIFIED this session, taken from the context file): report only through `.dev/issues/<N>/result.md`; at Worktree, no `/sc:implement` or `/task` until a person types the implement prompt (the grid does deny IMPL at W, but allows it at WA, F and FS); at Full, nothing staged and finish with `git status --short`.

Not gated at all: local Edit/Write of source files (design O-8, default "no"; context file says only the tamper-path check runs). A Full agent can edit local source in its own worktree. Accept and say so to the owner.

Weak points: identity loss fails open; the pre-push hook covers only main/master; limits LIM-1..20 (design 19.3, UNVERIFIED).

## Tests that prove it

- `tests/issue_watch/test_cycle.py` (around 2792-2827): parametrize so Worktree and Full end `level_gated` while the set is empty. Add cases with the set monkeypatched: `{"Worktree"}` launches Worktree, still gates Full and Full Submit; `{"Worktree","Full"}` launches both, still gates Full Submit. Dry run reports `would_launch` only for open levels. Update the monkeypatch near 2861.
- Coupling test: replace `_gate_may_be_open(gate: bool, ...)` with a per-level map (Worktree needs items 1, 5, H2, H3-worktree; Full adds H3-full). Assert `"Full Submit" not in launch.GOVERNED_LEVELS_OPEN` unconditionally. Assert the set is a subset of {Worktree, Full}.
- `test_first_run.py` (around 305, 326-329) and `test_audit.py` (84, 148): `ship_gate` line should show open levels (for example `open: Worktree`); audit mapping of `level_gated` unchanged.
- Observation tests: un-skip only the items for the level being opened, with recorded evidence.

## Exact files a later change touches

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/launch.py` (constant and docstring)
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/cycle.py` (line 1031-1036 condition)
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/first_run.py` (163-169 output)
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/hooks/test_launch_level_observations.py`
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_watch/test_cycle.py`, `test_first_run.py`, `test_audit.py`
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher-status-pipelines.md` (line 19 Full description; line 104 per-level note)
- No guard, template or `orca_worktree.py` change.

## Risks and UNVERIFIED

- No governed session has ever run (OB items skipped); the guard's real behavior in a launched agent is UNVERIFIED.
- Effective registrations in a launched agent (OB-H2) UNVERIFIED; the claim-side IR-4 preflight sees only the claim process, and IR-7 L2-absent is warning only (`IR7_REFUSE = False`, UNVERIFIED line).
- Docs drift on Full and commit: the guard and template agree (no commit), the status table disagrees. I recommend fixing the docs.
- Local source edits are unconfined at Full.
- Fail-open identity loss is the biggest hole; OB-H1 item 1 is the control.
- Opening needs the typed go in chat from the owner; no self-approval.
