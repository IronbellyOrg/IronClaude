# Ledger WD2 (D05-D08, v6.4.0)

Files changed: (appended below)

Tag v6.4.0 = f06c16c616e3ad767b18319465cbd1cb9be7d78c = HEAD (checked: `git rev-parse HEAD` and `v6.4.0^{commit}` equal).
Method: every plain-host command of the four guides was run read-only against the checkout of the tag, in a throwaway HOME
(`env -i HOME=/tmp/pr-640/work/WD2/home PATH=<uv>:/usr/bin:/bin UV_CACHE_DIR=/tmp/pr-640/work/WD2/uvcache`, `uv run --offline --no-sync python -I -B -c`
for the Python lines; scratch under /tmp/pr-640/work/WD2/). The real ~/.claude was never read or written. The installed copies on this host predate 6.4.0
(plan.md "Skill copy"), so every step that the guides run against `~/.claude/...` was run against `src/superclaude/...` of the tag instead.
Old guides under docs/testing/master-51f0c9a1/ are untouched (git status shows no change there).

## Files changed (all new)
- /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/testing/v6.4.0/user/D05-plan-implement-troubleshoot.md : copy of master-51f0c9a1 D05 plus S5 verdict items; new Steps 3a (workflow Medium-only route, `remediate.py route`), 3b (`unattended_report.py parse|check-dir|gate|write`), 11 (`/sc:implement --unattended --plan-only`, UNVERIFIED), 4 new edge-case rows.
- .../D06-pr-submit.md : rewritten from the old D06 (merge guard draft-from-attach, `--frozen-head`, `--worktree`, `worktree_invalid`, initial triggers, new report fields); new Steps 3, 5 (Tier A), 15, 16 (Tier C), old Step 13 replaced by Step 17; steps renumbered (old 3->4, 4->6, 5->7, 6->8, 7->9 ... 12->14).
- .../D07-ccsession.md : copy of old D07, version/anchor lines, all line cites moved to function name plus current line (shift +36 after orca_tab_prune), Orca tab prune and Tier 4 (Muse Ember 1.1, T4Model04, data 2026-12-10.1) listed under "Not covered" as UNVERIFIED/operator scope.
- .../D08-hooks-freshness-pragmatic.md : copy of old D08, Stop hook re-described as worker-stop-guard v3 (modes off/log/enforce, two-block cap), new Steps 12a (modes with a stand-in `orca`) and 12b (enforce, block text, cap), Step 14 now "run", new "Not covered" section.

## Scan rows applied (S5 section b) and how they were re-verified
D05: line 14 Commands 38->41 (run: `superclaude install --list` in throwaway HOME printed `Commands: 41 available, 0 installed`, Skills 33, Agents 45, Core 15, Templates 53);
 pragmatic.md review cap text and lines (grep -n -o run: 318-323, `at most 3 fix cycles (4 reviews)`; helper file holds none of the rules: count 0);
 Medium-only pass (commands/workflow.md:54,102; refs/remediation.md R4/R7; run `remediate.py route`, six outputs recorded in Step 3a);
 rename-warning cite moved to implement SKILL.md:142-148 (read); `/sc:implement --unattended` coverage gap closed on plain host (Step 3b, all outputs run) and Tier C Step 11 (UNVERIFIED: needs Claude);
 verified unchanged and kept: pragmatic-subagent.js exit=1 text (run), troubleshoot offer strings (remediation-handoff.md:28,44,48,58), brainstorm refusal (SKILL.md:107), E-LEGACY, E-NO-SOURCE usage (SKILL.md:29 now, was :35), fixture outputs (run: `5`, NameError, `5`, empty status).
D06: Step 1 greps (7 hits at 48,49,55,56,57,58,59, run on src file; `--yes` count 0; 8 scripts); merge guard timing (commands/pr-submit.md:57,85-98; refs/merge-guard.md sections 2,4,6,7);
 Step 13 -> 17 rewrite: draft from attach before plan gate, initial `auggie review` and `@codex review` with cycle_id `run`, `purpose` values `created_draft|attach|final|post_ready`, ready only at final decision, held report with `merge_guard_live`, `final_head_reviewed`, `unverified_medium_plus_count`; resume row 3a/3b;
 Tier A checks added and run: `--frozen-head` clamp (`1 4 30 600 300 0 draft True`; `--monitor 3 --frozen-head --conflict-max-tier 2` -> `1 0 True`; `--monitor 0 --frozen-head` -> `0 0 True`), `--worktree` parse, `FROZEN_HEAD_REPORT` text, `worktree_same_repo` on literals and on real git folders (main/linked/other, exit 128 for a non-repo);
 re-run and unchanged: defaults `3 4 30 600 300 0 draft`, `--max-rounds 7` error, `--poll-interval 10` error, `--yes` exit 2, `pr_head_ok` `True False False False True`, `push_parent_ok`, `plan_gate_ok`, six script usage errors (set-draft-state cites now :70,:71), plan gate A/B/C outputs, sandbox project outputs, edge-case parser errors.
D07: BLANKET-1 version lines; cites by function (show_help 2318, `--list | --here` 2352, `--ask` 2376, `--rm` 2380, list_sessions 1940 with hidden line 2104, retention_warning 2108, agent_prune_hint 2123, ask_session_name 2134, origin rule 2471-2486, launch messages 2493-2562, launch stale-name message 2538) all read; Steps 2-15 re-run against the tag (7, 9, 10, 15 through a pseudo-terminal with `script`), all text identical to the old guide; byte sizes 43 B/86 B depend on the scratch path length (re-measured: 43 for `/tmp/d07/repo`; 59/118 in the longer scratch path), now stated in Step 14.
D08: BLANKET-1; Stop hook description (worker-stop-guard.sh:2-10,45-114,136-239,246-281,324-434); hooks.json 12 filtered lines and per-event counts (SessionStart 4, UserPromptSubmit 3, SessionEnd 1, PreToolUse 5, PostToolUse 2, SubagentStart 2, SubagentStop 1, Stop 1 = 19) re-run with jq; Steps 3, 5-11, 13, 14 re-run against the tag (identical text; Step 14 was "derived" before and is now run); Step 12 original three commands re-run (row text unchanged); new Steps 12a/12b run verbatim from the guide text.

## Rows declined or adjusted (with evidence)
- S5 D06 "Step 2 ... verified OK" kept; but the S5 line-cite "SKILL.md, fsm.py, remediate.py line cites throughout shifted" was not used as line numbers: the guide now cites SKILL.md sections by name and fsm.py by function with the lines read at the tag (fsm.py parse_args 141, pr_head_ok 665, worktree_same_repo 692, push_parent_ok 711, silence poke 830-831).
- S5 D05 "(workflow.md:54,95)" for the 2-cycle cap: line 95 is not that statement; cited workflow.md:54,102 (the cap sentence is at :54, the Will Not at :102).
- S5 D08 coverage-gap "launch-level-guard.sh:873 / pre-push :19 treat staging as protected": confirmed (also pre-push :8 and :19), recorded in the guide's Supersedes note and "Not covered"; not exercised (operator hooks).
- S5 D07 coverage gap "Orca tab-file pruning": read from code (ccsession:744-773, once per 10 minutes via `.pruned`, files younger than 10 minutes and the own file never judged, no projects folder = cannot tell) and recorded UNVERIFIED (not run: needs Orca). Tier 4 data left to the operator guides.
- No S5 section-b verdict item for D05-D08 was found wrong. S5 NOTE parse_args values reproduced exactly.

## Steps left UNVERIFIED (need Claude, GitHub, Orca or a paid model)
D05 Steps 4-10 and 11 (Claude sessions), edge-case rows for sessions; D06 Tier C Steps 9-17 (GitHub, reviewers, Claude); D07 Step 1 (reads the real install; not run) and "Not covered" Orca/Tier 4; D08 Tier C Steps 15-17, a real Orca worker under enforce.

## New gaps found (workstream, gap, evidence, remedy)
1. D (all guides): installed copies on this host predate 6.4.0, so a runner who follows "run the installed ~/.claude/... script" must install 6.4.0 first; the guides say so in Preconditions (`superclaude --version` 6.4.0, file diff). Remedy: none needed beyond the precondition.
2. D (D06): `/sc:pr-submit` Tier C steps for `--frozen-head`, `--worktree`, the draft-from-attach watch and the final decision were written from commands/pr-submit.md, SKILL.md and refs/merge-guard.md only; nobody has run them (the command file itself says the draft and ready behaviour of Augment is unverified, pr-submit.md:98). Remedy: an owner run on the disposable sandbox PR.
3. Observation (product, not edited): `superclaude install --list` run under a throwaway `HOME` still prints `/home/coder/.codegraph/...` for the codegraph executable (it resolves the real home from the account database, not `$HOME`), so "no step touches your real home" holds for writes only; it is read-only. Evidence: install --list output, "codegraph MCP (pinned v1.6.2; user scope)" block.

## Tests run
`uv run --offline --no-sync pytest -q -p no:cacheprovider tests/skills/test_model_alias_policy.py tests/skills/test_post_release_contract.py tests/skills/test_post_release_manifest.py tests/docs/test_release_procedure.py` (the only tests that mention docs/testing paths; none reads D05-D08): 420 passed. No test pins D05-D08 or the new folder.
Cleanup: scratch kept under /tmp/pr-640/work/WD2/; the stray /tmp/d07-a.* folder made while testing was removed.
