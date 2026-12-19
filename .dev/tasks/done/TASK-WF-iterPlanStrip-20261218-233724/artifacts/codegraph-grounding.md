# Codegraph grounding

## Run state
index_state: fresh
checked_at: 2026-12-18T23:37Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i3
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i3
access: codegraph_status (5440 files, 0 changes since index)

## Resolved symbols
The source names whole modules under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/` and the driver `scripts/iterplan.py`. Their function lists were read with Grep and Read (floor). Kept modules use only `state.Run`, `state.load_state`, `state.save_state`, `state.quiet_status`, `state.links_repeat_safe`, `state.WAVE_INPUTS`, `workers.FILL`, `workers.STUB_FIRST_LINE` and `workers.matches_stub` from the machinery modules (Grep of `state.` and `workers.` in cards, themes, links, selection, assignment, workmap, writeplan, live, rulings).

## Dependents
`cards.py`, `themes.py`, `links.py`, `selection.py` import `workers`; `cards.py`, `links.py`, `writeplan.py`, `rulings.py` use a few `state` functions; `apply.py` imports brief, closeout, intake, journal, live, qa, review; `readycheck.py` imports apply and journal; `mapcheck.py` imports assignment, links, planrecord; the ClickUp skill reads plan files only (no import).

## Pre-check
Pending (Wave 4).
