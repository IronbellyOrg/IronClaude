# Round 1, Advocate B (argues for Variant B, card variant-2-original.md)

Inputs read: diff-analysis.md, variant-1-original.md (A), variant-2-original.md (B), the plan (P = TASK-WF-designSpecR1-20261222-204658.md), source.md (S), merged-requirements.md (R), handoff.py, qa.md. No command was run. Tracked status of review-input-T3-A2.md was checked by finding its name in this worktree's git index file (`.git/worktrees/issue-1591/index`, 1 hit); its line count (5,241) was not measured.

## Steelman of Variant A

A's strongest case: B read the plan's internal consistency well but swept the requirements thinly. A checked two acceptance lines against live code and found one that cannot pass (Task 8, handoff validator), and it swept R section by section, finding five required behaviours that no task carries (execution-fact conflict, exit-zero truthfulness, NFR limits, review and transcript bodies, red-test order). Under the grading rule, an absent required behaviour is Missing, so A's uniform Blocking grade is a consistent reading, not inflation. On C-001, A keeps the range check as a separate post-commit check, which still proves the end commit clean; B drops it.

## Critique of Variant A

- Grade mix: 9 of 9 Blocking. R1-9 changes an order the plan deliberately moved to keep `make test` green per slice (R:306 requires every slice to pass; a red test in S1 would fail S1 to S4). That is a reasoned deviation, so Medium, not Blocking.
- R1-5 and R1-6 are graded Decision or Missing inconsistently; both are Missing (a required rule absent), not a changed decision.
- A misses three things B found: the S0 stop that makes Task 2's acceptance unmeetable (R2-2), `--keep-first` and unknown-kind exit 2 (R2-3), and four cross-task defects (R2-4 to R2-7).
- A's identity self-report ("OpenAI ChatGPT") disagrees with its pin; this does not void its findings, which I checked on the evidence below.

## Per diff point (winner, confidence, evidence)

| Point | Winner | Conf | Evidence (all verified unless stated) |
|---|---|---|---|
| C-001 | tie | 0.5 | P:121 capture --from refuses cited; P:294 converts each raw log; P:301 `--range` reads commits only. Both fixes use `--files`; A's extra post-commit range check is harmless. |
| C-002 | tie (B slightly sharper) | 0.55 | S:92 step 4 "write the summary to a temp file beside `--out` and `os.replace` it"; R:248 durable before atomic publish; P:93 only says the raw record is published exclusively. Both Blocking(Missing). |
| C-003 | B | 0.75 | R:240 `--keep-first` copies existing first lines; R:244 "An unknown kind exits 2"; P:121 names the flag only, and its only exit-2 rule is for a bad `--limits` file. |
| C-004 | B | 0.8 | R:308 stop "would not refuse the raw fixtures"; P:45 omits it; P:67 Task 2 must refuse the 5,241-line file. Grep found 0 pytest result lines in that file and it is in the index, so Task 1 counts it as unknown and the generic limit lands above it. |
| C-005 | A | 0.9 | handoff.py:103 `_CLEANUP_KEYS = {claim, reason, by, at}`; :219 `set(cleanup) == _CLEANUP_KEYS` else bad-cleanup; :635 `validate_record(new)` runs on every mark. P:159 acceptance cannot pass with only the allow-list change at P:153. |
| C-006 | A | 0.6 | qa.md:297 FINAL compares "the lines after the start-sha header and outside the slots"; P:76 and P:107 say every summary, the prompt kind included, carries the argv/exit/result header; P:205 adds only the elision sentence. The header lines would be counted as added non-blank lines. |
| C-007 | A | 0.75 | R:249 "different bytes or execution facts is a conflict"; P:93 and P:100 key reuse on bytes only. |
| C-008 | A | 0.65 | R:105 exit zero cannot turn failing or unknown output into pass, diagnostics kept out of launch-success files; P:81, P:107 and P:121 cover only `complete: no`, exit 5 and capture failure. |
| C-009 | A | 0.6 | R:278-279 NFR-001/002; no task in P names 2 s, 15 s or 64 MiB. B saw it (its coverage_audit) and under-graded it. |
| C-010 | A | 0.75 | R:118-119 review and transcript bodies; P:107 gives bodies for five kinds only, and the P:112 test list has no review or transcript file. |
| C-011 | A on detection, Medium | 0.5 | R:309 red test written first in S1; P:227 writes it first inside Task 13 and still records the base-commit failure; R:306 also requires every slice to pass, so the move is a defensible deviation that should be stated, not a blocker. |
| C-012 | B | 0.7 | P:274 Task 16 records into `./artifacts/range-check.md` through capture; P:294 Task 18 writes the same file. |
| C-013 | B | 0.55 | R:180 whole-package move exempt; P:222 stage-plan skips only absent or directory paths and never says how a move is detected. Consumer-unknown, so Medium. |
| C-014 | B | 0.65 | P:197 and P:211 assert stage-plan returns ok; P:220 Task 13 (the check) depends on Task 12, so those assertions pass trivially. |
| C-015 | B | 0.6 | P:61 E2 needs template line and slot counts; P:45 Task 1 derives only the margin; the module may not read files (P:61). |
| C-016 | B | 0.6 | P:82 tests "a raw CR byte" only; S:172 asks the parser task to test a CRLF line and a lone CR; P:51 "refused as raw" vs P:43 classifier. Notes. |
| C-017 | tie | 0.5 | Verdicts are identical. A's F3 evidence points to the real blocker (validator); B's F3 evidence (handoff.py:467-472, :598) is correct but stops at the allow-list. |
| X-001 | B | 0.55 | Grade is the same (Blocking Missing). Bundling with C-003 is fine because all three gaps sit in Task 6 and share one fix (S:92, R:240, R:244). |
| X-002 | tie | 0.5 | Both say `--range` is not enough before the commit (P:121 "every commit introduced by the range"). The fixes are compatible. |
| X-003 | A, graded Medium | 0.5 | See C-011. |
| X-004 | A | 0.6 | NFR, execution-fact and summarizer-body gaps are absent required behaviours (R:105, 118-119, 249, 278-279). B's audit-line treatment under-grades them. |

## Variant B findings I now think are graded wrong

- Over-graded, partly: R2-3's third part (unknown `--kind` exits 2) on its own is closer to Medium; the bundle stays Blocking(Missing) because the summary swap and `--keep-first` parts are required behaviours (S:92, R:240).
- Over-reach in a fix, not a grade: R2-2's second fix sentence (classify `review-input-*.md` as saved-prompt) goes beyond the missing stop; the stop alone repairs the defect.
- Under-graded: B's coverage_audit line on NFR-001 to NFR-008 should have been a finding (Blocking Missing), as A graded it.
- B's F3 verdict (Note) stands for the wording question, but B missed that the Task 8 acceptance line itself cannot pass (C-005).
- R2-1, R2-2, R2-4 to R2-9 keep their grades.

## Variant A unique findings I concede (eight)

- R1-2 real, Blocking(Decision): verified handoff.py:103, :219, :635; P:159 cannot pass.
- R1-3 real, Blocking at 0.6: verified qa.md:297 and P:76, P:107, P:205. The fix (strip or exempt the header in FINAL, or keep prompt copies header-free) changes a named behaviour.
- R1-4 real, already covered by B's R2-3 part 1; same grade.
- R1-5 real, grade Blocking(Missing) rather than Decision: R:249 vs P:93, P:100.
- R1-6 real, Blocking(Missing): R:105 vs P:81, P:107, P:121.
- R1-7 real, Blocking(Missing): R:278-279 have no task.
- R1-8 real, Blocking(Missing): R:118-119 vs P:107, P:112.
- R1-9 real deviation, regrade to Medium: P:227 keeps the recorded base-commit failure, and R:306 makes an early red test break the per-slice green rule.

## Net position

B wins the points where an acceptance line or stop is unmeetable inside the plan (C-003, C-004, C-012 to C-016). A wins the requirement sweep and the live-code check (C-005 to C-010). The merged register should take B's nine findings plus A's R1-2, R1-3, R1-5 to R1-8 at Blocking and R1-9 at Medium.

Not checked: the 5,241 line count; whether other unknown-kind files in done or to-do packages are larger.

