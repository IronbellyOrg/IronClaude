# Variant 3 backend advocate — round 2 rebuttal

## Criticisms answered
1. **Too many requirements; invented limits (both advocates). CONCEDE.** Replace forty owner-facing requirements with a short decision page and grouped checks. Withdraw 8 MiB, 45 seconds and five seconds as defaults: choose bounded input and clock/freshness rules from fixtures and actual publishing cadence. Keep privacy, provenance and integrity, not arbitrary precision.
2. **One duplicate row blanks the dashboard (both). CONCEDE the failure scope.** Replace V3 FR-9 with quarantine of every row sharing the ambiguous identity; show unknown for those joins and retain unrelated rows and Orca facts. Duplicate JSON object keys are different: their interpretation is ambiguous, so reject that publication. Atomic installation means one coherent publication, not requiring every optional detail to be valid.
3. **PR links have no producer (both). CONCEDE the missing source; COUNTER the reading of FR-16.** It specifies the shape of a supplied link, not a populated PR link. Require null/unknown until a verified producer exists; then validate repository, number and URL consistently (FR-16–FR-18).
4. **Branch-name prohibition loses the only issue hint (both). PARTLY CONCEDE.** Accept an exact house-pattern number labelled “from branch name”; it is not a verified issue association or proof that the issue exists. Accept a derived navigation URL only with repository identity verified from origin, never Orca's stored project id. Advocate 1's upstream warning strengthens, rather than defeats, V3's repository-identity concern.
5. **Suggestions lack a source, can mislead and anticipate #727 (both). CONCEDE for this release.** FR-24 proposed new template logic, not an existing feed; absence of a producer alone does not make such logic impossible, but its cost and safety review are outside this smallest release. Withdraw recommendation text and its key; choose facts only. A disclaimer is insufficient.
6. **“Prepare for two-way” is contentless/scope creep (both). CONCEDE the misleading choice.** V3 C-6 already forbids the machinery they fear. Use one boundary: read-only here, stable identities already needed for display, #727 decides writes. Withdraw V3's unfair suggestion that their option a means permanently read-only.
7. **Named steps still lack a source (both round 2). CONCEDE.** Retain FR-19–FR-23 only as the later contract target; do not claim an implemented step list. The supplied code facts establish that phase is always unknown and lifecycle is populated. Show lifecycle as a coarse state, not invented steps; item 4 remains BLOCKED, and success never establishes approval.
8. **Identifier-only navigation is unusable; summary text need not be free prose (both). CONCEDE navigation; CLARIFY summary.** Add a verified copyable worktree path beside dispatch identity. FR-15 already permits deterministic summaries: producer-owned text from class/rule/evidence agrees with both revised positions; its namespace is the remaining difference.
9. **Evidence register and scan wording are weaker/wrong. CONCEDE.** Adopt V1's per-claim VERIFIED/UNVERIFIED table and V2's root-cause/blocked-source framing. Correct my round-1 “last sweep scan”: last_scan_at is the ask relay's completed scan, and limit_seconds is the 600-second ask-delivery limit. Show lapsed only as an ask-delivery warning, never snapshot freshness or watcher health.

## Updated assessment and remaining safeguards
- **V1** now has the strongest evidence discipline and correctly separates source permission from format. Its corrected join reuses row_id = orca:<dispatch>; no new session_id is needed. Its four-produced-dimensions proposal still needs the explicit OQ-11 owner question, not silent export of nine dimensions.
- **V2** remains the best owner page and failure fallback. Its corrected lifecycle-only answer is honest; flat versus namespaced additions remains a real disagreement, not a compatibility necessity. Neither variant's shorter checklist should lose V3 FR-36–FR-39: allow-listed exports, question-body exclusion, safe terminal display and marker-leak checks.
- **A-003/A-004/A-005 remain release qualifications:** identify publisher/path/cadence, verify project/Run coverage and join behavior, and inventory report-to-JSON parity. Unmatched or ambiguous joins show unknown; malformed reads leave Orca facts intact and retain only visibly stale, correctly scoped last-good data. Owner approval must explicitly acknowledge blocked steps/PR links and absent advice/watcher sources.
- **Additional HIGH-risk gap nobody explicitly covered:** checking “regular file, not symlink” before opening permits replacement between the check and read. Require validation of the actually opened file and bounded reads from that same handle; a path-only check does not fulfill FR-40. This is a contract gap, not a claim of a verified existing exploit.
- No Orca command or runtime capability test was run; the task-supplied code facts are accepted, not presented as new runtime evidence.

| Point | Final position | Still contested? |
|---|---|---|
| S-001 | MERGE: V2-sized page, grouped V3 integrity/privacy checks; quarantine ambiguous rows, reject ambiguous JSON | Yes: retain more safety checks than advocates 1/2's minimal subset |
| S-002 | V1 | No |
| S-003 | MERGE: V2 answer bundle plus independent file-source and four-dimension/OQ-11 questions | No |
| C-001 | MERGE: producer-owned deterministic class/rule/evidence summary, inside the detail namespace | Yes: placement only, not free prose |
| C-002 | MERGE: lifecycle only now, named steps BLOCKED; V3 step contract only after a verified producer | No: withdraw my round-1 immediate V3 preference |
| C-003 | V3 | Yes: advocate 2 prefers flat keys; retain field provenance and existing top-level sources |
| C-004 | MERGE: collection-end age against verified cadence, visibly stale last-good data, explicit clock/reset handling | No on freshness; clock/reset checks must remain |
| C-005 | MERGE: V1/V2 verified-producer gate and null fallback; V3 validation for supplied links | No |
| C-006 | MERGE: verified copyable worktree path plus dispatch identity, no invented opener | No |
| X-001 | V2 | No: withdraw suggestions for this release |
| X-002 | MERGE: labelled branch-derived number/navigation URL; repository from verified origin, not Orca; never call it a verified association | No if the derived-versus-verified distinction is explicit |
| X-003 | MERGE: read-only here, display identities only, no speculative action code; #727 gates writing | No |
| X-004 | MERGE: ask relay's last complete scan and correctly labelled delivery-lapsed flag; watcher unavailable | Only delivery-lapsed inclusion: advocate 2 omits it; no dispute about watcher meaning |
