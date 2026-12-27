375adf45e2461fd837d840637d9c9d27ca844eee
Review one task for spec compliance.

Task brief: ## Task 1: Turn an unexpected error into one error line

In `scripts/iterplan.py` `_main`, only usage errors and `KNOWN_ERRORS` are caught (C-0725), so a missing file or a damaged run file ends in a traceback with exit 1, which reads as a failed check. Add a last `except Exception` that prints the `ITERPLAN <verb> error` line with a new code `E-ITER-INTERNAL` and the exception class name (no exception text, so no file content or token is printed), logs the call to `record.md` and returns 2. In `scripts/lib/gh.py`, output of GitHub that is not JSON (`api_json`, `api_json_optional` and the other `json.loads` of an answer) raises `GhError` `E-ITER-GH-READ` with exit 3. Add the code to `data/error-codes.json` and the `SKILL.md` errors table. Update the texts this changes (F6): exit 2 and 3 in the header of `scripts/iterplan.py`, and `E-ITER-GH-READ` in `data/error-codes.json` and its `SKILL.md` row, to cover an unexpected error (exit 2) and a GitHub answer that is not JSON (exit 3).

Covers: REQ-1778002

Acceptance criteria:
- A test makes a verb raise `FileNotFoundError` and `KeyError`: exit 2, one `ITERPLAN` line with `E-ITER-INTERNAL` and the class name, one line in `record.md`, no traceback; it fails on the unchanged code.
- A test with a GitHub answer that is not JSON gets `E-ITER-GH-READ` and exit 3; it fails on the unchanged code.
- Usage errors keep exit 2 and their line: `tests/skills/iteration_plan/test_shared_code_import.py`, `test_driver.py` and `tests/skills/test_iteration_plan_protocol.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253
AC ids: T1.AC1 onward, in the order of the acceptance criteria.
Global constraints: ## Constraints

- This plan is part 2 of 3 and delivers one pull request. Part 2 is C-0725, C-0727, C-0728, C-0729, C-0730, C-0731 and C-0825. Part 1 (the ClickUp skill) merged as pull request 2032.
- Part 3 (C-0726, C-0823, C-0824, C-0826, C-0827, C-0828, C-0829, C-0862, C-0863) stays inside issue 1778; no sub-issue and no follow-up issue is filed.
- The pull request refers to the issue with "Refs", never with a closing word.
- Edit under `src/superclaude/` only, then `make sync-dev`. Nothing under `.claude/` is staged. No new dependency; the skill scripts stay standard library only.
- Every error code is in both `data/error-codes.json` and the `SKILL.md` errors table, and every exit code keeps its meaning in the driver header.
- A team file and run files that are valid today stay valid: only values that already make a later step fail or misbehave are refused.
- The full `make test` is not run locally; the hosted checks are the full gate.

Paths below are under `src/superclaude/skills/sc-iteration-plan-protocol/`; tests are under `tests/skills/iteration_plan/`.
Start sha: 375adf45e2461fd837d840637d9c9d27ca844eee
Diff against the start snapshot: (paths are in the working tree at the repository root)
diff -ru -x __pycache__ /tmp/ic1778/snap/T1/sc-iteration-plan-protocol/SKILL.md src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
--- /tmp/ic1778/snap/T1/sc-iteration-plan-protocol/SKILL.md	2026-12-27 18:16:22.925255525 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md	2026-12-27 18:16:40.941658250 +0000
@@ -73,7 +73,8 @@
 | `E-ITER-GH-AUTH`, `E-ITER-WRITER` | `gh` not signed in, or not the configured writer: stop |
 | `E-ITER-REPO-REFUSED`, `E-ITER-REPO-UNREADABLE` | A call the wrapper refuses, or a repository that cannot be read: stop |
 | `E-ITER-PROJECT-FIELD`, `E-ITER-NO-ITERATION` | The Project, its Iteration field or the iteration does not resolve: stop |
-| `E-ITER-GH-READ` | A read failed after its retries: stop; some reads are recorded `unknown` |
+| `E-ITER-INTERNAL` | An unexpected error in a verb: stop; the line names its class only |
+| `E-ITER-GH-READ` | A read failed after its retries, or an answer is not JSON: stop; some reads are recorded `unknown` |
 | `E-ITER-RULING-INVALID` | A ruling breaks its rule: stop |
 | `E-ITER-SNAPSHOT-COUNT` | Snapshot count mismatch or no snapshot: run `pull` again |
 | `E-ITER-CYCLE`, `E-ITER-THEME-TOO-LARGE`, `E-ITER-NO-OWNER` | Fix the input (dependency lines, theme size, card needs or people) and rerun |
diff -ru -x __pycache__ /tmp/ic1778/snap/T1/sc-iteration-plan-protocol/data/error-codes.json src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
--- /tmp/ic1778/snap/T1/sc-iteration-plan-protocol/data/error-codes.json	2026-12-27 18:16:22.919255391 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json	2026-12-27 18:16:40.941658250 +0000
@@ -64,9 +64,16 @@
       "exit": 2
     },
     {
+      "code": "E-ITER-INTERNAL",
+      "wave": "any",
+      "when": "a verb stopped on an unexpected error; the line names its class only",
+      "effect": "stop",
+      "exit": 2
+    },
+    {
       "code": "E-ITER-GH-READ",
       "wave": "any",
-      "when": "a GitHub read failed three times (at intake the read of people access is recorded as `unknown` instead, and wherever the blocked-by list is read)",
+      "when": "a GitHub answer is not JSON, or a GitHub read failed three times (at intake the read of people access is recorded as `unknown` instead, and wherever the blocked-by list is read)",
       "effect": "stop",
       "exit": 3
     },
diff -ru -x __pycache__ /tmp/ic1778/snap/T1/sc-iteration-plan-protocol/scripts/iterplan.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
--- /tmp/ic1778/snap/T1/sc-iteration-plan-protocol/scripts/iterplan.py	2026-12-27 18:16:22.924255503 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py	2026-12-27 18:17:24.610633499 +0000
@@ -7,8 +7,8 @@
 
 Every verb prints exactly one `ITERPLAN <verb> <status> key=value ...` line (a wait, exit 5, adds one `DECISION NEEDED:` line
 after it) and logs one line to record.md. A checker verb marks its wave ended in state.json and clears every later wave.
-Exit codes: 0 done; 1 a check failed or a write did not read back; 2 usage, config or run-folder error; 3 a GitHub read failed
-after three tries; 4 refused by a guard; 5 needs a person. Standard library only.
+Exit codes: 0 done; 1 a check failed or a write did not read back; 2 usage, config, run-folder or unexpected error; 3 a GitHub
+read failed after three tries or its answer is not JSON; 4 refused by a guard; 5 needs a person. Standard library only.
 
 What the approval checks do not prove: they stop mistakes and stale previews, but they do not prove that a person
 approved, because the calling agent supplies every value they compare. The protection is the skill's instructions and
@@ -292,6 +292,11 @@
         result = Result("error", 2, {"code": "E-ITER-USAGE", "message": exc.message})
     except KNOWN_ERRORS as exc:
         result = _error_result(exc)
+    except (
+        Exception
+    ) as exc:  # the class name only: the text can quote a file or a token
+        kv = {"code": "E-ITER-INTERNAL", "message": type(exc).__name__}
+        result = Result("error", 2, kv)
     if result.run is not None:
         run = result.run
     kv = dict(result.kv)
diff -ru -x __pycache__ /tmp/ic1778/snap/T1/sc-iteration-plan-protocol/scripts/lib/gh.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
--- /tmp/ic1778/snap/T1/sc-iteration-plan-protocol/scripts/lib/gh.py	2026-12-27 18:16:22.921255436 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py	2026-12-27 18:17:16.133444275 +0000
@@ -53,6 +53,14 @@
     return _TOKEN.sub("[token removed]", text or "")
 
 
+def _json(text: str):
+    """The answer of a read as JSON; anything else is a failed read."""
+    try:
+        return json.loads(text)
+    except ValueError:
+        raise GhError("E-ITER-GH-READ", "a GitHub answer is not JSON", 3) from None
+
+
 @dataclass
 class Result:
     rc: int
@@ -325,7 +333,7 @@
             ["api", *(["--paginate", "--slurp"] if paginate else []), path],
             not_found_ok=True,
         )
-        data = json.loads(out) if out and out.strip() else None
+        data = _json(out) if out and out.strip() else None
         if paginate and isinstance(data, list):  # --slurp gives a list of pages
             flat: list = []
             for page in data:
@@ -335,7 +343,7 @@
 
     def api_json(self, path: str, paginate: bool = False):
         out = self.read(["api", *(["--paginate", "--slurp"] if paginate else []), path])
-        data = json.loads(out) if out.strip() else None
+        data = _json(out) if out.strip() else None
         if paginate and isinstance(data, list):  # --slurp gives a list of pages
             flat = []
             for page in data:
@@ -347,7 +355,7 @@
         args = ["api", "graphql", "-f", f"query={query}"]
         for k, v in variables.items():
             args += ["-F" if isinstance(v, (int, bool)) else "-f", f"{k}={v}"]
-        return json.loads(self.read(args))
+        return _json(self.read(args))
 
     def login(self) -> str:
         return self.read(["api", "user", "--jq", ".login"]).strip()
@@ -382,7 +390,7 @@
         date = re.search(r"^date:\s*(.+?)\s*$", head, re.IGNORECASE | re.MULTILINE)
         if not date:
             raise GhError("E-ITER-GH-READ", "the answer has no Date header", 3)
-        return (json.loads(body) if body.strip() else None), parsedate_to_datetime(
+        return (_json(body) if body.strip() else None), parsedate_to_datetime(
             date.group(1)
         )
 
diff -ru -x __pycache__ /tmp/ic1778/snap/T1/iteration_plan/test_driver.py tests/skills/iteration_plan/test_driver.py
--- /tmp/ic1778/snap/T1/iteration_plan/test_driver.py	2026-12-27 18:16:22.926255548 +0000
+++ tests/skills/iteration_plan/test_driver.py	2026-12-27 18:17:24.605633387 +0000
@@ -104,3 +104,35 @@
     bad[3] = "nonsense"
     assert drive(capsys, *bad, "--run", str(run.path))[0] == 2
     assert state.ended_waves(run) == [0, 1, 2, 3, 4, 5, 6]
+
+
+@pytest.mark.parametrize("error", [FileNotFoundError, KeyError])
+def test_an_unexpected_error_is_one_line_and_one_record(
+    run, capsys, monkeypatch, error
+):
+    def boom(ctx):
+        raise error("private text")
+
+    monkeypatch.setattr(iterplan.VERBS["ruling list"], "run", boom)
+    run.p("record.md").write_text("Status: incomplete\n")
+    code, lines, out = drive(capsys, "ruling", "list", "--run", str(run.path))
+    assert code == 2 and len(lines) == 1 and "Traceback" not in out
+    assert "E-ITER-INTERNAL" in lines[0] and error.__name__ in lines[0]
+    assert "private text" not in lines[0]
+    assert " ruling list error exit=2 " in state.record_text(run).splitlines()[1]
+
+
+def test_a_github_answer_that_is_not_json_is_a_failed_read():
+    class Html:
+        def run(self, args):
+            return iterplan.ghmod.Result(0, "<html>", "")
+
+    cfg = {
+        "organization": "o",
+        "project_number": 1,
+        "repositories": [{"key": "web", "repo": "o/r"}],
+    }
+    g = iterplan.ghmod.Gh(cfg, transport=Html())
+    with pytest.raises(iterplan.ghmod.GhError) as caught:
+        g.api_json("repos/o/r")
+    assert (caught.value.code, caught.value.exit_code) == ("E-ITER-GH-READ", 3)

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
