# Round 2 rebuttal: Variant A (architect lens: maintainability and extension scaffolding)

Facts re-read on base `7efa22639` on 2026-12-22. Paths are repo-relative. Criticisms are taken from round1-advocate-B.md (B) and round1-advocate-C.md (C).

## Responses to criticisms
1. **The 31-file `mf.validate` count is the wrong set; REQ-1041004 left unverified by choice (B weakness 1, B steelman, C weakness 2).** ACCEPTED. Rerun today with the exit-script rule (`scripts/reflect_shadow_exit.py:209-222`): 13 shadow-published manifests, all `mf.validate == []`, all with the 9 stage names. The 13 are found, so the PR must test them, not report a broader count.
2. **Test 6c only proves an import fact (B weakness 1).** PARTIAL. It is not compatibility evidence for recorded data and must not be cited for REQ-1041004. It stays as a cheap boundary test with repo precedent (`test_review_cluster.py:784-794`, an AST import check), because it shows why manifest output cannot change.
3. **The literal refusal text is a second copy; the literal style is habit (B weakness 2).** ACCEPTED. My round-1 claim that the module writes every refusal literally is false: `findings_v2.py:124` already builds a refusal from data (`' or '.join(REFLECT_CATEGORIES[rcat])`). B's builder has in-module precedent and survives the issue 1043 registry change (story line 27). Keep B's exact-text pin; drift test 5.1c becomes redundant.
4. **One sha256 for one fixture; stdout carries an absolute path (B weakness 3, C weakness 1).** PARTIAL. A already excluded stdout. Breadth is a fair hit: pin `precheck.json` for every existing successful fixture (C), and pin the console line with the expected `written` path filled from the test's own output folder (the C advocate's fix), never a constant.
5. **Malformed direct calls under-tested: empty list, non-list, too many (C weakness 3).** PARTIAL. Real gap: `findings.py:209` does `finding.get("citations") or []`, so a string iterates per character and an int raises `TypeError`, not `CitationCheckError`. Fix without a second rule: in strict mode, when `citations` is not `None`, call the existing `check_anchor_or_citations({"citations": cits})` (`findings.py:149-161`) and raise `malformed-citation` with its message. That reuses the parser's own count and shape rule, so my X-010 duplication objection is met.
6. **Keeping `check_citation_file` unchanged conflicts with the story (C weakness 4).** PARTIAL. Story line 28 says "default flag-only, extending `check_citation_file`"; line 30 says it "is the function to extend, not a second copy". Both contrast extending with copying (the RP-5 lift), and line 23 says "the `hard_fail` switch on the existing shared check". A raise inside `check_citation_file` cannot name the citation number (`findings.py:164-198` has none). Keep one raise point; the PR body must quote lines 28 and 30 and give this reason.
7. **A stages `.dev/issues` (C weakness 5).** ACCEPTED. Story step 9 (`stories/1041.md:49`): "never anything under `.claude/` or `.dev/issues/`". The B advocate wrongly retracted this in round 1 by counting 4868 tracked `.dev/issues` files; repo practice does not override the story's own step.
8. **A-008: the green base was assumed, not observed (C shared assumptions).** ACCEPTED. Record one `uv run pytest tests/review tests/cli/reflect -q` on the base before capturing any constant.

## Updated assessment of B and C
- **Variant B, steelman:** B is now the best base for the engine edits. Its built refusal text has in-module precedent (`findings_v2.py:124`), its staging rule is the story's literal step 9, its exit-script rule finds the 13, and its G3 skip-when-absent matches how this repo already guards tests that read `.dev/` (see New evidence). **Remaining weaknesses:** T9 checks key names only, so a changed value passes; flag `malformed` breaks the naming pattern; G3 with `>= 13` over a glob lets one original record be replaced by a new run unseen. The B advocate's retraction of "never `.dev/issues/`" should itself be reversed.
- **Variant C, steelman:** C's parsed-block cluster test, present-but-invalid list handling, controlled read failure and fixed 13-path list are the strongest test ideas in the set, and its blocked route is correct process. **Remaining weaknesses:** the C advocate concedes first-failure is a design choice that loses the citation number and the full repair list (seed-brief line 47 leaves it open); stopping before later reads leaves the shared cache different from a default call; two raise points; commit 1 mixes the decide edit with the guards. "Never skip missing records" conflicts with the sdist layout and with both existing `.dev/`-reading tests.
- **Withdrawn from round 1:** my "fragile raw-byte pins, records get trimmed" attack on C. The 13 files were added once and never modified (below), and `9c9f8ebc6` touched no manifest. Raw-byte digests are stable but redundant: the allowed-file diff check already proves the PR does not touch `.dev/reflect`. Validation results test the code; bytes test history.

## New evidence
- `git log --name-status -- '.dev/reflect/*shadow*/panel/manifest.json'`: one commit, `fc4b22402` (2026-11-16), status `A` for all 14 shadow manifests; no later modification. `git show --name-only 9c9f8ebc6`: 0 `manifest.json` files.
- Today's run with current code (`uv run --no-sync python -B`): 13 shadow-published manifests, 0 with `mf.validate` errors or a stage set other than `mf.STATES`. `jq` count over all 31: 17 panel published, 1 shadow clustered, 13 shadow published.
- `pyproject.toml:89-97`: the sdist ships `tests/` but not `.dev/`. A test that reads `.dev/reflect` and never skips fails in any run from the sdist.
- House precedent for `.dev/` data in tests: `tests/review/decide/eval/test_report.py:269-270` (`pytest.skip("the track-a folder is not in this checkout")`) and `tests/review/test_reflect_cluster_pairs.py:505-507` (`skipif(not ARTIFACT.is_file())`). Both skip when absent.
- `findings_v2.py:124` builds a refusal from `REFLECT_CATEGORIES`; the literal-only style claim is false.
- Story line 23: `decide` joins the tuple "with no primary citation role (clusters with an empty role tuple)", which confirms A-001 in the owner's own decided block.
- `findings.py:209` iterates `finding.get("citations") or []` with no type check, so strict mode needs an explicit list-shape step (response 5).

## Final per-point positions
| id | superior variant | conf | changed |
|---|---|---|---|
| S-001 | A (one table, before-state column) + B's CHAR label | 55 | yes |
| S-002 | A (repo-relative paths) | 60 | no |
| S-003 | C (requirement-to-section map) | 70 | no |
| S-004 | combine: A + B (base commit, branch) | 70 | no |
| S-005 | combine: B's out-of-scope list + A's sync/mirror note | 65 | yes |
| C-001 | B (text built from `LENSES`, exact-text pin) | 70 | yes |
| C-002 | B | 65 | no |
| C-003 | A (= B): `hard_fail` on `check_finding_citations` only | 60 | no |
| C-004 | A (= B): `failures` rows `(n, citation, flag, reason)` | 70 | no |
| C-005 | combine: A's `malformed-citation` row, no read before shape + C's list-shape via `check_anchor_or_citations` | 75 | yes |
| C-006 | combine: A + B (record the future option, do not build) | 60 | no |
| C-007 | B (6 paths + `.dev/tasks`, never `.dev/issues`) | 85 | yes |
| C-008 | combine: B's T2 tuple and exact text + A's `Decide` case + C's wrong types | 70 | yes |
| C-009 | combine: A/B direct pin + C's parsed-block route | 75 | no |
| C-010 | combine: A/B all-failure tests + C's empty-file, last-line, controlled-read, invalid-list cases | 75 | no |
| C-011 | combine: C's breadth (every fixture) + A's base-captured file hash + console with test-filled path | 80 | yes |
| C-012 | combine: A's 6a and 6b + B's literal 15 keys and `FROZEN_FIELDS`; 6c kept, not cited for REQ-1041004 | 75 | no |
| C-013 | combine: B's exit-script rule + C's fixed 13 paths; identity marked inferred | 85 | no |
| C-014 | B (3 commits: guards-only, decide, hard_fail) + `.dev/tasks` package staged | 70 | yes |
| C-015 | combine: base run first (A-008) + B's order + C's observed results only | 75 | no |
| C-016 | combine: all three lists | 65 | no |
| X-001 | A (= B): all failures, one raise | 80 | no |
| X-002 | combine: A's one raise point + PR body quoting story lines 28 and 30 | 60 | no |
| X-003 | combine: B's rule + C's 13 paths | 92 | no |
| X-004 | combine: C's fixed 13 paths, validation + stage set (B), skip only if `.dev/reflect` absent, fail if any of 13 missing | 75 | no |
| X-005 | combine: A/B direct pin + C's parse-first test | 75 | no |
| X-006 | B (built from tuple, precedent `findings_v2.py:124`) | 70 | yes |
| X-007 | A (= C): `malformed-citation` | 75 | no |
| X-008 | A (= B): guards-only first commit on the base | 80 | no |
| X-009 | B (story step 9) | 90 | no |
| X-010 | combine: absent/null returns `[]`; present invalid list raises via reused `check_anchor_or_citations` | 70 | yes |
| A-001 | ACCEPT (story line 23 confirms) | 92 | no |
| A-002 | QUALIFY: record future `--strict` contract, no Decide caller yet | 70 | no |
| A-003 | B (decided block in PR body) | 80 | no |
| A-004 | combine: C (plan authorizes before edits) + B (PR body records it) | 75 | yes |
| A-005 | ACCEPT | 85 | no |
| A-006 | ACCEPT | 80 | no |
| A-007 | QUALIFY: file pins captured on base; console only with test-filled path | 75 | no |
| A-008 | C: not observed; record a base run before constants | 85 | yes |
| A-009 | ACCEPT | 85 | no |

## Preferred resolution
1. **Decide lens text:** append `"decide"` to `LENSES`; build the refusal from the tuple (B); one test pins the tuple and the exact text `lens must be spec, reflect-pre, reflect-post or decide`, plus `Decide` and wrong-type refusals.
2. **Strict API location:** keyword-only `hard_fail=False` on `check_finding_citations` only; `check_citation_file` stays advisory; PR body quotes story lines 28 and 30 and says why (only the per-finding function knows the citation number).
3. **Exception payload:** `CitationCheckError(ValueError)` in `findings.py` with `failures` rows `(number, citation, flag, reason)`; message one line per failure; never index into a non-dict citation (B).
4. **First vs all failures:** all failures, one raise after every row is built, so the cache matches a default call.
5. **Malformed flag name:** `malformed-citation`; a malformed member becomes a failure row and is never read; a present non-list, empty or over-8 list raises the same flag with the message of the reused `check_anchor_or_citations`; absent or null returns `[]`.
6. **CLI option:** none; `verify_cmd.py` unedited; record the future contract (write `precheck.json`, then exit 1 when `flagged > 0`).
7. **Allowed files:** `findings_v2.py`, `findings.py` and the four test files, authorized in the plan before edits and recorded in the PR body; stage those plus `.dev/tasks`, never `.dev/issues/` or `.claude/`.
8. **Manifest guard and the 13:** literal stage tuple; literal 15 keys, `FROZEN_FIELDS` and base-captured `sha256_json` of the default manifest; the 13 shadow-published paths listed literally (C), each must pass `mf.validate` with the 9 stages; skip only when `.dev/reflect` is absent, fail when any listed path is missing; identity with the spec's 13 marked inferred in the PR body; no raw-byte digests.
9. **Commit slicing:** commit 1 guards and pins only, captured after a recorded green base run; commit 2 decide lens with its tests; commit 3 `hard_fail` with its tests; one PR, `Refs #1041`, story's decided block in the body, no 150-line cap claimed as a rule.

Not checked: I did not run the base test suite or any new test; the console-pin and list-shape fixes are proposals, not tried code.
