89a62751e1a9412e5b99b842d709c595f216afc3
Review one task for spec compliance.

Task brief: 
## Task 1: Add the two keys to the shipped settings defaults

In `src/superclaude/cli/user_settings_defaults.json` (2,207 bytes; top-level keys `outputStyle`, `model`, `effortLevel`, `alwaysThinkingEnabled`, `verbose`, `teammateMode`, `agentPushNotifEnabled`, `skipDangerousModePermissionPrompt`, `env`, `modelSettings`, `enabledPlugins`, `extraKnownMarketplaces`, `ironclaudeMarketplace`) add two top-level entries after `skipDangerousModePermissionPrompt` and before `env`: `"skillListingBudgetFraction": 0.006` (a JSON number) and `"enableArtifact": false` (a JSON boolean). Keep the 2-space indent and the trailing newline. Nothing else in the file changes. `apply_settings_defaults` reads this file through `Path(__file__).resolve().parent / "user_settings_defaults.json"` and its plain-key branch (`elif key not in settings`) already gives the keep-existing behaviour for a falsy value such as `false`.

Acceptance criteria:
- T1.AC1: `jq -c '[.skillListingBudgetFraction, .enableArtifact, has("skillOverrides")]' src/superclaude/cli/user_settings_defaults.json` prints `[0.006,false,false]`, and `git diff --stat` for the file shows two inserted lines and no deletions.
- T1.AC2: `git diff --stat origin/integration -- src/superclaude/cli/install_user_setup.py src/superclaude/cli/install_hooks.py` prints nothing.
- T1.AC3: The existing tests that read the defaults still pass unchanged: `test_settings_defaults_fill_only_missing_values`, `test_defaults_ship_ponytail_pinned`, `test_defaults_ship_typesafe_pinned`, `test_defaults_hold_no_unpinned_ponytail` and `test_plugins_install_missing_enabled_defaults` in `tests/cli/test_install_user_setup.py` (`install_plugins` reads only `enabledPlugins` and `ironclaudeMarketplace` from the file), and the file-ownership list test in `tests/unit/test_cli_install.py` that names `user_settings_defaults.json`.
Global constraints: 
- The installer already has the merge this slice needs: `apply_settings_defaults` in `src/superclaude/cli/install_user_setup.py` (line 230) adds a top-level key only when `key not in settings`, writes one `settings.json.bak.<time>` backup and one atomic write per run, writes nothing when no key was added, and refuses a malformed or non-object file ("left untouched"). Its data is `src/superclaude/cli/user_settings_defaults.json`. So the change is data plus tests plus one doc sentence. Do not edit `src/superclaude/cli/install_user_setup.py` or `src/superclaude/cli/install_hooks.py`, and do not write a second merge routine. If a test written from the requirements fails against the unchanged code, stop and report the failure instead of changing the code.
- The source text names `src/superclaude/cli/install_hooks.py`, `tests/unit/test_cli_install.py` and `tests/cli/test_install_hooks.py`; the code found in Wave 1 puts the plain-key merge in `install_user_setup.py`, so the new tests go in `tests/cli/test_install_user_setup.py`. `tests/unit/test_cli_install.py` and `tests/cli/test_install_hooks.py` still run in the gates unchanged.
- Edit only `src/superclaude/cli/user_settings_defaults.json`, `tests/cli/test_install_user_setup.py` and `docs/getting-started/installation.md`. Do not touch `src/superclaude/hooks`, agents, the project `CLAUDE.md`, `hooks.json`, the plugin hook registration, the Coder template or any `plugins/` file (there is no plugin copy of the defaults file). No environment switch, flag or `skillOverrides` key is added.
- Every test and every live step uses a temporary `HOME` and never the real `~/.claude`. Run Python only through `uv run`. Any live Claude session uses Sonnet, never Opus.
- Do not stage anything under `.claude/` (edit `src/`, then `make sync-dev`).
- Work on branch `ironbelly/issue-769-ins4`, based on origin/integration.
Start sha: 89a62751e1a9412e5b99b842d709c595f216afc3
Diff against the start snapshot: 
Codegraph context: index_state=fresh checked_at=2026-12-03T14:58Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (Q2b): apply_settings_defaults at src/superclaude/cli/install_user_setup.py:230 reads this file and its plain-key branch (`elif key not in settings`, line 260) adds a key only when absent; install_plugins (same module) reads only enabledPlugins and ironclaudeMarketplace; tests/cli/test_install_user_setup.py (_defaults() line 105) and tests/unit/test_cli_install.py line 90 (ownership list) read the file.
Package-relative paths: "./artifacts/<file>" in the task text means ".dev/tasks/to-do/TASK-WF-slice4OfIssue769-20261203-145317/artifacts/<file>" in the repository.

diff --git a/src/superclaude/cli/user_settings_defaults.json b/src/superclaude/cli/user_settings_defaults.json
index 809c1548d..183a12133 100644
--- a/src/superclaude/cli/user_settings_defaults.json
+++ b/src/superclaude/cli/user_settings_defaults.json
@@ -7,6 +7,8 @@
   "teammateMode": "auto",
   "agentPushNotifEnabled": true,
   "skipDangerousModePermissionPrompt": true,
+  "skillListingBudgetFraction": 0.006,
+  "enableArtifact": false,
   "env": {
     "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1",
     "CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION": "5000",

Evidence file .dev/tasks/to-do/TASK-WF-slice4OfIssue769-20261203-145317/artifacts/t1-checks.log (the task's evidence; read it from the repository):
     1	== jq of the two keys and skillOverrides
     2	[0.006,false,false]
     3	== git diff --stat for the defaults file
     4	 src/superclaude/cli/user_settings_defaults.json | 2 ++
     5	 1 file changed, 2 insertions(+)
     6	== git diff --stat origin/integration for the two install modules (empty means unchanged)
     7	== end of diff stat
     8	== pytest tests/cli/test_install_user_setup.py
     9	......................                                                   [100%]
    10	
    11	============================== 57 passed in 0.70s ==============================
    12	== pytest tests/unit/test_cli_install.py ownership list
    13	90:user_settings_defaults.json
    14	
    15	============================== 94 passed in 0.80s ==============================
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
