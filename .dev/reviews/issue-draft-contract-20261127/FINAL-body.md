Proposed title: `[BUG] Coordinator contract names no reliable source for the level and stage of a watcher claim that stops early, and watcher status shows no sign of a stuck launch (seen on issue 534)`

Judge's merge of drafts A, B and C (2026-11-27). Sources: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/{draft-A,draft-B,draft-C,debate-1-from-A,debate-1-from-B,debate-1-from-C}.md`.

<!-- [HUMAN] START. Summary for a person coming in cold. If it disagrees with the [AGENT] record below, the [AGENT] record wins, except: about a decision (options, labels, class, state) the card in the first comment wins; about the value of a fact (F1 to F11) the fact register wins. -->

---

## 👤 [HUMAN]

> [!IMPORTANT]
> ⚡ **TL;DR.** A rulebook told our supervising AI session to read an issue's **level** and **stage** from a file that did not exist yet. It guessed wrong and asked you, although the right values were already saved elsewhere. **You are asked to approve a one-paragraph rulebook fix.** Nothing is built yet. Nothing here changes issue 534.

| | |
|---|---|
| 🎫 **Case** | [Issue 534](https://github.com/IronbellyOrg/IronClaude/issues/534), "Follow-ups from #339 Phase 1" |
| 🚀 **Its session** | Launched 2026-11-27 03:26 UTC, stopped early (only `scout.md` written). The watcher saved it as `unknown` and will not relaunch it |
| 🔴 **Risk** | A wrong guess could start a second agent on an issue that may push code. The `status` tool would not show it for 24 hours |
| 🛠️ **Fix** | Designed, not built |

```mermaid
flowchart LR
    A["👤 Owner approves 534"] --> B["🤖 Watcher launches a session: Full Submit, spec"]
    B --> C{"Orca confirms?"}
    C -- "no reply" --> D["⚠️ Saved as unknown"]
    D --> E["📄 Claim stops: no next-steps.md"]
    E --> F["❌ Supervising session guesses none and plan"]
    B -. "true values saved here" .-> G["✅ launch-prompts.json"]
```

| | ❌ Assumed | ✅ True |
|---|---|---|
| **Level** | `none` | `Full Submit`: the launched agent owns it and may push a branch and open a pull request |
| **Stage** | `plan` | `spec` |
| **Who starts a worker** | the supervising session | nobody |
| **Where the values live** | `next-steps.md` | the watcher's saved claim line, `launch-prompts.json` |

### 🗳️ Decisions: 🟡 4 open, ✅ 0 answered (answer in chat; no file needed)

**None is decided.** Every card stays `OPEN` until you answer in chat, and every "pick" is the AI agents' suggestion, not yours. 📎 The four cards are in the **first comment on this issue**, headed "🗳️ Decision cards D1 to D4"; agents must read it before answering. Answer one card per message by its code (for example `D2-a`); a message naming several cards is recorded only for those named. Silence changes nothing. Suggested order: D2 first; D3 only if D2 is `D2-b`; D4 unless D2 is `D2-c`; D1 any time. When a card is answered, update the heading counts, this index and the settled table.

| ID | The question, in plain English | Status | Needs first | Reply with |
|---|---|---|---|---|
| **D1** | What happens to issue 534, whose launched session stopped early and is saved as `unknown`? | 🟡 OPEN, awaiting you | nothing | `D1-a` `D1-b` `D1-c` |
| **D2** | Do we fix only the rulebook (A), or also change what `status` shows (B)? | 🟡 OPEN, awaiting you | nothing | `D2-a` `D2-b` `D2-c` |
| **D3** | If B is wanted, where does it live: its own pull request, or inside issue 816 or 819? | 🟡 OPEN, awaiting you (moot unless D2 is `D2-b`) | D2 | `D3-a` `D3-b` `D3-c` `D3-d` |
| **D4** | Which branch does the pull request start from: `integration` or `master`? | 🟡 OPEN, awaiting you | nothing | `D4-a` `D4-b` `D4-c` |

🅿️ **Parked, not asked here** (owner-only; an agent may only recommend): **C3** clear the four stale `claimed` entries in the watcher's store; **C4** remove the stale pre-push hook files; **C5** decide whether the stale `first-run.txt` gate line needs its own issue.

<details>
<summary>🏷️ Labels and classes: what they mean</summary>

Each premise carries one authority label. **Only these may be reported as "decided":** *Owner answer* (you answered that exact question), *Owner ruling* (you settled a disputed rule), *Owner direction* (you stated a goal; for that goal only). **Never:** *Agent-accepted default* (a reversible default agents picked), *Agent triage* (an agent narrowed, deferred or moved work), *Inference* (reasoned from facts), *Unverified* (nobody checked; never build on it). Class: **Open** needs your answer; **Decided** you answered; **Locked in** follows from a decision of yours; **Moved** another issue owns it. `N/A: reason` means the source holds nothing for that field; it is never a guess.

</details>

<details>
<summary>✅ Already settled: 2 decided by you, 1 locked (provisional), 3 not yet your decision, 1 fact. Open to see who decided what.</summary>

| ID | What is settled | Class | Label | Your words found? | What was checked |
|---|---|---|---|---|---|
| S1 | PR 707's watcher design stays in force; none of Clay's issue-655 design is adopted (your rule R38) | ✅ DECIDED | Owner ruling | Yes: 2026-11-21 in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`, row R38 | The row was read |
| S2 | A person's typed go in chat (or a dashboard response once it ships) is the only approval for a push, merge or GitHub write | ✅ DECIDED | Owner ruling (R38 part D) | Yes: same row; also agent memory `approvals-through-chat-never-files.md` (2026-11-17, extended 2026-11-26) | The row was read; the contract text was not re-read |
| S3 | The watcher never relaunches an `unknown` launch by itself | 🔗 LOCKED by S1 (provisional) | Inference | Not found as your words | Behaviour VERIFIED in code (fact F4). "FR-21", the rule name issues 819 and 788 quote, was not read, and also names a different rule in `docs/designs/sc-issue-claim-pipeline-flag.md` line 156 |
| S4 | The watcher's store stays a closed schema | 🟡 OPEN | Unverified | Not found | The code comment (`cycle.py` lines 1366 to 1371) cites "R23", but your R23 is the status-to-command mapping |
| S5 | A supervising session starts a worker only at level `none` | 🟡 OPEN | Unverified | Partly: 2026-11-18 "Yes take on those duties" covers the duties, not this sentence | A memory note says the duties section was deleted; this body says it exists on master |
| S6 | A front-matter block in `next-steps.md` is rejected | 🟡 OPEN (default you can lift) | Agent triage | No: the judge's merge of three drafting agents | Reasons: "What was tried", section 5 |
| S7 | The ship gate is open | N/A: a fact | N/A | Who opened it: Unverified | `GOVERNED_LEVELS_ALLOWED = True` on master (F8) |

</details>


### ✅ Check an agent's answer

- [ ] Names the watcher's saved claim line (`launch-prompts.json`) as the **first** source; invents no new file format
- [ ] Warns that live Project fields can move after a launch (534's Status is now `Backlog`, launched as `spec`)
- [ ] Never suggests `reset`, relaunching 534, or editing the watcher's store
- [ ] The contract test passes and the bullet keeps the strings the tests pin
- [ ] Edits nothing under `~/.claude/`, stages nothing under `.claude/`, opens a pull request only through `/sc:pr-submit --monitor 3`

> [!CAUTION]
> 🚫 No GitHub write, push or merge without **your typed go in chat**. No `issue-watch reset` or `once`. No edits to watcher state files. Do not touch the live 534 session.

🔎 *Written 2026-11-27 by three AI drafting agents and one AI judge. Facts tagged VERIFIED in the `[AGENT]` record were re-run by a second reader. Not verified: why 534's claim stopped, who moved its Project fields at about 13:36 UTC, what its terminal shows now.*

<details>
<summary>📖 Glossary</summary>

| Term | Meaning |
|---|---|
| **Watcher** | Timer-run program (`superclaude issue-watch`) that launches an AI session for each approved issue |
| **Claim** | That session's first job on an issue: look it up, check it, write a summary and next steps |
| **Coordinator** | The supervising session for this project (COORD-IronClaude); its rulebook is the worker contract, `src/superclaude/core/WORKER-CONTRACT.md` |
| **Orca** | The tool that runs the AI sessions in terminals |
| **Level** (Project field `Pipeline`) | `none`, `Worktree`, `Full` or `Full Submit`: how far the launched agent may go |
| **Stage** (Project field `Status`) | Research, Spec, Plan or Debug: which job to run |
| **`unknown`** | Watcher state: "could not confirm the session started" |

</details>

## 👤 [/HUMAN]

<!-- [/HUMAN] END. [AGENT] record starts below. -->

---

## 🤖 [AGENT]

**Read order.** 🔴 REQUIRED: this quick reference, "Done when" Part A, the Pick-up note (Forbidden), the settled table in the `[HUMAN]` block, and the decision cards D1 to D4 in the first comment, headed "🗳️ Decision cards D1 to D4". 🟡 OPTIONAL, read only for evidence: "What was tried" sections 2 to 6 and "Relevant files" A to G. Part B is a follow-up (collapsed under "Done when").

**Tags.** **VERIFIED** (someone read the source line or ran the read-only command named next to it, 2026-11-27 between about 15:00 and 15:40 UTC), **INFERRED** (reasoned from verified facts), **UNVERIFIED** (not checked; never build on it). "Judge-checked" means the judge re-ran it after the three drafting agents disagreed. Fact IDs F1 to F11 below are stable: cite them in your answer. Decision IDs D1 to D4 are the four open decisions in the Pick-up note.

### Quick reference (REQUIRED)

**Metadata.** Type: bug (rulebook and tooling). Component: worker contract; `issue-watch status`. Projects affected: IronClaude, Coder, IronOrca, orchestrator-sandbox (same contract text). Suggested label: `bug`. Base branch: open (D4). Written 2026-11-27 by three AI drafting agents and one AI judge.

| | Goals | Non-goals (do not do here) |
|---|---|---|
| 1 | G1: the contract names the true source of level and stage | N1: decide what happens to issue 534 |
| 2 | G2: the contract says what to do with an `unknown` watcher entry | N2: add fields to the watcher store, or a block to `next-steps.md` |
| 3 | G3: a test pins the new wording | N3: clear stale `claimed` entries, or the 703 hook warning |
| 4 | | N4: design the Orca retry (#819) or fix the "Status to command" sentence (#772) |

**Preflight.** Before anything else run the 6 commands in the Pick-up note under "Re-check these first". If any output differs from the fact register, say so in your first message and stop.

**Stop and ask the owner** when: you need any of D1 to D4; a step would write to GitHub, push, merge or run a forbidden command; a diff would leave the two allowed files (guardrails G-a below); a pinned test must change beyond the new tests; or a recheck contradicts the register.

**Guardrails for Part A.** (a) Allowed files: `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py` only, plus whatever `make sync-dev` regenerates under ignored paths. (b) Keep the diff small: one bullet and its tests (a proposed limit of about 60 changed lines; a larger diff needs the owner's word). (c) No secrets, tokens or personal data in the body, the diff or any comment.

**Fact register** (re-run the command; "volatile" facts change within hours).

| ID | Fact | Recheck | Kind |
|---|---|---|---|
| F1 | 534's store entry is `unknown`, no operation id | `jq '.entries["534"]' /home/coder/.local/state/superclaude/issue-watch/IronClaude/dispatch.json` | volatile |
| F2 | The kept claim line is `--pipeline full --submit --stage spec` | `jq '."534"' /home/coder/.local/state/superclaude/issue-watch/IronClaude/launch-prompts.json` | stable |
| F3 | Level is Project field Pipeline, stage is Status | `grep -n 'PIPELINE_ARGS\|STAGE_OF_STATUS' src/superclaude/cli/issue_watch/launch.py` | stable |
| F4 | An `unknown` entry clears when the claim marker comment appears | `git show origin/master:src/superclaude/cli/issue_watch/cycle.py \| sed -n 975,994p` | stable |
| F5 | 534 has 0 claim marker comments | `gh api repos/IronbellyOrg/IronClaude/issues/534/comments --paginate --jq '[.[]\|select(.body\|contains("<!-- sc:issue:claim -->"))]\|length'` | volatile |
| F6 | `status` prints `retry: []` and `stale: []` for 534 | `superclaude issue-watch status --json --config ~/.config/superclaude/issue-watch.d/IronClaude.json` | volatile |
| F7 | 534's live Project Status is `Backlog` (launched as `spec`) | `gh issue view 534 --repo IronbellyOrg/IronClaude --json projectItems` | volatile |
| F8 | The ship gate is open | `git show origin/master:src/superclaude/cli/issue_watch/launch.py \| grep -n GOVERNED_LEVELS_ALLOWED` | stable |
| F9 | The 534 Orca terminal is connected | `orca terminal list --worktree path:/home/coder/workspaces/worktrees/IronClaude/Coordinator --json` | volatile |
| F10 | master has 8 commits that integration lacks, none the other way | `git rev-list --left-right --count origin/master...origin/integration` | volatile |
| F11 | The adoption bullet is line 302 on master (296 in the stale checkout) | `git show origin/master:src/superclaude/core/WORKER-CONTRACT.md \| grep -n 'Adopt from sources'` | stable |

## What was tried

### 1. Summary for a human

Moved to the `[HUMAN]` block at the top of this body (it was section 1 here).

### 2. Timeline (UTC, 2026-11-27 unless stated)

| Time | Event | Tag and source |
|---|---|---|
| Nov 12 | Issue 534 created; OPEN, assigned to `ironbelly` | VERIFIED `gh issue view 534` |
| 03:24:16 | Approval recorded: `approval_event_id 1795749856`, approver id 7361222 (login `ironbelly`) | VERIFIED `dispatch.json` entry "534" |
| 03:26:15 | Watcher launched `/sc:issue --claim 534 --pipeline full --submit --stage spec` in `/home/coder/workspaces/worktrees/IronClaude/Coordinator`; outcome `unknown`, `last_reason: launch_unknown`, `operation_id: null`, `launches: 1` | VERIFIED `launch-prompts.json`, `dispatch.json` |
| 03:27 | `scout.md` written by agent `issue-worker-t3`. No later file | VERIFIED `ls .dev/issues/534` |
| 03:28 on | Every watcher cycle (about 2 minutes apart) writes decision `already_dispatched` for 534: 356 lines up to 15:18 | VERIFIED by drafts B and C with `jq` on `audit.jsonl` |
| 13:36:30 | The 534 Project item was last updated: now Status `Backlog`, Pipeline `Full Submit`, Approved empty. Who changed it is unknown | Status `Backlog` judge-checked; Approved empty and the timestamp reported by drafts A and B |
| 15:18 | The 534 Orca terminal (`term_87d1be5d-8274-47c9-9582-8dfb43d52023`, title `Coordinator-sc-issue-claim-534-1127-032616-06c0 · Claude Code`) is connected, last output 15:18:03Z | Terminal and connection judge-checked. Its screen shows unrelated work (issue 409, "Decide Skill"): reported by all three drafts, not read by the judge |
| 15:18 | `status --json --config ~/.config/superclaude/issue-watch.d/IronClaude.json` printed counts `{"claimed":5,"unknown":1}`, `retry: []`, `stale: []` | VERIFIED, judge-run |

### 3. Where level and stage really come from (VERIFIED)

- **Level** is the Project field **Pipeline**; **stage** is the Project field **Status**. Mapping in `src/superclaude/cli/issue_watch/launch.py`: `STAGE_OF_STATUS` (Research, Spec, Plan, Debug map to the lower-case word; any other Status launches nothing) and `PIPELINE_ARGS` (empty or `None` = `none`; `Worktree`; `Full`; `Full Submit` = `full --submit`). The GraphQL read is in `src/superclaude/cli/issue_watch/github.py` (`fieldValueByName(name: "Status")` about line 106 and `"Pipeline"` about line 109 on master). The approval is a separate read of the organization field `Approved` (requirement R35).
- The watcher builds the claim line, saves a "pending" record, keeps the line in `launch-prompts.json` (`_remember_prompt`, `cycle.py:1385-1397`, best effort: its docstring says a failure only means `status` prints no retry command), then launches (`cycle.py:1192-1204`). An `unknown` outcome calls `record.mark_unknown` (`record.py:599-617`), which keeps an operation id only if Orca gave one. For 534 Orca gave none.
- The store `dispatch.json` is a closed schema. It keeps neither Status nor Pipeline (comment at `cycle.py:1366-1371`, rule R23). That is why the claim line lives in a side file. Do not add fields to the store.
- **`unknown` is not permanent.** On master `cycle.py` `_examine` (lines 975-994, judge-checked) looks, for an entry in state `launched` or `unknown`, for the watcher's own claim marker comment `<!-- sc:issue:claim -->` posted after `pending_at`. If it is found, the entry becomes `claimed` (transition T-10). If not, the cycle ends `already_dispatched`. Issue 534 has no such comment (judge-checked: 0 matches), so it stays `unknown`. The skill posts that comment at its claim step "Wave 6" (`SKILL.md` line 90), so 534's claim stopped at or before the accuracy check (Wave 4). Correct wording: the watcher never relaunches an `unknown` launch; it clears only when the claim marker appears, or by `issue-watch reset`, which the owner alone may run.

### 4. Root causes

- **RC1 (VERIFIED).** The contract's adoption bullet (`src/superclaude/core/WORKER-CONTRACT.md`, section "Issue pipeline duties", the bullet starting `- **Adopt from sources that exist after a `--pipeline none` claim.**`) says the stage and level are the `Stage:` and `Level:` lines of `next-steps.md`. The claim writes that file only at Wave 5 (`refs/claim.md` line 80 here, 81 on master; `SKILL.md` line 89), after scout, accuracy check and summary. A claim that stops earlier leaves no file. Also `next-steps.md` is only a copy of what the claim was given, not the source. Finished claims do write the lines (517, 703, 891 have them at lines 6-7), and the template adds them only "with --stage". The bullet's title says "after a `--pipeline none` claim" while the section says the duties apply to a claim "(any level)".
- **RC2 (VERIFIED).** The contract never names the true source (the kept claim line, and the Project fields it came from). The kept line is best effort, so a rule must say what to do when it is missing.
- **RC3 (VERIFIED).** `status_report` (`cycle.py:1400-1459`) lists an `unknown` entry under `retry` only when `entry.state == "unknown" and entry.operation_id and entry.launch_cwd` (line 1446). The `stale` list needs `updated_at` older than 24 hours (`STALE_AGE_S = 86400`, `cycle.py:46`, per draft B), so 534 first appears there at about 2026-11-28T03:26Z, and even then with no level, stage or claim line. Every cycle for 534 still ends `exit 0 cycle_complete`, so an alert on failed cycles (issue 816) would not fire either. Gotcha: `status --json` without `--config` prints `issue-watch: store_missing`, because each project has its own config in `~/.config/superclaude/issue-watch.d/` (IronClaude, Coder, IronOrca, orchestrator-sandbox).

### 5. What was tried, rejected, proposed

- **Tried and wrong.** The coordinator asked the owner for level and stage and proposed `none` / `plan`. At level `full --submit` the coordinator starts no worker (contract bullet "Status to command (level `none` only)").
- **REJECTED: a front-matter block on `next-steps.md`** (pipeline, stage, source, launch_line, launch_state, owner_of_work, claim_steps, resume_from and more). Why: the file is written only at Wave 5, so 534 would still have had none; writing it earlier needs a skill change; it copies facts the watcher already keeps and could drift; it would touch `templates/next-steps.md` and tests in `tests/skills/test_issue_protocol.py` (about lines 543-551 and 922-927), `tests/skills/test_issue_orca_worktree.py` (about 1147-1184) and `tests/skills/test_worker_contract.py` (about 3012); those line ranges come from an earlier note and were not re-read. No Python under `src/superclaude/cli` parses the `Stage:` or `Level:` lines (VERIFIED by grep), only contract text and tests mention them.
- **REJECTED: "when the claim line is missing, read the live Project fields."** The live Status is a gate that people move after a launch. For 534 it reads `Backlog` while the launch used `spec`. Pipeline still matches, so Project fields are at most a labelled cross-check, never the answer.
- **PROPOSED (smallest, needs the owner's go): edit the adoption bullet** so the coordinator reads the kept claim line first, treats the `next-steps.md` lines as a copy, asks the owner when no source exists, starts a worker only at level `none`, and reports an `unknown` entry to the owner without re-claiming, resetting or relaunching it.
- **OPTIONAL: change `status`** so every `unknown` entry is listed with its kept claim line even without an operation id.

**Drawbacks of the proposed fix (INFERRED).**
1. It leans on a best-effort side file (`launch-prompts.json`). When the file is missing, the coordinator must ask the owner, which means more questions to the owner.
2. The contract would name a file layout that belongs to the watcher, so a later watcher change can silently break the rule. A test that pins the file name only catches a rename of the wording, not of the file.
3. It edits the same file as #772 and #774, so a merge conflict is possible.
4. It does not fix the watcher's blind spot (RC3); only the optional Part B does.

**Rollback.** Revert the single commit. No state, store or GitHub data is touched, so nothing else needs undoing.

### 6. Corrections to earlier notes (the files under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/` still hold the old versions; this body replaces them)

1. The ship gate is OPEN. `GOVERNED_LEVELS_ALLOWED = True` at `launch.py:48` on `origin/master` (judge-checked) and in the installed tool; opened by PR 851 and the release PR 856, merged 2026-11-26. `first-run.txt` ("ship_gate: closed") is a 2026-11-23 snapshot. Issues 772 and 774 repeat the old "closed" text.
2. Issue 751 is about a failed first run of a watcher config (fixed by PR 759), not about `unknown` launches. The real precedents are #819 and #788.
3. Coder issue 545 is the run-ledger schedule for the coordinator sweep. Only Coder 515 and 516 concern the standing-coordinator model.
4. Four closed issues (517, 597, 703, 751) are still `claimed`, not three.
5. The 534 session did start; `unknown` was a false alarm in the sense that a session exists. It is not working on 534 now (INFERRED from the screen the drafts read).
6. "Never retried" and "every two minutes" were overstated (section 3; cycles are about 2 minutes apart in the audit log, cron fires every minute).
7. The memory file `issue-pipeline-duties-accepted.md` says PR 682 deleted the duties; that is stale. The section exists in the contract on master and in this checkout.
8. No plugin mirror of `WORKER-CONTRACT.md` exists (`git ls-tree` on master and `find plugins`, drafts A, B, C). `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` is a mirror of a different file.

## Relevant files and links

🟡 OPTIONAL evidence. Sections A and B (files to change, and what pins them) matter for Part A; C and D are collapsed.

Repo `IronbellyOrg/IronClaude` (the fork). Never interact with `SuperClaude-Org/SuperClaude_Framework`. Root of the coordinator's checkout: `/home/coder/workspaces/worktrees/IronClaude/Coordinator` (branch `Coordinator`, commit `0dd726d18`, STALE: it lags `origin/master`; draft A counted 219 commits, draft C 12 differing files, the judge did not count). Line numbers below say which tree they come from. **Find a line by its text, not its number.**

### A. Files to change and the tests that pin them

| Path (repo-relative) | What for this issue |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md` | The rulebook, source of truth. Section "Issue pipeline duties" starts at line 298 on master; the adoption bullet is line 302 on master and line 296 in the checkout. The installed copy `/home/coder/.claude/WORKER-CONTRACT.md` is generated by `superclaude install`: never edit it |
| `tests/skills/test_worker_contract.py` | Pins the bullet. `_adoption_bullet` and `_check_adoption_sources` (about lines 3239-3265 in the checkout, about 3290-3302 on master) require: exactly one line starts `- **Adopt from sources`; it contains `dispatch.json` and `.dev/issues/<N>/issue-summary.md`; it does not contain `worktree.json`. A negative test just below builds a bad copy with `text.replace("writes no worktree record", ...)`, so that phrase must stay in the bullet (draft B, master line about 3316; not re-read by the judge). `test_issue_pipeline_duties_allow_no_typing_into_a_worker_prompt` pins the phrase `types nothing into a worker's terminal` and bans `terminal send`. The Full Submit push rule in "Git and GitHub ownership" (`_ownership()`) is pinned word for word: do not edit it. Master changed this file by about 72 lines, so re-read it on the new base |
| `Makefile` targets `sync-dev`, `verify-sync` | Run after editing. `find plugins -iname 'WORKER-CONTRACT*'` prints nothing: no plugin mirror to update |

### B. Files for the optional `status` change only

- `src/superclaude/cli/issue_watch/cycle.py`: `status_report` (about 1400-1470), `_is_stale` (1347-1355), `STALE_AGE_S` (line 46), `_remember_prompt` and `PROMPTS_FILE` (1366-1397); `cli.py` about 152-178 (text form of `status`); `launch.py` `PROMPT_PATTERN` (about 33-37) and `retry_argv` (about 160-173, NOT read by anyone: whether a `status` change is safe near it is UNVERIFIED).
- `tests/issue_watch/test_cli.py` (master line numbers, from draft B): `test_status_json_has_exactly_the_design_fields` (893) pins the exact JSON key set `healthy, last_completed_cycle_age_seconds, disabled_since, next_permitted_at, counts, day_cap_used, stale, retry`; `test_status_retry_lists_only_unknown_entries_with_an_id_and_a_cwd__ac9_fr015` (1036) pins that `retry` holds only unknown entries with an operation id and a launch directory; `test_status_retry_has_no_command_when_no_valid_prompt_is_kept__r23` (1023). A `status` change alters pinned behaviour ("design 10.2", the watcher design's status section) and must update these tests on purpose. Draft C also saw `tests/unit/test_ccsession_tiers.py` and `tests/swarm/test_e2e_user_guide.py` mention `status_report` (how: UNVERIFIED).

<details>
<summary>C and D. Files to read and runtime state (click to open)</summary>

### C. Files to read, not change

- Watcher code: `src/superclaude/cli/issue_watch/{cycle.py,launch.py,github.py,record.py,predicates.py,first_run.py}` (marker rule `cycle.py` 975-994 on master; ship gate `launch.py:48`; claim marker constant `predicates.py:14`).
- Claim skill: `src/superclaude/skills/sc-issue-protocol/{SKILL.md,refs/claim.md,templates/next-steps.md,templates/launch-prompt.md}` and `src/superclaude/commands/issue.md`. Wave table: Wave 4 accuracy check, Wave 5 next steps, Wave 6 post and claim comment, Wave 8 launch.
- Pipeline verbs: `src/superclaude/cli/issue_pipeline/` (`adopt-create`, `stage-status`, `complete` and others). None prints Pipeline or Status; `stage-status` reports approval and plan evidence only, so a coordinator today has no read-only verb for the Project fields other than a raw `gh api graphql` read (INFERRED from help text and a keyword search).
- Design note named in a `launch.py` docstring: `docs/designs/issue-watcher-status-pipelines.md` (not read by anyone).
- Review notes: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/release-pr-gate-flip.md` (release PR 856, the gate flip).

### D. Runtime state (outside the repo; read only, never write)

- `/home/coder/.local/state/superclaude/issue-watch/IronClaude/`: `dispatch.json` (the store; the watcher is its only writer), `launch-prompts.json` (kept claim lines for 517, 534, 597, 703, 751, 891), `audit.jsonl` and `audit.jsonl.1`, `first-run.txt` (stale), `lock`.
- Config `/home/coder/.config/superclaude/issue-watch.d/IronClaude.json` (keys include `enabled`, `state_dir`, `worktree`, `project_id`, `repo`, `approvers_file`). Cron line: `* * * * * flock -n ~/.aidev/issue-watch.lock superclaude issue-watch run-all ...`, log `/home/coder/.aidev/logs/issue-watch.log` (not read).
- Claimed-issue folders `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/{517,534,597,703,751,891}/`. 534 holds only `scout.md`; 703 and 891 hold the full set including `launch-result.json`.
- Orca terminal for the 534 claim: handle `term_87d1be5d-8274-47c9-9582-8dfb43d52023` (belongs to the owner's current work; do not touch).
- Memory (owner rules and history): `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/` files `zero-setup-watcher-decisions.md`, `issue-pipeline-duties-accepted.md` (its PR 682 note is stale), `approvals-through-chat-never-files.md`, `coordinator-never-stop-polling.md`, `issues-716-718-from-655-gap-list.md`, `dashboard-goal-owner-2026-11-25.md`.

</details>

### E. Overlapping issues, pull requests and decisions (states read 2026-11-27)

**By type (read this first).**
- 🔀 **Same file, merge risk:** #772, #774.
- ⛓️ **Constrains this work (do not pre-empt):** #819 (retry of unknown launches), #788 (the same idea for worker starts).
- 🧩 **Overlaps the optional Part B:** #816 (alert on bad cycles), #821 (size bound for the store).
- 🌳 **Parents and umbrellas:** #717, #716, #718, #761.
- 📎 **Context only:** the rest of the table.

<details>
<summary>Full table (click to open)</summary>

Issue links are `https://github.com/IronbellyOrg/IronClaude/issues/<n>`; Coder issues are `https://github.com/IronbellyOrg/Coder/issues/<n>`.

| Item | State | Relationship to this issue |
|---|---|---|
| #819 W11 "One retry of an unknown launch outcome through Orca's operation id" | OPEN, not built | Closest overlap: the designed way to handle `unknown`. It needs an operation id, which 534 lacks, so as written it does not cover 534. Its own rule: "never relaunches" must stay true; whether Orca's retry can start a second session is UNVERIFIED; owner question Q2 unanswered. Do not pre-empt it |
| #788 Coordinator C7 "unknown-outcome handling" for `worker-start` | OPEN | Same lesson one level up: ask Orca once, retry only with the same request id. A consistent rule for both launch paths would help |
| #772 "Stage flow through the watcher" | OPEN | Same contract section. It reports that the last sentence of the "Status to command" bullet (relaunch by moving Status back) is false for a claimed issue, and its acceptance list edits the same file. Do not edit that bullet here |
| #774 "Docs refresh: stale statements and one contradiction in the worker contract" | OPEN | Edits the same file (lines about 155, 158 and the adoption region). A merge conflict is possible; whoever lands second rebases |
| #770 "watcher hands each claim to the coordinator" | OPEN | Notes the contract has no trigger for when to look and no command that lists claims. A claim-list verb there and a source rule here read the same data |
| #816 W8 "Alert after three bad cycles" | OPEN | Would make `status` exit non-zero after three bad cycles. 534's state yields exit 0 every cycle, so it would not flag it. Overlaps a `status` change |
| #821 W13 "Size bound for the dispatch store" | OPEN | Finished entries stay in the store (the four stale `claimed` entries). Pruning must not drop an entry that blocks a second launch. Do not edit the store by hand |
| #717 watcher umbrella (W1 to W15), #716 coordinator umbrella, #718 TUI dashboard, #761 potential gaps | OPEN | Parent lists. The dashboard is meant to become the way the owner answers approvals and would need the same level and stage source |
| #773, #775, #776, #777 | OPEN | Manual steps per issue, silent approval cancel by a comment, a skill for the two approvals, mapping the whole watcher and coordinator chain. #775 is one possible reason 534's Approved reads empty (UNVERIFIED) |
| #757 run the coordinator sweep outside the session | OPEN | Where a script that reports `unknown` entries would run |
| #891 Implement Status in the trigger and claim pipeline | OPEN | Adds a fifth stage; contract wording must not hard-code four stages. Currently `claimed`, level full, stage plan |
| #722 owner and AI helpers share one GitHub login; #900 approvers list from a protected file | OPEN | Approver and launcher are both `ironbelly` for 534; matters when judging whether an `Approved` was a deliberate owner act |
| #442, #678 (launch-level guard observations and a bare `claude <prompt>` gap); #733 unattended `/sc:implement` | OPEN | Safety context for Full and Full Submit launches; #733 is out of scope |
| #751 (PR 759), #450, #655 (Clay's orchestrator design, not adopted), #339 | CLOSED / OPEN | Background only. #751 is NOT about `unknown` (section 6) |
| PRs 707 (watcher design now in force, owner rule R38), 591 (coordinator handoff), 851 and 856 (opened the ship gate) | MERGED | The design this fix must fit |
| Coder #515 (cron in the image), #516 (every project has a Coordinator branch, worktree and session), #545 (run-ledger schedule) | OPEN | 515 and 516 are the standing-coordinator model; 545 is unrelated to adoption |

</details>

### F. Past, present and future decisions that bind this work

- **Past (owner):** cron plus one dispatcher; one standing `COORD-<RepoName>` per project; the watcher may launch every Pipeline level; a launched agent never writes to GitHub (it writes `.dev/issues/<N>/result.md`) and only the coordinator comments and moves Status to In review; `Approved` is the approval (R35) and a later Status or Pipeline change does not void it (R36); R38 adopts PR 707 and none of Clay's issue-655 design; the person's typed go is needed for every push and merge. Standing authorization (2026-11-18): the coordinator takes the issue-pipeline duties unasked. It authorizes no push, merge or issue write.
- **Present (contract):** WC-6 every retry is a new Task, the coordinator never relaunches a dead worker by itself, silence authorizes only probes and nudges. A worker starts only for level `none`. `issue-watch reset` forfeits the launch guarantee: owner only. Approvals, grants and Rulings are given in chat or by a dashboard response, never in a file, and the owner is never asked to write a file. No Artifacts. Never default to Opus.
- **Future:** #819 (retry through the operation id), #788, #770 (claim list), #757 and #718 (sweep outside the session, dashboard), #891 (fifth stage), #772 (stage flow). The fix here must stay valid when those land.

### G. Broader implications

1. **Safety at Full Submit (INFERRED).** The contract says the owner's Pipeline value plus an `Approved` value is the push go for that one issue, and it ends when the run ends. 534's Approved is now empty while its launched session is alive. Whether any go remains is the owner's call.
2. **One truth for "what was launched".** The kept claim line is best effort, in a side file, because the store schema is closed. The coordinator, `status` and the dashboard will all depend on it; if it is lost, level and stage are unrecoverable. That is the case for the optional `status` change or a later schema change; it is not a case for a block in `next-steps.md`.
3. **Lost launch replies are real.** Orca returned nothing although the session started (INFERRED). The launcher marks Orca's error code for this case UNVERIFIED (`launch.py` about line 75). Any retry design (#819) must show it cannot start a second session.
4. **Every project is affected.** Coder, IronOrca and orchestrator-sandbox each have a watcher and the same contract text.
5. **A launch warning that could recur.** `.dev/issues/703/launch-result.json` carries warning `W-L2-ABSENT`: the owned L2 pre-push hook (a git hook that refuses pushes beyond the allowed level) is "stale", and the remedy is to remove `/home/coder/workspaces/IronClaude/.git/hooks/pre-push` and `pre-push.launch-level`. It is a warning, not a block (status `launched`; the L1 guard still applies). Both files exist, dated Nov 17 (draft B). A Full Submit launch pushes, so with L2 absent only L1 protects the push. Removing the files is the owner's decision and belongs in its own issue.
6. **Stale installs.** The coordinator's own checkout is behind master and the installed `superclaude` is at master. A contract edited on master reaches `~/.claude` only through `superclaude install`.

## Done when

**Step 0 (a decision, no code).** The owner records in chat which applies (card D2): (A) contract edit only, (A+B) contract edit and `status` change, or (drop) neither. The picking agent's first deliverable is a short recommendation with the evidence from "What was tried" and the exact new bullet text, not a diff. An agent that edits files before the owner answers has overstepped.

### Layered definition of done for Part A (🔴 REQUIRED)

Run in this order; each layer must pass before the next.

- [ ] **L1, focused test:** `uv run pytest tests/skills/test_worker_contract.py -v`
- [ ] **L2, sync:** `make sync-dev` then `make verify-sync` report no drift
- [ ] **L3, wider tests:** `uv run pytest tests/skills -q`
- [ ] **L4, lint:** `make lint`
- [ ] **L5, hygiene:** `git diff --cached --name-only` lists only the two allowed files; nothing under `.claude/` (except `.claude/settings.json`) or `~/.claude/`
- [ ] **L6, review:** the pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`

The numbered checks below say what the bullet must contain.

### Part A: the contract edit (required if the owner says A or A+B)

All of these must hold, each one checkable:

1. In `src/superclaude/core/WORKER-CONTRACT.md` the adoption bullet is still one line beginning `- **Adopt from sources`, and says in plain words:
   - the level and stage of a watcher-claimed issue are the `--pipeline` and `--stage` of the claim line the watcher launched, kept in `launch-prompts.json` in the `state_dir` of that project's watcher config (write it as `~/.local/state/superclaude/issue-watch/<RepoName>/launch-prompts.json`; the contract must not name repo-only paths); the coordinator reads that first, read-only;
   - the `Stage:` and `Level:` lines of `next-steps.md`, when the file exists, are a copy and a cross-check, not the source; if the two disagree, the coordinator tells the owner and does not choose silently;
   - the Project fields `Pipeline` and `Status` may be shown to the owner as labelled evidence (they can have moved since the launch), never used as the answer;
   - when no source exists, the coordinator asks the owner and never guesses a level or stage;
   - a worker is started only at level `none`; for `worktree`, `full` and `full submit` none is started;
   - a watcher entry in state `unknown` is reported to the owner in chat (dashboard once shipped) with the issue number, state, reason, whether an operation id exists and the kept claim line; the coordinator never re-claims, resets or relaunches it, never edits `dispatch.json`, and starts no worker for it; the entry clears by itself when the claim's marker comment appears.
2. The title and first sentence of the bullet no longer say the sources exist only "after a `--pipeline none` claim" (the section already applies to any level), BUT the phrase `writes no worktree record` stays in the bullet, because a negative test patches it. Confirm by running the test, not by reading.
3. The existing pins still pass unchanged: single line starting `- **Adopt from sources`; contains `dispatch.json` and `.dev/issues/<N>/issue-summary.md`; does not contain `worktree.json`; the section still has `types nothing into a worker's terminal`; the ownership section and the "Status to command" bullet are untouched (issue 772 owns that bullet's false last sentence).
4. New tests in `tests/skills/test_worker_contract.py`, in the style of `_check_adoption_sources` and its negative test: one that the bullet names `launch-prompts.json` and `unknown`, and a paired negative test that fails when either is removed. Show once, with a temporary edit that is then reverted, that removing the claim-line sentence makes a test fail.
5. `uv run pytest tests/skills/test_worker_contract.py -v` passes. `make sync-dev` then `make verify-sync` report no drift. `git diff --cached --name-only` lists no path under `.claude/` except `.claude/settings.json`. Nothing under `~/.claude/` was edited by hand. `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` shows no new hit from this edit. `find plugins -iname 'WORKER-CONTRACT*'` still prints nothing (or the mirror, if one now exists, is updated in the same change).
6. Fresh-reader test: give a blind agent only the edited bullet plus 534's `dispatch.json` entry and `launch-prompts.json` line as they are today. It must answer "level full --submit, stage spec, start no worker, report the `unknown` entry to the owner" without asking the owner for level or stage. Record its exact answer.
7. The pull request is opened only through `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, after the owner's typed go, from the base branch decided in card D4; its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`. Its body says the change touches the same file as #772 and #774 and why the edits do not collide.

<details>
<summary>🟡 OPTIONAL Part B: `status` shows stuck launches (a follow-up; file as a linked sub-issue only if the owner says A+B)</summary>

### Part B: `status` shows stuck launches (optional; only if the owner says A+B)

1. `superclaude issue-watch status --json --config <project config>` and the text form list every entry in state `unknown`, with or without an operation id: issue number, last reason, `updated_at` and the kept claim line, or `null` when there is none. The line is printed only when it fully matches `launch.PROMPT_PATTERN` (the test `status_report` already applies), so no issue text can reach the output.
2. It stays read-only: no lock, no write, no `gh` call, no Orca probe (docstring at `cycle.py` about 1416-1419). No retry command or argv is printed for an entry without an operation id; entries with one are unchanged.
3. The tests named in "Relevant files", section B, are changed on purpose, with the owner's answer to card D3 quoted in the pull request. Tests added: an `unknown` entry without an operation id appears with its claim line; one with no kept line shows `null`; a kept line that does not match the pattern is not printed.
4. It does not duplicate #816 (alert and exit code) or #819 (retry). The pull request says which of the three it belongs to, or the owner says in chat to keep them separate. If a new key breaks the "typed scalars only" or design 10.2 shape, stop and ask the owner.
5. It does not change how a cycle treats `unknown`: it still never relaunches.

</details>

### Part C: owner-only decisions (an agent may only recommend)

C1 is card D1. C2 is card D2 (and D3 if part B is approved). C3 to C5 are parked: C3 whether to clear the four stale `claimed` entries (the owner, or #821 when built; never an agent editing `dispatch.json`); C4 whether to remove the stale L2 hook files; C5 whether the stale `first-run.txt` gate line needs its own issue.

### Out of scope (file separately, do not fold in)

The fate of 534; stale `claimed` entries; the stale `first-run.txt`; the 703 pre-push hook conflict; the Orca retry design (#819); reconciling `unknown` entries by Orca terminal title (an idea from draft C, belongs with #819 and #788); the contradiction at contract lines 155 and 158 and the false last sentence of "Status to command" (#774, #772).

## Pick-up note

### Read this first (30 seconds)

You are coming in blind. Nothing is built. Your first output is a recommendation to the owner (login `ironbelly`), in plain English, on the four open decisions (cards D1 to D4 in the first comment), with evidence from "What was tried". Change no file until the owner answers in chat. The human summary is the `[HUMAN]` block at the top of this body. Do not redo the investigation; re-verify only what you rely on.

### Re-check these first (all read-only; state moves fast)

1. `superclaude issue-watch status --json --config ~/.config/superclaude/issue-watch.d/IronClaude.json` (always with `--config`). Expect `unknown: 1` for 534 unless something changed.
2. `jq '.entries["534"]' /home/coder/.local/state/superclaude/issue-watch/IronClaude/dispatch.json` and `jq '."534"' /home/coder/.local/state/superclaude/issue-watch/IronClaude/launch-prompts.json`.
3. `gh api repos/IronbellyOrg/IronClaude/issues/534/comments --paginate --jq '[.[] | select(.body|contains("<!-- sc:issue:claim -->"))] | length'`. A non-zero result means the claim finished and the watcher moves the entry to `claimed` by itself.
4. `orca terminal list --worktree path:/home/coder/workspaces/worktrees/IronClaude/Coordinator --json` and look for a title containing `sc-issue-claim-534`.
5. `git fetch origin && git show origin/master:src/superclaude/core/WORKER-CONTRACT.md | grep -n 'Adopt from sources'` to confirm the line before citing it.
6. `git rev-list --left-right --count origin/master...origin/integration` (the judge saw `8 0`: master has 8 commits integration lacks, integration has none master lacks).

A `cat` or `grep` result is not a tracked Read: use the Read tool on any file before you edit it.

### Decisions: made, open, forbidden

**Settled.** The table "Already settled" (S1 to S7) in the `[HUMAN]` block is the one copy. Do not reopen owner-labelled rows (ruling, answer, direction; a direction only for its goal). Every other row is a working assumption: use it, say so to the owner, never call it "decided".

**Open (the owner decides).** D1 to D4 are written once, as the cards in the first comment, and are not repeated here. Ask ONE at a time, in plain English: send the card's Question and answer lines. Record an answer only for a card the owner's message names, with the exact words, message, date, option letter and scope; then set that card's Class to `Decided`, label Owner answer, and update the heading counts, the index row and the settled table. An answer from anyone else, from a file, or silence is no answer. Your first output is a recommendation on D1 to D4 with evidence from "What was tried"; it keeps each card's options, labels and facts unchanged.

**Forbidden (a "do not" list for any agent):**
- Any GitHub write (comment, label, Project field, issue edit, close) without the owner's typed go in chat for that exact action. No push, no merge. Pull requests only through `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`; never touch `SuperClaude-Org/SuperClaude_Framework`; never bare `gh pr create`; no Orca `--issue` or `--pr` flags for this repo.
- No `superclaude issue-watch once`, `reset`, `init-state`; no `superclaude issue-pipeline` write verb (`adopt-create`, `record-create`, `complete` and similar); no `/sc:issue` for 534; no relaunch of 534 by any route.
- No edit of `dispatch.json`, `launch-prompts.json`, `audit.jsonl` or anything under `/home/coder/.local/state/superclaude/` or `/home/coder/.config/superclaude/`.
- Do not type into, stop or close the 534 terminal `term_87d1be5d-8274-47c9-9582-8dfb43d52023`.
- No front-matter block in `next-steps.md`, no new state file, no change to the store schema.
- Do not edit `/home/coder/.claude/` files. Do not stage any `.claude/` path (only `.claude/settings.json` is tracked), and never `git add -f` there. Edit `src/superclaude/`, then `make sync-dev`.
- Do not edit the "Status to command" bullet or the Full Submit push rule.
- Do not create a worktree for yourself (every Orca worktree gets an agent from its creator).
- Do not ask the owner to write a file. No Artifacts. Do not default to an Opus model for helper agents. Use `uv run`; never bare `python` or `pip`.

### Hazards and gotchas

- The coordinator's checkout is stale; its `launch.py` says the gate is closed, master says open. Read `origin/master` (`git show origin/master:<path>`).
- `status` needs `--config`; without it `store_missing` looks like a broken watcher but is only the wrong default config.
- `retry: []` and `stale: []` do NOT mean nothing is stuck (RC3). After about 2026-11-28T03:26Z `status` lists 534 under `stale` with no level or stage; do not treat that row as new evidence.
- Audit and store counts grow every cycle: 356 `already_dispatched` was the count at 15:18Z on 2026-11-27.
- Do not trust one source for the stage. If `launch-prompts.json` and `next-steps.md` ever disagree, the kept claim line is the launch-time record, but tell the owner rather than choosing silently.
- `Approved`, `Pipeline` and `Status` are Project fields, not labels. The label `issue-watch:trigger` still exists but is not the approval.

### Not verified (do not state as facts)

Why 534's claim stopped; why Orca's reply was unreadable (check `/home/coder/.aidev/logs/issue-watch.log` around 03:26Z; not read); who set Status to `Backlog` and cleared Approved at about 13:36Z; the current screen of the 534 terminal (read by the drafts, not by the judge); whether the 534 launch hit the stale pre-push warning (no `launch-result.json` exists for 534); whether `claimed` entries of closed issues count against the in-flight cap; the exact line of the GraphQL read in `github.py`; the line numbers of the tests named in "What was tried", section 5; what `launch.retry_argv` does; whether integration's contract bullet is at line 296 (draft B) and master's at 302.

### How to answer

Plain English, no em dashes, every code or label explained where it first appears, every file named by its full path. End with one recommended next action and one line per possible answer saying what it does. If you were told to write a file, write only that file.

---

## 🤖 [/AGENT]

<!-- [/AGENT] END. Provenance: drafted by three AI agents (Sonnet), debated once, merged and judge-checked by the coordinator session on 2026-11-27. Template evidence for the layout: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/template-research.md -->

*Written by AI agents on 2026-11-27; only the facts marked VERIFIED were re-run. Layout evidence: `.dev/reviews/issue-draft-contract-20261127/template-research.md` in the coordinator checkout.*
