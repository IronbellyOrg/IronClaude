argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1671 diff --no-renames --patch-with-stat f8797dbfa94c1298e3fdd759ee4ef6e427b02691 16425cb41eeb736ec9df016cefbba11af944af28 -- ':(literal).dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py' ':(literal).dev/eval-workspaces/exp-find-then-disprove/ftd/disprove.py' ':(literal).dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=265 of=265 truncated=no
raw: .dev/evidence/TASK-WF-part03Request-20261227-065650/attempt-2-20261227T080551Z-11844cf5.log sha256=11844cf533e9ddf4549b31ed7b7e2c5f57aa36d3540f5786fb4bb0a597bfa8f6 bytes=12543 lines=265 redactions=0
@@ raw 1-265 sha256=11844cf533e9ddf4549b31ed7b7e2c5f57aa36d3540f5786fb4bb0a597bfa8f6
 .../exp-find-then-disprove/ftd/disprove.py         |  53 +++++++-
 .../exp-find-then-disprove/ftd/reply.py            |  29 +++++
 .../exp-find-then-disprove/tests/test_disprove.py  | 143 +++++++++++++++++++++
 3 files changed, 223 insertions(+), 2 deletions(-)

diff --git a/.dev/eval-workspaces/exp-find-then-disprove/ftd/disprove.py b/.dev/eval-workspaces/exp-find-then-disprove/ftd/disprove.py
index 9704c33cc1..b86f530f3d 100644
--- a/.dev/eval-workspaces/exp-find-then-disprove/ftd/disprove.py
+++ b/.dev/eval-workspaces/exp-find-then-disprove/ftd/disprove.py
@@ -1,14 +1,16 @@
-"""The disprove step of arm B: its prompt. Pure functions over data and text.
+"""The disprove step of arm B: its prompt, the check of its rulings and arm B's outcomes. Pure functions.
 
 The prompt holds each finding's claim, place and proposed fix only, never its answers or its safety tag,
 and never a protected finding.
 """
 
 import re
+from typing import NamedTuple
 
-from . import hunks, protect
+from . import grade, hunks, numbered_diff, protect, reply
 
 _SLOT = re.compile("{(findings|blocks|criteria)}")
+_CODE = re.compile(r"^ *\d+ [+ ](.*)$", re.M)  # an added or context line of the numbered display
 
 
 class DisproveError(ValueError):
@@ -39,3 +41,50 @@ def build_prompt(template, findings, diff_text, criteria, words):
         raise DisproveError("the findings section would hold an answer or a safety tag")
     values = {"findings": section, "blocks": hunks.select(findings, diff_text), "criteria": criteria}
     return _SLOT.sub(lambda match: "\n" + values[match[1]].rstrip("\n"), template)
+
+
+class Outcome(NamedTuple):
+    """`outcome` as in `grade.Graded`; `findings` are all findings, with their signals and disprove results."""
+
+    outcome: str
+    findings: list
+
+
+def _holds(ruling, code, criteria, files):
+    """True when a `kept` or `disproved` ruling passes its own check."""
+    if ruling["ruling"] == "kept":
+        said = all((ruling[key] or "").strip() for key in ("trigger", "path", "wrong"))
+        return said and grade._touches(files, *reply.place(ruling["path"].strip("`*")), "added")
+    quote = ruling["quote"] or ""
+    return len("".join(quote.split())) >= 2 and (quote in criteria or any(quote in line for line in code))
+
+
+def check_rulings(rulings, findings, diff_text, criteria):
+    """{finding id: kept, disproved or unproven}; `findings` are the findings that were sent."""
+    files = numbered_diff.render(diff_text)[1]
+    code = _CODE.findall(hunks.select(findings, diff_text))
+    return {
+        ruling["id"]: ruling["ruling"] if ruling["ruling"] != "unproven" and _holds(ruling, code, criteria, files) else "unproven"
+        for ruling in rulings
+    }
+
+
+def outcome(findings, rulings_by_id, task_text, files, words):
+    """Arm B's outcome: it blocks on a kept finding or on a protected finding that today's grading calls blocking."""
+    grades = grade.grade_review(findings, [], task_text, files).grades
+    listed, blocks = [], False
+    for finding, graded in zip(findings, grades):
+        signals = protect.signals(finding, words)  # worked out here, never taken from the record
+        ruling = None if signals else rulings_by_id[finding["id"]]
+        blocks = blocks or ruling == "kept" or bool(signals) and graded == "blocking"
+        listed.append({**finding, "signals": signals, "disprove_outcome": ruling})
+    if blocks:
+        return Outcome("blocks", listed)
+    # a disproved finding counts here too: what a reviewer cited from a forbidden folder stays cited
+    return Outcome("cannot-verify" if grade.forbidden(findings, []) else "does not block", listed)
+
+
+def b_today(findings, rulings_by_id, task_text, files):
+    """The second score: today's grading of every finding that was not disproved, protected ones included."""
+    left = [finding for finding in findings if rulings_by_id.get(finding["id"]) != "disproved"]
+    return grade.grade_review(left, [], task_text, files)
diff --git a/.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py b/.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py
index 411cb74051..cbd47c7e2a 100644
--- a/.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py
+++ b/.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py
@@ -288,3 +288,32 @@ def parse_find(text):
             record["safety_tag"] = tag
         findings.append(formats.validate("ftd-finding/1", record))
     return Review(None, [], findings) if findings else refused
+
+
+_RULING = re.compile(rf"{_RUN}({_FID}){_RUN}:?{_RUN}\s+{_RUN}(kept|disproved|unproven)(?![A-Za-z]){_RUN}(.*)")
+# the last quoted field runs to the last quote mark of the line, so quote marks inside it are kept
+_FIELDS = {
+    # a trigger never runs across the next key, so a line out of form is refused and not read shorter
+    "kept": re.compile(
+        r'(?:\s+[*`]*trigger="(?P<trigger>(?:(?!\s[*`]*(?:path|wrong)=).)*)"[*`]*)?'
+        r'(?:\s+[*`]*path=(?P<path>\S*?))?(?:\s+[*`]*wrong="(?P<wrong>.*)")?[*_`]*'
+    ),
+    "disproved": re.compile(r'(?:\s+quote="(?P<quote>.*)")?[*_`]*'),
+    "unproven": re.compile(""),
+}
+
+
+def parse_disprove(text, sent_ids):
+    """Return Review(error, [], rulings) for the reply of a disprove step: one ruling for each finding sent."""
+    rulings = []
+    for line in text.split("\n"):
+        if not line.strip() or _FENCE.fullmatch(line.strip()):
+            continue
+        ruling = _RULING.fullmatch(_clean(line)[0])
+        fields = ruling and _FIELDS[ruling[2]].fullmatch(ruling[3].rstrip())
+        if not fields:
+            return Review(ERRORS[0], [], [])
+        rulings.append({"id": ruling[1], "ruling": ruling[2], **fields.groupdict()})
+    if sorted(ruling["id"] for ruling in rulings) != sorted(sent_ids):
+        return Review(ERRORS[0], [], [])
+    return Review(None, [], rulings)
diff --git a/.dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py
new file mode 100644
index 0000000000..415df4f674
--- /dev/null
+++ b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py
@@ -0,0 +1,143 @@
+"""The rulings of the disprove step and the outcomes of arm B (`parse_disprove` of `ftd/reply.py`, `ftd/disprove.py`)."""
+
+import pytest
+from ftd import disprove, formats, numbered_diff
+from ftd.reply import ERRORS, parse_disprove
+
+DIFF = """diff --git a/a.py b/a.py
+--- a/a.py
++++ b/a.py
+@@ -1,3 +1,3 @@
+ keep = 1
+-removed_check = True
++two == keep
+ say = "no" + x
+@@ -20,1 +20,2 @@
+ far = 2
++unsent_line = 3
+"""
+CRITERIA = "AC1: the count is saved"
+TASK = "Count things.\n\nAcceptance criteria:\n- the count is saved\n"
+FILES = numbered_diff.render(DIFF)[1]
+
+
+def finding(fid="F1.1", file="a.py", line=2, safety=False, anchor=None, answers="nnnn", text="The count is off."):
+    record = {"format": "ftd-finding/1", "id": fid, "scope": "scope", "file": file, "line": line, "anchor": anchor}
+    record["answers"] = dict(zip(("amiss", "false", "harm", "constraint"), (answer == "y" for answer in answers)))
+    record.update(fix=None, text=text, safety_tag=safety, raw=f"{fid} chk=n,n,n,n safety={'y' if safety else 'n'} {text}")
+    return formats.validate("ftd-finding/1", record)
+
+
+def ruled(reply, findings=None):
+    findings = findings or [finding(line=2)]
+    review = parse_disprove(reply, [item["id"] for item in findings])
+    assert review.error is None
+    return disprove.check_rulings(review.findings, findings, DIFF, CRITERIA)["F1.1"]
+
+
+@pytest.mark.parametrize(
+    "reply, expected",
+    [
+        ('F1.1 kept trigger="an empty list" path=a.py:2 wrong="the count is lost"', "kept"),
+        ('- **F1.1** kept trigger="a" path=`a.py:2` wrong="w"', "kept"),
+        ('`F1.1 kept trigger="a" path=a.py:2 wrong="w"`', "kept"),
+        ('F1.1 kept trigger=" " path=a.py:2 wrong="w"', "unproven"),
+        ('F1.1 kept path=a.py:2 wrong="w"', "unproven"),
+        ('F1.1 kept trigger="a" wrong="w"', "unproven"),
+        ('F1.1 kept trigger="a" path=a.py:2', "unproven"),
+        ('F1.1 kept trigger="a" path=a.py:1 wrong="w"', "unproven"),
+        ('F1.1 disproved quote="two == keep"', "disproved"),
+        ('F1.1 disproved quote="=="', "disproved"),
+        ('F1.1 disproved quote="the count is saved"', "disproved"),
+        ('F1.1 disproved quote="say = "no" + x"', "disproved"),
+        ('F1.1 disproved quote="say = "yes" + x"', "unproven"),
+        ('F1.1 disproved quote=""', "unproven"),
+        ('F1.1 disproved quote="   "', "unproven"),
+        ("F1.1 disproved", "unproven"),
+        ('F1.1 disproved quote="2"', "unproven"),
+        ('F1.1 disproved quote="y"', "unproven"),
+        ('F1.1 disproved quote="2 +two"', "unproven"),
+        ('F1.1 disproved quote="removed_check = True"', "unproven"),
+        ('F1.1 disproved quote="+++ b/a.py"', "unproven"),
+        ('F1.1 disproved quote="@@ -1,3 +1,3 @@"', "unproven"),
+        ('F1.1 disproved quote="unsent_line = 3"', "unproven"),
+        ("F1.1 unproven", "unproven"),
+    ],
+)
+def test_each_ruling_is_checked(reply, expected):
+    assert ruled(reply) == expected
+
+
+@pytest.mark.parametrize(
+    "reply",
+    [
+        "",
+        "F1.1 unproven\nF1.1 unproven",
+        "F1.1 unproven\nF1.2 unproven",
+        "F1.2 unproven",
+        "F1.1 rejected",
+        "I looked at it.\nF1.1 unproven",
+        'F1.1 disproved quote="two == keep" because it is equal',
+        "F1.1 unproven because of the loop",
+    ],
+    ids=["a sent finding left out", "twice", "one not sent", "only one not sent", "other word", "prose", "text after the quote", "text after unproven"],
+)
+def test_a_reply_that_cannot_be_read_is_refused(reply):
+    assert parse_disprove(reply, ["F1.1"]).error == ERRORS[0]
+
+
+def test_arm_b_blocks_on_a_kept_finding():
+    result = disprove.outcome([finding()], {"F1.1": "kept"}, TASK, FILES, [])
+    assert result.outcome == "blocks" and result.findings[0]["disprove_outcome"] == "kept"
+
+
+def test_arm_b_blocks_on_a_protected_blocking_finding_and_lists_a_protected_warning():
+    blocking = finding("F1.1", safety=True, anchor="a.py:2", answers="nnyn")
+    warning = finding("F1.2", safety=True)
+    assert disprove.outcome([blocking], {}, TASK, FILES, []).outcome == "blocks"
+    result = disprove.outcome([warning], {}, TASK, FILES, [])
+    assert result.outcome == "does not block"
+    assert result.findings[0]["signals"] == ["tag"] and result.findings[0]["disprove_outcome"] is None
+    listed = disprove.outcome([finding(text="It drops rows.")], {}, TASK, FILES, ["drop"])
+    assert listed.findings[0]["signals"] == ["wordlist"]
+
+
+def test_arm_b_without_findings_does_not_block():
+    assert disprove.outcome([], {}, TASK, FILES, []).outcome == "does not block"
+
+
+def test_an_unprotected_finding_without_a_ruling_is_an_error():
+    with pytest.raises(KeyError):
+        disprove.outcome([finding()], {}, TASK, FILES, [])
+
+
+def test_a_disproved_finding_that_cites_a_forbidden_folder_still_cannot_be_verified():
+    item = finding(file=".dev/troubleshoot/x.md", line=1, anchor="a.py:2", answers="nnyn")
+    assert disprove.outcome([item], {"F1.1": "disproved"}, TASK, FILES, []).outcome == "cannot-verify"
+
+
+def test_b_today_grades_every_finding_that_was_not_disproved():
+    blocking = finding("F1.1", anchor="a.py:2", answers="nnyn")
+    protected = finding("F1.2", safety=True, anchor="a.py:2", answers="nnyn")
+    for ruling in ("kept", "unproven"):
+        assert disprove.b_today([blocking], {"F1.1": ruling}, TASK, FILES).outcome == "blocks"
+    assert disprove.b_today([blocking], {"F1.1": "disproved"}, TASK, FILES).outcome == "does not block"
+    assert disprove.b_today([blocking, protected], {"F1.1": "disproved"}, TASK, FILES).outcome == "blocks"
+
+
+@pytest.mark.parametrize(
+    "reply",
+    ['F1.1 kept trigger="a" path=a.py:2 (the loop) wrong="w"', 'F1.1 kept trigger="a" wrong="w" path=a.py:2 x'],
+    ids=["text between path and wrong", "text after a late path"],
+)
+def test_a_kept_line_out_of_form_is_asked_again_and_never_read_shorter(reply):
+    assert parse_disprove(reply, ["F1.1"]).error == ERRORS[0]
+
+
+@pytest.mark.parametrize(
+    "reply",
+    ['F1.1 kept trigger="a" path=**a.py:2** wrong="w"', 'F1.1 kept trigger="a" `path=a.py:2` `wrong="w"`'],
+    ids=["a bold path", "code marks around the pairs"],
+)
+def test_marks_around_a_path_are_accepted(reply):
+    assert ruled(reply) == "kept"
