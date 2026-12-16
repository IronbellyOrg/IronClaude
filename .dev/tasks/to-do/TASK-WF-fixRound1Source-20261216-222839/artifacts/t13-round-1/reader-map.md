# Reader report: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
Status: complete
## Findings
none
## Checked
The file has 12 lines. I checked every sentence against code and data.

- Title "Wave 7: Work map and producer self-check": `iterplan.py:1652` and `iterplan.py:1705` register `build map` and `check map` at wave 7. `SKILL.md:88` lists wave 7 as "Work map and self-check" with `refs/map.md`.
- "Two verbs, no worker": `workers.py:23` has `WORKER_WAVES = (2, 3, 4, 9)`, so wave 7 is not a worker wave. `_build_map` and `_check_map` (`iterplan.py:1582-1705`) spawn no worker.
- "Both pure functions of the run's files": they read only `config.lock.json`, `facts.json`, `plan/*.tsv`, `plan/buckets.md`, `plan/map.json`, `keys.tsv`, `issues.tsv` and `ongoing.tsv` (`workmap.load_inputs`, `iterplan.py:190-205` and `iterplan.py:647-653`). `build map` also reads templates. A grep of `mapcheck`, `workmap`, `planrecord`, `selection` and `render` found no subprocess, network, environment or clock use.
- `build map --run <run dir>` builds the work map, `PLAN.md` and one overview per owner: `iterplan.py:1594-1649` writes `plan/map.json`, `PLAN.md` and `overview/<pid>.md` for each story owner. `--run` is the flag (`iterplan.py:247-251`).
- `check map --run <run dir>` is the producer self-check run before any review: the docstring at `iterplan.py:1656` says "the producer self-check (G8) ... before any review". `state.py:838-839` ends wave 7 on a passed `check map`.
- "Fix the cause in an earlier wave, rerun from there, then `build map` again": `check map` fails with "the map is stale ... run build map again" (`iterplan.py:1674`). `state.py:5-6` marks later waves stale when an earlier wave's inputs change.
- "Never edit `plan/map.json` or `PLAN.md`": `check map` rebuilds the map and compares bytes (`iterplan.py:1668-1677`), so a hand edit is refused. This sentence states no rule the code decides.
- "A ruling is recorded with `ruling add`": `iterplan.py:446-464`. `data/vocabulary.json:2-55` lists the kinds and splits them into approver-only, approver-or-cited and session kinds, which says who may record each.
- "A `task-merge` ruling names the small task and the host that the last `build map` proposed": `rulings.py:152-159` requires `value` to equal `proposed_merges[key]`, read from `task_merge_proposals` in `plan/map.json`. The reason must be `small-task`. `workmap.py:325-345` shows key = small task, value = host.

Code and data files read: `scripts/iterplan.py` (lines 156-205, 245-251, 415-465, 647-653, 1570-1710), `scripts/lib/rulings.py`, `scripts/lib/workmap.py` (lines 290-370 and 606-651), `scripts/lib/state.py` (lines 800-940 and greps), `scripts/lib/workers.py` (grep), `data/vocabulary.json` (lines 1-70 and 370-450), and `SKILL.md` (grep).
## Counts
blocking=0 medium=0 note=0
