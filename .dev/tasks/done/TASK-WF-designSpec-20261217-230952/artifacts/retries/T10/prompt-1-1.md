cf6aae8776188d654eefe0884b8b98add1a55668
Review one task for spec compliance.

Task brief: ## Task 10: Add the helper sentence and regenerate the helper style (owner switch D2)

Depends on: Task 9

In `src/superclaude/output-styles/pragmatic.md`, after the helper block that ends at the `<!-- helper:end -->` line 92 (the block that starts `Write every named thing`), add a new pair `<!-- helper:begin -->` and `<!-- helper:end -->` holding exactly this bullet (109 characters): `- A file a person decides on opens with background, what each answer does, risks. Return asks to your parent.` Regenerate `src/superclaude/output-styles/pragmatic-helper.md` with `uv run python src/superclaude/cli/pragmatic_helper.py --write` and confirm with `--check`. The generator joins blocks with a blank line and refuses text over `HELPER_MAX_CHARS` = 9600 (`src/superclaude/cli/pragmatic_helper.py:20,63-68`); the helper file is 9,486 characters before this change, so the sentence plus the join leaves 3 characters. If the generator refuses, use the 99-character fallback `- A file a person must decide on opens with a plain part: background, what each answer does, risks.` and record in `./artifacts/helper-fallback.md` that the parent-return rule does not reach helpers; never raise `HELPER_MAX_CHARS`. Also update the assertion in `tests/commands/test_plain_language_rule.py` to the sentence actually shipped.

Acceptance criteria:
- `uv run python src/superclaude/cli/pragmatic_helper.py --check` exits 0 and the shipped sentence is present in `pragmatic-helper.md`.
- The helper file is at most 9,600 characters (`wc -m`), and the generated helper file differs from the old one only by the new sentence.
- The Task 8 test for the helper sentence passes.

AC ids (source order):
T10.AC1: `uv run python src/superclaude/cli/pragmatic_helper.py --check` exits 0 and the shipped sentence is present in `pragmatic-helper.md`.
T10.AC2: The helper file is at most 9,600 characters (`wc -m`), and the generated helper file differs from the old one only by the new sentence.
T10.AC3: The Task 8 test for the helper sentence passes.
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
Start sha: cf6aae8776188d654eefe0884b8b98add1a55668
Diff against the start snapshot: diff --git a/src/superclaude/output-styles/pragmatic-helper.md b/src/superclaude/output-styles/pragmatic-helper.md
index 56f7c3ccc..f560f8aa8 100644
--- a/src/superclaude/output-styles/pragmatic-helper.md
+++ b/src/superclaude/output-styles/pragmatic-helper.md
@@ -23,6 +23,8 @@ description: Work rules for helper agents, generated from pragmatic.md by pragma
 
 - Write every named thing as its name followed by what it is in a few plain words, with its link or path, the first time it appears. A bare number or name is never enough. For example: issue 496 (William's bug report that a setting of CI=0 is wrongly treated as yes).
 
+- A file a person decides on opens with background, what each answer does, risks. Return asks to your parent.
+
 #### How and why questions
 
 - When asked WHY something failed: find the specific mechanism that distinguishes the failing case from the working one, grounded in the actual artifacts (read them, cite them). Never reach for a stock cause ("it's prose", "context limits", "it's hard"). If it cannot be verified, say so plainly instead of confabulating.
diff --git a/src/superclaude/output-styles/pragmatic.md b/src/superclaude/output-styles/pragmatic.md
index ba4a7352c..e50ad66dc 100644
--- a/src/superclaude/output-styles/pragmatic.md
+++ b/src/superclaude/output-styles/pragmatic.md
@@ -91,6 +91,12 @@ This applies to ALL message types: status, narration, next steps, tables, and qu
 
 <!-- helper:end -->
 
+<!-- helper:begin -->
+
+- A file a person decides on opens with background, what each answer does, risks. Return asks to your parent.
+
+<!-- helper:end -->
+
 - Follow every question or approval request with one line per possible answer saying what that answer would do. For example: Yes: I merge the pull request. No: it stays open and nothing changes. If those lines cannot be written, say what is missing instead of asking.
 - Before sending, check four things: whether someone who has not seen this work could follow it, whether every number or name is explained, whether every question has its answer lines, and whether every sentence is needed. If any check fails, rewrite the reply.
 


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the task adds one helper block (7 added lines) to src/superclaude/output-styles/pragmatic.md and regenerates src/superclaude/output-styles/pragmatic-helper.md with `uv run python src/superclaude/cli/pragmatic_helper.py --write`; it removes nothing. Dependents of the helper file: tests/cli/test_pragmatic_helper.py, tests/hooks/test_pragmatic_subagent.py, tests/cli/test_install_user_setup.py, tests/cli/test_install_keep.py and tests/unit/test_cli_install.py were run and pass; one more test file that reads it (the one for the hook installer) could not be run in this session because the launch-level guard blocks a command that names it, so no claim is made about it. Measured: the helper file was 9486 characters before (`wc -m` on `git show HEAD:` of it) and is 9597 after; `diff` of old and new shows only the two added lines (the sentence and its blank line); `pragmatic_helper.py --check` exits 0. The shipped sentence is the 109-character one of the task text, so the fallback and `./artifacts/helper-fallback.md` are not needed, and the Task 8 assertion constant already holds that sentence (no edit to the test file). The Task 8 test file now has 7 failing tests: the six templates and the reflect header-order test (Tasks 12 and 13).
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
