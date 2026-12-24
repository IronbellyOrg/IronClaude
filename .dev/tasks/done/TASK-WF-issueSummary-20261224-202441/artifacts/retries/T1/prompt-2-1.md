23a60d44b7ebeab849ad14ef5ab2ad7cbf62e437
Review one task for spec compliance.

Task brief: the task below from .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/TASK-WF-issueSummary-20261224-202441.md. Its acceptance criteria are the bullets, ids T1.AC1 onward in order.
## Task 1: Catch early commas, early semicolons and spaced quoted values

In `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py`, add a second check for the `assignment` kind beside the existing pattern (lines 26 to 29). `kinds_found` reaches it only through the `assignment` entry of `_COMPILED`, so the existing test that empties `_COMPILED` still shows the check can fail. Write the tests in `tests/skills/test_issue_post_guards.py` first.

For each listed name followed by one of the existing joiners (colon or equals sign with any space or line end around it, or the word "is" between spaces), read the value:

- after a double or single quote, the text up to the next same mark on the same line, where a backslash makes the following character part of the text;
- after a backtick, the text up to the next backtick on the same line;
- otherwise the run of non-space characters (a run that begins with `<` reads through the next `>` on the same line), with trailing commas and semicolons removed.

A quote or backtick after the joiner closes an earlier span, and no value is read there, when the same mark is already open before the name on that line (a quoted name's own quotes do not count) and the mark is followed by a space or punctuation (M2).

A value of fewer than four characters is not reported; no other mark is removed before this length is measured. The remaining tests look at the core: the value with trailing full stops, commas, semicolons, colons, asterisks, backticks, quotes and closing brackets removed. The value is not reported when:

- the core is `null`, `none`, `true`, `false` or `string`, in any letter case;
- the core is a number with thousands separators, with or without a leading sign or currency mark, or a range of two such numbers;
- the core starts with `$(` or `${`, or is made wholly of upper-case `$NAME` variables and angle-bracket placeholders;
- the joiner is "is", the value holds white space, and no comma or semicolon is among its first three characters;
- the value holds a comma or semicolon and is a list of names: after removing outer brackets and dots from the core and splitting it at commas, semicolons and the words "and" and "or", every non-empty part (quotes, backticks and spaces removed) is a name. A name is letters and underscores, optionally joined by dots or hyphens; the words sha1, sha256, sha512, md5, base64, ipv4, ipv6, oauth2 and utf8 may stand in it as letters do, and any other digit or symbol means it is not a name.

Covers: REQ-1741001, REQ-1741002, REQ-1741003, REQ-1741005

Acceptance criteria:
- Tests report `assignment` for an early comma and for an early semicolon, each unquoted, double-quoted, single-quoted and backticked, with each of the three joiners.
- Tests report `assignment` for: a quoted value with a space among its first three characters after a colon or equals sign, in each quote mark; an early comma followed by an escaped quote; letters, a comma, then letters and digits; an early comma in a value ending in an asterisk; an early comma in a value that begins with a dollar sign and a capital letter; an early comma in a value that begins with an angle bracket and is not a whole placeholder.
- `./artifacts/t1-red.log` shows the catching tests failing on the unchanged scanner (counts and test ids only), and the same tests pass after the change.
- Tests show no flag for: comma and semicolon lists of names (unquoted, quoted, backticked, inside a code span, in brackets, bold, spaced inside quotes, with a sha256-style name); ordinary sentences with "is" followed by a comma or a short word, by a quoted phrase, or by a backticked command; grouped numbers; a quote or backtick that closes a span opened before the name, then prose (M2). The `is` rule, the list rule and the grouped-number rule each have a test that fails when it is removed (M1).
- The command line still prints `comment scan: ok` or `comment scan: secret-like text (<kinds>)`, with each kind named once, and keeps exit codes 0, 1 and 2.
- The callers keep working: `main` in the same file, `_scan_kinds` in `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py` (line 52), and the exact output line `check_secrets` reads in `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh` (line 311). `uv run pytest tests/skills/test_issue_post_guards.py tests/skills/test_release_testing_record.py tests/skills/test_issue_create_kinds.py` passes.

Global constraints:

- Only two repository files change: `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` and `tests/skills/test_issue_post_guards.py`. Evidence files go under `./artifacts/`.
- The scope is the source summary plus the coordinator's comment quoted in `./source.md`, section "Scope added by the coordinator after this summary".
- The kind names, the two output lines of the command line, its exit codes 0, 1 and 2, and the signature `kinds_found(text) -> list[str]` stay as they are. Matched text is never printed.
- The existing `assignment` entry of `PATTERNS` stays byte for byte, so no text flagged today stops being flagged. All new detection is an added check for the same kind.
- A quiet test uses a text the existing pattern does not already flag.
- Test values are made up. No plan, evidence file, issue text or report quotes a password value, real or made up.
- Python runs through `uv`. No paid call, no call to Jev, no `superclaude install`. `make sync-dev` is allowed so that `make verify-sync` can run.

Start sha: 23a60d44b7ebeab849ad14ef5ab2ad7cbf62e437
Diff against the start snapshot:
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py b/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
index a9b42489c..f85bddfb7 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
@@ -16,6 +16,7 @@ from __future__ import annotations
 import argparse
 import re
 import sys
+from collections import Counter
 from pathlib import Path
 
 PATTERNS = {
@@ -32,9 +33,85 @@ PATTERNS = {
 }
 _COMPILED = {name: re.compile(rx) for name, rx in PATTERNS.items()}
 
+# The added check of the assignment kind (issue 1741). The pattern above is unchanged,
+# so nothing it flags is lost; this reads the values that pattern cuts short.
+_NAMED = re.compile(
+    r"(?i)\b(?:password|passwd|passphrase|secret|token|api[_-]?key|apikey)"
+)
+_JOINER = re.compile(r"(?i)\s*[:=]\s*|\s+is\s+")
+_QUOTED = re.compile(r""""((?:\\.|[^"\\\n])*)"|'((?:\\.|[^'\\\n])*)'|`([^`\n]*)`""")
+_UNQUOTED = re.compile(r"<[^<>\n]*>\S*|\S*")
+# A quote or backtick that is not between two letters, as the one in "it's" is.
+_MARK = re.compile(r"""(?<![A-Za-z])["'`]|["'`](?![A-Za-z])""")
+_TRAILING = ".,;:*`\"')]}"
+_LITERAL = re.compile(r"(?i)null|none|true|false|string")
+_GROUPED = r"[$€£]?\d{1,3}(?:,\d{3})+(?:\.\d+)?"
+_NUMBER = re.compile(rf"[+~-]?{_GROUPED}(?:-{_GROUPED})?")
+# A value that points elsewhere: a command or braced variable, or whole placeholders.
+_REFERENCE = re.compile(r"\$[({].*|(?:\$[A-Z_][A-Z0-9_]*|<[A-Za-z][A-Za-z0-9 _.-]*>)+")
+_DIGIT_WORDS = re.compile(r"(?i)sha1|sha256|sha512|md5|base64|ipv4|ipv6|oauth2|utf8")
+_NAME = re.compile(r"[A-Za-z_]+(?:[.-][A-Za-z_]+)*")
+
+
+def _is_name(part: str) -> bool:
+    return _NAME.fullmatch(_DIGIT_WORDS.sub("x", part)) is not None
+
+
+def _is_secret_value(value: str, joiner: str) -> bool:
+    core = value.rstrip(_TRAILING)
+    if len(value) < 4 or any(
+        rx.fullmatch(core) for rx in (_LITERAL, _NUMBER, _REFERENCE)
+    ):
+        return False
+    # "the token is "a short-lived one"" is a sentence, unless a comma comes early.
+    if joiner.strip().lower() == "is" and re.search(r"\s", value):
+        if not re.search(r"[,;]", value[:3]):
+            return False
+    if re.search(r"[,;]", value):
+        # "and" or "or" inside a joined name (read-and-write) does not split it.
+        parts = re.split(
+            r"[,;]|(?<![\w.-])(?:and|or)(?![\w.-])", core.strip("()[]{}.*")
+        )
+        parts = [part.strip("\"'` ") for part in parts]
+        if all(_is_name(part) for part in parts if part):
+            return False  # a list of field names
+    return True
+
+
+def _added_assignment(text: str) -> bool:
+    marks: Counter[str] = Counter()  # quote marks on the current line, before a name
+    seen = 0
+    for named in _NAMED.finditer(text):
+        newline = text.rfind("\n", seen, named.start())
+        if newline >= 0:
+            marks.clear()
+            seen = newline + 1
+        marks.update(_MARK.findall(text, seen, named.start()))
+        seen = named.start()
+        joiner = _JOINER.match(text, named.end())
+        if joiner is None:
+            continue
+        start = joiner.end()
+        mark = text[start : start + 1]
+        if mark in ('"', "'", "`") and marks[mark] % 2:
+            if not text[start + 1 : start + 2].isalnum():
+                continue  # it closes a span opened before the name: "`token=`"
+        quoted = _QUOTED.match(text, start)
+        if quoted:
+            value = quoted[quoted.lastindex]
+        else:
+            value = _UNQUOTED.match(text, start)[0].rstrip(",;")
+        if _is_secret_value(value, joiner[0]):
+            return True
+    return False
+
 
 def kinds_found(text: str) -> list[str]:
-    return [name for name, rx in _COMPILED.items() if rx.search(text)]
+    return [
+        name
+        for name, rx in _COMPILED.items()
+        if rx.search(text) or (name == "assignment" and _added_assignment(text))
+    ]
 
 
 def main(argv: list[str] | None = None) -> int:
diff --git a/tests/skills/test_issue_post_guards.py b/tests/skills/test_issue_post_guards.py
index aedace197..3ab44e4ba 100644
--- a/tests/skills/test_issue_post_guards.py
+++ b/tests/skills/test_issue_post_guards.py
@@ -371,6 +371,85 @@ def test_a_scanner_with_no_patterns_would_pass_a_secret(tmp_path, capsys, monkey
     assert _scan(tmp_path, "password: hunter2\n", capsys)[0] == 0
 
 
+# --- shapes the assignment pattern cuts short or never reaches (issue 1741) -----------
+# Every value here is made up. Each catching text is missed by the pattern alone, and
+# each quiet text is one the pattern alone does not flag either. The ids keep values
+# out of test names.
+
+_QUOTE_FORMS = {"bare": "{}", "double": '"{}"', "single": "'{}'", "backtick": "`{}`"}
+_JOINERS = {"colon": ": ", "equals": "=", "is": " is "}
+_EARLY = {"comma": "ab,Zq9xw", "semicolon": "ab;Zq9xw"}
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        pytest.param(
+            "password" + joiner + form.format(value), id=f"{mark}-{shape}-{word}"
+        )
+        for mark, value in _EARLY.items()
+        for shape, form in _QUOTE_FORMS.items()
+        for word, joiner in _JOINERS.items()
+    ],
+)
+def test_an_early_comma_or_semicolon_is_caught(text):
+    assert scan.kinds_found(text) == ["assignment"]
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        pytest.param('password: "ab Zq9xw"', id="space-double"),
+        pytest.param("secret = 'a Zq9xw'", id="space-single"),
+        pytest.param("token: `ab Zq9`", id="space-backtick"),
+        pytest.param(r'password: "a,\"bcdef"', id="escaped-quote"),
+        pytest.param("password: ab,cdef12", id="letters-then-digits"),
+        pytest.param("password: a,9xq*", id="ends-in-asterisk"),
+        pytest.param("password: $Qx,9made", id="starts-with-dollar"),
+        pytest.param("password: <b,9zzz", id="starts-with-angle"),
+        pytest.param('password: "ab,Zq9xw', id="unclosed-quote"),
+        pytest.param("Bob's password: ',ab9x'", id="apostrophe-before-name"),
+        pytest.param("password: ab*,cdefg", id="asterisk-beside-comma"),
+    ],
+)
+def test_other_cut_short_values_are_caught(text, tmp_path, capsys):
+    assert _scan(tmp_path, text, capsys) == (
+        1,
+        "comment scan: secret-like text (assignment)",
+    )
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        pytest.param("token: id,ts,sig", id="list"),
+        pytest.param("secret: id;name", id="semicolon-list"),
+        pytest.param("password: a,b,c", id="letter-list"),
+        pytest.param('token: "id,ts"', id="quoted-list"),
+        pytest.param("secret: `id, ts`", id="backticked-spaced-list"),
+        pytest.param('token: "id, ts and sig"', id="quoted-list-with-and"),
+        pytest.param("`token: id,name`", id="list-in-code-span"),
+        pytest.param("(secret: id,name)", id="list-in-brackets"),
+        pytest.param("**token: id,name**", id="bold-list"),
+        pytest.param("password: **a,bc**", id="bold-value-list"),
+        pytest.param("token: {id,user.name}", id="braced-dotted-list"),
+        pytest.param("token: id,sha256,ts", id="digit-name-list"),
+        pytest.param("token: id,read-and-write", id="joined-name-holding-and"),
+        pytest.param("The secret is, as far as we know, elsewhere.", id="is-comma"),
+        pytest.param("the token is a, b or c", id="is-short-word"),
+        pytest.param('the token is "a short-lived credential"', id="is-quoted-phrase"),
+        pytest.param("token is `gh auth token`", id="is-backticked-command"),
+        pytest.param("max token: 128,000", id="grouped-number"),
+        pytest.param("the token is 4,096", id="is-grouped-number"),
+        pytest.param("token: $1,000-2,000", id="money-range"),
+        pytest.param("set `token=` in `.env` first", id="closing-backtick"),
+        pytest.param("pass 'secret=' on the line, not 'here'", id="closing-quote"),
+    ],
+)
+def test_lists_and_ordinary_text_stay_quiet(text):
+    assert scan.kinds_found(text) == []
+
+
 # --- the dependency section and repeated rulings -------------------------------------
 
 

New file .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/t1-red.log:
     1	tests on the unchanged scanner, before Task 1: counts and test ids only
     2	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[comma-bare-colon]
     3	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[comma-bare-equals]
     4	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[comma-bare-is]
     5	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[comma-double-colon]
     6	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[comma-double-equals]
     7	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[comma-double-is]
     8	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[comma-single-colon]
     9	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[comma-single-equals]
    10	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[comma-single-is]
    11	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[comma-backtick-colon]
    12	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[comma-backtick-equals]
    13	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[comma-backtick-is]
    14	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[semicolon-bare-colon]
    15	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[semicolon-bare-equals]
    16	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[semicolon-bare-is]
    17	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[semicolon-double-colon]
    18	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[semicolon-double-equals]
    19	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[semicolon-double-is]
    20	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[semicolon-single-colon]
    21	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[semicolon-single-equals]
    22	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[semicolon-single-is]
    23	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[semicolon-backtick-colon]
    24	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[semicolon-backtick-equals]
    25	FAILED tests/skills/test_issue_post_guards.py::test_an_early_comma_or_semicolon_is_caught[semicolon-backtick-is]
    26	FAILED tests/skills/test_issue_post_guards.py::test_other_cut_short_values_are_caught[space-double]
    27	FAILED tests/skills/test_issue_post_guards.py::test_other_cut_short_values_are_caught[space-single]
    28	FAILED tests/skills/test_issue_post_guards.py::test_other_cut_short_values_are_caught[space-backtick]
    29	FAILED tests/skills/test_issue_post_guards.py::test_other_cut_short_values_are_caught[escaped-quote]
    30	FAILED tests/skills/test_issue_post_guards.py::test_other_cut_short_values_are_caught[letters-then-digits]
    31	FAILED tests/skills/test_issue_post_guards.py::test_other_cut_short_values_are_caught[ends-in-asterisk]
    32	FAILED tests/skills/test_issue_post_guards.py::test_other_cut_short_values_are_caught[starts-with-dollar]
    33	FAILED tests/skills/test_issue_post_guards.py::test_other_cut_short_values_are_caught[starts-with-angle]
    34	FAILED tests/skills/test_issue_post_guards.py::test_other_cut_short_values_are_caught[unclosed-quote]
    35	FAILED tests/skills/test_issue_post_guards.py::test_other_cut_short_values_are_caught[apostrophe-before-name]
    36	34 failed, 86 passed, 1 warning in 1.44s
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py b/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
index 956119cc3..f85bddfb7 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
@@ -68,8 +68,11 @@ def _is_secret_value(value: str, joiner: str) -> bool:
         if not re.search(r"[,;]", value[:3]):
             return False
     if re.search(r"[,;]", value):
-        parts = re.split(r"[,;]|\band\b|\bor\b", core.strip("()[]{}."))
-        parts = [part.strip("\"'`* ") for part in parts]
+        # "and" or "or" inside a joined name (read-and-write) does not split it.
+        parts = re.split(
+            r"[,;]|(?<![\w.-])(?:and|or)(?![\w.-])", core.strip("()[]{}.*")
+        )
+        parts = [part.strip("\"'` ") for part in parts]
         if all(_is_name(part) for part in parts if part):
             return False  # a list of field names
     return True
diff --git a/tests/skills/test_issue_post_guards.py b/tests/skills/test_issue_post_guards.py
index 18456ca11..3ab44e4ba 100644
--- a/tests/skills/test_issue_post_guards.py
+++ b/tests/skills/test_issue_post_guards.py
@@ -409,6 +409,7 @@ def test_an_early_comma_or_semicolon_is_caught(text):
         pytest.param("password: <b,9zzz", id="starts-with-angle"),
         pytest.param('password: "ab,Zq9xw', id="unclosed-quote"),
         pytest.param("Bob's password: ',ab9x'", id="apostrophe-before-name"),
+        pytest.param("password: ab*,cdefg", id="asterisk-beside-comma"),
     ],
 )
 def test_other_cut_short_values_are_caught(text, tmp_path, capsys):
@@ -433,6 +434,7 @@ def test_other_cut_short_values_are_caught(text, tmp_path, capsys):
         pytest.param("password: **a,bc**", id="bold-value-list"),
         pytest.param("token: {id,user.name}", id="braced-dotted-list"),
         pytest.param("token: id,sha256,ts", id="digit-name-list"),
+        pytest.param("token: id,read-and-write", id="joined-name-holding-and"),
         pytest.param("The secret is, as far as we know, elsewhere.", id="is-comma"),
         pytest.param("the token is a, b or c", id="is-short-word"),
         pytest.param('the token is "a short-lived credential"', id="is-quoted-phrase"),
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:72 anchor="any other digit or symbol means it is not a name" chk=n,n,n,y family=list-rule-extra-marks fix=Strip the asterisk only from the outer edges of the whole value, not from each part; add a catching test with an asterisk beside the inner comma. first=A1 origin=new: an asterisk is stripped from every part, so letters with an asterisk beside the comma read as a list and are not reported.
Saved-probe re-check hit locations (may be empty):
comment_scan.py:61, comment_scan.py:73, comment_scan.py:75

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
