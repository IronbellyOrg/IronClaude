# Round 2, Advocate B rebuttal

Re-read with Read/Grep only: plan (P), requirements (R), source spec (S), qa.md (Q, src/superclaude/skills/sc-implement-protocol/refs/qa.md), my card, A's R1 and R2. No command run.

## 1. Red test order (R1-9): concede Blocking(Decision)
- R:309 puts the behavioural red test in S1 ("written first and its failure on the base commit is recorded"); S:137 says the same ("S1 K1, K2, K3 and the red test"). R:313 makes it turn green only in S5. P:32 maps S1 to Tasks 2-6 and P:227 first writes the test in Task 13 (S5).
- My Round 1 called this a reasoned deviation. Grep of the plan folder for "red test", "AC-02", "xfail", "deviat" finds only P:227 itself: the plan states no reason for the move. An unstated change is not a reasoned deviation.
- My R:306 objection (an early red test breaks every slice's `make test`) is answered by A: write it in S1, record the base-commit failure, and keep it out of the passing suite (for example a strict expected-failure mark) until S5 wiring. That fix is feasible, so the two requirement lines do not conflict and the plan's order simply contradicts a named order. Correcting it changes a named order: Blocking(Decision).

## 2. Saved-prompt header against FINAL (R1-3): Blocking(Decision) holds
- Q:297: "FINAL compares the lines after the start-sha header and outside the slots with the reviewer template"; "Any changed, added ... non-blank line is `issues`". The start-sha header is line 1 only.
- P:107 (Task 5): every summarizer, `prompt` included, produces "the summary of Task 3"; P:76 places `argv:` to `raw:` "after any caller-kept first lines". So a saved prompt is line 1, then six header lines, then template. P:205 (Task 12) confirms a header exists ("its header shows zero redactions") and adds only the elision-line sentence to qa.md.
- Result: six added non-blank lines outside the slots, which Q:297 grades `issues`. Task 12's acceptance (P:213, "an elided diff slot passes the final template comparison wording") cannot be met as written, and P:114 (template lines unchanged) does not catch added lines. The fix (exempt the header block in Q:297, or keep prompt copies header-free) changes a named behaviour. Confidence 0.7: the only escape is reading "start-sha header" as the whole header block, which Q:297's own line-1 wording rules out.

## 3. Carriage-return parser test (R2-8 / C-016): Medium, not Blocking, not Note
- S:172 asks both tasks to "test a CRLF line and a lone CR"; P:82 (Task 3) tests "a raw CR byte" only; P:113 (Task 5) has both. The gap is real, so my Note (form only) was under-graded.
- Against Blocking: S:170-172 files this item itself under "Medium findings the new plan must not repeat" (M-12). The parser rule is stated (P:76) and the acceptance line already rejects any raw CR; to the parser a CRLF and a lone CR are both raw CR bytes, so the missing case changes no decision, order, required behaviour or acceptance line. It adds one case to an existing test file; no named deliverable is absent. Medium.

## 4. My own grades re-checked
- R2-2 stays Blocking(Missing): R:308 stop "would not refuse the raw fixtures" is absent from P:45, and P:67 needs that file refused. My second fix sentence (reclassify `review-input-*.md` as saved-prompt) over-reaches; drop it. A conceded the same narrowing.
- R2-3, each part on its own:
  - Atomic summary swap (S:92 step 4, R:248 "published atomically"): absent from Tasks 4-6. Blocking(Missing); it is the same item as A's R1-4, merge them.
  - `--keep-first` (R:240 copies the existing first lines of `--out`): P:121 names the flag only. P:180 routes launch evidence through capture and P:84/P:184 require the launch first lines kept, so a no-op flag breaks a named shape. Blocking(Missing).
  - Unknown kind exits 2 (R:244): absent; P:121's only exit-2 rule is for `--limits`. I softened this to "closer to Medium" in Round 1. That was inconsistent: I grade A's R1-6 and R1-7 Blocking for absent required behaviour, so this is Blocking(Missing) too, the weakest of the three.
- R2-4: accept A's narrowing. The overwrite is certain only if Task 18 writes through capture; the collision itself is real. Medium.
- R2-6: accept A's correction. S4 ends at Task 12 (P:35), so no slice-end suite runs after Task 13 inside S4; the weak assertion is caught only by S5 tests, if at all. Medium stands.
- R2-1: accept A's narrowing of R1-1 for my matching claim. No ledger exists yet (no progress.md), so "the logs are cited" is conditional; the `--range` versus work-tree mismatch (P:121, P:301) still blocks.

## 5. Points of A I still reject
- C-016 at Blocking: see section 3.
- Nothing else. R1-5 as Decision (P:93/P:100 state a bytes-only reuse rule that must change) is a fair label; the grade is Blocking either way.

## Final merged-register grades
| Id | Grade | Reason |
|---|---|---|
| R2-1 | Blocking(Decision) | Closing check uses `--range` (commits) where work-tree `--files` is needed; cited-log refusal conditional. |
| R2-2 | Blocking(Missing) | R:308 raw-fixture stop absent, and Task 2's refusal acceptance rests on it. |
| R2-3 | Blocking(Missing) | Atomic swap, `--keep-first` copy and unknown-kind exit 2 are required capture behaviours absent from Tasks 4-6. |
| R2-4 | Medium | Tasks 16 and 18 share `range-check.md`; overwrite only if Task 18 writes through capture. |
| R2-5 | Medium | Stage-plan never says how an unchanged whole-package move is detected or tested. |
| R2-6 | Medium | Tasks 11-12 assert stage-plan `ok` before the guard exists. |
| R2-7 | Medium | No source named for E2's template and slot counts. |
| R2-8 | Medium | Parser task tests one CR case where S:172 asks two; spec grades it Medium. |
| R2-9 | Note | "Refused as raw" wording for a classifier fixture. |
| R1-1 | Blocking(Decision) | Same as R2-1; merge, narrowed as A states. |
| R1-2 | Blocking(Decision) | handoff.py exact key-set check rejects the new key; Task 8 acceptance cannot pass. |
| R1-3 | Blocking(Decision) | Summary header lines are added non-blank lines under Q:297; Task 12 acceptance cannot pass. |
| R1-4 | Blocking(Missing) | Durable raw then atomic summary publish absent; merge with R2-3 part 1. |
| R1-5 | Blocking(Decision) | Reuse rule keys on bytes only; R:249 also needs execution facts. |
| R1-6 | Blocking(Missing) | R:105 truthful exit-zero and launch-success checks absent. |
| R1-7 | Blocking(Missing) | R:278-279 speed and memory bounds have no task or check. |
| R1-8 | Blocking(Missing) | Review and transcript bodies and tests absent from Task 5. |
| R1-9 | Blocking(Decision) | Red test moved from S1 to Task 13 with no stated reason; R:309 and S:137 name S1. |
