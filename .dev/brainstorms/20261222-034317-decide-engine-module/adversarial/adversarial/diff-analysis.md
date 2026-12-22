# Diff Analysis: Requirements-spec Comparison (issue 1041, decide lens and opt-in hard-fail citation check)

## Metadata
- Generated: 2026-12-22
- Variants compared: 3 (Variant A, Variant B, Variant C; blind)
- Total differences found: 54 (including 9 shared assumptions)
- Categories: structural (5), content (16), contradictions (10), unique (14), shared assumptions (9)
- Code facts checked on base `7efa22639` in this worktree (findings.py, findings_v2.py, cluster.py, manifest.py, verify_cmd.py, reflect_shadow_exit.py, `.dev/reflect`).

## Structural Differences
All three use the same eight-section order (decide lens, strict mode, CLI option, allowed files, tests, manifest guard, slicing, edge cases) plus "Out of scope".

| # | Area | Variant A | Variant B | Variant C | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Test plan layout | One table, numbered 5.1a to 5.3e, column "Before the change"; manifest tests separate (6a-6c) | One table T1-T9 with "Fails before because"; guards G1-G3 separate | Bullets grouped by test file, "fails before" as prose; manifest tests under 5 and again in 6 | Low |
| S-002 | Evidence citation style | Short repo-relative `file:line`, plus one `.dev/` research-note path | `<pkg>` placeholder for `src/superclaude`, `file:line` | Full absolute worktree paths in every citation | Low |
| S-003 | Decision framing and traceability | Inline **Choice** / **Reason** bullets; mentions REQ-1041005 only | Inline **Choice** / **Reason**; mentions REQ-1041006 only | One **Choice**/**Reason** line plus a "Background" line per section; ties all of REQ-1041001..006 to sections in section 7 | Medium |
| S-004 | Header and reproducibility | States lens, re-read date and base commit `7efa22639` | States stance, branch and base `7efa22639` | No header metadata, no base commit named | Low |
| S-005 | Depth of "Out of scope" and extension notes | 2 bullets; adds an "Extension scaffold" subsection (section 1) and a sync/mirror note | 6 bullets naming 1043, 1040, `cluster.py`, `manifest.py` | 3 bullets; adds "Proposed signatures" and requirement-id mapping | Low |

## Content Differences
All three append `decide` as 4th entry of `LENSES` (`findings_v2.py:39`), add no `PRIMARY_ROLES` key, leave `cluster.py` and `verify_cmd.py` unedited, add no `--strict` option, and use `Refs #1041`.

| # | Topic | Variant A | Variant B | Variant C | Severity |
|---|-------|-----------|-----------|-----------|----------|
| C-001 | Refusal text (`findings_v2.py:109`) | Literal sentence `lens must be spec, reflect-pre, reflect-post or decide`; new drift test 5.1c checks it names every `LENSES` member | Built from the tuple: `"lens must be " + ", ".join(LENSES[:-1]) + " or " + LENSES[-1]`; one test pins exact text | Literal exact text; tests assert it for line and block kinds incl. wrong types | Medium |
| C-002 | Search for other copies of the 3 values | Regex over `src/ docs/ tests/ plugins/`; only `:39` and `:109`; notes `PRIMARY_ROLES` | Same result; adds `cluster.py:24-25` prose and `sc-reflect-protocol/refs/reviewer-spec.md:39` as non-lists | Reports same result but says "search again before implementation" | Low |
| C-003 | Where `hard_fail` is added | `check_finding_citations` only; `check_citation_file` untouched | Same as A | Both `check_citation_file` and `check_finding_citations` | Medium |
| C-004 | Exception payload and text | `CitationCheckError(ValueError)`; `failures` list of `(n, citation, flag, reason)`; lines `citation <n>: <flag> (<reason>)` | Same class and `failures` shape; text `<n> citation(s) failed the strict check: n:flag[:reason], ...` | Attributes `flag`, `reason` only; text exactly `{flag}: {reason}`; no row list | Medium |
| C-005 | Malformed citation in strict | Failure row, flag `malformed-citation`, reason = shape message | Failure row, flag `malformed`, reason = shape message | Raises flag `malformed-citation` before any read; also raises on non-list or 1-8 count violation of the `citations` field | Medium |
| C-006 | Future CLI contract (not built) | Records: write `precheck.json`, then exit 1 with a count when flagged | Records: write file, print summary, exit 1 when `flagged > 0` | None recorded; "no strict exit code or report-writing path" | Low |
| C-007 | Allowed-file reconciliation | `findings.py` fills the "one shared module" slot; drops `verify_cmd.py`; plan states it before edits; `.dev/` records listed separately | Adds `findings.py`, drops `verify_cmd.py` and the new-module slot; diff check allows 6 paths plus `.dev/tasks/`, "never `.dev/issues/`" | Same final 2 src + 4 test files; extra fixture additions need an explicitly listed source and destination | Medium |
| C-008 | Decide-lens tests | 5.1a-d: validate, unknown/`Decide` refused, names every lens, mismatch | T1-T3: validate, pinned tuple + exact text, mismatch | 3 tests: parametrized explicit/inherited/null kinds, unchanged-input check, wrong-type kinds, existing rules retained | Low |
| C-009 | Cluster test | 5.2 parametrized on `annotate`/`cluster_v2` directly; *pin*, passes before | T4 CHAR, adds two-finding shared-cluster case; passes before | Parses real decide blocks first; "fails before at parsing, not grouping" | Medium |
| C-010 | Strict-mode tests | 5 tests: each flag, all-failures order, malformed, clean == default, precheck hash | 5 tests: 6 params, all-failures + cache, clean, explicit False, output shape | 5 tests on both entry points: flags, malformed, cached failures, stop-at-first with no later reads, explicit False; empty-file/last-line cases | Medium |
| C-011 | Default-output pin (REQ-1041003) | sha256 of `precheck.json` for the `repo` fixture, captured on base | Key-set check only: 7 top-level keys, 10 row keys, 3 stdout keys | Frozen expected report and console bytes for every existing successful fixture, cards unchanged, one output file | High |
| C-012 | Stage tuple and default manifest pin | 6a literal 9-state tuple; 6b literal sorted keys + `sha256_json(fresh())` constant; 6c no `findings` import in `manifest.py` | G1 literal tuple; G2 literal 15 keys, schema, state, `FROZEN_FIELDS` | Literal tuple; saved bytes for fixed inputs incl. default invocation/history and an independently ordered completed run | Medium |
| C-013 | The "13 recorded manifests" | Not located; no test reads `.dev/reflect`; PR body gives `mf.validate` pass count over 31 and marks REQ-1041004 UNVERIFIED | Located by the exit-script rule (`scripts/reflect_shadow_exit.py:209-222`); test selects them by glob, needs `>= 13`, skips if `.dev/reflect` absent | Lists the 13 paths (shadow03-15), pins paths, raw-byte digests, validation results; never skips; if provenance fails, mark blocked | High |
| C-014 | Commit slicing | 4 commits: pins first, decide, hard_fail, `.dev/` records; each under 150 lines (aim) | 3 commits: pins first, decide, hard_fail; 150 marked INFERRED | 2 commits: (decide + cluster + all guards), (strict); explicitly refuses a 150-line cap | Medium |
| C-015 | Pre-push verification | Per-commit `uv run pytest tests/review -q`; PR body has hash and diff stat per change | `make sync-dev`, `verify-sync`, `lint`, one full pytest alone in background, keep summary lines | Same four commands, "observed results, not inferred passes"; says none were run in this read-only task | Low |
| C-016 | Edge-case emphasis | Future `PRIMARY_ROLES["decide"]` would change fingerprints; 917 may conflict on `:39`; issue's "no primary citation" drawback is wrong | 1043 registry rewrite: one conflict hunk; non-dict citations must not be indexed; symlink = outside-root | Controlled read failure instead of chmod (privileged users); cache not rolled back; no cross-call freshness guarantee | Low |

## Contradictions
| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact |
|---|-------------------|--------------------|--------------------|--------------------|--------|
| X-001 | Strict call reports first or all failures | "All failures, not the first: every citation is checked, then one raise" | "ALL failures not the first", `failures` in citation order | "raises on the first failing citation in input order ... Do not accumulate all failures" | High |
| X-002 | Does `check_citation_file` get `hard_fail`? | "keeps its signature and its 'Advisory, never raises' contract" | "is NOT changed: it stays a pure classifier"; only the per-finding function knows the citation number | Adds keyword-only `hard_fail` to "both `check_citation_file` ... and `check_finding_citations`". Code: docstring `findings.py:167` says "Advisory, never raises", so C must change it; the story (`.dev/iterations/iteration-4/stories/1041.md`) says "`check_citation_file` is the function to extend", which leans toward C | Medium |
| X-003 | Can the "13 recorded manifests" be identified? | "which 13 is meant is not established"; 31 tracked, 14 `-shadowNN`; marks REQ-1041004 UNVERIFIED | "exactly 13 files" by the exit-script rule: 13 shadow-published, 1 shadow-clustered, 17 panel | Lists 13 paths (shadow03 to 15), excludes shadow02 (`clustered`). Verified with `jq` on `.dev/reflect/*/panel/manifest.json`: 31 files, 13 `shadow`+`published`, 1 `shadow`+`clustered`, 17 `panel`+`published`. B and C are right on the count; A never applied the `reflect_shadow_exit.py:209-222` filter. Identity with the spec's original 13 is still inferred (no list on disk) | High |
| X-004 | Should a test read the recorded manifests? | "no test reads `.dev/reflect`" (true: `tests/review` hits are strings or temp dirs); those files are process records trimmed by commits like `9c9f8ebc6` | G3 selects by glob, needs `>= 13`, `pytest.skip` if `.dev/reflect` is absent | "Do not select a moving glob, assert only a count"; pins 13 paths and raw-byte digests; "never skip missing records" | High |
| X-005 | Does the cluster test fail before the change? | 5.2 is a *pin*: "clustering never validates the lens" (`cluster.py:133-134`) | T4 is CHAR: "passes before" | "Fails before at parsing, not grouping"; must parse real decide blocks, never fabricate one. Code: `annotate`/`cluster_v2` take records and never call `check_finding`, so A and B are right for a direct call; C is right for a parsed path | Medium |
| X-006 | Build the refusal text from `LENSES`? | "the module writes every refusal as a literal sentence ... keep that style" (true: `findings_v2.py:109,115-117`) | Join built from the tuple "removes the drift risk" | Literal "exactly" text, no builder | Low |
| X-007 | Strict flag name for a malformed citation | `malformed-citation` | `malformed` | `malformed-citation` | Medium |
| X-008 | Guards as proof of baseline | Commit 1 holds only pins, constants captured "on the base before any source edit" | Commit 1 (G1-G3, T9) is "green on untouched code, so it is the proof of the baseline" | Freeze output "before either production edit", yet commit 1 also carries the decide edit, so a guard-only green commit never exists | Medium |
| X-009 | Staging `.dev/issues` records | Commit 4 stages `.dev/issues/1041` and this brainstorm | Staged set is 6 paths plus `.dev/tasks/`, "never `.dev/issues/`" | "separately identify required task-package records". Code: `git status` shows both folders untracked and not ignored; CLAUDE.md only mandates `.dev/tasks` | Medium |
| X-010 | Strict on `citations: []` or a non-list | No citations returns `[]` in both modes | Anchor-only (no citations) returns `[]`, never raises | Present non-list or length outside 1-8 raises `malformed-citation`. Code: `findings.py:156` already makes the block parser refuse such a finding | Low |

## Unique Contributions
| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | A | Drift test 5.1c: refusal text must name every member of `LENSES`, so the next lens costs two edits and a failing test | Medium |
| U-002 | A | Test 6c: `manifest.py` imports neither `findings` nor `findings_v2`, proving the two edits cannot reach manifest output | Medium |
| U-003 | A | PR body records the `mf.validate` pass count over the 31 tracked manifests on base and branch tip and marks REQ-1041004 "UNVERIFIED as written" | Medium |
| U-004 | A | Corrects the issue's drawback ("fingerprint has no primary citation"): the first citation is used (`cluster.py:119-123,134`) | Low |
| U-005 | B | Derives the 13 manifests from the exit-script rule and states that all 13 pass `mf.validate` and have the 9 stage names (matches my `jq` count) | High |
| U-006 | B | Failure rows must not index into a non-dict citation; anchor-only strict returns `[]` with a pointer to `check_finding` for the anchor rule | Medium |
| U-007 | B | G2 pins the literal 15 keys of `new_manifest` (verified at `manifest.py:121-146`) plus `FROZEN_FIELDS` | Medium |
| U-008 | B | T8: explicit `hard_fail=False` returns the same flagged rows as the default, no raise | Low |
| U-009 | B | PR body carries the story's decided block and the allowed-file reconciliation; says the single-PR and inferred-13 questions are the owner's call | Medium |
| U-010 | C | Strict mode validates shape first and raises before any read; finding entry also checks the `citations` list shape and count | Medium |
| U-011 | C | Explicit blocked path: if provenance of the 13 cannot be recovered, do only the stage and default-output checks and list searched locations; no placeholders, no passing skips | High |
| U-012 | C | Byte-level pins for report and console output on every existing fixture, and an independently ordered completed manifest run | High |
| U-013 | C | Unreadable-file test uses a controlled read failure, not permission bits, so it works for privileged users | Medium |
| U-014 | C | Maps each of REQ-1041001..006 to a section and to the evidence that satisfies it | Medium |

## Shared Assumptions
| # | Assumption | Source Agreement | Impact | Status |
|---|------------|------------------|--------|--------|
| A-001 | An unknown lens falls back to the first citation, so `decide` needs no `PRIMARY_ROLES` key and no `cluster.py` edit. Verified: `cluster.py:133-134` does `PRIMARY_ROLES.get(lens, ())`, then `cits[0]`; `PRIMARY_ROLES` at `:67-71` | All three: no key, no `cluster.py` edit | Medium | STATED |
| A-002 | Decide will call the strict checker in process, which is why no `--strict` option is needed. Verified: the only production caller is `verify_cmd.py:103`; nothing under `cli/review/decide/` calls it yet. Only B cites the story; none shows a Decide call site | All three: no CLI option, `verify_cmd.py` unedited | Medium | UNSTATED [SHARED-ASSUMPTION] |
| A-003 | Issue 1041, not issue 917, builds both engine edits. The story (`.dev/iterations/iteration-4/stories/1041.md`) leaves this for its owner to "decide at the start and record in the pull request". Only B puts the decided block in the PR body; A notes a possible 917 conflict on `findings_v2.py:39` | All three build both edits in this branch | High | UNSTATED [SHARED-ASSUMPTION] |
| A-004 | The allowed-file list can be reconciled by the plan alone. Verified: `.dev/issues/1041/issue-summary.md:23` says shared-module changes "require confirming the issue's allowed-file scope"; all three record the change in the PR body and proceed without asking | All three: add `findings.py`, drop `verify_cmd.py` and the new-module slot | Medium | UNSTATED [SHARED-ASSUMPTION] |
| A-005 | A `ValueError` subclass is safe for existing callers. Verified: the only `except ValueError` in `verify_cmd.py:94` wraps `coverage_context`, and no caller passes `hard_fail`. Only B says so | All three: `CitationCheckError(ValueError)` | Low | UNSTATED [SHARED-ASSUMPTION] |
| A-006 | A strict call may stop on `quote-not-found` even though the command marks it advisory (`verify_cmd.py:115`), because strict is opt-in. Files are read with `errors="replace"` and quotes are whitespace-flattened (`findings.py:182,194-196`) | All three stop on every non-None flag and accept the quoting-quirk risk | Medium | STATED |
| A-007 | Outputs pinned from the base are reproducible. Verified: `new_manifest` has no clock or random value (`manifest.py:111-150`) and `precheck.json` uses `sort_keys` with relative paths; but the stdout line carries the absolute `written` path (`verify_cmd.py:140-144`), so C's console-byte pin needs a fixed output directory | All three pin default output from constants captured on the base | Medium | UNSTATED [SHARED-ASSUMPTION] |
| A-008 | The base is green for `uv run pytest tests/review tests/cli/reflect -q`, so a later failure is attributable to the edits. A and B ran only `mf.validate` over manifests; C ran nothing | All three plan the full run as acceptance only | Medium | UNSTATED [SHARED-ASSUMPTION] |
| A-009 | One pull request with `Refs #1041`, not `Fixes`, because the issue asked for two pull requests and some criterion stays unverified. The seed brief constraint states it | All three | Low | STATED |

## Summary
- Total structural differences: 5
- Total content differences: 16
- Total contradictions: 10
- Total unique contributions: 14
- Total shared assumptions: 9 (6 UNSTATED and promoted as [SHARED-ASSUMPTION], 3 STATED)
- Highest-severity items: X-001 (first vs all failures), X-003 and X-004 (the 13 manifests: located or not, glob or pinned digests, skip or fail), C-011 (strength of the default-output pin), C-013, A-003 (who builds the edits, 1041 or 917)
- Code facts settled: B and C are right that 13 published shadow manifests exist (31 total, 13 shadow-published, 1 shadow-clustered, 17 panel); A and B are right that a direct `annotate` call passes before the change, C is right that a parsed block fails before; A is right that the module writes refusals as literals.
- Not settled by code: whether the 13 found are the spec's original 13 (no list exists on disk), and which strict exception shape Decide needs.

## Taxonomy Tags

| ID | Level | ID | Level | ID | Level |
|----|-------|----|-------|----|-------|
| S-001 | L1 | C-001 | L1 | X-001 | L3 |
| S-002 | L1 | C-002 | L1 | X-002 | L2 |
| S-003 | L2 | C-003 | L2 | X-003 | L3 |
| S-004 | L1 | C-004 | L2 | X-004 | L3 |
| S-005 | L1 | C-005 | L3 | X-005 | L3 |
| A-001 | L2 | C-006 | L2 | X-006 | L1 |
| A-002 | L2 | C-007 | L2 | X-007 | L1 |
| A-003 | L2 | C-008 | L2 | X-008 | L3 |
| A-004 | L2 | C-009 | L2 | X-009 | L2 |
| A-005 | L2 | C-010 | L2 | X-010 | L3 |
| A-006 | L3 | C-011 | L3 | C-014 | L2 |
| A-007 | L3 | C-012 | L3 | C-015 | L2 |
| A-008 | L3 | C-013 | L3 | C-016 | L3 |
| A-009 | L1 | | | | |
