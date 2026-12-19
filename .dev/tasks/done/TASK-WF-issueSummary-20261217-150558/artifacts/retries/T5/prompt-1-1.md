ca81b8aad95b391ec336ae7c32953d597ba6f4e5
Review one task for spec compliance.

Task brief: ## Task 5: Rewrite the Ponytail section of the installation guide

Covers: REQ-1252003

Depends on: Task 4

In `docs/getting-started/installation.md`, update the Ponytail text (about lines 448 to 565) and the defaults table row for `env.PONYTAIL_DEFAULT_MODE` (about line 609, value `lite` becomes `off`). Say only what `./artifacts/t4-pinned-hooks.md` supports; where that file says `not checked`, word the sentence as not verified instead of asserting it. The changes:

- The opening paragraph (about lines 451 to 453): replace "runs in its always-on `lite` mode" with: the plugin stays installed and enabled, and the installer sets `PONYTAIL_DEFAULT_MODE` to `off` under `env` unless the user already set it.
- The "In `lite`, every session start" list and the "Every subagent gets the same rules" paragraph (about lines 504 to 515): make clear they describe a session whose mode is `lite`, `full` or `ultra`; with the default `off` a session start and a subagent start get no Ponytail rules.
- The mode paragraph (about lines 537 to 547): add manual activation (`/ponytail lite`, `/ponytail full`, `/ponytail ultra` turn it on for the session; bare `/ponytail` switches on at `full` when the default is `off`), and keep the `PONYTAIL_DEFAULT_MODE` override text.
- Add a short paragraph on existing users: the installer adds the key only when it is absent, so a workspace that already has `lite` (or any other value) keeps it; to move to the new default the user edits `PONYTAIL_DEFAULT_MODE` to `off` in `~/.claude/settings.json` after copying that file to a backup. No script does this for them.
- Add one or two sentences separating the two switches: `PONYTAIL_DEFAULT_MODE` only sets what a new session starts in, while `"ponytail@ironclaude": false` (the existing opt-out paragraph, unchanged) disables the whole plugin including its skills and `/ponytail` command.
- Keep the band and ledger paragraph (about lines 526 to 535) as it is, since the band module runs in every mode, and state in this task's wording that the band and ledger are not part of the default change.

Acceptance criteria:
- The guide no longer calls Ponytail "always-on" or says the installer sets `PONYTAIL_DEFAULT_MODE` to `lite`; a search of the file for those phrases finds none.
- The defaults table row for `env.PONYTAIL_DEFAULT_MODE` shows `off` and still points at the Ponytail paragraph.
- The guide states the new default, manual activation with `/ponytail lite`, that an existing user's value (including `lite`) is kept, the optional backed-up edit to move to `off`, and the difference between the default mode and disabling the plugin.
- No sentence about session or subagent behavior is stronger than the evidence in `./artifacts/t4-pinned-hooks.md`.
- The opt-out, pin-moving, unpinned-migration and band/ledger paragraphs are otherwise unchanged in `git diff`.

AC ids (in source order):
T5.AC1: The guide no longer calls Ponytail "always-on" or says the installer sets `PONYTAIL_DEFAULT_MODE` to `lite`; a search of the file for those phrases finds none.
T5.AC2: The defaults table row for `env.PONYTAIL_DEFAULT_MODE` shows `off` and still points at the Ponytail paragraph.
T5.AC3: The guide states the new default, manual activation with `/ponytail lite`, that an existing user's value (including `lite`) is kept, the optional backed-up edit to move to `off`, and the difference between the default mode and disabling the plugin.
T5.AC4: No sentence about session or subagent behavior is stronger than the evidence in `./artifacts/t4-pinned-hooks.md`.
T5.AC5: The opt-out, pin-moving, unpinned-migration and band/ledger paragraphs are otherwise unchanged in `git diff`.
Global constraints: ## Constraints

- Leave the Pragmatic output style and helper, the Ponytail pin (v5.4.0, commit `4b36f09c2754e7663f93afe1ee8b79b684e59356`) and every other Ponytail feature unchanged.
- Add no migration code and no change to `src/superclaude/cli/install_user_setup.py`: it already adds only absent keys and keeps a user's value. Any migration is a documented, optional, user-run edit.
- Do not edit or stage anything under `.claude/`, and do not edit the historical Ponytail installation entry in `CHANGELOG.md` or the transcripts under `docs/testing/`.
- Run tests with `uv run pytest`, never `python -m` or bare `pip`.
Start sha: ca81b8aad95b391ec336ae7c32953d597ba6f4e5
Diff against the start snapshot: diff --git a/docs/getting-started/installation.md b/docs/getting-started/installation.md
index ec0b597cc..ea74943c6 100644
--- a/docs/getting-started/installation.md
+++ b/docs/getting-started/installation.md
@@ -448,9 +448,11 @@ would use your own `TYPESAFE_API_KEY`. To opt out, set
 **Ponytail.** `ponytail@ironclaude` is Ponytail v5.4.0 from
 `DietrichGebert/ponytail`, pinned to commit
 `4b36f09c2754e7663f93afe1ee8b79b684e59356`. It adds the `ponytail-*` skills and
-the `/ponytail` command, and runs in its always-on `lite` mode: the installer
-sets `PONYTAIL_DEFAULT_MODE` to `lite` under `env` in `~/.claude/settings.json`
-unless you already set it. The behaviour below is that of v5.4.0.
+the `/ponytail` command. It stays installed and enabled, but a new session
+starts with Ponytail off: the installer sets `PONYTAIL_DEFAULT_MODE` to `off`
+under `env` in `~/.claude/settings.json` unless you already set it. You turn
+Ponytail on by hand with `/ponytail lite`, as described below. The behaviour
+below is that of v5.4.0.
 
 Ponytail's hooks run with your permissions, so IronClaude installs it only at
 the pinned commit, through its own marketplace named `ironclaude`. Every
@@ -501,7 +503,12 @@ options (such as `ledger`) again on `ponytail@ironclaude` if you had changed
 them. Later installs do not add `ponytail@ponytail` back. To keep upstream
 Ponytail instead, set `"ponytail@ironclaude": false`.
 
-In `lite`, every session start:
+With the default `off`, a startup, resume or clear session start writes no mode
+flag and sends Claude no Ponytail rules, no codebase map and no statusline note,
+and a subagent start sends no rules either. After you turn Ponytail on, a
+compact in the same project directory sends the rules again, because it re-runs
+the session-start hook at the level you set by hand. When the mode is `lite`,
+whether you turned it on or your settings default it, every session start:
 
 - injects Ponytail's rules at the lite level ("Build what was asked. Name the
   smaller option in one line and let the user pick."). The rules include the
@@ -510,11 +517,11 @@ In `lite`, every session start:
 - appends a short map of the codebase (set `PONYTAIL_MAP=0` to turn the map off);
 - records the mode in `~/.claude/.ponytail-active`.
 
-Every subagent gets the same rules. `PONYTAIL_SUBAGENT_MATCHER`, a
+While the mode is on, every subagent gets the same rules. `PONYTAIL_SUBAGENT_MATCHER`, a
 case-insensitive regular expression on the agent type, limits which subagents
 get them; it is best-effort and injects anyway when the expression is invalid.
 
-If your user settings have no `statusLine`, the first session on the workspace
+If the mode is on and your user settings have no `statusLine`, the first session on the workspace
 gets a one-time note asking Claude to offer to set up Ponytail's statusline
 badge. Ponytail copies `ponytail-statusline.sh` into `~/.claude` and writes
 `~/.claude/.ponytail-statusline-nudged`, so the note is not repeated. The first
@@ -534,9 +541,9 @@ running. The ledger is on by default: set Ponytail's `ledger` option to `false`
 to stop it (in `/config` it is the row titled "Task board"; the value is saved
 under `pluginConfigs` in your settings).
 
-To change the mode for the rest of the session, type `/ponytail off`,
-`/ponytail lite`, `/ponytail full` or `/ponytail ultra`; a message that is
-exactly "stop ponytail" or "normal mode" also turns it off. The level is stored
+To turn Ponytail on for the rest of the session, type `/ponytail lite`,
+`/ponytail full` or `/ponytail ultra`; `/ponytail off`, and a message that is
+exactly "stop ponytail" or "normal mode", turn it off again. The level is stored
 per project directory, so each worktree has its own, and any new session,
 `/clear` or resume in that directory sets it back to the default. Bare
 `/ponytail` reports the level when Ponytail is on, and switches it on at the
@@ -546,6 +553,20 @@ default, set `PONYTAIL_DEFAULT_MODE` under `env` in `~/.claude/settings.json` to
 `/ponytail default <mode>`, which prints "PONYTAIL DEFAULT SET" but has no
 effect while the variable is set.
 
+The default and the plugin are two separate switches. `PONYTAIL_DEFAULT_MODE`
+only sets the level a new session starts in: with `off` the plugin stays
+installed and enabled, so its `ponytail-*` skills and the `/ponytail` command
+keep working, and IronClaude's change to this default does not touch the band
+and ledger described above. Setting `"ponytail@ironclaude": false` (next
+paragraph) turns off the whole plugin instead.
+
+**Existing workspaces.** The installer adds `PONYTAIL_DEFAULT_MODE` only when it
+is missing, so a workspace that already has `lite` (written by an earlier
+IronClaude release, or set by you) keeps `lite`, and so does any other value you
+set; later installs do not change it. To move such a workspace to the new
+default, first copy `~/.claude/settings.json` to a backup, then set
+`PONYTAIL_DEFAULT_MODE` to `off` under `env`. Nothing does this for you.
+
 To opt out, set `"ponytail@ironclaude": false` under `enabledPlugins` in
 `~/.claude/settings.json`. Do not delete the key: the next install adds it back
 as `true`. Do not only run `claude plugin uninstall` either: the next
@@ -606,7 +627,7 @@ reported by name and installed on a later run.
 | `enableArtifact` | `false` | See "Startup size settings" above |
 | `env.CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` | `1` | |
 | `env.CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION` | `5000` | |
-| `env.PONYTAIL_DEFAULT_MODE` | `lite` | See the Ponytail paragraph above |
+| `env.PONYTAIL_DEFAULT_MODE` | `off` | See the Ponytail paragraph above |
 | `modelSettings.gpt-6-astra`, `.gpt-6.1-sol`, `.gpt-6-sol`, `.gpt-5.6-sol` | `{"effortLevel": "xhigh"}` for each model | |
 | `enabledPlugins.frontend-design@claude-plugins-official` | `true` | |
 | `enabledPlugins.playwright@claude-plugins-official` | `false` | Off by default; see the Playwright paragraph above |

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
