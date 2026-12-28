ea0ea476617129f0803274d663250022716e8d9d
Review one task for spec compliance.

Task brief: ## Task 1: Keep the helpers inside their documented exit codes

C-0853: in `src/superclaude/skills/sc-git-protocol/scripts/vcs.py`, `main` catches only `LookupFailed` and `OSError`; let it also turn `ForbiddenArgv` and any other `Exception` into exit 69, with the exception type named on standard error in the same `vcs <verb>: lookup failed:` line and nothing on standard output. A usage error stays exit 64 and `SystemExit` and `KeyboardInterrupt` are not caught. Move the `os.getcwd()` call of `main` inside the same `try`. Do not change `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py`: `tests/skills/test_workflow_archive.py::test_archive_helper_is_unchanged_against_the_recorded_base_commit` holds that file unchanged, and no guard is edited. Its part of the statement (a ledger or plan that is not UTF-8 ends in a traceback; it still moves nothing) is a `known note`. The `models.py` part of the statement was fixed by pull request 1928. Read `src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py` and record its part as `not a defect` or `known note` without changing it. C-0793: in `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py`, wherever the `q0-head` file is read to become the parent commit, accept its text only when it is 40 hexadecimal characters; any other text counts as no recorded commit. The comparison of `q0-head` with HEAD in `_check_boundary` stays as it is.

Acceptance criteria:
- T1.AC1: A new test in `tests/vcs/test_contract.py` fails on the old code: a verb that raises an unexpected exception, and one that raises `ForbiddenArgv`, exit 69 with the type on standard error and empty standard output.
- T1.AC2: A new test in `tests/vcs/test_resolution.py` fails on the old code for a `q0-head` holding a branch name, and the existing `q0-head` tests of `tests/vcs` pass.
- T1.AC3: `archive_workspace.py` and every existing test are unchanged.
- T1.AC4: `uv run pytest tests/vcs tests/skills/test_workflow_archive.py -q` passes.
- T1.AC5: Start state: none, launch path unchanged: src/superclaude/skills/sc-git-protocol/scripts/vcs.py:767
- T1.AC6: `./artifacts/outcomes-part4.md` has a line for C-0853 and C-0793.
Global constraints: - One pull request against `integration` on `IronbellyOrg/IronClaude`; its body says `Refs IronbellyOrg/IronClaude#1782`.
- Do not weaken any guard or check: the allow-list of `vcs_rules.py`, the private-index rule, the 10 second limit of the other calls, the ledger patterns and every refusal stay as strict as they are.
- Each task records one line per statement it handles in `./artifacts/outcomes-part4.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). No follow-up issues are filed. These lines go into the pull request body, where each `fixed` line also names its commit id. A security statement left open is marked `SECURITY OPEN`.
- Read the real code first. Find lines by their text, not their number.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint`, `uv run ruff format --check src/ tests/` and `make sync-dev && make verify-sync`.
Start sha: ea0ea476617129f0803274d663250022716e8d9d
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-gitHelpersP4-20261227-215312/artifacts/outcomes-part4.md b/.dev/tasks/to-do/TASK-WF-gitHelpersP4-20261227-215312/artifacts/outcomes-part4.md
new file mode 100644
index 0000000000..b8ee3a0928
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-gitHelpersP4-20261227-215312/artifacts/outcomes-part4.md
@@ -0,0 +1,4 @@
+# Outcomes, Part 4
+
+- C-0853: fixed for `sc-git-protocol/scripts/vcs.py` (any unexpected exception exits 69 and names its type; tests in `tests/vcs/test_contract.py`). Known note: the split's bad-encoding fix for `archive_workspace.py` is dropped, because a test holds that file unchanged; a ledger or plan that is not UTF-8 still ends in a traceback and nothing is moved. `parse_session_log.py` is unchanged: a path it cannot open (a folder, no permission) still ends in a traceback. The `models.py` part was fixed by pull request 1928.
+- C-0793: fixed. `vcs_plan.py` takes the `q0-head` text as the parent only when it is a 40-character commit id; test in `tests/vcs/test_resolution.py`.
diff --git a/src/superclaude/skills/sc-git-protocol/scripts/vcs.py b/src/superclaude/skills/sc-git-protocol/scripts/vcs.py
index 85ba72c83b..daebf8efb4 100644
--- a/src/superclaude/skills/sc-git-protocol/scripts/vcs.py
+++ b/src/superclaude/skills/sc-git-protocol/scripts/vcs.py
@@ -760,13 +760,18 @@ def main(argv: Optional[List[str]] = None) -> int:
             parser.error("--package and --candidate need --ledger and --run-dir")
         if args.ledger is not None and args.path is not None:
             parser.error("--path and --ledger are separate modes")
-    if getattr(args, "cwd", None) is None:
-        args.cwd = os.getcwd()
     try:
+        if getattr(args, "cwd", None) is None:
+            args.cwd = os.getcwd()
         return emit(VERBS[args.verb](args))
     except (LookupFailed, OSError) as err:
         sys.stderr.write(f"vcs {args.verb}: lookup failed: {err}\n")
         return EXIT_LOOKUP
+    except Exception as err:  # the exit codes of the header hold for any failure
+        sys.stderr.write(
+            f"vcs {args.verb}: lookup failed: {type(err).__name__}: {err}\n"
+        )
+        return EXIT_LOOKUP
 
 
 if __name__ == "__main__":
diff --git a/src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py b/src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py
index 9bdb0f2653..42d7b4c3af 100644
--- a/src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py
+++ b/src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py
@@ -2658,7 +2658,8 @@ def _boundary_facts(
     text = _read_file(
         os.path.join(layout.retries, f"T{boundary.members[0]}", "q0-head")
     )
-    q0 = text.strip() if text else None
+    q0 = text.strip() if text else ""
+    q0 = q0 if _SHA40.match(q0) else None  # a branch name or other text is no record
     base = GitFacts(head=head, q0_head=q0)
     if derive_state(boundary, side, base, ctx.flag)[0] == "settled":
         return base, None
diff --git a/tests/vcs/test_contract.py b/tests/vcs/test_contract.py
index 407d2cc3ed..c61072f180 100644
--- a/tests/vcs/test_contract.py
+++ b/tests/vcs/test_contract.py
@@ -331,6 +331,23 @@ def test_a_missing_or_unknown_verb_is_a_usage_error(args):
     assert done.returncode == 64 and done.stdout == ""
 
 
+@pytest.mark.parametrize("kind", ["RuntimeError", "ForbiddenArgv"])
+def test_an_unexpected_exception_exits_69_and_names_its_type(
+    vcs, monkeypatch, capsys, tmp_path, kind
+):
+    rules = importlib.import_module("vcs_rules")
+    error = RuntimeError if kind == "RuntimeError" else rules.ForbiddenArgv
+
+    def broken(_args):
+        raise error("boom")
+
+    monkeypatch.setitem(vcs.VERBS, "preflight", broken)
+    assert vcs.main(["preflight", "--cwd", str(tmp_path)]) == 69
+    out = capsys.readouterr()
+    assert out.out == ""
+    assert f"lookup failed: {kind}: boom" in out.err
+
+
 def test_a_failed_lookup_exits_69_with_nothing_on_stdout_for_every_verb(
     commands, tmp_path
 ):
diff --git a/tests/vcs/test_resolution.py b/tests/vcs/test_resolution.py
index bec6894082..8233aaa1cc 100644
--- a/tests/vcs/test_resolution.py
+++ b/tests/vcs/test_resolution.py
@@ -289,6 +289,18 @@ def test_a_head_that_is_still_the_parent_has_nothing_to_adopt(make):
     assert out["head"] == out["parent"]
 
 
+def test_a_q0_head_that_holds_a_branch_name_is_no_recorded_parent(make, repo):
+    ex = make()
+    ex.task()
+    by_hand(ex, "new\n", "src/a.py")
+    branch = repo.git("branch", "--show-current").strip()
+    (ex.s.retries / "T1" / "q0-head").write_text(branch + "\n", encoding="utf-8")
+    ex.new_run()
+    out = resolve(ex, first_key(ex))
+    only_abandon(out, "adopt-unverifiable")
+    assert out["parent"] is None
+
+
 @pytest.mark.parametrize(
     "recorded", ["0" * 40, None], ids=["parent-not-in-the-repository", "no-q0-head"]
 )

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
