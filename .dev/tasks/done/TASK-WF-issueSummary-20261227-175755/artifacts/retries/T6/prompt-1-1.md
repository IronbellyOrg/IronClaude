375adf45e2461fd837d840637d9c9d27ca844eee
Review one task for spec compliance.

Task brief: ## Task 6: Check a card ruling when it is recorded

In `scripts/lib/rulings.py`, a ruling of kind `card` checks only the field name (C-0731), so a mistyped `iteration-fit` value crashes `select` later. Refuse a key whose story part is not a story key of a configured repository, and, for the fields with a closed word list (`review-check`, `kind`, `still-relevant`, `size`, `architecture-change`, `priority-proposal`, `priority-change`, `iteration-fit`, and the word of `gate` before the colon; F5), a value outside it. The word lists that `check_card` in `scripts/lib/cards.py` uses move to one place both read.

Covers: REQ-1778002

Acceptance criteria:
- A test records `card` rulings with a bad story key, with a bad field and with a bad value for `iteration-fit`, `size` and `gate` (F5): each is refused with `E-ITER-RULING-INVALID` and no row is added; it fails on the unchanged code.
- A valid card ruling and a free-text field are still accepted, and `test_rulings.py` and `test_checks_cards_buckets_links.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253
AC ids: T6.AC1 onward, in the order of the acceptance criteria.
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
diff -ru -x __pycache__ /tmp/ic1778/snap/T6/sc-iteration-plan-protocol/data/vocabulary.json src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json
--- /tmp/ic1778/snap/T6/sc-iteration-plan-protocol/data/vocabulary.json	2026-12-27 18:26:36.269878234 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json	2026-12-27 18:26:36.364880334 +0000
@@ -92,6 +92,16 @@
     "needs",
     "open-questions"
   ],
+  "card_field_words": {
+    "review-check": "card_review_check",
+    "kind": "card_kinds",
+    "still-relevant": "card_still_relevant",
+    "size": "card_sizes",
+    "architecture-change": "card_architecture_change",
+    "priority-proposal": "card_priority",
+    "priority-change": "card_priority_change",
+    "iteration-fit": "card_fit"
+  },
   "card_review_check": [
     "confirmed",
     "corrected",
diff -ru -x __pycache__ /tmp/ic1778/snap/T6/sc-iteration-plan-protocol/scripts/lib/cards.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py
--- /tmp/ic1778/snap/T6/sc-iteration-plan-protocol/scripts/lib/cards.py	2026-12-27 18:26:36.270878256 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py	2026-12-27 18:26:36.364880334 +0000
@@ -359,17 +359,7 @@
             )
     except keymod.KeysError as exc:
         problems.append(f"{key}: {exc.message}")
-    simple = {
-        "review-check": "card_review_check",
-        "kind": "card_kinds",
-        "still-relevant": "card_still_relevant",
-        "size": "card_sizes",
-        "architecture-change": "card_architecture_change",
-        "priority-proposal": "card_priority",
-        "priority-change": "card_priority_change",
-        "iteration-fit": "card_fit",
-    }
-    for f, vk in simple.items():
+    for f, vk in VOCAB["card_field_words"].items():
         if not _in(card[f], VOCAB[vk]):
             problems.append(
                 f"{key} {f}: {card[f]!r} is not one of {', '.join(VOCAB[vk])}"
diff -ru -x __pycache__ /tmp/ic1778/snap/T6/sc-iteration-plan-protocol/scripts/lib/rulings.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py
--- /tmp/ic1778/snap/T6/sc-iteration-plan-protocol/scripts/lib/rulings.py	2026-12-27 18:26:36.273878322 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py	2026-12-27 18:26:36.365880356 +0000
@@ -187,9 +187,17 @@
         if head not in VOCAB["card_gate_kinds"]:
             _bad(f"gate: the value starts with one of {VOCAB['card_gate_kinds']}")
     elif kind == "card":
-        field = key.partition(":")[2]
-        if field not in VOCAB["card_fields"]:
+        story, _, field = key.partition(":")
+        m = keymod.RE_KEY.fullmatch(story)
+        repos = {r["key"] for r in cfg["repositories"]}
+        if not m or m.group(1) not in repos or field not in VOCAB["card_fields"]:
             _bad("card: the key is <story key>:<card field>")
+        if field == "gate":
+            word, allowed = value.split(":", 1)[0].strip(), "card_gate_kinds"
+        else:
+            word, allowed = value, VOCAB["card_field_words"].get(field)
+        if allowed and word not in VOCAB[allowed]:
+            _bad(f"card: {field} takes one of {VOCAB[allowed]}")
     elif kind == "move":
         if not value.strip():
             _bad("move: the value names the iteration or person the story moves to")
diff -ru -x __pycache__ /tmp/ic1778/snap/T6/iteration_plan/test_rulings.py tests/skills/iteration_plan/test_rulings.py
--- /tmp/ic1778/snap/T6/iteration_plan/test_rulings.py	2026-12-27 18:26:36.282878521 +0000
+++ tests/skills/iteration_plan/test_rulings.py	2026-12-27 18:26:36.365880356 +0000
@@ -618,3 +618,24 @@
     code, line, _ = approve(brief_box, capsys, approval_line(brief_box), at=at)
     assert code == 4 and "E-ITER-APPROVAL-REFUSED" in line, line
     assert approvals(brief_box) == []
+
+
+@pytest.mark.parametrize(
+    "key, value",
+    [
+        ("12:size", "M"),
+        ("NOPE-1:size", "M"),
+        ("WEB-12:nonsense", "x"),
+        ("WEB-12:iteration-fit", "soon"),
+        ("WEB-12:size", "huge"),
+        ("WEB-12:gate", "hodl: later"),
+    ],
+)
+def test_a_card_ruling_no_step_can_read_is_refused(run, cfg, key, value):
+    refused(run, cfg, "card", key=key, value=value, source="finding F2")
+    assert rulings.read_all(run) == []
+
+
+def test_a_card_ruling_of_a_listed_word_or_of_free_text_is_accepted(run, cfg):
+    add(run, cfg, "card", key="WEB-12:gate", value="hold: waits", source="finding F2")
+    add(run, cfg, "card", key="WEB-12:theme", value="Any words", source="finding F2")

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
