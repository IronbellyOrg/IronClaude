# Diff Analysis: spec Comparison (issue 899, reflect and acceptance criteria)

## Metadata
- Generated: 2026-12-01T05:10:00Z
- Variants compared: 3 (V1 = opus architect, V2 = opus analyzer, V3 = haiku backend)
- Total differences found: 3 structural, 15 content, 2 contradictions, 11 unique, 9 shared assumptions (4 promoted)
- Categories: structural (3), content (15), contradictions (2), unique (11), shared assumptions (9)

All three variants reject option D (labels in `/sc:issue --create`), keep reflect's rubric and the `parsed-sparse` rule text, ask for a minor contract bump to 1.10.0, put extraction in a deterministic claim-side script, and make reflect read one marked block. The debate is about how much to build around that core.

## Structural Differences

| # | Area | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| S-001 | Section order | Position, answers, options table (one column per option), design, central fit, edge cases, slicing, risks | Position, root-cause analysis with arithmetic, answers, options (one row per option), design, central fit, measuring, slicing, risks | Position, answers, options (one row per option), data contract, design, central fit, failure modes, slicing, risks | Low |
| S-002 | Evidence section | Corrections to the brief at the end | Dedicated root-cause section before the answers | Corrections to the brief at the end | Low |
| S-003 | Depth of the block definition | Block grammar in 4.1, tool commands in 4.2 | Block shown as a 5-line example | Full JSON schema with whole issue body, spans, hashes | Medium |

## Content Differences

| # | Topic | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| C-001 | Chosen option | E: published block, one reflect-owned tool (`criteria_block.py` render, carry, check), claim script `issue_criteria.py` | E: claim script `issue_criteria.py` (extract, append), reflect "Pass 0" plus matcher script `coverage_match.py` | C: producer script `criteria.py` with a large JSON block, reflect unchanged except an advisory receipt | High |
| C-002 | Block integrity | Strict grammar plus `body_sha256` and `items_sha256`; any edit makes the block `invalid` | Marker with `count`; a count mismatch is logged and the lines found win; no hash | JSON with the whole issue body, body hash, row spans, quote per row, verifier checks projection | High |
| C-003 | Requirement ID form | `AC-<k>`; `ID_REGEX` unchanged | `AC-<n>`; `ID_REGEX` unchanged and `AC-1` deliberately not parsed | `REQ-<issue><6 digits>` (already matches `ID_REGEX`, no reflect parser change) | High |
| C-004 | Row source of criteria in reflect | `source: parsed` (labeled set grows; Pass 2 drops inferred rows overlapping the block or at least 0.6 contained in an item) | `source: inferred` subset tagged `criteria_id`; parsed, union and density definitions untouched | Parsed (through `REQ-` IDs) | High |
| C-005 | New contract fields (1.10.0) | `criteria_status`, `criteria_count` (+ `tier_decision.yaml` keys) | `criteria_shape`, `criteria_total`, `coverage_pct_criteria`, `unmapped_criteria` (+ optional row key) | One field `issue_criteria` receipt (schema, url, hashes, state, counts) | Medium |
| C-006 | Matcher reproducibility | `check` runs exact then containment in code; pins tokenizer and stopword list | `coverage_match.py` pins tokenizer, the 57-word stopword list, and the task-text boundary for all rows | Leaves matching unchanged | Medium |
| C-007 | Where the reflect script lives | `sc-reflect-protocol/scripts/criteria_block.py` (format owner owns the tool; claim, brainstorm, design call it) | `sc-reflect-protocol/scripts/coverage_match.py` | None; helper only in `sc-issue-protocol/scripts/` | Medium |
| C-008 | Carry through medium and complex chain | `carry` called in brainstorm Wave 3 and design Document step; chain rows gain `--output` | One extra `append` step after `/sc:design` in the two chain rows | `carry` in brainstorm, design, workflow Wave 0 and troubleshoot to workflow | Medium |
| C-009 | Plan must cite criteria IDs | Workflow plan template rule: each task writes `Covers: AC-k`; every AC named in at least one task | No rule; reviewers judge substance; lexical match only a pointer | Workflow Wave 2 places each declared ID on a task line; carry check required | Medium |
| C-010 | Bugs | `Expected Behavior`; simple bugs untouched; carry into bug plans is a low-priority follow-up | `bug-expected` shape; follow-up for carry | `Expected Behavior` plus quote fallback; carry instruction in chains | Low |
| C-011 | Free-form issues | Worker proposes up to 10 quotes, script keeps only verbatim substrings, else origin `none` | Shape `none`, count 0, today's Pass 2 behaviour | `quote-only` with an "Other issue text" projection | Medium |
| C-012 | Re-claim and edited issue body | Re-extract and replace the block in place; old plans keep their snapshot | Same | New body hash stops the claim before assignment (`E-CRITERIA-REVISION-CHANGED`); immutable per-hash artifact folders | Medium |
| C-013 | Fit with the central system | Consume `--depth`; keep review-risk rows; freeze `S_scope`, `S_domains`, `composite_score` as overlap with 923 (follow-up A) | Same port; row 4 and the pre-filter are candidates for 923's labelled evaluation; criteria coverage advisory, not a gate | Same port; keep today's precedence; future framework decides which safeguards override a central depth | Medium |
| C-014 | Evidence of the root cause | Found a third issue-derived run (issue 922); all three escalate on rows 5 and 6 independently | Counterfactual arithmetic per rubric row; flag decided at most 3 of 123 runs; row 4 drives 80 of 123 | Reports the brief's numbers, not reproduced | High |
| C-015 | How success is measured | Invariants I1 to I6 pinned by tests; 30% re-measure threshold proposed | Re-measure method keyed by spec hash; targets by `criteria_shape` | Observe receipt state, hashes, counts from run artifacts | Medium |

## Contradictions

| # | Point of Conflict | Position A | Position B | Impact |
|---|---|---|---|---|
| X-001 | Does giving reflect labeled criteria stop `parsed-sparse` from firing? | V1 Position: the flag "stops firing falsely because the issue's criteria now arrive as labeled rows" | V2 2.2: with 5 parsed and 22 inferred rows (issue 915 plan) and 2 parsed and 47 inferred (issue 926 plan) the flag still fires, because the rest of the summary still produces inferred rows | High: decides whether the criteria change fixes Tier 2 for plans at standard depth, or only improves coverage quality |
| X-002 | Is adding criteria rows to the labeled set a semantic change to `coverage_pct` and `coverage_degraded` (major bump) or purely additive (minor)? | V1 and V3: minor, because the new rows exist only for inputs that carry a block | V2: reusing `source: inferred` is what keeps the meaning of every existing field untouched; a waiver of the pre-filter would be major | Medium: bump kind and how the 9.4 additive-only rule is read |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | V2 | Counterfactual per rubric row: labels alone move neither measured run to Tier 1; row 4 (`S_domains >= 3`) fires on ordinary code plus tests plus docs plans and decided 65% of recorded Tier 2 runs | High |
| U-002 | V2 | The matcher is not reproducible: stopword set is never listed; the same 47 rows give 20 or 25 matches and density 0.5745 or 0.4681 depending on tokenizer | High |
| U-003 | V2 | The depth word must come from complexity, not from the plan's own depth: issue 915 is medium, was planned at `depth: quick`, and its Tier 2 found 4 blocking defects | High |
| U-004 | V2 | The issue pipeline's worker brief hard-codes `--depth standard` for every issue (`cli/issue_pipeline/templates/worker-brief.txt:28`), a second consumer of the depth word | High |
| U-005 | V1 | Names a smaller option E-lite: claim writes `R-1..R-n` items into the summary, reflect unchanged | Medium |
| U-006 | V1 | Hash and strict grammar make a reworded or hand-edited block fail loudly; invariant that every criterion is a verbatim substring of the hashed body | Medium |
| U-007 | V1 | Plan template rule `Covers: AC-k` so exact-ID matching is the main path for long criteria | Medium |
| U-008 | V1 | Lists reflect's size-like signals (`S_scope`, `S_domains`, `composite_score`) as a second scorer that overlaps the central system | Medium |
| U-009 | V3 | Design writes a file only with `--output`; the website issue forms (`.github/ISSUE_TEMPLATE/*.yml`) have no criteria field; a design plugin mirror exists | Medium |
| U-010 | V3 | Revision stop on a changed body, immutable per-hash artifacts, whole body kept locally | Low |
| U-011 | V2 | The recorded `fired_rule_number` for the issue 926 run (5) is not the first match (row 4 with `S_domains` 3) | Low |

## Shared Assumptions

| A-NNN | Assumption | Source agreement | Classification | Promoted |
|---|---|---|---|---|
| A-001 | The claim step can read the issue body at claim time with `gh issue view` | All three put extraction in claim | STATED | No |
| A-002 | Reflect can only see criteria that are inside its `--spec` document (workflow's `source.md` snapshot) | All three | STATED | No |
| A-003 | Heading names (Acceptance Criteria, Done when, Expected Behavior) cover about 94 to 96 percent of open issues | All three | STATED | No |
| A-004 | Plan generator output cites criteria IDs or restates their key words, so matching succeeds | V1 template rule, V3 task-line rule, V2 relies on reviewers | UNSTATED for V2 | Yes |
| A-005 | A new `scripts/` folder in the reflect skill is installed by `superclaude install` and runnable by agents from `~/.claude/skills/...` in other repositories | V1 and V2 add reflect scripts | UNSTATED (V2 marks UNVERIFIED) | Yes |
| A-006 | The issue body at claim time holds the real criteria (owner comments, story files and "Decided" blocks that change scope later are not in the body) | All three extract from the body only | UNSTATED | Yes |
| A-007 | Tier 1 for simple issues will come mostly from the depth pin (issue 898), so criteria mainly improve coverage quality | V1, V2 | STATED | No |
| A-008 | A minor version bump is acceptable when the new rows exist only for inputs that carry the block | V1, V3 | UNSTATED as a policy reading | Yes |
| A-009 | Option D is rejected | All three | STATED | No |

### Promoted shared assumptions (synthetic diff points)

| A-NNN | Assumption | Impact | Status |
|---|---|---|---|
| A-004 | Plans cite or restate criteria well enough for matching | Decides whether criteria coverage is meaningful or noise | Open |
| A-005 | Reflect `scripts/` ships and is callable from other repos | If false, claim, brainstorm and design callers fail outside this repo | Open |
| A-006 | Issue body equals the real criteria | If false, reflect checks the plan against stale criteria | Open |
| A-008 | Minor bump is the right reading of section 9.4 | Wrong reading means a major bump and consumer migration | Open |

## Summary
- Total structural differences: 3
- Total content differences: 15
- Total contradictions: 2
- Total unique contributions: 11
- Total shared assumptions surfaced: 9 (UNSTATED: 4, STATED: 5, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-003, C-004, C-014, X-001, U-001, U-002, U-003, U-004
- Debate denominator (S + C + X + promoted A): 3 + 15 + 2 + 4 = 24
