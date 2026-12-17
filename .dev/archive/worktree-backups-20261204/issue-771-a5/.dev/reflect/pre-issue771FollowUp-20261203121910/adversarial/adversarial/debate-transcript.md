# Adversarial Debate Transcript

## Metadata

- Depth: standard (rounds 1, 2 and the invariant probe; round 3 only if not converged)
- Advocates: 2 (V1 = reviewer 1 card, opus; V2 = reviewer 2 card, haiku)
- Convergence threshold: 0.80
- Focus areas: correctness, coverage, deviation-classification
- Rounds recorded so far: 1 (round 2 and later sections are appended below as they run)

## Round 1: Advocate Statements

### Variant 1 Advocate (opus:analyzer)

position_summary: N1, N2, N3 and N4 are real and Blocking; N4 and N1 are the most valuable items and V2 misses them. After checking the code, V1 graded two points too low: the existing tests the change breaks (C-005) and the "every push by LL-PUSH-BRANCH" bullet (C-006) are both Blocking. On `..` V1 holds that it is not Blocking.

Steelman of V2: the plan's own acceptance commands cannot pass as written. Task 1 makes `--branch` mandatory for full-submit, yet tests/hooks/test_launch_level_guard_worker.py:385 runs `pending --level full-submit` with no branch and :395 asserts `bound == level`. Task 3's command `uv run pytest tests/hooks` (plan :62) runs that test and no task migrates it. V2 also reads plan line 59 correctly as a promise that mechanism 55(b) cannot keep.

Contested points:
- C-005 / X-002 -> Blocking (Missing), merging N5 and QA-1's second half. Plan line 55(d) lists the pins to edit as if complete; missing are the worker test (:369-395) and the policy-grid oracle (test_launch_level_guard.py:783 binds FS to the bare word; PUSH_OK at :2243 expects FS allowed for the four rows :2306-2309, which Task 3 denies).
- C-006 / X-003 -> Blocking (Decision). 55(b) adds PUSHBR only inside the canonical regex (launch-level-guard.sh:739-743); other push forms get PUSHFORM (:745); the class loop (:809) checks PROTECTED before PUSH and PUSHFORM. So with a bare-word record `git push origin main` is still LL-PROTECTED and plain `git push` still LL-PUSH-FORM (oracle rows :2244-2245, plan line 58). Line 59 is a false acceptance check; `git push origin HEAD` (:2317) hits PUSHFORM at :743. Fix: require every push denied and LL-PUSH-BRANCH only for canonical pushes that would otherwise be allowed.
- C-007 / X-001 -> Medium (neither Note nor Blocking). Line 22's rule accepts `issue..9`, Task 1 acceptance (line 34) refuses it: a real inconsistency inside Task 1, so more than form. But no decision, behaviour or safety boundary rests on it: the only writer refuses `..`; git rejects `..` in ref names; a forged record needs write access to the store, which the guard treats as tampering (:784). Fix: add "no `..`" to the shared rule.

V1-unique: U-001 (N4) Blocking (Decision): the subcommand table runs only for command-position git words (:715-716), `add` and `rebase` are no-ops there (:727), only commit/push/merge also get the whole-text scan (:601-607), so `find ... -exec git add -f` bypasses a table-only check. U-002 (N1) Blocking (Missing): tests read message texts from design section 9 (test file :36, :89-99, :891-903); `test_design_table_holds_all_eighteen_ids` (:1715) pins the id count; Task 4 adds the ids but does not precede Task 3. U-003 Medium (owner decision). U-004 Medium. U-005 N8 Medium, N10 Note.
V2-unique: U-008 Blocking (Missing) merged into C-005. U-006 Medium. U-007 Medium or Note.
C-001 merges into N2 (wider evidence). C-002 should be Blocking (Safety): ignored files such as `.env` can hold secrets.

Concessions: N5 graded too low and split one failure over two findings; N3 should be Safety; V1 missed the worker test and the missing older-guard compatibility test; V1 did not run git or tests.

Shared assumptions: A-001 QUALIFY (the two-line record works because older guards degrade it to worktree, but it depends on every reader rejecting extra content, hence N7 and N10). A-002 QUALIFY (binding only the destination is acceptable but should be stated as the limit: `git push origin <any-sha>:<recorded>` passes; oracle row :2306 relies on that form). A-003 REJECT ("edit src/, tests/ and docs/ only", plan line 23, contradicts the plugin-copy identity tests :4753-4758; the scope rule must name plugins/superclaude/hooks/scripts/).

### Variant 2 Advocate (haiku:qa)

position_summary: V2 identifies contradictions that change named acceptance checks, not merely wording. Keep Blocking for the worker-test migration, the branch-validation inconsistency and the impossible branchless-push diagnostic; take in V1's stronger findings on detection coverage and task ordering.

Steelman of V1: V1 rightly separates denying an action from choosing its diagnostic, and ordinary fixture maintenance from missing implementation work; its strongest contribution is showing a locally correct change can still fail the required suite or miss forced staging outside command position. Its weakness is treating explicit, contradictory acceptance requirements as cosmetic.

Contested points:
- C-005: Blocking (Missing) for the worker migration (W:369-395; plan :30 requires rejection, plan :62 requires the suite to pass; keep that integration scenario with a branch and a two-line assertion); Medium for the routine fixture update (T:783, T:2303-2310).
- C-006: Blocking (Decision) (plan :59 vs guard :739-745 and :809-819; narrow the requirement and specify precedence).
- C-007: Blocking (Decision) (plan :22 permits `issue..9`, :34 requires rejection, :43 and :55 reuse the shared rule; correcting it changes required writer and reader validation).
- X-001: Blocking (Decision), same conflict; V1's Note understates it.
- X-002: Blocking (Missing) for the worker test, Medium for the oracle fixture; different migrations.
- X-003: Blocking (Decision) for the acceptance bullet; V2 should drop the inconsistent MEDIUM label rather than abandon the finding.

V1-unique: U-001 Blocking (Safety) (G:715 skips non-command-position git; G:602-607 scans other verbs globally). U-002 Blocking (Missing) (T:89-99 and T:891-903 derive messages from the design; plan :70 defers that update beyond :62's required pass). U-003 Medium (L:17 protects only three destinations; document, do not expand scope). U-004 Medium (I:182-184 rejects the new record; state the paired-hook installation requirement). U-005 Medium for stale text at orca_worktree.py:1648-1649, Note for the format restatement. V2-unique: U-006 Medium (guard :266-272 gives the behaviour worth pinning). U-007 Note. U-008 Blocking (Missing), merged into C-005 without double counting.

Concessions: V2 missed U-001 and U-002, overstated U-007 and mislabelled QA-2; its abbreviated-option claim rests on supplied scratch evidence.

Shared assumptions: A-001 QUALIFY (coherent, not uniquely necessary). A-002 ACCEPT (the requirement binds the destination branch, not local ref identity; plan :58 permits differing source and destination names). A-003 REJECT (plan :23 excludes plugin copies, yet T:4753-4755 requires equality; explicitly authorize generated mirrors).

## Points of agreement after round 1

Agreed (both advocates, same grade): C-001 + C-002 (plugin mirror; abbreviated --force; V1 moves C-002 to Safety), C-003, C-004, C-006, C-008..C-014, U-001..U-008 (grades as above), A-001 QUALIFY, A-003 REJECT, A-002 QUALIFY/ACCEPT (compatible: state the limit).
Open: C-007 / X-001 (the `..` inconsistency: V1 Medium, V2 Blocking); C-005 / X-002 split of the oracle-fixture part (V1 Blocking merged, V2 Medium for the fixture); X-003 label (resolved: the bullet is Blocking).

## Round 2: Rebuttals

### Variant 1 Advocate (opus:analyzer), rebuttal

1. C-007 / X-001: final grade Medium (position held, wording corrected). git check-ref-format forbids `..` anywhere in a ref name, so no real branch `issue..9` exists. The launch path reads the branch with symbolic-ref from a real worktree (plan :30) and the coordinator passes the handoff's branch (plan :70); handoff.py:170 checks only text of at most 255 characters, but the field names a real branch git already accepted. Correction: the plan's own writer could write `..` if the implementer follows line 30 ("validated by the branch rule of the Constraints") instead of the acceptance check on line 34; the conflict is inside Task 1 and the acceptance check already settles it. Under the rubric Blocking needs a decision, behaviour or acceptance check that depends on the correction; Tasks 2 and 3 have no `..` acceptance case (plan :46, :58-61). A forged record needs write access to the store, which the guard treats as tampering (launch-level-guard.sh:784). Medium, not Note.
2. C-005 / X-002: split accepted. Worker test (test_launch_level_guard_worker.py:369-395): Blocking (Missing). Grid oracle (test_launch_level_guard.py:783, :2303-2310): Medium (mechanical fix: bind FS with a branch named `feature`). N5 stays Medium for the class-loop placement instruction (without it `git push origin HEAD`, :2317, changes from LL-PUSH-FORM to LL-PUSH-BRANCH, because line 743 adds PUSHFORM inside the canonical branch).
3. N9 rises from Note to Medium; the 200 versus 255 character cap stays a Note (fails closed at H7). A-003: adopt V2's fix: plan line 23 should say outright that the mirror copies under plugins/superclaude/hooks/scripts/ are allowed. U-001: accept V2's Safety label over Decision (same harm as C-002).
Not checked: git check-ref-format was not run; the claim rests on git's documented ref-name rules.

### Variant 2 Advocate (haiku:qa), rebuttal

C-007 / X-001: retain Blocking (Decision), not Safety. V1 correctly limits the security consequence, but overlooks the direct `pending` interface: plan line 30 gives `pending --level full-submit --branch ...` its own validation against line 22's rule, with no symbolic-ref lookup or proof the branch exists; following that literally permits `issue..9`, and the planned readers (plan lines 43, 55) accept the same shared rule. Line 34 explicitly requires that writer to reject it. V1's four arguments: (1) git forbidding `..` is correct but does not constrain arbitrary `pending --branch` input; (2) the manual launch obtains a real branch but handoff.py:141-147,167-176 checks only bounded printable text; (3) Tasks 2 and 3 lack `..` cases but Task 1 already has a named rejection check conflicting with its implementation instruction; (4) launch-level-guard.sh:781-784 detects store tampering and does not stop the designated writer publishing insufficiently validated input. Strongest remaining argument: correcting the shared rule changes expressly required writer validation and reconciles a named acceptance check, the stated Blocking rubric. Concession: no demonstrated off-branch publication or safety breach follows. No other disagreement remains.

## Round 2.5: Invariant probe

See invariant-probe.md (12 findings; 2 HIGH UNADDRESSED: INV-001, INV-002; accepted as named residual limits because source.md:12 puts a wider staged-path allowlist out of scope).

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|---|---|---|---|
| S-001 | V1 | 60% | Status of first-pass findings aids the consumer |
| S-002 | V1 | 70% | Grade-only labels; V2's category column misuses the post-execution taxonomy and one row disagrees with its grade |
| C-001 | V1 | 90% | N2 wider: identity hook copy, executable bit, tests/cli |
| C-002 | V2 | 85% | Safety grade (V1 conceded) |
| C-003 | V1 | 95% | N4 verified at launch-level-guard.sh:715, :601-607, :727; V2 conceded |
| C-004 | V1 | 95% | N1 verified; V2 conceded |
| C-005 | V2 | 85% | Worker test Blocking, grid oracle Medium (V1 conceded the split) |
| C-006 | V2 | 90% | Plan line 59 false as written (V1 conceded); V1 adds class-loop placement |
| C-007 | V2 | 55% | Ruling by the rubric text (see Convergence); V1 holds Medium |
| C-008 | V2 | 80% | Compatibility test; probe INV-009 adds the identity hook to it |
| C-009 | V1 | 80% | Older identity hook availability break (INV-009) |
| C-010 | V1 | 80% | Residual limit; INV-010 adds that L2 gives no backstop |
| C-011 | V2 | 70% | Traceability only: Note |
| C-012 | V1 | 85% | More one-word-record statements |
| C-013 | V1 | 75% | Record format: Note, with INV-006 and INV-007 raising the bound and shared fixtures to Medium |
| C-014 | V1 | 85% | LIMIT shared; INV-008 confirms |
| C-015 | V1 | 65% | Identity telemetry only |
| X-001 | V2 | 55% | See C-007 |
| X-002 | V2 | 85% | Split accepted by both |
| X-003 | V2 | 90% | The bullet is Blocking (Decision); drop the MEDIUM label |
| U-001 | V1 | 95% | Blocking (Safety) |
| U-002 | V1 | 95% | Blocking (Missing) |
| U-003 | V1 | 85% | Medium (named limit) |
| U-004 | V1 | 85% | Medium |
| U-005 | V1 | 75% | Medium / Note |
| U-006 | V2 | 85% | Medium |
| U-007 | V2 | 75% | Note |
| U-008 | V2 | 90% | Blocking (Missing), merged into C-005 |
| A-001 | both | 85% | QUALIFY: reader-rejection dependence (INV-007) |
| A-002 | both | 80% | QUALIFY/ACCEPT: state destination-only limit, plus namespace (INV-005) |
| A-003 | both | 95% | REJECT: scope rule must allow the plugins mirror copies |

## Convergence Assessment

- Points resolved: 29 of 31 (C-007 and X-001 are the one open grade, counted as two points); alignment 0.94; threshold 0.80.
- Taxonomy coverage: L1 (S-001, S-002), L2 (C-001..C-014), L3 (C-005, C-006, X-001..X-003, INV findings): all covered.
- Invariant gate: 2 HIGH UNADDRESSED (INV-001, INV-002): convergence BLOCKED_BY_INVARIANTS by the strict gate. Disposition: accepted as named residual limits (source.md:12 puts a wider staged-path allowlist out of scope); they remain in `unaddressed_invariants`. This is a recorded acceptance of risk by the orchestrator, to be shown to the owner, not a resolution.
- C-007 / X-001: the advocates did not agree (V1 Medium, V2 Blocking (Decision)). Ruling by the blocking rubric: correcting plan line 22 changes the required validation in Tasks 1, 2 and 3 and reconciles a named acceptance check (plan line 34), which the rubric lists as Decision; no safety breach follows (both advocates agree). Final grade: Blocking (Decision), lowest confidence in the matrix (55%).
- Status: CONVERGED (0.94) with BLOCKED_BY_INVARIANTS accepted as above; unresolved_conflicts: 1.
