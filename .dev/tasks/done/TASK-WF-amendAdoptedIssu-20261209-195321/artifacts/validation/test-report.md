# QA Report - Adoption verification - Issue 1162

**Topic:** Shared reducer correction, observer investigation, serial full verification and preservation
**Date:** 2026-12-09
**Phase:** Adoption verification
**Lens:** Execution evidence
**Fix cycle:** 0
**fix_authorization:** Scoped reducer/test correction only; no observer repair
**Template:** ~/.claude/templates/modularization-template-review/qa-lens_report_template.md, Part 2

## Overall Verdict: PASS
Current execution checks pass. This producer-written evidence summary is not the independent task or whole-plan review, does not relabel historical failures and does not authorize publication.

## Items Reviewed
| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Own installed interpreter, package, plugin, resources and editable metadata | PASS | inspect.log; inspect/*-result.json; full/943411-start.json |
| 2 | Identical new shared-reducer/reflect witnesses | PASS after real negative run | ../shared-before.log:451; ../shared-after.log:68 |
| 3 | Existing saved-file, resume, ordering, retention and checksum guards | PASS | ../shared-checks.log:463 |
| 4 | Bounded reader-lock investigation, no observer edits | PASS, original schedule unknown | ../sweepfile-investigation.md; ../sweepfile-experiments/*.json |
| 5 | One serial full suite, normal completion | PASS | full.log:35076; full/943411-result.json |
| 6 | Collection, runtime and JUnit identities reconcile; actual exclusions checked | PASS | suite-evidence.json; suite-evidence-check.log; acceptance-evidence.json |
| 7 | Actual nonempty product-only coverage | PASS, measured not a new threshold | full/943411-coverage.json; suite-evidence-check.log:34-46 |
| 8 | Complete make lint | PASS | lint.log:158-162; lint/*-result.json |
| 9 | Complete make verify-sync | PASS | verify-sync.log:206-207; verify-sync/*-result.json |
| 10 | Source/history/generated/fixtures/logical-index preservation | PASS, raw index differs | ../after-full-preservation-result.json |

## Summary
- Checks passed: 10/10; checks failed: 0 in this current run. No source or test fixes were made during validation.
- Actual full suite: 34675 passed, 82 skipped, 2 xfailed, 34 warnings; normal exit 0, 2225.121 seconds parent measurement. There was one full-suite attempt, not a retry-until-green sequence.
- Original collection selected 34758 runnable nodes. JUnit has 34759 cases: 34675 passed and 84 skipped, including the two expected failures and one extra collection skip. Identity accounting has no missing, extra or disagreeing outcomes.
- Actual coverage is 73.9600971802989%, 30138/40749 statements across 324 product files, all from this checkout. Coverage data is full/coverage-data; coverage JSON is full/943411-coverage.json.
- Thirty-five authorization exclusions actually skipped: 8 paid-provider, 14 live-proxy, 12 availability-gated real tmux and 1 frozen-golden-regeneration nodes. Forty-six ordinary runtime skips, two expected failures and one collection skip remain separate and are not passes.
- No previous selected test disappeared. Exactly 49 new node IDs were added. The old observer failure passed in this new full run; its old FAIL and unknown original scheduling cause remain unchanged history.

## Issues Found
The historical own-environment suite had 34625 passes, one failure, 82 skips and two expected failures. Its three UNAVAILABLE/busy/0 tuples came from the reader's bounded lock path. Controlled contention reproduces the tuple but not the original scheduling. A passing replay and passing current full run do not make the earlier failure a pass, prove repeatability or justify an unrelated observer repair.

Current warnings remain visible: five existing Make command-length warnings and all 34 pytest warnings, including coverage's previously imported-module warning. No warning suppression or unrelated lint cleanup was applied. No unsupported metadata-only explanation is assigned to raw index differences.

## Actions Taken
Reused the inspected own-environment runner and identity parser in this fresh directory, changing only their output-depth/root bookkeeping and launcher destination. No dependency install, source-path injection, resync, settings/auth changes, live/paid execution, golden regeneration or issue1163 edits occurred. Mutating verify-sync fixtures were read before serial execution; their try/finally restoration and prospective byte checks were retained. No source/test edits were made after Task 1's correction and focused test formatting.

Parent/child environment probes verify this checkout's real .venv, product/plugin/resources and editable distribution URL. Raw index bytes changed, but logical staged entries, old evidence, all non-scoped tracked bytes, generated primitive copies and settings/hook fixtures match the prospective baseline. No index reset, repair or staging happened during the checks.

## Recommendations
Complete fresh independent Task 2 and whole-plan reviews against these actual outputs. No publication follows from this report. The coordinator's current continuation message explicitly authorizes validation only and no publication or unrelated repair; any later outward step must respect that limit. Preserve the historical failure and report the unresolved original scheduling observation separately from current passing gates.

## Confidence Gate
Evidence availability: 10 checked items / (10 applicable items - 0 unavailable items) = 1.00. This is a computed availability fraction, not self-assessed confidence in correctness, a calibrated model score or a substitute for independent review. Every current execution gate has actual output; all skipped executions remain excluded, not passed.

## QA Complete
Producer evidence accounting complete. Current validation VERDICT: PASS. Independent task and archive-gate FINAL reviews remain required.
