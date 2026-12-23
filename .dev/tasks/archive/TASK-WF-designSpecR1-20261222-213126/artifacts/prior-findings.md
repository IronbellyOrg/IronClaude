```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.68
citations_total: 122
citations_revalidated: 122
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
verdict: FAIL
finding_counts: {blocking: 11, label_high: 0, medium: 5, note: 4}
```

> **Zero-drop flag.** The evidence validator dropped 0 of 122 citations. A zero-drop pass on a report this size is an audit flag, not a clean signal (`zero-drop-flag: true`): the validators were sonnet-class agents, the citation list was built by the orchestrator, 55 of the 122 are one-line spec quotes, and the same quotes were also matched against the cited lines by a script (`artifacts/quote-check.json`, 122 of 122 held) before the agents read them.
> **Citation budget.** 122 citations exceed the 20 of the default full-re-read bound; all 122 were re-Read by choice (`full_reread`), in three validator shares of 41, 41 and 40.

# Reflect report (UC-1, pre-execution): plan TASK-WF-designSpecR1-20261222-204658 against its design spec

## In plain words

Background: This is the second automated review of the plan to keep bulky test and CI evidence out of git commits (issue 1591). The first plan failed its review and was replaced by this 18-task version; this version was checked against the revised design spec and the merged requirements before anyone runs it. Two reviewers on different model classes read the plan, a debate settled their disagreements, and a separate fault-finder probed the proposed repairs.
What each answer does: No answer needed from a person. The verdict is FAIL: 11 Blocking findings, 5 Medium and 4 Notes. `/sc:workflow` reads this report next and repairs the plan on a copy (a second review routes to the surgical repair, not to a new regeneration); nothing in the plan was changed by this review.
Risks: The review rests on reading, nothing was run. One finding (M-13) depends on a mechanism nobody ran and is marked `[INFERRED]`. Reviewer 1 reported itself as a different model than the one it was pinned to; its findings were checked line by line instead of being taken on its word, and all that were opened held. The grade of one Medium finding (M-16) is still disputed (see Unresolved in the register).

## Run summary

- Mode and inputs: `--mode pre`; spec `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md`; tasklist `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md`. Input tree hash cc1b06de...f4a9b9a5 (2 files); no drift at Wave 5 (both file hashes re-computed and equal to the snapshot).
- Tier decision (`artifacts/tier_decision.yaml`): Tier 1 card calibrated at C = 0.68; the parse-density guard fired (55 inferred rows against 4 parsed ids), which forbids a Tier 1 stop; rule 4 fired (S_domains = 5); Tier 2.
- Tier 2 engine: requested `panel` (the default), effective `legacy`: `superclaude review panel resolve --template @wonsol --env anthropic-only --hard-exclude-class sonnet --strict-distinct` returned ExclusionExhausted for the anchor slot (rule D4). Reviewers after removing the executor class (sonnet): reviewer 1 analyzer on haiku (claude-gw-tier2), reviewer 2 qa on opus (claude-gw-tier1a). Model-class diversity full (3 aliases), vendor diversity single, calibrator class sonnet (disjoint from the reviewers; it equals the executor class).
- Identity: reviewer 1 self-reported "OpenAI ChatGPT" against its pin (`identity_mismatch_suspected`); reviewer 2 matched its pin.
- Calibration (blind): Tier 1 card 0.68; reviewer cards 0.70 and 0.87.
- Adversarial merge (`sc-adversarial-protocol`, Mode A, depth standard): convergence 0.952 (20 of 21 points), base Variant A by tiebreaker level 1 (10 points to 7), status success, invariant probe passed (8 rows, no unaddressed HIGH item). Merged register: `adversarial/merged-output.md`.
- Coverage: parsed ids 4 of 4 matched (`coverage_pct` 1.0); union 55 of 59 (`coverage_pct_union` 0.9322); `S_dev_density` 0.0678. The four unmatched rows were read one by one and are lexical misses: INF-005 (candidate-tree re-check) is the candidate-tree test case at plan line 228; INF-034 (slice order S4, S5, S6) is the slice map in the plan's Constraints; INF-037 (guard tasks after producer tasks) is Task 13 depending on Task 12; INF-047 (the task that registers `evidence` updates the roster test) is in Task 6.
- Verification run: not applicable in UC-1 (no diff); `verification_ran: false`.

## Findings

11 Blocking, 5 Medium, 4 Note. Each finding is a deviation of the plan from its spec or requirements, or a defect that stops the plan from reaching its stated outcome. Ids M-01 to M-20 are the ids of the merged register; the full claim, all citations, repair text and any dissent are there.

### Finding M-01: The closing task cannot convert or check this run's own raw logs

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:121
- **Mapped task:** Task 6, 18 (R1-1 (reviewer 1), R2-1 (reviewer 2), F1 (Tier 1))
- **Grade:** Blocking(Decision)
- **Claim:** Task 18 converts this run's raw logs with `capture --from`, but Task 6 makes that command refuse any file a ledger or brief already cites, so a cited log cannot be converted. The acceptance check uses `--range`, which reads commits only, so raw logs still sitting uncommitted in the work tree are never examined and the check can exit 0 while they remain. Whether the logs are cited yet depends on the run's ledger, so the first half is conditional; the range-versus-work-tree mismatch blocks either way.
- **Evidence:** "refusing `cited-evidence` for a path named by a ledger `evidence=` or `notes@` token" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:121, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** In Task 18, run `superclaude evidence check --files` over every file under `./artifacts/`; convert uncited files with `capture --from`; list each cited refusal in the closing record and end the run `partial` with that list (a worker run has no owner to ask, so the `partial` outcome is the stop; INV-002). Keep the `--range` check as a separate post-commit check and say it is not proof of the pending conversion. Change the acceptance line to match, keeping the existing alternative that states the hook is not installed. Old files are not rewritten, and citations into old logs stay valid (requirements line 124).

### Finding M-02: Task 8's new backup key would still be refused by the record validator

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:153
- **Mapped task:** Task 8 (R1-2 (reviewer 1))
- **Grade:** Blocking(Decision)
- **Claim:** Task 8 adds `cleanup.backup` only to the list of keys `handoff-mark` may write. The record validator requires the cleanup object's keys to equal the closed set of four (`claim`, `reason`, `by`, `at`, defined at `handoff.py:103`), so the write is refused as `bad-cleanup` and Task 8's own acceptance check cannot pass. The mark path re-validates the record at `handoff.py:635`, so the refusal also hits the write path.
- **Evidence:** "Add `cleanup.backup` to the allow-list of `handoff-mark` keys" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:153, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** In Task 8, make `backup` an optional fifth key of the cleanup object: the validator (`handoff.py:219`), the constructor (`:382`) and the writable-key list (`:467-470`) accept both shapes, with an absent key meaning `pending`; the four existing keys stay as they are. Accept records already on disk that hold four keys (INV-001). Name the four values `verified`, `pending`, `failed` and `local-only`. Add a test that writes `cleanup.backup=pending` and reads it back, and one that reads an old four-key record.

### Finding M-03: The summary header block would fail the final template comparison for saved prompts

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:76
- **Mapped task:** Task 5, 12 (R1-3 (reviewer 1))
- **Grade:** Blocking(Decision)
- **Claim:** Every summary, the `prompt` kind included, carries the six-line header of Task 3. The final review rule grades any added non-blank line outside the slots as `issues`, and Task 12 exempts elision lines only, so a correctly produced prompt summary fails the comparison its own acceptance line promises to pass.
- **Evidence:** "The header lines, in order after any caller-kept first lines, are `argv:`" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:76, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** In Task 12, state that the header block directly after the start-sha line (the `argv:` to `raw:` lines of Task 3) is not compared with the template, and add a test that runs the comparison over a real `capture --kind prompt` output (INV-003). Change only Task 12 text; the qa.md sentence already named there carries the rule.

### Finding M-04: No durable-raw-first rule and no temp-file swap for the summary

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:93
- **Mapped task:** Task 4, 6 (R1-4 (reviewer 1), R2-3 part 1 (reviewer 2))
- **Grade:** Blocking(Missing)
- **Claim:** The requirements say the sanitized raw copy must be durable before the summary is published atomically, and the design spec says the summary goes to a temp file beside `--out` and is swapped in with `os.replace`. The plan has only exclusive creation, orphan recovery and a summary written straight to `--out`, so a crash can leave a partial summary or a summary whose raw copy is not safely stored.
- **Evidence:** "sanitizes in staging and publishes the final record exclusively" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:93, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** In Tasks 4 and 6, state the order: the sanitized raw copy is made durable first, then the summary is written to a temp file beside `--out`, then swapped in with `os.replace`. Add failure-injection tests at each boundary (after staging, after the raw rename, before and after the swap). Keep the existing orphan recovery text of Task 4.

### Finding M-05: `--keep-first` has no behaviour or test, and an unknown kind is not stopped

- **Location:** .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:240
- **Mapped task:** Task 6 (R2-3 parts 2 and 3 (reviewer 2); reviewer 1 did not raise it)
- **Grade:** Blocking(Missing)
- **Claim:** Task 6 lists `--keep-first <n>` in the command line but never says what it does, and nothing says an unknown `--kind` exits 2. None of Task 6's acceptance lines would fail if either behaviour were missing, and Task 10 routes launch evidence through `capture`.
- **Evidence:** "`--keep-first` copies the existing first lines of `--out` (the LC shape) before the header." (.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:240, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** In Task 6, state that `--keep-first <n>` copies the first n existing lines of `--out` before the header (the launch shape Task 3 already accepts) and that an unknown `--kind` exits 2. Add one test case for each to `tests/evidence/test_capture.py`.

### Finding M-06: Task 1 lacks the stop for a limit that would not refuse the raw fixtures

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:45
- **Mapped task:** Task 1 (R2-2 (reviewer 2); reviewer 1 did not raise it)
- **Grade:** Blocking(Missing)
- **Claim:** The requirements stop the rollout when a derived limit "would not refuse the raw fixtures", and Task 1 omits that stop. The saved prompt copy `review-input-T3-A2.md` (5,241 lines, tracked under the done package folder) matches no kind name and has no pytest result lines, so it falls into the unknown-kind sample and the generic limit can land above 5,241 lines. Task 2 then cannot meet its own acceptance line that refuses that file.
- **Evidence:** "when a derived limit would refuse a verified legitimate file, when it is not below the median size of the excluded raw files for that kind, or when an output has too few samples" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:45, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** In Task 1, add the stop "a derived limit does not refuse the raw fixtures" and name the three fixtures: the 5,241-line prompt copy, the 2,000-line `t3-lc1.md` and the 70,000-line file of pytest PASSED lines. Do not reclassify `review-input-*.md` as a saved prompt (that second repair sentence of reviewer 2 is dropped as over-reach). The file is tracked and has 5,241 lines, so the new stop can fire (INV-008).

### Finding M-07: Reuse of an earlier capture ignores the execution facts

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:93
- **Mapped task:** Task 4 (R1-5 (reviewer 1))
- **Grade:** Blocking(Decision)
- **Claim:** Task 4 reuses the first completed record when the identity and the bytes match. The requirements also make different execution facts a conflict, so the same output with a different exit code would reuse an earlier, wrong result.
- **Evidence:** "the same identity and bytes reuse the first completed record, and different bytes stop with the code `E-EVIDENCE-CONFLICT`" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:93, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** In Task 4, require equal bytes and equal execution facts (argv, exit code and result, as named in INV-005) before reuse; a difference in any of them stops with `E-EVIDENCE-CONFLICT`. Add a test: same bytes with a different exit code gives `E-EVIDENCE-CONFLICT`.

### Finding M-08: The rule that exit zero cannot turn a bad outcome into a pass is covered only in part

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:81
- **Mapped task:** Task 5 (R1-6 (reviewer 1))
- **Grade:** Blocking(Missing)
- **Claim:** The requirements say a process exit of zero cannot turn a failing outcome, an unknown reading or an incomplete capture into a pass, and that incomplete diagnostics are kept out of launch-success files. The plan carries only the `complete: no` with `result: pass` check and the pytest exit 5 rule.
- **Evidence:** "a summary whose header pairs `complete: no` with `result: pass` is refused" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:81, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** In Task 5, add the classification rule (an exit code of zero never makes failing, unrecognized or incomplete output `pass`) and tests for exit-zero failing output, unrecognized output, and rejection of incomplete or interrupted diagnostics as launch-success evidence.

### Finding M-09: The speed and memory limits appear in no task

- **Location:** .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:278
- **Mapped task:** Task 5, 6 (R1-7 (reviewer 1); the coverage audit of reviewer 2 raised the same gap)
- **Grade:** Blocking(Missing)
- **Claim:** The requirements fix two time limits (`check --staged` under 2 s on a 200-file index, `--range` under 15 s on 50 commits) and one memory limit (summarizers use at most 64 MiB on a 50 MB log). No task carries them, and the Task 5 fixtures test caps and content only.
- **Evidence:** "`check --staged` finishes in under 2 s on a 200-file index, and `--range` in under 15 s on 50 commits." (.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:278, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** In Task 5, add a streaming memory check on a generated 50 MB log with a 64 MiB ceiling. In Task 6, add the two timing checks on generated fixtures (200 staged files, 50 commits). Record the measured values in `./artifacts/`. If a slow runner fails a bound, the plan says to stop and report, not to loosen the bound (INV-006).

### Finding M-10: The `review` and `transcript` summary bodies and their tests are missing

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:107
- **Mapped task:** Task 5 (R1-8 (reviewer 1))
- **Grade:** Blocking(Missing)
- **Claim:** Task 5 lists `review` and `transcript` in the registry but gives no rule for what each keeps, and its tests cover only the other five kinds. The executor can finish the registry without keeping the review decisions or the transcript context the requirements demand.
- **Evidence:** "one registry mapping kind to summarizer for `pytest`, `lint`, `command`, `diff`, `prompt`, `review` and `transcript`" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:107, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** In Task 5, specify the two bodies: `review` keeps the report whole within the cap; `transcript` keeps the first and last 30 lines, every line matching `error|fail|refused` in any case, and the result line. Add one generated-fixture test for each.

### Finding M-11: The red test is written in Task 13, not first in the kernel slice

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:32
- **Mapped task:** Task 2, 13 (R1-9 (reviewer 1); reviewer 2 did not raise it)
- **Grade:** Blocking(Decision)
- **Claim:** The requirements and the design spec put the behavioural red test (a test that fails on the base commit) first in the first kernel slice. The plan writes it first only in Task 13, which belongs to the guard-wiring slice, and gives no reason for the changed order.
- **Evidence:** "| S1 | policy, parser, capture command | Tasks 2 to 6 |" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:32, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** In Task 2, write the test and record its failure on the base commit; keep it out of the passing default suite with a strict expected-failure mark until Task 13 removes the mark, so no intermediate state has a failing default suite (INV-004). Reword the Task 13 acceptance line so it reuses the test instead of writing it. Edit only Task 2 and Task 13 text; add no task, renumber nothing and leave every `Depends on:` line as it is.

### Finding M-12: Task 16 and Task 18 write the same range-check file

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:267
- **Mapped task:** Task 16, 18 (R2-4 (reviewer 2))
- **Grade:** Medium
- **Claim:** Both tasks write `./artifacts/range-check.md`. Task 16 writes it through `capture`, so it is a summary that Task 16 cites; Task 18 later rewrites or appends to the same file, which changes the lines behind Task 16's citation.
- **Evidence:** "the task records the refusal in `./artifacts/range-check.md` and stops for the owner" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:267, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** In Task 16, write `./artifacts/range-check-pr.md` in both the body text and the acceptance line. Task 18 keeps `./artifacts/range-check.md`.

### Finding M-13: The stage-plan check does not say how an unchanged whole-package move is recognised

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:222
- **Mapped task:** Task 13 (R2-5 (reviewer 2))
- **Grade:** Medium
- **Claim:** [INFERRED] Task 13 skips absent paths, but never says how the check learns that a blob was moved unchanged in a whole-package move, which the requirements exempt, and no Task 13 test covers a move. The move is tested only in the policy and range tests of Task 2 and Task 6. No caller that depends on this was confirmed (consumer-unknown).
- **Evidence:** "A path of `commit_paths` that is absent or a directory is skipped by this check (other rules own it)." (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:222, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** In Task 13, state the rule: a commit path counts as moved unchanged when its blob equals the blob of a deleted path in the same `commit_paths`. Add a whole-package move case to `tests/vcs/test_stage_plan_bulky_evidence.py`.

### Finding M-14: Tasks 11 and 12 assert `stage-plan returns ok` before any evidence check exists

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:197
- **Mapped task:** Task 11, 12 (R2-6 (reviewer 2))
- **Grade:** Medium
- **Claim:** The acceptance lines of Tasks 11 and 12 assert that `vcs stage-plan` over the package returns `ok`, but the stage planner gets its evidence check only in Task 13. Until then the assertion passes whether or not raw output leaked into the package.
- **Evidence:** "`vcs stage-plan` over the package returns `ok`" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:197, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** In Tasks 11 and 12, also assert that `superclaude evidence check --files` over the package exits 0.

### Finding M-15: No named source for the template line count and slot count in rule E2

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:61
- **Mapped task:** Task 1, 2, 12 (R2-7 (reviewer 2))
- **Grade:** Medium
- **Claim:** Rule E2 refuses a prompt copy longer than the template line count plus one line per slot plus the margin. Task 1 measures only the margin, the policy module may not read files, and no task says where the two counts come from, so the executor would hardcode a number that drifts when the reviewer template changes.
- **Evidence:** "refused when longer than the template line count plus one line per slot plus the margin" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:61, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** In Task 1, record the template line count and slot count from the reviewer template in `sc-implement-protocol/refs/qa.md`. In Task 2, state that both counts are constants in the limit table. In Task 12, add a test that recomputes them from `qa.md` and compares.

### Finding M-16: Task 3 tests one carriage-return case where the design asks for two

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:82
- **Mapped task:** Task 3 (R2-8 (reviewer 2, regraded from Note to Medium after the debate); the reviewer 1 side argued Blocking(Missing))
- **Grade:** Medium
- **Claim:** Task 3 tests "a raw CR byte" once, while the design spec asks the parser task and the summarizer task each to test a CRLF line and a lone CR. Task 5 already has both cases. To the parser both are raw CR bytes, so behaviour is the same and the gap is test separation. The grade is disputed; see Unresolved.
- **Evidence:** "with a raw CR byte" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:82, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review). Dissent: advocate A held Blocking(Missing); the ruling is Medium.
- **Default remediation:** In the Task 3 acceptance line, change "with a raw CR byte" to "with a CRLF line or a lone CR byte (one case each)".

### Finding M-17: Task 1 acceptance says "refused as raw" for a file the script only classifies

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:51
- **Mapped task:** Task 1 (R2-9 (reviewer 2))
- **Grade:** Note
- **Claim:** Task 1's acceptance says a "70,000-line file under a prose heading" is refused as raw, but the script only classifies files, and its raw rule covers that file only if the fixture holds pytest result lines, which the line does not say.
- **Evidence:** "a 70,000-line file under a prose heading refused as raw" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:51, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** Wording only. In the Task 1 acceptance line, say "a 70,000-line file of pytest PASSED lines under a prose heading classified raw-role".

### Finding M-18: Slice commits differ from the requirements but follow the design spec

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:27
- **Mapped task:** Task Constraints (F2 (Tier 1); both cards graded it Note)
- **Grade:** Note
- **Claim:** The plan says a slice is its own commit only when the person typed `--commit-tasks` (at most 3 tasks per commit). The requirements say each slice is its own commit. The plan follows the design spec's first-review revision, so the clash comes from the spec, not from the plan. Recorded only.
- **Evidence:** "A slice becomes its own commit only when the person typed `--commit-tasks` for the run" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:27, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** None; recorded only.

### Finding M-19: Task 6 is broad, but each part has an acceptance line

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:121
- **Mapped task:** Task 6 (F4 (Tier 1); both cards agreed on Note)
- **Grade:** Note
- **Claim:** Task 6 holds the `capture` command in two modes, `check` with four inputs, the policy lookup and the roster update. It is large but doable, and its acceptance lines cover each part. Recorded only.
- **Evidence:** "Create `src/superclaude/cli/evidence/cli.py` with the click group `evidence` and two verbs" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:121, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** None; recorded only.

### Finding M-20: No combination rule for the four `check` inputs

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:121
- **Mapped task:** Task 6 (F5 (Tier 1); both cards agreed on Note)
- **Grade:** Note
- **Claim:** `--staged`, `--range`, `--files` and `--limits` have no rule for combining them and no stated behaviour for a call with none. The design spec shows `--staged` and `--range` as alternatives, which implies they exclude each other. The plan's named callers each pick one mode, so no affected caller was confirmed (consumer-unknown). Recorded only.
- **Evidence:** "`check` takes `--staged` (the index against HEAD), `--range <a>...<b>`" (.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:121, re-Read 2026-12-22)
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review).
- **Default remediation:** None; recorded only.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Pure policy: rule table, kind registry, summary-header check; stdlib only, no I/O | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:15 | matched Task 2 (containment 0.615) |
| INF-002 | `superclaude evidence` CLI group: `capture` and `check` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:16 | matched Task 6 (containment 1.000) |
| INF-003 | Secret-pattern copy plus parity test | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:17 | matched Task 4 (containment 0.800) |
| INF-004 | stage-plan check over the assembled commit paths | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:18 | matched Task 13 (containment 1.000) |
| INF-005 | candidate-tree re-check | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:19 | unmatched (best Task 13 at 0.500) |
| INF-006 | pre-commit local hook `dev-evidence-guard` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:20 | matched Task 15 (containment 1.000) |
| INF-007 | offline CI job `evidence-guard` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:21 | matched Task 16 (containment 1.000) |
| INF-008 | `/sc:pr-submit` pre-PR range check | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:22 | matched Task 16 (containment 0.800) |
| INF-009 | executor check points before a citation is written | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:23 | matched Task 11 (containment 1.000) |
| INF-010 | archive: spool is one never-droppable unit per owner folder | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:24 | matched Task 7 (containment 1.000) |
| INF-011 | pytest default verbosity | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:26 | matched Task 9 (containment 1.000) |
| INF-012 | Rule order: E4 first (spool path), then E2 (prompt globs), then E1 | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:42 | matched Task 2 (containment 0.700) |
| INF-013 | never carries file content | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:42 | matched Task 2 (containment 1.000) |
| INF-014 | The check adds a new refusal reason `bulky-evidence` with this contract: | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:46 | matched Task 13 (containment 0.714) |
| INF-015 | pathless mode commits the index (line 1357 (V)), so size comes from the index blob | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:49 | matched Task 13 (containment 0.700) |
| INF-016 | The same function runs again in `plan_ledger(..., candidate=True)` over the blobs of `candidate_tree` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:51 | matched Task 13 (containment 0.700) |
| INF-017 | The check reads files only; it never writes | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:52 | matched Task 11 (containment 1.000) |
| INF-018 | `bulky-evidence-cited` is excluded and stays an owner stop. | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:58 | matched Task 1 (containment 0.600) |
| INF-019 | superclaude evidence check   --staged \| --range <a>...<b> [--limits <file>] | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:65 | matched Task 6 (containment 1.000) |
| INF-020 | `check` returns 0 allow, 1 refuse, 2 cannot decide | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:68 | matched Task 6 (containment 0.889) |
| INF-021 | a missing file STOPs with `E-EVIDENCE-POLICY-MISSING` and never falls back to writing raw output | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:68 | matched Task 6 (containment 0.800) |
| INF-022 | `capture` runs `git check-ignore -q` on the target before the first byte and refuses `spool-not-ignored` otherwise. | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:74 | matched Task 4 (containment 0.833) |
| INF-023 | Root `.gitignore` gains `.dev/evidence/` after line 92 with a comment line; lines 85-92 stay as they are. | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:74 | matched Task 15 (containment 0.692) |
| INF-024 | Consistency rules in `parse_summary_header`: `complete: no` never with `result: pass` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:88 | matched Task 3 (containment 0.875) |
| INF-025 | A lock file `.dev/evidence/<owner-id>/.<identity>.lock` (create-exclusive) serialises one writer. | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:92 | matched Task 4 (containment 0.800) |
| INF-026 | A spool file with no summary is recovered by the next `capture` for the same identity as an `interrupted` summary with `complete: no` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:92 | matched Task 4 (containment 0.909) |
| INF-027 | `split_for_limit` moves that unit to the fixed list | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:96 | matched Task 7 (containment 0.600) |
| INF-028 | The archive log line reports spool files and bytes per owner. | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:96 | matched Task 7 (containment 1.000) |
| INF-029 | one sentence naming the `bulky-evidence` reason | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:113 | matched Task 13 (containment 1.000) |
| INF-030 | No primitive names a `src/superclaude/` path (CLAUDE.md rule); skills name `superclaude evidence ...` only. | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:115 | matched Task 8 (containment 0.833) |
| INF-031 | Regression gate: `make test`, `make lint`, `make verify-sync`. | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:126 | matched Task 11 (containment 0.667) |
| INF-032 | no file under `src/superclaude/hooks/` changes | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:131 | matched Task 2 (containment 0.714) |
| INF-033 | the check must run before that cap so a refusal is not masked as `too-many-paths` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:133 | matched Task 13 (containment 0.778) |
| INF-034 | S4 `/sc:implement` and `/sc:workflow` protocol text with pins and mirrors, G0; S5 G2/G2b, G1, G4, then G3; S6 other producers | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:137 | unmatched (best Task 3 at 0.167) |
| INF-035 | Each slice passes `make test`, `make lint`, `make verify-sync` on its own. | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:137 | matched Task 2 (containment 0.714) |
| INF-036 | `tests/vcs/test_stage_plan_bulky_evidence.py` (red first | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:126 | matched Task 13 (containment 0.800) |
| INF-037 | the guard tasks are numbered after the producer tasks and depend on the last producer task | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:157 | unmatched (best Task 13 at 0.500) |
| INF-038 | make any byte-identity acceptance line conditional on a tracked copy | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:158 | matched Task 12 (containment 0.714) |
| INF-039 | A task edits both files, copies them to their tracked plugin mirrors and adds a wording test. | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:159 | matched Task 12 (containment 0.692) |
| INF-040 | Each output is either a number or an explicit insufficient-samples stop. | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:160 | matched Task 1 (containment 0.833) |
| INF-041 | a reader whose raw bytes are gone returns `unavailable`, never `pass` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:161 | matched Task 3 (containment 0.889) |
| INF-042 | A test shows that `saved-paths.txt` of an archive with an ignored spool lists every protected spool member with its original path | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:162 | matched Task 7 (containment 1.000) |
| INF-043 | requires `make test`, `make lint` and `make verify-sync` to pass at the end of each slice | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:163 | matched Task 11 (containment 0.625) |
| INF-044 | a brief that cites only `attempt-<k>.md` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:164 | matched Task 12 (containment 1.000) |
| INF-045 | an input for files that were written but are not staged (`--files <path>...`, which reads the work-tree bytes) | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:165 | matched Task 6 (containment 0.889) |
| INF-046 | skips a path of `commit_paths` that is absent or a directory, and caps the refusal detail at `LIST_CAP` lines | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:166 | matched Task 13 (containment 0.800) |
| INF-047 | The task that registers `evidence` updates that test in the same task so the suite stays green. | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:167 | unmatched (best Task 13 at 0.556) |
| INF-048 | The closing task states that each raw log of this package is converted with `capture --from` before the commit | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:168 | matched Task 18 (containment 0.800) |
| INF-049 | the parser and the summarizer tasks state this rule and test a CRLF line and a lone CR | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:172 | matched Task 3 (containment 0.700) |
| INF-050 | record the refusal and stop for the owner | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:173 | matched Task 4 (containment 0.750) |
| INF-051 | tests the lookup order with sentinel copies and the `E-EVIDENCE-POLICY-MISSING` stop with an empty home folder | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:174 | matched Task 6 (containment 0.900) |
| INF-052 | the archive task updates it and `tests/commands/test_worktrees_command.py`, which reads that file | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:175 | matched Task 7 (containment 0.875) |
| INF-053 | Name the docs example `docs/developer-guide/test-suite-and-ci.md` line 89 (`--collect-only -qq`) in the pytest verbosity task | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:179 | matched Task 9 (containment 0.833) |
| INF-054 | Drop the clause "only if not already allowed" for `cat-file -s` | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:180 | matched Task 13 (containment 0.625) |
| INF-055 | Name `E-EVIDENCE-CONFLICT` in the capture task | .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:181 | matched Task 4 (containment 0.750) |

Postscript: no inferred row was dropped by the evidence validator (55 of 55 held).

## Repair constraints for the plan reviser

These bind the reviser who repairs the plan from this register.

- Add text inside existing tasks only. Add no task, renumber nothing, and leave every `Depends on:` line, every phase heading and the slice table as they are (INV-004, INV-007).
- Keep every Wave 3 gate rule: the deep-depth limits (6 to 12 phases, contiguous task numbers, `Depends on:` pointing only to lower tasks), no checkbox lines, no numbered lines, no requirement id outside a `Covers:` line, no package-folder prefix. After the repairs, re-run the Wave 3 gate greps on the repaired copy (INV-007).
- Quote none of the review text into the plan. Do not copy finding ids (M-01 to M-20, R1-x, R2-x, F1 to F6), grades, or sentences of this register into the plan; write each repair as the plan's own wording.
- Write no absolute path in the plan. Use package-relative `./...` or repo-relative paths only, as the plan's own constraints say.
- Repair the 11 blocking findings and the 5 medium findings. M-17 is a one-line wording fix. M-18, M-19 and M-20 need no plan change.
- Invariants that shape the repairs:
  - INV-001: the new `backup` key is optional; records on disk with four cleanup keys must still validate (M-02).
  - INV-002: the run that executes the repaired plan writes its own raw logs under the old protocol, so the closing task must handle them; a worker run has no owner to ask, so the stop is the `partial` outcome with the list of cited refusals (M-01).
  - INV-003: the header block of a saved-prompt summary must be named as not compared, and tested on a real `capture --kind prompt` output (M-03).
  - INV-004: the red test moves to Task 2 behind a strict expected-failure mark that Task 13 removes; no task is added or renumbered (M-11).
  - INV-005: "execution facts" in the reuse rule means argv, exit code and result (M-07).
  - INV-006: the timing and memory checks use generated fixtures; if a runner is too slow the plan says to stop and report, never to loosen a bound (M-09).
  - INV-007: the repairs fit inside the deep-depth rules; see the second bullet.
  - INV-008: `review-input-T3-A2.md` is tracked and has 5,241 lines, so the new Task 1 stop can fire (M-06).

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 122` = 0.01

## Recommendations

### Recommendation R-001: The closing task cannot convert or check this run's own raw logs

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** In Task 18, run `superclaude evidence check --files` over every file under `./artifacts/`; convert uncited files with `capture --from`; list each cited refusal in the closing record and end the run `partial` with that list (a worker run has no owner to ask, so the `partial` outcome is the stop; INV-002). Keep the `--range` check as a separate post-commit check and say it is not proof of the pending conversion. Change the acceptance line to match, keeping the existing alternative that states the hook is not installed. Old files are not rewritten, and citations into old logs stay valid (requirements line 124).
- **Verifier:** Read Task 18: it runs `check --files` over `./artifacts/`, converts uncited files, ends `partial` with the cited refusals, and keeps the range check as a separate post-commit check.
- **Linked deviation(s):** M-01
- **Priority:** P0

### Recommendation R-002: Task 8's new backup key would still be refused by the record validator

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** In Task 8, make `backup` an optional fifth key of the cleanup object: the validator (`handoff.py:219`), the constructor (`:382`) and the writable-key list (`:467-470`) accept both shapes, with an absent key meaning `pending`; the four existing keys stay as they are. Accept records already on disk that hold four keys (INV-001). Name the four values `verified`, `pending`, `failed` and `local-only`. Add a test that writes `cleanup.backup=pending` and reads it back, and one that reads an old four-key record.
- **Verifier:** Run `uv run pytest tests/issue_pipeline/test_handoff.py tests/issue_pipeline/test_handoff_cli.py -v`: the write and read-back of `cleanup.backup=pending` and the old four-key record both pass.
- **Linked deviation(s):** M-02
- **Priority:** P0

### Recommendation R-003: The summary header block would fail the final template comparison for saved prompts

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** In Task 12, state that the header block directly after the start-sha line (the `argv:` to `raw:` lines of Task 3) is not compared with the template, and add a test that runs the comparison over a real `capture --kind prompt` output (INV-003). Change only Task 12 text; the qa.md sentence already named there carries the rule.
- **Verifier:** Read Task 12: the header block after the start-sha line is not compared, and a test runs the comparison over a real `capture --kind prompt` output.
- **Linked deviation(s):** M-03
- **Priority:** P0

### Recommendation R-004: No durable-raw-first rule and no temp-file swap for the summary

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** In Tasks 4 and 6, state the order: the sanitized raw copy is made durable first, then the summary is written to a temp file beside `--out`, then swapped in with `os.replace`. Add failure-injection tests at each boundary (after staging, after the raw rename, before and after the swap). Keep the existing orphan recovery text of Task 4.
- **Verifier:** Grep Tasks 4 and 6 for `os.replace` and the durable-raw sentence; the failure-injection tests pass.
- **Linked deviation(s):** M-04
- **Priority:** P0

### Recommendation R-005: `--keep-first` has no behaviour or test, and an unknown kind is not stopped

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** In Task 6, state that `--keep-first <n>` copies the first n existing lines of `--out` before the header (the launch shape Task 3 already accepts) and that an unknown `--kind` exits 2. Add one test case for each to `tests/evidence/test_capture.py`.
- **Verifier:** Grep Task 6 for `--keep-first` and the unknown-kind exit 2; `tests/evidence/test_capture.py` has one case each.
- **Linked deviation(s):** M-05
- **Priority:** P0

### Recommendation R-006: Task 1 lacks the stop for a limit that would not refuse the raw fixtures

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** In Task 1, add the stop "a derived limit does not refuse the raw fixtures" and name the three fixtures: the 5,241-line prompt copy, the 2,000-line `t3-lc1.md` and the 70,000-line file of pytest PASSED lines. Do not reclassify `review-input-*.md` as a saved prompt (that second repair sentence of reviewer 2 is dropped as over-reach). The file is tracked and has 5,241 lines, so the new stop can fire (INV-008).
- **Verifier:** Read Task 1: it stops when a derived limit would not refuse the three raw fixtures; run its script on this repository and read the result.
- **Linked deviation(s):** M-06
- **Priority:** P0

### Recommendation R-007: Reuse of an earlier capture ignores the execution facts

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** In Task 4, require equal bytes and equal execution facts (argv, exit code and result, as named in INV-005) before reuse; a difference in any of them stops with `E-EVIDENCE-CONFLICT`. Add a test: same bytes with a different exit code gives `E-EVIDENCE-CONFLICT`.
- **Verifier:** Read Task 4: reuse needs equal argv, exit code and result; the same-bytes different-exit-code test gives `E-EVIDENCE-CONFLICT`.
- **Linked deviation(s):** M-07
- **Priority:** P0

### Recommendation R-008: The rule that exit zero cannot turn a bad outcome into a pass is covered only in part

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** In Task 5, add the classification rule (an exit code of zero never makes failing, unrecognized or incomplete output `pass`) and tests for exit-zero failing output, unrecognized output, and rejection of incomplete or interrupted diagnostics as launch-success evidence.
- **Verifier:** Grep Task 5 for the exit-zero rule; tests cover failing exit-zero output, unrecognized output and incomplete diagnostics as launch success.
- **Linked deviation(s):** M-08
- **Priority:** P0

### Recommendation R-009: The speed and memory limits appear in no task

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** In Task 5, add a streaming memory check on a generated 50 MB log with a 64 MiB ceiling. In Task 6, add the two timing checks on generated fixtures (200 staged files, 50 commits). Record the measured values in `./artifacts/`. If a slow runner fails a bound, the plan says to stop and report, not to loosen the bound (INV-006).
- **Verifier:** Grep Tasks 5 and 6 for `64 MiB`, `2 s` and `15 s`; the measured values are in `./artifacts/`.
- **Linked deviation(s):** M-09
- **Priority:** P0

### Recommendation R-010: The `review` and `transcript` summary bodies and their tests are missing

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** In Task 5, specify the two bodies: `review` keeps the report whole within the cap; `transcript` keeps the first and last 30 lines, every line matching `error|fail|refused` in any case, and the result line. Add one generated-fixture test for each.
- **Verifier:** Grep Task 5 for the review and transcript bodies; one generated-fixture test each.
- **Linked deviation(s):** M-10
- **Priority:** P0

### Recommendation R-011: The red test is written in Task 13, not first in the kernel slice

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** In Task 2, write the test and record its failure on the base commit; keep it out of the passing default suite with a strict expected-failure mark until Task 13 removes the mark, so no intermediate state has a failing default suite (INV-004). Reword the Task 13 acceptance line so it reuses the test instead of writing it. Edit only Task 2 and Task 13 text; add no task, renumber nothing and leave every `Depends on:` line as it is.
- **Verifier:** Read Tasks 2 and 13: the red test is written in Task 2 behind a strict expected-failure mark that Task 13 removes; `uv run pytest` stays green.
- **Linked deviation(s):** M-11
- **Priority:** P0

### Recommendation R-012: Task 16 and Task 18 write the same range-check file

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** In Task 16, write `./artifacts/range-check-pr.md` in both the body text and the acceptance line. Task 18 keeps `./artifacts/range-check.md`.
- **Verifier:** Grep the plan for `range-check-pr.md` in Task 16 and `range-check.md` in Task 18.
- **Linked deviation(s):** M-12
- **Priority:** P1

### Recommendation R-013: The stage-plan check does not say how an unchanged whole-package move is recognised

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** In Task 13, state the rule: a commit path counts as moved unchanged when its blob equals the blob of a deleted path in the same `commit_paths`. Add a whole-package move case to `tests/vcs/test_stage_plan_bulky_evidence.py`.
- **Verifier:** Read Task 13: the moved-unchanged rule is stated and a whole-package move case exists in `tests/vcs/test_stage_plan_bulky_evidence.py`.
- **Linked deviation(s):** M-13
- **Priority:** P1

### Recommendation R-014: Tasks 11 and 12 assert `stage-plan returns ok` before any evidence check exists

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** In Tasks 11 and 12, also assert that `superclaude evidence check --files` over the package exits 0.
- **Verifier:** Grep Tasks 11 and 12 for `check --files` in the acceptance lines.
- **Linked deviation(s):** M-14
- **Priority:** P1

### Recommendation R-015: No named source for the template line count and slot count in rule E2

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** In Task 1, record the template line count and slot count from the reviewer template in `sc-implement-protocol/refs/qa.md`. In Task 2, state that both counts are constants in the limit table. In Task 12, add a test that recomputes them from `qa.md` and compares.
- **Verifier:** Read Task 1 for the template counts and Task 12 for the recompute test.
- **Linked deviation(s):** M-15
- **Priority:** P1

### Recommendation R-016: Task 3 tests one carriage-return case where the design asks for two

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** In the Task 3 acceptance line, change "with a raw CR byte" to "with a CRLF line or a lone CR byte (one case each)".
- **Verifier:** Read Task 3: one acceptance case for a CRLF line and one for a lone CR byte.
- **Linked deviation(s):** M-16
- **Priority:** P1

### Recommendation R-017: Task 1 acceptance says "refused as raw" for a file the script only classifies

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** Wording only. In the Task 1 acceptance line, say "a 70,000-line file of pytest PASSED lines under a prose heading classified raw-role".
- **Verifier:** Re-read Task 1's acceptance line for the 70,000-line fixture.
- **Linked deviation(s):** M-17
- **Priority:** P2

### Recommendation R-018: Slice commits differ from the requirements but follow the design spec

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** None; recorded only.
- **Verifier:** None needed: recorded only.
- **Linked deviation(s):** M-18
- **Priority:** P2

### Recommendation R-019: Task 6 is broad, but each part has an acceptance line

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** None; recorded only.
- **Verifier:** None needed: recorded only.
- **Linked deviation(s):** M-19
- **Priority:** P2

### Recommendation R-020: No combination rule for the four `check` inputs

- **File:** .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md
- **Change:** None; recorded only.
- **Verifier:** None needed: recorded only.
- **Linked deviation(s):** M-20
- **Priority:** P2

