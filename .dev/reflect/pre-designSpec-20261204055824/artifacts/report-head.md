# Reflect report: pre-execution review of the plan for issue 770

```yaml
contract_version: 1.9.0
status: partial          # 3 of 185 citations were dropped by the evidence validator (none in a graded finding)
mode: pre
tier_reached: 2
confidence_calibrated: 0.73   # mean of the two blind reviewer-card calibrations (0.72 and 0.74); the Tier 1 card scored 0.78
citations_total: 185
citations_revalidated: 185
citations_dropped: 3
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

- Plan reviewed: `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/TASK-WF-designSpec-20261204-055333.md` (9 tasks, 5 phases).
- Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/source.md` (188 lines, a component design for `issue-pipeline pending-list`).
- Run folder: `.dev/reflect/pre-designSpec-20261204055824/` (merged card `adversarial/merged-output.md`, debate in `adversarial/adversarial/`, reviewer cards in `reviewer-cards/`).

## Verdict

**FAIL: 3 blocking findings, 6 Medium, 2 Note.** Every spec requirement has a task, but three plan texts would produce a wrong result if followed as written. None needs a new design; each is a text repair in one task. The plan is not ready for `/sc:implement` until B1 to B3 are repaired.

Tier 2 ran (two reviewers: haiku-class analyzer and opus-class qa; the executor class, sonnet, was excluded from the reviewer pool and used as calibrator and judge). Tier 2 was forced by three signals: the spec has no requirement ids (40 inferred rows against 0 parsed, so `coverage_degraded: parsed-sparse`), the plan touches three domains (code, tests, docs), and the structural density was 0.2564. The adversarial merge converged at 0.8095 against a 0.80 threshold; counted by final grade the figure is 0.714 (invariant INV-014), so treat the convergence as marginal. The one HIGH invariant found by the probe (INV-022) was cleared by a documented decision, not by a further debate round (see `adversarial/adversarial/invariant-probe.md`).

## Findings (full text with evidence: `adversarial/merged-output.md`)

| id | grade | claim | fix |
|---|---|---|---|
| B1 | Blocking (Decision) | Task 4 can list an unsupported stage as an `unadopted` candidate, and a malformed stage makes `adopt_show` raise `bad-stage`, aborting the whole listing (plan:60, source:97, source:104; approval_record.py:39, 61-64, 126-129) | Validate stage and level against the closed sets before classification or lookup; map bad values to the existing word `level-unknown` (keeps the seven-word constraint); add tests for unknown, blank and upper-case values |
| B2 | Blocking (Missing), label HIGH | Task 5's read-only test patches only rename, replace, remove and unlink; the spec names "file-write functions patched to fail" and a run of the command (source:131, plan:76) | Run the verb through `CliRunner` too; patch write-mode `open`, `os.open`, `Path.write_*`, `os.mkdir`, `os.makedirs` only; recursive snapshot including `launch_cwd` |
| B3 | Blocking (Decision) | Task 8's check says the only remaining `/sc:sweep` mentions are three named ones; many legitimate mentions exist and plan:115 forbids changing them (plan:114; sweep.md:27-30) | Narrow the check to sentences that name `/sc:sweep` together with `result.md` or `stage.md` |
| M1 | Medium | No test pins "authorizes nothing" at clause level or the absence of an `approved` word (source:129, 135) | Add the clause pin and a CLI assertion |
| M2 | Medium | Output schema and counts keys not pinned by any check (source:74-117) | One golden-output test, plus one for `--all` |
| M3 | Medium | Task 3 says "choose a line the same way `check_next_steps` does" but that checker refuses unless exactly one line exists (stage_steps.py:109-114) | State the duplicate-line rule and test it |
| M4 | Medium | Constraints say the import-boundary scan covers the new module; it covers only `issue_watch` (test_module_boundaries.py:33-34) | Correct the Constraint; add an AST import check in `test_discover.py` |
| M5 | Medium | No defined sort key for report rows without `issue` (plan:23, plan:72) | Define the key and test a mixed list |
| M6 | Medium | Task 6 never says an explicit `--config` path is used first (source:70, plan:86) | State the order and add a case |
| N1 | Note | Task 1's grep for `_read_prompts` can trip on test names (plan:33) | Use a word-boundary pattern |
| N2 | Note | `governed` array row fields undefined (plan:60) | Define them |

Dropped as non-defects by the debate: the two dependency-declaration findings (the executor runs tasks in source order and ignores `Depends on:`, `src/superclaude/skills/sc-implement-protocol/SKILL.md:97,115`) and one CLI test-case suggestion. A recorded dissent: the haiku-class advocate kept the missing `approved`-word assertion as Blocking (Missing); the card grades it Medium (M1).

Follow-up candidates (not graded, not debated; ten Medium and eight Low probe items, listed in the merged card): among them, possible duplicate `result.md` files across sibling worktrees (INV-017), listing of old `claimed` entries at every wake (INV-007) and per-item failures that would abort the listing (INV-003).

## Coverage

Matrix artifact: `artifacts/coverage-matrix.json`. Parsed ids 0 (`coverage_pct` null); inferred rows 39 valid (one dropped at emission, INF-040, whose quote was plan text); union coverage 29 of 39 = 0.7436 by the deterministic containment rule; the ten rows it left unmapped were checked by both reviewers and confirmed covered in substance (wording-only misses). `S_dev_density` (union) 0.2564.

