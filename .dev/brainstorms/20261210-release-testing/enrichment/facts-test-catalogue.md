# Facts for the release-testing test catalogue

Read-only fact gathering. Worktree: release-testing-skill. Date 2026-12-10.
Sources are cited as file:line or "issue-354 <heading>". UNVERIFIED marks what I could not check.
Raw dir (RAW) = /home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/raw

Shorthand: I354 = RAW/issue-354.txt (line numbers are raw-file lines). R5 = RAW/docs_testing_v5.0.0_post-release-report.md. R6 = RAW/docs_testing_v6.0.0_post-release-report.md. I571 = RAW/issue-571.txt. BRM = merged-requirements.md of the earlier release-branch-model brainstorm. Current tree is 6.1.0 (pyproject.toml:7), HEAD 8ba750f63.

Cost tags used by the guides (docs/testing/v5.0.0/README.md:20-29): FREE (read only), LOCAL-WRITE (throwaway HOME or /tmp), CLAUDE-SESSION (interactive, tokens), API-LONG (headless claude, tokens), PROXY (needs T2Proxy credentials), EXTERNAL (PR, issue, push, operator service).

## 1. RB1 to RB17 (the 5.0.0 impact runbook, issue 354)

Who ran them: William and Leandro (testers) under Clay, from 2026-11-05. Clay's closing summary (I354:1522-1552, 2026-11-29) is the source for most results. "Never run" means the closing summary lists the guide steps as not run (I354:1540).

| Id | What it checked | How | Agent or human | Evidence form | Result in 5.0.0 | Sensible after 6.x removals? |
|---|---|---|---|---|---|---|
| RB1 (I354:73-99) | Review severity rule, 2-fix-cycle cap: (a) gates with a 4th review, (b) /sc:implement tasks at attempt 4+, (c) static guard, (d) 10 "minor" findings regraded, (e) D06 Step 9 | find/awk scans of `.dev` QA reports and `progress.md` ledgers; `uv run pytest tests/skills/test_review_severity_rule.py`; second person regrades; one API-LONG run | Scans and pytest: agent. Regrade (d): a second person. (e): agent run | Command output posted as comments | (a),(b) pass: no 4th sequential review; 2 of 1,155 tasks (0.17%) under the 2% limit (I354:1404-1410). (c) PASS 62 then 65 tests. (d) FAIL, 1 of 10 was blocking (I354:1412-1428). (e) not run | Yes. Rule text moved (pragmatic.md 225-229 became 229-233, then 240-244 per R6:93) so any test must find lines by content, not number |
| RB2 (I354:101-114) | /sc:pr-submit level 3 default; PR target; PR-head and push guards | D07 Steps 1-13; `gh pr list` and `gh pr view` over a date window | Mixed: scans agent; D07 EXTERNAL steps need a sandbox branch | URL list, commit counts | 148 of 148 PR URLs on the fork. Push size and reversals NOT CHECKED for 131 PRs (no run logs exist) (I354:1343-1345, 1526) | Yes, command still ships (src/superclaude/commands/pr-submit.md) |
| RB3 (I354:116-138) | codegraph install phase, retire step | D01 Steps 1-22, or rerun `c-e2e-run.sh`; read-only survey of `install --list` and `doctor` | Agent in a throwaway HOME | Transcript with `SUMMARY` exit-code line | Rerun clean, REAL_HOME_CHANGED alarm did not reproduce (I354:1527); macOS and arm64 not tested | Yes, and bigger now: the retire step (#633) is the core of 6.0.0 (R6:107-121) |
| RB4 (I354:140-154) | Half-upgraded workspaces, leftover core files | `ls` and `cmp` survey on each workspace; D01 Steps 17-18, 21 | Agent or tester on each machine | Survey output | Survey dropped by Clay 2026-11-16; 2 workspaces checked, both upgraded (I354:1351) | Partly. Old core files named in the survey are retired; the question "is this workspace complete" still matters |
| RB5 (I354:156-181) | codegraph token cost (a), call rate (b), /sc:impact completeness (c), blocking findings from empty graph answers (d) | 6 short headless `claude -p` calls with and without codegraph; transcript grep; D03 Steps 13-16 | (a) agent API-LONG; (c) CLAUDE-SESSION human or agent | usage JSON, medians | (a) FAIL: median +3,606 input tokens vs 2,000 limit (I354:1274-1289), accepted by Clay 2026-11-18 (I354:1373). (b),(c),(d) not established | Yes (/sc:graph, /sc:impact still ship: src/superclaude/commands/graph.md, impact.md) |
| RB6 (I354:183-199) | Session memory migration to `.superclaude/memory/` | `find` survey; D04 Steps 1-9 | Human CLAUDE-SESSION | Survey list | Not run | No. /sc:save and /sc:load removed in 6.0.0 (docs_releases_v6.0.0.md:122) |
| RB7 (I354:201-212) | Sprint auto-resume, --resume, --task-parallelism | D10 Steps 1-17 with `time` | Agent API-LONG | Timings | Not run to completion; CI=0 confirm bug filed as #496 (I354:508) | No. `superclaude sprint` removed in 6.0.0 (v6.0.0.md:157-162) |
| RB8 (I354:214-229) | codegraph auto-index cost: time, peak RSS, KB per file | `codegraph init` in a /tmp clone under `resource.getrusage`; `du -sk` | Agent LOCAL-WRITE | Numbers | FAIL (moved to #648): one private project 1.40 GiB vs 1 GiB limit, IronClaude index about 3.5 GiB, 38 of 38 concurrent builds over 1 GiB. No issue opened because the hook has no limit (I354:1533) | Yes. Hook still ships (src/superclaude/hooks/scripts/codegraph-session-start.sh) |
| RB9 (I354:231-244) | ccsession: per-worktree list, shim survives terminal, names, Orca | D08 Steps 1-17; `ps` and `stat` on the shim | Human CLAUDE-SESSION (Tier C needs Orca) | Pass/fail boxes | Never run (I354:1540) | Yes (src/superclaude/skills/ccsession-tag) |
| RB10 (I354:246-252) | `reflect run` fix loop, promote default | D12 Steps 1-19 | Agent PROXY | Guide boxes | Parked under the headless-Claude ruling 2026-11-16 (I354:1186, 1312-1322); real defects #556, #563 to #565 filed from stand-in probes | Yes in principle: `superclaude reflect` still exists (src/superclaude/cli/reflect). Parked |
| RB11 (I354:254-260) | Remediation routing: /sc:workflow then /sc:implement; /sc:reflect flags | D06 Steps 3-8, D12 Steps 5, 19 | Agent API-LONG | Guide boxes, `progress.md` | Plan route delivered by 6.1.0 (I354:1527-1528); D06 steps not run | Half. The task-builder `--depth deep` branch is gone (6.1.0 removed /task, /task-builder: docs_releases_v6.1.0.md:3); plan, implement, archive still valid |
| RB12 (I354:262-268) | Routing guide, shorter CLAUDE.md, retired core files, /sc:help and /sc:recommend | D05 Steps 1-12, 16 | Human CLAUDE-SESSION | Table compare to `HOW-WE-WORK.md` | Never run | Yes; HOW-WE-WORK.md level table is the oracle |
| RB13 (I354:270-276) | ccsession tier policy and model-data publishing | E01 Steps 1-10, E02 Steps 1-13 | Sysop, Coder admin rights for the publish steps | Guide boxes | Never run | Yes. Not a pre-release candidate test for most users; sysop only |
| RB14 (I354:278-284) | Pipelines changed in window: swarm, eval, prd, cli-portify, cleanup-audit | D13, D14, D15 | Agent | Guide boxes | Real defects in cli-portify, swarm; 4 parked, swarm in backlog (I354:1186, 1544) | Only swarm and eval. prd, cleanup-audit CLI and cli-portify removed in 6.0.0 (v6.0.0.md:149-152) |
| RB15 (I354:286-292) | Freshness hooks: Edit of an unread file blocked | D09 Steps 1-24 | Human CLAUDE-SESSION | Guide boxes | Never run | Yes. Eval suite `freshness_blocks_unread_edit.yaml` exists and can do the same unattended |
| RB16 (I354:294-305) | Issue templates, Core Rule 10 | D05 Steps 13-15; `gh issue list` regex for template headings | Agent (throwaway repo) | Share of issues with headings | Never run; template update tracked as #921 (I354:1545) | Yes, but ISSUE-*.md files changed (src/superclaude/core has ISSUE-BACKLOG, FULL, HANDOFF, STANDARD, TIERS). UNVERIFIED how |
| RB17 (I354:307-313) | Opt-in and unchanged surface: install-skill, MCP and LiteLLM, init-lite, recommend, `ic`, roadmap/tasklist | D01 Steps 5, 20; D02; D11; D16 | Agent | Guide boxes | `ic`, help, doctor wording defects fixed in 6.0.0 (I354:1527-1528); rest not run | Yes except roadmap and tasklist (removed, v6.0.0.md:153-156) |

Summary of the last column: no longer sensible: RB6, RB7. Partly: RB4, RB11, RB14 (swarm and eval only), RB17 (not roadmap, tasklist). Carry over: RB1, RB2, RB3, RB5, RB8, RB9, RB10 (parked), RB12, RB13, RB15, RB16.

Thresholds from the runbook that a catalogue can reuse: 2,000 tokens (RB5), 2% of /sc:implement tasks at attempt 4+ (RB1), 140 KB per indexed file and 1,048,576 KB peak RSS (RB8) (I354:51, 180, 228).

## 2. Hand-test guides D01 to D16, E01 to E02 (docs/testing/v5.0.0/)

Layout of every guide: Tier A (read only, seconds), Tier B (writes in a throwaway HOME or /tmp), Tier C (Claude sessions, API, PR, proxy). Each step has Do, Expected result (cited to code, `--help` or the recorded transcript), Pass/Fail (README.md:8-16). Step counts below are `#### Step` headings per tier (A/B/C), counted by me from the files. Time is the "Est. time" line of each guide. The guide writers ran Tier A and B and copied the output into Expected; Tier C was never run by them (R5:80, R5:109). Guides exist only for 5.0.0; none were written for 6.0.0 (R6:129-135, decision 6.6).

| Guide | A/B/C steps | Time (A / B / C) | What a person does | What it proves |
|---|---|---|---|---|
| D01 install, upgrade, doctor | 5/17/0 | 2 min / 20-30 min / none | Install 5.0.0 as a new user and upgrade a 4.3.5 install in a throwaway HOME with stub codegraph, orca; run `update`, `install --force`, `./update.sh`, `install-skill`, `doctor` | Fresh install and upgrade work, codegraph is acquired, old Serena and codebase-memory registrations retire, real HOME untouched (Step 22) |
| D02 MCP servers | 8/6/2 | 3 / 5 / 10 min | `superclaude mcp` dry runs, removed servers rejected, project-scope install in a temp project; litellm gateway needs operator network | MCP registration surface and rejections |
| D03 codegraph, /sc:graph, /sc:impact | 3/5/10 | 2 / 3 / 15-25 min | Fixture repo, auto-index hook on, off, skip; `/sc:graph`, `/sc:impact` by symbol, `--diff`, `--tests`; kill switches | Index hook and the two commands work and degrade without stopping |
| D04 session memory | 1/1/7 | 1 / 2 / 20-30 min | `/sc:save`, `/sc:load`, `/sc:pm` in sessions; check `.superclaude/memory/` | File-based memory (commands removed in 6.0.0) |
| D05 routing, core files, issue templates | 4/1/11 | 2 / 1 / 25-35 min (+5 for EXTERNAL) | `/sc:help`, `/sc:recommend`, removed core files absent, `ISSUE-*.md` checksum, file a test issue in a throwaway repo | Routing guide table matches, retired files gone, templates unchanged |
| D06 plan, implement, review cap | 2/1/6 | 2 / 2 / 25-45 min, long run 45-120 min, optional Step 9 30-90 min | Hook injection check; `/sc:troubleshoot --fix`; `/sc:workflow` then `/sc:implement` on a scratch repo; optional unfixable defect | Plan package, ledger, impact warning, archive, review cap and escalation |
| D07 /sc:pr-submit | 4/1/8 | 3 / 5-10 / 1-3 h | Clone the fork, sandbox branch, open PRs at `--monitor 0` to 3, wrong-head refusal, `--max-rounds 6` refused | PR target and guards, level behavior. Includes a deliberate bare `gh repo view` at :115 (Clay ruling I354:324) |
| D08 ccsession | 3/10/4 | 3 / 25-35 / 20-40 min | Names, `/rename` sync, `--here`, `--list`, `--rm`, `--ask`, `ccsession-orca`, shim survives its terminal, in a second throwaway HOME (`/tmp/d08/c-home`, D08:17) | Session naming and per-worktree lists; the only guide that runs Tier C in a throwaway HOME |
| D09 freshness hooks, Pragmatic | 3/12/9 | 2 / 5 / 15-20 min | Edit of an unread file blocked, Read then Edit allowed, new-file Write allowed, `<session-context>` block, telemetry log | Hooks in `settings.json` do what they say |
| D10 sprint | 3/9/5 | 2 / 5 / 20-40 min | Dry run, 4 real runs of 2 tiny tasks, resume, parallelism | Removed in 6.0.0 |
| D11 roadmap, tasklist | 1/8/3 | 1 / 5 / 30-90 min | Dry run, input limit, one quick-depth run (about 15 sessions), validate | Removed in 6.0.0 |
| D12 reflect | 5/11/3 | 2 / 10 / 20-60 min | `contract-status`, `reflect run` with stub and `openai_compat` transports, exit codes 0/10/11/2, `--fix` | Fail-closed verdict, exit codes. Still shipped |
| D13 prd, cli-portify, cleanup-audit | 2/9/4 | 1 / 5 / 1-3 h | Dry runs and one light run each | Removed in 6.0.0 (cleanup-audit CLI only; `/sc:cleanup-audit` stays) |
| D14 swarm | 3/13/2 | 2 / 15 / 15-30 min | `validate-lenses`, `scaffold`, stub run, `status`, `logs`, `--detached`, `--tui`, proxy run, `/sc:swarm-wizard` | Swarm pipeline. Still shipped, in backlog |
| D15 eval harness | 6/8/1 | 5 / 10 / 15-20 min | `eval list`, `describe`, `doctor`, `run` into /tmp, `/sc:cli-eval` | Eval harness works (maintainers, Linux only). Still shipped |
| D16 init-lite, recommend, ic | 5/14/2 | 5 / 15 / 10 min | `init-lite --context-optimized`, `recommend cache get`, `ic --help`, `ic --no-yolo` with temp AIENV | Launcher and audit helpers. Still shipped |
| E01 ccsession tier policy (sysop) | 2/6/2 | 3 / 15-20 / 15-25 min | Temp env file via `AIDEV_AI_DEFAULTS_PATH`; rule grammar, precedence, broken entry stops launch | Tier rules (never touch `/etc/aidev02/aienv.d/defaults.sh`) |
| E02 model-data publishing (sysop) | 2/7/4 | 2 / 10-15 / 30 min + review | `CCSESSION_MODELS_URL` at a candidate file, temp cache; publish to master only on purpose | Candidate `ccsession-models.json` passes schema 2, 256 KiB cap |

Total 5.0.0 time for a full pass by one person is not stated anywhere. Summing the Tier C figures gives well over a working day (UNVERIFIED arithmetic, mine). Hand testing of 5.0.0 ran from 2026-11-05 (I354:315-330) to Clay's closing summary on 2026-11-29 (I354:1522-1552), 24 days; the earlier brainstorm's seed-brief F14 says it ran "about 24 days after the tag".

## 3. What `/sc:post-release` does today

Command file: src/superclaude/commands/post-release.md (85 lines, a thin interface that only hands off to the skill, :47-52). Skill: src/superclaude/skills/sc-post-release-protocol/SKILL.md (354 lines). It runs AFTER the tag exists (SKILL.md:30, 71-73) and is the follow-through, not a gate (SKILL.md:41). Input: a tag and optional `--output` (default `docs/testing/<version>/`, post-release.md:35-36).

Steps (SKILL.md wave names):
- Wave 0 (SKILL.md:65-83): resolve the tag, find the previous tag, locate release artifacts, open `<output>/audit.log` in append mode.
- Wave 1 (:87-105): anchor every scan to the TAG, not the working tree; check the tag is an ancestor of the default branch (fetched live); choose ground-up or additive by looking for a prior `post-release-manifest.json`.
- Wave 2 (:109-138): discover the surfaces; classify the install surface as `vm-e2e`, `local-deploy`, `package` or `no-install-surface`. IronClaude is `package` (R5:18, R6:18). The RUN header is emitted after this wave.
- Wave 3 (:142-171): per workstream choose one-shot or decompose; read-only scanner agents fan out; a consolidator builds one coverage matrix and gap list; nothing is written before that gate.
- Wave 4 (:175-199): update and create artifacts for the five workstreams below; run the Workstream C install run.
- Wave 5 (:203-313): write `post-release-report.md` and `post-release-manifest.json`, emit the RESULT header (`status`, `c_e2e_result`, `gap_list`, and others), 8 return-contract fields.

The five workstreams (SKILL.md:43-49, refs/workstream-playbook.md):

| Workstream | Output | Functional proof or paper? |
|---|---|---|
| A user docs | updated and new files under README, docs/getting-started, docs/user-guide | Paper. Checked by reading code and `--help`; v6 used grep and a link checker (R6:84, 159) |
| B technical docs | developer-guide, reference, architecture notes | Paper. Claims tagged CODE-VERIFIED, CODE-CONTRADICTED or UNVERIFIED (workstream-playbook.md:62); v6 used a citation checker script (R6:90) |
| C install and deploy | `c-e2e-run.sh`, `c-e2e-transcript.txt`, updated install docs | FUNCTIONAL. The only workstream that must run something to green (workstream-playbook.md:76-110). For the `package` class: a fresh pipx venv and a throwaway HOME under /tmp started with `env -i`, new-user install, then upgrade from the previous release, then `./update.sh` from a clone (R6:106-107). Real HOME compared before and after (R6:106). A red result is a valid outcome (SKILL.md:195) |
| D user hand-test guides | `docs/testing/<v>/user/D01...` from `templates/user-test-guide.md` | WRITES the hand-test guides. Paper at authoring time, but the writers ran Tier A and B steps to copy real output (R5:80). Tier C never run (R5:109) |
| E sysop hand-test guides | `docs/testing/<v>/sysop/E01...` from `templates/sysop-test-guide.md` | WRITES the sysop guides; first decides whether a sysop surface exists. Same limit |

What was and was not proof in the two real runs:
- 5.0.0 (ground-up, 28,553 s, 66 plan tasks, status partial; R5:1-10, 24): install run GREEN with `SUMMARY s1_install=0 s1_doctor=0 s1_second=0 s2_install=0 s2_doctor=0` (R5:65); full suite 14610 passed (R5:98); 16 user and 2 sysop guides created, no Tier C step run; per-task review by a fresh reviewer (R5:95).
- 6.0.0 (additive, 2,889 s, inline with no subagents, status partial; R6:1-10, 158): install run GREEN in three scenarios (new user, upgrade from a genuine 5.0.0, update.sh) with `RESULT: GREEN` and `REAL_HOME_UNCHANGED` (R6:106-107, 127); D and E skipped by decision 6.6 (R6:129-135); verification "mechanical, not independent" (R6:159); suite before and after 13 then 9 load-sensitive failures that pass alone (R6:143-152).

The command is not a gate: nothing blocks a release on its result. The only test attached to it is the eval suite `post_release_command_contract.yaml` (live copy src/superclaude/cli/eval/suites/post_release_command_contract.yaml, same as RAW copy). It checks that the command and skill files exist, the command activates the skill, and the installer maps the command and skill split (suite lines 3-24, 51-80). It is wiring only, `home_strategy: shared`, reads the source tree, and cannot test an installed candidate (earlier brainstorm seed-brief F7).

Issue 429 (open, P1) is the request for this skill: a real-world pre-sign-off set plus abuse QA, agent-run where possible, an issue with a runbook for human tasks, a scorecard and a pass score (RAW/issue-429.txt:1-14). Its 2026-11-23 review (RAW/issue-429.txt:45-52) asks for: normal and misuse cases, isolated targets, allowed actions, agent or human routing, evidence freshness, and "a versioned scorecard ... and non-waivable blocking checks so a high average cannot hide a security or data-loss failure"; failed, missing or unverified evidence "must prevent sign-off". Its recommendation: reuse post-release evidence structures, "rather than treating documentation completion as functional success".

## 4. Gates G1 to G9 (docs/developer-guide/release-procedure.md:123-133)

Any failure is a no-go and goes back to the release owner (release-procedure.md:108). The table is at :123-133. "When" is the column of the doc. My classification is a reading, not a decision.

| Gate | What it runs | When (doc) | Test or merge-time check? | Could release-testing cover it? |
|---|---|---|---|---|
| G1 Fork target | `git remote -v`; every `gh` names `--repo IronbellyOrg/IronClaude` | before merge | Merge-time guard (repo and command hygiene) | No. Keep in `release`. Cheap to repeat in the candidate record as a precondition |
| G2 CI on the exact commit | `gh run list --workflow Tests --event push --branch master --commit <merge-sha>`, wait up to 30 min | after merge | Merge-time. It reads GitHub results for the merge commit, which does not exist yet at candidate time | Partly. A candidate test could read the `Tests` run on the staging head (the `Tests` workflow also runs on PRs, test.yml:3-6 via release-procedure.md:3, 85). Keep G2 on the merge commit in `release` |
| G3 Version consistency | grep `pyproject.toml`, `__init__.py`, `superclaude --version` | before merge | Merge-time (release prep). Version is typed in three places; BRM notes version is two strings on both branches so it cannot tell a tested commit from an untested one (BRM:80) | No for the check itself. The candidate record must carry the commit sha |
| G4 Changelog cut | `grep -n '^## ' CHANGELOG.md` | before merge | Merge-time (release prep) | No |
| G5 Full local suite and gates | `make test`; `make lint`; `make verify-sync`; `make verify-deps`; `make lint-architecture` | before merge | TEST. Detached checkout of the reviewed head, after `make sync-dev` (:86-93) | Yes. Strongest candidate. Recorded numbers: 5.0.0 14610 passed (R5:98); 6.0.0 22707 passed, 1 failed (I571:1584, 1597) |
| G6 Package builds | `uv build` | before merge | TEST (cheap) | Yes |
| G7 Upgrade path on an existing workspace | `./update.sh`; new Claude session; `superclaude doctor`; `superclaude install --list`; `/sc:graph status` | before merge | TEST. Note `./update.sh` installs the checked-out tree via `pipx install --force ./` then `superclaude install --force` (update.sh:7-10, release-procedure.md:137); a plain `install` keeps files so does not test an upgrade (:138) | Yes. Overlaps with the earlier brainstorm's light row items 2 to 5 |
| G8 Release-specific checks | "Whatever checks the owner names for this release" | before merge | TEST slot, empty by default. Empty for PR 856 and PR 1229 (BRM:256). For 5.0.0 it was the post-merge codegraph check and QA-loop findings (:132) | Yes. This is the natural home of the catalogue |
| G9 No open PR meant for this release | `gh pr list --state open` | after merge | Merge-time bookkeeping | No |

Evidence that gates and the catalogue overlap: in 6.0.0, "G7 and G8 (d) pass in a throwaway home with a genuine 5.0.0 install (the 12 commands and 5 skills are removed, `doctor` is healthy, a second run does nothing)" (I571:1584), so a throwaway-HOME upgrade already ran as a gate, before the tag, once. The one failed check at G5 was accepted by Clay and fixed in #646 after the tag (I571:1597, 1608).

The earlier brainstorm proposed changing only G8: "G8 default: the light row, plus the full tier when triggered, recorded in the release PR body" and keeping G7 as is, with the light row run next to it (BRM:256-257, 421).

## 5. The earlier brainstorm's light row and full tier (BRM = release-branch-model-brainstorm/.dev/brainstorms/20261208-release-branch-model/merged-requirements.md)

Light row, quoted (BRM:29, 82-109):

"Every promotion to `master` gets a short "light row" of five checks (ESTIMATE: 0.5 to 0.75 hours for the tester)."

"Each command is `HOME=<throwaway> uvx --python /usr/bin/python3 --from git+https://github.com/IronbellyOrg/IronClaude.git@<H> superclaude <subcommand>`." (BRM:89; so no later call resolves to the copy baked into the image at /usr/local/bin)

| # | Check | Needs a `claude` login? |
|---|---|---|
| 1 | Fresh install of exactly `<H>`: `superclaude install` | No |
| 2 | Upgrade: install the baseline into the same throwaway HOME, then `<H>` over it with `install --force`, and assert nothing was dropped | No |
| 3 | `superclaude doctor` (7 checks; it never calls Claude), including its codegraph check (`doctor.py:146`) | No |
| 4 | `superclaude install --list` (read-only, `install_mcp.py:1060`) | No |
| 5 | `/sc:graph status`, run in the tester's real, already logged-in Claude session against a checkout or workspace where `<H>` is installed. Never in the throwaway HOME | Yes, for this item only |

Extra rules in the same section (BRM:99-109): the upgrade baseline is the commit pinned on Coder main (`ARG IRONCLAUDE_GIT_SHA` in `Dockerfile.coder`), not the last tag; before `install --force` list every hook command in the throwaway `settings.json` and "assert every one is still present", plus the help file exists, the run-ledger hook is executable and an IronClaude hook entry exists, "Any missing entry is a FAIL, not a note" (these are the three conditions `install.sh` checks at workspace start, `install.sh:143-146`); `install` exits 1 if the codegraph phase fails (`main.py:241-255`); a codegraph download failure is recorded SKIP and retried once, not a product finding; if no tester has a login, item 5 is SKIP and the owner decides. Time "omits a cold uv cache, a codegraph download and the up to 30 minute G2 wait". The shell for the hook assertion and the exact UV variables were never run (UNVERIFIED, BRM:89, 101).

Full tier, quoted (BRM:115-120): "The full tier runs when the release changed hooks, the installer, user settings, agents or skills, or carries more than about 50 PRs. The 50 is a judgment drawn from PR 1229's 175 PRs (F6). It adds, on top of the light row:"
- "`superclaude eval run --suite real`: 15 evals, each in its own throwaway HOME, needing a `claude` login, so it is a tester task (F7). The default timeout per eval is 120 seconds, so the serial ceiling is about 30 minutes (arithmetic from `real.yaml`, not measured)." My check: `real.yaml` today holds 17 evals (`grep -c '^  - id:'` gives 17, 17 with `home_strategy: ephemeral`) while its description line 22 still says 15.
- "The Tier A and B hand steps for the areas the release changed. In 5.0.0, 12 of 35 defects found after the tag came from running exactly such guide steps on the tagged build (F14, an inference)."
- "Full tier takes about 3.5 hours (ESTIMATE ...). It runs before the merge ... A second named person runs it. It cannot see slow defects: in 5.0.0 codegraph token cost and first-index memory needed days of use."

Related: docs/eval/validation-commands.md:13-20 (OPS-004) says every release candidate "MUST execute all four in sequence and produce exit 0": (1) `uv run pytest tests/cli/eval/test_describe.py tests/cli/eval/test_doctor.py -v`, (2) `make verify-sync`, (3) `uv run superclaude eval doctor`, (4) `uv run superclaude eval run --suite real --eval E1`. It is dated 2026-05-20 and its own table says command 4 was still blocked (line 20). Whether anyone runs it at release time is UNVERIFIED; release-procedure.md does not mention it.

## 6. Which test kinds actually found real defects (for weighting)

Quotes first, then my grouping. Everything is from the saved reports and issue threads; counts are theirs unless marked "mine".

Quotes:
- I354:25: "35 known defects: O1-O23 from code reading, the e2e run and the test suite; N1-N12 from the guide runs; only O1 (#352) and N7 (#29) have open issues".
- R5:24: "All 66 plan tasks passed per-task spec-compliance review, and the full test suite matches the baseline (14610 passed, 0 failed)" yet "35 code findings stay open". So the paper checks and the suite passed while 35 defects were still there.
- R5:80: "The guide writers ran the Tier A and Tier B steps, so those expected outputs are copied from real runs. Tier C steps were written but not run." N1 to N12 (R5:131-143) came from those runs: for example N7 "every real `cleanup-audit run` crashes (`AttributeError ... 'is_running'`)", N9 "`swarm run --detached` writes only `.swarm-detached-spec.json`", N11 "with IronClaude's hooks installed, the coverage gate stops every suite except `real` with exit 2".
- R5:97: the closing full-suite run found 1 new failure, `tests/docs/test_tavily_doc_alignment.py::test_docs_no_default_params_duplication`, caused by a doc the run had just written.
- R5:68 and I354:1527: the install run printed `REAL_HOME_CHANGED`, which turned out to be the live Claude session writing `~/.claude.json`; on the clean rerun "the 'real home changed' alarm did not reproduce". A false positive from running the install test next to a live session.
- I354:1274-1289: "Measurement complete; acceptance limit not met. The median difference is 3,606 input tokens". RB8 measurements: 1.40 GiB and about 3.5 GiB peaks against a 1 GiB limit (I354:1533). Only real runs on real repos found these.
- I354:1412-1428 and 1530: regrade of 10 "minor" findings gave 1 blocking, 4 Medium, 5 Note; "caught and fixed in its original loop, so no defect escaped".
- I354:1186-1187: static guard "passed (62 tests)"; PR targets "passed (106 fork PRs, none on the upstream)"; neither found a defect.
- R6:123, 179: the 6.0.0 install run hit "`Prerequisites: Claude CLI is unavailable` and exited 1" three times because Claude Code's auto-updater replaced the `claude` binary mid-run; the harness was fixed by pinning a private copy. The script's own first versions "always exited 0" until review found it (R6:127).
- R6:40, 172: the install run showed release notes numbers that differ (notes: 45 commands, 39 skills, 45 agents, 37 left; run: 45, 38, 45, 36). Found by comparing the doc with a real install.
- R6:90, 174-175: a citation checker found "120 citations differ between the two tags" in one architecture note and moved line numbers in five notes.
- I571:1584, 1597, 1608: the 6.0.0 full suite had 1 failure, "a timing-sensitive test that also failed on `integration` before any 6.0.0 change". Root cause (#646): "The cause was in the installer, not only the test: `same_content` used `filecmp.cmp`, which keeps a cache keyed on size and modification time" so a compare, overwrite, compare in one timestamp tick returned a stale "identical". Clay accepted the red check, tagged, and fixed it after. A flaky-looking test was a real installer bug.
- R6:152: 9 to 13 other failures were "load-sensitive" under `pytest -n auto` and pass alone, so the suite also produces noise that a catalogue must tolerate or run serially (mine).
- I354:1307-1327 (status index): of 13 bugs with a decision, 8 were real (rows 1, 3, 7, 11, 13, 14, 15, 16: most of them in swarm, cli-portify, reflect, roadmap validate), 5 were intended, not a bug or not reproduced (rows 4, 5, 6, 8, 9); 4 were parked (rows 2, 10, 12, 17). Those commands were exercised with "stand-in processes" and "stand-in scorer, no real model session". Several issues were filed from source inspection only ("Neither command was executed", I354:520; "no swarm review was launched", I354:512).
- I354:1522-1552 (Clay, "Rows not run" at 1540): "sprint, roadmap, tasklist, cli-portify, `/sc:save`, `/sc:load` and the task-file route no longer exist" so most of the 5.0.0 defect list is moot; "the ccsession, routing-guide, tier-policy, freshness-hook and issue-template guide steps were never run; none shows a failure".
- Earlier brainstorm seed-brief F14: "5.0.0 had 35 defects found after the tag (12 of them by running hand-test guide steps on the tagged build; 8 hours of post-release work); 6.0.0 ran its install and upgrade check on the candidate tree before merge in a throwaway home ... and shipped with one installer defect fixed later in PR 646."

My grouping (inference, say so in the catalogue):

| Test kind | Found real defects? | Evidence |
|---|---|---|
| Running real commands in a throwaway HOME or /tmp (Tier A and B guide steps, real CLI runs) | Yes, most of the 12 N-defects and the swarm, reflect, cli-portify defects | R5:80, R5:131-143, I354:1307-1327 |
| Install and upgrade run in a throwaway HOME | No product defect in 5.0.0 (GREEN). In 6.0.0 it found a harness hazard (claude auto-update) and doc-number mismatches. Its value is mostly protective: it ran before the tag in 6.0.0 and passed | R5:65, R6:106-123, 172, I571:1584 |
| Full test suite (G5) | 6.0.0: one real installer bug hidden in a flaky test; also doc drift tests in 5.0.0. Noise from load-sensitive tests | I571:1608, R5:97, R6:152 |
| Real measurement on real repos (tokens, memory) | Yes, two limit breaches only measured this way | I354:1289, 1533 |
| Code reading and doc checking (A, B, citation checker) | Many doc defects, few product defects. O1-O23 mostly from code reading | R5:127-143, R6:90, I354:25 |
| Static guards and URL list scans (review rule tests, PR target) | No defects; useful as cheap regression checks | I354:1186-1187 |
| Review-process measurements from retained records | Mixed: one real finding (regrade), the rest NOT CHECKED for lack of logs | I354:1412-1428, 1343-1345 |
| Tier C live Claude sessions, Orca, proxy, publishing | Not run in 5.0.0 by anyone for ccsession, routing, tier policy, freshness hooks, templates (I354:1540), so no evidence either way | I354:1540 |
| Misuse and abuse QA (issue 429's second ask) | No record found in these files of any such run (UNVERIFIED: not searched outside the raw folder) | RAW/issue-429.txt:1-14 |

## 7. How a test could run in a throwaway HOME, and in a Coder test template

### 7.1 Existing throwaway-HOME patterns in this repo (all verified by reading the file unless marked)

| Pattern | Where | What it gives | Limits |
|---|---|---|---|
| Install run script with `mkenv` and `run` | docs/testing/v6.0.0/c-e2e-run.sh (214 lines): `mktemp -d /tmp/ic6-e2e.XXXXXXXX` (:19), `mkenv` (:39-44) makes `$E/home` and `$E/shims` with stub `codegraph`, `orca`, `orca-ide` that exit 127, `run` (:45-56) calls `env -i HOME="$E/home" PATH=... PIPX_HOME=... GIT_TERMINAL_PROMPT=0`, tracks each step against `EXPECT_RC` into `FAILS`, `real_state` before and after (:57-62) prints `REAL_HOME_UNCHANGED` or `REAL_HOME_CHANGED` (:199), ends `RESULT: GREEN` or `RESULT: RED` (R6:127). Older 71-line version: docs/testing/v5.0.0/c-e2e-run.sh | A working, reviewed example of three scenarios: new user from a tag via pipx, upgrade from a genuine 5.0.0 (git archive plus the worktree venv python), `./update.sh` from a clone | Tied to a tag URL (`@v6.0.0`, :23); needs `.venv/bin/python` (:24-25); pins a private copy of `claude` because the auto-updater replaced the shared binary mid-run (:26-35); v5 version hardcoded Coder-image paths and ran only on a Coder workspace as user coder (I354:125); leaves the ROOT folder in place for a literal-path `rm` (:11-12) |
| Guide helper functions | docs/testing/v5.0.0/README.md:54-62 and D01 Steps 6-22; D08 Step 4 (:101-123) | Same `env -i HOME=<throwaway> PATH=<throwaway>` shape; D08 also builds a second throwaway HOME `/tmp/d08/c-home` for real Claude sessions through a helper `c8` that unsets `CLAUDE_CONFIG_DIR` and the `XDG_*` variables (D08:17-18, 449-455) | D08:480 marks UNVERIFIED that Claude Code runs in a fresh HOME without first-run screens (theme, permissions, folder trust). Other guides' Tier C runs in the REAL home and the installed hooks write `~/.claude/state/`, `~/.claude/logs/` and `$XDG_STATE_HOME/superclaude/codegraph-init.log` (README.md:58-61) |
| cliEval harness | src/superclaude/cli/eval/ (isolation.py, runner.py, commands.py). Suite field `home_strategy` enum `ephemeral`, `seeded`, `shared` (suites/suite.schema.json:94-97); `HomeIsolation` `mkdtemp`s a private HOME per eval and removes it unless kept (isolation.py:1-60, 362-420); `eval run --keep-home` (commands.py:1607). Suite `real.yaml`: all 17 evals are `home_strategy: ephemeral` (my `grep -c`), PTY-driven, need `claude`, `make`, `jq`, `git`; `--no-pty` skips the whole suite (real.yaml:7-10, 22). `eval doctor` checks host capabilities, exit 2 on a hard failure or a non-Linux host (earlier brainstorm ironclaude-mechanics-facts.md:247) | The only harness with a per-test HOME, timeouts (120 s default), memory cap, artifacts and a JUnit option | Needs a Claude login (BRM seed F7); reads a source checkout and "cannot test an installed candidate" (BRM seed F7, from `post_release_command_contract.yaml:19-24`); a `shared` HOME suite reads the repo tree. Not run by any CI workflow (earlier brainstorm enrichment/ironclaude-mechanics-facts.md:167: no workflow runs `superclaude eval`) |
| Paid suite | tests/paid/ (harness.py, overlay.py, budget.py, test_terminal_asks_real.py); marker `paid_real` (pyproject.toml:149); conftest skips unless BOTH `--paid-run` and `IRONCLAUDE_PAID_RUN=1` (tests/conftest.py:31-49) | Real model sessions through an Orca worktree and coordinator, each session with `HOME` set to an isolated folder (harness.py:15-17), a budget check, XDG folders kept real so Orca and uv still work (:173-195) | Costs money; harness docstring lists three UNVERIFIED points (orca-ide under isolated HOME, first-run prompts, gateway cost records) (harness.py:21-23). Built for terminal asks, not for install tests |
| pytest with `home=tmp_path` | install helpers take a `home` argument: `setup.install_rules(home=tmp_path)` (tests/cli/test_install_user_setup.py:23-46); the CLI itself uses `Path.home()` (src/superclaude/cli/install_core.py:53, 190) so a `HOME=` override works for a real `superclaude install` subprocess | Cheap unit and integration checks of install code | pyproject markers (pyproject.toml:117-149) have no "release candidate" or "throwaway HOME" marker (my check); `integration` marker is used on 12 lines in tests/ (my `grep -c`). `addopts` has `--strict-markers` (:112-116), so any new marker must be declared |
| Light-row recipe (design only) | BRM:89: `HOME=<throwaway> uvx --python /usr/bin/python3 --from git+https://github.com/IronbellyOrg/IronClaude.git@<H> superclaude <subcommand>`; `UV_TOOL_DIR` and `UV_CACHE_DIR` never run | One command shape that cannot resolve to the image copy in /usr/local/bin | Never run (UNVERIFIED); first dry run planned there |

Hazards found in earlier runs that any throwaway-HOME test must handle:
- `install` exits 1 if the codegraph phase fails; that phase needs `claude --version` to exit 0 and a github.com download with a 60 s timeout unless codegraph is on PATH or in `~/.local/bin` (BRM:105, citing `main.py:241-255`, `install_codegraph.py:37, 308`). A throwaway HOME hides `~/.local/bin` and has a cold uv cache.
- Claude Code's auto-updater can replace the `claude` binary mid-run (R6:123, 179); pin a copy.
- A live Claude session in the real HOME rewrites `~/.claude.json`, which tripped the real-home alarm in 5.0.0 (R5:68).
- Managed settings on a host can set `cleanupPeriodDays` (this host: 90), so the retention write branch only shows with `CCSESSION_MANAGED_SETTINGS_DIR` set (R6:121, 178).
- Under `pytest -n auto` some ccsession and eval tests fail from load and pass alone (R6:152).
- `/sc:graph status` has no command-line twin; it needs a logged-in session, so it cannot run in a throwaway HOME (BRM:103).

### 7.2 The Coder test template (does not exist yet)

Facts from the earlier brainstorm's enrichment/coder-repo-facts.md (read from GitHub main on 2026-12-08; I did not re-read GitHub today). The local clone at /home/coder/workspaces/Coder is at commit 2adaa6a0 dated 2026-10-28 and is stale; I used it only to confirm file names.
- The repo has two templates, `VSCode-AIDev01` and `VSCode-AIDev02`; "No separate test, canary or staging template directory exists" (coder-repo-facts.md:229).
- The IronClaude version in the image is one 40-hex sha: `ARG IRONCLAUDE_GIT_SHA=<sha>` in `templates/VSCode-AIDev02/image/Dockerfile.coder:289` (BRM:458, 7.1 table). The Coder pin on 2026-12-08 was `4f60416f` after PR 600; PR 601 for `51f0c9a` was open (BRM:489).
- A workspace owner can set exactly three parameters, `repo_url`, `runtime`, `profile`; there is "No parameter for image tag, IronClaude ref, branch, version, or canary" and no preset (coder-repo-facts.md:222-224).
- The image is built by Terraform `docker_image.workspace` from `Dockerfile.coder` (main.tf:110-146); changing the ARG changes the image tag; an existing workspace gets it only by `coder update <workspace>` (coder-repo-facts.md:213-216, 233-237).
- The pin moves only through a bump PR opened by `ironclaude-upstream-monitor.yml`, which watches `master` HEAD (the word typed in at :41), has no `workflow_dispatch` inputs (:13), and proves only `uv tool install git+...@<sha>` plus `superclaude --version` (:255-272) (BRM seed-brief F8). So the Coder pin follows `master`, not `integration`.
- Existing test machinery to reuse or imitate: `coder-template-main.yml` job `publish_pr_candidate` pushes the PR's template as a non-active version with `--activate=false` (lines 160-170, 295); `coder-ci-orca-proof.yml` "Publishes its OWN inactive AIDev02 candidate, boots one `orca` workspace ... and runs ONE in-session proof (a single model call)" (header lines 1-8, which I re-read in the local clone); `ironclaude-pipx-probe.yml` is `workflow_dispatch` with inputs `installer` (uv or pipx), `iterations`, and an optional sha (header, local clone and coder-repo-facts.md:141, 201). `coder-ci-aidev02-contract.yml` builds the image and runs `.github/contract-tests/` inside it.
- "I found no user-facing parameter, preset or documented procedure for a human to pick a candidate version for one chosen workspace"; whether the Coder server allows creating a workspace from an inactive template version is UNVERIFIED (coder-repo-facts.md:248).
- At workspace start `catalogue/ironclaude/install.sh` checks hook entries (cited as `install.sh:143-146`, BRM:101); a dropped hook entry fails the start. That is the reason the light row asserts hooks survive `install --force`.

What the brief (RAW/briefs/02-release-testing.md:16) asks for: "A separate template pinned to a STAGING commit. The pin moves to the new staging commit when a fix lands." The minimal Coder-repo change implied by the facts above (my reading, not a design): a second template directory or template name whose `ARG IRONCLAUDE_GIT_SHA` is bumped by a person or a dispatch input, built the same way as AIDev02, plus the existing monitor, which today follows `master`, left alone. Whether a tester can pick it at workspace creation is UNVERIFIED.
