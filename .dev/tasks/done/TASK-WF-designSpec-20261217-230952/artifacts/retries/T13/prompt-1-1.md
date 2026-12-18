6e2534d3cb5b4582a259b1db50c933112a7d7521
Review one task for spec compliance.

Task brief: ## Task 13: Add the section to the two closeout templates and their plugin copies (owner switch D1)

Depends on: Task 8

Edit `src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md` and `src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`, then copy each edited file byte for byte to `plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md` and `plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`. Constraints from the tests that read them: `tests/skills/test_closeout_protocol.py:3695-3719` pins the first line (a `<!-- slots: ... -->` comment that lists every `{{SLOT}}` of the body), the last line (the closeout marker comment), the absence of the words "title" and "release", of em and en dashes, and of home-folder paths and the repository source-tree path text; `tests/commands/test_closeout_command.py:159-176` requires the plugin skill folder to equal the source folder byte for byte. These templates have no title, so the section goes right after the slots comment line, as plain text with no `{{...}}` slot, with `Background:`, `What each answer does:` and `Risks:` lines that avoid the pinned words.

Acceptance criteria:
- `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py -v` passes.
- All four files (two source, two plugin) hold the heading `## In plain words` once and the two plugin files are byte-identical to their source files (`cmp` prints nothing).
- The Task 8 template assertions for the closeout templates pass.

AC ids (source order):
T13.AC1: `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py -v` passes.
T13.AC2: All four files (two source, two plugin) hold the heading `## In plain words` once and the two plugin files are byte-identical to their source files (`cmp` prints nothing).
T13.AC3: The Task 8 template assertions for the closeout templates pass.
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: 6e2534d3cb5b4582a259b1db50c933112a7d7521
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md b/plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md
index 96c104ee8..1b1203695 100644
--- a/plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md
+++ b/plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md
@@ -1,4 +1,10 @@
 <!-- slots: {{REPO}} {{PR}} {{DATE}} {{NAME}} {{COMMIT}} {{WHAT}} {{REASON}} {{CRITERIA}} {{LINK_SENTENCE}} -->
+## In plain words
+
+Background: A pull request for this issue was merged, and the closeout found that the issue is done.
+What each answer does: No answer needed.
+Risks: The issue is now closed; reopening it puts it back to open and changes nothing else.
+
 Closed after pull request {{REPO}}#{{PR}} merged on {{DATE}} by {{NAME}}, commit {{COMMIT}}. {{WHAT}}
 
 Why the issue is done: {{REASON}}
diff --git a/plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md b/plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md
index fa83fc1e5..317b5e666 100644
--- a/plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md
+++ b/plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md
@@ -1,4 +1,10 @@
 <!-- slots: {{REPO}} {{PR}} {{DATE}} {{NAME}} {{COMMIT}} {{REMAINING}} {{REASON}} -->
+## In plain words
+
+Background: A pull request for this issue was merged, and the closeout found that the issue is not done yet.
+What each answer does: No answer needed.
+Risks: The issue stays open, so the work that remains is still tracked.
+
 A pull request merged: {{REPO}}#{{PR}} on {{DATE}}, by {{NAME}}, commit {{COMMIT}}. The closeout checked whether this issue is done, and it is not yet.
 
 What remains:
diff --git a/src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md b/src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md
index 96c104ee8..1b1203695 100644
--- a/src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md
+++ b/src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md
@@ -1,4 +1,10 @@
 <!-- slots: {{REPO}} {{PR}} {{DATE}} {{NAME}} {{COMMIT}} {{WHAT}} {{REASON}} {{CRITERIA}} {{LINK_SENTENCE}} -->
+## In plain words
+
+Background: A pull request for this issue was merged, and the closeout found that the issue is done.
+What each answer does: No answer needed.
+Risks: The issue is now closed; reopening it puts it back to open and changes nothing else.
+
 Closed after pull request {{REPO}}#{{PR}} merged on {{DATE}} by {{NAME}}, commit {{COMMIT}}. {{WHAT}}
 
 Why the issue is done: {{REASON}}
diff --git a/src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md b/src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md
index fa83fc1e5..317b5e666 100644
--- a/src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md
+++ b/src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md
@@ -1,4 +1,10 @@
 <!-- slots: {{REPO}} {{PR}} {{DATE}} {{NAME}} {{COMMIT}} {{REMAINING}} {{REASON}} -->
+## In plain words
+
+Background: A pull request for this issue was merged, and the closeout found that the issue is not done yet.
+What each answer does: No answer needed.
+Risks: The issue stays open, so the work that remains is still tracked.
+
 A pull request merged: {{REPO}}#{{PR}} on {{DATE}}, by {{NAME}}, commit {{COMMIT}}. The closeout checked whether this issue is done, and it is not yet.
 
 What remains:


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the task adds an `## In plain words` section (6 added lines per file: the heading, a blank line, the three labelled lines and a blank line; no removed line) right after the slots comment line of src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md and not-done-note.md, and the two plugin copies plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md and not-done-note.md are byte copies (`cmp` prints nothing for both pairs). Dependents: the readers of the templates are tests/skills/test_closeout_protocol.py and tests/commands/test_closeout_command.py; both were run and pass (480 passed). The Task 8 file tests/commands/test_plain_language_rule.py now passes in full (22 passed). The section has no `{{...}}` slot, so the slots comment line still lists every slot of the body.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
