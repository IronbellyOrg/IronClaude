# Issue 718: Report-view requirements, backend advocate

## Scope and Status

This is a conditional requirements specification, not permission to implement. The recorded owner position is: report tool parked, duplicate suppression and entry presentation on hold (D1 and D2), location selection and external-copy work not pursued (D3 and D4), nothing closed. The local issue summary also records that none of these features is built. This document preserves that position rather than calling deferred work complete. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/issues/718/issue-summary.md:11.

The backend boundary is deliberately small: a future display reads one authoritative entry record; it never becomes a second entry writer. The earlier plan already requires the entry command to be the sole writer and restricts observer fields to an owner-approved list. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:259-263.

All numbered requirements below are proposed conditional behavior unless explicitly described as a present restriction. Specification and synthetic acceptance cases can be reviewed now. Building, restoring, running the report, or broadening scope requires the gates below. No source code or operational state changes are part of this deliverable.

Evidence method: direct Read and Grep, not codegraph, because the delegation supplied no fresh-index envelope. Historical technical-reference statements are attributed as historical, not evidence that archived code currently runs. The archive itself, a working Orca opening mechanism, and the external IronFlow copy are UNVERIFIED here.

## Requirements D1

**Daily duplicate suppression: held.** The requested behavior is to omit daily-report issues already represented in the living report. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/issues/718/issue-summary.md:11.

- **R-D1-1:** After an approved restart, match issues by repository-qualified identity, not title or bare issue number. Every valid active living-report entry shall exclude its matching daily issue. Two repositories with the same issue number remain separate.
- **R-D1-2:** Exclusion shall be a repeatable calculation from unchanged inputs, meaning a retry produces the same excluded set without deleting the original collected data. It shall not close issues, archive entries, or change session status.
- **R-D1-3:** An unreadable or invalid entry source shall produce an explicit incomplete-exclusion result. It shall not silently remove issues or claim the report is complete. Valid unrelated entries may still be processed.
- **R-D1-4:** Closed entries and informational entries shall not exclude active daily issues. An empty, successfully read active-entry collection excludes nothing. This preserves the historical exclusion boundary, whose documented implementation also retained unreduced inputs. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261120-pr686-unify/techref/OBSERVER-SWEEP-DASHBOARD-TECHNICAL-REFERENCE.md:809.
- **R-D1-5:** Suppression shall not remove the only remaining presentation of a waiting owner decision. That decision must remain visible in its living entry. Daily-report retirement is a separate owner decision, not an optimization implied by this requirement.

Restart requires an explicit owner go, the approved report restore, the page-server safety work, and the shared entry contract. No automatic restart follows publication of this specification.

## Requirements D2

**Assignee and session presentation: held.** The issue accuracy record requires display of the single record produced by coordinator work, specifically entry content and integration (issue 716, C14/C8), not a second writer. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/issues/718/accuracy-check.md:14.

- **R-D2-1:** Define the consumer contract now, with proposed synthetic examples, without creating a competing storage format. The producer contract must provide issue identity, title, human-assignee information, coordinator and worker session identities, and evidence for missing sessions. Exact field names and types remain gated on the producer contract. Do not invent a new HTTP API, database, or command for this display.
- **R-D2-2:** Read entries without modifying them. Rendering or retrying a read shall leave source bytes unchanged. A partial or malformed read shall not repair, delete, or rewrite the producer's record.
- **R-D2-3:** Match sessions by the authoritative session identity, never by title, assignee, or a shared worktree. The current question-to-worker view already uses an exact identity join and explicitly avoids inferring other sessions from a worktree. This is a safety pattern to retain, not an assertion that report links exist. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/src/superclaude/cli/observe/view.py:898-902.
- **R-D2-4:** Distinguish a verified missing session from failed verification. Show "no live session" and the supplied reason only when supported by the record and a successful relevant read. Otherwise show "session availability unknown" with the read failure or absent-field reason. Never describe stale evidence as current.
- **R-D2-5:** Full entry presentation shall show human-assignee information and separate coordinator and worker targets. Until the writer exists, presentation is restricted to titles and verified links. Assignee and reason rendering may be specified and fixture-tested, but not quietly enabled as an exception. The existing plan sets this restricted fallback and bans recommendation fields. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:263.
- **R-D2-6:** Apply the existing sanitizer to every displayed source string, then render literal text, with owner-approved length caps before wrapping block content. Never show `recommend` or `suggested`; keep `how` hidden until reviewed. Existing sanitization removes escape sequences and disallowed control characters, while the renderer constructs literal Rich text. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/src/superclaude/cli/observe/sanitize.py:27-48; /home/coder/workspaces/worktrees/IronClaude/issue-718/src/superclaude/cli/observe/render.py:1449-1461.
- **R-D2-7:** Keep link construction separate from text sanitization. Allow only a locally verified Orca opening mechanism and valid target identities. Unknown schemes, malformed targets, and unsupported opening shall remain non-clickable with an honest reason. Successful fixture rendering alone cannot pass the live-opening acceptance test.

Restart requires owner authorization, the shared record, applicable stage gates, the display allowlist and caps, and a verified opening mechanism. Fixture design is not release authorization.

## Requirements D3

**Report-session and state location: not pursued.** The recorded later owner decision overrides the older request for location answers. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/issues/718/accuracy-check.md:15.

- **R-D3-1:** Do not solicit a location selection, migrate state, create a report session, or mark this item complete under present scope.
- **R-D3-2:** Only an explicit scope change restarts this item. If restarted, the owner selects the session home and state home separately in chat; an agent records the answer. Define migration and rollback only after inspecting those chosen locations.
- **R-D3-3:** A future implementation must avoid shipped person-specific identity and isolate each user's state. These are existing plan obligations, not proof that the location-choice feature is implemented or approved. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:257.

No item is "closed by reference" merely because another requirement overlaps it. Future acceptance requires observed use of the approved locations and proof that private state cannot be served.

## Requirements D4

**IronFlow copy alignment: not pursued.** Which external repository and files constitute the copy remains UNVERIFIED, and the accuracy record says this work is not being pursued. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/issues/718/accuracy-check.md:17.

- **R-D4-1:** Do not inspect or change another repository as part of this specification, and do not claim the copies match.
- **R-D4-2:** Restart only after an explicit owner scope change names the repository, exact files, authoritative version, and permitted operation. A request to restore the local skill does not grant this permission.
- **R-D4-3:** If restarted, compare the named copy against the approved canonical version, document intentional differences, apply only approved changes, and repeat the comparison. A retry must not duplicate content or overwrite unrelated configuration.

Future acceptance is a reviewed comparison and passing relevant checks in both named locations. It remains blocked, not passed, while the destination is unknown.

## Dependencies and Gates

1. **Authority:** Existing holds remain the default. An agent records an owner's future chat decision; a file, dependency merge, or old design does not grant permission.
2. **Stage order:** No production extension starts before its prerequisite stages land. The earlier plan places the entry writer in the transport and audit stage (S15c), and observability glue (S16) after saved-sweep work (S5) and status work (S12), with owner-filled field permissions and caps. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:499-500.
3. **Producer first:** Finalize coordinator entry content and integration before consumer implementation. The writer owns consistent publication and retry behavior; the display must reject incomplete reads rather than implement its own competing lock or repair path.
4. **Safe restore:** Report execution remains gated on the approved restore and page-server safety. The historical reference documents a server exposing the whole state folder, including settings and action logs. It is a restoration hazard, not a claim about a running server today. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261120-pr686-unify/techref/OBSERVER-SWEEP-DASHBOARD-TECHNICAL-REFERENCE.md:799.
5. **Failure compatibility:** The closeout script probes the entry command and escalates when unavailable; it also distinguishes a moved entry, an already closed entry, and no entry. This specification must not fake that command or turn an unavailable writer into success. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1037-1062.

## Acceptance Tests

These are proposed checks, not executed results. Current work may define fixtures and expected outcomes; runtime tests wait for authorization and implementation. Passing fixtures does not complete a held feature.

- **AT-1, duplicate suppression:** Given one active entry, one untracked issue, and a same-number issue in another repository, exclude only the matching issue. Repeat with unchanged inputs and require identical output and unchanged originals. Closed and informational entries exclude nothing. An empty collection excludes nothing; unreadable and malformed input produces a visible incomplete result. Covers R-D1-1 to R-D1-4.
- **AT-2, decision continuity:** Given an issue waiting on the owner, daily suppression leaves its question visibly present in the living entry. Failure blocks release rather than silently dropping the question. Covers R-D1-5.
- **AT-3, entry content:** After full-display gates pass, a producer-approved fixture shows the human assignee and separate coordinator and worker targets. Missing sessions with evidence show "no live session" plus reason. Missing evidence, stale reads and failed reads show unknown or stale, never verified absence. Covers R-D2-1 to R-D2-5.
- **AT-4, injection and bounds:** Use markup-like text, terminal escape sequences, line breaks, and a 5,000-character field. Show literal safe text, visibly clip at the approved limit, and expose no prohibited fields. Invalid links remain inert. Verify rendered content and any exported report view obey the same permissions. Covers R-D2-6 and R-D2-7.
- **AT-5, integrity:** Render twice, then simulate a refresh during an incomplete producer publication. No display operation writes an entry; no mixed record is accepted; other valid entries remain usable. Covers R-D2-2.
- **AT-6, real opening:** In the supported Orca environment, open the intended coordinator and worker sessions. A historical URL or text snapshot is insufficient. Unsupported opening is a failed or blocked acceptance check, not a pass. Covers R-D2-7.
- **AT-7, dormant scope:** Until explicit scope change, no location migration or external-copy operation occurs. If reopened, demonstrate the approved state/session homes and safe serving for D3, and an inspected, repeatable comparison for D4. Covers all D3 and D4 requirements.

## Owner Decisions (one decision at a time, each with a recommended answer and one line per possible answer saying what it would do)

This is a future decision sequence, not a batch of questions to send now. No answer is required to keep the existing hold. Ask only the next applicable question in chat, then record the answer. Chat-only handling is required by the seed brief. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261201-082600-issue-718-report-views/seed-brief.md:32.

**First, only if the owner requests renewed work: un-park duplicate suppression and entry presentation?** Recommendation: retain the hold until the shared record and prerequisite stages are verified. The earlier appendix leaves restoration as an owner action, not an agent instruction. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:786.

- Yes: reopen planning for D1/D2, using the restore decision in issue 720; runtime work still waits for all gates.
- No: keep D1/D2 held and D3/D4 unpursued; close nothing.

**Next, if work is reopened: place the entry consumer in the observer rather than inside the restored report skill?** Recommendation: observer-side consumer, sharing the producer's contract and rendering safeguards, while the report remains responsible for daily suppression.

- Observer: specify and test the read-only consumer independently; do not bypass production gates.
- Report skill: wait for restoration and place the same display contract there, without introducing another writer.

**Next, before full entry display: approve these visible fields and limits?** Recommendation: title, human assignee, verified coordinator/worker links, evidence-backed absence reasons; 256 printable characters per line field and 1,024 per block field, with visible clipping. These numbers are proposals, not current settings. Recommendation fields stay forbidden and `how` stays hidden unless separately reviewed, as required by the earlier plan. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:263.

- Accept: record the exact allowlist and limits and test them before enabling full display.
- Amend: record the owner's replacement list and numeric limits, then test those values.
- Defer: keep full entry fields disabled and retain the permitted titles-and-links fallback.

**Only if replacement of the daily report is proposed: retire it?** Recommendation: no retirement until replacement decision visibility is demonstrated. The seed expressly says retirement is not approved. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261201-082600-issue-718-report-views/seed-brief.md:26.

- Yes: require a separately approved retirement change and continuity proof; explicitly revise D1 before treating suppression as unnecessary.
- No: retain D1 as held or active according to the first answer.

Do not ask new D3/D4 questions now. Only a separate owner scope change makes location selection or the external-copy destination relevant. Link-scheme support is an engineering verification, not an owner preference question.

## Risks

- **Competing truth:** Independently inferred assignees, session maps, or entry files could disagree with the coordinator. Mitigation: one producer contract and exact identity matching.
- **Silent disappearance:** Suppression combined with an unavailable living report could hide an owner question. Mitigation: explicit incomplete state and continuity acceptance checks.
- **False session certainty:** A missing row might mean read failure rather than no session. Mitigation: separate current, stale, absent, and unknown evidence; show no unsupported success.
- **Unsafe restoration:** Copying historical server behavior could expose private state. Mitigation: safety gate before report execution, not a warning added after launch.
- **Security by formatting alone:** Removing terminal controls does not validate link targets or remove sensitive fields. Mitigation: field permissions, link validation, literal rendering, and clipping are separate checks.
- **False completion:** Synthetic fixtures cannot establish live opening or approved external-copy parity. Mitigation: retain blocked acceptance states until observed proof exists.

## Out of Scope

No report restoration, session creation, migration, server launch, scheduler change, new approval interface, notification sender, or automatic issue closure. No new coordinator writer, parallel record format, general-purpose API service, or database. No external-repository reads or writes, upstream interaction, GitHub changes, staging, commits, pushes, or pull requests.

This variant specifies requirements only. No acceptance test was executed, no archive source was inspected, and no live Orca opening was tested. The smallest supported next step is review of this conditional contract while all existing holds remain in force.
