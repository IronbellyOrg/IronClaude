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
index a9b42489c..57a8bb81a 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
@@ -32,9 +32,98 @@ PATTERNS = {
 }
 _COMPILED = {name: re.compile(rx) for name, rx in PATTERNS.items()}
 
+# The added check of the assignment kind (issue 1741). The pattern above is unchanged,
+# so nothing it flags is lost; this reads the values that pattern cuts short.
+_NAMED = re.compile(
+    r"(?i)\b(?:password|passwd|passphrase|secret|token|api[_-]?key|apikey)"
+)
+_JOINER = re.compile(r"(?i)\s*[:=]\s*|\s+is\s+")
+_QUOTED = re.compile(r""""((?:\\.|[^"\\\n])*)"|'((?:\\.|[^'\\\n])*)'|`([^`\n]*)`""")
+_UNQUOTED = re.compile(r"<[^>\n]*>\S*|\S*")
+# An escaped quote, a possessive 's, or a mark with an optional string prefix or shell
+# option before it: group 1 is that prefix, group 2 the mark.
+_MARK = re.compile(
+    r"""(?i)\\[\\"']|(?<=[\w.)\]*`"])'s\b(?!')"""
+    r"""|((?<![a-z0-9_])(?:[bfru]|[bf]r|r[bf]|-[a-z]))?(["'`])"""
+)
+_ENDS_WORD = re.compile(r"[^\W_]|[.!?)\]}]")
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
+def _is_open(mark: str, before: str) -> bool:
+    """Whether a span quoted by ``mark`` is still open at the end of ``before``."""
+    is_open = False
+    for found in _MARK.finditer(before):
+        if found[2] != mark:
+            continue
+        at = found.start(2)
+        prev, after = before[at - 1 : at], before[at + 1 : at + 2]
+        if is_open:  # the apostrophe of "don't" does not close a span
+            is_open = mark == "'" and prev.isalnum() and after.isalnum()
+        else:
+            is_open = mark == "`" or bool(found[1]) or not _ENDS_WORD.match(prev)
+    return is_open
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
+    for named in _NAMED.finditer(text):
+        joiner = _JOINER.match(text, named.end())
+        if joiner is None:
+            continue
+        start = joiner.end()
+        mark = text[start : start + 1]
+        if mark in ('"', "'", "`") and not text[start + 1 : start + 2].isalnum():
+            line = text.rfind("\n", 0, named.start()) + 1
+            if _is_open(mark, text[line : named.start()]):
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
index aedace197..be09eb951 100644
--- a/tests/skills/test_issue_post_guards.py
+++ b/tests/skills/test_issue_post_guards.py
@@ -371,6 +371,93 @@ def test_a_scanner_with_no_patterns_would_pass_a_secret(tmp_path, capsys, monkey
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
+        pytest.param(
+            "the users' password: ',ab9x'", id="plural-possessive-before-name"
+        ),
+        pytest.param(
+            "`cfg`'s password: ',ab9x'", id="code-span-possessive-before-name"
+        ),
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
+        pytest.param('print(f"token=" + name + "!")', id="closing-f-string-quote"),
+        pytest.param('curl -d"token=" -o "out.txt"', id="closing-shell-option-quote"),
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
    36	FAILED tests/skills/test_issue_post_guards.py::test_other_cut_short_values_are_caught[asterisk-beside-comma]
    37	FAILED tests/skills/test_issue_post_guards.py::test_other_cut_short_values_are_caught[plural-possessive-before-name]
    38	FAILED tests/skills/test_issue_post_guards.py::test_other_cut_short_values_are_caught[code-span-possessive-before-name]
    39	37 failed, 89 passed, 1 warning in 1.93s
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py b/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
index f85bddfb7..57a8bb81a 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
@@ -16,7 +16,6 @@ from __future__ import annotations
 import argparse
 import re
 import sys
-from collections import Counter
 from pathlib import Path
 
 PATTERNS = {
@@ -40,9 +39,14 @@ _NAMED = re.compile(
 )
 _JOINER = re.compile(r"(?i)\s*[:=]\s*|\s+is\s+")
 _QUOTED = re.compile(r""""((?:\\.|[^"\\\n])*)"|'((?:\\.|[^'\\\n])*)'|`([^`\n]*)`""")
-_UNQUOTED = re.compile(r"<[^<>\n]*>\S*|\S*")
-# A quote or backtick that is not between two letters, as the one in "it's" is.
-_MARK = re.compile(r"""(?<![A-Za-z])["'`]|["'`](?![A-Za-z])""")
+_UNQUOTED = re.compile(r"<[^>\n]*>\S*|\S*")
+# An escaped quote, a possessive 's, or a mark with an optional string prefix or shell
+# option before it: group 1 is that prefix, group 2 the mark.
+_MARK = re.compile(
+    r"""(?i)\\[\\"']|(?<=[\w.)\]*`"])'s\b(?!')"""
+    r"""|((?<![a-z0-9_])(?:[bfru]|[bf]r|r[bf]|-[a-z]))?(["'`])"""
+)
+_ENDS_WORD = re.compile(r"[^\W_]|[.!?)\]}]")
 _TRAILING = ".,;:*`\"')]}"
 _LITERAL = re.compile(r"(?i)null|none|true|false|string")
 _GROUPED = r"[$€£]?\d{1,3}(?:,\d{3})+(?:\.\d+)?"
@@ -57,6 +61,21 @@ def _is_name(part: str) -> bool:
     return _NAME.fullmatch(_DIGIT_WORDS.sub("x", part)) is not None
 
 
+def _is_open(mark: str, before: str) -> bool:
+    """Whether a span quoted by ``mark`` is still open at the end of ``before``."""
+    is_open = False
+    for found in _MARK.finditer(before):
+        if found[2] != mark:
+            continue
+        at = found.start(2)
+        prev, after = before[at - 1 : at], before[at + 1 : at + 2]
+        if is_open:  # the apostrophe of "don't" does not close a span
+            is_open = mark == "'" and prev.isalnum() and after.isalnum()
+        else:
+            is_open = mark == "`" or bool(found[1]) or not _ENDS_WORD.match(prev)
+    return is_open
+
+
 def _is_secret_value(value: str, joiner: str) -> bool:
     core = value.rstrip(_TRAILING)
     if len(value) < 4 or any(
@@ -79,22 +98,15 @@ def _is_secret_value(value: str, joiner: str) -> bool:
 
 
 def _added_assignment(text: str) -> bool:
-    marks: Counter[str] = Counter()  # quote marks on the current line, before a name
-    seen = 0
     for named in _NAMED.finditer(text):
-        newline = text.rfind("\n", seen, named.start())
-        if newline >= 0:
-            marks.clear()
-            seen = newline + 1
-        marks.update(_MARK.findall(text, seen, named.start()))
-        seen = named.start()
         joiner = _JOINER.match(text, named.end())
         if joiner is None:
             continue
         start = joiner.end()
         mark = text[start : start + 1]
-        if mark in ('"', "'", "`") and marks[mark] % 2:
-            if not text[start + 1 : start + 2].isalnum():
+        if mark in ('"', "'", "`") and not text[start + 1 : start + 2].isalnum():
+            line = text.rfind("\n", 0, named.start()) + 1
+            if _is_open(mark, text[line : named.start()]):
                 continue  # it closes a span opened before the name: "`token=`"
         quoted = _QUOTED.match(text, start)
         if quoted:
diff --git a/tests/skills/test_issue_post_guards.py b/tests/skills/test_issue_post_guards.py
index 3ab44e4ba..be09eb951 100644
--- a/tests/skills/test_issue_post_guards.py
+++ b/tests/skills/test_issue_post_guards.py
@@ -410,6 +410,12 @@ def test_an_early_comma_or_semicolon_is_caught(text):
         pytest.param('password: "ab,Zq9xw', id="unclosed-quote"),
         pytest.param("Bob's password: ',ab9x'", id="apostrophe-before-name"),
         pytest.param("password: ab*,cdefg", id="asterisk-beside-comma"),
+        pytest.param(
+            "the users' password: ',ab9x'", id="plural-possessive-before-name"
+        ),
+        pytest.param(
+            "`cfg`'s password: ',ab9x'", id="code-span-possessive-before-name"
+        ),
     ],
 )
 def test_other_cut_short_values_are_caught(text, tmp_path, capsys):
@@ -444,6 +450,8 @@ def test_other_cut_short_values_are_caught(text, tmp_path, capsys):
         pytest.param("token: $1,000-2,000", id="money-range"),
         pytest.param("set `token=` in `.env` first", id="closing-backtick"),
         pytest.param("pass 'secret=' on the line, not 'here'", id="closing-quote"),
+        pytest.param('print(f"token=" + name + "!")', id="closing-f-string-quote"),
+        pytest.param('curl -d"token=" -o "out.txt"', id="closing-shell-option-quote"),
     ],
 )
 def test_lists_and_ordinary_text_stay_quiet(text):
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:72 anchor="any other digit or symbol means it is not a name" chk=n,n,n,y family=list-rule-extra-marks fix=Strip the asterisk only from the outer edges of the whole value, not from each part; add a catching test with an asterisk beside the inner comma. first=A1 origin=new: an asterisk is stripped from every part, so letters with an asterisk beside the comma read as a list and are not reported.
F2.1 sev=blocking trigger=B1 ac=T1.AC3 at=.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/t1-red.log:36 anchor="`./artifacts/t1-red.log` shows the catching tests failing on the unchanged scanner" chk=y,n,n,n family=red-log-incomplete fix=Run the current catching tests against the unchanged scanner again and rewrite the log with all their ids and the new counts. first=A1 origin=late: the log lists 34 failures but there are now 35 catching tests; asterisk-beside-comma is not in it.
F2.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:45 anchor="when the same mark is already open before the name on that line" chk=n,n,n,y family=open-span fix=Also count an opening quote that follows a string prefix letter (f, r, b, u), and add a quiet test for that shape. covers=A quote or backtick after the joiner closes an earlier span, and no value is read there first=A1 origin=late: a quote with a letter on both sides is never counted, so the opening quote of a Python f-string is ignored and code between later quotes is reported.
F2.3 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:96 anchor="when the same mark is already open before the name on that line" chk=n,n,n,y family=open-span fix=Treat a mark as closing a span only when an opening mark (one not preceded by a letter) is actually unmatched before the name, and add a catching test with a plural possessive. covers=the same mark is already open before the name first=A1 origin=late: a plural possessive apostrophe counts as an open quote, so a value starting with punctuation after it is not reported.
Saved-probe re-check hit locations (may be empty):
comment_scan.py:80
comment_scan.py:86
comment_scan.py:92
comment_scan.py:94
comment_scan.py:115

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
