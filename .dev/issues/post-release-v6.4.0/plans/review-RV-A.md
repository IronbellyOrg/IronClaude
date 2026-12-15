# RV-A review: user docs, getting-started, reference, README, CHANGELOG (v6.4.0 post-release)

Reviewer: RV-A (did not write the work). Mode: read-only. Tree: /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0 (HEAD = tag v6.4.0, f06c16c61). Source read from the working tree, which equals the tag in src/ (verified untouched), plus `git show v6.1.0:` / `v6.4.0:` for before and after.

VERDICT: FAIL (one BLOCKING finding).

## Scope and hygiene checks

- Out-of-scope edits: `git status` shows no change under src/, .claude/, plugins/, docs/releases/, CLAUDE.md, PROJECT_INDEX.*, docs/designs/, docs/memory/, tests/. docs/guides/* untouched (no diff). PASS.
- Secrets: grep of the full diff for tokens, keys, private-key headers, `password=`: none (one hit was the string `rf-task-researcher` matching a loose pattern; false positive). PASS.
- Dashes: no em dash or en dash added in the diff. PASS.
- Relative links and anchors in all changed in-scope files: 0 broken (two "anchors" in commands.md are the emoji heading `#️-command-categories`, pre-existing, my slug check is not emoji-aware). PASS.
- Tests: `uv run pytest tests/docs tests/core -q` = 461 passed, 1 skipped. PASS.
- Real commands run in a throwaway HOME (/tmp/rva-home): `superclaude --help` (20 groups), `engine status --root <empty dir>` (output matches the doc block, exit 0), `engine tick --module asks` (exit 2, "is not a registered engine-tick module"), `engine tick --root /nonexistent` (exit 2). `engine tick` itself was not run (can send a wake).

## Claims checked: 66 (all re-read at the tag; list)

Engine (cli-groups.md, CHANGELOG): 1 group count 20; 2 tick options `--root` required + exists, `--module`; 3 status options `--root` default cwd, `--json`; 4 modules sweep/asks/coord_watch with triggers engine-tick/orca-automation/engine-tick (registry.py:13-17); 5 cadence 300 s all three; 6 time limits 100/120/60 s (module SPEC lines); 7 coord_watch `needs=("sweep",)`; 8 tick budget 240 s (worker.py:54); 9 status words skipped_overlap/nothing_due/ran; 10 exit 0 / 2 / 1 rules (cli.py:38-77); 11 `--module coord_watch` pulls in sweep (worker.py:370-380); 12 worker starts in `/`, own process group, `python -I`; 13 env cleaning (PATH, ORCA_CLI_COMMAND, loader vars, NODE_OPTIONS); 14 root_holds_cwd / cwd_not_owned / cwd_group_or_other_writable tokens (worker.py:513-526); 15 health 600 s (cli.py:27); 16 status JSON keys; 17 tick JSON keys and per-module fields (`_summary`); 18 `[SWEEP-CHANGE]` wake, `--type status`, `--from coord-watch`; 19 coord_watch target `COORD-<RepoName>`; 20 quiet tick 1800 s + newest pair kept (sweep/module.py:147-234); 21 cron `* * * * *` (runbook:24, :77).

Sweep / asks / issue-watch: 22 7-day Run cutoff + live_worktree/hook_added exceptions (ledger.py:101-117); 23 4 MiB whole read (was 256 KiB at v6.1.0), 1 MiB chunks, 32 MiB cap (probes.py:99-128); 24 `ask_coverage.excluded_rows` rule (classify.py:1070-1100, report.py:923-953); 25 asks `--run` default and "none or several" (asks/commands.py:50-93); 26 `relay --check` exit 0 and `--send` JSON `scan:failed` exit 1 when no Run; 27 check budget 90 s = 120 - 10 - 2x10 (commands.py:35-41, net.py:20, state.py:25), sweep child min(110, left), floor 30; 28 `coverage_excluded` (store.py:14); 29 Orca CLI lookup order (engine/orca.py); 30 issue-watch operation id, `replay_refused_locally`, `operation_id_mismatch` (launch.py:171-172); 31 status lines `last discovery:` / `skips in audit tail:` (cli.py:193-210); 32 `issue-pipeline` 19 subcommands + 1 subgroup (`--help`); 33 `review` subcommand list; 34 contract exit codes (contract.py).

Review cap: 35 `review merge --cap` default 4 (was 3 at v6.1.0), `--round` 1 to 4; 36 refusal past cap (ledger.py:149-153); 37 `new_ledger` cap 4 (ledger.py:63); 38 pragmatic.md:320 + rf-qa + rf-qa-qualitative wording; 39 stoprule `--cap` default 4 (stoprule.py:1951); 40 unattended REVIEW_CAP 4 (unattended_report.py:306); 41 coordinator automatic fix cycle (WORKER-CONTRACT.md:322); 42 workflow Wave 4R and `--remediate` rules R2/R4 (workflow.md:44,54).

Commands and flags: 43 `/sc:release` args `<X.Y.Z>`, `--check` (release.md); 44 `/sc:release-testing` args and STOP rules; 45 implement unattended flags, E-PLAN-NOT-REVIEWED, E-NO-SOURCE, report-dir limits, no outward actions (implement.md:48-50,99-112); 46 pr-submit `--worktree` and `--frozen-head` text (pr-submit.md:57-59,85-98); 47 merge guard old behaviour at v6.1.0 (release after each fix push) and new behaviour; 48 closeout `--dispatch` / `--handback-clear` and terminal release (closeout.md, settle.sh); 49 never-as-worker list incl. release, release-prep (WORKER-CONTRACT.md:24); 50 WC-16 wording (WORKER-CONTRACT.md:384); 51 help.md "six process levels" in 4 places; 52 reflect run 17 options besides --help; 53 41 commands, 33 skills, 45 agent files (+README), 6 agents added / 9 removed vs v6.1.0.

Hooks / install: 54 hooks.json 19 entries, 8 events, per-event counts, v6.1.0 = 18 / 7 events; 55 hook files 20 + session-init = 21 (transcript 229, 3442); 56 guard version 6, pre-push version 4, `staging` protected (guard.sh:10,873; pre-push.sh:2,19); 57 Stop guard modes, mode-file path, decisions.jsonl keep-3, version 3, hooks.json Stop entry; 58 pragmatic helper 9,486 / 36,122 chars, limit 9,600, JS reads helper file and exits 1 on error; 59 Makefile checks helper in sync-dev and verify-sync; 60 install counts table (15/41/45/33/21/53/21/2 vs 12/34/48/26/18/53/21/1); 61 settings defaults added exactly 3 on 6.1.0 upgrade (transcript 1565); 62 saved-copy numbers 91/92/72 and 110/111/75, by-kind sums (91 = 5+14+37+26+6+1+2; 110 = 8+30+35+28+6+1+2); 63 5.0.0 scenario: 12 commands + 13 skills + 9 agents removed, 2 kept, doctor exit 1 then 0 (transcript 2688-3144); 64 6.1.0 scenario: rf-team-lead kept, 46 agents, doctor exit 0; 65 staging in vcs_rules.py:36, three workflows, protect-staging.json; 66 ccsession tab prune 10-minute rules (ccsession:743-773); plus issue numbers in 19 new CHANGELOG headings matched to commits between v6.1.0 and v6.4.0.

Result: 66 checked; 62 hold exactly. Findings below.

## Findings

### BLOCKING

B1. docs/user-guide/cli-groups.md:69 (Decision)
- Claim: "A launch account with the maintain or admin role approves by default; set `approval_launch_account_allowed` to `false` in the configuration to opt out (the default changed from `false` to `true` in 6.4.0)."
- Evidence: src/superclaude/cli/issue_watch/cycle.py:324 `roles = raw.get("approver_roles", "off")`; cycle.py:131 `approver_roles: bool = False`; predicates.py:307-311: the role route (`policy.role_rule == "on"`) is the only path by which `launch_by_role` has any effect. `approval_launch_account_allowed` (cycle.py:133, default True) only keeps the launch account on the role route; it grants nothing. So with a default config (`approver_roles` absent = "off") a launch account does not approve by role at all. The CHANGELOG sentence (CHANGELOG.md:88) states the condition correctly ("when `approver_roles` is on"); cli-groups.md drops it.
- Consequence: an operator who reads the user guide believes launch accounts with maintain/admin approve out of the box, in a component that gates which issues start agent sessions. A default install does the opposite. It also disagrees with the CHANGELOG in the same release.
- Fix: replace the sentence with: "With `approver_roles` set to `"on"`, a launch account that holds the maintain or admin role approves; set `approval_launch_account_allowed` to `false` to stop that (default `true`; both keys are new since 6.1.0). With `approver_roles` off (the default) no one approves by role."

### MEDIUM

M1. docs/user-guide/cli-groups.md:69 and CHANGELOG.md:88 (history stated as a release change)
- Claim: "the default changed from `false` to `true` in 6.4.0" / "(the default was `false`)".
- Evidence: `git grep approval_launch_account_allowed v6.1.0` and `git grep approver_roles v6.1.0` return nothing; both keys appear between v6.1.0 and v6.4.0 (commits f159b3b61, 01549a8ae, a87aa243f). The `false` default only ever existed in untagged builds.
- Consequence: a reader upgrading from 6.1.0 is told a default flipped on a key their config could never have contained. No behaviour harm, but it is a wrong release-history statement.
- Fix: say the keys are new in 6.4.0 (after v6.1.0) and give only the current default.

M2. docs/user-guide/agents.md:788 (also :14, :73, :125)
- Claim: "Only two commands name agents in their own files. The other commands (`/sc:implement`, ...) name none."
- Evidence: grep of the command files for the 45 agent names: agent.md (deep-research, repo-index, self-review), auggie-review.md:94 (`auggie-reviewer`), implement.md:110 (`implement-retry-adviser`), reflect.md (evidence-validator, confidence-calibrator, rf-qa, ...), research.md, troubleshoot.md, spec-panel*.md, pm.md, task.md, cli-eval.md all name agents (some only in `personas:` frontmatter, but at least agent, auggie-review, implement, reflect, research, troubleshoot name them in the body).
- Consequence: the sentence is false as written; a reader may conclude `/sc:reflect`, `/sc:auggie-review`, `/sc:implement` use no agents. The row removals themselves are right (none of the six removed rows named a domain specialist).
- Fix: "None of `/sc:implement`, `/sc:analyze`, `/sc:document`, `/sc:design`, `/sc:test`, `/sc:explain` names a domain specialist (`/sc:implement` names only `implement-retry-adviser`). The rows below are the two commands whose own text names agents for a delegation table." Same softening at :14, :73 and :125 ("names no agent" -> "names no domain specialist").

M3. docs/user-guide/run-ledger.md:5 (absolute stated for a conditional behaviour)
- Claim: "`superclaude engine tick` always reads this ledger, because cron gives it no Orca identity".
- Evidence: src/superclaude/cli/sweep/commands.py:563-577: the ledger is the fallback only when none of `ORCA_AGENT_SESSION_ID`, `ORCA_TERMINAL_HANDLE`, `guess_terminal` is present; otherwise `probes.bind_run` is used. docs/developer-guide/sweep-engine-runbook.md:24 finding (4) records a hand tick in a bound terminal writing a `latest.json` scoped to the bound Run. cli-groups.md:154 states it correctly ("A tick that has no Orca identity ... reads the Run ids from the Run ledger").
- Consequence: someone hand-testing a tick inside an Orca terminal gets a Run-scoped `latest.json` that the guide says cannot happen.
- Fix: "A tick that has no Orca identity (cron gives it none) reads this ledger; in a terminal that Orca has bound to a Run it uses that Run."

### NOTE

N1. CHANGELOG.md:81 "Nothing in the package starts the tick: a cron line on the host does." Reads as if a cron line exists for every user; it is host state (runbook:24). Fix: "...: an operator adds a cron line (see the runbook)."

N2. docs/user-guide/commands.md:775 "nothing schedules that tick yet, so the five-minute rule stays the live rule" copies product text (commands/sweep.md:22) and conflicts with runbook:24-25 (cron tick running since 2026-12-14) and WC-16 (read `latest.json` when fresh). True for the package, not for the owner's host. Fix: "the package schedules no tick; where an operator runs one, `latest.json` is kept fresh and the coordinator reads it instead".

N3. docs/getting-started/upgrading.md:219 "printed exactly these counts, and 46 agents, 42 commands and 34 skills while kept items remained" joins two runs: 46 agents / 41 commands / 33 skills came from the 6.1.0 run (kept rf-team-lead); 45 / 42 / 34 from the 5.0.0 run (kept roadmap.md and sc-tasklist-protocol). Fix: "46 agents after the 6.1.0 upgrade, and 42 commands and 34 skills after the 5.0.0 upgrade, while kept items remained".

N4. docs/user-guide/cli-groups.md:178 "A missing checkout folder or an unknown module name is refused with exit 2" sits under `engine status`, which has no module option; the unknown-module case belongs to `engine tick` (cli.py:48-52). Fix: split the sentence.

N5. docs/user-guide/ccsession.md:7 "The `--help` text of the `v6.1.0` tag names no confirmation step." True but no longer informative (page now checked at v6.4.0, whose help does name `--yes`). Fix: drop the sentence or say what v6.4.0 help shows.

N6. docs/getting-started/upgrading.md (saved copies, about :459-470): "a `superclaude update` after it added one more copy (the transcript does not list it)" is inferred from the totals (92 - 21 = 71 vs 72 observed), not observed. It is disclosed as unlisted, so the reader can see it; wording could say "implied by the totals".

## Writer-ledger cross-check

- WA1 to WA4 declared gaps match the open product-text defects I saw (record.sh:248 cap sentence, engine/cli.py:3-5 docstring, observe help "10 minute", release-prep "eight legs", "six process levels"). None was hidden. WA4 declined the "asks: 90 s check budget" row as unverified; I verified 90 s from commands.py:35-41 (it is true), so WA1's text using it is correct and the CHANGELOG omission is only an omission.
- The UNVERIFIED markers (engine tick live behaviour, relay --send against live Orca, contract exit paths) are present where the writers did not run the thing. No unverified claim is presented as verified in the files I reviewed apart from N6.

## Why the rest holds

Every number, flag, default, exit code, line cite and transcript quote I sampled in the engine section, the `/sc:release*` flag sections, the CHANGELOG additions, the install and upgrade tables and the hook sections matched the source or the transcript. The writers re-read source at the tag and kept disclosures of what they did not run. The one defect that can mislead a decision is B1 (approval default).

VERDICT: FAIL (1 BLOCKING: B1; the fix is one sentence in cli-groups.md:69, after which the verdict would be PASS).
