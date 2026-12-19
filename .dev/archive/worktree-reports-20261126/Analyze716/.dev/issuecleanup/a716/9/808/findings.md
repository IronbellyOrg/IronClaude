# Findings: issue #808 (C27) One capped notice after an escalation entry is written (Orca unread mark or ClickUp message)

Read on 2026-11-24 against master `f2894fc44` (origin/master equals HEAD). Plan files from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/` (`<W>`).

## Relevancy

The need is real by the plan's own reading, but gated and nothing is built.
- No `escalate` verb, no `superclaude coordinator` verb group and no notice sender exist on master. `grep -rn -w -i unread src` finds only the words "unreadable"/"unread" in docstrings; `src/superclaude/cli/audit/escalation.py` is an unrelated audit-tier module. `SPEC.md:228` (FR-26) plans the verb group; `escalate` is stage S15c (`SPEC.md:499`).
- The item's "the Orca unread mark already exists as the poll's last-resort wake step (FR-13, SPEC:203), so that helper is reusable" is only true as plan text. FR-13 is in PR 686, which is now CLOSED (`gh pr view 686 --repo IronbellyOrg/IronClaude`: CLOSED, draft). No code on master marks a workspace unread. What does exist: the Orca CLI itself has the switch, `orca worktree set --worktree <selector> ... [--unread|--read]` (seen in `orca --help`). So the reusable thing is an Orca verb, not an IronClaude helper. Treat "helper is reusable" as UNVERIFIED until PR 686's head code is read.
- The plan reserves exactly this item. `debates/QG2/VERDICT.md` OD-5 (Winning recommendation 3): first build is entry lines only; "the push notice (ClickUp message or Orca unread mark, D:682) is reserved ... and is built when all three triggers hold: the owner says in chat that a push is wanted and gives the cap number (the design recommends 5); a notice sender is built and tested (none exists in master, pr-a or pr-p); the verb accepts row 8 of the escalation table without a ruling on the other eight rows (UNVERIFIED)". SPEC rows `FR-49` (`SPEC.md:260`), `FR-47` (`:258`), `SEC-21` (`:310`) and `OA-25a` (`:113`) repeat it. DEC:1021 (the "no escalation notice sender exists" line the item cites) is in the OAG1 answer for OA-25a.
- Trigger status today: (1) no recorded owner statement that a push is wanted or a cap number (`SPEC.md:559`: "notice cap (OA-16)... 0 until a number"; `SPEC.md:558`: "whether a push notice is wanted ... no push notice"); (2) no sender; (3) row-8-alone acceptance UNVERIFIED.

## Value

- Gives: a person hears about a finding that arrives after a merge on an unprotected `master` (AU4a merged over a change request, AU4c merged with an unresolved thread, AU5 conflict markers); QG2 Strongest points CLAY 1 says entry lines alone can sit unread (INV-014, known limit).
- Depends on it: nothing else; it is the last piece of the escalation channel.
- Without it: the entry line is still written and the sweep lists it as "waiting on a person" (`SPEC.md:260`, FR-49). Worse: a conflict marker can sit until someone reads the report. This is an accepted, documented limit, not a defect. Note also that the first-build channel (entry lines in the report) depends on report-entry work (C8's entry line, C14) that the owner parked on 2026-11-22 (#716 status note), which weakens the case for building the push notice before that channel exists.

## Contradictions

- Cap wording conflict, UNVERIFIED which reading is intended. The item says "with no cap number recorded no notice is sent". `SPEC.md:202` FR-12: "`reach_daily_max` absent or 0 means no notice cap", and `DECISIONS.md:1246` (OA-16): "absent or 0 means no cap". "No cap" can be read as unlimited notices, the opposite of the item. The item's reading (no number, no notice) is the safe one and also matches QG2 ("the cap key stays at 0 ... until the owner records a number", and the notice needs the owner's chat statement), but the item and the plan should say the same thing before a test pins it.
- The plan says no push notice in the first build (`SEC-21`, `SPEC.md:310`; `OA-25a`). C27 is consistent only because it is gated; it must not be built before the three triggers hold. The Phase 2 list in the #716 review puts C27 in the cluster "built together", which conflicts with a deferred, trigger-gated item.
- Secret and naming rules apply: the ruling-17 secret rule and the OD-3/OD-4 naming-rule handling (`escalate` is one of the two scanned writers; a refused entry still writes, with a visible marker). The item does not mention them; a notice text would have to pass the same scan.
- WORKER-CONTRACT.md: no conflict (the notice is coordinator-side; a worker sends none).

## Conflicts with other open issues

(`gh issue list --state open`, 140 open)
- #795 (C14 report entry) and the escalation-entry work (S15c): blocked by; the entry must exist first.
- #757 (run the coordinator sweep outside the session and wake it only on change) and #765/#767: overlap in "wake a person or session"; a shared notice mechanism may be decided there. Overlap, not duplicate.
- #781 (contact agents / dashboard) and #718 (TUI dashboard): overlap in how a person is reached; the dashboard is the first-build delivery path per QG2.
- #770 (watcher hands claims to the coordinator, results come back): related; no direct conflict.
- #802 (C21, text hygiene: no secrets and no dashes in what the coordinator writes): the notice text is covered by it; blocks/related.
- #801 (C20, limits and escalation rules): related; defines which rows escalate.

## Recommended priority

P3: reserved by the plan until the owner asks for a push and gives a cap number; no trigger holds today, and the entry line plus sweep covers the first build.

## Recommended complexity and size

medium, S to M: one function that sends one Orca `worktree set --unread` call (or a ClickUp message, which needs a credential path the plan does not describe), a counter for the 24-hour cap, and the done-when tests; the open ClickUp credential question and the cap semantics are what make it more than XS.

## Suggested action

keep open with changes: mark it "deferred, three triggers" (owner says a push is wanted with a cap number; sender built and tested; `escalate` accepts row 8 alone); state the cap rule as "no recorded cap number means no notice" and correct FR-12 and OA-16 wording to match; remove "that helper is reusable" until PR 686's code is read; move it out of the Phase 2 build-together cluster in the #716 review.
