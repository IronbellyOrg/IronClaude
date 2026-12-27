c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7
Review one task for spec compliance.

Task brief: ## Task 3: Refuse glued write flags in the read check

C-0826: in `_validate_api` and `_need_repo_flag` of `scripts/lib/gh.py`, refuse the method, input, field and repository flags also when their value is glued on or they are grouped with another short flag (`-XDELETE`, `-iXPOST`, `-ifq=1`, `-Rother/repo`). The refusal lines that `tests/skills/test_worker_contract.py` quotes stay.

Covers: REQ-1778002

Acceptance criteria:
- A test passes each of those forms to `validate` and gets `E-ITER-REPO-REFUSED`; it fails on the unchanged code.
- Every call the skill makes still passes: `test_gh.py`, `test_approved_guard.py` and the whole iteration plan test folder pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253
AC ids: T3.AC1 onward, in the order of the acceptance criteria.
Global constraints: ## Constraints

- This plan is part 3 of 3 and delivers one pull request. Part 3 is C-0726, C-0823, C-0824, C-0826, C-0827, C-0828, C-0829, C-0862 and C-0863. Parts 1 and 2 merged as pull requests 2032 and 2038.
- The security finding C-0861 stays open and documented; nothing is built for it.
- No sub-issue and no follow-up issue is filed. The pull request refers to the issue with "Refs", never with a closing word.
- Edit under `src/superclaude/` only, then `make sync-dev`. Nothing under `.claude/` is staged. No new dependency; the skill scripts stay standard library only.
- No file format a later step or another skill reads changes its meaning. A run folder made today stays usable; the only step it may have to repeat is `plan-writes`.
- Exit codes keep their meaning.
- The full `make test` is not run locally; the hosted checks are the full gate.

Paths below are under `src/superclaude/skills/sc-iteration-plan-protocol/`; tests are under `tests/skills/iteration_plan/`.
Start sha: c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7
Diff against the start snapshot: (paths are in the working tree at the repository root)
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T3/sc-iteration-plan-protocol/scripts/lib/gh.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
--- /tmp/ic1778/p3/snap/T3/sc-iteration-plan-protocol/scripts/lib/gh.py	2026-12-27 19:43:33.200983614 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py	2026-12-27 19:43:33.269985046 +0000
@@ -183,6 +183,12 @@
         return vals
 
     def _need_repo_flag(self, args: list[str], positional_ok: bool = False) -> None:
+        if any(re.match(r"-(?:[A-Za-z]+R|R.)", a) for a in args):
+            raise GhError(
+                "E-ITER-REPO-REFUSED",
+                "a glued or grouped -R is refused: give --repo <configured repository>",
+                4,
+            )
         vals = self._repo_values(args)
         if (
             positional_ok
@@ -249,15 +255,18 @@
         if path is None:
             raise GhError("E-ITER-REPO-REFUSED", "a gh api call has no path", 4)
         for flag in ("-X", "--method", "--input"):
-            if flag in rest or any(a.startswith(flag + "=") for a in rest):
+            # -X may be glued to its value or grouped behind -i (`-iXDELETE`)
+            glued = flag == "-X" and any(re.match(r"-i*X", a) for a in rest)
+            if glued or flag in rest or any(a.startswith(flag + "=") for a in rest):
                 raise GhError(
                     "E-ITER-REPO-REFUSED",
                     f"gh api {flag} is refused: this skill reads only",
                     4,
                 )
         has_fields = any(
-            a in ("-f", "-F", "--field", "--raw-field")
-            or a.startswith(("-f", "-F", "--field=", "--raw-field="))
+            a in ("--field", "--raw-field")
+            or a.startswith(("--field=", "--raw-field="))
+            or re.match(r"-i*[fF]", a)
             for a in rest
         )
         bare = path.split("?", 1)[0].strip("/")
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T3/iteration_plan/test_gh.py tests/skills/iteration_plan/test_gh.py
--- /tmp/ic1778/p3/snap/T3/iteration_plan/test_gh.py	2026-12-27 19:43:33.206983739 +0000
+++ tests/skills/iteration_plan/test_gh.py	2026-12-27 19:43:33.269985046 +0000
@@ -347,3 +347,21 @@
             text,
             re.I,
         ), f.name
+
+
+@pytest.mark.parametrize(
+    "args",
+    [
+        ["api", "repos/sample-org/web", "-XDELETE"],
+        ["api", "repos/sample-org/web", "-iXPOST"],
+        ["api", "repos/sample-org/web", "-ifq=1"],
+        ["api", "repos/sample-org/web", "-iFq=1"],
+        ["issue", "view", "1", "--repo", "sample-org/web", "-Rother/repo"],
+        ["pr", "view", "1", "--repo", "sample-org/web", "-wRother/repo"],
+    ],
+)
+def test_a_glued_write_or_repository_flag_is_refused(team_config, args):
+    g = gh.Gh(team_config, transport=FakeGh(), sleep=lambda s: None)
+    with pytest.raises(gh.GhError) as caught:
+        g.validate(args)
+    assert caught.value.code == "E-ITER-REPO-REFUSED"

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
