dca1296eff2b58bcd59cddbafe089823b8e886a3
Review one task for spec compliance.

Task brief: ## Task 1: Set the shipped Ponytail default mode to off

Covers: REQ-1252001

In `src/superclaude/cli/user_settings_defaults.json`, change `env.PONYTAIL_DEFAULT_MODE` from `"lite"` to `"off"` (line 15 at the time of planning). Leave `enabledPlugins."ponytail@ironclaude": true`, the `ironclaudeMarketplace` pin and every other key untouched. The merge in `apply_settings_defaults` (`src/superclaude/cli/install_user_setup.py`) reads this file, so no other source file changes.

Acceptance criteria:
- `src/superclaude/cli/user_settings_defaults.json` is valid JSON with `env.PONYTAIL_DEFAULT_MODE` equal to `"off"` and `enabledPlugins."ponytail@ironclaude"` still `true`.
- The Ponytail pin entry (`ref` v5.4.0, `sha` 4b36f09c2754e7663f93afe1ee8b79b684e59356) is byte-for-byte unchanged in `git diff`.
- `git diff` of this task touches only the one mode line of that file.

AC ids (in source order):
T1.AC1: `src/superclaude/cli/user_settings_defaults.json` is valid JSON with `env.PONYTAIL_DEFAULT_MODE` equal to `"off"` and `enabledPlugins."ponytail@ironclaude"` still `true`.
T1.AC2: The Ponytail pin entry (`ref` v5.4.0, `sha` 4b36f09c2754e7663f93afe1ee8b79b684e59356) is byte-for-byte unchanged in `git diff`.
T1.AC3: `git diff` of this task touches only the one mode line of that file.
Global constraints: ## Constraints

- Leave the Pragmatic output style and helper, the Ponytail pin (v5.4.0, commit `4b36f09c2754e7663f93afe1ee8b79b684e59356`) and every other Ponytail feature unchanged.
- Add no migration code and no change to `src/superclaude/cli/install_user_setup.py`: it already adds only absent keys and keeps a user's value. Any migration is a documented, optional, user-run edit.
- Do not edit or stage anything under `.claude/`, and do not edit the historical Ponytail installation entry in `CHANGELOG.md` or the transcripts under `docs/testing/`.
- Run tests with `uv run pytest`, never `python -m` or bare `pip`.
Start sha: dca1296eff2b58bcd59cddbafe089823b8e886a3
Diff against the start snapshot: diff --git a/src/superclaude/cli/user_settings_defaults.json b/src/superclaude/cli/user_settings_defaults.json
index dfec77170..3735f8eb9 100644
--- a/src/superclaude/cli/user_settings_defaults.json
+++ b/src/superclaude/cli/user_settings_defaults.json
@@ -12,7 +12,7 @@
   "env": {
     "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1",
     "CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION": "5000",
-    "PONYTAIL_DEFAULT_MODE": "lite"
+    "PONYTAIL_DEFAULT_MODE": "off"
   },
   "modelSettings": {
     "gpt-6-astra": {

Codegraph context
index_state=fresh checked_at=2026-12-17T15:12Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1252 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1252
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none found on the Grep and Read floor (the changed values are a JSON value, test functions and prose).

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
