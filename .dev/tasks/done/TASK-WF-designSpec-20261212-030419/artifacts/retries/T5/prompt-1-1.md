0c35973c5f704a737ca80e4319f60f180fcef003
Review one task for spec compliance.

Task brief: ## Task 5: Add the date to the routing guide line and refresh its plugin copy

File: `src/superclaude/core/HOW-WE-WORK.md`, line 114 (the bullet that starts `**If a step still fails its check after the automatic retries`). Replace `by a coordinator's relay of your lead's own words that names the exact step,` with `by a coordinator's relay of your lead's own words that names the exact step and the date,`. Nothing else on the line changes. Then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` with `cp` (the project rule: the routing guide and that plugin copy stay identical; the level table that is copied into `src/superclaude/core/CLAUDE.md` is not touched by this edit).

Acceptance criteria:
- T5.AC1: Line 114 of `src/superclaude/core/HOW-WE-WORK.md` reads `names the exact step and the date,` and the rest of the bullet is unchanged.
- T5.AC2: `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` prints nothing.
- T5.AC3: `uv run pytest tests/core/test_how_we_work_routing_table.py tests/commands/test_routing_plugin_parity.py tests/cli/test_how_we_work_install.py tests/skills/test_sc_recommend_routing_contract.py -q` passes.
Global constraints: ## Constraints

- Wording and test edits only. No hook, script, CLI or launch-guard change; WC-17 (the plan-approval line of the contract), the typed `--commit-tasks` flag and the "What never counts" bullet of WC-3 stay word for word.
- Edit only files under `src/superclaude/`, `docs/`, `tests/` and the three plugin mirror files named in the tasks; never edit or stage anything under `.claude/` (it is gitignored sync output) and never use `git add -f` there. After the edits `make sync-dev` and `make verify-sync` must pass.
- WC-3 in `src/superclaude/core/WORKER-CONTRACT.md` (lines 55 to 67) gets no new line: every WC-3 edit is made inside an existing line, so the more than thirty line citations of WC-3 in the architecture reference stay correct.
- The installed-path rule applies: no text added to `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` or `src/superclaude/skills/sc-implement-protocol/refs/qa.md` may name a `src/superclaude/` path; use `~/.claude/...` paths.
- No new text may contain the exact phrase "coordinator's relay" unless the same line also carries one of the words "never", "not acceptance", "is not" or "not count" (the existing test `test_no_rule_text_lets_a_coordinator_relay_count` scans for this).
- Scope: governed issue-pipeline work agents (no `Command:` brief) get no relay route; that is a follow-up, not part of this plan. No live run was observed.
Start sha: 0c35973c5f704a737ca80e4319f60f180fcef003
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
index 95a1a7c8c..75daf8bba 100644
--- a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
+++ b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
@@ -111,7 +111,7 @@ Use this when the requirements are already clear and the feature extends somethi
    Read the plan at the path it prints (`.dev/tasks/to-do/<id>/<id>.md`; `<id>` is defined in section 1, level 3) and the check result printed with it, and check that each step's acceptance criteria clearly say what "done" means. Then:
    `/sc:implement .dev/tasks/to-do/<id>/<id>.md`
    It records available lint, typecheck and tests as extras; compliance with the acceptance criteria is the task verdict. Small first-pass checks can be inline, so not every task uses an independent agent; the managed package's final review is independent.
-   - **If a step still fails its check after the automatic retries (one fix pass, then up to three new attempts written from stronger models' advice; the step's acceptance criteria never change),** `/sc:implement` stops with the code `E-HALT-QA` and prints the progress file path (`progress.md`, beside the plan). Either fix the code and resume, or have your lead explicitly accept the explained gap, in the current conversation, by a coordinator's relay of your lead's own words that names the exact step, or, once the dashboard answer path is released, by a dashboard response (no other channel counts). A clear reply such as "yes, accept step 2 as explained" is sufficient after Claude explains the exact scope, reason and cost if wrong. Claude records that confirmation automatically as a `Ruling:` in the progress file and retains the non-compliant verdict; you do not need to hand-write task or archive records. Unclear or missing acceptance stays blocked. The same acceptance covers ordinary archiving of unchanged accepted work, but never waives a fresh independent final review or authorizes commit, PR, merge or release. Existing manually written records remain valid. If it stops with `E-RESUME-NEEDED`, something outside the step failed (for example the reviewer crashed): run the same command again, and do not add a ruling. (The installed rule: `~/.claude/skills/sc-implement-protocol/refs/ledger.md`.) Do not edit the plan after the first step starts; the tool stops with `E-PLAN-CHANGED`.
+   - **If a step still fails its check after the automatic retries (one fix pass, then up to three new attempts written from stronger models' advice; the step's acceptance criteria never change),** `/sc:implement` stops with the code `E-HALT-QA` and prints the progress file path (`progress.md`, beside the plan). Either fix the code and resume, or have your lead explicitly accept the explained gap, in the current conversation, by a coordinator's relay of your lead's own words that names the exact step and the date, or, once the dashboard answer path is released, by a dashboard response (no other channel counts). A clear reply such as "yes, accept step 2 as explained" is sufficient after Claude explains the exact scope, reason and cost if wrong. Claude records that confirmation automatically as a `Ruling:` in the progress file and retains the non-compliant verdict; you do not need to hand-write task or archive records. Unclear or missing acceptance stays blocked. The same acceptance covers ordinary archiving of unchanged accepted work, but never waives a fresh independent final review or authorizes commit, PR, merge or release. Existing manually written records remain valid. If it stops with `E-RESUME-NEEDED`, something outside the step failed (for example the reviewer crashed): run the same command again, and do not add a ruling. (The installed rule: `~/.claude/skills/sc-implement-protocol/refs/ledger.md`.) Do not edit the plan after the first step starts; the tool stops with `E-PLAN-CHANGED`.
 
 3. **Ship.** Run the tests yourself only if nothing ran them (a plain edit, or a trivial `/sc:implement` change). Then follow workflow 3.11.
 
diff --git a/src/superclaude/core/HOW-WE-WORK.md b/src/superclaude/core/HOW-WE-WORK.md
index 95a1a7c8c..75daf8bba 100644
--- a/src/superclaude/core/HOW-WE-WORK.md
+++ b/src/superclaude/core/HOW-WE-WORK.md
@@ -111,7 +111,7 @@ Use this when the requirements are already clear and the feature extends somethi
    Read the plan at the path it prints (`.dev/tasks/to-do/<id>/<id>.md`; `<id>` is defined in section 1, level 3) and the check result printed with it, and check that each step's acceptance criteria clearly say what "done" means. Then:
    `/sc:implement .dev/tasks/to-do/<id>/<id>.md`
    It records available lint, typecheck and tests as extras; compliance with the acceptance criteria is the task verdict. Small first-pass checks can be inline, so not every task uses an independent agent; the managed package's final review is independent.
-   - **If a step still fails its check after the automatic retries (one fix pass, then up to three new attempts written from stronger models' advice; the step's acceptance criteria never change),** `/sc:implement` stops with the code `E-HALT-QA` and prints the progress file path (`progress.md`, beside the plan). Either fix the code and resume, or have your lead explicitly accept the explained gap, in the current conversation, by a coordinator's relay of your lead's own words that names the exact step, or, once the dashboard answer path is released, by a dashboard response (no other channel counts). A clear reply such as "yes, accept step 2 as explained" is sufficient after Claude explains the exact scope, reason and cost if wrong. Claude records that confirmation automatically as a `Ruling:` in the progress file and retains the non-compliant verdict; you do not need to hand-write task or archive records. Unclear or missing acceptance stays blocked. The same acceptance covers ordinary archiving of unchanged accepted work, but never waives a fresh independent final review or authorizes commit, PR, merge or release. Existing manually written records remain valid. If it stops with `E-RESUME-NEEDED`, something outside the step failed (for example the reviewer crashed): run the same command again, and do not add a ruling. (The installed rule: `~/.claude/skills/sc-implement-protocol/refs/ledger.md`.) Do not edit the plan after the first step starts; the tool stops with `E-PLAN-CHANGED`.
+   - **If a step still fails its check after the automatic retries (one fix pass, then up to three new attempts written from stronger models' advice; the step's acceptance criteria never change),** `/sc:implement` stops with the code `E-HALT-QA` and prints the progress file path (`progress.md`, beside the plan). Either fix the code and resume, or have your lead explicitly accept the explained gap, in the current conversation, by a coordinator's relay of your lead's own words that names the exact step and the date, or, once the dashboard answer path is released, by a dashboard response (no other channel counts). A clear reply such as "yes, accept step 2 as explained" is sufficient after Claude explains the exact scope, reason and cost if wrong. Claude records that confirmation automatically as a `Ruling:` in the progress file and retains the non-compliant verdict; you do not need to hand-write task or archive records. Unclear or missing acceptance stays blocked. The same acceptance covers ordinary archiving of unchanged accepted work, but never waives a fresh independent final review or authorizes commit, PR, merge or release. Existing manually written records remain valid. If it stops with `E-RESUME-NEEDED`, something outside the step failed (for example the reviewer crashed): run the same command again, and do not add a ruling. (The installed rule: `~/.claude/skills/sc-implement-protocol/refs/ledger.md`.) Do not edit the plan after the first step starts; the tool stops with `E-PLAN-CHANGED`.
 
 3. **Ship.** Run the tests yourself only if nothing ran them (a plain edit, or a trivial `/sc:implement` change). Then follow workflow 3.11.
 

Codegraph context
index_state: fresh
checked_at: 2026-12-12T03:08:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1078
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1078
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor (the edited text is markdown, which the index does not hold; graph:empty). Dependents of the changed line not in the touched set: tests/core/test_how_we_work_routing_table.py, tests/commands/test_routing_plugin_parity.py, tests/cli/test_how_we_work_install.py and tests/skills/test_sc_recommend_routing_contract.py read HOW-WE-WORK.md or its plugin copy (all four run green after the edit, 163 passed); src/superclaude/core/CLAUDE.md holds a copy of the level table only, which this edit does not touch. Context only.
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
