# Review 4: reuse check (design section 21 and its ripples)

Reviewer: independent, read-only (one output file; scratch scripts only under /tmp/rv4, outside the repo). Date: 2026-12-11. Repo HEAD ae79e8ca6 plus the uncommitted edits to design.md and summary.md.

## Scope checked

Changed parts of `design.md`: section 0 (row "Reuse of existing skills and tools"), 1 (model paragraph), 3 (D3.3 step 3), 5 (D5.2 to D5.6, D5.9), 6 (D6.1, D6.6, D6.7, D6.9), 7, 10 (items 2 and 3), 12 (items 11 to 13), 15 (rows 25 and 29 to 34), 16 (rows 14, 18, 19, heading "7 added"), 17 (new bullets), 21 (whole). Changed parts of `summary.md`: section 2b, questions 14, 18, 19, section 9 first sentence, edited lines in sections 1, 2, 3.

Method: read the four reuse reports and the brief, then opened the real files and, where a claim was a behaviour, ran it (read-only):
- ran `comment_scan.py` on four fake files (a `ghp_` token, an `sk-ant-` token, a short `sk-ant-FAKE1`, an `ANTHROPIC_API_KEY=` dump);
- re-ran the A6 predicate (`_GH_CMD`, `_command_lines`, `_repo_scoped` of `tests/pr_submit/test_static_grep.py`, with `issue` and `label` added) over `src/superclaude/**/*.sh` and `*.md`;
- recounted plugin twins with `cmp`, recounted commands, skills, agents, hook scripts, `main.commands`, the installer list functions, the eval suites;
- ran `gen_retired_install_data.py --check`, `gh issue create --help`, `gh api orgs/<fork org>/issue-types`;
- grepped the tests for every hook name to test the "9 hooks without a behaviour test" claim.

Verdict samples (a, b, c) checked against the real repo: 27 (list in Verified OK). Greps: the count of em and en dashes is 0 in design.md and summary.md; `grep -nE '\b(integration|master)\b'` prints nothing for both.

## Findings

No Blocking finding. Eight Medium findings (F1 to F8) and the Notes below. Each Medium is a real weakness that no named decision, no number the design rests on, and no safety boundary depends on; the reasoning for each is given so the caller can regrade.

### F1. Medium. The CI poller prints `clean` for a pull request with no checks, and the design does not say so
- Where: design.md:87 (D3.3 step 3), design.md:536 (section 21 row `promote.sh run`), design.md:113 and design.md:451.
- Evidence: `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:99-104` sets `state` to `clean` when the checks array is empty (`if length == 0 then "clean"`). It stays `polling` only when a read failed (`:106-108`). The design describes the output as "state `polling`, `clean` or `findings`" and says the refusal `checks_not_green` fires on "red, or no run listed in 30 minutes".
- Consequence: a loop that waits until `state` is not `polling` would see `clean` on the first poll of a staging pull request that has no `Tests` run (the situation D3.5 says exists until P3 lands) and would go on to merge with CI never having run. The design's stated behaviour (wait, then refuse) is right, but the reuse claim "step 3 loops `poll-ci-checks.sh`" hides that the loop must also require a non-empty `checks` list that contains the `Tests` workflow (the JSON has a `workflow` field, `:81`). Nothing breaks if the builder reads the script; the text should say it.
- Fix: add one sentence to D3.3 step 3 and to the section 21 row: "an empty `checks` list prints `clean`; the loop treats it as not yet run".

### F2. Medium. "9 hooks have no behaviour test" is 8; `sc-recommend-phase0` has one
- Where: design.md:171 (D5.4 reuse-first bullet), design.md:560 (section 21 gaps), design.md:416 (section 15 row 32, "the 14 hooks"), summary.md:35 and the summary's "9 hooks untested of 23, 14 tested".
- Evidence: `tests/skills/test_sc_recommend_routing_contract.py:30` sets `_HOOK` to `src/superclaude/hooks/scripts/sc-recommend-phase0.sh`, and the test at about `:402-415` (`test_hook_is_fail_open_and_matches_only_recommend`) runs it with `subprocess.run(["bash", str(_HOOK)], input=stdin ...)` and asserts the exit code and output. A grep of `tests/` for the other eight (`freshness-session-start`, `-user-prompt`, `-post-read`, `-subagent-stop`, `-file-changed`, `reject-workspace-writes`, `session-init`, `pragmatic-subagent.js`) finds only the install tests (`tests/cli/test_install_hooks.py`, `tests/unit/test_cli_install.py`) and, for `reject-workspace-writes`, `test_verify_sync_hooks.py` and `test_validation_gate.py`. Reader D saw this file (reuse-D.md line 77 lists it as "named only") and still counted the hook as untested.
- Consequence: the true figures are 8 untested and 15 tested. The effect is one redundant new Tier B step for `sc-recommend-phase0` and a wrong number repeated in four places. Graded Medium because nothing breaks and no coverage is lost; if the caller reads "a quoted number the deliverable rests on" strictly, this is the finding to regrade.

### F3. Medium. The A6 count is 9 by the stated method, not 8; and the reused predicate rejects the `gh api user` call the new scripts make
- Where: design.md:190 (A6), design.md:556, summary.md:15 and :33.
- Evidence (count): I ran the helpers of `tests/pr_submit/test_static_grep.py` with `issue` and `label` added over `src/superclaude/**/*.sh` and `*.md`. Total 85 lines (matches), unscoped 9 (design says 8). The ninth is `src/superclaude/skills/sc-issue-protocol/refs/prepare.md:43` (`fix: gh auth refresh -s project`, a message line inside a fenced block, the same kind as the `launch-level-guard.sh` message strings the design lists). The other eight match the design's list (`launch-level-guard.sh:72,77,84,696`, `changelog_maintenance.md:138`, `settle.sh:659`, `poll-ci-checks.sh:72`, `branch-landed.sh:121`).
- Evidence (predicate): `_repo_scoped` (`test_static_grep.py:107-133`) accepts `--repo`, `gh repo view`, or `gh api` with `repos/` or `graphql` only. The design's A6 text says the scan accepts "a `gh api` path of `user`", and D4.2 and D9.2 make `gh api user -q .login` calls in the new scripts. Under the reused helper those lines would be flagged. The design lists "three changes" (add `issue` and `label`, scan the whole tree, decide about prose); a fourth (accept the `user` form) is needed or the new scripts fail their own scan.
- Consequence: the baseline file the build writes will list 9 and need one extra rule edit; no decision changes. Medium because "8 of 85" is quoted in four places and cannot be reproduced exactly.

### F4. Medium. The answer to "who calls `/sc:closeout`" misses the coordinator's written post-merge duty
- Where: design.md:564, summary.md:50.
- Evidence: the text says "Elsewhere in the repo only the coordinator names it: `sc-coordinator-protocol/SKILL.md:67` and `commands/coordinator.md:74`, but that wave is a placeholder (`refs/closeout.md:3-6`) ... so no skill calls it today". Those three cites are right (checked: `SKILL.md:67` is the wave 8 row, `coordinator.md:74` the table row, `refs/closeout.md:3-6` the placeholder text; `superclaude coordinator` is absent from `src/superclaude/cli/`; `superclaude orchestrator report-entry` is absent and `settle.sh:1174-1176` prints `ENTRY escalated why=surface_absent`). But `src/superclaude/core/WORKER-CONTRACT.md`, "Post-merge finish" (about lines 455-471, and the "Closeout" bullet at :451), is a live written duty: at each wake the coordinator runs `branch-landed.sh`, on `MERGED` asks the person "Run `/sc:closeout <PR>`?", and only the person's yes starts it; it then handles done, not done (hand-back), `partial` and `stopped` results. `core/HOW-WE-WORK.md:366` has the owner running it by hand after the merge. Reader C cites only `WORKER-CONTRACT.md:107` and `:451` and calls them "contract text, not a caller".
- Consequence: the literal claim "no skill calls it" holds, but the owner's question is answered as if nothing in the repo is meant to run it. The real callers are a person and the coordinator duty, both gated on the person's yes. D7 has the release-testing session call it once per fix with no per-fix yes and does not say who authorises that. `commands/closeout.md:23` allows "the orchestrator calls it after a merge", so it is permitted; the design should say so and name the authority (the owner's `/sc:release-testing` run) in one sentence.

### F5. Medium. The new waiver rule (owner's words quoted) is not in D6.4's definition of `WAIVED` or in the negative cases of section 13
- Where: design.md:223 (D6.4 `WAIVED`), design.md:234 (D6.7), design.md:341 (section 13 item 5).
- Evidence: D6.7 says a comment with no quoted words or no reason is ignored and the row stays `MISSING`. D6.4 says `WAIVED` needs "a `WAIVE` comment for `H` with a non-empty reason". Section 13 item 5 lists "a waiver with no reason" but not a waiver with no quoted words. These are the cases that close issue 429.
- Consequence: the script that computes the verdict is specified in two places that differ, and the acceptance list does not test the new rule. D6.7 governs by its wording, so this is a gap in specification and tests, not a contradiction of any decision. D6.2, D6.9 case 4 and summary.md:59 agree with D6.7.

### F6. Medium. The evidence format (`RESULT` and `FINDING` lines) is not judged in section 21, and section 15 row 34 points to a verdict that is not there
- Where: design.md:418 (row 34: "`findings-v1` for FINDING lines ... (section 21 says which)"), design.md:529-558.
- Evidence: `grep findings-v1 design.md` finds only row 34. Section 21 has rows for "Grading rule text" and "Blind grading" but none for the evidence format (mechanism M2). Reader B judged it (reuse-B.md, first table row: `RESULT` is (c), `FINDING` can reuse the `findings-v1` field names in `src/superclaude/cli/review/findings.py`, which exists) and wrote "the design did not mention either format".
- Consequence: the owner's order asks for each mechanism judged a, b or c; M2's format is the one mechanism with no row, and the pointer in row 34 is false for `findings-v1`. The decision (do not use `findings-v1`) is defensible; the reason is just not where the text says it is.

### F7. Medium. A reader finding the design did not carry over: `superclaude reflect run` is headless
- Evidence: `src/superclaude/cli/reflect/commands.py:55-62` says `reflect run` launches `/sc:reflect --mode post` "as a top-level `claude --print` subprocess"; `--dry-run` exists (`:283-287`). D5.4 gives every top-level CLI command "one read-only run" at Tier B, and `reflect` is in G03. A literal step would break the 16 Nov ruling, and the section 13 item 2 text check (the strings `claude -p` and `claude --print`) would not catch it because the step text would say `superclaude reflect run`. Reader B raised it (reuse-B.md, Surprises item 5); `grep 'reflect run' design.md` finds nothing.
- Fix: the G03 entry names `reflect run --dry-run` or `--help` only.

### F8. Medium. Section 21 states one search result more broadly than the files allow
- design.md:535: "Searched `merge-tree`, `is-ancestor`, `match-head-commit` ... over `src`, `scripts`, `Makefile`, `.github`, `tests`, `doctor.py`: none". The same row names `probe-merge.sh:216`, and the tree also holds `src/superclaude/pr_submit/conflicts.py` (a `merge-tree --write-tree` output parser, `:494`), `sc-git-protocol/scripts/vcs_plan.py:2776` (a `merge-base --is-ancestor` wrapper) and `scripts/worktree_cleanup.py:1775`. The verdict (c) is right (nothing compares trees or gates a promotion), and reuse-C.md lines 23 and 48 say it precisely. Reword to "none that gates a promotion or compares trees".

## Verified OK

Section 21 claims against the real files (27 verdicts and facts, mixed a, b, c):
1. `poll-ci-checks.sh` is one poll, one JSON line, state `polling|clean|findings` (`:2-10`, `:99-104`, `:124-130`, exit 0). Verdict (b) holds (but see F1).
2. `comment_scan.py`: refuses `ghp_` (36 chars) and `sk-ant-api03-...` (exit 1, prints the kind only, never the text); passes `sk-ant-FAKE1` and an `ANTHROPIC_API_KEY=`/`GH_TOKEN=` dump (exit 0), because the `assignment` pattern's `\b` does not fire inside `ANTHROPIC_API_KEY` (`comment_scan.py:21-30`). Verdict (b) holds as written in D6.1.
3. `branch-landed.sh` takes its verdict from the pull request state, prints `base=`, and its `match=` compares file names only (`:8-14`, `:29-40`, `:159-194`). Section 21's "weaker than `M^2` and the tree" is true.
4. `probe-merge.sh:216` is `git merge-tree --write-tree -z HEAD "$BASE_SHA"` and only reports clean or conflict.
5. `c-e2e-run.sh` is 214 lines, tag-bound at lines 23, 86, 134, 190, needs `$WT/.venv` (:24), runs under `env -i` (:48). Verdict (c) and "copy, not edit" hold.
6. Installer saves a copy: `install_core.py:79-89` (`backup_if_differs` before `shutil.copy2`).
7. Eval suites: `_NullLifecycleExecutor` at `cli/eval/commands.py:1357`, factory returns it at `:1386-1403`, warning at `:1879-1885`; 15 suite files, each containing `no_pty: skip`.
8. `/sc:closeout` flags: `<PR> [--issue <N>] [--dispatch <id>] [--entry-key <key>]` (`commands/closeout.md:9,28-38`); "for a person or the orchestrator, never a worker" (:19) and "the orchestrator calls it after a merge" (:23). The `entry` item needs `superclaude orchestrator report-entry` (`settle.sh:1174-1179`), which is absent; the `task` item without `--dispatch` ends `not_reached` (`settle.sh:1252-1260`) and with `--issue-done` needs Orca and a Run (`:1263-1268`). So "ends `partial` today" holds.
9. Closeout caller cites: `sc-coordinator-protocol/SKILL.md:67`, `commands/coordinator.md:74`, `refs/closeout.md:3-6` (see F4 for what the answer leaves out).
10. Review ledger exit codes: `EXIT_BY_DECISION = {"PASS": 0, "REVISE": 10, "ESCALATE": 11}` at `cli/review/ledger_cmd.py:13`; cap and escalation at `ledger.py:119-122`; `defer` with a reason at `:385`. The stop-rule ratchet marks a claim `late` (`stoprule.py:590-599`), which is the reason D6.6 gives for not using it.
11. `gh` 2.103.0 lists `--parent` and `--type` (`gh issue create --help`); the fork's issue types are Task, Bug, Feature, Test, Command (`gh api orgs/<org>/issue-types`).
12. `/sc:issue --create`: no `--parent`; `--mode feature|bug` fixes the type (`commands/issue.md:41`); `E-DUPLICATE` stops with nothing posted (`SKILL.md:123,216`).
13. `claim.md:46` stops on an open `blocked_by` link.
14. Shape sources: `complete.py:3-30` (marker, own login), `:354` (`gh api user --jq .login`); `settle.sh:373-399` (`scan_marker`), `:700-723` (`post_note` read-back).
15. Release procedure: G2 at `:126`, G6 at `:130`, gates `:123-133`, merge lines `:99` and `:181`, version and changelog `:44-56`, tag check `:147`.
16. `/sc:git` refuses merge (`commands/git.md:54,105`).
17. Rule text and cap sentence: `output-styles/pragmatic.md:241-247` (cap sentence at :243), `agents/reflect-reviewer.md:117-125`; Ruling provenance `skills/sc-implement-protocol/refs/qa.md:254-256`; `publish-ok` is a launch-level store row bound to a head and not writable by a bound worker (`cli/issue_pipeline/approval_record.py:389-398`).
18. `finding-grader.md` and `stoprule.py grade-prep` exist; `reuse-auditor` runs in `/sc:reflect --mode post` step 4a (`sc-reflect-protocol/SKILL.md:525`).
19. Coverage test sources: installer functions give 38 commands, 45 agents, 30 skills; `_FRESHNESS_SCRIPTS` 20, `_LEGACY_SCRIPTS` 1 (`session-init.sh`), plus two ccsession hooks, total 23; `main.commands` has 19; `tests/cli/test_cli_registration.py:31-43` lists 9; `Makefile:307-326` is the verify-sync "Installer Registration" step; `tests/recommend/test_routing_refresh.py:661-662` asserts the command roster.
20. `docs/testing/` holds `v5.0.0` and `v6.0.0`.
21. Plugin: `git ls-files plugins/superclaude` gives 143 twins, 48 differ; the plugin holds 22 commands, 7 skills, 20 agents, 15 hook scripts; so 16, 23, 25 and 5 are missing.
22. B1: `uv build` appears only in `release-procedure.md:130`, `scripts/README.md:11` and prose (no script, CI job or test runs it); `tests/unit/test_cli_install.py:1-12` says it runs against an installed wheel.
23. U2: `gen_retired_install_data.py --tag v5.0.0 --tag v6.0.0 --tag v6.1.0 --check` prints "up to date" and is read-only (it writes only without `--check`, `:222-232`).
24. `doctor.py:299-328`: `_check_agents_installed` passes with no agents, so D5.6 U1's remark holds.
25. `tests/paid/budget.py:33,35`: cap 25 USD and 600 calls; the harness is Orca-bound.
26. The post-release D and E touch list (design.md:306): the cited lines in `commands/post-release.md:3,36,42`, `refs/additive-diff.md:24,27`, `post-release-manifest.json:29,65-66`, `post-release-report.md:22,64-75`, `SKILL.md:272`, `tests/unit/test_cli_install.py:216-218` exist as cited; HOW-WE-WORK.md:237 is the post-release row.
27. All test paths named in the "Groups" paragraph exist (every folder and file name checked in one pass; none missing), plus `scripts/swarm_env_readiness.sh`.

Internal consistency:
- Section 0 row lists what section 21 calls or extends and what it builds (it omits gate G6 and `tests/unit/test_cli_install.py`, which section 21 row B1 and summary.md:30 include; a Note).
- Question numbers: 18 and 19 are the same questions in design section 16 and summary section 8; every reference to them (section 21 rows `record.sh build` and the closeout paragraph, section 15 rows 31 and 33) points to the right number; question 14 matches in both.
- "7 added" is questions 13 to 19, which is 7.
- D6.7 agrees with D6.2 and with section 16 question 16 (a Blocking Safety finding is never waived on any row; the 10 safety rows are C1, U1 to U3, A1 to A6; D6.4's `WAIVED` exception); summary.md:59 and :109 agree.
- Section 15 rows 29 to 34 cover the cuts named in section 21 (poll loop, scan list, bare `gh issue close`, `c-e2e-run.sh` as is, ledger and stop-rule, `publish-ok`, `/sc:reflect --mode post` as R1, `tests/paid/`), except the pointer in F6.
- The summary's reused list, built list, "not used" list, closeout answer and "things I found" each have a counterpart in section 21, 10, 12 or 17; I found no claim in the summary absent from the design.

Numbers: 85 `gh` lines (verified; 9 unscoped, see F3); 48 of 143 (verified); 9 of 19 CLI roster (verified); 23 hooks and 19 CLI commands (verified); 138 KB and 565 lines (138,382 bytes, 564 lines by `wc -l`); 10 safety rows (verified by count); "from 70 KB" matches commit 94aaea587 (70,089 bytes). The "9 untested, 14 tested" is 8 and 15 (F2).

Greps: both required greps pass (0 dashes, no `integration` or `master`).

Gaps check: every script (`promote.sh check|run|merge`, `file-tests.sh open|rows`, `record.sh result|build|post|check`), every mechanism (parent plus sub-issues, evidence comments via the `record.sh result` row, grading, waivers, fix loop, record, coverage test, step files, `--frozen-head`), all 13 cross-cutting rows (C1, B1, U1 to U3 and A1 to A4 together, A5, A6, P1, R1) and all 18 groups (the "Groups" paragraph; G15 to G17 together) are covered, and the cut items are in section 15 rows 29 to 34. The only mechanism with no row is the evidence format (F6). The "Groups" paragraph gives paths and "Tier C is all new (c)" but no letter per group; the letters are in reuse-D.md lines 76 to 78 (N3).

## Follow-up candidates (Medium)

F1 to F8 above. Suggested order: F1 (one sentence, prevents an unchecked merge), F3 (one extra rule edit and the right count), F2 (fix the count in four places), F5 (add the quoted-words case to D6.4 and section 13), F4 (add the real callers and the authority), F6, F7, F8.

## Notes

- N1. design.md:560 and summary.md:9: "the last 31 KB are the reuse comparison"; against HEAD the file grew from 110,975 to 138,382 bytes (27 KB), and section 21 itself is 10 KB. The 31 comes from the "about 107 KB" in the old summary.
- N2. `commands/worktrees.md:14` is a blank line; the cited statement (the `list` and `retire` verbs) is at lines 15 and 17 (design.md:562).
- N3. Section 21 gives no a, b or c letter per group; the paragraph says the Tier A and B parts are pytest folders run by CI (a) and the Tier C rows are new (c). Reader D's table has the letters per group. Not a gap in substance.
- N4. D6.6 and summary.md:34 say `build` exits 10 "for FAIL"; the ledger's 10 is named `REVISE` (verdict FAIL under the cap) and 11 is `ESCALATE` (`ledger_cmd.py:13`). Meaning is the same.
- N5. Section 21 row "Fix loop" is marked (a) but the same cell says the staging-head counter is new; (b) is the honest letter.
- N6. design.md:305 "lines 4 of `promote.sh check`" should read "line 4".
- N7. summary.md:3 still says "Written 10 Dec 2026, revised the same day"; the reuse edits are of 11 Dec.
- N8. summary.md:111 has a blank line between questions 17 and 18.
- N9. Reader C's surprise 9 (say in section 12 item 4 which of the two conditions changes the never-as-worker list) is not carried into design.md:324.
- N10. `settle.sh` `scan_marker` counts a closeout note only from an owner, member or collaborator (`:373-399`); the shared login satisfies this, but P6 should confirm it for a fix issue.

Verdict: PASS
