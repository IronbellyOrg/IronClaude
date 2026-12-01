---
issue: 899 (IronbellyOrg/IronClaude)
title: "Should /sc:issue claim, /sc:reflect, or both change so reflect can use an issue's acceptance criteria"
date: 2026-12-01
status: decided
run: "/sc:brainstorm --depth deep --codebase --unattended (output folder .dev/brainstorms/20261201-issue-899-reflect-acceptance-criteria/)"
adversarial: "3 variants (opus architect, opus analyzer, haiku backend); Round 1 and Round 2 debate, Round 2.5 invariant probe; convergence 24 of 24 points; base variant 3; nested/adversarial-1/"
governing_file: "This file. merged-requirements.md is the unmodified adversarial output it was copied from."
---

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 3 (haiku:backend) -->
<!-- Merge date: 2026-12-01 -->
<!-- Source: Base (original, modified) - title and path conventions narrowed to the merged decision -->
# Decision specification: issue 899, reviewing plans made from issues against the issue's own acceptance criteria

Paths: `sc-*/...` is under `src/superclaude/skills/`, `commands/...` and `cli/...` are under `src/superclaude/`, other repository paths are from the repo root (`origin/integration` 2eba2d81f), and brainstorm files are relative to `.dev/brainstorms/20261201-issue-899-reflect-acceptance-criteria/`. Every file this document calls new or changed is a build target, not something that exists today.

<!-- Source: Base (original, modified) - position replaced by the debate outcome; V3's receipt field, contract bump, whole-body JSON and four-skill carry edits dropped (Changes #3, #7, #8, #9) -->
## 1. Decision

The claim side changes, the plan-making step changes, the chain carries the result, and reflect changes no behavior. A deterministic script in the issue skill, `sc-issue-protocol/scripts/issue_criteria.py`, reads the issue body once and writes the issue's acceptance criteria into `.dev/issues/<N>/issue-summary.md` as plain bullets with IDs of the form `REQ-<issue number><3-digit ordinal>` (`REQ-899001`, `REQ-899002`, ...). Reflect's existing `ID_REGEX` already reads that form, so the criteria arrive as ordinary parsed requirement rows with no parser, rubric or contract change. The workflow plan template tells the plan writer to cite those IDs on a `Covers:` line in each task, and one schema-min gate line enforces it. For chains that plan from a design document, one script step appends the same block after every `/sc:design` step of the final `next-steps.md` chain, whichever route was chosen. Reflect gets only a doc note, a test that pins `ID_REGEX` and the parse-density guard, and eval cases; its contract stays 1.9.0. Option D (labels written by issue authors) is rejected. The chosen option is named "A made deterministic, with a plan-citation rule and no reflect change". It gives reflect the issue's real criteria to check; it does not by itself move issue plans to Tier 1 (section 2.3). That comes from the depth word that issues 898 and 923 deliver.

<!-- Source: Variant 2 (opus:analyzer), Sections 2.3 and 7 - merged per Change #2 (replaces the base's "reported, not reproduced" counts) -->
## 2. Evidence

### 2.1 Fresh counts (2026-12-01)

Measured by `enrichment/remeasure.py` (read-only; output in `enrichment/measurements.md`). Part 1 classifies the open issues from `gh issue list --repo IronbellyOrg/IronClaude --state open --json number,title,body,labels`. Part 2 finds every `tier_decision.yaml` under `/home/coder/workspaces` in one of three pre-run layouts (`reflect/pre`, `reflect-pre`, `reflect/pre-<task>`), de-duplicates by SHA-1 of the file content, and marks a run issue-derived when its `source.md` (found through the run's input snapshot) starts `# Summary: #<N> `. The debate worked from a snapshot of 145 open issues; the table below uses the refreshed run of 147.

| Measure | Value |
|---|---|
| `tier_decision.yaml` files / in a pre layout / distinct by content | 7,541 / 5,118 / 193 |
| Distinct pre runs `parsed-sparse` / at Tier 2 | 157 / 181 |
| Issue-derived runs | 5, all `parsed-sparse` and Tier 2 (180 runs have no resolvable source; 8 are other workflow runs) |
| Recorded `fired_rule_number` of the 181 Tier 2 runs | row 4 in 80, row 6 in 23, row 5 in 16, a hard depth override in 16 (recorded as `0` 14, `null_override` 1, `override-depth-deep` 1), row 8 in 4, none recorded in 42 |
| Open issues (147) | 56 `Acceptance Criteria` heading with checkboxes; 2 bare `Acceptance` heading; 72 `Done when` (15 checkbox, 40 bullets, 17 prose); 10 `Expected Behavior` (all bugs); 7 free-form; no issue has both an Acceptance and a Done when heading. A heading rule therefore finds a criteria section in 140 of 147 |
| Open bugs (21) | 11 with `Done when`, 10 with `Expected Behavior`; none is free-form |

Row 4 is the largest recorded driver: 80 of the 139 Tier 2 runs that record a rule (58%). Recorded rule numbers are indicative only: the issue 926 run records 5 where row 4 is the first match. The seed brief's first pass (7,233 / 430 / 38) missed the third layout and is superseded.

### 2.2 Counts taken from the issue

The issue reports 110 of 122 runs `parsed-sparse` and 114 at Tier 2 (2026-11-26), and issue shapes of 40 / 76 / 16 of 132. They are quoted as taken from the issue: it does not say how a distinct run or a shape was counted, so they cannot be reproduced.

<!-- Source: Variant 2 (opus:analyzer), Sections 2.1 to 2.4, with the table of debate/round2-advocate-2.md - merged per Change #1 -->
### 2.3 Root cause: what labels would and would not change

The two measured issue-derived plans (issues 915 and 926, read by V2) record `S_domains` 3, calibrated confidence C 0.58 and 0.68, 0 parsed and 22 and 47 inferred rows, and plan depth `quick` while reflect ran at its default depth. The counterfactual below treats the issue's criteria (5 and 2) as parsed `REQ-` rows and holds the summary prose, and so the inferred rows, constant (debate/round2-advocate-2.md).

| Case | Issue 915 plan (5 criteria; 22 inferred, 7 matched) | Issue 926 plan (2 criteria; 47 inferred, 20 matched) |
|---|---|---|
| Today, no block | `coverage_pct` null; density 15/22 = 0.6818 (0.75 recorded); flag 22 > 0 | null; 27/47 = 0.5745; flag 47 > 0 |
| Parsed, plan does not cite | 0.0; (15+5)/27 = 0.7407; flag 22 > 5 | 0.0; (27+2)/49 = 0.5918; flag 47 > 2 |
| Parsed, plan cites every ID | 1.0; 15/27 = 0.5556; flag 22 > 5 | 1.0; 27/49 = 0.5510; flag 47 > 2 |

In every case the flag still fires, row 4 (`S_domains` 3) is the first match (`sc-reflect-protocol/SKILL.md:424`), rows 5 and 6 (`:425-426`) would also fire, and rows 1 and 2 fail on `S_domains` alone (`:420-421`). With Coverage completeness at 1.00, C rises only to 0.67 and 0.77. The tier stays 2. Under issue 898's `--depth quick` pin, reflect stops at Tier 1 with a WARN whatever the flag says (`:396`, `:432`). A third issue-derived run (issue 922) escalates on density 0.5306 and C 0.79 (V1).

Root causes, ranked by evidence:
- RC1, no depth word reaches reflect: workflow calls it with "defaults for every other flag" (`sc-workflow-protocol/SKILL.md:91`); the watcher's plan stage hard-codes `--depth standard` (`cli/issue_pipeline/templates/worker-brief.txt:28`).
- RC2, row 4 fires on ordinary plans: code plus tests plus docs already counts 3 domains.
- RC3, the spec is broader than the criteria: the summary mixes scope, cheatsheet, analysis and process notes, and Pass 2 makes a row of each imperative. This is where the missing criteria matter.
- RC4, the matcher cannot be reproduced: the stopword set is promised but never listed (`sc-reflect-protocol/refs/coverage-mapping.md:53-54`); issue 926's 47 rows give 20 or 25 matches (density 0.5745 or 0.4681) depending on the tokenizer.
- RC5, T1 card quality: Deviation-classification clarity scored 0.30 and 0.35.

The gain of this change is therefore review against the issue's own criteria, not a Tier 1 result.

<!-- Source: Base (original, modified) - answers rewritten to the merged decision; evidence from Variants 1 and 2 per Changes #1, #4, #7, #9, #10, #11, #14 -->
## 3. Answers to questions 1 to 8

1. **Where criteria come from, and is that consistent enough?** `/sc:issue --create` feature templates have `## Acceptance Criteria` with checkbox items and a "Not known yet" placeholder (`sc-issue-protocol/templates/issue-feature-simple.md:19-21`); bug templates have `## Expected Behavior` (`issue-bug-simple.md:16-18`); split and agent-filed issues use `Done when`; the website forms (`.github/ISSUE_TEMPLATE/`) and brainstorm output have no criteria field or ID scheme. A heading list covers 140 of 147 open issues (56 + 2 + 72 + 10) with no model involved: consistent enough for heading-based extraction, not for a labelling scheme. Decided by Change #4.
2. **Who owns the difference between shapes?** Claim, through one deterministic script in the issue skill; the model worker never writes the block. Reflect learns no issue shape and keeps its generic `ID_REGEX` interface. Decided by Changes #7 and #3.
3. **Is the `parsed-sparse` pre-filter right for issue plans?** Keep it unchanged. It still fires with the criteria present (section 2.3); a pre-filter alone forced Tier 2 (recorded row 8) in only 4 of 139 recorded Tier 2 runs; and changing it is a gate-semantics change, a major bump (`sc-reflect-protocol/SKILL.md:994-1017`). It is re-tested on issue 923's labelled set (follow-up 1). Decided by Change #1.
4. **Bugs?** The script reads `Expected Behavior`, and `Done when` (11 open bugs), like any criteria heading; reproduction steps are never criteria. Simple bugs never reach workflow or reflect (`sc-issue-protocol/refs/chains.md:14`); there the block is context for `/sc:troubleshoot --context <S>`. Medium and complex bugs plan from troubleshoot's `remediation-source.md` (`sc-troubleshoot-protocol/refs/remediation-handoff.md:67`, `:101`), which gets no block in this change: follow-up 3. Decided by Change #10.
5. **Contract, tests, evals?** No contract change and no bump: no field is added and no meaning changes, because `REQ-` IDs are already parsed IDs. Tests and evals: section 8. Decided by Changes #7 and #12.
6. **Medium and complex path?** One deterministic append after every `/sc:design` step of the final `next-steps.md` chain, into a design file fixed by `--output` (design writes a file only with it, `commands/design.md:26`). Brainstorm and design are not edited; workflow's byte-exact snapshot (`sc-workflow-protocol/refs/input-parse.md:43`) then freezes the block. Decided by Change #9.
7. **Fit with the central system?** Reflect consumes the depth word on `--depth`, keeps its review-risk rubric, and adds no second rule (section 6). Decided by Change #11.
8. **Now or after 923?** Everything in section 5 is built now. Tier alignment waits for 923; the matcher and bug-carry follow-ups do not (section 9). Decided by Change #14.

<!-- Source: Base (original, modified) - options table rebuilt on the merged outcome; A to C definitions from Variant 2 (opus:analyzer), Section 4, and E-lite from Variant 1 (opus:architect), Section 3 - merged per Changes #7 and #8 -->
## 4. Options

The seed brief names A to D but defines only D; A to C below are the working definitions the variants used (V2 section 4).

| Option | What changes, files | Contract | AC heading / Done when / free-form, no issue edit | Bugs | Verdict |
|---|---|---|---|---|---|
| A: the claim worker copies criteria into a summary section | `sc-issue-protocol/templates/issue-summary.md`, `refs/claim.md` | none | A model copy for all three: not deterministic, unlabeled, nothing carries through design | The worker may copy Expected Behavior | Rejected as written; its deterministic form is the chosen option |
| B: reflect learns issue shapes | `sc-reflect-protocol/refs/coverage-mapping.md`, `SKILL.md`, plus a route for the raw body | major if heading parsing changes `coverage_pct` for existing specs | Reflect never sees the body: its spec is the summary or a design doc | Same gap | Rejected: ties a generic checker to GitHub layouts and misses the design path |
| C: claim normalizes, reflect reads one block | The same claim script plus a reflect block reader and new fields (1.10.0), optionally a pre-filter waiver | minor, or major with the waiver | All three, deterministically | Expected Behavior | Rejected: no consumer reads the new fields, and the waiver moves few runs (section 2) |
| D: labels in `/sc:issue --create` | `sc-issue-protocol/templates/issue-*.md`, `refs/create.md` | none | Fixes none of the 145 open issues and adds terms only for a checker | Bug templates need labels too | Rejected: fails the no-issue-edit constraint; without citations density rises (0.7407, 0.5918) |
| **A made deterministic, with a plan-citation rule and no reflect change** | New `sc-issue-protocol/scripts/issue_criteria.py`; `sc-issue-protocol/SKILL.md`, `refs/claim.md`, `refs/chains.md`; `sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` and `refs/quality-gates.md` with plugin mirrors; a doc note in `sc-reflect-protocol/refs/coverage-mapping.md`; tests; evals | none (stays 1.9.0) | AC heading and Done when (checkbox, bullets or prose) become `REQ-` bullets; free-form gives an empty block and Pass 2 as today | `Expected Behavior` extracted; simple bugs unchanged; bug-plan carry is follow-up 3 | **Chosen** |

Smaller option, E-lite (V1 section 3): the script writes `R-1..R-n` items into the summary and nothing else changes. It is not enough: `R-` collides with risk labels in design docs and with the `R-6` already inside open issues 716 and 790; `R-1` cannot say which issue it belongs to; no hash exposes a reworded block; without the citation rule an uncited plan scores worse than today (density 0.7407 and 0.5918, `coverage_pct` 0.0); and without the carry step the criteria never reach a plan made from a design document.

Also rejected in the debate (refactor plan, "Changes NOT Being Made"): `AC-<k>` IDs with a new reader; a reflect-side block pass and fuzzy spec-side deduplication; new contract fields and a 1.10.0 bump; a pinned matcher in this change; carry edits inside brainstorm, design and workflow Waves 0 and 2; a free-form quote fallback; a revision STOP with per-hash folders; whole-body JSON.

<!-- Source: Variant 1 (opus:architect), Section 4.1, and Variant 2 (opus:analyzer), Section 5.1 - merged per Change #3 (the base's REQ ID form kept) -->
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

<!-- Source: Variant 2 (opus:analyzer), Section 7 - merged per Change #13; risks from the refactor plan's risk summary and Base Section 9 -->
## 10. Success measurement, risks and UNVERIFIED items

**Measurement after shipping** (a read-only script with `remeasure.py`'s discovery): drop paths under `.dev/eval-workspaces/`, `tests/` and `run-evidence/`; key each run by the sha256 of its spec plus tasklist from its own input snapshot, so copies count once and the latest wins; a run is issue-derived when `# Summary: #<N> ` is in the first five lines of its spec (`claim.md:89`) or the spec snapshot holds an `sc:issue:criteria ... issue=<N>` marker, which also counts design-doc sources. Per run, read the marker and `items`, an offline `issue_criteria.py verify`, the `REQ-` rows and their `match_method`, and the existing `coverage_pct`, `unmapped_requirements`, `coverage_degraded`, `tier_reached` and `fired_rule_number`. Targets: (1) every issue-derived run whose issue has a known heading carries a verified block, and each failure is named; (2) the citation rate, its target set from the first 10 runs; (3) the share of design-doc specs with no block; (4) zero phantom IDs from issue text; (5) tier by depth word, credited to 898 and 923, not to this change. Never compare density across a matcher change.

**Risks:**
- The plan writer may not cite the IDs: the gate fails such a plan instead of letting it score worse, and an eval tracks the rate.
- `superclaude install` skips an installed skill without `--force` (`cli/install_skill.py:39-44`): an old installed issue skill lacks the script (warning, fail open), and an old installed workflow skill lacks the gate line, so an uncited plan passes there.
- An exact ID match proves the ID appears, not that the criterion is delivered: the view stays advisory, and follow-up 2 puts the text in the match record.
- Verbatim issue text now reaches workflow and reflect agents: a small prompt-injection surface on a private fork; the summary already paraphrases the same text.
- Body-only extraction misses criteria amended in comments; they stay in the summary prose.
- The criteria add rows and do not lower the Tier 2 share by themselves (section 2.3).

**UNVERIFIED, still standing:**
- That issue 898 makes workflow pass `--depth quick` for simple features (taken from the issue text, V1).
- Whether `/sc:implement` reads `REQ-` on a `Covers:` line as an `R-NNN` task (INV-027).
- Whether every pre run writes an input snapshot for the spec-hash key; 180 of 193 runs had no resolvable source (advocate 2).
- A built-package install and running the script from another repository, and refreshing an existing install (advocate 3); `install_skill.py:52` copying the whole skill folder is verified.
- Whether the reflect eval harness runs the new cases unattended (`evals/HARNESS-LIMITATIONS.md` not read, V1).
- Why issue 915's recorded density is 0.75 when 7 of 22 gives 0.6818, and why issue 915 (medium) was planned at `depth: quick` (V2).
- The counterfactual holds the inferred rows at 22 and 47; Pass 2 is model-run, so a drift of a few rows is possible (advocate 2).
- That the 2 issue-derived runs advocate 2 did not open also escalate on rows 4 to 6 (3 of 5 checked).
- Recorded `fired_rule_number` values (issue 926 records 5 where row 4 matched first).
- The central direction (issue 923's D1-a, D2-c, D3-c; the ownership of 721, 930 and 898) comes from the seed brief, not the live issues; 923's evaluator API and schedule are unknown.
- The issue's 110 of 122, 114, and 40 / 76 / 16 of 132 (taken as given).
- The probe's extractor is an approximation of the planned script (139 of 147 issues on its run); advocate 1's `ruling R-1` example from issue 606 was not re-read by advocate 3; the L1 guard's non-tamper Bash classes were not traced.
