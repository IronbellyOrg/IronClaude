# Round 1: Advocate C, backend

## Position Summary

C is the strongest basis for data integrity: it makes issue identity, uncertain session evidence, partial reads, and decision visibility explicit acceptance obligations rather than presentation details (C:17-35, R-D1-1 to R-D2-7; C:71-76, AT-1 to AT-6). I would retain those safeguards but adopt A's gate mapping and shared producer-consumer fixture, plus B's explicit separation of location choice from security work (A:90-103,124; B:55). No variant settles how writer availability is detected, and C does not deserve a win on that unresolved boundary (A:61; B:42; C:33).

Citations below use these full-path source keys; line numbers refer to sources re-read for this debate. The archive implementation, producer schema, external copy, and live session-opening mechanism remain UNVERIFIED, not inferred from historical descriptions (C:11; A:54; seed:25-27).

[A]: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261201-082600-issue-718-report-views/adversarial/adversarial/blind/variant-A.md
[B]: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261201-082600-issue-718-report-views/adversarial/adversarial/blind/variant-B.md
[C]: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261201-082600-issue-718-report-views/adversarial/adversarial/blind/variant-C.md
[seed]: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261201-082600-issue-718-report-views/seed-brief.md
[diff]: /home/coder/workspaces/worktrees/IronClaude/issue-718/.dev/brainstorms/20261201-082600-issue-718-report-views/adversarial/adversarial/diff-analysis.md

## Steelman of A

A's best argument is that a useful design must be restartable without becoming permission to build. Its contract/wiring split explains which work needs which dependency, and its gate table makes owner authorization distinct from a verified record, stage completion, and working session links ([A:32,90-103][A]). Its shared fixture is especially valuable: testing the writer and reader against the same approved example reduces disagreement about the record without creating another writer ([A:124][A]). A also correctly leaves restoration with its existing decision owner instead of introducing a second approval route ([A:128][A]). Those are operational strengths worth importing, not excess ceremony.

## Steelman of B

B's best argument is that removal of the report skill and absence of its writer explain the dependency problem before any display design begins; its requirements are explicitly conditional rather than promises of current functionality ([B:7-18][B]). It protects the distinction between a human assignee and an issue's ordinary assignee list, and refuses to claim that a historical session URL proves working navigation ([B:44-45][B], R-D2-7/8). Its sharpest scope distinction is that configuration and server safety do not answer where the owner wants the session to live ([B:53-55][B], R-D3-2/4). This keeps related safety work from falsely completing the dormant location-choice requirement.

## Strengths Claimed

1. **Identity before filtering.** C explicitly requires repository-qualified issue matching and tests equal issue numbers in different repositories; A and B describe entry existence without an equivalent collision case ([C:17,71][C], R-D1-1/AT-1; [A:39,111][A]; [B:24,84][B]). This is a proposed invariant, not a claim that the historical implementation matched bare numbers.
2. **Unknown is not absent.** C reserves verified absence for supported evidence and labels failed verification unknown; A explicitly calls a missing identity or reason "no live session: unknown" ([C:32,73][C], R-D2-4/AT-3; [A:59][A], R-D2-6). C avoids telling the owner a session is gone merely because it could not be checked.
3. **Reads cannot repair production state.** C forbids rewriting malformed records and tests refresh during incomplete publication, with no mixed record accepted ([C:30,63,75][C], R-D2-2, Producer first, AT-5). This extends the common single-writer commitment into a concrete interruption case, rather than merely testing an ordinary read-only directory ([A:119][A]).
4. **Safe text is not a safe destination.** C separately validates session targets and supported opening mechanisms, while its acceptance test requires invalid links to remain inert ([C:35,74,76][C], R-D2-7/AT-4/AT-6). Live opening remains unproven until observed.
5. **Keep the owner's question visible.** C makes decision continuity a release-blocking test, directly addressing the seed's warning against losing the waiting-decision surface ([C:21,72][C], R-D1-5/AT-2; [seed:26][seed]). A and B acknowledge the risk, but C makes an implementer demonstrate the replacement visibility.

## Weaknesses Identified in A and B

1. **A's state guard does not establish writer availability.** Its rule uses schema-shaped entry files as proof that the writer exists; the text does not explain installed-but-empty or removed-but-stale cases ([A:61][A], R-D2-8). B and C avoid that specific inference but leave the required detection mechanism unspecified ([B:42][B]; [C:33][C]). None earns a complete solution here.
2. **B leaves exclusion failures underspecified.** Its daily-filter requirements cover active entries and repeatability but do not define malformed or unreadable daily-filter input; its three read states occur under session presentation ([B:24-28,43][B]). C explicitly returns an incomplete result and keeps unrelated valid entries usable ([C:19][C]).
3. **A's prohibition is narrower than the earlier display policy.** Its allowlist requirement expressly bans recommendation fields but does not state the separate review prerequisite for the `how` field, which B and C do preserve ([A:56][A]; [B:40][B]; [C:34][C]). This matters when an approved field list changes, not just in today's requested fields.
4. **Dormant work needs no fresh status negotiation.** B's combined location/copy closure question and A's location-recording question add decisions despite their own recorded not-pursued status; C explicitly defers such questions until scope changes ([B:107-110][B]; [A:147-151][A]; [C:104][C]). A's external-copy question is already explicitly deferred, so the difference analysis overstates that part of the disagreement ([A:153-155][A]; [diff:47][diff]).

## Concessions

1. **C blurs specification and test implementation.** "Fixture-tested" and "current work may define fixtures" need an explicit boundary: describe examples now, write no runnable consumer or test code before authorization and producer agreement ([C:33,69][C]). A's contract-layer permission rule is clearer ([A:136-139][A]).
2. **C's proposed caps lack evidence.** Its 256/1,024-character limits are honestly labelled proposals, but no usability observation supports those values; B correctly leaves the cap as an owner input ([C:93][C]; [B:41][B]). They should not silently become defaults.
3. **C leaves acceptance dependencies too implicit.** Its grouped tests need A's explicit stage mapping and shared producer-consumer fixture, especially for testing interrupted publication against a contract not yet finalized ([C:63,75][C]; [A:90-101,124][A]). Reusing one fixture does not, by itself, prove every record shape matches.
4. **C's identity analogy is not schema evidence.** The existing source joins verified dispatch identities, not report-entry session fields; it supports exact matching as a safety pattern, not a ready-made report join ([view:898-902][view]; [C:31][C]). C also omits the seed's narrowing question, which A records without recommending immediate scope change ([seed:52][seed]; [A:158-162][A]).

[view]: /home/coder/workspaces/worktrees/IronClaude/issue-718/src/superclaude/cli/observe/view.py

## Shared Assumptions (A-001..A-006)

- **A-001: QUALIFY.** Required assignee/session data are consumer needs, not a verified producer schema, so final field names and completeness stay gated ([C:29][C]; [A:95][A]).
- **A-002: REJECT.** Returning unchanged storage layout is not guaranteed; C's producer-first rule must govern the final layout instead of treating a historical structure as a compatibility promise ([C:63][C]).
- **A-003: REJECT.** Conditional restart requirements do not predict a Yes to restoration, and leaving the existing hold unchanged is expressly allowed ([C:81-86][C]).
- **A-004: QUALIFY.** Observer placement is an explicit recommendation pending owner choice, not established authority, including in C despite the difference analysis calling it unstated ([C:88-91][C]; [A:130-134][A]).
- **A-005: REJECT.** A stated fallback does not establish a reliable availability detector, and B/C supply none ([B:42][B]; [C:33][C]).
- **A-006: ACCEPT.** The seed explicitly requests conditional requirements and fixture-based expectations while forbidding revival of held work, so specification is authorized without granting implementation permission ([seed:40-43][seed]).

## Per-Point Table

| Point id | Winner | Confidence | One-sentence evidence |
|---|---|---|---|
| S-001 | A | 85% | A's acceptance table exposes both test kind and dependency readiness, making execution status easier to audit ([A:109-122][A]). |
| S-002 | A | 90% | A provides named gates and per-item mapping rather than relying on the reader to assemble prerequisites ([A:90-103][A]). |
| S-003 | C | 80% | C makes its decision sequence conditional and explicitly requires no new answer to retain the hold ([C:81-86][C]). |
| S-004 | A | 75% | A connects named risks with effects and mitigations in one table, although its likelihood estimates are not measurements ([A:166-175][A]). |
| S-005 | C | 75% | C uses absolute evidence paths and expressly distinguishes proposed tests from executed results ([C:69,119][C]). |
| C-001 | A | 85% | A explicitly requires authorization even for the fixture-only contract layer ([A:52,136-139][A]). |
| C-002 | C | 95% | C requires repository-qualified identity and an equal-number cross-repository collision test ([C:17,71][C], R-D1-1/AT-1). |
| C-003 | C | 85% | C names malformed input and visible incomplete exclusion while preserving valid unrelated entries ([C:19,71][C], R-D1-3/AT-1). |
| C-004 | C | 90% | C turns preservation of the owner's waiting question into a requirement and blocking acceptance case ([C:21,72][C], R-D1-5/AT-2). |
| C-005 | C | 95% | C distinguishes unknown availability from evidence-backed absence rather than labelling absent evidence a missing session ([C:32,73][C], R-D2-4/AT-3). |
| C-006 | C | 90% | C specifies both authoritative identity matching and target validation independent of text cleanup ([C:31,35][C], R-D2-3/7). |
| C-007 | B | 90% | B leaves the numeric cap to the owner instead of introducing untested candidate defaults ([B:41][B], R-D2-4; [C:93][C]). |
| C-008 | TIE | 90% | A's file-shape guard does not resolve installed-but-empty or stale-file cases, while B and C omit a detector ([A:61][A]; [B:42][B]; [C:33][C]). |
| C-009 | C | 85% | C explicitly postpones dormant-item questions until scope changes, while A already separately defers its copy question ([C:104][C]; [A:154][A]). |
| C-010 | C | 80% | C's future authorized workflow compares, applies approved changes, and checks again rather than stopping at a diagnostic diff ([C:54-57][C], R-D4-2/3). |
| C-011 | A | 85% | A records narrowing and splitting with a no-change recommendation, whereas C omits this scope question ([A:158-162][A]; [C:79-104][C]). |
| C-012 | A | 85% | A assigns restoration to its existing issue and avoids asking that decision again ([A:128][A]). |
| C-013 | A | 95% | A names observer test placement and a shared writer/reader fixture after the producer contract lands ([A:124][A]). |
| C-014 | B | 85% | B explicitly separates session-location choice from overlapping configuration and security obligations ([B:55][B], R-D3-4). |
| X-001 | C | 95% | C's unknown-state wording avoids claiming verified absence when identity or evidence is missing ([C:32][C], R-D2-4; [A:59][A]). |
| X-002 | A | 85% | A's explicit no-start-without-go rule is less ambiguous than C's permission-sounding fixture language ([A:52,136-139][A]; [C:33,69][C]). |
| X-003 | C | 80% | C keeps dormant-item questions closed until a scope change, though A does not actually recommend asking its external-copy question now ([C:104][C]; [A:154][A]). |
| A-001 | TIE | 90% | All require the single producer record, but neither desired content nor historical field names verifies its future schema ([A:54][A]; [B:38,44][B]; [C:29][C]). |
| A-002 | C | 75% | C anchors filtering in issue identity and producer agreement instead of requiring a named active-entry directory to return unchanged ([C:17,20,63][C]; [A:39][A]; [B:24][B]). |
| A-003 | TIE | 90% | Conditional specifications and retained holds do not establish any prediction that restoration will be approved ([A:13][A]; [B:18][B]; [C:81-86][C]). |
| A-004 | A | 80% | A explicitly recommends observer placement while keeping it an owner choice and a shared report-view contract ([A:50,130-134][A]). |
| A-005 | TIE | 90% | No variant supplies a reliable distinction between unavailable writer and valid empty state ([A:61][A]; [B:42][B]; [C:33][C]). |
| A-006 | TIE | 95% | The seed expressly requests conditional specifications and test expectations without reviving held work, which all three attempt ([seed:40-43][seed]; [A:13][A]; [B:18][B]; [C:9][C]). |
