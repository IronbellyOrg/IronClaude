# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Emerging consensus after Round 2 (both advocates, 13 of 13 points agreed): keep Variant 1's four Blocking rows (presence-loop order, the `PERSON` grep of Task 8, G06 line 5 in Task 9, the `refs/run.md:12` pin); add Variant 2's rows 1 (the new script cannot reuse `parse_flags` and `refuse`; it gets its own flag reader and `LIVE refuse` line), 2 (the reused fixture steps of G01, G02, G04 and G17 are never run; one `check` per fixture block with the workspace's real HOME) and 4 (`LIVE idle` after every `send` against `LIVE exited` for G01 Step 8); one Medium row for the Task 12 version choice; Variant 1's rows 5 and 6 as Medium; rows 8 to 10 as risk notes; 14 of 19 first-review corrections fixed. Paths: plan = `.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-171408/TASK-WF-workflowSource2-20261220-171408.md`; design = `.dev/issues/1479/design.md`.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | guard_conditions | `close` removes a handle from the run file even when its terminal has already exited or the server no longer knows it | ADDRESSED | MEDIUM | Raised in round2-v1.md section 3 item 4 and confirmed in round2-v2.md section 3 item 1; plan:70 removes the handle only after `orca terminal close`; plan:190 needs "an empty run file at the end"; carried as a risk note in the consensus |
| INV-002 | state_variables | The reused fixture blocks run with the workspace's real HOME, the home the live sessions use | ADDRESSED | MEDIUM | round2-v2.md section 3 item 2: D05 Step 5 writes `/tmp/d05/real.cksum` from `~/.claude` (`D05-routing-core-files-issue-templates.md:107-108`) and G01 Step 16 compares it later; `run-test.sh` deletes its throwaway HOME on exit (`run-test.sh:150-157`); the consensus fix runs each block through `check`, never inside `run-test.sh` |
| INV-003 | state_variables | After every `ready` that moves the workspace (Wave 3 fix rounds included), the clone block and the fixture `check` blocks run again before any live part, because each move empties `/tmp` | UNADDRESSED | MEDIUM | plan:23 (a move empties `/tmp`); plan:87 (Wave 3 runs `ready` again with each fix round's version); neither the plan nor the consensus says the scripted tiers and fixture blocks rerun after a fix-round `ready` |
| INV-004 | interaction_effects | The fix for `SKILL.md:82` (Variant 1 row 6) deletes its pin, as the plan's own rule says | UNADDRESSED | MEDIUM | Variant 1 row 6 says "move the pin" (variant-1-original.md row 6); plan:19 says a prose-pinning test of changed text is deleted, never rewritten; the pin is at `tests/skills/test_release_testing_protocol.py:1344-1347` |
| INV-005 | count_divergence | Putting `live-session.sh` before `scripts/record.sh` in G01's loop keeps both presence tests and the loop's expected result | ADDRESSED | LOW | `test_release_testing_build_template.py:1770` (last two entries) and `:1772-1777` (every script present); the expected result at `G01-routing-help.md:71` ("`files done` with no `missing` line") names no count |
| INV-006 | collection_boundaries | `ready`, `send` and `close` treat a missing run file or a missing state folder as "no session open" | UNADDRESSED | LOW | plan:65, :69-70 define the run file but not its first-run state; no test of plan:72 covers it |
| INV-007 | sufficiency_challenge | The settings file `setup` writes into `/tmp/d05/proj` for G01 Steps 9 to 11 does not show in D05 Step 11's `git status --porcelain --untracked-files=all` | ADDRESSED | LOW | design.md section 2, "Workspace tools" row: the workspace's global git ignore lists `**/.claude/settings.local.json` |
| INV-008 | sufficiency_challenge | G01 Step 8's shell has a registered folder: a `setup` whose block ends `cd /tmp/d05/plain` runs before `open --shell` | UNADDRESSED | MEDIUM | `open` takes `--folder` (plan:68) and `orca terminal create --worktree path:<folder>` needs a registered folder (`setup` runs `orca repo add`, plan:66); plan:105 and :182 give G01 Step 8 only its start line; with no export the folder stays empty, as D05 Step 8 needs |
| INV-009 | sufficiency_challenge | A fresh HOME in G01 Step 8 never asks for a login a session cannot answer | ADDRESSED | MEDIUM | Variant 1 row 5: `D05-routing-core-files-issue-templates.md:171` (UNVERIFIED); fix adds the SKIP-on-login rule of `G17-session-ccsession.md:207` |
| INV-010 | guard_conditions | Every `orca terminal` call of the script passes `--environment <name>`, because handles belong to the server that issued them | ADDRESSED | LOW | round2-v2.md section 3 item 3: plan:69-71 omit the flag; the proofs pass it (`proof/typing-3.txt:1`, `proof/home-env.txt:8`); carried as a Note |
| INV-011 | count_divergence | G15 Step 23's "count does not grow" and Step 24's "one more row" agree when an earlier run left rows | ADDRESSED | LOW | plan:123 (count read before Step 23; Step 24 expects one more `warn_emitted` row) |
| INV-012 | interaction_effects | Moving the shared test workspace (Task 12 moves it twice, once to an older version) ends no session of another run | ADDRESSED | MEDIUM | Variant 1 row 8, kept as a risk note tagged as a design gap (design.md:54); plan:181 |

## Summary

- **Total findings**: 12
- **ADDRESSED**: 8
- **UNADDRESSED**: 4
  - HIGH: 0
  - MEDIUM: 3 (INV-003, INV-004, INV-008)
  - LOW: 1 (INV-006)

No HIGH-severity UNADDRESSED item: the invariant gate does not block convergence. WARNING: 3 MEDIUM-severity UNADDRESSED invariant(s): INV-003, INV-004, INV-008; they do not block convergence and go to the refactoring plan.
