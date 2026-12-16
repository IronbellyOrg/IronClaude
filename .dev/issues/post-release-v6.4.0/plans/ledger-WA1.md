# WA1 ledger: user docs (cli-groups, orchestrator-mode, observer, run-ledger, session-management, ccsession, reference README/troubleshooting/common-issues)

Status: DONE. Tree == tag v6.4.0 (`git diff --quiet v6.4.0 HEAD` before work). `uv run superclaude --version` = `SuperClaude, version 6.4.0`; `superclaude --help` lists 20 groups.
All paths under /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/.

## Files changed
- docs/user-guide/cli-groups.md: intro re-framed to tag v6.4.0 (20 groups, no 6.2.0/6.3.0 tag); all "master only" labels replaced by "new since 6.1.0"; new table row and new `## superclaude engine` section (tick, status, three modules, root rules, quiet tick, real `engine status` output); sweep (7-day cutoff, engine pointer), issue-watch (launch-account default, operation id, status lines), issue-pipeline wording, review cap 4, asks (`--run` default, unresolved-Run exits, check budget, `coverage_excluded`), contract exit codes.
- docs/user-guide/orchestrator-mode.md: labels; never-as-worker list (+ /sc:release, /sc:release-prep); WC-16 wording (read latest.json when fresh, else /sc:sweep); git reads (4 allowed calls); retention with engine tick; transcript-read limits bullet; ask-net precheck; "At master" -> "In 6.4.0".
- docs/user-guide/observer.md: latest.json also rewritten by engine tick; newest pair kept; 1200 s = four 300 s intervals; schedule bullet now names `engine tick` and keeps the `sweep run` cron as the pre-engine way; host-fact sentence of 2026-12-03 removed.
- docs/user-guide/run-ledger.md: label; engine tick always reads the ledger; Orca CLI lookup order of `sweep ledger`.
- docs/user-guide/ccsession.md: three "master 51f0c9a1 / after v6.1.0" phrases replaced by tag wording (typed confirmation and `--yes` new in 6.4.0). Not an S1 row (S1 did not read it); verified: `ccsession --help` at the tag matches the doc's option list, and the v6.1.0 script has no "type the number" text.
- docs/reference/common-issues.md, docs/reference/troubleshooting.md: version string 6.1.0 -> 6.4.0 (5 places), parenthesis now "(the `v6.4.0` tag prints it)".
- docs/user-guide/session-management.md, docs/reference/README.md: no change needed (checked, see below).

## Scan rows applied (each re-verified against live source/--help at the tag)
S1-01, S1-02, S1-03, S1-04, S1-05, S1-06, S1-07, S1-08, S1-09, S1-10, S1-11 (cli-groups); S1-12, S1-13, S1-14, S1-15, S1-16, S1-17, S1-18, S1-19 (orchestrator-mode); S1-20, S1-21, S1-22, S1-23 (observer; doc side only); S1-25, S1-26, S1-27 (run-ledger); S1-53 (reference). S3: X4 (engine entry in cli-groups.md), plus the C17/C18 clauses (S1 coverage rows) in the issue-watch intro.
Verified details: engine/cli.py:38-137 (options, exit codes, health 600 s), engine/registry.py:13-17, worker.py:513-526 and :529-586 (status words, root tokens), worker.py:384-429 (env), sweep/module.py:147-234 (quiet tick, 1800 s), coord_watch/module.py:145-158 and send.py/policy.py (`--type status`, `--from coord-watch`), asks/commands.py:51-132, asks/store.py:11-18, sweep/commands.py:548-600, probes.py:99-128, contract.py:35-216, issue_watch/cli.py:193-210, cycle.py:133,327,660-678, launch.py:548-580, review default cap 3 at v6.1.0 vs 4 now, WORKER-CONTRACT.md:24 and WC-16, commands/sweep.md Triggers section. Real commands run in a throwaway HOME: `engine --help`, `engine tick --help`, `engine status` (text and --json), `engine tick --root /nonexistent` (exit 2), `engine tick --module asks` (exit 2). `engine tick` itself NOT run (it can send a real wake); the doc says so and marks its live behaviour UNVERIFIED.

## Rows declined or no change
- S1-24 (observer.md:9): no change; claim holds (sweep run never uses bare orca). The second clause went into run-ledger.md per S1-27.
- S1-45..S1-52 (CHANGELOG.md, README.md, docs/releases): not my files (WA4 / release note owner).
- S1-28..S1-44 (developer-guide files): WB1.
- S1-54 and docs/reference/README.md: index lists all 12 files in docs/reference and all links exist; no CLI claim.
- session-management.md: no stale claim found (no master / 6.1.0 wording; the ccsession flags it quotes match the tag `--help`).
- S1-23 code half (`observe --help` text "two intervals of the 10 minute sweep job"): product text, not edited; see gaps.

## New gaps found (not edited)
1. Product text, `observe --sweep-max-age` help (src/superclaude/cli/observe/): says "two intervals of the 10 minute sweep job"; the engine cadence is 300 s. Remedy: reword to the engine cadence. The doc now states both.
2. src/superclaude/cli/engine/cli.py:3-5 docstring says "Nothing starts `engine tick` in Stage 1: no crontab line"; docs/developer-guide/sweep-engine.md:115 says a host cron line has run it since 2026-12-14. Remedy: "Nothing in the package starts it; a host cron line does."
3. docs/releases/v6.4.0.md and CHANGELOG omit the `engine` group (S1-45/46): WA4 for CHANGELOG; the release note is published and not edited.
4. Whether the host crontab runs `engine tick` today is host state (runbook), not verified here; the docs say only that nothing in the package installs the line.
5. docs/reference/troubleshooting.md:159-163 (saved copies of command, rule, output-style, core, agent, template files; none for skill folders and hook scripts) is consistent with the tag and was left alone.

## Tests run
- `uv run pytest tests/skills/test_implement_unattended.py tests/skills/test_worker_contract.py -q` (the only tests that name one of my files: orchestrator-mode.md in `_NO_REMOVAL`): 1611 passed, 15 skipped. The `test_files_with_additions_only_lose_no_line` cases (including orchestrator-mode.md) are SKIPPED ("the unattended feature is already in the merge base"), so they did not judge my removal of the "(master only)" labels; no test pins that wording.
- No test reads cli-groups.md, observer.md, run-ledger.md, ccsession.md, session-management.md or the three reference files.
- No em or en dashes added; no secrets; nothing written outside my nine files, the ledger and /tmp/pr-640/work/WA1/.
