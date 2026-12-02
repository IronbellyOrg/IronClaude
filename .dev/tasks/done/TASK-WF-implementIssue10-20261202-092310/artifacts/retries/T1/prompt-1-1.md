c7731d72179cceba720fa26c803b67de7cbe290d
Review one task for spec compliance.

Task brief: ## Task 1: Accept `panel` in the flag line and the engine audit keys

Edit `src/superclaude/skills/sc-reflect-protocol/SKILL.md` in three places. Section 3.1, line 87: the flag reads `--t2-engine legacy | shadow | panel`, the default stays `legacy`, the `"--t2-engine panel ships in Stage 3; use legacy or shadow."` rejection is removed, any other value still STOPs, and the sentence "With `legacy` the panel code is never called" stays. Section 5.4, lines 453 and 454 (`t2_engine_requested` and `t2_engine_effective`): the value lists become `legacy | shadow | panel | null` and the "`panel` is added in Stage 3" remark is dropped; line 455 (`panel_fallback_reason`) now covers a requested `panel` too. Section 9.2, lines 952 to 954 (the `telemetry:` heading comment and the two engine fields): the comment names `--t2-engine shadow` or `panel` and both fields list `legacy | shadow | panel`.

Acceptance criteria:
- `grep -n "ships in Stage 3" src/superclaude/skills/sc-reflect-protocol/SKILL.md` prints no line from sections 3.1, 5.4 or 9.2 (the section 4.3a hits are Task 2).
- `uv run pytest tests/cli/reflect/test_shadow_skill_contract.py tests/cli/reflect/test_panel_contract_lint.py -q` passes: the diff stays inside the allowed sections and the 1.9.0 block still equals the pinned fixture.
- The 3.1 diff touches only lines that contain `--t2-engine`.
Global constraints: - The engine is skill prose, not Python: `src/superclaude/cli/reflect/` holds no `t2-engine` code and imports nothing from `src/superclaude/cli/review/`, and the rejection of `panel` is the sentence at `src/superclaude/skills/sc-reflect-protocol/SKILL.md` line 87. Do not edit `src/superclaude/cli/reflect/runner.py`, `commands.py` or `config.py`; the issue's file list names them but the accuracy check found no engine concept in them.
- Edit `src/superclaude/`, never `.claude/`; run `make sync-dev` to refresh the dev copies. Nothing under `.claude/` or `.dev/issues/` is staged.
- SKILL.md may change only under sections 3.1 (lines that contain `--t2-engine`), 4.3a, 5.4, 9.1, 9.2 and 17.6, because `tests/cli/reflect/test_shadow_skill_contract.py` (`test_skill_changes_are_confined_to_the_allowed_sections`) fails a diff anywhere else. Contract 1.9.0 stays byte-identical: the block pinned by `tests/cli/reflect/fixtures/stable_contract_1_9_0_block.yaml.txt`, `src/superclaude/cli/reflect/contract.py` and `src/superclaude/cli/reflect/panel_lint.py` are not changed. Every panel field goes under `telemetry:`.
- `tests/cli/reflect/test_verdict_mapping.py` is not edited and keeps its 38 tests.
- Plan decision P1, to be written into section 4.3a and shown to the owner in the pull request body (the issue leaves it open): under `panel` the authoritative parts are reviewer selection (the `superclaude review panel resolve` output, cut to N_eff reviewers, anchor first) and findings capture (a findings-v2 block in every reviewer card, parsed, one re-ask). The verdict stays the legacy Wave 4 debate through `sc-adversarial-protocol`, with legacy calibration, evidence gate and contract builder, so `merge_method` keeps its two legal values and no stable field moves. Clustering and the citation pre-check stay flag-only: flagged citations join the evidence-validator re-read set and nothing else.
- Owner decision 2, "yes run live run" (owner, 2026-12-02, relayed by the coordinator): the owner approves running G-Q1 live and flipping the reflect default to `panel` only if G-Q1 passes (card D3-b). This replaces the earlier coordinator limit (no live run, no flip), which is removed. G-Q1 is part of this plan, with its decision rule written first (Task 5); the flip happens only on a pass, inside this issue (Task 7). Live model runs that are part of a plan need no further go (owner, 2026-12-02); cards D7-a (the hand-run rig `.dev/eval-workspaces/tasklist-review-panel/` hosts the evals) and D8-a (the headless-Claude rule covers issue 487 only) already allow them. G-Q2 belongs to issue 1010 (RP-13) and is not run here. G-Q1 never blocks a merge of the engine itself.
- Owner decision d5, "wonsol" (owner, 2026-12-02, relayed by the coordinator): the panel template that reflect's panel engine and spec-panel both resolve is `wonsol` (`src/superclaude/cli/review/data/review-panel.wonsol.json`, slots t5a fixed, t5b random, t5c random). The reflect shadow engine keeps its own `@reflect-pre` template (slots t1b, t4, t1a) and the panel engine does not use it. Read on 2026-12-02 with `superclaude review panel resolve --env anthropic-only --strict-distinct`: `@wonsol` resolves 2 reviewers (claude-sonnet-5-5 on t5a, claude-haiku-5-5 on t5b; t5c has no anthropic-only model) and `@reflect-pre` resolves 3, so the panel engine meets the N=2 floor of reflect section 7.1 but runs 2 reviewers where shadow runs 3 in that environment. `wonsol` is not a `reflect-` template, so the checks of `validate_reflect_profile` in `src/superclaude/cli/review/panel.py` (no Fable model, no Tier 0, at most 3 reviewers) do not run on it and Task 2 states them for the panel engine.
- Plan decision P1 confirmed by the coordinator under the owner's chain rule (2026-12-02): the issue's goal G2 keeps contract 1.9.0 and the legacy verdict unchanged, and a panel-owned verdict would force a contract version change that the issue forbids.
- Earlier owner answers this plan rests on (issue 992, 2026-12-02): D3-b ("D3-B": flip in RP-10 only after G-Q1 passes), D7-a ("D7-A"), D8-a ("D8-A"), D5-a ("D5-A": `wonsol` stays the default panel template and stays provisional; the test `tests/review/test_review_default_template.py` is not edited here).
- Files outside the issue's own list that this plan touches, to be named in the pull request body: `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md`, `tests/cli/reflect/test_shadow_skill_contract.py` (only if the flip happens, to move its pinned default text), `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md` and the G-Q1 results folder `.dev/research/review-panel-unify/rp-10-gq1-results/`.
- Cap: `_REFLECT_MAX_REVIEWERS = 3` at `src/superclaude/cli/review/panel.py` line 73 stays; a panel wider than 3 cannot run in reflect. Keep the diff under 900 changed lines. Post nothing on any issue and delete no worktree or branch.
Start sha: c7731d72179cceba720fa26c803b67de7cbe290d
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-reflect-protocol/SKILL.md b/src/superclaude/skills/sc-reflect-protocol/SKILL.md
index bfdbb11a5..afb4fbaf2 100644
--- a/src/superclaude/skills/sc-reflect-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-reflect-protocol/SKILL.md
@@ -84,7 +84,7 @@ The skill MUST resolve a mode (UC-1 or UC-2) before any wave runs.
 - `--depth quick | standard | deep` — Tier-1-only / Tier-1-then-rubric / force-Tier-2 (see §5)
 - `--tier 1 | 2 | auto` — explicit tier pin (overrides rubric); `auto` is default
 - `--reviewers N` — number of Tier 2 reviewers (2-3; default 3, clamped by `--depth`)
-- `--t2-engine legacy | shadow` — Tier 2 engine for UC-1 (default `legacy`; read only at the start of Wave 3 and only when the final tier is 2; see §4.3a). `panel` is rejected with `"--t2-engine panel ships in Stage 3; use legacy or shadow."`; any other value STOPs. With `legacy` the panel code is never called.
+- `--t2-engine legacy | shadow | panel` — Tier 2 engine for UC-1 (default `legacy`; read only at the start of Wave 3 and only when the final tier is 2; see §4.3a). `panel` runs the shared review panel as the Tier 2 reviewer set (opt-in); any other value STOPs. With `legacy` the panel code is never called.
 - `--output <dir>` — output directory (default `.dev/reflect/<mode>-<slug>-<YYYYMMDDHHMMSS>/`)
 - `--coverage-floor <float>` — optional override of the T1 coverage stop floor (default 0.90; high-safety profile may set to 0.95)
 - `--no-mcp`, `--no-evidence-validator` (debug only; auto-warns), `--remediate` (offer Tier 3: the plan route, `sc:workflow` then `/sc:implement`)
@@ -450,9 +450,9 @@ per_signal_breakdown:
   spec_density: <0-2>
   ambiguity_signals: <0-2>
 escalation_reason: <string>        # human-readable rationale
-t2_engine_requested: legacy | shadow | null  # §4.3a: the --t2-engine value as passed; null when the final tier is 1 (the flag is not read); `panel` is added in Stage 3
-t2_engine_effective: legacy | shadow | null  # §4.3a: the engine that ran; null when the final tier is 1
-panel_fallback_reason: <string> | null  # §4.3a rule D4: why a requested non-legacy engine ran the legacy rotation; null otherwise
+t2_engine_requested: legacy | shadow | panel | null  # §4.3a: the --t2-engine value as passed; null when the final tier is 1 (the flag is not read)
+t2_engine_effective: legacy | shadow | panel | null  # §4.3a: the engine that ran (`legacy` when a requested `panel` or `shadow` fell back); null when the final tier is 1
+panel_fallback_reason: <string> | null  # §4.3a rule D4: why a requested `shadow` or `panel` engine ran the legacy rotation; null otherwise
 ```
 
 The three engine keys are additive audit keys of this artifact, not contract fields; `contract_version` stays 1.9.0.
@@ -949,9 +949,9 @@ handoff_persist_failed: <bool>   # FR-3, retired in 6.1.0: always false, no hand
 type_hierarchy_invoked: false   # constant false since #323 (the type-hierarchy step was removed; kept so the audit-log shape stays stable)
 summarize_changes_invoked: false   # constant false since #323 (no change-summary corroboration exists)
 references_extended_info_used: false   # constant false since #323 (step 4 is a Grep + Read; no extended-info call)
-telemetry:   # Stage 2 panel fields (§4.3a, `--t2-engine shadow`); nest them here, never at the top level of the contract
-  t2_engine_requested: legacy | shadow
-  t2_engine_effective: legacy | shadow
+telemetry:   # panel fields (§4.3a, `--t2-engine shadow` or `panel`); nest them here, never at the top level of the contract
+  t2_engine_requested: legacy | shadow | panel
+  t2_engine_effective: legacy | shadow | panel
   panel_fallback_reason: <string> | null
   t2_floor_unmet: <bool>   # rule D3 under `shadow`: telemetry only (no degraded_components entry, no status change, no banner)
   identity_source: observed | requested-pinned


Codegraph context
index_state: fresh
checked_at: 2026-12-02T13:14Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1007
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1007
call codegraph only when index_state: fresh, never to widen scope
Q2b: the changed text is Markdown prose and tests; no code symbol changed signature, so no dependents list applies.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
