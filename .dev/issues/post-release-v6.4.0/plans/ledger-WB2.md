# WB2 ledger (post-release v6.4.0)

Writer WB2. Worktree /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0 (tree == tag v6.4.0). No git add/commit run.

## Files changed
- /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md: added "### 1.2 Refresh at tag v6.4.0" at the end of section 1.1 (after the "Not re-checked" paragraph, before the `---`). 17 lines added; 1.1 itself unchanged as the dated record of 51f0c9a1.
- /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/CONTRIBUTING.md: "Branch rule" paragraph (staging branch takes PRs only; one approving review into master, integration or staging).
- /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/testing/release/G08-coordination.md: line 90 now says `status` prints three module lines (`sweep`, `asks`, `coord_watch`).
- /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/testing/release/XC-cross-cutting.md: line 309 plugin-mirror absence counts added for v6.4.0 (19 commands, 26 skills, 25 agents, 5 hook scripts) next to the dated 10 Dec numbers.
- KNOWLEDGE.md: NOT changed (see declined).
- docs/testing/release/plugin-drift.md: NOT changed (no S4 row names a wrong line in it; its counts 22/7/20/15 re-counted and right).

## Live numbers re-computed at the tag (all match the S4 rows)
- WORKER-CONTRACT.md: `wc -l` = 552; rules WC-2..WC-21 present, no WC-1.
- Commands: 41 files (README excluded); `grep -l '^## Unattended mode'` = 25 (13 P1 + 10 P2 + spec-panel-stoprule + implement); 16 without: agent closeout coordinator git help issue pm post-release pr-submit release release-prep release-testing swarm-wizard sweep validate-tests worktrees.
- NEVER_AS_WORKER (tests/skills/test_worker_contract.py:1037-1053) = 15 entries; WORKER-CONTRACT.md:24 names the same 14 + pr-submit under D3. Only validate-tests is on neither list.
- launch-level-guard.sh:10 = version 6; orca_worktree.py:1021 GUARD_VERSION_LINE = version 6; launch-level-pre-push.sh:2 = version 4.
- wc -l: launch-level-guard.sh 977, launch-job-identity.sh 590, require-orca-worktree-agent.sh 358, hooks.json 203, install_hooks.py 622, orca_worktree.py 2293, issue_watch/launch.py 669.
- Plugin: 4 commands carry the section (implement, recommend, spec-panel-stoprule, workflow); plugins/superclaude/core has no WORKER-CONTRACT.md or CLAUDE.md; 15 plugin hook scripts of 20.
- `uv run superclaude engine status --root <scratch git root>` under `env -i HOME=/tmp/pr-640/work/WB2/home`: exit 0, three lines (sweep, asks, coord_watch); writes only .git. MODULES in cli/engine/registry.py:12-16 has the same three.
- `git ls-remote --heads origin staging` prints nothing (staging branch still absent on origin).

## Scan rows applied
- S4-050, S4-051, S4-052, S4-053, S4-054, S4-055 (plugin-mirror part: 4 commands, 15 hook scripts; the "7 of 15 byte-equality tests" half is NOT written, see gaps), S4-058 (done as a new 1.2, not an overwrite of 1.1), S4-059 (engine bullet).
- S4-044 (CONTRIBUTING.md).
- G08 line 90 defect (S5 finding 3 / S5:283).
- S4 section 4 last paragraph, XC-cross-cutting.md:309.

## Scan rows declined or not applied
- S4-056 (SUPERVISED line 1347), S4-057 (line 2229), S4-055 lines 1915 and 2256: they sit outside section 1.1, and the assignment says the rest of the file is a dated snapshot. Instead 1.2 states that item 9 of Section 5.7 and the "none of the three that remain" sentence describe older state. Gap logged below.
- S4-045 (CONTRIBUTING.md:74,78): S4 itself says no action.
- S4-082 (KNOWLEDGE.md): S4 says no action; I also grepped KNOWLEDGE.md for fix-cycle, version, branch-model and count claims: none tied to the delta. No edit.
- plugin-drift.md: no S4 row asks for a change.
- The task text says "CONTRIBUTING.md rows (6), KNOWLEDGE.md rows (5)". No scan file under /tmp/pr-640/scan holds those: grep of /tmp/pr-640 for CONTRIBUTING and KNOWLEDGE.md finds only S4-044, S4-045 and S4-082. I applied what exists and did not invent rows.
- The CONTRIBUTING.md wording about the staging branch states "an owner creates it, and it did not exist on origin at tag v6.4.0": verified live with git ls-remote (0 heads).

## New gaps found
- WB2/SUPERVISED: lines 1347, 1915, 2229, 2256 and 211 (1.1 table row "Plugin mirror") still carry older counts (4 files without section, "2 of 25", "five of 13", "none of the three that remain"). Evidence: S4-055..057 and my recount above. Remedy: owner decision whether to patch the dated snapshot body; 1.2 points readers to the newer numbers.
- WB2/SUPERVISED: the byte-equality-test count for plugin hook scripts (S4-055 says 7 of 15, tests/cli/test_install_hooks.py:733,792,858,869,977,1142,1160) was not re-verified by me, so not written.
- WB2/CONTRIBUTING.md:48: the `make verify-sync` bullet names only skills/agents/commands; `make sync-dev` also syncs hooks, templates and output-styles (Makefile:108,159-165; same as S4-018, S4-040). No row asked for it; left alone.
- WB2/XC-cross-cutting.md:309: "48 of its 143 twins" is the 10 Dec count; S4 section 4 says 48 files still differ but I did not re-count the 143 total (UNVERIFIED).

## Tests
- `uv run pytest tests/skills/test_confirmation_channels.py tests/skills/test_release_testing_baselines.py tests/skills/test_release_testing_record.py tests/skills/test_release_testing_file_tests.py tests/core/test_claude_md_routing_block.py -q -p no:cacheprovider`: 694 passed in 271 s, exit 0.
- No test reads CONTRIBUTING.md (grep tests/ for CONTRIBUTING: no hit). test_confirmation_channels.py reads the SUPERVISED reference.
