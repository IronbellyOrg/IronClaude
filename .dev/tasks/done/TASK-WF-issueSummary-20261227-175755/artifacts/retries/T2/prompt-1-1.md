375adf45e2461fd837d840637d9c9d27ca844eee
Review one task for spec compliance.

Task brief: ## Task 2: Require a time zone on an approval time and write the notes heading

C-0727: `_approve` in `scripts/iterplan.py` accepts an `--at` with no time zone or a bare date, and `apply --approved` in `scripts/lib/apply.py` then raises `TypeError` when it compares it with the live read time. Refuse such a value in `_approve` with `E-ITER-APPROVAL-REFUSED`, and have `check_approved` in `apply.py` refuse a stored zone-less time with the same code, writing nothing (F1). C-0825: `notes` in `apply.py` asks whether the file exists after opening it, so the heading is never written; ask before. Keep the `refs/approve.md` sentence and the `error-codes.json` wording of the approval refusal true.

Covers: REQ-1778002

Acceptance criteria:
- A test records an approval with `--at 2026-12-25T10:00:00` and with `--at 2026-12-25`: both are refused with `E-ITER-APPROVAL-REFUSED` and no row is added; it fails on the unchanged code.
- A test runs `check_approved` over a stored zone-less approval time: `E-ITER-APPROVAL-REFUSED`, no `TypeError`, nothing written (F1).
- The first `apply-notes.md` starts with `# Apply notes` and a second note adds no second heading; the existing tests of `test_apply.py` and `test_untrusted_sites.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253
AC ids: T2.AC1 onward, in the order of the acceptance criteria.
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
diff -ru -x __pycache__ /tmp/ic1778/snap/T2/sc-iteration-plan-protocol/data/error-codes.json src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
--- /tmp/ic1778/snap/T2/sc-iteration-plan-protocol/data/error-codes.json	2026-12-27 18:18:50.626551114 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json	2026-12-27 18:19:30.891447399 +0000
@@ -149,8 +149,8 @@
     },
     {
       "code": "E-ITER-APPROVAL-REFUSED",
-      "wave": "10",
-      "when": "the approval line is not the exact line (a `without` part with a bad list, or extra words after it), names another run, comes through a relay without a name or with `--relayed-by` on the chat channel, or has an `--at` that is not ISO 8601",
+      "wave": "10, 11",
+      "when": "the approval line is not the exact line (a `without` part with a bad list, or extra words after it), names another run, comes through a relay without a name or with `--relayed-by` on the chat channel, or has an `--at` that is not ISO 8601 with Z or an offset; also `apply` finding a recorded approval time without one",
       "effect": "stop",
       "exit": 4
     },
diff -ru -x __pycache__ /tmp/ic1778/snap/T2/sc-iteration-plan-protocol/scripts/iterplan.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
--- /tmp/ic1778/snap/T2/sc-iteration-plan-protocol/scripts/iterplan.py	2026-12-27 18:18:50.630551203 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py	2026-12-27 18:19:30.890447377 +0000
@@ -1771,11 +1771,12 @@
             4,
         )
     try:
-        datetime.fromisoformat(a.at.replace("Z", "+00:00"))
+        zone = datetime.fromisoformat(a.at.replace("Z", "+00:00")).tzinfo
     except ValueError:
-        raise brief.BriefError(
-            "E-ITER-APPROVAL-REFUSED", f"--at {a.at!r} is not an ISO 8601 time", 4
-        ) from None
+        zone = None
+    if zone is None:
+        msg = f"--at {a.at!r} is not an ISO 8601 time with Z or an offset"
+        raise brief.BriefError("E-ITER-APPROVAL-REFUSED", msg, 4)
     parsed = brief.parse_line(a.message, a.channel)
     if parsed["run"] != run.id:
         raise brief.BriefError(
diff -ru -x __pycache__ /tmp/ic1778/snap/T2/sc-iteration-plan-protocol/scripts/lib/apply.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
--- /tmp/ic1778/snap/T2/sc-iteration-plan-protocol/scripts/lib/apply.py	2026-12-27 18:18:50.627551137 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py	2026-12-27 18:19:30.891447399 +0000
@@ -88,8 +88,9 @@
 def notes(run: state.Run, text: str) -> None:
     """Append to `apply-notes.md` (never rewritten)."""
     p = run.p(NOTES)
+    head = "" if p.exists() else "# Apply notes\n"  # asked before open() makes the file
     with open(p, "a", encoding="utf-8") as fh:
-        fh.write(("" if p.exists() else "# Apply notes\n") + text.rstrip("\n") + "\n")
+        fh.write(head + text.rstrip("\n") + "\n")
 
 
 # ---------------------------------------------------------------- the refusals
@@ -108,7 +109,11 @@
     if stale:
         raise brief.BriefError("E-ITER-LIVE-STALE", stale, 4)
     newest = json.loads(live.reads_in_order(run)[-1].read_text(encoding="utf-8"))
-    if not _time(newest.get("read_at", "1970-01-01T00:00:00Z")) > _time(row["time"]):
+    approved_at = _time(row["time"])
+    if approved_at.tzinfo is None:  # which moment it was cannot be known
+        msg = f"approval {approval_id} holds a time without Z or an offset: record it again"
+        raise brief.BriefError("E-ITER-APPROVAL-REFUSED", msg, 4)
+    if not _time(newest.get("read_at", "1970-01-01T00:00:00Z")) > approved_at:
         msg = f"the newest live read is not later than approval {approval_id}"
         raise brief.BriefError("E-ITER-LIVE-STALE", msg, 4)
     intake.read_writer(g, cfg)  # E-ITER-WRITER, exit 4
diff -ru -x __pycache__ /tmp/ic1778/snap/T2/iteration_plan/test_apply.py tests/skills/iteration_plan/test_apply.py
--- /tmp/ic1778/snap/T2/iteration_plan/test_apply.py	2026-12-27 18:18:50.632551248 +0000
+++ tests/skills/iteration_plan/test_apply.py	2026-12-27 18:19:30.893447444 +0000
@@ -824,3 +824,18 @@
     assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
     assert final_of(planned, "WEB-12", "approved") == "written"
     assert shapes(world).count(APPROVED12) == calls  # nothing was sent again
+
+
+def test_a_recorded_approval_time_without_a_zone_is_refused_with_no_write(
+    planned, capsys
+):
+    approve(planned, at="2099-01-01")
+    refused(capsys, planned, "E-ITER-APPROVAL-REFUSED")
+
+
+def test_the_apply_notes_get_one_heading(tmp_path):
+    run = types.SimpleNamespace(p=lambda name: tmp_path / name)
+    applymod.notes(run, "first")
+    applymod.notes(run, "second")
+    text = (tmp_path / "apply-notes.md").read_text(encoding="utf-8")
+    assert text == "# Apply notes\nfirst\nsecond\n"
diff -ru -x __pycache__ /tmp/ic1778/snap/T2/iteration_plan/test_rulings.py tests/skills/iteration_plan/test_rulings.py
--- /tmp/ic1778/snap/T2/iteration_plan/test_rulings.py	2026-12-27 18:18:50.633551270 +0000
+++ tests/skills/iteration_plan/test_rulings.py	2026-12-27 18:19:30.892447422 +0000
@@ -610,3 +610,11 @@
     assert (
         code == 4 and "E-ITER-APPROVAL-STALE" in line and len(approvals(brief_box)) == 1
     )
+
+
+@pytest.mark.parametrize("at", ["2026-12-25T10:00:00", "2026-12-25"])
+def test_ruling_approve_refuses_a_time_without_a_zone(brief_box, capsys, at):  # noqa: F811
+    built(brief_box, capsys)
+    code, line, _ = approve(brief_box, capsys, approval_line(brief_box), at=at)
+    assert code == 4 and "E-ITER-APPROVAL-REFUSED" in line, line
+    assert approvals(brief_box) == []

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
