375adf45e2461fd837d840637d9c9d27ca844eee
Review one task for spec compliance.

Task brief: ## Task 5: Report a prerequisite that does not exist instead of stopping

In `scripts/lib/qareads.py`, a card's prerequisite that GitHub does not hold is read with `Gh.issue`, which treats 404 as a failed read and stops the whole plan review (C-0730). Read it with `api_json_optional`, have this read alone treat 410 (a deleted issue) like 404 (F2), and print `not-found`.

Covers: REQ-1778002

Acceptance criteria:
- A test with a made-up prerequisite number beside a real one writes `reads.md` with `not-found` for the first and the state of the second; it fails on the unchanged code.
- A test with a prerequisite that answers 410 also writes `not-found` (F2).
- A failed read other than 404 or 410 (F2) still raises `E-ITER-GH-READ`.
AC ids: T5.AC1 onward, in the order of the acceptance criteria.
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
diff -ru -x __pycache__ /tmp/ic1778/snap/T5/sc-iteration-plan-protocol/scripts/lib/qareads.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qareads.py
--- /tmp/ic1778/snap/T5/sc-iteration-plan-protocol/scripts/lib/qareads.py	2026-12-27 18:24:30.023085058 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qareads.py	2026-12-27 18:24:30.134087516 +0000
@@ -29,6 +29,16 @@
     return False
 
 
+def _prerequisite(g: ghmod.Gh, prefix: str, number: int) -> dict:
+    """The issue a card names, or {} when GitHub does not hold it: 404 (none) or 410 (deleted)."""
+    try:
+        return g.api_json_optional(f"repos/{g.repos[prefix]}/issues/{number}") or {}
+    except ghmod.GhError as exc:
+        if "HTTP 410" not in exc.message:
+            raise
+        return {}
+
+
 def run_reads(run: state.Run, cfg: dict, g: ghmod.Gh) -> list[str]:
     """Write `qa/live/plan/reads.md` (what `data/qa-reads.json` lists): state and assignees
     of each planned story, access of each owner, the state of each pull request a card
@@ -82,7 +92,7 @@
         for d in re.split(r"[,\s]+", found[key].get("hard-depends-on", "none")):
             if keymod.RE_KEY.fullmatch(d) and d not in stories and d not in seen:
                 seen.add(d)
-                issue = g.issue(*keymod.parse_key(d))
+                issue = _prerequisite(g, *keymod.parse_key(d))
                 out.append(
                     f"- {d} (needed by {key}): {issue.get('state', 'not-found')}"
                 )
diff -ru -x __pycache__ /tmp/ic1778/snap/T5/iteration_plan/test_review_loop.py tests/skills/iteration_plan/test_review_loop.py
--- /tmp/ic1778/snap/T5/iteration_plan/test_review_loop.py	2026-12-27 18:24:30.033085280 +0000
+++ tests/skills/iteration_plan/test_review_loop.py	2026-12-27 18:24:41.424337469 +0000
@@ -6,7 +6,8 @@
 
 import iterplan  # noqa: E402
 import pytest
-from lib import qa, state, tables  # noqa: E402
+from lib import gh as ghmod  # noqa: E402
+from lib import qa, qareads, state, tables  # noqa: E402
 
 from .snapworld import pr  # noqa: E402
 from .test_ongoing_live import world  # noqa: E402,F401
@@ -210,3 +211,40 @@
     )
     with pytest.raises(qa.QaRefused):
         qa.gate(plan_box.run)
+
+
+def _reads(tmp_path, team_config, answer):
+    class Hub:
+        def run(self, args):
+            number = args[-1].rsplit("/", 1)[1]
+            if number == "13":
+                return ghmod.Result(0, json.dumps({"state": "closed"}), "")
+            return ghmod.Result(1, "", answer)
+
+    run = state.create_run(tmp_path / "runs", "Iteration 4", state.utc_now())
+    run.p("cards").mkdir(exist_ok=True)
+    card = card_text("WEB-12", **{"hard-depends-on": "WEB-999, WEB-13"})
+    run.p("cards", "batch-01.md").write_text(card, encoding="utf-8")
+    run.p("plan").mkdir(exist_ok=True)
+    run.p("plan", "map.json").write_text('{"stories": {}}', encoding="utf-8")
+    g = ghmod.Gh(team_config, transport=Hub(), sleep=lambda s: None)
+    qareads.run_reads(run, team_config, g)
+    return run.p("qa", "live", "plan", "reads.md").read_text(encoding="utf-8")
+
+
+@pytest.mark.parametrize(
+    "answer",
+    ["gh: Not Found (HTTP 404)", "gh: This issue was deleted (HTTP 410)"],
+)
+def test_a_prerequisite_github_does_not_hold_is_not_found(
+    tmp_path, team_config, answer
+):
+    text = _reads(tmp_path, team_config, answer)
+    assert "- WEB-999 (needed by WEB-12): not-found" in text
+    assert "- WEB-13 (needed by WEB-12): closed" in text
+
+
+def test_another_failed_prerequisite_read_still_stops(tmp_path, team_config):
+    with pytest.raises(ghmod.GhError) as caught:
+        _reads(tmp_path, team_config, "gh: Server Error (HTTP 502)")
+    assert caught.value.code == "E-ITER-GH-READ"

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
