---
variant: 1
author: opus
persona: architect
lens: maintainability and extension scaffolding (architecture domain)
issue: 899
chosen_option: E (a published criteria block: claim owns issue shapes, reflect owns one block format and its tool)
contract_bump: minor, 1.9.0 -> 1.10.0
---

# Variant 1 (architect): one published criteria block, two owners, one tool

## 1. Position

Both sides change, along one clean boundary. Claim owns the many issue shapes: a deterministic script reads the issue body and finds its criteria. Reflect owns one small, versioned document shape, the criteria block. Reflect also ships the only code that writes, carries and checks that block (`criteria_block.py`). Claim appends the block to `issue-summary.md`. Brainstorm and design copy it byte for byte with the same tool. Workflow already snapshots its source byte for byte, so the block reaches reflect unchanged. Reflect verifies the block by hash and treats each item as a labeled requirement `AC-<k>`. This is option C made concrete, with three additions: one grammar owner, a tamper check, and a deterministic carry through the medium and complex chain. I call it option E. The rule that sets `parsed-sparse` stays word for word; it stops firing falsely because the issue's criteria now arrive as labeled rows. Reflect gains no new complexity scoring. The contract gets a minor bump to 1.10.0 with two new fields.

## 2. Answers to the open questions

**Q1. Where do criteria come from, and are they consistent enough?**
Not consistent enough for one heading, but consistent enough for a short list of heading names. Sources:
- `/sc:issue --create` feature templates: `## Acceptance Criteria` with checkbox items, placeholder "Not known yet" (`templates/issue-feature-simple.md:19-21`).
- Bug templates: `## Expected Behavior` prose only (`templates/issue-bug-simple.md:16-18`).
- Split and agent-filed issues: `## Done when`, with numbered or bulleted items, some of them several sentences long (seen on #925 and #943 today).
- Free-form issues written by people. Brainstorm output has no ID scheme at all (no `FR-`/`REQ-`/`AC-` rule in `sc-brainstorm-protocol`, grep 2026-12-01).
My own count of the 145 open issues on 2026-12-01 (`gh issue list --state open`, heading regex):
- 56 have `Acceptance Criteria`.
- 72 have `Done when` (a heading or a bold line).
- 9 have `Expected Behavior` (bugs).
- 2 have a bare `Acceptance` heading (#961, #487).
- 6 have none of these (#920, #919, #429, #339, #322, #313).
- No issue has both `Acceptance Criteria` and `Done when`.
So a heading-name list (any heading that starts with "acceptance", plus "done when" and "expected behavior") covers 139 of 145 with no model involved. The seed brief's 56/72/17 matches: its 17 = 9 + 2 + 6. The issue's 40/76/16 of 132 (2026-11-26) are quoted as given.

**Q2. Who owns the difference between shapes?**
Claim owns issue shapes. Reflect owns one document shape. Reflect must not learn GitHub heading conventions: it checks every kind of spec, so a heading parser inside reflect would change how existing specs are read (§3, option B). Claim must not hand-copy the criteria through a model (§3, option A): that copy is not deterministic.
The seam between them is a published format, `refs/criteria-block.md`, plus one tool that implements it, `scripts/criteria_block.py`. The format owner, reflect, owns the tool. Producers (claim, brainstorm, design) write through that tool, so there is exactly one implementation of the grammar.

**Q3. Is the `parsed-sparse` pre-filter right for plans from issues?**
Its purpose is right; its input was wrong. The guard (`SKILL.md:284`) says that coverage resting mostly on inferred rows deserves a second reviewer. For issue plans it fired because the criteria never arrived as labeled rows. The summary template has no criteria section (`templates/issue-summary.md:1-24`), so every requirement was inferred.
Keep the guard and its formula. Remove the false input by turning criteria into labeled rows. Do not add a special case for "plans from issues": that would be a second rule and a change in meaning.
The guard is not what blocks Tier 1 on the measured runs. All three issue-derived runs I found also escalate on their own merits:
- #926: `S_dev_density` 0.5745, `S_domains` 3, `C` 0.68.
- #922: density 0.5306, `C` 0.79.
- #915: density 0.75, `C` 0.58 (taken from the brief).
Those rows measure real review risk and stay. Once issue 898 passes `--depth quick` for simple features, the hard override (`SKILL.md:396`) already stops them at Tier 1. So this design's main gain is correct coverage against the issue's own criteria, not a Tier 1 result.

**Q4. Bugs.**
The extractor reads `Expected Behavior` (9 open bugs today). For each list item, or each paragraph when there is no list, it makes one verbatim item.
- Simple bugs: they never reach workflow or reflect (`refs/chains.md:14`). The block is only extra context for `/sc:troubleshoot --context <S>`, and reflect needs no change.
- Medium and complex bugs: they reach workflow through troubleshoot's plan offer (`refs/chains.md:15-16`). Carrying the block into that package's source is a separate low-priority issue, because I did not verify which file troubleshoot hands to workflow.
- No bug template changes (option D is rejected).

**Q5. Contract, tests, evals.**
- Contract: minor, 1.9.0 to 1.10.0. Two stable fields are added (`criteria_status`, `criteria_count`), and both are also added to `tier_decision.yaml`. The reasoning is in §7.
- Tests: new tests for the block tool, the extractor, the `ID_REGEX` and guard text (the issue asks for this test first), the 1.10.0 contract pins, and the carry wiring. File names are in §7.
- Evals: three new pre-mode cases, named in §7.

**Q6. Medium and complex path.**
The same tool carries the block at each hop:
1. Brainstorm Wave 3, right after it copies `merged-requirements.md` (`sc-brainstorm-protocol/SKILL.md:308-309`), runs `carry` from each `@` input to `merged-requirements.md`.
2. Design's Document step runs `carry` from its input to its output file. Design writes a file only when `--output` is given (`commands/design.md:26`), and the chain rows pass no `--output` (`refs/chains.md:12-13`), so the rows gain one.
3. Workflow copies its source byte for byte into `source.md` (`sc-workflow-protocol/refs/input-parse.md:43`).
4. Reflect verifies the hash.
If a model rewords the block anywhere in the chain, the hash fails, reflect reports `invalid` and falls back to today's behaviour. Nothing breaks silently.

**Q7. Fit with the one central system.** Covered in §5. In short: reflect takes the work's depth from `--depth`. It keeps only signals about how reliable this one review is. Its size measures (`S_scope`, `S_domains`, the recorded `composite_score`) are frozen and wait for issue 923 to replace them.

**Q8. What to build now.**
- Now: slices 1 to 3 (reflect tool and protocol, claim extractor, carry). None of them needs issue 923.
- Waits for issue 923: replacing reflect's size measures with the central classification. That is one linked issue (§7).

## 3. Options

| | A: claim copies criteria into a checkbox list; reflect counts them as labeled | B: reflect learns issue shapes; claim passes the body | C: both, split "claim owns issue shapes, reflect owns one document shape" | D: `/sc:issue --create` writes `R-1` labels | **E (chosen): published criteria block with one tool** |
|---|---|---|---|---|---|
| **What changes** | Claim worker prompt and summary template; reflect counts unlabeled checkbox items | Reflect Pass 1 parses issue headings; summary or workflow carries the raw body | Both, details open | Create templates only | Claim script plus Wave 4 step; reflect script, ref, Step 1B.0, contract; carry steps in brainstorm and design; workflow template line |
| **Files** | `claim.md`, `issue-summary.md`, `coverage-mapping.md`, `SKILL.md` | `coverage-mapping.md`, `SKILL.md`, plus the workflow call or the summary | open | `templates/issue-*.md`, `refs/create.md` | §4 list |
| **Contract bump** | minor if new fields are added; the meaning of "labeled" is stretched to items with no ID | **major**: new heading parsing changes `coverage_pct`/`coverage_degraded` for existing specs that contain those headings | minor | none (reflect unchanged; `R-\d+` already matches, `coverage-mapping.md:211`) | **minor 1.10.0** (§7) |
| **Acceptance Criteria heading** | model copy, unpinned | parsed | depends | not fixed (existing issues have no labels) | deterministic |
| **Done when heading** | model copy | parsed only if taught | depends | not fixed | deterministic |
| **Free-form** | model guess, no quote check | falls back to Pass 2 | depends | not fixed | model proposes quotes, script keeps only verbatim ones; otherwise `empty`, which behaves as today |
| **Bugs** | nothing to copy | taught `Expected Behavior`? | depends | bug templates get labels | `Expected Behavior` heading; simple bugs unchanged |
| **Medium/complex carry** | relies on models | none (design docs have no issue headings) | open | labels may survive | deterministic `carry`, checked by hash |
| **Verdict** | Rejected: the copy is not deterministic (constraint in the seed brief), plans cannot cite unlabeled items, and nothing carries through design | Rejected: couples a general checker to GitHub conventions, needs the raw body routed through workflow's reflect call (owned by 898), and is a major bump | Kept as the direction; E is C made buildable | **Rejected**: makes every author add terms to satisfy a checker, fixes 0 of the 145 existing issues, and `R-n` clashes with risk labels such as "R-1" in design docs | **Chosen** |

Smaller option worth naming (call it E-lite): claim's script writes the criteria as `R-1..R-n` items in the summary, and reflect does not change, because `ID_REGEX` already parses them. No contract bump. I do not choose it, for three reasons: it shares the `R-` namespace with risk labels, it has no tamper signal, it has no `criteria_status` for consumers or for re-measuring, and inferred rows that restate the criteria are not removed, so the guard still fires on long summaries.

## 4. Design of option E

### 4.1 The block format (reflect-owned: new `src/superclaude/skills/sc-reflect-protocol/refs/criteria-block.md`)

```text
<!-- sc:criteria v1 source=issue:<N> origin=<heading|quoted|none> body_sha256=<64 hex> items=<n> items_sha256=<64 hex> -->
## Acceptance criteria (copied from the issue by script; do not edit)

- AC-1: <item text, verbatim, whitespace collapsed to one line>
- AC-2: <item text>

<!-- /sc:criteria -->
```

- `items_sha256` is the SHA-256 of the item lines joined with `\n`, in UTF-8. An empty block has `items=0` and the hash of the empty string.
- Valid lines inside the block are the heading, blank lines and `- AC-<k>: ` items, with k = 1..n in order. Any other line makes the block invalid. Keeping the grammar this strict means a reworded copy fails loudly.
- `source=` and the `v1` version leave room to grow. A brainstorm or troubleshoot producer can use a different `source=` later without a new rule, and a `v2` block is reported `invalid: unsupported-version` until reflect learns it.
- The block has no field for complexity, size, depth or effort (invariant I6 in §6).

### 4.2 The tool (new `src/superclaude/skills/sc-reflect-protocol/scripts/criteria_block.py`)

It uses the standard library only and runs as `uv run --no-project python <skill base>/scripts/criteria_block.py <cmd>`, the same pattern as claim's scripts (`sc-issue-protocol/scripts/origin_repo.py:1-5`). Callers look in `~/.claude/skills/sc-reflect-protocol/` first, then in the project's `.claude/skills/sc-reflect-protocol/`, following the dual-surface rule in CLAUDE.md. Exit codes: 0 = OK, 2 = bad arguments, 3 = I/O error.

| Command | Inputs | Output |
|---|---|---|
| `render --source issue:<N> --into <file>` | items JSON on stdin (the extractor's output) | Writes the block into `<file>`, replacing an existing block where it stands or appending at the end. Prints `{"status":"written","items":n}` |
| `carry --from <file>... --to <file>` | input files in order | Copies the first valid block, byte for byte, into `--to` (replace or append). Prints `{"status":"carried|none|invalid","reason":...}`. `none` and `invalid` write nothing |
| `check --spec <file> --tasklist <file>` | the spec and the plan | Prints JSON `criteria_check/1`: `criteria_status` (`verified|empty|invalid|absent`), `reason`, `criteria_count`, `block_lines` [start, end], and `rows` [{`id`, `text`, `line`, `matched_task_ids`, `match_method` exact\|containment\|none, `ratio`}] |

How `check` reads its inputs:
- Fenced regions (```` ``` ```` or `~~~`) are skipped, as Pass 1 already does (`coverage-mapping.md:221-223`).
- No opening marker gives `absent`. More than one opener outside fences gives `invalid: multiple-blocks`. An opener with no closer gives `invalid: unclosed`. A count or hash mismatch gives `invalid: hash`.
- Plan tasks are the `## Task <N>:` sections of a workflow-plan/1.2 plan (`sc-workflow-protocol/refs/quality-gates.md:18`), with ids `Task <N>`. A plan without those sections falls back to top-level list items, with ids `L<line>`.
- **Exact match**: the token `AC-<k>`, not preceded by `[A-Za-z0-9_-]` and not followed by `[A-Za-z0-9_-]` or `.<digit>`, anywhere in the task's section. Every task that holds it is listed, which is parsed-row semantics.
- **Containment fallback**: the existing inferred-row rule (`coverage-mapping.md:50-58`): case-folded content words, stopwords removed, at least 0.6 contained in a single task, the best ratio wins, then the first task in order.
- The tool pins the stopword list and the tokenizer (`[a-z0-9]+(?:['_-][a-z0-9]+)*`). Today's text only says "a fixed stopword set" and never lists it (`coverage-mapping.md:53-54`).

### 4.3 Reflect protocol changes

- **`SKILL.md:278`, Step 1B.0, new "Pass 1b (declared criteria)".** Reflect runs `check` once and copies its rows. It never recomputes them, so matching for these rows is pure code.
  - Rows from a `verified` block join the labeled set as `source: parsed`, with ids `AC-<k>` and the item line as the span.
  - The Pass 1 regex skips the lines of a verified block.
  - Pass 2 drops an inferred row that overlaps the block's lines (the existing overlap rule, extended) or whose quote is at least 0.6 contained in one criteria item (the same containment rule, applied on the spec side). This removes "What the issue asks for" restatements.
  - For `absent`, `empty` or `invalid`, Pass 1b adds nothing, so the run is identical to today.
  - If the script fails, the status is `absent`, and `degraded_components` gets `criteria-block` together with a WARN.
- **`refs/coverage-mapping.md`.** Stage 1 names Pass 1b. Stage 3 adds "AC rows: exact token, then containment; records come from the tool". The stopword list moves into the new ref. `ID_REGEX` itself does **not** change.
- **The guard (`SKILL.md:284`) and the rubric (`SKILL.md:420-432`) keep their text.** `parsed_count` now counts AC rows, so `inferred_count > parsed_count` compares inferred content with the criteria the issue actually labeled. Row 1's floor `coverage_pct >= 0.90` now means "at least 90% of the acceptance criteria are covered".
- **§9.1 (`SKILL.md:706-725`).**
  - `contract_version: "1.10.0"`, with a history note ("1.10.0 ADDITIVE ONLY: +criteria_status, +criteria_count").
  - `criteria_status: verified | empty | invalid | absent | null`, null in post mode.
  - `criteria_count: <int> | null`.
  - §9.3 (`SKILL.md:982`): the UC-1 advisory row lists both fields.
  - §5.4 (`SKILL.md:441-458`): `tier_decision.yaml` gets the same two keys, which the success-metric re-measure reads.
- **`refs/report-template.md:14,24`.** The version line, a `criteria:` header line, and an `## Acceptance criteria coverage` table (id, text, tasks, method).
- **Every place that pins 1.9.0 moves to 1.10.0:**
  - `refs/grader-extensions.md:180`
  - `SKILL.md:878`
  - `SKILL.md:1919`
  - `src/superclaude/cli/reflect/panel_lint.py:34`: `STABLE_FIELDS_1_9_0` becomes `STABLE_FIELDS_1_10_0` with 113 fields, and `CONTRACT_VERSIONS` gains `1.10.0`.

### 4.4 Claim changes (new `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`)

**Script inputs and output.** The inputs are `--issue-json <D>/issue.json` and an optional `--proposed <D>/criteria-proposed.json`. It prints this JSON: `number`, `origin`, `headings[]`, `items[]`, `body_sha256`, and `dropped[{text, reason: placeholder|duplicate|not-verbatim}]`.

**Rules, applied in this order:**
1. **Sections.** A section is any heading (`#` to `######`) or bold line (`**...**`) whose text, after removing `#`, `*`, a trailing colon and any parenthetical, starts with `acceptance` or equals `done when`, `definition of done`, `success criteria`, `expected behavior` or `expected behaviour` (case-insensitive). A heading section ends at the next heading of the same or a higher level. A bold-line section ends at the next heading or the next bold line. Several sections are merged in document order (mixed shapes).
2. **Items.** Items are the top-level list items (`-`, `*`, `+`, `N.`, `N)`, each with an optional `[ ]` or `[x]`). Continuation lines are joined with spaces. Nested items are folded into their parent, joined with "; ". A section with no list gives one item per paragraph (for example, bug prose).
3. **Skipped and dropped text.**
   - Fenced code and HTML comments are skipped.
   - Placeholders are dropped: "Not known yet" (case and punctuation ignored), text made only of `<...>`, and `N/A`.
   - Duplicates are dropped on normalized text; the first one is kept.
4. **Free-form fallback.** Only when no section exists, the Wave 4 worker writes up to 10 verbatim body quotes to `criteria-proposed.json`. The script keeps a quote only if it is a substring of the whitespace-collapsed body outside fences. This gives origin `quoted`. Otherwise the origin is `none` and the block is empty.

**`claim.md` Wave 4 (`refs/claim.md:54-64`).** After the worker returns, the orchestrator runs these steps (all of them are read-only or local writes, before any GitHub write):

```text
gh issue view <N> --repo <R> --json number,body > <D>/issue.json
uv run --no-project python "<skill base>/scripts/issue_criteria.py" --issue-json <D>/issue.json [--proposed <D>/criteria-proposed.json] \
  | uv run --no-project python "<reflect skill base>/scripts/criteria_block.py" render --source issue:<N> --into <D>/issue-summary.md
```

- The worker never writes the block. A failed render is a warning in the final output, never a STOP (the assignment has already happened).
- The worker's job text gains one line for the free-form fallback.
- `templates/issue-summary.md` does **not** change, so the template pins in `tests/issue_pipeline/test_brief.py:102-111` stay valid.
- The `spec-route` judgment stays with the worker: that test pins "not decided by code".

### 4.5 Carry and plan-citation changes

- **`sc-brainstorm-protocol/SKILL.md:308-309`.** After the copy to `merged-requirements.md`, the protocol adds: "for each `@` input file, run `criteria_block.py carry --from <file> --to <output>/merged-requirements.md`; print the status."
- **`src/superclaude/commands/design.md:28-34`.** Step 5 (Document) adds: "when the design is written to a file and the input holds a criteria block, run `carry` from the input to that file."
- **`refs/chains.md:12-13`.** The medium and complex `/sc:design` steps add `--output <brainstorm dir>/design-spec.md`, and step 3 plans from that path. Today the design doc's path is not fixed (`commands/design.md:26`).
- **The plan generator** (`sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:13`, and the `plugins/superclaude/skills/sc-workflow-protocol/refs/` mirror) gets one rule in the template comment: "When the Source holds an `sc:criteria` block, write each `AC-<k>` a task delivers in that task's body (for example `Covers: AC-1, AC-3`), and name every `AC-<k>` in at least one task; restate the criterion's key words in that task's `Acceptance criteria:` bullets." The plan gate allows these lines, because it bans only checkboxes and numbered lines (`refs/quality-gates.md:29`).
- **Workflow's reflect call (`sc-workflow-protocol/SKILL.md:91`) is not touched.** Issue 898 owns it.

## 5. Fit with the one central depth and complexity system (issues 923, 721, 930, 898)

The owner wants one evaluator: issue 923, comment of 2026-11-30, decisions D1-a, D2-c and D3-c. That comment names #898 and #899 as consumers of "the depth `/sc:reflect` receives and how it reads an issue". Reflect's rubric mixes two kinds of question: "how big or risky is the work" and "how much can I trust this one review". The split below is the whole fit.

**What reflect consumes (input ports, no scoring):**
- `--depth quick|standard|deep`, a hard override (`SKILL.md:396-397`). This is the central system's depth word. Issue 898 delivers it from workflow, and later issue 923 decides it.
- `--tier`, `--no-escalate` and `--strategy enterprise` (row 7) are caller choices and stay.
- The criteria block is facts about the issue, not a score.

**What reflect keeps (its own review-risk rubric, unchanged):**
- Calibrated confidence `C` (rows 1, 2 and 6).
- `S_dev_density` (rows 1, 2 and 5).
- `coverage_pct` against the floor (row 1).
- The pre-filters `coverage_undefined`, `coverage_degraded` and `surface_unreached` (`SKILL.md:432`).
- `reachability_unreachable`.
- The UC-2 rows 3 and 3a (Regression, Reuse-Miss).
- The calibrator-failure override.
All of these describe this artifact and this review, so no pre-work classifier can supply them.

**What overlaps with the central system (frozen now, replaced after issue 923):**
- `S_scope` (for UC-1, the number of plan items, `refs/reflection-rubric.md:90`) and `S_domains` (`:102`) in the conjuncts of rows 1 and 2, and row 4 (`S_domains >= 3`). These measure size and breadth.
- The `composite_score` in §5.4 (`scope_size`, `task_count`, `blast_radius`, `spec_density`, `ambiguity_signals`). The text calls it "recording, not deciding" (`SKILL.md:460`), which makes it a second, unused scorer.
Neither is extended or changed here.

**What must not be duplicated:**
- Reflect never reads the summary's `Complexity:` or `Effort estimate:` lines. Those belong to the claim rubric (`refs/claim.md:66-74`, issue 721).
- Reflect never derives a tier from the number of criteria.
- The block carries no size field.
- If issue 923's framework wants "number of acceptance criteria" as a factor, its evaluator reads `issue_criteria.py`'s JSON, which is a scripts-first fact source in line with D3-c, not reflect's output.
- Like `/sc:implement` (issue 930, "must not score"), reflect only consumes.

## 6. Edge cases and invariants

| Case | Behaviour |
|---|---|
| Empty criteria (only placeholders, or a free-form issue with no verified quote) | An `items=0` block is written, and `check` gives `empty`. Reflect behaves exactly as with `absent`, and the guard may fire, as today. The block records that extraction ran |
| One criterion | `verified`, count 1. The guard still fires if more than 1 inferred row survives deduplication. That is honest: the summary adds requirements the issue did not label |
| Placeholder "Not known yet" | Dropped, and listed under `dropped` with reason `placeholder` |
| Duplicate items (also across mixed sections) | Deduplicated on normalized text; ids stay contiguous |
| Nested checkboxes or bullets | Folded into the parent item, joined with "; ". Only top-level items become `AC-<k>` |
| Criteria inside fenced code (issue body or spec) | Skipped in extraction. A block inside a fence is documentation and is ignored by `check` |
| Mixed shapes in one issue | All matching sections are merged in document order; `origin=heading` and `headings[]` names each one. None exist today, but the rule is defined |
| Very long criteria (#925's items are paragraphs) | Kept verbatim on one line and never truncated (truncation would break the verbatim rule). Containment rarely reaches 0.6 on long text, so the exact `AC-<k>` path that the workflow template rule requires is the main path |
| Issue body edited after the claim | `body_sha256` records the version used. A re-claim (allowed, `refs/claim.md:43`) re-extracts and replaces the block in place. Plans already made keep their snapshot, and reflect never fetches from the network |
| Block reworded by a model, or edited by hand | Hash mismatch gives `invalid`, a WARN, and today's behaviour |
| Two issues' blocks in one spec | `invalid: multiple-blocks`. Per-block namespacing is a later extension (`source=`) |
| `AC-0.4` style labels in older specs (the `writeTheP0LivePl` run) | Untouched. `ID_REGEX` does not change and only lines inside a block are read as criteria |
| Bugs | `Expected Behavior` gives the items. Simple bugs never reach reflect. Carry into the bug plan path is a follow-up issue |
| Plan with 55 inferred rows and no issue (`pre-TASK-WF-mergedRequiremen-20261126173757`) | `absent`: identical to 1.9.0, and `parsed-sparse` plus Tier 2 stand |

Invariants (each one pinned by a test in §7):
- **I1.** No issue is ever edited. The block lives only in claim files and their snapshots.
- **I2.** Every `AC-<k>` text is a verbatim (whitespace-collapsed) substring of the issue body that `body_sha256` identifies.
- **I3.** For any spec without a valid block, every 1.9.0 field has the same value as before. The new fields read `absent`/`0`, or null in post mode.
- **I4.** Matching for AC rows is code (`check`), with no LLM.
- **I5.** There is exactly one implementation of the grammar (`criteria_block.py`).
- **I6.** The block carries criteria only: no size, complexity, depth or effort.

## 7. Build slicing

The order is slice 1, then slice 2, then slice 3. All three can be built now. None touches `sc-workflow-protocol/SKILL.md:91` (issue 898), and slice 3 should rebase after 898 merges.

**Slice 1: reflect tool and protocol, contract 1.10.0.**
- Files: §4.1 to §4.3.
- Tests:
  - New `tests/skills/test_reflect_criteria_block.py`: render, carry and check; hash; strict grammar; fences; multiple and unclosed blocks; AC token boundaries (`AC-1` vs `AC-10`, `AC-1.2`); exact before containment; the stopword list; I3 run on a no-block spec.
  - New `tests/skills/test_reflect_coverage_parsing.py`: pins the `ID_REGEX` line and the Step 1B.2b sentence, the "test first" the issue asks for.
  - Update `tests/cli/reflect/test_panel_contract_lint.py`: the count changes from 111 to 113 (`:110`), the versions tuple gains `1.10.0` (`:112`), and the "bad version" example at `:227-229` moves from `1.10.0` to `1.11.0`.
  - Update `tests/cli/reflect/test_shadow_skill_contract.py:43-50`, with the new fixture `tests/cli/reflect/fixtures/stable_contract_1_10_0_block.yaml.txt`.
- Evals: add three cases to `.dev/eval-workspaces/sc-reflect/evals/evals.json`:
  - `pre-issue-criteria-block-verified`: a summary-shaped spec with 4 items and a plan that cites them. Expect `criteria_status: verified`, `coverage_degraded: null`, `coverage_pct: 1.0`.
  - `pre-issue-criteria-block-tampered`: one item reworded. Expect `invalid` and `parsed-sparse`.
  - `pre-no-block-invariance`: the existing `pre-trivial-coverage-gap` input rerun. Expect identical 1.9.0 fields.

**Slice 2: claim extractor and Wave 4.**
- Files: `scripts/issue_criteria.py`, `refs/claim.md` Wave 4 (and Final output for the warning line).
- Tests:
  - New `tests/skills/test_issue_criteria_extract.py`, with fixtures copied from real shapes: an AC checkbox list, numbered `Done when` (#925), bulleted `Done when`, a bold `Done when`, a bare `Acceptance` (#961), `Expected Behavior` prose, free-form with and without verified quotes, placeholders, nesting, fences, duplicates and mixed sections.
  - A wording check added to `tests/skills/test_issue_protocol.py` for the new Wave 4 step.

**Slice 3: carry and plan citation.**
- Files: brainstorm `SKILL.md:308-309`, `commands/design.md:28-34`, `refs/chains.md:12-13`, the workflow template plus its plugin mirror, then `make sync-dev` and `make verify-sync`.
- Tests: new `tests/skills/test_criteria_carry_wiring.py` checks that the three primitives name `criteria_block.py carry` through the installed path first, and passes the dual-surface grep rule from CLAUDE.md.

**Follow-up A (waits for issue 923):** replace `S_scope` and `S_domains` in rows 1, 2 and 4, and the §5.4 `composite_score`, with the central classification once 923's evaluator exists. Offer the criteria count to 923's framework as a candidate factor. File it as one linked issue.

**Follow-up B (can be built now, low priority):** carry the block into the workflow package source that `/sc:troubleshoot --fix` builds for medium and complex bugs.

**Why a minor bump is allowed (`SKILL.md:999-1000`, `:1017`):**
- Two new top-level fields are added, and nothing is renamed, removed or retyped.
- The text that defines `coverage_pct`, `coverage_degraded` and the union fields is unchanged. Only the set of labeled rows grows, and only for an input that did not exist before: no spec today contains an `sc:criteria` block, so I3 makes every existing input's output identical.
- There is precedent: D13 added Pass 2 and the tier pre-filter as minor 1.5.0 (`SKILL.md:709`).
- No consumer in §9.3 reads `coverage_pct` or `coverage_degraded` load-bearingly. Those consumers read `status`, `tier_reached`, `confidence_calibrated`, `regression_present`, `needs_human_decision`, the path fields and `finding_counts` (`SKILL.md:980-988`), and the UC-1 row is advisory (`:982`).
- If the owner reads the wider "labeled" set as a change in meaning, the bump is 2.0.0 with no consumer migration, and nothing else in this design changes.

## 8. Risks, what would change my mind, UNVERIFIED items

**Risks:**
- Plan writers (models) may not cite `AC-<k>`. Long items then fall to containment and stay unmapped, which pushes `S_dev_density` up. The template rule mitigates this, and the eval measures it.
- Verbatim issue text now reaches workflow, brainstorm and reflect agents: a small prompt-injection surface on a private fork. Reflect treats the block as quoted data. Today's summary already paraphrases the same text.
- Five pinned places move to 1.10.0. This is mechanical, but a missed pin fails the lint test, which is the intended outcome.
- Brainstorm and design take on a runtime dependency on reflect's script. That is acceptable because the format owner provides the encoder. If a fifth consumer appears, move the tool to a `superclaude criteria` CLI subcommand.

**What would change my mind:**
- If the owner only wants "stop forcing Tier 2 on simple issues": issue 898's `--depth quick` mostly delivers that. I would then ship only E-lite (§3) or nothing.
- If a re-measure after slice 2 shows `parsed-sparse` on more than 30% of runs with `criteria_status: verified`: the Pass 2 deduplication is too weak, and I would instead let a verified block exempt the run from the guard. That would be a major bump.
- If issue 923 decides that the central evaluator owns all tier routing, slice 1's rubric text stays but follow-up A grows.

**Corrections to the brief:**
1. "Only 2 [distinct pre runs] are issue-derived" undercounts. There is at least a third: issue 922, at `/home/coder/workspaces/worktrees/IronClaude/issue-963/.dev/reflect/pre-TASK-WF-issueSummary-20261129-171648-20261129171909/artifacts/tier_decision.yaml`, which is `parsed-sparse`, Tier 2, rule 5, density 0.5306, `C` 0.79. Its package `source.md` starts `# Summary: #922`. The brief found runs by a `source.md` next to the output, which misses runs written under `.dev/reflect/`. The pattern holds, since all of them also fire rules 5 and 6.
2. The brief's `S_dev_density` formula leaves out the FR-1 missing-implementations term in the numerator (`coverage-mapping.md:161-176`).
3. The enrichment says `cli/issue_pipeline/` "already reads issue-shaped data". `brief.py` reads only the `spec-route` word (`brief.py:1-10`), and package code is reachable from installed primitives only through the `superclaude` CLI (CLAUDE.md). So the extractor belongs in `sc-issue-protocol/scripts/`.
4. The 17 "neither" issues are really 9 bugs with `Expected Behavior`, 2 with a bare `Acceptance` heading and 6 free-form (my count, §2 Q1).

**UNVERIFIED:**
- That issue 898 makes workflow pass `--depth quick` for simple features (taken from the issue text, not read in code).
- Which file `/sc:troubleshoot --fix` hands to workflow for bugs.
- Whether any test pins the exact text of the `refs/chains.md` rows.
- Whether the reflect evals harness can run the three new cases unattended (`.dev/eval-workspaces/sc-reflect/evals/HARNESS-LIMITATIONS.md` not read).
- The issue's own 110 of 122 and 114 counts (taken as given).
- How the seed brief classified its shapes (my rules are in Q1).
- The 30% re-measure threshold is a proposal, not a measured target.
