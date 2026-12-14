# Codebase context for release-packaging brainstorm

Sources: installed copies (~/.claude/skills/sc-*-protocol/, ~/.claude/commands/sc/) read for line counts; src/superclaude/ copies read for text (src and installed WORKER-CONTRACT.md differ at lines 102-103, 150 and 157; the lines 22-25 quoted below were not among them). Paths below are relative to ~/.claude/skills unless noted. Counts are SKILL.md lines / files in skill folder.

## 1. How existing multi-phase jobs are packaged

| Job | (a) shape | (b) state between phases | (c) resume | (d) lines / files |
|---|---|---|---|---|
| /sc:issue | ONE command, two top-level modes `--claim` / `--create` (exactly one; both or neither = STOP, commands/sc/issue.md:56). Claim also has a level ceiling `--pipeline none\|worktree\|full` (+`--submit`, `--stage research..debug`) (issue.md:30,52) | Files in `.dev/issues/<N>/` (scout.md, issue-summary.md, next-steps.md, launch-prompt.md) plus GitHub comments; then one durable JSON handoff `<issue folder>/handoff/<handoff_id>.json` (cli/issue_pipeline/handoff.py:3-4) | Re-claim is "allowed and idempotent" (sc-issue-protocol/refs/claim.md:45); `handoff-create` returns `already` / `blocked` instead of rewriting (SKILL.md:157-159); the claim agent ends and the coordinator starts the work agent (SKILL.md:111) | 242 / 40 |
| /sc:cli-eval | ONE command, a positional selector `create\|run` (SKILL.md:5, :39; STOP if neither) | create: spec + suite files; run: eval run dir with `summary.json`; with `--unattended` also `<report-dir>/return-contract.yaml` (commands/sc/cli-eval.md:83) | No resume rule found by grep in SKILL.md or refs (run exit code 3 = interrupted, refs/eval-contracts.md:31); a create is "DONE only when `eval describe` exits 0" (SKILL.md:106) | 233 / 8 |
| /sc:pr-submit | ONE command, ONE state machine; `--monitor 0..3` is a capability ceiling, "not four code paths" (SKILL.md:3; commands/sc/pr-submit.md:46); 0 = open PR only | Write-ahead JSONL run log `monitor-run-<PR>.jsonl` (SKILL.md:275) + the PR on GitHub | `--resume <abs-run-log-path>` rebuilds state from the JSONL (SKILL.md:239); "Crash mid-push: `--resume` 3-way recovery; no double push, no re-fix" (SKILL.md:373) | 377 / 23 |
| /sc:workflow then /sc:implement | TWO commands, two skills. Hand-off is a path: workflow prints `.dev/tasks/to-do/<id>/<id>.md`; implement takes it (commands/sc/workflow.md:43 `--handoff none\|design\|implement`; implement.md:7 `<path-or-prompt>`). `--handoff implement` is an in-session Skill call (workflow.md:43) but is skipped under `--unattended` (workflow.md:92) | The plan package folder: `<id>.md`, `source.md`, `return-contract.yaml`, `progress.md` ledger (sc-implement-protocol/SKILL.md:74 "Managed: always `<package>/progress.md`"); non-managed: `.dev/implement/<slug>/progress.md` | implement: "`--resume` is implicit when a matching ledger exists" (refs/ledger.md:139); re-running the same command continues at the first unfinished task | workflow 117 / 9; implement 221 / 8 |
| /sc:coordinator + issue pipeline | ONE command, NO flags (`argument-hint: ""`, coordinator.md:9); ten waves 0-9, each wave body in its own `refs/*.md` (sc-coordinator-protocol/SKILL.md:52-72). The "issue pipeline" CLI is `src/superclaude/cli/issue_pipeline/` (click group `issue-pipeline`, cli.py:65; registered cli/main.py:581-583: plan-hash, check-approval, init, adopt-create, adopt-mark, handoff-create, ...) plus the watcher `src/superclaude/cli/issue_watch/` (main.py:577-579) | Per-issue folder + handoff JSON (forward-only states, handoff.py:478-487); Orca run/tasks; GitHub Project fields | Intended: `wake-check` / `state` / `wake-ack` (refs/wake.md:5-6). **These `superclaude coordinator ...` verbs are NOT BUILT**: refs/wake.md:3 "placeholder", refs/chain.md:6 "verb not built yet", and `grep -i coordinator src/superclaude/cli/main.py` finds nothing. Output files are stub-first with `Status: incomplete`; "a re-run finishes that file in place" (SKILL.md:83) | 117 / 15 |

Other sizes (installed): closeout 127 / 13; post-release 354 / 9; release-split 468 / 5; reflect 2026 / 14.
Closest precedents for a 4-phase release: pr-submit (one FSM + ceiling + run log) and issue (modes + level ceiling + durable handoff). Only workflow -> implement uses one-command-per-phase with a file-path handoff.

## 2. Skills calling skills

Paths are src/superclaude/. Same-window rule: a Skill-tool call loads the callee's protocol into the caller's own context (my reading of the tool, not stated in the repo; UNVERIFIED in repo text); an Agent/Task call starts a separate context (the callee returns a file path or contract). The repo states one such boundary: pr-submit "MUST run in the main orchestrating session ... Do NOT run it inside an Agent-tool subagent that itself spawns skills" (skills/sc-pr-submit-protocol/SKILL.md:47-49).

Every command file ends its Activation with `> Skill sc:<name>-protocol` (e.g. commands/closeout.md:87, post-release.md:63, release-split.md:105): command -> own protocol, same window.

Protocol/command -> callee (all via Skill/slash invocation, so same window, unless marked Agent):
- sc-workflow-protocol -> sc:reflect-protocol, always, Wave 4 (SKILL.md:91); -> sc:implement-protocol only on `--handoff implement` (SKILL.md:22; skipped under --unattended, commands/workflow.md:92).
- sc-implement-protocol -> sc:impact-protocol for rename/delete tasks (SKILL.md:140,153); told NOT to call /sc:task or reflect (SKILL.md:17).
- sc-pr-submit-protocol -> sc:troubleshoot-protocol (SKILL.md:48 "> Skill sc:troubleshoot-protocol").
- sc-coordinator-protocol -> /sc:pr-submit --monitor 3 (Wave 6) and /sc:closeout (Wave 8) (SKILL.md:65,67).
- sc-reflect-protocol -> sc:adversarial-protocol (commands/reflect.md:144,172); Tier 3 -> sc:workflow-protocol (reflect.md:312). Reviewers are Agent-tool subagents (reflect-reviewer).
- sc-troubleshoot -> sc:adversarial-protocol, sc:workflow-protocol (commands/troubleshoot.md:103).
- sc-auggie-review-protocol -> sc:impact-protocol (SKILL.md:141), /sc:design, workflow-protocol, /sc:reflect (SKILL.md:346-351).
- sc-brainstorm-protocol -> /sc:analyze, /sc:research (SKILL.md:184-192), /sc:design (:432), /sc:adversarial (commands/brainstorm.md:166).
- sc-cli-eval-protocol -> /sc:spec-panel (SKILL.md:83), sc:adversarial-protocol (:93-94), /sc:document (:113); Agent: eval-run-reporter (refs/run-pipeline.md:69).
- sc-issue-protocol -> Agent only: issue-worker-t1/t2/t3, issue-judge-t1/t2/t3, issue-estimator (commands/issue.md:106).
- release-split -> /sc:adversarial, /sc:analyze, /sc:brainstorm (commands/release-split.md:66).
- sc-post-release-protocol: records `caller` = "the parent skill name if invoked from another skill" (SKILL.md:243), so nesting is anticipated, but it is "invoked ONLY by the `sc:post-release` command" (SKILL.md:30).
- sc-closeout-protocol: no callee found.

WORKER-CONTRACT (src/superclaude/core/WORKER-CONTRACT.md; installed copy differs only at lines 102-103, 150, 157):
- :24 "**Never-as-worker list**: `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while the answer to decision D3 keeps it off workers. These are never dispatched as workers and get no `--unattended` mode."
- :22 "A command invoked by another command, through the Skill tool or the Agent tool, is never checked; the nested propagation rule governs it." (the "guard" only checks a worker's top-level `Command:` line.)
- :25 nested rule: under `--unattended` a caller passes `--unattended` and `<caller report-dir>/nested/<command>-<n>/` to the callee "when the invoked command accepts it at this phase"; otherwise "that step must be gate-free, or the caller skips it under `--unattended` and records the skip".
- Net: no sentence forbids a never-as-worker command being called from inside another command. Exception text: the full-submit work agent may run /sc:pr-submit in its own session (:24). commands/closeout.md:19: "`/sc:closeout` is for a person or the orchestrator, never a worker."

## 3. Context and long runs

- sc-implement-protocol: SKILL.md:78 "If N>=20 print **once**: `N tasks; compaction likely; ledger is the source of resume.` Do not STOP. Do not split." refs/ledger.md:139 "`--resume` is implicit when a matching ledger exists." and the Resume pseudo-code (ledger.md:124-136): skip `complete` ids, "if latest status for id is not complete -> resume here". SKILL.md:41 `E-RESUME-NEEDED`: "re-run the same command". Ledger is one-line-per-event; a truncated last line = `E-LEDGER-CORRUPT` (:43).
- sc-workflow-protocol: NO resume or compaction wording found (grep of SKILL.md and refs/ for resum/restart/compact/interrupt: no hits). It "Never overwrites or reuses an existing package" (SKILL.md:115), so a restarted run starts a new package. State is only the package folder and `return-contract.yaml` (:109).
- sc-coordinator-protocol: SKILL.md:83 "Every output file ... is written as a copy of its template first, with the first line `Status: incomplete` ... A kill leaves a readable partial file whose first line says it is incomplete; a re-run finishes that file in place and never starts a second one." core/WORKER-CONTRACT.md:103 "After every restart or resume the coordinator runs `run-current` first and rebinds to the project's existing Run with `run-use`; it never makes a new Run". Wave bodies (wake/state/ack) are placeholders; the saved-state verbs are not built (refs/wake.md:3,6).
- sc-pr-submit-protocol: SKILL.md:43-46 "The monitor is an **attended, in-session** loop: closing the session loses it. Durability comes from the write-ahead JSONL run-log + `--resume`, never from detachment. This skill cannot survive its own session." SKILL.md:61 "append the run-log event only after the gate." Resume detail in section 12 of that file (the SKILL.md:373 table row cites it).
- sc-reflect-protocol: no resume rule for the run itself. Only: failure table row "Token budget exceeded mid-Wave-3 | Hard abort at 1.25x estimate; preserve partial state for `--resume-from`" (SKILL.md:1482; no `--resume-from` flag defined elsewhere in SKILL.md, UNVERIFIED), `--promote-resume <checkpoint-path>` for an interrupted file move (:98), and cross-session memory as plain markdown "one store per worktree" (:595).
- Pattern: only implement (ledger) and pr-submit (run-log) have a real resume; both key it to a file on disk and re-run the same command.

## 4. Registration cost

Reference case: /sc:closeout (issue 668, CHANGELOG.md:136). Files that name it, from `git ls-files` and grep (paths from repo root):
1. Command file: src/superclaude/commands/closeout.md (pinned <= 100 lines by tests/commands/test_closeout_command.py:106; must have `## Activation` naming the skill, checked by that test and by `make lint-architecture` "Bidirectional Command <-> Skill Links", Makefile:361-372).
2. Skill folder: src/superclaude/skills/sc-closeout-protocol/ (SKILL.md 127 lines, refs/ result.md settle.md done-check.md, scripts/ settle.sh branch-landed.sh, templates/ x3, PROVENANCE.md = 13 files). Folder name must be `sc-<name>-protocol`.
3. Plugin mirror (hand-kept, only 23 of 40 commands are mirrored): plugins/superclaude/commands/closeout.md and plugins/superclaude/skills/sc-closeout-protocol/**; test_closeout_command.py:60-73 reads the mirror files.
4. Routing guide: src/superclaude/core/HOW-WE-WORK.md (row at :297 in the "other commands" table; routing/level tables are marked `<!-- routing-table:v1 -->`, `<!-- level-table:v1 -->`, `<!-- other-commands:v1 -->`), plus byte copy plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md (I ran `cmp`: identical today) and the level-table copy in src/superclaude/core/CLAUDE.md (per project CLAUDE.md).
5. Worker contract: src/superclaude/core/WORKER-CONTRACT.md:24 never-as-worker list (only if the new command must not run as a worker).
6. Docs: docs/user-guide/commands.md (index row :107, section :391; the sentence "`master` ships 38 commands" at :11 is hand-counted; I found no test pinning "38"), docs/user-guide/flags.md:250, and CHANGELOG.md under `## [Unreleased]` (:5). Optional: docs/user-guide/orchestrator-mode.md, docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md.
7. Build/sync: `make sync-dev` (src -> .claude/, gitignored, never staged), `make verify-sync` (Makefile:166), `make lint-architecture`, `make build-plugin` (scripts/build_superclaude_plugin.py). No installer list change: grep for "closeout" under src/superclaude/cli finds nothing (the installer scans folders).
8. Not touched for closeout: .github/, pyproject.toml, Makefile.

Test files that name "closeout" (`grep -rli closeout tests`): 12 files, 6 of them real tests of the command:
- tests/commands/test_closeout_command.py (168 lines: frontmatter, options table, <= 100 lines, activation, plugin copies)
- tests/skills/test_closeout_protocol.py (4870 lines: scripts, refs)
- tests/skills/test_worker_contract.py (6166 lines; NEVER_AS_WORKER tuple at :981, the contract text at :89, closeout scripts at :2890-2893)
- tests/core/test_how_we_work_routing_table.py (1172 lines; `_OTHER_COMMANDS` set at :26-28 must list the command or the "other commands" check fails)
- tests/recommend/test_routing_refresh.py (704 lines; `_POST_REFRESH_ADDITIONS` set at :37 and a plugin-absence check at :626)
- tests/skills/test_coordinator_protocol.py, test_coordinator_return_contract.py (coordinator refs mention closeout)
- incidental: tests/skills/test_issue_candidate_overlap.py, tests/skills/fixtures/coordinator_return/normal.md, tests/skills/fixtures/issue_create/issue-771.json, tests/worktree_cleanup/conftest.py, test_runner.py.
So a new release command needs about: 1 command + 1 skill folder + 2 plugin copies + 2 HOW-WE-WORK copies + 1 CLAUDE.md table + 3 test-list edits (routing table, routing refresh, and worker contract if never-as-worker) + 1 new command test + 1 new protocol test + 3 doc/changelog edits. Cost grows with each new command, not with each new mode.

## 5. Current release text

docs/developer-guide/release-procedure.md (220 lines). Headings (line numbers): "What a release is here" :20; Step 1 Choose the version :28; Step 2 Open the release PR :40 (nine numbered sub-steps: 1 previous release merged back :44, 2 version in three places :52, 3 changelog cut :56, 4 release notes :57, 5 retire data :58, 6 release-prep PR via `/sc:pr-submit --monitor 3` :67, 7 open the release PR :75, 8 run the "before merge" gate rows on a detached clean checkout :86, 9 read merge setting and review state, then merge :94); Step 3 go/no-go gate (G1-G9) :106 (table rows :125-133); Step 4 Tag and publish :141; Step 5 Merge master back into integration :169; Step 6 Post-release follow-through :186; Sources :205.

Mapping to the four phases (the document does not use these names; this is my reading):
- Prep = Step 1 + Step 2 items 1-6 (version, changelog cut, release notes, retire data, release-prep PR).
- Test = Step 3 gate G1-G9. It is NOT a clean block: G1, G3-G8 are "before merge" and run inside Step 2 item 8; G2 and G9 are "after merge" (:126, :133).
- Release = Step 2 items 7 and 9 (open release PR, merge) + Step 4 (annotated tag on the merge commit, push tag, GitHub release).
- Post-release = Step 5 (merge master back into integration) + Step 6 (branch `post-release-vX.Y.Z` from origin/integration, then follow-through; `/sc:post-release` exists for this, command 85 lines, skill 354 lines).
Consequence: a 4-phase command split does not match the document's step order; the gate straddles the merge.

Branch roles: `.github/branch-roles.conf` EXISTS in this checkout (:5-8: `[roles] development = integration`, `staging = staging`, `release = master`). `git ls-remote --heads origin staging` returned no lines (exit 0), so origin has NO `staging` branch today; release-procedure.md does not mention staging (grep: no hits). The conf names a role whose branch does not exist yet.
