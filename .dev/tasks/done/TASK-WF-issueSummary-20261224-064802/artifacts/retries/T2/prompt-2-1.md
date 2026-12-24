d3099f90df434fcde36a6b87c4c5b914b91de1bc
Review one task for spec compliance.

Task brief: ## Task 2: Update the documents and record the name check

Depends on: Task 1

In `docs/getting-started/installation.md`, section "Settings the installer fills in": add a table row for `enabledPlugins.skill-creator@claude-plugins-official` with value `true`, and correct the clean-home count sentence so it matches `src/superclaude/cli/user_settings_defaults.json` after Task 1 (10 top-level keys, 3 `env` names, 5 `modelSettings` models, 9 plugins, 2 marketplaces: 29 entries; the sentence's model count of 4 is already out of date). Add a short paragraph about the plugin near the other plugin paragraphs: what it is, how to switch it off (`false` under `enabledPlugins`), that no IronClaude skill or command has the same name (checked over `src/superclaude/` and `plugins/` on 2026-12-24; other people's plugins were not checked), and that the plugin puts its evaluation folders beside the skill, because the guard that redirects them is active only in the IronClaude repository. Add one entry under `[Unreleased]` in `CHANGELOG.md`.

Covers: REQ-1739003, REQ-1739004, REQ-1739005

Acceptance criteria:
T2.AC1: The table in `docs/getting-started/installation.md` has one row per default plugin in the shipped list, and the count sentence totals match the defaults file.
T2.AC2: A search of tracked files under `src/superclaude/` and `plugins/` finds no skill or command named `skill-creator`, and the paragraph states that result and its limit.
T2.AC3: The paragraph says that in other projects the plugin puts its evaluation folders beside the skill, and no file under `src/superclaude/hooks/`, `plugins/superclaude/hooks/` or `.claude/settings.json` is changed.
T2.AC4: `CHANGELOG.md` has one `[Unreleased]` entry naming the plugin, the switch-off setting and issue 1739.
Global constraints: ## Constraints

- The coordinator's scope comment on issue 1739 (2026-12-24) says: "the line about the evaluation-folder rule \"in a project without our repository's own settings\" is dropped. The owner asked only that the plugin is installed by default; the guard that sends evaluation folders to `.dev/eval-workspaces/` stays active in this repository only, as today. The pull request says in one sentence that in other projects the plugin puts those folders beside the skill." This replaces the source's text about making the guard work in other projects.
- No hook change: `src/superclaude/hooks/`, `plugins/superclaude/hooks/`, `.claude/settings.json` and `src/superclaude/cli/install_hooks.py` stay as they are.
- No change to `src/superclaude/cli/install_user_setup.py`: its existing merge already adds a missing `enabledPlugins` name, keeps a `false` value and skips installing a plugin that is off.
- Never run `superclaude install` or the plugin step against this machine's real home folder; a trial run uses a temporary home folder only.
- While building, run only the affected test files. The full test run happens once, right before the commit, and is owned by the launch prompt's regression gate.


Start sha: d3099f90df434fcde36a6b87c4c5b914b91de1bc
Diff against the start snapshot: diff --git a/CHANGELOG.md b/CHANGELOG.md
index c7cc49918..e65ad7bef 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,10 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### Anthropic's skill-creator plugin installed by default (issue 1739)
+
+- `skill-creator@claude-plugins-official` is now on in the settings defaults, so the next `superclaude install` or `superclaude update` installs it. Set `"skill-creator@claude-plugins-official": false` under `enabledPlugins` in `~/.claude/settings.json` to keep it off; a `false` you already set is kept.
+
 ### Changed: the launch-level pre-push hook, changes for six open review findings of PR 1610 (issue 1622, refs only)
 
 - The pre-push hook (`launch-level-pre-push.sh`) is bumped from version 5 to version 6. This change refs issue 1622 and does not claim to fix it as a whole; the stated residuals below stay open.
diff --git a/docs/getting-started/installation.md b/docs/getting-started/installation.md
index 42efbfc9d..c5d1f49cd 100644
--- a/docs/getting-started/installation.md
+++ b/docs/getting-started/installation.md
@@ -404,6 +404,17 @@ reported by name, and the step never makes `superclaude install` fail. Rerun
 `superclaude install` to retry. When the Orca CLI is installed, the same step
 asks it to install its own skills (`computer-use`, `orca-cli`, `orchestration`).
 
+**skill-creator.** `skill-creator@claude-plugins-official` is Anthropic's plugin
+for building and testing skills. To opt out, set
+`"skill-creator@claude-plugins-official": false` under `enabledPlugins` in
+`~/.claude/settings.json`. No skill or command under `src/superclaude/` or
+`plugins/` in the IronClaude repository is named `skill-creator` (checked on
+2026-12-24; other people's plugins were not checked). The plugin puts its
+evaluation folders beside the skill it tests, as `<skill-name>-workspace/`. Only
+the IronClaude repository has a guard, and it refuses Claude Code's file writes
+only into `.claude/skills/<skill-name>-workspace/`, pointing them to
+`.dev/eval-workspaces/`; in other projects the folders stay beside the skill.
+
 **Playwright (off by default).** The `playwright@claude-plugins-official`
 plugin is off by default, because its browser server takes about 120 MB in
 every session. The defaults set it to `false`, and on a machine where earlier
@@ -611,7 +622,7 @@ reported by name and installed on a later run.
 
 ## Settings the installer fills in
 
-`superclaude install` and `superclaude update` merge the defaults below into `~/.claude/settings.json`. A key is added only when it is absent: a value you already set is never changed. Inside `env`, `enabledPlugins`, `extraKnownMarketplaces` and `modelSettings`, each name is checked on its own. A run that changes the file first copies it to `settings.json.bak.<UTC time>`. On a clean home folder the installer added 27 entries (the 10 top-level keys, 3 `env` names, 4 `modelSettings` models, 8 plugins and 2 marketplaces below). The source of this list is `src/superclaude/cli/user_settings_defaults.json`. This page does not explain what each Claude Code setting does; Claude Code's own documentation does.
+`superclaude install` and `superclaude update` merge the defaults below into `~/.claude/settings.json`. A key is added only when it is absent: a value you already set is never changed. Inside `env`, `enabledPlugins`, `extraKnownMarketplaces` and `modelSettings`, each name is checked on its own. A run that changes the file first copies it to `settings.json.bak.<UTC time>`. On a clean home folder the installer adds 29 entries (the 10 top-level keys, 3 `env` names, 5 `modelSettings` models, 9 plugins and 2 marketplaces below). The source of this list is `src/superclaude/cli/user_settings_defaults.json`. This page does not explain what each Claude Code setting does; Claude Code's own documentation does.
 
 | Key | Value the installer adds | Notes |
 |---|---|---|
@@ -634,6 +645,7 @@ reported by name and installed on a later run.
 | `enabledPlugins.notion@claude-plugins-official` | `true` | |
 | `enabledPlugins.dropbox@claude-plugins-official` | `true` | |
 | `enabledPlugins.google-cloud-storage@claude-plugins-official` | `true` | |
+| `enabledPlugins.skill-creator@claude-plugins-official` | `true` | See the skill-creator paragraph above |
 | `enabledPlugins.understand-anything@understand-anything` | `true` | |
 | `enabledPlugins.ponytail@ironclaude` | `true` | Pinned; see the Ponytail paragraph above |
 | `enabledPlugins.typesafe@ironclaude` | `true` | Pinned; see the TypeSafe paragraph above |

New file .dev/tasks/to-do/TASK-WF-issueSummary-20261224-064802/artifacts/t2-name-check.log (full contents):
search: tracked file names and skill or command name lines containing skill-creator under src/superclaude and plugins
file names matching: 0
name lines matching: 0
default counts (top-level, env, modelSettings, plugins, marketplaces): 10 3 5 9 2 = 29
plugin rows in installation.md: 9

New file .dev/tasks/to-do/TASK-WF-issueSummary-20261224-064802/artifacts/t2-pr-sentence.md (full contents):
In other projects the skill-creator plugin puts its evaluation folders beside the skill.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/getting-started/installation.md b/docs/getting-started/installation.md
index 54c4f3d36..c5d1f49cd 100644
--- a/docs/getting-started/installation.md
+++ b/docs/getting-started/installation.md
@@ -411,9 +411,9 @@ for building and testing skills. To opt out, set
 `plugins/` in the IronClaude repository is named `skill-creator` (checked on
 2026-12-24; other people's plugins were not checked). The plugin puts its
 evaluation folders beside the skill it tests, as `<skill-name>-workspace/`. Only
-the IronClaude repository has a guard that refuses Claude Code's file writes
-there and points them to `.dev/eval-workspaces/`; in other projects the folders
-stay beside the skill.
+the IronClaude repository has a guard, and it refuses Claude Code's file writes
+only into `.claude/skills/<skill-name>-workspace/`, pointing them to
+`.dev/eval-workspaces/`; in other projects the folders stay beside the skill.
 
 **Playwright (off by default).** The `playwright@claude-plugins-official`
 plugin is off by default, because its browser server takes about 120 MB in

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=docs/getting-started/installation.md:413 anchor=src/superclaude/hooks/scripts/reject-workspace-writes.sh:28 chk=n,y,n,n family=guard-scope-overclaim fix=Say the guard refuses writes only into `.claude/skills/<skill-name>-workspace/` first=A1 origin=new: The paragraph says the plugin puts its folders beside whichever skill it tests, and that the guard refuses writes "there". The guard only matches paths under `.claude/skills/`.
Saved-probe re-check hit locations (may be empty): docs/getting-started/installation.md:416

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
