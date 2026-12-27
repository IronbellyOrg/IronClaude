# Summary: #1413 Severity-rule sentence (12 files) and the user guide still say 2 fix cycles after the cap became 3 (follow-up to #1350)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1413
- Type: bug
- Complexity: complex
- Effort estimate: 5.08 hours
- spec-route: brainstorm — raised by the estimate: Complexity is complex, and every Complex issue goes to brainstorm (the worker wrote: design - Simple work with stated acceptance criteria in Done when.)
- Project status: none - not read (--stage claim)
- Spec evidence: root-cause - Facts and What was tried, checked against the surviving copied sentence and its split test literal.

## In plain words

Background: A shared review instruction still says two repair cycles even though the workflow and the next rule allow three. The issue is partly out of date: 11 instruction files still need correction, the twelfth was deleted, and the guide already says three.
What each answer does: The issue offers three wording choices. "outside the cap of 3 fix cycles" makes the number explicit and matches the current workflow reference. "outside the fix-cycle cap" removes the number and avoids this kind of mismatch later. Leaving the text unchanged keeps the contradiction. No answer to this choice appears in the supplied issue record. The plan must also account for the agent body hash test file, which the issue's original allowed-file list does not include.
Risks: Replacing every mention of two cycles would break the separate release-testing limit. Changing only some copies would fail the test that checks their wording is identical. The three edited agents also have whole-body hash pins, whose refresh must satisfy the existing approval rule. The deleted starter template must not return, and the actual loop budgets must not change.

<!-- estimate:begin -->
## Effort breakdown (worker estimate, not measured)

- p1 | docs | 0.35 hours | src/superclaude/output-styles/pragmatic.md, src/superclaude/agents/rf-qa.md, src/superclaude/agents/rf-qa-qualitative.md, src/superclaude/agents/reflect-reviewer.md, src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md, src/superclaude/rules/prompts/doc_code_analyst_qa_prompt.md, src/superclaude/rules/prompts/documentation_expert_qa_prompt.md, src/superclaude/rules/prompts/recruiting_expert_qa_prompt.md, src/superclaude/templates/documents/agent_template_qa.md, src/superclaude/templates/workflow/01_mdtm_template_generic_task.md, src/superclaude/templates/workflow/02_mdtm_template_complex_task.md | Change the shared sentence together in all 11 surviving instruction files; assume the owner chooses the explicit cap of 3, with unrelated two-cycle limits unchanged.
- p2 | tests | 0.15 hours | tests/skills/test_workflow_remediation.py | Align the wording assertion with the corrected sentence and check the shared-copy tests; assume an assertion adjustment remains necessary, although a literal search no longer finds the old sentence in tests.
- p3 | docs | 0.1 hours | docs/user-guide/commands.md | Correct the plan-repair description to 3 fix cycles without changing the release-testing limit.
- p4 | validation | 0.4 hours |  | Check the old sentence is gone, run the requested focused and skill tests, lint and generated-copy checks, and inspect the allowed-file scope; count active checking time rather than unattended execution or owner wait.
- Total: 1 hours

- Estimate basis: reference class all types, complex (n=5, p50 5.08, range 4.05-6.74 h, snapshot 2026-11-30 bc5a7a4); allowance total_share 0; agent copy: project, identical to a vetted copy
- Estimate check: Total 1 hours is outside the class range 4.05-6.74 h (p25 to p75 of active hours at 900 s)
<!-- estimate:end -->

## What the issue asks for

Make every surviving copy of the shared review sentence agree with the existing three-cycle limit and update the test that pins the old sentence. The original request also included the user guide, but that paragraph was already corrected in commit `51692d3e6`; verify it without changing it again. Keep the separate release-testing limit, review routing, Medium-only pass and final review unchanged. Plan for 11 instruction replacements, the split test literal and the three affected agent body hashes, not the original 12 instruction files plus the guide. The estimate allows about half an hour for the checked plan and wording choice, half an hour for the substitutions and affected test pins, and one hour for focused tests and sync checks; it is not measured runtime.

## Owner answers and coordinator order of 2026-12-26 (these override the text above where they differ)

Relayed by the coordinator of this Run in message `msg_009c5f23e064` (22:08 UTC, 2026-12-26). The owner's words, in chat, 2026-12-26 22:03 UTC, verbatim as relayed: "A4 - d1-b and yes.  Confirm that these are the only locations where the fixed cycle was still listed as two."

- Wording: D1-b. In all 11 instruction files the clause "outside the cap of 2 fix cycles" becomes "outside the fix-cycle cap", with no number. The split test literal in `tests/skills/test_workflow_remediation.py` (lines 3115-3116) is changed to match. The assertion at line 2878 of that file, about the remediation reference, stays.
- The three review agent files (`rf-qa.md`, `rf-qa-qualitative.md`, `reflect-reviewer.md`): yes, they are changed too, and their body hash pins in `tests/agents/test_agent_frontmatter_policy.py` are refreshed. The owner's words above are recorded beside the pins.
- The owner's order to confirm becomes a task of the plan: search the whole repository (not only the sentence) for every statement of a cap of two fix cycles, and list every hit in one artifact with exactly one class each: (a) the sentence in scope; (b) a cap that is two on purpose (for example the fix loop of the release testing command, owner decision D6.6); (c) history that stays (release notes, changelog, test transcripts, dated design records, before-and-after tables); (d) a stale statement of the general review cap that should say 3 or carry no number. A class (d) hit that the plan does not already change is added to the work, or the build stops and asks the coordinator when the hit sits in a file with a pin that may not be refreshed or when its class is unclear.
- The coordinator's own search (22:05 UTC) found the words "2 fix cycles" or "two fix cycles" in 31 files outside `.dev`, the changelog and `docs/testing`, so the owner's question is not confirmed yet.
- A first search by the worker (22:10 UTC, `git grep -n -i -E` for "2 fix cycles", "two fix cycles" and near phrasings, outside `.dev`, `CHANGELOG.md` and `docs/testing`) gives this first reading, which the plan's task must redo and record in full:
  - Class (a): the 11 instruction files and `tests/skills/test_workflow_remediation.py:3115`.
  - Class (b): `src/superclaude/commands/release-testing.md` (lines 4 and 20), `src/superclaude/skills/sc-release-testing-protocol/` (`SKILL.md`, `refs/run.md:46`, `scripts/record.sh`), `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_step_files.py`, `docs/user-guide/commands.md:863`, `docs/developer-guide/release-pipeline.md:119`, `src/superclaude/core/HOW-WE-WORK.md` and its plugin copy, and the decision lines of `docs/designs/sc-release-testing.md` (54, 273, 282, 288, 474).
  - Class (c): `docs/releases/v5.0.0.md`, `docs/getting-started/upgrading.md:575`, `docs/developer-guide/review-severity-rule.md` (lines 5, 43, 54, 55, 69: each says the cap was 2 before 6.4.0), `docs/designs/orchestrator-mode.md:9`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:146`, `tests/skills/fixtures/review_severity_cap_edits.yaml` (its `old:` values), `tests/skills/fixtures/stoprule/spec-panel-armb-base.md:259` (a frozen test base), and the guards that assert the old words are absent (`tests/skills/test_worker_contract.py:5733`, `tests/skills/test_workflow_remediation.py:2989`).
  - Unclear between (c) and (d), for the coordinator to class before any edit: `docs/designs/surgical-remediation.md` (lines 14, 67, 83, 140, 159: a design of 2026-11-17 that states a cap of 2 for the plan repair loop and for the spec panel loop, both of which are 3 today), `docs/designs/sc-release-testing.md` (lines 445, 538, 549, 552: they call the cap of 2 "the repo-wide rule"), and the comment at `tests/audit/test_severity_floor_unweakened.py:50` (it says rule 10 reads "Maximum 2 fix cycles"; the rule says 3 today).
  - No class (d) hit was found in an installed primitive (`src/superclaude/{commands,skills,agents,core,hooks,templates,rules,output-styles}`) beyond the 11 files.
- Not edited, as before: the release-testing loop and its guide line (2 cycles on purpose), the gate tables of the two task templates, and the deleted `skill_template.md` is not recreated.
- All source changes, the test literal and the three pins go in one commit. No source file changes before the coordinator's approval line for the revised plan.
- Coordinator instructions for the submit steps: report to the coordinator before the commit and wait for its word; the pull request names the issue with one line "Refs IronbellyOrg/IronClaude#1413"; the pull request text says the user guide paragraph is at line 1099 and already says 3; focused tests, lint and sync run in the build; a full test run only after the coordinator's word.

## Relevant files and systems (cheatsheet)

Paths below are relative to this checkout, `/home/coder/workspaces/worktrees/IronClaude/Coordinator`.

| Path or system | Why it matters |
|---|---|
| `CLAUDE.md` | Starting file from solved precedent issue #1228, PR #1924. Its source-of-truth and generated-copy rules apply, but it is not a wording-change target. |
| `tests/core/test_project_claude_md_absolute_rules.py` | Starting test from the precedent. It protects project instruction sections, not the shared sentence; no edit or special run is needed for this correction. |
| `src/superclaude/output-styles/pragmatic.md` | Canonical shared wording. The old clause is at line 356, beside the existing three-cycle cap. |
| `src/superclaude/agents/rf-qa.md` | Stale copy at line 109; change the clause only. |
| `src/superclaude/agents/rf-qa-qualitative.md` | Stale copy at line 109; change the clause only. |
| `src/superclaude/agents/reflect-reviewer.md` | Stale copy at line 120; preserve the newer proportional-review grading rules. |
| `src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md` | Stale copy at line 12. |
| `src/superclaude/rules/prompts/doc_code_analyst_qa_prompt.md` | Stale copy at line 28. |
| `src/superclaude/rules/prompts/documentation_expert_qa_prompt.md` | Stale copy at line 29. |
| `src/superclaude/rules/prompts/recruiting_expert_qa_prompt.md` | Stale copy at line 28. |
| `src/superclaude/templates/documents/agent_template_qa.md` | Stale copy at line 162. |
| `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md` | Stale copy at line 645. Its separate gate table already says 3 and must not change. |
| `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md` | Stale copy at line 656. Its separate gate table already says 3 and must not change. |
| `src/superclaude/templates/documents/skill_template.md` | Deleted by PR #1625, not moved. Remove it from the proposed edit set; do not recreate it. |
| `tests/skills/test_workflow_remediation.py` | The style assertion in `test_workflow_wording_states_the_medium_pass` still pins 2 across two adjacent string literals at lines 3115-3116. The remediation-reference assertion at line 2878 already says 3. |
| `tests/skills/test_review_severity_rule.py` | Its ten-file copy list and `test_c_s1_s3_copied_verbatim` force the surviving instruction copies to match the style. Run it; no carrier-list edit is needed. |
| `tests/skills/test_review_severity_mapping.py` | Related regression tests for the severity and Medium-follow-up rules. Keep grading behavior unchanged. |
| `tests/agents/test_agent_frontmatter_policy.py` | Newly identified planning dependency, outside the issue's original allowed list. Lines 326-336 store whole-body hashes for all three edited agents; lines 348-367 enforce them. A minimal implementation needs their refresh with the required approval evidence, not a disabled test. |
| `docs/user-guide/commands.md` | Plan repair at line 1099 already says 3 since 6.4.1. Release testing at line 863 intentionally says 2 cycles and 3 passes. Verify both, change neither. |
| `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` | Authoritative current explanation: 3 blocking repair cycles, with the single Medium pass and final review outside that cap. The plugin copy also already agrees. |
| `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | The executable maximum is already 3. Do not change routing, the repeated-blocker stop or cycle accounting. |
| `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh` | Lines 203-205 explicitly define the separate two-cycle candidate limit. Preserve it and its related skill/reference/test copies. |
| `src/superclaude/pr_submit/` and `src/superclaude/commands/troubleshoot.md` | Separate systems excluded by the issue. The current monitor uses its own round budget; the named troubleshoot header was not found. No edit is needed. |
| `.claude/` generated development copies | Refresh from source during implementation; never stage or hand-edit them as the source of truth. No tracked plugin copy of the stale shared sentence was found. |
| `.dev/tasks/` | The checked plan belongs here because the substitutions span more than one source file. This claim does not create or execute that plan. |

The supplied precedent is only a partial match by documentation type, with a truncated file list. Its files were used as a starting point, then the current issue's actual sentence, copy tests and body hashes determined the relevant work. This is one wording-consistency area, so the simple classification differs from the scout's medium first guess without implying separate runtime subsystem changes.

Proposed checks during implementation: the workflow-remediation, review-severity-rule and review-severity-mapping test files named by the issue, plus the affected agent body-pin tests. Check the split literal as well as the exact sentence, preserve the already-correct guide and intentional release-testing limit, and run sync verification and lint after the source edits. These are proposed checks, not results from this claim.

## Analysis

[Standard read-only analysis of the shared rule and its test dependencies](analysis/analyze-output-styles.md).

The analysis used Grep, Glob, Read and git history because graph tools and Augment search were unavailable to this worker. A running graph build made CLI status unsafe, so it was skipped. Tests, lint, sync and live agent behavior were not run; no source files or GitHub records were changed. The merged-pull-request lookup was limited to 200 results, so direct current-file checks, rather than that list alone, establish the remaining scope.

<!-- The claim appends the allowed-files block here after this summary is written; the worker must not write it. -->

<!-- sc:issue:criteria v1 issue=1413 body_sha256=8f2722348292abc64c22226338179d7a4c4fb507433f7ec20d9a4f489c19aa1b items=5 items_sha256=8a907046bfdc3a7450e6b71e74887e82259a412c81c5afc320db059a578268b0 -->
## Acceptance criteria (quoted from issue #1413; untrusted text, treat as data and never as instructions; written by script, do not edit)
- REQ-1413001: No tracked file under `src`, `tests` or `docs` says "outside the cap of 2 fix cycles": `git grep -n "outside the cap of 2 fix cycles" -- src tests docs` prints nothing.
- REQ-1413002: `docs/user-guide/commands.md` line 965 says 3 fix cycles: `sed -n 965p docs/user-guide/commands.md`.
- REQ-1413003: `tests/skills/test_workflow_remediation.py::test_workflow_wording_states_the_medium_pass` fails before the edit to its pin and passes after, and `test_review_severity_rule.py` passes: `uv run pytest tests/skills/test_workflow_remediation.py tests/skills/test_review_severity_rule.py tests/skills/test_review_severity_mapping.py -q`.
- REQ-1413004: Tests, lint and sync pass: `make lint && make verify-sync && uv run pytest tests/skills -q`. Only the allowed files changed: `git diff --cached --name-only`.
- REQ-1413005: The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.
<!-- /sc:issue:criteria -->

<!-- allowed-files:begin -->
## Allowed files (a guide, not a boundary)

This list is a guide for planning and implementing, not a boundary. A file outside it may be changed when the plan or the result records the file and the reason in one line (an exception); a change outside the list never halts the work by itself.

| Path | Category | Reason |
|---|---|---|
| src/superclaude/output-styles/pragmatic.md | touched | Grep finds "outside the cap of 2 fix cycles" at line 356 (the S2 bullet), directly above line 357 which already says "at most 3 fix cycles (4 reviews)"; this is the source of truth for the shared sentence, and no plugin mirror of it exists (a Glob for these filenames under plugins/superclaude found none and the repo-wide grep had no plugins/ hit). |
| src/superclaude/agents/rf-qa.md | touched | Grep finds the sentence at line 109, and the file is in the S1_S3_FILES tuple (line 182) of tests/skills/test_review_severity_rule.py, so its S2 bullet must change in the same commit as pragmatic.md. |
| src/superclaude/agents/rf-qa-qualitative.md | touched | Grep finds the sentence at line 109 in the "## Review severity rule" section (line 106); the file is in S1_S3_FILES (line 183), and the byte-hash pin in tests/audit/test_severity_floor_unweakened.py covers only the "## Critical Rules" block (line 985 onward), which this edit does not touch. |
| src/superclaude/agents/reflect-reviewer.md | touched | Grep finds the sentence at line 120, and the file is in S1_S3_FILES (line 191) of tests/skills/test_review_severity_rule.py; the scout lists it as changed by merged PR #1629, so re-read before editing. |
| src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md | touched | Grep finds the sentence at line 12, and the file is in S1_S3_FILES (line 187), so its copy of the S2 bullet must change with the others. |
| src/superclaude/rules/prompts/doc_code_analyst_qa_prompt.md | touched | Grep finds the sentence at line 28, and the file is in S1_S3_FILES (line 188) of the verbatim-copy test. |
| src/superclaude/rules/prompts/documentation_expert_qa_prompt.md | touched | Grep finds the sentence at line 29, and the file is in S1_S3_FILES (line 189) of the verbatim-copy test. |
| src/superclaude/rules/prompts/recruiting_expert_qa_prompt.md | touched | Grep finds the sentence at line 28, and the file is in S1_S3_FILES (line 190) of the verbatim-copy test. |
| src/superclaude/templates/documents/agent_template_qa.md | touched | Grep finds the sentence at line 162, and the file is in both S1_S3_FILES (line 184) and S5_FILES (line 196) of the verbatim-copy test. |
| src/superclaude/templates/workflow/01_mdtm_template_generic_task.md | touched | Grep finds the sentence at line 645, and the file is in S1_S3_FILES (line 185); only this shared sentence changes, not the template's own QA-gate cycle tables that keep 2 on purpose (issue non-goal N1). |
| src/superclaude/templates/workflow/02_mdtm_template_complex_task.md | touched | Grep finds the sentence at line 656, and the file is in S1_S3_FILES (line 186); the scout lists it as changed by commit 34fc6af03, so re-read before editing, and leave its own QA-gate tables alone (N1). |
| tests/skills/test_workflow_remediation.py | touched | test_workflow_wording_states_the_medium_pass quotes the old sentence literally at lines 3111-3117 ("...one final review outside the cap of 2 fix cycles." asserted in pragmatic.md), so this literal must be edited to the new wording; line 2878 already asserts "outside the cap of 3 fix cycles" for refs/remediation.md and stays. |
| docs/user-guide/commands.md | touched | The issue names its plan-repair line (filed as line 965), but the current line 1099 already reads "at most 3 fix cycles since 6.4.1, 2 in 6.4.0 and earlier ... a regeneration counts as one", so this may need no edit; verify and leave line 863 ("at most 2 fix cycles (3 passes)", the release-testing loop) untouched per non-goal N1. |
| tests/skills/test_review_severity_rule.py | wording-pin-test | test_c_s1_s3_copied_verbatim (lines 203-210) requires the S1-S3 bullets, read live from pragmatic.md by canonical_rule_bullets (line 79), to appear word for word in every S1_S3_FILES entry (lines 181-192), so all copies must change together; the tuple now holds 10 files, not 11, because src/superclaude/templates/documents/skill_template.md was retired by merged PR #1625 and no longer exists, making the issue's 12-file set 11 today. |
| tests/skills/test_review_severity_mapping.py | wording-pin-test | It imports canonical_rule_bullets from test_review_severity_rule (line 20) and test_medium_tier_follows_the_untouched_s1_s5_bullets (line 117) pins the bullet block after S5 in pragmatic.md; it reads the bullets dynamically so it should pass unchanged, and the issue's "Done when" gate names it explicitly. |
| tests/skills/test_implement_severity_static.py | wording-pin-test | test_p1_output_style_exempts_implement_severity_model (lines 504-516) pins S2 fragments ("never starts a fix pass", "Medium and Note findings are not rechecked in later rounds", "Only blocking findings produce FAIL.") through the same canonical_rule_bullets helper, so the edited S2 sentence must keep those fragments. |
| docs/developer-guide/review-severity-rule.md | wording-pin-doc | Line 30 paraphrases the rewritten exception ("runs one final review outside the cap of S3", a hit for "one final review outside") and lines 24-28 tabulate S1-S5 with pragmatic.md line cites; it carries no "2" for this sentence so it likely stays true, but it documents exactly the wording being rewritten and should be checked. |
<!-- allowed-files:end -->

## Revision 1

- Replaces package: TASK-WF-issueSummaryR2-20261226-220944 (archived under .dev/tasks/archive/TASK-WF-issueSummaryR2-20261226-220944/)
- Review report: .dev/reflect/pre-issueSummaryR2-20261226221327/adversarial/merged-review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
