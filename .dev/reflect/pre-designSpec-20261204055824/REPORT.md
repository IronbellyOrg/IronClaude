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

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Rename `_read_prompts` to `read_prompts` (public); update its two callers in the same file | source.md:57 | task 1 (1.00) |
| INF-002 | Implemented by splitting the already validated string; no new regex. | source.md:58 | task 2 (0.71) |
| INF-003 | the `Stage:` and `Level:` values of a `next-steps.md` text (level through `normalize_level`), `None` when a line is absent. | source.md:59 | task 3 (1.00) |
| INF-004 | holds the logic as pure functions that take paths and return a plain dict | source.md:34 | none (best task 4, 0.56) |
| INF-005 | One new Click command, `pending-list`, is registered in `cli.py` beside `claim-status` and `handoff-show` | source.md:34 | task 6 (0.67) |
| INF-006 | required; the coordinator's approvals directory (must already exist) | source.md:67 | none (best task 5, 0.25) |
| INF-007 | one JSON object, `sort_keys`, no issue text, no file bodies | source.md:76 | task 6 (0.71) |
| INF-008 | Each is a candidate for the existing adoption steps. It is data, not authorization | source.md:97 | none (best task 9, 0.33) |
| INF-009 | both `issue-summary.md` and `next-steps.md` exist as regular files | source.md:98 | task 4 (1.00) |
| INF-010 | Closed `word` set: `level-unknown`, `level-conflict`, `launch-prompt-invalid`, `stage-no-brief` | source.md:99 | task 4 (0.71) |
| INF-011 | `copies` is the number of worktrees holding that same (issue, kind) | source.md:100 | task 5 (1.00) |
| INF-012 | with `--all` they are listed in an `adopted` array with the row state, `updated_at` and the entry's `claimed_at` | source.md:101 | task 4 (0.70) |
| INF-013 | `0` for a successful read (even when `report` is non-empty), `1` for `refused:<reason>` | source.md:104 | task 6 (0.89) |
| INF-014 | exist as real directories (lstat; symlink or missing is a refusal) | source.md:108 | task 5 (0.86) |
| INF-015 | Entries in any other state are not listed | source.md:109 | task 4 (1.00) |
| INF-016 | For each claimed entry resolve `(level, stage, source)` in the contract's order | source.md:110 | task 4 (0.89) |
| INF-017 | `row-invalid` is `adoption-row-invalid` (never read as absent) | source.md:115 | task 4 (0.80) |
| INF-018 | at most 500 names per `.dev/issues` folder | source.md:116 | task 5 (0.83) |
| INF-019 | Repeated wakes: the command keeps no state. | source.md:119 | none (best task 1, 0.20) |
| INF-020 | Verified by a test that runs the command with `subprocess`, `socket` and file-write functions patched to fail | source.md:131 | none (best task 4, 0.40) |
| INF-021 | A worktree outside it, a symlinked child or a symlink anywhere on the path is never listed. | source.md:132 | task 5 (1.00) |
| INF-022 | No file bodies or issue text in output | source.md:133 | task 5 (0.80) |
| INF-023 | Foreign or unclaimed issue numbers in worktrees are ignored | source.md:134 | task 5 (0.67) |
| INF-024 | once per wake, before the per-issue steps, run `superclaude issue-pipeline pending-list | source.md:142 | task 7 (1.00) |
| INF-025 | noticed through the `/sc:sweep` report it already reads, WC-16 | source.md:144 | task 8 (1.00) |
| INF-026 | keep the closed result format, the rename-to-done rules and the presence-not-time rule as they stand | source.md:147 | task 8 (0.90) |
| INF-027 | with the empty acceptance table of section 10 | source.md:148 | task 9 (0.80) |
| INF-028 | no change, except that if its scaffolding names a discovery step, add one line pointing to `pending-list` as the existing read | source.md:149 | none (best task 7, 0.58) |
| INF-029 | no longer occurs in the contract | source.md:157 | none (best task 1, 0.33) |
| INF-030 | assert `pending-list` appears in `issue-pipeline --help` (extend the existing group test) | source.md:156 | none (best task 6, 0.56) |
| INF-031 | then `make lint`, `make sync-dev`, `make verify-sync` | source.md:160 | task 9 (1.00) |
| INF-032 | Do not mark a row met without its evidence; a missing row stays `Not observed`. | source.md:176 | task 9 (0.62) |
| INF-033 | if no scheduled wake exists, the record states that the wake was started by hand | source.md:176 | task 9 (0.88) |
| INF-034 | a `report` row is told to the owner and starts nothing | source.md:143 | task 7 (1.00) |
| INF-035 | Leave WC-16 and WC-19 untouched: they describe what the sweep does, which is correct. | source.md:146 | task 7 (0.62) |
| INF-036 | no write, no lock, no rename, no `subprocess`, no network, no GitHub or ClickUp call | source.md:131 | none (best task 4, 0.50) |
| INF-037 | a value above 1 means the coordinator must report and act on none of them | source.md:100 | none (best task 4, 0.50) |
| INF-038 | older schema-1 and schema-2 stores read without writing (file bytes and mtime unchanged) | source.md:155 | task 4 (0.70) |
| INF-039 | `result.done` and `stage.done` never appear. | source.md:100 | task 5 (0.75) |

Dropped at emission (quote not found in the spec): INF-040.

## Dropped citations

The evidence validator re-Read all 185 citations of `adversarial/merged-output.md` and dropped 3. They were removed or corrected in the card (dropped, not downgraded). None sits in a graded Deviations row, so `finding_counts` is unchanged.

- Checked-and-found-sound, Task 6: `cli.py:795-808` is inside `stage_status_command`, not `claim_status_command` (which is at 877-902). The range was removed; the claim stands on `cli.py:885-901`.
- Follow-up INV-011: citation `R2V2:30` did not support "the 500-name bound is under-specified" (that line is about sorting). Removed.
- Follow-up INV-017: "about 40 sibling worktrees" was not supported. The validator's Glob found 24 worktree directories holding `result.md` for issues 611, 895 and 898 (21 hold all three). The card now says "many sibling worktrees (24 directories, 21 holding all three)".
- Offset citations kept with corrections: `CONS:30` is `CONS:26` (fixed in the card); `SPEC:132` is `SPEC:133`, `plan:34` is `plan:30`, `plan:75` is `plan:90` for one quote (claims hold, left as written).
- The 39 inferred requirement rows were verified mechanically (script `artifacts/cover.py`: each verbatim quote must be a substring of a spec line; INF-040 failed and never entered the matrix).

## Recommendations

### Recommendation R-001: repair Task 4 (B1)
- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/TASK-WF-designSpec-20261204-055333.md` (Task 4 body and acceptance criteria)
- **Change:** add closed stage and level validation, map bad values to `level-unknown`, add the three test cases (see B1).
- **Verifier:** re-run `/sc:reflect --mode pre` on the repaired plan; B1 must come back resolved.
- **Linked deviation(s):** B1
- **Priority:** P0

### Recommendation R-002: repair Task 5's read-only test (B2)
- **File:** same plan, Task 5 acceptance criteria
- **Change:** replace the read-only test bullet by the B2 fix text.
- **Verifier:** re-review; B2 resolved.
- **Linked deviation(s):** B2
- **Priority:** P0

### Recommendation R-003: repair Task 8's acceptance check (B3)
- **File:** same plan, Task 8 acceptance criteria
- **Change:** narrow the check as in B3.
- **Verifier:** re-review; B3 resolved.
- **Linked deviation(s):** B3
- **Priority:** P0

### Recommendation R-004: leave the Medium and Note findings to the executor or a later plan revision
- **File:** n/a
- **Change:** none now; M1 to M6 and N1, N2 are recorded in the merged card for `/sc:implement` to pick up.
- **Verifier:** the Task 3, 4, 5, 6 and 7 acceptance bullets when they run.
- **Linked deviation(s):** M1 to M6, N1, N2
- **Priority:** P2

## Inferred-claim audit

- `citations_inferred: 1` (M5, tagged `[INFERRED]` in the card)
- Inferred-fraction: 1 / 185 = 0.01
