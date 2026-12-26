Deliverable 2 of issue 1793 (IronbellyOrg/IronClaude): the codegraph evaluation for /sc:auggie-review, on the text as merged in pull request 1872 (commit e3eef690b). Scope is ONLY requirements FR-2.1 to FR-2.9 of .dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md (section 'Deliverable 2: codegraph', lines 421-450) and line 239 plus REQ-1793005 (line 262) of .dev/issues/1793/design-spec-r2.md. Order is fixed: (1) write the frozen cases, expected findings, scoring, candidate inputs and adoption rule with a hash before any comparison (fault case and control case in one throwaway repository in a temporary directory with a fresh index; outline case on one real file over 800 lines); (2) the comparison without a model (callers query vs impact list vs git grep against the known true callers; lines read with and without an outline); (3) model runs only if the callers query shows a true caller that the other two sources miss, sized first (four manual runs at standard depth on one model, never tests, no GLM model, never two seats of the same large model in one panel) and only after the coordinator's own go; (4) apply the adoption table of FR-2.5 and build only what qualifies; if nothing qualifies the saved evaluation record is the deliverable and no feature is added; (5) FR-2.6 decision on skipping the impact call when checkout_is_reviewed is no; FR-2.7 and FR-2.8 static checks in tests/commands/test_auggie_review_engine.py that both conditions (checkout_is_reviewed yes and index_state fresh) and the fallback for every other state are in src/superclaude/skills/sc-auggie-review-protocol/SKILL.md and src/superclaude/agents/auggie-reviewer.md; FR-2.9 tool list of the agent unchanged. Constraints: no new dependency, nothing installed, the auggie program is never called, the review command builds no index, the evaluation record is saved under .dev/issues/1793/ and generated records over 1000 lines stay out of git, one commit, pull request through /sc:pr-submit --monitor 3 with one line Refs IronbellyOrg/IronClaude#1793, never merge. Deliverable 3 and the GLM review follow-ups are out of scope.

## Regeneration 1

This source replaces the plan package `TASK-WF-deliverable2OfIs-20261225-181602`, whose first review (report `.dev/reflect/pre-deliverable2-20261225182112/REPORT.md`) failed with 15 blocking findings. The new plan must repair every blocking finding below. The ids are the report's.

Blocking findings to fix:

- M1: codegraph callers were counted only after the call-line check, which drops a caller that calls through a second name. Score the raw rows against the frozen list of true callers and record three states (absent, returned but rejected by the check, returned and confirmed); the record says that the rule the build task would add has the same limit.
- M2: the model runs had no written text for "the addition". Freeze, before the hash, the exact temporary instruction the "with" runs add, and which finding set decides adoption.
- M3: the model runs could not start: the installed review skill is the old one and checks for the `auggie` program, nothing may be installed, and the throwaway repository has no `origin`. State how the merged skill text is loaded and one search state, the same for all four runs, checked before the record states a run size.
- M4: the runs were not blind. Each run starts in a fresh context on a fresh copy that holds neither the frozen file nor another run's output.
- M5: the model-run task could not pass its own check without a go. It stays open until a go or a refusal arrives; a refusal is recorded as no-build (not measured).
- M6: the index was built on the base commit and the changes were applied afterwards. Apply each change first and build the index on the changed state, one working copy per case from the one frozen repository, and say that the evaluation worker, not the review command, builds it. Say how this fits "the same repository" of FR-2.2.
- M7: the review's existing impact call was never run before the record had to judge it. The comparison task also runs that call on the fault case and saves the fields the review reads.
- M8: the fallback check asked for words the skill does not hold and forbade the edit; the agent file says "Grep and Read" and its text is pinned by a hash set with the owner's yes. Allow the skill sentence to be reworded, and let the agent check accept the agent's present wording.
- M9: the outline case had no blind selection step. Freeze a repeatable selection step, and say how "no finding lost" is judged or that it is not measured.
- M10: the trigger of the model runs said "true broken caller" in two places; the requirement says "true caller". Use the requirement's words everywhere.
- M11: the scoring was not defined well enough for two workers to get the same numbers. Freeze the unit (a caller is a named function that holds a call line), the exact form of the second name, that every call sits inside a named function, when each source has found a caller, and which rows the call-line check applies to.
- M12: the control case named no changed function and no true callers. Name them, and say what the control row holds when no model run happens.
- M13: a check that asserts absence cannot be shown to fail by removing text. Show it by inserting the forbidden text.
- M14: the worker test file and the impact test file must be shown unchanged.
- M15: the record was moved away from `.dev/issues/1793/` without approval. Write it where the source says and keep a tracked copy in the package.

Medium findings of that review, as text the new plan must not repeat:

- M16: the model-run task reused the temporary directory of the comparison task after a wait of unknown length.
- M17: the decision on skipping the impact call rested on "its output is then thrown away", although for a local diff the deciding value is known only after the comparison of Wave 3 and the degraded list is copied to the audit log in every case.
- M18: the tool-list check read the agent's `tools:` line only and not the skill's own `allowed-tools` line.

## Revision 1

- Replaces package: TASK-WF-deliverable2OfIs-20261225-185726 (archived under .dev/tasks/archive/TASK-WF-deliverable2OfIs-20261225-185726/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/reflect/pre-deliverable2-r2-20261225190500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-deliverable2OfIs-20261225-193454 (archived under .dev/tasks/archive/TASK-WF-deliverable2OfIs-20261225-193454/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/reflect/pre-deliverable2-r3-20261225194500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
