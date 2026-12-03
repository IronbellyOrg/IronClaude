f9b8e9ddc11f95d40121bd01a8a32098274e93c6
Review one task for spec compliance.

Task brief: 
## Task 3: Document the rule in one sentence and run the gates

Depends on: Task 2

In `docs/getting-started/installation.md`, after the "Conversation retention" paragraph (lines 360 to 372, which already describes a settings key the installer writes) add one new paragraph that starts with the bold label `**Startup size settings.**` followed by exactly one sentence. That sentence says that `superclaude install` adds `skillListingBudgetFraction` (value `0.006`, a smaller share of the context window for the skills list) and `enableArtifact` (value `false`, which removes the Artifact, ArtifactComments and ArtifactData tools) to `~/.claude/settings.json` only when the key is absent, never changes a value you already set, and that a user who wants the old behaviour sets their own value for that key. Before writing the sentence, check the meaning of both keys against the Claude Code settings documentation (context7 for Claude Code, else the installed `claude` help) and record in `./artifacts/t3-key-wording-check.md` which source confirmed it; if the documentation does not confirm a clause, drop that clause from the sentence. Then run `make sync-dev` once, then `uv run pytest tests/core tests/skills tests/agents tests/hooks tests/audit tests/cli/reflect tests/cli/test_install_hooks.py tests/unit/test_cli_install.py tests/cli/test_install_user_setup.py -q`, then the rest of the suite with `uv run pytest -q` (with `-n auto` when pytest-xdist is installed), then `uv run ruff check`, `uv run ruff format --check tests/cli/test_install_user_setup.py` and `make verify-sync`, each logged under `./artifacts/` (run `tests/audit` as its own logged command if the combined run is too slow). Fix only failures caused by the three edited files.

Acceptance criteria:
- T3.AC1: `git diff` for `docs/getting-started/installation.md` shows one added paragraph holding a single sentence after its bold label, naming both keys, both values, "only when" absent, never changing an existing value and the set-your-own-value remark, and no other line of the page changes.
- T3.AC2: `./artifacts/t3-key-wording-check.md` names the source that confirmed each clause of the sentence, or says which clause was dropped for lack of confirmation.
- T3.AC3: The logs under `./artifacts/` show every gate command passing: zero failed and zero errors in each pytest outcome line, ruff check and format check clean, `make verify-sync` reporting all components in sync. Whatever is listed in the final `git status` beyond the delivery files is this package and nothing under `.claude/`.
- T3.AC4: `git status` shows only `src/superclaude/cli/user_settings_defaults.json`, `tests/cli/test_install_user_setup.py`, `docs/getting-started/installation.md` and this package.
Global constraints: 
- The installer already has the merge this slice needs: `apply_settings_defaults` in `src/superclaude/cli/install_user_setup.py` (line 230) adds a top-level key only when `key not in settings`, writes one `settings.json.bak.<time>` backup and one atomic write per run, writes nothing when no key was added, and refuses a malformed or non-object file ("left untouched"). Its data is `src/superclaude/cli/user_settings_defaults.json`. So the change is data plus tests plus one doc sentence. Do not edit `src/superclaude/cli/install_user_setup.py` or `src/superclaude/cli/install_hooks.py`, and do not write a second merge routine. If a test written from the requirements fails against the unchanged code, stop and report the failure instead of changing the code.
- The source text names `src/superclaude/cli/install_hooks.py`, `tests/unit/test_cli_install.py` and `tests/cli/test_install_hooks.py`; the code found in Wave 1 puts the plain-key merge in `install_user_setup.py`, so the new tests go in `tests/cli/test_install_user_setup.py`. `tests/unit/test_cli_install.py` and `tests/cli/test_install_hooks.py` still run in the gates unchanged.
- Edit only `src/superclaude/cli/user_settings_defaults.json`, `tests/cli/test_install_user_setup.py` and `docs/getting-started/installation.md`. Do not touch `src/superclaude/hooks`, agents, the project `CLAUDE.md`, `hooks.json`, the plugin hook registration, the Coder template or any `plugins/` file (there is no plugin copy of the defaults file). No environment switch, flag or `skillOverrides` key is added.
- Every test and every live step uses a temporary `HOME` and never the real `~/.claude`. Run Python only through `uv run`. Any live Claude session uses Sonnet, never Opus.
- Do not stage anything under `.claude/` (edit `src/`, then `make sync-dev`).
- Work on branch `ironbelly/issue-769-ins4`, based on origin/integration.
Start sha: f9b8e9ddc11f95d40121bd01a8a32098274e93c6
Diff against the start snapshot: 
Codegraph context: index_state=fresh checked_at=2026-12-03T14:58Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (Q2b): none; the task adds one paragraph to a user guide and runs the gates.
Package-relative paths: "./artifacts/<file>" in the task text means ".dev/tasks/to-do/TASK-WF-slice4OfIssue769-20261203-145317/artifacts/<file>" in the repository.

diff --git a/docs/getting-started/installation.md b/docs/getting-started/installation.md
index ed3fbd8a7..97ce320fc 100644
--- a/docs/getting-started/installation.md
+++ b/docs/getting-started/installation.md
@@ -371,6 +371,13 @@ While the value in force is below 90, `ccsession --list` and `ccsession --here`
 print one warning line on standard error. How long sessions an agent saved are
 kept is ccsession's own pruning (`ccsession --prune`), not this setting.
 
+**Startup size settings.** `superclaude install` adds `skillListingBudgetFraction`
+(`0.006`, which caps the skill listing at 0.6% of the context window instead of
+the default 1%) and `enableArtifact` (`false`, which turns off Claude Code's
+Artifact tool) to `~/.claude/settings.json` only when the key is absent, never
+changes a value you already set, and if you want the old behaviour for either one
+you set your own value for that key.
+
 `superclaude install` also installs the default Claude Code plugins listed in
 its settings defaults (including `frontend-design` and `ponytail`) with
 `claude plugin install <plugin> --scope user`, skipping any that are off in

Evidence files (read them from the repository under .dev/tasks/to-do/TASK-WF-slice4OfIssue769-20261203-145317/artifacts/):

--- t3-key-wording-check.md
     1	# Wording check for the Startup size settings sentence (Task 3)
     2	
     3	Source for both keys: the Claude Code settings reference, read through context7 (library /websites/code_claude, pages https://code.claude.com/docs/en/settings-reference and https://code.claude.com/docs/en/artifacts) on 2026-12-03.
     4	
     5	- `skillListingBudgetFraction`: "Set the share of the context window reserved for the skill listing ... a fraction greater than 0 and at most 1; the default is 0.01 (1%)". So the value 0.006 is 0.6% of the context window, against a default of 1%. Clause "caps the skill listing at 0.6% of the context window instead of the default 1%": confirmed.
     6	- `enableArtifact`: "Turn off the Artifact tool ... `false`: Claude Code turns the Artifact tool off for every session the file applies to; `true`: the same as leaving the key unset". Clause "turns off Claude Code's Artifact tool": confirmed. The documentation names one tool (Artifact); the three tool names Artifact, ArtifactComments and ArtifactData come from the issue 769 pilot, not from the documentation, so the sentence does not name them (clause dropped for lack of documentation).
     7	- Clause "a user who wants the old behaviour sets their own value for that key": confirmed by the installer code and its tests (a key already present is never changed); for `enableArtifact` the documentation says `true` equals the key being unset, so a user value of `true` gives the old behaviour.

--- t3-sync-dev.log
     1	🔄 Syncing src/superclaude/ → .claude/ for local development...
     2	✅ Sync complete.
     3	   Skills:    30 directories
     4	   Agents:    54 files
     5	   Commands:  38 files
     6	   Hooks:     20 files
     7	   Templates: 52 files
     8	sync-dev rc=0

--- t3-verify-sync.log
     1	  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
     2	
     3	✅ All components in sync.
     4	rc=0

--- t3-lint.log
     1	All checks passed!
     2	ruff check rc=0
     3	1 file already formatted
     4	ruff format rc=0

--- t3-known-red-explained.log
     1	== the venv python has no ruff module (the two failing tests call sys.executable -m ruff)
     2	/home/coder/workspaces/worktrees/IronClaude/issue-769-trim/.venv/bin/python3: No module named ruff
     3	== the two failing tests with ruff available (uv run --with ruff)
     4	tests/cli/eval/test_claude_process_adapter.py .............              [100%]
     5	
     6	============================= 13 passed in 18.86s ==============================

--- t3-pytest-regression.log (outcome lines only; the full log is in the repository)
352:==== 10865 passed, 12 skipped, 2 xfailed, 5 warnings in 1102.76s (0:18:22) =====
353:rc=0

--- t3-pytest-audit.log (outcome lines only; the full log is in the repository)
108:======================= 1097 passed, 2 warnings in 5.65s =======================
109:rc=0

--- t3-pytest-rest.log (outcome lines only; the full log is in the repository)
787:========== 19560 passed, 58 skipped, 2 warnings in 898.11s (0:14:58) ===========
788:rc=0

--- t3-pytest-rest-first-run.log (outcome lines only; the full log is in the repository)
801:FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
802:FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
803:===== 2 failed, 19558 passed, 58 skipped, 2 warnings in 898.31s (0:14:58) ======
804:rc=1

--- git status --short (after the gates, before staging the package)
 M docs/getting-started/installation.md
 M src/superclaude/cli/user_settings_defaults.json
 M tests/cli/test_install_user_setup.py
(plus the package directory .dev/tasks/to-do/TASK-WF-slice4OfIssue769-20261203-145317)
--- staged .claude paths:
0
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
