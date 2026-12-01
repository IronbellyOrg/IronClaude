---
variant: 2
persona: analyzer
issue: 899
chosen_option: E (claim extracts criteria deterministically; reflect reads one marked block and pins its matcher; tier choice stays on the existing --depth port)
contract_bump: minor, 1.9.0 -> 1.10.0
---

# Variant 2 (analyzer): reflect, acceptance criteria and the tier choice

## 1. Position

Both sides change, but only a little, and the tier rubric does not change. Option E: the claim gets a
deterministic script that copies the issue's own criteria (the `## Acceptance Criteria` heading,
the `## Done when` heading, or a bug's `## Expected Behavior`) into a marked block at the end of
`issue-summary.md`. Reflect gets a deterministic "Pass 0" that reads that one block shape, plus a
pinned matcher script, and reports criteria coverage in four new contract fields (minor bump to
1.10.0). The `parsed-sparse` pre-filter and the §5.3 rows stay as they are. The evidence below
shows that the missing criteria are a review-quality problem, not the reason issue plans reach
Tier 2. Labels would not have changed either measured run. The cheap path for simple issues
comes from the central depth word arriving on reflect's existing `--depth` port. Issue 898
carries that word and issue 923 decides it.

## 2. Root-cause analysis

### 2.1 The two issue-derived runs (read from disk in the issue-963 worktree)

| | #915 plan (`archive/TASK-WF-issueSummary-20261129-000145`) | #926 plan (`done/TASK-WF-issueSummary-20261130-031007`) |
|---|---|---|
| Claim complexity | medium, 15 h (`source.md:5-6`) | simple, 3 h (`source.md:5-6`) |
| Plan depth | `depth: quick` (plan `:5`) | `depth: quick` (plan `:5`) |
| Parsed / inferred rows | 0 / 22 (`reflect-pre/coverage.md:36`) | 0 / 47 (`artifacts/coverage.json:67-68`) |
| Union matched | 7 of 22 = 0.3182 | 20 of 47 = 0.4255 |
| `S_dev_density` | 0.6818 in REPORT (`REPORT.md:22`), 0.75 in `tier_decision.yaml:16` | 0.5745 (`tier_decision.yaml:15`) |
| `S_domains` | 3 (`tier_decision.yaml:15`) | 3 (`tier_decision.yaml:14`) |
| Calibrated C | 0.58 (`tier_decision.yaml:13`) | 0.68 (`tier_decision.yaml:16`) |
| Fired rule recorded | 4 | 5 (wrong: with `S_domains` 3, row 4 is the first match, `SKILL.md:424-425`) |
| Tier 2 outcome | FAIL, 4 blocking findings (`REPORT.md:13-15`) | PASS, 0 blocking, 4 medium (`REPORT.md:83`) |

The calibrator wrote for #926: "Workflow depth quick is not a reflect depth override"
(`artifacts/t1-calibration.md:32`). The plan carried `depth: quick`, but reflect ran at its default.

### 2.2 Counterfactual: would labels have given Tier 1? Arithmetic per gate

"Labels present" means the issue's criteria appear in the spec as parsed IDs (for example `R-1`..`R-5`).

1. **Flag (`inferred_count > parsed_count`, `SKILL.md:284`).** The summary still carries its
   cheatsheet, analysis and decisions, and Pass 2 still infers rows from them. #915: 5 parsed
   against 22 inferred, and 22 > 5 still sets the flag. #926: 2 against 47, and 47 > 2 still sets it.
2. **Row 4 (`S_domains >= 3`).** `S_domains` counts file-path domains in
   {code, infra, docs, tests, config} (`refs/reflection-rubric.md:102`). Labels do not change the
   plan's paths, so the value stays 3 for both runs and row 4 fires for both.
3. **Row 5 (`S_dev_density > 0.20`).** Parsed rows match only on the literal ID in a task line
   (`coverage-mapping.md:89-91`). If the plan does not cite the labels, the labels add unmapped rows:
   #915 has (5 + 15) / 27 = 0.7407 and #926 has (2 + 27) / 49 = 0.5918. Best case: reflect sees only
   the issue's criteria. I recomputed containment of each criterion against the plan with the
   recorded tokenizer of the #915 run (`reflect-pre/coverage-check.py:6-16`):
   - #915: AC1 0.5385, AC2 0.6875, AC3 0.6667, AC4 0.6875, AC5 0.5625. That is 3 of 5 matched,
     density 0.40. If `## Phase` lines are counted as part of the task above them, AC1 becomes
     0.6154 and AC5 0.4375, giving 4 of 5 and density 0.20, which does not fire.
   - #926: AC1 0.5333 (none) and AC2 0.6364 (Task 2), so 1 of 2 matched and density 0.50.
   Row 5 still fires in three of the four variants.
4. **Row 6 (`C < 0.85`).** C is the mean of five dimensions (`SKILL.md:405`). Even with Coverage
   completeness raised to 1.00, #915 gives (0.65 + 1.00 + 0.30 + 0.75 + 0.65) / 5 = 0.67
   (`reflect-pre/t1-calibration.md:11-19`) and #926 gives (0.90 + 1.00 + 0.35 + 0.80 + 0.80) / 5 =
   0.77 (`artifacts/t1-calibration.md:12-20`). Both stay below 0.85. The lowest dimension is
   Deviation-classification clarity (0.30 and 0.35), because the T1 card did not use the taxonomy.
   Criteria do not affect that score.

**Answer: no.** Fixing the labels alone moves neither run to Tier 1. Rows 4 and 6 fire for both in
every variant.

### 2.3 The wider "0 parsed, many inferred" runs

My count is read-only: every `tier_decision.yaml` under `/home/coder/workspaces` whose path matches
`*reflect-pre*` or `*reflect/pre*`, deduplicated by md5. That gives 5,299 files and 200 distinct
runs: 181 at Tier 2, 13 at Tier 1, 6 unreadable, and 156 `parsed-sparse`. 123 Tier 2 runs record a
numbered row: row 4 in 80, row 6 in 22, row 5 in 17 and row 8 in 4. Row 8 means no escalation row
matched, so only the flag forced Tier 2; one of those 4 was pinned with `--tier 2`
(`issue-676/.dev/reflect/pre-TASK-WF-addTheSharedCode-...-shadow04`). So the flag alone decided at
most 3 of 123 runs (2.4%). 33 parsed-sparse Tier 2 runs record no row and cannot be classified.
Row 4 is the largest single driver: 80 of 123 (65%).

### 2.4 Root causes, ranked by evidence

- **RC1: no depth word reaches reflect.** Workflow calls reflect with "defaults for every other
  flag" (`sc-workflow-protocol/SKILL.md:91`). #926 is a simple issue with a quick plan, and it was
  still reviewed by the rubric. The watcher's plan stage hardcodes `--depth standard` for every
  issue (`cli/issue_pipeline/templates/worker-brief.txt:28`). Issue 898 fixes the pass-through on
  the interactive path. Issue 923 must decide which word applies.
- **RC2: row 4 fires on ordinary plans.** In a pre-execution plan, code plus tests plus docs is the
  normal shape of a change, and it already scores 3. This is reflect's own review-risk rule, and it
  runs before the density and confidence rows.
- **RC3: the spec is broader than the criteria.** The summary mixes the scope, a cheatsheet,
  analysis, a Decided block and process notes. Pass 2 turns every imperative into a row: #926
  `INF-028` "The orchestrator will write one combined ... check" and `INF-044` "Do not edit another
  repository" (`coverage.json:45,61`). Plans put negative constraints under `## Constraints`, which
  the matcher does not read (`coverage.json:11`). Density measures word overlap with that mixture,
  not with the issue's done-conditions. This is where the missing criteria matter.
- **RC4: the matcher cannot be reproduced.** The stopword set is described but never listed
  (`coverage-mapping.md:52-54`). #915 used a script with its own 57-word set
  (`coverage-check.py:6`). #926 computed its ratios by hand with a tokenizer that keeps hyphens
  (`coverage.json:12,15`). Re-running #926's 47 rows with the #915 tokenizer gives 25 matches, not
  20, and density 0.4681 instead of 0.5745: the same inputs move by 0.106.
- **RC5: T1 card quality.** Deviation-classification clarity scored 0.30 and 0.35, which caps C
  below 0.85 on its own.

## 3. Answers to open questions 1 to 8

1. **Where criteria come from, and whether they are consistent enough.** The `/sc:issue --create`
   feature templates have `## Acceptance Criteria` (`templates/issue-feature-simple.md:19`,
   `issue-feature-complex.md:19`). The bug templates have `## Expected Behavior` and no criteria
   heading (`issue-bug-simple.md:16`, `issue-bug-complex.md:16`). Issues written by people use
   `## Done when`. Of today's 145 open issues (`gh issue list`, read-only): 56 have the AC heading,
   every one with list items; 72 have `## Done when`, every one as a heading; 9 are bug-template
   issues with Expected Behavior; 8 are free-form. So 137 of 145 (94.5%) carry a heading a script
   can find. That is consistent enough for heading-based extraction, but not for a labelling
   scheme. Brainstorm output is model-written and has no fixed shape.
2. **Who owns the shapes.** The claim owns the issue shapes, through one deterministic script.
   Reflect owns one document shape: the marked block. Workflow does not own either. It takes
   exactly one source (`sc-workflow-protocol/refs/input-parse.md:5`), and its reflect call belongs
   to issue 898.
3. **Is the parsed-sparse pre-filter right?** It measures labelling style, not risk. With 0 labels,
   Tier 1 cannot be reached at `standard`: row 1 needs a non-null parsed `coverage_pct`
   (`SKILL.md:420`), and rows 2 and 8 are blocked by the flag (`SKILL.md:432`). But it decided at
   most 3 of 123 runs. Changing it is a gate semantic change, which is a major bump
   (`SKILL.md:1000`), for almost no effect. Keep it unchanged here and re-test it on issue 923's
   labelled set.
4. **Bugs.** The script reads `## Expected Behavior` as shape `bug-expected`. Simple bugs never
   reach workflow or reflect (`refs/chains.md:14`); the block still gives
   `/sc:troubleshoot --context <S>` and `/sc:implement` the done-condition. Medium and complex bugs
   get their workflow package from troubleshoot (`chains.md:15-16`). Whether its remediation source
   carries the block is UNVERIFIED. Reflect then reports `criteria_shape: null`, which is loud, and
   a follow-up is filed.
5. **Contract, tests and evals.** A minor bump to 1.10.0: four new top-level fields and one optional
   row key, with no existing field changed. Section 8 names the tests and evals.
6. **Medium and complex path.** The interactive chain plans from the design doc (`chains.md:12-13`).
   Add one deterministic chain step after `/sc:design` that appends the same block to the design
   doc. The watcher's plan stage already plans from the summary (`worker-brief.txt:28`), so the
   block reaches reflect there with no change.
7. **Fit with the central system.** See section 6. Reflect consumes one depth word on `--depth`.
   It keeps its plan-measured risk rubric for `standard`. It never derives complexity itself.
8. **Now or after 923.** The extractor, the reflect Pass 0, the matcher script, the contract fields,
   the tests and the eval can be built now. Waiting for 923: the complexity-to-depth mapping, any
   change to the pre-filter or row 4 for UC-1, and the hardcoded `--depth standard` in the watcher
   brief (section 8).

## 4. Options

| Option | What changes | Files | Bump | AC heading / Done when / free-form, with no edit to the issue | Bugs | Verdict |
|---|---|---|---|---|---|---|
| **A**: the claim worker copies the criteria into a summary section | Template plus a Wave 4 instruction | `templates/issue-summary.md`, `refs/claim.md` | none | Depends on the worker. The copy is a model output, so it is not deterministic (seed brief constraint) | The worker may copy Expected Behavior | **Rejected alone.** Reflect still mixes those lines into Pass 2 with no criteria view. Its deterministic form is part of E |
| **B**: reflect learns the issue shapes | Reflect parses AC, Done when and Expected Behavior headings in `--spec` | `coverage-mapping.md`, `SKILL.md` | minor | Reflect never sees them. `source.md` is the summary, whose template has no such section (`templates/issue-summary.md:1-24`), or a design doc. Reflect would have to call GitHub itself | Same gap | **Rejected.** It ties a generic plan checker to GitHub and misses the design path |
| **C**: claim normalizes, reflect reads one block, and criteria waive the pre-filter | C as in E, plus a rubric waiver when every criterion is matched | E's files plus `SKILL.md` §5.3 | **major** (gate semantics) | All three, deterministically | Expected Behavior | **Waiver rejected.** It moves at most 3 of 123 runs. With 2 to 5 rows, a coverage ratio jumps between 0.20 and 0.50 on one row (§2.2), which is too volatile for a gate |
| **D**: labels in `/sc:issue --create` | Templates emit `R-n` IDs on criteria | `templates/issue-*.md`, `refs/create.md` | none | New issues only. The 145 open issues are unchanged, and terms are added to issues against the constraint | Bug templates would need labels too | **Rejected.** Without plan citations density rises (0.7407 and 0.5918), and the flag still fires (22 > 5, 47 > 2) |
| **E** (chosen): C without the waiver, plus a pinned matcher, with the tier set by the depth word | Claim script and block; reflect Pass 0, script and four fields | Section 5 | minor | AC heading and Done when become the block. Free-form gives `shape=none`, count 0, and today's Pass 2 behaviour | `bug-expected`, see Q4 | **Chosen.** Deterministic, no issue edits, additive contract, and it fixes the RC3 and RC4 review defects without touching gates |

## 5. Design of option E

### 5.1 Claim side

**New script `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`.** It follows the
pattern of the existing scripts, which run as
`uv run --no-project python "<skill base>/scripts/<name>.py"` (`refs/claim.md:51`).

- **`extract --repo <R> --number <N> --out <D>/criteria.md`.** Reads the body with
  `gh issue view <N> --repo <R> --json body -q .body` (read-only; the claim already reads `body`,
  `claim.md:27`). Tests use `--body-file <path>` instead. Prints one JSON line
  `{"shape":..,"count":..,"out":..}`.
- **Shape:** the first heading match in this order, at any heading level and ignoring case:
  `acceptance criteria` gives `ac-heading`; `done when` gives `done-when`; `expected behavio(u)r`
  gives `bug-expected`. Otherwise the shape is `none`.
- **Items:** the top-level list items below the heading, until the next heading of the same or a
  higher level. `[ ]` and `[x]` marks are removed and indented sub-items are joined to their parent
  with "; ". A section with no list item gives one item per non-empty paragraph. Fenced code and
  HTML comments are skipped. A section whose only text is "Not known yet" (the create templates use
  that phrase) gives 0 items.
- **`append --criteria <file> --to <file>`.** Replaces an existing marked block in place, or
  appends the block at the end of the file. Running it twice leaves one block.
- **Block format** (fixed). Plain bullets, because reflect notes that the workflow gate rejects
  checkbox and numbered-list lines (`sc-reflect-protocol/SKILL.md:372`):

```text
## Acceptance criteria (from the issue)
<!-- sc:issue:criteria v1 shape=ac-heading count=2 -->
- AC-1: The current GLM-5.3 and old Qwen model configuration is updated to the requested replacements using verified gateway identifiers.
- AC-2: Relevant picker, profile and tier mappings agree, and existing unrelated model ordering is preserved.
<!-- /sc:issue:criteria -->
```

`AC-<n>` is deliberately not added to `ID_REGEX` (`coverage-mapping.md:211`). This keeps Pass 1 and
`coverage_pct` unchanged, and it avoids specs that use `AC-0.4`-style labels, which other runs
already contain (`enrichment/codebase-context.md:14`).

**`refs/claim.md` Wave 4** (after the worker returns, `claim.md:54-64`). The orchestrator runs
`extract`, then `append --to <D>/issue-summary.md`. If the script fails, the claim does not stop;
the final output gets one line saying the summary has no criteria block. The worker's template and
the `spec-route` rule are unchanged.

**`refs/chains.md` rows "Feature, medium" and "Feature, complex"** (`:12-13`). Add a step between
`/sc:design` and `/sc:workflow`:
`uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/<N>/criteria.md --to <design doc>`.
This uses the installed path, per the project rule. `.dev/issues/<N>/` is copied into the worktree
(`claim.md:84`).

### 5.2 Reflect side

**New script `src/superclaude/skills/sc-reflect-protocol/scripts/coverage_match.py`.** It is called
with `uv run --no-project python ~/.claude/skills/sc-reflect-protocol/scripts/coverage_match.py`.
The project `.claude/skills/...` copy is the fallback, under the dual-surface rule. Eight other
skills already ship a `scripts/` folder.

- **`criteria --spec <path>`.** Finds the marker line outside fenced code and emits one row for
  each `- AC-<n>: <text>` line before the closing marker: `requirement_id: INF-NNN` (numbered
  before Pass 2's rows), `source: inferred`, `criteria_id: AC-<n>`, `quote: <text>` and
  `citation: <spec>:<line>`. Because the quote is cut by a regex, not by a model, Pass 2's quote
  rule is met by construction.
- **`match --rows <json> --tasklist <path>`.**
  - Pinned tokenizer: case-fold, then `[a-z0-9]+`, minus the 57-word stopword list recorded in the
    #915 run (`coverage-check.py:6`).
  - Pinned task text: the `## Task N:` line through the line before the next `## ` heading. A Phase
    heading ends the task, and `## Constraints` stays outside every task, as today.
  - Matching: parsed rows by exact `\b<ID>\b`, unchanged. Criteria rows by exact `\bAC-<n>\b`
    first (`match_method: exact`), otherwise by containment. Inferred rows by containment of at
    least 0.6 against a single task; the best ratio wins and ties go to the first task
    (`coverage-mapping.md:50-58`).
  - Output: per-row records; `coverage_pct` and `coverage_pct_union` with their existing meanings;
    `coverage_pct_criteria`; the unmapped lists; and the base `S_dev_density`. The orchestrator
    still adds the FR-1 and FR-4 terms (`coverage-mapping.md:170-193`). The script ends with
    assert self-checks.

**`refs/coverage-mapping.md`.** Add Pass 0, the criteria block. Pass 1 skips the block, like fenced
code, so an `R-12` quoted inside a criterion is not a parsed ID. Pass 2 drops any inferred row whose
quote overlaps a block line, and the criteria row wins. List the stopwords, the tokenizer and the
task-text boundary, and point to the script.

**`SKILL.md`.** In Step 1B.0 (`:278`), one sentence naming Pass 0 and the script. In §9.1, add the
four fields and set `contract_version` 1.10.0. In §9.3, add the advisory row "Any UC-1 consumer
(criteria): optional read". In §5.4, add the audit keys `criteria_total` and
`coverage_pct_criteria` to `tier_decision.yaml`. §5.3 is not touched. Criteria rows are a tagged
subset of the inferred rows, so `coverage_degraded`, `coverage_pct_union` and `S_dev_density` keep
their exact definitions.

**`refs/report-template.md`.** Add a section `## Acceptance criteria (from the issue)` with the
columns AC id, quote, citation, matched task, method and ratio. The T1 card and the reviewers judge
each criterion on substance. Lexical matches are only a pointer: #915's `INF-022` matched by words
while the probe it describes was missing (`reflect-pre/REPORT.md:51`).

**`src/superclaude/cli/reflect/panel_lint.py`.** Add `STABLE_FIELDS_1_10_0` and add `"1.10.0"` to
`CONTRACT_VERSIONS` (`:187`).

**The only input reflect reads for criteria** is the marker line
`<!-- sc:issue:criteria v1 shape=<shape> count=<n> -->`, the `- AC-<n>: <text>` lines and
`<!-- /sc:issue:criteria -->`, all inside its `--spec`. It never reads `.dev/issues/` and never calls
GitHub. When the marker's count differs from the lines found, `audit.log` records
`criteria_count_mismatch` and the lines found win.

**New stable fields (1.10.0):**

```yaml
criteria_shape: ac-heading | done-when | bug-expected | none | null  # null: no marked block in the spec
criteria_total: <int>
coverage_pct_criteria: <float 0.0-1.0> | null   # null when criteria_total == 0
unmapped_criteria: [AC-<n>, ...]
# per coverage-matrix row, optional: criteria_id: AC-<n>
```

## 6. Fit with the one central depth and complexity system (issues 923, 721, 930, 898)

- **What reflect consumes: one depth word on its existing `--depth quick|standard|deep` port**, which
  already works as hard overrides (`SKILL.md:394-399`). One run in the issue-898 worktree already
  stopped at Tier 1 from `--depth quick` despite `parsed-sparse`
  (`issue-898/.dev/reflect/pre-TASK-WF-makeScWorkflowPa-20261201-040734-.../tier_decision.yaml`).
  Issue 898 carries the word through workflow's call. Issue 923 decides it from the issue's
  complexity. The word must come from complexity, not from whatever depth the plan happened to get:
  #915 is medium but was planned at `depth: quick`, and its Tier 2 found 4 blocking defects; #926
  is simple, and its Tier 2 found none. Pure pass-through of `quick` would have lost #915's
  blockers. That is two cases, so they are anecdotes for 923's labelled set, not a rule.
- **What reflect keeps:** its plan-measured review-risk rubric, used only at `standard`. That covers
  C, `S_scope`, `S_domains`, `S_dev_density`, rows 3 and 3a, and its coverage pre-filters. These
  measure the actual plan or diff, which a classifier that runs before planning cannot see. The
  criteria coverage stays advisory and is not a rubric input.
- **What must not be duplicated:** reflect must not read the summary's `Complexity:` or hours line,
  and must not add an "issue-derived plan means Tier 1" rule; that would be a second evaluator,
  against 930's "one evaluator only". The claim's hours rubric (`claim.md:66-72`, issue 721) and the
  watcher's hardcoded `--depth standard` (`worker-brief.txt:28`) are both consumers that 923
  replaces with one call. 923's framework must not recompute coverage or density, which belong to
  reflect.
- Row 4 (`S_domains`) and the pre-filter are candidates for 923's labelled evaluation. Their
  thresholds change only if that data shows they do not predict where Tier 2 finds blocking defects.

## 7. Measuring success, edge cases, invariants

**Baselines.** The issue's own figures are 110 of 122 `parsed-sparse` and 114 at Tier 2, taken as
given because the counting method is unknown. The seed brief has 38 distinct runs, 14 sparse and 35
at Tier 2. Mine are 200 distinct runs by content, 156 sparse and 181 at Tier 2 (§2.3).

**Re-measurement method** (read-only script, run after the change ships):

1. Find the `tier_decision.yaml` files under `*reflect-pre*` or `*reflect/pre*`. Drop paths under
   `.dev/eval-workspaces/`, `tests/` and `run-evidence/`.
2. Key each run by the sha256 of its spec and tasklist (from `artifacts/input-snapshot.yaml`, or
   the package's `source.md` and plan). Copies in other worktrees and re-runs of the same plan then
   count once; the latest wins.
3. Mark a run issue-derived when its `source.md` starts `# Summary: #<N> ` within the first five
   lines, the same rule as the claim's locator (`claim.md:89`).
4. Report by `criteria_shape` and by depth word: the tier, the fired row, the flag, and
   `coverage_pct_criteria`.

**Targets for this issue.** Every issue-derived pre run of an issue that has one of the three
headings gets `criteria_shape != none`; today that is 137 of 145 open issues. No run computes ratios
by hand, because the script output is present. Free-form issues give `none` with count 0, which is
loud, never silent. The drop in Tier 2 for simple issues is measured, and credited, under 898 and
923 (every `quick` run stops at Tier 1 by hard override), not here.

**Edge cases.** An issue with both an AC heading and a Done-when heading: the AC heading wins, by
order. An empty AC section, or one that says "Not known yet": count 0. An issue edited after the
claim: the block is a snapshot, and a re-claim refreshes it, since `append` replaces the block. A
marker inside fenced code is ignored, and an `R-12` inside a criterion is not parsed, because Pass 1
skips the block. A criterion with negation ("do not represent a named ID as a pin"): "not" is a
stopword, so containment cannot see the negation; this known limit is one reason the criteria view
is not a gate.

**Invariants.** The same spec and tasklist give the same rows and matches. `coverage_pct`,
`coverage_pct_union`, `coverage_degraded` and `S_dev_density` keep their definitions. Reflect reads
only `--spec` and `--tasklist`. No issue is edited. The §5.3 table is unchanged.

## 8. Build slicing

**Build now.** All of section 5: `issue_criteria.py`, the `claim.md` Wave 4 step, the two
`chains.md` rows, `coverage_match.py`, `coverage-mapping.md`, the `SKILL.md` changes,
`report-template.md` and `panel_lint.py`. Then `make sync-dev` and `make verify-sync`. Only the
`src/` side is staged.

**Tests.**

- New `tests/skills/test_issue_criteria.py`. Fixture bodies are copied from real issues: #915 (AC
  heading with checkboxes), one Done-when issue, a bug-template body with Expected Behavior as
  prose, and a free-form body. It also covers sub-items, fenced code, "Not known yet", and that
  `append` run twice leaves one block.
- New `tests/skills/test_reflect_coverage_match.py`, with the #915 and #926 plans copied into
  `tests/skills/fixtures/reflect_coverage/`. It pins: #915 `INF-005` gives Task 3 at 1.0; #926 AC1
  gives none at 0.5333 and AC2 gives Task 2 at 0.6364; the exact 0.6 boundary, the tie rule, and an
  exact `AC-n` beating containment; `ID_REGEX` unchanged, with `AC-1` not parsed (no test pins it
  today); and `inferred > parsed` setting the flag, with criteria rows counted as inferred.
- Updates in `tests/cli/reflect/`: `test_panel_contract_lint.py` `:112` (the versions tuple) and
  `:229` (today it asserts that `1.10.0` is rejected); `test_shadow_skill_contract.py` `:47,50`;
  a new fixture `fixtures/stable_contract_1_10_0_block.yaml.txt`; and one 1.10.0 tolerance case in
  `test_verdict_mapping.py`. If a test pins the `chains.md` rows, update it too (UNVERIFIED which
  test does).

**Eval.** A new case `.dev/eval-workspaces/sc-reflect/cases/pre-issue-criteria-block/`, using the
#926 summary plus the block and its plan, registered in `evals/evals.json`. It expects
`criteria_shape: ac-heading`, `criteria_total: 2`, `coverage_pct_criteria: 0.5` and
`unmapped_criteria: [AC-1]`.

**Wait for 923.** File one linked build issue covering: the complexity-to-depth mapping that
reflect's callers pass (through 898's call and the watcher brief's `--depth standard`); the re-test
of the pre-filter and row 4 for UC-1 on the labelled set; and the carry for medium and complex bugs.

**Contract bump.** This is a minor bump, 1.9.0 to 1.10.0. §9.4 allows a minor bump for a "purely
additive change — new top-level field(s) added, no existing field renamed/removed/retyped, no
semantic change to existing fields" (`SKILL.md:999`). The four fields and the optional row key are
new. Criteria rows reuse `source: inferred`, so the union and density definitions hold. Listing the
stopwords puts into effect the "fixed stopword set" the ref already promises
(`coverage-mapping.md:52-54`); it is not a new definition. It will still shift numbers that were
computed by hand, so the CHANGELOG says so.

## 9. Risks, UNVERIFIED items, corrections, and what would change my mind

**Risks.** Pinning the tokenizer changes past numbers (for #926, 20 matches become 25), so
comparisons across the change are invalid. With 2 to 5 rows, criteria coverage is volatile, which is
why no gate reads it. `/sc:recommend` picks the final chain (`chains.md:7`) and may drop the append
step. Appending to a model-written design doc could surprise its readers (UNVERIFIED). The script
depends on `gh`, which the claim already depends on.

**UNVERIFIED.** Why #915 (medium) was planned at `depth: quick`: #926's summary says to retain "the
story's quick written workflow" (`source.md:41`), but for #915 I did not find the cause. Whether
troubleshoot's remediation source carries the block. Whether `superclaude install` copies
`sc-reflect-protocol/scripts/` (eight skills already have such a folder). The brief's 430 / 38
counting method.

**Corrections to the brief.**

- My path filter finds 5,299 pre-layout files and 200 distinct runs, not 430 and 38. The brief's
  filter likely missed `.dev/reflect/pre-<slug>/` folders.
- Of the brief's 17 "neither" issues, 9 are bug-template issues with `## Expected Behavior`, which
  is a usable shape. Only 8 are free-form.
- Plan frontmatter has no complexity key, but it does carry `depth:` (`quick` in both runs).
- The brief names options A to D without defining A to C. I defined them from open question 2.
- "Deterministic containment" is deterministic only on paper (RC4).
- #926's `tier_decision.yaml` records rule 5 where row 4 is the first match.
- The issue-pipeline brief plans from the summary at `--depth standard` for every issue
  (`worker-brief.txt:28`), which the brief does not mention.

**What would change my mind.** If the re-measurement shows standard-depth issue runs where the flag
alone forces Tier 2 in more than 20% of classifiable runs, I would add a waiver and take the major
bump. If 923 chooses to hand reflect a score instead of a word, the port changes, but it stays one
port. If the design-doc append proves fragile, I would plan medium and complex issues from the
summary with the design doc as context, as the watcher already does.
