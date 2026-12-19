# Round 1 — Variant C — QA advocate

## Position Summary

Variant C is the strongest acceptance-test basis because its E1–E26 matrix makes missing, malformed, rotated and unreadable evidence observable rather than equating all of them with success (S-004, C-011, C-016). I advocate C's evidence contract and input boundaries, not its contradictions: retain A/B's established age-only `healthy` meaning and neutral planned stops, and repair C's ambiguous short-history results before implementation (X-002, X-007, X-017).

## Steelman of A

A's strongest argument is architectural separation: its Scope and split says, “New consumers add a reducer, not a reader,” and FR-1/FR-6 give bounded input and an explicit completeness flag (C-001, C-011). This creates independently testable file handling and decision rules rather than three unrelated parsers. Its FR-4 table distinguishes a completed cycle from a planned stop; that distinction protects recovery semantics (C-005). Its AC-13 reason-table pin and AC-9 byte-counting fixture are excellent regression gates; its Test plan also proposes random truncation tests (C-009, C-025). These are real strengths worth importing into C, even though the proposed call wiring needs correction.

## Steelman of B

B's strongest argument is reducing the changed surface. Its Smallest-diff implementation path reuses the existing audit object and signature, explicitly rejects another reader and another command, and orders reader → rule → status → docs (S-006, C-002). Its AC-1 and AC-2 correctly test alert and recovery with a fresh health stamp, preventing an old-age failure from falsely proving the new rule works. Its scope table also separates the immediate W8 runbook update from the full W15 live-test rewrite (C-022). B is right to ask what W8 adds beyond the existing age alarm; that premise check deserves retention even though the precise timing claim needs qualification (S-003, X-022).

## Strengths claimed

1. **L3: distinguish evidence loss from a healthy result.** C FR-3 says, “A budget that hides the cycle needed to decide is incomplete history, not proven recovery”; FR-4 separately names `missing`, `short`, `limited` and `error` (C-010, C-011, C-016). This gives QA a checkable difference between a new installation with two failures and a truncated view hiding a third. Acceptance should pair identical visible lines with different coverage metadata and require different evidence diagnoses. A's completeness flag helps, but B's simple run length cannot express this distinction.

2. **L3: decide on eligible outcomes, not merely three physical cycle records.** C FR-3 explicitly says, “A neutral exit does not count toward the three-outcome target” (C-010). That guard is essential when overlaps or dry runs occupy the current tail: the reader must continue into the previous generation if the live rule remains undecidable. C's FR-2 also states the counter is reconstructed without persistent state; repeat calls cannot themselves increment it (C-027).

3. **L3: precise type and dry-run boundaries.** C FR-2 explicitly rejects boolean exits and requires boolean `dry_run`; E18/E20 and A3/A4 turn those rules into fixtures (C-004, C-008, X-003). Its wording, “A dry-run success cannot clear a live alert,” covers the dangerous direction as well as false alarms from dry-run failures. The writer's actual schema has separate bool and int types in `/home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/audit.py`, `_TYPES`, and requires both fields for cycle records. A is less explicit about bool rejection, and its FR-4 deliberately mixes shadow and live outcomes.

4. **L3: rotation safety has an explicit identity and retry budget.** C FR-3 requires file identity, no duplicate capture after rename, and bounded reopens (C-012, X-013). This matches the real writer's rename operation in `/home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/audit.py`, `AuditLog.rotate_if_needed`. The acceptance fixture should rotate between opens and prove each opened file contributes once, while the byte and open counters remain bounded. C does not require trusting a log-supplied identifier to establish file identity.

5. **L2: W6 has a real verdict, not merely successful parsing.** C FR-6 requires supplied would-launch/refusal expectations, separates the two audit sources from the live streak, and makes missing sources, unknown reasons and truncated coverage inconclusive (C-023, X-012). “A known failure reason is still a failure” prevents the weak acceptance oracle “every reason has a known name.” A11/A12 test the checker without turning it into permission to enable the watcher. This is stronger than B's wording-only delivery and more explicit than A's reducer about absence of evidence.

6. **L1/L2: requirements map to observable outcomes and existing regression risks.** C's Edge-case matrix defines E1–E26, while Test plan and regression surface and R-6 specifically identify the exact-field-set assertion as requiring deliberate update (S-004, S-005, C-025, X-024). This is a stronger implementation handoff than saying existing keys stay unchanged: an additive key still breaks an exact-set assertion. This claim credits C's cited regression inventory and the diff analysis's verification; I did not independently inspect the test files or run tests.

7. **L1/L3: closed diagnostic codes protect the output boundary.** C FR-4 and NFR-3.4 require fixed codes rather than copied log text; A15 tests hostile content, and NFR-2.2 forbids buffering a multi-MiB physical line whole (C-028). These are measurable acceptance conditions, not a general instruction to be tolerant. A has useful output hygiene too; C adds the explicit cron-text and oversized-line test surfaces.

8. **L2: delivery is not confused with observation.** C FR-5 says every unhealthy check remains non-zero and leaves deduplication to the monitor; it also admits a stopped workspace cannot deliver a check (C-018). This avoids adding hidden alert state or claiming that a local exit code alone reaches an operator. These delivery limits belong beside acceptance, not behind an assumption that cron mail is configured.

## Weaknesses identified in A and B

1. **A's rotation trigger counts the wrong population (C-010).** FR-1 stops fetching older history when it has three `kind=cycle` records, whereas FR-5 skips neutral outcomes. Counterexample: the current generation contains bad, 75, 75; the previous generation ends with bad, bad. A's trigger can omit the two failures needed to prove the streak. C FR-3 instead stops when the rule is decidable. Acceptance must include this counterexample, not only two bad current records plus one previous record.

2. **A/B permit an observation failure to look successful to an exit-only monitor (C-016, X-006).** A FR-8 expressly leaves the exit unchanged on a read error; B FR-4/FR-12 records a flag but likewise keeps the exit rule. With a fresh age and unreadable audit history containing three failures, both can return 0. C's separate evidence-failure exit condition is superior, provided it does not redefine `healthy` and does not call an unreadable stream a proven bad streak. Test permission failure and mid-read failure with a fresh store, not only with an already stale one.

3. **A's example call is not executable as written (X-020).** Its Module and interface sketch calls `audit.read_tail(...)` inside `status_report`; in `/home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/cycle.py`, `status_report` binds `audit` to an `AuditLog` instance or None, not the module. B correctly catches this. C should adopt B's method placement or an unambiguous import name, then keep reducers free of file access (C-001, C-002).

4. **B has no adequate rotation-loss diagnosis (C-012, X-013).** FR-2 opens oldest first and NFR-2 treats a vanished generation as skipped; it does not specify how to detect history lost when rotation occurs between opens. A short result can therefore be an incomplete capture rather than genuinely short retained history. C FR-3's file identities and `limited` result directly expose that ambiguity; QA should exercise rename between every pair of opens, not assume lock-free means race-free.

5. **B under-delivers W6, while A under-specifies mixed cron evidence (C-023, X-010, X-012).** B's scope row promises a doc change plus a reader test, not the repeatable expectation checker required by the brief. A FR-10 sends cron input through a JSON-lines reader, but a cron capture can also hold the plain `cycle:` and `exit:` output described in Shadow rollout of `/home/coder/workspaces/worktrees/IronClaude/issue-816/docs/designs/issue-watcher-setup.md`. In `/home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/audit.py`, `stderr_fallback` produces JSON with only kind/time/host/exit/reason, without `cycle_id` or `dry_run`. C's raw-text framing and separate fallback diagnosis avoid assuming the normal audit schema applies to all cron evidence. Acceptance needs mixed text plus fallback JSON and must not silently bless unexplained text.

6. **B's type and unknown-exit rules are incomplete; A widens classification (C-004, C-006, C-007, X-001, X-011).** B tests `dry_run` not true, so a string `"false"` can enter its eligible stream; unlisted integer exits have no stated transition. A treats every unknown integer as bad and includes exits 1/2, expanding the named failure set. C is preferable as a scope-preserving default: invalid types are rejected, unknown integers are diagnosed without claiming they are known failures, and 1/2 stay neutral pending an owner answer. A/B are right that repeated crashes/config failures deserve attention; that argument supports an explicit policy decision, not pretending the brief already made it.

## Concessions about C

1. **Planned stops should not prove recovery (C-005, X-002, X-016).** A/B have the superior rule: only a completed live cycle clears; disabled/not-enabled/disabled-mid-cycle remain neutral. C FR-2 clears on every exit 0, while Documentation changes item 7 muddles streak and age alarms. Alerting in `/home/coder/workspaces/worktrees/IronClaude/issue-816/docs/designs/issue-watcher-setup.md` expressly says, “A planned stop raises the alert too.” Preserve that age warning and add a fixture showing a planned stop after three failures does not certify recovery. This is a genuine correction, not a wording preference.

2. **C changes an existing field's meaning (C-014, X-007, X-018).** Design 10.2 of `/home/coder/workspaces/worktrees/IronClaude/issue-816/docs/designs/issue-watcher.md` defines `healthy` as age <= 900. C FR-4 makes it depend on alert and evidence errors while NFR-4.2 promises compatibility. Keep the age-only field as A/B do; compose the exit from age failure, proven streak, and C's explicit evidence-failure policy. Test the intentionally possible combination `healthy=true`, `alert=true`, exit 1.

3. **C's nullability is not a deterministic acceptance oracle yet (X-017).** FR-3 calls a recent good cycle decisive, but E2 labels it `short`; E16 allows “false (or null with short).” Resolve to one rule: a decisive good cycle gives count 0/alert false; completely consumed short retained history gives its exact count 0–2/alert false; truly unavailable or limited undecidable history gives null count/null alert. Keep evidence coverage and decision certainty separate. E14 must distinguish exhausted retained history from budget exhaustion. E11 should also state chronological ordering unambiguously: its text says good after bad while its tuple begins with 0.

4. **C invents an owner answer (X-019).** Owner questions in `/home/coder/workspaces/worktrees/IronClaude/issue-816/docs/designs/issue-watcher.md` concern the full-argv retry form under Q2, not a chosen alert sink. C OQ-1 and Documentation changes item 3 are wrong. Adopt A's R-6: record exit-only delivery as a proposed default under FU-4, not as permission already granted.

5. **W12 is defensible preparation, not an approved scope expansion (C-020, X-004).** C correctly separates building a caller from reviewing seven live days, and Design 10.3 already describes the four-number reducer. But the brief explicitly leaves W12's scope open, and the existing FU-10 row says “after 7 days live.” A/B's deferral is the lower-regression default. Keep C's partial-history labeling and reader compatibility test; add the production SLO surface only after the owner chooses it. Even then, a single oldest timestamp cannot prove gap-free seven-day coverage; C needs an explicit coverage oracle before claiming `slo_complete=true`.

6. **C needs a concrete boundary and numeric resource caps (S-001, S-002, C-001, C-002, C-003, C-029).** “Small fixed cap” is not a testable number, and 1 MiB per file is not a total-call budget when reopens are allowed. Import A's reader/result/reducer separation and B's instance-call wiring; declare exact total bytes, files and attempts for each consumer. C's larger default does not prove three relevant outcomes fit. The diff's X-023 also correctly flags C's unsupported approximate line size and inaccurate test-line citation; remove the size claim and cite tests by name.

7. **Skipping corruption proves a filtered streak, not the true lost outcome (C-004, S-004).** C E7 intentionally ignores a torn intervening line; R-3 admits that the lost line might have been a clearing cycle. Do not describe this as proof of uninterrupted real failures. Retain deterministic skip/count behavior required by the brief, but say explicitly that the streak is over valid observed eligible records. Likewise, “same logs give identical reports” in A14 needs fixed `now` and fixed store input because age and SLO windows are time-dependent; C's reader-only determinism is the narrower valid claim.

## Shared-assumption responses

A-001: QUALIFY - Exit-only is the appropriate proposed default, not guaranteed delivery; C FR-5 explicitly requires a running consumer and admits stopped-workspace silence (Strength 8).
A-002: QUALIFY - Reuse exit 1 but publish its broader attention-needed meaning and preserve age-only `healthy`; C R-7 identifies the consumer risk and Concession 2 preserves compatibility.
A-003: QUALIFY - Keep 75 neutral as C FR-2 and A/B's exit tables require, but never let repeated overlaps reset stale age; neutral does not mean the lock holder is healthy.
A-004: ACCEPT - The brief's Success Criteria explicitly name exits 3–7; classify the one cycle result, without exemptions for an operationally expected rate limit or partial success (C FR-2).
A-005: QUALIFY - Count one recorded resolved result, not individual entry reasons; verified `resolve_exit` is the combiner, but verified `stderr_fallback` means not every attempted cycle reaches the normal stream.
A-006: REJECT - No proposed byte tail guarantees three eligible live outcomes; neutral/dry-run traffic and cut coverage defeat that assumption, so use C FR-3's explicit limited-evidence result (Weakness 1, Concession 6).
A-007: QUALIFY - Use append order within a captured stream, not timestamp order or an assumed global clock; verified `_conclude` appends even when not locked, so a single always-locked writer is not a safe premise (C FR-1/FR-3).
A-008: ACCEPT - Keep each configured stream separate; C FR-6 expressly forbids merging two repositories into a W8 streak even though W6 compares evidence from two sources.
A-009: QUALIFY - Verified single append writes and rename rotation support a lock-free design, not a transactionally consistent snapshot; require C FR-3 identity checks and NFR-3.1 torn-line handling (Strength 4).
A-010: ACCEPT - C FR-2 explicitly defines no time window; old failures persist until a qualifying recovery and age remains an independent health check, not an implicit streak timeout.
A-011: QUALIFY - Keep the triggers in the scope table, but require named observation evidence before opening implementation scope; the verified design Follow-up table specifies call pressure and store size, not automatic trigger detection.
A-012: ACCEPT - Preserve live-test gates and the no-second-session invariant; verified operation-id paths remain marked PROPOSAL/UNVERIFIED, matching C Scope and delivery gates and R-10.
A-013: QUALIFY - Follow the brief's corrected W6 wording and caller-supplied source paths; the actual issue-814 comment was not independently read, so do not invent filenames or claim deployment acceptance (C FR-6, B D-6).
A-014: ACCEPT - Retain read-only/no-lock/no-created-file behavior and update the documented read set in the same change; C NFR-1 and A6 make this an observable requirement rather than an assumption.
A-015: QUALIFY - The verified normal writer schema has these typed fields, but logs are untrusted and verified stderr fallback lacks cycle identity and dry-run fields; C FR-2 rejects malformed normal records and FR-6 handles fallback separately.
A-016: QUALIFY - The verified SLO reducer accepts oldest-first dicts, including decision records; compatibility tests must preserve launched/claimed decisions, not feed only W8-eligible cycles (C FR-1/FR-7, A AC-14).
A-017: REJECT - There is already an age-based exit-1 alarm, not a three-failure-specific alarm; the verified age comparison remains healthy at exactly 900 seconds, so B's exact third-tick assertion is also too strong (S-003, X-022).

## Final table

Confidence concerns the comparative recommendation, not owner approval of an unsettled default. “Hybrid” names the specific combination in the evidence column; no row treats a proposed policy as an existing decision. This table includes every S-/C-/X- item in the Summary's highest-severity list, plus other points on which I hold a firm view.

| Point | Superior | Confidence % | One-line evidence |
|---|---|---|---|
| C-001 | Hybrid (A+B+C) | 97 | A separates reader/reducers; B avoids the shadowed module call; C adds explicit coverage and bounded cron-text evidence. |
| C-005 | Hybrid (A+B) | 98 | A FR-4 and B FR-7 keep planned stops neutral; C's reset would claim recovery without a completed live cycle. |
| C-006 | C | 91 | C FR-2 keeps 1/2 outside the brief's named 3–7 set pending an explicit owner choice; it does not label them successful. |
| C-008 | Hybrid (B+C) | 98 | C A4 tests both false-alarm and false-recovery directions; B also excludes dry-run records. |
| C-010 | C | 98 | C FR-3 counts eligible outcomes toward decidability; A FR-1's three cycle-kind records can be three mostly neutral records. |
| C-013 | Hybrid (A+C) | 94 | A's nested extension reduces top-level churn; C's nullable decision and evidence diagnosis preserve information; defer optional SLO fields. |
| C-014 | Hybrid (A+B) | 99 | Design 10.2 defines age-only `healthy`; C FR-4 silently broadens it despite NFR-4.2's compatibility promise. |
| C-016 | Hybrid (C+A+B) | 95 | C E23 exposes observation failure via exit 1; retain A/B's separate age-only field rather than rewriting its meaning. |
| C-020 | Hybrid (A+B+C) | 93 | Default to A/B deferral while scope is open; retain C's partial-history labeling and reducer compatibility acceptance. |
| C-023 | C | 98 | FR-6/A11 require matching expectations and an inconclusive verdict for missing or incomplete sources; B promises only wording plus a reader test. |
| X-001 | C | 91 | Neutral 1/2 is a narrower proposed default than A/B's policy expansion, with the owner question kept explicitly open. |
| X-002 | Hybrid (A+B) | 98 | Successful completed live cycles clear; disabled/not-enabled outcomes do not update the health stamp and should not certify recovery. |
| X-003 | Hybrid (B+C) | 98 | C E17/A4 prevents shadow success clearing live failures; A explicitly includes shadow cycles. |
| X-004 | Hybrid (A+B+C) | 93 | A/B avoid unapproved W12 delivery; C usefully separates seven-day review from code and identifies coverage semantics for a later caller. |
| X-006 | Hybrid (C+A+B) | 95 | Unreadable evidence must be visible to the exit-only sink, but age compatibility and store-error precedence must remain intact. |
| X-007 | Hybrid (A+B) | 99 | Preserve the published age meaning and compose exit conditions outside `healthy`. |
| A-006 | Hybrid (C+A) | 99 | Reject “always fits”; C diagnoses limits and A AC-9 measures actual bytes rather than relying on approximate line sizes. |
| S-001 | Hybrid (A+C) | 96 | C's behavioral requirements support black-box acceptance; A's module/result boundary supplies the missing implementable seam. |
| S-004 | C | 99 | E1–E26 exposes boolean exits, wrong dry-run types, oversized lines and store precedence as explicit cases, subject to X-017 repairs. |
| S-005 | Hybrid (B+C) | 95 | Preserve C's regression inventory and matrix while using B's existing-test-file strategy where new files add no independent boundary. |
| S-006 | B | 96 | Smallest-diff implementation path supplies an explicit no-build list and four-step order, unlike C's mostly behavioral scope statement. |
| S-009 | Hybrid (B+C) | 95 | B catches the stale local-store-only description; C names shadow-review and planned-stop documentation, but its Q2 attribution must be removed. |
| S-010 | Hybrid (A+B+C) | 96 | A/B's AC identifiers and C's E-row matrix should have explicit cross-links; prefix choice itself changes no acceptance behavior. |
| C-004 | C | 98 | FR-2, E18 and E20 explicitly reject bool exits and non-bool dry-run values; NFR-2.2 bounds a single oversized line. |
| C-007 | C | 93 | FR-2/E19 explicitly diagnose an unknown integer without inventing success or classifying it as a known bad exit. |
| C-009 | Hybrid (A+C) | 97 | C's total typed classification needs A AC-13's automatic reason-table coverage pin to catch future writer changes. |
| C-011 | C | 98 | Missing/short evidence is distinct from limited/error evidence, after X-017 makes every result single-valued. |
| C-012 | C | 97 | FR-3 covers identity changes, bounded reopens and limited evidence, not merely duplicate cycle tokens or vanished-file skipping. |
| C-015 | Hybrid (C+A+B) | 96 | Keep C's separate evidence-failure condition and store precedence while preserving A/B's age-only output field. |
| C-018 | C | 98 | FR-5 explicitly leaves deduplication to the monitor and admits stopped-workspace silence. |
| C-022 | Hybrid (B+C) | 97 | Both separate immediate W8 instructions from the full W15 rewrite that depends on live captures. |
| C-025 | Hybrid (A+C) | 98 | Combine C's named regression inventory with A's truncation property tests and counted-byte fixture. |
| C-027 | C | 95 | FR-2 caps the decision counter at three and reconstructs it from input, avoiding an unnecessary lifetime failure count. |
| C-028 | Hybrid (A+C) | 99 | Keep closed reason tokens from A and C's explicit hostile-cron-text and oversized-line acceptance checks. |
| C-029 | Hybrid (A+B) | 98 | Both state the stdlib-only audit boundary; C omits it and should inherit the existing module-boundary gate. |
| X-010 | C | 99 | C frames cron as raw mixed text; verified normal console output and reduced stderr JSON cannot share the normal audit-schema assumption. |
| X-012 | C | 98 | FR-6's pass/inconclusive checker is a deliverable with an oracle, not merely a doc correction or successful parsing. |
| X-013 | C | 97 | File identity diagnoses the rename race without using a log-supplied cycle id as the sole duplicate-capture guard. |
| X-016 | Hybrid (A+B) | 99 | The verified Alerting text says planned stops raise the age alarm; C's promise to the contrary must be narrowed. |
| X-017 | Hybrid (C+A) | 99 | Keep C's evidence categories but A FR-6's decisive-good rule; replace E16's alternative answers with one exact expected result. |
| X-018 | Hybrid (A+B) | 99 | Maintaining a bool's name and type does not preserve compatibility when its established meaning changes. |
| X-019 | A | 100 | A R-6 correctly identifies Q2 as retry argv; the verified Owner questions contain no approved alert-sink answer. |
| X-020 | B | 100 | B catches the instance/module shadowing; verified `status_report` binds the name to the passed audit object. |
| X-022 | Hybrid (B+C) | 99 | Keep B's premise check and C's exact threshold tests; a healthy age of exactly 900 seconds does not already fail the age test. |
| X-024 | C | 98 | C R-6 names the exact-field-set regression that an additive schema change must update; this test detail is independently verified by the diff analysis, not rerun here. |

