# Issue 795 relevancy: overlap with open issues 1 to 700

Analyst: issues-overlap-a. Command: /sc:analyze --focus architecture --depth deep --format report.
Target: open issues numbered 1 to 700 in IronbellyOrg/IronClaude, checked against issue 795 (Coordinator C14: report entry content, milestones-only updates, removal at close; parts S02-F19, S04-F33, S07-F8, S08-F11).

## 1. Slice covered

- Read on 2026-12-02 (UTC 17:03), repository HEAD `e20e8cce6`. **37 open issues** are numbered 700 or below: 313, 322, 339, 362, 376, 409, 423, 429, 465, 487, 489, 531, 534, 550, 552, 553, 555, 556, 560, 561, 562, 563, 564, 565, 572, 601, 602, 603, 604, 609, 611, 612, 618, 672, 674, 678, 692.
- Method: (1) triage by title; (2) one `gh issue list --json number,body` pass over every body and one GraphQL pass over the last 60 comments of every open issue, each counting the words report-entry, report entry, work report, agent-work-report, milestone, allowlist, owner-named, superclaude orchestrator, 795, C14, 716, 718, closeout, observer, dashboard, coordinator; (3) full read of every issue with a hit on a report-entry, closeout, observer or dashboard word.
- Candidates read in full (body and comments): 339, 409, 423, 534, 604, 674. Read in part (keyword lines with context): 322, 572, 611, 672.
- Not read further, because neither body nor comments carry a report-entry, milestone, closeout or observer word and the title is unrelated (eval, reflect, ruff, Jev, troubleshoot, design, adversarial, runner fallback): 313, 362, 376, 429, 465, 487, 489, 531, 550, 552, 553, 555, 556, 560, 561, 562, 563, 564, 565, 601, 602, 603, 609, 612, 618, 678, 692. Hits of "coordinator", "allowlist" or "dashboard" in 555, 561, 562, 564, 601, 602, 603 were counted but not read line by line; no report-entry word appears in them (UNVERIFIED that none bears on report entries in other words).
- False positives ruled out: "c14" in comments of 409 and 604 is part of a commit hash (`3206bdb9...` rows of merged-PR tables), not item C14.
- Only the newest 60 comments per issue were scanned in pass (2); 339 and 409 have fewer, so nothing was cut for the candidates. Older comments of other issues beyond 60: UNVERIFIED.

## 2. Overlaps found

No open issue in this slice duplicates 795 or builds `report-entry` or the `superclaude orchestrator` command group. Five issues touch it; one of them records a status fact that conflicts with how 795 reads today.

| Issue | What it asks | 795 part it touches | Kind | Evidence |
|---|---|---|---|---|
| 674 (follow-up: 70 open review findings of the /sc:closeout design spec) | Plan each open finding of the closeout spec into its owning piece. Finding F58: "U1 does not list what the report verb must do for the skill's call. ... The draft's verb must accept a call without the two result inputs and add results to an already closed entry." F56: `report-entry --closed` is a real write even in the "read-only" hand run. F64: the 655 side must map closeout's `partial` (including `surface_absent`) to its own retry rule. | The 2026-12-02 "also" line of C14 (the `--closed` first-word contract); S08-F11 (removal at close). | **Dependency, partial overlap.** 795 states only the first word and exit 0; F58 adds two more requirements on the same verb (call without result inputs; append results to an already closed entry) that 795 does not carry. | 674 body, section G (F58, F56) and section H (F64). Consumer code: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1037` (probe `report-entry --help`) and `:1042` (call `--key "$key" --closed`); `src/superclaude/skills/sc-closeout-protocol/refs/settle.md:99` (U1 not written anywhere, `surface_absent` until it exists). Spec: `docs/designs/sc-closeout.md:374` ("the report command writes their results into the entry") and `:629` (U1 row). |
| 409 (TUI dashboard to manage orchestration at scale; the observer) | Human-facing read-only observer. Alignment item 3 (body line 115): "The report-entry work that would carry them (#716 item C14, #718 items D1 and D2) was parked by the owner on 2026-11-22." Plain-English summaries, issue and PR links and named stages come first in the coordinator and sweep report (Q19, owner, 2026-11-15). | Whole of 795 (status); S04-F33 (the observer shows only allowlisted fields). | **Conflict (status).** 409 says C14 is parked by the owner; the 795 body does not say parked, and on 2026-12-02 it gained new "also" lines as if active. Also **dependency**: 409's plain-English summary and links asks are what the entry would carry to the observer. | 409 body line 115 (read 2026-12-02). Whether the owner un-parked C14 when 795 was edited on 2026-12-02: UNVERIFIED (no un-park record found in 795's comments; its only comment, 2026-11-26, points to a findings file). |
| 339 (Orchestrator: run and manage all sessions within a worktree; v1 umbrella) | Every session reports through the orchestrator; a static report of all agents, sessions and worktrees replaces end-of-message tables; "Agents that need a users attention should only be removed from the list/report once that agent has received what it needs". Backlog review 2026-11-23: "Coordinates with 716 ... to avoid overlapping scope." | S08-F11 (entry lifecycle, removal); S07-F8 (when to update). | **Adjacent.** Same goal (one report per issue or session, kept current, removed when done), different trigger: 339 removes a row when attention is satisfied, 795 removes the entry at issue close. Neither defines the other's schema. | 339 body ("Agents that need a users attention ..."); 339 comment 2026-11-23T23:40:36Z, Dependencies, "Coordinates with 716". |
| 604 (Observer R4: remote fleet, backlog) | Remote hosts in the observer; not started until a cross-host ownership join is verified. | S04-F33 (observer shows allowlisted fields). | **Adjacent.** If entries ever cover remote workers, the allowlisted fields must be host-qualified; no conflict today because R4 is backlogged by the owner (2026-11-17). | 604 body, "Done when" and "Pick-up note". |
| 423 (Orchestrator v2, proactive holistic) | A catalogue of all agents' work, updated "through timer-based refreshes and child-session reports at checkpoints or accomplishments". | S07-F8 (milestones only; never an hourly timer). | **Adjacent, possible tension.** v2's timer refresh is a different store (its catalogue), not the report entry, so S07-F8's "never on an hourly timer" is not contradicted; but if v2 reuses the entry as its catalogue, it would conflict. Not decided; v2 has no design yet. | 423 body, Proposed Solution, second paragraph; 423 comment 2026-11-23 (no design or research yet). |

Issues read and found **not related**:

- 572 (evaluate rf-* agents): one comment line says 18 `rf-qa` calls in a workspace came from "the daily work report reviews (`agent-work-report`)". That is the skill 795's research row names as the PR 684 skill to restore (795 snapshot line 27). It is evidence the skill was used elsewhere, not a request about it. No overlap.
- 611 (Jev preflight step 2): the "closeout" hits are two automatic `/sc:closeout` notes (PRs 894 and 913, verdict `not_done`). They show closeout running, not the entry step.
- 534 (sweep Phase 1 follow-ups): "allowlist" is the sweep's Orca read allowlist, not the owner's field allowlist. No overlap.
- 322 (worktree write boundary): "allowlist" is a directory allowlist. No overlap.
- 672 (report-writing prohibition interrupts delegated work): about agents refusing to write report files, not the work report entry. No overlap.

Side check of 795's own claims made while reading this slice:

- 795 says `superclaude orchestrator --help` answers "No such command". Confirmed at HEAD `e20e8cce6`: `uv run --no-sync superclaude orchestrator --help` printed `Error: No such command 'orchestrator'.`
- 795 cites `docs/designs/sc-closeout.md` "lines 375 and 631". The U1 text is at lines 374 and 629 at HEAD `e20e8cce6` (line 375 is blank, 631 is the U3 row). Citation drift only (a Note).
- codegraph `codegraph_search report_entry` finds only `FAKE_SUPERCLAUDE` in `tests/skills/test_closeout_protocol.py:396`, a fake of the command; no real implementation exists.

## 3. Suggested edits to 795 from this slice

Report-only: none of these is posted. Each needs the coordinator's or owner's go.

1. **Settle the parked status first (from 409).** 409 body line 115 records that the owner parked C14 on 2026-11-22. 795 should say whether it is still parked or was un-parked by the 2026-12-02 edit, with the date and channel of that ruling. If still parked, the 2026-12-02 "also" lines should say they record a requirement, not a start. Until this is settled, the relevancy verdict on 795 depends on it.
2. **Add the two missing `--closed` requirements (from 674 F58).** Extend the 2026-12-02 "also" line: the verb must accept a `--closed` call without the two result inputs, and must add closeout results to an entry that is already closed. Cite 674 F58 and `docs/designs/sc-closeout.md:374`.
3. **Say that `--closed` is a write (from 674 F56)** and that closeout maps any non-`moved` outcome to `partial` (674 F64), so the S08-F11 "removed at close" check and the closeout retry rule agree.
4. **Fix the citation**: `docs/designs/sc-closeout.md` lines 375 and 631 should read 374 and 629.
5. **Cross-links to add** under "Relevant files and links":
   - #674: open closeout review findings F56, F58, F64 bear on the `--closed` contract.
   - #409: the observer, which shows the allowlisted entry fields (S04-F33) and records C14 as parked (body item 3).
   - #339: v1 orchestrator umbrella; its "remove from the report once the agent has what it needs" rule is a sibling lifecycle rule (adjacent, not duplicate).
   - Consumer code: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1037-1042` and `tests/skills/test_closeout_protocol.py:396` (the fake the real command must match).
6. **Optional, from 423**: one line saying the entry is not the v2 catalogue, so S07-F8's "never on an hourly timer" holds even if v2 adds timer refreshes to its own store.

Not suggested: no issue in this slice should be closed as a duplicate of 795, and 795 should not be closed as a duplicate of any issue here.

## 4. Codegraph

Codegraph: index_state=fresh, checked_at=2026-12-02T17:03:14Z; degraded: none
