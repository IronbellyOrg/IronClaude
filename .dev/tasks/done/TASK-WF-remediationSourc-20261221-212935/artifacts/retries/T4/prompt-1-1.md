671926754e4d70213028fa8e3c2697f64a84b199
Review one task for spec compliance.

Task brief: 
## Task 4: Stop counting the uv cache's .git as another checkout

Edit scripts/worktree_cleanup.py. Add GENERATED_CHECKOUT_PATHS equal to ((".cache", "uv"),). In walk_worktree (line 1397), after the loop, drop from the nested list every entry whose relative path parts contain a consecutive pair from GENERATED_CHECKOUT_PATHS (one filter after the loop covers both append sites at lines 1413 and 1415, directory and file form). Do not reuse BUILD_OUTPUT_PATHS: a clone under .claude/skills/x/.git must still count.

Acceptance criteria:
- test_walk_worktree_skips_a_git_inside_the_uv_cache in tests/worktree_cleanup/test_claimed_state.py builds a tmp tree (no git needed): .cache/uv/sdists-v9/.git as a directory, relative-home/.cache/uv/sdists-v9/.git and a .git file inside .cache/uv/x disappear from nested_checkouts; .claude/skills/x/.git, .cache/other/.git, uv/.git and .cache/uvx/.git stay.
- An end-to-end case with real git: before the change rule 6 returns holds another checkout for a worktree with an ignored relative-home/.cache/uv/sdists-v9/.git, after it the worktree is removable; the existing nested-checkout test (tests/worktree_cleanup/test_facts.py line 434 area) passes unchanged.

AC ids (in source order):
T4.AC1: test_walk_worktree_skips_a_git_inside_the_uv_cache in tests/worktree_cleanup/test_claimed_state.py builds a tmp tree (no git needed): .cache/uv/sdists-v9/.git as a directory, relative-home/.cache/uv/sdists-v9/.git and a .git file inside .cache/uv/x disappear from nested_checkouts; .claude/skills/x/.git, .cache/other/.git, uv/.git and .cache/uvx/.git stay.
T4.AC2: An end-to-end case with real git: before the change rule 6 returns holds another checkout for a worktree with an ignored relative-home/.cache/uv/sdists-v9/.git, after it the worktree is removable; the existing nested-checkout test (tests/worktree_cleanup/test_facts.py line 434 area) passes unchanged.
Global constraints: 
## Constraints

- All production code changes are in scripts/worktree_cleanup.py. The script is standalone: it imports only the standard library and never imports from src/superclaude.
- Fail closed everywhere: a value that cannot be read or checked keeps the worktree or refuses the save, as the script's module docstring says.
- The design sources are the files in .dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/ (REPORT.md, adversarial/merged-output.md with amendments A1 to A16 and the implementer notes, candidate-fixes.md, tier2-quality-engineer-hypothesis.md sections B to E, coordinator-addenda.md). A task that says "per the design" means those files; where they differ, the amendments in merged-output.md win.
- --skip is a person-only flag, like --as: the coordinator route stays archive then retire --apply with no new flag; no document may tell the coordinator or a worker to pass --skip.
- Existing guards in the suite stay true: no .remove( call in the script (tests/worktree_cleanup/test_runner.py AST guard), no literal .env or hosts.yml in the script, no new em dashes or en dashes in the script or any tests/worktree_cleanup file, new notes avoid the words listed in tests/worktree_cleanup/test_safety.py.
- The baseline before any change is 946 passed for tests/worktree_cleanup; every task keeps that suite green apart from the exact-text and stub edits it names.
- The pull request body lists every design choice that is not an owner ruling under the words "agent default, not an owner ruling": the generated-folder table and its four entries, the ranking by extension and size, the table key, the output styles byte compare, the not-saved glob list, the URL-password check outside .dev, the Orca linked issue exclusion and the single-digit issue number gap.
Start sha: 671926754e4d70213028fa8e3c2697f64a84b199
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 0cf524301..83382da9f 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -104,6 +104,11 @@ BUILD_OUTPUT_PATHS = (
     (".claude", "templates"),
 )
 
+# A `.git` under one of these is a package cache's own checkout, not a person's clone, so
+# `walk_worktree` does not count it. Not all of BUILD_OUTPUT_PATHS: a clone under
+# `.claude/skills/x/.git` may hold unpushed commits and still counts.
+GENERATED_CHECKOUT_PATHS = ((".cache", "uv"),)
+
 # What the issue claim writes to `.claude/settings.local.json` in a worker worktree
 # (`prepare_worker_settings` in the sc-issue-protocol `orca_worktree.py`; a test keeps
 # the two in step). A file that parses to exactly one of these is generated state.
@@ -1588,6 +1593,16 @@ def walk_worktree(top: str) -> tuple[int, list[str], list[str]]:
                 size += os.lstat(os.path.join(dirpath, fname)).st_size
             except OSError as exc:
                 errors.append(f"{exc.filename}: {exc.strerror}")
+
+    def in_generated_checkout(rel: str) -> bool:
+        parts = PurePosixPath(rel.replace(os.sep, "/")).parts
+        return any(
+            parts[i : i + len(pair)] == pair
+            for pair in GENERATED_CHECKOUT_PATHS
+            for i in range(len(parts) - len(pair) + 1)
+        )
+
+    nested = [rel for rel in nested if not in_generated_checkout(rel)]
     return size, nested, errors
 
 
diff --git a/tests/worktree_cleanup/test_claimed_state.py b/tests/worktree_cleanup/test_claimed_state.py
index 809440f3f..c351d215e 100644
--- a/tests/worktree_cleanup/test_claimed_state.py
+++ b/tests/worktree_cleanup/test_claimed_state.py
@@ -603,3 +603,47 @@ def test_the_table_never_contains_a_never_generated_name(wc):
     ):
         assert bad_entries({"o/r": (entry,)}), entry
     assert bad_entries({"o/r": ((".serena", "cache"),)}) == []
+
+
+# Task 4: a `.git` inside the uv cache is not another checkout
+def test_walk_worktree_skips_a_git_inside_the_uv_cache(wc, tmp_path):
+    gone = (
+        ".cache/uv/sdists-v9/.git",
+        "relative-home/.cache/uv/sdists-v9/.git",
+    )
+    kept = (
+        ".claude/skills/x/.git",
+        ".cache/other/.git",
+        "uv/.git",
+        ".cache/uvx/.git",
+    )
+    for rel in (*gone, *kept):
+        (tmp_path / rel).mkdir(parents=True)
+    (tmp_path / ".cache" / "uv" / "x").mkdir()
+    (tmp_path / ".cache" / "uv" / "x" / ".git").write_text("gitdir: /elsewhere\n")
+    _, nested, errors = wc.walk_worktree(str(tmp_path))
+    assert errors == []
+    assert sorted(nested) == sorted(kept)
+    assert wc.GENERATED_CHECKOUT_PATHS == ((".cache", "uv"),)
+
+
+def test_a_git_inside_the_uv_cache_no_longer_holds_another_checkout(
+    wc, runner_cls, throwaway_repo
+):
+    exclude = throwaway_repo.main / ".git" / "info" / "exclude"
+    exclude.write_text("relative-home/\n", encoding="utf-8")
+    path = throwaway_repo.add_worktree("uvcache")
+    (path / "relative-home" / ".cache" / "uv" / "sdists-v9" / ".git").mkdir(
+        parents=True
+    )
+    put(path, "relative-home/.cache/uv/sdists-v9/a", b"x\n")
+    _, facts = facts_for(wc, runner_cls, throwaway_repo, path)
+    assert facts.nested_checkouts == []
+    inp = inputs_for(wc, facts)
+    assert wc._rule6(inp)[0] is None
+    assert wc.decide(inp).decision == "removable"
+    # a person's clone elsewhere in an ignored folder still holds the worktree
+    (path / "relative-home" / "clone" / ".git").mkdir(parents=True)
+    _, facts = facts_for(wc, runner_cls, throwaway_repo, path)
+    assert facts.nested_checkouts == ["relative-home/clone/.git"]
+    assert "holds another checkout" in wc._rule6(inputs_for(wc, facts))[0]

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
