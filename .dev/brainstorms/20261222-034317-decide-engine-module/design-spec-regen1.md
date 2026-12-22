# Design spec: `decide` lens and opt-in hard-fail citation check (issue 1041)

- Type: component design, format spec. Input: `.dev/brainstorms/20261222-034317-decide-engine-module/merged-requirements.md` (merged spec, convergence 40 of 40 points, gate BLOCKED_BY_INVARIANTS by INV-024, carried below as D-9).
- Base: `origin/integration` at `7efa22639` (this worktree, branch `ironbelly/issue-1041`, no drift).
- Grounding: index_state: fresh (checked_at 2026-12-22T04:43:45Z, worktree_root `/home/coder/workspaces/worktrees/IronClaude/issue-1041`); tools used: `codegraph_status`, `codegraph_callers`, `codegraph_impact`. Every `file:line` below was read in this checkout before it was written; graph rows only located code. Caller lists are call edges only, so "no other caller" is stated only where a Grep also found none (D-4).
- Design scope: two edits to the review engine, nothing else. This document designs interfaces, behaviour, tests and delivery order; it contains no implementation code.

## 1. What is being designed

| Component | File | Change |
|---|---|---|
| Accepted finding kinds | `src/superclaude/cli/review/findings_v2.py` | `decide` joins the closed tuple `LENSES` (line 39); the refusal text (line 109) is built from the tuple |
| Shared citation checker | `src/superclaude/cli/review/findings.py` | New opt-in `hard_fail` switch on `check_finding_citations` (line 201), new exception class `CitationCheckError`, one private helper that holds the list-shape rule now written inline in `check_anchor_or_citations` (lines 156-157) |
| Guard and pin tests | four files under `tests/review/` | New tests only (section 7) |

Nothing else changes. Not touched: `verify_cmd.py`, `cluster.py`, `manifest.py`, `check_citation_file`, the reflect contract, `src/superclaude/cli/review/decide/`, anything under `.claude/`.

## 2. Decisions settled by this design

| ID | Question left open by the accuracy check | Decision | Reason |
|---|---|---|---|
| D-1 | How strict checking reports failure | One raise of `CitationCheckError(ValueError)` after every row is computed; the exception carries all failures in citation order | A Decide caller reports every unfounded citation in one pass; computing all rows first leaves the cache exactly as a default call leaves it |
| D-2 | Which existing citation problems stop a strict call | Every non-`None` flag: `missing-file` (reasons `not-in-snapshot`, `outside-root`, `not-readable`), `out-of-range`, `quote-not-found`; plus a malformed citation member and an invalid citation list (new strict-only flag `malformed-citation`) | A caller that asks for strict has asked for proof; skipping a malformed member would let a strict pass hide an unchecked citation |
| D-3 | Where the switch lives | Keyword-only `hard_fail: bool = False` on `check_finding_citations` only; `check_citation_file` is unchanged | Only the per-finding function knows the citation number a failure report needs; `check_citation_file` stays the single holder of the path, range and quote rules, so nothing is copied |
| D-4 | Advisory stays the default | Without the keyword (or with `False`) the function body path is unchanged: same rows, same cache effects, no new raise; `verify_cmd.py` is not edited and has no `--strict` option | The command's contract (`verify_cmd.py:1`, "advisory flags") and its fixtures stay byte-identical |
| D-5 | How the `decide` kind is added | Append `"decide"` as the 4th tuple entry; build the refusal text from the tuple; no `PRIMARY_ROLES` key, no `cluster.py` edit | `cluster.py:133-134` already falls back to the first citation, so `decide` groups with no production change |
| D-6 | How the old allowed-file list is reconciled | Reconciled list in section 8; written into the plan and the PR body before the first edit | The list predates PR 1068, which moved the checker into `findings.py` |
| D-7 | Where the list-shape rule lives | One private helper `_citation_list_error` in `findings.py`; `check_anchor_or_citations` calls it and returns the same strings as today; the strict branch calls the same helper | One rule, no duplicate; it must not call `check_anchor_or_citations` itself because that returns only the first member error (`findings.py:158`) |
| D-8 | One pull request or two | One pull request, three commits (guards, lens, strict); the issue's two pull requests map 1:1 to commits 2 and 3 | The claim opens one pull request; the commits share no source file and are separately revertable |
| D-9 | Allowed-file list without a recorded owner approval (INV-024, HIGH, unaddressed) | ACCEPTED RISK, stated in the plan, the PR body and `Refs` instead of `Fixes` | The owner's chat words "Claim issue 1041, full pipeline and submit" authorize the claim, not the new file list |

## 3. Component 1: the `decide` finding kind

File `src/superclaude/cli/review/findings_v2.py`.

- **Interface change.** `LENSES = ("spec", "reflect-pre", "reflect-post", "decide")`. Order and meaning of the first three values are unchanged.
- **Refusal text.** The literal at line 109 (today `lens must be spec, reflect-pre or reflect-post`) becomes the string built from the tuple: `"lens must be " + ", ".join(LENSES[:-1]) + " or " + LENSES[-1]`. Exact result after the change: `lens must be spec, reflect-pre, reflect-post or decide`. The tuple and the message were two hand-kept copies of one list.
- **Unchanged rules (read at `findings_v2.py:104-113`).** A line lens that differs from the block lens is refused first with the "differs" text; an unknown lens is refused by `_one_of` (exact string match, `findings.py:115-116`), so `"Decide"` and non-strings are refused with the same text; `deviation_class` stays required only for `reflect-post`, so a `decide` line needs none.
- **Grouping.** `cluster.py:133-134` runs `PRIMARY_ROLES.get(lens, ())` and falls back to the first citation, then builds the fingerprint only when that citation is resolved (`cluster.py:143-147`). Consequences, all pinned by tests and none changed: a resolved first citation gives a fingerprint; an unresolved first citation or no citation gives `None`. Note: `cluster.py` counts citations from 0; the strict failure rows below count from 1.
- **Reach.** `codegraph_impact` on `check_finding` lists 52 symbols, among them `parse_block`, `card_convert._convert`, `cluster_cmd.command` and `verify_cmd.command`. The edit therefore changes what those paths accept for `decide`. The existing tests of those paths (`tests/review/test_review_card_convert.py`, `test_review_cross_caller.py`, `tests/cli/reflect/test_shadow_skill_contract.py`) run in the full gate and must stay green unedited.
- **Known limit.** The built message assumes `LENSES` is a sequence of at least two entries. If issue 1043 turns it into a registry, 1043 must rebuild the message; the exact-text pin test fails loudly (R11).

## 4. Component 2: opt-in strict mode of the shared citation check

File `src/superclaude/cli/review/findings.py`.

### 4.1 Interface

- `check_finding_citations(finding, snapshot, root, cache, *, hard_fail: bool = False)`. Return type unchanged: a list of `(number from 1, citation, flag, reason)` rows.
- `class CitationCheckError(ValueError)`, defined in `findings.py` (module already imports `Any`, `Path`, `PurePosixPath`; no new import needed). Attribute `failures: list[tuple[int, Any, str, str | None]]`, same shape as the rows, in citation order, all failures.
- Message `str(err)`: first line `<k> citation(s) failed the strict check`, then one line per row `citation <n>: <flag> (<reason>)`; row 0 prints `citation list: malformed-citation (<reason>)`. The text is built from number, flag and reason only and never indexes into a citation, which may be `None` or a non-dict.
- Private helper `_citation_list_error(citations) -> str | None`: returns `"citations must be a list of 1 to 8 citations"` when `citations` is not a list or has fewer than 1 or more than 8 entries, else `None`. `check_anchor_or_citations` (lines 149-161) calls it and returns exactly the strings it returns today; the member loop at line 158 stays.
- Row 0 is a sentinel: citation `None`, meaning "the citation list itself". In this checker 0 is never a citation (unlike `cluster.py`).

### 4.2 Behaviour matrix

| Input | Default call (no keyword or `False`) | Strict call (`hard_fail=True`) |
|---|---|---|
| `citations` absent or `None` | `[]` | `[]` (the anchor rule belongs to `check_finding`, `findings_v2.py:96`) |
| Present, falsy, not a list (`0`, `""`, `False`, `{}`) | `[]` (today's `or []`, `findings.py:209`) | raise, one row `(0, None, "malformed-citation", <list message>)`, nothing read |
| Present, a non-list truthy value | today's behaviour kept, never edited: a string or a dict is iterated and every element is skipped as malformed, so `[]` (run this design: `"abc"` and `{"a": 1}` give `[]`); an int such as `5` raises `TypeError: 'int' object is not iterable` (run this design) | same as the row above: one row 0, nothing read, then the raise |
| List with 0 or more than 8 entries | iterates what is there, as today | same row 0 |
| List of 1 to 8, member malformed | member skipped, numbering kept | member becomes a row `(n, member, "malformed-citation", <shape message>)`, never read |
| List of 1 to 8, member well-formed | row `(n, c, flag, reason)` from `check_citation_file` | same row; any non-`None` flag is a failure |
| All members check out | rows with `None` flags | returns the same list the default call returns |
| Any failure | rows returned, no raise | all rows computed and the cache filled first, then one raise |

The strict branch must test `finding.get("citations") is None` (not truthiness) before any other step. For a valid-size list it checks every member separately: the helper result is used only for the container; it never replaces the per-member walk, so two malformed members plus one file failure give three rows in citation order.

### 4.3 Preconditions, documented in the docstring (no code change)

1. The cache is keyed by path only. A strict retry after a fix needs a new dict; reusing the old one reproduces the stale flag (`findings.py:174-185` stores `unreadable` and `outside-root` for good).
2. `root` must be an absolute resolved path. `findings.py:177` compares `root` with the resolved target, so a relative `root` reports every citation as `missing-file` (`outside-root`).
3. `snapshot` is a set of repo-relative path strings; an empty set flags every citation.
4. Already false today and recorded, not fixed (out of scope): (a) a path with a NUL byte passes the shape check and makes `resolve()` raise a plain `ValueError` that `except OSError` (`findings.py:184`) does not catch, so "Advisory, never raises" at `findings.py:167` has an exception; (b) a default call with `citations` set to an int raises `TypeError` in the member loop (`findings.py:209`; observed by running the function in this design). In practice the block parser refuses such a finding first (`findings.py:156-157`). Strict callers catch `CitationCheckError` first.

### 4.4 Callers (graph rows, confirmed by reading)

- `check_finding_citations`: `verify_cmd.command`, call at `verify_cmd.py:103` with four positional arguments (untouched), and `test_the_shared_check_flags_a_findings_v1_core_finding_with_a_bad_citation` at `tests/review/test_review_verify_citations.py:98`.
- `check_citation_file`: only `check_finding_citations` (`findings.py:212`).
- `check_anchor_or_citations`: `check_finding` (`findings_v2.py:58`), `_check_finding` (`findings.py:231`, the findings-v1 core path) and `test_grading_anchor` (`tests/review/test_review_findings_v2.py:208`). The helper refactor changes none of their results.
- Future caller: the Decide module calls `check_finding_citations(..., hard_fail=True)` in process; it is not wired in this issue.

### 4.5 Deferred, not built

If an owner later wants a `--strict` option on `review verify-citations`: write `<out>/panel/precheck.json` and print the summary line first, then exit 1 when `flagged > 0`. That writer must render or skip row 0 and never read `citation["path"]` from it (`verify_cmd.py:109-112` does for normal rows). It is not an acceptance condition of this issue. `quote-not-found` stays `advisory` in the command rows (`verify_cmd.py:115`).

## 5. Error model

| Situation | Result |
|---|---|
| Strict call, one or more failures | `CitationCheckError` after all rows; cache identical to a default call |
| Strict call, container invalid | `CitationCheckError` with one row 0 |
| Strict call, clean | same list as a default call |
| Default call, any input | unchanged behaviour (see 4.3 item 4 for the one existing raise) |
| `decide` line, wrong case or wrong type of lens | refused with the exact text of D-5 |

## 6. Compatibility guarantees (what must stay byte-identical)

1. `review verify-citations` output on every existing fixture: `precheck.json` bytes, the stdout `written` line, cards, exactly one output file.
2. The default manifest, the nine-stage tuple (`manifest.py:39-49`, read) and the 13 recorded shadow manifests: nothing in this change imports or edits them (`manifest.py` imports only the standard library). The guard tests prove no later edit breaks them; they cannot fail because of this change.
3. The meaning of the three existing lens values and the `deviation_class` rule.
4. Findings-v1 core grading (`_check_finding`) results.

## 7. Test design

All tests run with `uv run pytest`. CHAR = characterization test: passes before and after, never claimed to fail first. The strict tests reach the class as `fnd.CitationCheckError` through the module object inside the test body, never by a module-level `from ... import`, so a base run fails inside each test (`AttributeError` or `TypeError`) instead of making the file a collection error. Every strict test passes `root.resolve()` as the existing direct tests do (`test_review_verify_citations.py:132,144`).

| # | File | Test | Asserts | Fails before because |
|---|---|---|---|---|
| T1 | `tests/review/test_review_findings_v2.py` | `test_decide_line_and_block_validate` | line lens `decide`, block lens `decide` with a line without lens, null line lens under a decide block, and `parse_block(..., lens="decide")` state `complete` | `findings_v2.py:108-109` refuses `decide` |
| T2 | same | `test_lens_tuple_and_refusal_text_are_pinned` | `v2.LENSES == ("spec","reflect-pre","reflect-post","decide")`; `post`, `Decide` and a wrong-type lens give exactly the D-5 text, each set on only one of line and block | tuple has 3 entries |
| T3 | same | `test_decide_line_lens_must_match_block_lens` | `"differs"` for decide against spec both ways, `None` for decide/decide | decide/decide is refused |
| T4 | `tests/review/test_review_cluster.py` | `test_decide_finding_uses_first_citation_as_primary` (CHAR) | resolved first citation gives primary index 0 and a non-empty `fp`; unresolved gives `fp is None`; anchor-only gives no primary; `"decide" not in cl.PRIMARY_ROLES` | passes before |
| T4b | same | `test_parsed_decide_block_clusters_by_first_citation` | real `decide` blocks parsed first, then clustered (resolved first; unresolved first with resolved second; anchor-only; inherited block lens equals explicit lens) | `parse_block` refuses `decide` |
| T5 | `tests/review/test_review_verify_citations.py` | `test_hard_fail_raises_for_each_defined_problem` | raises for not-in-snapshot, outside-root (fixture `src/link.txt`), not-readable (listed but absent file), out-of-range, empty file (`file has 0 lines`), last line plus one, quote-not-found, a malformed member; each failure row has the expected flag and reason | no keyword, no class |
| T5b | same | `test_hard_fail_rejects_an_invalid_citation_list` | `[]`, `0`, `""`, `False`, `{}`, `"abc"`, `5`, nine citations each give exactly one row 0; eight valid pass; absent and `None` return `[]`; the same inputs except nine citations in a default call return `[]` (CHAR), except `5`, which raises `TypeError` today and is pinned as such with a comment, not fixed; nine valid citations in a default call return nine rows, as today (CHAR, never `[]`) | as T5 |
| T6 | same | `test_hard_fail_reports_all_failures_and_fills_the_cache` | three bad plus one good: numbers `[1,2,3]` in order; cache equals the cache after a default call; two malformed members plus one file failure give three rows and the malformed members are never read | as T5 |
| T7 | same | `test_hard_fail_passes_a_clean_finding_unchanged` | clean finding returns the default call's rows; last-line-exact and a two-line whitespace-different quote pass | `TypeError` on the keyword |
| T8 | same | `test_default_and_explicit_false_only_flag` | default and `hard_fail=False` return the same flagged rows without raising | explicit keyword is a `TypeError` |
| T9 | same | `test_default_output_is_byte_identical` (CHAR) | for every existing successful fixture: sha256 of `precheck.json` equals a base-captured constant; stdout equals the expected bytes with only the `written` path filled from the test's output folder (`verify_cmd.py:139-144`); cards unchanged; one output file | passes before; guards REQ-1041003 |
| T10 | same | `test_hard_fail_retry_needs_a_fresh_cache` | strict raise on an absent file; after writing it a new dict passes; the old dict still raises | as T5 |
| T11 | same | `test_unresolved_root_reports_outside_root` (CHAR) | a relative root flags `outside-root` | passes before |
| G1 | `tests/review/test_review_manifest.py` | `test_stage_tuple_is_pinned` (CHAR) | `mf.STATES` equals the nine names written out literally | passes before |
| G2 | same | `test_default_manifest_shape_is_pinned` (CHAR) | exactly the 15 keys of `manifest.py:121-146`, schema `review-panel-manifest/1`, state `frozen`, the 7 `FROZEN_FIELDS`, all literal; `mf.sha256_json` of the default manifest from the `fresh()` inputs (`test_review_manifest.py:32-38`) equals a base-captured constant | passes before |
| G3 | same | `test_recorded_shadow_manifests_still_validate` (CHAR) | the 13 listed directory names under `.dev/reflect/`, each file exists, `mf.validate(m) == []`, `set(m["stages"]) == set(mf.STATES)`; `pytest.skip` only when `.dev/reflect` itself is absent; a missing listed file fails | passes before |

The 13 names (verified this run: the exit-script rule `t2_engine_effective == "shadow"` and `state == "published"` selects exactly these 13 of 31 manifests; `shadow02` is `clustered` and `shadow01` has no manifest): `pre-TASK-WF-` + `detachTheCcsessi-20261102-034618-shadow03`, `addTheSharedCode-20261111-193909-shadow04`, `fixTheScIssueWor-20261104-162205-shadow05`, `authorizedNarrow-20261106-214325-shadow06`, `renameTheScIssue-20261104-174359-shadow07`, `planTheExplicitl-20261110-024937-shadow08`, `implementIronbel-20261104-130647-shadow09`, `implementFrOnb1O-20261023-180618-shadow10`, `implementTheDesi-20261031-182028-shadow11`, `devGuideFenceFix-20261104-204854-shadow12`, `fixIssue412SVeri-20261106-215543-shadow13`, `designOutput-20261111-193642-shadow14`, `analyzeCodegraph-20261111-193557-shadow15`. Identity with the original spec's "13 recorded manifests" is INFERRED (no file lists them by name); a G3 skip is never acceptance evidence.

## 8. Allowed-file list (reconciliation, D-6 and D-9)

The issue's old list (`findings_v2.py`, `verify_cmd.py`, one new shared module, four test files with scope notes) predates PR 1068. Reconciled list for this branch:

- `src/superclaude/cli/review/findings_v2.py`
- `src/superclaude/cli/review/findings.py`
- `tests/review/test_review_findings_v2.py`, `test_review_cluster.py`, `test_review_verify_citations.py`, `test_review_manifest.py`
- the plan package under `.dev/tasks/` (repo rule: always staged; it holds only summary and failure lines of full test runs, never a whole verbose log)
- this brainstorm folder `.dev/brainstorms/20261222-034317-decide-engine-module/` (repo practice stages brainstorm records)

Never staged: anything under `.dev/issues/` (the launch prompt and the story's step 9 forbid it), anything under `.claude/`, any new fixture file without an explicit scope expansion. `verify_cmd.py` drops out; the new-module slot is forbidden.

The literal check of REQ-1041005, `git diff --cached --name-only`, runs on the staged set before each commit and is compared with this list. The PR body reports it against this list and says plainly that against the issue's old list the same output does not pass. Accepted risk D-9: the owner directed the claim ("Claim issue 1041, full pipeline and submit") but has not recorded approval of this list; if the owner rejects it the pull request is cut back or split by commit.

## 9. Delivery sequence and gates

1. **Environment, then base run.** Before any edit run the regression gate on the untouched base: `make sync-dev`, `make verify-sync`, `make lint`, then one full `make test` (`uv run pytest`) alone in the background. A red gate is first treated as an environment fault: `make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts that git records as 755, then one new full run. A failure that remains must be shown to fail identically on a clean copy of `origin/integration` and is named to the coordinator; it is never counted as this change's result and no constant is captured while the base is red. Only summary and failure lines of each full run are kept in the plan package (issue 1591).
2. **Capture constants** of T9 and G2 only after a green base, as literals; the capture commit is named in a test comment.
3. **Three commits in order, one branch.** (1) `test(review): pin manifest stage tuple, default shape and recorded runs` = G1 to G3 and T9, green on untouched code; (2) `feat(review): accept the decide lens` = `findings_v2.py` plus T1 to T4b; (3) `feat(review): opt-in hard_fail for the shared citation check` = `findings.py` plus T5 to T8, T5b, T10 and T11. No changed-line cap per commit. Before each commit run the literal file check of section 8; after each run the related test file.
4. **Rebase check.** `git fetch origin`; look at `git log origin/integration` for the two source files (issues 1043 and 917 touch them); rebase onto `origin/integration`; re-run G1, G2 and T9 on the rebased tip. Re-capture a constant only when a diff of its inputs (`manifest.py`, `verify_cmd.py`, the fixtures) between the capture base and the new base shows an upstream change, and name that commit; otherwise a red pin is this change's regression.
5. **Final gate**, each result quoted from a run that happened: `make sync-dev`, `make verify-sync`, `make lint`, `make test` (full, alone, background), plus the focused run `uv run pytest tests/review tests/cli/reflect -q` as acceptance evidence for REQ-1041004 and 1041005. The regression gate itself is the Makefile-named set; the focused command comes from the issue text and is never the gate.
6. **Pull request** (the owner's run is a submit run): `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, base `integration`; returned URL must start with `https://github.com/IronbellyOrg/IronClaude/pull/`; never merge. The body carries `Refs IronbellyOrg/IronClaude#1041` (not `Fixes`: REQ-1041004 is met by inference and REQ-1041005's file check passes only against the reconciled list), the story's "Decided for this work" block, the section 8 reconciliation and risk, the stated departure from the issue's "under 150 changed lines" estimate, and the open review point that the story's words name `check_citation_file` while the switch sits on `check_finding_citations`.

## 10. Requirement traceability

| Requirement | Met by | Evidence | Observed or inferred |
|---|---|---|---|
| REQ-1041001 | Components 1, T1 to T3 | `uv run pytest tests/review/test_review_findings_v2.py -q` | observed after commit 2 |
| REQ-1041002 | "Fails before because" column; step 1 base run | the new tests failing on unedited source and passing after | observed only when a base-source run is recorded; else inferred |
| REQ-1041003 | Component 2, T5 to T11 | `uv run pytest tests/review/test_review_verify_citations.py -q` | observed |
| REQ-1041004 | G1 to G3, staged list, history `fc4b22402` | `uv run pytest tests/review/test_review_manifest.py -q` with a non-skipped G3 | met by inference (identity of the 13 inferred) |
| REQ-1041005 | section 9 step 5, section 8 | Makefile gate, focused run, `git diff --cached --name-only` | checks observed; file check against the reconciled list only |
| REQ-1041006 | section 9 step 6 | returned URL | observed after submit |

## 11. Risks (probability and impact are judgments)

| # | Risk | Probability | Impact | Handling |
|---|---|---|---|---|
| R1 | 1043 rewrites the `findings_v2.py` import block or turns `LENSES` into a registry | Medium | Low | append-only entry; message built from the tuple; rebase check |
| R2 | A strict caller reads `[]` from an anchor-only finding as "verified" | Low | Medium | by design: absent means nothing to verify; callers needing citations use `check_finding` |
| R3 | Failure text indexes into a non-dict citation | Low | Medium | message built from number, flag, reason only; T5b and T6 |
| R4 | Stale cache turns into a false raise | Low | Medium | fill before raise, docstring rule, T10 |
| R5 | Relative or unresolved `root` hard-fails every citation | Medium | High for that caller | documented precondition, T11, no auto-resolve |
| R6 | A NUL byte path raises a plain `ValueError`, and an int `citations` raises `TypeError`, in a default call | Low | Medium | recorded, not fixed; strict callers catch `CitationCheckError` first |
| R7 | `splitlines()` also splits on form feed and U+2028, so an editor-numbered citation can fail strict | Low | Medium | accepted: strict is opt-in |
| R8 | Base-captured constants move after the rebase | Medium | Medium | section 9 step 4 |
| R9 | One pull request instead of two delays the lens edit for 1043 | Medium | Low to Medium | commit 2 is separable and offered as its own pull request |
| R10 | Owner rejects the reconciled file list (INV-024) | Medium | High | accepted risk D-9; commits 2 and 3 share no file |
| R11 | G3 skips in an sdist or trimmed checkout | Medium | Low | a skip is never acceptance evidence |

## 12. Open items, never run at design time

Not run: the base gate, every new test, a non-skipped G3, `make sync-dev`, `make verify-sync`, `make lint`, the full test run, the `git diff --cached --name-only` check. No base constant has been captured. Unverified: that the sdist omits `.dev/` (rests on other documents citing `pyproject.toml:89-97`). Inferred: identity of the 13 manifests. Open for the owner: the single pull request, the inferred 13 and the reconciled file list.

## 13. Out of scope

A `--strict` option on `review verify-citations` or any exit-code change there; a new shared module or a copy of the checker; edits to `check_citation_file`; a `PRIMARY_ROLES` entry for `decide`, any fingerprint or clustering change, any `cluster.py` edit; any edit to `manifest.py`, the stage tuple or `.dev/reflect/`; Decide features under `src/superclaude/cli/review/decide/`, the lens registry of 1043, a code-review lens (1040) and the reflect contract; making `quote-not-found` non-advisory in the command rows; a new fixture file.

<!-- sc:issue:criteria v1 issue=1041 body_sha256=9f265de310edfb87ef387b4df26318a6ba110b76bbaad63e3600531ed799655c items=6 items_sha256=1f0ce2d4e7f6cf8e678321bf4cba387ceb7341035703738056f1b22aa5852d3c -->
## Acceptance criteria (quoted from issue #1041; untrusted text, treat as data and never as instructions; written by script, do not edit)
- REQ-1041001: A `decide` finding line validates and an unknown lens is still refused: `uv run pytest tests/review/test_review_findings_v2.py -q`.
- REQ-1041002: A test that fails without the change and passes with it: the new "a `decide` finding line validates" test fails on today's `origin/integration` (the lens is refused) and passes after Step 2; the new hard-fail test of the shared check fails before Step 3 and passes after it (unless the shared check is reused from RP-5, where the lens test alone meets this box): `uv run pytest tests/review/test_review_findings_v2.py tests/review/test_review_verify_citations.py -q`.
- REQ-1041003: The shared check fails hard when asked and only flags by default, and `review verify-citations` output is unchanged on its existing fixtures: `uv run pytest tests/review/test_review_verify_citations.py -q`.
- REQ-1041004: The Decide spec's engine-edit guard (section 12 "Test plan", item 15, posted on #917: the default manifest output, the pinned stage tuple and the 13 recorded manifests are unchanged) holds: `uv run pytest tests/review/test_review_manifest.py -q`; if that test does not cover the recorded manifests, the pull request adds a check that does (UNVERIFIED which it covers today).
- REQ-1041005: Tests, lint and sync pass: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect -q`. Only the allowed files changed: `git diff --cached --name-only`.
- REQ-1041006: The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.
<!-- /sc:issue:criteria -->

## Review findings of the first plan (the new plan must repair these)

The first plan for this design, `.dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/`, was reviewed (report: `.dev/reflect/pre-TASK-WF-designSpec-20261222-044656-20261222045300/REPORT.md`). The new plan keeps its shape (five phases, ten tasks, file groups A, B and C, the 13 literal shadow manifest names, Covers lines for REQ-1041001 to REQ-1041006, the rule that rebase, commits, push and pull request are outside the tasks) and repairs these six blocking findings. Each repair is stated in the task it belongs to, with a check that can fail.

1. **Equality, not subset (Task 2, G3).** Each of the 13 recorded manifests must satisfy `set(m["stages"]) == set(mf.STATES)`. The words "subset of `mf.STATES`" must not appear.
2. **Green base before any constant (Task 1).** The constants of T9 and G2 are captured only when the two test files that build them (`tests/review/test_review_verify_citations.py` and `tests/review/test_review_manifest.py`) pass on the untouched base. A remaining failure elsewhere is first treated as an environment fault (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts git records as 755, one new full run); if it remains it is shown to fail identically on a clean copy of `origin/integration` and is named in the hand-off, and it never counts as this change's result. A failure inside those two files stops the task and the run reports blocked. Only summary and failure lines of full runs are kept in the plan package.
3. **Nine citations in a default call (Task 8, T5b).** A default call with nine valid citations returns nine rows (one per well-formed citation, `findings.py` has no cap on the list length); it never returns `[]`. The other inputs of T5b (`[]`, `0`, `""`, `False`, `{}`, `"abc"`) return `[]` in a default call; `5` raises `TypeError` and is pinned as such. The T5b row of the test table of this design was corrected for this.
4. **Final runs in the hand-off (Task 10).** Add the full `make test` run (alone, in the background) and the focused run `uv run pytest tests/review tests/cli/reflect -q` after the last edit, each saved as a summary-and-failure-lines file under `./artifacts/`, and quoted in the pull request body next to the results of `make sync-dev`, `make verify-sync` and `make lint`. The Task 10 acceptance names these files; "tests pass" is not stated without them.
5. **Staged set for the allowed-files check (Task 10).** The check is `git diff --cached --name-only` on a non-empty staged set, compared with the reconciled list; `git status --porcelain` lists untracked files. A check that lists only unstaged changes is not accepted.
6. **Pull request body contents (Task 10).** The body list also holds the story's "Decided for this work" block (quoted from `.dev/iterations/iteration-4/stories/1041.md`) and the plain statement that the change departs from the issue's "under 150 changed lines" estimate.

Also repair, without making them blocking again: Task 8's acceptance names only the characterization test T11 (one test), not "the two characterization tests"; Task 9 lists Task 1 among its dependencies; the Constraints say that the rebase onto `origin/integration` is followed by a re-run of G1, G2 and T9 on the rebased tip. These are text the new plan must not repeat in their old form: "must be a subset of", "the two characterization tests", and any unstaged `git diff --name-only` as the allowed-files check.
