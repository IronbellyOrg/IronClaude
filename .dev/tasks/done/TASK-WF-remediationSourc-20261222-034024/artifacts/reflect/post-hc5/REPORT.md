```yaml
contract_version: 1.9.0
status: partial          # forced by 2 dropped citations (evidence-validator); no deviation found
mode: post
tier_reached: 1
confidence_calibrated: 0.74
citations_total: 43
citations_revalidated: 43
citations_dropped: 2
citations_inferred: 4
citation_budget_policy: full_reread
reachability_gate_ran: false
reachability_ledger_path: null
reachability_requirements_scanned: 0
reachability_unreachable: 0
reachability_unproven: 0
reachability_real_boot_ran: false
reachability_skip_reason: no-side-effect-requirements
```

# Reflect post-execution audit: issue 563 (reflect preview shows a different prompt from the scorer)

## In plain words

Background: the fix for issue 563 was built by `/sc:implement` from a six-task plan. This audit checks the finished change against that plan and the spec, and is the review the plan assigns to the session that ran it.
What each answer does: No answer needed. The audit found no deviation from the plan, so nothing waits on a person; the follow-ups under "Recommendations" are for the coordinator to file or ignore. The status is `partial` only because two citations of the first draft were dropped (see "Grounding Gaps"), not because of a defect in the change.
Risks: the audit ran at Tier 1 only (one reviewer), although the size rule would have chosen Tier 2; the real independence comes from the fresh per-task and FINAL reviews the implement run already did.

## Tier decision (loud WARN)

S_scope = 5 files and S_domains = 3 (code, tests, docs), so rubric rule 4 (section 5.3) would escalate to Tier 2. The calling session pinned Tier 1 (scope decision, recorded in `artifacts/reflect/post-hc5/t1-card.md:43`). Calibrated confidence is 0.74 (`artifacts/reflect/post-hc5/raw-calibrate-t1.md:6`), below the 0.85 floor, so the no-escalate WARN applies: this report is a Tier-1 verdict with a weaker anti-bias guarantee than a Tier-2 run. The three structural mechanisms that did run: blind calibration by a separate `confidence-calibrator` agent (the card scored 0.92 by itself, 0.74 calibrated; the calibrator's gaps are answered in "Verification run" and "Recommendations"), an independent `reuse-auditor` pass, and the evidence-validator gate.

## Per-Task Verdicts

| Task | Verdict | Deviation class | Evidence |
|---|---|---|---|
| T1 regression module | met | none | tests/cli/reflect/test_preview_matches_process.py:58 (FakePopen), :76 (`returncode = 0`), :118-120 (three guards); artifacts/t1-unfixed-fail.log:196 (`30 failed, 2 passed`) |
| T2 route predicate | met | none | src/superclaude/cli/reflect/runner.py:77 (`_TIER2_DEPTHS`), :595-605 (`_uses_ensemble_route`), :632-634 (`_audit_once` uses it) |
| T3 `_preview_text` | met | none | src/superclaude/cli/reflect/runner.py:520-591 (builder), :743-744 (`run()` prints it); artifacts/t3-regression-pass.log:14 (`32 passed`) |
| T4 legacy pins | met | none | tests/cli/reflect/test_promote_plumbing.py:11 (single `patch` import), :50-55, :86-90, :102-107 (three wrapped invokes) |
| T5 guide | met | none | docs/guides/reflect-cli-tools-guide.md:135-136, :164-172, :246, :491-493, :515 |
| T6 G03 step | met | none | docs/testing/release/G03-review-reflect.md:129, :133-135; artifacts/t6-g03-dryrun.log:10-15 (two preview lines, `dry-run exit=0`, `ls -A` listing) |

Deviation counts: authorized 0, necessary 0, drift 0, regression 0 (every row above is class none; aggregate of the table, no separate source).

## Verification run (step 5 and 5.5, default-on)

- `ruff check` on `src/superclaude/cli/reflect/runner.py`, `tests/cli/reflect/test_preview_matches_process.py` and `tests/cli/reflect/test_promote_plumbing.py` printed `All checks passed!` (artifacts/reflect/post-hc5/verify-logs/step5-ruff.out; the file holds that one line, the exit code 0 was observed in the shell and is not in the file).
- `pytest tests/cli/reflect`: 421 passed (artifacts/reflect/post-hc5/verify-logs/step55-pytest.out, line 77).
- Full `make test` after the environment fixes: 44433 passed, 91 skipped, 8 xfailed, rc 0 (artifacts/t6-make-test.log:44628-44629). The first run (18 failed, 11 errors, all environment causes: unsynced mirror and scripts at mode 700) is kept as artifacts/t6-make-test-first-run.log:45205 and explained in artifacts/t6-env-fix-note.txt.
- mypy (plan check, not part of the rubric): `Found 4 errors in 2 files` in artifacts/t4-mypy.log:9, the same count as the baseline in artifacts/t1-mypy-baseline.log:10, identical per normalised line, and none names the new test module. The ledger extras of T1 to T4 show `typecheck:fail` because of these four existing errors (artifacts-side ledger: `.dev/tasks/done/TASK-WF-remediationSourc-20261222-034024/progress.md`).
- Legacy-output byte identity: the legacy route returns `argv + "\n" + self._build_prompt()` (src/superclaude/cli/reflect/runner.py:533-534) and `run()` prints it with one trailing newline, equal to the two old prints (`print(argv)` then `print(prompt)`, quoted in artifacts/retries/T3/prompt-3-1.md:135); pinned by tests/cli/reflect/test_preview_matches_process.py:295.

## Hardening witness pair (plan hardening check HC1)

Failing run on the unfixed code: artifacts/t1-unfixed-fail.log:1 (command) and :196. Passing run after the fix: artifacts/t3-regression-pass.log:1 (command) and :14. The real arm compares the preview with the scorer argv and stdin captured at the fake process boundary (tests/cli/reflect/test_preview_matches_process.py:220, launch-count assertion at :255).

## Reuse audit (step 4a)

Four candidates, all `distinct`, highest overlap 0.55 (`_preview_text`'s symbolic reviewer file names against src/superclaude/cli/reflect/ensemble.py:846). The preview reuses the real builders by import (src/superclaude/cli/reflect/runner.py:557 and :579). The run was grep-floor only (`degraded: neighbour-search:grep_floor_only`, artifacts/reflect/post-hc5/raw-reuse-audit.md); the auditor gave advisory notes only. [INFERRED] The 0.55 is the auditor's judgement score and cannot be re-derived from source.

## Cross-task interaction scan (step 1B.3)

Six completed tasks. Overlap: T2 and T3 both change src/superclaude/cli/reflect/runner.py; the plan states `Depends on: Task 2` under Task 3 (`.dev/tasks/done/TASK-WF-remediationSourc-20261222-034024/TASK-WF-remediationSourc-20261222-034024.md:67`), so the overlap is cited. T4 depends on T3 and T5 and T6 depend on T3 likewise. No cross-task interaction risk.

## Runtime-surface and contracted-sink gates

A search of `source.md` and the plan for `durable_sink:` and `@sink` finds none, so there is no side-effect-bearing requirement with an annotated sink and the contracted-sink gate was skipped (`reachability_skip_reason: no-side-effect-requirements`). The preview is not a new runtime surface: it is called from the existing `run()` gate at src/superclaude/cli/reflect/runner.py:743-744. Sweep not run.

## Grounding Gaps

### Gap G-1
- **Hunk ref:** artifacts/t6-g03-dryrun.log:1-2 (draft citation, DROPPED by the evidence-validator)
- **Evidence missing:** those two lines are the command and the `command -v superclaude` path, not the preview output the T6 row claimed.
- **Why not classifiable:** wrong line for the claim; the claim now cites artifacts/t6-g03-dryrun.log:10-15, which the validator found correct.
- **Next evidence needed:** none.

### Gap G-2
- **Hunk ref:** artifacts/reflect/post-hc5/verify-logs/step5-ruff.out:1 (draft citation, DROPPED)
- **Evidence missing:** the file holds only `All checks passed!`; it shows neither the exit code nor the three file names.
- **Why not classifiable:** the claim "exit 0 on the three code files" was wider than the file; reworded above to what the file shows.
- **Next evidence needed:** none.

## Observations

1. Out of scope and unfixed, as the plan states: `--tmux --print-command` is forwarded to the tmux launcher before the runner and its inner command drops both no-launch flags (src/superclaude/cli/reflect/commands.py:431-432 and :514-558). [INFERRED] Source-read only; not executed here.
2. The real-arm test pins that the stub transport still launches one scorer (issue 565); a fix of issue 565 will make that test fail on purpose (docstring at tests/cli/reflect/test_preview_matches_process.py:10-13).
3. docs/guides/reflect-cli-tools-guide.md:193 still says "A `--depth deep` run fans out N Tier-2 reviewers"; still true, because `standard` takes the same route.
4. [INFERRED] Plan Constraints bullet 2 (the five-file limit, `.dev/tasks/done/TASK-WF-remediationSourc-20261222-034024/TASK-WF-remediationSourc-20261222-034024.md:20`) has no exemption for scratch files and this post-diff report; it was raised as a Medium by the plan's last review and not repaired (the review file is under `.dev/reflect/pre-TASK-WF-remediationSourc-20261222-024437-20261222024903/remediation/`, line not pinned here).
5. The G03 expected text names `fallback=on`, which depends on the CLI default of the Tier-2 fallback flag: the option defaults to true (src/superclaude/cli/reflect/commands.py:327-329) and `resolve_config` turns it off only for the `stub` transport (src/superclaude/cli/reflect/config.py:340); a changed default would change the second printed line.
6. Process: two saved reviewer prompts differed from the template and were recovered per protocol (artifacts/superseded-prompts/README.md).

## Recommendations

1. Coordinator: decide whether to file issues for observation 1 (`--tmux --print-command` launches for real) and for observation 4 (an exemption for scratch files and reflect reports in the five-file Constraints bullet). Action: file or drop; nothing in this change depends on them. Verifier: the issue exists or a note says dropped.
2. Whoever fixes issue 565: update tests/cli/reflect/test_preview_matches_process.py:220 (real arm, scorer launch count at :255) in the same change. Verifier: the module passes after the 565 fix.
3. A reader who wants the Tier-2 view: re-run `/sc:reflect --mode post` with `--depth deep` on the same inputs; nothing in this report blocks that.

## Inferred-claim audit footer

citations_inferred 4 of citations_total 43: below half; no WARN.
