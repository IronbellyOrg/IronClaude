Add Muse Ember 1.0 to ccsession Tier 4 (issue 523) in commit 1, then rebase MODEL-TIERS.md on Artificial Analysis Intelligence Index v5.0.2 in commit 2. Requirements: @.dev/brainstorms/20261208-ember-tier4-model-tiers-v5/merged-requirements.md. Design with five corrections D-1 to D-5 that override the requirements where they differ: @.dev/brainstorms/20261208-ember-tier4-model-tiers-v5/design.md

The two @ files were expanded inline when the command ran. Their requirement content is copied below (requirements summary of merged-requirements.md as REQ-01 to REQ-14, design section 7 as COR-1 to COR-5). The full files stay at the repo-relative paths named in the prompt.

## Requirements (merged-requirements.md, "Requirements summary")

- REQ-01: ccsession-models.json has "version": "2026-12-08.1" (or the next free .N; see section 6 R4 of that file). The version matches _NAME (models.py:66) and sorts above 2026-11-30.1 and above the versions on origin/master and origin/integration under _version_key (models.py:227-230). (Note: the UTC date of the Part B commit plus .1 sets the date part.)
- REQ-02: In that file, tiers.tier4.models_env is ["T4Model01", "T4Model04", "T4Model02", "T4Model03"], and muse-ember-1.0 is at picker.show index 12 (right after glm-5.4), in picker.one_million_context, and in picker.display_overrides as "Muse Ember 1.0". No ccsession profile is added for Ember.
- REQ-03: src/superclaude/cli/review/data/review-tiers.default.json has version 1.4.0 and tier4 equal to ["gpt-6-luna", "muse-ember-1.0", "claude-haiku-5-5", "grok-4.7"]. tier5c is unchanged.
- REQ-04: No code changes: models.py and the proxy are unchanged, no other tier, window or model changes, nothing under ~/.claude or in the Coder repo is written, and port 4078 is never used.
- REQ-05: The test edits of section 3 are made and the six new tests exist and pass. tests/unit/test_ccsession_tag.py and tests/skills/test_model_alias_policy.py:474 and :484 are not edited.
- REQ-06: The before-and-after JUnit comparison prints nothing except the declared renames of the :455 parameter, and the frozen check shows no difference.
- REQ-07: make lint and make sync-dev && make verify-sync pass, and git diff --stat shows no .claude/ path.
- REQ-08: With no network, models.py tier-resolve tier4 prints PROFILE_CONTEXT=500000 and PROFILE_LABEL=Tier 4: gpt-6-luna, muse-ember-1.0, claude-haiku-5-5, grok-4.7; models.py model-resolve muse-ember-1.0 prints PROFILE_CONTEXT=1000000 with (T4Model04); models.py status shows the new version (bundled).
- REQ-09: One completion call for claude-gw-muse-ember-1.0 through an own-port proxy returns HTTP 200 with model muse-ember-1.0, and the proxy log has the REQUEST, served-model and TIER tier4 lines. The key never appears in a command's arguments, in output or in a saved log. If the call fails, no PR is opened.
- REQ-10: The Part B docs are updated: two places in MODEL-TIERS.md (:46-52 and :103), the skill README.md, docs/reference/review-panel-live7.md, docs/reference/model-aliases.md (with the known-limit note for named Ember) and CHANGELOG.md.
- REQ-11: MODEL-TIERS.md section 2 is split into 2a (v5.0.2) and 2b (v4.3.2); every model appears in exactly one score table; every page read records the index version and the Terminal-Bench version it shows; the checker prints zero mismatches against .dev/tasks/<pkg>/artifacts/v5-evidence.csv.
- REQ-12: Ember's status in MODEL-TIERS.md is Tier 4 from its first appearance. GPT-6.2 Sol and GPT-6.2 Astra are "Candidate (not placed)" with no tier-fit wording.
- REQ-13: Every FALSE-BY-SCORES sentence is left word for word and listed in .dev/tasks/<pkg>/artifacts/false-sentences.md and in the PR description.
- REQ-14: Branch clayphi/model-tiers-v5-ember-tier4 holds two commits in one PR: commit 1 is Part B, commit 2 is Part A. The PR targets integration on IronbellyOrg/IronClaude, is opened only with /sc:pr-submit --monitor 3, and only after the defaults-file re-read and a passing completion call.

Owner constraints that apply to REQ-11 to REQ-13: remove no model, no row and no sentence of the owner's rationale; change no tier except the Ember placement; write no suggested tier changes and no recommendation to remove or replace a model; models not found on v5 keep their old numbers in a separate table labelled v4.3.2; GPT-6.2 Sol and GPT-6.2 Astra are unplaced candidates and are not swapped in for anything.

## Corrections (design.md section 7, override the requirements where they differ)

- COR-1 (D-1): drop CCSESSION_MODELS_REFRESH=0 from the models.py commands of the proof; an empty XDG_CACHE_HOME already guarantees the bundled copy is read (the variable exists only in the ccsession shell script).
- COR-2 (D-2): cleanup compares pgrep -f local-gateway-alias-proxy.py before and after (only the own proxy pid may appear and disappear), not "the process on 4078"; port 4078 is never contacted.
- COR-3 (D-3): the key comes from LITELLM_API_KEY through stdin; if the gateway answers 401, retry once with ANTHROPIC_AUTH_TOKEN, still through stdin.
- COR-4 (D-4): the completion call uses max_tokens 64, not 16 (Ember is a reasoning model); pass criteria stay HTTP 200 and the model field.
- COR-5 (D-5): the TIER log line is written after the response ends, so the proxy log is read only after curl returns.

## Referenced files (repo-relative)

- .dev/brainstorms/20261208-ember-tier4-model-tiers-v5/merged-requirements.md : the merged requirements spec (sections 1 to 7, a decisions table).
- .dev/brainstorms/20261208-ember-tier4-model-tiers-v5/design.md : the design (system picture, data contract, behavior table, test design, proof design, corrections, MODEL-TIERS.md design, risks).
- Origin of the work: IronClaude issue 523 (add muse-ember-1.0 as a Tier 4 model, second place) and the owner's instruction to update MODEL-TIERS.md to Intelligence Index v5.0.2.

## Revision 1 (regenerate route): findings of the first review that the new plan must fix

The first plan (package TASK-WF-addMuseEmber10To-20261208-235543, now archived) was reviewed by /sc:reflect --mode pre (Tier 2, three reviewers, all four blockers found independently). Counts: blocking 4, medium 10, note 13. The routing rule gave regenerate. The new plan must fix every blocking finding and should also fix the medium and note findings, and must not repeat any of them. The review artifacts are under .dev/reflect/pre-TASK-WF-addMuseEmber10To-20261208-235543-20261209000406/ (merged findings: adversarial/adversarial/merged-output.md).

Blocking findings to fix:
- B1: the plan opened the pull request with --body-file; /sc:pr-submit accepts --base, --head, --title and --body only (src/superclaude/commands/pr-submit.md:8, :51, :56). Pass the text with --body and add --base integration.
- B2: the pull-request body task quoted the final comparison of a later task that depended on it (a cycle). Add a gate task that runs the focused tests, the full suite, the comparison, lint, make sync-dev and make verify-sync before the body task; the commit task then only stages and commits.
- B3: the comparison script exited 1 for any test id that passed before and is gone now, but the :455 change in tests/skills/test_model_alias_policy.py makes two passing ids vanish and four more ids appear (Ember joining NAMED_IDS). Give the script an allow-list for the vanished ids and derive the expected new-id set from pytest --collect-only before and after, with no hard-coded counts.
- B4: the final gate ran make verify-sync without make sync-dev after editing the skill's MODEL-TIERS.md; verify-sync diffs the whole skill directory and fails on drift. Run make sync-dev first, in the new gate task, as the last step that changes the tree.

Medium findings to fix:
- M1: the pull request command had no --base integration and no check of the base.
- M2: the four-test filter of Task 5 also selects the existing test_workspace_env_without_t2b_slots_names_the_missing_slot; use the four node ids.
- M3: the model-count check of the table rewrite was wrong; all 29 rows of the HEAD page are inside the 34 evidence models, so the figure is 34.
- M4: no rule said where a model with no section 2 row (Claude Haiku 5.5, GPT-6.1 Terra, Muse Ember 1.0, GPT-6.2 Sol, GPT-6.2 Astra) goes when it has no v5 score.
- M5: do not write an unverified date ("owner decision of 2026-11-12") into MODEL-TIERS.md; write "second place per issue 523".
- M6: the named-Ember proxy test expected the COOLING body unchanged, but the proxy appends a note to the error message (local-gateway-alias-proxy.py:546-567, :1034-1038); assert status 429 and the models called only.
- M7: the Part A stop rule wrote a file that nothing read; report the stop in the final message and make the table task and the pull request task check the file.
- M8: the table checker compared every numeric cell to the evidence, but the v4.3.2 rows have only "not found" evidence; compare v5 tables to the evidence and v4.3.2 rows to the section 2b rows of the page at the commit made by the Part B commit task.
- M9: the rebase branch of the push task left committed evidence and version text stale; after a rebase rerun the gate, cascade any version change to every file that names it, restage .dev/tasks.
- M10: the final full suite runs with the .claude/ copies that make sync-dev created, the baseline ran without them; state the difference and let the compare script report ids that flip.

Note findings to fix (traceability and wording): N1 Task for false sentences must depend on the table rewrite tasks, and the docs task that runs the alias or live7 tests must depend on the two test tasks; N2 update the comments at test_model_alias_policy.py:455, :459-462 and :559-561 that turn false, and say two ids rename; N3 define ./artifacts/ as the artifacts folder of this package; N4 the .dev/brainstorms folder is local and untracked, so the plan must not depend on it being committed (source.md carries the content); N5 a completion call that returns HTTP 200 with the right model but no TIER line is not a pass, record the proxy as the python process and not the uv wrapper, and repeat the not-4078 guard in the gateway-ids task; N6 state what happens when the run crosses UTC midnight; N7 every task carries a Covers line naming REQ and COR ids; N8 the quote column of the evidence file keeps a plain hyphen where a page prints a dash; N9 restage .dev/tasks after writing the pull request link file; N10 record the size and sha256 of the baseline XML (it lives in /tmp); N11 the checker takes a --page argument for the scratch-copy test; N12 and N13 (no test guards MODEL-TIERS.md; host-state preconditions) are listed up front as accepted risks and preconditions.

## Revision 2

- Replaces package: TASK-WF-addMuseEmber10To-20261209-010525 (archived under .dev/tasks/archive/TASK-WF-addMuseEmber10To-20261209-010525/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/model-tiers-v5-ember-tier4/.dev/reflect/pre-TASK-WF-addMuseEmber10To-20261209-010525-20261209010911/merged-findings.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
