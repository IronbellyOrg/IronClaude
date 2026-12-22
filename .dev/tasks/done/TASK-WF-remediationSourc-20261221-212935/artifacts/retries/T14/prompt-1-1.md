8c57827da12451ee1e5618e99f7d406904119600
Review one task for spec compliance.

Task brief: 
## Task 14: Let --as save a person's untracked files outside .dev, with the URL-password check

Depends on: Task 10

Edit scripts/worktree_cleanup.py. In _rule5 (lines 2185 to 2206) change the untracked-outside-.dev refusal at lines 2191 to 2192 to if s.untracked_outside_dev and not i.reason. In archive_worktree add untracked_outside_dev to the candidates when reason is set (they join the untracked list, so they get check_save_paths, the secret-name check, digests, the copy loop and the git clean registration like .dev files; they are never dropped by the limit). Give first_secret (line 2469) a keyword-only parameter urls=False and call file_has_secret with urls=urls (line 2454 already supports it); archive passes urls=True for every kept candidate whose first path part is not .dev or .superclaude. Plain archive without --as still refuses untracked files outside .dev at rule 5 (exit 64 with 1 untracked file outside .dev).

Acceptance criteria:
- tests/worktree_cleanup/test_rules.py lines 998 to 1004 and the (untracked, 5) parameter at line 1016 are updated: under a reason the case is removable with the note as abandoned; without a reason it is still rule 5; ignored_unknown and an environment file still refuse under --as (line 1000 unchanged).
- test_outside_dev_untracked_file_is_saved_with_as: docs/memory/reflect/x.md untracked, as_reason is ok, the folder holds files/docs/memory/reflect/x.md and Setup.remove_as removes the worktree.
- test_outside_dev_file_with_a_url_password_refuses_and_skip_clears_it: a file under docs with a URL that carries a password refuses with possible secret in docs/x.md (the value never printed), --skip docs/x.md lets the save succeed and the file is cleared at retire; a token in an outside-.dev file refuses; a file edited while terminals close keeps the worktree with changed since the terminals were closed; the existing tests that call first_secret with the default (tests/worktree_cleanup/test_archive.py lines 1035 and 1743) keep passing.

AC ids (in source order):
T14.AC1: tests/worktree_cleanup/test_rules.py lines 998 to 1004 and the (untracked, 5) parameter at line 1016 are updated: under a reason the case is removable with the note as abandoned; without a reason it is still rule 5; ignored_unknown and an environment file still refuse under --as (line 1000 unchanged).
T14.AC2: test_outside_dev_untracked_file_is_saved_with_as: docs/memory/reflect/x.md untracked, as_reason is ok, the folder holds files/docs/memory/reflect/x.md and Setup.remove_as removes the worktree.
T14.AC3: test_outside_dev_file_with_a_url_password_refuses_and_skip_clears_it: a file under docs with a URL that carries a password refuses with possible secret in docs/x.md (the value never printed), --skip docs/x.md lets the save succeed and the file is cleared at retire; a token in an outside-.dev file refuses; a file edited while terminals close keeps the worktree with changed since the terminals were closed; the existing tests that call first_secret with the default (tests/worktree_cleanup/test_archive.py lines 1035 and 1743) keep passing.
Global constraints: 
## Constraints

- All production code changes are in scripts/worktree_cleanup.py. The script is standalone: it imports only the standard library and never imports from src/superclaude.
- Fail closed everywhere: a value that cannot be read or checked keeps the worktree or refuses the save, as the script's module docstring says.
- The design sources are the files in .dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/ (REPORT.md, adversarial/merged-output.md with amendments A1 to A16 and the implementer notes, candidate-fixes.md, tier2-quality-engineer-hypothesis.md sections B to E, coordinator-addenda.md). A task that says "per the design" means those files; where they differ, the amendments in merged-output.md win.
- --skip is a person-only flag, like --as: the coordinator route stays archive then retire --apply with no new flag; no document may tell the coordinator or a worker to pass --skip.
- Existing guards in the suite stay true: no .remove( call in the script (tests/worktree_cleanup/test_runner.py AST guard), no literal .env or hosts.yml in the script, no new em dashes or en dashes in the script or any tests/worktree_cleanup file, new notes avoid the words listed in tests/worktree_cleanup/test_safety.py.
- The baseline before any change is 946 passed for tests/worktree_cleanup; every task keeps that suite green apart from the exact-text and stub edits it names.
- The pull request body lists every design choice that is not an owner ruling under the words "agent default, not an owner ruling": the generated-folder table and its four entries, the ranking by extension and size, the table key, the output styles byte compare, the not-saved glob list, the URL-password check outside .dev, the Orca linked issue exclusion and the single-digit issue number gap.
Start sha: 8c57827da12451ee1e5618e99f7d406904119600
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index d2f0d9c37..8e6a3d107 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -2439,7 +2439,7 @@ def _rule5(i: RuleInputs) -> str | None:
     if s.changed_tracked and not i.reason:  # under a reason they are saved as patches
         changed = _plural(len(s.changed_tracked), "changed tracked file")
         return f"{changed}; --as <label> saves them as a patch"
-    if s.untracked_outside_dev:
+    if s.untracked_outside_dev and not i.reason:  # under a reason they are saved too
         return f"{_plural(len(s.untracked_outside_dev), 'untracked file')} outside .dev"
     if s.ignored_unknown:
         shown = ", ".join(s.ignored_unknown[:3])
@@ -2723,11 +2723,19 @@ def file_has_secret(path: str, *, urls: bool = False) -> bool:
     return _scan_stream(path, urls=urls)
 
 
-def first_secret(worktree: str, rels: Sequence[str]) -> str | None:
-    """The first saved path whose name or content looks like a secret, else None."""
+def first_secret(
+    worktree: str, rels: Sequence[str], *, urls: bool = False
+) -> str | None:
+    """The first saved path whose name or content looks like a secret, else None.
+
+    With ``urls`` a URL that carries a password counts too (archive passes it for files
+    outside .dev and .superclaude).
+    """
     for rel in rels:
-        # shortcut: saved .dev and .superclaude files get name and token checks only, no URL-password check, so a real password pasted into a note is copied to the evidence repo; add urls=True here once the follow-up chooses between refusing, warning and a per-note allow marker.
-        if SECRET_NAME_RE.search(rel) or file_has_secret(os.path.join(worktree, rel)):
+        # shortcut: saved .dev and .superclaude files get name and token checks only, no URL-password check, so a real password pasted into a note is copied to the evidence repo; pass urls=True for them too once the follow-up chooses between refusing, warning and a per-note allow marker.
+        if SECRET_NAME_RE.search(rel) or file_has_secret(
+            os.path.join(worktree, rel), urls=urls
+        ):
             return rel
     return None
 
@@ -4376,8 +4384,19 @@ def archive_worktree(
         problem = scan_nested_repos(runner, nested, worktree)
         if problem:
             return _fail(problem)
-        secret = first_secret(
-            worktree, [p for p in stored if not p.startswith(scanned)]
+        # files outside .dev and .superclaude (saved under --as) get the URL-password check too
+        secret = next(
+            (
+                p
+                for p in stored
+                if not p.startswith(scanned)
+                and first_secret(
+                    worktree,
+                    [p],
+                    urls=PurePosixPath(p).parts[0] not in (".dev", ".superclaude"),
+                )
+            ),
+            None,
         )
     except (OSError, ValueError) as exc:
         return _fail(f"a file could not be read ({type(exc).__name__})")
diff --git a/tests/worktree_cleanup/test_rules.py b/tests/worktree_cleanup/test_rules.py
index 87f23e7bd..7792a172c 100644
--- a/tests/worktree_cleanup/test_rules.py
+++ b/tests/worktree_cleanup/test_rules.py
@@ -1118,15 +1118,20 @@ def test_changed_tracked_files_message_names_as(wc, good):
     assert wc._rule5(reasoned(wc, inp, "abandoned")) is None
 
 
-def test_rule_5_under_a_reason_accepts_tracked_edits_but_nothing_else(wc, good):
+def test_rule_5_under_a_reason_accepts_tracked_edits_and_untracked_files_only(wc, good):
     edited = with_facts(wc, good, state=state(wc, changed_tracked=["a", "b"]))
     assert wc.decide(reasoned(wc, edited, "abandoned")).decision == "removable"
     assert (
         wc.decide(dataclasses.replace(edited)).reason
         == "2 changed tracked files; --as <label> saves them as a patch"
     )
+    # untracked files outside .dev are saved under a reason; without one they still refuse
+    loose = with_facts(wc, good, state=state(wc, untracked_outside_dev=["x"]))
+    d = wc.decide(reasoned(wc, loose, "abandoned"))
+    assert (d.decision, d.rule, d.note) == ("removable", None, "as abandoned")
+    d = wc.decide(loose)
+    assert (d.rule, d.reason) == (5, "1 untracked file outside .dev")
     for change, reason in (
-        ({"untracked_outside_dev": ["x"]}, "1 untracked file outside .dev"),
         ({"ignored_unknown": [".env"]}, "ignored local state: .env"),
     ):
         inp = reasoned(wc, with_facts(wc, good, state=state(wc, **change)), "abandoned")
@@ -1143,7 +1148,7 @@ def test_rule_5_under_a_reason_accepts_tracked_edits_but_nothing_else(wc, good):
 
 @pytest.mark.parametrize(
     "name,rule",
-    [("issue-open", 4), ("untracked", 5), ("process", 6), ("nested", 6), ("idle", 7),
+    [("issue-open", 4), ("ignored-local", 5), ("process", 6), ("nested", 6), ("idle", 7),
      ("young", 7), ("pinned", 8), ("keep-file", 8)],
 )  # fmt: skip
 def test_rules_4_5_6_7_and_8_still_keep_the_worktree_under_a_reason(
diff --git a/tests/worktree_cleanup/test_save_limit.py b/tests/worktree_cleanup/test_save_limit.py
index ca5a6ad92..279a5abe6 100644
--- a/tests/worktree_cleanup/test_save_limit.py
+++ b/tests/worktree_cleanup/test_save_limit.py
@@ -26,7 +26,7 @@ from .test_archive import (
 )
 from .test_facts import write
 from .test_pipeline import open_terminals
-from .test_removal import Setup, unshared_work
+from .test_removal import Setup, result, saved_bytes, saved_folder, unshared_work
 from .test_verbs import World
 
 
@@ -484,9 +484,9 @@ def test_only_kept_files_are_hashed_or_scanned(wc, save_case, monkeypatch):
         seen["digest"].append(os.path.relpath(path, c.path))
         return digest_of(path)
 
-    def spy_secret(worktree, rels):
+    def spy_secret(worktree, rels, **kw):
         seen["secret"].extend(rels)
-        return first_secret(worktree, rels)
+        return first_secret(worktree, rels, **kw)
 
     def spy_scan(runner, nested, worktree):
         seen["nested"].extend(nested)
@@ -933,3 +933,106 @@ def test_a_second_archive_run_with_identical_inputs_reuses_the_folder_and_writes
     assert again.ok and again.folder == BASE, again.reason
     assert again.verified == first.verified and again.dropped == first.dropped
     assert commits(c) == before
+
+
+# --- untracked files outside .dev under --as (Task 14) ----------------------------------
+
+
+@pytest.fixture
+def removal_orca(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path):
+    return Setup(
+        wc, runner_cls, throwaway_repo, evidence_bare, tmp_path, with_orca=True
+    )
+
+
+def retire_as(setup, skip=()):
+    """A removal under ``--as abandoned`` with a person's --skip list, as ``retire`` runs it."""
+    inp = setup.reason_inputs("abandoned")
+    setup.runner.commands.clear()
+    return setup.wc.remove_worktree(
+        setup.runner, inp, None, setup.case.clone, str(setup.case.bare),
+        proc_root=setup.proc_root, log=setup.case.notes.append,
+        reason="abandoned", skip=skip,
+    )  # fmt: skip
+
+
+def url_password():
+    """A URL that carries a password, assembled at run time; returns (url, password)."""
+    password = "pw" + "Q7r" * 4
+    return f"postgres://deploy:{password}@db.internal.lan/app", password
+
+
+def test_outside_dev_untracked_file_is_saved_with_as(wc, removal):
+    case = prep(removal.case)
+    rel = "docs/memory/reflect/x.md"
+    write(case.path / rel, "a reflect note\n")
+    assert rel in case.facts().state.untracked_outside_dev
+    res = archive(case, reason="abandoned")
+    assert res.ok, res.reason
+    assert rel in res.saved_paths
+    assert (Path(case.clone) / res.folder / "files" / rel).read_text() == (
+        "a reflect note\n"
+    )
+    done = removal.remove_as()
+    assert done.status == "removed", done.reason
+    assert not case.path.exists()
+    assert saved_bytes(removal, saved_folder(done), f"files/{rel}") == (
+        b"a reflect note\n"
+    )
+
+
+def test_outside_dev_file_with_a_url_password_refuses_and_skip_clears_it(wc, removal):
+    case = prep(removal.case)
+    url, password = url_password()
+    write(case.path / "docs" / "x.md", f"connect with {url}\n")
+    done = retire_as(removal)
+    assert (done.status, done.reason) == (
+        "failed",
+        "saved copy failed: possible secret in docs/x.md",
+    )
+    assert case.path.exists() and not Path(case.clone).exists()
+    assert not any(password in note for note in case.notes)
+    # first_secret's default (what .dev and .superclaude files get) stays token-only
+    assert not wc.first_secret(str(case.path), ["docs/x.md"])
+    assert wc.first_secret(str(case.path), ["docs/x.md"], urls=True) == "docs/x.md"
+    # a person's --skip leaves the file out of the save, and the retire clears it
+    done = retire_as(removal, skip=["docs/x.md"])
+    assert done.status == "removed", done.reason
+    assert not case.path.exists()
+    real = os.path.realpath(str(case.path))
+    assert "docs/x.md" in removal.runner.dropped_paths[real]
+    assert not any(password in note for note in case.notes)
+    assert_value_in_no_clone_file(password, case.clone)
+
+
+def test_a_token_in_an_outside_dev_file_refuses_under_as(removal):
+    case = prep(removal.case)
+    secret = token_like()
+    write(case.path / "docs" / "t.md", f"key = {secret}\n")
+    done = retire_as(removal)
+    assert (done.status, done.reason) == (
+        "failed",
+        "saved copy failed: possible secret in docs/t.md",
+    )
+    assert secret not in done.reason and case.path.exists()
+
+
+def test_an_outside_dev_file_edited_while_the_terminals_close_keeps_the_worktree(
+    wc, removal_orca
+):
+    case = prep(removal_orca.case)
+    rel = case.path / "docs" / "memory" / "reflect" / "x.md"
+    write(rel, "a reflect note\n")
+
+    def edits(argv, cwd):
+        rel.write_text("edited by a terminal\n")
+        return result(wc)
+
+    removal_orca.orca_replies[("terminal", "close")] = edits
+    done = removal_orca.remove_as()
+    assert (done.status, done.reason) == (
+        "kept",
+        "changed since the terminals were closed",
+    )
+    assert rel.read_text() == "edited by a terminal\n"
+    assert not clears(removal_orca.runner)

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
