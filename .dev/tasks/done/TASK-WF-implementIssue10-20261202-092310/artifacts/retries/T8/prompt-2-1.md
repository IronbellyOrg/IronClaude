faa8e6012b5940f1c4767893828f540dc14dd2a9
Review one task for spec compliance.

Task brief: ## Task 8: Run the G-A gate and write the pull request body paragraph

Depends on: Task 4, Task 7

Run the G-A gate from the repo root in this order and save the combined output to `./artifacts/g-a.log`: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`, then `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`. Also run `git diff origin/integration -- src/superclaude/cli/reflect/contract.py src/superclaude/cli/reflect/panel_lint.py` (G-contract) and `git diff --stat origin/integration` and save both to `./artifacts/g-contract.log`. Write `./artifacts/pr-body-notes.md` with the text the pull request body needs: what changed (the SKILL.md edits, the reviewer-spec line, the new test file, the decision-rule file, the results folder, and the flip or `NO-FLIP.md`), Plan decision P1 (confirmed by the coordinator) and the owner decisions d5 "wonsol" and decision 2 "yes run live run" in the owner's words with the date 2026-12-02, the files outside the issue's list and why, a line `G-Q1: <verdict> (rule: .dev/research/review-panel-unify/rp-10-gq1-decision-rule.md, result: .dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md); default engine: <legacy|panel>` filled from `RESULT.md`, the sentence that the flip changes every `/sc:workflow` run when the default is `panel`, and the G-A result with the integration commit it ran on.

Acceptance criteria:
- `./artifacts/g-a.log` shows `make sync-dev` and `make verify-sync` exit 0 with no drift, `make lint` clean, pytest with zero failures and zero errors (RP-1's record at `ef96fe409` was 1326 passed, 1 skipped), and the `grep -c` line printing at least 38.
- `./artifacts/g-contract.log` shows no diff for `contract.py` and `panel_lint.py`, and the stat lists only: `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md`, `tests/cli/reflect/test_panel_engine.py`, `tests/cli/reflect/test_shadow_skill_contract.py` (only after a flip), `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`, the folder `.dev/research/review-panel-unify/rp-10-gq1-results/`, any run folder under `.dev/eval-workspaces/tasklist-review-panel/` and the package under `.dev/tasks/` (plus the `.claude/` copies, which are ignored).
- `./artifacts/pr-body-notes.md` contains a line starting `G-Q1:` whose verdict equals the last line of `RESULT.md`, the words `wonsol` and `yes run live run`, and the date 2026-12-02.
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
Start sha: faa8e6012b5940f1c4767893828f540dc14dd2a9
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log
new file mode 100644
index 000000000..64ca009f4
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log
@@ -0,0 +1,22 @@
+G-A gate run 2026-12-02T13:45:09Z on 6458cd615 (origin/integration 213dea054, an ancestor of HEAD)
+== make sync-dev
+exit=0
+   Hooks:     20 files
+   Templates: 52 files
+== make verify-sync
+exit=0
+
+✅ All components in sync.
+== make lint
+exit=0
+Running linter...
+uv run ruff check .
+All checks passed!
+== pytest
+exit=0
+    with cli_runner.isolated_filesystem() as fs:
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+================= 1337 passed, 1 skipped, 5 warnings in 55.17s =================
+== grep -c def test_ test_verdict_mapping.py
+38
diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
new file mode 100644
index 000000000..566464458
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
@@ -0,0 +1,83 @@
+== G-contract: diff of contract.py and panel_lint.py against origin/integration (lines; 0 = no diff)
+0
+== changed paths against origin/integration, outside the task package
+.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md
+src/superclaude/skills/sc-reflect-protocol/SKILL.md
+src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md
+tests/cli/reflect/test_panel_engine.py
+== untracked paths (not staged), outside .dev/issues
+.dev/research/review-panel-unify/rp-10-gq1-results/NO-FLIP.md
+.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md
+.dev/research/review-panel-unify/rp-10-gq1-results/key.json
+.dev/research/review-panel-unify/rp-10-gq1-results/ledger-regrade.json
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/probe-1-1.md
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/prompt-1-1.md
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/prompt-2-1.md
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/q0-head
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/review-1.md
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T7/prompt-1-1.md
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T7/q0-head
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/q0-head
+== changed paths whose first segment is the dot-claude folder (count)
+0
+
+== git diff --stat origin/integration (literal output, tracked and staged files)
+ .../review-panel-unify/rp-10-gq1-decision-rule.md  |  93 ++++
+ .../rp-10-gq1-results/NO-FLIP.md                   |   1 +
+ .../review-panel-unify/rp-10-gq1-results/RESULT.md |  32 ++
+ .../review-panel-unify/rp-10-gq1-results/key.json  |   1 +
+ .../rp-10-gq1-results/ledger-regrade.json          | 363 ++++++++++++++
+ .../TASK-WF-implementIssue10-20261202-092310.md    | 125 +++++
+ .../artifacts/codegraph-grounding.md               |  41 ++
+ .../artifacts/codegraph.md                         |   4 +
+ .../artifacts/g-a.log                              |  22 +
+ .../artifacts/g-contract.log                       |  26 ++
+ .../artifacts/pr-body-notes.md                     |  34 ++
+ .../artifacts/reflect-1/REPORT.md                  |  34 ++
+ .../artifacts/reflect-1/return-contract.yaml       |   6 +
+ .../artifacts/retries/T1/prompt-1-1.md             |  96 ++++
+ .../artifacts/retries/T1/q0-head                   |   1 +
+ .../artifacts/retries/T2/notes.md                  |   2 +
+ .../artifacts/retries/T2/prompt-1-1.md             | 118 +++++
+ .../artifacts/retries/T2/q0-head                   |   1 +
+ .../artifacts/retries/T3/prompt-1-1.md             |  71 +++
+ .../artifacts/retries/T3/q0-head                   |   1 +
+ .../artifacts/retries/T4/prompt-1-1.md             | 300 ++++++++++++
+ .../artifacts/retries/T4/q0-head                   |   1 +
+ .../artifacts/retries/T5/advice-3-a.md             |  24 +
+ .../artifacts/retries/T5/advice-3-b.md             |  24 +
+ .../artifacts/retries/T5/approach-2.md             |   7 +
+ .../artifacts/retries/T5/attempt-2.diff            | 349 ++++++++++++++
+ .../artifacts/retries/T5/extras-2.log              |   4 +
+ .../artifacts/retries/T5/notes.md                  |   3 +
+ .../artifacts/retries/T5/probe-1-1.md              |  16 +
+ .../artifacts/retries/T5/probe-2-1.md              |   8 +
+ .../artifacts/retries/T5/prompt-1-1.md             | 396 ++++++++++++++++
+ .../artifacts/retries/T5/prompt-2-1.md             | 422 +++++++++++++++++
+ .../artifacts/retries/T5/prompt-2-2.md             | 466 ++++++++++++++++++
+ .../artifacts/retries/T5/prompt-3-1.md             | 520 +++++++++++++++++++++
+ .../artifacts/retries/T5/q0-head                   |   1 +
+ .../artifacts/retries/T5/repair-2-1.md             |   4 +
+ .../artifacts/retries/T5/revert-2.done             |   1 +
+ .../artifacts/retries/T5/revert-2.log              |   6 +
+ .../artifacts/retries/T5/review-1.md               |   7 +
+ .../artifacts/retries/T5/review-2.md               |  10 +
+ .../artifacts/retries/T5_brief-3.md                |  22 +
+ .../artifacts/retries/T6/probe-1-1.md              |   8 +
+ .../artifacts/retries/T6/prompt-1-1.md             | 105 +++++
+ .../artifacts/retries/T6/prompt-2-1.md             | 119 +++++
+ .../artifacts/retries/T6/q0-head                   |   1 +
+ .../artifacts/retries/T6/review-1.md               |   5 +
+ .../artifacts/retries/T7/prompt-1-1.md             |  66 +++
+ .../artifacts/retries/T7/q0-head                   |   1 +
+ .../artifacts/retries/T8/q0-head                   |   1 +
+ .../artifacts/t4-mutation.log                      |  11 +
+ .../progress.md                                    |  21 +
+ .../return-contract.yaml                           |  14 +
+ .../source.md                                      |   1 +
+ .../skills/sc-reflect-protocol/SKILL.md            |  38 +-
+ .../sc-reflect-protocol/refs/reviewer-spec.md      |   2 +-
+ tests/cli/reflect/test_panel_engine.py             | 236 ++++++++++
+ 56 files changed, 4281 insertions(+), 11 deletions(-)
diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/pr-body-notes.md b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/pr-body-notes.md
new file mode 100644
index 000000000..54b52e8cf
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/pr-body-notes.md
@@ -0,0 +1,34 @@
+# Notes for the pull request body (issue 1007, RP-10)
+
+## What changed
+
+- `src/superclaude/skills/sc-reflect-protocol/SKILL.md`: `--t2-engine panel` is accepted (section 3.1), the engine audit keys list `panel` (sections 5.4 and 9.2), and section 4.3a gains the "Panel-mode steps" block. Contract 1.9.0 and every stable field are unchanged; every panel field goes under `telemetry:`.
+- `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md`: the findings-block brief line also applies to a `panel` run.
+- `tests/cli/reflect/test_panel_engine.py` (new, 11 tests): flag and default, legacy never calls the panel, the panel block, the manifest recipe, panel lint, the `@wonsol` resolution.
+- `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`: the G-Q1 rule, written and committed before any run.
+- `.dev/research/review-panel-unify/rp-10-gq1-results/`: `RESULT.md`, `ledger-regrade.json`, `key.json`, `NO-FLIP.md`.
+- The workflow package `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/` with its ledger and evidence.
+
+## Decisions in the owner's words (2026-12-02, relayed by the coordinator)
+
+- Decision 2, "yes run live run": the owner approves running G-Q1 live and flipping the reflect default to `panel` only if G-Q1 passes (card D3-b).
+- Decision d5, "wonsol": the panel template that reflect's panel engine and spec-panel both resolve is `wonsol`. The reflect shadow engine keeps `@reflect-pre`; the panel engine does not use it. In the anthropic-only environment `@wonsol` keeps 2 reviewers where `@reflect-pre` keeps 3.
+- Plan decision P1, confirmed by the coordinator: under `panel` the panel owns reviewer selection and findings capture; the verdict stays the legacy Wave 4 debate, so contract 1.9.0 and the verdict tests are unchanged.
+
+## G-Q1
+
+G-Q1: INVALID (rule: `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`, result: `.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md`); default engine: legacy
+
+No live run was made: 0 of 42. The session that ran this plan could not start headless Claude processes (its launch guard refused, and it was not worked around), and its `opus`, `sonnet` and `haiku` aliases resolved to gateway ids (`claude-gw-tier1a[1m]`, `claude-gw-tier1b[1m]`), not the ids the tier file pins, so the ledger re-grade it did run is not counted. This is not evidence for or against `panel`. The default stays `legacy`. A valid result needs the 42 runs of section 4 of the rule, from a session that may start headless processes and whose aliases resolve to the pinned ids; the rule needs no change for that.
+
+## Gate
+
+G-A on `6458cd615` (`origin/integration` at `213dea054` is an ancestor): `make sync-dev` and `make verify-sync` exit 0; `make lint` clean; pytest 1337 passed, 1 skipped (RP-1's record at `ef96fe409` was 1326 passed, 1 skipped; the 11 extra are the new tests); `grep -c "def test_"` of `test_verdict_mapping.py` prints 38. G-contract: `contract.py` and `panel_lint.py` show no diff. Logs: `./artifacts/g-a.log`, `./artifacts/g-contract.log`.
+
+## Effects to know about
+
+- If the default ever flips, every `/sc:workflow` run changes behaviour, because workflow calls reflect with defaults (card D2-b). Nothing flipped here.
+- Files outside the issue's own list: `refs/reviewer-spec.md`, the G-Q1 rule file and the G-Q1 results folder.
+- The reflect pre-review of the plan (`artifacts/reflect-1/`) predates the owner decisions and was an abbreviated pass by the planning session.
+- One minor review note was recorded and not edited: shadow step 3 still says the findings-block line is added only when the engine is `shadow`; the panel block says `shadow` or `panel` and governs in panel mode.
+- Not run: the panel engine prose has not been exercised by a live reflect run.
diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/probe-1-1.md b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/probe-1-1.md
new file mode 100644
index 000000000..e8f478a9e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/probe-1-1.md
@@ -0,0 +1,8 @@
+faa8e6012b5940f1c4767893828f540dc14dd2a9
+family: gate-log-format
+defect form: a gate log holds a filtered summary where the task asked for a command's literal output
+command: grep -n -e "stat" -- .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
+before: 
+coupled sites: g-a.log holds the literal command output already; pr-body-notes.md quotes the G-A result only
+after: filled in after the fix
+after: 26:== git diff --stat origin/integration (literal output, tracked and staged files)
diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/prompt-1-1.md b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/prompt-1-1.md
new file mode 100644
index 000000000..94a672f48
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/prompt-1-1.md
@@ -0,0 +1,262 @@
+faa8e6012b5940f1c4767893828f540dc14dd2a9
+Review one task for spec compliance.
+
+Task brief: ## Task 8: Run the G-A gate and write the pull request body paragraph
+
+Depends on: Task 4, Task 7
+
+Run the G-A gate from the repo root in this order and save the combined output to `./artifacts/g-a.log`: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`, then `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`. Also run `git diff origin/integration -- src/superclaude/cli/reflect/contract.py src/superclaude/cli/reflect/panel_lint.py` (G-contract) and `git diff --stat origin/integration` and save both to `./artifacts/g-contract.log`. Write `./artifacts/pr-body-notes.md` with the text the pull request body needs: what changed (the SKILL.md edits, the reviewer-spec line, the new test file, the decision-rule file, the results folder, and the flip or `NO-FLIP.md`), Plan decision P1 (confirmed by the coordinator) and the owner decisions d5 "wonsol" and decision 2 "yes run live run" in the owner's words with the date 2026-12-02, the files outside the issue's list and why, a line `G-Q1: <verdict> (rule: .dev/research/review-panel-unify/rp-10-gq1-decision-rule.md, result: .dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md); default engine: <legacy|panel>` filled from `RESULT.md`, the sentence that the flip changes every `/sc:workflow` run when the default is `panel`, and the G-A result with the integration commit it ran on.
+
+Acceptance criteria:
+- `./artifacts/g-a.log` shows `make sync-dev` and `make verify-sync` exit 0 with no drift, `make lint` clean, pytest with zero failures and zero errors (RP-1's record at `ef96fe409` was 1326 passed, 1 skipped), and the `grep -c` line printing at least 38.
+- `./artifacts/g-contract.log` shows no diff for `contract.py` and `panel_lint.py`, and the stat lists only: `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md`, `tests/cli/reflect/test_panel_engine.py`, `tests/cli/reflect/test_shadow_skill_contract.py` (only after a flip), `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`, the folder `.dev/research/review-panel-unify/rp-10-gq1-results/`, any run folder under `.dev/eval-workspaces/tasklist-review-panel/` and the package under `.dev/tasks/` (plus the `.claude/` copies, which are ignored).
+- `./artifacts/pr-body-notes.md` contains a line starting `G-Q1:` whose verdict equals the last line of `RESULT.md`, the words `wonsol` and `yes run live run`, and the date 2026-12-02.
+Global constraints: - The engine is skill prose, not Python: `src/superclaude/cli/reflect/` holds no `t2-engine` code and imports nothing from `src/superclaude/cli/review/`, and the rejection of `panel` is the sentence at `src/superclaude/skills/sc-reflect-protocol/SKILL.md` line 87. Do not edit `src/superclaude/cli/reflect/runner.py`, `commands.py` or `config.py`; the issue's file list names them but the accuracy check found no engine concept in them.
+- Edit `src/superclaude/`, never `.claude/`; run `make sync-dev` to refresh the dev copies. Nothing under `.claude/` or `.dev/issues/` is staged.
+- SKILL.md may change only under sections 3.1 (lines that contain `--t2-engine`), 4.3a, 5.4, 9.1, 9.2 and 17.6, because `tests/cli/reflect/test_shadow_skill_contract.py` (`test_skill_changes_are_confined_to_the_allowed_sections`) fails a diff anywhere else. Contract 1.9.0 stays byte-identical: the block pinned by `tests/cli/reflect/fixtures/stable_contract_1_9_0_block.yaml.txt`, `src/superclaude/cli/reflect/contract.py` and `src/superclaude/cli/reflect/panel_lint.py` are not changed. Every panel field goes under `telemetry:`.
+- `tests/cli/reflect/test_verdict_mapping.py` is not edited and keeps its 38 tests.
+- Plan decision P1, to be written into section 4.3a and shown to the owner in the pull request body (the issue leaves it open): under `panel` the authoritative parts are reviewer selection (the `superclaude review panel resolve` output, cut to N_eff reviewers, anchor first) and findings capture (a findings-v2 block in every reviewer card, parsed, one re-ask). The verdict stays the legacy Wave 4 debate through `sc-adversarial-protocol`, with legacy calibration, evidence gate and contract builder, so `merge_method` keeps its two legal values and no stable field moves. Clustering and the citation pre-check stay flag-only: flagged citations join the evidence-validator re-read set and nothing else.
+- Owner decision 2, "yes run live run" (owner, 2026-12-02, relayed by the coordinator): the owner approves running G-Q1 live and flipping the reflect default to `panel` only if G-Q1 passes (card D3-b). This replaces the earlier coordinator limit (no live run, no flip), which is removed. G-Q1 is part of this plan, with its decision rule written first (Task 5); the flip happens only on a pass, inside this issue (Task 7). Live model runs that are part of a plan need no further go (owner, 2026-12-02); cards D7-a (the hand-run rig `.dev/eval-workspaces/tasklist-review-panel/` hosts the evals) and D8-a (the headless-Claude rule covers issue 487 only) already allow them. G-Q2 belongs to issue 1010 (RP-13) and is not run here. G-Q1 never blocks a merge of the engine itself.
+- Owner decision d5, "wonsol" (owner, 2026-12-02, relayed by the coordinator): the panel template that reflect's panel engine and spec-panel both resolve is `wonsol` (`src/superclaude/cli/review/data/review-panel.wonsol.json`, slots t5a fixed, t5b random, t5c random). The reflect shadow engine keeps its own `@reflect-pre` template (slots t1b, t4, t1a) and the panel engine does not use it. Read on 2026-12-02 with `superclaude review panel resolve --env anthropic-only --strict-distinct`: `@wonsol` resolves 2 reviewers (claude-sonnet-5-5 on t5a, claude-haiku-5-5 on t5b; t5c has no anthropic-only model) and `@reflect-pre` resolves 3, so the panel engine meets the N=2 floor of reflect section 7.1 but runs 2 reviewers where shadow runs 3 in that environment. `wonsol` is not a `reflect-` template, so the checks of `validate_reflect_profile` in `src/superclaude/cli/review/panel.py` (no Fable model, no Tier 0, at most 3 reviewers) do not run on it and Task 2 states them for the panel engine.
+- Plan decision P1 confirmed by the coordinator under the owner's chain rule (2026-12-02): the issue's goal G2 keeps contract 1.9.0 and the legacy verdict unchanged, and a panel-owned verdict would force a contract version change that the issue forbids.
+- Earlier owner answers this plan rests on (issue 992, 2026-12-02): D3-b ("D3-B": flip in RP-10 only after G-Q1 passes), D7-a ("D7-A"), D8-a ("D8-A"), D5-a ("D5-A": `wonsol` stays the default panel template and stays provisional; the test `tests/review/test_review_default_template.py` is not edited here).
+- Files outside the issue's own list that this plan touches, to be named in the pull request body: `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md`, `tests/cli/reflect/test_shadow_skill_contract.py` (only if the flip happens, to move its pinned default text), `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md` and the G-Q1 results folder `.dev/research/review-panel-unify/rp-10-gq1-results/`.
+- Cap: `_REFLECT_MAX_REVIEWERS = 3` at `src/superclaude/cli/review/panel.py` line 73 stays; a panel wider than 3 cannot run in reflect. Keep the diff under 900 changed lines. Post nothing on any issue and delete no worktree or branch.
+Start sha: faa8e6012b5940f1c4767893828f540dc14dd2a9
+Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log
+new file mode 100644
+index 000000000..64ca009f4
+--- /dev/null
++++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log
+@@ -0,0 +1,22 @@
++G-A gate run 2026-12-02T13:45:09Z on 6458cd615 (origin/integration 213dea054, an ancestor of HEAD)
++== make sync-dev
++exit=0
++   Hooks:     20 files
++   Templates: 52 files
++== make verify-sync
++exit=0
++
++✅ All components in sync.
++== make lint
++exit=0
++Running linter...
++uv run ruff check .
++All checks passed!
++== pytest
++exit=0
++    with cli_runner.isolated_filesystem() as fs:
++
++-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
++================= 1337 passed, 1 skipped, 5 warnings in 55.17s =================
++== grep -c def test_ test_verdict_mapping.py
++38
+diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
+new file mode 100644
+index 000000000..ec810e8f3
+--- /dev/null
++++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
+@@ -0,0 +1,24 @@
++== G-contract: diff of contract.py and panel_lint.py against origin/integration (lines; 0 = no diff)
++0
++== changed paths against origin/integration, outside the task package
++.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md
++src/superclaude/skills/sc-reflect-protocol/SKILL.md
++src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md
++tests/cli/reflect/test_panel_engine.py
++== untracked paths (not staged), outside .dev/issues
++.dev/research/review-panel-unify/rp-10-gq1-results/NO-FLIP.md
++.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md
++.dev/research/review-panel-unify/rp-10-gq1-results/key.json
++.dev/research/review-panel-unify/rp-10-gq1-results/ledger-regrade.json
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/probe-1-1.md
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/prompt-1-1.md
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/prompt-2-1.md
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/q0-head
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/review-1.md
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T7/prompt-1-1.md
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T7/q0-head
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/q0-head
++== changed paths whose first segment is the dot-claude folder (count)
++0
+diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/pr-body-notes.md b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/pr-body-notes.md
+new file mode 100644
+index 000000000..54b52e8cf
+--- /dev/null
++++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/pr-body-notes.md
+@@ -0,0 +1,34 @@
++# Notes for the pull request body (issue 1007, RP-10)
++
++## What changed
++
++- `src/superclaude/skills/sc-reflect-protocol/SKILL.md`: `--t2-engine panel` is accepted (section 3.1), the engine audit keys list `panel` (sections 5.4 and 9.2), and section 4.3a gains the "Panel-mode steps" block. Contract 1.9.0 and every stable field are unchanged; every panel field goes under `telemetry:`.
++- `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md`: the findings-block brief line also applies to a `panel` run.
++- `tests/cli/reflect/test_panel_engine.py` (new, 11 tests): flag and default, legacy never calls the panel, the panel block, the manifest recipe, panel lint, the `@wonsol` resolution.
++- `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`: the G-Q1 rule, written and committed before any run.
++- `.dev/research/review-panel-unify/rp-10-gq1-results/`: `RESULT.md`, `ledger-regrade.json`, `key.json`, `NO-FLIP.md`.
++- The workflow package `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/` with its ledger and evidence.
++
++## Decisions in the owner's words (2026-12-02, relayed by the coordinator)
++
++- Decision 2, "yes run live run": the owner approves running G-Q1 live and flipping the reflect default to `panel` only if G-Q1 passes (card D3-b).
++- Decision d5, "wonsol": the panel template that reflect's panel engine and spec-panel both resolve is `wonsol`. The reflect shadow engine keeps `@reflect-pre`; the panel engine does not use it. In the anthropic-only environment `@wonsol` keeps 2 reviewers where `@reflect-pre` keeps 3.
++- Plan decision P1, confirmed by the coordinator: under `panel` the panel owns reviewer selection and findings capture; the verdict stays the legacy Wave 4 debate, so contract 1.9.0 and the verdict tests are unchanged.
++
++## G-Q1
++
++G-Q1: INVALID (rule: `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`, result: `.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md`); default engine: legacy
++
++No live run was made: 0 of 42. The session that ran this plan could not start headless Claude processes (its launch guard refused, and it was not worked around), and its `opus`, `sonnet` and `haiku` aliases resolved to gateway ids (`claude-gw-tier1a[1m]`, `claude-gw-tier1b[1m]`), not the ids the tier file pins, so the ledger re-grade it did run is not counted. This is not evidence for or against `panel`. The default stays `legacy`. A valid result needs the 42 runs of section 4 of the rule, from a session that may start headless processes and whose aliases resolve to the pinned ids; the rule needs no change for that.
++
++## Gate
++
++G-A on `6458cd615` (`origin/integration` at `213dea054` is an ancestor): `make sync-dev` and `make verify-sync` exit 0; `make lint` clean; pytest 1337 passed, 1 skipped (RP-1's record at `ef96fe409` was 1326 passed, 1 skipped; the 11 extra are the new tests); `grep -c "def test_"` of `test_verdict_mapping.py` prints 38. G-contract: `contract.py` and `panel_lint.py` show no diff. Logs: `./artifacts/g-a.log`, `./artifacts/g-contract.log`.
++
++## Effects to know about
++
++- If the default ever flips, every `/sc:workflow` run changes behaviour, because workflow calls reflect with defaults (card D2-b). Nothing flipped here.
++- Files outside the issue's own list: `refs/reviewer-spec.md`, the G-Q1 rule file and the G-Q1 results folder.
++- The reflect pre-review of the plan (`artifacts/reflect-1/`) predates the owner decisions and was an abbreviated pass by the planning session.
++- One minor review note was recorded and not edited: shadow step 3 still says the findings-block line is added only when the engine is `shadow`; the panel block says `shadow` or `panel` and governs in panel mode.
++- Not run: the panel engine prose has not been exercised by a live reflect run.
+diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/q0-head b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/q0-head
+new file mode 100644
+index 000000000..154cc28e9
+--- /dev/null
++++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/q0-head
+@@ -0,0 +1 @@
++6458cd615322a27ad91fe0d1639c14b421df0f5e
+diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log
+new file mode 100644
+index 000000000..64ca009f4
+--- /dev/null
++++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log
+@@ -0,0 +1,22 @@
++G-A gate run 2026-12-02T13:45:09Z on 6458cd615 (origin/integration 213dea054, an ancestor of HEAD)
++== make sync-dev
++exit=0
++   Hooks:     20 files
++   Templates: 52 files
++== make verify-sync
++exit=0
++
++✅ All components in sync.
++== make lint
++exit=0
++Running linter...
++uv run ruff check .
++All checks passed!
++== pytest
++exit=0
++    with cli_runner.isolated_filesystem() as fs:
++
++-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
++================= 1337 passed, 1 skipped, 5 warnings in 55.17s =================
++== grep -c def test_ test_verdict_mapping.py
++38
+diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
+new file mode 100644
+index 000000000..ec810e8f3
+--- /dev/null
++++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
+@@ -0,0 +1,24 @@
++== G-contract: diff of contract.py and panel_lint.py against origin/integration (lines; 0 = no diff)
++0
++== changed paths against origin/integration, outside the task package
++.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md
++src/superclaude/skills/sc-reflect-protocol/SKILL.md
++src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md
++tests/cli/reflect/test_panel_engine.py
++== untracked paths (not staged), outside .dev/issues
++.dev/research/review-panel-unify/rp-10-gq1-results/NO-FLIP.md
++.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md
++.dev/research/review-panel-unify/rp-10-gq1-results/key.json
++.dev/research/review-panel-unify/rp-10-gq1-results/ledger-regrade.json
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/probe-1-1.md
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/prompt-1-1.md
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/prompt-2-1.md
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/q0-head
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/review-1.md
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T7/prompt-1-1.md
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T7/q0-head
++.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/q0-head
++== changed paths whose first segment is the dot-claude folder (count)
++0
+diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/pr-body-notes.md b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/pr-body-notes.md
+new file mode 100644
+index 000000000..54b52e8cf
+--- /dev/null
++++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/pr-body-notes.md
+@@ -0,0 +1,34 @@
++# Notes for the pull request body (issue 1007, RP-10)
++
++## What changed
++
++- `src/superclaude/skills/sc-reflect-protocol/SKILL.md`: `--t2-engine panel` is accepted (section 3.1), the engine audit keys list `panel` (sections 5.4 and 9.2), and section 4.3a gains the "Panel-mode steps" block. Contract 1.9.0 and every stable field are unchanged; every panel field goes under `telemetry:`.
++- `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md`: the findings-block brief line also applies to a `panel` run.
++- `tests/cli/reflect/test_panel_engine.py` (new, 11 tests): flag and default, legacy never calls the panel, the panel block, the manifest recipe, panel lint, the `@wonsol` resolution.
++- `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`: the G-Q1 rule, written and committed before any run.
++- `.dev/research/review-panel-unify/rp-10-gq1-results/`: `RESULT.md`, `ledger-regrade.json`, `key.json`, `NO-FLIP.md`.
++- The workflow package `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/` with its ledger and evidence.
++
++## Decisions in the owner's words (2026-12-02, relayed by the coordinator)
++
++- Decision 2, "yes run live run": the owner approves running G-Q1 live and flipping the reflect default to `panel` only if G-Q1 passes (card D3-b).
++- Decision d5, "wonsol": the panel template that reflect's panel engine and spec-panel both resolve is `wonsol`. The reflect shadow engine keeps `@reflect-pre`; the panel engine does not use it. In the anthropic-only environment `@wonsol` keeps 2 reviewers where `@reflect-pre` keeps 3.
++- Plan decision P1, confirmed by the coordinator: under `panel` the panel owns reviewer selection and findings capture; the verdict stays the legacy Wave 4 debate, so contract 1.9.0 and the verdict tests are unchanged.
++
++## G-Q1
++
++G-Q1: INVALID (rule: `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`, result: `.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md`); default engine: legacy
++
++No live run was made: 0 of 42. The session that ran this plan could not start headless Claude processes (its launch guard refused, and it was not worked around), and its `opus`, `sonnet` and `haiku` aliases resolved to gateway ids (`claude-gw-tier1a[1m]`, `claude-gw-tier1b[1m]`), not the ids the tier file pins, so the ledger re-grade it did run is not counted. This is not evidence for or against `panel`. The default stays `legacy`. A valid result needs the 42 runs of section 4 of the rule, from a session that may start headless processes and whose aliases resolve to the pinned ids; the rule needs no change for that.
++
++## Gate
++
++G-A on `6458cd615` (`origin/integration` at `213dea054` is an ancestor): `make sync-dev` and `make verify-sync` exit 0; `make lint` clean; pytest 1337 passed, 1 skipped (RP-1's record at `ef96fe409` was 1326 passed, 1 skipped; the 11 extra are the new tests); `grep -c "def test_"` of `test_verdict_mapping.py` prints 38. G-contract: `contract.py` and `panel_lint.py` show no diff. Logs: `./artifacts/g-a.log`, `./artifacts/g-contract.log`.
++
++## Effects to know about
++
++- If the default ever flips, every `/sc:workflow` run changes behaviour, because workflow calls reflect with defaults (card D2-b). Nothing flipped here.
++- Files outside the issue's own list: `refs/reviewer-spec.md`, the G-Q1 rule file and the G-Q1 results folder.
++- The reflect pre-review of the plan (`artifacts/reflect-1/`) predates the owner decisions and was an abbreviated pass by the planning session.
++- One minor review note was recorded and not edited: shadow step 3 still says the findings-block line is added only when the engine is `shadow`; the panel block says `shadow` or `panel` and governs in panel mode.
++- Not run: the panel engine prose has not been exercised by a live reflect run.
+
+
+Codegraph context
+index_state: fresh
+checked_at: 2026-12-02T13:14Z
+worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1007
+projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1007
+call codegraph only when index_state: fresh, never to widen scope
+Q2b: the changed text is Markdown prose and tests; no code symbol changed signature, so no dependents list applies.
+
+Delta diff from the previous reviewed tree (empty on the first review): 
+Earlier blocking findings of this start (empty on the first review): 
+Saved-probe re-check hit locations (may be empty): 
+
+Do not trust the implementer's report.
+
+First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.
+
+For every finding answer four questions, each yes or no:
+1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
+2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
+3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
+4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?
+
+Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.
+
+Write one line per finding:
+F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
+Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.
+
+Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.
+
+You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
+The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/q0-head b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/q0-head
new file mode 100644
index 000000000..154cc28e9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/q0-head
@@ -0,0 +1 @@
+6458cd615322a27ad91fe0d1639c14b421df0f5e
diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/review-1.md b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/review-1.md
new file mode 100644
index 000000000..05ab96258
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/review-1.md
@@ -0,0 +1,5 @@
+start=faa8e6012b5940f1c4767893828f540dc14dd2a9 tree=773d897f971ffc4d21dcef3b0873eca64cb3208b
+T8.AC1 met .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log:2 (sync-dev, verify-sync, lint, pytest 1337 passed, grep 38)
+T8.AC2 unmet .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log:3 findings F1.1 (the saved log holds a hand-filtered path list, not the git diff --stat output the task asked for)
+T8.AC3 met .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/pr-body-notes.md:20 (G-Q1 line, wonsol, yes run live run, 2026-12-02)
+F1.1 sev=blocking trigger=B1 ac=T8.AC2 at=.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log:3 anchor="the stat lists only" chk=y,n,n,n family=gate-log-format fix=append the literal git diff --stat origin/integration output to g-contract.log first=A1 origin=new: the log holds a hand-filtered path list under a heading, not the git diff --stat output the task asked for
diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log
new file mode 100644
index 000000000..64ca009f4
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log
@@ -0,0 +1,22 @@
+G-A gate run 2026-12-02T13:45:09Z on 6458cd615 (origin/integration 213dea054, an ancestor of HEAD)
+== make sync-dev
+exit=0
+   Hooks:     20 files
+   Templates: 52 files
+== make verify-sync
+exit=0
+
+✅ All components in sync.
+== make lint
+exit=0
+Running linter...
+uv run ruff check .
+All checks passed!
+== pytest
+exit=0
+    with cli_runner.isolated_filesystem() as fs:
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+================= 1337 passed, 1 skipped, 5 warnings in 55.17s =================
+== grep -c def test_ test_verdict_mapping.py
+38
diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
new file mode 100644
index 000000000..566464458
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
@@ -0,0 +1,83 @@
+== G-contract: diff of contract.py and panel_lint.py against origin/integration (lines; 0 = no diff)
+0
+== changed paths against origin/integration, outside the task package
+.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md
+src/superclaude/skills/sc-reflect-protocol/SKILL.md
+src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md
+tests/cli/reflect/test_panel_engine.py
+== untracked paths (not staged), outside .dev/issues
+.dev/research/review-panel-unify/rp-10-gq1-results/NO-FLIP.md
+.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md
+.dev/research/review-panel-unify/rp-10-gq1-results/key.json
+.dev/research/review-panel-unify/rp-10-gq1-results/ledger-regrade.json
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-a.log
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/probe-1-1.md
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/prompt-1-1.md
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/prompt-2-1.md
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/q0-head
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T6/review-1.md
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T7/prompt-1-1.md
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T7/q0-head
+.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/q0-head
+== changed paths whose first segment is the dot-claude folder (count)
+0
+
+== git diff --stat origin/integration (literal output, tracked and staged files)
+ .../review-panel-unify/rp-10-gq1-decision-rule.md  |  93 ++++
+ .../rp-10-gq1-results/NO-FLIP.md                   |   1 +
+ .../review-panel-unify/rp-10-gq1-results/RESULT.md |  32 ++
+ .../review-panel-unify/rp-10-gq1-results/key.json  |   1 +
+ .../rp-10-gq1-results/ledger-regrade.json          | 363 ++++++++++++++
+ .../TASK-WF-implementIssue10-20261202-092310.md    | 125 +++++
+ .../artifacts/codegraph-grounding.md               |  41 ++
+ .../artifacts/codegraph.md                         |   4 +
+ .../artifacts/g-a.log                              |  22 +
+ .../artifacts/g-contract.log                       |  26 ++
+ .../artifacts/pr-body-notes.md                     |  34 ++
+ .../artifacts/reflect-1/REPORT.md                  |  34 ++
+ .../artifacts/reflect-1/return-contract.yaml       |   6 +
+ .../artifacts/retries/T1/prompt-1-1.md             |  96 ++++
+ .../artifacts/retries/T1/q0-head                   |   1 +
+ .../artifacts/retries/T2/notes.md                  |   2 +
+ .../artifacts/retries/T2/prompt-1-1.md             | 118 +++++
+ .../artifacts/retries/T2/q0-head                   |   1 +
+ .../artifacts/retries/T3/prompt-1-1.md             |  71 +++
+ .../artifacts/retries/T3/q0-head                   |   1 +
+ .../artifacts/retries/T4/prompt-1-1.md             | 300 ++++++++++++
+ .../artifacts/retries/T4/q0-head                   |   1 +
+ .../artifacts/retries/T5/advice-3-a.md             |  24 +
+ .../artifacts/retries/T5/advice-3-b.md             |  24 +
+ .../artifacts/retries/T5/approach-2.md             |   7 +
+ .../artifacts/retries/T5/attempt-2.diff            | 349 ++++++++++++++
+ .../artifacts/retries/T5/extras-2.log              |   4 +
+ .../artifacts/retries/T5/notes.md                  |   3 +
+ .../artifacts/retries/T5/probe-1-1.md              |  16 +
+ .../artifacts/retries/T5/probe-2-1.md              |   8 +
+ .../artifacts/retries/T5/prompt-1-1.md             | 396 ++++++++++++++++
+ .../artifacts/retries/T5/prompt-2-1.md             | 422 +++++++++++++++++
+ .../artifacts/retries/T5/prompt-2-2.md             | 466 ++++++++++++++++++
+ .../artifacts/retries/T5/prompt-3-1.md             | 520 +++++++++++++++++++++
+ .../artifacts/retries/T5/q0-head                   |   1 +
+ .../artifacts/retries/T5/repair-2-1.md             |   4 +
+ .../artifacts/retries/T5/revert-2.done             |   1 +
+ .../artifacts/retries/T5/revert-2.log              |   6 +
+ .../artifacts/retries/T5/review-1.md               |   7 +
+ .../artifacts/retries/T5/review-2.md               |  10 +
+ .../artifacts/retries/T5_brief-3.md                |  22 +
+ .../artifacts/retries/T6/probe-1-1.md              |   8 +
+ .../artifacts/retries/T6/prompt-1-1.md             | 105 +++++
+ .../artifacts/retries/T6/prompt-2-1.md             | 119 +++++
+ .../artifacts/retries/T6/q0-head                   |   1 +
+ .../artifacts/retries/T6/review-1.md               |   5 +
+ .../artifacts/retries/T7/prompt-1-1.md             |  66 +++
+ .../artifacts/retries/T7/q0-head                   |   1 +
+ .../artifacts/retries/T8/q0-head                   |   1 +
+ .../artifacts/t4-mutation.log                      |  11 +
+ .../progress.md                                    |  21 +
+ .../return-contract.yaml                           |  14 +
+ .../source.md                                      |   1 +
+ .../skills/sc-reflect-protocol/SKILL.md            |  38 +-
+ .../sc-reflect-protocol/refs/reviewer-spec.md      |   2 +-
+ tests/cli/reflect/test_panel_engine.py             | 236 ++++++++++
+ 56 files changed, 4281 insertions(+), 11 deletions(-)
diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/pr-body-notes.md b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/pr-body-notes.md
new file mode 100644
index 000000000..54b52e8cf
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/pr-body-notes.md
@@ -0,0 +1,34 @@
+# Notes for the pull request body (issue 1007, RP-10)
+
+## What changed
+
+- `src/superclaude/skills/sc-reflect-protocol/SKILL.md`: `--t2-engine panel` is accepted (section 3.1), the engine audit keys list `panel` (sections 5.4 and 9.2), and section 4.3a gains the "Panel-mode steps" block. Contract 1.9.0 and every stable field are unchanged; every panel field goes under `telemetry:`.
+- `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md`: the findings-block brief line also applies to a `panel` run.
+- `tests/cli/reflect/test_panel_engine.py` (new, 11 tests): flag and default, legacy never calls the panel, the panel block, the manifest recipe, panel lint, the `@wonsol` resolution.
+- `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`: the G-Q1 rule, written and committed before any run.
+- `.dev/research/review-panel-unify/rp-10-gq1-results/`: `RESULT.md`, `ledger-regrade.json`, `key.json`, `NO-FLIP.md`.
+- The workflow package `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/` with its ledger and evidence.
+
+## Decisions in the owner's words (2026-12-02, relayed by the coordinator)
+
+- Decision 2, "yes run live run": the owner approves running G-Q1 live and flipping the reflect default to `panel` only if G-Q1 passes (card D3-b).
+- Decision d5, "wonsol": the panel template that reflect's panel engine and spec-panel both resolve is `wonsol`. The reflect shadow engine keeps `@reflect-pre`; the panel engine does not use it. In the anthropic-only environment `@wonsol` keeps 2 reviewers where `@reflect-pre` keeps 3.
+- Plan decision P1, confirmed by the coordinator: under `panel` the panel owns reviewer selection and findings capture; the verdict stays the legacy Wave 4 debate, so contract 1.9.0 and the verdict tests are unchanged.
+
+## G-Q1
+
+G-Q1: INVALID (rule: `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md`, result: `.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md`); default engine: legacy
+
+No live run was made: 0 of 42. The session that ran this plan could not start headless Claude processes (its launch guard refused, and it was not worked around), and its `opus`, `sonnet` and `haiku` aliases resolved to gateway ids (`claude-gw-tier1a[1m]`, `claude-gw-tier1b[1m]`), not the ids the tier file pins, so the ledger re-grade it did run is not counted. This is not evidence for or against `panel`. The default stays `legacy`. A valid result needs the 42 runs of section 4 of the rule, from a session that may start headless processes and whose aliases resolve to the pinned ids; the rule needs no change for that.
+
+## Gate
+
+G-A on `6458cd615` (`origin/integration` at `213dea054` is an ancestor): `make sync-dev` and `make verify-sync` exit 0; `make lint` clean; pytest 1337 passed, 1 skipped (RP-1's record at `ef96fe409` was 1326 passed, 1 skipped; the 11 extra are the new tests); `grep -c "def test_"` of `test_verdict_mapping.py` prints 38. G-contract: `contract.py` and `panel_lint.py` show no diff. Logs: `./artifacts/g-a.log`, `./artifacts/g-contract.log`.
+
+## Effects to know about
+
+- If the default ever flips, every `/sc:workflow` run changes behaviour, because workflow calls reflect with defaults (card D2-b). Nothing flipped here.
+- Files outside the issue's own list: `refs/reviewer-spec.md`, the G-Q1 rule file and the G-Q1 results folder.
+- The reflect pre-review of the plan (`artifacts/reflect-1/`) predates the owner decisions and was an abbreviated pass by the planning session.
+- One minor review note was recorded and not edited: shadow step 3 still says the findings-block line is added only when the engine is `shadow`; the panel block says `shadow` or `panel` and governs in panel mode.
+- Not run: the panel engine prose has not been exercised by a live reflect run.


Codegraph context
index_state: fresh
checked_at: 2026-12-02T13:14Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1007
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1007
call codegraph only when index_state: fresh, never to widen scope
Q2b: the changed text is Markdown prose and tests; no code symbol changed signature, so no dependents list applies.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
index ec810e8f3..566464458 100644
--- a/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
+++ b/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log
@@ -22,3 +22,62 @@ tests/cli/reflect/test_panel_engine.py
 .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/retries/T8/q0-head
 == changed paths whose first segment is the dot-claude folder (count)
 0
+
+== git diff --stat origin/integration (literal output, tracked and staged files)
+ .../review-panel-unify/rp-10-gq1-decision-rule.md  |  93 ++++
+ .../rp-10-gq1-results/NO-FLIP.md                   |   1 +
+ .../review-panel-unify/rp-10-gq1-results/RESULT.md |  32 ++
+ .../review-panel-unify/rp-10-gq1-results/key.json  |   1 +
+ .../rp-10-gq1-results/ledger-regrade.json          | 363 ++++++++++++++
+ .../TASK-WF-implementIssue10-20261202-092310.md    | 125 +++++
+ .../artifacts/codegraph-grounding.md               |  41 ++
+ .../artifacts/codegraph.md                         |   4 +
+ .../artifacts/g-a.log                              |  22 +
+ .../artifacts/g-contract.log                       |  26 ++
+ .../artifacts/pr-body-notes.md                     |  34 ++
+ .../artifacts/reflect-1/REPORT.md                  |  34 ++
+ .../artifacts/reflect-1/return-contract.yaml       |   6 +
+ .../artifacts/retries/T1/prompt-1-1.md             |  96 ++++
+ .../artifacts/retries/T1/q0-head                   |   1 +
+ .../artifacts/retries/T2/notes.md                  |   2 +
+ .../artifacts/retries/T2/prompt-1-1.md             | 118 +++++
+ .../artifacts/retries/T2/q0-head                   |   1 +
+ .../artifacts/retries/T3/prompt-1-1.md             |  71 +++
+ .../artifacts/retries/T3/q0-head                   |   1 +
+ .../artifacts/retries/T4/prompt-1-1.md             | 300 ++++++++++++
+ .../artifacts/retries/T4/q0-head                   |   1 +
+ .../artifacts/retries/T5/advice-3-a.md             |  24 +
+ .../artifacts/retries/T5/advice-3-b.md             |  24 +
+ .../artifacts/retries/T5/approach-2.md             |   7 +
+ .../artifacts/retries/T5/attempt-2.diff            | 349 ++++++++++++++
+ .../artifacts/retries/T5/extras-2.log              |   4 +
+ .../artifacts/retries/T5/notes.md                  |   3 +
+ .../artifacts/retries/T5/probe-1-1.md              |  16 +
+ .../artifacts/retries/T5/probe-2-1.md              |   8 +
+ .../artifacts/retries/T5/prompt-1-1.md             | 396 ++++++++++++++++
+ .../artifacts/retries/T5/prompt-2-1.md             | 422 +++++++++++++++++
+ .../artifacts/retries/T5/prompt-2-2.md             | 466 ++++++++++++++++++
+ .../artifacts/retries/T5/prompt-3-1.md             | 520 +++++++++++++++++++++
+ .../artifacts/retries/T5/q0-head                   |   1 +
+ .../artifacts/retries/T5/repair-2-1.md             |   4 +
+ .../artifacts/retries/T5/revert-2.done             |   1 +
+ .../artifacts/retries/T5/revert-2.log              |   6 +
+ .../artifacts/retries/T5/review-1.md               |   7 +
+ .../artifacts/retries/T5/review-2.md               |  10 +
+ .../artifacts/retries/T5_brief-3.md                |  22 +
+ .../artifacts/retries/T6/probe-1-1.md              |   8 +
+ .../artifacts/retries/T6/prompt-1-1.md             | 105 +++++
+ .../artifacts/retries/T6/prompt-2-1.md             | 119 +++++
+ .../artifacts/retries/T6/q0-head                   |   1 +
+ .../artifacts/retries/T6/review-1.md               |   5 +
+ .../artifacts/retries/T7/prompt-1-1.md             |  66 +++
+ .../artifacts/retries/T7/q0-head                   |   1 +
+ .../artifacts/retries/T8/q0-head                   |   1 +
+ .../artifacts/t4-mutation.log                      |  11 +
+ .../progress.md                                    |  21 +
+ .../return-contract.yaml                           |  14 +
+ .../source.md                                      |   1 +
+ .../skills/sc-reflect-protocol/SKILL.md            |  38 +-
+ .../sc-reflect-protocol/refs/reviewer-spec.md      |   2 +-
+ tests/cli/reflect/test_panel_engine.py             | 236 ++++++++++
+ 56 files changed, 4281 insertions(+), 11 deletions(-)

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T8.AC2 at=.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-092310/artifacts/g-contract.log:3 anchor="the stat lists only" chk=y,n,n,n family=gate-log-format fix=append the literal git diff --stat origin/integration output to g-contract.log first=A1 origin=new: the log holds a hand-filtered path list under a heading, not the git diff --stat output the task asked for

Saved-probe re-check hit locations (may be empty): 26:== git diff --stat origin/integration (literal output, tracked and staged files)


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
