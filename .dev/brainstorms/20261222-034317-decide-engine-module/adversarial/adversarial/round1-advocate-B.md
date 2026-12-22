# Round 1 advocate statement: Variant B (refactorer persona)

## Position summary
Variant B is the lowest-debt route: one source of truth for the lens list and message, one enforcement point for strict mode, report-all-failures built on rows the default path already computes, and a manifest guard that validates the real recorded runs with the real code. I concede its flag name, its "never `.dev/issues/`" staging line and a few test-strength gaps.

## Steelman
### Variant A
Strongest case: A is the most evidence-disciplined. It refuses to call the 13 manifests "found" when no list names them, marks REQ-1041004 UNVERIFIED in the PR body, and adds a drift test (5.1c) so the next lens costs two edits plus one failing test. Its sha256 pin of `precheck.json` (5.3e) is the cheapest strong proof that default output is unchanged. Its commit 4 stages `.dev/issues/1041` and the brainstorm, which matches repo practice (`git ls-files .dev/issues` lists 4868 tracked files). It also correctly notes the issue's "no primary citation" drawback is wrong (`cluster.py:133-134`).
Critique: A never applied the exit-script filter (`scripts/reflect_shadow_exit.py:209-222`), so "which 13 is meant is not established" is a search gap. I globbed `.dev/reflect/*shadow*/panel/manifest.json`: 14 files, 13 `published` plus shadow02 `clustered`, the rule's output. A therefore leaves REQ-1041004 unverified by choice, with no real recorded run in any test.

### Variant C
Strongest case: C is the most rigorous about proof. Strict mode checks shape first and raises before any read; byte-level pins cover report and console output for every fixture; it lists the 13 paths and refuses a skipping test; it has an explicit blocked path ("No placeholder records, passing skips"); it maps REQ-1041001..006 to sections; and the story says "`check_citation_file` is the function to extend, not a second copy" (`.dev/iterations/iteration-4/stories/1041.md`), which C follows by putting `hard_fail` on both functions.
Critique: C pays for rigour with surface area and brittleness: two enforcement points, first-failure only, an exception with no row list, 13 raw-byte digests of records this PR cannot touch, and a commit 1 that is not guard-only.

## Strengths claimed
1. Single source for the lens list. B builds the refusal from `LENSES` (`findings_v2.py:39`; today's literal at `:109` is "lens must be spec, reflect-pre or reflect-post"). A's literal needs a drift test (5.1c) to police two copies; B deletes the second copy. Story line 27 says issue 1043 may turn the tuple into a registry; a built message survives that with one conflict hunk.
2. One enforcement point. `check_citation_file` (`findings.py:164-198`) returns `(flag, reason)` and has no citation number; only `check_finding_citations` (`:201-214`) has `i`. Raising there lets the error carry the number. C must rewrite the "Advisory, never raises" docstring at `:167` and re-wrap errors to add numbers.
3. All-failures is less code. The default function already walks every citation and builds rows (`:209-213`). Strict = build rows, then raise if any flag. C's stop-at-first needs an early exit and a "no later reads" test. Decide gets one report per finding, not fix-one-rerun loops.
4. Cache behaves identically. Rows first, raise once, so the shared `cache` ends as a default call leaves it (test T6). Early exit leaves a different cache per failure position.
5. Default path untouched. `verify_cmd.py:103` (sole caller, positional args) is not edited; T8 and T9 pin the keyword default and the 7/10/3-key output shape.
6. Manifest guard uses real data with the real code. The exit-script rule yields 13 shadow+published files (verified). G3 runs `mf.validate` and stage-name checks on them, requires `>= 13`, fails if the folder exists but is short. That tests what REQ-1041004 asks: do today's validators still accept recorded runs.
7. Honest labelling. T4 and T9 are marked CHAR (pass before); the 13-identity is marked INFERRED. Commit 1 is guard-only and green on untouched code, so it proves the baseline.
8. Three commits map 1:1 to the issue's two PRs, each revertable alone; PR body uses `Refs #1041` and carries the story's decided block.

## Weaknesses identified in the other variants
1. A: its 31-file `mf.validate` count covers all panel runs, not the shadow subset REQ-1041004 names; test 6c (no `findings` import in `manifest.py`) proves an import fact, not compatibility with recorded data.
2. A: the literal refusal text duplicates `LENSES`; 5.1c exists only because of that. The literal style (`findings_v2.py:109,115-117`) is a habit, not a requirement.
3. A: one sha256 constant for one fixture; the stdout line carries an absolute `written` path (`verify_cmd.py:140-144`), so any stdout pin needs a fixed output directory.
4. C: `CitationCheckError` carries only `flag` and `reason` and stops at the first failure, so Decide cannot report all unfounded citations of a finding in one pass.
5. C: `hard_fail` on `check_citation_file` too means two functions enforce, and the advisory contract at `findings.py:167` is rewritten, for the same behaviour.
6. C: raw-byte digests and 13 hard-coded paths of `.dev/reflect` records. The PR cannot change those bytes, so a digest test checks repository history, not the code under change; a validation result (B) checks the code. A later archive move fails it with no useful reason.
7. C: commit 1 carries the lens edit plus the guards, so no guard-only green commit exists to prove "captured before either production edit".
8. C: strict also checks the `citations` count (1-8), but `findings.py:156` already makes the block parser refuse that: duplicate validation (X-010).
9. C: no header or base commit, and absolute paths in every citation, so it is harder to re-verify.

## Concessions
- B's flag name `malformed` breaks the style of `missing-file`, `out-of-range`, `quote-not-found`; `malformed-citation` (A, C) is better.
- B's "never `.dev/issues/`" is wrong as a rule: `.dev/issues` is heavily tracked (4868 files) and `.dev/issues/1041/` is untracked, not ignored. A's separate `.dev/` records commit is better.
- B's T9 key-set check is weaker than A's sha256 or C's byte pins; it catches shape changes, not value changes.
- The story says `check_citation_file` is "the function to extend"; C follows that most literally. B reads it as "the shared checker module", an interpretation.
- G3's `pytest.skip` when `.dev/reflect` is absent can hide a vanished corpus. Also commit `9c9f8ebc6` touches no `manifest.json`, so a "records get trimmed" worry is weak.
- B has no parsed-block-to-cluster test; T1's `parse_block` covers parsing only.

## Shared assumptions
- A-001: ACCEPT. `cluster.py:133-134` does `PRIMARY_ROLES.get(lens, ())` then `cits[0]`; T4 pins it.
- A-002: QUALIFY. Holds only if Decide calls in process; cite the story's "only the switch remains" and recheck for a Decide call site before merge.
- A-003: QUALIFY. Valid if the PR body records the story's decided block (1041 builds both; 917 drops Tasks 1-2); otherwise duplicate work with `clayphi/issue-917`.
- A-004: QUALIFY. The plan may reconcile the list only if the PR body records it; `issue-summary.md:23` says it needs confirming.
- A-005: ACCEPT. `verify_cmd.py:94` catches `ValueError` only around `coverage_context`; no caller passes `hard_fail`.
- A-006: ACCEPT. Strict is opt-in; the command keeps quote misses advisory (`verify_cmd.py:115`).
- A-007: QUALIFY. Reproducible for `precheck.json` and `new_manifest`; stdout pins need a fixed output directory.
- A-008: QUALIFY. Needs one baseline run of `uv run pytest tests/review tests/cli/reflect -q` on the base before edits; nobody ran it.
- A-009: ACCEPT. Issue asked for two PRs; one PR with `Refs #1041` leaves closure to the owner.

## Per-point positions
| ID | Superior | Conf |
|---|---|---|
| S-001 | B (CHAR labels, "fails before because" column) | 60 |
| S-002 | combine: A's repo-relative paths | 55 |
| S-003 | combine: B's inline choice/reason plus C's REQ-to-section map | 65 |
| S-004 | B (branch, base commit, stance) | 55 |
| S-005 | B (names 1043, 1040, files out of scope) | 60 |
| C-001 | B | 65 |
| C-002 | B | 65 |
| C-003 | B | 60 |
| C-004 | B (rows plus count text) | 70 |
| C-005 | combine: B's row-collecting design with the flag name `malformed-citation` | 65 |
| C-006 | B (file first, summary line, exit 1 on `flagged > 0`) | 55 |
| C-007 | combine: B's exact 6-path check plus A's separate `.dev/` records list | 60 |
| C-008 | B | 60 |
| C-009 | combine: B's CHAR test plus C's parsed-block route | 60 |
| C-010 | B | 60 |
| C-011 | combine: A's sha256 pin plus B's key-set check | 65 |
| C-012 | combine: B's G2 literal keys plus A's `sha256_json(fresh())` constant | 60 |
| C-013 | B | 70 |
| C-014 | B | 60 |
| C-015 | combine: B's order of checks plus C's "observed, not inferred" wording | 55 |
| C-016 | B | 55 |
| X-001 | B (all failures) | 70 |
| X-002 | B (keep `check_citation_file` a classifier); story wording favours C | 60 |
| X-003 | B (and C) over A | 88 |
| X-004 | B (validate by rule, fail if short); skip only if folder absent | 62 |
| X-005 | combine: A/B for direct `annotate` calls plus C's parsed route | 65 |
| X-006 | B | 60 |
| X-007 | A or C (`malformed-citation`) | 75 |
| X-008 | B | 72 |
| X-009 | A (commit `.dev/issues` records separately) | 70 |
| X-010 | B and A (return `[]`; the block parser owns the count rule at `findings.py:156`) | 70 |
| A-001 | B | 80 |
| A-002 | B | 60 |
| A-003 | B (PR body decided block) | 70 |
| A-004 | B | 60 |
| A-005 | B (states the ValueError check) | 65 |
| A-006 | B | 65 |
| A-007 | combine: C's fixed output directory plus A's constant | 60 |
| A-008 | combine: add a baseline run before edits | 60 |
| A-009 | B | 70 |
