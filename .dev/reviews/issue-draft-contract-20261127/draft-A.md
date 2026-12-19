Proposed issue title: `[BUG] The coordinator cannot find the stage and level of a watcher claim that stopped early, and the watcher's status shows nothing for a launch it marked unknown`

How to read this body. Every statement carries a tag: **VERIFIED** (the command or file:line used is named), **INFERRED** (a conclusion from verified facts) or **UNVERIFIED** (not checked; never build on it). Facts were read on 2026-11-27 between about 15:00 and 15:30 UTC. Two source trees exist and they differ: the checkout `/home/coder/workspaces/worktrees/IronClaude/Coordinator` (branch `Coordinator`, commit `0dd726d18`) is 219 commits BEHIND `origin/master` (`e20e8cce6`). Line numbers below say which tree they come from. Do the work on a branch cut from `origin/master`, not from this checkout (VERIFIED: `git log --oneline HEAD..origin/master | wc -l` printed 219).

## What was tried

### For a human: the whole issue in plain English

**What happened.** A GitHub tool called the issue watcher (a program that runs every two minutes, `superclaude issue-watch`) saw that the owner approved issue 534 (the open umbrella issue "Follow-ups from #339 Phase 1 (read-only sweep)") and started a Claude session to work on it. The watcher could not confirm the session started, so it wrote the issue down as `unknown` and, by design, never started it again. That is deliberate: starting twice could put two agents on one issue.

**What went wrong.** The standing coordinator (the long-running Claude session that supervises work for this project, named COORD-IronClaude) had to decide whether to take over issue 534. Its rulebook (the worker contract) says to read the issue's stage and level from a file `next-steps.md`. That file did not exist for 534, because the claim stopped before writing it. The coordinator then asked the owner for the level and stage and proposed the wrong ones (`none` and `plan`; the real ones are Full Submit and `spec`). The true values were sitting in a small file the watcher keeps, which the rulebook never mentions.

**Why it matters.** (1) A wrong level could make the coordinator start a worker on an issue that already has its own launched agent: two agents, one issue. (2) The watcher's own `status` command printed "nothing to retry, nothing stale" for this stuck launch, so no tool flagged it. (3) The watcher store still marks four closed issues as `claimed`.

**What the human decides (nothing is decided yet).**
1. Whether to approve the smallest fix: edit one bullet of the worker contract (the "Adopt from sources" bullet, one paragraph) so the coordinator reads the watcher's kept claim line first and reports an `unknown` entry to the owner instead of re-claiming it.
2. Whether to also change `issue-watch status` so it lists every `unknown` entry with its kept claim line (optional, small Python change).
3. What to do about issue 534 itself (see "Open" in 4.1 of the Pick-up note). Nothing in this issue authorizes touching 534.

**How to validate the agent's answer.** Check that it (a) quotes the live lines it relies on, (b) does not edit anything under `~/.claude/` or stage anything under `.claude/`, (c) leaves the watcher store, `reset` and `once` alone, (d) keeps the contract test passing (`uv run pytest tests/skills/test_worker_contract.py -v`), and (e) gives the owner one question at a time with one line per answer.

### 1.1 The incident (timeline, all UTC, 2026-11-27 unless stated)

| Time | Event | Tag and source |
|---|---|---|
| Nov 12 | Issue 534 created; label `issue-watch:trigger`; assigned to `ironbelly`; 6 comments; OPEN | VERIFIED `gh issue view 534 --json ...` |
| 03:24:16 | Owner approved it. Watcher recorded `approval_event_id 1795749856`, `approver_id 7361222` (login `ironbelly`) | VERIFIED `dispatch.json` entry "534" |
| 03:26:15 | Watcher launched `/sc:issue --claim 534 --pipeline full --submit --stage spec` in `/home/coder/workspaces/worktrees/IronClaude/Coordinator`; outcome `unknown` | VERIFIED `launch-prompts.json`; `dispatch.json` `state: unknown`, `last_reason: launch_unknown`, `operation_id: null`, `launches: 1`, `attempts: 0` |
| 03:26 | An Orca terminal titled `Coordinator-sc-issue-claim-534-1127-032616-06c0 · Claude Code` exists and is connected (so a session DID start; the watcher just could not confirm it) | VERIFIED `orca terminal list --worktree path:<Coordinator> --json` (read-only) |
| 03:27 | `scout.md` written by the `issue-worker-t3` agent (first GitHub lookups). Nothing after it | VERIFIED `ls -la .dev/issues/534` shows only `scout.md` |
| 03:28:14 on | Every cycle writes decision `already_dispatched` for 534 | VERIFIED `jq` on `audit.jsonl`: first such 534 line 03:28:14; the only 534 lines that are neither `already_dispatched` nor `not_approved` are `launch_unknown` at 03:26:15 |
| 15:18 | `status --json --config ~/.config/superclaude/issue-watch.d/IronClaude.json` printed `{"counts":{"claimed":5,"unknown":1},"healthy":true,"retry":[],"stale":[],...}` | VERIFIED, run 2026-11-27 |

**That 534 terminal today.** Its last 30 screen lines (read-only `orca terminal read`) show an unrelated conversation (turning the issue 409 decision review into a "Decide" skill and a new session for it), not claim work on 534 (VERIFIED). So the launched claim session is either finished, abandoned or reused by a person for other work; which one is UNVERIFIED. Treat "is the 534 agent alive and working on 534" as NO until proven otherwise (INFERRED).

Plain words for "level": Full Submit (Project field Pipeline = `Full Submit`) means the launched agent owns the work, may push its own branch and open a pull request through `/sc:pr-submit --monitor 3`. That permission is the owner's Pipeline value plus an Approved field value, for that one issue only. The per-level wording is in `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` (lines 23-31 here; read in part only).

### 1.2 Where the watcher gets level and stage (the true source), VERIFIED

- Level comes from the Project field **Pipeline**; stage from the Project field **Status**. Mapping in `src/superclaude/cli/issue_watch/launch.py`: `STAGE_OF_STATUS` (Research/Spec/Plan/Debug to `research/spec/plan/debug`) at lines 40-45 in both trees; `PIPELINE_ARGS` (empty or `None` to `none`, `Worktree` to `worktree`, `Full` to `full`, `Full Submit` to `full --submit`) at lines 63-69 on origin/master and 55-61 in this checkout.
- `build_claim_prompt` (`launch.py:112-133` in this checkout) builds the line `/sc:issue --claim <n> --pipeline <level> --stage <stage>`.
- The Project read is a GraphQL `fieldValueByName(name: "Pipeline")` in `src/superclaude/cli/issue_watch/github.py` near line 109 (UNVERIFIED: that file was not re-read by this author).
- Launch sequence in `cycle.py` (same line numbers in both trees): pending record saved `:1184-1185`; claim line kept best effort by `_remember_prompt` at `:1192` (function `:1385-1397`; its docstring says a failure "only means `status` prints no retry command"); launch `:1193`; an `unknown` outcome calls `record.mark_unknown` (`:1200-1204`), which stores an `operation_id` only if Orca gave one (`record.py:599-617`). For 534 Orca gave none.
- The dispatch store is a closed schema: the comment at `cycle.py:1366-1371` says it "keeps neither the Status nor the Pipeline that chose the prompt (R23)". R23 is the watcher-design requirement that closes the store's fields. So the claim line is kept beside it in `launch-prompts.json`. Do not add Status or Pipeline fields to `dispatch.json`.

### 1.3 The three root causes

**RC1: the contract names a file that a short claim never writes.** VERIFIED. `src/superclaude/core/WORKER-CONTRACT.md`, section "Issue pipeline duties", the bullet that starts `- **Adopt from sources that exist after a `--pipeline none` claim.**` (line 296 in this checkout, line 302 on origin/master; the bullet is identical in both trees) says "The claim's stage and level are the `Stage:` and `Level:` lines of `next-steps.md`". The claim writes `next-steps.md` only in Wave 5 (`refs/claim.md` line 80 here, 81 on master; `SKILL.md` line 89 in both), after the scout, accuracy-check and summary waves. A claim that stops earlier leaves no file; for 534 the folder holds only `scout.md`. `templates/next-steps.md` line 6 says the `Stage:` and `Level:` lines appear "Only with --stage". And `next-steps.md` is only a copy of what the claim was given, not the source. Also: the bullet's title says "after a `--pipeline none` claim" but the section's first paragraph says the duties apply to a claim "(any level)", and 534 was level `full --submit` (VERIFIED, line 294 here).

**RC2: the true source is never named.** VERIFIED by reading the section (lines 292-303 here). The contract does not tell the coordinator to read `launch-prompts.json` or the Project fields Pipeline and Status. The kept claim line has no reader in the contract.

**RC3: the watcher's status tool is blind to an `unknown` entry that has no operation id.** VERIFIED. `status_report` (`cycle.py:1400-1459` here) lists an `unknown` entry under `retry` only when `entry.state == "unknown" and entry.operation_id and entry.launch_cwd` (`:1446`). Entry 534 has no operation id, so it is skipped; `stale` was also empty; and the report never shows level or stage. Gotcha: `status --json` WITHOUT `--config` returned `issue-watch: store_missing` because each project has its own config in `~/.config/superclaude/issue-watch.d/` (reported by the preamble author, not re-run here). Not read: whether `launch.retry_argv` (`launch.py:160`) is safe to call for more entries, so whether a `status` change is safe is UNVERIFIED.

### 1.4 What was tried, rejected, and a finding that weakens the fallback

- **Tried and wrong:** the coordinator asked the owner for level and stage and proposed `none` / `plan`. The real values were Full Submit / `spec`. At level `full --submit` the coordinator starts no worker at all (contract bullet "Status to command (level `none` only)", line 297 here: claims at `worktree`, `full`, `full submit` "launch their own agent ... the coordinator starts no worker for them"; VERIFIED).
- **Rejected:** a front-matter block on `next-steps.md` (pipeline, stage, launch_line, launch_state and more). Reasons: it is written only at Wave 5 so 534 would still have had none; writing it earlier needs a skill change; it duplicates what the watcher keeps and can drift; it touches `templates/next-steps.md` and several test files (`tests/skills/test_issue_protocol.py` about lines 543-551 and 922-927, `tests/skills/test_issue_orca_worktree.py` about 1147-1184, `tests/skills/test_worker_contract.py` about 3012; line ranges from the preamble, not re-read). VERIFIED by the preamble author: no Python under `src/superclaude/cli` parses the `Stage:`/`Level:` lines; only contract text and tests mention them.
- **NEW FINDING: "read the Project fields" is not a safe source of stage.** The live Project item for 534 reads (read-only GraphQL, 2026-11-27): Status = `Backlog`, Pipeline = `Full Submit`, Approved = empty (VERIFIED). The watcher launched at Status `Spec`. So Project fields are a LIVE gate that people and tools move after a launch, not a record of what was launched. Pipeline is probably still right (it matches); Status is NOT a reliable stage source. Who moved Status to Backlog and cleared Approved is UNVERIFIED. The contract already says never trust a remembered Status and reread at each gate (same bullet). Consequence (INFERRED): the kept claim line (`--stage spec`) is the only record of the launched stage; it is best effort, so a lost line must lead to "ask the owner, never guess", not to a Project-field guess.

## Relevant files and links

### 2.1 Code and rule files to read (source of truth is `origin/master`; paths relative to the repo root `/home/coder/workspaces/worktrees/IronClaude/Coordinator` unless absolute)

| Path | What it is for this issue | Tag |
|---|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md` | The rulebook to edit. Section "Issue pipeline duties" (starts line 292 here, 298 on master); the "Adopt from sources" bullet is line 296 here / 302 on master. Installed copy `/home/coder/.claude/WORKER-CONTRACT.md` is generated: never edit it | VERIFIED |
| `tests/skills/test_worker_contract.py` | Pins the bullet: `_adoption_bullet` finds the single line starting `- **Adopt from sources`; `_check_adoption_sources` requires it to contain `dispatch.json` and `.dev/issues/<N>/issue-summary.md` and NOT contain `worktree.json` (lines 3239-3265 here). Any edit must keep those three facts or change the test with it | VERIFIED |
| `src/superclaude/cli/issue_watch/launch.py` | Claim-line builder and mappings (section 1.2). `GOVERNED_LEVELS_ALLOWED` (the "ship gate", one constant that decides whether levels above `none` may launch) is `True` on origin/master line 48, `False` in this older checkout line 48 | VERIFIED |
| `src/superclaude/cli/issue_watch/cycle.py` | Launch sequence `:1184-1204`; prompt keeper `:1366-1397`; `status_report` `:1400-1459`; ship-gate skip `:1031-1036` (same on master) | VERIFIED |
| `src/superclaude/cli/issue_watch/record.py` | `mark_unknown` `:599-617`; the only way out of `unknown` is `reset_entry` (cited by issue 772 at `record.py:448` and `:714`, UNVERIFIED here) | VERIFIED / UNVERIFIED |
| `src/superclaude/cli/issue_pipeline/` | The coordinator's verbs (`adopt-create`, `adopt-mark`, `stage-status`, `complete`, ...). None prints Pipeline or Status (`stage-status` reports approval and plan evidence only). So today a coordinator has no read-only verb for the Project fields other than a raw `gh api graphql` read | VERIFIED `superclaude issue-pipeline --help`; the "none prints Pipeline" part is INFERRED from a count-only grep |
| `src/superclaude/skills/sc-issue-protocol/{SKILL.md,refs/claim.md,templates/next-steps.md,templates/launch-prompt.md}` | Why `next-steps.md` appears only at Wave 5 (`refs/claim.md:81`, `SKILL.md:89` on master). On master Wave 5 differs from this checkout when `--stage` is given ("Without `--stage`, invoke `Skill sc-recommend`"); the Wave 5 position itself did not change | VERIFIED |
| `docs/designs/issue-watcher-status-pipelines.md` | Design note for the Status and Pipeline mapping (named in `launch.py` docstring); not read by this author | UNVERIFIED content |

### 2.2 Runtime state (outside the repo; read-only, never edit)

- Watcher state folder `/home/coder/.local/state/superclaude/issue-watch/IronClaude/`: `dispatch.json` (the store; the watcher is its only writer), `launch-prompts.json` (the kept claim lines, 378 bytes, 6 entries: 517, 534, 597, 703, 751, 891), `audit.jsonl` (+ `.1`), `first-run.txt`, `lock`. VERIFIED.
- Config `/home/coder/.config/superclaude/issue-watch.d/IronClaude.json` (needed for `status --json`). VERIFIED it works.
- Claimed-issue folders `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/<N>/`. 534 holds only `scout.md` (2820 bytes). 703 and 891 hold the full set (accuracy-check, issue-summary, launch-prompt, launch-result.json, next-steps, worktree.json, ...). VERIFIED.
- Orca terminal for the 534 claim: handle `term_87d1be5d-8274-47c9-9582-8dfb43d52023` (title `Coordinator-sc-issue-claim-534-1127-032616-06c0 · Claude Code`). VERIFIED; read only.

### 2.3 Stale or surprising watcher facts found while checking (each may become its own issue)

1. **Stale `claimed` entries.** `dispatch.json` marks 517, 597, 703 and 751 `claimed`; GitHub shows all four CLOSED (517 on 2026-11-26T13:56Z, 597 on 2026-11-26T04:49Z, 703 on 2026-11-26T19:05Z, 751 on 2026-11-24T14:14Z). 891 is OPEN and `claimed`. VERIFIED `gh issue view` plus `jq`. The preamble listed three (703 was not yet closed when it was written). INFERRED: finished entries are never cleared; issue 821 (W13, "size bound for the dispatch store") touches the same store.
2. **`first-run.txt` is a snapshot, not live.** It says `first-run: failed config: worktree_invalid` and `ship_gate: closed (only Pipeline None launches)`; its mtime is Nov 23 21:26. The gate was opened on master by commit `9421d87dd` (2026-11-26, "open the issue watcher's ship gate after the launch-level observations (#394, #441)"), merged by PR 856 on 2026-11-26T04:28Z; the installed watcher (`/opt/uv/tools/superclaude/lib/python3.13/site-packages/superclaude/cli/issue_watch/launch.py:48`) reads `GOVERNED_LEVELS_ALLOWED = True`. VERIFIED. So 534 launching at `full --submit` is consistent with an open gate, and the preamble's "ship gate may still be closed" is answered: NOT closed. Note the stale `first-run.txt` line still says closed; whether anything rewrites it is UNVERIFIED.
3. **Issue 703 launch warning.** `.dev/issues/703/launch-result.json` has `warning: W-L2-ABSENT`: the owned L2 pre-push hook (a git hook that blocks pushes beyond the allowed level) is "stale"; remedy printed: remove `/home/coder/workspaces/IronClaude/.git/hooks/pre-push` and `pre-push.launch-level`, then claim again; "the claim never deletes them". VERIFIED text; the hooks were NOT checked on disk. 891's `launch-result.json` is the same size (1831 bytes), INFERRED same warning. A relaunch of 534 at Full Submit could hit it. Removing those files is a person's decision, not this issue's.
4. **Self-approval and shared login.** The approver login and the launch login are both `ironbelly` (VERIFIED in `dispatch.json`). Issue 722 asks how to tell who approved when the owner and the AI helpers share one login.

### 2.4 Overlapping and related issues, pull requests and decisions (relationship in one line)

All are in `IronbellyOrg/IronClaude` unless named. States read 2026-11-27 with `gh issue view`.

| Item | State | Relationship |
|---|---|---|
| [#534](https://github.com/IronbellyOrg/IronClaude/issues/534) "Follow-ups from #339 Phase 1 (read-only sweep) ..." | OPEN | The issue whose launch became `unknown`. Its content (sweep follow-ups) is NOT the subject here; only its stuck claim is. Do not edit it |
| [#819](https://github.com/IronbellyOrg/IronClaude/issues/819) Watcher W11: one retry of an unknown launch through Orca's operation id (FU-8, owner question Q2) | OPEN | CLOSEST OVERLAP. It plans a one-time retry of an `unknown` launch via Orca's `--retry-launch <operation id>`, which needs an operation id (534 has none). Its own text says "FR-21's 'never relaunches' must stay true" and it is UNVERIFIED that Orca's retry cannot make a second session; the owner never answered Q2 (per its text). This issue must not pre-empt W11; it only makes the coordinator safe and `status` honest |
| [#788](https://github.com/IronbellyOrg/IronClaude/issues/788) Coordinator C7: worker start ... unknown-outcome handling | OPEN | The coordinator-side twin for `worker-start` unknown outcomes (ask Orca `request-show` once, retry only with the same request id, escalate on the second failure). Same principle (never two agents) on a different launch path |
| [#717](https://github.com/IronbellyOrg/IronClaude/issues/717) watcher umbrella (items W1-W15), [#716](https://github.com/IronbellyOrg/IronClaude/issues/716) coordinator umbrella, [#718](https://github.com/IronbellyOrg/IronClaude/issues/718) TUI dashboard | OPEN | The 655 gap-list parents. W11 (#819), W12 (#820), W13 (#821) and W15 (#823) sit under #717. The dashboard (#718) is meant to become the way the owner answers approvals |
| [#770](https://github.com/IronbellyOrg/IronClaude/issues/770) watcher hands each claim to the coordinator | OPEN | Notes the contract gives "no trigger for when to look, no command that lists claims" (its own text, citing contract line 296 at that time). A fix here and a claim-list verb there both want to read the same store; coordinate |
| [#772](https://github.com/IronbellyOrg/IronClaude/issues/772) stage flow through the watcher | OPEN | Says an `unknown` or `abandoned` entry can only be reset and that moving Status back cannot start a second run; its Problem 1 is the same "claim stops, then what" question |
| [#773](https://github.com/IronbellyOrg/IronClaude/issues/773) let `/sc:issue` set up everything for the watcher except the approval | OPEN | Six manual steps per issue (assign, Status, Pipeline, label, grant, Approved). Related to who sets the Project fields that the watcher later reads |
| [#775](https://github.com/IronbellyOrg/IronClaude/issues/775) a comment on an approved issue should not silently cancel the approval | OPEN | Explains why an approval can look cleared. Whether that is why 534's Approved now reads empty is UNVERIFIED |
| [#776](https://github.com/IronbellyOrg/IronClaude/issues/776) a skill for the two human approvals | OPEN | Approval flow around claims; not read in detail |
| [#777](https://github.com/IronbellyOrg/IronClaude/issues/777) too many manual pieces per issue; map the whole watcher and coordinator chain | OPEN | The broad mapping issue this one is a narrow instance of |
| [#761](https://github.com/IronbellyOrg/IronClaude/issues/761) watcher and coordinator: potential gaps | OPEN | The 18-gap list that spawned #770 to #777. Contains no mention of `unknown` (grep returned nothing) |
| [#774](https://github.com/IronbellyOrg/IronClaude/issues/774) docs refresh: stale statements and one contradiction in the worker contract | OPEN | EDITS THE SAME FILE (`WORKER-CONTRACT.md` lines 155, 158 and 303 on its view). Different lines from the adoption bullet, but a merge conflict is possible; whoever lands second rebases |
| [#751](https://github.com/IronbellyOrg/IronClaude/issues/751) watcher never retries a failed FIRST RUN | CLOSED 2026-11-24, PR 759 | CORRECTS the preamble: it is about first-run setup retries (label, state, `enabled`), NOT about `unknown` launch outcomes. It decided nothing about `unknown` (VERIFIED by reading its body). Use #819 and #788 as the `unknown` precedent, not #751 |
| [#722](https://github.com/IronbellyOrg/IronClaude/issues/722) shared GitHub login, who approved | OPEN | Approver and launcher are the same login for 534 |
| [#900](https://github.com/IronbellyOrg/IronClaude/issues/900) read the approvers list from a protected file | OPEN | Approval trust; peripheral |
| [#891](https://github.com/IronbellyOrg/IronClaude/issues/891) Implement Status in the trigger and claim pipeline | OPEN | Another level-`full` plan-stage claim, currently `claimed`; any contract wording must still fit a future Implement stage |
| [#757](https://github.com/IronbellyOrg/IronClaude/issues/757) run the coordinator sweep outside the session | OPEN | The coordinator wake path where a "report `unknown`" step would run |
| [#821](https://github.com/IronbellyOrg/IronClaude/issues/821) W13 size bound for the dispatch store | OPEN | Touches the stale `claimed` entries |
| PR 707 (merged), PR 591 (merged), PR 856 (merged 2026-11-26) | MERGED | 707 = the watcher design now in force (owner rule R38); 591 = the coordinator handoff; 856 = release that opened the ship gate |
| IronbellyOrg/Coder [#515](https://github.com/IronbellyOrg/Coder/issues/515) cron in the workspace image, [#516](https://github.com/IronbellyOrg/Coder/issues/516) every project always has a Coordinator branch, worktree and running session | OPEN | The standing-coordinator model this fix serves. CORRECTS the preamble: Coder #545 is "Run ledger schedule for the coordinator sweep", not part of the coordinator duty model |

### 2.5 Past, present and future decisions that bind this work

- **Past (owner, 2026-11-18 to 2026-11-21; memory `zero-setup-watcher-decisions`):** cron plus one dispatcher; one standing `COORD-<RepoName>` per project; the cron watcher may launch every Pipeline level; a launched agent never writes to GitHub (it writes `.dev/issues/<N>/result.md`) and only the coordinator comments and moves Status to In review; R38: PR 707 is the design and none of Clay's issue-655 orchestrator design is adopted.
- **Past (owner, 2026-11-18, memory `issue-pipeline-duties-accepted`):** the coordinator takes the issue-pipeline duties without being told. That memory has an UPDATE saying PR 682 deleted the duties and WC-17; it is STALE: the section exists in the contract in both this checkout and origin/master (VERIFIED by reading it). It does not authorize pushes, merges or issue writes.
- **Present (contract, rule WC-6, "every retry is a new Task"):** never relaunch a dead worker by itself; silence authorizes only probes and nudges, never stop, retry or release (`WORKER-CONTRACT.md` line 303 here; contradiction with lines 155 and 158 is #774's subject).
- **Present (owner, 2026-11-25 to 2026-11-26):** approvals, go and Rulings are given in chat or by a dashboard answer, never by a file, and the owner is never asked to write a file; no Artifacts; never default to Opus; Pair Orca is cancelled (do not raise it).
- **Future:** #819 (retry through the operation id), #788 (coordinator unknown-outcome rule), #770 (claim list and handoff), #757 and #718 (sweep outside the session, dashboard). The fix here must stay valid when those land.

### 2.6 What must NOT be done (hard limits)

1. Do not run `superclaude issue-watch once` or `reset ... --forfeit-guarantee`, do not edit `dispatch.json`, `launch-prompts.json` or any file in the watcher state folder, and do not relaunch 534 by any route. `reset`'s own help says "Forfeit the launch guarantee of one issue ... allow that issue to be launched a second time" (VERIFIED `superclaude issue-watch reset --help`).
2. Do not post to GitHub (comment, label, field, close) for 534 or any issue without the owner's typed go in chat. Do not push or merge. Open a pull request only through `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`; never interact with `SuperClaude-Org/SuperClaude_Framework` (repo rule in `CLAUDE.md`).
3. Do not edit `~/.claude/` copies, do not stage anything under `.claude/` (only `.claude/settings.json` is tracked), and do not `git add -f`. Edit `src/superclaude/`, run `make sync-dev`, run `make verify-sync`, stage only the `src/` side. Check whether `plugins/superclaude/` carries a mirror of the contract: `find plugins -iname 'WORKER-CONTRACT*'` printed nothing, so none exists (VERIFIED), but `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` is a byte-for-byte mirror for a different file.
4. Do not add Status or Pipeline fields to the closed dispatch store, and do not add a front-matter block to `next-steps.md` (rejected, section 1.4).
5. Do not ask the owner to write a file; do not offer a menu where a recommendation will do; plain English, no em dashes.

## Done when

Work is split into a required part (A), an optional part (B) and owner-only decisions (C). A is finished when every A line passes; B only if the owner says yes in chat; C is never done by an agent.

### A. Contract fix (required; the smallest change)

Edit the one bullet that starts `- **Adopt from sources` in `src/superclaude/core/WORKER-CONTRACT.md` (on a branch cut from `origin/master`) so that it says, in plain words:

1. The record of the launched level and stage is the watcher's kept claim line: `launch-prompts.json` in the project's watcher state folder (`~/.local/state/superclaude/issue-watch/<RepoName>/launch-prompts.json`), key = issue number, value = `/sc:issue --claim <N> --pipeline <level> --stage <stage>`. The coordinator reads `--pipeline` and `--stage` from it, read-only.
2. `next-steps.md` `Stage:` and `Level:` lines (when the file exists) are a copy, used only when the claim line is missing; if both disagree, report the disagreement to the owner.
3. The Project fields Pipeline and Status are read, read-only, only as a labelled cross-check (they can have moved since the launch; see 534: Status `Backlog` versus launched `spec`). They are never the source of the stage.
4. When no source exists, the coordinator asks the owner; it never guesses a level or stage.
5. The coordinator starts a worker only when the level is `none`. For any other level it starts none.
6. A watcher entry in state `unknown` is reported to the owner (with the issue number, the kept claim line and the fact that the watcher will not retry it) and is never re-claimed, relaunched, reset or adopted by the coordinator on its own (WC-6 and the `reset` warning).
7. The bullet's title and first sentence no longer say the sources exist "after a `--pipeline none` claim" only; the section already applies to any level.

Pass checks (all must hold; run from the repo root):
- `uv run pytest tests/skills/test_worker_contract.py -v` passes. The existing guards stay true: exactly one line starts `- **Adopt from sources`; it contains `dispatch.json` and `.dev/issues/<N>/issue-summary.md`; it does not contain `worktree.json` (`tests/skills/test_worker_contract.py:3239-3265`).
- A new test in the same file, in the style of `test_adoption_check_fails_when_worktree_json_is_named` (lines 3254-3265), fails when the bullet loses `launch-prompts.json`, `--pipeline`, `--stage` or the `unknown` rule, and passes on the fixed text.
- `grep -c 'src/superclaude' src/superclaude/core/WORKER-CONTRACT.md` still prints 0 (the contract must not name repo-only paths; repo rule). Use the installed path form for the state folder.
- `make sync-dev` then `make verify-sync` report no drift; `git diff --cached --name-only` lists no path under `.claude/`; `find plugins -iname 'WORKER-CONTRACT*'` still prints nothing (or, if one now exists, it is updated in the same change).
- A fresh reader test: give a blind agent only the edited bullet plus the files `dispatch.json` and `launch-prompts.json` of 534 as they are today. It must answer "level full --submit, stage spec, no worker started, report the `unknown` entry to the owner" without asking the owner for level or stage. Record the exact answer.
- The change is delivered through `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude` after the owner's go, and the PR URL is checked to start with `https://github.com/IronbellyOrg/IronClaude/pull/`.

### B. Status visibility (optional; only after the owner says yes in chat)

Change `status_report` (`src/superclaude/cli/issue_watch/cycle.py`, around the `retry` loop at `:1435-1459`) so every `unknown` entry is listed, with or without an operation id, with its kept claim line when that line matches `launch.PROMPT_PATTERN`.
- Existing keys and the `retry` list stay unchanged for entries that have an operation id; `retry` still carries an argv only for those (a guessed argv is never printed, as the function's docstring promises).
- With a fixture store holding one `unknown` entry with no operation id and a kept prompt, `status --json` lists that issue (and its claim line); the same fixture with no kept prompt lists the issue with the line absent. Tests go beside `tests/issue_watch/test_cli.py` (the only file that calls `status_report`, 2 hits).
- `status` still reads only `dispatch.json`, the `DISABLED` mtime and the kept prompts: no lock, no write, no probe, no `gh` (docstring `cycle.py:1416-1418`), and returns only typed scalars, never issue text. If a new key or a claim line breaks the "typed scalars" or design 10.2 shape, stop and ask the owner instead of widening it (UNVERIFIED how strict that shape is).
- Must not change how the cycle treats `unknown`: it still never relaunches (see #819).

### C. Owner-only decisions (an agent may only recommend; see 4.1 of the Pick-up note)

C1 what happens to issue 534's claim; C2 whether to approve part B; C3 whether to clear the four stale `claimed` entries (owner or #821, never an agent editing `dispatch.json`); C4 whether to remove the stale L2 hook files (703 warning); C5 whether the `first-run.txt` "ship_gate: closed" line is worth its own issue.

### Out of scope (file separately, do not fold in)

Stale `claimed` entries; the stale `first-run.txt` gate line; the 703 pre-push hook conflict; the Orca retry design (#819); the contradiction at contract lines 155/158/303 (#774).

## Pick-up note

### 4.1 Decisions: made, open, forbidden

**Already made (do not reopen):** the watcher never relaunches an `unknown` launch by itself (design rule FR-21, quoted in #819 and #788; the `status` docstring and `cycle.py:1200-1204` implement it); the dispatch store stays a closed schema (R23); a person's typed go in chat is the only approval for pushes, merges and issue writes; the coordinator starts a worker only for level `none`; the front-matter idea for `next-steps.md` is rejected; owner rule R38 keeps PR 707's design.

**Open (the owner decides; ask ONE at a time, plain English, with one line per answer):**
1. *What to do about 534's `unknown` claim.* Facts to give the owner: the claim session started at 03:26 but its terminal now shows unrelated work; only `scout.md` exists; the Project item now reads Status `Backlog`, Pipeline `Full Submit`, Approved empty; the watcher will not retry. Options an agent may recommend, none to be done by an agent: (a) leave it and let the owner decide later; (b) the owner runs `reset 534 --forfeit-guarantee` in their own terminal (allows a second launch, so it can make a second agent; also needs Status moved back to an allowed value and Approved set again, and the 703 hook warning may recur); (c) the owner closes or re-scopes 534 and does not relaunch. INFERRED recommendation: (a) now, then (b) only after the owner confirms the old terminal is dead and the hook warning is cleared.
2. *Approve part B (status change)?* Recommendation: yes, but as a second PR after part A, because it changes Python and A only changes rules text.
3. *Where the Orca retry (#819) fits.* Recommendation: leave it to #819; this issue must not pick the retry form.

### 4.2 Suggested order of work for the picking agent

1. Read this body, then re-read the live lines yourself (do not trust line numbers across trees): `git fetch origin`, then read `git show origin/master:src/superclaude/core/WORKER-CONTRACT.md` around the bullet (line 302 on master at `e20e8cce6`), `launch.py` lines 40-69, `cycle.py` 1184-1204 and 1366-1459.
2. Use codegraph and Augment search before editing (repo rule), cut a branch from `origin/master` via an Orca worktree with an agent (`orca worktree create --name <name> --base-branch origin/master --agent claude --prompt "<task>"`; a bare `orca worktree create` is blocked by a hook; never `git worktree add`, never the `EnterWorktree` tool, never Orca `--issue`/`--pr` link flags for this repo).
3. Do part A only. Draft the bullet text for the owner to read before opening a PR.
4. Run the pass checks in "Done when", part A.

### 4.3 Gotchas

- **Two trees, two line numbers.** The Coordinator checkout is 219 commits behind master. The contract bullet is line 296 here, 302 on master; `PIPELINE_ARGS` is line 55 here, 63 on master; claim Wave 5 is `refs/claim.md:80` here, 81 on master.
- **`status --json` needs `--config`** for this project (`~/.config/superclaude/issue-watch.d/IronClaude.json`); without it the answer is `store_missing` (reported by the preamble author, not re-run here).
- **Not everything in the preamble held.** Corrections found while checking: (1) #751 is about first-run retry, not `unknown` launches; (2) four closed issues, not three, are still `claimed`; (3) the ship gate is open on master and in the installed watcher, and the "closed" text in `first-run.txt` is a Nov 23 snapshot; (4) Coder #545 is about a run-ledger schedule, not the coordinator duty model; (5) the memory file `issue-pipeline-duties-accepted` says the duties were deleted by PR 682, but they are present in the contract today; (6) the 534 Project item now reads Status `Backlog`, so Status is not a reliable stage source.
- **Do not read GitHub, Orca or the watcher with write verbs.** Allowed: `gh issue view/list`, `gh api` GET and read-only GraphQL, `jq`, `orca worktree ps`, `orca terminal list/read`, `superclaude issue-watch status --json --config ...`, `superclaude issue-pipeline --help`. Forbidden here: `issue-watch once`, `reset`, `init-state`, `issue-pipeline` write verbs, `/sc:issue`.
- **Contract edits are pinned by tests**: keep the three required facts of the bullet; add, do not loosen, tests.
- **`.dev/tasks/` is always staged; the project-root `artifacts/` and `.claude/` mirrors never are** (repo rules). Output style for any message to the owner: plain English, every name explained, no em dashes.

### 4.4 Confidence and what was not checked

- Confident (VERIFIED by reading): the launch line, the mapping, the `unknown` handling, the status blind spot, the missing `next-steps.md`, the open ship gate, the live Project item values, the stale `claimed` entries, the existence and current screen content of the 534 terminal.
- Not checked: `github.py` Project read lines; `docs/designs/issue-watcher-status-pipelines.md`; the content of the three test files named in section 1.4; whether the L2 pre-push hook files exist on disk; who changed 534's Status and Approved; whether anything else reads `launch-prompts.json`; the first lines of `audit.jsonl` (the earlier 534 history before Nov 27 was sampled only through the Nov 26 20:43-20:51 `not_approved` lines); the contents of issues #776 and #761 beyond a keyword search.
- Sources of the facts above: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/00-preamble.md` (the incident write-up this draft re-checked), the earlier weak draft `/tmp/issue-draft.7AbRBp2M/body.md` (not read by this author), and the memory index `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/MEMORY.md`.
