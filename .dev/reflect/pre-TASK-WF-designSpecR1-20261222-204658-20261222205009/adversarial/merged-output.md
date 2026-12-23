<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: variant-1-original (reviewer 1 card, analyzer persona, haiku class); improvements from variant-2-original (reviewer 2 card, qa persona, opus class) -->
<!-- Merge date: 2026-12-22T21:25:00Z -->

# Merged Review Register: TASK-WF-designSpecR1-20261222-204658

This is the merged result of two independent reviews of the second version of the plan, after two debate rounds and an invariant check. Verdict: FAIL. The register holds 20 findings: blocking 11, label_high 0, medium 5, note 4. Eleven findings change a decision, an order, an acceptance check or a required behaviour, or leave out a required deliverable, so the plan cannot be run as written. One grade (M-16) is still disputed and is listed under Unresolved.

Path shorthand used in the citations: every path is repo-relative. The plan is `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md`, the requirements are `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md`, and the design spec is `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md`. Each quote below was copied from the open file at the stated line.

```yaml
provenance:
  generated_by: /sc:adversarial
  merge_date: "2026-12-22T21:25:00Z"
  reviewers:
    - id: reviewer-1
      persona: analyzer
      model_class: haiku
      pinned_model: claude-gw-tier2
      self_report: "OpenAI ChatGPT; the exact deployed model identifier is not exposed."
      identity_check: identity_mismatch_suspected   # self-report disagrees with the pin; metadata only, no claim of the card was wrong
      calibration_C: 0.70
    - id: reviewer-2
      persona: qa
      model_class: opus
      pinned_model: claude-gw-tier1a
      self_report: "Claude (Anthropic), served as claude-gw-tier1a"
      identity_check: consistent
      calibration_C: 0.87
  base_selection:
    base: variant-1-original
    scores:
      variant-1-original: 0.97396
      variant-2-original: 0.98333
    margin: 0.009
    tiebreaker:
      level: 1
      name: debate performance
      winner: variant-1-original
      points: {variant-1-original: 10, variant-2-original: 7}
  convergence:
    value: 0.952
    detail: "20 of 21 points agreed"
    open: "carriage-return grade (M-16)"
  invariant_gate:
    status: PASSED
    probe_rows: 8
    unaddressed_high: 0
```

## Findings

### M-01 The closing task cannot convert or check this run's own raw logs

Grade: Blocking(Decision)
Task: 6, 18
Source: R1-1 (reviewer 1), R2-1 (reviewer 2), F1 (Tier 1)
Defect: Task 18 converts this run's raw logs with `capture --from`, but Task 6 makes that command refuse any file a ledger or brief already cites, so a cited log cannot be converted. The acceptance check uses `--range`, which reads commits only, so raw logs still sitting uncommitted in the work tree are never examined and the check can exit 0 while they remain. Whether the logs are cited yet depends on the run's ledger, so the first half is conditional; the range-versus-work-tree mismatch blocks either way.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:121` "refusing `cited-evidence` for a path named by a ledger `evidence=` or `notes@` token"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:121` "`--range <a>...<b>` (every commit introduced by the range)"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:294` "so this task also converts each raw log of this package with `superclaude evidence capture --from` before the commit"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:301` "`superclaude evidence check --range origin/integration...HEAD` over this package's own evidence exits 0 after the conversion"
Affected action: The executor either meets a required conversion that must refuse, or records a passing history check that never looked at the pending files. With the pre-commit hook installed, the end commit is then refused by the run's own hook with no repair path, and the pull-request CI job flags the same files.
Repair: In Task 18, run `superclaude evidence check --files` over every file under `./artifacts/`; convert uncited files with `capture --from`; list each cited refusal in the closing record and end the run `partial` with that list (a worker run has no owner to ask, so the `partial` outcome is the stop; INV-002). Keep the `--range` check as a separate post-commit check and say it is not proof of the pending conversion. Change the acceptance line to match, keeping the existing alternative that states the hook is not installed. Old files are not rewritten, and citations into old logs stay valid (requirements line 124).

### M-02 Task 8's new backup key would still be refused by the record validator

Grade: Blocking(Decision)
Task: 8
Source: R1-2 (reviewer 1)
Defect: Task 8 adds `cleanup.backup` only to the list of keys `handoff-mark` may write. The record validator requires the cleanup object's keys to equal the closed set of four (`claim`, `reason`, `by`, `at`, defined at `handoff.py:103`), so the write is refused as `bad-cleanup` and Task 8's own acceptance check cannot pass. The mark path re-validates the record at `handoff.py:635`, so the refusal also hits the write path.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:153` "Add `cleanup.backup` to the allow-list of `handoff-mark` keys"
- `src/superclaude/cli/issue_pipeline/handoff.py:219` `_need(isinstance(cleanup, dict) and set(cleanup) == _CLEANUP_KEYS, "bad-cleanup")`
- `src/superclaude/cli/issue_pipeline/handoff.py:382` `cleanup={"claim": "pending", "reason": None, "by": None, "at": None},`
- `src/superclaude/cli/issue_pipeline/handoff.py:467-470` `"cleanup.claim",` (first of the four listed writable cleanup keys)
Affected action: The coordinator cannot record the backup state through the required command, so the new backup tracking is unusable.
Repair: In Task 8, make `backup` an optional fifth key of the cleanup object: the validator (`handoff.py:219`), the constructor (`:382`) and the writable-key list (`:467-470`) accept both shapes, with an absent key meaning `pending`; the four existing keys stay as they are. Accept records already on disk that hold four keys (INV-001). Name the four values `verified`, `pending`, `failed` and `local-only`. Add a test that writes `cleanup.backup=pending` and reads it back, and one that reads an old four-key record.

### M-03 The summary header block would fail the final template comparison for saved prompts

Grade: Blocking(Decision)
Task: 5, 12
Source: R1-3 (reviewer 1)
Defect: Every summary, the `prompt` kind included, carries the six-line header of Task 3. The final review rule grades any added non-blank line outside the slots as `issues`, and Task 12 exempts elision lines only, so a correctly produced prompt summary fails the comparison its own acceptance line promises to pass.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:76` "The header lines, in order after any caller-kept first lines, are `argv:`"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:107` "each producing the summary of Task 3 with byte-copied kept lines"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:205` "adds one sentence that an elision line is slot content for the final comparison"
- `src/superclaude/skills/sc-implement-protocol/refs/qa.md:297` "FINAL compares the lines after the start-sha header and outside the slots with the reviewer template."
Affected action: The final managed review rejects a correctly generated prompt summary, which blocks completion and archiving.
Repair: In Task 12, state that the header block directly after the start-sha line (the `argv:` to `raw:` lines of Task 3) is not compared with the template, and add a test that runs the comparison over a real `capture --kind prompt` output (INV-003). Change only Task 12 text; the qa.md sentence already named there carries the rule.

### M-04 No durable-raw-first rule and no temp-file swap for the summary

Grade: Blocking(Missing)
Task: 4, 6
Source: R1-4 (reviewer 1), R2-3 part 1 (reviewer 2)
Defect: The requirements say the sanitized raw copy must be durable before the summary is published atomically, and the design spec says the summary goes to a temp file beside `--out` and is swapped in with `os.replace`. The plan has only exclusive creation, orphan recovery and a summary written straight to `--out`, so a crash can leave a partial summary or a summary whose raw copy is not safely stored.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:93` "sanitizes in staging and publishes the final record exclusively"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:101` "a spool file without a summary is recovered as `result: interrupted` and `complete: no`"
- `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:248` "The sanitized spool copy is durable before the summary is published atomically."
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:92` "(4) write the summary to a temp file beside `--out` and `os.replace` it."
Affected action: The executor can pass every listed capture test while publishing a partial summary, or a complete summary before its raw evidence is safe, which breaks the required crash behaviour.
Repair: In Tasks 4 and 6, state the order: the sanitized raw copy is made durable first, then the summary is written to a temp file beside `--out`, then swapped in with `os.replace`. Add failure-injection tests at each boundary (after staging, after the raw rename, before and after the swap). Keep the existing orphan recovery text of Task 4.

### M-05 `--keep-first` has no behaviour or test, and an unknown kind is not stopped

Grade: Blocking(Missing)
Task: 6
Source: R2-3 parts 2 and 3 (reviewer 2); reviewer 1 did not raise it
Defect: Task 6 lists `--keep-first <n>` in the command line but never says what it does, and nothing says an unknown `--kind` exits 2. None of Task 6's acceptance lines would fail if either behaviour were missing, and Task 10 routes launch evidence through `capture`.
Citations:
- `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:240` "`--keep-first` copies the existing first lines of `--out` (the LC shape) before the header."
- `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:244` "An unknown kind exits 2."
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:121` "`capture --kind <k> --out <summary.md> --owner <id> [--keep-first <n>] -- <argv...>`"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:126` "`tests/evidence/test_capture.py` shows `capture -- false` exits 1 and still writes the summary and the spool"
Affected action: With `--keep-first` a no-op, the launch-evidence files that carry a result line and an `argv:` line first lose them, and a mistyped kind is not stopped.
Repair: In Task 6, state that `--keep-first <n>` copies the first n existing lines of `--out` before the header (the launch shape Task 3 already accepts) and that an unknown `--kind` exits 2. Add one test case for each to `tests/evidence/test_capture.py`.

### M-06 Task 1 lacks the stop for a limit that would not refuse the raw fixtures

Grade: Blocking(Missing)
Task: 1
Source: R2-2 (reviewer 2); reviewer 1 did not raise it
Defect: The requirements stop the rollout when a derived limit "would not refuse the raw fixtures", and Task 1 omits that stop. The saved prompt copy `review-input-T3-A2.md` (5,241 lines, tracked under the done package folder) matches no kind name and has no pytest result lines, so it falls into the unknown-kind sample and the generic limit can land above 5,241 lines. Task 2 then cannot meet its own acceptance line that refuses that file.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:45` "when a derived limit would refuse a verified legitimate file, when it is not below the median size of the excluded raw files for that kind, or when an output has too few samples"
- `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:308` "Stop and report when a derived limit would refuse a verified legitimate file, would not refuse the raw fixtures, or is not below the median of the excluded raw files where that population exists"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:67` "A 5,241-line `review-input-T3-A2.md` and a `t3-lc1.md` of 2,000 pytest PASSED lines under a heading are refused"
- `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:178` "`review-input-T3-A2.md` (5,241 lines) is a saved prompt that a `review-*.md` glob would wrongly treat as a review"
Affected action: Task 1 can print a generic limit above 5,241 lines without stopping, and Task 2 either cannot meet its refusal acceptance or meets it only by ignoring Task 1's number.
Repair: In Task 1, add the stop "a derived limit does not refuse the raw fixtures" and name the three fixtures: the 5,241-line prompt copy, the 2,000-line `t3-lc1.md` and the 70,000-line file of pytest PASSED lines. Do not reclassify `review-input-*.md` as a saved prompt (that second repair sentence of reviewer 2 is dropped as over-reach). The file is tracked and has 5,241 lines, so the new stop can fire (INV-008).

### M-07 Reuse of an earlier capture ignores the execution facts

Grade: Blocking(Decision)
Task: 4
Source: R1-5 (reviewer 1)
Defect: Task 4 reuses the first completed record when the identity and the bytes match. The requirements also make different execution facts a conflict, so the same output with a different exit code would reuse an earlier, wrong result.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:93` "the same identity and bytes reuse the first completed record, and different bytes stop with the code `E-EVIDENCE-CONFLICT`"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:100` "the same identity with the same bytes reuses the first record"
- `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:249` "same identity with different bytes or execution facts is a conflict"
Affected action: Capture can attach an earlier success result to a later failed run that printed the same output, which gives reviewers wrong evidence.
Repair: In Task 4, require equal bytes and equal execution facts (argv, exit code and result, as named in INV-005) before reuse; a difference in any of them stops with `E-EVIDENCE-CONFLICT`. Add a test: same bytes with a different exit code gives `E-EVIDENCE-CONFLICT`.

### M-08 The rule that exit zero cannot turn a bad outcome into a pass is covered only in part

Grade: Blocking(Missing)
Task: 5
Source: R1-6 (reviewer 1)
Defect: The requirements say a process exit of zero cannot turn a failing outcome, an unknown reading or an incomplete capture into a pass, and that incomplete diagnostics are kept out of launch-success files. The plan carries only the `complete: no` with `result: pass` check and the pytest exit 5 rule.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:81` "a summary whose header pairs `complete: no` with `result: pass` is refused"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:107` "pytest exit code 5 is `not-run`; empty output is `error` unless the kind allows it"
- `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:105` "a process exit of zero cannot turn a failing outcome, an unknown interpretation or an incomplete capture into `pass`"
Affected action: Capture and launch-evidence review can pass every listed check while accepting a success claim the output does not support.
Repair: In Task 5, add the classification rule (an exit code of zero never makes failing, unrecognized or incomplete output `pass`) and tests for exit-zero failing output, unrecognized output, and rejection of incomplete or interrupted diagnostics as launch-success evidence.

### M-09 The speed and memory limits appear in no task

Grade: Blocking(Missing)
Task: 5, 6
Source: R1-7 (reviewer 1); the coverage audit of reviewer 2 raised the same gap
Defect: The requirements fix two time limits (`check --staged` under 2 s on a 200-file index, `--range` under 15 s on 50 commits) and one memory limit (summarizers use at most 64 MiB on a 50 MB log). No task carries them, and the Task 5 fixtures test caps and content only.
Citations:
- `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:278` "`check --staged` finishes in under 2 s on a 200-file index, and `--range` in under 15 s on 50 commits."
- `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:279` "summarizers stream the input, using at most 64 MiB on a 50 MB raw log."
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:112` "generate fixtures at test time (for example a 10,000-line verbose pytest log with two failures)"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:121` "streams stdout and stderr together to the spool"
Affected action: The executor can finish Tasks 5 and 6 with a summarizer that reads the whole file into memory, or checks that are too slow, without any test noticing.
Repair: In Task 5, add a streaming memory check on a generated 50 MB log with a 64 MiB ceiling. In Task 6, add the two timing checks on generated fixtures (200 staged files, 50 commits). Record the measured values in `./artifacts/`. If a slow runner fails a bound, the plan says to stop and report, not to loosen the bound (INV-006).

### M-10 The `review` and `transcript` summary bodies and their tests are missing

Grade: Blocking(Missing)
Task: 5
Source: R1-8 (reviewer 1)
Defect: Task 5 lists `review` and `transcript` in the registry but gives no rule for what each keeps, and its tests cover only the other five kinds. The executor can finish the registry without keeping the review decisions or the transcript context the requirements demand.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:107` "one registry mapping kind to summarizer for `pytest`, `lint`, `command`, `diff`, `prompt`, `review` and `transcript`"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:112` "`test_summarize_diff.py` and `test_summarize_prompt.py`"
- `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:118` "the review report (verdict, findings with `path:line`) whole within the cap"
- `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:119` "first and last 30 lines, every line matching `error|fail|refused` (any case), the result line"
Affected action: Later review and post-release producers can emit bounded summaries that drop the decision record or the transcript evidence the source requires.
Repair: In Task 5, specify the two bodies: `review` keeps the report whole within the cap; `transcript` keeps the first and last 30 lines, every line matching `error|fail|refused` in any case, and the result line. Add one generated-fixture test for each.

### M-11 The red test is written in Task 13, not first in the kernel slice

Grade: Blocking(Decision)
Task: 2, 13
Source: R1-9 (reviewer 1); reviewer 2 did not raise it
Defect: The requirements and the design spec put the behavioural red test (a test that fails on the base commit) first in the first kernel slice. The plan writes it first only in Task 13, which belongs to the guard-wiring slice, and gives no reason for the changed order.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:32` "| S1 | policy, parser, capture command | Tasks 2 to 6 |"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:227` "`tests/vcs/test_stage_plan_bulky_evidence.py` is written first"
- `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:309` "The behavioural red test (AC-02) is written first and its failure on the base commit is recorded."
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:137` "S1 K1, K2, K3 and the red test"
Affected action: The executor builds the policy and capture parts before the required baseline failure is recorded.
Repair: In Task 2, write the test and record its failure on the base commit; keep it out of the passing default suite with a strict expected-failure mark until Task 13 removes the mark, so no intermediate state has a failing default suite (INV-004). Reword the Task 13 acceptance line so it reuses the test instead of writing it. Edit only Task 2 and Task 13 text; add no task, renumber nothing and leave every `Depends on:` line as it is.

### M-12 Task 16 and Task 18 write the same range-check file

Grade: Medium
Task: 16, 18
Source: R2-4 (reviewer 2)
Defect: Both tasks write `./artifacts/range-check.md`. Task 16 writes it through `capture`, so it is a summary that Task 16 cites; Task 18 later rewrites or appends to the same file, which changes the lines behind Task 16's citation.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:267` "the task records the refusal in `./artifacts/range-check.md` and stops for the owner"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:274` "the exit code is recorded in `./artifacts/range-check.md` through `superclaude evidence capture`"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:294` "records the result in `./artifacts/range-check.md`"
Affected action: Task 18 overwrites a summary Task 16 cites, so Task 16's citation no longer resolves at the final review.
Repair: In Task 16, write `./artifacts/range-check-pr.md` in both the body text and the acceptance line. Task 18 keeps `./artifacts/range-check.md`.

### M-13 The stage-plan check does not say how an unchanged whole-package move is recognised

Grade: Medium
Task: 13
Source: R2-5 (reviewer 2)
Defect: Task 13 skips absent paths, but never says how the check learns that a blob was moved unchanged in a whole-package move, which the requirements exempt, and no Task 13 test covers a move. The move is tested only in the policy and range tests of Task 2 and Task 6. No caller that depends on this was confirmed (consumer-unknown).
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:222` "A path of `commit_paths` that is absent or a directory is skipped by this check (other rules own it)."
- `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:180` "Exempt: a path the commit deletes, and a blob moved unchanged as part of a whole-package move"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:127` "a whole-package move of unchanged bytes is allowed"
Affected action: If the move of a package that already holds legacy raw logs from the waiting folder to the finished folder is committed through the stage planner, the commit is refused, and because those logs are cited, `capture --from` cannot repair them.
Repair: In Task 13, state the rule: a commit path counts as moved unchanged when its blob equals the blob of a deleted path in the same `commit_paths`. Add a whole-package move case to `tests/vcs/test_stage_plan_bulky_evidence.py`.

### M-14 Tasks 11 and 12 assert `stage-plan returns ok` before any evidence check exists

Grade: Medium
Task: 11, 12
Source: R2-6 (reviewer 2)
Defect: The acceptance lines of Tasks 11 and 12 assert that `vcs stage-plan` over the package returns `ok`, but the stage planner gets its evidence check only in Task 13. Until then the assertion passes whether or not raw output leaked into the package.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:197` "`vcs stage-plan` over the package returns `ok`"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:211` "`vcs stage-plan` over the package returns `ok`"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:222` "import the policy beside `vcs_rules` and add a check over the assembled `commit_paths` in `plan_stage`"
Affected action: A wrong producer change in Task 11 or 12 passes its own acceptance and is caught only by the suite run at the end of the slice, after Task 13.
Repair: In Tasks 11 and 12, also assert that `superclaude evidence check --files` over the package exits 0.

### M-15 No named source for the template line count and slot count in rule E2

Grade: Medium
Task: 1, 2, 12
Source: R2-7 (reviewer 2)
Defect: Rule E2 refuses a prompt copy longer than the template line count plus one line per slot plus the margin. Task 1 measures only the margin, the policy module may not read files, and no task says where the two counts come from, so the executor would hardcode a number that drifts when the reviewer template changes.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:61` "refused when longer than the template line count plus one line per slot plus the margin"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:45` "the margin of the saved-prompt rule"
- `src/superclaude/skills/sc-implement-protocol/refs/qa.md:319` "uses this one closed template. The orchestrator fills only the seven slots"
Affected action: The saved-prompt limit can be wrong from the day the template changes, and no test would notice.
Repair: In Task 1, record the template line count and slot count from the reviewer template in `sc-implement-protocol/refs/qa.md`. In Task 2, state that both counts are constants in the limit table. In Task 12, add a test that recomputes them from `qa.md` and compares.

### M-16 Task 3 tests one carriage-return case where the design asks for two

Grade: Medium
Task: 3
Source: R2-8 (reviewer 2, regraded from Note to Medium after the debate); the reviewer 1 side argued Blocking(Missing)
Defect: Task 3 tests "a raw CR byte" once, while the design spec asks the parser task and the summarizer task each to test a CRLF line and a lone CR. Task 5 already has both cases. To the parser both are raw CR bytes, so behaviour is the same and the gap is test separation. The grade is disputed; see Unresolved.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:82` "with a raw CR byte"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:172` "the parser and the summarizer tasks state this rule and test a CRLF line and a lone CR"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:113` "a lone CR becomes the two characters `\r`"
Affected action: None in behaviour. The parser test does not separate the CRLF case from the lone-CR case.
Repair: In the Task 3 acceptance line, change "with a raw CR byte" to "with a CRLF line or a lone CR byte (one case each)".

### M-17 Task 1 acceptance says "refused as raw" for a file the script only classifies

Grade: Note
Task: 1
Source: R2-9 (reviewer 2)
Defect: Task 1's acceptance says a "70,000-line file under a prose heading" is refused as raw, but the script only classifies files, and its raw rule covers that file only if the fixture holds pytest result lines, which the line does not say.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:51` "a 70,000-line file under a prose heading refused as raw"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:43` "or holds pytest result lines"
- `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:178` "(70,810 lines, almost all pytest `PASSED` lines under a prose heading)"
Affected action: A fixture with no PASSED lines would count as an ordinary sample, and the test would fail or be bent to fit.
Repair: Wording only. In the Task 1 acceptance line, say "a 70,000-line file of pytest PASSED lines under a prose heading classified raw-role".

### M-18 Slice commits differ from the requirements but follow the design spec

Grade: Note
Task: Constraints
Source: F2 (Tier 1); both cards graded it Note
Defect: The plan says a slice is its own commit only when the person typed `--commit-tasks` (at most 3 tasks per commit). The requirements say each slice is its own commit. The plan follows the design spec's first-review revision, so the clash comes from the spec, not from the plan. Recorded only.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:27` "A slice becomes its own commit only when the person typed `--commit-tasks` for the run"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:163` "A slice is its own commit only when the person typed `--commit-tasks`"
- `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:306` "Each slice is its own commit and passes `make test`, `make lint` and `make verify-sync` on its own."
Affected action: None. No release or acceptance check depends on commit size, because the pull request merges as one unit.
Repair: None; recorded only.

### M-19 Task 6 is broad, but each part has an acceptance line

Grade: Note
Task: 6
Source: F4 (Tier 1); both cards agreed on Note
Defect: Task 6 holds the `capture` command in two modes, `check` with four inputs, the policy lookup and the roster update. It is large but doable, and its acceptance lines cover each part. Recorded only.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:121` "Create `src/superclaude/cli/evidence/cli.py` with the click group `evidence` and two verbs"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:127` "an unstaged bulky file given with `--files` is refused"
Affected action: None.
Repair: None; recorded only.

### M-20 No combination rule for the four `check` inputs

Grade: Note
Task: 6
Source: F5 (Tier 1); both cards agreed on Note
Defect: `--staged`, `--range`, `--files` and `--limits` have no rule for combining them and no stated behaviour for a call with none. The design spec shows `--staged` and `--range` as alternatives, which implies they exclude each other. The plan's named callers each pick one mode, so no affected caller was confirmed (consumer-unknown). Recorded only.
Citations:
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:121` "`check` takes `--staged` (the index against HEAD), `--range <a>...<b>`"
- `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:65` "--staged | --range <a>...<b> [--limits <file>]"
Affected action: None found.
Repair: None; recorded only.

## Repair constraints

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

## Tier 1 dispositions

- F1 (the plan's own raw logs and the closing check): reviewer 1 agree, Blocking(Decision); reviewer 2 agree, Blocking(Decision). Merged ruling: confirmed, Blocking(Decision), see M-01.
- F2 (slice commits against the requirements): reviewer 1 disagree, Note; reviewer 2 regrade, Note. Merged ruling: Note, recorded only, see M-18 (the clash comes from the design spec's first-review revision).
- F3 (no allow-list refusal test): reviewer 1 disagree, Note; reviewer 2 disagree, Note. Merged ruling: dismissed. The refusal test exists: `tests/issue_pipeline/test_handoff.py:484-486` asserts `bad-set-key` for unknown keys, and `tests/issue_pipeline/test_handoff_cli.py:210-212` asserts `refused:bad-set-key` for `branch=x`. The real handoff blocker is the record validator, see M-02.
- F4 (Task 6 is broad): reviewer 1 agree, Note; reviewer 2 agree, Note. Merged ruling: Note, recorded only, see M-19.
- F5 (no combination rule for the `check` inputs): reviewer 1 agree, Note; reviewer 2 agree, Note. Merged ruling: Note, recorded only, see M-20.
- F6 (the first card's claim that the earlier findings are verified clean): reviewer 1 disagree, Blocking(Decision); reviewer 2 disagree, Blocking(Decision). Merged ruling: the claim does not hold. Most earlier repairs are present, but the own-evidence repair is still contradictory (M-01), the backup-state write fails the record validator (M-02), and the limit stop is incomplete (M-06).

## Coverage audit remarks

These are not graded and are not findings.

- The CI job: the requirements call it "advisory for one week" (`.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:313`), and the plan says it "protects a merge only when the repository owner makes it a required check" (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:267`). The meaning is close; the one-week period is dropped.
- Test file names: the design spec marks `tests/evidence/test_policy_table.py` and `test_guard_range.py` as PROPOSED (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:126`), and the plan uses `tests/vcs/test_evidence_policy.py` and `tests/evidence/test_check.py`. This is a naming difference, not a gap.
- Reviewer 2 reports four mis-mappings in the coverage map (INF-018, INF-050, INF-017, INF-032) that point at the wrong task. Each underlying defect is covered by a finding above or by a later task. The merge did not open the coverage map, so this remark is taken from the card.
- Reviewer 1 checked that the 21 findings of the first review all have matching text in the plan; the merge did not repeat that check.
- Neither reviewer ran a command, test, build or hook. Measured limits, the hook's presence in a worker run, and archive behaviour remain unverified. The code-graph index was unusable, so both reviews used Read, Grep and Glob.

## Unresolved

- M-16, grade of the carriage-return test gap in Task 3. The advocate for the reviewer 1 side holds Blocking(Missing); the advocate for the reviewer 2 side now holds Medium. The ruling is Medium, because to the parser a CRLF line and a lone CR are both raw CR bytes, so behaviour does not change and Task 5 already tests both inputs. This is the one point out of 21 on which the debate did not agree (convergence 0.952).

## Merge notes

- Base: reviewer 1's card (variant-1-original) won on the first tiebreaker level (debate performance, 10 points against 7), although reviewer 2's card scored slightly higher (0.98333 against 0.97396, a margin of 0.009). Reviewer 2's extra findings are carried in from the refactoring plan (I-1 to I-7): M-05, M-06 and M-12 to M-17.
- Merged findings: M-01 (both cards, one finding with reviewer 2's owner stop and record wording) and M-04 (reviewer 1's durable-raw rule with reviewer 2's temp-file swap). All other findings come from one card.
- Reviewer 1's claim that Task 18's acceptance line has no way out was dropped, because the plan's line has a hook-not-installed alternative. Reviewer 1's assertion that the logs are already cited was narrowed to a condition (M-01).
- Reviewer 2's second sentence for the 5,241-line prompt (classify `review-input-*.md` as a saved prompt) was dropped as over-reach after both advocates agreed (M-06).
- Reviewer 2 also proposed a Task 13 acceptance line that the managed-run fixture's stage-plan assertion passes with the guard active. The agreed register does not carry it, so it is not in M-14.
- Reviewer 1's reviewer identity: the card's self-report names another model family than the pinned one. This is recorded as metadata only; every claim of that card that the advocates, the calibrator or the merge opened held.
- The calibration values (0.70 for reviewer 1, 0.87 for reviewer 2) were read from the calibration record, which also lists reviewer 1's findings R1-1, R1-3, R1-4, R1-6 and R1-7 and reviewer 2's R2-2 and R2-3 as possibly over-graded. The debate kept those grades; the dissent is not a separate finding.
- Citation check: every citation in this register was opened in the file at the stated line and the quote copied from it. Counts and the one narrowed line range are in the merge log.
- This register is the plan-ready form of the consensus register after round 2; no grade was changed by the merge.
