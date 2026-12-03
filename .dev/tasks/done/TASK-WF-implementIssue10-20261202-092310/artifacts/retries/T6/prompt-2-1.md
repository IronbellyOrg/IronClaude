4ea42413751239b3c9f16c2bf0d061043474a7a0
Review one task for spec compliance.

Task brief: ## Task 6: Re-grade the ledger and run G-Q1 live, blind-scored, to the written rule

Depends on: Task 4, Task 5

Carry out `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md` exactly as written, with the engine of Tasks 1 to 3 in the working tree. Order: (1) the ledger re-grade of section 3 (two independent graders, disagreements listed, result stored as a new file beside the ledger under `.dev/research/review-panel-unify/rp-10-gq1-results/`); (2) the runs of section 4 on the hand-run rig (`.dev/eval-workspaces/tasklist-review-panel/`, card D7-a): reflect UC-1 Tier 2 with `--t2-engine legacy` and with `--t2-engine panel` (template `@wonsol`) on the same inputs, in alternating shuffled blocks with the recorded seed, each run recording the requested and the observed served model ids, every run on an unserved, substituted or unknown model marked INVALID and re-run; (3) blind scoring with arm labels removed and the key file kept apart until scoring ends; (4) the result file `rp-10-gq1-results/RESULT.md` with the measured cost, the numbers the rule asks for, and exactly one of PASS, FAIL, inconclusive or INVALID. Fable and Tier 0 models are never used. A scorer, grader or reviewer model is never chosen as a silent default; the models are the ones the rule names. If the rule has to change after the first run, stop, record why in `RESULT.md`, and do not count the earlier runs.

Acceptance criteria:
- `.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md` exists, ends with one verdict line `G-Q1: PASS`, `G-Q1: FAIL`, `G-Q1: inconclusive` or `G-Q1: INVALID`, and lists for every run its arm, requested model id, observed model id and score; no counted run has a substituted or unknown model.
- The rule file is unchanged since Task 5's commit (`git diff <that commit> -- .dev/research/review-panel-unify/rp-10-gq1-decision-rule.md` prints nothing), and the key file linking run ids to arms is in the results folder with a timestamp later than the last score file.
- `git status --short` shows nothing outside `.dev/research/review-panel-unify/`, `.dev/eval-workspaces/tasklist-review-panel/` and the package under `.dev/tasks/`.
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
Start sha: 4ea42413751239b3c9f16c2bf0d061043474a7a0
Diff against the start snapshot: diff --git a/.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md b/.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md
new file mode 100644
index 000000000..d8668a2c2
--- /dev/null
+++ b/.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md
@@ -0,0 +1,32 @@
+# G-Q1 result (issue 1007, written 2026-12-02)
+
+Context for a reader with no history. G-Q1 is the quality check that decides whether reflect's default Tier 2 engine may flip from `legacy` to `panel`. Its rule is `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`, committed before this file existed and not changed since. The rule needs 42 live reflect runs and a blind judge. This file reports what could and could not be done.
+
+## What happened
+
+- **No run started: 0 of 42.** Section 4 of the rule defines a run as one fresh headless Claude Code process. The session that executed this plan was launched at a level that blocks starting any other Claude session (its launch guard refused the first attempt to start one). The guard was not worked around. The owner's approval of live runs covers cost, not that mechanism. Evidence, the guard's own refusal text for the one attempt (a command that would have started `claude`): "Launch-level guard: this session was started by /sc:issue --claim at level full --submit. Blocked: starting or messaging another agent or session (claude, ccsession, orca, SendMessage, /sc:issue, a remote subagent, a workflow, a remote trigger)". No run was attempted after that, so the section 6 row "the first scheduled run of an arm is INVALID twice in a row" does not apply and is not claimed. The INVALID verdict rests on two other rows of section 6 that do hold: the ledger re-grade could not run on the pinned models (next bullet), and fewer than 13 valid S1 runs remain in each arm (0 valid runs in each).
+- **The pinned models were not served as pinned.** Section 4 pins the models to the tier file (`src/superclaude/cli/review/data/review-tiers.default.json`, anthropic-only: `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`). In this session the Agent tool takes only the aliases `opus`, `sonnet` and `haiku`, and they resolved to gateway ids: the Opus grader reported `claude-gw-tier1a[1m]` and the Sonnet grader reported `claude-gw-tier1b[1m]`. Sections 3 and 4 make a model the tier file does not pin INVALID, so the ledger re-grade below is kept for information and is not counted. The self-report of a model id is not proof of the served model; the rule counts a run on an unknown identity as INVALID in the same way.
+- **The in-session pilot was not run.** I had planned one panel-arm run on the S1 spec in this session. I did not do it: the aliases would again resolve to gateway ids, so the run could not be counted, and one run cannot produce the 13 valid S1 runs per arm that section 6 requires. The panel engine text is therefore exercised by tests (flag, manifest recipe, panel lint, `@wonsol` resolution) but has not been run end to end by a live reflect run.
+
+## Ledger re-grade (information only, not counted)
+
+File: `.dev/research/review-panel-unify/rp-10-gq1-results/ledger-regrade.json` (`valid: false`). Source ledger `p17/score/ledger-blind.json`, 44 defects, old labels 20 blocking, 19 medium, 5 minor.
+
+| Grader | Blocking | Non-blocking |
+|---|---|---|
+| A (asked for opus, reported `claude-gw-tier1a[1m]`) | 16 | 28 |
+| B (asked for sonnet, reported `claude-gw-tier1b[1m]`) | 10 | 34 |
+
+Final under the rule (blocking only when both agree): 8 blocking, 26 non-blocking, 10 disputed. Disputed for the owner: D03, D05, D08, D12, D27, D28, D32, D33, D38, D40. Both graders found far fewer blocking defects than the old labels (20), which agrees with the intent of the consequence rule.
+
+## Per-run list
+
+None. No run was started, so there is no run, no score, no key (`key.json` is an empty object) and no measured cost. Cost per run: Not known yet.
+
+## Outcome and what it means
+
+- The default stays `legacy`. Task 7 changes no skill file and writes `NO-FLIP.md`. RP-10 closes with the opt-in `panel` engine only, as the rule says for INVALID.
+- This is not evidence that `panel` is worse or better than `legacy`. It is the absence of a valid test.
+- To get a valid result: run section 4 of the rule from a session that may start headless Claude processes and whose `opus`, `sonnet` and `haiku` aliases resolve to the three pinned ids (check with the run's own observed model line), then redo the ledger re-grade on those ids. The rule needs no change for that.
+
+G-Q1: INVALID
diff --git a/.dev/research/review-panel-unify/rp-10-gq1-results/key.json b/.dev/research/review-panel-unify/rp-10-gq1-results/key.json
new file mode 100644
index 000000000..0967ef424
--- /dev/null
+++ b/.dev/research/review-panel-unify/rp-10-gq1-results/key.json
@@ -0,0 +1 @@
+{}
ledger-regrade.json: 44 rows, valid=false; full file at .dev/research/review-panel-unify/rp-10-gq1-results/ledger-regrade.json (not inlined)


Codegraph context
index_state: fresh
checked_at: 2026-12-02T13:14Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1007
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1007
call codegraph only when index_state: fresh, never to widen scope
Q2b: the changed text is Markdown prose and tests; no code symbol changed signature, so no dependents list applies.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md b/.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md
index 344533b3e..d8668a2c2 100644
--- a/.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md
+++ b/.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md
@@ -4,7 +4,7 @@ Context for a reader with no history. G-Q1 is the quality check that decides whe
 
 ## What happened
 
-- **No run started: 0 of 42.** Section 4 of the rule defines a run as one fresh headless Claude Code process. The session that executed this plan was launched at a level that blocks starting any other Claude session (its launch guard refused the first attempt to start one). The guard was not worked around. The owner's approval of live runs covers cost, not that mechanism. The first scheduled run of each arm therefore could not start, which is the INVALID row "the harness cannot run that engine" of section 6.
+- **No run started: 0 of 42.** Section 4 of the rule defines a run as one fresh headless Claude Code process. The session that executed this plan was launched at a level that blocks starting any other Claude session (its launch guard refused the first attempt to start one). The guard was not worked around. The owner's approval of live runs covers cost, not that mechanism. Evidence, the guard's own refusal text for the one attempt (a command that would have started `claude`): "Launch-level guard: this session was started by /sc:issue --claim at level full --submit. Blocked: starting or messaging another agent or session (claude, ccsession, orca, SendMessage, /sc:issue, a remote subagent, a workflow, a remote trigger)". No run was attempted after that, so the section 6 row "the first scheduled run of an arm is INVALID twice in a row" does not apply and is not claimed. The INVALID verdict rests on two other rows of section 6 that do hold: the ledger re-grade could not run on the pinned models (next bullet), and fewer than 13 valid S1 runs remain in each arm (0 valid runs in each).
 - **The pinned models were not served as pinned.** Section 4 pins the models to the tier file (`src/superclaude/cli/review/data/review-tiers.default.json`, anthropic-only: `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`). In this session the Agent tool takes only the aliases `opus`, `sonnet` and `haiku`, and they resolved to gateway ids: the Opus grader reported `claude-gw-tier1a[1m]` and the Sonnet grader reported `claude-gw-tier1b[1m]`. Sections 3 and 4 make a model the tier file does not pin INVALID, so the ledger re-grade below is kept for information and is not counted. The self-report of a model id is not proof of the served model; the rule counts a run on an unknown identity as INVALID in the same way.
 - **The in-session pilot was not run.** I had planned one panel-arm run on the S1 spec in this session. I did not do it: the aliases would again resolve to gateway ids, so the run could not be counted, and one run cannot produce the 13 valid S1 runs per arm that section 6 requires. The panel engine text is therefore exercised by tests (flag, manifest recipe, panel lint, `@wonsol` resolution) but has not been run end to end by a live reflect run.
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md:37 anchor=.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md:69 chk=n,y,n,n family=result-reason fix=Rewrite the line so INVALID rests on the substituted grader models (rule lines 37 and 69); do not call the unattempted runs the INVALID row "the harness cannot run that engine"; record the launch-guard refusal with its evidence or drop it first=A1 origin=new: RESULT.md says the missing runs are the section 6 INVALID row "the harness cannot run that engine", which applies only when an arm's first run is INVALID twice in a row; no run was attempted, and the refused launch is stated with no evidence row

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
