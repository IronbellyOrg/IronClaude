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
