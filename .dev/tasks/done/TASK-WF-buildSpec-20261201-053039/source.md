# Build spec for issue 899: carry an issue's acceptance criteria to reflect

Goal: build the decided change described below, in one pull request against `integration`. The decision and its evidence are in `decision.md` (same folder); this file is the build part of it (decision sections 5 to 9, copied unchanged).

Scope rules for the plan:
- Build exactly what sections 5.1 to 5.7, 8 and the four build slices of section 9 name. Do NOT build the three follow-up issues (#973, #974, #975); they are separate issues.
- Do NOT edit workflow's reflect call or Waves 0 and 2 of `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (issue 898 owns them). The workflow edits are only in `refs/00_mdtm_template_simple_task.md` and `refs/quality-gates.md`, plus their plugin mirrors.
- Source of truth is `src/superclaude/`; never stage `.claude/` copies. After the edits run `make sync-dev` and `make verify-sync`.
- Installed primitives must not name `src/superclaude/` paths; use the installed path first, then the project `.claude/` path.
- Do not change reflect's `SKILL.md`, contract (stays 1.9.0), rubric or parser.
- Order: slice 1 (the reflect pin test and doc note) first, then slice 2 (script and claim), slice 3 (carry and citation), slice 4 (evals).

## 5. The design to build now

### 5.1 Block format

```text
<!-- sc:issue:criteria v1 issue=<N> body_sha256=<64 hex> items=<n> items_sha256=<64 hex> -->
## Acceptance criteria (from issue #<N>; written by script, do not edit)
- REQ-<N>001: <item text, one line>
- REQ-<N>002: <item text>
<!-- /sc:issue:criteria -->
```

- `body_sha256` is the SHA-256 of the UTF-8 bytes of the decoded issue body, with no trimming or newline change; comments and the JSON envelope are not hashed.
- `items_sha256` is the SHA-256 of the rendered bullet lines joined with `\n` (UTF-8); with zero items it is the hash of the empty string.
- Between the markers only the heading, blank lines and `- REQ-<N><ddd>: ` bullets with ordinals 001 to n in order are valid. With zero items the block is the two marker lines only: it records that extraction ran and adds no text Pass 2 could read.
- The marker holds no `<letters>-<digits>` token (the hashes are hex), so Pass 1, which skips fenced code but not HTML comments (`sc-reflect-protocol/refs/coverage-mapping.md:221-223`), adds no row from it.
- Plain bullets, because the plan gate rejects checkbox and numbered lines (`sc-workflow-protocol/refs/quality-gates.md:29`). The block has no size, depth, complexity or effort field.
- A fixed 3-digit ordinal makes `REQ-<N><ddd>` decode to exactly one issue and ordinal; ordinal 1000 would read as another issue, so more than 999 items is an error.

<!-- Source: Variant 1 (opus:architect), Section 4.4 - merged per Change #4 (invariant-probe INV-014, INV-023, INV-024) and Change #5 (INV-008, INV-009); placeholder and checked-box rules from Base (original) -->
### 5.2 Extraction rules, applied in order

1. **Headings.** A section starts at a heading (`#` to `######`) or a bold line (`**...**`) whose text, after removing `#`, `*`, a trailing colon and any parenthetical, starts with `acceptance` or equals `done when`, `definition of done`, `success criteria`, `expected behavior` or `expected behaviour` (case-insensitive). Several sections merge in document order. Only the body is read; comments are never merged in.
2. **Section end.** A heading section ends at the next heading of the same or a higher level; a bold-line section ends at the next heading or bold line. A section also ends at any sub-heading or bold line that starts with `out of scope`, `non-goals`, `follow-up` or `optional`. `<details>` blocks, fenced code (backticks or tildes; an unclosed fence runs to the end) and HTML comments are skipped.
3. **Other sub-headings** inside a section are skipped: their text is neither an item nor a prefix, and the items under them stay items of the section.
4. **Items.** Each top-level list item (`-`, `*`, `+`, `N.`, `N)`) is one item; its checkbox (`[ ]`, `[x]`) and its bullet or number mark are removed. Indented continuation lines, and unindented lines that follow an item before a blank line, join it with a space. Nested items fold into their parent, joined with `; `. A section with no list gives one item per paragraph (prose `Done when`, bug prose). Whitespace collapses to one line; text is never truncated.
5. **Placeholders.** An item whose whole text (case-insensitive, outer punctuation trimmed) is `Not known yet`, `N/A`, `TBD`, `TODO`, `_No response_` or `...`, or only an angle-bracket placeholder, is dropped. A sentence that merely contains such a word is kept. Checked and unchecked boxes are treated alike: a checked box does not waive plan coverage.
6. **Duplicates.** An item whose normalized text (whitespace collapsed, case-folded) equals an earlier item is dropped; the first is kept and ordinals stay contiguous. Different wording is never merged.
7. **Incidental ID tokens.** In each item's text, the hyphen of every token that `ID_REGEX` matches (for example `R-6`, `T-1000`, the `R-1` of `rows R-1-3`) becomes U+2011 (non-breaking hyphen, which looks the same). No incidental token then parses as a row or expands as a range (`sc-reflect-protocol/SKILL.md:278`). `items_sha256` hashes this rendered text.
8. **Cap.** More than 999 items: no block, exit 3.

<!-- Source: Base (original, modified) - V3's helper interface reduced to extract, append and verify (Change #7); one captured body per run and the hash check at append (Change #6); dual-surface lookup and fail-open (Change #9) -->
### 5.3 Script `sc-issue-protocol/scripts/issue_criteria.py`

Standard library only, run as `uv run --no-project python <path>/issue_criteria.py <command>` like the skill's existing scripts (`sc-issue-protocol/refs/claim.md:14`). It is the one implementation of the grammar.

| Command | Does | Prints |
|---|---|---|
| `extract --repo <R> --number <N> --out <D>/criteria.md` (tests: `--body-file <path>`) | Fetches the body once with `gh issue view <N> --repo <R> --json number,body`, applies 5.2 and writes the block to `--out`, replacing the file atomically; on any failure it removes an earlier `--out` file, so no stale criteria survive | `{"issue": N, "items": n, "body_sha256": "...", "dropped": [{"text": "...", "reason": "placeholder\|duplicate"}]}` |
| `append --criteria <file> --to <file>` | Verifies the criteria file first; then removes every `sc:issue:criteria` block outside fences in the target and writes the one block where the first stood, or at the end | `{"status": "appended", "items": n, "replaced": k}` |
| `verify --document <file>` | Checks one block: paired markers, grammar, `items` equal to the bullet count, matching `items_sha256` | `{"status": "verified", "issue": N, "items": n}` |

Exit codes: 0 success, including zero items; 2 bad arguments, unreadable input or a failed `gh` call; 3 integrity failure (count or hash mismatch, grammar error, an unclosed block, more than one block in the criteria file, more than 999 items); 4 no block in the file given to `append --criteria` or `verify`. Messages go to stderr and never print the issue body. `append` refuses (exit 3, nothing written) a criteria file whose bullets do not match its own marker, so a hand-edited or reworded copy is never carried. The same body always gives the same bytes.

Lookup wherever `<skill base>` is unknown (the launched agent's chain): the installed copy `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` first, then the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py`. When neither exists, or the script exits non-zero, print a warning that names the criteria handoff as unchecked and continue: the step fails open and never stops a claim or a chain.

<!-- Source: Variant 1 (opus:architect), Section 4.4, and Variant 2 (opus:analyzer), Section 5.1 - merged per Changes #6 and #9 -->
### 5.4 Claim changes (`sc-issue-protocol/refs/claim.md`, `sc-issue-protocol/SKILL.md`)

- **Wave 4** (`refs/claim.md:54-64`): after the worker returns (and after its one retry), the orchestrator runs `"<skill base>/scripts/issue_criteria.py" extract --repo <R> --number <N> --out <D>/criteria.md`, then `append --criteria <D>/criteria.md --to <D>/issue-summary.md`. A failure is one warning line in the final output, never a STOP: the Wave 3 assignment has already happened. A re-claim (allowed and idempotent, `:43`) rewrites the summary from its template and appends again, so the block is replaced in place; existing plans keep their byte-exact snapshot (`sc-workflow-protocol/refs/input-parse.md:43`). The summary template, the worker's job and the `spec-route` rule (`:61`) do not change. Wave 7 copies `<D>`, `criteria.md` included, into the worktree (`:109`).
- **Wave 5 step 2** (`:81`): after `next-steps.md` is written, whichever route was chosen (the `/sc:recommend` pick, the default row or a `--stage` chain), every `/sc:design` step gets `--output <design file>` (the path it already names; else `<brainstorm dir>/design-spec.md` as in the default rows, or `.dev/issues/<N>/design-spec.md` when the chain has no brainstorm step), is followed by one step `append --criteria .dev/issues/<N>/criteria.md --to <design file>` using the lookup of 5.3, and the planning step after it reads `<design file>`.
- **`SKILL.md`**: the files inventory names `scripts/issue_criteria.py` (`tests/skills/test_issue_protocol.py:147-157` fails on an unnamed script) and the claim summary mentions the two Wave 4 steps. The hours rubric and the create depth mapping do not change.

<!-- Source: Variant 1 (opus:architect), Section 4.5, and Variant 2 (opus:analyzer), Section 5.1 - merged per Change #9 (invariant-probe INV-029, INV-007, INV-030, INV-032) -->
### 5.5 `sc-issue-protocol/refs/chains.md`

- Rows "Feature, medium" and "Feature, complex" (`:12-13`): the `/sc:design` step gains `--output <brainstorm dir>/design-spec.md`, a new step after it is the append line of 5.4, and `/sc:workflow` plans from `<brainstorm dir>/design-spec.md`. The flag test still passes because `--output` exists (`commands/design.md:23`; `tests/skills/test_issue_protocol.py:839-850`); the append line is not a `/sc:` span, so it is not flag-checked (`:111`); the row count stays 6 (`:855`).
- A carry rule after the table: the rows are only a suggestion and `/sc:recommend` makes the final pick (`chains.md:7`, `:54`), so claim Wave 5 step 2 applies `--output` and the append to every `/sc:design` step of the final `next-steps.md` chain, stage chains included (`:27-39`). The append replaces any block already in the design file (design may copy the summary's block), so a resumed or repeated chain leaves one block.
- No carry is needed where the plan is made from the summary itself: the simple feature row (`:11`) and the watcher's plan stage (`cli/issue_pipeline/templates/worker-brief.txt:28`). The watcher's spec stages (`:22-26`) end at `/sc:design` and are not planned from.

<!-- Source: Variant 1 (opus:architect), Section 4.5 - merged per Change #8 (invariant-probe INV-031, INV-035, INV-018) -->
### 5.6 Plan template rule and gate line (`sc-workflow-protocol/refs/`, mirrored in `plugins/superclaude/skills/sc-workflow-protocol/refs/`)

- **Template rule** (`00_mdtm_template_simple_task.md`, in the comment after line 13, "Every source requirement maps to at least one task"): "When the Source holds an `sc:issue:criteria` block, put the IDs a task delivers on one `Covers:` line in that task's body, for example `Covers: REQ-899001, REQ-899003`: one full ID per token, no ranges or shortened forms. Name every block ID on at least one task's `Covers:` line. Write a block ID nowhere else (not in Goal, Constraints or a deferral note; a deferral names the item's text). Restate the criterion's key words in the task's `Acceptance criteria:` bullets."
- **Schema-min gate line** (`quality-gates.md`, after `:29`): "When `source.md` holds an `sc:issue:criteria` block with `items` above 0, every `REQ-` ID that block defines appears on a `Covers:` line inside a `## Task N:` body, and no block ID appears on any other plan line." It is a grep; it runs at every depth (schema-min is the quick gate and part of the full gate, `:24`, `:33`); a failing plan stops with the existing `E-GATE` (`:41`). `Covers:` lines are neither checkbox nor numbered lines, so the `:29` rule accepts them.
- Workflow's reflect call (`sc-workflow-protocol/SKILL.md:91`, Wave 4, owned by issue 898) and its Waves 0 and 2 are not touched.

<!-- Source: Base (original, modified) - V3's receipt, report section and contract bump dropped; only a doc note remains (Change #7) -->
### 5.7 Reflect: one doc note, no behavior change

`sc-reflect-protocol/refs/coverage-mapping.md`, after the capture-group list of `ID_REGEX` (`:211-219`): "Specs made from a GitHub issue can carry one `sc:issue:criteria` block written by `/sc:issue`. Its `REQ-<issue><ddd>` bullets are ordinary parsed IDs under this regex; no rule in this file changes for them, and the block's marker line holds no ID-shaped token." Reflect's `SKILL.md`, return contract (1.9.0), `refs/report-template.md`, `cli/reflect/panel_lint.py` and rubric do not change. Declared criteria do not make the rest of the spec optional: Pass 2 still reads the full spec (`SKILL.md:278`), and the criteria view stays advisory.

<!-- Source: Variant 1 (opus:architect), Section 5, and Variant 2 (opus:analyzer), Section 6 - merged per Change #11 -->
## 6. Fit with the one central depth and complexity system (issues 923, 721, 930, 898)

- **Reflect consumes** one depth word on its existing `--depth quick|standard|deep` port, a hard override (`sc-reflect-protocol/SKILL.md:394-399`) that outranks the pre-filter (`:432`). Issue 898 carries the word through workflow's call; issue 923 decides it. `--tier`, `--no-escalate` and `--strategy enterprise` stay caller choices.
- **Reflect keeps** its review-risk rubric, which measures this plan and this review and which no pre-work classifier can see: calibrated confidence C (rows 1, 2 and 6), `S_dev_density` (rows 1, 2 and 5), the `coverage_pct` floor (row 1), the pre-filters `coverage_undefined`, `coverage_degraded` and `surface_unreached` (`:432`), `reachability_unreachable`, UC-2 rows 3 and 3a, and the calibrator-failure override (`:399`).
- **Overlaps with 923 and waits** (follow-up 1; nothing changes here): `S_scope` and `S_domains` (`refs/reflection-rubric.md:88`, `:100`) in rows 1 and 2; row 4 (`S_domains >= 3`), the largest recorded driver; the §5.4 `composite_score` ("recording, not deciding", `SKILL.md:460`); and the watcher brief's hard-coded `--depth standard` (`worker-brief.txt:28`).
- **Plan-depth caveat:** issue 915 was medium but was planned at `depth: quick`, and its Tier 2 found 4 blocking defects; issue 926 (simple) had none. Passing the plan's own depth through would have lost 915's blockers, so the word must come from the issue's complexity (923), not from the depth the plan happened to get. Two cases are anecdotes for 923's labelled set, not a rule.
- **No second rule:** reflect never reads the summary's `Complexity:` or `Effort estimate:` lines (the claim hours rubric, `sc-issue-protocol/refs/claim.md:66-74`, issue 721), never derives a tier from the number of criteria, and gets no "issue-derived plan means Tier 1" rule. Like `/sc:implement` under issue 930, reflect only consumes. If 923 wants the criteria count as a factor, its evaluator reads `issue_criteria.py`'s JSON, not reflect's output.

<!-- Source: Base (original, modified) - V3 failure modes kept where they still apply to the merged design -->
## 7. Edge cases and invariants

- Nothing extracted (free-form, or placeholders only): an empty block; Pass 2 runs as today; `parsed-sparse` and Tier 2 may still be correct.
- Old summary with no block: reflect runs exactly as today; old packages stay frozen; a new claim writes the block.
- Body edited after the claim: a re-claim replaces the block; plans keep their snapshot; reflect never fetches live data.
- Missing or failing script: a warning that names the handoff as unchecked; never a STOP.
- Reworded or truncated block: `verify` and `append` exit 3. The hash catches accidents, not an author who rewrites both bullets and hash.
- Rollback: stop running the two claim steps; `REQ-` IDs in existing snapshots still parse under the unchanged regex.

<!-- Source: Base (original, modified) - edge-case table rebuilt from invariant-probe.md (all 39 rows), handling per Changes #4, #5, #6, #8, #9, #12, #13 and #14 -->
| INV | Finding (severity) | Handling |
|---|---|---|
| 001 | Re-claim rewrites the summary; the block is appended after Wave 4 (LOW) | Addressed: 5.4 |
| 002 | Stale `criteria.md` beside a summary with no block after a failed re-claim (MEDIUM) | Addressed: `extract` removes the old file on failure (5.3) |
| 003 | Block and summary may come from different body reads; no body hash (MEDIUM) | Addressed: one fetch per run, `body_sha256` in the marker; summary prose from the worker's earlier read is accepted |
| 004 | Positional IDs renumber after a body edit (MEDIUM) | Addressed: `append` replaces the whole block, plans keep snapshots, `body_sha256` names the revision; old IDs quoted in design prose: accepted risk |
| 005 | A hand rewording is not noticed by reflect (LOW) | Accepted risk: reflect is unchanged; `append` and the re-measure run `verify` |
| 006 | Worktree copy and plan snapshot follow a re-claim (LOW) | Addressed (probe) |
| 007 | Stage routes lack the carry; the spec stage has no `--output` (MEDIUM) | Addressed: the Wave 5 rule covers every route; the watcher plan stage reads the summary (5.5) |
| 008 | `R-6`, `T-1000` inside items become parsed rows (MEDIUM) | Addressed: U+2011 (5.2 rule 7) |
| 009 | `R-1-3` in item text expands to phantom rows (LOW) | Addressed: U+2011 (5.2 rule 7) |
| 010 | Other `REQ-` families, or design copying block IDs (MEDIUM) | Accepted risk: a repeated reference counts once (`coverage-mapping.md:43-45`); a conflicting redefinition is not detected (the advocates split between refuse, warn and reject) |
| 011 | `REQ-<N><ddd>` decodes to one issue and ordinal (LOW) | Addressed: the 999 cap |
| 012 | In other repos, issues 1 to 99 give short IDs that can clash with a spec's own `REQ-` numbering (LOW) | Accepted risk |
| 013 | Placeholder-only sections (LOW) | Addressed: dropped; empty block |
| 014 | "Out of scope", follow-up and optional text inside a criteria section (HIGH) | Addressed: section end rule (5.2 rule 2) |
| 015 | HTML comments are not skipped by Pass 1 (LOW) | Addressed: the marker holds no ID-shaped token (5.1) |
| 016 | Criteria amended in comments, or an `out_of_date` verdict (MEDIUM) | Accepted risk: body only; comments stay in the summary prose that Pass 2 reads |
| 017 | Marker `items` never compared with parsed rows (LOW) | Addressed in `verify` (count equals bullets); reflect does not read the marker |
| 018 | Citation forms the parser misses (ranges, `/002`, lowercase) (MEDIUM) | Addressed: one full ID per token, no ranges; the gate checks each ID (5.6) |
| 019 | The success key misses design-doc sources (LOW) | Addressed: the key also reads the marker (section 10) |
| 020 | The summary paraphrase is still inferred, so the flag fires (LOW) | Accepted (section 2.3) |
| 021 | 0, 1 and 999+ items; today's maximum is 27 (issue 716) (LOW) | Addressed: empty block and cap |
| 022 | One ID can hold several checks (prose paragraphs, folded items) (MEDIUM) | Accepted risk: reviewers judge the text; follow-up 2 |
| 023 | Sub-headings inside criteria sections in 32 issues (MEDIUM) | Addressed: skipped (5.2 rule 3) |
| 024 | Unindented continuations; items up to 1449 characters (LOW) | Addressed: joined, never truncated (5.2 rule 4) |
| 025 | Split and bold-line criteria headings (LOW) | Addressed: 5.2 rule 1 |
| 026 | The gate accepts `Covers:` lines (LOW) | Addressed (probe) |
| 027 | `/sc:implement` may read `REQ-` on a `Covers:` line as `R-NNN` (MEDIUM) | Accepted risk, UNVERIFIED (`sc-implement-protocol/SKILL.md:92`); IDs sit only inside `## Task N` bodies |
| 028 | "The tier stays 2" holds only without the 898 pin (LOW) | Addressed (section 2.3) |
| 029 | `/sc:recommend` rewrites the chain and drops the carry (HIGH) | Addressed: the rule runs on the final chain (5.4, 5.5) |
| 030 | Two blocks after a copy or a resumed chain (MEDIUM) | Addressed: `append` replaces every block (5.3) |
| 031 | The citation rule is not enforced; a partial upgrade (HIGH) | Addressed: schema-min line and eval (5.6, section 8); a stale installed workflow skill without the line: accepted risk (section 10) |
| 032 | The chain step cannot find the script (MEDIUM) | Addressed: dual-surface lookup, fail open (5.3) |
| 033 | No test compares the plugin mirror with `src/` (LOW) | Addressed: mirror equality test (section 8) |
| 034 | The L1 guard lets the append run (LOW) | Addressed (probe); other Bash classes not traced |
| 035 | A cited ID is not a delivered criterion (HIGH) | Addressed: IDs only on `Covers:` lines, deceptive-plan evals, advisory view (5.6, section 8) |
| 036 | Reviewers lack the criterion text in the match record (MEDIUM) | Follow-up 2 |
| 037 | Bug plans from `remediation-source.md` get no block (MEDIUM) | Follow-up 3 |
| 038 | No rule grades an unmapped criterion row as Blocking (MEDIUM) | Follow-up 2 |
| 039 | Issues with no criteria heading stay on Pass 2 (LOW) | Addressed by design |

<!-- Source: Variant 1 (opus:architect), Section 7, Variant 2 (opus:analyzer), Section 8, and Base Section 8 - merged per Change #12 -->
## 8. Contract, tests, evals

**Contract:** no change. `contract_version` stays 1.9.0 and no field is added or redefined, so `tests/cli/reflect/test_panel_contract_lint.py`, `test_shadow_skill_contract.py` and `test_verdict_mapping.py` stay as they are.

Tests:
- `tests/skills/test_reflect_coverage_parsing.py` (new, written first): pins the `ID_REGEX` line (`coverage-mapping.md:211`) and the Step 1B.2b guard sentence (`SKILL.md:284`); no test pins either today.
- `tests/skills/test_issue_criteria.py` (new): fixtures copied from real shapes (AC checkbox list; numbered, bulleted and prose `Done when`; bare `Acceptance` (issue 961); `Expected Behavior` prose; an issue-918-shaped section with an "Out of scope" sub-heading and a `<details>` block; "Part A/B" sub-headings; unindented continuations; nested items; fences; HTML comments; placeholders; duplicates; zero items; 1000 items refused). Generated IDs parse with the real `ID_REGEX`, read from the reflect ref at test time, and no incidental token (`R-6`, `T-1000`, `rows R-1-3`) parses after U+2011. The same body twice gives the same bytes; `append` twice leaves one block; two blocks become one; a criteria file with a wrong `items_sha256` is refused; every exit code is hit.
- `tests/skills/test_issue_protocol.py` (extended): `SKILL.md` names the script; Wave 4 names `extract` and `append` after the worker; Wave 5 names `--output` and the append for every `/sc:design` step of the final chain; the default medium and complex rows carry both; the append line names the installed path first, then the project `.claude/` copy, and no `src/superclaude/` path.
- `tests/skills/test_workflow_criteria_citation.py` (new): the template rule and the schema-min line are present, and the two `plugins/superclaude/skills/sc-workflow-protocol/refs/` files equal their `src/` copies.

Evals, added to `.dev/eval-workspaces/sc-reflect/evals/evals.json`:
- `pre-issue-criteria-cited`: a summary-shaped spec with a block and a plan that cites every ID; every `REQ-` row matches `exact` and `coverage_pct` is 1.0; it also holds one inferred row at containment 0.6 and one below.
- `pre-issue-criteria-uncited`: the same spec with no `Covers:` lines; `coverage_pct` 0.0 and every `REQ-` row unmapped (the gate stops such a plan upstream).
- `pre-issue-criteria-id-only`: `Covers:` lines name every ID, but one task leaves out a criterion's behavior; the review must report it.
- `pre-issue-criteria-id-in-constraints`: an ID only under Constraints; reflect still counts it (known limit, `coverage-mapping.md:89-91`), and the gate test rejects the plan.
- `pre-issue-criteria-escalation`: valid, cited criteria with `S_domains` 3 or C below 0.85; still Tier 2.
- `pre-no-block-invariance`: the existing `pre-trivial-coverage-gap` input rerun; every field unchanged.
- Citation rate: the share of `REQ-` rows matched `exact`, over these cases and the first real runs (section 10).

<!-- Source: Variant 1 (opus:architect), Section 7 - merged per Change #12; follow-ups from debate/round2-advocate-2.md and debate/round2-advocate-3.md - merged per Change #14 -->
## 9. Build slicing and follow-up issues

All four slices can be built now; none needs issue 923 and none touches `sc-workflow-protocol/SKILL.md`.
1. Reflect pin test and doc note (test first).
2. `issue_criteria.py`, its tests, the `SKILL.md` inventory and claim Wave 4.
3. Carry and citation: the claim Wave 5 rule, the `chains.md` rows and rule, the template rule, the schema-min line, both plugin mirrors and their tests.
4. Evals.

Then `make sync-dev` (it copies every file of a skill, `scripts/` included, `Makefile:112-123`) and `make verify-sync`; stage `src/`, `plugins/` and `tests/` only, never `.claude/`.

Follow-up issues, one linked issue each (filed 2026-12-01 with `/sc:issue --create`; each is type Feature with the label `enhancement`):
1. **[#975](https://github.com/IronbellyOrg/IronClaude/issues/975), tier alignment, blocked by 923 (Complexity Medium).** The depth word reflect's callers pass (issue 898's workflow call and `worker-brief.txt:28`), taken from complexity, not from the plan's depth; a re-test of row 4 and the `parsed-sparse` pre-filter on 923's labelled set; the overlap of `S_scope`, `S_domains` and `composite_score`; writing `tier_decision.yaml` by script (issue 926 recorded the wrong rule).
2. **[#974](https://github.com/IronbellyOrg/IronClaude/issues/974), reflect matcher reproducibility, plus criterion text and severity, buildable now (Complexity Medium).** Pin the tokenizer, stopword list and task-text boundary with before-and-after fixtures and a version review (it moves issue 926's density from 0.5745 to 0.4681); add the criterion text to the match record (INV-036); decide the severity of an unmapped criterion row (INV-038).
3. **[#973](https://github.com/IronbellyOrg/IronClaude/issues/973), carry into troubleshoot's `remediation-source.md` for medium and complex bugs, buildable now (Complexity Simple).** Append the block before troubleshoot calls workflow (`remediation-handoff.md:67-101`; INV-037). Advocate 3 dissented and would build it in this change.

**Issue 898 stays separate.** The depth propagation fix (workflow passes `--depth quick` to its reflect call) is issue 898's own change (open pull request 969). This decision and its build do not edit that call (`sc-workflow-protocol/SKILL.md:91`) or Waves 0 and 2 of that skill, and no follow-up repeats it; the two changes touch different files, so they merge in either order.


## Revision 1

- Replaces package: TASK-WF-buildSpec-20261201-051709 (archived under .dev/tasks/archive/TASK-WF-buildSpec-20261201-051709/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-899/.dev/tasks/archive/TASK-WF-buildSpec-20261201-051709/artifacts/reflect-pre/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
