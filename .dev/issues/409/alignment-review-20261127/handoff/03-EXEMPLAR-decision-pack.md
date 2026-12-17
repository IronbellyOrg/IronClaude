# Exemplar: the decision pack the owner accepted as useful (issue 409, 2026-11-27)

This is the target quality for the pipeline. Per decision: the decision and why now, the options with for and against, the recommendation with confidence, the validation against the alternatives (and what the author checked personally), the implications for named issues, and what would change the answer. Decision 1 appears twice: as first written, and as re-evaluated after the owner's what-if. Authority labels were corrected after the owner's cross-check: Q9, Q11, Q17 and Q18 are agent-accepted defaults, not owner answers.

Source debates (one small Sonnet agent each; their weaknesses are in `02-PROCESS-EVALUATION.md` section 4b): `../debates/d1-data-source.md`, `d4-open-session.md`, `d9-watcher-state.md`, `d10-management-server.md`, `da-design-branch.md`.

## Decision 1. Where the dashboard gets its facts

**Decision and why now.** Issue 706 asks the dashboard (`superclaude observe`) to show, per session, a plain-English summary, issue and PR links and named steps, and asks that the dashboard and the sweep (`superclaude sweep run`, the read-only status report) agree on what each state means. Someone must pick the one path those facts take. Without it, items 1 to 4 of issue 706 cannot be built.

| Option | For | Against |
|---|---|---|
| A. Two separate readers, differences documented | Works today. Cheapest. | Two programs can label one session differently. |
| B. Dashboard reads the sweep's JSON | One definition of states. | No stored JSON exists (Q9 default). The dashboard would have to run the sweep, which writes a file. The JSON has no summaries or links. |
| C. Dashboard parses the sweep's Markdown | No schema change. | Breaks silently when column wording changes. Nobody defended it. |
| D. Both read one shared store from the issue 727 storage work | Cleanest long term. | Cannot be built before that unscheduled evaluation. |
| E. Split by kind | Live Orca facts stay in the dashboard's own read. Summaries, links and steps come only from coordinator-written records that the dashboard reads and never computes. | Two classifiers remain, so drift stays possible. |

**Recommendation as first written: E, 75%.** Validation: the dashboard's adapter allows exactly three Orca commands (worker list, skills discovery, question check; verified in `src/superclaude/cli/observe/adapter.py`), so B and C needed a new command or a stored file. **Flaw found later:** the "blockers" Q17 (no sweep facts on the dashboard for now) and Q9 (do not store the sweep's JSON now) are agent-accepted defaults, not owner rulings. The owner's own answer, Q19 (2026-11-15), puts summaries, links and named steps first in the coordinator and sweep report.

**Re-evaluation under the owner's what-if (Q17 lifted, brainstorm refactored to our needs, issue 727 picks a store early).**

| Option | Now | Why |
|---|---|---|
| A | Weakest | Its only remaining argument is cost. Two classifiers can drift and nothing blocks unifying them. |
| B | Possible but incomplete | Needs a stored result. The sweep runs at most every 5 minutes while the dashboard polls every 15 seconds, so sweep facts are minutes old. Still no summaries, links or steps. |
| C | Still rejected | Same fragility. |
| D | Leading | Buildable once a store exists. |
| E | Kept as the rule, not the container | Live facts stay in the dashboard's own read. Narrative facts come only from records. |
| F (new) | Good first step | A separate sweep command saves its result file. Precedent: `superclaude sweep ledger` (PR 907, merged) writes a JSON file from its own command and leaves `sweep run`'s one-report-file rule alone. |

**Revised recommendation: staged D with E's rules, about 70%.** Step 1: a separate sweep command saves its result (F), with new keys added to JSON v1; do not embed JSON in the report (an embedded draft broke a pinned test, per the owner's pasted analysis, not re-run). Step 2: issue 727's store replaces the file. Rules that stay: the dashboard keeps its own 15-second live read; every sweep fact shows its age; the dashboard never computes summaries, links or steps; question text stays out of the shared store unless the owner approves (PR 598 keeps it on screen only).

**Implications.** Q9's own trigger ("decide when a named reader asks") is met by the dashboard. The sweep design must explicitly allow a result file and relax the PR 539 rule "no new JSON key or sidecar". Issue 706 items 2 to 4 unblock only for the sweep half; the coordinator-written narrative still has no producer while issues 716 and 718 stay parked. Orchestrator v2 (issue 423) could read the same store. **Would flip:** issue 727 ends without a shared store; the owner declines to lift Q17; a real case of dashboard and sweep disagreeing on one session.

## Decision 2. Opening a session from the dashboard

**Decision and why now.** The reviewer (clayphi, 2026-11-11) asked to click a session and open it. Issue 706 item 5 allows either a supported Orca way or an honest "cannot". Orca's mechanism is unverified.

| Option | For | Against |
|---|---|---|
| A. Show session id and path as text | Works over SSH and Coder. Needs no unverified feature. Cannot write to Orca. | The person must copy and paste. |
| B. Terminal link to `orca://` | One click on desktop. | The scheme appears only in our own notes. Orca documents `orca://` only as a pairing code. A wrong link silently does nothing. |
| C. A keypress runs an Orca focus command | Real navigation. | No such command is documented. It would be a write, breaking "never sends to Orca". |
| D. Say it cannot; wait for the Zellij or Coder-button work | Honest, free. | Gives the person nothing to act on alone. |
| E. A separate wrapper script | Keeps the dashboard clean. | A second tool nobody asked for. |

**Recommendation: A plus D, 80%.** Show the id and path as text and print one line saying opening is not supported. **Validation:** grep of Orca's skill file for `orca://`, focus, activate and reveal found nothing; the agent's search found `orca://` only as a pairing code. A and D meet the issue's own "or disclose" wording using verified facts only. **Implications:** the acceptance line becomes "shows id and path and states it cannot open"; issue 727's Zellij and Coder-button review stays the real route; issue 718's `orca://` link needs the same verification. **Would flip:** a verified session URL or read-only focus command, or an owner grant for navigation writes.

## Decision 3. Showing the issue watcher's state

**Decision and why now.** Since PR 591 the watcher's claim session ends and a coordinator starts the worker. The claim and the gap before the worker starts do not appear in the worker list, the dashboard's source.

| Option | For | Against |
|---|---|---|
| A. Never show; coordinator reports in chat | No new source. | The owner's 2026-11-25 direction makes the dashboard the place for decisions, so a stalled watcher stays invisible there. |
| B. Panel from `issue-watch status --json` | Cheap, lock-free, exists today (verified in `issue_watch/cli.py`). | Per login and per host; issue 727 may replace the store. |
| C. Watcher sessions as ordinary rows | Reuses rows. | The claim session lasts minutes and the risky gap has no row. |
| D. Defer to the issue 727 storage work | The real question is where state lives and who may read it. Avoids rework. | Nothing is shown until then. |
| E. Backlog count from live GitHub reads | Answers "what is waiting". | Needs a GitHub credential and rate budget the dashboard has not got. |

**Recommendation: D, 68%, with a recorded rule:** when built, read `status --json` (or what 727 replaces it with), never raw state files, never live GitHub reads from the dashboard. Lowest confidence of the five because B is close. **Implications:** issue 706 item 7's watcher half closes as deferred; issue 727 adds "watcher state source and the claim-to-worker gap"; until then the coordinator reports the gap in chat (issue 716). **Would flip:** 727 ends without a shared store, or the first live watcher run shows nobody can tell it stalled.

## Decision 4. What "management server" means in issue 339

**Decision and why now.** The owner wrote in issue 339: the orchestrator should "relay information on to the orchestator amnagement server". Seven weeks of analysis never defined it, and issue 409 lists it as open.

| Option | For | Against |
|---|---|---|
| A. It means Orca; close it | No new service. | Orca is already what the orchestrator talks to, so an extra duty was probably meant. Overrides the owner's words on a guess. |
| B. The dashboard plus the issue 727 database | The only current design storing shared state across coordinators. | Issue 727 came two weeks after the sentence; nothing links them. |
| C. A separate cross-workspace service | Matches "across workspaces". | Coder#477 is narrowed to read-only status; issue 423 is a knowledge store, not a relay target. |
| D. Drop it | Simplest. | Removes an owner requirement without the owner saying so. |
| E. The owner restates it in one sentence | Only the owner can settle their own intent. | Costs the owner one sentence. |

**Recommendation: E, 80%.** If the owner says nothing: issue 339 stays open with the line marked "later, meaning undefined; nearest candidate: the issue 727 database", nobody builds a relay, issue 409 drops the item. **Validation:** every other option edits or deletes the owner's sentence on a guess; nothing in issues 409 or 706 depends on the answer. **Sentence for the owner:** "By 'orchestrator management server' I mean: Orca / the dashboard and its database / a separate service across workspaces / nothing, drop it."

## Decision 5. What to do with branch `docs/409-orca-dashboard-designs`

**Decision and why now.** The issue links to this branch, which has no PR. The owner's 2026-11-17 review left "PR or keep as reference" open. The repository is public.

| Option | For | Against |
|---|---|---|
| A. Open a PR | One clean story. | The branch is 368 commits behind; the PR would be about 45,000 files of deletions and trigger every review bot. |
| B. Keep, add a tag | Old links keep working. | Keeps a 294 MB duplicate and a false "unmerged" signal. |
| C. Merge only the small parts | Reduces size. | Moot: the parts are already on integration. |
| D. Tag then delete | Keeps history. | The tag still pins the whole 294 MB snapshot. |
| E. Leave until release 1.6 | Free today. | Links keep pointing at a copy. |
| F. Repoint links to integration, then delete | Removes the confusion; nothing lost. | Needs the owner's yes for the deletion. |

**Recommendation: F, 85%.** **Validation (done personally):** all 407 files (406 design files plus the ZIP) have identical blob ids on `origin/integration`; the branch has 1 commit not on integration. "Unmerged" is true only by history. **Implications:** three links in issue 409 change to `blob/integration/.dev/design/orca-observer-20261106/...`; issue 727's release 1.6 reads the designs from the same path; about 10 old analysis notes call the package unmerged and are history. Delete only after the owner's yes; the agent's claim that the owner's main checkout sits on this branch is UNVERIFIED. **Would flip:** a file on the branch that differs from integration, or the owner wanting a named snapshot (then B).
