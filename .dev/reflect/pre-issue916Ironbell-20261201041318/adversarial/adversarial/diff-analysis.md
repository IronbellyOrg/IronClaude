# Diff Analysis: Reviewer-Card Comparison (issue 916 plan audit)

## Metadata
- Generated: 2026-12-01T04:30:00Z
- Mode: A (--compare), depth standard, focus: correctness, coverage, deviation-classification
- Variants compared: 3
  - Variant 1 = reviewer-1-card.md (sonnet class, analyzer; self 0.85, calibrated 0.80)
  - Variant 2 = reviewer-2-card.md (haiku class, qa; self 0.97, calibrated 0.72)
  - Variant 3 = reviewer-3-card.md (opus class, refactorer; self 0.80, calibrated 0.79)
- Per-finding calibrated confidence (from artifacts/calibration.yaml): V1 {F1 0.90, F2 0.60, F3 0.85, F4 0.70}; V2 {F1 0.90}; V3 {F1 0.85, F2 0.70, F3 0.85, F4 0.90, F5 0.90}
- Grade rule applied in this run: Blocking only if correcting the text changes a named decision, required behaviour or acceptance check, or a required deliverable is missing, or safety is at stake; otherwise Medium (real, non-blocking) or Note (form only).
- Total differences found: 21
- Categories: structural (4), content (6), contradictions (2), unique (6), shared assumptions (3 promoted; 1 further STATED assumption documented, not counted)
- Source of "requirements" for scoring: the plan under audit (TASK-WF-issue916Ironbell-20261201-041126.md) and its spec source.md; the card obligations are verdict, graded findings, file:line citations, a "what I checked" disclosure, and a self-report line.
- Signal-term matching for taxonomy tagging is by meaning, not by substring.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Verdict line | "FAIL. F1 is a Blocking (Decision) finding. The rest are Medium or Note." | "FAIL. Task 1 requires an inventory conclusion contradicted by an existing caller." | "FAIL. One Blocking finding (F1). The 32 files are the right ones, the order works, and the only plugin mirror check is handled." | Low |
| S-002 | Finding granularity | 4 findings (1 Blocking, 1 Medium, 2 Note) | 1 finding (Blocking) | 5 findings (1 Blocking, 2 Medium, 2 Note) | Medium |
| S-003 | Grade-label reconciliation | none | Adds a parenthetical: reviewer category "Drift", label "MEDIUM", "Graded by consequence: Blocking (Decision)" | none | Low |
| S-004 | Disclosure of what was not checked | "Not checked: issue 932 state and the HTTP 400 claim [INFERRED]" | "Runtime model selection, environment overrides and live gateway behavior not verified" | "Not finished [INFERRED]: other callers passing a per-call model to the rest of the 32 (rf-*, deep-research); full bodies of tests/audit tests; issue 932 and HTTP 400 facts" | Low |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|-------|-----------|-----------|-----------|----------|
| C-001 | Task 1 acceptance bullet "only `merge-executor` among the 32 has a caller that can override `inherit`" (plan line 32; line 28; grounding `codegraph-grounding.md:22-26`) | F1 Blocking (Decision). Two counterexamples: `implement-retry-adviser` (`retry.md:187`, `:189`) and `troubleshoot-analyst` (`sc-troubleshoot-protocol/SKILL.md:406`, `:414`, `:39`; `commands/troubleshoot.md:55`). Fix: list at least those callers with file and line; acceptance names three agents and says the list may be incomplete | F1 Blocking (Decision). One counterexample: `implement-retry-adviser` (`retry.md:100`, `:187`). Notes coverage matrix marks INF-008 covered. No fix text | F1 Blocking (Decision). Two counterexamples: `troubleshoot-analyst` (`SKILL.md:406`, `:414`; `commands/troubleshoot.md:55`) and `implement-retry-adviser` (`retry.md:71`, `:172`, `:176-179`; `docs/reference/model-aliases.md:180`). Fix: add both to line 28, name three agents on line 32 | High |
| C-002 | Scope of the caller sweep | F2 Medium. The 32 agents were not each swept; the Grep matched only literal `model: "<alias>"`; whether `sc-adversarial --agents` or `sc-brainstorm` dispatch other named agents is not established [INFERRED]. Task 1 should require a per-agent caller check | Not raised | Not raised as a finding; disclosed only as "not finished [INFERRED]" in the checked section | Medium |
| C-003 | Task 11 pytest scope (plan line 132) | Not raised | Not raised | F2 Medium. Runs only `tests/skills`, `tests/agents`, `tests/commands`; about 16 `tests/audit/` files read agent files, plus `tests/troubleshoot/test_diagnostic_worker_contract.py:33-43` and `tests/unit/test_cli_install.py`. Spot checks show no break; CI runs the full suite (`.github/workflows/test.yml:47`) | Medium |
| C-004 | Formatting gate gap (plan lines 104, 132) | Not raised | Not raised | F3 Medium. CI runs `ruff format --check src/ tests/` (`test.yml:106`; `.pre-commit-config.yaml:126-134`); the plan runs only `make lint` (`ruff check .`, `Makefile:48-50`) | Medium |
| C-005 | Incomplete "Depends on" lines | F3 Note. Task 9 (`.md:108`) depends on Task 6 but names a test Task 8 creates; should name Task 8 | Not raised | F4 Note. Lines 75, 81, 97: Task 6 depends only on Task 1 but its `grep -L` check needs Tasks 2-5; Task 8 depends only on Task 6 but needs Tasks 2-6. No effect when run in file order (`sc-implement-protocol/SKILL.md:97`, `:115`) | Low |
| C-006 | Task 9 pointers into `docs/reference/model-aliases.md` | F4 Note. Lines 3, 50, 150 also say issue 916 owns migration and stay true; pin the acceptance wording to line 33 (plan line 113) | Not raised | F5 Note. Plan line 110 says read "line 17" first; line 17 is about launcher tier access; lines 3, 50, 150 mention issue 916. Only the pointer is wrong | Low |

## Contradictions

| # | Point of Conflict | Variant 1 | Variant 2 | Variant 3 | Impact |
|---|-------------------|-----------|-----------|-----------|--------|
| X-001 | Which lines of `src/superclaude/skills/sc-implement-protocol/refs/retry.md` prove the adviser per-call model (the three cards cite non-overlapping line sets for the same claim) | `:187`, `:189` | `:100` (agent-type selection), `:187` | `:71`, `:172`, `:176-179` | Medium |
| X-002 | Whether the live proof is part of the consequence | Not mentioned | "live proof is explicitly outside the plan so its absence from the task list is not a missing deliverable" | F1 consequence says "the live proof could pick one of them and get a wrong result" | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | 1 | F2: per-agent caller-sweep requirement (broader-than-admitted inventory scope) and the "why missed" cause (literal-alias Grep misses computed model values) | Medium |
| U-002 | 1 | Cites `troubleshoot-analyst` `SKILL.md:39` and the `--models` flag text at `SKILL.md:414` | Medium |
| U-003 | 2 | Explicit grade reconciliation (category Drift, label MEDIUM, graded Blocking by consequence) and the link to coverage-matrix row INF-008 | Low |
| U-004 | 3 | F2: full-suite coverage gap in Task 11 (tests/audit, troubleshoot, unit tests) with CI line cites | Medium |
| U-005 | 3 | F3: `ruff format --check` gap between plan and CI | Medium |
| U-006 | 3 | `docs/reference/model-aliases.md:180` as in-repo corroboration of the adviser override, plus the explicit "no break" spot-check evidence for tests/audit | Medium |

## Shared Assumptions

Agreement points scanned: all three cards (a) return FAIL, (b) grade F1 Blocking, (c) accept the 32-file set as exact (V1 counted 17 with a model line, 12 sonnet, 2 opus, 3 pins; V2 "five edit groups total 32"; V3 listed all 32), (d) state that live gateway/runtime behaviour was not verified, (e) rely on the existing `_frontmatter_model` helper for the completeness test.

| A-NNN | Assumption | Source Agreement | Impact | Status | Classification |
|-------|-----------|------------------|--------|--------|----------------|
| A-001 | An acceptance bullet that requires a false sentence in a deliverable counts as "correcting the text changes a ... required acceptance check" under the grade rule (so F1 is Blocking, not Medium) | All three grade F1 Blocking | High | Promoted | UNSTATED |
| A-002 | Boundary of the completeness check: `_frontmatter_model` returns None only when the frontmatter block has no `model:` key, and the plan's `grep -L '^model:'` (Task 6) and `grep -l '^model: sonnet'` (Task 10) match the same set. A body line that begins with `model:` outside the frontmatter would make the greps disagree with the helper. No card read agent bodies for such a line (V3 checked only "no nested `model:` key") | All three rely on helper and greps | Medium | Promoted | UNSTATED |
| A-003 | Local-to-CI state parity: a green run of the plan's local gates (`make lint`, three-directory pytest) implies a green CI run | V1 and V2 raise no gate gap; V3 F2 and F3 reject it | Medium | Promoted | UNSTATED |
| (not promoted) | The 32-file set is exact and each file's frontmatter starts with `---` | All three | - | Documented | STATED (V3 checked all 49; V1 sampled nine) |

## Taxonomy Tags (AD-5)

| Point | Signals found | Level |
|-------|---------------|-------|
| S-001 | wording, presentation | L1 |
| S-002 | organization | L2 |
| S-003 | presentation | L1 |
| S-004 | wording | L1 |
| C-001 | none (default) | L2 |
| C-002 | component, module (caller-sweep coverage of src/superclaude/cli) | L2 |
| C-003 | module, dependency (test tree reading agent files) | L2 |
| C-004 | formatting | L1 |
| C-005 | dependency | L2 |
| C-006 | wording | L1 |
| X-001 | none (default) | L2 |
| X-002 | none (default) | L2 |
| A-001 | none (default) | L2 |
| A-002 | boundary, guard, validation rule | L3 |
| A-003 | state, invariant | L3 |

Coverage: L1 = 5, L2 = 8, L3 = 2. All three levels have more than zero points, so the taxonomy coverage gate needs no forced round.

## Summary
- Total structural differences: 4
- Total content differences: 6
- Total contradictions: 2
- Total unique contributions: 6
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0)
- total_diff_points for convergence (S + C + X + A) = 4 + 6 + 2 + 3 = 15
- Highest-severity items: C-001
- Similarity check: differences far exceed 10% of comparable items, debate is not skipped.
