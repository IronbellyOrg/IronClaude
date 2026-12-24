440da107e3abb568b0efc062f5ed24e1bdd22ea9
Review one task for spec compliance.

Task brief: ## Task 4: Keep an unfinished login token whole across read pieces

In `src/superclaude/cli/evidence/secrets.py`, a line longer than 1 MiB is read in pieces, and `_cut_run` cuts a run longer than `_WINDOW` (64 KiB) even when a JWT in it has not yet matched because its later parts are in the next piece. Both halves are then written out. Fix it at that cut.

A JWT has three dot-separated parts, and its payload part usually starts with `eyJ` just as its header part does. So the candidate is the **earliest** `eyJ` anywhere in the last three dot-separated parts of the trailing run of token characters and dots that no `jwt` match already covers. Only a `jwt` match counts as covering it: a match of another pattern that runs into the candidate does not, and the cut then goes before the start of that match, so neither is split. When such a candidate starts before the cut, cut before it and carry it to the next piece.

Memory stays bounded: a carried candidate longer than a fixed cap (4 MiB) is redacted as a `jwt` at once, counted once, and the rest of its characters and dots are dropped. That can also redact a long run of token characters that only happens to hold `eyJ`; say so in the code comment. Replace the `shortcut:` comment that records the old limit. The token patterns themselves do not change (`scripts/worktree_cleanup.py` keeps a copy of them that a test compares).

`sanitize` is the only caller of `_pieces`; `redact`, `spool.Capture.sanitize` and every `_say` line of `cli.py` reach it through `sanitize`.

Acceptance criteria:
- T4.AC1: A test in `tests/evidence/test_redaction.py` puts a made-up 70,000-character token, whose payload also starts with `eyJ`, across the 1 MiB piece edge of a line of about 1,052,642 characters and finds no part of it in the output, with one redaction counted.
- T4.AC2: Tests with small `_CHUNK`, `_WINDOW` and cap values use tokens whose header and payload both start with `eyJ` and cover: a cut in the header; a cut after the payload's `eyJ` and before the second dot; a token longer than the cap (no part written, one redaction); `sk-` plus 20 characters running into such a token (no part of either written, QA3); and a long run holding `eyJ` with no dots, below the cap (written unchanged).
- T4.AC3: The new token tests, except the no-dots one, fail on the unchanged `secrets.py` by a leaked part or a wrong count (QA2).
- T4.AC4: `tests/evidence/test_redaction.py`, `tests/evidence/test_spool.py` and `tests/evidence/test_capture.py` pass.
- T4.AC5: Start state: none, reads no runtime id at start: src/superclaude/cli/evidence/cli.py:243
Global constraints: ## Constraints

- Only the three checklist items of issue 1701. The comment's worktree suggestion is a separate issue: `scripts/worktree_cleanup.py` is not touched.
- The header rule follows the coordinator direction in the Source (Decide's recommendation, not an owner decision): it applies only in package `artifacts` folders and `.dev/implement/`, and skips planning documents and code fences.
- A file under `plugins/superclaude/` that copies a changed `src/superclaude/` file stays byte-identical to it.
- Tests use made-up tokens only, never a real secret.
- Never run `superclaude install` and never copy files into `~/.claude`. The installed copy of the commit rules is loaded first, so try the new rule by loading the module from this checkout.
- While building, run only the affected test files. The full suite runs once, right before the commit.
Start sha: 440da107e3abb568b0efc062f5ed24e1bdd22ea9
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/evidence/secrets.py b/src/superclaude/cli/evidence/secrets.py
index 9ce70d901..0234d947a 100644
--- a/src/superclaude/cli/evidence/secrets.py
+++ b/src/superclaude/cli/evidence/secrets.py
@@ -66,10 +66,15 @@ _RUN_BYTES = b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_-"
 _TOKEN_BYTES = _RUN_BYTES + b". " + b"\\[;?()\x1b"
 # The longest lead a pattern looks back over (``\U`` and eight hex digits).
 _LEAD = 10
-# The longest run held back to the next chunk; longer than any real token.
-# shortcut: a JWT longer than this in all, on a very long line, can be cut before it
-# has matched and be written out; raise it if one that size ever occurs.
+# The longest run held back to the next chunk; longer than any real token but a JWT,
+# which is held whole up to ``_JWT_CAP`` while it has not matched yet (``_open_jwt``).
 _WINDOW = 1 << 16
+# A JWT still unfinished past this is redacted at once, to bound the memory. That can
+# also redact a long run of token characters that only happens to hold ``eyJ``.
+_JWT_CAP = 1 << 22
+_JWT = dict(TOKEN_PATTERNS)["jwt"]
+# Built here so that no line of this file looks like a token; ``_JWT`` matches it.
+_JWT_STAND_IN = b"eyJ" + b".".join([b"0" * 10] * 3)
 
 
 @dataclass(frozen=True)
@@ -82,11 +87,29 @@ class Sanitized:
     redactions: int | None
 
 
+def _open_jwt(data: bytes) -> int | None:
+    """Where a JWT that has not matched yet may start, in the run that ends ``data``.
+
+    A JWT has three dot-separated parts and its payload mostly starts ``eyJ`` like its
+    header, so this is the earliest ``eyJ`` of the last three parts outside a match.
+    """
+    run = len(data.rstrip(_RUN_BYTES + b"."))
+    parts = data[run:].rsplit(b".", 3)[-3:]
+    at = data.find(b"eyJ", len(data) - len(b".".join(parts)))
+    for match in _JWT.finditer(data, run):
+        if at < match.start():
+            break
+        if at < match.end():
+            at = data.find(b"eyJ", match.end())
+    return None if at < 0 else at
+
+
 def _cut_run(data: bytes) -> tuple[int, bool]:
     """Where to cut a run too long to hold, and whether a token may go on past it.
 
     The cut leaves ``_WINDOW`` bytes, moved past any token or key end marker it would
-    split, and up to a token whose escape it would split.
+    split, and up to a token whose escape it would split. It then moves back to the
+    start of a JWT that has not matched yet, and of any match that runs into it.
     """
     cut, unfinished = len(data) - _WINDOW, False
     spans = sorted(
@@ -101,23 +124,34 @@ def _cut_run(data: bytes) -> tuple[int, bool]:
         elif start < cut < end:
             cut, unfinished = end, is_token and end == len(data)
         reach = max(reach, end)
+    jwt = _open_jwt(data)
+    if jwt is not None and jwt < cut:
+        cut, unfinished = jwt, False
+        for start, end, _ in reversed(spans):
+            if start < cut < end:
+                cut = start
     return cut, unfinished
 
 
 def _pieces(source: BinaryIO):
     """Lines of ``source``; a long line's pieces split no token under ``_WINDOW``."""
-    carry, in_token = b"", False
+    carry, skip = b"", b""  # ``skip``: the bytes a redacted token may go on with
     while chunk := source.readline(_CHUNK):
         full = len(chunk) == _CHUNK and not chunk.endswith(b"\n")
-        if in_token:  # the rest of a token that is already redacted
-            chunk = chunk.lstrip(_RUN_BYTES)
-            in_token = full and not chunk
+        if skip:  # the rest of a token that is already redacted
+            chunk = chunk.lstrip(skip)
+            if chunk or not full:
+                skip = b""
         data, carry = carry + chunk, b""
         if full:
             cut = len(data.rstrip(_TOKEN_BYTES))
             if len(data) - cut > _WINDOW:
-                cut, in_token = _cut_run(data)
+                cut, unfinished = _cut_run(data)
+                skip = _RUN_BYTES if unfinished else b""
             data, carry = data[:cut], data[cut:]
+            if len(carry) > _JWT_CAP and _open_jwt(carry) is not None:
+                # Drop it all, with any match that runs into it, and mark it once.
+                data, carry, skip = data + _JWT_STAND_IN, b"", _RUN_BYTES + b"."
         if data:
             yield data
     if carry:
diff --git a/tests/evidence/test_redaction.py b/tests/evidence/test_redaction.py
index 30d314828..1f88d1b1f 100644
--- a/tests/evidence/test_redaction.py
+++ b/tests/evidence/test_redaction.py
@@ -287,6 +287,65 @@ def test_a_token_after_a_colour_code_with_no_digit_is_removed(escape):
     assert token not in secrets.redact(f"x{escape}{token}")
 
 
+def _web_token(header: int, payload: int, signature: int = 20) -> str:
+    """A token of that many characters in each part; header and payload start alike."""
+    lead = "ey" + "J"
+    return ".".join(
+        (lead + "a" * (header - 3), lead + "b" * (payload - 3), "c" * signature)
+    )
+
+
+def test_a_very_large_web_token_across_a_read_edge_is_removed():
+    token = _web_token(100, 69_800, 98)
+    head = "," * ((1 << 20) - 66_000)  # the first read ends inside the payload
+    tail = " " + "," * 65
+    assert (len(token), len(head + token + tail)) == (70_000, 1_052_642)
+    text, facts = _clean(head + token + tail)
+    assert text == head + "[redacted:jwt]" + tail
+    assert facts.redactions == 1
+
+
+def _small_reads(monkeypatch, cap: int = 1 << 12) -> None:
+    monkeypatch.setattr(secrets, "_CHUNK", 64)
+    monkeypatch.setattr(secrets, "_WINDOW", 64)
+    monkeypatch.setattr(secrets, "_JWT_CAP", cap, raising=False)
+
+
+@pytest.mark.parametrize(
+    "header, payload",
+    [(200, 40), (20, 200)],
+    ids=["cut-in-the-header", "cut-after-the-payload-eyj"],
+)
+def test_an_unfinished_web_token_is_carried_whole(monkeypatch, header, payload):
+    _small_reads(monkeypatch)
+    token = _web_token(header, payload)
+    for pad in range(1, 140):
+        head, tail = "," * pad, " done\nnext\n"
+        text, facts = _clean(head + token + tail)
+        assert text == head + "[redacted:jwt]" + tail, pad
+        assert facts.redactions == 1
+
+
+@pytest.mark.parametrize("before", ["", "sk" + "-" + "d" * 20], ids=["alone", "sk-key"])
+def test_a_web_token_longer_than_the_cap_is_removed_unseen(monkeypatch, before):
+    _small_reads(monkeypatch, cap=256)
+    token = before + _web_token(30, 2000)
+    for pad in range(1, 140):
+        head, tail = "," * pad, " done\nnext\n"
+        text, facts = _clean(head + token + tail)
+        assert text == head + "[redacted:jwt]" + tail, pad
+        assert facts.redactions == 1
+
+
+def test_a_long_run_that_only_holds_the_token_lead_is_kept(monkeypatch):
+    _small_reads(monkeypatch)
+    for pad in range(1, 140):
+        line = "," * pad + "ey" + "J" + "a" * 1000 + " done\n"
+        text, facts = _clean(line)
+        assert text == line, pad
+        assert facts.redactions == 0
+
+
 def test_a_cut_never_moves_into_a_secret_to_start_at_a_shorter_one():
     # A web token that starts just after the cut, with a chat-token shape inside it.
     jwt = ".".join(
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t4-tests-before.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t4-tests-before.md
new file mode 100644
index 000000000..363a4dd0b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t4-tests-before.md
@@ -0,0 +1,52 @@
+argv: uv run pytest tests/evidence/test_redaction.py -q -p no:cacheprovider --tb=line -k 'web_token or token_lead'
+exit code: 1
+result: fail
+complete: yes
+summary: kind=pytest kept=44 of=51 truncated=no
+raw: .dev/evidence/TASK-WF-issueSummary-20261224-193011/t4-tests-before-20261224T200609Z-c85e7ab3.log sha256=c85e7ab3b3910ab24e41b9b86c7278ab55113d3f3844891b0bb18331ab211dd4 bytes=4634 lines=51 redactions=unknown
+@@ raw 2-38 sha256=1e1da581df26affdd7fb29369d9c6bcba4e0fc8ffe81a5678ce524183307290e
+=================================== FAILURES ===================================
+E   AssertionError: assert ',,,,,,,,,,,,...,,,,,,,,,,,,,' == ',,,,,,,,,,,,...,,,,,,,,,,,,,'
+      
+      Skipping 982566 identical leading characters in diff, use -v to show
+      - ,,,,,,,,,,[redacted:jwt] ,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,
+      + ,,,,,,,,,,eyJaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.eyJbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb...
+      
+      ...Full output truncated, use '-vv' to show
+/home/coder/workspaces/worktrees/IronClaude/issue-1701/tests/evidence/test_redaction.py:304: AssertionError: assert ',,,,,,,,,,,,...,,,,,,,,,,,,,' == ',,,,,,,,,,,,...,,,,,,,,,,,,,'
+E   AssertionError: 1
+    assert ',eyJaaaaaaaa... done\nnext\n' == ',[redacted:jwt] done\nnext\n'
+      
+      - ,[redacted:jwt] done
+      + ,[redacted:jwt] done
+        next
+/home/coder/workspaces/worktrees/IronClaude/issue-1701/tests/evidence/test_redaction.py:325: AssertionError: 1
+E   AssertionError: 1
+    assert ',eyJaaaaaaaa... done\nnext\n' == ',[redacted:jwt] done\nnext\n'
+      
+      - ,[redacted:jwt] done
+      + ,[redacted:jwt] done
+        next
+/home/coder/workspaces/worktrees/IronClaude/issue-1701/tests/evidence/test_redaction.py:325: AssertionError: 1
+E   AssertionError: 1
+    assert ',eyJaaaaaaaa... done\nnext\n' == ',[redacted:jwt] done\nnext\n'
+      
+      + ,eyJaaaaaaaaaaaaaaaaaaaaaaaaaaa.eyJbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb...
+      
+      ...Full output truncated, use '-vv' to show
+/home/coder/workspaces/worktrees/IronClaude/issue-1701/tests/evidence/test_redaction.py:336: AssertionError: 1
+E   AssertionError: 1
+    assert ',[redacted:s... done\nnext\n' == ',[redacted:jwt] done\nnext\n'
+      
+      + ,[redacted:sk-key].eyJbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb...
+      
+      ...Full output truncated, use '-vv' to show
+/home/coder/workspaces/worktrees/IronClaude/issue-1701/tests/evidence/test_redaction.py:336: AssertionError: 1
+@@ raw 45-51 sha256=ffe373484ec098fb5816aeaaf2cea598ad3c19d36e35181ef5bf1cc302eabeb2
+=========================== short test summary info ============================
+FAILED tests/evidence/test_redaction.py::test_a_very_large_web_token_across_a_read_edge_is_removed
+FAILED tests/evidence/test_redaction.py::test_an_unfinished_web_token_is_carried_whole[cut-in-the-header]
+FAILED tests/evidence/test_redaction.py::test_an_unfinished_web_token_is_carried_whole[cut-after-the-payload-eyj]
+FAILED tests/evidence/test_redaction.py::test_a_web_token_longer_than_the_cap_is_removed_unseen[alone]
+FAILED tests/evidence/test_redaction.py::test_a_web_token_longer_than_the_cap_is_removed_unseen[sk-key]
+5 failed, 1 passed, 166 deselected, 1 warning in 0.22s
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t4-tests.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t4-tests.md
new file mode 100644
index 000000000..e566b3372
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193011/artifacts/t4-tests.md
@@ -0,0 +1,8 @@
+argv: uv run pytest tests/evidence/test_redaction.py tests/evidence/test_spool.py tests/evidence/test_capture.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=11 truncated=no
+raw: .dev/evidence/TASK-WF-issueSummary-20261224-193011/t4-tests-20261224T200657Z-8a410d61.log sha256=8a410d61d1dc0bbff1490ea1c2c7a71dece12aab2403710d2b2da7a2c96f06bf bytes=933 lines=11 redactions=0
+@@ raw 11-11 sha256=77332e4b17a0b17741a8d5d62597dd80cc6d3b6c7a197715b7e160e0b09fd4d7
+256 passed, 1 warning in 6.87s

Codegraph context
index_state: fresh
checked_at: 2026-12-24T19:34:51Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1701
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1701
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols whose file is not in the diff:
- sanitize (src/superclaude/cli/evidence/secrets.py) is the only caller of _pieces; redact, spool.Capture.sanitize and the _say lines of cli.py reach the change through sanitize
- tests/evidence/test_redaction.py calls _cut_run, whose signature is unchanged
- scripts/worktree_cleanup.py keeps a copy of the token patterns, which are unchanged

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
