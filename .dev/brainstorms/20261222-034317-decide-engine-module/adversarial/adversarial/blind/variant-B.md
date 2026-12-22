# Requirements spec: decide lens and opt-in hard-fail citation check (issue 1041)

Stance (`<pkg>` is the package directory under `src/`): smallest diff that closes REQ-1041001..006. Every fact below was read in this checkout (branch `ironbelly/issue-1041`, base `origin/integration` at 7efa22639). Change set: 2 source files, 4 test files. No new module, no CLI change, no file moved.

## 1. Accept `decide` in findings_v2

- **Choice.** Append `"decide"` as the 4th entry: `LENSES = ("spec", "reflect-pre", "reflect-post", "decide")` (`<pkg>/cli/review/findings_v2.py:39`). Reason: append-only keeps the meaning and order of the three existing values; the story's decided block says `decide` is a plain tuple entry (`.dev/iterations/iteration-4/stories/1041.md:27`).
- **Error text.** The literal at `findings_v2.py:109` ("lens must be spec, reflect-pre or reflect-post") is built from the tuple instead: `"lens must be " + ", ".join(LENSES[:-1]) + " or " + LENSES[-1]`, which gives `lens must be spec, reflect-pre, reflect-post or decide`. Reason: the tuple and the message were two hand-kept copies of one list; one source removes the drift risk and the issue 1043 registry change keeps working. A test pins the exact text.
- **Searched for other lists of the three values.** Source: only `findings_v2.py:39` and `:109`. `cluster.py:67-71` (`PRIMARY_ROLES`) is a map keyed by lens: it gets NO `decide` key (see 1a). `cluster.py:24-25` is prose and stays true. `sc-reflect-protocol/refs/reviewer-spec.md:39` only tells reviewers to write `"reflect-pre"`; it lists nothing. Tests: `tests/review/test_review_findings_v2.py:397` (table row, good `spec`, bad `post`) and `:408-410` (`"lens must be"` substring) stay green. No test pins the tuple today (grep of `tests/` found none): this PR adds the pin.
- **1a. Unchanged rules.** Unknown lens refused (`:108`); line-vs-block mismatch refused first (`:104-106`); `deviation_class` required only for `reflect-post` (`:111-113`), so a `decide` line needs none. `cluster.py:133-134` already does `PRIMARY_ROLES.get(lens, ())` then falls back to the first citation, so `decide` groups with no production edit in `cluster.py`.

## 2. Strict mode of the shared checker (`<pkg>/cli/review/findings.py`)

- **API.** `check_finding_citations(finding, snapshot, root, cache, *, hard_fail: bool = False)` (`findings.py:201-214`). Keyword-only, default `False`, so the one production call `verify_cmd.py:103` (4 positional args) is untouched. `check_citation_file` (`findings.py:164-198`) is NOT changed: it stays a pure classifier, its docstring "Advisory, never raises" stays true, and there is exactly one place that enforces. Reason: only the per-finding function knows the citation number a caller needs in a failure report.
- **Exception.** New `class CitationCheckError(ValueError)` in `findings.py` (no new module). Attribute `failures: list[tuple[int, Any, str, str | None]]`, same shape as the returned rows (number from 1, citation as given, flag, reason), in citation order, ALL failures not the first. `str(err)` is `"<n> citation(s) failed the strict check: <number>:<flag>[:<reason>], ..."`. Reason: a Decide caller reports every unfounded citation in one pass.
- **Order of work.** Compute every row first (cache fills exactly as in the default call), then raise once if `hard_fail` and any failure exists. On success it returns the same list the default call returns.
- **What stops a strict call.** Any non-None flag: `missing-file` (all three reasons `not-in-snapshot`, `outside-root`, `not-readable`, set at `findings.py:173,188,190`), `out-of-range` (`:192`) and `quote-not-found` (`:197`). Also a malformed citation (`check_citation_shape` not None, skipped at `:210-211` by default): in strict mode it becomes a failure row with flag `malformed` and the shape message as reason. Reason for quote: the command marks it advisory (`verify_cmd.py:115`) because a failed locate is not proof; a caller that asks for strict has asked for that proof anyway, and the issue lists quotes among the checks to preserve. Reason for malformed: skipping it would let a strict pass hide an unchecked citation. `advisory` stays a command-row field only.
- **Default stays advisory and byte-identical.** Without the keyword the function body path is unchanged (same rows, same cache effects, never raises). `verify_cmd.py` is not edited, so `precheck.json` and stdout for the existing fixtures are unchanged.
- **Docs.** Add 3 lines to the `check_finding_citations` docstring (what raises, what it carries). Nothing else.

## 3. `review verify-citations` option

- **Choice.** No `--strict` option in this issue. `verify_cmd.py` stays unmodified. Reason: Decide calls the function in process (story decided block: "only the switch remains", `.dev/iterations/iteration-4/stories/1041.md:23`); a flag adds a public exit-code contract nobody asked for, and the module docstring promise (`verify_cmd.py:1-13`, advisory, writes only `precheck.json`) stays literally true.
- **If an owner later wants it** (recorded, not built): write `<out>/panel/precheck.json` and print the summary line first, then exit 1 when `flagged > 0`; exit 0 otherwise; the file is always written so the re-read list survives a failing run.

## 4. Allowed-file list reconciliation

- **Old list** (issue body, "Allowed files"): `findings_v2.py`; `verify_cmd.py`; one optional new shared module; tests `test_review_findings_v2.py`, `test_review_verify_citations.py`, `test_review_cluster.py` (decide test only), `test_review_manifest.py` (guard only).
- **Why it is stale.** It was written before the lift of the checker into `findings.py` (PR 1068, issue 1002, closed); `verify_cmd.py` has no private checker left (test `test_review_verify_citations.py:149` asserts it).
- **New list.** ADD `<pkg>/cli/review/findings.py` (home of the checker, lines 164-214). DROP `verify_cmd.py` (untouched, see 3) and the new-module slot (forbidden: copying splits the path and quote rules). Final set: `findings_v2.py`, `findings.py`, `tests/review/test_review_findings_v2.py`, `test_review_cluster.py`, `test_review_verify_citations.py`, `test_review_manifest.py`.
- **Check.** `git diff --cached --name-only` shows exactly those 6 paths, plus the standing `.dev/tasks/` package files (repo rule: always staged), never `.dev/issues/` and never the synced dot-directory mirror. Record the reconciliation in the PR body.

## 5. Test plan (all run with `uv run pytest`)

Tests marked CHAR are characterization tests: they pass before and after and only fail if later work changes behaviour. They are not claimed to fail before.

| # | File | Name | Asserts | Fails before because |
|---|---|---|---|---|
| T1 | test_review_findings_v2.py | `test_decide_line_and_block_validate` | `err(base(lens="decide")) is None`; `err(base(), lens="decide") is None`; `v2.parse_block(v2report(line(lens="decide")), lens="decide")["state"] == "complete"` | `:108-109` refuses `decide` |
| T2 | same | `test_lens_tuple_and_refusal_text_are_pinned` | `v2.LENSES == ("spec","reflect-pre","reflect-post","decide")`; `lens="post"` on the line and as argument both give exactly `lens must be spec, reflect-pre, reflect-post or decide` | tuple has 3 entries, text lacks `decide` |
| T3 | same | `test_decide_line_lens_must_match_block_lens` | `"differs"` for decide vs spec both ways; `None` for decide/decide | the decide/decide case is refused |
| T4 | test_review_cluster.py | `test_decide_finding_uses_first_citation_as_primary` (CHAR, 3 params) | resolved: roles `[source, spec]` give primary index 0 (a `spec` lens would give 1) and a non-empty `fp`; unresolved first path gives index 0, status `unresolved`, `fp is None`; anchor-only gives `primary_citation is None` and two such findings stay in 2 clusters (as `:279-293`); also `"decide" not in cl.PRIMARY_ROLES` and two decide findings on `src/a.py` lines 10 and 12 with equal refs share 1 cluster | passes before: `.get(..., ())` already falls back; its job is to fail if grouping or the fingerprint (`cluster.py:119-123`) changes |
| T5 | test_review_verify_citations.py | `test_hard_fail_raises_for_each_defined_problem` (6 params) | `pytest.raises(fnd.CitationCheckError)` for not-in-snapshot, outside-root (the symlink fixture), not-readable (path in snapshot, file absent), out-of-range, quote-not-found, malformed; each `.failures` row has the expected flag and reason | no `hard_fail` keyword, no exception class |
| T6 | same | `test_hard_fail_reports_all_failures_and_fills_the_cache` | 3 bad + 1 good citation: `.failures` numbers `[1,2,3]` in order; cache after equals the cache after a default call | as T5 |
| T7 | same | `test_hard_fail_passes_a_clean_finding_unchanged` | a good finding returns rows equal to the default call's rows | `TypeError` on the keyword |
| T8 | same | `test_default_and_explicit_false_only_flag` | bad finding: default call and `hard_fail=False` return the same flagged rows, no raise | explicit keyword is a `TypeError` |
| T9 | same | `test_default_output_shape_is_unchanged` (CHAR) | `precheck.json` keys `{schema,cards,citations,checked,flagged,by_flag,reread_set}`; each row has the 10 keys written at `verify_cmd.py:106-116`; stdout keys `{written,checked,flagged}` | passes before; guards REQ-1041003 |

T4 label note: the brief asks for the clustering pin; the honest wording is "pins", not "fails before".

## 6. Manifest guard (REQ-1041004), with what was found

- **Recorded manifests found.** Rule used by the shadow exit script (`scripts/reflect_shadow_exit.py:209-222`): `<runs-root>/pre-*/panel/manifest.json` with `t2_engine_effective == "shadow"` and `state == "published"`. On `.dev/reflect/` this yields exactly 13 files, all tracked by git (31 manifests are tracked there: 13 shadow-published, 1 shadow-clustered, 17 panel). The count matches "13 of 20 runs" in `.dev/brainstorms/20261127-decide-pipeline/dependency-assessment-520-549.md:75`. I read all 13 with the current code: `mf.validate` returns no error for each and each has the 9 stage names of `STATES`.
- **Not provable.** No file in the repo lists the original 13 by name, so "these are the same 13 as the spec's" is INFERRED from the rule plus the count. The PR body says so; the criterion is reported as met by inference, not as verified identity.
- **Existing coverage.** `tests/review/test_review_manifest.py:48-59,84` builds stages from `mf.STATES` and compares to `mf.STATES`: it cannot notice a stage edit. No test reads a recorded manifest.
- **Add (CHAR, in `test_review_manifest.py`).**
  - G1 `test_stage_tuple_is_pinned`: `mf.STATES == ("frozen","resolved","dispatched","collected","calibrated","clustered","debated","validated","published")` (`manifest.py:39-49`) written out literally.
  - G2 `test_default_manifest_shape_is_pinned`: `mf.new_manifest(...)` has exactly the 15 keys of `manifest.py:121-146`, `schema == "review-panel-manifest/1"`, `state == "frozen"`, `list(stages) == ["frozen"]`, `frozen` keys equal the 7 of `FROZEN_FIELDS`, written as literals.
  - G3 `test_recorded_shadow_manifests_still_validate`: select by the exit-script rule under `<repo>/.dev/reflect`; require `len >= 13`; each passes `mf.validate(m) == []` and `set(m["stages"]) == set(mf.STATES)`. If `.dev/reflect` is absent (sdist, trimmed checkout) it calls `pytest.skip` with that reason; if the folder exists with fewer than 13 it FAILS. Reason for `>= 13`: later shadow runs must not break the pin.
- **Unchanged means unchanged files.** The PR must not touch `.dev/reflect/`; the allowed-file check in section 4 proves it.

## 7. Slicing and pull request

- **One branch, one PR, three commits** (the issue wanted two PRs; the owner's claim opens one). Commit 1 `test(review): pin manifest stage tuple, default shape and recorded runs` (G1-G3, T9; green on untouched code, so it is the proof of the baseline). Commit 2 `feat(review): accept the decide lens` (`findings_v2.py` plus T1-T4). Commit 3 `feat(review): opt-in hard_fail for the shared citation check` (`findings.py` plus T5-T8). Commits 2 and 3 map 1:1 to the issue's two PRs, each under 150 changed lines (INFERRED cap), each revertable alone, each green on the full guard.
- **PR body.** `Refs #1041`, not `Fixes`. Reason: the issue asks for two PRs and this is one; the 13-manifest identity is inferred; the owner closes after review. Body carries the story's decided block, the section 4 reconciliation, and says what is left (owner's call on single PR and on the inferred 13). Open with `/sc:pr-submit --monitor 3 --head <branch> --base integration` against the fork only (REQ-1041006); never merge.
- **Order of checks before pushing.** `make sync-dev`, `make verify-sync`, `make lint`, then one full `uv run pytest tests/review tests/cli/reflect -q` run alone in the background; keep only summary and failure lines.

## 8. Edge cases and risks

- Issue 1043 may rewrite the `findings_v2.py` import block and turn `LENSES` into a registry (story line 27): append-only plus a message built from the tuple keeps the rebase to one conflict hunk.
- Strict on an anchor-only finding (no citations) returns `[]` and does not raise. "Nothing was verified" is not a failure here; callers that need citations use `check_finding` (`findings_v2.py:96`, rule "anchor or citations").
- Malformed failure rows may carry a non-dict citation; the exception must not index into it.
- A symlink under root pointing outside is `outside-root` (fixture `src/link.txt`, test `test_review_verify_citations.py:178-185`), so strict refuses it.
- `quote-not-found` strict can refuse a quote the whitespace-normalised locate cannot match; accepted, because strict is opt-in and the command stays advisory.
- Shared `cache`: reused across findings, so a failure for a path is cached before the raise; the next call sees the same state as after a default call.
- `CitationCheckError` is a `ValueError`: no current caller passes `hard_fail`, and `verify_cmd.py:94` catches `ValueError` only around `coverage_context`, so nothing existing starts catching it.
- G3 depends on tracked `.dev/reflect` content; an archive cleanup that moves it turns the test into a skip (folder gone) or a failure (partial move). Both are loud and say why.
- No change reaches the synced dot-directory mirror (only `skills`, `agents`, `commands`, `hooks`, `templates` are copied by `make sync-dev`); stage nothing from it.

## Out of scope

- A `--strict` option on `review verify-citations`, or any exit-code change there.
- A new shared module, a copy of the checker, or edits to `check_citation_file`.
- A `PRIMARY_ROLES` entry for `decide`, any fingerprint or clustering change, any edit to `cluster.py`.
- Any edit to `manifest.py`, the stage tuple, or files under `.dev/reflect/`.
- Decide features under `<pkg>/cli/review/decide/`, the lens registry of issue 1043, a code-review lens (issue 1040), and the reflect contract.
- Making `quote-not-found` non-advisory in the command's rows.
