# Ledger WA1
Anchor: 51f0c9a1 (untagged, version metadata 6.1.0). Install facts: /tmp/c-e2e-raw-run2.txt (run 2), cited in the docs as `docs/testing/master-51f0c9a1/c-e2e-transcript.txt` (plain code path, not a link, because the file does not exist yet).

## EDITED
| file | what changed (one line) | evidence (path:line at anchor, or command + result) |
|---|---|---|
| README.md | "seven" freshness hooks to six (+ the unregistered seventh script); upgrade section retitled, pinned `@v6.1.0`, saved-copies sentence rewritten (commands, rules, output styles, core, agents, templates saved; skills and hook scripts not; settings.json backed up every run; core/agent/template saving is master-only), retire summary for 6.0.0, 6.1.0 and master; one line pointing to cli-groups.md for asks, contract, estimate; AIRIS gateway line; documentation map extended; cli-groups line no longer says "in 6.0.0"; KNOWLEDGE.md and PROJECT_INDEX.md lines say what they are | `install_keep.py:1-10`; `install_hooks.py:35-49` + `grep -o freshness-.*\.sh hooks.json` = 6 registered; transcript lines 1217,1336,1503,1529,1531 (saved core 5, agents 37, templates 19, rule 1, output style 1); `superclaude mcp --list` output; `PROJECT_INDEX.md:3-4` |
| docs/getting-started/installation.md | badge and `--version` text to 6.1.0; retire sentence names three tags and the after-tag rule; new "How much is installed" table (tag v6.1.0 vs master); warning says which release saves which copies; new "Settings the installer fills in" section; Node row says 18+/20+ | transcript lines 67,88,134,185,223,253,312,313 (master) and 919,937,979,1033,1067,1094,1153,1154 (v6.1.0 tag); `user_settings_defaults.json:1-40`; `install_user_setup.py:230-288`; transcript lines 314 (27 entries added) and 1532; `install_mcp.py:510-525` |
| docs/getting-started/upgrading.md | retitled "Upgrading IronClaude"; which-version paragraph; `@v6.1.0` and commit-pin text; `git checkout v6.1.0`; table header; step 1 counts (master vs tag) and extra phases; expected version 6.1.0; doctor/list counts; retire tags v5.0.0, v6.0.0, v6.1.0; after-tag rule; "eight rf-* kept" now scoped to the v6.1.0 tag plus a "Removed after 6.1.0" bullet with the nine agents; master end-to-end record (6.1.0 and 5.0.0 upgrades); saved-copies "Only on master" bullet and clean-up result; new "From 6.0.0 to 6.1.0 and master" table; see-also link | `install_retired_data.py:3,11,31-41`; transcript 1546-1555, 1874-1898, 1910-1943, 2616-2651, 2655-2660, 2986-2997, 3000-3066; `commands/brainstorm.md:39,61,74`; `commands/pr-submit.md:47`; `skills/sc-reflect-protocol/SKILL.md:87`; `git merge-base --is-ancestor 4383597a9 v6.1.0` = not |
| docs/getting-started/quick-start.md | link text "Upgrading IronClaude"; expected version 6.1.0 | transcript line 29 |
| docs/reference/common-issues.md | version 6.1.0 (x2), link text | transcript line 29 |
| docs/reference/troubleshooting.md | version 6.1.0 (x3), "latest release" link text, `@agent-security-engineer` | `ls src/superclaude/agents/security-engineer.md`; transcript agents list line 173 |
| docs/reference/README.md | indexes review-panel-callers.md and review-panel-live7.md; complexity row no longer says "nothing reads it yet" | `ls docs/reference` (13 files, all listed now) |
| docs/reference/complexity-framework.md | status block, tier-rule section, consumers table and the "nothing is wired in" section updated: ISSUE-TIERS.md and rule 10 read the tier rule; other consumers re-checked | `core/ISSUE-TIERS.md:21-30`; `core/CLAUDE.md:43`; grep of sc-issue-protocol for the framework: no match; `refs/estimate.md:3,15,78-79`; `refs/claim.md:100`; `refs/commit-step.md` has no band |
| docs/user-guide/mcp-servers.md | Node 16+ to 18+ (context7, playwright, morphllm, troubleshooting x2) | `install_mcp.py:47,54,61,510-525` |
| docs/user-guide/codegraph.md | CHANGELOG line-number citations replaced by [5.0.0] heading names (6); explain.md line 51 to 55; `--unattended` and `--report-dir` added to the impact table and a sentence for graph | `CHANGELOG.md` headings "Added: codegraph in commands, skills and agents; ..." and "Added: codegraph installed by default (#323)"; `commands/impact.md:40-41`; `commands/graph.md:36-37,63-66`; `commands/explain.md:55` |
| docs/guides/reflect-cli-tools-guide.md | `--base` fallback is `integration`; table cell "auto-run the plan pointer" | `cli/reflect/config.py:41-44,90,104`; guide lines 328-330 |
| CHANGELOG.md | fixed launch-level guard stamp wording (2 at that change, 3 issue 825, 4 and 5 issue 1143, reads 5) and the `issue_criteria.py` path; 13 new entries at the top of [Unreleased] | `launch-level-guard.sh:10`; commits 594a5dfb0, 1dd334ccc, 2abfd19e1; `ls skills/sc-issue-protocol/scripts/issue_criteria.py`; entries: see below |

CHANGELOG entries added and their evidence: asks (issue 980, PR #1111; `asks --help`, `sweep/asks.py:1-17`, commit 49014b66e); contract (issue 954; `contract keep --help`, commit bc58154d6); estimate (issue 721, PR #1181; `estimate --help`, `refs/estimate.md:78-95`, commits c3850d0e8/bc5a7a435/1f9c5aac7); /sc:coordinator (issue 782; `commands/coordinator.md`, commit ffa317a32); /sc:spec-panel-stoprule (issue 877; `commands/spec-panel-stoprule.md`, commit d31dc295f); /sc:git and --commit-tasks (issue 326, PR #912; `commands/git.md`, `commands/implement.md:61`); /sc:issue --prepare, E-BLOCKED, route floor (issues 773, 1083, PR #850; `commands/issue.md:16,30,46-48`, `issue-pipeline route-floor --help`); pr-submit rounds (issue 1102, PR #1202; `commands/pr-submit.md:47`); reflect panel default (issue 1007, PR #1110; `SKILL.md:87`); six agents and explicit `model:` lines (issues 721, 877, 624, 963, 916; PRs #967, #705, #979, #1020; agent file descriptions); installer settings and Playwright off (issues 769, 764; PRs #1160, #778; `install_user_setup.py:62-66,230-288`); TypeSafe (issue 553, PR #882; `user_settings_defaults.json:72-81`).

## CREATED
| file | purpose | evidence base |
|---|---|---|
| (none) | | |

## GAPS (found, not fixed; why)
| item | evidence | why not fixed |
|---|---|---|
| `docs/developer-guide/documentation-index.md:107,125` still say "Upgrading to IronClaude 6.0.0" as link text | I retitled `upgrading.md` to "Upgrading IronClaude" (links still resolve) | not my file (another writer owns it) |
| `commands/help.md` says six process levels; routing guide has three | S2, S3 (G-03) | product text under `src/` |
| `PROJECT_INDEX.md` is a 4.3.5-era snapshot (S4 rows 56-62) | `PROJECT_INDEX.md:3-4`; no generator | out of scope (G-01); README now says it is an older snapshot |
| `docs/eval/*` broken links to `.dev/releases/...` (S4 rows 68, 69) | S4 | not my files |
| `docs/guides/RELEASE-GUIDE-INSTRUCTIONS.md:31-32` names deleted guides (S4 row 55) | S4 | not in my file list |
| `docs/reference/review-panel-callers.md:99` lists two tags for `install_retired_data.py` (S4 row 65) | `install_retired_data.py:3,11` has three | not my file |
| Onboarding deck line count and build commit (S4 rows 70, 71) | S4 | not my file |
| S4 d21 (issue-watch, issue-pipeline, sweep, observe changes: claim cap, approvers, `slo`, `latest.json`, pending list) has no CHANGELOG entry | only commit subjects seen, no code read | could not verify each user-visible effect in this pass; skipped on purpose |
| Launch-level guard versions 3 to 5 (issue 825, 1143) have no behaviour entry beyond the stamp wording | commit subjects only | not verified in code in this pass |
| Transcript arithmetic: scenario 2 reports 78 copies, 79 after the second install, 15 deleted, then 65 (79 - 15 = 64); scenario 3 104 - 36 = 68 vs 69 | transcript lines 1563, 1905, 1910-1942 and 3029-3066 | an `update` step ran between (SUMMARY `s2_update`, `s3_update`) and writes one more `settings.json.bak`; I quote no remaining total |
| The runner's "templates: 3 rules: 3" lines count top-level entries, not files | transcript lines 586, 1174; installer says 53 templates and 21 rules (lines 253, 312) | I used the installer's numbers; the brief's "3 templates, 3 rules" is not used |
| Plugin mirror `plugins/superclaude/hooks/hooks.json` differs from `src` hooks | S3 section 4 | out of scope |

## UNVERIFIED (claims left out or marked, and why)
- Numbers in `upgrading.md` taken from run 2 only: saved 5 core, 13 commands, 37 agents, 19 templates, 1 rule file, 1 output style; 15 copies removed by the narrow `find`; 46 agents with the kept `rf-team-lead`; 39 commands and 31 skills in the 5.0.0 upgrade before the two `rm`. They must match `docs/testing/master-51f0c9a1/c-e2e-transcript.txt` when it is written.
- The full four-command clean-up (agents, templates and core copies) was not run in the test; the page says only what the narrow command did. I did not run a deleting test (new coordinator rule).
- State of issues 898 and 930 on GitHub (complexity-framework consumers table says UNVERIFIED for 898).
- Whether Claude Code's own meaning of each settings key is as the names suggest (installation.md says the page does not explain them).
- Pull request numbers for `contract` (only the issue, 954, is named) and for `/sc:coordinator` and `/sc:spec-panel-stoprule` (issue number from the commit message).
