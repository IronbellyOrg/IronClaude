a3408edac4563b005550a8b23f560898b3de5143
Review one task for spec compliance.

Task brief: 
## Task 3: Add the fixed per-repo table of generated folders

Depends on: Task 1

Edit scripts/worktree_cleanup.py. Add GENERATED_FOLDERS_BY_REPO, a dict keyed by lowercase owner/repo (taken from facts.origin, the value gather_facts parses from git remote get-url origin; never the checkout folder name) whose values are tuples of folder paths anchored at the worktree top: .tmp/vitest-zod-cache, .anti-slop-plugin, .cache/typecheck and out. The implementer reads the exact owner/repo string for the IronOrca repo from that repo's own origin (read-only) and records it in a comment with the date; if it cannot be read, record the entry key as UNVERIFIED in the pull request and keep the table keyed by that best-known string. In the helper from Task 1, after facts.origin is known, move a path from ignored_unknown to ignored_generated only when its first path parts equal an entry for that repo and SECRET_NAME_RE (line 2365 area) does not match the full path. Unknown repos, an unreadable origin and a non-GitHub origin match nothing and refuse as today.

Acceptance criteria:
- test_generated_folders_table_matches_only_anchored_entries in tests/worktree_cleanup/test_claimed_state.py: the four folders under the table's repo key become generated; the same folder names under another repo, under a nested path (src/out/a), with a missing or non-GitHub origin and with an upper-case key variant behave as specified (key compared in lowercase, other repos refuse).
- test_a_secret_named_file_under_a_table_entry_stays_refused: a .pem file and an environment file under out/ stay in ignored_unknown.
- test_the_table_never_contains_a_never_generated_name fails if any entry equals or contains .env, .claude/history, .claude/projects, .serena (except a cache subfolder) or .git.
- Existing tests that pin an unknown ignored name as local state (tests/worktree_cleanup/test_rules.py line 613 and test_facts.py line 358) pass unchanged.

AC ids (in source order):
T3.AC1: test_generated_folders_table_matches_only_anchored_entries in tests/worktree_cleanup/test_claimed_state.py: the four folders under the table's repo key become generated; the same folder names under another repo, under a nested path (src/out/a), with a missing or non-GitHub origin and with an upper-case key variant behave as specified (key compared in lowercase, other repos refuse).
T3.AC2: test_a_secret_named_file_under_a_table_entry_stays_refused: a .pem file and an environment file under out/ stay in ignored_unknown.
T3.AC3: test_the_table_never_contains_a_never_generated_name fails if any entry equals or contains .env, .claude/history, .claude/projects, .serena (except a cache subfolder) or .git.
T3.AC4: Existing tests that pin an unknown ignored name as local state (tests/worktree_cleanup/test_rules.py line 613 and test_facts.py line 358) pass unchanged.
Global constraints: 
## Constraints

- All production code changes are in scripts/worktree_cleanup.py. The script is standalone: it imports only the standard library and never imports from src/superclaude.
- Fail closed everywhere: a value that cannot be read or checked keeps the worktree or refuses the save, as the script's module docstring says.
- The design sources are the files in .dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/ (REPORT.md, adversarial/merged-output.md with amendments A1 to A16 and the implementer notes, candidate-fixes.md, tier2-quality-engineer-hypothesis.md sections B to E, coordinator-addenda.md). A task that says "per the design" means those files; where they differ, the amendments in merged-output.md win.
- --skip is a person-only flag, like --as: the coordinator route stays archive then retire --apply with no new flag; no document may tell the coordinator or a worker to pass --skip.
- Existing guards in the suite stay true: no .remove( call in the script (tests/worktree_cleanup/test_runner.py AST guard), no literal .env or hosts.yml in the script, no new em dashes or en dashes in the script or any tests/worktree_cleanup file, new notes avoid the words listed in tests/worktree_cleanup/test_safety.py.
- The baseline before any change is 946 passed for tests/worktree_cleanup; every task keeps that suite green apart from the exact-text and stub edits it names.
- The pull request body lists every design choice that is not an owner ruling under the words "agent default, not an owner ruling": the generated-folder table and its four entries, the ranking by extension and size, the table key, the output styles byte compare, the not-saved glob list, the URL-password check outside .dev, the Orca linked issue exclusion and the single-digit issue number gap.
Start sha: a3408edac4563b005550a8b23f560898b3de5143
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 8413d3f4a..0cf524301 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -120,6 +120,22 @@ OUTPUT_STYLES_MAX_BYTES = 1024 * 1024
 SESSION_LOCK_PATH = ".claude/scheduled_tasks.lock"
 SESSION_LOCK_MAX_BYTES = 4096
 
+# Folders that are only build or test output in one repo, anchored at the worktree top and
+# keyed by the lowercase `owner/repo` of the origin remote (never by the checkout folder
+# name). An unknown repo, an unreadable origin or a non-GitHub origin matches nothing, so
+# the worktree is refused as before. Never list an environment file, `.claude/history`,
+# `.claude/projects`, `.serena` (but its cache) or `.git` here; a test pins that.
+# The IronOrca key was read from that checkout's origin
+# (https://github.com/IronbellyOrg/IronOrca.git) on 2026-12-21.
+GENERATED_FOLDERS_BY_REPO: dict[str, tuple[tuple[str, ...], ...]] = {
+    "ironbellyorg/ironorca": (
+        (".tmp", "vitest-zod-cache"),
+        (".anti-slop-plugin",),
+        (".cache", "typecheck"),
+        ("out",),
+    ),
+}
+
 EXIT_OK = 0
 EXIT_USAGE = 64
 EXIT_FAILED = 69
@@ -1466,18 +1482,34 @@ def _is_generated_claude_file(worktree: str, rel: str, proc_root: str) -> bool:
     return False
 
 
+def _in_generated_folder(rel: str, origin: OriginInfo | None) -> bool:
+    """True when ``rel`` lies in a folder the table lists for this repo and is no secret name."""
+    if origin is None:
+        return False
+    entries = GENERATED_FOLDERS_BY_REPO.get(f"{origin.owner}/{origin.repo}".lower())
+    if not entries or SECRET_NAME_RE.search(rel):
+        return False
+    parts = PurePosixPath(rel).parts
+    return any(parts[: len(entry)] == entry for entry in entries)
+
+
 def accept_generated_claude_state(
-    worktree: str, state: LocalState, proc_root: str = "/proc"
+    worktree: str,
+    state: LocalState,
+    proc_root: str = "/proc",
+    origin: OriginInfo | None = None,
 ) -> None:
-    """Move the claim's settings file, the sync-dev output styles and a dead session's lock
-    to ``ignored_generated``.
+    """Move the claim's settings file, the sync-dev output styles, a dead session's lock and
+    the table's folders for this repo to ``ignored_generated``.
 
     Judged by content, so a person's own file of the same name stays in ``ignored_unknown``.
     A file that cannot be read or checked also stays there (fail closed).
     """
     keep: list[str] = []
     for path in state.ignored_unknown:
-        if _is_generated_claude_file(worktree, path, proc_root):
+        if _is_generated_claude_file(worktree, path, proc_root) or _in_generated_folder(
+            path, origin
+        ):
             state.ignored_generated.append(path)
         else:
             keep.append(path)
@@ -1602,7 +1634,7 @@ def gather_facts(
     )
     facts.state = classify_status(out) if out is not None else None
     if facts.state is not None:
-        accept_generated_claude_state(wt.path, facts.state, proc_root)
+        accept_generated_claude_state(wt.path, facts.state, proc_root, facts.origin)
     out = read(["git", "log", "-1", "--format=%ct"], "git log")
     if out is not None and out.strip().isdigit():
         facts.last_commit_ts = float(out.strip())
diff --git a/tests/worktree_cleanup/test_claimed_state.py b/tests/worktree_cleanup/test_claimed_state.py
index 2108a6e3b..809440f3f 100644
--- a/tests/worktree_cleanup/test_claimed_state.py
+++ b/tests/worktree_cleanup/test_claimed_state.py
@@ -483,3 +483,123 @@ def test_a_dead_lock_alone_does_not_stop_a_retire(
     world.proc = proc_with(tmp_path, name="proc-lock")
     assert world.run("retire", "claimed", "--apply") == 0
     assert not path.exists()
+
+
+# Task 3: the fixed per-repo table of generated folders
+ORCA = "https://github.com/IronbellyOrg/IronOrca.git"
+TABLE_FOLDERS = (
+    ".tmp/vitest-zod-cache",
+    ".anti-slop-plugin",
+    ".cache/typecheck",
+    "out",
+)
+
+
+def classify(wc, origin, paths):
+    state = wc.LocalState(ignored_unknown=list(paths))
+    wc.accept_generated_claude_state("/nonexistent", state, "/nonexistent", origin)
+    return state
+
+
+def test_generated_folders_table_matches_only_anchored_entries(wc):
+    orca = wc.OriginInfo("IronbellyOrg", "IronOrca")
+    files = [f"{folder}/a/b.txt" for folder in TABLE_FOLDERS] + ["out"]
+    state = classify(wc, orca, files)
+    assert state.ignored_unknown == []
+    assert sorted(state.ignored_generated) == sorted(files)
+    # the key is compared in lowercase, whatever case the remote spells
+    assert (
+        classify(wc, wc.OriginInfo("IRONBELLYORG", "ironorca"), files).ignored_unknown
+        == []
+    )
+    assert set(wc.GENERATED_FOLDERS_BY_REPO) == {"ironbellyorg/ironorca"}
+    other = [
+        "src/out/a",
+        "src/.cache/typecheck/a",
+        "a/.tmp/vitest-zod-cache/x",
+        "output/a",
+        "outer",
+        ".cache/typecheck-old/a",
+        ".tmp/other/a",
+        ".cache/uvx/a",
+    ]
+    assert sorted(classify(wc, orca, other).ignored_unknown) == sorted(other)
+    for origin in (
+        wc.OriginInfo("IronbellyOrg", "IronClaude"),
+        wc.OriginInfo("someone", "IronOrca"),
+        None,  # unreadable, missing or non-GitHub origin
+    ):
+        assert classify(wc, origin, files).ignored_unknown == files
+
+
+def test_generated_folders_table_applies_through_gather_facts(
+    wc, runner_cls, throwaway_repo
+):
+    exclude = throwaway_repo.main / ".git" / "info" / "exclude"
+    exclude.write_text("out/\n.cache/typecheck/\n", encoding="utf-8")
+    path = throwaway_repo.add_worktree("tabled")
+    put(path, "out/report.txt", b"x\n")
+    put(path, ".cache/typecheck/info", b"x\n")
+    state, rule5, inp = judged(wc, runner_cls, throwaway_repo, path)
+    assert sorted(state.ignored_unknown) == [".cache/typecheck/info", "out/report.txt"]
+    assert rule5 is not None and "ignored local state" in rule5
+    git_in(throwaway_repo.main, "remote", "set-url", "origin", ORCA)
+    state, rule5, inp = judged(wc, runner_cls, throwaway_repo, path)
+    assert state.ignored_unknown == []
+    assert rule5 is None
+    assert wc.decide(inp).decision == "removable"
+    git_in(throwaway_repo.main, "remote", "set-url", "origin", "/a/local/path")
+    state, _, _ = judged(wc, runner_cls, throwaway_repo, path)
+    assert len(state.ignored_unknown) == 2
+
+
+def test_a_secret_named_file_under_a_table_entry_stays_refused(wc):
+    orca = wc.OriginInfo("IronbellyOrg", "IronOrca")
+    secrets = ["out/key.pem", "out/.env", "out/.env.local", ".anti-slop-plugin/id_rsa"]
+    fine = ["out/report.txt", ".anti-slop-plugin/notes.md"]
+    state = classify(wc, orca, secrets + fine)
+    assert sorted(state.ignored_unknown) == sorted(secrets)
+    assert sorted(state.ignored_generated) == sorted(fine)
+
+
+NEVER_GENERATED = (
+    (".claude", "history"),
+    (".claude", "projects"),
+    (".serena",),
+    (".git",),
+)
+
+
+def bad_entries(table):
+    """Entries that equal, contain or sit inside a never-generated name."""
+    bad = []
+    for key, entries in table.items():
+        for entry in entries:
+            if any(part.lower().startswith(".env") for part in entry):
+                bad.append((key, entry))
+            elif ".git" in entry:
+                bad.append((key, entry))
+            for name in NEVER_GENERATED:
+                if name == (".serena",) and entry[:2] == (".serena", "cache"):
+                    continue
+                if entry[: len(name)] == name or name[: len(entry)] == entry:
+                    bad.append((key, entry))
+    return bad
+
+
+def test_the_table_never_contains_a_never_generated_name(wc):
+    assert bad_entries(wc.GENERATED_FOLDERS_BY_REPO) == []
+    # the check itself catches each kind of bad entry
+    for entry in (
+        (".env",),
+        (".env.local",),
+        (".claude",),
+        (".claude", "history"),
+        (".claude", "projects", "x"),
+        (".serena",),
+        (".serena", "memories"),
+        ("a", ".git"),
+        (".git",),
+    ):
+        assert bad_entries({"o/r": (entry,)}), entry
+    assert bad_entries({"o/r": ((".serena", "cache"),)}) == []

Codegraph context
index_state: fresh
checked_at: 2026-12-21T21:34:46Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1342
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1342
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the dependents of changed symbols were not listed beyond the diff.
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
