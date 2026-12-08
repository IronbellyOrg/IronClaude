# Addendum decisions: the three-channel confirmation rule

## Basis

The three-channel text rests on the owner's words quoted in the plan Constraints: "Coordinators relaying confirmations from their chat sessions from the user specific to what needs confirmed also counts. Refactor accordingly". The coordinator session COORD-IronClaude relayed those words from the owner's chat on 2026-12-08 at 00:38 UTC, and the owner then ordered this refactor for this session in this session's own chat ("Yes, in this session: write an addendum plan, review it, and make a separate follow-up commit after the merge commit"). The follow-up is one separate commit after merge commit 9f048cc63, made by the top-level job.

## Places checked (live text read before editing; hunks compared with merge commit 9f048cc63)

| Place | Decision | What changed or why left alone |
|---|---|---|
| WC-3 definition block, `src/superclaude/core/WORKER-CONTRACT.md:60-65` | changed | Three channels (chat, dashboard, relay) in the canonical wording; owner quote kept and the 2026-12-08 extension added; Scope, What never counts, Timing, Recording and the executor-invented-approval bullet restated. |
| Ruling-halt bullet, `WORKER-CONTRACT.md:59` | changed | A coordinator's own reply is "another agent's message" and not acceptance; the coordinator's relay under clause (c) is. A Ruling halt is still reported blocked and never asked; decision D2 wording kept. |
| WC-17 line, `WORKER-CONTRACT.md:67` | changed | Source-of-approval sentence names the person's dashboard response or the coordinator's relay of the person's approval, each as WC-3 defines it; "the coordinator's own word is never the approval", the six own-ask steps, the O1 clause and the single "- **WC-17." line kept. |
| Plan approval bullet, `WORKER-CONTRACT.md:453` | changed | Relay added to the approval sources; the code follow-up sentence now reads "Reading a dashboard response or a relay in this flow is a code follow-up" with the `approval_record` sentence; no code changed. |
| Never bullet grant-row parenthetical, `WORKER-CONTRACT.md:471` | left alone | It already points at WC-3; byte-identical to the merge commit and still ends with the settlement-limit sentence. |
| S14 terminal-ask rule, `WORKER-CONTRACT.md:174` (table row), `:328` | left alone | See the reading below. |
| Standing orders O1 to O9, `WORKER-CONTRACT.md:314-328` | left alone | "No order changes WC-3" stays true. |
| WC-13 (`:71`), WC-20 (`:73`) | left alone | They govern worker asks and worker messages, not confirmations. |
| [ASK-RELAY] lines, `WORKER-CONTRACT.md:137-174` | left alone | They relay worker asks to the person: a different thing from a relay of a confirmation. |
| `src/superclaude/skills/sc-implement-protocol/refs/qa.md` lines 217, 248, 254, 256, and its plugin mirror | changed | Three channels in the accepted-minor comparison cell, the Halt row ("coordinator's specific relay"), the Ruling paragraph (one line, commit-boundary clause and eligibility sentence kept) and the provenance sentence; mirror byte-identical. |
| `SKILL.md` E-NO-RULING row (line 42) and its mirror | changed | Names the coordinator's specific relay; still points at the `refs/qa.md` Halt table. |
| `refs/ledger.md` Ruling line text (line 68), a relay example and its mirror | changed | Three channels, relay provenance (the person's words as relayed and the relaying coordinator's name); one relay example Ruling line (line 208) matching the Ruling regex; chat and dashboard examples unchanged. |
| `src/superclaude/core/HOW-WE-WORK.md:114` and the `sc-recommend` mirror | changed | E-HALT-QA step names the coordinator's relay that names the exact step; only line 114 changed (diff against the merge commit has one hunk per file). |
| `HOW-WE-WORK.md:382` and the other "relay" mentions | left alone | They are about screens and asks, not confirmations. |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` lines 720, 725, 2207 | changed | Three channels stated; dashboard release timing kept; the stale citations now give the live WC-3 definition block `WORKER-CONTRACT.md:60-65`. |
| `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md:30` ("A person answers in chat, by a dashboard response or through the coordinator relay.") | left alone on purpose | It already lists the relay and is not a statement of the two-channel rule; no change needed. |
| Tests | changed | `tests/skills/test_confirmation_channels.py` (three channels, relay requirements, no-release-gate pin, exempt clause (c) definition line in the relay scan, three new tests), `tests/skills/test_worker_contract.py` (WC-3, WC-17 and Plan approval pins), `tests/skills/test_task_workspace_lifecycle.py` (qa.md pins), `tests/skills/test_implement_severity_static.py` (one allow-list entry for the relay example line). |

## How the S14 terminal-ask rule reads next to clause (c)

S14 concerns a terminal ask (`DECISION NEEDED:` marker or selection) that the person answers in their own terminal: only a later human record in the worker's transcript settles it (`WORKER-CONTRACT.md:148`, `:150`, `:328`). A coordinator's relay does not change that: clause (c) governs who can confirm a Ruling, a grant row or a pass record, and an S14 ask is not settled by any coordinator message, relay included. "No order changes WC-3 and WC-13 ... the S14 rule that only the person's own answer settles a terminal ask" stays true, and the lines that say only the person's yes in chat starts `/sc:closeout` or allows archive and retire (`WORKER-CONTRACT.md:458`, `:463`) are unchanged. A coordinator that holds a relay of the person's own confirmation that quotes the person's words and names the exact scope may use it for a Ruling, grant row or pass record; it does not settle a pending terminal ask on the worker's side.

## Review findings of the plan that were recorded, not repaired, and how execution handled them

- M4 (the pin at `test_confirmation_channels.py` for "the person's dashboard response as WC-3 defines it"): replaced by the new WC-17 relay wording in `test_a_dashboard_response_counts_everywhere_the_person_confirms`.
- M5 (capital "Reading"): the Plan approval bullet keeps two sentences and the pin uses "Reading a dashboard response or a relay in this flow is a code follow-up".
- M6 (Scope bullet against S14): handled by the reading above; no carve-out sentence was added to WC-3 because the plan keeps S14 unchanged.
- M7 (two recorders in the Ruling-halt bullet): wording kept as the plan states it; the agent in the session that holds the confirmation records it (WC-3 Recording), and the coordinator relays it to that agent.
- M10 (guards against "peer", "WC-18", "WC-19" on the first WC-3 and WC-17 lines): the new wording avoids those words; the guard test passes.
- M8 (final-state log ordering): `final-review-brief.md` and the other evidence are written before the staging step; the final-state log is the last file written and is staged afterwards without another write.
