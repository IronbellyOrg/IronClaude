<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant B -->
<!-- Merge date: 2026-12-22T04:37:00Z -->

# Requirements spec: decide lens and opt-in hard-fail citation check (issue 1041)

<!-- Source: Base (original, modified) — `<pkg>` replaced by repo-relative paths per Change #7; Decide defined per Change #18 -->
Stance: smallest diff that closes REQ-1041001..006 (the six acceptance criteria quoted in `.dev/issues/1041/issue-summary.md:70-75`). Every code fact below was read in this checkout (branch `ironbelly/issue-1041`, base `origin/integration` at `7efa22639`). Change set: 2 source files (`src/superclaude/cli/review/findings_v2.py`, `src/superclaude/cli/review/findings.py`), 4 test files under `tests/review/`. No new module, no CLI change, no file moved.

<!-- Source: Base (original, modified) — terms gathered for first use per Change #18 (CLR-4 repair) -->
**Terms used below.**
- **Decide**: the review-engine module under `src/superclaude/cli/review/decide/` that prepares owner decisions; this issue only lets its findings pass the shared checks, it adds no Decide feature.
- **findings-v2 line**: one JSON finding inside a card's `findings-v2` fenced block, validated by `check_finding` (`findings_v2.py:58`) and parsed by `parse_block` (`findings_v2.py:179`).
- **lens**: the finding kind of a line or a whole block (`spec`, `reflect-pre`, `reflect-post`, and after this change `decide`).
- **citation**: one `{role, path, line_start, line_end, quote?}` object inside a finding's `citations` list; its shape is checked by `check_citation_shape` (`findings.py:123`).
- **snapshot**: the set of repo-relative path strings a run may read; **root**: the repository folder those paths are joined to; **cache**: a dict, shared across findings, that keeps each path's read result.
- **row**: one `(number, citation, flag, reason)` tuple returned by `check_finding_citations`; number counts from 1 (0 is reserved for the citation list itself in strict mode, section 2); flag `None` means the citation checked out.
- **strict call**: a call with `hard_fail=True`; **default call**: a call without it, or with `hard_fail=False`.
- **CHAR test**: a characterization test that passes before and after the change and fails only if later work changes behaviour; it is never claimed to fail before.
- **base-captured constant**: an expected value (a sha256 digest) computed once on the untouched base and written into a test as a literal; it is never regenerated from changed code.
- **PR**: pull request on the fork `IronbellyOrg/IronClaude`.

## 1. Accept `decide` in findings_v2

<!-- Source: Base (original, modified) — paths made repo-relative per Change #7; "1a" label removed per Change #17 -->
- **Choice.** Append `"decide"` as the 4th entry: `LENSES = ("spec", "reflect-pre", "reflect-post", "decide")` (`src/superclaude/cli/review/findings_v2.py:39`). Reason: append-only keeps the meaning and order of the three existing values; the story's decided block says `decide` is a plain tuple entry (`.dev/iterations/iteration-4/stories/1041.md:27`).
- **Refusal text (accepted lens rule).** The literal at `findings_v2.py:109` ("lens must be spec, reflect-pre or reflect-post") is built from the tuple instead: `"lens must be " + ", ".join(LENSES[:-1]) + " or " + LENSES[-1]`. The exact refusal text after the change is `lens must be spec, reflect-pre, reflect-post or decide`. Reason: the tuple and the message were two hand-kept copies of one list; one source removes the drift risk and the issue 1043 registry change keeps working. A test pins the exact text (T2).
- **Searched for other lists of the three values.** Source: only `findings_v2.py:39` and `:109`. `src/superclaude/cli/review/cluster.py:67-71` (`PRIMARY_ROLES`, the map from lens to the citation roles preferred for grouping) is keyed by lens: it gets NO `decide` key (see Unchanged rules below). `cluster.py:24-25` is prose and stays true. `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md:39` only tells reviewers to write `"reflect-pre"`; it lists nothing. Tests: `tests/review/test_review_findings_v2.py:397` (table row, good `spec`, bad `post`) and `:408-410` (`"lens must be"` substring) stay green. No test pins the tuple today (grep of `tests/` found none): this change adds the pin.
- **Unchanged rules.** Unknown lens refused (`findings_v2.py:108`); line-vs-block mismatch refused first with the "differs" text (`:104-106`); `deviation_class` required only for `reflect-post` (`:111-113`), so a `decide` line needs none. Matching is exact through `_one_of` (`src/superclaude/cli/review/findings.py:115-116`, `isinstance(value, str) and value in allowed`), so `"Decide"` and non-string values are refused with the same text. `cluster.py:133-134` already does `PRIMARY_ROLES.get(lens, ())` then falls back to the first citation, so `decide` groups with no production edit in `cluster.py`.

## 2. Strict mode of the shared checker

File: `src/superclaude/cli/review/findings.py`.

<!-- Source: Base (original, modified) — story-wording sentence appended per Change #15 -->
- **API.** `check_finding_citations(finding, snapshot, root, cache, *, hard_fail: bool = False)` (today `findings.py:201-214`). The switch is keyword-only with default `False`, and it is added to `check_finding_citations` only. The one production call, `src/superclaude/cli/review/verify_cmd.py:103` (4 positional arguments), is untouched. `check_citation_file` (`findings.py:164-198`) is NOT changed: it stays a pure classifier, its docstring "Advisory, never raises" (`findings.py:167`) is not edited (section 8 records the one input, a NUL byte in a path, for which it is already false), and there is exactly one place that enforces. Reason: only the per-finding function knows the citation number a caller needs in a failure report.
- **Story wording.** The story's words name `check_citation_file` ("default flag-only, extending `check_citation_file`", `.dev/iterations/iteration-4/stories/1041.md:28`; "`check_citation_file` is the function to extend, not a second copy", line 30). The switch sits on `check_finding_citations` because only that function knows the citation number, and `check_citation_file` is still the one place that holds the path and quote rules, so nothing is copied. The PR body quotes both lines and this sentence and lists the wording difference as an open review point (section 10).

<!-- Source: Base (original, modified) — message format replaced per Change #12 (from Variant A, Section 2) -->
- **Exception.** New `class CitationCheckError(ValueError)` in `findings.py` (no new module). Attribute `failures: list[tuple[int, Any, str, str | None]]`, the same shape as the returned rows (number, citation as given, flag, reason), in citation order, ALL failures, not the first. `str(err)` is a first line `<k> citation(s) failed the strict check` followed by one line per row, `citation <n>: <flag> (<reason>)`; row 0 prints `citation list: malformed-citation (<reason>)`. The text is built from the number, flag and reason only; it never indexes into a citation, which may be a non-dict or `None`. Reason: a Decide caller reports every unfounded citation in one pass.

<!-- Source: Base (original) -->
- **Order of work.** Compute every row first (the cache fills exactly as in the default call), then raise once if `hard_fail` is true and any failure exists. A strict call that finds no failure returns the same list the default call returns.

<!-- Source: Base (original, modified) — flag renamed per Change #11 -->
- **What stops a strict call.** Any non-`None` flag: `missing-file` (all three reasons `not-in-snapshot`, `outside-root`, `not-readable`, set at `findings.py:173,188,190`), `out-of-range` (`:192`) and `quote-not-found` (`:197`). Also a malformed citation member (`check_citation_shape` not `None`, skipped at `:210-211` by default): in strict mode it becomes a failure row with flag `malformed-citation` and the shape message as reason, and the member is never read. Reason for quote: the command marks it advisory (`verify_cmd.py:115`) because a failed locate is not proof; a caller that asks for strict has asked for that proof, and the issue lists quotes among the checks to preserve. Reason for malformed: skipping it would let a strict pass hide an unchecked citation. `advisory` stays a command-row field only.

<!-- Source: Variant C, Section 2 (fifth bullet) — merged per Change #4; test rule per Change #25; single-rule implementation per Change #26 -->
- **Container rule (strict only).** The strict branch tests `finding.get("citations") is None` before any other step; the default branch keeps today's `finding.get("citations") or []` and its skip.
  - `citations` absent or `None`: return `[]` (nothing to check; the anchor rule belongs to `check_finding`, `findings_v2.py:96`).
  - Present but not a list, or a list with fewer than 1 or more than 8 entries (this includes `[]`, `0`, `""`, `False`, `{}`, a string and an int): exactly one failure row `(0, None, "malformed-citation", "citations must be a list of 1 to 8 citations")`, nothing is read, then the raise.
  - A list of 1 to 8 entries: walked member by member; each malformed member becomes its own `malformed-citation` row with its own number.
  - **Implementation rule.** The test and message of `findings.py:156-157` move into one private helper in `findings.py` (working name `_citation_list_error(citations) -> str | None`, returning `"citations must be a list of 1 to 8 citations"` or `None`). `check_anchor_or_citations` calls it and returns exactly the same strings as today; its existing tests in `tests/review/test_review_findings_v2.py` stay green unedited. The strict branch calls the helper for a non-`None` value and, when the helper returns `None`, checks members one by one. Calling `check_anchor_or_citations` itself is forbidden here, because it returns only the first member error (`findings.py:158`) and would collapse several malformed members into one row.

<!-- Source: invariant-probe INV-011 — merged per Change #30 -->
- **Row-0 sentinel.** Row number 0 with citation `None` means "the citation list itself". This differs from `cluster.py`, which counts citations from 0 (`cluster.py:104-111,129-132`); in this checker 0 is never a citation.

<!-- Source: Base (original) -->
- **Default stays advisory and byte-identical.** Without the keyword the function body path is unchanged (same rows, same cache effects, no new raise; R9 in section 8 records the one existing raise). `verify_cmd.py` is not edited, so `precheck.json` and stdout for the existing fixtures are unchanged.

<!-- Source: Base (original, modified) — docstring lines added per Changes #22, #24 and #30 (INV-002, INV-004, INV-007) -->
- **Docs.** The `check_finding_citations` docstring gains these lines and nothing else changes:
  - what raises (`CitationCheckError` when `hard_fail=True` and any row is flagged or malformed) and what it carries (`failures`, row 0 for the list);
  - "The cache is keyed by path only; reuse one dict only for the same resolved root and an unchanged snapshot and file view; a strict retry after a fix needs a new dict." (INV-002)
  - "`root` must be an absolute, resolved path (`Path.resolve()`); an unresolved root reports every citation as `missing-file`/`outside-root`." (INV-004)
  - "`snapshot` is a set of repo-relative path strings; an empty set flags every citation." (INV-007)
  - The function does not resolve `root` itself, because that would change default behaviour for direct callers, and no cache-invalidation code is added.

## 3. `review verify-citations` option: none

<!-- Source: Base (original) -->
- **Choice.** No `--strict` option in this issue. `verify_cmd.py` stays unmodified. Reason: Decide calls the function in process (story decided block: "only the switch remains", `.dev/iterations/iteration-4/stories/1041.md:23`); a flag adds a public exit-code contract nobody asked for, and the module docstring promise (`verify_cmd.py:1-13`, advisory, writes only `precheck.json`) stays literally true.

<!-- Source: Base (original, modified) — marked deferred per Change #9 (Variant A, Section 3; Variant C round-2 resolution 6); row-0 rule added per Change #30 (INV-011) -->
- **Future contract. Deferred, not built, and not an acceptance condition of this issue:** if an owner later wants a `--strict` option, the command writes `<out>/panel/precheck.json` and prints the summary line first, then exits 1 when `flagged > 0` and 0 otherwise; the file is always written so the re-read list survives a failing run. That writer must render or skip row 0 (the citation-list sentinel of section 2) and never read `citation["path"]` from it, as `verify_cmd.py:109-112` does for normal rows.

## 4. Allowed-file list reconciliation

<!-- Source: Base (original) -->
- **Old list** (issue body, "Allowed files"): `findings_v2.py`; `verify_cmd.py`; one optional new shared module; tests `test_review_findings_v2.py`, `test_review_verify_citations.py`, `test_review_cluster.py` (decide test only), `test_review_manifest.py` (guard only).
- **Why it is stale.** It was written before the lift of the checker into `findings.py` (PR 1068, issue 1002, closed); `verify_cmd.py` has no private checker left (`tests/review/test_review_verify_citations.py:149` asserts it).

<!-- Source: Base (original, modified) — "New list" and "Check" bullets replaced per Change #21 (INV-024; Variant C, Section 4) -->
1. **Superseded.** The issue's old allowed-file list is superseded for this branch by the reconciled list below. Reason: the old list predates PR 1068, which moved the checker into `findings.py`. `verify_cmd.py` drops out (untouched, section 3) and the new-module slot is forbidden (copying splits the path and quote rules).
2. **Reconciled list.**
   - `src/superclaude/cli/review/findings_v2.py`
   - `src/superclaude/cli/review/findings.py`
   - `tests/review/test_review_findings_v2.py`
   - `tests/review/test_review_cluster.py`
   - `tests/review/test_review_verify_citations.py`
   - `tests/review/test_review_manifest.py`
   - the task package under `.dev/tasks/` (repo rule: always staged);
   - this brainstorm folder `.dev/brainstorms/20261222-034317-decide-engine-module/`, only because repo practice stages brainstorm records (3566 tracked files under `.dev/brainstorms`).

   NOT on the list: the issue records under `.dev/issues/1041/`. Repo practice does track issue records (4868 tracked files under `.dev/issues`), but story step 9 (`.dev/iterations/iteration-4/stories/1041.md:49`) forbids staging anything under `.dev/issues/` or under the synced dot-directory mirror, and this spec follows the story; the PR body names this conflict. Nothing from the synced dot-directory mirror, and no new fixture file without an explicit scope expansion.
3. **Written before edits.** The reconciliation is written into the implementation plan and into the PR body draft before the first source or test edit.
4. **The literal check, restated.** REQ-1041005's check "Only the allowed files changed: `git diff --cached --name-only`" is run as written on the staged set before each commit, and its output is compared with the reconciled list. The PR body reports the result against the reconciled list and says plainly that against the issue's old list the same output does not pass (it shows `findings.py` and every `.dev/` path). The check is never reported as passing against the old list.
5. **Accepted risk, named.** The owner directed this claim in chat: "Claim issue 1041, full pipeline and submit" (`.dev/issues/1041/issue-summary.md:13`). That authorizes the claim and the pipeline; it is not a recorded approval of the new file list (INV-024). Going ahead on the reconciled list without that approval is an accepted risk, listed in section 10 and in the PR body, which uses `Refs IronbellyOrg/IronClaude#1041` so the owner reviews the scope before closing. If the owner rejects the list, the PR is cut back or split by commit (section 7).

## 5. Test plan

<!-- Source: Base (original) -->
All tests run with `uv run pytest`. CHAR tests (defined in the header) are labelled; they are not claimed to fail before. The manifest guards G1 to G3 are in section 6.

<!-- Source: Base (original, modified) — rows T1, T2 extended per Change #16; T4 glosses and note per Changes #17 and #18; T4b added per Changes #5 and #30 (Variant C, Section 5); T5, T7 extended per Change #6 (Variant C, Section 8); flag renamed per Change #11; T5b per Change #25; T6 case per Change #26; T9 replaced per Change #1 (Variant C, Section 5; Variant A, Section 8); T10 per Change #22; T11 per Change #24 -->
| # | File | Name | Asserts | Fails before because |
|---|---|---|---|---|
| T1 | `tests/review/test_review_findings_v2.py` | `test_decide_line_and_block_validate` | `err(base(lens="decide")) is None`; `err(base(), lens="decide") is None`; `v2.parse_block(v2report(line(lens="decide")), lens="decide")["state"] == "complete"`; inherited case (block `lens="decide"`, line with no lens) parses `complete`; a null line lens under a decide block, `err(base(lens=None), lens="decide")`, is `None` | `findings_v2.py:108-109` refuses `decide` |
| T2 | same | `test_lens_tuple_and_refusal_text_are_pinned` | `v2.LENSES == ("spec","reflect-pre","reflect-post","decide")`; `lens="post"`, `lens="Decide"` and a wrong-type lens `3`, each once on the line with no block lens and once as the block argument with no line lens, give exactly `lens must be spec, reflect-pre, reflect-post or decide` (each case sets only one of the two lenses, because a differing pair is refused first with the "differs" text, `findings_v2.py:104-106`) | tuple has 3 entries, text lacks `decide` |
| T3 | same | `test_decide_line_lens_must_match_block_lens` | `"differs"` for decide vs spec both ways; `None` for decide/decide | the decide/decide case is refused |
| T4 | `tests/review/test_review_cluster.py` | `test_decide_finding_uses_first_citation_as_primary` (CHAR, 3 params) | resolved: roles `[source, spec]` give primary index 0 (primary index: the position, from 0 as `cluster.py` counts, of the citation used for grouping; a `spec` lens would give 1) and a non-empty `fp` (`fp`: the cluster fingerprint that `cluster.py:119-123` builds from the primary citation when it is resolved, `cluster.py:143-147`); unresolved first path gives index 0, status `unresolved`, `fp is None`; anchor-only gives `primary_citation is None` and two such findings stay in 2 clusters (as `test_review_cluster.py:279-293`); also `"decide" not in cl.PRIMARY_ROLES`, and two decide findings on `src/a.py` lines 10 and 12 with equal refs share 1 cluster | pins, does not fail before: `.get(..., ())` already falls back; its job is to fail if grouping or the fingerprint changes |
| T4b | same | `test_parsed_decide_block_clusters_by_first_citation` | build a findings-v2 report with `lens="decide"`, run `parse_block`, then cluster the parsed findings; params: resolved first citation; unresolved first citation with a resolved second; anchor-only. Extra case: a block with `lens="decide"` and lines with no lens clusters the same as lines with `lens="decide"` (same clusters, same `fp`). Never build a parsed block by hand to skip the validator | `parse_block` refuses `decide` (`findings_v2.py:108-109`), so it fails at parsing, not grouping |
| T5 | `tests/review/test_review_verify_citations.py` | `test_hard_fail_raises_for_each_defined_problem` (8 params) | `pytest.raises(fnd.CitationCheckError)` for: not-in-snapshot; outside-root (the symlink fixture `src/link.txt`); not-readable (path in snapshot, file absent); out-of-range; out-of-range on an empty file (reason `file has 0 lines`); out-of-range at last line plus one; quote-not-found; `malformed-citation` member. Each `.failures` row has the expected flag and reason | no `hard_fail` keyword, no exception class |
| T5b | same | `test_hard_fail_rejects_an_invalid_citation_list` | strict with `citations` set to `[]`, `0`, `""`, `False`, `{}`, `"abc"`, `5`, and a list of 9 valid citations: each raises with exactly one row `(0, None, "malformed-citation", "citations must be a list of 1 to 8 citations")`; a list of 8 valid citations passes; absent and `None` return `[]`; the same inputs in a default call do not raise (CHAR for default) | as T5 |
| T6 | same | `test_hard_fail_reports_all_failures_and_fills_the_cache` | 3 bad + 1 good citation: `.failures` numbers `[1,2,3]` in order; cache after equals the cache after a default call; two malformed members plus one missing-file citation give three rows in citation order and the malformed members are never read | as T5 |
| T7 | same | `test_hard_fail_passes_a_clean_finding_unchanged` | a good finding returns rows equal to the default call's rows; a last-line-exact citation and a quote spread over two lines with different whitespace pass strict | `TypeError` on the keyword |
| T8 | same | `test_default_and_explicit_false_only_flag` | bad finding: default call and `hard_fail=False` return the same flagged rows, no raise | explicit keyword is a `TypeError` |
| T9 | same | `test_default_output_is_byte_identical` (CHAR) | for every existing fixture that runs `review verify-citations` successfully: sha256 of `precheck.json` equals a base-captured constant; the console line equals expected bytes in which only the `written` path is filled from the test's own output folder (`verify_cmd.py:139-144`); cards are unchanged; exactly one output file is written. The capture commit is named in a test comment. Today's key-set check is removed (a changed value would pass it) | passes before; guards REQ-1041003 |
| T10 | same | `test_hard_fail_retry_needs_a_fresh_cache` | strict call on a finding whose file is absent raises; the file is then written; a strict call with a new dict passes; a strict call with the old dict still raises (characterizes the documented staleness) | as T5 |
| T11 | same | `test_unresolved_root_reports_outside_root` (CHAR, default call) | a relative root such as `Path(".")` flags `outside-root`, which documents the resolved-root precondition | passes before (the precondition already holds) |

<!-- Source: invariant-probe INV-026 — merged per Change #29; root rule per Change #24 -->
Implementation notes for T5, T5b, T6, T7, T8 and T10:
- The strict tests reach the class as `fnd.CitationCheckError` through the module object inside the test body (or `getattr(fnd, "CitationCheckError", None)`), never through a module-level `from ... import`. Reason: a module-level import makes `test_review_verify_citations.py` a collection error on the base, which would erase the base evidence for REQ-1041003 and for T9 in the same file. On the base these tests fail with `AttributeError` or `TypeError` inside their own body, which is the "fails before" evidence, and the other tests in the file still run.
- Every new strict test passes `root.resolve()`, as the existing direct tests do (`test_review_verify_citations.py:132,144`).
- Expected values of T9 (and G2 in section 6) are base-captured constants; they are never regenerated from changed code.

## 6. Manifest guard (REQ-1041004)

<!-- Source: Base (original) -->
- **Recorded manifests found.** A manifest is the `panel/manifest.json` record of one review-panel run (`src/superclaude/cli/review/manifest.py`). Rule used by the shadow exit script (`scripts/reflect_shadow_exit.py:209-222`): `<runs-root>/pre-*/panel/manifest.json` with `t2_engine_effective == "shadow"` and `state == "published"` (a "shadow-published" manifest). On `.dev/reflect/` this yields exactly 13 files, all tracked by git (31 manifests are tracked there: 13 shadow-published, 1 shadow-clustered, 17 panel). The count matches "13 of 20 runs" in `.dev/brainstorms/20261127-decide-pipeline/dependency-assessment-520-549.md:75`. All 13 were read with the current code: `mf.validate` returns no error for each and each has the 9 stage names of `STATES`.
- **Existing coverage.** `tests/review/test_review_manifest.py:48-59,84` builds stages from `mf.STATES` and compares to `mf.STATES`: it cannot notice a stage edit. No test reads a recorded manifest.

<!-- Source: Base (original, modified) — G2 digest added per Change #8 (Variant A, Section 6 test 6b); G3 glob and `len >= 13` replaced by a literal list per Change #13 (Variant C, Section 6) -->
**Add, in `tests/review/test_review_manifest.py` (all CHAR):**
- **G1** `test_stage_tuple_is_pinned`: `mf.STATES == ("frozen","resolved","dispatched","collected","calibrated","clustered","debated","validated","published")` (`manifest.py:39-49`), written out literally.
- **G2** `test_default_manifest_shape_is_pinned`: `mf.new_manifest(...)` has exactly the 15 keys of `manifest.py:121-146`, `schema == "review-panel-manifest/1"`, `state == "frozen"`, `list(stages) == ["frozen"]`, `frozen` keys equal the 7 of `FROZEN_FIELDS`, all written as literals; and `mf.sha256_json(<default manifest from fixed inputs>)` equals a base-captured constant (capture commit named in a comment). The fixed inputs are the ones `fresh()` uses (`test_review_manifest.py:32-38`).
- **G3** `test_recorded_shadow_manifests_still_validate`: a literal tuple of the 13 directory names below (each read as `.dev/reflect/<name>/panel/manifest.json`); assert `len == 13`; each file must exist, pass `mf.validate(m) == []` and have `set(m["stages"]) == set(mf.STATES)`. `pytest.skip` only when `.dev/reflect` itself is absent (sdist, trimmed checkout); any listed file missing while the folder exists FAILS. No raw-byte digests. The exit-script rule selects exactly these 13 on the base; `pre-TASK-WF-detachTheCcsessi-20261102-034618-shadow02` is excluded because its state is `clustered`.
  1. `pre-TASK-WF-detachTheCcsessi-20261102-034618-shadow03`
  2. `pre-TASK-WF-addTheSharedCode-20261111-193909-shadow04`
  3. `pre-TASK-WF-fixTheScIssueWor-20261104-162205-shadow05`
  4. `pre-TASK-WF-authorizedNarrow-20261106-214325-shadow06`
  5. `pre-TASK-WF-renameTheScIssue-20261104-174359-shadow07`
  6. `pre-TASK-WF-planTheExplicitl-20261110-024937-shadow08`
  7. `pre-TASK-WF-implementIronbel-20261104-130647-shadow09`
  8. `pre-TASK-WF-implementFrOnb1O-20261023-180618-shadow10`
  9. `pre-TASK-WF-implementTheDesi-20261031-182028-shadow11`
  10. `pre-TASK-WF-devGuideFenceFix-20261104-204854-shadow12`
  11. `pre-TASK-WF-fixIssue412SVeri-20261106-215543-shadow13`
  12. `pre-TASK-WF-designOutput-20261111-193642-shadow14`
  13. `pre-TASK-WF-analyzeCodegraph-20261111-193557-shadow15`

<!-- Source: Variant C, Section 6 (last bullet) and round-2 resolution 8 — merged per Change #3 -->
- **A skip is never evidence.** A G3 skip (when `.dev/reflect` is absent) is never evidence for REQ-1041004. Acceptance needs one observed, non-skipped G3 run in this checkout, recorded with its pytest summary line.
- **Blocked path.** If a listed record cannot be read, run only G1, G2 and the default-output pin T9, list the searched locations and missing paths in the PR body, mark REQ-1041004 blocked, add no placeholder record and claim no full acceptance.

<!-- Source: Base (original, modified) — "Not provable" and "Unchanged means unchanged files" merged into one bullet per Change #28 (INV-025) -->
- **What the guard proves.** G1, G2 and G3 live in `tests/review/test_review_manifest.py`, so REQ-1041004's command `uv run pytest tests/review/test_review_manifest.py -q` runs them. `manifest.py` imports only the standard library (`manifest.py:29-36`), so neither edit of this issue can reach it: G3 cannot fail because of this change and is a guard against later edits, not proof that the edits are harmless. "The 13 recorded manifests are unchanged" is shown by (a) the staged-file list of section 4 (no `.dev/reflect` path) and (b) the file history: the shadow manifests were added once in `fc4b22402` and never modified. No file in the repo lists the spec's original 13 by name, so identity with the spec's 13 is INFERRED from the exit-script rule plus the count. The PR body reports REQ-1041004 as "met by inference" with those three supports (rule and count, staged list, history). A trimmed member (folder present, file gone) fails G3 because of the literal list.

## 7. Slicing and pull request

<!-- Source: Base (original, modified) — 150-line cap removed per Change #14; commit 1 sentence restated per Change #10; story order and separable commit per Change #27 -->
- **One branch, one PR, three commits** (the issue wanted two PRs; the owner's claim opens one).
  - Commit 1 `test(review): pin manifest stage tuple, default shape and recorded runs`: G1 to G3 and T9. Commit 1 is green on untouched code; together with the recorded base run (step 0 below) it is the baseline.
  - Commit 2 `feat(review): accept the decide lens`: `findings_v2.py` plus T1 to T4b.
  - Commit 3 `feat(review): opt-in hard_fail for the shared citation check`: `findings.py` plus T5 to T8, T5b, T10 and T11.
  - Commits 2 then 3 keep the story's order ("land the one-line lens edit first, then the `hard_fail` switch", `.dev/iterations/iteration-4/stories/1041.md:23`) inside the PR. Commits 2 and 3 map 1:1 to the issue's two PRs and share no file, so each is revertable alone and each is green on the full guard. There is no changed-line cap per commit.
  - The `.dev/tasks/` package and the brainstorm folder of section 4 are staged with these commits, as the repo rule requires; `.dev/issues/` is never staged.

<!-- Source: Base (original, modified) — base run and stop rule inserted per Change #10 (Variant A round-2 response 8, A-008, INV-030); rebase and pin re-run per Changes #23 and #27 (INV-003, INV-019); observed-results rule per Change #6 (Variant C, Section 5) -->
- **Order of checks.**
  0. **Base run first.** Run `uv run pytest tests/review tests/cli/reflect -q` once on the untouched base, alone, in the background, and keep its summary and failure lines. If it is red, record the failing test ids, capture no constant and stop to report. Failures that are not caused by this change are listed in the PR body and never counted as this change's pass.
  1. Capture the base constants of T9 and G2 only after a green step 0, then build commits 1 to 3 in order. Before each commit run the literal file check of section 4 on the staged set; after each commit run the related test file.
  2. `git fetch origin`; check `git log origin/integration -- src/superclaude/cli/review/findings_v2.py src/superclaude/cli/review/findings.py` for edits from issues 1043 or 917; rebase the branch onto `origin/integration`.
  3. **Re-run the pins after the rebase.** Run G1, G2 and T9 on the rebased tip. If a pin fails, diff its inputs (`src/superclaude/cli/review/manifest.py`, `src/superclaude/cli/review/verify_cmd.py`, the test fixtures) between the capture base and the new base. Re-capture a constant only when that diff shows that `origin/integration` changed those inputs, and name the new capture commit in the test comment and in the PR body; otherwise treat the failure as this change's regression and fix it.
  4. `make sync-dev`, `make verify-sync`, `make lint`, then one full `uv run pytest tests/review tests/cli/reflect -q` run alone in the background; keep only summary and failure lines.
  - Every result in the PR body is a run that happened, quoted from its summary line; nothing is reported as passing by inference.

<!-- Source: Base (original, modified) — PR body content extended per Changes #14, #15, #21, #27, #28 and #30 (INV-013); closing keyword written as the full repository reference -->
- **Opening the PR.** Open with `/sc:pr-submit --monitor 3 --head ironbelly/issue-1041 --base integration`, after the owner's typed go, against the fork `IronbellyOrg/IronClaude` only, and confirm the returned URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/` (REQ-1041006). Never merge.
- **Closing keyword.** The body says `Refs IronbellyOrg/IronClaude#1041`, never `Fixes`, unless every acceptance criterion is delivered and observed. With REQ-1041004 met by inference and REQ-1041005's file check passing only against the reconciled list, this PR uses `Refs`; the owner closes the issue after review.
- **PR body content.**
  - the story's "Decided for this work" block; the record that 1041 builds both edits and that 917's plan drops its Tasks 1 and 2;
  - the section 4 reconciliation, the accepted-risk statement, and the literal file-check result against the reconciled list, with the plain statement that it does not pass against the old list; the `.dev/issues/` conflict between repo practice and story step 9;
  - quotes of story lines 28 and 30 with the section 2 "Story wording" sentence, listed as an open review point;
  - the diff stat per commit, and that the issue's estimate "keep each pull request under 150 changed lines" is not met as a rule, with the reason (four test files of pins and parametrized cases); the claim's two effort estimates (5 hours at `.dev/issues/1041/issue-summary.md:6,27`, 8 hours at `:40`);
  - one PR instead of two as an accepted risk, and the offer (not done) to move commit 2 into its own PR if the owner wants the lens edit landed first;
  - REQ-1041004 reported as "met by inference" with its three supports (section 6), or as blocked under the blocked path;
  - every observed check result from the order of checks, any base-run failures not caused by this change, and any re-capture commit;
  - what is left: the owner's call on the single PR, on the inferred 13 and on the reconciled file list.

## 8. Edge cases and risks

<!-- Source: Base (original, modified) — bullet list restructured into a rated table per Change #19 (RISK-1 repair); rows added per Changes #9, #22, #24, #27 and #30 -->
Probability and impact are judgments (Low, Medium, High), not measurements. Impact is the harm if the risk happens.

| # | Risk | Probability | Impact | Mitigation |
|---|---|---|---|---|
| R1 | Issue 1043 rewrites the `findings_v2.py` import block (lines 15-26) and may turn `LENSES` into a registry (story line 27) | Medium: planned work | Low: one conflict hunk | Append-only entry plus a message built from the tuple; rebase check of section 7 step 2 |
| R2 | A strict caller reads `[]` from an anchor-only finding (no `citations`) as "verified" | Low | Medium: an unverified finding passes | Absent or `None` returns `[]` by design; "nothing was verified" is not a failure here; callers that need citations use `check_finding` (`findings_v2.py:96`, rule "anchor or citations"); a present invalid container is row 0 (section 2) |
| R3 | Failure rows carry a non-dict or `None` citation and the exception text indexes into it | Low | Medium: a crash while reporting | Message built from number, flag and reason only (section 2); T5b and T6 exercise it |
| R4 | A symlink under root that points outside is refused in strict mode | Low | Low: correct refusal | It is `outside-root` (fixture `src/link.txt`, `test_review_verify_citations.py:178-185`); T5 pins it |
| R5 | Strict `quote-not-found` stops a caller on a quoting quirk the whitespace-normalised locate cannot match | Low | Medium for a strict caller, none for the command | Accepted: strict is opt-in and the command stays advisory |
| R6 | A cache dict reused after a fix, or across two roots, gives a stale verdict that strict mode turns into a raise (INV-002) | Low | Medium: a false raise | The cache is filled before the raise, so the next call sees the same state as after a default call; docstring rule "a strict retry after a fix needs a new dict"; T10 |
| R7 | `CitationCheckError` is a `ValueError` and an existing handler swallows it | Low | Low | No current caller passes `hard_fail`; `verify_cmd.py:92-95` catches `ValueError` only around `coverage_context` |
| R8 | An unresolved or relative `root` from a future Decide caller hard-fails every citation as `outside-root` (INV-004) | Medium | High for that caller | Documented precondition in the docstring; T11; the function does not resolve `root` itself |
| R9 | A path with a NUL byte passes `check_citation_shape` and makes `resolve()` raise a plain `ValueError` that escapes `except OSError` (`findings.py:184`); "Advisory, never raises" is already false for it (INV-008) | Low | Medium: a strict caller that catches `ValueError` cannot tell it from `CitationCheckError` | Recorded, not fixed here (edits to `check_citation_file` are out of scope); strict callers catch `CitationCheckError` first |
| R10 | Lines come from `str.splitlines()` (`findings.py:182`), which also splits on form feed and U+2028, so an editor-numbered citation can raise `out-of-range` or `quote-not-found` in strict mode (INV-014) | Low | Medium for a strict caller | Accepted: strict is opt-in |
| R11 | The built refusal text assumes `LENSES` is a sequence of at least two entries; a dict-based registry from issue 1043 breaks it (INV-017) | Medium | Low: loud failure | Issue 1043 must rebuild the message; T2's exact-text pin exercises the refusal path and fails loudly |
| R12 | A later `PRIMARY_ROLES["decide"]` changes stored `decide` fingerprints, and inherited and explicit `decide` lines then cluster differently (a block lens is not written into the finding, `findings_v2.py:248-254`) (INV-021) | Low | Medium | Out of scope here; T4b pins today's equality so that change must say so |
| R13 | `.dev` is absent in an sdist, so tests that read it skip and results differ between a checkout and an sdist (INV-030) | Medium | Low | A G3 skip is never acceptance evidence (section 6) |
| R14 | An archive cleanup moves or trims tracked `.dev/reflect` content | Low | Medium: G3 turns red | Loud: folder gone means skip with a reason, a missing listed file means failure |
| R15 | Base-captured constants move after the rebase for reasons outside this change (INV-003) | Medium: three bases in play (`7efa22639`, `891f61d77`, `51fc62701`) | Medium: a false red, or a re-capture that hides a regression | Section 7 step 3: re-capture only on an upstream diff of the inputs |
| R16 | One PR instead of two makes the one-line lens edit wait for review of the strict change (INV-019) | Medium | Low to Medium: delays 1043 | Accepted; commit 2 is separable and offered as its own PR |
| R17 | The owner rejects the reconciled allowed-file list (INV-024) | Medium | High: the PR must be cut back or split | Accepted risk (section 4); commits 2 and 3 share no file |
| R18 | A change reaches the synced dot-directory mirror | Low | Low | `make sync-dev` mirrors installed primitives (skills, agents, commands, hooks, templates and similar), never a `src/superclaude/cli` module or test (INV-022); stage nothing from the mirror |

<!-- Source: Variant A, Section 8 (fourth bullet) — merged per Change #9 -->
- **Correction to the issue.** The issue's drawback that a `decide` fingerprint has no primary citation is wrong: with no `PRIMARY_ROLES` entry the first citation is used (`cluster.py:133-134`); T4 pins it.

## 9. Requirement map

<!-- Source: Variant C, Section 7 (fourth and fifth bullets) — merged per Change #2 -->
Each acceptance criterion (quoted in `.dev/issues/1041/issue-summary.md:70-75`) is tied to the section that meets it and to its evidence. "Observed" means a recorded run; "inferred" means argued from other facts, never reported as a pass.

| Requirement | What it requires | Where met | Evidence | Observed or inferred |
|---|---|---|---|---|
| REQ-1041001 | `decide` line validates; unknown lens still refused | Section 1; T1 to T3 | `uv run pytest tests/review/test_review_findings_v2.py -q` | Observed |
| REQ-1041002 | New tests fail without the change and pass with it | Section 5 "Fails before because" column; section 7 step 0 base run | The same tests failing on unedited source (`AttributeError`, `TypeError` or the refusal) and passing after their commit | Observed only when a run on unedited source is recorded and quoted; otherwise inferred from the column |
| REQ-1041003 | Strict fails hard when asked, default only flags, `review verify-citations` output unchanged on existing fixtures | Section 2; T5 to T11 (T9 for unchanged output) | `uv run pytest tests/review/test_review_verify_citations.py -q` | Observed |
| REQ-1041004 | Default manifest output, pinned stage tuple and the 13 recorded manifests unchanged | Section 6; G1 to G3 | `uv run pytest tests/review/test_review_manifest.py -q` with a non-skipped G3; staged list; history `fc4b22402` | Met by inference (identity of the 13 is INFERRED); blocked under the blocked path |
| REQ-1041005 | Tests, lint and sync pass; only allowed files changed | Section 7 order of checks; section 4 reconciled list | `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect -q`; `git diff --cached --name-only` | Checks observed; file check reported against the reconciled list only, and stated as not passing against the old list |
| REQ-1041006 | PR through `/sc:pr-submit --monitor 3` after the owner's typed go, URL on the fork | Section 7 "Opening the PR" | Returned URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/` | Observed |

## 10. Open risks and unverified items

<!-- Source: Base (original, modified) — B's "Not provable" bullet widened into a section per Change #20; items from Changes #8, #15, #21 and #27; Variant C, Section 6 ("Confirm the historical inventory ...") -->
Each item is marked INFERRED (argued, not shown), UNVERIFIED (not checked) or ACCEPTED RISK (known and taken on).

- **ACCEPTED RISK: allowed-file list without recorded approval (INV-024, HIGH).** The owner directed the claim in chat ("Claim issue 1041, full pipeline and submit") but has not recorded approval of the reconciled file list. This change proceeds on that list; REQ-1041005's literal check is reported against it and stated as failing against the old list. The convergence gate of the adversarial run read BLOCKED_BY_INVARIANTS on this item; this spec carries it as an accepted risk, not as resolved.
- **ACCEPTED RISK: one PR instead of two (INV-019).** The issue asked for two PRs; the story says the lens edit lands first. Commit 2 can become its own PR on the owner's request.
- **INFERRED: identity of the 13 manifests.** No file lists the spec's original 13 by name; identity rests on the exit-script rule, the count of 13 and "13 of 20 runs". Confirm the historical inventory matches this set before calling REQ-1041004 fully verified.
- **Open review point: story wording.** Story lines 28 and 30 name `check_citation_file`; the switch sits on `check_finding_citations` (section 2). A reviewer may still ask for the literal reading.
- **Open point: `.dev/issues/` staging.** Repo practice tracks issue records; story step 9 forbids staging them. This spec follows the story; the PR body names the conflict.
- **Recorded, not built: digest versus saved bytes (Variant C's objection).** G2's `mf.sha256_json` serializes with `sort_keys=True` and `separators=(",", ":")` (`manifest.py:87-90`), while `save` writes `indent=2`, `sort_keys=True` plus a newline (`manifest.py:156-163`). G2 therefore pins the manifest content, not the saved bytes.
- **UNVERIFIED: never run at spec time.** None of these has been run for this spec: the step 0 base run; the new tests on unedited source; any new test after its commit; a non-skipped G3; `make sync-dev`; `make verify-sync`; `make lint`; the full `uv run pytest tests/review tests/cli/reflect -q`; the literal `git diff --cached --name-only` check. No base constant (T9 digests, G2 digest) has been captured. The claim that the sdist omits `.dev/` rests on other documents citing `pyproject.toml:89-97`, which was not re-read here.
- **UNVERIFIED: the 150-line estimate.** The issue's per-PR estimate is not used as a rule; the real diff size is known only after implementation and is reported in the PR body.

## 11. Out of scope

<!-- Source: Base (original, modified) — `<pkg>` replaced per Change #7; fixture bullet added per Change #21 (Variant C, Section 4) -->
- A `--strict` option on `review verify-citations`, or any exit-code change there (the future contract in section 3 is deferred).
- A new shared module, a copy of the checker, or edits to `check_citation_file` (the section 2 helper touches `check_anchor_or_citations` only, with unchanged return strings).
- A `PRIMARY_ROLES` entry for `decide`, any fingerprint or clustering change, any edit to `cluster.py`.
- Any edit to `manifest.py`, the stage tuple, or files under `.dev/reflect/`.
- Decide features under `src/superclaude/cli/review/decide/`, the lens registry of issue 1043, a code-review lens (issue 1040), and the reflect contract.
- Making `quote-not-found` non-advisory in the command's rows.
- A new fixture file without an explicit scope expansion.
