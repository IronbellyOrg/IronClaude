# Task 7: every statement of the launch guard version

Search, run 2026-12-25 in `src`, `plugins`, `tests`, `scripts` and `docs` (outside `docs/testing/` and `docs/releases/`, which are dated records): the text `launch-level-guard-version`, and sentences that state the guard version (the words "guard" and "version <digit>" near each other, and "guard version").

## Changed

| Hit | Changed by | What it says now |
|---|---|---|
| `src/superclaude/hooks/scripts/launch-level-guard.sh:10` | Task 4 | version 7 |
| `plugins/superclaude/hooks/scripts/launch-level-guard.sh:10` | Task 4 | version 7 (byte copy of the source script) |
| `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022` | Task 6 | the claim check requires version 7 |
| `tests/hooks/test_launch_level_guard.py:291`, `:4954` | Task 3 | expect version 7; the loop at `:4955` to `:4957` lists the old stamps 1 to 6 |
| `tests/skills/test_issue_orca_worktree.py:1491`, `:2314`, `:2320`, `:2326`, `:2332`, `:2338`, `:2344`, `:2502` | Task 3 | fixture and expected fragments read version 7; `:2342` is the new stale case that installs version 6 |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:230` | Task 7 | version 7 and what it adds; the pre-push sentence in the same row is unchanged |
| `docs/developer-guide/branch-protection.md:133` | Task 7 | version 7 and what it adds; the pre-push part is unchanged |
| `docs/developer-guide/release-pipeline.md:56` | Task 7 | version 7 and what it adds; the pre-push part is unchanged |
| `docs/user-guide/freshness-hooks.md:62` | Task 7 | version 6 at release 6.4.0, now version 7 and what it adds; the pre-push part is unchanged |

Also changed by Task 7 in `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, as the plan names them (they state which program names the guards see, not the version): line 84, the heading at 1494, the statement at 1496, the rows at 1696 and 1698, the row L41 at 2021, the row TD4 at 2033 and the defect row at 2044.

## Left as they are

| Hit | Reason |
|---|---|
| `tests/skills/test_issue_orca_worktree.py:2312`, `:2318`, `:2324`, `:2330`, `:2336`, `:2342`, `:2499` | Test inputs: an installed guard at an old version (0, 1, 3, 4, 5, 6, 2) that the claim check must refuse. |
| `tests/hooks/test_launch_level_guard.py:4957` | The loop text that builds each old stamp; no fixed version. |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:208` | History row (version 3 to 5); the plan says it stays. |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1113`, `:1486` | Each states version 5 as "the requirement at `master` commit 51f0c9a1": a dated record of that commit, already older than version 6 before this change. Listed as a follow-up with the final review's first Medium finding. |
| `docs/designs/sc-issue-launch-level-hook.md:36` | Design record ("Current L1 freshness requirement (#825)" at version 5); known hit of the plan; it reads as current, so it is a follow-up. Lines 100 and 261 name versions 2 to 4 as history of single changes. |
| `docs/designs/peer-coordinator-hook-feasibility-check.md:29` | Dated environment record of one check; known hit of the plan. |
| `docs/designs/issue-watcher-zero-setup-coder-handoff.md:64`, `:66` and `docs/designs/issue-watcher.md:1037` | Design records of the version 2 rollout. |

## Files outside the Files list of `./source.md`

None changed. Every file changed by Tasks 1 to 7 is in that list. `make sync-dev` rewrote the git-ignored generated copies under `.claude/`; they are not tracked and are never staged.
