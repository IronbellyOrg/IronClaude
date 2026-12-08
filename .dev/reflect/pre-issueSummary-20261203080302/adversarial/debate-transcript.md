# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2, plus Round 2.5 (invariant probe). Round 3 was skipped because depth is standard.
- Convergence achieved: 100% (19 of 19 diff points agreed; C-001 by a 2-of-3 majority)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3. Each was a read-only agent (Read, Grep, Glob). Round 2 used a fresh agent per variant, and each read the Round 1 transcript file.
- Taxonomy coverage: L1, L2 and L3 all have points.
- Invariant gate: 0 HIGH UNADDRESSED (see invariant-probe.md); no block.
- Status: CONVERGED

## Orchestrator rulings during the debate
- The governing grading text: the caller's contract governs. A false stated reason is Blocking only if correcting it changes a quoted number, decision, required behaviour or acceptance check the plan rests on. Variant 2 raised a reviewer-protocol limb in Round 2 ("a false stated reason is Blocking"); it is not part of the caller's contract and is not applied.
- M1 accounting: all three advocates settled M1 as OPEN. X-002 is therefore counted once, as M1, and not again as a new finding.


Debate: /sc:adversarial Mode A, depth standard, focus correctness, coverage, deviation-classification.
Variants: V1 = reviewer-1 (analyzer, sonnet, 0.77); V2 = reviewer-2 (qa, haiku, 0.79, identity unverified); V3 = reviewer-3 (refactorer, opus, 0.84).
Diff points: see diff-analysis.md in this folder.

## Orchestrator tally after Round 1

| Point | V1 | V2 | V3 | Round 1 state |
|---|---|---|---|---|
| X-001 (M2) | M2 resolved, Medium | M2 resolved, Medium (V2 withdrew its Blocking F1) | M2 resolved, Medium | agreed: Medium |
| X-002 (judgment inline, V3-F1) | Blocking (a); M1 "partly resolved" | Blocking (b); M1 "open on test reach" | Blocking (b), held at about 65 percent | agreed Blocking; M1 status and reason (a)/(b) still open |
| X-003 (evidence overwrite, V3-F2) | Medium | Medium | Medium (V3 withdrew Blocking) | agreed: Medium |
| X-004 (failure-path evidence, V2-F2) | Medium | Blocking (b) | Blocking (a) (V3 conceded) | majority Blocking; V1 dissents |
| C-001 (case fold untested) | Medium | Note | Medium | majority Medium |
| C-002 (exported overrides break default tests) | Medium | Medium | Medium (or Note) | agreed: Medium |
| C-003 (failure-text test not listed) | Note (boundary Medium) | Medium | Note | majority Note |
| C-004 (`timeout` wrapper rejected) | Medium (Blocking arguable under source.md:31) | Medium | Medium | agreed Medium; Blocking reading open |
| C-005 (no rerun attempt bound) | Note | Note | Medium | majority Note |
| C-006 ("same arguments" wording) | Note | Note | Note | agreed: Note |
| C-007 (Task 3 size) | Note | Refuted | Refuted | majority Refuted |
| C-008 (results row reading) | Note | Note | Note | agreed: Note |
| C-009 (BudgetStop messages) | Note | Note | Note | agreed: Note |
| A-001 (model passes the Bash timeout) | QUALIFY, Note | QUALIFY, Medium | QUALIFY, Medium at most | agreed QUALIFY; grade Note vs Medium open |
| A-002 (clock comparability) | ACCEPT | ACCEPT | ACCEPT | agreed |
| M3, M4, M5, M6 | resolved | resolved (M6 with Notes) | resolved | agreed |

---

## Variant 1 Advocate (reviewer-1, analyzer, sonnet)

### Position summary
Variant 1 is right on the earlier blockers M2 to M6 and on the grading of the 540 s decision. It missed two real defects: the unreachable judgment (X-002) and the `timeout` wrapper (C-004). I concede those, revise M1 to partly resolved, and keep my other findings. Variant 2's X-001 Blocking claim fails its own test, and its X-004 is overgraded. Variant 3's X-003 is overgraded.

### Steelman
Variant 2: plan:60 says 540 is "longer than 300 s plus the worker lag plus the 120 s margin" and also says the lag can reach "about 231 s"; the sum is 651 s, so the stated reason is false. Variant 2 is also right that with a failing delivery assertion, C5's notes never receive the busy-window evidence (X-004).
Variant 3: found the most defects the others missed: the judgment inline in a paid-only test (X-002), the `timeout` wrapper (C-004), shared evidence folder on rerun (X-003), the failure-text test with no home (C-003). Its X-001 treatment is the best: correct the reasoning, keep 540.

### Positions
- X-001 | M2 resolved; Medium reasoning defect. The worker starts at d after the sleep; the next */5 tick falls U in [0,300) after the ask (net.py:18); `delivered_at` is the relay pass start (commands.py:52, store.py:197). Condition d + U + automation delay + 120 < 540 always holds for d up to about 100 s; holds for 63 percent of tick phases at d = 231. The printed line comes after the sleep returns, so delivery is about S - d plus reaction; the Bash tool allows at most 600 s; raising S past about 560 gains under 20 s and eats DELIVERY_LIMIT_S (test_terminal_asks_real.py:122-127). source.md:36 says "(about 540 s)". The 600000 ms timeout and the shared needle are in plan:60. Concedes the "lag over about 100 s" threshold ignores the automation delay.
- X-002 | V3 F1 right | Blocking (a), acceptance check unrunnable as written; M1 revised to partly resolved. plan:62 adds only a window helper; test_terminal_asks_real.py:38 paid-only; plan:64,67 require "reported as not busy".
- X-003 | Medium. Transcripts copied under unique session id (harness.py:568-571); skipped cases never reach save (test_terminal_asks_real.py:74-75 before the try); overwritten: `<case>.json` (harness.py:553), `screens/<case>-*.txt` (:561), `overlay-hashes.json` (:280); what is lost is superseded evidence; no acceptance names preservation.
- X-004 | Medium. `assert printed` (test_terminal_asks_real.py:118-121) raises before the busy-window notes; plan:127 gives C1 a FAIL escape and C5 none, so read literally it fails on a C5 FAIL; with no printed line the busy judgment is moot; the window is recoverable from the copied transcript.
- C-001 | Medium. asks.py:346 plain substring, no fold; plan:36 claims case-only difference is one ask; no test differs in case.
- C-002 | Medium. test_budget.py:19-23, :55-61, :64-68 assume defaults; break only if exported in that process.
- C-003 | Note, boundary Medium. plan:105 names the test; plan:101 lists only the tail-helper test.
- C-004 | Medium, Blocking arguable. source.md:44 lists the `timeout` wrapper; source.md:31 says medium findings must not be repeated; plan:44 start boundary rejects `timeout 600 sleep 540`; plan:46 tests only the `cd` prefix.
- C-005 Note; C-006 Note; C-007 Note; C-008 Note; C-009 Note.
- M3, M4, M5, M6 resolved.

### Concessions
X-002 and C-004 missed; M1 only partly resolved; Task 2 not fully sound; C-003 at least Medium on body-vs-acceptance.

### Shared assumptions
A-001 QUALIFY (Note): unstated but fails closed (sleep cut early gives a "not busy" FAIL, never a false PASS); harness.py:68-69 precedent; record the tool timeout in C5 notes. A-002 ACCEPT: one host; delivered_at is iso_utc(now) (store.py:197); gaps are hundreds of seconds.

---

## Variant 2 Advocate (reviewer-2, qa, haiku)

### Position summary
Variant 2 found a real defect (X-004), but over-graded X-001. The 540 s decision survives its false parenthetical, so M2 is resolved with a Medium reasoning defect. Variant 3's X-002 is a Blocking (Missing) defect that Variant 2 missed. X-003 is Medium. Variant 2 also wrongly passed Task 2's `timeout` handling (C-004).

### Steelman
Variant 1: checked the arithmetic with the right distribution; caught the exported-overrides interaction (F3); "no Blocking" right on X-001 and X-003; misses X-002, X-004, C-004.
Variant 3: best coverage; F1 sharpest (plan:62 only a window helper; plan:64,67 tests have nothing to call; test_terminal_asks_real.py:38); F3 gets M2 right; over-reaches on F2; misses X-004.

### Positions
- X-001 | M2 resolved, Medium; withdraws its F1 Blocking. Condition delivered_at < S + 420; tick in [S+d, S+d+300); for d <= 120 always holds; at d = 231 about 63 percent; 651 is a no-luck guarantee bound, not a failure bound; sleep cannot usefully grow (600 s Bash maximum; DELIVERY_LIMIT_S from ask time to printed line, test_terminal_asks_real.py:122-127); correcting the parenthetical changes only the reasoning; source.md:36 "(about 540 s)"; Task 8 should record d and the tick phase on a margin-only FAIL.
- X-002 | Blocking (Missing), plan:62,64,67, source.md:35.
- X-003 | Medium. case() saves in finally (test_terminal_asks_real.py:90-91); skipped cases never reach the try (:74-75); transcripts by session id survive (harness.py:568-571); `<case>.json` (:553), screens (:561), overlay-hashes.json (:280) overwritten; superseded, regenerable, non-secret artifacts.
- X-004 | Blocking (Missing), weakest of the three. `assert printed` (:118-121) raises before the plan's post-call collection (plan:62); only `notes["mailbox_seconds"]` (:115) recorded; ledger `suite.work/"asks.json"` (:100-101) is not copied into evidence; plan:69 and plan:127 unconditional; C1 already hit this mode.
- C-001 Note; C-002 Medium; C-003 Medium (plan:101 vs plan:105); C-004 Medium (plan:44 vs source.md:44); C-005 Note; C-006 Note; C-007 Refuted; C-008 Note; C-009 Note.
- Final statuses: M1 open on test reach (X-002); M2 resolved with Medium defect; M3, M4, M5 resolved; M6 resolved with Notes.

### Concessions
X-001 over-graded; missed X-002 and C-004; L3 rejection covered call sites only, env-leak is a separate valid Medium.

### Shared assumptions
A-001 QUALIFY, Medium: unstated and real; fails safe; record the sleep's `timeout` input. A-002 ACCEPT, Note: UTC truncated to the second (commands.py:18-19); same host.

---

## Variant 3 Advocate (reviewer-3, refactorer, opus)

### Position summary
Variant 3 is the most complete card and grades M2 correctly. It over-grades X-003 and misses X-004, which Variant 2 found. Keeps X-002 as a testability defect with a rule (b) reading, revises X-003 to Medium, concedes X-004 as Blocking, keeps X-001 as a Medium reasoning defect.

### Steelman
Variant 1: strictest application of the grading rule; F1 precise (asks.py:346 bare substring, `_strip_marker` asks.py:234-236 only strips the prefix); F2 the only place asking whether a margin-only C5 FAIL is rerun; misses testability and failure-path gaps; pass percentages without derivation.
Variant 2: X-004 correct (`assert printed` at test_terminal_asks_real.py:118-121 before evidence that plan:62 collects "after `delivered_within_limit`"; plan:69 and plan:127 unconditional; plan:126 allows a FAIL; C1 failed in this mode). F1 not frivolous: the stated reason is false at the plan's own 231 s. But its remedy ("a valid bounded schedule") cannot exist, and source.md:36 says "about 540 s".

### Positions
- X-001 | M2 resolved; Medium. d + U + e + 120 < 540; at d about 60-100 and e about 40 passes about 90 percent or more; d about 231 about 50 percent. 651 is a worst case no 600 s schedule can meet; only the spec's "start the sleep after the ask" removes d. Correction: the sleep can grow to about 590 (delivery is about S - d, timing.py:60-65); the real bound is the Bash 600 s cap. Fixing the parenthetical changes the reasoning and at most nudges 540 to about 590; spec fixes "about 540" (source.md:36); a slow-worker margin FAIL is a recorded FAIL plan:126 allows.
- X-002 | Blocking (Missing), rule (b), about 65 percent. Module paid-only (test_terminal_asks_real.py:38); plan:62 judgment in C5 body; source.md:35 requires unit tests of the conditions; plan:64 "undecided, so a FAIL with a reason" and plan:67 "reported as not busy" need a verdict function; strongest opposing view: plan:67 forces extraction; held because the task body names no such deliverable and a test of a copy would pass plan:67 while C5's real assert is wrong.
- X-003 | Medium (withdraws Blocking). Same evidence as V1/V2; not rule (c).
- X-004 | Concedes Blocking (Decision): plan:127 has no FAIL escape for C5 unlike C1; plan:69 puts evidence in notes; fix: collect window, ledger and mailbox values before the assert.
- C-001 Medium (asks.py:234-236,346); C-002 Medium or Note (plan:117 scopes the claim to "no variables set"); C-003 Note (plan:105 states the test; `delivered_within_limit` takes the suite as a parameter, so a stub is feasible); C-004 Medium (plan:44 repeats part of source.md:44; likelihood low; failure is a recorded C5 FAIL at :378); C-005 Medium (weak; budget.py:36 MAX_RETRIES unused); C-006 Note; C-007 Refuted; C-008 Note; C-009 Note (budget.py:147,156,160).

### Concessions
X-004 missed and Blocking; X-003 overstated; F3's delivery-limit bound wrong (the Bash cap bounds it); C-003 Note; C-001 Medium; X-002 a judgment call at about 65 percent.

### Shared assumptions
A-001 QUALIFY, Medium at most: model chooses the Bash `timeout` input; harness.py:68-69 shows the instruction works for the check command; omission gives a diagnosable FAIL, not a false PASS; hardening: check the tool use's `input.timeout`. A-002 ACCEPT: `datetime.now(timezone.utc).replace(microsecond=0)` (commands.py:18-19); same host; truncation cannot flip either condition.


Open points put to every Round 2 advocate: P1 M1 status (resolved / open / regressed, given X-002); P2 X-002 reason (a) or (b); P3 X-004 Blocking or Medium; P4 C-003 Note or Medium; P5 C-004 Blocking or Medium (source.md:31, :44); P6 C-001, C-005, C-007; P7 X-001 and whether the sleep could grow to about 590 s; P8 A-001 grade.

## Variant 1 Advocate, Round 2 (reviewer-1, analyzer, sonnet)

### Response to criticisms
- X-002 reason moved from (a) to (b).
- X-004 revised from Medium to Blocking: plan:127 and plan:69 name the notes as the evidence, and plan:126 allows a C5 FAIL.
- C-003: the Round 1 "at least Medium" concession went too far (P4).
- Variant 3's 590 s claim ignores the d and reaction terms (P7).
- Variant 2's X-001 Blocking and Variant 3's X-003 Blocking were withdrawn correctly.

### Positions
- P1 | M1 OPEN | Blocking, counted once as M1. Steelman "resolved": plan:62 has both conditions, margin, id pairing, FAIL for undecided; a fifth test added. Open because M1 also required rewriting the four comparison tests (merged card line 22), and plan:62 puts the judgment inline in C5 in a `pytestmark = pytest.mark.paid_real` module (test_terminal_asks_real.py:38); plan:62 adds only a window helper; plan:64 and plan:67 ("reported as not busy") have no verdict function to call. Not regressed: nothing M1 had was dropped. Evidence: plan:62, plan:64, plan:67, test_terminal_asks_real.py:38.
- P2 | (b) Missing: the extraction of a pure verdict function into tests/paid/timing.py is left out; source.md:35 requires the unit tests to cover the conditions.
- P3 | X-004 Blocking (Decision, broken plan check). `assert printed` (test_terminal_asks_real.py:118-121) raises before the plan:62 judgment; plan:69 and plan:127 unconditional; plan:126 allows a C5 FAIL; only C1 has an escape clause (plan:127); `case()` saves notes in `finally` (:90-91), so collecting the window and ledger values before the assert fixes it.
- P4 | C-003 Note: the test is required by acceptance plan:105; only the task body plan:101 lists fewer tests; form defect; stub feasible (`delivered_within_limit` takes the suite, :108-110).
- P5 | C-004 Medium. Steelman Blocking: source.md:31 and source.md:44. Medium because source.md:44's own fix rule has no start boundary and would accept `echo sleep 240`, which the same sentence says must be rejected; the plan's start boundary is a forced deviation; a miss gives a recorded C5 FAIL (:378); nothing at plan:49 rests on `timeout`; fix: allow a `timeout N` prefix.
- P6 | C-001 Medium: no case fold or whitespace collapse in asks.py (only fold-like call is the nudge check at line 85); asks.py:346 plain substring; plan:30 orders the cut "before the strip, whitespace collapse and case fold" as if those steps exist; plan:36 "differing only in case" untested; source.md states no case rule, so the clause is the plan's own. C-005 Medium (weak), moved up from Note: plan:123 sets no attempt count; MAX_RETRIES unchanged (plan:111). C-007 Refuted: its own F6 said "consequence: none".
- P7 | X-001 Medium unchanged. `delivery_seconds` = first relay line time minus ask time (timing.py:60-65); assert `seconds <= DELIVERY_LIMIT_S` (test_terminal_asks_real.py:126-128); the line prints only after the sleep returns plus a check-loop pass, so delivery is about S - d + reaction; S near 590 leaves under 10 s slack for small d; workable ceiling about 560-570 s; 540 to 560 moves the d = 231 pass share only from about 50 to about 57 percent; spec says "about 540 s" (source.md:36); correcting the parenthetical changes no number and no acceptance check.
- P8 | A-001 Note: plan:60 states the explicit 600000 ms instruction; plan:69 records sleep start and end, so a cut sleep is loud; never a false PASS.

### Tally proposed by Variant 1 after Round 2
Blocking: M1 (via X-002), X-004. Medium: X-001, X-003, C-001, C-002, C-004, C-005. Note: C-003, C-006, C-008, C-009, A-001.

### New evidence
asks.py has no whitespace collapse or case fold anywhere (lower/casefold only at line 85); `is_copy` at asks.py:341-351 is a pure substring test. source.md:44's end-boundary-only rule would match `echo sleep 240`, contradicting its own "still rejects" clause. Notes persist through `finally: suite.save` (test_terminal_asks_real.py:90-91).

## Variant 2 Advocate, Round 2 (reviewer-2, qa, haiku)

### Response to criticisms
Accepts that X-001 is a stated-reason defect only (Blocking withdrawn in Round 1). Accepts C-003 is a Note (plan:105 names the test; plan:101 lists fewer; stub feasible, test_terminal_asks_real.py:108-110). Accepts C-001 is Medium (asks.py has no case fold or whitespace collapse; only lowercase call at asks.py:85; `_strip_marker` :234-236; :346 substring). Concedes the Round 1 `timeout` omission (C-004).

### Positions
- P1 | M1 OPEN, counted once; not regressed (nothing dropped: comparison, id pairing, margin, undecided-to-FAIL all in plan:62). M1 (merged card line 22) also required the rewritten comparison unit tests, which have no function to call; counting X-002 separately would double-count. Evidence: plan:62, plan:64, plan:67, test_terminal_asks_real.py:38.
- P2 | X-002 reason (b) Missing, about 65 percent; a test of a copy would pass plan:67 while C5's real assert is wrong. plan:62, :64, :67, source.md:35.
- P3 | X-004 Blocking: acceptance check plan:127 fails as written ((a)); cause is a left-out step ((b)). `assert printed` (:118-121) raises before the plan:62 collection; only `mailbox_seconds` (:115) recorded; same gap when `seconds <= DELIVERY_LIMIT_S` fails at :126; plan:126 allows a C5 FAIL; plan:69, plan:127 unconditional; only C1 has an escape. `delivered_at` is NOT recoverable from evidence: `save()` (harness.py:550-571) writes `<case>.json`, screens and transcript copies only; `asks.json` is at `suite.work/"asks.json"` (:100-101); `work` is `tmp_path_factory.mktemp("paid-work")` (test_terminal_asks_real.py:62), outside the evidence folder. The sleep window and mailbox arrival can be rebuilt from the copied transcript; `delivered_at` cannot. Variant 1's "moot" argument is wrong: the busy window is what a no-line failure needs.
- P4 | C-003 Note.
- P5 | C-004 Medium: Variant 1's point holds (source.md:44's end-only rule would match `echo sleep 240`), so the start boundary at plan:44 is a forced deviation; source-named examples all pass (plan:44, :46); nothing at plan:49 rests on `timeout`; a miss is a recorded C5 FAIL with the failure limit at least 7; fix: allow a `timeout N` prefix.
- P6 | C-001 Medium (plan:30, :32, :36; asks.py:85, :234-236, :346). C-005 Medium (weak) (plan:111, :123). C-007 Refuted.
- P7 | X-001 Medium. Delivery is S - d + reaction (timing.py:60-65; test_terminal_asks_real.py:122-128); 590 vs 560-570 differ by under 30 s and cannot be verified statically; d = 231 pass share moves about 50 to about 57 percent; spec fixes "about 540 s" (source.md:36).
- P8 | A-001 Note (conceded from Medium): plan:60 explicit instruction; plan:69 records the sleep end; diagnosable FAIL, never a false PASS.

### Settled tally proposed by Variant 2
Blocking: M1 (via X-002), X-004. Medium: X-001, X-003, C-001, C-002, C-004, C-005. Note: C-003, C-006, C-008, C-009, A-001. Refuted: C-007.

### New evidence
- The agent-level severity text (reviewer protocol) also counts a false stated reason as Blocking; the caller's grading rule has no such limb. Under the caller's rule X-001 stays Medium; the orchestrator must say which governs. (Orchestrator ruling: the caller's contract governs; see debate-transcript.md.)
- Pytest temp-dir retention of `suite.work` is recollection only; the plan neither relies on it nor copies `asks.json`.

## Variant 3 Advocate, Round 2 (reviewer-3, refactorer, opus)

### Response to criticisms
Holds X-003 at Medium. Verifies Variant 2's recoverability point on X-004. Accepts C-003 Note. Accepts Variant 1's source.md:44 point on C-004. Concedes the "about 590 s" ceiling. Keeps X-002 reason (b). Concedes A-001 Note. Argues all variants under-grade C-001.

### Positions
- P1 | M1 OPEN, counted once, not regressed | Blocking. Merged card line 22 required rewriting the four unit tests; plan:62 puts the judgment inline in C5 (`pytestmark = pytest.mark.paid_real`, test_terminal_asks_real.py:38); the only new helper returns a window; plan:67 "reported as not busy" has nothing to call. Steelman "resolved": plan:62 carries both conditions, id pairing, margin, FAIL on undecided; a test could assemble the verdict from the window helper, but it would check a copy, not C5's real assert.
- P2 | X-002 reason (b), about 65 percent; (a) is the fallback reading; Blocking either way.
- P3 | X-004 Blocking, reason (a), cause a missing step. Verified: ledger is `suite.work/"asks.json"` (test_terminal_asks_real.py:100-101); `work` is `tmp_path_factory.mktemp("paid-work")` (:62); `save()` (harness.py:550-571) copies only `<case>.json`, screens and transcripts; the window and mailbox arrival can be rebuilt from the copied transcript, `delivered_at` cannot.
- P4 | C-003 Note.
- P5 | C-004 Medium: source.md:44's end-only rule would accept `echo sleep 240`, so some start boundary is forced; plan:44 is defensible but incomplete (could allow a `timeout N` prefix; plan:46 tests only `cd`); a miss is a recorded C5 FAIL (:378); the prompt already gives the Bash tool timeout; nothing at plan:49 rests on it.
- P6 | C-001 upgrade to Blocking (Decision), about 60 percent: plan:36 requires a case-only copy to be one ask; asks.py:346 plain substring; only `.lower()` at asks.py:85; plan:30's "BEFORE the ... fold" has nothing to order against; the plan's tests (plan:32) all use matching case; falls back to Medium if plan:36's case clause is read as prose. C-005 Medium (weak): plan:123 no attempt bound; MAX_RETRIES (budget.py:36) unused. C-007 Refuted.
- P7 | X-001 Medium; concedes 590, accepts about 560-570 as the workable ceiling (timing.py:60-65; test_terminal_asks_real.py:126-128); correcting 651 > 540 changes no number or acceptance check.
- P8 | A-001 Note.
- X-003 | Medium confirmed (harness.py:553, :561, :280 overwritten; transcripts kept, :568-571); rule (c) does not apply.

## Orchestrator tally after Round 2

| Point | V1 | V2 | V3 | Agreement | Winner / settled grade |
|---|---|---|---|---|---|
| S-001 | V3 widest coverage | V3 widest coverage | V3 widest coverage | unanimous | V3 |
| S-002 | no dispute | no dispute | no dispute | unanimous | form only |
| C-001 | Medium | Medium | Blocking (about 60 percent) | majority | Medium (V1) |
| C-002 | Medium | Medium | Medium | unanimous | Medium |
| C-003 | Note | Note | Note | unanimous | Note |
| C-004 | Medium | Medium | Medium | unanimous | Medium (V3) |
| C-005 | Medium (weak) | Medium (weak) | Medium (weak) | unanimous | Medium (V3) |
| C-006 | Note | Note | Note | unanimous | Note (V1) |
| C-007 | Refuted | Refuted | Refuted | unanimous | Refuted |
| C-008 | Note | Note | Note | unanimous | Note (V3) |
| C-009 | Note | Note | Note | unanimous | Note (V3) |
| C-010 | M6 resolved | M6 resolved | M6 resolved | unanimous | covered by C-005, C-008 |
| C-011 | coverage complete | coverage supplied | not challenged | unanimous | no finding |
| X-001 | Medium, M2 resolved | Medium, M2 resolved | Medium, M2 resolved | unanimous | V1/V3 (Medium) |
| X-002 | Blocking (b), M1 open | Blocking (b), M1 open | Blocking (b), M1 open | unanimous | V3; counted as M1 |
| X-003 | Medium | Medium | Medium | unanimous | V3 finding, Medium |
| X-004 | Blocking (a) | Blocking (a)/(b) | Blocking (a) | unanimous on grade | V2 |
| A-001 | QUALIFY, Note | QUALIFY, Note | QUALIFY, Note | unanimous | Note |
| A-002 | ACCEPT | ACCEPT | ACCEPT | unanimous | accepted |

Agreed points: 19 of 19 (C-001 by majority). Convergence after Round 2: 1.00 (threshold 0.80). Taxonomy levels L1, L2, L3 all covered.

## Round 2.5: Invariant probe
See invariant-probe.md: 12 items, 0 HIGH. The fault-finder raised three NEW items, which the orchestrator verified and promoted:
- INV-006 becomes F13.
- INV-007 becomes F14.
- INV-010 becomes F15.

It also changed one consensus statement: the "always passes for d <= about 100-120 s" claim is replaced by w + e <= 120 s. A guaranteed pass is not reachable with any sleep that fits the Bash cap and the delivery limit (INV-001).

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | Variant 3 | 90% | All three advocates named Variant 3's coverage the widest. Variants 1 and 2 missed X-002, X-004 (V1), C-004 and C-001 (V2). |
| S-002 | Variant 3 | 60% | Form only. Variants 2 and 3 both label their Blocking reasons. |
| C-001 | Variant 1 | 75% | Medium by majority. asks.py:346 has no fold, and no test differs in case. V3 held Blocking at 60%. |
| C-002 | Variant 1 / Variant 3 (tie) | 90% | Unanimous Medium (test_budget.py:19-30, :55-61, :64-68). |
| C-003 | Variant 1 | 90% | Unanimous Note. plan:105 states the test; plan:101 is a form gap. V3 conceded. |
| C-004 | Variant 3 | 90% | Unanimous Medium. source.md:44's own end-only rule forces some start boundary. |
| C-005 | Variant 3 | 70% | Unanimous Medium (weak). V1 and V2 moved up from Note. |
| C-006 | Variant 1 | 90% | Unanimous Note. |
| C-007 | Variant 2 / Variant 3 | 95% | Refuted. Variant 1's own F6 said "consequence: none". V1 conceded. |
| C-008 | Variant 3 | 90% | Unanimous Note. |
| C-009 | Variant 3 | 90% | Unanimous Note (budget.py:147, :156, :160). |
| C-010 | Variant 3 | 80% | M6 is resolved. Its residual gaps are C-005 and C-008. |
| C-011 | Variant 2 | 60% | No finding. Coverage is supplied by the phase structure. |
| X-001 | Variant 1 / Variant 3 | 95% | M2 resolved; Medium. V2 withdrew its Blocking. Correcting 651 > 540 changes no number or check, and the sleep cannot usefully grow. |
| X-002 | Variant 3 | 90% | Unanimous. The judgment is inline in paid-only C5 (test_terminal_asks_real.py:38; plan:62, :64, :67). M1 is OPEN, reason (b). |
| X-003 | Variant 3 (finding) / Variants 1 and 2 (grade) | 95% | Unanimous Medium. V3 withdrew rule (c): transcripts survive (harness.py:568-571). |
| X-004 | Variant 2 | 90% | Unanimous Blocking (a). V1 conceded in Round 2 and V3 in Round 1. `delivered_at` cannot be recovered (harness.py:550-571; test_terminal_asks_real.py:62, :100-101). |
| A-001 | n/a (QUALIFY) | 90% | Unanimous: fails closed, so it is a Note at most and not promoted. |
| A-002 | n/a (ACCEPT) | 95% | Unanimous accept (commands.py:18-19). |

## Convergence Assessment
- Points resolved: 19 of 19
- Alignment: 100%
- Threshold: 80%
- Status: CONVERGED
- Unresolved points: none. One minority dissent is on record: on C-001, V3 held Blocking (Decision) at about 60% against two Medium votes.
