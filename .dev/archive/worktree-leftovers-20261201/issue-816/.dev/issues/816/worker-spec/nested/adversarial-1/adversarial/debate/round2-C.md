# Round 2 rebuttal — Variant C — QA advocate

## Responses to criticisms

Sources identify the advocate, round and argument. Repeated criticisms are consolidated, not omitted. Concessions are changes to C, not owner approvals. Proposed acceptance fixtures below were not executed.

| Criticism | Source advocate | Response | Concede Y/N |
|---|---|---|---|
| C-006/X-001: ignoring exits 1/2 hides crash/config loops; in-cycle exit 2 is recorded. | A R1 strength 5/weakness C1; B R1 weakness 6; A/B R2 | Recorded exit 2 is real, but does not authorize widening W8: the verified runbook explicitly names 3–7. Both opponents now accept that default. Keep 1/2 neutral and the exit-2 owner question. Mark exit 1 normally unreachable in the audit stream, not safe. N1/N6 test the distinction. | N |
| C-005/X-002/X-016: resetting on all exit 0 lets a planned stop erase an alert and misrepresents the runbook. | A R1 strength 4/weakness C2; B R1 strength 6/weakness 7; A/B R2 | Correct, already conceded in C R1. Only live `cycle_complete` clears; `disabled`, `disabled_mid_cycle`, `not_enabled` are neutral. Preserve the separate age alarm and remove C's contrary documentation promise. | Y |
| C-014/X-007/X-018: redefining `healthy` breaks compatibility despite preserving its name/type. | A R1 strength 7/weakness C3; B R1 strength 4/weakness 9; A/B R2 | Correct, already conceded. Preserve age-only `healthy`; compose exit separately. Fresh age plus three observed failures must allow `healthy=true`, alert true, exit 1. | Y |
| X-017: null count on incomplete history conflicts with E3/E14 integer counts. | A R1 strength 6/weakness C4; B R1 weakness 8; A/B R2 | Correct. I now accept boolean alert meaning “three observed failures established,” capped observed count, and a separate decision-completeness flag. Limited undecidable history has count 0–2 as a lower bound, alert false, completeness false; that is not proven recovery. Keep evidence diagnoses, not nullable decision output. | Y |
| X-017: E2 calls decisive good short, E16 offers alternative answers, E11's order is ambiguous. | B R1 weakness 8; C R1 concession 3; A/B R2 | Correct. All sequences must be oldest to newest. Latest recognized live completion is decisive with count 0. Fully consumed dry-run-only history gives count 0/no observed alert, not an optional answer. Rewrite E11 as bad, bad, completed-good. N2 separates decision certainty from retention coverage. | Y |
| C-016/X-006: unreadable audit should not fail a healthy watcher; same-directory mode 0600 and age already cover it. | A R1 weakness C5/A R2 response 10; B R2 response 13 | Hold the preferred read-error exit policy. Observer failure is not proof of watcher failure, but exit-only delivery should not report successful observation. Same directory does not imply identical file access. N4 shows successful store stamping precedes failed audit append, so an audit-only outage need not stale age. Keep age-only `healthy`, a distinct evidence error and an explicit owner choice. | N |
| C-015: every limited window forces exit 1 despite normal bounded neutral traffic. | A/B R2 assessments/completeness rows | Narrow C: ordinary byte limits and short history do not automatically force exit 1. Keep diagnostics; age and observed alert decide the default exit. Actual I/O error remains my proposed extra exit-1 condition. This removes blanket limited/error coupling. | Y |
| C-020/X-004: build-now W12 adds unapproved scope and seven-day reads or mostly incomplete numbers. | A R1 strength 11/weakness C6; B R1 strength 9/weakness 12; A/B R2 | Correct as the lower-risk default, already conceded. Defer production caller/SLO fields; retain reader-to-reducer compatibility acceptance. Distinguishing implementation from seven-day review does not grant scope. | Y |
| S-001/S-002/C-001/C-002: C has no concrete reader location/interface, risking duplicate readers. | A R1 strength 1/weakness C7; B R1 strengths 1–2; A/B R2 | Correct. Adopt A's format-owner/pure-reducer seam with B's instance method to avoid shadowing. One small result carries dictionaries, coverage/byte facts, skips and closed errors. Raw framing can be private. Explicitly say new consumers add reducers, not independent parsers. | Y |
| C-009: C's fixed-list pin misses a future new exit and lacks A's extension guard. | A R1 strength 3; A/B R2 classification rows | Correct. Add a pin derived from every exit value in the reason table, including entry exit 7 resolved into cycle output. Retain C's type tests and B's editable policy constant. A fixed list alone is inadequate. | Y |
| C-010: generations through 4 widen W8; C supposedly loops through all rotations. | A R1 weakness C9; B R1 strength 8; A/B R2 | The latter reading is too broad: C FR-3/OQ-5 already limit W8 to current plus rotation 1; FR-1's vocabulary anticipates the shared reader/later W12. Still remove any obligation to implement older generations now. The two-file capture is a bound, not a guarantee of three eligible outcomes. | Y |
| C-003/X-008/X-023: 1 MiB per file, unspecified retry/open caps and unsupported line-size estimates do not bound a call. | A R1 strength 9/weakness C9; B R1 weakness 11; C R1 concession 6; A/B R2 | Correct. Use A's proposed 256 KiB total; specify at most two successful source handles and no automatic W8 retry. Charge every boundary read to the total. Delete the approximate line-size claim and inaccurate test-line citation; identify tests by name. | Y |
| C-012/X-013: identity/reopen machinery is unnecessary because current-first and budget below rotation size remove the race. | B R1 weakness 11; A R2 N3; B R2 responses 7/14 | Concede retries, not identity comparison. Their proof assumes the file cannot grow from below budget to rotation size while the reader is paused. There is no such scheduling/throughput bound. N3 gives a counterexample. Keep one identity comparison and unresolved-coverage diagnosis, not a reopen loop. | N |
| C-011: five-state evidence and nullable alert are more complex than boolean completeness. | A R1 strength 6; B R1 strengths 1/11; A/B R2 | Concede null alert and inconsistent oracle. Keep one decision flag and actionable fixed codes; missing, short, limited and I/O-failed are different facts. An enum is optional encoding, not another state machine. A's original `exhausted` conflates budget spent and available history consumed; N2 requires distinguishing them internally. | Y |
| C-013/X-009: seven flat fields expand the contract; existing nesting supports one object. | A R1 JSON comparison; B R1 strength 11; A/B R2 JSON rows | Correct about C's surface. Adopt A's nested extension and omit deferred SLO fields. Preserve existing meanings and deliberately update exact-key/full-value assertions. B now concedes existing structured fields. C's regression inventory survives regardless of placement. | Y |
| S-005/C-025: five new test files/public surfaces become debt before live measurements. | B R1 strength 1/weakness 13; B R2 test-plan row | Concede file count, not coverage. Reuse existing module/CLI tests unless a new independent boundary warrants a file. Drop production W12 test scope. Keep C's matrix/named regressions and A's byte-counter/cut-point tests. A case does not require a new public API or file. | Y |
| S-006/C-022: C lacks B's no-build list/order and clear W15 split. | B R1 strengths 9–10; A/B R2 scope rows | Correct. Import B's sequence/no-build list, immediate W8 documentation and later live-gated full rewrite. Reader/W8/actual W6 acceptance belong together; a reader test alone is not W6. | Y |
| C-029: C omits the stdlib-only reader/import boundary. | A R1 architecture; A/B R2 import rows; C R1 table | Correct. Inherit A/B's existing boundary gate. No new module, dependency, external call or subprocess is justified. | Y |
| X-019: C invents approved sink guidance under design Q2. | A R1 strength 13/weakness C8; B R1 weakness 10; A/B R2 | Correct, already conceded. Q2 is retry arguments. Exit-only is a proposed FU-4 default with monitor caveats, not an answer already given. | Y |
| Seven-day completeness lacks a gap-free coverage oracle. | C R1 concession 5; A/B R2 W12 critiques | Correct. Oldest timestamp cannot prove continuity or detect lost cycles. Defer the caller and do not claim `slo_complete=true` without a separate coverage contract. | Y |
| C E7 treats skipping corruption as proof of uninterrupted real failures. | C R1 concession 7; A R2 N1; B R2 E4 | Correct limitation. Rule counts valid observed outcomes, not every attempted cycle. A lost clearing line can create a false historical interpretation despite exact filtered calculation. Diagnose damage; never search inside glued records to manufacture JSON. This also limits A/B. | Y |
| C A14 promises identical whole reports from identical logs despite changing time/store. | C R1 concession 7; A/B pure-reducer arguments | Correct. Freeze `now`, store and report dependencies for whole-report comparisons. Reader/reducer stability follows a fixed captured stream; repeated polling must not persist/increment a counter. | Y |
| C-021/X-005: W14 should be later work triggered by host facts, not an ambiguous live-test delivery class. | Comparison; A/B scope advocacy | Accept A/B's narrower class: later, triggered by captured host facts. C's evidence requirement is compatible; no filesystem policy ships here. | Y |
| C-030: text output says all fields but has no stable form. | Comparison; A/B minimal-text proposals | Accept a minimal count/alert summary with evidence error/limit code. JSON remains structured. Test semantics and no raw log text, not printouts for deferred SLO fields. | Y |

## Updated assessment

**A:** Best structural base after concessions, not a correct untouched specification. Retain ownership, one total budget, reason-table pin and nested report. Original neutral-blind fetch trigger, dry-run counting, widened bad set, fail-loud unknown exit, uncapped count and shadowed call all needed repair. Its new rotation proof is common-case reasoning, not a concurrency guarantee: N3 covers growth after sizing. B's duration-qualified age timing is better than A's “within seconds.”

**B:** Best scope/change-order guidance and instance-method wiring; useful stderr-only inventory. Current-first/total-budget concessions fix the main capture defect. W6 underdelivery, loose types, reason echo and missing completeness are now conceded. Keep its existing-test-file preference. Reject the remaining claims that same-directory access makes isolated audit errors negligible, every invisible cycle eventually stales age, or a byte budget removes every identity race.

**C:** Best acceptance/input-boundary source, not the best unchanged implementation contract. Retain literal 3–7, strict types, dry-run exclusion, capped observed count, mixed cron evidence, W6 expectations and hostile-input cases. Concede stop resets, age redefinition, null decisions, blanket limited-window failure, W12 delivery, missing seam/caps and excessive test-file obligations. Remaining disagreements: actual audit read error should be attention-worthy for an exit-only monitor; one identity check is justified without retries.

**Merge proposal:** A's ownership/result/nested-report structure, B's method wiring/scoped delivery, C's eligibility/diagnostic/matrix/W6 acceptance. Advocate agreement is not owner authorization.

## New evidence

Evidence identifiers name absolute source paths. Source reads were at most 80 lines each; the schedules and fault injections below are acceptance proposals, not executed results.

- D1: `/home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/audit.py` — reason table, `AuditLog`, `_encode`, `cycle_line`, `stderr_fallback`.
- D2: `/home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/cycle.py` — `run`, `_locked_body`, `_commit_store`, `_cycle_reason`, `_conclude`, `_read_store_doc`, `status_report`.
- D3: `/home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/cli.py` — `_config_exit`, `once_command`, `status_command`.
- D4: `/home/coder/workspaces/worktrees/IronClaude/issue-816/docs/designs/issue-watcher-setup.md` — Alerting, literal exits 3–7 and stopped-workspace warning.
- D5: `/home/coder/workspaces/worktrees/IronClaude/issue-816/docs/designs/issue-watcher.md` — status/rotation/SLO contracts, follow-ups and Q2.

### N1. Transition invariants expose more regressions than isolated exit examples

D1 distinguishes completed-good and three zero-exit stops; D2 appends one resolved cycle outcome after decisions. Sequences below are oldest to newest, normal typed live cycle records, with fresh age/fixed time unless stated otherwise.

| Input/boundary | Exact proposed acceptance result |
|---|---|
| Each of 3,4,5,6,7 repeated three times; mixed 3,5,7 | Prefix counts 1,2,3; only third alerts; exit 1 despite healthy age. Multiple decisions in one cycle do not multiply failures. |
| 3,4, `0/cycle_complete`,5 | Count 1, alert false, threshold decision complete because clearing record is captured. |
| 3,4,5 followed by each planned-stop zero reason | Count stays 3, alert true; stop cannot certify recovery. |
| 3,75,4,75,5; or 3,1,4,2,5 | Count 3, alert true under literal-set default; 75/1/2 neither increment nor clear. |
| Three recorded exit-2 cycles only | Count 0/no observed alert; independent age rule. This is an explicit limitation and owner question. |
| Only stderr crash exit-1 fallbacks | No W8 input created; eventually stale age exits 1. Do not synthesize normal cycle records from cron text. |
| 3,4, dry-run good,5; dry-run bads between live bads | Same live result as deleting dry-run lines: test false-clear and false-raise directions. |
| Boolean/string exit; missing/string/null `dry_run`; non-cycle object | Ineligible; never treat true as integer exit 1 or string false as live. Diagnose malformed fields without echoing them. |
| Exit 99 between failures; typed exit 3 with unknown reason | 99 neutral/diagnosed; 3 still bad. Unknown zero reason cannot certify recovery. Reasons do not override nonzero exit classification or leak text. |
| Timestamps reversed/repeated or clock jump | Same result for same append sequence, no timestamp sorting. |
| Repeat identical capture; append fourth bad | Polling changes nothing; count capped at 3. No invented time-window expiry or stored counter. |

New algebraic acceptance rule: inserting neutral outcomes or excluded dry-run lines must leave live count/alert unchanged. This catches classes of bugs a finite exit list misses. Also derive classification coverage from every reason-table exit value so a new writer exit requires an explicit decision; include entry exit 7.

### N2. Decision completeness is not retention completeness

Use boolean observed-alert and a decision flag, without null alternatives. Capturing a clearing line or three observed bad lines decides the threshold. Fully consuming short retained history establishes its short *observed* count, not that no older rotated-away failure existed. Spending the byte budget does not prove recovery or full retained coverage.

Pair identical two-bad visible records with: all available history consumed; a sliced prefix; and a source read error. Counts can be equal lower bounds, but coverage/error diagnoses must differ. A neutral-only bounded tail with zero observed bads is not equivalent to captured `cycle_complete`. Missing/empty input is age-only, not store exit 6; freeze all other inputs for the intentionally equivalent missing/empty report.

Retain the neutral-flood fixture: current 3,75,75; rotation 1 ends 4,5. If both captures fit, count 3. If older records are hidden by the budget, diagnose undecidable coverage, never assert that three physical cycle records suffice. No claimed byte budget guarantees three eligible outcomes.

### N3. New counterexample to A N3/B's adopted budget-only race proof

D1 checks writer size at rotation; the reader takes no lock. A reader can be paused after sizing/capturing a small current file while the writer grows it past rotation size. “At least 5 MiB when it rotates” does not imply “at least 5 MiB when the reader sampled it.”

Deterministic schedule: capture a current file smaller than the total budget ending in two bad cycles; pause with budget remaining. Writer appends a clearing cycle, enough subsequent records to push that clear outside the eventual byte tail, and two new bad cycles. A subsequent locked conclusion rotates the grown file. Resume the reader's rotation-1 open: both handles identify the same inode despite budget < rotation size. Without checking identity, old captured pair and new tail pair can concatenate as four apparent failures although the real latest run is two.

This is a scheduler-controlled regression fixture, not a claim of common occurrence. Budget limits reader bytes, not writer progress during descheduling. Keep current-first, open-handle sizing and total budget plus one `(st_dev, st_ino)` comparison. Do not merge aliased captures as independent generations: retain one bounded capture and mark unresolved coverage. No automatic reopen/poll loop is needed. Lock-free does not promise a transactional snapshot.

### N4. New stamp-before-audit evidence weakens the age-fallback defence

D2 `_locked_body` calls `_commit` before `_conclude`. `_commit_store` stamps/saves a successful live completion. Only afterwards does `_conclude` rotate/append; an audit `OSError` is diverted to stderr without undoing the stamp or changing the resolved cycle result.

Repeated successful cycles with audit-only append/rotation failures can therefore keep age fresh indefinitely while audit evidence stops advancing. Same-directory mode 0600 does not couple per-file access. An old recorded three-bad streak may also remain uncleared although actual cycles recovered. “All invisible cycles eventually stale the stamp” and “fresh age implies audit coverage is fine” are false as blanket claims.

Acceptance: inject audit-only `PermissionError` after a successful store save, then separately inject audit read failure while store remains readable/fresh. Require intact store fields, closed evidence error, no traceback and explicit exit policy. My preferred actual-read-error exit is 1 with `healthy=true`, alert false unless visible records prove three failures: “cannot check” is not “three failed.” Store failure retains exit 6 before audit processing because D2 reads store first and D3 catches `StoreError`.

### N5. New total-budget boundary: charge the look-behind byte

A N8/B E6 correctly preserve a valid first record when the tail begins just after newline. But the suggested extra look-behind is a physical read: full budget plus one byte violates the total. Reserve it from that budget or include it in the same bounded slice; count actual returned bytes across both handles.

Test exact newline alignment, mid-record alignment, no remaining bytes for rotation 1, a multi-MiB line and final valid-looking JSON without newline. Count opens as well: at most two successful source handles, no retry loop. Never iterate a whole file to locate the last three outcomes.

For torn input, count newline-terminated malformed/glued records as damage; do not resynchronize by searching for a JSON opener. Skip an unterminated final fragment, but do not call it certainly permanent corruption or certainly an in-flight append. A fragment occupying both slice boundaries must not be counted twice as two physical lines. Never buffer beyond the cap. Contain B's deep-nesting failure; D2's existing store parser explicitly catches `RecursionError`, an in-tree precedent rather than a new dependency.

### N6. Stderr-only cases have different freshness consequences

D3 crash exit 1 and config-load exit 2 have no normal audit append. D2 forces unwritable-state-dir cycles to stderr and diverts rotation/append failures there. A killed process can leave decisions but no cycle line; decisions are not completion outcomes. D1 fallback lacks `dry_run`/`cycle_id`, so do not insert it into normal W8 eligibility.

Crashes, early config failures, failed stamping and interruptions eventually stale age; the successful-stamp/audit-only failure in N4 need not. W6 must inspect mixed cron separately against expectations; valid JSON and a recognized reason do not establish success. Recorded exit 6 counts bad, but synthetic unwritable-state-dir input does not prove the real forced-stderr branch recorded it. This distinction repairs C E26's test interpretation.

### N7. New FR-021 and precise age-boundary acceptance

D1 constructor only assigns paths. Test that the read path calls no append, rotation, store save, lock acquisition, subprocess or remote client. Missing audit stays absent; names/sizes/mtimes remain unchanged; status completes while a separate cycle holds the lock. Do not assert unchanged access time: reading can update that metadata. Never create a marker/counter or merge caller-provided repositories into one streak.

D2 converts elapsed age to integer before comparing with 900. Positive elapsed 900.9 seconds still reports 900 and stays healthy; 901 does not. This is further evidence against exact third-tick promises. Freeze time and test 899,900,900.9,901 seconds, null completion, and fresh age with observed alert. Preserve current rounding; changing it is unrelated scope. B's duration-qualified premise is preferable to A's “within seconds,” but neither substitutes for threshold tests.

## Revised superiority table

These judgments supersede my Round 1 table and resolve earlier disagreements. Confidence concerns comparative merit, not owner authorization; no score is 100.

| Point | Superior | Confidence % | Evidence |
|---|---|---|---|
| C-001/S-001/S-002 Reader/seam | Hybrid A+B+C | 95 | A ownership/result/reducers, B instance wiring, C evidence contract; C's missing seam conceded. |
| C-002/X-020 Placement | B | 98 | D2 parameter shadows module; A conceded sketch bug. |
| C-003/X-008 Budget | A | 94 | Single 256 KiB total; N5 charges boundary reads too. |
| C-004 Tolerance | Hybrid C+A+B | 96 | C typed/hostile cases, A skips/cut points, B nesting exception; N1/N5. |
| C-005/X-002/X-016 Planned stops | Hybrid A+B | 99 | C reset rule conceded; only completed-good clears. |
| C-006/X-001 Exits 1/2 | C default, hybrid owner question | 96 | D4 literal 3–7; opponents now agree; recorded exit 2 stays explicit choice. |
| C-007/X-011 Unknown exit | Hybrid C+A+B | 94 | Ignore/diagnose, never invent recovery; table-derived pin. |
| C-008/X-003 Dry-run | Hybrid B+C | 99 | Exclude both ways; A conceded; insertion invariant N1. |
| C-009 Classification gate | Hybrid A+C+B | 96 | A all-exits pin, C type oracle, B editable policy constant. |
| C-010 History acquisition | Hybrid A+B+C | 94 | Current-first/total budget, no physical-cycle-count trigger; N2. |
| C-011/X-017 Completeness | Hybrid A+C | 92 | Boolean observed-alert/decision flag; C diagnoses distinct coverage limits; null alternatives removed. |
| C-012/X-013 Rotation race | Hybrid C+A | 88 | A order/open-handle sizing/budget plus C identity check; N3 counterexample; no retries. |
| C-013/X-009 JSON | A | 94 | Existing report structured; one nested extension, no deferred SLO fields; B conceded. |
| C-014/X-007/X-018 `healthy` | Hybrid A+B | 99 | D2 age-only field; C redefinition conceded. |
| C-015 Exit/precedence | Hybrid A+B+C | 89 | Config 2/store 6 preserved; narrow C limited-window failure to proposed I/O-error condition. |
| C-016/X-006 Actual unreadable audit | C policy with A/B age compatibility | 80 | N4 breaks age-coupling defence; error means cannot check, not bad streak; owner question remains. |
| C-017 Missing/None | Hybrid A+C | 91 | No None read/no creation; age-only exit and false observed-alert with missing diagnosis. |
| C-018 Sink caveats | C | 98 | D4 stopped-workspace warning, external deduplication. |
| C-020/X-004 W12 timing | Hybrid A+B | 98 | Defer caller; only shape compatibility now; C expansion conceded. |
| C-021/X-005 W14 class | Hybrid A+B | 91 | Later host-facts trigger, no policy code here. |
| C-022 W15 split | B | 97 | Immediate W8 docs, later live-evidence rewrite. |
| C-023/X-012 W6 | Hybrid C+A | 97 | C expectation/coverage verdict, A pure reducer; B concedes wording alone underdelivers. |
| C-025/S-005 Test organization | Hybrid C+A+B | 96 | C matrix/regressions, A measured-byte/cut tests, B existing files where sufficient. |
| C-027 Count/state | C | 97 | Reconstructed cap 3; opponents now agree; no polling mutation. |
| C-028 Input/output hygiene | Hybrid C+A | 97 | Fixed codes/reasons; no raw echo; hostile/glued/deep cases. |
| C-029 Import boundary | Hybrid A+B | 97 | Existing stdlib-only gate; C omission conceded. |
| C-030 Text | Hybrid A+C | 88 | Minimal count/alert/evidence summary, not deferred SLO printouts. |
| S-004 Matrix | C, corrected | 98 | Keep E1–E26 coverage, remove conflicting oracles, label synthetic stderr-only cases. |
| S-006 Delivery discipline | B | 97 | Explicit no-build list/green-step order. |
| S-009 Documentation | Hybrid B+C+A | 94 | Read-set, age/streak, scope and owner-approval wording corrected together. |
| X-010 Cron format | C | 99 | Reduced fallback JSON amid console text; A conceded. |
| X-019 Q2 | A | 99 | D5 retry question; C attribution conceded. |
| X-024 Exact-field regression | C | 99 | A/B explicitly concede deliberate exact-key/full-value update; no claim of test execution here. |
| A-006 Three eligible cycles always fit | Hybrid C+A | 98 | Reject guarantee; measured bytes/coverage diagnostics, neutral floods N2. |
| A-007/A-009 Captured ordering/snapshot | Hybrid C+A | 91 | Append sequence, not timestamps or transactional snapshot; N3 identity limit. |
| A-014/FR-021 Read-only | Hybrid A+B+C | 98 | N7 forbidden calls, no creation, unchanged names/sizes/mtimes, lock-holder coexistence. |
| A-017/X-022 Premise/age | Hybrid B+C | 95 | B challenges premise; N7 actual integer-age boundary; no exact lead promised. |
| New stamp-before-audit limit | C rebuttal, hybrid acceptance | 93 | D2 successful save precedes D1 append; N4/N6 refute blanket stale-age fallback. |
| New look-behind accounting | Hybrid A+C | 96 | A alignment fix plus N5 physical-byte budget; no budget+1 implementation. |

## Agreement list

- AGREE C-001/S-001/S-002 -> hybrid A+B+C (one owner/result, pure reducers, evidence contract).
- AGREE C-002/X-020 -> B (instance method avoids shadowing).
- AGREE C-003/X-008 -> A (one total budget including look-behind).
- AGREE C-004 -> hybrid C+A+B (strict types, counted damage, nesting containment).
- AGREE C-005/X-002/X-016 -> hybrid A+B (planned stops neutral).
- AGREE C-006/X-001 -> hybrid C+A+B (3–7 default, exit-2 owner question, editable policy).
- AGREE C-007/X-011/C-009 -> hybrid C+A+B (ignore/diagnose unknown, table-derived pin).
- AGREE C-008/X-003 -> hybrid B+C (dry-run exclusion both ways; owner question retained).
- AGREE C-010 -> hybrid A+B+C (current-first/total budget, no physical-count trigger).
- AGREE C-011/X-017 -> hybrid A+C (boolean decision, diagnostic evidence, single-valued expectations).
- AGREE C-012 partial -> hybrid A+C (current-first/open-handle sizing; remove retries, retain identity check).
- AGREE C-013/X-009 -> A (nested extension).
- AGREE C-014/X-007/X-018 -> hybrid A+B (age-only `healthy`).
- AGREE C-015 partial -> hybrid A+B+C (store/config precedence, no ordinary-limit unhealthy exit).
- AGREE C-017 -> hybrid A+C (missing is not store failure, no creation, age-only default).
- AGREE C-018 -> C (delivery caveats, now accepted by opponents).
- AGREE C-020/X-004 -> hybrid A+B (W12 deferred).
- AGREE C-021/X-005 -> hybrid A+B (host-facts trigger).
- AGREE C-022/S-006 -> B (W15 split, no-build list, small ordered changes).
- AGREE C-023/X-012 -> hybrid C+A (expectation-driven checker/pure reducer).
- AGREE C-025/S-005 -> hybrid C+A+B (coverage retained, minimal file/API footprint).
- AGREE C-027 -> C (capped observed count; opponents now agree).
- AGREE C-028 -> hybrid C+A (closed diagnostics, hostile-input tests).
- AGREE C-029 -> hybrid A+B (import boundary).
- AGREE C-030 -> hybrid A+C (small stable text summary).
- AGREE S-004 -> C, corrected (matrix retained, contradictions fixed).
- AGREE S-009 -> hybrid B+C+A (read-set/scope/owner-decision documentation together).
- AGREE X-010 -> C (mixed cron framing).
- AGREE X-019 -> A (Q2 not sink approval).
- AGREE X-024 -> C (exact-field regression deliberately updated).
- AGREE A-006 -> hybrid C+A (no guaranteed three eligible records within budget).
- AGREE A-007/A-009 -> hybrid C+A (captured append sequence, qualified snapshot claim).
- AGREE A-014/FR-021 -> hybrid A+B+C (read-only, lock-free, no created state).
- AGREE A-017/X-022 -> hybrid B+C (existing age alarm; exact-tick certainty rejected).
- Remaining disagreements: actual read-error exit default and the claim that budget alone eliminates identity races. N3/N4 supply new counter-evidence; neither policy is treated as settled owner approval.

No tests were run and no production files were edited. Only this requested rebuttal file was written. Concurrency/fault-injection fixtures remain proposed acceptance checks, not claimed runtime results.
