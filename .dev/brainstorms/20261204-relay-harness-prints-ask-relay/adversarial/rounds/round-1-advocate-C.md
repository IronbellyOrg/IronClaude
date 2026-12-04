## Position
C supplies the strongest acceptance tests for replacing model wording with received-message evidence: exact identity, replay handling, timing boundaries, and independent receipt checks (C R1–R5; diff F-1). Keep those tests, but narrow C's title unit using A's identity checks and B's evidence-first gate; C has not justified its mandatory non-Dispatch adapter or inclusion token (C D3; A D3; B R9; X-001–X-002).

## Steelman of Variant A and Steelman of Variant B
**A.** A keeps the delivery fix in the harness, gives the received-message parser one home, and separates three rollback surfaces (A D1, D5, R1–R10). Its strongest safety argument is that isolated-HOME transcripts are not normally visible to a real-HOME sweep; its Run-bound title match protects real sessions and keeps C4 eligible for its own relay (A D3, R14–R16). Capturing C4's title during the already-required rerun is better than paying for a separate discovery run (A R10; U-002).

**B.** B makes the smallest operational change, preserves machine-readable relay output, and explicitly removes obsolete print readers and paid waiting time (B D1, R3, R7, section 3). Its ledger checks correctly distinguish a replayed mailbox batch from another send, including the uncertainty flag, and its title gate demands evidence of the actual leak before changing production behavior (B D2, R2–R3, R9). Keeping the production contract unchanged is cleaner than adding test-specific prose there (B D2; X-004).

## Strengths of Variant C
1. **The witness cannot pass on unrelated text.** C requires a successful check envelope, matching subject and type, exact first line, and same-message identity; it rejects cross-message matches and ask-id prefixes (C R1). F-1 now confirms an escaped body and per-message identity, so this is practical rather than speculative (diff F-1; C-001).
2. **Missing evidence stays a failure.** No-echo delivery passes, echo-only output fails, and a body without a delivered receipt fails independently of a ledger-only success (C R3–R4). C also rejects negative duration and distinguishes exactly 600 seconds from 600 plus a fraction (C R2; C-002).
3. **“Once” concerns messages, not a repeated batch or an overwritten ledger field.** Replayed transport identity counts once; two identities for one ask fail; missing identity cannot silently downgrade the proof (C R1, R4; X-003). B's ledger checks complement this evidence rather than replacing it (B R2–R3).
4. **C protects the experiment, not just its final assertion.** The forbidden-send stub and ticker-disabled observer guard C5 against accidental harness rescue; busy evidence survives failures (C R5; U-010). The C0 guard rejects empty/failing summary-key matches, and C3 needs a positive control so a broken sweep cannot pass a negative case (C R4; case table C0/C3; U-009).
5. **Marker coverage follows each decision branch.** C audits delegated templates as well as entry points, and its mutation fixture removes one branch's instruction while another marker remains elsewhere (C D4, R6). That directly tests a gap which file-wide marker presence cannot detect (A D4; B D4; C-008).
6. **Title exclusion has explicit safety tests.** Missing, conflicting, ambiguous, and lookalike titles retain asks; neighboring sessions in one worktree remain independent (C R7; U-007). The pending-row regression is especially important: a complete scan currently changes an absent pending ask to `reply_observed` (/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/asks/store.py:135–145; C R7; U-008).
7. **The claim has a clear limit.** C distinguishes coordinator reading from internal enqueue timing, and mailbox evidence from presentation to a person; the per-case table identifies false passes, false failures, and free guards (C D2; per-case acceptance table; U-006).

## Weaknesses found in Variant A and in Variant B
1. **A's parser acceptance is less precise than C's.** A R1 names a subject and a line starting with the marker, but does not explicitly require C's status type, successful check, exact first-line equality, and same-message negative fixtures (A R1; C R1; C-001). With F-1 confirming structured messages, these omissions buy little simplicity (diff F-1).
2. **A's fallback weakens its “once” claim.** Falling back from missing message identity to one ledger send changes the property being measured; the actual captured envelope supplies an identity (A R3, Risks; C R1; diff F-1; X-003).
3. **Both marker guards can miss a broken branch.** A accepts a marker or selection instruction anywhere in a hit file; B pins each edited file's sentence, not each pause (A D4, R11; B D4, R11). C's branch-removal mutation is the stronger regression test (C R6; C-008).
4. **B leaves a wording-dependent C4 failure.** Its brief still requires a literal `[PUSH-SEEN]` assistant line; C4 still needs that line even after relay assertions stop needing an echo (B R6; A R6–R7; C R3; C-003). A and C correctly replace this with received-question evidence, keeping the push observation distinct from the status relay (A R6; C case table C4).
5. **B's received-body slicing is not a message parser.** Cutting from one marker to the next can truncate a legitimate body containing another marker and does not establish message boundaries from the envelope (B R4; C R1; diff F-1). Its R1 text search also lacks C's successful-check and same-message validation (B R1; C R1).
6. **B's ledger-only duplicate proof and removal of C3's received-body negative lose independent checks.** Stable final ledger fields do not enumerate received transport identities, and a no-row assertion alone does not prove that the scan actually exercised detection (B R3, R5; C R1, R4; case table C3). C's positive control and receiver-side negative address different failure modes (C R4; case table C3; C-009).
7. **The title proposals answer different scopes without settling the leak.** A explicitly leaves possible real-HOME automation leakage uncovered; B leaves tagged rows in the relay's unchanged input while hiding their person-facing report (A U-3; B D3, V1; C-006). B's live-leak gate is therefore essential, and neither proposal yet proves title skipping covers the reported traffic (B R9; A-005).

## Concessions (C's real weaknesses)
1. C's claim that Dispatch-only filtering misses the main cases confuses what the suite exercises with what a real-HOME sweep can see; A's isolation argument is stronger until leakage is demonstrated (C D3; A D3, U-3; X-001). Keep C's ambiguous-title tests, not an unconditional block on an unproved non-Dispatch title source (C R7; B R9).
2. C adds a production eligibility exception and a token/root/HOME matrix before proving it is needed; A's Run-bound title routing is smaller for verified Dispatch leakage (C D3, R8; A R14–R16; X-002). C also needs A's explicit identity restriction to satisfy the seed's rule that no real person-started ask is hidden by a title (C D3; A D3; seed Constraints).
3. C omits B's explicit `duplicate_possible` rejection and stable receipt/time check across a later pass; include those alongside transport-identity counting (C R4; B R2–R3; C-002; X-003).
4. B's deletion inventory is better than C's “may remain if still used”; C does not enumerate obsolete readiness checks, helpers, and print-only waits (C R3; B section 3; C-004).
5. C's contract clarification is unnecessary when its suite wording already states the limit; B best preserves the production contract without test-specific additions (C D2; B D2; X-004).
6. C's second full paid run follows from its broad eligibility change, not a universal need; retain it only if that broad change survives the leak investigation, otherwise use A's targeted C0/C1/C4 check (C Landable work 5; A work-split table; C-010). F-1 also resolves C's mailbox-schema uncertainty, so no new paid discovery run is justified for that question (C Risks; diff F-1).

## Shared assumptions
- **A-001 — QUALIFY.** A coordinator check result is an independent witness of receipt when present, not a guaranteed arrival or proof of internal enqueue time; F-2 includes earlier missing observations, while F-1 confirms the usable envelope (diff A-001, F-1–F-2; C D2, R2).
- **A-002 — ACCEPT.** The seed explicitly allows harness printing and limits the claim to coordinator-side delivery; print only the validated received body into isolated evidence/output, without claiming presentation to a person (seed Problem Statement, Success Criteria; C D1–D2, R2).
- **A-003 — ACCEPT.** The coordinator must still read and acknowledge structured messages; this tests tool behavior rather than prescribed reply wording, and no check must remain a failure (A Risks; B Risks; C R3, R5; diff A-003).
- **A-004 — QUALIFY.** A fixture's title field does not prove preservation of the supplied title; capture that correspondence before enabling filtering, preferably during the relay rerun (diff F-4; A R10; B R9; C Risks).
- **A-005 — QUALIFY.** The reported symptom justifies investigation, not an assumed route; obtain the leaking row and command, especially because real-HOME automation sessions are an acknowledged alternative (diff A-005; A U-3; B V1, R9). C's non-Dispatch gate is not evidence of that route (C D3).

## Per-point table
| Point | Best approach (A, B, C, or combination) | Confidence 50-95% | Evidence |
|---|---|---|---|
| S-001 | A+C | 92% | A's landable units clarify implementation order; C's case table makes each required proof reviewable (A U1–U3; C per-case acceptance table). |
| S-002 | A+B | 90% | A's prose and B's deletion table are easier to apply than C's source-key lookup scheme (diff S-002; B section 3). |
| S-003 | B+C | 95% | B identifies dead behavior while C identifies false-pass and false-fail paths per case (B section 3; C per-case acceptance table). |
| S-004 | A+B+C | 90% | Keep explicit unresolved gates, remove mailbox-schema uncertainty settled by F-1, and retain title persistence uncertainty under F-4 (A U-1–U-5; B V1–V5; C Risks; diff F-1, F-4). |
| C-001 | C | 95% | C R1 validates each structured received message instead of searching concatenated text, and F-1 confirms that structure exists (C R1; diff F-1). |
| C-002 | B+C | 95% | C supplies lower/upper timing boundaries and independent body/receipt checks; B adds the uncertainty-flag rejection (C R2, R4; B R2). |
| C-003 | A+C | 95% | Both remove the C4 assistant push marker while retaining structured check/ack behavior (A R6–R7; C R3). |
| C-004 | B+C | 90% | Adopt B's deletion inventory, preserving C's missing/late/malformed/duplicate evidence rather than relying on assistant tails (B section 3; C R2). |
| C-005 | A+C | 92% | A's Run-bound identity is safer than a bare prefix, combined with C's exact-match and ambiguous-title fixtures (A R14–R16; C R7). |
| C-006 | A+C | 87% | A makes synthetic traffic separately observable and C requires retained session evidence plus an exclusion reason (A R15; C R7). |
| C-007 | A+B | 94% | Capture C4 metadata during the existing rerun and demonstrate the actual leaking row before choosing adapter scope (A R10; B R9). |
| C-008 | C | 95% | Branch-specific inventory and mutations catch a missing pause instruction even when another marker remains in the file (C D4, R6). |
| C-009 | C | 93% | Receiver-side negatives plus a same-sweep positive control prevent an empty scan from proving a clean negative (C case table C3). |
| C-010 | A+C | 85% | A's targeted title rerun fits a narrow Dispatch change; C's full rerun is warranted only if every invocation gains new eligibility rules (A work-split table; C R8, Landable work 5). |
| C-011 | B+C | 95% | B enumerates wording replacements and C distinguishes received-body evidence from owner presentation and enqueue timing (B R8; C D2). |
| X-001 | A+B | 90% | Isolated-HOME reasoning defeats C's unconditional scope claim; B's leak gate leaves room for real-HOME exceptions (A D3, U-3; B R9; C D3). |
| X-002 | A+C | 86% | Prefer A's destination-Run routing over C's extra token, while retaining C's pending-row and exclusion safety tests (A R16; C R7–R8; U-008). |
| X-003 | B+C | 95% | F-1 supports transport-identity deduplication, supplemented by B's stable ledger/uncertainty assertions (diff F-1; C R1; B R2–R3). |
| X-004 | B | 94% | Narrow suite claims without changing the production contract to document a test limitation (B D2; C D2; A R17). |
| A-001 | A+B+C | 94% | Treat receipt as observable evidence, not an arrival guarantee, because earlier observations were missing (diff F-1–F-2; A-001). |
| A-002 | A+B+C | 95% | The seed authorizes harness printing, with coordinator-side rather than person-visible delivery as the stated claim (seed Problem Statement, Success Criteria). |
| A-003 | A+B+C | 94% | Check/ack remains required structured behavior rather than a demand for assistant wording (A R7; B R6; C R3). |
| A-004 | A+B | 95% | Capture the supplied-title-to-observed-title correspondence during the relay rerun; the fixture alone does not settle it (A R10; B R9; diff F-4). |
| A-005 | A+B | 93% | A and B explicitly leave the leak route unverified, and B requires the concrete row/command before implementing the skip (A U-3; B V1, R9). |
