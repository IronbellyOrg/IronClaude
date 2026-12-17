# Issue 409: open owner decisions that block closing it

Written 2026-12-03. Read-only research. Nothing was written to GitHub.

Issue 409 is "[FEATURE] TUI Dashboard to Manage Orchestration at Scale" in IronbellyOrg/IronClaude. It asks for a terminal dashboard (`superclaude observe`) that lets one person see which orchestrated work needs them and why.

## Where 409 stands in one paragraph

The dashboard core is built and merged: worker list (PR 503), coordinator questions for one named Run (PRs 514, 577), question text and the Decision Desk screen (PRs 592, 598), visual parity at 160, 116 and 80 columns (issue 606, PR 673), and the two user guides (PR 708). The code is under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/observe/`. On 2026-11-20 the owner wrote on 409 that it stays open until issue 706 is done. Issue 706 holds the remaining work: a plain-English summary per session, issue and PR links, steps by name with colours, opening a session from the view, reading the sweep, scale tests, and three small guide fixes. No commit under `src/superclaude/cli/observe/` or `tests/observe/` has touched any of those since PR 673 (checked on origin/integration, 2026-12-03). So 409 cannot close until the owner rules on the points below, or drops or moves the items they cover.

## Not a decision: the 20 designs branch

The branch `docs/409-orca-dashboard-designs` (tip commit 495eb96d1, no pull request) holds the 20 synthetic designs and the package of 406 files. At the time of this research it was not an ancestor of origin/integration. The owner ordered on 2026-12-03 that it be merged. That settles the criterion "twenty primary designs and package provided with the issue". It needs no ruling. Treat it as done once the merge lands.

## Summary table

| # | Decision | Recommended |
|---|---|---|
| D1 | Where the observer gets its facts (the sweep) | Keep the observer's own collection and document the differences |
| D2 | Open a session from the view | Disclose that it cannot, for now |
| D3 | Show watcher state | Leave it out, document it |
| D4 | Recommendation text versus navigation only | Navigation only now; recommendation text goes to issue 727 |
| D5 | Read-only rule for the work still in 409 and 706 | Keep read-only here |
| D6 | Source for summaries, links and named steps (new, found in this review) | Move them to issue 727 and close those items in 409 as moved |
| D7 | Meaning of "management server" | Say it is the per-project database in 727, or drop the phrase |
| D8 | The stale banner and stale text in the 409 body | Authorize a rewrite of the body |
| D9 | What counts as done for the scale tests | Accept a mapped synthetic grid with a disclosure |
| D10 | When 409 closes, and its link to 727 and 604 | Close once D1 to D9 are ruled; do not wait for 727 or 604 |

Each decision below is written so it can be answered in chat with a letter.

---

## D1. Where the observer gets its facts (the sweep source)

**Question.** Should the observer show the same facts as the sweep (`superclaude sweep run`, the read-only report the coordinator runs), from one shared collection and classification? Or should it keep collecting from Orca on its own and write down every difference and the reason?

**Why it blocks closing 409.** Two acceptance criteria added on 2026-11-13 depend on it: "the observer shows the same facts as the sweep, or documents every difference and the reason", and everything about where summaries, links and steps come from. Issue 706 item 1 and the "still open" item 1 in the 409 body are this question. The answer also fixes the data path for D6.

**Context, what exists today.**
- The observer reads Orca directly (worker list, questions). It does not read the sweep. A search of `src/superclaude/cli/observe/` shows no use of sweep output.
- The sweep lives in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/`. Its JSON is still `schema_version` 1 (`JSON_SCHEMA_VERSION = 1` in `src/superclaude/cli/sweep/models.py`, line 18 on origin/integration).
- The sweep report has ten per-session dimensions (lifecycle, phase, health, approval, freshness, result, admission, evidence packet, policy, tests and review). They are table columns in the Markdown report only, not keys in the JSON, and a test pins that. So a reader of JSON v1 does not get them (409 body, "How the pieces fit").
- The sweep changed after the issue text was written: Run ledger (PR 907), finished-worker classification (PR 937), contract path fixes (PRs 945, 948), settled-worker group (PR 1036). Whether any of the missing dimensions are now in the output is UNVERIFIED. Issue 706 asks for a recheck first.
- Two agent-accepted defaults stand in place of an owner answer, both reversible: Q17 "no sweep facts on the observer for now" and Q9 "do not store the sweep's JSON now". Q9, Q11, Q17 and Q18 in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/owner-answers.md` are marked as agent defaults, not owner answers (per the 409 body, rechecked 2026-11-27; the file itself was not re-read for this note).
- Issue 727 (two-way dashboard roadmap) puts an architecture and storage evaluation first, including a per-project database. That evaluation may replace the sweep JSON as the shared source.

**Options.**
- (a) Read the sweep JSON and add the missing dimensions to schema v1. Cost: changes a golden-tested, pinned schema that other readers may rely on. Risk: old readers break or the pin test needs rewriting.
- (b) Read the sweep JSON and make a schema v2. Cost: new schema, a migration for every reader, and a second version to keep. Gives the cleanest result for the observer but the most work.
- (c) Parse the Markdown sweep report. Cost: low at first, but it ties the observer to a human-facing layout that changes without notice. Risk: breaks silently.
- (d) Keep the observer's own collection and document every difference and the reason. Cost: two programs can classify the same session differently, which is the risk the 409 body names. Mitigation: a short "differences" table in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/user-guide/observer.md`.

**Recommendation.** (d) for now. Reason: it matches the two agent defaults already in place (Q17, Q9), needs only a documentation change, and the shared source is likely to be decided anyway by the architecture work in issue 727. Choosing (a) or (b) now risks building a path 727 later replaces. Ask the owner to confirm Q17 and Q9 as real answers while ruling.

**UNVERIFIED.** Which dimensions the sweep output has today after PRs 907, 937, 945, 948 and 1036. Whether anything else reads sweep JSON v1 (relevant to (a) and (b)). Whether the observer and the sweep disagree on any real session.

---

## D2. Open a session from the view (navigation)

**Question.** When the person selects a row, should the view be able to open that session, or should it say plainly that it cannot?

**Why it blocks closing 409.** One acceptance criterion reads: "A session can be opened from the view (navigation only) through a supported Orca mechanism, or the missing support is disclosed." One of the two has to be chosen and done. A reviewer asked for this directly (comment of 2026-11-11 on 409: "if you could click to open that session").

**Context.**
- The observer has no way to open a session today. Its guide says it never writes to Orca: "no key and no option maps to an Orca call" (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/user-guide/observer.md`, line 3).
- Native Orca deep links are unverified (409 body, "Alignment decisions" item 4; issue 706 item 5). No link scheme or terminal identifier was verified in any review.
- The 2026-11-22 two-way ruling (issues 726 and 727) relaxes the read-only rule in direction. Opening a session is navigation, not a write, so it does not by itself need that ruling.
- Issue 727 also lists a Zellij port and a Coder workspace canvas button as a review item (its 1.3 slot, reading notes UNVERIFIED), which could change how sessions open.

**Options.**
- (a) Use a supported Orca mechanism once one is verified. What it would do: a key on a selected row opens or focuses that session. Cost: someone first has to find and test a supported way in Orca. Risk: none found yet, so this may not exist; it may also need a call that breaks the "no Orca call" promise.
- (b) Disclose in the view and in the guide that the view cannot open sessions, and print the identifier so the person can open it by hand. Cost: low, a few lines of text and a test. Risk: the person still has to switch windows, which the reviewer disliked.

**Recommendation.** (b) now, and move (a) to the Zellij and Coder canvas review in issue 727. Reason: the criterion allows disclosure, it is cheap, and it avoids building on an unverified mechanism.

**UNVERIFIED.** Whether Orca offers any supported command or link to focus a session from outside. Whether the Coder canvas button in 727 would cover it.

---

## D3. Show the issue watcher's state

**Question.** Should the observer show what the issue watcher is doing (what waits in the backlog, claims in progress), and from what source? Or leave it out?

**Why it blocks closing 409.** This is "still open" item 9 in the 409 body and part of 706 item 7. The 409 body keeps it open and it needs a ruling or an explicit drop.

**Context.**
- Since PR 591 the watcher claims an issue with `/sc:issue --claim <n> --pipeline none` and that claim session ends. A person-opened coordinator then creates the worktree and starts the worker. The claim and the gap before the worker starts do not appear in `worker-list`, which is the observer's only source (409 comment of 2026-11-17).
- Issue 450 (watcher rollout) was closed as completed.
- The sweep does not read the watcher either (UNVERIFIED for the current sweep; the Phase 1 design did not).
- `docs/designs/issue-watcher.md` still names a "TUI dashboard" as a possible approval surface, which conflicts with 409's Out of Scope paragraph (from the 2026-11-17 comment; not re-read).

**Options.**
- (a) Show watcher state from a new source (the watcher's own state files or a GitHub read). Cost: a new data source, probably new reads of GitHub or local files, and a new rule for freshness. Risk: breaks the bounded, Orca-only collection promise.
- (b) Leave it out for now and say so in the guide ("no source: watcher state"). Cost: nearly none. The observer already prints "no source" lines for things Orca does not report.
- (c) Defer to the 727 per-project database, where the watcher's backlog can be one of the stored records.

**Recommendation.** (b), with (c) as the later route. Reason: nothing reads the watcher in a bounded, tested way today, and the database in 727 is the place a shared watcher view would come from.

**UNVERIFIED.** Where the watcher keeps its state and whether it is readable in a bounded way. Whether the coordinator's worktree with no agent appears in `worker-list` (the 2026-11-17 comment assumed it does not).

---

## D4. Recommendation text versus navigation only

**Question.** May the observer show read-only recommendation text (for example "this one needs you, approve in the coordinator"), or only let the person navigate?

**Why it blocks closing 409.** This is alignment item 2 and 706 item 7. The 409 body marks it "settled by the owner's ruling of 2026-11-22", but flags that as "a reading of that ruling, not a separate owner answer about recommendation text; the owner can overrule it". The Out of Scope paragraph in the body still says the opposite.

**Context.**
- Ruling on issue 726, 2026-11-22: the read-only rule is relaxed and the dashboard becomes two-way (roadmap in issue 727). It also says nothing may be built before the architecture and storage evaluation.
- Question text stays on screen only. It is kept out of exports and the snapshot (PR 598; `src/superclaude/cli/observe/export.py` lines 158 to 180 and `tests/observe/test_export.py` lines 312 to 337, per the 2026-11-24 review).
- The first write and respond features are release 1.8 in issue 727, unscheduled. The owner said on 2026-11-25 that the dashboard replaces direct talk for decisions, while longer conversations stay in the coordinator.

**Options.**
- (a) Navigation only for now. What it does: no recommendation text. Cost: none.
- (b) Add read-only recommendation text now. Cost: a new text source (D6), new tests, and a rule for what it may say. Risk: it invents advice from data that may be missing.

**Recommendation.** (a), and record that recommendation text belongs to release 1.8 in 727. Reason: any recommendation text needs a source that D6 says does not exist yet.

**UNVERIFIED.** Whether the owner meant the 2026-11-22 ruling to cover recommendation text at all.

---

## D5. Read-only rule for the work that remains in 409 and 706

**Question.** While the remaining items are built, does the observer stay strictly read-only (a), or may this work prepare for two-way use (b)?

**Why it blocks closing 409.** The updated issue 706 body (edit prepared on 2026-12-03, file `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issuecleanup/open-issue-review-20261203/edits/706-new.md`) lists it as owner decision 4. Without an answer, the pick-up note in 706 and the Out of Scope text in 409 contradict the 2026-11-22 ruling.

**Context.** The observer today sends nothing to Orca and keeps no database. The only files are the text export and the snapshot (guide, "Files it writes"). The ruling of 2026-11-22 says nothing may write until 727's evaluation is done.

**Options.**
- (a) Keep it read-only and leave writing to 727. Cost: none. Risk: some items may later be redone for two-way.
- (b) Allow groundwork for two-way use (for example choosing a selected-question identity, storage hooks). Cost: effort now on designs 727 may change. Risk: building the wrong thing before the storage evaluation.

**Recommendation.** (a). Reason: 727 is explicit that nothing is built before the owner's go and that the evaluation comes first.

**UNVERIFIED.** Whether the 706 body edit of 2026-12-03 was posted; the live 706 `updatedAt` read 2026-12-03T06:04:49Z and its body starts with the update note, so it appears to be.

---

## D6. Source for summaries, links and named steps (found in this review)

**Question.** Where do the plain-English summary, the issue and PR links and the named steps come from, now that the work that was meant to carry them has been dropped? Or should these three items be moved out of 409?

**Why it blocks closing 409.** Three of the criteria added on 2026-11-13 (summary with links, steps by name with colours) are "not delivered" and have no data source. The plan in the 409 body (alignment item 3, decided Q19) put them first in the coordinator and sweep report, via the report-entry work: item C14 in issue 716 and items D1 and D2 in issue 718. That path is now closed. Issue 718 was closed as not planned on 2026-12-02; issues 795 (the report entry writer) and 720 (restore the work report skill) were closed as not planned too. The 718 closing comment says what the owner sees "stays with the observer work in #409 and #706". So the summaries, links and steps now have no producer and nowhere else to go.

**Context.**
- The observer has no summary, link or step field (search of `src/superclaude/cli/observe/`).
- The sweep Phase 1 excludes GitHub reads and phase data (409 body, alignment item 3). Summaries need both.
- Issue 727 release 1.6 is the planned place to bring more screens (Fleet Quilt, Decision Desk, Signal Bridge, Loop Detector, Mission Pulse) to the observer, and the reviewer's asks name those screens. It is unscheduled.
- Issue 1088 (closeout report-entry step) is open and removes the last report-entry use. Its state is from the live issue list, not read in detail.

**Options.**
- (a) Move items 2 to 4 of 706 to issue 727 (release 1.6 and the database), close them in 409 as moved with the reason written down. Cost: the person does not get summaries or links until 727 schedules them.
- (b) Build them in the observer from GitHub reads (issue and PR links, titles, state). Cost: new network calls, a rate-limit and freshness rule, and a change to the "bounded, Orca-only" promise. The summary text and steps would still have no source.
- (c) Read them from each worker's task package files and progress ledger on disk. Cost: depends on every worker keeping those files in one shape; UNVERIFIED that they do.
- (d) Have the coordinator write a short summary and link per Run into a file the observer reads. Cost: a new coordinator duty and a file contract, which is the report-entry idea again under another name.

**Recommendation.** (a). Reason: every other option needs a producer that does not exist and a data contract, and 727 already plans a database and a structured question format that is the natural home. The reviewer's request stays on record in 409 and 727.

**UNVERIFIED.** Whether task package files carry enough for (c). Whether the owner wants the reviewer's asks kept in 409's criteria or moved.

---

## D7. The meaning of "management server"

**Question.** In the 409 body (plan item 3, and "still open" item 10), "relaying information to a management server" has no settled meaning. It may be Orca itself, this observer, the per-project database in 727, or something else. What does the owner mean, or should the phrase be dropped?

**Why it blocks closing 409.** It is listed as still open in the body. It cannot stay a question on a closed issue.

**Context.** The phrase came from issue 339 (Orchestrator mode, closed as completed). A text search of `docs/` and `src/superclaude/core` on origin/integration found no use of the phrase, so nothing in the code or docs depends on it. The owner's 2026-11-25 direction (dashboard replaces direct talk for decisions; coordinators stay narrow) fits the 727 database better than Orca or the observer.

**Options.**
- (a) It means the per-project database planned in issue 727.
- (b) It means Orca.
- (c) It means this observer.
- (d) Drop the phrase from the plan; say nothing depends on it.

**Recommendation.** (a), written as a one-line note in 409 when it is closed, with 727 as the owner. Reason: it is the only option that matches the owner's direction and nothing in the code depends on the other meanings. (d) is acceptable if the owner prefers not to decide.

**UNVERIFIED.** The original wording in the 339 comment that introduced the phrase was not re-read.

---

## D8. The stale banner and stale text in the 409 body

**Question.** May the 409 body be rewritten to match the current state? And which of its acceptance boxes should be ticked, left open or moved?

**Why it blocks closing 409.** The issue is the owner's own record, and closing it with a body that says "no observer code exists" would mislead anyone who reads it later. Changing a GitHub issue body needs the owner's go (the coordinator writes it).

**Context, what is stale in the body (last edited 2026-11-27 per `updatedAt`).**
- The correction banner of 2026-11-13 17:05 UTC tells readers to treat any sentence saying the observer is not built as stale "until this banner is removed". The banner is still there.
- The "Purpose" paragraph still says "No observer code exists yet: there are twenty synthetic designs".
- The status table says the sweep PR 539 is open, PR 541 is open, the issue watcher is "never run live, ships disabled" and 450 is open. Issue 450 is closed. PR 539 merged on 2026-11-14 per the 2026-11-24 review.
- The "Out of Scope" paragraph says the issue does not authorize production code changes and forbids approving, retrying and instructing. The two-way ruling of 2026-11-22 changed that in direction.
- All 15 acceptance boxes are unticked, though the owner direction record of 2026-11-16 (the file `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/owner-direction-record-20261116.md`, per issue 706; not re-read) and PRs 503, 514, 577, 592, 598, 673 and 708 delivered many of them. The classification file `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issuecleanup/open-issue-review-20261203/classify/409.md` sorts them into delivered (5), partly (2), owner decision (3), not delivered (2), outside this repo (1).
- Reviewer comments of 2026-11-17 (items about PR 591) are context, not changes to the body.

**Options.**
- (a) Authorize a rewrite: remove the banner, rewrite the Purpose and status table to the current state, tick the delivered boxes with their PR numbers, mark moved items with a link, and rewrite Out of Scope to the new rule. Keep the old text in the issue history. Cost: one careful edit, and the owner's go.
- (b) Leave the body as it is and close with a closing comment that lists what is delivered and what moved. Cost: none now. Risk: the body keeps saying things that are false.

**Recommendation.** (a). Reason: the banner itself says it should be removed once the text is rechecked, and the recheck has been done several times (2026-11-17, 2026-11-23, 2026-11-27).

**UNVERIFIED.** Whether the body has been edited by anyone since 2026-11-27 (the live `updatedAt` read 2026-11-27T14:47:58Z when checked).

---

## D9. What counts as done for the scale tests

**Question.** The criterion asks for tests at 5, 8 and 10 orchestrators and 50, 80 and 100 sessions, with uneven ownership, shared or unmapped worktrees, historical records, duplicate and out-of-order events, stale sources and missing fields. What proof will the owner accept: a mapped grid of synthetic fixtures, or live capacity evidence?

**Why it blocks closing 409.** It is 706 item 6 and one of the two "partly delivered" criteria. Without a stated bar, the work can neither start nor be called finished. The 2026-11-23 review called the earlier 706 sentence about missing scale tests overbroad, so the gap is partial.

**Context.**
- Existing: the base fixture of 80 rows over 8 Runs, the `make_rows(n_rows, n_runs)` helper in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/observe/conftest.py` (line 179), a test that it spreads rows over distinct Runs (`tests/observe/test_fixtures.py` line 288), and named edge fixtures in `src/superclaude/cli/observe/fixtures/` (uneven ownership, shared and unmapped, historical, duplicate and out-of-order, missing fields, source loss). The render tests cover 27 size and width combinations.
- Gap found in this review: on origin/integration, `make_rows` is used with small counts in other tests and with the 50/5, 80/8, 100/10 sizes only in the fixture-spreading test. A search finds no test that renders or asserts at 100 sessions or 10 orchestrators. A full mapping is UNVERIFIED and is the first task in 706.
- Real traffic is unmeasured. The only load result is from PR 586: steady traffic lost 0 of 181 messages, and a 130-message burst lost 30 of about 415 (4 of the 130, 26 unattributed). The owner was to decide what to do about the burst loss (2026-11-17 status review). No decision is recorded.

**Options.**
- (a) Synthetic grid only: map the existing fixtures to the required grid, add the missing combinations, and state in the guide that synthetic Run counts are not real capacity. Cost: moderate, tests only.
- (b) (a) plus a live capacity check on real traffic, including the burst loss. Cost: needs real Runs and owner time; the rule that live runs inside a plan are approved does not apply because this has no plan yet.
- (c) Drop the 5/8/10 and 50/80/100 grid and keep the 27 existing cases.

**Recommendation.** (a), and file the burst-loss question separately. Reason: it meets the criterion as worded, needs no live run, and the 706 text already says not to call synthetic counts real capacity.

**UNVERIFIED.** The exact test coverage grid. Whether the burst loss was ever followed up.

---

## D10. When 409 closes, and its links to 727 and 604

**Question.** Can 409 be closed as soon as D1 to D9 are ruled and issue 706 is done or its remaining items are moved? Or must it wait for the architecture work in 727 and the remote fleet in 604?

**Why it blocks closing 409.** The coordinator needs to know what "done" means so it does not close early or leave it open forever. Issue 727 overlaps 706 on three items (the data source in D1, navigation in D2 and recommendation text in D4). Issue 604 (remote fleet) is separate backlog.

**Context.**
- 727 is open, in-progress, and nothing is built for it. Its own reviews say not to make all documentation and test progress wait for it.
- 604 is open and starts only after a cross-host ownership join is verified on real traffic (owner, 2026-11-17).
- 606 is closed; its visual parity work is delivered by PR 673. 339, 534, 450 and 718 are closed.
- 726 (vote on interventions) and 781 (contact agents beside the dashboard) are adjacent, not required.

**Options.**
- (a) Close 409 when 706 is closed or its items are explicitly dropped or moved, with a closing comment that links 706, 727 and 604. 727 and 604 continue on their own.
- (b) Keep 409 open until 727's evaluation is finished.
- (c) Close 409 now and carry the rest in 706 alone.

**Recommendation.** (a). Reason: 409's own record (comment of 2026-11-20) says it stays open until 706 is done, and 727 and 604 have their own owners and gates. (c) would break the owner's own wording. (b) holds a finished dashboard open for roadmap work.

**UNVERIFIED.** Whether the owner wants 409 kept open as the umbrella for the two-way work. The full GitHub event timeline for these issues was not read in any review.

---

## Work that needs no decision (for completeness)

- The three guide fixes from the 2026-11-22 comment on 706 (the parallel-experiment case in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/user-guide/orchestrator-mode.md` against rule WC-11 in `src/superclaude/core/WORKER-CONTRACT.md` line 49; the fixture-only FROZEN marker at `docs/user-guide/observer.md` line 47; the same-second export overwrite at lines 103 and 123 against `record_path()` and `write_atomic()` in `src/superclaude/cli/observe/export.py`). On origin/integration none is done. They need no owner ruling and no observer change.
- The designs branch merge, per the owner's order of 2026-12-03.

## Sources read

- Issue 409 body and all 8 comments (read 2026-12-03); issue 706 body and comments; issues 727, 726, 718 and the live state of 604, 450, 534, 339, 1088.
- Review files: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issuecleanup/open-issue-review-20261203/classify/409.md`, `.../edits/706-new.md`, `.../edits/706-changes.md`. The file `.../relevance/409.md` does not exist.
- On origin/integration: `docs/user-guide/observer.md`, `docs/user-guide/orchestrator-mode.md`, `src/superclaude/cli/sweep/models.py`, `tests/observe/conftest.py`, `tests/observe/test_fixtures.py`, and the log of `src/superclaude/cli/observe/` (last change PR 673).
- No other docs under `docs/` describe the dashboard apart from the two user guides and the watcher and orchestrator-mode design files.
