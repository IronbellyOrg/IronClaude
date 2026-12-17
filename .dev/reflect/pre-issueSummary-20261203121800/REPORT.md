```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.82   # Tier 1 card, blind calibrator on the full report; the two Tier 2 cards were not separately calibrated (see Deviations from the protocol)
citations_total: 16
citations_revalidated: 16
citations_dropped: 1          # source.md:20 for R8, corrected to source.md:21 (Tier 1 report)
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: null
finding_counts: {blocking: 6, label_high: 4, medium: 3, note: 2}
review_verdict: FAIL
```

# Reflect pre-execution review: TASK-WF-issueSummary-20261203-121323

Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-121323/source.md`
Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-121323/TASK-WF-issueSummary-20261203-121323.md`
Verdict: **FAIL**. Six blocking findings, all in the plan's acceptance wording or its pattern port, and all checkable. The plan covers every spec requirement (coverage 10 of 10); the defects are in how it says to build and test them.

Why Tier 2: the Tier 1 calibration scored 0.82, under the 0.85 floor of rubric rule 6, so the run escalated to two reviewers (an analyzer lens and a qa lens). The Tier 1 pass found no blocking finding; both reviewers found several. Cards: `reviewer-cards/reviewer-1-card.md`, `reviewer-cards/reviewer-2-card.md`. Tier 1 evidence check: `artifacts/evidence-validation.md`; calibrations: `artifacts/calibration.md`.

## Coverage matrix

| Id | Requirement (spec line) | Task | Result |
|---|---|---|---|
| R1 | Extend `text_refused` with the scanner patterns (source.md:12) | Task 1 | covered, but the pattern port is wrong (B-5, B-6) |
| R2 | Keep dash refusal (source.md:12) | Task 1, Task 2 | covered |
| R3 | Refused text not sent; fixed reason; match never printed (source.md:12) | Task 1, Task 2 | covered, acceptance wording wrong (B-2) |
| R4 | One table test (source.md:12) | Task 2 | covered, expected outcomes wrong for `--what` (B-1) |
| R5 | Out of scope list (source.md:12) | Constraints | covered |
| R6 | No extra stored copy of the match (source.md:14) | Constraints, Task 1 | covered, acceptance wording false (B-3) |
| R7 | Keep the PR 1127 fix (source.md:14) | Constraints | covered |
| R8 | Placeholder behaviour must not weaken refusal (source.md:21) | Constraints, Task 3 | covered |
| R9 | Plugin mirror in sync (source.md:22) | Task 5 | covered, its check cannot pass as written (B-4) |
| R10 | Worker rule unchanged, no report-entry (source.md:24, :26) | Constraints | covered |

## Findings (graded)

Blocking (Decision): B-1. Task 2 gives the `--what` rows the verdict outcome (exit 1, `why=no_verdict`, no writes). A refused `--what` sentence is instead replaced by the default sentence and the issue closes (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:727`, `tests/skills/test_closeout_protocol.py:2076`). Changes the required test outcomes: verdict rows are refused with no write; `--what` rows close with the default sentence and the token absent from the posted note. (qa card QA-1, label HIGH)

Blocking (Decision): B-2. Task 1 and Task 3 say stderr holds only the fixed reason. On the verdict path `verdict_refuse` prints a second line (`settle.sh:548`, `settle.sh:564`). The acceptance check as written fails on a correct build. Changes the acceptance check: stderr holds the fixed reason line, plus the usual "verdict refused" line on the verdict path, and never any part of the token. (QA-2, label HIGH; analyzer A-6)

Blocking (Decision): B-3. Task 1 says no file under the `WORK` directory holds any part of the match. Both callers write the full text there before the check runs (`settle.sh:563`, `settle.sh:725`), and the exit trap removes it later. The bullet is false and cannot be observed after exit. Changes the acceptance criterion to the spec's actual one (source.md:14): the scan adds no new file or copy. (QA-3, label HIGH; analyzer A-5)

Blocking (Missing): B-4. Task 5 requires `make verify-sync` but forbids touching `.claude/`. `verify-sync` compares `src/superclaude/skills` with `.claude/skills` (`Makefile:165`), which holds only `settings.json` here, so it fails. The plan needs `make sync-dev` first, with the generated copies never staged. (QA-4, label HIGH; analyzer A-7)

Blocking (Decision): B-5. Task 1 names two regex conversions only. A copy of the `generic_token` class `[A-Za-z0-9_\-\.]` (`src/superclaude/cli/audit/credential_scanner.py:36`) into `grep -E` loses the hyphen, because a POSIX bracket treats the backslash as a literal, so a hyphenated token is accepted. The classes at lines 29 and 47 over-match. Changes what the gate refuses: write hyphen-last classes and add a hyphenated `generic_token` sample to Task 3. (analyzer A-1)

Blocking (Decision): B-6. The `private_key` pattern starts with `-----` (`credential_scanner.py:46`). Without `-e` or `--`, grep reads it as an option, exits 2, and `if grep -q` treats exit 2 as no match, so the gate fails open. The spec requires fail closed. Changes the check: use `-e "$pattern"` and treat a grep exit above 1 as a refusal. (analyzer A-3)

Medium: M-1. `\s` inside a bracket must become `[^[:space:]"']`, not `[^[[:space:]]"']`, and the patterns that hold both quote characters need `"` quoting or `$'...'` (`credential_scanner.py:43`). (A-2)

Medium: M-2. The dash check runs under `LC_ALL=C` (`settle.sh:170`); the new check should too, so a UTF-8 locale cannot split a value. (A-4)

Medium: M-3. The `detect-secrets` pre-commit hook (`.pre-commit-config.yaml:39`) was missing from the plan; handled already by an acceptance bullet added to Task 5 before this review.

Note: N-1. Task 1 says ten patterns and lists nine tags (`github_classic_token` is covered by `github_token`). Correct, wording loose. (A-8)

Note: N-2. The plan holds two tests where the spec says one (Task 3 is the agreement guard). Not a scope breach; drop it only if the owner reads "one test" strictly.

[INFERRED] The generic password and token patterns may refuse an ordinary sentence; no current fixture shows it.

## Route

Counts: blocking 6, label_high 4, medium 3. Under the routing rule of `~/.claude/skills/sc-workflow-protocol/refs/remediation.md` (`B >= 4`) the route is `regenerate`.

## Deviations from the protocol (stated, not hidden)

- The two Tier 2 cards were not run through `confidence-calibrator` one by one (Wave 3C), and the Wave 4 debate through `sc-adversarial-protocol` was not run. Every blocking finding above was re-checked by the orchestrator against `settle.sh`, the `Makefile` and the scanner, and the three that two reviewers raised independently are confirmed twice. The merge is therefore "findings confirmed by direct read", not a scored debate, and `merge_method: adversarial` is not claimed.
- The reviewer pin and the harness disagree on model class for the qa card (it reports GPT), so class independence is unverified.
- The Tier 1 calibrator first scored a short summary (0.80) and then the full report (0.82); both are below 0.85.

## Recommendation

Do not run `/sc:implement` on this plan. Regenerate it with the six blocking findings as constraints, then review it again (at most two fix rounds, then ask the owner).
