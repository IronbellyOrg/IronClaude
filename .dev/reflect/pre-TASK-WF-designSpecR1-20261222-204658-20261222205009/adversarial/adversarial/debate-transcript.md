# Debate transcript (second review)

Depth standard: Round 1 parallel advocates, Round 2 sequential rebuttals, Round 2.5 invariant probe. Variant A = reviewer 1 card (haiku analyzer), Variant B = reviewer 2 card (opus qa). The Round 1 and Round 2 files are copied in full.

## Round 1, Advocate A (haiku)

# Round 1: Variant A Advocate
## Position
Both cards review an unimplemented plan, not running code. Prefer A's wider requirement coverage, while keeping B's genuine additional findings.
Grading rule: a finding is Blocking only if correcting it changes a named decision, order, acceptance check or required behaviour (an acceptance line that cannot be met as written counts), or a required deliverable named by the spec or requirements is absent (Missing), or it is a safety issue. Medium = a real defect nothing named rests on. Note = form only.
## Steelman, critique and scoring matrix
Each row gives B's strongest case before my critique. Point codes identify the supplied comparison rows; A and B identify the two reviewer cards. “Verified” means I opened the source and checked the cited words and line numbers, not that I executed the proposed code. Splitting or bundling findings does not change their grade.
| Topic (comparison point) | Strongest B position, then critique | Winner | Confidence | Checked evidence |
|---|---|---|---|---|
| Own-log conversion and history check (C-001) | B correctly replaces a history-only check with a work-tree check and stops on cited refusals. A is equally sound and retains a separate later history check. Both overstate current citations: this future run has no ledger yet. Blocking(Decision) remains because the pending-file check is wrong. | tie | 0.98 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:121,294,301. Line 301 explicitly has a hook-absent alternative, contrary to the comparison's no-out-clause assumption. |
| Durable raw copy before atomic summary publication (C-002) | B's proposed temporary summary and replacement fix is concrete. A is stronger on the separate requirement that the raw copy first survive a crash; exclusive raw creation and orphan recovery do not supply either publication guarantee. Both correctly call it Blocking(Missing). | A | 0.99 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:248 explicitly says “durable before the summary is published atomically”; /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:93,101,126 supplies only partial crash handling. |
| Keep existing launch lines and refuse unknown kinds (C-003) | B finds two required behaviours that A missed. Caller-kept lines in the parser imply preservation, but do not say to read the existing output file; the capture flag has no defined action or test. Unknown-kind exit 2 is absent. Concede Blocking(Missing), most clearly for the unknown-kind rule. | B | 0.97 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:240,244; /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:76,84,121,126. |
| Calibration must reject raw fixtures (C-004) | B correctly identifies the missing explicit stop, a Blocking(Missing) required behaviour. Its claim that this particular file inevitably raises the generic limit is conditional on tracking and classification. Exclude raw prompt copies from calibration rather than merely granting them a permissive saved-prompt limit. | B | 0.95 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:308 versus /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:43,45,67. Prompt first line and last substantive line verified at /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/done/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/review-input-T3-A2.md:1,5241; tracking not verified. |
| Backup record rejects the new key (C-005) | B correctly says an existing allowed-key test gives Task 8 a test location. That says nothing about record validation: permitting the new key still leaves a closed key-set check that rejects the updated record. A establishes Blocking(Decision) against Task 8's named acceptance check. | A | 0.99 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/cli/issue_pipeline/handoff.py:218-219 requires exact key equality; /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:153,159 changes only the allowed-key list yet requires the write to succeed. |
| Summary metadata breaks saved-prompt comparison (C-006) | Best B defence, not a finding in B: Task 12 follows the spec's slot-elision sentence. But Task 5 also requires the common summary header, which adds non-template lines outside slots. A correctly identifies a Blocking(Decision) contradiction with the required passing comparison, even though the spec shares it. | A | 0.98 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/refs/qa.md:297 rejects added non-blank lines; /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:76,107,205,213 supplies headers but exempts only elision lines. |
| Capture reuse must compare execution facts (C-007) | Best B defence, not raised: an identity is meant to represent one execution, so matching bytes seems sufficient. The requirements expressly make differing execution facts a conflict under that same identity. A's same-output/different-exit-code test restores a named required behaviour, so Blocking(Decision). | A | 0.99 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:249 says “different bytes or execution facts”; /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:93,100 requires byte equality only. |
| Unsupported success and launch evidence (C-008) | Best B defence, not raised: incomplete/pass rejection and never-shortened success already protect some cases. They do not cover exit-zero output that says failure or has no understood outcome, nor forbid using incomplete diagnostics as launch success. A identifies missing required behaviour, Blocking(Missing). | A | 0.98 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:105 versus /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:76,81,107,126. |
| Runtime and memory limits (C-009) | B acknowledges the omitted limits and could argue the requirements still bind by reference. That is not an assigned check or streaming requirement in the tasks. A correctly treats explicit numerical required behaviour as Blocking(Missing), not an optional audit remark. | A | 0.99 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:278-279 requires under 2 s, under 15 s and at most 64 MiB on 50 MB; /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:107,112,121,127 has no corresponding limit checks. |
| Review and transcript retained content (C-010) | Best B defence, not raised: naming both registry entries may imply using their source contracts. But Task 5 specifies five other bodies and five test files, while omitting these two bodies and tests. Those required deliverables and retention behaviours make A's Blocking(Missing) justified. | A | 0.99 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:118-119,244 versus /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:107,112. |
| Failing behavioural test must come first (C-011) | Best B defence, not raised: Task 13 writes the test before its guard edit, which is when the requirements say it turns green. That confuses writing the baseline test with making it pass. Writing it only in Task 13 changes the named earlier rollout order, so A's Blocking(Decision) stands. | A | 0.99 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:309,313 separates early red from later green; /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:32,36,227 places creation in the later guard task. |
| Two tasks share the closing evidence filename (C-012) | B identifies a real path collision and offers a small rename. The plan does not require destructive replacement rather than an append, so B's guaranteed broken citation and final rejection are not verified. Keep Medium for the collision, not an asserted execution failure. | B | 0.93 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:267,274,294,301 gives both tasks the same output filename. |
| Passing package-move facts to the stage planner (C-013) | B usefully spots missing instructions and a missing adapter test for recognizing unchanged whole-package moves. But the exemption is already stated and tested in the shared policy, so B has not proved an actual refused move. Concede the Medium integration gap, not a wholly missing exemption or a definite stalled archive. | B | 0.87 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:61,68,127 contains the exemption and other tests; :222,228 omits the stage-planner move case and how to identify it. |
| Early producer tests use an inactive guard (C-014) | B correctly says a passing stage plan in Tasks 11-12 cannot yet demonstrate evidence compliance. Existing work-tree-check wording partly protects the producers; a direct assertion would make the fixture stronger. Medium, not an unmet producer contract. B's “slice-end after Task 13” explanation is wrong: the producer slice ends at Task 12. | B | 0.97 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:27,35-36,191,197,205,211,220,222 shows both the existing checks and the later guard wiring. |
| Source of template and slot counts (C-015) | B correctly asks how a file-free policy receives the template's counts. The named refusal formula is present, so the defect is an unspecified source of facts, not a changed decision formula. Concede Medium; constants plus a drift test are one repair, not the only valid design. | B | 0.94 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:45 derives the margin only; :61 forbids file access while requiring template and slot counts. |
| Carriage-return cases and raw-fixture wording (C-016) | B correctly finds both small gaps. The 70,000-line fixture clarification is form only, a Note. The parser's two separate input cases are expressly required, however, so supplying that absent test deliverable is Blocking(Missing) under this grading rule, not B's Note; no parser behaviour change is claimed. | B | 0.95 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:172 requires both cases in both tasks; /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:43,51,76,82,113 states the correct behaviour but only the summarizer explicitly has both tests. |
| Grades on the first six findings (C-017) | B's severity choices are the same as A's: block the own-evidence issue, treat the four middle issues as Notes, reject the clean claim. Different verdict labels on the second finding do not create a substantive grade difference. Neither card wins this comparison. | tie | 0.99 | Verified directly in /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/reflect/pre-TASK-WF-designSpecR1-20261222-204658-20261222205009/adversarial/adversarial/variant-1-original.md:93-98 and /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/reflect/pre-TASK-WF-designSpecR1-20261222-204658-20261222205009/adversarial/adversarial/variant-2-original.md:83-88. This verifies their agreement, not every historical-review premise. |
| Publication-order grading dispute (X-001) | B can rightly point to exclusive creation, recovery and no-summary-on-spool-failure as partial coverage. Neither those checks nor bundling changes the missing required publication order. Both cards actually grade it Blocking(Missing); the alleged severity contradiction is not present in their findings. | tie | 0.99 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:93,101,126 versus /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:248. The comparison's separate calibrator account is not independently verified or relied on. |
| Replace versus retain the history check (X-002) | B is right to remove the history check as proof of pending conversion. A does not defend that misuse: it retains history checking only as a separate post-commit check. The fixes are compatible; the absent-hook alternative does not bypass the independent stage-planner guard. | tie | 0.99 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:121 distinguishes input modes, :231 requires the stage-planner guard, :301 contains the hook alternative. |
| Early failing test versus later passing test (X-003) | Best B defence: writing the test immediately before guard wiring meets the usual test-first method. This task has a stricter named rollout order, though. The early requirement to record a baseline failure and the later requirement to make it pass are complementary, not permission to delay creation. | A | 0.99 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:309,313 versus /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:32,36,227. |
| Whether omitted requirements belong in blocking findings (X-004) | B's strongest defence is restraint: its audit mentions the resource limits without inventing a runtime failure. That restraint does not justify omitting required behaviours from the repair list. A identifies missing execution-fact checks, truthful outcomes, resource limits, retained content and test order, each tied to a named requirement. B's audit line is ungraded, not literally a Note finding. | A | 0.99 | Verified: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:153 makes the requirements binding; /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:244,249,278-279,309 names required behaviour and order; /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/reflect/pre-TASK-WF-designSpecR1-20261222-204658-20261222205009/adversarial/adversarial/variant-2-original.md:94 is only an audit observation. |
## Concessions and limits
- Over-graded A findings: none of its nine complete findings under the supplied rule. Narrow the own-evidence claim (R1-1): already-cited files in this future execution are not established, and the acceptance line does have an alternative. The independently verified wrong input mode still blocks. The baseline-order finding (R1-9) changes a named order, so it is not merely style.
- Real B findings conceded: the shared own-evidence and publication gaps (R2-1 and the publication part of R2-3); the missing raw-fixture stop (R2-2); first-line preservation and unknown-kind handling (the other parts of R2-3); the output-path collision, incomplete move integration, weak early guard assertion and missing count source (R2-4 through R2-7), with the qualifications above; both small clarifications (R2-8 and R2-9), with the parser-test grade corrected above.
- Negative evidence: Read found no /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/progress.md. Therefore neither card's claim about this execution's existing ledger citations is verified. Grep found no pytest result-line pattern in the historical prompt used by the calibration finding; Read verified its prompt header and tail, but cannot establish Git tracking.
- I skipped shell commands, tests, runtime measurements and repository changes outside this output, as instructed. The risk is treating source-level contradictions or conditional failure paths as measured execution results; this debate does not establish those results.


## Round 1, Advocate B (opus)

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



## Round 2, Advocate A rebuttal

# Round 2: Rebuttals

### Variant A Rebuttal
This reviews the plan, not an implementation. Blocking follows the supplied rule, not how small the repair is.
Sources re-read: plan, the implementation steps, /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md (P); requirements, the required outcomes and order, /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md (R); design spec, including the earlier-review repairs, /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md (S).

1. **Early failing test: hold Blocking(Decision).** R:306 requires passing checks at each slice's end; R:309 separately requires writing the behavioural test first and recording its base-commit failure; R:313 expressly delays its passing guard assertion until guard wiring. P:227 instead first writes it in that later task. B identifies a scheduling constraint, not permission to discard the named earlier order. Record the baseline failure early and state how it stays outside the ordinary passing checks until wiring; do not require an ordinary collected test to keep failing through intermediate slices. If those requirements need reconciliation, that still changes named order or checks and therefore blocks under this rule, not Medium (R1-9 / C-011).

2. **Reuse and truthful-outcome labels: hold Blocking(Decision) and Blocking(Missing), respectively.** P:93,100 positively says equal identity and bytes reuse the record. R:249 requires execution facts to match too; the fix changes that existing reuse decision. By contrast, P:76,81,107 carries only parts of the outcome checks and omits the broader truthful-outcome and launch-success checks required by R:105. Those missing checks remain Missing. The distinction is an incorrect stated decision versus absent required checks, not different severity (R1-5 and R1-6).

3. **Own-evidence conversion: concede the unconditional impossibility claim; hold narrowed Blocking(Decision).** P:294,301 explicitly allows recording that the hook is not installed and listing raw files left in place. That branch can satisfy the acceptance wording; no actual already-cited logs in this future execution have been established. The independent defect remains: P:121 defines the history input as committed changes, while P:301 uses it to establish pending conversion compliance. Correct that named check to inspect current files; retain history checking separately. Conversion must respect the cited-file refusal. Hook absence does not disable the independently required commit-planner check at P:231 (R1-1).

4. **Carriage-return tests: hold Blocking(Missing), not Note.** S:172 explicitly requires both the parser task and the summarizer task to test a Windows-style CRLF ending and a lone carriage return. P:82 names one raw-carriage-return rejection case; only P:113 expressly supplies both input cases. The missing parser case is a named test deliverable, even though P:76 already states correct behaviour. Clarifying the separate 70,000-line fixture wording remains Note (C-016).

5. **Calibration repair scope: concede the narrower fix.** R:308 requires stopping when derived limits would not refuse raw fixtures. P:45 omits that stop, despite P:67 requiring refusal of the large prompt fixture. Add that stop and its test, Blocking(Missing). My earlier suggestion to exclude raw prompt copies may be a later repair if calibration stops, but it is not necessary to fix this finding and must not silently broaden classification or make all similarly named files saved prompts. Actual tracking and the resulting calibrated limit are not established by this rebuttal (C-004).

6. **Resource limits need a finding: hold Blocking(Missing); accept B's correction.** R:278,279 requires both timed checks and a streaming summarizer's memory bound. P:107,112,121,127 supplies neither those limits nor their verification. A coverage observation is not a repair finding. Keep the missing speed and memory requirements as one explicit finding, not an unsupported blanket claim that all eight non-functional requirements are absent (R1-7).

## Final merged-register grades
| Finding | Final grade | Reason |
|---|---|---|
| Own-evidence completion check (R1-1) | Blocking(Decision), narrowed | Correct the named pending-file check; withdraw unconditional failure and already-cited-file assumptions. |
| Backup-state record validation (R1-2) | Blocking(Decision) | The required accepted write cannot pass with only an allowed-key change. |
| Saved-prompt metadata comparison (R1-3) | Blocking(Decision) | Resolve the conflict between generated headers and the required passing template comparison. |
| Durable raw copy and atomic summary (R1-4) | Blocking(Missing) | Required publication guarantees and their checks are absent. |
| Reuse with matching execution facts (R1-5) | Blocking(Decision) | Correct the explicit bytes-only reuse decision. |
| Truthful outcomes and launch evidence (R1-6) | Blocking(Missing) | Required broader outcome and launch-success checks are absent. |
| Speed and memory limits (R1-7) | Blocking(Missing) | Required numerical bounds and their checks are absent. |
| Review and transcript retained content (R1-8) | Blocking(Missing) | Required retention rules and tests for those two kinds are absent. |
| Baseline failing test written early (R1-9) | Blocking(Decision) | Restore the named earlier order without abandoning passing slice checks. |

## Limits
Skipped shell commands, test execution, measurements and Git inspection. Actual hook installation, existing citations, fixture tracking and calibrated thresholds remain unverified; these are plan defects, not measured runtime failures.


## Round 2, Advocate B rebuttal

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


## Convergence

# Convergence after Round 2

Points scored: 21 (C-001..C-017, X-001..X-004). Agreed on the superior approach: 20. Not agreed: C-016 (grade of the carriage-return parser test: advocate A holds Blocking(Missing), advocate B now holds Medium).

convergence = 20 / 21 = 0.952 (threshold 0.80, default depth standard: Round 3 not needed).


## Per-point scoring matrix

# Per-point scoring matrix after Round 2

Winner key: A = Variant A (haiku analyzer card), B = Variant B (opus qa card), tie = both cards carry the point. Confidence is the orchestrator's reading of the two advocates' stated confidences after Round 2.

| Point | Winner | Conf | Evidence summary | Round 2 state |
|-------|--------|------|------------------|---------------|
| C-001 Task 18 / `--range` | tie | 0.95 | plan 121, 294, 301; both fixes use `--files` before the commit; A narrowed "already cited" to conditional, B accepted | agreed |
| C-002 durable raw then atomic summary | A | 0.90 | requirements 248 and spec 92 step 4; A states the durability rule, B states the temp-file swap; merged into one finding | agreed |
| C-003 `--keep-first`, unknown kind exit 2 | B | 0.90 | requirements 240, 244; A conceded | agreed |
| C-004 raw-fixture stop | B | 0.90 | requirements 308 vs plan 45; A conceded and narrowed the fix | agreed |
| C-005 `cleanup.backup` vs closed key set | A | 0.95 | handoff.py 103, 219, 382, 467-470; B conceded | agreed |
| C-006 header lines vs FINAL comparison | A | 0.70 | qa.md 297; plan 76, 107, 205; B conceded after re-reading | agreed |
| C-007 execution facts in reuse | A | 0.85 | requirements 249 vs plan 93, 100; B conceded | agreed |
| C-008 truthful outcome | A | 0.80 | requirements 105 vs plan 76, 81, 107 | agreed |
| C-009 NFR limits | A | 0.85 | requirements 278-279; B accepted it should be a finding | agreed |
| C-010 review and transcript | A | 0.85 | requirements 118-119 vs plan 107, 112 | agreed |
| C-011 red test first | A | 0.80 | requirements 309, spec 137, plan 32, 227; B withdrew "reasoned deviation" because the plan states no reason | agreed (Blocking) |
| C-012 `range-check.md` | B | 0.80 | plan 274, 294; A accepted, narrowed to a collision | agreed (Medium) |
| C-013 whole-package move | B | 0.60 | requirements 180, plan 222; consumer-unknown | agreed (Medium) |
| C-014 Tasks 11-12 assertion | B | 0.80 | plan 197, 211, 220 | agreed (Medium) |
| C-015 E2 counts source | B | 0.75 | plan 45, 61 | agreed (Medium) |
| C-016 CR cases, 70,000-line wording | B | 0.65 | spec 172 vs plan 82; A holds Blocking(Missing), B now Medium, 70,000-line wording Note | NOT agreed on the CR grade |
| C-017 verdicts on F1 to F6 | tie | 0.95 | identical verdicts | agreed |
| X-001 grade of publication gap | tie | 0.85 | both Blocking(Missing); merged with B's part 1 | agreed |
| X-002 range check role | tie | 0.90 | compatible | agreed |
| X-003 red-test order | A | 0.80 | B conceded Blocking(Decision) | agreed |
| X-004 NFR and sweep grading | A | 0.80 | B accepted | agreed |


## Consensus register

# Consensus after Round 2: merged register

Source: both cards, both Round 1 and both Round 2 files in this folder. Grades follow the reflect rule (Blocking only for a changed decision, order, acceptance check or required behaviour, an absent required deliverable, or safety). Plan path P = `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md`; R = `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md`; S = `source.md` beside P.

| Id | Grade | Task | Defect | Repair | Source findings |
|----|-------|------|--------|--------|-----------------|
| M-01 | Blocking(Decision) | 6, 18 | Task 18 converts cited raw logs but Task 6 refuses `capture --from` for cited files (P:121, 294); its acceptance uses `--range` (commits only, P:301), so pending work-tree files are never examined | Task 18: run `check --files` over every file under `./artifacts/`; convert uncited files; list cited refusals in the closing record and end `partial` with the list; keep the range check as a separate post-commit check; change the acceptance line to match | R1-1, R2-1, F1 |
| M-02 | Blocking(Decision) | 8 | `cleanup.backup` is added only to the writable-key list, but `handoff.py:219` requires `set(cleanup) == _CLEANUP_KEYS` (four keys, `:103`); the constructor is at `:382`, the key list at `:467-470`, re-validation at `:635` | Task 8: also make `backup` an optional fifth key in the validator, constructor and key list (absent means `pending`), accept old four-key records, test the write and read-back | R1-2 |
| M-03 | Blocking(Decision) | 5, 12 | Every summary, the `prompt` kind included, carries the six-line header (P:76, 107) while `qa.md:297` grades every added non-blank line outside slots as `issues`; Task 12 exempts elision lines only (P:205, 213) | Task 12: the header block directly after the start-sha line is not compared; test with a real `capture --kind prompt` output | R1-3 |
| M-04 | Blocking(Missing) | 4, 6 | The durable-before-publish rule and the temp-file `os.replace` swap are absent (R:248, S:92 step 4; P:93, 101 cover only exclusive publish and orphan recovery) | Tasks 4 and 6: sanitized raw copy durable first, then summary to a temp file beside `--out`, then `os.replace`; failure-injection tests at the boundaries | R1-4, R2-3 part 1 |
| M-05 | Blocking(Missing) | 6 | `--keep-first` has no behaviour or test and an unknown `--kind` is not stopped with exit 2 (R:240, 244; P:121) | Task 6: `--keep-first <n>` copies the first n existing lines of `--out` before the header; unknown kind exits 2; one test case each in `tests/evidence/test_capture.py` | R2-3 parts 2, 3 |
| M-06 | Blocking(Missing) | 1 | The stop "would not refuse the raw fixtures" (R:308) is missing from P:45, so the 5,241-line `review-input-T3-A2.md` can set a generic limit above itself and Task 2's refusal acceptance (P:67) cannot be met | Task 1: add the stop for the 5,241-line prompt copy, the 2,000-line `t3-lc1.md` and the 70,000-line PASSED file; do not reclassify `review-input-*.md` | R2-2 |
| M-07 | Blocking(Decision) | 4 | Reuse keys on identity and bytes only (P:93, 100); R:249 makes different execution facts a conflict | Task 4: reuse needs equal argv, exit code and result as well; test same bytes with a different exit code gives `E-EVIDENCE-CONFLICT` | R1-5 |
| M-08 | Blocking(Missing) | 5 | R:105 (exit zero cannot turn failing or unknown output into pass; incomplete diagnostics kept out of launch-success files) is covered only in part (P:76, 81, 107, 121) | Task 5: add the classification rule and tests for exit-zero failing output, unrecognized output, and rejection of incomplete diagnostics as launch success | R1-6 |
| M-09 | Blocking(Missing) | 5, 6 | R:278-279 (staged check under 2 s on 200 files, range under 15 s on 50 commits, 64 MiB on a 50 MB log) appear in no task | Task 5: streaming summarizer memory check; Task 6: the two timing checks on generated fixtures; record measured values in `./artifacts/` | R1-7, coverage_audit of card 2 |
| M-10 | Blocking(Missing) | 5 | `review` and `transcript` bodies (R:118-119) and tests are absent (P:107, 112) | Task 5: review report kept whole within the cap; transcript first and last 30 lines plus every line matching `error|fail|refused` and the result line; one generated-fixture test each | R1-8 |
| M-11 | Blocking(Decision) | 2, 13 | The red behavioural test is written first in S1 in R:309 and S:137 but first in Task 13 (P:227); the plan states no reason | Task 2: write the test and record its failure on the base commit; keep it out of the passing suite with a strict expected-failure mark; Task 13 removes the mark | R1-9 |
| M-12 | Medium | 16, 18 | Both write `./artifacts/range-check.md` (P:274, 294) | Task 16 writes `./artifacts/range-check-pr.md` | R2-4 |
| M-13 | Medium | 13 | The stage-plan check never says how an unchanged whole-package move is detected (R:180; P:222); consumer-unknown | Task 13: state the rule (blob equal to the blob of a deleted path in the same commit paths) and add a move case to the stage-plan test | R2-5 |
| M-14 | Medium | 11, 12 | Their `vcs stage-plan returns ok` assertion passes before Task 13 adds the check (P:197, 211, 220) | Tasks 11, 12: also assert `check --files` over the package exits 0 | R2-6 |
| M-15 | Medium | 1, 2, 12 | E2 needs the template line and slot counts (P:61) with no named source | Task 1 records them from the reviewer template in `qa.md`; Task 12 adds a recompute test | R2-7 |
| M-16 | Medium | 3 | Task 3 tests one raw-CR case where S:172 asks a CRLF line and a lone CR (P:82); judge ruling Medium (advocate A holds Blocking; to the parser both are raw CR bytes) | Task 3 acceptance: one case each | R2-8 |
| M-17 | Note | 1 | "70,000-line file under a prose heading refused as raw" (P:51) needs "pytest PASSED lines" for the classifier | wording | R2-9 |
| M-18 | Note | Constraints | Slice commits (P:27-37) differ from R:306 but follow S:163 | recorded only | F2 |
| M-19 | Note | 6 | Task 6 is broad but each part has an acceptance line | recorded only | F4 |
| M-20 | Note | 6 | `--staged`, `--range`, `--files`, `--limits` have no combination rule | recorded only | F5 |

Coverage-audit remarks, not graded: the CI job is "advisory for one week" in R:313 and "protects a merge only when the owner makes it required" in P:267; spec test file names differ from the plan's (the spec marks them PROPOSED); four matrix mis-mappings of the coverage map (INF-018, INF-050, INF-017, INF-032) point at the wrong task but each defect is covered by the finding above or by a later task. F3 (no allow-list refusal test) is dismissed: `tests/issue_pipeline/test_handoff.py:484-486` and `test_handoff_cli.py:210-212` exist.

Verdict: FAIL. Counts: blocking 11, label_high 0, medium 5, note 4. Unresolved: M-16 grade (advocate A: Blocking; ruling: Medium).


## Invariant probe

# Invariant probe (Round 2.5), second review

Method: after Round 2, list the assumptions the merged repairs (M-01..M-11 in `rounds/consensus-after-round2.md`) rest on, in five categories, and check each against the files. Checked with Read and Grep only; nothing was run.

| ID | Category | Assumption | Severity | Status | How it is handled |
|----|----------|-----------|----------|--------|-------------------|
| INV-001 | guard_conditions | After Task 8 adds `cleanup.backup`, handoff records already on disk (four cleanup keys, `.dev/issues/*/candidates.json` style files are not records, but the closed set is checked on every `validate_record` call, `handoff.py:219`, and the mark path re-validates at `:635`) still validate | HIGH | ADDRESSED | M-02 fix: `backup` is an optional fifth key (absent means `pending`), the constructor at `handoff.py:382`, the writable-key list at `:467-470` and the validator at `:219` accept both shapes, one test reads an old four-key record |
| INV-002 | state_variables | The run that executes the repaired plan behaves like the finished feature; its own raw logs reach the end commit under the old protocol | HIGH | ADDRESSED | M-01 fix: Task 18 runs `check --files` over the package's `./artifacts/`, converts uncited files, lists cited refusals, and ends the run `partial` with the list when any remain (a worker run has no owner to ask, so the stop is the `partial` outcome of the worker contract) |
| INV-003 | interface_contracts | A saved prompt keeps the header block where `qa.md:297` can skip it | MEDIUM | ADDRESSED | M-03 fix: Task 12 names the block (the `argv:` to `raw:` header lines of Task 3, directly after the start-sha line) as not compared, and tests a real `capture --kind prompt` output |
| INV-004 | count_divergence | Moving the red test to Task 2 leaves the slice map, `Depends on:` lines and Task 13 acceptance consistent | MEDIUM | ADDRESSED | M-11 fix: edit only Task 2 and Task 13 text; no task is added or renumbered; the test carries a strict expected-failure mark until Task 13 removes it |
| INV-005 | collection_boundaries | "Execution facts" in the reuse rule has a fixed meaning | MEDIUM | ADDRESSED | M-07 fix names them: argv, exit code and result; a same-bytes different-exit-code case is the test |
| INV-006 | sufficiency_challenge | The NFR timing and memory tests are stable on a CI runner | MEDIUM | ACCEPTED | M-09 fix uses generated fixtures (200 staged files, 50 commits, a 50 MB log) and records measured values in `./artifacts/`; a slow runner could fail a bound, the plan says to stop and report instead of loosening it |
| INV-007 | sufficiency_challenge | The repairs fit inside the deep-depth rules (6 to 12 phases, contiguous task numbers, `Depends on:` lower only, no checkbox or numbered lines) | MEDIUM | ADDRESSED | Rule for the reviser: add text inside existing tasks only; re-run the Wave 3 gate greps on the copy |
| INV-008 | guard_conditions | `review-input-T3-A2.md` is tracked and has 5,241 lines, so the new Task 1 stop can fire | HIGH | ADDRESSED | Advocate B found its name in this worktree's git index file; advocate A read line 1 and line 5241 of the file; the plan's own Task 2 acceptance already names the 5,241-line file |

HIGH items: INV-001, INV-002, INV-008. UNADDRESSED HIGH items: none.
