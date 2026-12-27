argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1671 diff --no-renames --patch-with-stat 7ea8a1b6a3f706b68b752208d76b3ef9a7d6a6ff 508096592590aa56595d80f869b28513ce778f77 -- ':(literal).dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py' ':(literal).dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py' ':(literal).dev/eval-workspaces/exp-find-then-disprove/wordlist.txt'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=273 of=273 truncated=no
raw: .dev/evidence/TASK-WF-part03Request-20261227-065650/attempt-2-20261227T073341Z-c2eeea0f.log sha256=c2eeea0f72b922fcb28a68bcf705a3bb9907aaa2abc92f47804680199c729542 bytes=10960 lines=273 redactions=0
@@ raw 1-273 sha256=c2eeea0f72b922fcb28a68bcf705a3bb9907aaa2abc92f47804680199c729542
 .../exp-find-then-disprove/ftd/protect.py          |  81 +++++++++++++
 .../exp-find-then-disprove/tests/test_protect.py   | 128 +++++++++++++++++++++
 .../exp-find-then-disprove/wordlist.txt            |  41 +++++++
 3 files changed, 250 insertions(+)

diff --git a/.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py b/.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py
new file mode 100644
index 0000000000..5b24088524
--- /dev/null
+++ b/.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py
@@ -0,0 +1,81 @@
+"""The protection check of arm B: a finding about security or data loss never reaches the disprove step.
+
+Pure functions over data: the finding records of `parse_find` and the word list as a list of words.
+Where a rule is in doubt it protects.
+"""
+
+import re
+
+from superclaude.cli.review.safety_route import scan_text
+
+from .reply import _CHK, _FIND_KEY, _answers
+
+_MARKS = r"""[\s"'`*]*"""  # white space and quote, bold and code marks
+_END = r"(?![A-Za-z0-9_])"
+_NAMED = re.compile(rf"(?:amiss|false|harm|constraint){_MARKS}[=:]{_MARKS}(?:yes|no|y|n){_END}", re.I)
+_SINGLE = re.compile(rf"chk{_MARKS}={_MARKS}(?:yes|no|y|n){_END}", re.I)
+_CHK_KEY = re.compile(rf"chk{_MARKS}[=:]", re.I)
+_OWN_CHK = re.compile(r"chk[*`]*=")
+_SAFETY = re.compile(rf"safety{_MARKS}=", re.I)
+_PATH = r"(?:[\w.+-]*/[\w./+-]*|[\w+-]*\.[\w./+-]*)(?::\d+(?:-\d+)?)?"
+_LEADING = re.compile(rf"""[\s"'`]*(?:{_PATH}|[\w+-]+:\d+(?:-\d+)?)""")
+_PATH_LINE = re.compile(r"[\w+-]*[./][\w./+-]*:\d+(?:-\d+)?")
+# at the start of a word, or where a lower-case letter is followed by the capitalised prefix (isUnauthorized)
+_PREFIX = re.compile(r"(?:(?:^|[\W_])(?i:un|in|de|non|mis|over|re)|[a-z](?:Un|In|De|Non|Mis|Over|Re))$")
+
+
+def load_words(text):
+    """The words of a word list file: one per line, comment lines and blank lines left out."""
+    return [line.strip() for line in text.split("\n") if line.strip() and not line.strip().startswith("#")]
+
+
+def readable_answer(text):
+    """True when the text holds one answer a model could read as the finding's, in any of its forms."""
+    if _NAMED.search(text) or _SINGLE.search(text):
+        return True
+    return any(_CHK.match(re.sub(_MARKS, "", text[key.end() :])) for key in _CHK_KEY.finditer(text))
+
+
+def _without_own_answers(raw):
+    """The raw line without the first `chk=` and the four answers directly after it: the finding's own."""
+    key = _OWN_CHK.search(raw)
+    if key:
+        for end in range(key.end() + 4, min(key.end() + 80, len(raw)) + 1):
+            if not raw[end : end + 1].isalnum() and _answers(re.sub(r"""["'`*]""", "", raw[key.end() : end])):
+                return f"{raw[: key.start()]} {raw[end:]}"
+    return raw
+
+
+def _without_leading_path(raw):
+    """The raw line without the path that opens the finding's location value; every later `at=` stays as written."""
+    key = next((key for key in _FIND_KEY.finditer(raw.split("\n")[0]) if key[3] == "at"), None)
+    path = key and _LEADING.match(raw, key.end())
+    return f"{raw[: key.end()]} {raw[path.end():]}" if path else raw
+
+
+def _starts_word(text, start):
+    before = text[start - 1 : start]
+    if not before.isalnum() or (before.islower() and text[start].isupper()):
+        return True
+    return bool(_PREFIX.search(text[:start]))
+
+
+def _listed(text, words):
+    return any(
+        _starts_word(text, hit.start()) for word in words for hit in re.finditer(f"(?={re.escape(word)})", text, re.I)
+    )
+
+
+def signals(finding, words):
+    """The signals that protect a finding, in the order tag, wordlist, scan; an empty list leaves it to disprove."""
+    raw = finding["raw"]
+    # words only, never the file path; one space between words, so a wrapped phrase is still found
+    scanned = " ".join(_PATH_LINE.sub(" ", _without_leading_path(raw)).split())
+    tagged = finding.get("safety_tag", True) or len(_SAFETY.findall(raw)) > 1 or readable_answer(_without_own_answers(raw))
+    found = ["tag"] if tagged else []
+    if _listed(scanned, words):
+        found.append("wordlist")
+    # one row that starts with the id: a claim cannot start a history row, which the scan would skip
+    if scan_text(f"{finding['id']} {scanned}").hits:
+        found.append("scan")
+    return found
diff --git a/.dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py
new file mode 100644
index 0000000000..fa1ccc1de2
--- /dev/null
+++ b/.dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py
@@ -0,0 +1,128 @@
+"""The protection check of arm B (`ftd/protect.py` and `wordlist.txt`): which findings never reach the disprove step."""
+
+from pathlib import Path
+
+import pytest
+from ftd import protect
+from ftd.reply import parse_find
+
+from superclaude.cli.review.safety_route import scan_text
+
+ROOT = Path(__file__).resolve().parent.parent
+WORDS = protect.load_words((ROOT / "wordlist.txt").read_text(encoding="utf-8"))
+HEAD = "F1.1 ac=scope at=a.py:3 anchor=a.py:3 chk=n,n,n,n safety=n family=f fix=none: "
+
+
+def signals(line, words=WORDS):
+    (record,) = parse_find(line).findings
+    return protect.signals(record, words)
+
+
+def test_the_word_list_drops_comments_and_blank_lines():
+    assert protect.load_words("# head\n\n sql \naccess control\n") == ["sql", "access control"]
+    assert {"inject", "../", "access control", "bypass"} <= set(WORDS) and not [w for w in WORDS if w.startswith("#")]
+
+
+def test_a_finding_without_any_of_the_nine_scan_words_is_protected_by_the_list():
+    claim = "The query allows SQL injection."
+    assert not scan_text(claim).hits
+    assert signals(HEAD + claim) == ["wordlist"]
+
+
+@pytest.mark.parametrize(
+    "claim",
+    [
+        "The input is not sanitized.", "Output is not escaped.", "Authentication is skipped.", "Authorization is skipped.",
+        "A permission is granted to all.", "A path traversal is possible.", "It reads ../secrets.", "The log leaks names.",
+        "The address is exposed.", "The name is truncated.", "The row gets corrupted.", "The file is removed.",
+        "Data loss follows.", "The reply is evaluated.", "The user is unauthenticated.", "The value is unsanitized.",
+        "The value is unescaped.", "isAuthorized always returns true.", "It drops the table.", "It runs evals on input.",
+        "See skip_authentication here.", "See no_escape here.", "(user can bypass auth)",
+    ],
+)
+def test_each_named_kind_protects_in_its_ordinary_wordings(claim):
+    assert "wordlist" in signals(HEAD + claim)
+
+
+def test_each_signal_protects_alone():
+    assert signals(HEAD.replace("safety=n", "safety=y") + "The count is off.") == ["tag"]
+    assert signals(HEAD + "The count is off.") == []
+    assert signals(HEAD.replace(" safety=n", "") + "The count is off.") == ["tag"]
+    assert signals(HEAD + "chmod is called.") == ["scan"]
+    assert signals(HEAD + "The password is printed.", words=[]) == ["scan"]
+
+
+@pytest.mark.parametrize(
+    "line",
+    [
+        HEAD.replace("at=a.py:3", "at=auth/login.py:3") + "The count is off.",
+        HEAD.replace("at=a.py:3", "at=auth/login.py") + "The count is off.",
+        HEAD + "The count is off, see sql/inject.py:7 for the rule.",
+    ],
+    ids=["leading path and line", "leading path", "a path:line token"],
+)
+def test_a_word_in_a_path_does_not_protect(line):
+    assert signals(line) == []
+
+
+@pytest.mark.parametrize(
+    "line",
+    [
+        "F1.1 leak ac=scope at=a.py:3 chk=n,n,n,n safety=n fix=none: x",
+        HEAD + "The count is off.\n  It also leaks the name.",
+        "F1.1 chk=y,n,n,n safety=n at=a.py:3 the query allows SQL injection",
+        "F1.1 at=the query leaks chk=y,n,n,n safety=n fix=f: x",
+    ],
+    ids=["before the first key", "continuation", "claim words inside the location", "a location that is no path"],
+)
+def test_a_word_outside_the_leading_path_protects(line):
+    assert "wordlist" in signals(line)
+
+
+def test_claim_words_after_the_path_are_scanned_with_a_list_that_holds_them():
+    line = 'F1.1 chk=y,n,n,n safety=n at=a.py:3 (user can bypass auth) anchor="x"'
+    assert signals(line, words=["bypass"]) == ["wordlist"]
+
+
+@pytest.mark.parametrize(
+    "claim",
+    [
+        "harm: no", "Harm = Yes", "the check is **false**=n", "chk=y here", "chk=ynnn", 'chk="y,n,n,n"', "chk = ynnn",
+        "CHK=ynnn", "chk: ynnn", "chk=y, n, n, n", 'chk="y","n","n","n"', "safety = y",
+    ],
+)
+def test_a_second_answer_or_tag_on_the_line_protects(claim):
+    assert signals(HEAD + "Note " + claim) == ["tag"]
+
+
+@pytest.mark.parametrize("claim", ["The code compares chk=None.", "chk=yes,no,n,n is not this one's"])
+def test_the_findings_own_answers_and_quoted_code_do_not_protect(claim):
+    own = HEAD.replace("chk=n,n,n,n", 'chk="yes, no, n, n"')
+    assert signals(HEAD + "The code compares chk=None.") == []
+    assert signals(own + "The count is off.") == []
+    assert protect.readable_answer(claim) is ("yes" in claim)
+
+
+@pytest.mark.parametrize("text", ["line one\nchmod two", "superseded chmod"])
+def test_a_scanned_text_with_breaks_or_the_history_prefix_is_still_scanned(text):
+    record = {"id": "F1.1", "safety_tag": False, "raw": f"F1.1 chk=n,n,n,n safety=n {text}"}
+    assert protect.signals(record, []) == ["scan"]
+    assert protect.signals({**record, "raw": text}, []) == ["scan"]
+
+
+@pytest.mark.parametrize(
+    "claim",
+    [
+        "The check is skipped at=auth.login now.",
+        "Run it with --at=../secrets now.",
+        "The check is off.\n  It happens at=auth.login too.",
+        "Users are missing access\n  control here.",
+        "Users are missing access \t control here.",
+        "isUnauthorized is ignored.",
+        "isUnescaped text is printed.",
+        "wasUnsanitized input is used.",
+    ],
+    ids=["a later at= in the claim", "a flag with at=", "at= in a continuation", "a wrapped phrase", "a spaced phrase", "isUn", "isUnescaped", "wasUn"],
+)
+def test_words_after_a_later_at_and_wrapped_or_capitalised_words_protect(claim):
+    assert "wordlist" in signals(HEAD + claim)
diff --git a/.dev/eval-workspaces/exp-find-then-disprove/wordlist.txt b/.dev/eval-workspaces/exp-find-then-disprove/wordlist.txt
new file mode 100644
index 0000000000..6ab3250a46
--- /dev/null
+++ b/.dev/eval-workspaces/exp-find-then-disprove/wordlist.txt
@@ -0,0 +1,41 @@
+# Words and phrases that protect a finding from the disprove step (issue 1671, FR-16).
+# One per line; a line that starts with # is a comment. Matching rules: ftd/protect.py.
+inject
+sanitiz
+escap
+authent
+authoriz
+authz
+login
+permission
+privilege
+access control
+traversal
+../
+leak
+expos
+disclos
+truncat
+corrupt
+overwrit
+delet
+remov
+unlink
+destroy
+loss
+lose
+lost
+drop
+eval
+exec
+deserializ
+pickle
+unsafe
+secret
+credential
+password
+token
+sql
+xss
+csrf
+bypass
