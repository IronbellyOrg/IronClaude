7c2d8de09744d710429b63d69d1d453b8adecf61
Review one task for spec compliance.

Task brief: the task below from .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/TASK-WF-issueSummary-20261224-202441.md. Its acceptance criteria are the bullets, ids T2.AC1 onward in order.
## Task 2: Catch quoted names and underscore-joined names

Depends on: Task 1

In the added check of `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` (not in the existing pattern), also accept a name followed directly by one double or single quote (as in JSON or a Python dictionary), and a name that follows an underscore. A name may follow any character except a letter or a digit.

These two shapes are narrower than a plain name:

- only a colon or an equals sign joins them to the value, never "is";
- the value stands on the same line as the name (only spaces and tabs around the joiner);
- an unquoted value that had a trailing comma or semicolon removed, and whose core is a name once leading brackets and quotes are removed, is the start of a list and is not reported.

All value rules of Task 1 apply to them.

Covers: REQ-1741001, REQ-1741003

Acceptance criteria:
- Tests report `assignment` for a quoted name before a colon in double and single quotes, and for an underscore-joined name in lower case and upper case.
- `./artifacts/t2-red.log` shows the catching tests failing before this task's change (counts and test ids only), and the same tests pass after it.
- Tests show no flag for, each with a quoted or underscore-joined name: the name followed by "is"; a value on a later line, both as a heading followed by a sentence and as a key with a nested block; a list with spaces after its commas; a list of quoted names in brackets; a quoted list using "and"; a keyword argument followed by a comma; each of the five empty literals (M1); a command substitution, braced variable, upper-case variable and placeholder, each also inside a code span (M1). A backticked name followed by a colon and `max_tokens` with a number stay quiet too.
- One test puts an exempt value first and a real made-up value later in the same text, and reports `assignment`.
- Each of the three narrowing rules, the empty-literal exemption and the reference-form exemption has a test that fails when it is removed (M1).
- `uv run pytest tests/skills/test_issue_post_guards.py` passes, including every test of Task 1.

Global constraints:

- Only two repository files change: `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` and `tests/skills/test_issue_post_guards.py`. Evidence files go under `./artifacts/`.
- The scope is the source summary plus the coordinator's comment quoted in `./source.md`, section "Scope added by the coordinator after this summary".
- The kind names, the two output lines of the command line, its exit codes 0, 1 and 2, and the signature `kinds_found(text) -> list[str]` stay as they are. Matched text is never printed.
- The existing `assignment` entry of `PATTERNS` stays byte for byte, so no text flagged today stops being flagged. All new detection is an added check for the same kind.
- A quiet test uses a text the existing pattern does not already flag.
- Test values are made up. No plan, evidence file, issue text or report quotes a password value, real or made up.
- Python runs through `uv`. No paid call, no call to Jev, no `superclaude install`. `make sync-dev` is allowed so that `make verify-sync` can run.

Start sha: 7c2d8de09744d710429b63d69d1d453b8adecf61
Diff against the start snapshot:
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py b/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
index 57a8bb81a..316fecfb4 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
@@ -35,9 +35,12 @@ _COMPILED = {name: re.compile(rx) for name, rx in PATTERNS.items()}
 # The added check of the assignment kind (issue 1741). The pattern above is unchanged,
 # so nothing it flags is lost; this reads the values that pattern cuts short.
 _NAMED = re.compile(
-    r"(?i)\b(?:password|passwd|passphrase|secret|token|api[_-]?key|apikey)"
+    r"(?i)(?<![^\W_])(?:password|passwd|passphrase|secret|token|api[_-]?key|apikey)"
+    r"([\"']?)"
 )
 _JOINER = re.compile(r"(?i)\s*[:=]\s*|\s+is\s+")
+# A quoted or underscore-joined name takes only a colon or equals sign, on its own line.
+_SAME_LINE = re.compile(r"[ \t]*[:=][ \t]*")
 _QUOTED = re.compile(r""""((?:\\.|[^"\\\n])*)"|'((?:\\.|[^'\\\n])*)'|`([^`\n]*)`""")
 _UNQUOTED = re.compile(r"<[^>\n]*>\S*|\S*")
 # An escaped quote, a possessive 's, or a mark with an optional string prefix or shell
@@ -61,19 +64,25 @@ def _is_name(part: str) -> bool:
     return _NAME.fullmatch(_DIGIT_WORDS.sub("x", part)) is not None
 
 
-def _is_open(mark: str, before: str) -> bool:
-    """Whether a span quoted by ``mark`` is still open at the end of ``before``."""
-    is_open = False
-    for found in _MARK.finditer(before):
-        if found[2] != mark:
+def _read_marks(is_open: dict[str, bool], text: str, start: int, end: int) -> None:
+    """Carry ``is_open``, the quote marks open on the line, from ``start`` to ``end``.
+
+    Each stretch is read once, so a long line with many names stays quick."""
+    newline = text.rfind("\n", start, end)
+    if newline >= 0:
+        is_open.clear()
+        start = newline + 1
+    for found in _MARK.finditer(text, start, end):
+        mark = found[2]
+        if mark is None:
             continue
         at = found.start(2)
-        prev, after = before[at - 1 : at], before[at + 1 : at + 2]
-        if is_open:  # the apostrophe of "don't" does not close a span
-            is_open = mark == "'" and prev.isalnum() and after.isalnum()
+        prev = text[max(at - 1, 0) : at]
+        after = text[at + 1 : min(at + 2, end)]
+        if is_open.get(mark):  # the apostrophe of "don't" does not close a span
+            is_open[mark] = mark == "'" and prev.isalnum() and after.isalnum()
         else:
-            is_open = mark == "`" or bool(found[1]) or not _ENDS_WORD.match(prev)
-    return is_open
+            is_open[mark] = mark == "`" or bool(found[1]) or not _ENDS_WORD.match(prev)
 
 
 def _is_secret_value(value: str, joiner: str) -> bool:
@@ -98,21 +107,32 @@ def _is_secret_value(value: str, joiner: str) -> bool:
 
 
 def _added_assignment(text: str) -> bool:
+    is_open: dict[str, bool] = {}
+    read = 0
     for named in _NAMED.finditer(text):
-        joiner = _JOINER.match(text, named.end())
+        # named[1] is the quote that closes a quoted name, as in JSON.
+        before = text[max(named.start() - 1, 0) : named.start()]
+        new_shape = bool(named[1]) or before == "_"
+        joiner = (_SAME_LINE if new_shape else _JOINER).match(text, named.end())
         if joiner is None:
             continue
+        # Read to the end of the name, so a quoted key's own two quotes cancel out.
+        _read_marks(is_open, text, read, named.end())
+        read = named.end()
         start = joiner.end()
         mark = text[start : start + 1]
-        if mark in ('"', "'", "`") and not text[start + 1 : start + 2].isalnum():
-            line = text.rfind("\n", 0, named.start()) + 1
-            if _is_open(mark, text[line : named.start()]):
-                continue  # it closes a span opened before the name: "`token=`"
+        if is_open.get(mark) and not text[start + 1 : start + 2].isalnum():
+            continue  # it closes a span opened before the name: "`token=`"
         quoted = _QUOTED.match(text, start)
         if quoted:
             value = quoted[quoted.lastindex]
         else:
-            value = _UNQUOTED.match(text, start)[0].rstrip(",;")
+            token = _UNQUOTED.match(text, start)[0]
+            value = token.rstrip(",;")
+            # After a new name shape, "user_id, name" is the start of a list.
+            if new_shape and value != token:
+                if _is_name(value.rstrip(_TRAILING).lstrip("([{\"'`")):
+                    continue
         if _is_secret_value(value, joiner[0]):
             return True
     return False
diff --git a/tests/skills/test_issue_post_guards.py b/tests/skills/test_issue_post_guards.py
index be09eb951..62e030ff8 100644
--- a/tests/skills/test_issue_post_guards.py
+++ b/tests/skills/test_issue_post_guards.py
@@ -9,6 +9,7 @@ behaves.
 
 import importlib.util
 import json
+import time
 from pathlib import Path
 
 import pytest
@@ -458,6 +459,90 @@ def test_lists_and_ordinary_text_stay_quiet(text):
     assert scan.kinds_found(text) == []
 
 
+# A name in quotes, as in JSON, or joined to a prefix by an underscore.
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        pytest.param('{"password": "Zq9xwvu"}', id="json-double"),
+        pytest.param("{'token': 'Zq9xwvu'}", id="dict-single"),
+        pytest.param('{"password": ",ab9x"}', id="json-early-comma"),
+        pytest.param("DB_PASSWORD=Zq9xwvu", id="underscore-upper"),
+        pytest.param("my_token: Zq9xwvu", id="underscore-lower"),
+        pytest.param("DB_PASSWORD=Zq9xwvu run", id="underscore-then-a-word"),
+        pytest.param('{"token": null, "password": "Zq9xwvu"}', id="exempt-then-real"),
+        pytest.param('{"db_password": ",ab9x"}', id="prefixed-key-early-comma"),
+        pytest.param("{'client_secret': ' ab9x'}", id="prefixed-key-early-space"),
+        pytest.param('{"db-password": ";ab9x"}', id="hyphen-prefixed-key"),
+    ],
+)
+def test_quoted_and_underscore_joined_names_are_caught(text):
+    assert scan.kinds_found(text) == ["assignment"]
+
+
+# No value has a length limit: a cut value can read as a list of names, or lose its quote.
+_LONG = "ab," + "x" * 600 + "9"
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        pytest.param("db_token: " + _LONG, id="long-unquoted"),
+        pytest.param("db_token=$(x_token=" + _LONG, id="long-after-a-command"),
+        pytest.param('db_password: "a ' + "x" * 600 + '"', id="long-quoted"),
+    ],
+)
+def test_a_long_value_is_read_in_full(text):
+    assert scan.kinds_found(text) == ["assignment"]
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        pytest.param('the "token" is required', id="quoted-name-is"),
+        pytest.param("the access_token is expired", id="underscore-name-is"),
+        pytest.param(
+            "Set the deploy_token:\nThen run the job.", id="heading-then-sentence"
+        ),
+        pytest.param("deploy_token:\n  name: ci", id="nested-block"),
+        pytest.param("access_token: user_id, name, email", id="spaced-list"),
+        pytest.param('"token": ["id", "name"]', id="quoted-names-in-brackets"),
+        pytest.param('my_token: "id, name and email"', id="quoted-list-with-and"),
+        pytest.param("f(access_token=token, x=1)", id="keyword-argument"),
+        pytest.param('"token": null', id="null"),
+        pytest.param('"token": none', id="none"),
+        pytest.param('"token": true}', id="true"),
+        pytest.param('"token": false}', id="false"),
+        pytest.param('"token": "string"', id="string"),
+        pytest.param("next_token = None", id="underscore-none"),
+        pytest.param("API_TOKEN=$(cat ~/.key_file)", id="command"),
+        pytest.param("DB_TOKEN=${DB_TOKEN}", id="braced-variable"),
+        pytest.param("my_token: ${{secrets.X}}", id="actions-reference"),
+        pytest.param("DB_SECRET=$DB_SECRET", id="upper-variable"),
+        pytest.param('"token": "<your-token>"', id="quoted-placeholder"),
+        pytest.param("API_TOKEN=<your token>", id="bare-placeholder"),
+        pytest.param("`API_TOKEN=$(cat key)`", id="command-in-code-span"),
+        pytest.param("`DB_TOKEN=${DB_TOKEN}`", id="braced-in-code-span"),
+        pytest.param("`DB_SECRET=$DB_SECRET`", id="variable-in-code-span"),
+        pytest.param("`API_TOKEN=<your-token>`", id="placeholder-in-code-span"),
+        pytest.param("`token`: required", id="backticked-name"),
+        pytest.param("max_tokens: 4096", id="plural-name"),
+        pytest.param("max_token: 128,000", id="underscore-grouped-number"),
+    ],
+)
+def test_the_new_name_shapes_stay_quiet_on_ordinary_text(text):
+    assert scan.kinds_found(text) == []
+
+
+def test_a_long_line_of_empty_values_is_read_quickly():
+    """The open-quote walk reads each line once, not once per name on it."""
+    text = ("tok" + 'en="" ') * 8000
+    start = time.monotonic()
+    assert scan.kinds_found(text) == []
+    assert time.monotonic() - start < 10
+
+
 # --- the dependency section and repeated rulings -------------------------------------
 
 

New file .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/t2-red.log:
     1	tests before Task 2, on the scanner as Task 1 left it: counts and test ids only
     2	FAILED tests/skills/test_issue_post_guards.py::test_quoted_and_underscore_joined_names_are_caught[json-double]
     3	FAILED tests/skills/test_issue_post_guards.py::test_quoted_and_underscore_joined_names_are_caught[dict-single]
     4	FAILED tests/skills/test_issue_post_guards.py::test_quoted_and_underscore_joined_names_are_caught[json-early-comma]
     5	FAILED tests/skills/test_issue_post_guards.py::test_quoted_and_underscore_joined_names_are_caught[underscore-upper]
     6	FAILED tests/skills/test_issue_post_guards.py::test_quoted_and_underscore_joined_names_are_caught[underscore-lower]
     7	FAILED tests/skills/test_issue_post_guards.py::test_quoted_and_underscore_joined_names_are_caught[underscore-then-a-word]
     8	FAILED tests/skills/test_issue_post_guards.py::test_quoted_and_underscore_joined_names_are_caught[exempt-then-real]
     9	FAILED tests/skills/test_issue_post_guards.py::test_quoted_and_underscore_joined_names_are_caught[prefixed-key-early-comma]
    10	FAILED tests/skills/test_issue_post_guards.py::test_quoted_and_underscore_joined_names_are_caught[prefixed-key-early-space]
    11	FAILED tests/skills/test_issue_post_guards.py::test_quoted_and_underscore_joined_names_are_caught[hyphen-prefixed-key]
    12	FAILED tests/skills/test_issue_post_guards.py::test_a_long_value_is_read_in_full[long-unquoted]
    13	FAILED tests/skills/test_issue_post_guards.py::test_a_long_value_is_read_in_full[long-after-a-command]
    14	FAILED tests/skills/test_issue_post_guards.py::test_a_long_value_is_read_in_full[long-quoted]
    15	FAILED tests/skills/test_issue_post_guards.py::test_a_long_line_of_empty_values_is_read_quickly
    16	14 failed, 153 passed, 1 warning in 99.80s (0:01:39)
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py b/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
index e2531b7ae..316fecfb4 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
@@ -35,15 +35,12 @@ _COMPILED = {name: re.compile(rx) for name, rx in PATTERNS.items()}
 # The added check of the assignment kind (issue 1741). The pattern above is unchanged,
 # so nothing it flags is lost; this reads the values that pattern cuts short.
 _NAMED = re.compile(
-    r"(?i)(?<![A-Za-z0-9])(?:password|passwd|passphrase|secret|token|api[_-]?key|apikey)"
+    r"(?i)(?<![^\W_])(?:password|passwd|passphrase|secret|token|api[_-]?key|apikey)"
     r"([\"']?)"
 )
 _JOINER = re.compile(r"(?i)\s*[:=]\s*|\s+is\s+")
 # A quoted or underscore-joined name takes only a colon or equals sign, on its own line.
 _SAME_LINE = re.compile(r"[ \t]*[:=][ \t]*")
-# How far an unquoted value is read: enough to judge it, and a long run holding many
-# names is not read to its end once per name.
-_UNQUOTED_REACH = 500
 _QUOTED = re.compile(r""""((?:\\.|[^"\\\n])*)"|'((?:\\.|[^'\\\n])*)'|`([^`\n]*)`""")
 _UNQUOTED = re.compile(r"<[^>\n]*>\S*|\S*")
 # An escaped quote, a possessive 's, or a mark with an optional string prefix or shell
@@ -114,7 +111,8 @@ def _added_assignment(text: str) -> bool:
     read = 0
     for named in _NAMED.finditer(text):
         # named[1] is the quote that closes a quoted name, as in JSON.
-        new_shape = bool(named[1]) or text[: named.start()][-1:] == "_"
+        before = text[max(named.start() - 1, 0) : named.start()]
+        new_shape = bool(named[1]) or before == "_"
         joiner = (_SAME_LINE if new_shape else _JOINER).match(text, named.end())
         if joiner is None:
             continue
@@ -129,7 +127,7 @@ def _added_assignment(text: str) -> bool:
         if quoted:
             value = quoted[quoted.lastindex]
         else:
-            token = _UNQUOTED.match(text, start, start + _UNQUOTED_REACH)[0]
+            token = _UNQUOTED.match(text, start)[0]
             value = token.rstrip(",;")
             # After a new name shape, "user_id, name" is the start of a list.
             if new_shape and value != token:
diff --git a/tests/skills/test_issue_post_guards.py b/tests/skills/test_issue_post_guards.py
index 767f53f16..62e030ff8 100644
--- a/tests/skills/test_issue_post_guards.py
+++ b/tests/skills/test_issue_post_guards.py
@@ -481,8 +481,20 @@ def test_quoted_and_underscore_joined_names_are_caught(text):
     assert scan.kinds_found(text) == ["assignment"]
 
 
-def test_a_long_quoted_value_is_read_to_its_closing_mark():
-    assert scan.kinds_found('password: "a ' + "x" * 600 + '"') == ["assignment"]
+# No value has a length limit: a cut value can read as a list of names, or lose its quote.
+_LONG = "ab," + "x" * 600 + "9"
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        pytest.param("db_token: " + _LONG, id="long-unquoted"),
+        pytest.param("db_token=$(x_token=" + _LONG, id="long-after-a-command"),
+        pytest.param('db_password: "a ' + "x" * 600 + '"', id="long-quoted"),
+    ],
+)
+def test_a_long_value_is_read_in_full(text):
+    assert scan.kinds_found(text) == ["assignment"]
 
 
 @pytest.mark.parametrize(
@@ -493,20 +505,20 @@ def test_a_long_quoted_value_is_read_to_its_closing_mark():
         pytest.param(
             "Set the deploy_token:\nThen run the job.", id="heading-then-sentence"
         ),
-        pytest.param('"token": {\n  "id": 1', id="nested-block"),
+        pytest.param("deploy_token:\n  name: ci", id="nested-block"),
         pytest.param("access_token: user_id, name, email", id="spaced-list"),
         pytest.param('"token": ["id", "name"]', id="quoted-names-in-brackets"),
         pytest.param('my_token: "id, name and email"', id="quoted-list-with-and"),
         pytest.param("f(access_token=token, x=1)", id="keyword-argument"),
         pytest.param('"token": null', id="null"),
         pytest.param('"token": none', id="none"),
-        pytest.param('"token": true,', id="true"),
+        pytest.param('"token": true}', id="true"),
         pytest.param('"token": false}', id="false"),
         pytest.param('"token": "string"', id="string"),
         pytest.param("next_token = None", id="underscore-none"),
         pytest.param("API_TOKEN=$(cat ~/.key_file)", id="command"),
         pytest.param("DB_TOKEN=${DB_TOKEN}", id="braced-variable"),
-        pytest.param("my_token: ${{ secrets.X }}", id="actions-reference"),
+        pytest.param("my_token: ${{secrets.X}}", id="actions-reference"),
         pytest.param("DB_SECRET=$DB_SECRET", id="upper-variable"),
         pytest.param('"token": "<your-token>"', id="quoted-placeholder"),
         pytest.param("API_TOKEN=<your token>", id="bare-placeholder"),
@@ -514,7 +526,7 @@ def test_a_long_quoted_value_is_read_to_its_closing_mark():
         pytest.param("`DB_TOKEN=${DB_TOKEN}`", id="braced-in-code-span"),
         pytest.param("`DB_SECRET=$DB_SECRET`", id="variable-in-code-span"),
         pytest.param("`API_TOKEN=<your-token>`", id="placeholder-in-code-span"),
-        pytest.param("`token`: the value", id="backticked-name"),
+        pytest.param("`token`: required", id="backticked-name"),
         pytest.param("max_tokens: 4096", id="plural-name"),
         pytest.param("max_token: 128,000", id="underscore-grouped-number"),
     ],
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B1,B4 ac=T2.AC1 at=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:118 anchor="for a quoted name before a colon" chk=y,n,n,y family=quoted-key-own-quote fix=Read the quote marks up to named.end() after the joiner matches, drop the own-quote special case, add catching tests with prefixed quoted keys. covers="a quoted name's own quotes do not count" first=A1 origin=new: a prefixed quoted key (db_password) leaves its opening quote counted as open, so a value starting with a space or punctuation is skipped.
F1.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:129 anchor="after a double or single quote, the text up to the next same mark on the same line" chk=n,n,n,y family=value-reach fix=Do not cut a quoted value short of its closing mark; add a test with a long quoted value that has an early space. first=A1 origin=new: a quoted value longer than 500 characters with an early space or comma falls back to the unquoted reading and is missed.
F2.1 sev=blocking trigger=B1 ac=T2.AC3 at=tests/skills/test_issue_post_guards.py:496 anchor="a value on a later line, both as a heading followed by a sentence and as a key with a nested block" chk=y,n,n,n family=vacuous-quiet-test fix=Change the nested-block input to an underscore-joined name with nothing after the colon, then an indented child key of four or more characters on the next line. first=A1 origin=late: the nested-block test has its brace on the same line as the name, so it passes without the same-line rule.
F2.2 sev=blocking trigger=B2,B4 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:132 anchor="otherwise the run of non-space characters" chk=n,y,n,y family=value-reach fix=Let the first name in a run of non-space characters read the whole run, and keep the limit only for later names inside a run already read; correct the comment and add a long unquoted test. first=A1 origin=late: an unquoted value is cut at 500 characters, and an early comma then more than 500 letters then a digit reads as a list of names.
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
