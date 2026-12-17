## Position summary

Variant 3 is the strongest acceptance-test foundation: it treats recovery as a bounded, durable replay under uncertainty, not as proof that a session does not exist. Use its crash, reply, context, migration, and discovery-edge coverage, but incorporate Variant 1's explicit transition table, disabled-by-default switch, and more precise explanation of the id-path defect; simplify Variant 3's proposed storage where possible.

Evidence references below use these document labels; section names and line ranges refer to the files actually read:

- **V1**: `/home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/issues/819/brainstorm/adversarial/adversarial/variant-1-opus-architect.md`.
- **V2**: `/home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/issues/819/brainstorm/adversarial/adversarial/variant-2-sonnet-refactorer.md`.
- **V3**: `/home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/issues/819/brainstorm/adversarial/adversarial/variant-3-haiku-qa.md`.
- **D**: `/home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/issues/819/brainstorm/adversarial/adversarial/diff-analysis.md`.

Confidence scores express comparative design judgment, not the probability that untested Orca behavior is safe.

## Steelman

### Variant 1 — architect

Its strongest argument is that safety policy should be explicit, independently testable, and deployable without enabling automation. The nullable timestamp records both consumption and time with one field; T-14/T-15 specify reservation and completion; the separate outcome mapper requires the original id; and a reviewed code constant keeps the feature off until evidence exists (V1 §3.2–3.4, lines 44–79). Its prerequisite section correctly distinguishes today's null-id non-retry from a dangerous partial parser fix (V1 §4, lines 85–89). Those are substantive implementation and regression advantages, not merely more documentation.

### Variant 2 — refactorer

Its strongest argument is to avoid changing unrelated first-launch behavior or adding machinery that existing seams already provide. It reuses validated replay construction, saved prompt and directory, the injected runner, and the current first-launch unknown result; it also includes durable-before-call and restart tests (V2 §3.1–3.4 and §6, lines 37–65 and 99–110). Its transition test explicitly rejects unintended new state pairs (V2 §6, line 108). A small implementation with those checks can be easier to audit than a broader redesign; Variant 3 should preserve that discipline even where V2's proposed shortcut is insufficient.

## Strengths claimed

1. **It tests persistence failures at the actual safety boundaries.** V3 FR-3 states, “A failed reservation save starts no process”; its CrashBoundaryMatrix includes before reservation, after durable reservation, during replay, and before final save (V3 Functional requirements and Test plan, lines 17 and 90). This covers both sides of dispatch, beyond a single runner-crash test. Acceptance must prove one replay at most after reload, including loss of the final result save.

2. **It distinguishes absent evidence from a failed read.** V3 FR-2 says, “An incomplete or failed marker read defers the retry without spending it” and “Marker absence is not proof that no session exists” (line 16). These are separate acceptance cases: marker present means no replay; unreadable marker means defer; marker absent permits only an otherwise safe same-id replay. No wait interval substitutes for the live no-duplication gate.

3. **It protects the reply boundary, not just id syntax.** V3 requires a recognized success envelope and the original id, rejects zero-exit errors as success, and prohibits executing recovery text returned by the tool (Reply handling, lines 47–52; Id-path prerequisite, line 70; FR-4, line 18). ReplyEnvelopeMatrix explicitly includes conflicting ids and valid-id wrong envelopes (line 92). Those tests catch plausible regressions from broadening the parser to support real replies.

4. **Its recovery set is explicit and bounded.** Retained unknown entries remain examinable even when ordinary discovery omits them; deterministic order, existing budgets, and one replay followed by no further dispatch constrain the added work (V3 Next cycle, lines 29–31; FR-6, line 20). Reconciliation does not itself grant launch permission: current eligibility and approval still apply (FR-5, line 19).

5. **It makes compatibility and accounting acceptance criteria, not afterthoughts.** V3 FR-9 rejects corrupt fields and makes legacy entries without original context inspection-only (line 23). DeadlineAndCaps checks both unchanged usage and the important distinction that a replay does not require another day-cap slot; StoreAndStatusRegression includes save failure, dry-run preservation, lock contention, stale reporting, and suppression of spent commands (lines 93–94).

6. **It checks the user-visible guarantee across sequences.** NoFreshRelaunchProperty tests scripted failures and restarts, not merely individual transitions (V3 Test plan, line 95). The live gate also checks submitted prompt count as well as session identity, closing the loophole of duplicate work within one session (FU-1 checks, line 76). Routine tests use fakes; live testing requires separate approval and a disposable issue (lines 74 and 84).

## Weaknesses identified in others

1. **V1's discovery-local insertion can strand retained entries.** Its hook is inside the existing unknown examination branch (V1 §3.4, line 78); V3 explicitly requires a retained-entry recovery pass (line 29). D C-005/X-004 identifies the discovered-only limitation (lines 31 and 49). Add an acceptance test where an entry remains stored but its issue disappears from discovery, then distinguish reconciliation from current permission to replay.

2. **V2 makes a diagnostic string carry a permanent safety fact.** “Spent means `last_reason` is not `launch_unknown`” (V2 §3.2, line 43) couples replay allowance to later reason-writing behavior and includes no explicit field validation for that allowance. V1's explicit timestamp or a simplified V3 explicit field makes the invariant direct. V2 itself acknowledges that the relevant validation was incompletely read (line 45); this is a specification gap, not evidence of an observed exploit.

3. **V2 overstates what marker absence proves.** Its next-cycle rationale calls the marker read “the cheapest proof that no session exists” (V2 §3.1, line 37). V3 explicitly denies that implication (FR-2, line 16). V1's wording is different and defensible: it calls a marker a proof that a session exists (V1 §3.1, line 38). Do not attribute V2's stronger claim to V1 merely because D groups them under A-002.

4. **V2's success condition is too weakly specified.** “Success, valid id” does not explicitly require equality to the saved id (V2 §3.3, line 51); V1 and V3 do (V1 §3.3, lines 61–62; V3 Reply handling, lines 47 and 52). V2's proposal to reuse the first-launch mapper plus a refusal classifier needs explicit wrong-id and zero-exit error tests before it is equivalent.

5. **V2 does not adequately settle lifetime and host assumptions.** Its lifetime row says live testing is “Not worth testing,” substitutes 24 hours, and its context fallback says passing the directory needs no further mitigation for a same-directory-and-host rule (V2 §5, lines 93–94). A directory does not establish host identity, and an unverified 48-hour window does not prove a 24-hour cutoff safe. V3 requires context evidence and a lifetime check, though its exact mechanisms still need specification (V3 lines 35 and 80).

## Concessions

- **V3 is not yet the cleanest storage design.** Its boolean, result category, host, and request identity enlarge the migration surface, while the representation and comparison rules for host/request identity are undefined (V3 Durable memory, lines 35–39). V1's timestamp is a simpler durable spent marker and adds useful timing. A hybrid should keep only the context evidence required to reject changed requests, with a closed validation contract and no duplicate source of truth.
- **V1 has the better transition specification and enablement mechanism.** V3's prose does not replace explicit from/to/field rows (V1 §3.2, lines 50–55), and release gates alone do not implement a default-off switch (V1 §3.4, line 76). Adopt both; do not copy a byte-for-byte compatibility claim without defining the permitted schema/status differences.
- **For genuinely proven original-operation failure, V1's `abandoned` is clearer than V3's `unknown`.** Both preserve the consumed launch and prevent fresh dispatch, but `abandoned` separates known failure from uncertainty (V1 §3.3, lines 65–70; V3 Reply handling, lines 50–54). This concession applies only when fixtures establish that nothing started for the original operation, not merely that the replay process failed.
- **V3's id-path wording is imprecise.** Its warning about needless replays (line 70) needs V1's distinction: absent parsed id means no replay; a partial shape fix can create unnecessary replay candidates (V1 §4, line 87). V2 also distinguishes the wrong-fix case in §4; the variants disagree less than D X-001's compressed wording suggests.
- **V3 leaves timing and status contracts incomplete.** It needs an evidence-backed age policy and exact boundary tests; it should not silently adopt an unverified window (V3 FU-1 item 5, line 80). “Spent” and “unresolved” overlap rather than form a clean exclusive enum (FR-8, line 22); separate consumption from outcome in the observable contract.
- **The recovery-pass addition needs a regression case of its own.** V3 requires discovery-independent examination but does not name a dedicated discovery-omission test (lines 29 and 86–95). Add that case, plus repeated cycles with ineligible or unreadable issues, to prove bounded reconciliation without unauthorized dispatch.

## Shared assumptions

- **A-002 — REJECT.** An absent marker after any finite wait does not prove that no session is running. V3 FR-2 explicitly states this (line 16); V2 §3.1 makes the unsafe inference (line 37), while V1 §3.1 describes positive-marker evidence instead (line 38). Accept a marker as a reason to skip replay; require independent same-id safety evidence before replaying after absence. Test delayed markers and failed reads separately.
- **A-003 — QUALIFY.** Some unknown outcomes may retain a valid id; timeout alone does not establish that one was emitted, captured, or durably saved. All three require an id, and V1 already lists lost-reply id availability as unverified U3 (V1 §5, line 97); V3 says never manufacture one (FR-1, line 15). Add a watcher-timeout fixture with empty output and require zero replay calls, alongside timeout-with-captured-id and truncated-output cases. Recovery coverage must be stated conditionally, not promised for every timeout.
- **A-004 — REJECT.** This is not a valid assumption about the present discovery-driven examination path; D identifies the omission risk (lines 31, 49, and 78). V3 turns continued recovery examination into an explicit new requirement (line 29), while retaining approval checks (line 19). V2's “before discovery” wording (line 64) suggests an independent pass and should not be flattened into a definite discovery-local design, but it is less explicit than V3. Examination of a retained entry never implies permission to replay it.

## Per-point positions

| Point | Winner | Confidence | Evidence |
|---|---|---:|---|
| S-001 | V1 | 65 | V1 numbered §§1–8 and §3 subdivisions make requirements, transitions, and tests easier to cross-reference than V3's unnumbered headings. |
| S-002 | V3 | 70 | V3 Change surface, lines 58–64, identifies absolute edit targets and labels the work as proposed. |
| S-003 | V1 | 95 | V1 §3.2, lines 50–55, provides explicit reservation/result transition rows absent from V3. |
| S-004 | V1 | 80 | V1 §5, lines 93–102, aligns each of eight assumptions with an experiment and an unfavorable-result response. |
| S-005 | none/hybrid | 50 | V1 §7, V2 §7, and V3 Q2 all place the question after tests; heading numbering gives no material safety advantage here. |
| C-001 | none/hybrid | 85 | V1 §3.2 supplies a minimal durable timestamp; V3 Durable memory requires original-context evidence and closed validation; combine without redundant spent representations. |
| C-002 | V1 | 75 | V1 §3.3, lines 65–70, uses `abandoned` only for proven failure and keeps unclassified replies unknown; clearer than V3's known-failure unknown. |
| C-003 | V1 | 95 | V1 §3.4, line 76, names a default-off code constant; V3 lines 7 and 70 specify gates without an equivalent mechanism. |
| C-004 | none/hybrid | 85 | V3 FR-2/FR-5 defer unreadable marker/approval; V1 §3.1 supplies explicit timing boundaries, whose actual values still need V3 FU-1 item 5 evidence. |
| C-005 | V3 | 95 | V3 Next cycle, lines 29–31, explicitly covers retained entries outside discovery while bounding work. |
| C-006 | V3 | 95 | V3 FR-6, line 20, prohibits other replay or fresh dispatch after an attempt; V2 line 64 limits count but does not explicitly halt all dispatch. |
| C-007 | V3 | 90 | V3 Reply handling, lines 47–52, requires original-id recognized success and reserves claimed for a marker. |
| C-008 | V3 | 95 | V3 FR-4 and ReplyEnvelopeMatrix, lines 18 and 92, cover returned-command text, zero-exit errors, conflicting ids, and wrong envelopes. |
| C-009 | none/hybrid | 75 | V3 FR-8 requires useful defer/exhaustion visibility; V1 FR-8/§3.4 adds a timestamp and reason; consumption and unresolved outcome must not be confused. |
| C-010 | V3 | 85 | V3 FR-9 and Durable memory, lines 23 and 35–39, refuse to infer replay context for legacy entries; identity encoding remains underspecified. |
| C-011 | V3 | 75 | V3 Q2 C, line 103, preserves pending-evidence recovery without treating the feature as completed or requiring premature closure. |
| C-012 | V3 | 95 | V3 Test plan, lines 90–95, spans crash boundaries, adversarial replies, store failures, and a sequence-level no-fresh-relaunch property. |
| C-013 | none/hybrid | 85 | Union V1 §3.4's diagram note, V2 §3.4's C20 reference, and V3 Change surface's FR-015/Q2/runbook-section-10 coverage. |
| C-014 | V1 | 95 | V1 §4, line 87, explicitly separates today's null-id non-retry from unsafe partial parser repair. |
| X-001 | V1 | 95 | V1 §4, lines 85–89, explains why a missing parsed id blocks retry; V3 line 70 needs that qualification. |
| X-002 | V1 | 75 | V1 §3.3, lines 65–70, distinguishes proven failure from uncertainty without reopening fresh dispatch. |
| X-003 | none/hybrid | 90 | V1's explicit timestamp and V3's explicit durable allowance avoid V2 §3.2 line 43's coupling to diagnostic `last_reason`. |
| X-004 | V3 | 95 | V3 lines 19 and 29 explicitly combine retained-entry examination with current approval/eligibility checks. |
| A-002 | V3 | 95 | V3 FR-2, line 16: “Marker absence is not proof that no session exists.” |
| A-003 | none/hybrid | 90 | V1 U3 line 97 already marks id availability unverified; combine V3 FR-1's no-manufactured-id rule with an explicit killed-process/no-output test. |
| A-004 | V3 | 95 | V3 Next cycle, line 29, makes discovery-independent recovery explicit rather than assuming every unknown entry is examined. |

Scope: all four comparison documents were read, with read-only spot checks of the permitted implementation files. No Orca command, live test, or implementation change was performed; actual replay safety remains unverified.
