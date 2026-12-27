c43a53d08f5c9560da07cad4f5fe755eb043d544

Review one task for spec compliance.

Task brief: ## Task 1: Give the reviewer and the fixer their limits

Blocked until `./artifacts/owner-line-answer.md` exists (Constraints, stop rule).

In `X/sides.py` add `reviewer` and `fixer` to `LIMITED` (line 42) and correct its comment. In `X/PLAN.md`, in the plan values block at line 184, add `"reviewer": {"turns": 30, "seconds": 900}` (as the advisers) and `"fixer": {"turns": 100, "seconds": 3600}` (as the executor) to `limits`, and say in one sentence that these are first values. In the settings of `X/tests/test_sides.py` (lines 21 to 23) add `reviewer` with 30 turns and 900 seconds and `fixer` with 40 turns and 1200 seconds, limits of its own that differ from the executor's (Q4), and update the assertions of its lines 47 and 48.

Acceptance criteria:
T1.AC1 A test seen to fail first: `sides.seats` returns a limit for `reviewer` and for `fixer`, and raises naming `limits.reviewer` or `limits.fixer` when one is missing.
T1.AC2 `./artifacts/t1-red.md` and `./artifacts/t1-green.md` hold the failing run and the passing run of `uv run pytest X/ -q`.
Global constraints: ## Constraints

- No real or scored run of the executor seat starts before the owner has ruled on the security comment 5064062947. The fixer has the same tools, so the same holds for the fixer seat. This plan starts no model at all: every test uses the stand-in `Models` of `X/tests/test_sides.py`.
- Line limit: the code files of `X` (the `.py` files directly in it, tests not counted, `wc -l`) stay at or under 2,450. Today: 1,969. The owner's earlier number was 2,000. Basis of the change: owner, chat, 2026-12-27: "have that agent invoke /sc:decide to make the decisions"; Decide result `.dev/decide/20261227T062024Z-1670-owner-queue/result.json`, question q05: "Raise the limit to 2,450 and finish the experiment with nothing cut." The same file says the owner has to approve a new number; approving this plan confirms it.
- Stop rule: no task starts before this plan is approved and `./artifacts/owner-line-answer.md` holds the owner's words and the Decide result named above. A task that would take the count past 2,450 stops and reports the count; it cuts no code on its own.
- Experiment only: nothing outside `X` and this package changes. No installed command, skill, agent or hook changes, no file under `src/`. Tests run only in throwaway repositories.
- Model rules of the experiment: no GLM 5.4; no large model in two seats; seat ids are those of `PLAN.md` and this plan changes none.
- The in-run review decides only whether the repair runs; it never sets `accepted`. A turn or time limit of the reviewer or the fixer is a different thing: like every seat's limit it ends the side "not accepted" (`X/sides.py` lines 454 to 456), and that is intended. There is never a second repair and never a fourth or fifth attempt.
- Every test is written first and seen to fail; the failing run is kept as a Markdown summary under `./artifacts/`.
- Regression gate before the one change record: `uv run pytest X/ -q`, `make lint`, `make verify-sync`, and the full `make test` once. The change record ends with "Refs IronbellyOrg/IronClaude#1670 (part 05)" and uses no closing word.
- Carried to later plans, not built here: part 06 gets the acceptance check, with its own failing-first test, "the runner asks the stop test after each judged pair and starts no further side when PASS is out of reach" (also on the check list of part 08); part 07 gets "one Makefile target for the experiment's tests before the freeze".
- Line budget (parts 05 to 07): 1,969 today, estimated 395 more (part 05 115, part 06 200, part 07 80), about 2,364, about 86 spare. The estimates are not measured.
- Base: line numbers below are those of commit 2372f7e0f1, except the `run.py:437` citations, which are those of the base. The follow-up fix (commit 745b49a09d, pull request 1967) added lines to `sides.py`, `run.py` and `tests/test_sides.py`, so find each place by name. This plan is built on a base that holds that commit.
Start sha: c43a53d08f5c9560da07cad4f5fe755eb043d544
Diff against the start snapshot: diff --git a/.dev/eval-workspaces/exp-subtract-first/PLAN.md b/.dev/eval-workspaces/exp-subtract-first/PLAN.md
index 86f9037670..5308aaf982 100644
--- a/.dev/eval-workspaces/exp-subtract-first/PLAN.md
+++ b/.dev/eval-workspaces/exp-subtract-first/PLAN.md
@@ -185,7 +185,9 @@ The scorer reads these values from this block. It has no default for any of them
     "helper": {"turns": 30, "seconds": 900},
     "adviser_a": {"turns": 30, "seconds": 900},
     "adviser_b": {"turns": 30, "seconds": 900},
-    "executor": {"turns": 100, "seconds": 3600}
+    "executor": {"turns": 100, "seconds": 3600},
+    "fixer": {"turns": 100, "seconds": 3600},
+    "reviewer": {"turns": 30, "seconds": 900}
   },
   "differences": [
     "A scripted program replays the step instead of a live session.",
@@ -196,6 +198,8 @@ The scorer reads these values from this block. It has no default for any of them
 }
 ```
 
+The limits of the fixer and reviewer seats are first values (those of the executor and of an adviser).
+
 What the values mean:
 
 - `allowance`: how many pairs B may be behind A on the acceptance line.
diff --git a/.dev/eval-workspaces/exp-subtract-first/sides.py b/.dev/eval-workspaces/exp-subtract-first/sides.py
index 66285e0a21..d6c60bb92c 100644
--- a/.dev/eval-workspaces/exp-subtract-first/sides.py
+++ b/.dev/eval-workspaces/exp-subtract-first/sides.py
@@ -39,7 +39,7 @@ MARK = re.compile(r"\{([a-z_]+)\}")
 GOAL = ("Goal:", "Why it matters:", "Not a goal:")
 RULED = "These rulings on the failed attempt come from a read-only helper. The acceptance criteria win over any ruling."
 SEATS = ("helper", "adviser_a", "adviser_b", "executor", "fixer", "reviewer", "judge")
-LIMITED = ("helper", "adviser_a", "adviser_b", "executor")  # the seats this part starts
+LIMITED = ("helper", "adviser_a", "adviser_b", "executor", "fixer", "reviewer")  # the seats a side starts
 PASS = ("PATH", "LANG", "LC_ALL", "LC_CTYPE", "TERM", "TZ", "USER", "LOGNAME", "SHELL")
 SYSTEM = ("/dev/null", "/dev/stdin", "/dev/stdout", "/dev/stderr", "/usr", "/bin", "/sbin", "/lib", "/lib64", "/etc")
 USAGE = dict(zip(KINDS, ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")))
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py
index 089c1c502b..72069df850 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py
@@ -20,7 +20,8 @@ from superclaude.cli.review.decide.eval.runner_env import InputGuard, run_order
 NAMES = ("helper", "adviser_a", "adviser_b", "executor", "fixer", "reviewer", "judge")
 PLAN = {"seats": {"helper": "m-helper", "adviser_a": "m-a", "adviser_b": "m-b", "executor": "m-exec",
                   "fixer": "m-exec", "reviewer": "m-rev", "judge": "m-judge"},
-        "limits": {seat: {"turns": 30, "seconds": 900} for seat in ("helper", "adviser_a", "adviser_b", "executor")}}
+        "limits": {**{seat: {"turns": 30, "seconds": 900} for seat in ("helper", "adviser_a", "adviser_b", "executor",
+                                                                      "reviewer")}, "fixer": {"turns": 40, "seconds": 1200}}}
 
 
 def changed(*path, to=None, drop=False):
@@ -45,7 +46,8 @@ def test_the_real_plan_file_names_the_seats_and_limits_and_is_not_frozen():
                             "executor": "claude-sonnet-5-6", "fixer": "claude-sonnet-5-6",
                             "reviewer": "gpt-6.1-terra", "judge": "qwen4-max"}
     assert got["limits"] == {"helper": {"turns": 30, "seconds": 900}, "adviser_a": {"turns": 30, "seconds": 900},
-                             "adviser_b": {"turns": 30, "seconds": 900}, "executor": {"turns": 100, "seconds": 3600}}
+                             "adviser_b": {"turns": 30, "seconds": 900}, "executor": {"turns": 100, "seconds": 3600},
+                             "fixer": {"turns": 100, "seconds": 3600}, "reviewer": {"turns": 30, "seconds": 900}}
     text = (run.HERE / "PLAN.md").read_text()
     assert score.plan_values(run.HERE / "PLAN.md")["adviser_b_fallback"] == "muse-wonder-1.0"
     assert "not frozen" in text.split("## In plain words")[0] and "\n## Limits of the runner\n" in text
@@ -69,6 +71,8 @@ def test_seats_returns_the_checked_values_and_lets_the_fixer_share_the_executor_
     (changed("limits", "helper", "turns", to=True), "limits.helper.turns"),
     (changed("limits", "adviser_a", "seconds", to="30"), "limits.adviser_a.seconds"),
     (changed("limits", "adviser_b", "seconds", drop=True), "limits.adviser_b.seconds"),
+    (changed("limits", "reviewer", drop=True), "limits.reviewer"),
+    (changed("limits", "fixer", drop=True), "limits.fixer"),
 ])
 def test_seats_refuses_a_wrong_seat_or_limit_and_names_the_key(plan, key):
     with pytest.raises(ValueError) as refused:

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
