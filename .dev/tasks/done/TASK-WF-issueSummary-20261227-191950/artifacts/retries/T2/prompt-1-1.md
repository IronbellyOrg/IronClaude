c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7
Review one task for spec compliance.

Task brief: ## Task 2: Log the status step and keep judged pairs across a second run

C-0823: `_status` in `scripts/iterplan.py` returns the run it opened in `Result.run`, so the driver writes its line to `record.md`. C-0824: in `_pairs`, save the judgments that `links.judged_before` returns, merged with those saved before, in `plan/kept-judgments.json` (keyed by signature) before the links folder is removed, and use the merged set to fill the new stubs. Only judgments from reports that passed `check links` ever enter the file.

Covers: REQ-1778002

Acceptance criteria:
- A test runs `status` and `status --final` on a run: each adds one line to `record.md`, and the first line stays `Status: complete` after `--final`; it fails on the unchanged code.
- A test runs `pairs`, `check links`, then `pairs` twice: the second stubs still hold every kept judgment; it fails on the unchanged code.
- A changed issue still gets a worker.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253
AC ids: T2.AC1 onward, in the order of the acceptance criteria.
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
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T2/sc-iteration-plan-protocol/scripts/iterplan.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
--- /tmp/ic1778/p3/snap/T2/sc-iteration-plan-protocol/scripts/iterplan.py	2026-12-27 19:41:32.384496729 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py	2026-12-27 19:41:32.437497810 +0000
@@ -990,7 +990,7 @@
         ).hexdigest()
         for k in keys
     }
-    old_issue, old_pair = links.judged_before(ctx.run)
+    old_issue, old_pair = links.keep_judgments(ctx.run)
     shutil.rmtree(ctx.run.p("plan", "links"), ignore_errors=True)
     shutil.rmtree(ctx.run.p("stubs", "plan", "links"), ignore_errors=True)
     if not found:
@@ -1967,7 +1967,7 @@
         "final": "yes" if a.final else "no",
         "next": values["next"] or "none",
     }
-    return Result("ok", 0, kv, block=block)
+    return Result("ok", 0, kv, block=block, run=run)  # the driver logs it
 
 
 register("status", _status, None, _status_args, needs_run=False)
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T2/sc-iteration-plan-protocol/scripts/lib/links.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/links.py
--- /tmp/ic1778/p3/snap/T2/sc-iteration-plan-protocol/scripts/lib/links.py	2026-12-27 19:41:32.382496688 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/links.py	2026-12-27 19:41:32.437497810 +0000
@@ -236,6 +236,24 @@
     return old_issue, old_pair
 
 
+def keep_judgments(run) -> tuple[dict, dict]:
+    """`judged_before` merged with what earlier builds saved in `plan/kept-judgments.json`, and saved again: a second build before
+    `check links` finds only unfinished reports. Only checked reports ever enter the file; its keys are signatures."""
+    kept_file = run.p("plan", "kept-judgments.json")
+    try:
+        kept = json.loads(kept_file.read_text(encoding="utf-8"))
+    except (OSError, ValueError):
+        kept = {}
+    old_issue, old_pair = judged_before(run)
+    issues = {**kept.get("issues", {}), **old_issue}
+    pairs = {**kept.get("pairs", {}), **old_pair}
+    kept_file.parent.mkdir(parents=True, exist_ok=True)
+    kept_file.write_text(
+        json.dumps({"issues": issues, "pairs": pairs}), encoding="utf-8"
+    )
+    return issues, pairs
+
+
 def prefill(stub: str, issue_text: dict, pair_text: dict) -> str:
     """The stub with the judgments kept from an earlier build written in place of their markers (by issue key and by pair id)."""
     stub = ISSUE_FILL.sub(
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T2/iteration_plan/test_checks_cards_buckets_links.py tests/skills/iteration_plan/test_checks_cards_buckets_links.py
--- /tmp/ic1778/p3/snap/T2/iteration_plan/test_checks_cards_buckets_links.py	2026-12-27 19:41:32.387496790 +0000
+++ tests/skills/iteration_plan/test_checks_cards_buckets_links.py	2026-12-27 19:41:32.438497831 +0000
@@ -639,3 +639,14 @@
         links.candidate_pairs(["WEB-1", "WEB-2"], two, {"WEB-1": "", "WEB-2": ""}, {})
         == {}
     )  # two shared words are not enough
+
+
+def test_a_second_pairs_before_check_links_keeps_every_judgment(box, capsys):
+    to_links_wave(box, capsys)
+    filled = fill_report(box)
+    assert box.drive(capsys, "check links")[0] == 0
+    judged = filled.read_text().split("\n", 1)[1]
+    for _ in range(2):
+        code, line = box.drive(capsys, "pairs")
+        assert code == 0 and "reused=1" in line and "workers=0" in line, line
+    assert box.run.p("plan/links/links-01.md").read_text().split("\n", 1)[1] == judged
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T2/iteration_plan/test_driver.py tests/skills/iteration_plan/test_driver.py
--- /tmp/ic1778/p3/snap/T2/iteration_plan/test_driver.py	2026-12-27 19:41:32.386496770 +0000
+++ tests/skills/iteration_plan/test_driver.py	2026-12-27 19:41:32.438497831 +0000
@@ -136,3 +136,12 @@
     with pytest.raises(iterplan.ghmod.GhError) as caught:
         g.api_json("repos/o/r")
     assert (caught.value.code, caught.value.exit_code) == ("E-ITER-GH-READ", 3)
+
+
+def test_status_writes_its_line_to_the_record(run, capsys):
+    run.p("record.md").write_text("Status: incomplete\n")
+    assert drive(capsys, "status", "--run", str(run.path))[0] == 0
+    assert drive(capsys, "status", "--final", "--run", str(run.path))[0] == 0
+    log = state.record_text(run).splitlines()
+    assert log[0] == "Status: complete"
+    assert [" status ok exit=0 " in ln for ln in log[1:]] == [True, True]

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
