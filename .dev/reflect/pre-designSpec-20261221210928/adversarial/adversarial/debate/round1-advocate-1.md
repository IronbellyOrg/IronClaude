# Round 1 advocate for Variant 1 (reviewer 1 card, analyzer lens, haiku class)

Paths below are relative to the repo root unless they start with "plan:" (the plan file) or "source:" (source.md beside it).
Every cite was opened by me in this round unless marked "not opened".

## 1. Steelman of Variant 2

- It opened far more code. Two of its findings are certain from the text alone. Q3 is a plain crash: `KIND_ORDER` (changes.py:48-57) has no `pr_new`, and `_sorted` calls `KIND_ORDER.index(c["kind"])` (changes.py:130) on every `detect` return (changes.py:160, 208, 359). Task 5 emits and tests `pr_new` (plan:115, 126) but Task 11 adds the kind (plan:223). So Task 5's own test raises ValueError. I confirmed this.
- Q1 holds in all four extra test files. `row()` defaults to class "working" (test_pending.py:40). test_send.py:153-173 ticks a new d2 and asserts a pending slot. `ASKING` d2 is class "waiting" (test_module.py:42, test_cli.py:565), which is not in `WAKE_NOW_CLASSES`, so those rows join silently and the expected send never happens. Plan:124 names three other files only.
- Q4 sees that `Row` has no source field (observation.py:79-93) and the baseline record holds no source (changes.py:196-201). That is the real reason the Task 4 marker rule cannot be computed as written.
- Its description of the A2 mechanism is the more precise one (pending.py:175, 354-358, 389), and its fixes give two options each.
- It checked the four Start-state bullets (Q7), the date lines (Q9) and the `gh` verb gap (Q6). I confirmed Q5, Q6, Q7, Q9: fake_modules.py:305-321 hard-codes rule "running" and notes []; test_callsite_static.py:27 lacks `gh` and the scan set at :29-31 omits probes.py; Start-state bullets exist only at plan:63, 132, 151, 168, 181, 195, 249, 274; sweep-engine.md:164-165 repeat "since 2026-12-15".

## 2. Honest weaknesses of Variant 1

- It missed Q1 and Q3, the two findings that fail without any judgement call. It graded F1 and F5 "fixed" when both break (X-001; C-005).
- A2's consequence is overstated. Source:299 itself says the lost record means the row "is then held again with a new start time", so the result is a slipped timer or a later announce, not a silent loss. The late-source claim in A2 is wrong: the marker survives, so the row reappears as new and is announced or held, not silenced.
- A1's "only another row kind" variant cannot happen with an old state file, because `pr:` and `inbox:` rows do not exist yet. Only the empty-baseline case is real.
- A3 is labelled MEDIUM but graded Blocking (Decision) (S-002). `model_class` is null. Only 3 findings against 11.

## 3. Verdicts on C-001 to C-013 and X-001 to X-003

| Id | Carries | Grade | Reason (cite) |
|---|---|---|---|
| C-001 | Both, as one finding | Blocking (Decision) | A1 holds: `_seed` builds the baseline from rows only, so it can be empty (changes.py:195-203). Plan:99 derives markers from stored rows, so a zero-worker seed silences the first real worker, against source:306. Q4 is the cause: no row-to-source mapping (observation.py:79-93). Q4 alone at Medium under-grades it, because the rule cannot be computed. |
| C-002 | Both; V2 mechanism, V1 grade | Blocking (Decision) | `_accept` sets `baseline=slot["snapshot"]` (pending.py:175); the resend path uses it (:349-358); an unchanged event id keeps the old slot (:389). So plan:122's claim that the two-map write survives a retry is false for those paths, and plan:126 "(the record is kept)" departs from source:299 ("held again with a new start time"). The executor must pick: edit pending.py or change the test. |
| C-003 | V1 only | Blocking (Decision) | Plan:159 increments `count` and writes fault.json on each not_seeded tick. Plan:161 says a "not_seeded or failed tick leaves both files as they are", and plan:164 pins a test on it. Source:223 and :303 only forbid delete or reset. The plan sentence is stronger than the source, so the two cannot both pass. |
| C-004 | V2 | Blocking (Missing) | Four named test files expect a wake the hold removes (test_pending.py:40, test_send.py:153-173, test_module.py:42, test_cli.py:565, 606-616). Plan:124 lists three other files; plan:131 runs only `tests/coord_watch` and test_quiet_tick, and plan:180 says status tests pass "unchanged". A missing file list, not a choice. |
| C-005 | V2 | Blocking (Decision) | Certain ValueError (changes.py:130 against plan:115, 126, 223). Fix is either early KIND_ORDER entries or moving the exemption to Tasks 11 and 12. |
| C-006 | V2 | Medium | Stand-in cannot make 14 settled rows with notes (fake_modules.py:305-321); plan:81 does not name the file. |
| C-007 | V2 | Medium | `VERBS` lacks `gh` (test_callsite_static.py:27); scan set omits probes.py (:29-31). Plan:221 gives an alternative, so not blocking. |
| C-008 | V2 | Medium | Tasks 3, 4, 11 have no Start-state bullet (grep of plan). Wording at plan:25 lists Tasks 5-9, 12 only. |
| C-009 | V2 | Medium | WORKER-CONTRACT.md:165 and :167 already contain "engine status" (src/superclaude/core/). I did not read the full lines, so the overlap is unconfirmed. |
| C-010 | V2 | Medium | Confirmed sweep-engine.md:164-165 repeat the disputed date. Close to Note. |
| C-011 | V2 | Note | Coverage matrix; not opened. |
| C-012 | V2 | Note | Only `_isolated_orca` at workspace.py:105 confirmed; the other two slips not opened. |
| C-013 | Follows X-001, X-002 | Note | No separate finding. |
| X-001 | V2 correct | n/a | F1 is partly fixed (C-004). |
| X-002 | V1 correct | n/a | F10 is partly fixed (C-003). V2 cited plan:161 and :164 as the fix and missed that they contradict plan:159. |
| X-003 | V2's wording closer | n/a | Source:299 and pending.py:175 point to a slipped timer or re-announce. Both calibrators call the "silent loss" wording overstated. |

## 4. Shared assumptions

- A-001: QUALIFY. Both cards mark their code claims [INFERRED] and neither ran tests. That is fine for Q3, C-004 and C-003, which follow from the text alone. For C-002 and C-001 the outcome depends on call paths and should carry "read, not run".
- A-002: QUALIFY. The plan requires red-green evidence per task (plan:129, 165), so an executor will see failing tests. That supports Blocking only where no executor edit can satisfy the text (C-003, C-005). For C-004 and C-001 a careful executor repairs from a red run, which is why C-004 is "Missing", not "Decision".
- A-003: ACCEPT. Task 5 names only changes.py (plan:115-122); pending.py appears only as explanation. That absence is the C-002 defect. If an executor edits pending.py unprompted, it is luck, not the plan.

## 5. Merged-verdict advice

- Keep the union: C-001 to C-005 as blocking, C-006 to C-010 as Medium, C-011 and C-012 as Notes.
- V1 contributes C-003 (V2 missed it) and the empty-baseline edge of C-001. V2 contributes C-004, C-005 and the Medium set.
- Soften "silent loss" wording in C-002; label C-003's grade consistently.

What I did not check: coverage-matrix.json (Q10), the full text of WORKER-CONTRACT lines 165/167, and Q11 items 1 and 2.
