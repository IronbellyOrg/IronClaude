# Requirements spec, variant 1 (architect lens): issue 1041, `decide` lens and opt-in hard-fail citation check

Lens: maintainability and extension scaffolding. Code facts re-read 2026-12-22 on base `7efa22639`.

## 1. Accepting the `decide` finding kind

- **Choice:** `LENSES = ("spec", "reflect-pre", "reflect-post", "decide")` (now `src/superclaude/cli/review/findings_v2.py:39`);
  the refusal text becomes `"lens must be spec, reflect-pre, reflect-post or decide"` (now `findings_v2.py:109`).
  **Reason:** the module writes every refusal as a literal sentence (`findings_v2.py:116`, `:150`); keep that style.
- **Extension scaffold:** a test (5.1c) asserts the refusal text names every member of `LENSES`. **Reason:** the next
  lens then costs two edits plus a failing test that points at the second, with no message-building code.
- **Other lists of the three values:** a regex search of `src/ docs/ tests/ plugins/` for `reflect-pre.{0,6}reflect-post`
  hits only `findings_v2.py:39` and `:109`. `PRIMARY_ROLES` (`src/superclaude/cli/review/cluster.py:67-71`) keys the
  same three. **Choice:** no `decide` key. **Reason:** it would change grouping and fingerprints, which the issue excludes.
- **Unchanged:** a line lens that differs from the block lens is refused first (`findings_v2.py:104-106`);
  `deviation_class` is required only for `reflect-post` (`:111-113`), so a `decide` line needs none; a `null` lens is
  absent (`:107`); matching is exact through `_one_of` (`src/superclaude/cli/review/findings.py:115-116`), so `"Decide"`
  is refused.

## 2. Strict (hard-fail) mode of the shared citation checker

- **API:** keyword-only `hard_fail: bool = False` on `check_finding_citations` only (`findings.py:201-214`).
  **Reason:** the issue names the switch `hard_fail` (issue body, G2), and strictness is a policy over a finding's rows.
- `check_citation_file` (`findings.py:164-198`) keeps its signature and its "Advisory, never raises" contract
  (`findings.py:167`). **Reason:** it stays the one primitive holding path and quote rules, so nothing can fork them.
- **Raised in strict mode:** new `class CitationCheckError(ValueError)` in `findings.py`, with attribute `failures`: a
  list of `(number, citation, flag, reason)` tuples, the same shape as the returned rows; message lines read
  `citation <n>: <flag> (<reason>)`. **Reason:** generic `ValueError` handlers still catch it, and Decide can reuse
  the code that renders rows. A clean strict call returns the same rows as a default call.
- **All failures, not the first:** every citation is checked, then one raise. **Reason:** one pass shows every problem,
  and the shared `cache` ends in the same state as after a default call.
- **What stops a strict call (fail closed):** any row whose flag is not `None`: `missing-file` with reason
  `not-in-snapshot`, `outside-root` or `not-readable` (`findings.py:172-190`), `out-of-range` (`:191-192`) and
  `quote-not-found` (`:193-197`). **Reason:** a flag added to the primitive later stops strict callers with no extra
  edit. A caller that wants quote misses advisory uses the default call and its own rule, as `verify_cmd.py:115` does.
- **Malformed citations:** strict mode reports a citation that `check_citation_shape` rejects as flag
  `malformed-citation`, reason = the shape message. The default call still skips it (`findings.py:209-211`; pinned by
  `tests/review/test_review_verify_citations.py:142-145`). **Reason:** the block parser already refuses such a finding
  (`findings.py:158`), so only a caller that bypassed the parser reaches it, and a hard mode must not pass it unchecked.
- No citations returns `[]` in both modes (the anchor is the block checker's job, `findings.py:149-155`). **Default
  stays advisory and byte-identical:** omitting `hard_fail` runs today's path; the sole production caller,
  `src/superclaude/cli/review/verify_cmd.py:103`, is not edited.

## 3. `review verify-citations` option

- **Choice:** no `--strict` option; `verify_cmd.py` is not edited. **Reason:** no caller needs it, G2 asks only that
  the command keep flagging by default, and an option can be added later without changing anything existing. Contract
  for that later issue: write `<out>/panel/precheck.json` exactly as today (`verify_cmd.py:134-138`), then exit 1 with
  a count when any row is flagged; without the option the exit stays 0.

## 4. Allowed-file reconciliation

- The issue's list (issue body, "Allowed files" line): `findings_v2.py`; `verify_cmd.py`; "one new shared module under
  src/superclaude/cli/review/ only if the lifted check needs its own file"; four test files, two of them restricted
  (`test_review_cluster.py` to the `decide` test, `test_review_manifest.py` to the guard).
- Pull request 1068 already put the check in `findings.py` (`findings.py:164-214`, called at `verify_cmd.py:103`).
  **Choice:** `findings.py` fills the "one shared module" slot: same purpose, it already exists, so no new module.
  `verify_cmd.py` drops out because it is not edited (section 3). The plan states this before any edit.
- Final source and test diff: `findings_v2.py`, `findings.py`, `tests/review/test_review_findings_v2.py`,
  `tests/review/test_review_cluster.py`, `tests/review/test_review_verify_citations.py`,
  `tests/review/test_review_manifest.py`. The REQ-1041005 scope check covers `src/` and `tests/`. `.dev/` records are
  staged by the standing rule and listed separately in the PR body.

## 5. Test plan

"Fails before" means on the base without the source edit. Tests marked *pin* pass before and after, on purpose.

| # | File :: test | Asserts | Before the change |
|---|---|---|---|
| 5.1a | `test_review_findings_v2.py::test_decide_line_validates` | `err(base(lens="decide"))`, `err(base(), lens="decide")`, `err(base(lens="decide"), lens="decide")` are `None`; `parse_block(v2report(line(lens="decide")), lens="decide")["state"] == "complete"` | fails: refused at `findings_v2.py:108-109` |
| 5.1b | `...::test_unknown_lens_refused_and_message_names_decide` | `err(base(lens="post"))` and `err(base(lens="Decide"))` contain `"lens must be"` and `"decide"` | fails: the text lacks `decide` |
| 5.1c | `...::test_lens_refusal_names_every_lens` | each value in `v2.LENSES` appears in the refusal text | *pin*: guards drift between tuple and text |
| 5.1d | `...::test_decide_line_and_block_lens_must_agree` | `decide` line under a `spec` block, and the reverse, contain `"differs"` | *pin*: the check at `:104-106` runs first |
| 5.2 | `test_review_cluster.py::test_decide_finding_groups_by_first_citation` | parametrized: resolved first citation gives primary index 0 and `fp` equal to the same finding with no lens; unresolved gives `fp is None`; no citations gives primary `None` and a cluster alone (as at `test_review_cluster.py:279-293`); `"decide" not in cl.PRIMARY_ROLES` | *pin*: clustering never validates the lens (`cluster.py:133-134`) |
| 5.3a | `test_review_verify_citations.py::test_hard_fail_raises_for_every_flag` | parametrized over the fixture's `UNLISTED`, `OUTSIDE`, `NOFILE`, `RANGE`, `QUOTE` findings: `pytest.raises(fnd.CitationCheckError)` with `hard_fail=True`; `failures[0][2:]` equal the expected flag and reason | fails: no `CitationCheckError`, no `hard_fail` |
| 5.3b | `...::test_hard_fail_lists_every_failure_in_order` | three bad citations and one good: `failures` numbers are `[1, 2, 3]`; cache keys equal those after a default call | fails: as 5.3a |
| 5.3c | `...::test_hard_fail_refuses_a_malformed_citation` | `{"role": "x"}` raises with flag `malformed-citation`; the default call still returns rows numbered `[2]` | fails: as 5.3a |
| 5.3d | `...::test_hard_fail_on_a_clean_finding_returns_the_default_rows` | strict rows == default rows; a default call with bad citations does not raise | fails: unknown keyword |
| 5.3e | `...::test_default_precheck_output_is_pinned` | sha256 of `precheck.json` for the `repo` fixture equals a constant captured on the base | *pin*: proves the default output is byte-identical |

The existing tests stay unedited and green: `test_each_flag_and_a_clean_citation` (`test_review_verify_citations.py:84-95`),
the no-private-checker assert (`:149`), repeat-run identity (`:230-235`), and the lens tests (`test_review_findings_v2.py:170-172`, `:408-410`).

## 6. Manifest guard

- Gap: the stage walk derives its stages from `mf.STATES` and compares the result with `mf.STATES`
  (`tests/review/test_review_manifest.py:48-59`, `:82-85`), so a change to the tuple would pass.
- New tests in `tests/review/test_review_manifest.py` (all *pins*): 6a `test_stage_tuple_is_pinned`: `mf.STATES`
  equals the literal nine-state tuple (`manifest.py:39-49`). 6b `test_default_manifest_output_is_pinned`: sorted keys
  of `fresh()` (`test_review_manifest.py:32-38`) equal a literal list and `mf.sha256_json(fresh())` equals a constant
  captured on the base (`manifest.py:111-150`). 6c `test_manifest_module_imports_no_findings_module`: `manifest.py`
  imports neither `findings` nor `findings_v2` (today only the standard library, `manifest.py:31-36`; precedent
  `test_review_cluster.py:784`). **Reason:** 6c shows why neither edit can reach manifest output, and keeps it so.
- **The 13 recorded manifests, searched:** no manifest fixture under `tests/` (glob `tests/**/*manifest*.json` is empty).
  31 tracked `.dev/reflect/*/panel/manifest.json` files exist, all with schema `review-panel-manifest/1`; 14 have
  `-shadowNN` names (shadow02 to shadow15; the shadow01 folder has none). The figure "13 recorded runs in .dev/reflect"
  comes from a 2026-11-14 research note
  (`.dev/tasks/to-do/TASK-RESEARCH-review-panel-run2-20261114-075454/reviews/adversarial/reflect-tier2-engine-composition/adversarial/invariant-probe.md:9`),
  which lists none of them. The #917 spec item (`.dev/issues/917/spec-comment-2.md:137`) does not list them either.
  A read-only run on the base found that all 31 pass `mf.validate`.
- **Choice:** no test reads `.dev/reflect`. **Reason:** those are process records that commits like `9c9f8ebc6` trim,
  and no test under `tests/review` reads real `.dev/` data today. Instead, the PR body records the `mf.validate` pass count over the 31
  tracked manifests, run on the base and on the branch tip, and marks the "13 recorded manifests" wording of
  REQ-1041004 **UNVERIFIED as written**, because which 13 is meant is not established. It never invents a list or a fixture.

## 7. Commit and pull request slicing

- Commit 1 `test(review): pin manifest stages, default manifest and default precheck output`: tests 6a to 6c and
  5.3e, with constants captured on the base before any source edit.
- Commit 2 `feat(review): accept the decide finding lens`: `findings_v2.py` plus tests 5.1a to 5.1d and 5.2.
- Commit 3 `feat(review): opt-in hard_fail on the shared citation check`: `findings.py` plus tests 5.3a to 5.3d.
- Commit 4: the `.dev/` records only (`.dev/tasks` always staged, `.dev/issues/1041`, this brainstorm).
- Commits 2 and 3 share no file, so each is reviewed and reverted alone; each passes `uv run pytest tests/review -q`
  by itself and aims for under 150 changed lines.
- One pull request to `integration` on `IronbellyOrg/IronClaude`, through `/sc:pr-submit --monitor 3` after the owner's
  typed go. The body has one section per change, each with its commit hash and diff stat.
- **Body says `Refs #1041`, not `Fixes`.** **Reason:** the issue asked for two pull requests and REQ-1041004 stays
  partly unverified, so the owner decides when to close it.

## 8. Edge cases and risks

- A pin captured after an edit proves nothing. Capture 5.3e and 6b on the base, and name the base commit in a test comment.
- Strict `quote-not-found` can stop a Decide caller on a quoting quirk: files are read with `errors="replace"`
  (`findings.py:182`) and whitespace is flattened (`:194-196`). Accepted, because the default mode stays available.
- `CitationCheckError.failures` holds the caller's citation dicts, not copies (docstring: do not mutate). The shared
  `cache` is filled before the raise, so reusing it after a strict failure gives the same answers.
- A `decide` fingerprint uses the first citation's role (`cluster.py:119-123`, `:134`). A later `PRIMARY_ROLES["decide"]`
  would change the keys of stored `decide` fingerprints, and that change must say so. The issue's drawback ("its
  clustering fingerprint has no primary citation", issue body, Proposed) is wrong: the first citation is used.
- A `decide` line with `reflect_category` or `deviation_class` is still checked by the existing rules
  (`findings_v2.py:111-128`), and nothing new restricts it.
- Findings-v1 callers (`test_review_verify_citations.py:98-141`) take the default path unchanged. Parallel Decide work
  (issue 917) may conflict on `findings_v2.py:39`; resolve by keeping both values. No installed primitive changes, so
  `make sync-dev` mirrors nothing new and nothing from the mirror directory is staged.

## Out of scope

- A `--strict` option or any edit to `verify_cmd.py`; a `decide` entry in `PRIMARY_ROLES`; any fingerprint, cluster or manifest-stage change.
- A new checker module; changes to `check_citation_file`'s signature or advisory contract; new Decide features; the
  reflect contract; tests that read `.dev/reflect` data.
