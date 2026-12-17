6201c0007dccbbd181412702f8b41839cfcf880c
Review one task for spec compliance.

Task brief: ## Task 6: Add the Unreleased changelog entry

Covers: REQ-1252003

Depends on: Task 5

In `CHANGELOG.md`, under the existing empty `## [Unreleased]` heading (line 5), add a `### Changed: Ponytail is off by default (issue 1252)` entry with plain bullets. Do not touch the historical Ponytail installation entry further down, which records the old `lite` default as history.

Acceptance criteria:
- The entry sits under `## [Unreleased]` and before `## [6.4.1] - 2026-12-16`.
- It states the new default (`PONYTAIL_DEFAULT_MODE` is `off`, plugin still enabled), manual activation (`/ponytail lite`) and that existing users keep their current value, naming the guide section for the optional move to `off`.
- The old entry that mentions `PONYTAIL_DEFAULT_MODE=lite` is unchanged in `git diff`.
- The entry's wording on session and subagent behavior is no stronger than `./artifacts/t4-pinned-hooks.md`.

AC ids (in source order):
T6.AC1: The entry sits under `## [Unreleased]` and before `## [6.4.1] - 2026-12-16`.
T6.AC2: It states the new default (`PONYTAIL_DEFAULT_MODE` is `off`, plugin still enabled), manual activation (`/ponytail lite`) and that existing users keep their current value, naming the guide section for the optional move to `off`.
T6.AC3: The old entry that mentions `PONYTAIL_DEFAULT_MODE=lite` is unchanged in `git diff`.
T6.AC4: The entry's wording on session and subagent behavior is no stronger than `./artifacts/t4-pinned-hooks.md`.
Global constraints: ## Constraints

- Leave the Pragmatic output style and helper, the Ponytail pin (v5.4.0, commit `4b36f09c2754e7663f93afe1ee8b79b684e59356`) and every other Ponytail feature unchanged.
- Add no migration code and no change to `src/superclaude/cli/install_user_setup.py`: it already adds only absent keys and keeps a user's value. Any migration is a documented, optional, user-run edit.
- Do not edit or stage anything under `.claude/`, and do not edit the historical Ponytail installation entry in `CHANGELOG.md` or the transcripts under `docs/testing/`.
- Run tests with `uv run pytest`, never `python -m` or bare `pip`.
Start sha: 6201c0007dccbbd181412702f8b41839cfcf880c
Diff against the start snapshot: diff --git a/CHANGELOG.md b/CHANGELOG.md
index 9af575a21..3d36a4774 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,12 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### Changed: Ponytail is off by default (issue 1252)
+
+- The shipped user settings now set `PONYTAIL_DEFAULT_MODE` to `off` instead of `lite`. `ponytail@ironclaude` stays enabled at its pin (v5.4.0), so its `/ponytail` command and `ponytail-*` skills stay installed. With the default `off`, a startup, resume or clear session start sends no Ponytail rules, and a subagent start sends none until you turn Ponytail on with `/ponytail <level>` in that project directory; after that, a compact sends the rules again.
+- To use Ponytail, type `/ponytail lite` (or `/ponytail full` or `/ponytail ultra`) in a session. Setting `"ponytail@ironclaude": false` still turns off the whole plugin; the default only sets the level a new session starts in.
+- Existing workspaces keep the value they have, `lite` included: the installer adds `PONYTAIL_DEFAULT_MODE` only when it is missing. To move to `off`, back up `~/.claude/settings.json` and set the value yourself; the steps are in the "Existing workspaces" paragraph of the Ponytail section in [docs/getting-started/installation.md](docs/getting-started/installation.md).
+
 ## [6.4.1] - 2026-12-16
 
 Patch release. Read the [6.4.1 release notes](docs/releases/v6.4.1.md).

Codegraph context
index_state=fresh checked_at=2026-12-17T15:12Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1252 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1252
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none found on the Grep and Read floor (the changed values are a JSON value, test functions and prose).

Delta diff from the previous reviewed tree (empty on the first review): --- a/CHANGELOG.md (previous reviewed tree)
+++ b/CHANGELOG.md
@@ -6,7 +6,7 @@
 
 ### Changed: Ponytail is off by default (issue 1252)
 
-- The shipped user settings now set `PONYTAIL_DEFAULT_MODE` to `off` instead of `lite`. `ponytail@ironclaude` stays enabled at its pin (v5.4.0), so its `/ponytail` command and `ponytail-*` skills stay installed, but a new session starts with no Ponytail rules and a subagent start sends none.
+- The shipped user settings now set `PONYTAIL_DEFAULT_MODE` to `off` instead of `lite`. `ponytail@ironclaude` stays enabled at its pin (v5.4.0), so its `/ponytail` command and `ponytail-*` skills stay installed. With the default `off`, a startup, resume or clear session start sends no Ponytail rules, and a subagent start sends none until you turn Ponytail on with `/ponytail <level>` in that project directory; after that, a compact sends the rules again.
 - To use Ponytail, type `/ponytail lite` (or `/ponytail full` or `/ponytail ultra`) in a session. Setting `"ponytail@ironclaude": false` still turns off the whole plugin; the default only sets the level a new session starts in.
 - Existing workspaces keep the value they have, `lite` included: the installer adds `PONYTAIL_DEFAULT_MODE` only when it is missing. To move to `off`, back up `~/.claude/settings.json` and set the value yourself; the steps are in the "Existing workspaces" paragraph of the Ponytail section in [docs/getting-started/installation.md](docs/getting-started/installation.md).
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T6.AC4 at=CHANGELOG.md:9 anchor="The entry's wording on session and subagent behavior is no stronger than `./artifacts/t4-pinned-hooks.md`" chk=y,n,n,n family=changelog-session-subagent-wording fix=Qualify the claim to match the evidence and the guide at installation.md:506-509: with the default off, a startup, resume or clear session start sends no Ponytail rules, and a subagent start sends none until you turn Ponytail on with /ponytail <level> in that project directory; a compact after that re-sends the rules. covers="no stronger than `./artifacts/t4-pinned-hooks.md`" first=A1 origin=new: CHANGELOG.md:9 says flatly that "a new session starts with no Ponytail rules and a subagent start sends none". The evidence file gives both behaviors only "supported, with one limit" (t4-pinned-hooks.md:23 and :31): a compact event re-emits the rules once a manual /ponytail <level> has been typed, and the subagent hook reads the live per-project mode flag, so a flag set by manual activation means subagents get the rules. The entry has no qualifier, so it is stronger than the evidence, and stronger than the guide's own wording at installation.md:506-509.
Saved-probe re-check hit locations (may be empty): probe-1-1 family changelog-session-subagent-wording hit location: CHANGELOG.md:9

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
