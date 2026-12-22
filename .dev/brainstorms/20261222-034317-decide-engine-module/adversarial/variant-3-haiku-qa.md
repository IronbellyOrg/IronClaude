# Requirements specification

## 1. Accepted finding kinds
Background: this change admits Decide findings and adds caller-selected citation failure, without changing existing review results. The main risks are accidental default failures and overstated regression evidence.
**Choice:** append `decide` to the accepted kind tuple and update its refusal text. Reason: this is the smallest complete validation change.
- The accepted tuple shall be `("spec", "reflect-pre", "reflect-post", "decide")`; unknown-kind text shall be exactly `lens must be spec, reflect-pre, reflect-post or decide`.
- A line marked `decide`, an inherited block kind of `decide`, and matching line/block kinds shall validate without requiring `deviation_class`, the change-category field. Unknown kinds still fail. Mismatched kinds retain the existing message naming both values; only the allowed-values message lists all four.
- Evidence: the tuple is at /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/findings_v2.py:39; mismatch, allowed-values and post-review category rules are at /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/findings_v2.py:104-128.
- Search result: searching the source tree for the three-value sequence and `LENSES`, the accepted-kind constant, found only that tuple and refusal text in the review validator. Search again before implementation; unrelated registries and historical documents do not become accepted-kind lists.

## 2. Strict citation checking
**Choice:** add keyword-only `hard_fail: bool = False` to both `check_citation_file`, the one-citation checker, and `check_finding_citations`, the per-finding checker. Reason: existing positional calls keep working and both entry points enforce the same rule.
- Proposed signatures retain the four existing arguments `(citation, snapshot, root, cache)` or `(finding, snapshot, root, cache)` and add `*, hard_fail: bool = False`; return annotations stay unchanged.
- Add `CitationCheckError(ValueError)` in the shared file. It exposes `flag: str` and `reason: str`; its text is exactly `"{flag}: {reason}"`. Strict mode raises on the first failing citation in input order, returns no partial result, and otherwise returns the existing success tuple or rows. Do not accumulate all failures or add a wrapper module.
- Every existing flag is fatal when explicitly strict: `missing-file` for each reason `not-in-snapshot`, `outside-root`, `not-readable`; `out-of-range`; and `quote-not-found`. Reason: unconfirmed quoted evidence cannot pass a requested hard check, even though a quote mismatch is not proof of a false claim.
- Strict mode first reuses `check_citation_shape`, the format validator. Malformed entries raise the same exception with strict-only flag `malformed-citation` and the format validator's exact reason; no read is attempted. The finding checker must not silently skip them when strict.
- For the strict finding entry point, absent/null citations return `[]`; a present non-list or a list outside 1-8 entries raises `malformed-citation` with reason `citations must be a list of 1 to 8 citations`. Other finding fields remain the block parser's responsibility.
- Default mode preserves every tuple, reason, row order, skipped malformed entry and one-based citation number. No new default flags, writes or input mutations. Existing well-formed single-citation input remains the default file checker's contract.
- Evidence: existing format and count rules are /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/findings.py:123-161; flags, success returns and malformed-entry skipping are /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/findings.py:164-214.

## 3. Citation-check command
**Choice:** no command option in this change; strict checking is available only through the shared functions. Reason: the issue requires callable hard failure, not a new command workflow.
- `review verify-citations`, the citation-report command, shall keep its current call without the new argument. Flagged citations still permit exit 0; existing input and coverage errors remain errors. No strict exit code or strict report-writing path is introduced.
- Its existing report, counters, re-read list, console output, card bytes and output-file set shall remain byte-identical for existing fixtures and identical arguments. In particular, quote mismatch rows retain `advisory: true`, the marker for a report-only warning.
- Evidence: shared call and warning marker are /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/verify_cmd.py:96-116; report assembly, serialization and console output are /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/verify_cmd.py:118-145.

## 4. Allowed files
**Choice:** explicitly replace the old optional extraction-file allowance with the existing shared file in the implementation plan. Reason: the checker has already moved; extracting it again would duplicate working rules.
- Production edits are limited to /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/findings_v2.py and /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/findings.py. No command edit is needed.
- Test edits are limited to the four full paths named in section 5. Historical-manifest fixture additions need an explicitly listed source and destination before expanding this allowance. Record this reconciliation, rather than silently treating the stale list as permission.
- Scope discrepancy is recorded in /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/issues/1041/issue-summary.md:46-54; the original allowed-file text is preserved in /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/issues/1041/issue.json:1.

## 5. Tests and acceptance criteria
**Choice:** separate tests that prove new behavior from tests that preserve old behavior. Reason: a regression test can honestly pass before the change; it is not evidence that the feature was absent.
New tests in /home/coder/workspaces/worktrees/IronClaude/issue-1041/tests/review/test_review_findings_v2.py:
- `test_decide_line_and_block_validate`: parameterize explicit, inherited, null/inherited and matching kinds; assert complete parsed blocks, exact four-kind tuple and unchanged input. Fails before because Decide is refused.
- `test_unknown_lens_lists_four_values`: test unknown line and block kinds, including wrong types, against the exact new message. Fails before because the message omits Decide.
- `test_decide_mismatch_and_existing_rules`: reject mismatched kinds; retain post-review category requirements, old kind acceptance, unknown refusal and coverage rules. Regression control, may pass before; existing category and mismatch coverage is /home/coder/workspaces/worktrees/IronClaude/issue-1041/tests/review/test_review_findings_v2.py:160-172.
New test in /home/coder/workspaces/worktrees/IronClaude/issue-1041/tests/review/test_review_cluster.py:
- `test_parsed_decide_uses_first_citation`: parse Decide blocks first; parameterize resolved first citation, unresolved first citation with a resolved second, and anchor-only/no citations. Assert first citation selection, unchanged literal fingerprint when resolved, no fingerprint otherwise, and existing grouping results. Fails before at parsing, not grouping. Never fabricate a valid block to bypass the validator.
- Grouping evidence: first-citation fallback and resolved-only fingerprint are /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/cluster.py:119-154. Do not change production grouping.
New tests in /home/coder/workspaces/worktrees/IronClaude/issue-1041/tests/review/test_review_verify_citations.py:
- `test_strict_shared_check_rejects_each_flag`: exercise both entry points for all three missing-file reasons, line overflow and missing quote; assert exception type, flag, reason and exact text. Fails before because strict arguments are unavailable.
- `test_strict_rejects_malformed_citations`: exercise both entry points with non-objects, bad roles, absolute/drive/traversal paths, boolean/reversed/zero lines, wrong-type and short/long quotes; also test strict finding-list shape/count. Assert structured failure before reading. Fails before because strict arguments are unavailable.
- `test_strict_success_and_cached_failures`: compare strict/default success returns, whitespace-normalized quotes, absent quotes, missing/null citation lists and cached success/failure states; assert strict still raises on a cached problem. Fails before because strict arguments are unavailable.
- `test_strict_stops_at_first_failure`: mixed valid/bad/valid citations raise on the first bad entry without reading later files or mutating the finding. Fails before because strict arguments are unavailable.
- `test_default_check_retains_rows_and_numbering`: compare omitted versus explicit false for both helpers, exact existing reasons and malformed-entry skipping with later index 2. Explicit false fails before because the keyword is unavailable; omitted-call behavior is covered at /home/coder/workspaces/worktrees/IronClaude/issue-1041/tests/review/test_review_verify_citations.py:98-149.
- `test_default_command_matches_frozen_bytes`: freeze pre-change expected report and console bytes independently for every existing successful fixture, using identical arguments; assert exit 0, unchanged cards and exactly one output file. Regression control, passes before; repeat-run identity alone is insufficient. Existing controls are /home/coder/workspaces/worktrees/IronClaude/issue-1041/tests/review/test_review_verify_citations.py:84-95,219-235.
New tests in /home/coder/workspaces/worktrees/IronClaude/issue-1041/tests/review/test_review_manifest.py:
- `test_manifest_states_are_pinned`: compare the stage tuple to the literal sequence in section 6, never a tuple derived from production. Regression control, passes before.
- `test_default_manifest_bytes_are_pinned`: compare saved bytes for fixed inputs, default invocation/history and unchanged engine combinations against pre-change literals, including an independently ordered completed run. Regression control, passes before.
- `test_recorded_manifests_unchanged`: implement section 6's fixed-corpus checks; never skip missing records or substitute generated records. Regression control, expected before/after validation results must match, not necessarily all be empty.
- Current manifest test weakness: /home/coder/workspaces/worktrees/IronClaude/issue-1041/tests/review/test_review_manifest.py:48-59,82-85 derives expected stage order from production rather than an independent literal.
Acceptance: demonstrate the new validation and strict-failure tests fail for the expected missing behavior on the pre-change revision, then pass after their respective commits. Run the four related test files, followed by all review and reflect tests, lint and both sync checks required by the issue. Preserve observed results, not inferred passes.

## 6. Manifest guard
**Choice:** independently freeze generated output and the nine stages, then compare the real published shadow records found below. Reason: changing neither manifest source nor stage tests does not prove historical compatibility.
- Pin exactly `("frozen", "resolved", "dispatched", "collected", "calibrated", "clustered", "debated", "validated", "published")`, the ordered stages at /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/manifest.py:39-49.
- Freeze pre-change output for fixed inputs before either production edit. Constructor defaults and fields are /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/manifest.py:111-150; saved byte format is /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/manifest.py:156-163. Never regenerate expected bytes from the changed implementation.
- Search evidence: filename searches across the repository and fixture listings under /home/coder/workspaces/worktrees/IronClaude/issue-1041/tests/review found no historical manifest fixture set. Content searches in /home/coder/workspaces/worktrees/IronClaude/issue-1041/docs found no identified thirteen-record inventory. Searching /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev did find thirteen published shadow manifests, directly read below; they are not missing.
- The exit collector selects published shadow records and validates them at /home/coder/workspaces/worktrees/IronClaude/issue-1041/scripts/reflect_shadow_exit.py:203-232. Its earlier incomplete record is excluded: /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/reflect/pre-TASK-WF-detachTheCcsessi-20261102-034618-shadow02/panel/manifest.json:125-127 records `clustered`, not `published`.
Published shadow corpus, with state and engine evidence:
- /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/reflect/pre-TASK-WF-detachTheCcsessi-20261102-034618-shadow03/panel/manifest.json:159-161.
- /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/reflect/pre-TASK-WF-addTheSharedCode-20261111-193909-shadow04/panel/manifest.json:138-140.
- /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/reflect/pre-TASK-WF-fixTheScIssueWor-20261104-162205-shadow05/panel/manifest.json:138-140.
- /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/reflect/pre-TASK-WF-authorizedNarrow-20261106-214325-shadow06/panel/manifest.json:159-161.
- /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/reflect/pre-TASK-WF-renameTheScIssue-20261104-174359-shadow07/panel/manifest.json:159-161.
- /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/reflect/pre-TASK-WF-planTheExplicitl-20261110-024937-shadow08/panel/manifest.json:138-140.
- /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/reflect/pre-TASK-WF-implementIronbel-20261104-130647-shadow09/panel/manifest.json:138-140.
- /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/reflect/pre-TASK-WF-implementFrOnb1O-20261023-180618-shadow10/panel/manifest.json:138-140.
- /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/reflect/pre-TASK-WF-implementTheDesi-20261031-182028-shadow11/panel/manifest.json:159-161.
- /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/reflect/pre-TASK-WF-devGuideFenceFix-20261104-204854-shadow12/panel/manifest.json:180-182.
- /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/reflect/pre-TASK-WF-fixIssue412SVeri-20261106-215543-shadow13/panel/manifest.json:159-161.
- /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/reflect/pre-TASK-WF-designOutput-20261111-193642-shadow14/panel/manifest.json:159-161.
- /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/reflect/pre-TASK-WF-analyzeCodegraph-20261111-193557-shadow15/panel/manifest.json:159-161.
- Pin these exact thirteen paths, raw-byte digests and pre-change validation results inside the test, then assert identical bytes/results after each commit, reading without rewriting records. Do not select a moving glob, assert only a count, or call a synthetic set the historical corpus. Confirm the historical inventory matches this discovered set before claiming the criterion fully verified.
- If a required record or its provenance cannot be recovered, complete only the independent stage/default-output checks and mark historical verification blocked with searched locations and missing paths. No placeholder records, passing skips, or claim of full acceptance. Actual byte comparison and validation were not run during this read-only specification task.

## 7. Reviewable changes and pull request
**Choice:** one pull request with two separately reviewable commits, and body text `Refs #1041`. Reason: this run requires one pull request, while historical-corpus provenance and executed acceptance evidence remain unverified.
- Commit 1 delivers the accepted kind, validator tests, parsed grouping test and independent manifest guards. Commit 2 delivers strict shared checking and its tests. Run manifest/default-output guards after each commit; neither commit may depend on the other's production change.
- The body shall disclose the difference from the issue's two-pull-request request, list both commit purposes and give every observed check result. Do not infer a 150-line limit from the issue's explicitly estimated size or drop required tests to meet it.
- Validation/refusal tests satisfy accepted-kind behavior (REQ-1041001); demonstrated before/after failures satisfy change-detection evidence (REQ-1041002); strict/default/report checks satisfy citation behavior (REQ-1041003); section 6 governs manifest compatibility (REQ-1041004).
- Run `make sync-dev`, `make verify-sync`, `make lint` and `uv run pytest tests/review tests/cli/reflect -q`; inspect the staged file list against section 4 and separately identify required task-package records. These are implementation acceptance checks, not work performed by this specification task (REQ-1041005).
- Only after the required submission authorization, use `/sc:pr-submit --monitor 3`, the reviewed submission command, and verify the returned pull-request URL targets the fork, not its parent (REQ-1041006). Never auto-close the issue while a criterion is blocked.
- Acceptance wording is /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/issues/1041/issue-summary.md:70-75; the one-pull-request constraint is /home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/brainstorms/20261222-034317-decide-engine-module/seed-brief.md:27-43.

## 8. Edge cases and risks
**Choice:** preserve existing read rules and stop only explicitly strict callers. Reason: changing evidence interpretation would widen this change beyond its acceptance criteria.
- Snapshot membership precedes disk access; a listed symlink escaping the resolved root is still `missing-file/outside-root`. Use a controlled read failure, not permission bits alone, to test unreadable files reliably under privileged users.
- Add empty-file, last-line-exact, last-line-plus-one and multi-line whitespace quote cases to the parameterized strict tests. Keep replacement decoding, exact snapshot path matching and the current ordering of file/range/quote checks.
- A successful strict call means the supplied citations passed, not that an anchor-only finding has evidence or that all fields are valid. Parse/validate the block separately; strict checking cannot recover findings the parser already rejected.
- Cache contents may change before a strict failure; no rollback is promised. Callers must reuse a cache only for the same resolved root and unchanged snapshot/file view. Test cached failures but do not introduce cross-call filesystem freshness guarantees.
- Existing rules behind these risks are /home/coder/workspaces/worktrees/IronClaude/issue-1041/src/superclaude/cli/review/findings.py:123-214. Strict-only validation must not change default malformed-entry handling.
- Record provenance gaps and actual check failures as blockers to full acceptance, not as new findings to fix in adjacent systems. Discovery of thirteen files is not a test pass.


## Out of scope
- New Decide features, skills, agents, stages or dispatch behavior.
- New citation modules, command options, grouping fingerprints or Reflect contract changes.
- Historical-record repair, invented evidence, unrelated cleanup and changes to this repository outside the single requested specification file.

