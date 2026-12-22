# Round 2 rebuttal: Variant B (refactorer lens: debt, simplification, minimal-risk path)

Facts re-read 2026-12-22 on base `7efa22639`. Paths are repo-relative. Criticisms come from round1-advocate-A.md and round1-advocate-C.md, round2-advocate-A.md and the Round 1 text of B.

## Responses to criticisms
1. **Default-output pin is key names only (T9); one fixture, a changed value would pass (A, C).** ACCEPTED. Drop T9's key-set check. Pin `precheck.json` bytes by sha256, captured on the base, for the `repo` fixture and for every other test that runs the command. Console line only with the expected `written` path filled from the test's own output folder (`verify_cmd.py:140-144`). Existing tests already check per-flag counts and repeat-run identity (`test_review_verify_citations.py:84-95,230-235`); the hash adds the value check they lack.
2. **Flag name `malformed` breaks the pattern (A, C, my R1).** ACCEPTED. Use `malformed-citation`.
3. **B's "never `.dev/issues/`" was retracted in R1 on the 4868 tracked files.** REBUTTED (my own retraction). Story step 9 reads "never anything under `.claude/` or `.dev/issues/`" (`.dev/iterations/iteration-4/stories/1041.md:49`). It is the owner's instruction for this worktree. Repo practice (4868 tracked files under `.dev/issues`, 0 under `.dev/issues/1041`) is a conflict to flag in the PR body, not a licence to stage. A's commit 4 is wrong; C's "identify task-package records" is right: `.dev/tasks` only.
4. **G3 `>= 13` glob hides a substituted record; `pytest.skip` hides a vanished corpus (A, C).** PARTIAL. Accept: list the 13 directory names literally (C's shadow03 to shadow15), fail if any is missing, run `mf.validate` and the 9-stage check on each. Rebut: no raw-byte digests (A withdrew that; the 14 shadow manifests were added once in `fc4b22402` and never modified, and the diff check already proves the PR touches no `.dev/reflect` file) and no unconditional "never skip": sdist ships `tests/` but not `.dev/` (`pyproject.toml` hatch sdist include list), and two existing tests skip when `.dev` data is absent (`tests/review/decide/eval/test_report.py:269-270`, `tests/review/test_reflect_cluster_pairs.py:505-507`). Skip only when `.dev/reflect` itself is absent.
5. **No parsed-block route to clustering (C).** ACCEPTED. Keep T4 as the direct CHAR pin and add one parametrized case that goes through `parse_block` first (fails before at parsing). Never fabricate a block.
6. **`check_citation_file` unchanged conflicts with the story (C).** PARTIAL. Story line 28 says "default flag-only, extending `check_citation_file`"; line 30 says it is "the function to extend, not a second copy"; line 23 says "the `hard_fail` switch on the existing shared check". These contrast extending with copying. A raise inside `check_citation_file` cannot name the citation number (`findings.py:164-198` has none; only `:209` has `i`). Keep one raise point; the PR body quotes lines 28 and 30 and gives that reason. C's reading is the literal one, so the risk is a reviewer objection, not a code defect.
7. **Strict list shape for a non-list or count outside 1-8 (C; A's fix).** PARTIAL, accepted in small form. `findings.py:209` does `finding.get("citations") or []`, so a string iterates per character and an int raises `TypeError`. My R1 "duplicate rule" objection stands for the count rule itself, so reuse the parser's message: when `citations` is present and not a list of 1-8, build one row `(0, None, "malformed-citation", <message from check_anchor_or_citations>)`; absent or null returns `[]`.
8. **Base green was assumed (A-008; A, C).** ACCEPTED. Record one `uv run pytest tests/review tests/cli/reflect -q` on the base before capturing any constant. My R1 claim that commit 1 "proves the baseline" holds only with that recorded run.
9. **"Under 150 lines" cap (C).** ACCEPTED. It was INFERRED from the issue's size estimate; keep it as an aim, not a rule.
10. **Literal refusal text is the module's style (A R1).** REBUTTED, and A accepted it: `findings_v2.py:124` already builds a refusal from data (`' or '.join(REFLECT_CATEGORIES[rcat])`).
11. **Two commits would be enough (C).** REBUTTED. Neither commit depends on the other, but only a guards-only first commit shows the guards green on untouched code; C's commit 1 also carries the decide edit.

## Updated assessment of A and C
- **Variant A, steelman:** the best layout (one table with a before-state column), the best default-output pin (base-captured hash), an honest UNVERIFIED path and a correction of the issue's "no primary citation" claim. After A's rebuttal it matches B on engine design, built text, staging and the 13. **Remaining weaknesses:** 6c (AST test that `manifest.py` imports no findings module) pins structure, not behaviour, and is redundant once 6b pins the default manifest value; 5.1c is redundant once the exact text is pinned; commit 4 staging `.dev/issues` contradicts story step 9 (A accepted); the `mf.validate` count over 31 files was never the REQ-1041004 set (A accepted).
- **Variant C, steelman:** the strongest tests: the parsed-block cluster test, the present-but-invalid list case, the breadth of the default-output pin, a blocked route with no placeholders, and a literal list of the 13. **Remaining weaknesses:** two raise points and a rewritten "Advisory, never raises" contract; first failure only, no citation number, no row list, so the caller needs one run per bad citation (C's advocate conceded this); raw-byte digests of 13 records the PR cannot touch; "never skip" fails from the sdist; commit 1 mixes the decide edit with the guards; no base commit named. C's controlled read failure is not needed: a not-readable case is a snapshot path whose read raises `OSError` (absent file or a directory), which works as root; I did not check whether the existing `NOFILE` fixture (`test_review_verify_citations.py:51`) is in the snapshot.
- **Net:** the three variants now agree on the engine edits. B is the base for the engine edits and commit order; A supplies the default-output hash; C supplies the 13 names, the parsed-block test and the list-shape guard.

## New evidence
- Story step 9 quoted at `.dev/iterations/iteration-4/stories/1041.md:49`; story line 23 says only "the `hard_fail` switch" remains; lines 28 and 30 quoted in response 6.
- `git log --name-status -- '.dev/reflect/*shadow*/panel/manifest.json'`: one commit, `fc4b22402` (2026-11-16), status A for all 14 shadow manifests (13 published plus shadow02 `clustered`); no later change.
- `git ls-files .dev/issues | wc -l` is 4868 and `git ls-files .dev/issues/1041 | wc -l` is 0; `git status` shows `.dev/issues/1041/` and the brainstorm folder untracked. Step 9 and repo practice conflict; the PR body should say which one was followed.
- `pyproject.toml` hatch sdist `include` lists `src/`, `plugins/`, `tests/`, README, LICENSE, pyproject; not `.dev/`.
- `findings.py:209` `finding.get("citations") or []` has no type check; `findings.py:156` holds the list-level count rule inside `check_anchor_or_citations`.
- `findings_v2.py:109` is the literal to replace; `:124` builds text from `REFLECT_CATEGORIES` (precedent for building from data).
- Not checked: I ran no tests and no manifest validation this round; the guard fixes above are proposals, not tried code.

## Final per-point positions
| id | superior | conf | changed |
|---|---|---|---|
| S-001 | B (CHAR labels, fails-before column) in one table | 55 | no |
| S-002 | A (repo-relative paths) | 60 | no |
| S-003 | combine: B inline choice/reason + C requirement-to-section map | 65 | no |
| S-004 | combine: A + B (base commit, branch) | 70 | yes |
| S-005 | combine: B out-of-scope list + A sync/mirror note | 65 | yes |
| C-001 | B (text built from `LENSES`, exact-text pin) | 70 | no |
| C-002 | B | 65 | no |
| C-003 | B (= A): `hard_fail` on `check_finding_citations` only | 70 | no |
| C-004 | B (= A): rows `(n, citation, flag, reason)`, one line per failure | 70 | no |
| C-005 | combine: A/C flag `malformed-citation`, row-collecting (B), list-level guard (C) | 75 | yes |
| C-006 | combine: A + B (record future option, do not build) | 60 | no |
| C-007 | B (6 paths + `.dev/tasks`, never `.dev/issues`) | 85 | yes |
| C-008 | combine: B T1-T3 + A `Decide` case + C wrong types | 70 | yes |
| C-009 | combine: B direct CHAR + C parsed-block case | 75 | no |
| C-010 | combine: B tests + C empty-file, last-line, invalid-list cases | 70 | yes |
| C-011 | combine: A base-captured hash + C breadth; console only with test-filled path; drop key-set | 80 | yes |
| C-012 | combine: B G2 literal 15 keys + A 6b hash; drop 6c | 70 | no |
| C-013 | combine: B rule + C literal 13 names; identity marked inferred | 85 | yes |
| C-014 | B (3 commits, guards first); no 150-line rule | 70 | no |
| C-015 | combine: base run first + B order + C observed results only | 75 | no |
| C-016 | combine: all three lists | 65 | yes |
| X-001 | B (= A): all failures, one raise | 80 | no |
| X-002 | B (one raise point) + PR body quotes story lines 28, 30 | 60 | no |
| X-003 | B + C over A | 92 | no |
| X-004 | combine: C fixed 13 names + B validation; skip only if `.dev/reflect` absent; no digests | 75 | yes |
| X-005 | combine: A/B direct pin + C parse-first case | 75 | no |
| X-006 | B | 70 | no |
| X-007 | A (= C): `malformed-citation` | 80 | no |
| X-008 | B (= A): guards-only commit 1 after a recorded base run | 80 | no |
| X-009 | B (story step 9) | 90 | yes |
| X-010 | combine: absent/null returns `[]`; present non-list or count outside 1-8 gives one row | 70 | yes |
| A-001 | ACCEPT | 92 | no |
| A-002 | QUALIFY: callable only, record future contract | 70 | no |
| A-003 | B (decided block in PR body) | 80 | no |
| A-004 | combine: plan states it before edits (C) + PR body (B) | 75 | yes |
| A-005 | ACCEPT | 85 | no |
| A-006 | ACCEPT | 80 | no |
| A-007 | combine: file pins from base; console path test-filled | 75 | no |
| A-008 | combine: observed base run before any constant | 85 | no |
| A-009 | ACCEPT | 85 | no |

## Preferred resolution
1. **Decide lens text:** append `"decide"` to `LENSES`; build the refusal from the tuple; one test pins the tuple and the exact text `lens must be spec, reflect-pre, reflect-post or decide`, plus `Decide` and wrong-type refusals. No `PRIMARY_ROLES` key, no `cluster.py` edit.
2. **Strict API location:** keyword-only `hard_fail=False` on `check_finding_citations` only; `check_citation_file` stays advisory; PR body quotes story lines 28 and 30 and says why.
3. **Exception payload:** `CitationCheckError(ValueError)` in `findings.py`, `failures` rows `(number, citation, flag, reason)` in citation order; one message line per failure; never index into a non-dict citation.
4. **First vs all failures:** all failures, rows built first, one raise, cache identical to a default call.
5. **Malformed flag name:** `malformed-citation`; a malformed member is a failure row and is never read; a present non-list or count outside 1-8 is one row numbered 0 using the parser's message; absent or null returns `[]`.
6. **CLI option:** none; `verify_cmd.py` unedited; record the future contract (write `precheck.json`, print summary, exit 1 when `flagged > 0`).
7. **Allowed files:** `findings_v2.py`, `findings.py` and the four test files; plan states the reconciliation before edits; PR body records it. Stage those plus `.dev/tasks`; never `.dev/issues/` or `.claude/`; flag the step-9 versus repo-practice conflict.
8. **Manifest guard and the 13:** literal 9-state tuple; literal 15 keys, `FROZEN_FIELDS` and base-captured `sha256_json` of the default manifest; the 13 shadow-published directories listed literally, each must pass `mf.validate` with the 9 stages; skip only if `.dev/reflect` is absent, fail if any listed one is missing; no raw-byte digests; no AST import test; identity with the spec's 13 marked INFERRED in the PR body.
9. **Commit slicing:** one run of `uv run pytest tests/review tests/cli/reflect -q` on the base, recorded; commit 1 guards and pins only (default-output hash, manifest guards); commit 2 decide lens with tests; commit 3 `hard_fail` with tests; one PR, `Refs #1041`, story's decided block in the body, no 150-line rule.

Not checked: tests were not run; nothing was edited except this file.
