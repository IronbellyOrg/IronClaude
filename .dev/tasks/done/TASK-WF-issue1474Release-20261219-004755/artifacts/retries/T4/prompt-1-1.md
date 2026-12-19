5176af9b99abc6b89d4146e1a8c74c3ad0434f0a
Review one task for spec compliance.

Task brief: ## Task 4: Add the docs-commit test

Depends on: Task 3

In `tests/release_prep/test_docs_sync.py` add `test_writer_docs_commit_stays_in_scope_and_handles_paths` using the `writer_repo` fixture of Task 3. After the prep commit of the fixture, write a new file named `docs/new page.md`, one named `docs/a$b;c.md`, stage a rename of `docs/old.md` to `docs/renamed.md` with `git mv`, and stage a file under `.dev/tasks/`. Run `commit-docs 6.2.0 --base origin/dev-branch`. Assert: it returns 0; `git show --name-only --format= HEAD` lists exactly the four docs paths (both sides of the rename) and no prep path; the task file is still staged and not in that commit; a second `commit-docs` call makes no new commit.

Acceptance criteria:
- T4.AC1: One test, no matrix; it fails if a path with a space or a `$` is split, if the old side of the rename is left out, or if a prep path or the task file enters the docs commit.
- T4.AC2: `uv run pytest tests/release_prep/ -v` passes.
Global constraints: ## Constraints

- Build small (Clay's order, issue 1474): do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`. The shape and size models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`. Reuse first, delete first, smallest script, one small test per behaviour, script behaviour only, no test that pins skill or command wording, no test per error code, no matrix.
- Module list: one new file, `scripts/release_prep_write.py`. Test list: three new tests (the fixture goes into the existing `tests/release_prep/conftest.py`). Nothing else is new. No state file, no option nobody asked for, no new rules file.
- `scripts/release_prep.py` and `scripts/gen_retired_install_data.py` stay unchanged. The writer imports the first by name and runs the second as it is.
- Allowed files: the writer, `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md`, existing files under `tests/release_prep/`, only the prose pins of the removed text in `tests/skills/test_release_prep_protocol.py`, `tests/skills/test_release_prep_recovery.py`, `tests/skills/test_release_prep_runs_post_release.py`, `tests/skills/test_worker_contract.py` and `tests/docs/test_release_procedure.py`, and one `CHANGELOG.md` entry under `[Unreleased]`. Stop and ask before leaving this list. `docs/developer-guide/release-procedure.md` and `docs/developer-guide/release-pipeline.md` are not in it and stay as they are.
- Plain English in every changed text; no em or en dashes. The `CHANGELOG.md` heading starts with one of the five labels.
- Edit skill files under `src/superclaude/`, then run `make sync-dev`; never stage `.claude/` files.
- The pull request states the lines added and removed (code and tests apart) and names what was reused: `_section`, `_tags`, `_docs_commit`, `_notes_path`, `PREP_PATHS`, `DOCS_TITLE_PREFIX` and `main` of `scripts/release_prep.py`, and `scripts/gen_retired_install_data.py`.
Start sha: 5176af9b99abc6b89d4146e1a8c74c3ad0434f0a
Diff against the start snapshot: diff --git a/tests/release_prep/test_docs_sync.py b/tests/release_prep/test_docs_sync.py
index 36e5f8a0d..4f74ea411 100644
--- a/tests/release_prep/test_docs_sync.py
+++ b/tests/release_prep/test_docs_sync.py
@@ -610,3 +610,33 @@ def test_the_path_listings_are_read_with_nul_separators(docs_world, call):
         for c in docs_world.calls
         if c[:3] == ["git", "diff", "--cached"] and "-z" not in c
     ] == []
+
+
+# --- the writer's docs commit, on a real repository (conftest `writer_repo`) -------------------------
+
+
+def test_writer_docs_commit_stays_in_scope_and_handles_paths(writer_repo):
+    w = writer_repo
+    assert w.run("edit", "6.2.0") == 0
+    w.put("docs/releases/v6.2.0.md", "Notes for 6.2.0\n")
+    assert w.run("commit", "6.2.0", "--base", w.base) == 0
+    # what the docs update wrote: names with a space and shell characters, a staged rename
+    w.put("docs/new page.md", "a\n")
+    w.put("docs/a$b;c.md", "b\n")
+    w.git("mv", "docs/old.md", "docs/renamed.md")
+    w.put(".dev/tasks/x/x.md", "task\n")
+    w.git("add", ".dev/tasks")
+    assert w.run("commit-docs", "6.2.0", "--base", w.base) == 0
+    shown = w.git("show", "--no-renames", "--name-only", "--format=", "-z", "HEAD")
+    assert set(shown.split("\0")) - {""} == {
+        "docs/new page.md",
+        "docs/a$b;c.md",
+        "docs/renamed.md",
+        "docs/old.md",
+    }  # both sides of the rename, no prep path, no task file
+    assert w.git("diff", "--cached", "--name-only").split() == [".dev/tasks/x/x.md"]
+    head = w.git("rev-parse", "HEAD")
+    assert (
+        w.run("commit-docs", "6.2.0", "--base", w.base) == 0
+    )  # a rerun makes no commit
+    assert w.git("rev-parse", "HEAD") == head


Codegraph context: index_state: fresh; checked_at: 2026-12-19T00:55:34Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1474; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1474
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none: a new test function in a test module; it uses the writer_repo fixture of conftest; the whole directory ran: 393 passed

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
