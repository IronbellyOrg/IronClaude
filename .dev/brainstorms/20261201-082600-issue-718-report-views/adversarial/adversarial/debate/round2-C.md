# Round 2: Variant C rebuttal

## Response to Criticisms

**Held work and invented producer fields (C-001, X-002, A-001, A-006).** A and B's strongest objection is that fixture implementation is still implementation on a parked item. Conceded: describe examples and expected outcomes now; write no runnable fixtures, tests or consumer before authorization and producer agreement. C's requested fields are consumer needs, not a second schema. Historical names must remain provisional until the issue-716 entry contract is verified.

**Caps, test structure and missing maintenance detail (C-007, S-001, S-002, C-013).** Conceded: the proposed 256/1,024 limits have no measured basis. Remove them rather than repeat them in a question that anchors the owner's answer. Adopt A's per-test readiness and gate mapping, test placement and shared producer-consumer example. Split C's bundled AT-1 into independently checked cases. Continuity blocks enabling suppression after restart, not today's specification or unrelated releases. Keep interrupted-publication coverage; its setup waits for the producer's publication contract. Adopt the existing content/layout separation, but not A's unsupported promise that adding any field requires no other module changes.

**Writer detection (C-008, A-005).** Conceded: C supplies no detector. A and B now correctly withdraw file-shape detection. Their replacement help probe is useful evidence, but its failed exit cannot distinguish a missing command from a broken installed command. Titles-and-links fallback may be conservative in both cases; the displayed reason must not falsely certify absence.

**Dormant questions and restoration (C-009, X-003, C-012, S-003).** Steelman: the seed asks us to resolve its open questions, including closure and the external copy. Resolve them as findings: overlapping safety work does not complete location selection; an unnamed external target cannot be aligned; neither changes the recorded hold. Both advocates now accept C's no-question-now rule. Conversely, I concede that C's conditional un-park question duplicates the existing restoration route. Remove it; use issue 720 if renewed work makes restoration relevant.

**External writes and omitted scope choice (C-010, C-011, C-014).** Steelman: A's compare-only workflow minimizes cross-repository risk. But it cannot satisfy the recorded requirement to update the copy. Retain C's compare, approved application, compare again, with separate explicit write permission. This is not an automatic repeat-until-stable loop. Concede C's omission of narrowing/splitting; record A's no-change recommendation for later. Import B's distinction between safety work and the still-unselected session location; preserve C's inspection-before-migration rule.

## Updated Assessment

A remains the strongest organizational base, not the strongest state contract. B's explicit human-assignee distinction and location-choice residue remain useful. Both Round 2 tables now agree with C on uncertain sessions, dormant questions and authorized copy updates. I converge on their revised table except A-001: naming an archived field does not verify the future producer, so that assumption remains TIE. I also reject startup/refresh scheduling as a settled requirement: B explicitly did not inspect the refresh mechanism.

## New Evidence

**The proposed detector has two overlooked boundaries.** [Closeout:1037-1039][closeout] suppresses diagnostic output and maps every failed help invocation to `surface_absent`. That branch proves failure, not its cause. More importantly, its `no_entry` result comes from the closing operation, alongside `moved` and `already_closed` ([closeout:1042-1057][closeout]). A read-only display must never call that operation merely to detect emptiness. The result contract is explicitly untested ([closeout notes:99][notes]). Reuse the capability-check concept, not the mutation.

**Restoration No is not permanent cancellation.** [Plan:786][plan] permits dropping OR rewriting the report requirements against a replacement skill. A and B's shorthand “D1 moot; D2 re-targets” must mean the old wiring is unusable, not that either requirement is automatically dropped or authorized against a replacement.

**Historical fields remain historical.** [Technical reference:801-809][techref] documents repository-qualified names, separate human and ordinary assignees, hand-built tests and a different historical writer. It supports consumer expectations, not the unverified future record. [Plan:500][plan] assigns numeric caps to the owner, not to any existing clipping helper.

[closeout]: /home/coder/workspaces/worktrees/IronClaude/issue-718/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
[notes]: /home/coder/workspaces/worktrees/IronClaude/issue-718/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
[plan]: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md
[techref]: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261120-pr686-unify/techref/OBSERVER-SWEEP-DASHBOARD-TECHNICAL-REFERENCE.md

The archive implementation, future producer schema, external destination and live opening mechanism remain UNVERIFIED. No runtime check was performed.

## Proposed Merge Resolutions

- **Writer capability and empty entries (C-008, A-005):** Require a non-mutating capability check independent of stored files. Failed verification keeps restricted presentation with an honest failure reason; successful capability verification still requires a separately successful record read. Never use the closing operation as a reader.
- **Questions and restore routing (S-003, C-009, C-012, X-003):** Use A's self-contained decision blocks with C's next-applicable-only sequencing. No answer is needed to retain the hold. Record dormant findings without asking; restoration stays in issue 720, including its drop-or-rewrite alternative.
- **Copy updates (C-010):** After scope reopening and named canonical/destination files, compare, obtain explicit permission for writes, apply only approved changes, then verify differences. No autonomous synchronization loop.
- **Limits and held work (C-007, C-001, X-002, A-006):** No numeric defaults. Describe acceptance examples now; implementation requires the producer contract, applicable stages and owner go. Column clipping does not replace the owner-approved content cap.
- **Schema and placement (A-001, A-002, A-004, C-013):** Treat historical fields/layout as provisional. Read approved per-user storage; recommend observer hosting and shared producer-consumer examples, without assuming a directory layout or implementing another format.
- **Restoration assumption (A-003):** Neither dependency completion nor this specification predicts approval. A rejected archive restore requires explicit reassessment of both report behaviors against any replacement.
- **Session claims (C-005, X-001):** Show verified live, verified absent with reason, verified absent with reason unrecorded, or unknown/stale. Missing identity or failed reads never establish absence.
- **Remaining content:** Keep repository-qualified identity, visible incomplete filtering, decision continuity, exact session matching, separate target validation and interrupted-publication checks (C-002 to C-006). Record no-change on narrowing/splitting (C-011); preserve safety ownership, unresolved location choice and inspection before migration (C-014).

## Revised Per-Point Table

| Point | Winner | Confidence | One short sentence |
|---|---|---|---|
| S-001 | A | 85% | Per-test readiness and kind make conditional acceptance auditable. |
| S-002 | A | 90% | Per-item gate mapping is clearer than prose prerequisites. |
| S-003 | TIE | 85% | A supplies decision context while C avoids unnecessary present questions. |
| S-004 | A | 75% | Risk-to-effect-to-mitigation mapping is useful despite unmeasured likelihoods. |
| S-005 | C | 75% | Absolute evidence paths remove location ambiguity. |
| C-001 | A | 85% | Contract and wiring layers remain explicitly permission-gated. |
| C-002 | C | 95% | Repository-qualified identity prevents cross-repository collisions. |
| C-003 | C | 85% | Incomplete filtering stays visible while unrelated valid records remain usable. |
| C-004 | C | 90% | Decision continuity is an explicit requirement and acceptance case. |
| C-005 | C | 95% | Unknown or stale evidence never proves session absence. |
| C-006 | C | 90% | Identity matching and target validation are separate safety obligations. |
| C-007 | B | 95% | The owner supplies caps without invented numeric defaults. |
| C-008 | TIE | 90% | None provides a complete detector distinguishing unavailable capability from empty storage. |
| C-009 | C | 90% | Dormant findings need no new owner answer now. |
| C-010 | C | 85% | Approved application and re-comparison meet update acceptance without automatic synchronization. |
| C-011 | A | 85% | A records narrowing or splitting while recommending no present change. |
| C-012 | A | 90% | Restoration belongs to its existing decision route. |
| C-013 | A | 90% | Shared producer-consumer examples and named test placement reduce drift. |
| C-014 | B | 85% | Safety overlap does not settle the owner's session-location choice. |
| X-001 | C | 95% | Missing evidence receives an unknown label rather than false absence. |
| X-002 | A | 85% | Describe examples now but gate runnable fixture work. |
| X-003 | C | 90% | Existing dormant status stands until explicit scope change. |
| A-001 | TIE | 90% | Archived field names do not verify the future producer schema. |
| A-002 | TIE | 85% | Historical folders and the new per-user root require contract verification. |
| A-003 | TIE | 90% | Every variant needs the explicit drop-or-rewrite restoration alternative. |
| A-004 | A | 85% | Observer placement has reasons and remains an explicit recommendation. |
| A-005 | TIE | 90% | File shape proves neither writer availability nor installation health. |
| A-006 | TIE | 90% | Conditional specification is requested but implementation remains unauthorized. |
