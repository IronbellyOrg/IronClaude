---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpecRegen1-20261222-053854
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Accept the decide finding kind and add an opt-in hard-fail citation check to the review engine

Source: ./source.md
Goal: The review engine accepts findings whose kind is `decide` and refuses every other unknown kind as before, and the shared citation checker can be asked to fail hard through an opt-in switch while its default stays advisory and `review verify-citations` output stays byte-identical, all guarded by new tests that fail on the untouched code where the change is new.

## Constraints

- Source files that may change: `src/superclaude/cli/review/findings_v2.py` and `src/superclaude/cli/review/findings.py`. Test files that may change: `tests/review/test_review_findings_v2.py`, `tests/review/test_review_cluster.py`, `tests/review/test_review_verify_citations.py`, `tests/review/test_review_manifest.py`. Plan evidence goes under `./artifacts/` of this package. Nothing else is edited.
- Never edited: `src/superclaude/cli/review/verify_cmd.py`, `src/superclaude/cli/review/cluster.py`, `src/superclaude/cli/review/manifest.py`, the body of `check_citation_file` in `findings.py`, anything under `src/superclaude/cli/review/decide/`, anything under `.claude/` or `.dev/reflect/`, and no new module or fixture file is created.
- Advisory stays the default. `review verify-citations` gets no new option.
- File groups for later separate commits, so no task may edit a file outside its group: group A is `tests/review/test_review_manifest.py`; group B is `findings_v2.py`, `tests/review/test_review_findings_v2.py` and `tests/review/test_review_cluster.py`; group C is `findings.py` and `tests/review/test_review_verify_citations.py`. The default-output pin (Task 9) lives in group C because it shares a test file with the strict tests; the design put it in the first commit, and the pull request body records that move and offers the owner the choice.
- Base constants (digests and expected console bytes) are captured once, on the untouched tree, by Task 1 and only when its green-base condition holds. They are written into tests as literals and are never regenerated from changed code.
- New strict tests reach the exception class as `fnd.CitationCheckError` through the module object inside the test body and never by a module-level import, so a run on the untouched source fails inside each test and the other tests in the file still run.
- Evidence files keep only summary and failure lines of test runs, never a whole verbose log.
- The rebase onto `origin/integration`, the commits, the push and the pull request are outside these tasks: the run's submission steps do them after Task 10, using the file groups above. After the rebase those steps re-run the three pins G1, G2 and T9 on the rebased tip, and re-capture a constant only when a diff of its inputs (`manifest.py`, `verify_cmd.py`, the fixtures) between the capture base and the new base shows an upstream change, naming that commit.
- The allowed-files check of the submission steps runs on the staged set (`git diff --cached --name-only`, which must be non-empty) before each commit, and `git status --porcelain` lists untracked files; a list of unstaged changes alone is never accepted as that check.
- Run Python with `uv run`. A test run of a whole suite runs alone, in the background, with nothing else running beside it.

## Phase 1: Baseline on the untouched tree

## Task 1: Run the base gate and capture the base evidence and constants

Work on the untouched checkout (branch head equal to `origin/integration` at `7efa22639`), before any other task edits a file. Run `make sync-dev`, `make verify-sync` and `make lint`, then one full `make test` alone in the background. If the gate is red, first treat it as an environment fault: `make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts that git records as mode 755, then one new full run. A failure that remains must also fail identically on a clean copy of `origin/integration`; list it by test id and say it is not this change's result. Write `./artifacts/base-gate-summary.md` with only the summary and failure lines of each run.

Constants are captured only on a green base for the files that build them: `tests/review/test_review_verify_citations.py` and `tests/review/test_review_manifest.py` must both pass on the untouched tree (run each file and save its summary line in the gate summary). A remaining failure in any other test, shown identical on the clean copy and named, does not stop the capture. A failure inside either of those two files stops this task: write `./artifacts/base-gate-summary.md` with the failing test ids, capture no constant, run no later task, and report blocked.

Create `./artifacts/base-copy.md`: the exact commands that extract a clean copy of the branch head with `git archive HEAD` into a temporary directory outside the repository, then run a named test file against that copy with `PYTHONPATH` set to the copy's `src`, and the one-line check that `superclaude.cli.review.findings.__file__` resolves inside the copy. Later tasks reuse these commands to record that new tests fail on the untouched source.

Write a throwaway script `./artifacts/capture_base_constants.py` (not shipped in any source or test file) that rebuilds, on the untouched tree, the fixtures of `tests/review/test_review_verify_citations.py` and `tests/review/test_review_manifest.py` and prints the constants. Run it and record them in `./artifacts/base-constants.md`: the sha256 of `panel/precheck.json` and the exact console line of the default `review verify-citations` run of the `repo` fixture (cards `r1` and `r2`, output folder `out`); the same two values for the `--coverage` run of `test_a_coverage_linked_finding_is_checked_when_the_context_is_given` (card `r3` added, output folder `out2`); and `mf.sha256_json(fresh())` for the default manifest built by the `fresh()` helper of `tests/review/test_review_manifest.py` (lines 20-38). In the console lines only the `written` path depends on the test's own output folder.

Acceptance criteria:
- `./artifacts/base-gate-summary.md` holds the summary line of `make verify-sync`, `make lint` and the full `make test` on the untouched tree, the summary line of `uv run pytest tests/review/test_review_verify_citations.py -q` and of `uv run pytest tests/review/test_review_manifest.py -q` (both passing), and for any other failing test its id with the proof that it fails identically on the clean copy; it holds no verbose log.
- No constant is captured unless both of those two test files passed on the untouched tree; if either failed, `./artifacts/base-constants.md` does not exist and the task reports blocked.
- `./artifacts/base-constants.md` holds the four precheck and console values and the default-manifest digest, each with the command that produced it, and a second run of the script prints identical values.
- `./artifacts/base-copy.md` holds commands that were run, and the recorded check shows the module path inside the temporary copy.
- No file under `src/`, `tests/` or `docs/` changed in this task (`git status --short` lists only untracked evidence paths).

## Phase 2: Guard the manifest and the recorded runs (group A)

## Task 2: Add the manifest guards G1, G2 and G3 to the manifest test file

Depends on: Task 1

Covers: REQ-1041004

Edit only `tests/review/test_review_manifest.py`. The file already builds stages from `mf.STATES` (lines 48-59 and 84), which cannot notice an edit of the stage tuple, so add three tests that stand on literals. All three pass on today's source.

Add `test_stage_tuple_is_pinned`: `mf.STATES` equals `("frozen", "resolved", "dispatched", "collected", "calibrated", "clustered", "debated", "validated", "published")`, written out literally (`src/superclaude/cli/review/manifest.py:39-49`).

Add `test_default_manifest_shape_is_pinned`: the manifest from `fresh()` has exactly these 15 keys, written out literally: `schema`, `run_id`, `invocation`, `history`, `t2_engine_requested`, `t2_engine_effective`, `frozen`, `input_tree_sha256`, `policy_sha256`, `state`, `stages`, `attempts`, `reviewers_requested`, `reviewers_resolved`, `reviewers_complete` (`manifest.py:121-146`); `schema` is `review-panel-manifest/1`, `state` is `frozen`, `list(stages)` is `["frozen"]`, the `frozen` mapping has exactly the seven names of `FROZEN_FIELDS` written out literally, and `mf.sha256_json(fresh())` equals the literal digest from `./artifacts/base-constants.md`. A comment names where the constant was captured.

Add `test_recorded_shadow_manifests_still_validate` with the 13 directory names below, each read as `.dev/reflect/<name>/panel/manifest.json` from the repository root. Each file must exist, `mf.validate(m)` must return an empty list, and the stage names of the manifest must equal the known stages: `set(m["stages"]) == set(mf.STATES)`, an equality and not a subset check. Use `pytest.skip` only when the folder `.dev/reflect` itself is absent (a source archive or trimmed checkout); a listed file that is missing while the folder exists fails the test. The 13 names, each starting with `pre-TASK-WF-`, are: `detachTheCcsessi-20261102-034618-shadow03`, `addTheSharedCode-20261111-193909-shadow04`, `fixTheScIssueWor-20261104-162205-shadow05`, `authorizedNarrow-20261106-214325-shadow06`, `renameTheScIssue-20261104-174359-shadow07`, `planTheExplicitl-20261110-024937-shadow08`, `implementIronbel-20261104-130647-shadow09`, `implementFrOnb1O-20261023-180618-shadow10`, `implementTheDesi-20261031-182028-shadow11`, `devGuideFenceFix-20261104-204854-shadow12`, `fixIssue412SVeri-20261106-215543-shadow13`, `designOutput-20261111-193642-shadow14`, `analyzeCodegraph-20261111-193557-shadow15`. These are the published shadow manifests that the rule of `scripts/reflect_shadow_exit.py:209-222` selects; the unfinished `shadow02` is not listed.

Acceptance criteria:
- `uv run pytest tests/review/test_review_manifest.py -q` passes and the three new tests are among the passed ones; the third is not skipped in this checkout. The summary line is saved in `./artifacts/t2-manifest-tests.md`.
- The default manifest output, the pinned stage tuple and the 13 recorded manifests are pinned by literals, not by `mf.STATES` or a glob; for each of the 13 the test asserts equality of its stage set with `set(mf.STATES)`, so a published manifest that lost a stage fails the test.
- The literal digest equals the value in `./artifacts/base-constants.md`.
- `manifest.py` is unchanged and no file under `.dev/reflect/` is touched.
- `uv run ruff check tests/review/test_review_manifest.py` is clean.

## Phase 3: Accept the decide finding kind (group B)

## Task 3: Add decide to the accepted kinds and build the refusal text from the tuple

Depends on: Task 1

Covers: REQ-1041001

Edit only `src/superclaude/cli/review/findings_v2.py`. Make `LENSES` (line 39) `("spec", "reflect-pre", "reflect-post", "decide")`, appending so the order and meaning of the three existing values do not change. Replace the literal refusal text at line 109 (`lens must be spec, reflect-pre or reflect-post`) by a string built from the tuple, `"lens must be " + ", ".join(LENSES[:-1]) + " or " + LENSES[-1]`, so the exact text becomes `lens must be spec, reflect-pre, reflect-post or decide`. Leave the mismatch rule (lines 104-106), the `deviation_class` rule (required only for `reflect-post`, lines 111-113) and `_one_of` matching untouched. Do not edit `src/superclaude/cli/review/cluster.py`: `PRIMARY_ROLES` gets no `decide` key because `annotate` falls back to the first citation.

Acceptance criteria:
- A findings-v2 line with lens `decide` validates, and an unknown lens (`post`, `Decide`, a non-string) is still refused with exactly `lens must be spec, reflect-pre, reflect-post or decide`.
- A line lens that differs from the block lens is still refused first with the "differs" text.
- The dependents of `check_finding` still pass unedited: `uv run pytest tests/review/test_review_findings_v2.py tests/review/test_review_card_convert.py tests/review/test_review_cross_caller.py tests/review/test_review_findings.py tests/cli/reflect/test_shadow_skill_contract.py -q`, including `test_lens_argument_must_be_a_lens` and `test_table_row` (the `lens` row) of the findings-v2 test file.
- `git diff` of this task touches only `findings_v2.py`; `uv run ruff check src/superclaude/cli/review/findings_v2.py` is clean.

## Task 4: Add the decide validation tests T1, T2 and T3 to the findings-v2 test file

Depends on: Task 3

Covers: REQ-1041001, REQ-1041002

Edit only `tests/review/test_review_findings_v2.py`; use its existing helpers (`err`, `base`, `line`, `v2report`, `v2.parse_block`). Add `test_decide_line_and_block_validate`: a line with lens `decide` validates; a block lens `decide` with a line that carries no lens validates; a null line lens under a decide block validates; `v2.parse_block(v2report(line(lens="decide")), lens="decide")` has state `complete`. Add `test_lens_tuple_and_refusal_text_are_pinned`: `v2.LENSES` equals the four-entry tuple written out literally, and `post`, `Decide` and a wrong-type lens such as `3` each give exactly the text of Task 3, each set on only one of the line and the block (a differing pair is refused first with the "differs" text). Add `test_decide_line_lens_must_match_block_lens`: a decide line under a spec block and a spec line under a decide block both give a message containing `differs`, and decide under decide gives `None`.

Run the new file against the clean copy described in `./artifacts/base-copy.md` and save the summary and failure lines to `./artifacts/t4-base-fail.md`.

Acceptance criteria:
- `uv run pytest tests/review/test_review_findings_v2.py -q` passes with the three tests included; a `decide` finding line validates and an unknown lens is still refused.
- `./artifacts/t4-base-fail.md` shows all three new tests failing on the untouched source for the stated reason (the lens is refused) and the rest of the file unchanged.
- Existing tests of the file are not edited.
- `uv run ruff check tests/review/test_review_findings_v2.py` is clean.

## Task 5: Add the decide grouping tests T4 and T4b to the cluster test file

Depends on: Task 3

Covers: REQ-1041002

Edit only `tests/review/test_review_cluster.py`. The code under test is `annotate` and `PRIMARY_ROLES` in `src/superclaude/cli/review/cluster.py` (lines 67 and 126-147), which already uses the first citation when the lens has no preferred role. Add `test_decide_finding_uses_first_citation_as_primary`, a characterization test that also passes on the untouched source, with three parameters: a resolved first citation (roles `source` then `spec`) gives primary index 0 and a non-empty fingerprint; an unresolved first citation gives `fp is None`; an anchor-only finding gives no primary citation. It also asserts `"decide" not in cl.PRIMARY_ROLES` and that two decide findings on `src/a.py` lines 10 and 12 with equal refs share one cluster. Add `test_parsed_decide_block_clusters_by_first_citation`: build a real findings-v2 report with lens `decide`, parse it with `parse_block` and then cluster the parsed findings, for a resolved first citation, an unresolved first citation followed by a resolved one, and an anchor-only finding; a block with lens `decide` over lines that carry no lens clusters identically to lines that carry `decide`. Never build a parsed block by hand to skip the validator. Use the existing tests at lines 233 and 274 as the style guide.

Run the file against the clean copy of `./artifacts/base-copy.md` and save summary and failure lines to `./artifacts/t5-base-fail.md`.

Acceptance criteria:
- `uv run pytest tests/review/test_review_cluster.py -q` passes with both new tests included; `cluster.py` is unchanged.
- `./artifacts/t5-base-fail.md` shows the parsed-block test failing on the untouched source at parsing and the characterization test passing there, each labelled.
- The fingerprint rule and `PRIMARY_ROLES` are not changed.
- `uv run ruff check tests/review/test_review_cluster.py` is clean.

## Phase 4: Strict mode of the shared citation check (group C)

## Task 6: Move the citation-list rule into one private helper

Depends on: Task 1

Edit only `src/superclaude/cli/review/findings.py`. `check_anchor_or_citations` (lines 149-161) tests inline that `citations` is a list with 1 to 8 entries and returns `citations must be a list of 1 to 8 citations`. Move that test and message into a private helper `_citation_list_error(citations)` that returns the same message or `None`, and have `check_anchor_or_citations` call it. Every string `check_anchor_or_citations` returns stays exactly as today, including the first member error at line 158. `check_citation_file` (lines 164-198) and `check_finding_citations` are not touched in this task.

Acceptance criteria:
- No behaviour change: the callers of `check_anchor_or_citations` still pass unedited, namely `check_finding` in `findings_v2.py`, `_check_finding` in `findings.py` (the findings-v1 path), and `test_grading_anchor` in `tests/review/test_review_findings_v2.py`; `uv run pytest tests/review/test_review_findings_v2.py tests/review/test_review_findings.py tests/review/test_review_cross_caller.py -q` passes.
- `git diff` shows the helper added and `check_anchor_or_citations` calling it, with the body of `check_citation_file` unchanged.
- `uv run ruff check src/superclaude/cli/review/findings.py` is clean.

## Task 7: Add CitationCheckError and the opt-in hard_fail switch to check_finding_citations

Depends on: Task 6

Covers: REQ-1041003

Edit only `src/superclaude/cli/review/findings.py`. Add `class CitationCheckError(ValueError)` with attribute `failures`, a list of `(number, citation, flag, reason)` tuples in citation order. `str(err)` is a first line `<k> citation(s) failed the strict check` followed by one line per failure, `citation <n>: <flag> (<reason>)`, and for number 0 `citation list: malformed-citation (<reason>)`; it is built from number, flag and reason only and never indexes into a citation, which may be `None` or not a dict.

Change `check_finding_citations(finding, snapshot, root, cache)` (lines 201-214) to `check_finding_citations(finding, snapshot, root, cache, *, hard_fail=False)`. With the default or `hard_fail=False` the function behaves exactly as today. With `hard_fail=True`: first test `finding.get("citations") is None` (not truthiness); absent or `None` returns `[]`. A present value that is not a list, or a list with fewer than 1 or more than 8 entries (including `[]`, `0`, `""`, `False`, `{}`, `"abc"`, `5`), is one failure row `(0, None, "malformed-citation", <message of _citation_list_error>)` with nothing read. For a list of 1 to 8 entries every member is walked: a malformed member (shape error from `check_citation_shape`) becomes a row `(n, member, "malformed-citation", <shape message>)` and is never read; a well-formed member gets its row from `check_citation_file` unchanged. Compute all rows first so the shared `cache` is filled exactly as a default call fills it, then raise one `CitationCheckError` carrying every row whose flag is not `None`; when none is flagged return the same list a default call returns. Do not call `check_anchor_or_citations` in the strict branch, because it returns only the first member error. Add to the docstring: what raises and what it carries, that the cache is keyed by path only so a strict retry after a fix needs a new dict, that `root` must be an absolute resolved path (a relative root reports every citation as `missing-file` with reason `outside-root`), and that an empty `snapshot` flags every citation. Do not edit `check_citation_file`.

Acceptance criteria:
- The switch is opt-in: a call without the keyword, and a call with `hard_fail=False`, return the same rows and fill the cache exactly as before; `verify_cmd.py` line 103 (four positional arguments) is unedited and `review verify-citations` still exits 0 with bad citations.
- `uv run pytest tests/review/test_review_verify_citations.py -q` still passes unedited, including `test_the_shared_check_flags_a_findings_v1_core_finding_with_a_bad_citation` (line 98) and the fixture runs of the command.
- The shared check fails hard when asked for every non-`None` flag (`missing-file` with its three reasons, `out-of-range`, `quote-not-found`) and for malformed citations and lists, and flags only by default.
- `git diff` shows `check_citation_file` unchanged; `uv run ruff check src/superclaude/cli/review/findings.py` is clean.

## Task 8: Add the strict-mode tests T5, T5b, T6, T7, T8, T10 and T11 to the verify-citations test file

Depends on: Task 7

Covers: REQ-1041002, REQ-1041003

Edit only `tests/review/test_review_verify_citations.py`, reusing its fixture `repo` and helpers (`_line`, `_card`, `_run`, `_result`). Reach the class as `fnd.CitationCheckError` through `from superclaude.cli.review import findings as fnd` inside each test body. Every strict call passes `root.resolve()`. Add:
- `test_hard_fail_raises_for_each_defined_problem`, parametrized: not-in-snapshot, outside-root (fixture file `src/link.txt`), not-readable (listed in the snapshot but absent on disk), out-of-range, an empty file (reason `file has 0 lines`), last line plus one, quote-not-found, and a malformed member; each raises and its `failures` row has the expected flag and reason.
- `test_hard_fail_rejects_an_invalid_citation_list`: `[]`, `0`, `""`, `False`, `{}`, `"abc"`, `5` and nine valid citations each give exactly one row `(0, None, "malformed-citation", "citations must be a list of 1 to 8 citations")` in a strict call; eight valid citations pass; absent and `None` return `[]`. In a default call the inputs `[]`, `0`, `""`, `False`, `{}` and `"abc"` return `[]`; `5` raises `TypeError` today and is pinned as such with a comment, not fixed; nine valid citations in a default call return nine rows, one per citation and never `[]`, because the checker has no cap on the list length (`findings.py:208-214`).
- `test_hard_fail_reports_all_failures_and_fills_the_cache`: three bad citations and one good give failure numbers `[1, 2, 3]` in order, the cache equals the cache after a default call, and two malformed members plus one missing file give three rows with the malformed members never read.
- `test_hard_fail_passes_a_clean_finding_unchanged`: a clean finding returns the default call's rows; a citation on the last line and a quote that spans two lines with different whitespace pass in strict mode.
- `test_default_and_explicit_false_only_flag`: default and `hard_fail=False` return the same flagged rows without raising.
- `test_hard_fail_retry_needs_a_fresh_cache`: a strict call on an absent file raises; after the file is written a call with a new dict passes and a call with the old dict still raises.
- `test_unresolved_root_reports_outside_root`, a characterization test (this is the one characterization test this task adds by name): a relative root such as `Path(".")` flags `outside-root`.

Run the file against the clean copy of `./artifacts/base-copy.md` and save summary and failure lines to `./artifacts/t8-base-fail.md`.

Acceptance criteria:
- `uv run pytest tests/review/test_review_verify_citations.py -q` passes with all new tests included; the shared check fails hard when asked and only flags by default.
- `./artifacts/t8-base-fail.md` shows the strict tests failing inside their own bodies on the untouched source (`AttributeError` or `TypeError`) while the other tests of the file still ran, and the characterization test `test_unresolved_root_reports_outside_root` passing there.
- A test written for nine valid citations in a default call expects nine rows, so it passes on the untouched source and on the edited tree.
- Existing tests of the file are not edited.
- `uv run ruff check tests/review/test_review_verify_citations.py` is clean.

## Task 9: Pin the default verify-citations output with the base constants

Depends on: Task 1, Task 7

Covers: REQ-1041003

Edit only `tests/review/test_review_verify_citations.py`. Add `test_default_output_is_byte_identical`, a characterization test that passes on the untouched source. For the default run of the `repo` fixture and for the `--coverage` run of `test_a_coverage_linked_finding_is_checked_when_the_context_is_given` (card `r3`, output folder `out2`), assert that the sha256 of `panel/precheck.json` equals the literal captured in `./artifacts/base-constants.md`, that the console output equals the captured bytes with only the `written` path filled from the test's own output folder (`src/superclaude/cli/review/verify_cmd.py:139-144`), that the cards are unchanged, and that exactly one output file, `precheck.json`, is written. A comment names where the constants were captured. The test passes on the tree edited by Task 7 with literals captured before any edit, which shows the command output on its existing fixtures is unchanged.

Acceptance criteria:
- `uv run pytest tests/review/test_review_verify_citations.py -q` passes and `review verify-citations` output is unchanged on its existing fixtures, proved by literal digests and console bytes.
- The literals equal the values in `./artifacts/base-constants.md` and no value is regenerated from the edited code.
- The same test file run against the clean copy of `./artifacts/base-copy.md` passes this test too, with the summary line saved in `./artifacts/t9-base-pass.md`.
- `uv run ruff check tests/review/test_review_verify_citations.py` is clean.

## Phase 5: Hand-off record

## Task 10: Run the final gate and draft the pull request body

Depends on: Task 2, Task 4, Task 5, Task 8, Task 9

Covers: REQ-1041005, REQ-1041006

Run, after the last edit of Tasks 2 to 9 and changing no file outside `./artifacts/`: `make sync-dev`, `make verify-sync`, `make lint`, then one full `make test` alone in the background, then the focused run `uv run pytest tests/review tests/cli/reflect -q`. Save only the summary and failure lines of each run in `./artifacts/final-gate-summary.md`, one labelled block per command. Compute the file list with `git status --porcelain` (it lists modified and untracked paths, which `git diff --name-only` never does) and compare it with the reconciled list below; record in `./artifacts/allowed-files-check.md` the list, the comparison, and that the literal check of the submission steps, `git diff --cached --name-only`, runs on a non-empty staged set before each commit.

Write `./artifacts/pr-body.md`, the text the pull request submission will use. It names issue 1041 on exactly one line, `Refs IronbellyOrg/IronClaude#1041`, and none of the words close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved appears in a sentence that names the issue. It holds: what each of the three file groups changes and the diff stat per group; the reconciled list of changed files (the two source files, the four test files, the plan package under `.dev/tasks/`, the brainstorm folder `.dev/brainstorms/20261222-034317-decide-engine-module/`), the comparison from `./artifacts/allowed-files-check.md`, and the plain statement that against the issue's old allowed-file list the same output does not pass (it shows `findings.py`); the accepted risk that the owner directed the claim in chat ("Claim issue 1041, full pipeline and submit") but has not recorded approval of the reconciled list; one pull request instead of two, with the offer to move the decide commit into its own pull request; the move of the default-output pin into the third group, with the choice left to the owner; the story's "Decided for this work" block quoted from `.dev/iterations/iteration-4/stories/1041.md`; the plain statement that the change departs from the issue's "under 150 changed lines" estimate; the base-run result and any failure shown identical on the clean copy, from `./artifacts/base-gate-summary.md`; the failing-before evidence files of Tasks 4, 5 and 8; the quoted summary lines of the final gate from `./artifacts/final-gate-summary.md` (sync, verify-sync, lint, the full test run and the focused run); the 13 recorded manifests as met by inference (rule and count, staged list, file history) with the note that identity with the original spec's 13 is inferred; the note that the design's test table first listed nine valid citations as returning an empty list in a default call and that the design copy was corrected; the open review point that the story words name `check_citation_file` while the switch sits on `check_finding_citations`; and what is left for the owner.

Acceptance criteria:
- `./artifacts/final-gate-summary.md` exists and holds, from runs that happened after the last edit, the summary lines of `make sync-dev`, `make verify-sync`, `make lint`, the full `make test` and `uv run pytest tests/review tests/cli/reflect -q`; any failing test is named with the proof it fails identically on the clean copy, and the file holds no verbose log.
- `./artifacts/allowed-files-check.md` exists, lists the changed and untracked paths from `git status --porcelain`, compares them with the reconciled list, states that against the old list the same output does not pass, and states that the staged check `git diff --cached --name-only` must be non-empty and is run by the submission steps before each commit.
- `./artifacts/pr-body.md` exists, holds exactly one issue line and it is the `Refs` line, holds the story's "Decided for this work" block and the departure from the "under 150 changed lines" estimate, and every result quoted in it comes from a run recorded in `./artifacts/`; nothing is reported as passing by inference except the 13-manifest guard, which is labelled inferred.
- The body says the pull request goes through the submit command with the monitor option at level three after the owner's typed go, and that the returned URL must start with `https://github.com/IronbellyOrg/IronClaude/pull/`.
- No file outside `./artifacts/` changed in this task.
