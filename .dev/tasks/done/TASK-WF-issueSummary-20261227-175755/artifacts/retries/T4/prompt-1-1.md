375adf45e2461fd837d840637d9c9d27ca844eee
Review one task for spec compliance.

Task brief: ## Task 4: Fill a template in one pass

In `scripts/lib/planrecord.py`, `fill` replaces one field after another over the whole text, so a value that holds `{{NAME}}` text is replaced too, or makes `build map`, `build handoffs` or `brief` fail (C-0729). Replace all fields in one regular-expression pass over the template, and report only fields of the template that had no value. Callers are in `planrecord.py`, `handoffs.py` and `brief.py`.

Covers: REQ-1778002

Acceptance criteria:
- A test fills a template where one value holds another field's name and an unknown upper-case name in double braces: both stay as written and nothing raises; it fails on the unchanged code.
- A template field with no value still raises `MapError` naming it.
- The tests of `test_map.py`, `test_handoffs.py`, `test_external_blockers.py` and `test_replay_fixture.py` pass unchanged.
AC ids: T4.AC1 onward, in the order of the acceptance criteria.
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
diff -ru -x __pycache__ /tmp/ic1778/snap/T4/sc-iteration-plan-protocol/scripts/lib/planrecord.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py
--- /tmp/ic1778/snap/T4/sc-iteration-plan-protocol/scripts/lib/planrecord.py	2026-12-27 18:22:49.914867183 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py	2026-12-27 18:22:50.032869800 +0000
@@ -23,12 +23,20 @@
 
 
 def fill(template: str, values: dict) -> str:
-    out = template
-    for name, value in values.items():
-        out = out.replace("{{" + name + "}}", value)
-    left = sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", out)))
+    """Every field of the template is replaced in one pass, so a value is never read as a field."""
+    left: set = set()
+
+    def one(m):
+        if m.group(1) in values:
+            return values[m.group(1)]
+        if re.fullmatch(r"[A-Z0-9_]+", m.group(1)):
+            left.add(m.group(0))
+        return m.group(0)
+
+    out = re.sub(r"\{\{([A-Za-z0-9_]+)\}\}", one, template)
     if left:
-        raise MapError("the template has fields nobody filled: " + ", ".join(left))
+        names = ", ".join(sorted(left))
+        raise MapError("the template has fields nobody filled: " + names)
     return out
 
 
diff -ru -x __pycache__ /tmp/ic1778/snap/T4/iteration_plan/test_map.py tests/skills/iteration_plan/test_map.py
--- /tmp/ic1778/snap/T4/iteration_plan/test_map.py	2026-12-27 18:22:49.922867361 +0000
+++ tests/skills/iteration_plan/test_map.py	2026-12-27 18:22:50.032869800 +0000
@@ -797,3 +797,9 @@
             for p in ("lou", "max")
         },
     )
+
+
+def test_a_value_is_never_read_as_a_field():
+    values = {"ONE": "see {{TWO}} and {{NOBODY}}", "TWO": "x"}
+    out = planrecord.fill("a {{ONE}} b {{TWO}}", values)
+    assert out == "a see {{TWO}} and {{NOBODY}} b x"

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
