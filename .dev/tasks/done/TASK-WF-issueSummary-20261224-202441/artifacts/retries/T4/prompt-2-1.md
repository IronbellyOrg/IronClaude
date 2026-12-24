db5abc35bb9030708ed587d444e326ee020d4a66
Review one task for spec compliance.

Task brief: the task below from .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/TASK-WF-issueSummary-20261224-202441.md. Its acceptance criteria are the bullets, ids T4.AC1 onward in order.
## Task 4: Describe the new coverage and its limits in the scanner

Depends on: Task 3

Update the module docstring of `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` so that a reader learns what the added check covers and what it gets wrong in each direction.

Missed: a value made only of names and commas; an unquoted value beyond its first space; a name followed by a suffix; after a quoted or underscore-joined name, the word "is", a value on a later line and a letters-only value followed by a comma; a spaced value after "is"; a value starting with `$(` or `${`.

Refused although harmless: code, calls, objects and masked values assigned to a listed name; a quoted phrase after a colon or equals sign; an explanation after a quoted or underscore-joined name and a colon; a list holding a digit-bearing name outside the short list, typed names or plain numbers.

Covers: REQ-1741005

Acceptance criteria:
- The docstring states both sets of limits above, each true of the finished code, and still says the patterns are a safety net and not a proof.
- `uv run pytest tests/skills/test_issue_post_guards.py`, `make lint` and `make verify-sync` (after `make sync-dev`) pass.
Global constraints:

- Only two repository files change: `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` and `tests/skills/test_issue_post_guards.py`. Evidence files go under `./artifacts/`.
- The scope is the source summary plus the coordinator's comment quoted in `./source.md`, section "Scope added by the coordinator after this summary".
- The kind names, the two output lines of the command line, its exit codes 0, 1 and 2, and the signature `kinds_found(text) -> list[str]` stay as they are. Matched text is never printed.
- The existing `assignment` entry of `PATTERNS` stays byte for byte, so no text flagged today stops being flagged. All new detection is an added check for the same kind.
- A quiet test uses a text the existing pattern does not already flag.
- Test values are made up. No plan, evidence file, issue text or report quotes a password value, real or made up.
- Python runs through `uv`. No paid call, no call to Jev, no `superclaude install`. `make sync-dev` is allowed so that `make verify-sync` can run.

Start sha: db5abc35bb9030708ed587d444e326ee020d4a66
Diff against the start snapshot:
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py b/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
index 316fecfb4..0ebaef0cb 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
@@ -9,6 +9,32 @@ not be read. The patterns are a safety net for the Secrets rule of refs/create.m
 not a proof that a text holds no secret: they cover well-known token shapes, a
 ``password: value`` style assignment and credentials inside a URL. Standard library
 only.
+
+The assignment kind is one pattern and an added check (issue 1741). The pattern
+reports four or more characters with no space, comma or semicolon after a listed
+name, when no letter, digit or underscore comes just before the name. The added check
+reads what that pattern cuts short or never reaches: a comma or semicolon early in a
+value, a quoted value with a space among its first characters, a quoted name as in
+JSON, and a name joined to a prefix by an underscore.
+
+The added check does not report: a value under four characters, a grouped number such
+as 1,000, or one of the words null, none, true, false and string; a value that has a
+comma or semicolon and is made only of names (it reads as a list); an unquoted value
+past its first space; a name followed by a suffix, or joined to letters or digits
+before it; after a quoted or underscore-joined name, the word "is", a value on a later
+line, and a single unquoted name followed by a comma or semicolon; after "is", a
+quoted value with a space, unless a comma or semicolon comes among its first three
+characters; a value that starts with ``$(`` or ``${``, or is only upper-case ``$NAME``
+variables and ``<placeholders>``; a quoted value that starts with something other than
+a letter or digit while a quotation opened before the name by the same mark is still
+open on its line (an apostrophe right after a word, as in users', opens none).
+
+Reported although harmless: code, calls, objects (JSON without spaces too) and masked
+values assigned to a listed name; a quoted phrase after a colon or equals sign; an
+explanation after a quoted or underscore-joined name and a colon, when its first word
+has four or more characters, is not one of the five words above and has no comma or
+semicolon after it; a list holding a typed name, a plain number or a name with a digit
+(sha1, sha256, sha512, md5, base64, ipv4, ipv6, oauth2 and utf8 excepted).
 """
 
 from __future__ import annotations

New file .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T4/extras-1.log:
     1	uv run pytest tests/skills/test_issue_post_guards.py : 167 passed (exit 0)
     2	make sync-dev : exit 0
     3	make verify-sync : exit 0, All components in sync.
     4	make lint : exit 0, All checks passed!
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py b/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
index 360c855f7..0ebaef0cb 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
@@ -12,24 +12,29 @@ only.
 
 The assignment kind is one pattern and an added check (issue 1741). The pattern
 reports four or more characters with no space, comma or semicolon after a listed
-name that is not joined to other letters. The added check reads what that pattern cuts short or never reaches: a comma or
-semicolon early in a value, a quoted value with a space among its first characters, a
-quoted name as in JSON, and a name joined to a prefix by an underscore.
-
-The added check does not report: a value made only of names and commas or semicolons
-(it reads as a list); an unquoted value past its first space; a name followed by a
-suffix; after a quoted or underscore-joined name, the word "is", a value on a later
-line, and a single name followed by a comma or semicolon; after "is", a quoted value
-with a space, unless a comma or semicolon comes among its first three characters; a
-value that starts with ``$(`` or ``${``, or is only upper-case ``$NAME`` variables and
-``<placeholders>``; a quoted value that starts with something other than a letter or
-digit after an unpaired quote mark of the same kind on its line.
+name, when no letter, digit or underscore comes just before the name. The added check
+reads what that pattern cuts short or never reaches: a comma or semicolon early in a
+value, a quoted value with a space among its first characters, a quoted name as in
+JSON, and a name joined to a prefix by an underscore.
+
+The added check does not report: a value under four characters, a grouped number such
+as 1,000, or one of the words null, none, true, false and string; a value that has a
+comma or semicolon and is made only of names (it reads as a list); an unquoted value
+past its first space; a name followed by a suffix, or joined to letters or digits
+before it; after a quoted or underscore-joined name, the word "is", a value on a later
+line, and a single unquoted name followed by a comma or semicolon; after "is", a
+quoted value with a space, unless a comma or semicolon comes among its first three
+characters; a value that starts with ``$(`` or ``${``, or is only upper-case ``$NAME``
+variables and ``<placeholders>``; a quoted value that starts with something other than
+a letter or digit while a quotation opened before the name by the same mark is still
+open on its line (an apostrophe right after a word, as in users', opens none).
 
 Reported although harmless: code, calls, objects (JSON without spaces too) and masked
 values assigned to a listed name; a quoted phrase after a colon or equals sign; an
 explanation after a quoted or underscore-joined name and a colon, when its first word
-has four or more characters; a list holding a digit-bearing name outside the short
-list, typed names or plain numbers.
+has four or more characters, is not one of the five words above and has no comma or
+semicolon after it; a list holding a typed name, a plain number or a name with a digit
+(sha1, sha256, sha512, md5, base64, ipv4, ipv6, oauth2 and utf8 excepted).
 """
 
 from __future__ import annotations
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B1 ac=T4.AC1 at=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:25 anchor="each true of the finished code" chk=y,y,n,n family=docstring-limit-truth fix=Say the earlier mark must have opened a span still open on the line, and that an apostrophe ending a word opens none. covers="each true of the finished code" first=A1 origin=new: an apostrophe as in users' is unpaired, yet the value after it is reported.
F1.3 sev=blocking trigger=B1 ac=T4.AC1 at=src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:30 anchor="each true of the finished code" chk=y,y,n,n family=docstring-limit-truth fix=Add that a first word of null, none, true, false or string is not reported. covers="each true of the finished code" first=A1 origin=new: the five exempt words have four or more characters and are not reported.
Saved-probe re-check hit locations (may be empty):
comment_scan.py:20
comment_scan.py:22
comment_scan.py:29
comment_scan.py:35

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
