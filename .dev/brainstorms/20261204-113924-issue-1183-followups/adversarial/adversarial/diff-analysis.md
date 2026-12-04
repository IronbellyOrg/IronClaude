# Diff Analysis: spec Comparison (issue 1183 follow-ups)

## Metadata

- Generated: 2026-12-04T11:58:00Z
- Variants compared: 3 (blind labels A, B, C; files `blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`; the unblinded originals stay in this folder and the label-to-agent map is held only in `return-contract.yaml`)
- Source: `.dev/brainstorms/20261204-113924-issue-1183-followups/seed-brief.md` (all three answer its open questions for the seven items of issue 1183)
- Size: A 300 lines, 18 requirements (FR-001 to FR-018); B 237 lines, 16 requirements (FR-001 to FR-016); C 252 lines, 14 requirements (FR-001 to FR-014)
- Total differences found: structural (5), content (14), contradictions (6), unique (11), shared assumptions (4)
- Categories: structural (5), content (14), contradictions (6), unique (11), shared assumptions (4)
- Facts checked against the working tree while writing this file (so the debate starts from verified ground): `_headline` is called by `estimate_lookup.py:1552` and by `.dev/estimation/tools/launch_before_after.py:132` (a caller outside the skill); the lookup reads only `idle_thresholds_s` from the table header policies (`estimate_lookup.py:930-933`, `:1414`); the early return for an unusable estimate sits at `estimate_lookup.py:1544-1548`, before `_headline`; `_show` (`:765-769`) is the two-decimal half-up formatter used by the basis line; `docs/designs/issue-watcher-status-pipelines.md:77` holds the sentence "No code judges it" and three test files read that design file (`tests/issue_pipeline/test_brief.py:380-384`, `tests/skills/test_worker_contract.py:4851`, `tests/skills/test_issue_protocol.py:2941`, `:2987`), none of which pins that sentence by grep; `.dev/brainstorms/20261128-211731-claim-estimate-evidence/design-spec.md:77-83` shows the header with `primary_idle_s`, `clock_end` and `range_quantiles` and says every null or empty value there "is a value Clay sets".

## Structural Differences

| # | Area | Variant A | Variant B | Variant C | Severity |
|---|---|---|---|---|---|
| S-001 | Size and identifier scheme | 18 FR, 9 non-goals (NG-1..9), 31 test IDs (T-01..T-31), 7 risks (R-1..7), 6 questions (Q-1..6) | 16 FR, 6 test IDs (T-01..T-06) plus unnumbered test bullets, 6 risks (R1..R6), 6 questions (Q1..Q6) | 14 FR, no test IDs, 12 risk rows, 7 questions | Low |
| S-002 | Layout of Decisions | grouped under one sub-heading per item; each FR has WHERE, WHAT, rationale and a check | one flat paragraph per FR, item named in brackets | one numbered paragraph per FR with an evidence sentence | Low |
| S-003 | Layout of Tests | tables per item; every row names the file, the test and "assertion that fails on regression"; IDs map to the Files touched table | bullets per item; named tests with the reason each fails; no table | prose by concern (routing, consumer, header, rounding, record, rebuild, docs); tests are not enumerable or numbered | Medium (traceability from requirement to test is checkable in A and B, not in C) |
| S-004 | Exact replacement wording for edited docs (item 2) | six numbered edits with the new sentence quoted in full, plus a table of existing tests with before and after | five edits quoted in full | files and sections named, wording described in prose (for example "replace the ownership paragraph") | Medium |
| S-005 | Files-touched presentation | tables by source, tests and evidence, with the FR and test IDs per file, a "not touched" list and a diff-size estimate | numbered list with the FR per file, a "not staged" and a "not touched" list | 20 numbered files with absolute paths, plus 3 checked-only files | Low |

## Content Differences

| # | Topic | Variant A approach | Variant B approach | Variant C approach | Severity |
|---|---|---|---|---|---|
| C-001 | Item 2: where the derivation lives | new pure function `_raise_route(text, written_complexity)` called from `_apply` right after `_headline`, before `_finish`; `_headline` untouched | rewrite inside `_headline`, right after the `Complexity:` line is written, plus one regex constant | one helper local to the script, called from `_apply` after `_headline` (normal path) and before `_finish` (failure path); "route normalisation" | Medium |
| C-002 | Item 2: which cases rewrite the route | only `complex` written by this call and route word `design`; every other case unchanged (a `brainstorm`, an unreadable word, no token, two lines) | `complex` written by this call and first word not `brainstorm` (so an unreadable word also becomes `brainstorm`); zero or two lines unchanged | `complex`, unreadable complexity, missing or invalid route token all give `brainstorm`; a missing line is inserted; two route lines are refused | High |
| C-003 | Item 2: estimate job fails (failure rule f) | no change; rule f stays true; the residual gap is open question Q-2 | no change; rule f stays true | route is normalised from the surviving summary complexity even when the job fails; rule f is narrowed | High |
| C-004 | Item 2: text of the rewritten line | `brainstorm — raised by the estimate: Complexity is complex, and every Complex issue goes to brainstorm; the accuracy worker wrote design: <reason>` | `brainstorm — set by the estimate: ... (the worker wrote: <old value>)` | deterministic explanation replaces the reason, then `; prior worker route text: <old value>` | Low |
| C-005 | Item 2: new output of `apply` | new top-level key `spec_route` (`{"changed", "from", "to"}` or a cause), added to `RESULT_KEYS` tests | none; `headline` dict unchanged | none (says the shadow record needs no new field) | Medium |
| C-006 | Item 2: which files change | `refs/estimate.md` (3 places), `refs/claim.md:64`, `SKILL.md:104`, lookup docstring; templates and the launch prompt untouched on purpose | the same plus `docs/designs/issue-watcher-status-pipelines.md:77`; templates untouched | `refs/estimate.md`, `refs/claim.md` (Step 4b and rule f), `templates/issue-summary.md`, `templates/launch-prompt.md` (spec block), `estimator-status.md`, plus an `issue_orca_worktree` test | Medium |
| C-007 | Item 3: what the header holds | drop `primary_idle_s` and `clock_end`; rename `range_quantiles` to `stored_quantiles` (header "never holds an owner value") | fill the three keys from the `estimate_constants` block at build time (900, merge, [p25, p75]) | fill the three from the block, preserving an explicit null | High |
| C-008 | Item 3: how the build reads the block | not applicable (keys removed) | split the block-finder out of `definitions_hash` into one private helper used by both | read the definitions once, hash the same bytes; refuse a missing, malformed or invalid block and leave an existing output unchanged | Medium |
| C-009 | Item 3: regenerating `estimate-table.json` | full command with snapshot `941292874988`, source commit `bc5a7a4...`, adopted arm; `families` must be byte-equal | the same command and the same acceptance check (`jq -S .families` equal) | "regenerate from the same adopted snapshot", no command; allows the source-commit provenance to differ; compares parsed families | Medium |
| C-010 | Item 5: where the explanation goes and whether figures are in it | two sentences in `refs/estimate.md` Phases; no figure written in the ref (figures would go stale) | one paragraph at the end of Phases; no figures | explanation under Summary lines plus `estimator-status.md`; names n=3 (6.74) and n=5 (5.08) | Medium |
| C-011 | Item 6: size of the disposition | decision section in the evidence file; optional (owner) change of the `RebuildError` message to name the differing inputs | decision section in the evidence file only; nothing in `refs/estimate.md` | paragraph in `refs/estimate.md`, disposition in the evidence file, and a new refusal test with a changed local survey (rescan off and on) | Medium |
| C-012 | Item 1: how the comment text reaches the coordinator | copied into the pull request description under a fixed heading, and held in the merged design file | written to `.dev/issues/1183/issue-721-comment.md` (never staged) and named in the result | carried in the worker's final handoff | Low |
| C-013 | Item 7b: the `overhead is None` assertion | one line in the shipped-table test: `(record["overhead"] is None) == record["thin"]` | new test with two cases (thin class; invalid validated file) | extend the shipped-table test and add a hermetic thin-class fixture | Low |
| C-014 | Item 7d and 7e: wording and verification | band command: save as `band.py` in a scratch folder; path fix points to `tasks/done/...` and both copies are changed (existence checked) | band command: save as `/tmp/band_simple_medium.py`; same `done` path fix in both copies (existence checked) | band command: inline standard input with a quoted here-document; path fix "points to the archived package's existing script", exact path not given, to be verified by the implementer | Low |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact |
|---|---|---|---|---|---|
| X-001 | Should the table header hold the owner values? | No. The header "never holds an owner value" because the owner edits the block with no rebuild and a copy goes stale (A FR-007). | Yes. Fill them at build time; design section 3.2 and the plan field list name them as header fields; a header-match test keeps them honest (B FR-006, Q3). | Yes. Fill them at build time and regenerate; later edits need regeneration for the header (C FR-006). | High: decides the item 3 fix, the header schema, `POLICY_FIELDS` and the shipped file. Evidence for B and C: `design-spec.md:77-83`. Evidence for A: `refs/estimate.md:71`, `definitions_hash` ignores the block. |
| X-002 | Does the route get repaired when the estimate job fails? | No. Failure rule f ("leaves `spec-route:` alone", `refs/claim.md:82`) stays true. | No. Same; the failure row is byte-equal. | Yes. Repair from the surviving complexity; "deliberately narrows" rule f. | High: changes `_apply`'s early-failure path, rule f text and the failure tests. |
| X-003 | What happens to a route word that is not `design` or `brainstorm` (or a missing line) | Left alone, with a cause in `spec_route` (the launch prompt already sends it to brainstorm). | With `complex`: rewritten to `brainstorm`. With zero lines: left alone. | Rewritten to `brainstorm`; a missing line is inserted; two lines are refused. | Medium: different byte results for the same input; different tests. |
| X-004 | Must `templates/launch-prompt.md` and `templates/issue-summary.md` change? | No: they "read the line" and stay correct. | No: unchanged on purpose. | Yes: the spec block's "followed by `/sc:design` for an issue of high complexity or scope" is ambiguous, and the summary template's reason should name the initial worker judgment. | Medium: two installed templates and a rendering test (`launch-prompt.md:59`). |
| X-005 | What belongs in the installed `refs/estimate.md` | Definitions and the route rule; no figures (they go stale). | Not the rebuild: "a repository-specific dataset event does not belong in an installed definitions file". | A rebuild disposition paragraph and the figures (n=3 6.74, n=5 5.08) | Medium: every claim loads this file, and every edit changes the definitions hash (forcing a table regeneration). |
| X-006 | Source commit of the regenerated table | Keep `bc5a7a4...` so no basis line changes; whether that matches the convention is unverified (Q-6). | Keep `bc5a7a4...`; every `Estimate basis:` line stays byte-equal. | The "actual source-commit provenance" may differ. | Medium: a changed short hash changes the text of every claim's basis line. |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | A | `spec_route` output key: a machine-readable record that a route was raised (no prose parsing for a coordinator check) | Medium |
| U-002 | A | Names the residual gap openly (Q-2): a worker that wrote `complex` with `design` and a failed estimate job keeps the pair | High |
| U-003 | A | Nine explicit non-goals (no shadow-record schema change, no floor change, no downgrade, no GitHub write, and so on) | Medium |
| U-004 | A | Owner-optional change of the `RebuildError` message to list the differing inputs (names only the public manifest's keys) | Low |
| U-005 | A | Notes the raise happens in Step 4b, before the Wave 8 sha256 of `issue-summary.md` is taken, so the coordinator's hash check sees the raised file | Medium |
| U-006 | B | Finds a stale sentence nobody else found: `docs/designs/issue-watcher-status-pipelines.md:77` says "No code judges it" about the route | High |
| U-007 | B | Splits the constants-block finder out of `definitions_hash` and reuses it, so the header and the hash cannot read different text | Medium |
| U-008 | B | A test that compares the shipped header policies with the shipped constants and runs without the snapshot | Medium |
| U-009 | C | Inserts a missing route line and refuses a summary with two route lines before writing | Medium |
| U-010 | C | Consumer-level tests: apply output into the brief builder (with a hostile reason string that must not reach the brief), and the rendered spec-stage prompt at two levels | Medium |
| U-011 | C | A rebuild refusal test with a changed local survey, rescan off and on, checking no pending folder remains | Medium |

## Shared Assumptions

All three variants agree on: raise a `design` route to `brainstorm` when the estimate says `complex`; never lower a `brainstorm` route; round only the class-p50 headline with `_show`; document item 5 and leave the headline grammar alone; leave item 6 refused and record a decision; regenerate `estimate-table.json` after any `refs/estimate.md` edit; the coordinator, not the worker, posts the issue 721 comment; fix the five minor notes as text and one test. Preconditions of that agreement:

| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | The table regeneration command, its flags and the snapshot folder `.dev/estimation/dataset/941292874988` exist and work in the implementer's worktree as written (A and B quote one command; C gives none) | "regenerate `estimate-table.json` after any `refs/estimate.md` edit" | High: if the command or snapshot is wrong, every claim falls back to the worker total (`no table: definitions changed since table`) | UNSTATED, promoted |
| A-002 | No other test or document pins the sentences that the variants rewrite (the "stays as the worker wrote it" wording, the watcher design doc, `SKILL.md`, the launch prompt); the variants list the tests they know of | "update the existing tests and docs for item 2" | Medium: an unlisted pin turns a green plan red at implementation time | UNSTATED, promoted |
| A-003 | No consumer other than the ones named reads, hashes or compares the summary after Step 4b or the whole output of `apply` (coordinator handoff hash, closeout, watcher, `launch_before_after.py`) | "the lookup script is the single place that rewrites the line" | Medium | UNSTATED, promoted |
| A-004 | "Every Complex issue goes to brainstorm" still describes the right rule now that "complex" is the structural word (two or more subsystems, or a security or migration flag) and no longer the worker's hours rubric | "raise `design` to `brainstorm` on `complex`" | Medium: the rule was written for the hours rubric; nobody re-examined it for the structural word | UNSTATED, promoted |

Documented, not promoted (STATED in at least one variant): rounding the class p50 to two decimals can move a value in (16, 16.005) onto `16` (A R-3, B R3, C risk row); the headline grammar is fixed and parsed (`refs/estimate.md:44`); a brainstorm route is the safe superset of design because `/sc:design` follows it.

## Summary

- Total structural differences: 5
- Total content differences: 14
- Total contradictions: 6
- Total unique contributions: 11
- Total shared assumptions surfaced: 4 (UNSTATED: 4, STATED: 3 documented and not promoted, CONTRADICTED: 0)
- Total diff points for convergence: 29 (S 5 + C 14 + X 6 + A 4)
- Highest-severity items: C-002, C-003, C-007, X-001, X-002, U-002, U-006, A-001
