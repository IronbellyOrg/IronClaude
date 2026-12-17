# DRAFT B: issue body

Suggested title: `[BUG] Coordinator contract names no reliable source for the level and stage of a watcher-claimed issue; a claim that stops early leaves the watcher entry stuck as unknown (seen on issue 534)`

Written 2026-11-27 (about 15:20Z) by teammate draft-b for COORD-IronClaude. Every statement carries a tag. Tags: **VERIFIED** (I read the source line or ran the read-only command named next to it), **INFERRED** (my reasoning from verified facts), **UNVERIFIED** (not checked; a guess). Line numbers are for `origin/master` at `e20e8cce6` (2026-11-26 merge of PR 911) unless the text says "worktree"; I re-checked each one cited. Plain words for the project's own labels are given the first time they appear.

## What was tried

### 0. For the human: the whole issue in one page

**What happened.** On 2026-11-27 the issue watcher (a timer-run program, `superclaude issue-watch`, started by cron every minute; it checks GitHub Project fields and launches a Claude session for an approved issue) launched a session for GitHub issue 534 at 03:26Z. The launch command was `/sc:issue --claim 534 --pipeline full --submit --stage spec`. In words: "claim issue 534, run at level Full Submit (the launched agent may push its own branch and open a pull request), at stage spec (write a specification)". The watcher could not confirm the session started, so it recorded the issue as state `unknown` and has not relaunched it. That is deliberate (a relaunch could start a second agent).

**What went wrong for the coordinator.** The coordinator is the standing session that supervises the watcher's claims (COORD-IronClaude). For each claimed issue it must decide whether to start a worker. The rule: start one only for level `none`; at every other level the launched agent owns the work. The contract tells the coordinator to read level and stage from the `Stage:` and `Level:` lines of a file `.dev/issues/<N>/next-steps.md`. For 534 that file does not exist, because the claim writes it late and 534's claim stopped earlier. The coordinator then asked the owner for a level and stage and proposed `none` and `plan`. Both were wrong. The real values were Full Submit and spec, and under them the coordinator starts no worker at all.

**What this issue asks.** Decide and, if approved, make the smallest change that stops the coordinator guessing: edit one bullet of the worker contract so it names the true source of the level and stage and says what to do with an `unknown` entry. Optional second part: make the watcher's `status` command show stuck launches. Nothing is built yet.

**Decisions the owner has to make (details in the Pick-up note):** (1) what happens to issue 534 itself; (2) whether to do only the contract edit or also the `status` change; (3) where a `status` change lives (here, or inside open issue 819 or 816).

**Five checks a human can use on an agent's answer:** (a) it cites `launch-prompts.json` as the first source and does not invent a new file format; (b) it warns that the live Project fields can have moved since the launch (534's Status is now Backlog, see 1.4); (c) it never suggests `reset`, relaunching 534, or editing `dispatch.json`; (d) the contract test still passes and the bullet keeps the strings the test pins (see Done when); (e) it does not edit `~/.claude/` copies, stage `.claude/` files, or open a PR any other way than `/sc:pr-submit --monitor 3`.

### 1. Verified facts about the case

**1.1 The watcher's record of 534.** VERIFIED: `/home/coder/.local/state/superclaude/issue-watch/IronClaude/dispatch.json`, entry 534: `state: unknown`, `last_reason: launch_unknown`, `operation_id: null`, `launches: 1`, `approval_event_id: 1795749856`, `approved_at: 2026-11-27T03:24:16Z`, `approver_id: 7361222` (login ironbelly), `consumed_at: 2026-11-27T03:26:15Z`, `launch_cwd: /home/coder/workspaces/worktrees/IronClaude/Coordinator`. The code that writes this is `src/superclaude/cli/issue_watch/cycle.py:1200-1204` (outcome `unknown` calls `record.mark_unknown`, reason `launch_unknown`) and `record.py:599-616`. `mark_unknown` keeps an operation id only if Orca gave one; Orca gave none.

**1.2 The kept claim line.** VERIFIED: `/home/coder/.local/state/superclaude/issue-watch/IronClaude/launch-prompts.json` holds `"534": "/sc:issue --claim 534 --pipeline full --submit --stage spec"`, `"703"` and `"891"` at `--pipeline full --stage plan`, and `"517"`, `"597"`, `"751"` at `--pipeline none --stage debug`. It is written by `_remember_prompt` (`cycle.py:1385-1397`) just before the launch (`cycle.py:1192`). Its docstring says it is best effort: a failure "only means `status` prints no retry command". The store has a closed schema that keeps neither Status nor Pipeline (comment at `cycle.py:1366-1371`, citing requirement R23, one of the numbered requirements in `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`; I did not open that file), which is why the claim line is kept beside the store.

**1.3 How the watcher builds the claim line.** VERIFIED: the Project field **Pipeline** maps through `PIPELINE_ARGS` (`launch.py:55-62`: empty or `None` gives `none`, `Worktree` gives `worktree`, `Full` gives `full`, `Full Submit` gives `full --submit`). The field **Status** maps through `STAGE_OF_STATUS` (`launch.py:40-45`: Research, Spec, Plan, Debug give the same word in lower case; other Status values launch nothing, INFERRED from the contract text at line 303). The GraphQL read is `github.py:99-117` (`PROJECT_ITEMS_QUERY`; `fieldValueByName(name: "Status")` at line 106, `"Pipeline"` at 109). The approval is a separate read (`APPROVAL_EVENTS_QUERY`, `github.py:123`; the organization issue field `Approved` = `Yes`, requirement R35).

**1.4 The live Project item has moved since the launch.** VERIFIED by a read-only GraphQL query at about 15:19Z: issue 534's Project item (project `PVT_kwDODPJUp84Bo16j`, "Ironclaude - Development") now shows Status **Backlog**, Pipeline **Full Submit**, Approved **null**, item `updatedAt` 2026-11-27T13:36:30Z. The launch used stage `spec`, so the Status was Spec at 03:26Z. Consequence (INFERRED): reading the live Status now gives a wrong stage (Backlog starts nothing). Only the kept claim line records what was launched. Who changed the fields, and why Approved is now empty, is UNVERIFIED.

**1.5 Why the watcher stays on `unknown`.** VERIFIED at `cycle.py:983-994`: for an entry in state `launched` or `unknown` the watcher reads the issue's comments and looks for its own claim marker `<!-- sc:issue:claim -->` (`predicates.py:14`) posted after the entry's `pending_at`. If found, the entry becomes `claimed` (transition T-10). If not, the cycle ends `already_dispatched`. VERIFIED: issue 534 has no comment with that marker (`gh api repos/IronbellyOrg/IronClaude/issues/534/comments`, filtered, returns `[]`); issue 703, whose claim finished, has one (2026-11-26T16:12:06Z). So `unknown` is not "never retried" in an absolute sense: it clears itself when the claim posts its marker comment, which the skill does at Wave 6 (`SKILL.md:90`). 534's claim did not get that far. VERIFIED counts from `audit.jsonl.1` plus `audit.jsonl` (`jq`): for issue 534, 276 `not_approved` decisions, then 1 `launch_unknown`, then 356 `already_dispatched`, one per cycle, which fits about 12 hours of cycles. Every cycle still ends `exit 0 cycle_complete` (last audit line).

**1.6 The launched session exists and is alive.** VERIFIED by `orca terminal list --worktree path:/home/coder/workspaces/worktrees/IronClaude/Coordinator --json` at 15:19Z: terminal `term_87d1be5d-8274-47c9-9582-8dfb43d52023`, title `Coordinator-sc-issue-claim-534-1127-032616-06c0 · Claude Code`, connected, last output 15:18:03Z. VERIFIED by `orca terminal read` of that terminal: its visible conversation is about a different job (a "Decide Skill" built from issue 409's review), not about 534. So the "unknown" launch did start a session (a lost reply, INFERRED), the session wrote `.dev/issues/534/scout.md` at 03:27 and, as far as the folder shows, nothing more for 534, and the same session has since been used for other work. Why the claim stopped is UNVERIFIED. Files in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/534/`: only `scout.md` (VERIFIED by `ls`; it records "Earlier claim comment ID: none"). No `accuracy-check.md`, `issue-summary.md` (both Wave 4), `next-steps.md` (Wave 5), `launch-prompt.md`, claim comment (Wave 6) or worktree record. So the claim stopped at or before Wave 4.

**1.7 `status` hides it.** VERIFIED by running `superclaude issue-watch status --json --config ~/.config/superclaude/issue-watch.d/IronClaude.json`: `counts {"claimed":5,"unknown":1}`, `retry: []`, `stale: []`, `healthy: true`, `day_cap_used: 3`. The retry list needs an operation id (`cycle.py:1446`: `entry.state == "unknown" and entry.operation_id and entry.launch_cwd`) and 534 has none. The stale list needs `updated_at` older than `STALE_AGE_S = 86400` (24 h; `cycle.py:46`, `_is_stale` at `cycle.py:1347-1355`). 534's `updated_at` is 03:26:15Z, so it enters `stale` at about 2026-11-28T03:26Z (INFERRED from the code), and even then the printed row has only issue, state, reason and time (`cli.py:152-178`, read in the Coordinator worktree), with no level, stage or claim line. Gotcha, VERIFIED: `status --json` without `--config` prints `issue-watch: store_missing`, because the default config `~/.config/superclaude/issue-watch.json` (dated Nov 20) points at a store that does not exist; the live projects use `~/.config/superclaude/issue-watch.d/<Project>.json` (IronClaude, Coder, IronOrca, orchestrator-sandbox).

**1.8 The contract text today.** VERIFIED: `src/superclaude/core/WORKER-CONTRACT.md` on `origin/master`, section "Issue pipeline duties" starts at line 292, the adoption bullet is line 302. It says the coordinator "reads only the watcher store's `claimed` entry in `dispatch.json` (read-only) and `.dev/issues/<N>/issue-summary.md` and `next-steps.md` in the checkout that ran the claim. The claim's stage and level are the `Stage:` and `Level:` lines of `next-steps.md`." Two gaps follow. It speaks only of a `claimed` entry; an `unknown` entry is not described anywhere in the contract (grep for "unknown" on master finds only WC-15 and the S11 state rows, which are unrelated). And it names a file the claim writes late: Wave 5 (`src/superclaude/skills/sc-issue-protocol/SKILL.md:89` and `refs/claim.md:80`, step 2 "Write `<D>/next-steps.md`"). The next bullet (line 303 on master, "Status to command") ends with a sentence that is false for a claimed issue; open issue 772 already reports it.

### 2. Corrections to the earlier briefing (things the coordinator's preamble got wrong or left open)

1. **Ship gate is OPEN, not closed.** VERIFIED: `launch.py:48` on `origin/master` reads `GOVERNED_LEVELS_ALLOWED = True`; the installed tool (`/opt/uv/tools/superclaude`, built from commit `e20e8cce6`, per its `direct_url.json`) also reads `True`. It was flipped by PR 851 (merged 2026-11-26T04:06Z) and the release PR 856 (merged 04:28Z). The Coordinator worktree's own copy still says `False` because that worktree is at `0dd726d18` (2026-11-23), many commits behind. `first-run.txt` (`first-run: failed config: worktree_invalid`, `ship_gate: closed`) is a 2026-11-23 snapshot and is now stale (INFERRED: it is written by the first run only). Issue 772's text "every level above None is switched off" is also stale.
2. **Issue 751 is not the precedent for "unknown is not retried".** VERIFIED: 751 and its fix PR 759 are about retrying a failed first-run setup of a watcher config. The real overlaps are open issue 819 (W11, one retry of an unknown launch through Orca's operation id) and 788 (coordinator C7, unknown outcome of `worker-start`).
3. **Coder issue 545 is not about the duty model.** VERIFIED title: "Run ledger schedule for the coordinator sweep: rebuild it on a timer and register its hook". Coder 515 (cron) and 516 (every project always has a Coordinator branch, worktree and session) are the duty-model issues.
4. **The 703 pre-push warning is a warning, not a block.** VERIFIED in `.dev/issues/703/launch-result.json`: `status: launched`, warning `W-L2-ABSENT`, "limits are enforced by the L1 guard only; the agent was started". L1 = the launch-level guard hook that checks the agent's tool calls; L2 = a git `pre-push` hook that refuses pushes to main or master. The two files it names still exist (VERIFIED by `ls`: `/home/coder/workspaces/IronClaude/.git/hooks/pre-push` and `pre-push.launch-level`, dated Nov 17). INFERRED safety note: a Full Submit launch pushes, so with L2 absent only L1 protects the push; this deserves its own issue and is out of scope here.
5. **Live Project fields are not launch-time truth** (1.4). The earlier proposal "when the claim line is missing, read Pipeline and Status read-only" is unsafe for the stage. The contract text must say so.
6. **The launched session is alive** (1.6), not "alive, idle or dead, unverified".
7. **"Every cycle writes `already_dispatched`" and "never retries" are overstated.** The first holds for the 356 cycles I counted (1.5). The second is false: a claim marker comment clears `unknown` (1.5).
8. **Line numbers moved.** The adoption bullet is line 302 on master, line 296 in the stale Coordinator worktree, and about line 298 in the installed `~/.claude` copy per the earlier note (I did not re-read the installed copy). Branch from `origin/master`, never from the stale worktree.

### 3. What was tried (chronology and outcomes)

1. 2026-11-27 03:24:16Z approval event; 03:26:15Z watcher launch; entry recorded `unknown` (1.1). Outcome: a session started; the claim got only as far as the scout (1.6).
2. The coordinator tried to adopt 534 per the contract bullet; `next-steps.md` was absent. It asked the owner for level and stage and proposed `none` and `plan` (wrong). The owner challenged it. The coordinator then found the claim line in `launch-prompts.json` and the field mapping in `launch.py`. Outcome: the true values are Full Submit and spec; no worker to start.
3. Proposal REJECTED: add a front matter block to `next-steps.md` (pipeline, stage, source, launch_line, launch_state, owner_of_work and similar fields). Why: the file is written only at Wave 5, so 534 would still have had none; writing it earlier needs a skill change; it copies facts the watcher already keeps and could drift from them; it touches `templates/next-steps.md` and three test files (`tests/skills/test_issue_protocol.py`, `tests/skills/test_issue_orca_worktree.py`, `tests/skills/test_worker_contract.py`; the line numbers the coordinator noted for them are UNVERIFIED by me). The coordinator's earlier grep found no Python under `src/superclaude/cli` that parses the `Stage:` or `Level:` lines (I did not repeat that grep; I did see that the watcher builds its own claim line from Project fields, 1.3).
4. Proposal SMALLEST (recommended, see Done when): edit the adoption bullet only.
5. Proposal OPTIONAL: make `issue-watch status` list every `unknown` entry with its kept claim line even without an operation id.
6. Not done by anyone: any write to GitHub, the store or the repo; `once`, `reset`, `init-state`, `/sc:issue`. I did not read `launch.retry_argv`, so whether a `status` change is safe near the retry code is UNVERIFIED.

### 4. Root causes

- **RC1 (VERIFIED, 1.8):** the contract names a late-written file as the source of level and stage.
- **RC2 (VERIFIED, 1.2 and 1.4):** the true launch-time source, the claim line the watcher kept, is not named in the contract and is kept best effort; the live Project fields it came from can change afterwards.
- **RC3 (VERIFIED, 1.5 and 1.7):** a launch outcome of `unknown` with no operation id and no claim marker is invisible to `status` for 24 hours, then appears without level or stage, and it never fails a cycle, so nothing alerts (issue 816 would not catch it either, see Relevant files and links).

## Relevant files and links

All paths are absolute. Repo `IronbellyOrg/IronClaude` (the fork). Never touch `SuperClaude-Org/SuperClaude_Framework`. The checkout `/home/coder/workspaces/worktrees/IronClaude/Coordinator` is the coordinator's own worktree on branch `Coordinator` at `0dd726d18` (2026-11-23, STALE). Read code from `origin/master` (`git show origin/master:<path>`), and branch any change from `origin/master`. Source paths below are repo-relative; prefix with the checkout path to open them.

### Files to change (Part A) and their pins

- `src/superclaude/core/WORKER-CONTRACT.md` (source of truth; VERIFIED the installed `/home/coder/.claude/WORKER-CONTRACT.md` is a copy made by `superclaude install`; never edit it). Adoption bullet: master line 302. Section "Issue pipeline duties": lines 292-303. Next bullet "Status to command": line 303.
- `tests/skills/test_worker_contract.py` on master: `_adoption_bullet` and `_check_adoption_sources` (about lines 3290-3302) pin that the bullet starts `- **Adopt from sources`, contains `dispatch.json` and `.dev/issues/<N>/issue-summary.md`, and does not contain `worktree.json`. The negative test just below it builds a bad copy with `text.replace("writes no worktree record", ...)`, so that exact phrase must stay in the bullet or the negative test stops testing anything. `test_issue_pipeline_duties_allow_no_typing_into_a_worker_prompt` pins the phrase `types nothing into a worker's terminal` in the section and bans `terminal send`. The Full Submit push rule (`_ownership()`, "Git and GitHub ownership" section) is pinned word for word; do not edit it. VERIFIED by reading the file on master.
- Build and sync: `Makefile` targets `sync-dev` (line 109) and `verify-sync` (line 166). VERIFIED: no `WORKER-CONTRACT` file exists under `plugins/` on master (`git ls-tree`), so there is no plugin mirror to update for this file.

### Files to read, not change (Part A)

- Watcher: `src/superclaude/cli/issue_watch/cycle.py` (unknown at 1200-1204; the marker rule 983-994; prompts file 1366-1397; `status_report` 1400-1470; `_is_stale` 1347-1355; ship gate check 1029-1036 in the stale worktree, `level_gated` at line 1036 on master), `launch.py` (gate 48, `STAGE_OF_STATUS` 40-45, `PIPELINE_ARGS` 55-62, `PROMPT_PATTERN` 33-37), `github.py` (Project read 99-117, approval read 123), `record.py` (`mark_unknown` 599-616; `ENTRY_STATES` line 34: pending, launched, unknown, failed, abandoned, claimed; `_CLAIMABLE` line 447), `predicates.py:14` (claim marker), `first_run.py`, `cli.py:152-178` (status text). Anything not marked "master" was read in the stale worktree and matched master wherever I compared (cycle.py 1203-1204, 982-994, 1349, 1366, 1385, 1400, 1446; record.py 599-616).
- Claim skill: `src/superclaude/skills/sc-issue-protocol/SKILL.md` (Wave table lines 86-92: Wave 4 accuracy check, Wave 5 next-steps, Wave 6 post and claim comment, Wave 8 launch) and `refs/claim.md` (line 80 writes `next-steps.md`; line 133 table lists warning `W-L2-ABSENT`).
- Runtime state, outside the repo, read-only: `/home/coder/.local/state/superclaude/issue-watch/IronClaude/{dispatch.json,launch-prompts.json,audit.jsonl,audit.jsonl.1,first-run.txt}`; config `/home/coder/.config/superclaude/issue-watch.d/IronClaude.json` (keys: `enabled`, `state_dir`, `worktree`, `project_id`, `repo`, `owner_account_id`, `approvers_file`); cron line in `crontab -l`: `* * * * * ... superclaude issue-watch run-all` (VERIFIED). `issue-watch reset` help text: "Forfeit the launch guarantee of one issue ... allow that issue to be launched a second time" (VERIFIED by `--help`).
- Claimed-issue folders: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/534/scout.md` (only file); `.dev/issues/703/{launch-result.json,claim-comment.md,owner-grant.md,result.md}` (a finished Full-level run, for comparison).
- Earlier review notes: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/release-pr-gate-flip.md` (release PR 856, gate flip; read), `.dev/reviews/issue-draft-contract-20261127/00-preamble.md` (the coordinator's briefing; contains the errors listed in What was tried, section 2).

### Files for Part B only (optional `status` change)

- `src/superclaude/cli/issue_watch/cycle.py:1400-1470` (`status_report`) and `cli.py:152-178` (`_print_status`).
- `tests/issue_watch/test_cli.py` on master: `test_status_json_has_exactly_the_design_fields` (line 893) pins the exact key set `healthy, last_completed_cycle_age_seconds, disabled_since, next_permitted_at, counts, day_cap_used, stale, retry`; `test_status_retry_lists_only_unknown_entries_with_an_id_and_a_cwd__ac9_fr015` (line 1036) pins that `retry` holds only unknown entries that have an operation id and a launch directory; `test_status_retry_has_no_command_when_no_valid_prompt_is_kept__r23` (line 1023). A Part B change therefore alters pinned behavior ("design 10.2", the watcher design's status section, cited in the code docstrings) and must update these tests deliberately.

### Overlapping issues, pull requests and decisions (number, title, link, relationship)

Base URL for issues: `https://github.com/IronbellyOrg/IronClaude/issues/<n>`; pull requests: `.../pull/<n>`. States read with `gh` on 2026-11-27.

| Item | State | Relationship to this issue |
|---|---|---|
| #534 "Follow-ups from #339 Phase 1 (read-only sweep): open items, owner-ruled limitations and minor findings" | OPEN, assigned ironbelly | The case. Project item: Status Backlog, Pipeline Full Submit, Approved empty (1.4). Its content is a sweep follow-up list; this issue is NOT about that content. |
| #772 "Stage flow through the watcher: moving between Research, Spec, Plan and Debug, what Pipeline Full means, and a build step" | OPEN | Same contract section. It reports that the last sentence of the "Status to command" bullet (relaunch by moving Status back) is false for a claimed issue, and asks the owner four questions. Its acceptance list edits the same file. Do not edit that bullet here; coordinate. Its claim that the ship gate is closed is stale (2.1). |
| #819 "Issue watcher W11: One retry of an unknown launch outcome through Orca's operation id (FU-8, owner question Q2)" | OPEN, not built | The designed way to handle `unknown`. It needs an operation id, which 534's entry does not have, so it would not help a case like 534 (INFERRED). Its own watch-out: "never relaunches" must stay true. Owner question Q2 is unanswered (per the issue text). |
| #816 "Issue watcher W8: Alert after three bad cycles (FU-4)" | OPEN | Would make `status` exit non-zero after three consecutive cycles ending in exit 3-7. VERIFIED that 534's stuck state yields exit 0 every cycle, so W8 would not flag it. A Part B change overlaps its `status` work. |
| #821 "Issue watcher W13: Size bound for the dispatch store (FU-11)" | OPEN | Finished entries stay in `dispatch.json` (517, 597, 751 are `claimed` although all three GitHub issues are closed; 1.1 plus `gh` reads). Pruning must not drop an entry that blocks a second launch. Do not edit the store by hand. |
| #717 (watcher umbrella), #716 (coordinator umbrella), #718 (TUI dashboard), #655 (closed: Clay's original orchestrator design), #761 (gaps to check against existing work) | 717, 716, 718, 761 OPEN; 655 CLOSED | The parent lists. The dashboard (#718) is where the owner is meant to answer approvals and would need to show launch level, stage and unknown entries; a shared way to read the claim line would serve both (INFERRED). #761 may already hold a related gap; not read by me. |
| #788 "Coordinator C7: Worker start: ... unknown-outcome handling" | OPEN | The coordinator's own `worker-start` unknown outcome (ask Orca once, retry only with the same request id). Different launch (the coordinator's worker, not the watcher's), same lesson: never relaunch on unknown. |
| #751 (fix PR #759) "retry first-run setup for a config left disabled by a failed first run" | CLOSED 2026-11-24 | NOT about `unknown`. Explains why `first-run.txt` is a stale snapshot. |
| #450 "Roll out the issue watcher: live test, shadow run, cron" | CLOSED 2026-11-24 | The rollout of the watcher (live test, shadow run, cron). Background only. |
| #851 and #856 (PRs) | MERGED 2026-11-26 | Opened the ship gate (`GOVERNED_LEVELS_ALLOWED = True`); #856 is the release PR into master. Level Full and Full Submit launches are live since then. |
| #707 (PR) "zero-setup watcher, per-status launch levels, Approved field, guard v2 (R1-R37)" | MERGED 2026-11-20 | The watcher design the contract builds on (owner ruling R38: this design is adopted, none of Clay's #655 orchestrator design). |
| #442 (open live observations of the launch-level guard), #678 (a bare `claude <prompt>` runs a turn outside the guard limits), #722 (owner and AI helpers share one GitHub login, so approver identity is unclear) | OPEN | Safety context of Full and Full Submit launches. #722 matters here because 534's approval was recorded as login ironbelly, the same login the owner and the helpers use. |
| #733 "Unattended mode for /sc:implement" | OPEN | Out of scope; named by #772 as the reason no build step exists. |
| Coder #515 (cron in the image), #516 (every project has a Coordinator branch, worktree and session), #545 (run ledger schedule for the sweep) | OPEN | Coder-repo issues: 515 and 516 are the duty-model basis for a standing coordinator; 545 is unrelated to adoption. Repo: `IronbellyOrg/Coder`. |

### Past decisions found in memory (files under `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/`)

- `zero-setup-watcher-decisions.md` (read in full; it is 3+ days old, treat as history): cron plus one `run-all`; one standing `COORD-<RepoName>` per project; owner 2026-11-19 allows every Pipeline level and says only the coordinator comments on the issue and moves Status to In review while a launched agent writes `.dev/issues/<N>/result.md`; owner 2026-11-20 makes the `Approved` field the approval (R35) and withdraws the rule that an approval lapses when Status or Pipeline changes (R36); owner 2026-11-21 (R38) adopts PR 707 and none of #655's orchestrator design, and requires the person's typed go for every push and merge.
- `issue-pipeline-duties-accepted.md` (read in full): owner said "Yes take on those duties" on 2026-11-18. Its 2026-11-20 update says the duties were deleted from master by PR 682. That is now out of date: VERIFIED the "Issue pipeline duties" section is on master (line 292). The acceptance covers duties only; it is not a go for a push, a merge or an issue write.
- Listed in `MEMORY.md` but not opened by me (so only the one-line index entry is the source): approvals only through chat or a dashboard response, never files; coordinator never stops polling; owner 2026-11-25 says the dashboard replaces direct coordinator talk; never default to Opus; no Artifacts.

### Broader implications

- **Safety at Full Submit (INFERRED).** The contract's push rule says the owner's Pipeline value plus an approval in the `Approved` field is the go for that one issue, and the go ends when the run ends (pinned text in `tests/skills/test_worker_contract.py`, `_ownership()`). 534's Approved field is now empty (1.4) while its launched session is still alive. Whether any go remains for 534 is the owner's call (Decision 1).
- **One truth for "what was launched" (INFERRED).** The claim line is kept best effort in a side file because the store schema is closed. Any future reader (coordinator, `status`, the dashboard) depends on it; if it were lost, level and stage would be unrecoverable. This is the argument for Part B, or for a later schema change; it is not an argument for a metadata block in `next-steps.md`, which stays unwritten for early-stopped claims.
- **Lost launch replies are real (INFERRED).** Orca returned no confirmation although the session started. The launcher's code marks Orca's error code for this case UNVERIFIED (`launch.py:75`, "C16, UNVERIFIED"). Any retry design (#819) must prove it cannot start a second session.
- **Stale installs and worktrees.** The coordinator's own worktree is 3 days behind master and the installed `superclaude` is at master. A contract edited on master reaches the installed `~/.claude` copy only through `superclaude install`.

## Done when

Two ways to finish, in order. Step 0 comes first because the work below is only allowed after it.

**Step 0 (decision, no code).** The owner records in chat which of these applies: (A) contract edit only, (A+B) contract edit and `status` change, or (drop) neither. An agent that skips this and edits files has not finished; it has overstepped. The agent's first deliverable is a short recommendation with the evidence in sections 1 and 2 of What was tried, not a diff.

**Part A: the contract edit (required if the owner says A or A+B).** Done when all of these hold, each one checkable:

1. The adoption bullet in `src/superclaude/core/WORKER-CONTRACT.md` (still the single line beginning `- **Adopt from sources`) says, in plain words: the level and stage of a watcher-claimed issue are the `--pipeline` and `--stage` of the claim line the watcher launched, kept in `launch-prompts.json` in the `state_dir` of that project's watcher config; the coordinator reads that first. `dispatch.json` and `.dev/issues/<N>/issue-summary.md` stay named. `next-steps.md` `Stage:` and `Level:` lines are named as a cross-check when the file exists, not as the source.
2. The bullet says what to do when the kept line is missing: do not guess and do not read the live Project fields as if they were the launch values (they can move after the launch, as 534's did); report the gap to the owner and ask. It may name the Project fields Pipeline and Status as evidence to show the owner, never as the answer.
3. The bullet (or one bullet next to it) covers a watcher entry in state `unknown`: the coordinator reports it to the owner with the entry's facts (issue, state, reason, times, whether an operation id exists, the kept claim line); never re-claims it, never runs `issue-watch reset`, never edits `dispatch.json`, and starts no worker for it; the entry clears by itself when the claim's marker comment appears (1.5).
4. The existing pins still pass unchanged: bullet starts `- **Adopt from sources`; contains `dispatch.json` and `.dev/issues/<N>/issue-summary.md`; does not contain `worktree.json`; still contains the phrase `writes no worktree record`; the section still has `types nothing into a worker's terminal`; the ownership section (Full Submit push rule) is untouched; the "Status to command" bullet is untouched (issue 772 owns its false last sentence).
5. New tests in `tests/skills/test_worker_contract.py`, next to `_check_adoption_sources`: one that the bullet names `launch-prompts.json` and `unknown`, and a paired negative test that fails when either is removed, in the style of the existing pair.
6. `uv run pytest tests/skills/test_worker_contract.py -v` passes; `make sync-dev` then `make verify-sync` pass; `git status` shows no staged path under `.claude/` except `.claude/settings.json`; nothing under `~/.claude/` was edited by hand.
7. Opened as a pull request only through `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, from a branch based on `origin/master` (not on the stale Coordinator worktree), with the pull request URL checked to be `https://github.com/IronbellyOrg/IronClaude/pull/<n>`. The pull request body says it touches the same file as issue 772 and why the two do not collide.

**Part B: `status` shows stuck launches (optional; only if the owner says A+B).** Done when:

1. `superclaude issue-watch status --json --config <project config>` and its text form list every entry in state `unknown`, with or without an operation id, giving issue number, last reason, `updated_at` and the kept claim line or `null`. The claim line is printed only if it fully matches `launch.PROMPT_PATTERN` (the same test `status_report` already applies at `cycle.py:1449`), so no issue text can reach the output.
2. It stays read-only: no lock, no write, no `gh` call, no Orca probe (the contract of `status_report`, docstring at `cycle.py:1416-1419`). No retry command is printed for an entry that has no operation id.
3. The key set pinned by `test_status_json_has_exactly_the_design_fields` and the behavior pinned by `test_status_retry_lists_only_unknown_entries_with_an_id_and_a_cwd__ac9_fr015` are changed on purpose, with the owner's answer to Decision 2 quoted in the pull request. Tests added: an unknown entry without an operation id appears with its claim line; one without a kept line shows `null`; a kept line that does not match the pattern is not printed.
4. It does not duplicate issue 816 (alert and exit code) or issue 819 (retry). The pull request says which of the three it belongs to, or the owner says in chat to keep them separate.

**Not part of done (do not do):** anything under "Must NOT be done" in the Pick-up note.

## Pick-up note

### Read this first (30 seconds)

You are coming in blind. Nothing is built. Your first output is a recommendation to the owner (login `ironbelly`), in plain English, answering Decisions 1 to 3 below with evidence from What was tried. Do not change files until the owner answers in chat. The one-page summary for a human is What was tried, section 0.

### Re-check these first (state moves fast; all read-only)

Run them yourself; do not trust the numbers in this body after a few hours. If any differs, say so in your answer.

1. `superclaude issue-watch status --json --config ~/.config/superclaude/issue-watch.d/IronClaude.json` (always with `--config`; without it you get `store_missing`). Expect `unknown: 1` for issue 534 unless something changed.
2. `jq '.entries["534"]' /home/coder/.local/state/superclaude/issue-watch/IronClaude/dispatch.json` and `jq '."534"' /home/coder/.local/state/superclaude/issue-watch/IronClaude/launch-prompts.json`.
3. `gh api repos/IronbellyOrg/IronClaude/issues/534/comments --paginate --jq '[.[] | select(.body|contains("<!-- sc:issue:claim -->"))]'` (read-only). A non-empty result means the claim finished and the watcher will move the entry to `claimed` by itself.
4. `orca terminal list --worktree path:/home/coder/workspaces/worktrees/IronClaude/Coordinator --json` and look for the title containing `sc-issue-claim-534`.
5. `git fetch origin && git show origin/master:src/superclaude/core/WORKER-CONTRACT.md | grep -n 'Adopt from sources'` to confirm the line number before citing it.
Per the repo's read rules, a `cat` or `grep` result is not a tracked Read: use the Read tool on any file before you edit it.

### Decisions already made (do not reopen without the owner)

- The watcher is the merged design of PR 707; cron plus `run-all`; one standing coordinator per project; the person's typed go for every push and merge (owner R38, 2026-11-21; memory `zero-setup-watcher-decisions.md`).
- The watcher may launch every Pipeline level; the ship gate is open on master since 2026-11-26 (PR 851 and release PR 856, both merged; VERIFIED).
- Approval is the `Approved` field set to Yes (R35); an approval is not voided by a later Status or Pipeline change (R36, owner 2026-11-20).
- The coordinator starts a worker only for level `none`; other levels run their own agent (contract line 303 on master, VERIFIED).
- The coordinator never relaunches a dead worker by itself; every retry is a new Task (WC-6, `WORKER-CONTRACT.md:73`, VERIFIED heading only).
- Approvals, grants and Rulings are given in chat or by a dashboard response, never by asking the owner to write a file (memory index line, not re-read).
- The metadata block on `next-steps.md` was considered and REJECTED (What was tried, 3).

### Open decisions (the owner's; ask exactly one at a time, with a recommendation)

1. **What happens to issue 534.** Context: its watcher entry is `unknown`; its launched Full Submit session is alive but doing other work; its Project item no longer has Approved (1.4); the session may still hold a launch grant that, per the contract, was "Pipeline value plus Approved". Options: (a) leave everything as is; the entry clears itself if the claim ever posts its marker, and nothing is pushed unless a person says so; (b) a person closes or redirects that session by hand; (c) `issue-watch reset 534 --forfeit-guarantee` (owner only; lets the watcher launch a SECOND Full Submit agent while the first is still alive, so it is a bad choice until the first is stopped). My recommendation: (a) now, and (b) if the owner wants 534 re-run later. It is the owner's call; the coordinator must not choose it.
2. **Part A only, or A and B.** Recommend A now (small, reversible, one file plus tests) and put B inside the owner's chosen home (#816 or #819) rather than a third place.
3. **Where Part B lives**, if wanted: own pull request, or folded into #816 (status alert) or #819 (unknown retry). #819 needs an operation id, which 534 lacks, so it is a poor home for a case like 534 (INFERRED).
4. (Later, not for this issue) File a separate issue about the stale L2 pre-push files for Full Submit launches (What was tried, 2.4), and one about `status` printing for entries that never clear. Not decided; do not file without the owner's go.

### Must NOT be done

- No GitHub write of any kind (comment, label, Project field, issue edit, close) without the owner's typed go in chat for that exact action.
- No `superclaude issue-watch once`, `reset`, `init-state`, and no `superclaude issue-pipeline` write verb (`adopt-create`, `record-create`, `complete` and similar) and no `/sc:issue` for 534.
- No edit of `dispatch.json`, `launch-prompts.json`, `audit.jsonl` or any file under `/home/coder/.local/state/superclaude/` or `/home/coder/.config/superclaude/`.
- No relaunch, claim, stop or message of the live 534 session (`term_87d1be5d-8274-47c9-9582-8dfb43d52023`). It belongs to the owner's current work.
- No front matter block in `next-steps.md`, no new state file, no schema change of the store.
- No edit of `/home/coder/.claude/` files, no `git add` of any `.claude/` path (only `.claude/settings.json` is tracked), no `git add -f`.
- No push, merge or PR except through `/sc:pr-submit --monitor 3` and with the owner's go; never to `SuperClaude-Org/SuperClaude_Framework`; no Orca link flags (`--issue`, `--pr`) for this repo.
- No edit of the "Status to command" bullet (issue 772) or of the Full Submit push rule (pinned word for word).
- Do not default to an Opus model for helper agents (owner rule, 2026-11-24, memory index). Use `uv run` for Python; never bare `python` or `pip`.

### Hazards and gotchas

- The Coordinator worktree is stale (`0dd726d18`, 2026-11-23). Its `launch.py` says the gate is closed; master says open. Always read `origin/master`.
- `status` needs `--config`; without it `store_missing` looks like a broken watcher but is a leftover default config (1.7).
- The 24-hour stale window ends at about 2026-11-28T03:26Z; after that `status` lists 534 under `stale` (text: `issue 534 unknown launch_unknown updated <time>`) with no level or stage. Do not treat that row as new evidence.
- Audit and store counts grow every cycle; the numbers 276 / 1 / 356 in 1.5 are as of 15:18Z on 2026-11-27.
- Do not trust a single source for the stage. If `launch-prompts.json` and `next-steps.md` ever disagree, the kept claim line is the launch-time record, but say so to the owner instead of choosing silently.
- Unverified, so do not state them as facts: why 534's claim stopped; who cleared Approved and moved Status to Backlog at about 13:36Z; whether Orca's launch really lost the reply; what R23 says in full; the exact test line numbers in the rejected-proposal list.

### How to answer

Plain English, no em dashes, every code or label explained where it first appears, every file named by its full path. End with one recommended next action and one line per answer saying what each answer does. Return the recommendation to whoever asked you; if you were told to write a file, write only that file.
