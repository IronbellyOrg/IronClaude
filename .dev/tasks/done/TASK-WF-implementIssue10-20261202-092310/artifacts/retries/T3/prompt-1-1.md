1e77252e2936b950748aef285773f96cb0fe2210
Review one task for spec compliance.

Task brief: ## Task 3: Extend the findings-block brief line to `panel` in `refs/reviewer-spec.md`

Depends on: Task 2

Edit line 39 of `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md` (the `#### `## T1 card excerpt`` section): the extra instruction line is appended when the effective `--t2-engine` is `shadow` or `panel` (SKILL.md section 4.3a), and the closing sentence that the orchestrator writes `persona:`, `model_class:` and `model:` at the top of each saved card says "shadow or panel run". The quoted instruction text between the backticks (starting `End your card with the exact heading line`) is not changed, and "A legacy run's briefs do not carry this line and are unchanged" stays.

Acceptance criteria:
- `uv run pytest tests/cli/reflect/test_shadow_skill_contract.py -q` passes, including `test_the_brief_template_has_exactly_three_sections` and `test_the_reviewer_brief_line_carries_the_schema_and_its_example_parses`.
- `git diff HEAD --stat -- src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md` shows one changed line pair at most, and the line still contains `A legacy run's briefs do not carry this line`.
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
Start sha: 1e77252e2936b950748aef285773f96cb0fe2210
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md b/src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md
index 25ba0bb20..2d2f4bd84 100644
--- a/src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md
+++ b/src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md
@@ -36,7 +36,7 @@ A reviewer brief MUST contain exactly these three sections, in this order:
 
 The slice of the Tier 1 reflection card relevant to **this reviewer's persona**. For example, the `analyzer` reviewer receives the root-cause / deviation section; the `qa` reviewer receives the coverage / acceptance section; the `refactorer` reviewer receives the structural / tech-debt section.
 
-The slice is a verbatim excerpt from `<output>/t1-card.md` — not a paraphrase — with one exception: when the effective `--t2-engine` is `shadow` (SKILL.md §4.3a), one instruction line is appended inside this section, after the excerpt and not as a fourth section: `End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block: JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.` A legacy run's briefs do not carry this line and are unchanged. In a shadow run the orchestrator also writes `persona:`, `model_class:` and `model:` at the top of each reviewer card it saves, where `model:` is copied from `panel/resolution.json` and never from the model the harness reports (SKILL.md §4.3a step 2), so the Stage 2 aggregator can recompute panel parity from the card headers and `panel/resolution.json`.
+The slice is a verbatim excerpt from `<output>/t1-card.md` — not a paraphrase — with one exception: when the effective `--t2-engine` is `shadow` or `panel` (SKILL.md §4.3a), one instruction line is appended inside this section, after the excerpt and not as a fourth section: `End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block: JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.` A legacy run's briefs do not carry this line and are unchanged. In a shadow or panel run the orchestrator also writes `persona:`, `model_class:` and `model:` at the top of each reviewer card it saves, where `model:` is copied from `panel/resolution.json` and never from the model the harness reports (SKILL.md §4.3a step 2), so the Stage 2 aggregator can recompute panel parity from the card headers and `panel/resolution.json`.
 
 #### `## Grounding hunks`
 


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
