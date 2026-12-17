<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. -->

## Feature Summary

**Design collaboration: [view all twenty embedded previews](https://github.com/IronbellyOrg/IronClaude/blob/docs/409-orca-dashboard-designs/.dev/design/orca-observer-20261106/PREVIEWS.md) · [download the complete package](https://github.com/IronbellyOrg/IronClaude/raw/refs/heads/docs/409-orca-dashboard-designs/.dev/issues/409/orca-observer-design-package.zip).** The branch is `docs/409-orca-dashboard-designs`; the original22 image attachments remain embedded below. On 2026-12-03 the owner ordered that this branch be merged; whether the merge has landed is UNVERIFIED.

Create a human-observation terminal companion for Stably.ai Orca in the existing IronClaude/Coder environment. It is not github.com/orca-cli/orca, a scheduler, or a session manager.

**This issue is the human-facing half of the supervision work.** The agent-facing half is Orchestrator mode ([#339](https://github.com/IronbellyOrg/IronClaude/issues/339)). The two are built to show the same facts in the same way (see "Status and summary" and "How the pieces fit" below). Both are read-only.

## Status and summary (updated 2026-11-13)

*Body rewritten on 2026-12-03 to match the current state, after the owner's rulings of that day (see "Owner rulings of 2026-12-03"). The correction banner of 2026-11-13 is removed: the observer is built and merged in parts, and the text below no longer says otherwise. The earlier wording stays in the issue's edit history.*

**Purpose.** One person supervising 5-10 orchestrators and 50-100 sessions cannot tell, from chat, which work needs them, why, and whether a reported result is real. Two pieces attack this from two ends:

1. **Orchestrator mode ([#339](https://github.com/IronbellyOrg/IronClaude/issues/339))** makes the coordinator session the one place sessions report through, and gives it a read-only sweep that sorts every session into a class with proof and writes a dated report. Phase 1 is built and merged ([PR #539](https://github.com/IronbellyOrg/IronClaude/pull/539)).
2. **This issue** is a read-only terminal observer for the human, `superclaude observe`. It is built and merged in parts: the worker list ([PR #503](https://github.com/IronbellyOrg/IronClaude/pull/503)), the coordinator-questions panel for one named Run ([PR #514](https://github.com/IronbellyOrg/IronClaude/pull/514), [PR #577](https://github.com/IronbellyOrg/IronClaude/pull/577)), question text and the Decision Desk screen ([PR #592](https://github.com/IronbellyOrg/IronClaude/pull/592), [PR #598](https://github.com/IronbellyOrg/IronClaude/pull/598)), visual parity at 160, 116 and 80 columns ([PR #673](https://github.com/IronbellyOrg/IronClaude/pull/673)) and the user guides ([PR #708](https://github.com/IronbellyOrg/IronClaude/pull/708)). The twenty synthetic designs remain a design package. What is still missing is listed under "What is still open".

The sweep report in PR #539 is laid out from this issue's design package (the header, the Attention Ledger and the Shift Brief views, and the ten per-session dimensions), so the report and the observer are meant to say the same thing. Under ruling D1 the observer keeps its own collection, so every difference from the sweep is to be documented (see "What is still open").

| Piece | State on 2026-12-03 | Where |
|---|---|---|
| The observer, `superclaude observe` | Merged: [PR #503](https://github.com/IronbellyOrg/IronClaude/pull/503), [PR #514](https://github.com/IronbellyOrg/IronClaude/pull/514), [PR #577](https://github.com/IronbellyOrg/IronClaude/pull/577), [PR #592](https://github.com/IronbellyOrg/IronClaude/pull/592), [PR #598](https://github.com/IronbellyOrg/IronClaude/pull/598), [PR #673](https://github.com/IronbellyOrg/IronClaude/pull/673), [PR #708](https://github.com/IronbellyOrg/IronClaude/pull/708). Read-only. Summaries, links, named steps, opening a session and the sweep source are not built. | `src/superclaude/cli/observe/`, `docs/user-guide/observer.md` |
| Twenty synthetic designs, galleries, fixtures, tests | Done. Direction chosen (owner direction record, 2026-11-16, per [#706](https://github.com/IronbellyOrg/IronClaude/issues/706); [PR #577](https://github.com/IronbellyOrg/IronClaude/pull/577)). The design package is already on integration under `.dev/design/orca-observer-20261106/` (it landed with [PR #503](https://github.com/IronbellyOrg/IronClaude/pull/503)); the branch adds nothing more. | `.dev/design/orca-observer-20261106/` on integration |
| Reviewer feedback on which designs help most | Recorded. Its summaries, links and named steps move to [#727](https://github.com/IronbellyOrg/IronClaude/issues/727) (ruling D6). | [comment of 2026-11-11](https://github.com/IronbellyOrg/IronClaude/issues/409#issuecomment-6798967760) and "Requirements from reviewer feedback" below |
| Orchestrator mode Phase 1: `superclaude sweep run`, `/sc:sweep`, skill `sc-sweep-protocol`, WC-16 coordinator-loop rule, routing rows | Merged. [PR #539](https://github.com/IronbellyOrg/IronClaude/pull/539) (merged 2026-11-14 per the 2026-11-24 review). Later sweep changes include [PR #907](https://github.com/IronbellyOrg/IronClaude/pull/907), [PR #937](https://github.com/IronbellyOrg/IronClaude/pull/937), [PR #945](https://github.com/IronbellyOrg/IronClaude/pull/945), [PR #948](https://github.com/IronbellyOrg/IronClaude/pull/948) and [PR #1036](https://github.com/IronbellyOrg/IronClaude/pull/1036); whether they added any of the ten dimensions to the JSON is UNVERIFIED. | PR #539 |
| CI note on PR #539 (a failing test fixed by [PR #541](https://github.com/IronbellyOrg/IronClaude/pull/541)) | No longer current after the merge of PR #539. The state of PR #541 was not re-checked (UNVERIFIED). | PR #541 |
| Supervised-orchestration technical reference | Merged ([PR #532](https://github.com/IronbellyOrg/IronClaude/pull/532)); lists 19 open owner questions (its section 14.3.1) | `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` |
| Phase 1 follow-ups and owner-ruled limits | Recorded; [#534](https://github.com/IronbellyOrg/IronClaude/issues/534) is closed | [#534](https://github.com/IronbellyOrg/IronClaude/issues/534) |
| Orchestrator mode Phase 2 (sub-orchestrator mode) | Not planned in detail yet. Its plan starts with a preflight phase that reads the owner's reading list. Sub-orchestrator mode is deferred and was never shipped. Not re-checked on 2026-12-03 (UNVERIFIED). | Reading list: `.dev/tasks/to-do/TASK-RF-sweep-phase1-20261108-072653/phase-outputs/plans/PHASE2-preflight-input.md`; question: [#444](https://github.com/IronbellyOrg/IronClaude/issues/444) |
| Issue watcher (`superclaude issue-watch`) | Merged ([#447](https://github.com/IronbellyOrg/IronClaude/pull/447), [#448](https://github.com/IronbellyOrg/IronClaude/pull/448)). Rollout issue [#450](https://github.com/IronbellyOrg/IronClaude/issues/450) is closed (2026-11-24). Whether it has run live is UNVERIFIED. | Rollout: [#450](https://github.com/IronbellyOrg/IronClaude/issues/450) |
| Workspace listener and monitor registration for every Coder workspace | Not built; requirements only. Not re-checked on 2026-12-03 (UNVERIFIED). | [IronbellyOrg/Coder#477](https://github.com/IronbellyOrg/Coder/issues/477) |
| Orchestrator v2, proactive and holistic | Not started; a separate release after v1. Not re-checked on 2026-12-03 (UNVERIFIED). | [#423](https://github.com/IronbellyOrg/IronClaude/issues/423) |
| Two-way dashboard roadmap | Open; nothing built. Takes over the moved items (ruling D6) and the later screens. | [#727](https://github.com/IronbellyOrg/IronClaude/issues/727), ruling record [#726](https://github.com/IronbellyOrg/IronClaude/issues/726) |

Status words describe what was checked on 2026-12-03 against the state of the issues and pull requests above and the code on origin/integration (`src/superclaude/cli/observe/`, no change to it since PR #673). Anything marked UNVERIFIED was not re-checked. This table claims no live Orca run of the observer.

### Owner rulings of 2026-12-03

The owner ruled in chat on 2026-12-03, "409 all as recommended".

- **D1.** The observer keeps its own collection, and every difference from the sweep is documented.
- **D2.** The view discloses that it cannot open a session for now and prints the identifier; opening is revisited in [#727](https://github.com/IronbellyOrg/IronClaude/issues/727).
- **D3.** Watcher state stays out of the observer, and that is documented.
- **D4.** Navigation only now; recommendation text goes to [#727](https://github.com/IronbellyOrg/IronClaude/issues/727), release 1.8.
- **D5.** The observer stays strictly read-only.
- **D6.** Summaries, links and named steps (items 2 to 4 of [#706](https://github.com/IronbellyOrg/IronClaude/issues/706)) move to [#727](https://github.com/IronbellyOrg/IronClaude/issues/727) and are closed in 409 as moved.
- **D7.** "Management server" means the per-project database in [#727](https://github.com/IronbellyOrg/IronClaude/issues/727).
- **D8.** This body is rewritten to the current state (this edit).
- **D9.** A mapped grid of synthetic scale tests is enough, with a disclosure that it is not real capacity.
- **D10.** 409 closes when [#706](https://github.com/IronbellyOrg/IronClaude/issues/706) is done or its remaining items are explicitly moved, without waiting for [#727](https://github.com/IronbellyOrg/IronClaude/issues/727) or [#604](https://github.com/IronbellyOrg/IronClaude/issues/604).

### What is still open

1. **Document the differences from the sweep (D1).** Add a short table of every difference, with the reason, to `docs/user-guide/observer.md`. Which of the ten dimensions the sweep JSON carries today is UNVERIFIED; recheck first ([#706](https://github.com/IronbellyOrg/IronClaude/issues/706) item 1).
2. **Write the disclosure text (D2).** The view and the guide say that the view cannot open a session for now, and print the identifier so the person can open it by hand; add a test ([#706](https://github.com/IronbellyOrg/IronClaude/issues/706) item 5).
3. **Document that watcher state has no source (D3).** One line in the guide ([#706](https://github.com/IronbellyOrg/IronClaude/issues/706) item 7).
4. **Map and fill the scale-test grid (D9).** Map the existing fixtures to 5/8/10 orchestrators and 50/80/100 sessions, add the missing combinations, and state in the guide that synthetic Run counts are not real capacity. A full mapping of today's tests is UNVERIFIED; no 100-session or orchestrator-count scenario was found in `tests/observe` on origin/integration ([#706](https://github.com/IronbellyOrg/IronClaude/issues/706) item 6). The 130-message burst loss seen in [PR #586](https://github.com/IronbellyOrg/IronClaude/pull/586) is to be filed as its own question.
5. **Fix the three guide items in [#706](https://github.com/IronbellyOrg/IronClaude/issues/706):** the parallel-experiment case in `docs/user-guide/orchestrator-mode.md` against rule WC-11 in `src/superclaude/core/WORKER-CONTRACT.md`; the fixture-only FROZEN marker in `docs/user-guide/observer.md`; and the same-second export overwrite described there against `record_path()` and `write_atomic()` in `src/superclaude/cli/observe/export.py`. None needs an observer change.
6. **Move the summary, link and named-step items to [#727](https://github.com/IronbellyOrg/IronClaude/issues/727) (D6)** with the reason written down, and note in the closing comment that "management server" means the per-project database there (D7).
7. **Two criteria were not assessed in the 2026-12-03 review** (tokens are not progress; integration uses confirmed source contracts). They stay unticked and UNVERIFIED until checked.
8. **Landing of the designs branch.** Settled 2026-12-03: the package is already on integration (it landed with PR #503); nothing is left to merge.
9. **Close 409 (D10)** when [#706](https://github.com/IronbellyOrg/IronClaude/issues/706) is done or its remaining items are explicitly moved, with a comment linking #706, #727 and #604.

## Problem Statement

One human supervising 5-10 orchestrators and 50-100 sessions/worktrees can miss important decisions, meaningful updates, and evidence in noisy chats. They need to distinguish verified outcomes from activity and understand what needs attention and why.


On the agent side, sessions that are driven by hand do not scale past about 5-6 at once, and a coordinator needs a trustworthy, read-only picture of its sessions before it can act on them ([#339](https://github.com/IronbellyOrg/IronClaude/issues/339)). Both halves need to agree on what each state means.

### Why this is being done, and why this way

**The problem.** Past about 5-6 concurrent sessions, orchestrated work overwhelms the person: the chat is long, the decisions are buried, and a session that says "done" may only be active. The target is 10-20 concurrent sessions per person ([#339](https://github.com/IronbellyOrg/IronClaude/issues/339)). The person needs to know, quickly, what needs them and why, what changed since they last looked, and what evidence backs a claim.

**Why two pieces, and why read-only first.**

- *Sessions should not be driven by hand.* #339 asks that all sessions report through one orchestrator, so the person does not enter each child session. The sweep is that orchestrator's read-only eyes: it classifies sessions only from proof (for example, Orca's own stall proof, never a guess from silence) and says "could not determine" when it has no proof. Phase 1 changes nothing except writing one dated report; every action (close, resume, cleanup) is a later phase, because acting on a wrong guess about someone's unsaved work is the costly mistake.
- *The person needs a view, not another controller.* This issue is a view with inspectable evidence. It does not schedule, spawn, approve or merge, because those belong to Orca and the coordinator, and a second controller would split authority.
- *Activity is not outcome.* The design rules carried into both pieces keep lifecycle, report status, acceptance, tests and approval separate; a dirty worktree is not dangerous, stale is not failed, overlap is not conflict, tokens are not progress, and a missing cost is not zero.

**Why one shared set of facts, and what the owner ruled (ruling D1 of 2026-12-03).** The sweep already collects and classifies with a deterministic, bounded, tested pipeline and prints a JSON object with a pinned key set (schema version 1, golden-tested). If the observer built its own collector, two programs could classify the same session and disagree. The owner ruled that the observer keeps its own collection for now, because the shared source is likely to be settled by the architecture and storage evaluation in [#727](https://github.com/IronbellyOrg/IronClaude/issues/727); the risk of two classifications is handled by documenting every difference and its reason. The observer stays free of any LLM polling loop, which this issue already forbids.

**Why a terminal UI.** The work happens in terminals and Coder workspaces (see the Feature Summary: a terminal companion in the existing IronClaude/Coder environment). The preferred stack (Bubble Tea v2, Lip Gloss v2, Bubbles v2) and the alternatives are recorded below under "Design artifacts and frameworks".

**Why it is phased.** Phase 1 (read-only sweep) lets the classification be checked against real sessions before anything acts on it (its `working` class is inert until Orca's agent-wait names are captured; see Plan item 1). Later phases add the actions and the trust layer they need (see "Plan"). The observer follows the human's choice of design, not the other way round.

## User Story

As a human supervising orchestrators, I want a read-only view of attention, affected work, changes, and evidence, so that I can find decisions and inspect their supporting facts without confusing activity with outcomes.

## Proposed Solution

After a human selects a visual direction, develop an observer that shows attention items and reasons, affected missions/orchestrators/sessions/worktrees, meaningful changes since the last look, and evidence freshness and completeness. Permit inspection of underlying evidence and disclose unknown, stale, unavailable, or partial data rather than implying completeness. Keep lifecycle, report status, acceptance, current tests, and human approval distinct. A dirty worktree is not automatically dangerous, stale is not failed, shared paths do not establish a conflict, and inspectable evidence is not admission.

The source-to-dashboard schema is proposed, not an Orca API contract. Complete non-consuming message enumeration, cross-host ownership joins, admission and revision-pinned evidence feeds, accounting coverage, durable event replay and native deep links remain unverified. Orca and coordinator policies retain authority.

### How the pieces fit

```text
 issue watcher (#331 built, #450 rollout)  --starts a claim session-->  project's orchestrator (coordinator)
        ^                                                                   |  creates Tasks, workers report back
 workspace listener + registration (Coder#477, not built)                   v
        routes an approved prompt to the right workspace          Orca (Runs, Tasks, workers, worktrees)
                                                                            |  read-only reads
                                                              superclaude sweep run  (#339 Phase 1, PR #539)
                                                              one dated Markdown report + one JSON object (schema v1)
                                                                    |                         |
                                                    chat summary: counts + path     this observer (read-only; reads Orca itself, ruling D1)
                                                    (coordinator, WC-16)            Orchestrator v2 catalogue (#423) could reuse it too
```

What the sweep reads today (Phase 1, from the design): Orca worker, task and worktree listings, git state of worktrees, the ccsession tab map, session transcripts, and package ledgers; it writes only its own report. It reads no GitHub (GitHub reads are out of Phase 1), no remote hosts, and uses no Orca write verb. The coordinator runs it on every wake or wait timeout, at most once every 5 minutes (WC-16 in `src/superclaude/core/WORKER-CONTRACT.md`).

What the report has today: header and counts, waiting-on-a-person lists, a sessions table with the ten per-session dimensions from this issue (Lifecycle, Phase, Health, Approval, Freshness, Result, Admission, Evidence packet, Policy, Tests/review), worktrees, historical sessions, a Shift Brief and "what I could not determine". The ten dimensions are Markdown table columns only; they are not keys in the JSON (a test pins this), so a reader of JSON v1 does not get them. This was true of schema version 1 when checked; later sweep changes were not re-checked (UNVERIFIED).

### Requirements from reviewer feedback

The [comment of 2026-11-11](https://github.com/IronbellyOrg/IronClaude/issues/409#issuecomment-6798967760) (a reply to the question whether the dashboard is worth the effort) names what would make it useful. Summarized, not quoted; the comment is the source:

- Fleet Quilt and Decision Desk would be most useful, with a plain-English summary of each task or issue: what is done, what is left, and whether it needs the person, plus a link to the PR or issue when one exists.
- Loop Detector or Mission Pulse, showing the agent's path as named steps (for example "Brainstorm", then the next step in the spec), not "Retry 1", coloured green when done, yellow in progress, red failed.
- Signal Bridge as one line per session: Issue (link), PR (link), lifecycle, phase, with colours for running, done, blocked, stuck and at PR; and the ability to click a session to open it.

None of this is built. By ruling D6 (2026-12-03) the summaries, links and named steps move to [#727](https://github.com/IronbellyOrg/IronClaude/issues/727) (release 1.6 plans the later screens); the reviewer's request stays on record here and there. Opening a session is covered by ruling D2: the view discloses that it cannot, for now. What exists today that could feed these asks, and what is missing, is in "Alignment decisions" (items 3 and 4).

### Plan (what comes next)

1. **Finish Orchestrator mode Phase 1.** Done in part: [PR #539](https://github.com/IronbellyOrg/IronClaude/pull/539) is merged. The follow-ups in [#534](https://github.com/IronbellyOrg/IronClaude/issues/534) (closed), including a live read-only capture of Orca's `worker-show` names for agent-wait so the `working` class and the agent-wait rule (both inert in Phase 1) can be restored, were not re-checked on 2026-12-03 (UNVERIFIED).
2. **Orchestrator mode Phase 2: sub-orchestrator mode.** Start with a preflight phase that reads the owner's reading list (technical reference, sub-orchestrator research report, worker contract, [#444](https://github.com/IronbellyOrg/IronClaude/issues/444) material, hooks, Orca's own skills and source). The 19 open owner questions in the technical reference are questions, not decisions. The exempt-chat-reply limit (FIN-F7) is not part of Phase 2.
3. **Later phases, recorded in the Phase 1 research report, not scheduled:** a `/sc:close` command with strict worktree and branch cleanup; resume of timed-out sessions; a trust layer for cross-session messages (narrow, expiring, signed grants; the open questions in the [#339 comment of 2026-11-05](https://github.com/IronbellyOrg/IronClaude/issues/339#issuecomment-6659559030) go to `/tech-research`, and the macaroon-versus-Biscuit choice to an adversarial debate, per the [comment of 2026-11-07](https://github.com/IronbellyOrg/IronClaude/issues/339#issuecomment-6703399956)); an orchestrator of orchestrators; and relaying information to a "management server" (ruling D7, 2026-12-03: it means the per-project database planned in [#727](https://github.com/IronbellyOrg/IronClaude/issues/727)).
4. **This observer.** A human picked a design direction (2026-11-16) and the read-only observer is built (PRs 503, 514, 577, 592, 598, 673, 708). What remains is listed under "What is still open". The missing source fields (summaries, links, steps) are not settled here; they move to [#727](https://github.com/IronbellyOrg/IronClaude/issues/727).
5. **Alongside, owned elsewhere:** issue-watcher rollout ([#450](https://github.com/IronbellyOrg/IronClaude/issues/450), closed); workspace listener and registration ([Coder#477](https://github.com/IronbellyOrg/Coder/issues/477)); Orchestrator v2 after v1 ([#423](https://github.com/IronbellyOrg/IronClaude/issues/423)); the two-way dashboard roadmap ([#727](https://github.com/IronbellyOrg/IronClaude/issues/727)); remote fleet ([#604](https://github.com/IronbellyOrg/IronClaude/issues/604)).

### Alignment decisions that need the owner

Rechecked on 2026-11-27 against the owner's dated answers ([owner-answers.md](https://github.com/IronbellyOrg/IronClaude/blob/integration/.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/owner-answers.md), questions Q1 to Q41), the rulings and roadmap in [#726](https://github.com/IronbellyOrg/IronClaude/issues/726) and [#727](https://github.com/IronbellyOrg/IronClaude/issues/727), [#604](https://github.com/IronbellyOrg/IronClaude/issues/604), [#718](https://github.com/IronbellyOrg/IronClaude/issues/718), [#706](https://github.com/IronbellyOrg/IronClaude/issues/706), and the pull requests merged since 2026-11-13. Of the ten items below, five rest on the owner's rulings and answers and one belongs to a different issue. Those six are recorded below. Where a part rests only on an agent-accepted default (a debate recommendation accepted for the agent, reversible, not an owner answer: Q9, Q11, Q17, Q18) the text says so. Four items were still open on 2026-11-27; the owner ruled on them on 2026-12-03 and the rulings are recorded under "Still open" below. Item numbers are kept so older comments still point to the right item.

#### Decided or settled by other decisions (recorded 2026-11-27)

2. **Navigation only versus recommendations: settled by the owner's ruling of 2026-11-22, and by ruling D4 of 2026-12-03.** The owner ruled in chat (recorded on [#726](https://github.com/IronbellyOrg/IronClaude/issues/726)) that the dashboard's read-only rule is relaxed and that the dashboard is meant to become a two-way platform ([#727](https://github.com/IronbellyOrg/IronClaude/issues/727)). So "navigation only, no action even greyed out" describes what is built today, not a permanent rule. On 2026-12-03 (D4) the owner ruled navigation only now, with recommendation text going to #727 release 1.8; the first write waits for the architecture and storage evaluation that #727 puts first, and until then the observer sends nothing to Orca and question text stays on screen only (PR #598). Ruling D5 keeps the work left in 409 and #706 strictly read-only. The Out of Scope paragraph below is rewritten to match.
3. **The reviewer's asks versus Phase 1 data: decided (Q19, owner, 2026-11-15), and moved by ruling D6 (2026-12-03).** Plain-English summaries, issue and PR links and named stages were to come first in the coordinator and sweep report; Fleet Quilt and Decision Desk later; and the observer shows no sweep facts for now (Q17, an agent-accepted default, not an owner answer). The report-entry work that would carry them (#716 item C14, #718 items D1 and D2) was parked by the owner on 2026-11-22 and issue #718 was later closed as not planned (2026-12-02). Ruling D6 moves the summaries, links and named steps to #727, whose release list (item 1.6) plans the screens; the owner has not scheduled it.
5. **Several workspaces and hosts: decided for now.** The observer reads one host. Remote fleet is a separate backlog release, [#604](https://github.com/IronbellyOrg/IronClaude/issues/604), and it does not start until a cross-host ownership join is verified on real traffic (owner, 2026-11-17). Ruling D10 (2026-12-03): 409 does not wait for it. The Coder listener ([Coder#477](https://github.com/IronbellyOrg/Coder/issues/477)) is narrowed to read-only status and identity with no prompt routing (Q3, owner answer; the narrowed reply on that issue needed its own grant when last recorded), copying the observer's snapshot to another machine is "not yet" (Q18, an agent-accepted default), and the staleness rule for a shared status file is deferred until a reader exists (Q22, deferred by agent triage). Neither of those two is an owner answer. The observer must still never send through the listener.
6. **One trust design: decided (Q16, owner, 2026-11-15).** Not one design: one shared grant vocabulary and one shared audit record, each component enforcing on its own, with no access expansion. The terms are written later with one owner. The local trust rules added by PR #591 are compared in that work. The owner's rule (2026-11-17, extended 2026-11-26, PR #855) is that every approval is given in chat or by a dashboard response, nothing else.
7. **Chat report versus observer: decided in direction.** Today the static report in chat is the sweep summary only, counts and report path (Q11, an agent-accepted default, not an owner answer). On 2026-11-25 the owner set the direction that the dashboard replaces direct talk with the coordinators for decisions (first write and respond features are release 1.8 in #727, unscheduled), while longer conversations stay in the coordinator session. So the chat summary stays until the dashboard takes over decisions.
8. **Orchestrator v2 ([#423](https://github.com/IronbellyOrg/IronClaude/issues/423)): not a decision of this issue.** Whether v2 reuses the sweep's output instead of a third scanner is for v2's own brainstorm, which #423 already requires first. Already decided (Q14, Q15, 2026-11-16): v2 waits only for the sweep merge and the shared capture record (both done) and reports only; it does not push corrections into sessions that are not Orca workers. The boundary stays: this observer shows the human what happened, v2 shares knowledge between agents.

#### Still open

Ruled by the owner on 2026-12-03 ("409 all as recommended"); each item says what the ruling is and what work is left.

1. **Where the observer gets its facts.** Ruled (D1): the observer keeps its own collection and every difference from the sweep is documented, with the reason. This replaces the two agent-accepted defaults (Q17, "no sweep facts on the observer for now"; Q9, "do not store the sweep's JSON now") with an owner answer. Gap noted earlier: sweep JSON v1 lacks the ten dimensions, PR and issue links, a step flow and any summary text. Also, #727 puts the architecture and storage evaluation (a per-project database, one structured question format) first, and may settle a shared source later. Left to do: the differences table in the user guide. Tracked in [#706](https://github.com/IronbellyOrg/IronClaude/issues/706) item 1. Summaries, links and steps (items 2 to 4) are moved to [#727](https://github.com/IronbellyOrg/IronClaude/issues/727) (D6).
4. **Click to open a session.** Native Orca deep links are unverified. Ruled (D2): disclose that the view cannot open a session for now and print the identifier; revisit in [#727](https://github.com/IronbellyOrg/IronClaude/issues/727), which also lists a Zellij and Coder-canvas review. Left to do: the disclosure text and its test. Tracked in #706 item 5.
9. **Watcher-started sessions ([#450](https://github.com/IronbellyOrg/IronClaude/issues/450), closed 2026-11-24).** Since PR #591 the claim session ends and a coordinator starts the worker, so the claim and the gap before the worker starts do not appear in `worker-list`, the observer's source. Ruled (D3): watcher state stays out of the observer and that is documented. Left to do: one line in the guide. Tracked in #706 item 7.
10. **The meaning of "management server" in [#339](https://github.com/IronbellyOrg/IronClaude/issues/339)** (relay information to it). Ruled (D7): it means the per-project database planned in [#727](https://github.com/IronbellyOrg/IronClaude/issues/727). Nothing in the code or docs was found that depends on the phrase. Left to do: a one-line note in the closing comment.

### Design artifacts and frameworks

The current offline design package contains two galleries and ten-page PDF portfolios, two contact sheets, twenty designs, fixture/scenario JSON, source ledger, data dictionary, renderer, tests, and PNG/SVG/ANSI/plain/ASCII exports at 160, 116 and 80 columns. The [complete downloadable package ZIP](https://github.com/IronbellyOrg/IronClaude/raw/refs/heads/docs/409-orca-dashboard-designs/.dev/issues/409/orca-observer-design-package.zip) is now published on the collaboration branch (406 package files plus per-file checksum manifest, 14,438,526 bytes). The designs and records are synthetic and have no live integration. User selection precedes production integration.

Preferred direction is Bubble Tea v2, Lip Gloss v2 and Bubbles v2, informed by TUIBBS-scp styling and components without extracting AGPL code absent license assessment. Its checked manifest snapshot pins Bubble Tea 2.0.6, Lip Gloss 2.0.3 and Bubbles 2.1.0; these are not claims about latest versions. Textual and Ratatui were compared; Wish, Huh and Harmonica are optional, not first-version requirements. Python, Pillow and wcwidth generate the offline previews, not the production implementation.

The historical inspiration includes heavy frames, timelines, heatmaps and meaningful satellite/patch-panel cabling. The remembered original final artwork was not conclusively recovered. These are references, not proof of an implemented report integration:

- [Historical progress-report template](https://github.com/IronbellyOrg/IronClaude/blob/99bdf77d588a73dbf4cb84ec02095ec945e80f0b/.dev/reflect/progress-report-template.md)
- [Historical TUI upgrade handoff](https://github.com/IronbellyOrg/IronClaude/blob/99bdf77d588a73dbf4cb84ec02095ec945e80f0b/.dev/reflect/tui-report-upgrade-brainstorm-handoff.md)
- [Bubble Tea](https://github.com/charmbracelet/bubbletea), [Lip Gloss](https://github.com/charmbracelet/lipgloss), [Bubbles](https://github.com/charmbracelet/bubbles)
- [TUIBBS-scp manifest at the inspected snapshot](https://github.com/IronbellyOrg/TUIBBS-scp/blob/a6d7e7f0a346a44317a1c3fffdd39dc0e14fab59/go.mod)
- Alternatives researched: [Textual](https://textual.textualize.io/), [Ratatui](https://ratatui.rs/)
- Visual grammar: [otel-tui](https://github.com/ymtdzzz/otel-tui), [Dolphie](https://github.com/charles-001/dolphie), [bashtop](https://github.com/aristocratos/bashtop), [btop](https://github.com/aristocratos/btop), [oxker](https://github.com/mrjackwills/oxker)

Use original compositions or properly licensed upstream library APIs, not an unreviewed transplant of third-party application code/assets.

### Design gallery

**Comparison sheets**

![Observation concepts contact sheet](https://github.com/user-attachments/assets/444dd06f-b408-48e1-bc1a-9f1cb838cebc)
![Agent supervision contact sheet](https://github.com/user-attachments/assets/3eea16f2-7e19-4786-95e7-028d921d5f2d)

**First set**

![Signal Bridge](https://github.com/user-attachments/assets/d9e74e71-d150-40a3-af11-6a76219d2d26)
![Fleet Quilt](https://github.com/user-attachments/assets/4ac0aed0-90bd-4196-a38a-0c85916fc33c)
![Time Loom](https://github.com/user-attachments/assets/05cc530b-4f60-4569-ae4d-a9a93b391968)
![Worktree Atlas](https://github.com/user-attachments/assets/cbb8ee77-1204-4bc8-a377-e13d3a7a8796)
![Decision Desk](https://github.com/user-attachments/assets/ac1f8d27-11b2-438d-813c-8467dd21a08e)
![Proof Gate](https://github.com/user-attachments/assets/17e4796e-edc7-4cf3-9c1b-26da01ecda15)
![Budget Engine](https://github.com/user-attachments/assets/8698f9cf-27e0-421f-8dd5-fc3246e9ba26)
![Relay Map](https://github.com/user-attachments/assets/39de1d6a-1d63-41f3-af3b-e7f628346df4)
![Delta Deck](https://github.com/user-attachments/assets/694d34a8-7a71-4017-b6cd-6fb1f6a90153)
![Watchkeeper](https://github.com/user-attachments/assets/6b7050a6-9633-4b47-8070-603bafcf90e8)

**Agent-supervision set**

![Leverage Board](https://github.com/user-attachments/assets/fd42bd55-cefe-4534-95d4-75de9fa355c5)
![Attention Ledger](https://github.com/user-attachments/assets/6dd3117c-b9c0-4e5e-8140-28a251ecf129)
![Handoff Switchboard](https://github.com/user-attachments/assets/35881c71-fba4-45d6-8a8f-547738e1d297)
![Loop Detector](https://github.com/user-attachments/assets/170f27cd-1fe6-44fe-93b2-dca1dd8569a8)
![Collision Lens](https://github.com/user-attachments/assets/30a30dbd-90d8-41b5-9630-37c03578e0f6)
![Outcome Ledger](https://github.com/user-attachments/assets/0a3e7fe5-83c9-4f38-bf10-738ecf552988)
![Revision Drift](https://github.com/user-attachments/assets/4f024a8a-6b7f-43ba-a919-58039fab78ae)
![Mission Pulse](https://github.com/user-attachments/assets/29b94967-eaa5-4870-a0c1-2d3779683a14)
![Owner Load](https://github.com/user-attachments/assets/31eb514e-af87-4fa5-835c-5ce0ed9535d2)
![Shift Brief](https://github.com/user-attachments/assets/757fc4e9-4979-4d9a-ad08-a81358aa5fd2)

The package records 19 passing automated tests and gallery keyboard/state logic exercised by DOM simulation, not a real browser or physical keyboard. Independent review failed earlier snapshots; corrections were applied, but there is no independent post-correction PASS. No performance, live integration, or user-comprehension claim is made.

## Acceptance Criteria

Ticked on 2026-12-03 where the work is delivered, with the pull requests that delivered it. An unticked box carries a note when it is partly delivered, moved or waiting.

- [x] A human selects the visual direction before production integration. (Owner direction record of 2026-11-16, per [#706](https://github.com/IronbellyOrg/IronClaude/issues/706); [PR #577](https://github.com/IronbellyOrg/IronClaude/pull/577).)
- [x] The observer identifies human attention items and explains why they matter, shows affected scope and meaningful changes since last look, and provides inspection of underlying evidence. ([PR #503](https://github.com/IronbellyOrg/IronClaude/pull/503), [#514](https://github.com/IronbellyOrg/IronClaude/pull/514), [#577](https://github.com/IronbellyOrg/IronClaude/pull/577), [#592](https://github.com/IronbellyOrg/IronClaude/pull/592).)
- [x] The view distinguishes verified outcomes from activity, displays evidence freshness and completeness, and makes missing, stale and partial information explicit. ([PR #503](https://github.com/IronbellyOrg/IronClaude/pull/503), [#592](https://github.com/IronbellyOrg/IronClaude/pull/592), [#673](https://github.com/IronbellyOrg/IronClaude/pull/673); `docs/user-guide/observer.md`.)
- [x] Lifecycle, report status, acceptance, current tests and human approval remain separate; the display does not infer conflict, failure or admission from insufficient evidence. ([PR #503](https://github.com/IronbellyOrg/IronClaude/pull/503), [#592](https://github.com/IronbellyOrg/IronClaude/pull/592), [#673](https://github.com/IronbellyOrg/IronClaude/pull/673).)
- [x] The selected design supports 160, 116 and 80 column views, stable keyboard selection, NO_COLOR, readable ASCII/text exports and full identifiers in selected detail; no blinking or compulsory motion. ([PR #673](https://github.com/IronbellyOrg/IronClaude/pull/673), issue 606 visual parity; guide: [PR #708](https://github.com/IronbellyOrg/IronClaude/pull/708).)
- [ ] Test the 8-orchestrator/80-session base and 5/8/10-orchestrator, 50/80/100-session scenarios, including uneven ownership, shared/unmapped worktrees, historical records, duplicates/out-of-order events, stale sources and missing fields. One-to-one session/worktree mapping is not assumed. (Partly delivered: the 80-row, 8-Run base fixture, named edge fixtures and 27 render size and width cases exist. The full 5/8/10 and 50/80/100 grid is not mapped; ruling D9: a mapped grid of synthetic tests is enough, with a disclosure that it is not real capacity. Tracked in [#706](https://github.com/IronbellyOrg/IronClaude/issues/706) item 6.)
- [x] Sanitize untrusted ANSI/OSC/control sequences; use display-cell width for safe truncation and keep filtered versus global counts explicit. ([PR #503](https://github.com/IronbellyOrg/IronClaude/pull/503), [#598](https://github.com/IronbellyOrg/IronClaude/pull/598); `src/superclaude/cli/observe/export.py`. Only the sanitizing part was classified on 2026-12-03; truncation and counts: UNVERIFIED.)
- [ ] Tokens are not progress; elapsed time is not completion percentage; missing cost is not zero; a partial subtotal is not total spend; policy-frozen work remains for explicit human handling. (Not assessed in the 2026-12-03 review; UNVERIFIED.)
- [x] Keep collection deterministic and bounded, without a default LLM polling loop or operational controls. ([PR #503](https://github.com/IronbellyOrg/IronClaude/pull/503), [#598](https://github.com/IronbellyOrg/IronClaude/pull/598).)
- [ ] Integration uses confirmed source contracts and clearly identifies unsupported or incomplete coverage instead of presenting synthetic fixture fields as established Orca API fields. (Not assessed in the 2026-12-03 review; UNVERIFIED.)
- [x] The twenty primary design images and complete package are provided with the issue, subject to attachment support and an accessible package delivery method. (Delivered: `.dev/design/orca-observer-20261106/` on integration, landed with PR #503; checked 2026-12-03.)

Added 2026-11-13 from the reviewer feedback and the alignment work above (confirm when a direction is chosen):

- [ ] The observer shows the same facts as the Orchestrator-mode sweep (one collection and classification), or documents every difference and the reason. (Ruling D1: the observer keeps its own collection; what is left is documenting every difference and its reason in `docs/user-guide/observer.md`. [#706](https://github.com/IronbellyOrg/IronClaude/issues/706) item 1.)
- [ ] Each session shows a plain-English summary (what the task is, what is done, what is left, whether it needs the person) with links to its issue and PR where they exist. (Moved to [#727](https://github.com/IronbellyOrg/IronClaude/issues/727), ruling D6, 2026-12-03. Not delivered in 409.)
- [ ] Each session shows its steps by name with state colours (done, in progress, failed), not a retry count. (Moved to [#727](https://github.com/IronbellyOrg/IronClaude/issues/727), ruling D6, 2026-12-03. Not delivered in 409.)
- [ ] A session can be opened from the view (navigation only) through a supported Orca mechanism, or the missing support is disclosed. (Ruling D2: disclose. What is left is the disclosure text in the view and the guide, printing the identifier. [#706](https://github.com/IronbellyOrg/IronClaude/issues/706) item 5; opening is revisited in [#727](https://github.com/IronbellyOrg/IronClaude/issues/727).)

## Out of Scope

By the owner's ruling of 2026-11-22 (recorded on [#726](https://github.com/IronbellyOrg/IronClaude/issues/726)), the dashboard's read-only rule is relaxed in direction and the dashboard is meant to become a two-way platform, planned in [#727](https://github.com/IronbellyOrg/IronClaude/issues/727); nothing may write until the architecture and storage evaluation that #727 puts first is done. By ruling D5 of 2026-12-03, the work that remains in this issue and in [#706](https://github.com/IronbellyOrg/IronClaude/issues/706) stays strictly read-only: the observer sends nothing to Orca, and approving, retrying, terminating, spawning, merging, rebasing, deleting worktrees or instructing workers are not part of this issue. Recommendation text (D4) and any write or respond feature belong to #727 (release 1.8). Also out of scope here: a new scheduler or session manager; forks of other agent managers. The observer is not the Orchestrator-mode sweep ([#339](https://github.com/IronbellyOrg/IronClaude/issues/339)), the issue watcher ([#450](https://github.com/IronbellyOrg/IronClaude/issues/450)) or the Coder workspace listener ([Coder#477](https://github.com/IronbellyOrg/Coder/issues/477)), and it must not send prompts or commands through any of them.

## Components Affected (from `/sc:analyze`)

Quick static inspection of the offline prototype: `.dev/design/orca-observer-20261106/render.py` composes and exports fixture-backed screens; `canvas.py` provides character-cell rendering and sanitization; `fixtures.py` supplies synthetic data and metrics. These are prototype components, not a verified production integration. Codegraph and Auggie tools were unavailable in this session; Read was used. No runtime or performance analysis was performed. The future production component paths are not known yet.

Added 2026-11-13: the read-only data source the observer was proposed to read is the Orchestrator-mode sweep in [PR #539](https://github.com/IronbellyOrg/IronClaude/pull/539) (now merged): `src/superclaude/cli/sweep/` (collection, classification, report, models), `src/superclaude/commands/sweep.md`, `src/superclaude/skills/sc-sweep-protocol/SKILL.md`, rule WC-16 in `src/superclaude/core/WORKER-CONTRACT.md`, and its design `docs/designs/orchestrator-mode.md` (JSON schema in section 7.4, report layout in section 7.5). These were read in the PR's branch. Added 2026-12-03: the observer itself lives in `src/superclaude/cli/observe/` with tests in `tests/observe/` and guides in `docs/user-guide/observer.md` and `docs/user-guide/orchestrator-mode.md`; by ruling D1 it does not read the sweep for now.

## Related Issues/PRs

Orchestrator mode (the agent-facing half; must stay aligned):

- [#339](https://github.com/IronbellyOrg/IronClaude/issues/339) Orchestrator, to run and manage all sessions in a worktree. Phase 1: [PR #539](https://github.com/IronbellyOrg/IronClaude/pull/539) (merged), test fix [PR #541](https://github.com/IronbellyOrg/IronClaude/pull/541) (state not re-checked, UNVERIFIED). Follow-ups: [#534](https://github.com/IronbellyOrg/IronClaude/issues/534) (closed).
- [#444](https://github.com/IronbellyOrg/IronClaude/issues/444) Sub-orchestrator mode evaluation (Phase 2 input). Technical reference: [PR #532](https://github.com/IronbellyOrg/IronClaude/pull/532) (merged).
- [#423](https://github.com/IronbellyOrg/IronClaude/issues/423) Orchestrator v2, proactive and holistic (a separate later release; distinct from this view).

Where the moved and remaining work lives:

- [#706](https://github.com/IronbellyOrg/IronClaude/issues/706) The remaining observer work (the closure dependency of this issue). Its items 2 to 4 (summaries, links, named steps) move to #727 by ruling D6.
- [#727](https://github.com/IronbellyOrg/IronClaude/issues/727) Two-way dashboard roadmap (open; takes the moved items and recommendation text); ruling record [#726](https://github.com/IronbellyOrg/IronClaude/issues/726).
- [#604](https://github.com/IronbellyOrg/IronClaude/issues/604) Remote fleet (separate backlog; 409 does not wait for it).

Intake and routing to the orchestrator (must stay aligned):

- [#331](https://github.com/IronbellyOrg/IronClaude/issues/331) Issue watcher (closed; built in [#447](https://github.com/IronbellyOrg/IronClaude/pull/447) and [#448](https://github.com/IronbellyOrg/IronClaude/pull/448)); rollout [#450](https://github.com/IronbellyOrg/IronClaude/issues/450) (closed 2026-11-24).
- [IronbellyOrg/Coder#477](https://github.com/IronbellyOrg/Coder/issues/477) Workspace listener, monitor registration and secure prompt routing (open when last checked). Prior art there: [Coder#195](https://github.com/IronbellyOrg/Coder/issues/195) (closed, automatic Orca pairing).
- [#394](https://github.com/IronbellyOrg/IronClaude/issues/394) Hook that enforces the launch level of claim-launched agents (open when last checked; about agents started by `/sc:issue --claim --pipeline`; the watcher starts `/sc:issue --claim <N>` sessions, so the two may need to agree on launch level).

Searched earlier and not confirmed related: [#326](https://github.com/IronbellyOrg/IronClaude/issues/326), [#320](https://github.com/IronbellyOrg/IronClaude/issues/320), [#315](https://github.com/IronbellyOrg/IronClaude/issues/315), [#323](https://github.com/IronbellyOrg/IronClaude/issues/323).

Design collaboration: `.dev/design/orca-observer-20261106/` on integration (landed with PR #503; the branch `docs/409-orca-dashboard-designs` adds nothing more).


<!-- sc:issue:create template=issue-feature-simple -->







