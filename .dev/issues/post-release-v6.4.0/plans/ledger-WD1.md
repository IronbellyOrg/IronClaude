# Ledger WD1 (D01-D04, v6.4.0)

Status: done. Tree == tag v6.4.0 (f06c16c616e3ad767b18319465cbd1cb9be7d78c, `git diff --quiet v6.4.0 HEAD` true).
Scratch: /tmp/pr-640/work/WD1/ (throwaway HOMEs; the real ~/.claude, ~/.local, ~/.codegraph were not touched).

## Guides written (all new files, old guides untouched)
- /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/testing/v6.4.0/user/D01-install-upgrade-doctor.md (666 lines): full rewrite of the old D01 with every count and every `T:` anchor re-pointed to docs/testing/v6.4.0/c-e2e-transcript.txt.
- .../D02-mcp-servers.md (347 lines): copy of the old guide, version/anchor/evidence edits only.
- .../D03-codegraph-graph-impact.md (446 lines): copy, version/anchor/evidence edits; Tier C marked UNVERIFIED.
- .../D04-routing-help-recommend.md (438 lines): copy, S5 items applied, new Step 4a and one new edge-case row.

## Plain-host runs done by WD1 (throwaway HOME, tree == tag)
- `--version`, `version`, `--help` (20 groups); `install --list` and `doctor` on an empty home (exit 1, 1/7; suffix present only when `.local/bin` is off PATH); `engine --help`, `engine status --help`, `engine tick --help`, `engine status --root <empty dir>` (3 lines, exit 0, writes nothing); 7 removed-group probes (exit 2; `tasklist` adds "Did you mean 'asks'?"); `install-skill` 4 cases (exits 1,0,1,0); `install_output_styles` into a throwaway home (2 installed: pragmatic-helper.md 9486 bytes, pragmatic.md 36122 bytes); `install_hooks()` into a throwaway home.
- D02: Tier A steps 1-11, Tier B steps 12-14 (real `claude mcp add` in the throwaway HOME, Claude Code 2.1.347) and both terminal edge cases through `script -qec`: every expected result reproduced.
- D03: Tier B steps 4-10, observed lines of step 16 and the stale-index edge case, with codegraph 1.6.2 in /tmp/pr-640/work/WD1/ic-d03.
- D04: Step 1, Steps 2 and 4 on the source files in src/superclaude/core, the counts for Step 10, Tier B steps 6-9 in /tmp/pr-640/work/WD1/ic-d04.

## Verdict items applied (S5 section b)
- BLANKET-1 on all four: title, anchor, Build lines, version strings, "[Unreleased]"/"1005 commits" arguments replaced by tag v6.4.0 / f06c16c6 / 6.4.0; the "v6.1.0 tag prints the same version" argument dropped.
- D01 Step 4: 19 -> 20 groups, `engine` after `doctor` (WD1 run of `--help`, T:41-61, main.py:597-599) plus a new check that `engine --help` and `engine status` answer.
- D01 counts: 38 -> 41 commands, 30 -> 33 skills, output styles 1 -> 2 (Steps 6, 7, 10, 11, 18, 19, 20, 25 and the version table); Step 8 detail `33 skill(s)` and `SuperClaude 6.4.0 installed correctly` (doctor.py:373,399).
- D01 saved-copy arithmetic, now MEASURED by the real run: upgrade from 6.1.0 = 91 (commands 14, rules 6, output-styles 1, settings.json 2, core 5, agents 37, templates 26, skills 0; T:1236-1689), 92 after the second forced install (T:1957), 93 after `update` (derived: 72 left at T:1994 + 21 deleted at T:1963-1966); Step 24 first count 84 (14+6+1+37+26) and 5 core, 4 settings.json copies left (those three figures are arithmetic on measured numbers, marked UNVERIFIED because the exact five-folder clean-up was not run). 5.0.0 path (edge-case row): 110 (commands 30, rules 6, output-styles 1, settings.json 2, core 8, agents 35, templates 28), 111, 75 left; removes 34 items, keeps 2; doctor exit 1 while kept, 0 after the two `rm`.
- D01 Step 25 (update.sh): `make sync-dev` output now Skills 33, Agents 45, Commands 41, Hooks 20, Templates 52, Output styles 2 (T:3438-3444); explained Hooks 20 (Makefile counts `*.sh`, one hook is `.js`) and Templates 52 (one template is `.contract`); noted `pragmatic_helper.py --check` (Makefile:159-162).
- D01 coverage gap: Step 10 checks `pragmatic-helper.md` and `pragmatic.md` are installed; Step 4 checks `engine`.
- D01 previously UNVERIFIED plain-host steps now observed: Step 5 (empty-home `install --list`/`doctor`), 13 (all 7 removed groups), 14 (`install-skill`).
- D02: `Commands: 38` -> 41 (line 14); Claude Code version 2.1.337 -> 2.1.347 with same wording; edge cases that needed a terminal are now observed.
- D03: BLANKET-1; precondition `Commands: 41`; Step 3 and Tier B evidence re-observed at the tag; Tier C (11-20) re-marked `UNVERIFIED (not run: needs a Claude Code session)`.
- D04: Step 1 (`Commands: 41`, `Skills: 33`), Step 10 (41 entries incl. the 4 release commands; 33 skills, 28 `-protocol`, the other 5 unchanged), HOW-WE-WORK.md cites `:326->:331` (small-change), `:327-328->:332-333` (simple-plan, feature-existing), `:325->:330` (ask); level-table markers 11/25, header 13, rows 15-17, Hard limit 19 re-verified unchanged; known "six levels" defect re-verified at help.md:3,65,73,103, recommend.md:74, sc-recommend/SKILL.md:226 (and :52, added); coverage gap: new Step 4a (release rows at HOW-WE-WORK.md:237-239, 306-308, 357-358; `grep -c human-test` = 0) plus a Tier C edge-case row for a release request, UNVERIFIED.

## Items declined / corrected, with evidence
- S5 says `Commands: 38 available` is at "lines 40, 437, 440" of D03. Wrong: D03's only `Commands: 38` is in Preconditions (old line 14); lines 40, 437, 440 hold version strings. Handled as BLANKET-1.
- S5 D04 says "`release` workflow row :357". Line 357 is the routing-table row `release-boundary` (for /sc:release-split). There is no routing-table row for /sc:release, /sc:release-prep or /sc:release-testing; they sit in section 3.13 (lines 237-239) and "Other commands" (306-308). Step 4a records the real layout. The `post-release` row at :358 without a human-test surface is correct.
- DEFAULT_PARAMETERS in D02 Step 8: the WD1 run printed the real JSON value, but tests/docs/test_tavily_doc_alignment.py forbids restating it. Restored the master-51f0c9a1 wording (shortened value, "canonical value is in src/superclaude/mcp/MCP_Tavily.md") on the coordinator's instruction. `search_depth` and `max_results` do not occur in docs/testing/v6.4.0/user/D01-D04.

## New gaps found (workstream D)
1. HOW-WE-WORK.md has no routing-table row for `/sc:release`, `/sc:release-prep`, `/sc:release-testing` (only `release-boundary` and `post-release`), so `/sc:recommend` for "publish a release" has no matching row. Evidence: src/superclaude/core/HOW-WE-WORK.md:330-359 (row ids), 237-239, 306-308. Remedy: owner decision to add rows (product text, not edited).
2. "six levels" wording also at src/superclaude/skills/sc-recommend/SKILL.md:52 (old guide listed only :226).
3. `update.sh` needs `uv` plus network or a warm cache at the `make sync-dev` step (`pragmatic_helper.py --check`); the real run downloaded pygments (T:3431-3437). Not stated as a requirement in docs/getting-started/upgrading.md (WA3 owns that file; for them).
4. After the documented clean-up 72 (from 6.1.0) and 75 (from 5.0.0) saved copies remain (agents, templates, core files, settings.json), because the clean-up covers commands, rules and output styles only. Matches the plan seed.
5. Still UNVERIFIED (not run), with the reason in each guide: D01 Step 15 (pipx route to v6.1.0), Step 26 (no pipx), Step 12 managed value below 90, the codegraph-failure edge cases; D03 Step 2 output wording of `claude mcp get`; D02 Tier C 16-17 (gateway key, login); D03 Tier C 11-20 and D04 Tier C 10-16 (need a Claude Code session).

## Tests run
- `uv run pytest tests/docs -q`: 145 passed, 1 skipped (run after the D02 Tavily fix, twice, same result).
- `uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_post_release_contract.py tests/skills/test_post_release_manifest.py -q`: 341 passed.
