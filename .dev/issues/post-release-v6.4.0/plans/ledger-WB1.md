# Ledger WB1 (writer WB1, /sc:post-release v6.4.0)

Status: complete. Tree == tag v6.4.0 (f06c16c61). Every claim edited was re-read against live source in the tree; discipline tags used: [CODE-VERIFIED], [CODE-CONTRADICTED], [UNVERIFIED]. No file outside docs/developer-guide/ was edited; nothing inside the sha256-pinned four-backtick blocks of technical-architecture.md was changed. No em or en dashes were added.

## Files changed (all under /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/developer-guide/)

| File | Change |
|---|---|
| review-severity-rule.md | Retitled "3-Fix-Cycle Cap"; anchor moved to tag v6.4.0; S1-S5 line cites moved to pragmatic.md:318-322 / :317 / :314-315 / :323-324 (the `<!-- helper:begin -->` marker lines moved them; find bullets by `S_OPENINGS`); table header and S2 row (workflow exception); loop diagram redrawn for 4 reviews; B1-B5 kept as the 5.0.0 record with a 6.4.0 note (issue 1319); /sc:workflow plan review keeps its own 2-cycle blocker cap (remediation.md R1, "Fix cycles" paragraph); test row (f) now "above 3, allowlist empty"; open question replaced by "resolved"; hooks.json:169-177 and install_hooks.py:66-68 cites |
| technical-architecture.md (outside the pinned fences only) | Counts re-anchored to v6.4.0 (45 agents, 41 commands, 33 skills, 20 hook scripts; v6.1.0 had 48, 34, 26, 17); tree comments (41 commands, 33 skills, release.md, sc-release-testing-protocol); new paragraph on the generated pragmatic-helper.md and the `make sync-dev` / `verify-sync` gate; CLI list is 20 groups incl. `engine` with a link to sweep-engine.md; hook-script anchor; fence-staleness note re-anchored with a fourth item (fences still say v6.1.0 while pyproject says 6.4.0) |
| sweep-engine.md | Tag-check line; `coord_watch/module.py` named as the third SPEC; `send_runner`/`read_runner` cited in `coord_watch/policy.py`; coord_watch prints health; new paragraph "What the sweep module reads and publishes" (7-day Run-ledger cutoff, 4 MiB / 1 MiB chunk / 32 MiB transcript limits and `scan cap`, `excluded_rows` and `coverage_excluded`, quiet tick with `QUIET_MAX_AGE_S` 1800 s and `keep_newest`) |
| sweep-engine-runbook.md | Results table marked a dated host record, UNVERIFIED as the present host state; note that `engine` ships in every build from the tag |
| orchestration-cli-internals.md | "master only" frame replaced by v6.4.0; anchor; main.py line cites (591, 595, 599 engine, 612); `asks/policy.py` and `asks/module.py`; `--run` default (bound Run, else the one `COORD-<repo>` Run); sweep timeouts (110 s send; check budget 90 s, floor 30 s); exit codes for an unresolved Run; `last_scan_recorded`, `unknown_rows`; `project_key` rule; resolution `coverage_excluded` |
| lifecycle-matrix.md | "master only" replaced; "16 case ids" re-counted with `pytest --collect-only` [CODE-VERIFIED]; fresh-session row clarified (relay gets no `--run` and passes the found Run to the sweep; asserted at tests/lifecycle/test_launch_paths.py:299-310); measured numbers added for the tag |
| paid-tests.md | Anchor to v6.4.0; tests/paid is in v6.4.0; free-run count 164 passed, 8 skipped (run); first paid run of issue 1118 and the `--id` fix (`Suite.net_runs`) |
| SuperClaude-Developer-Guide-Commands-Skills-Agents.md | Last Updated 2026-12-15; converted commands 23 -> 25 (adds P4 `implement` and POST_P2 `spec-panel-stoprule`; UNATTENDED_EXPECT has 25 keys, run); anchor wording for coordinator Wave 0, ALLOWED_ORCA, SECTIONS (13), complexity values; sweep package lists five later modules (adds `module.py`, `contract.py`); section 8.5 plugin note re-anchored to 6.4.0 and records the hand-kept `plugins/superclaude/` mirror (22 / 7 / 20 / 15) |
| contributing-code.md | Source tree adds hooks/, rules/, templates/, output-styles/, pr_submit/; tests line; `make sync-dev` comment adds output styles and the helper gate; PR approval sentence names the release, staging and development branches |
| branch-protection-multi-repo.md | "Private repositories" note states revision 2 of the issue 839 record (option C chosen 2026-12-14, awaiting posting and confirmation); new paragraph on which branches `apply_org_rulesets.py` protects (roles file, `fixed_branches`, `branch_set`) |
| documentation-index.md | Rows S4-012/014/015/016/017; links to sweep-engine.md, sweep-engine-runbook.md and the five WB3 files; branch-model paragraph (three roles; staging not on origin; CLAUDE.md still describes two branches); issue 839 wording |
| README.md | Review-rule bullet (three cycles), branch-protection bullet (fourth ruleset), notes "(added after tag v6.1.0; in tag v6.4.0)", new bullets for sweep-engine, runbook, private-repo-protection-decision and the five WB3 files |
| session-memory.md | Re-anchored to the tag (cited files unchanged between 51f0c9a1 and the tag; citations spot-checked); a fourth "memory" store row for `docs/memory/reflect/deviation-patterns-<slug>.md` |
| release-procedure.md, branch-protection.md, testing-debugging.md | Read against the code, no change needed [CODE-VERIFIED]: release.sh subcommands, nine legs of release_prep.py, role file, branch-protection.md anchors; testing-debugging.md carries no count or anchor that the delta made stale |

## Scan rows applied

S4: 001, 002, 003, 004, 005, 006 (re-anchor plus fourth item), 008, 010, 011, 012, 013, 014, 015, 016 (adapted, see below), 017 (README and the Branch Protection purpose line; the index line 197 is pinned, see declined), 018, 019, 020, 021, 022, 023, 024, 025, 026, 027, 030, 031 (re-run: 164 passed, 8 skipped), 032. S4-034 verified, no change.
S1: 28, 29, 30, 31 (as S1-06), 32, 33, 34, 35, 36 (orchestration-cli-internals); 37, 38 (counted: 16), 39 (lifecycle-matrix); 40, 41, 42 (sweep-engine). The content of S1-19, C09, C11, C12 (transcript limits, `excluded_rows`, quiet tick) is written into sweep-engine.md; their user-guide targets belong to WA1.
S2: 10, 11, 12, 13, 17 (Developer Guide). S3: X1 (covered by S4-020 to 026).
Found by reading, not an S row: session-memory.md reflect store; branch-protection-multi-repo.md private-repo note and branch-set note; sweep-engine-runbook.md results-table caveat.

## Rows declined or not applied

- S4-007: inside the pinned fences; not edited (covered by the note of S4-006).
- S4-017 at documentation-index.md:197: I first added "(a fourth, protect-staging ...)" to the line "Branch Protection - Rulesets for master, integration and v* tags; apply, check, break glass". tests/org_rulesets/test_page.py pins that exact line, the test failed, and I reverted that one edit. The fourth ruleset is stated at the other index entry and in README.md.
- S4-016: text adapted. Confirmed live that `git ls-remote --heads origin staging` prints nothing (origin = IronbellyOrg/IronClaude). The paragraph states the three roles, that staging was not on origin at the tag, that v6.4.0 was cut integration -> master, and that CLAUDE.md still describes two branches. CLAUDE.md not edited (owner decision, see gaps).
- S4-028, S4-033: no action by design (verified).
- S4-040 to 045 (CLAUDE.md, CONTRIBUTING.md), S4-050 to 059 (SUPERVISED reference): not my files. S4-060 to 071 (docs/designs): never edited. S4-080 to 082 (docs/memory, KNOWLEDGE.md): not my files. S4 M5, M6, M8: not mine (WB3 declined M5 as a gap).
- S1-43 (host state in sweep-engine.md:5-7 and the runbook table): UNVERIFIED, needs the host; the runbook now says so at the top of its results table.
- S1-44: a code-comment defect (see gaps), not edited.
- S1-45 to S1-54 and S2 rows on other files: other writers.

## New gaps found

| Workstream | Gap | Evidence | Remedy |
|---|---|---|---|
| B (owner decision) | CLAUDE.md:128,135 describe the two-branch flow (master <- integration); the staging role is defined in files and the run sheet is unexecuted | .github/branch-roles.conf:5-8; `git ls-remote --heads origin staging` empty on 2026-12-15; release-procedure.md:24 | Owner decides timing; CLAUDE.md not edited; documentation-index.md now states both facts |
| B (owner decision) | technical-architecture.md fences still say v6.1.0 / Version 6.1.0 and name three dependencies, `docs/plugin-reorg.md` and `tests/pm_agent/` | note before the first fence; pyproject.toml:7 and :34-43 | Needs the issue 769 owner's yes plus a refreshed pin in tests/core/test_project_claude_md_absolute_rules.py |
| product | src/superclaude/cli/engine/cli.py:3-5 docstring says "Nothing starts `engine tick` in Stage 1: no crontab line", while a host cron line has run it since 2026-12-14 | engine/cli.py:1-7 vs sweep-engine.md:5-7 | Edit the docstring: nothing in the package starts the tick; a host cron line does (src only, then `make sync-dev` if mirrored) |
| product | `.claude-plugin/plugin.json` at the repo root says version 4.3.0 | .claude-plugin/plugin.json | Owner: refresh or retire (carried-forward metadata) |
| docs | SuperClaude-Developer-Guide-Commands-Skills-Agents.md (2,228 lines) was read only where an S row or a grep pointed; UNVERIFIED beyond those lines | that file | Full line-by-line pass in a later run |
| docs | sweep-engine.md is still titled "(issue 1210, Stage 1)" and its follow-up table is a dated tracking record, partly overtaken | sweep-engine.md FU table | Owner: retitle or split into a stage-1 record and a current guide |
| cross-writer | tests/docs/test_tavily_doc_alignment.py::test_docs_no_default_params_duplication fails on docs/testing/v6.4.0/user/D02-mcp-servers.md (WD-owned) | pytest output; WB3 ledger item 8 | The D02 writer points to MCP_Tavily.md instead of copying DEFAULT_PARAMETERS values |

## Tests run

All with `uv run pytest ... -q -p no:cacheprovider` in the worktree.
- Final run after the last edit: tests/core (incl. test_project_claude_md_absolute_rules.py, which pins the fences of technical-architecture.md), tests/org_rulesets, tests/engine/test_runbook.py, tests/docs/test_private_repo_protection_decision.py, tests/docs/test_branch_protection_rulesets.py, tests/skills/test_review_severity_rule.py: 580 passed, 2 skipped.
- Earlier combined run (adds tests/skills/test_release_protocol.py, tests/skills/test_implement_severity_static.py, all of tests/docs): 482 passed, 3 skipped, 2 failed. One failure was tests/org_rulesets/test_page.py, caused by my edit at documentation-index.md:197 (reverted, now green). The other is the Tavily test above (not my file).
- Measurement runs for numbers placed in the docs: `tests/lifecycle tests/asks tests/sweep tests/paid` 1667 passed, 8 skipped (38.7 s); `tests/lifecycle` 52 passed (24 s); `tests/paid` 164 passed, 8 skipped; `tests/lifecycle --collect-only` 52 items, of which 16 are the matrix case ids.
- Link check: every relative `.md` link in README.md and documentation-index.md resolves to a file in docs/developer-guide/.
