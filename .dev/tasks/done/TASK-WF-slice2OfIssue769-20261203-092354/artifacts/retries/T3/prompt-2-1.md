673799e31a84e3a2d0d2c63b5e5e7c971b491cd8
Review one task for spec compliance.

Task brief: 
## Task 3: Refresh the hardcode pin, lower the ratchet and add the archive test

Depends on: Task 2

In `tests/core/test_project_claude_md_absolute_rules.py`: (a) the hardcode-rule section is cut by the existing `_section` helper to the next `## ` heading, so after Task 2 its text no longer holds the Required Commands block; recompute its sha256 from the trimmed `CLAUDE.md` and replace only that one literal in `_SECTION_SHA256` (the other five pins stay as they are). (b) Set `_MAX_CLAUDE_MD_BYTES` to the new byte length of `CLAUDE.md` (`wc -c CLAUDE.md`) and update its comment to say that stage 1 is done and the stage 2 target of about 17,400 remains. (c) Add `_REMOVED_PART_SHA256`, a dict from each of the seven part headings of Task 1 to the sha256 of its pre-trim text (computed from `git show HEAD:CLAUDE.md` before Task 2, or equivalently from the fenced parts in the archive), and a test that reads `docs/developer-guide/technical-architecture.md`, takes every block fenced with four backticks inside its `## Moved from CLAUDE.md` section, hashes each block's inner text, and asserts that every pinned hash is present, with a failure message naming the missing part and saying that the change needs the issue 769 owner's yes. (d) Add a test that none of the seven part headings except inside the pointer line occurs in `CLAUDE.md` any more, and a negative in-memory test that an archive text with one part altered fails the archive check.

Acceptance criteria:
- T3.AC1: `uv run pytest tests/core/test_project_claude_md_absolute_rules.py -q` passes, and only the hardcode literal of `_SECTION_SHA256` and the ratchet value differ from the slice 1 version in the pinned data (`git diff` shows it).
- T3.AC2: The archive test fails when one byte of one archived part is altered (the in-memory negative test proves it) and when a part is missing from the archive.
- T3.AC3: Every failure message of the new tests says the change needs the issue 769 owner's yes before the pin is refreshed.
Global constraints: 
- Edit only `CLAUDE.md`, `docs/developer-guide/technical-architecture.md` and `tests/core/test_project_claude_md_absolute_rules.py`. No change under `src/superclaude`, `plugins`, `.claude` or any other test.
- Work on branch `ironbelly/issue-769-md1`, which is stacked on PR 1122 (that branch holds the test file and its pins). Do not merge, rebase onto anything else, or touch PR 1122's branch.
- Cut every part from the pre-trim text of CLAUDE.md, read with `git show HEAD:CLAUDE.md` before the first edit of CLAUDE.md; a part is the heading line up to, not including, the next line that starts with `## `, except the Required Commands block (below). Hash and compare every part after stripping its trailing newlines (`rstrip("\n")`), on both sides, so the blank line between parts never decides a pin.
- Keep byte-identical: the ABSOLUTE RULE sections on skill invocation, on `.claude/` contents, on `.dev/tasks/` and on the PR target (its Orca paragraph and the ban on Orca link flags `--issue` and `--pr` included), the hardcode rule text through its Rationale paragraph, the whole Git Workflow section (the integration branch text and the worktree subsection included), Project Structure, Development Workflow, Component Sync, Plugin Override and Key Documentation Files (except the one pointer line added to the last).
- Run Python only through `uv run`. Do not stage anything under `.claude/`. No live model run.
Start sha: 673799e31a84e3a2d0d2c63b5e5e7c971b491cd8
Diff against the start snapshot: 
Codegraph context: index_state=stale checked_at=2026-12-03T09:27:54Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff: none (Q2b ran on the Grep/Read floor: the task edits module-level pins and tests of one test file and changes no function other callers use).

diff --git a/tests/core/test_project_claude_md_absolute_rules.py b/tests/core/test_project_claude_md_absolute_rules.py
index 880e54c4c..b32e10dbb 100644
--- a/tests/core/test_project_claude_md_absolute_rules.py
+++ b/tests/core/test_project_claude_md_absolute_rules.py
@@ -7,11 +7,16 @@ must leave the five ABSOLUTE RULE sections and the worktree section byte-identic
 from __future__ import annotations
 
 import hashlib
+import re
 from pathlib import Path
 
 import pytest
 
 CLAUDE_MD = Path(__file__).resolve().parents[2] / "CLAUDE.md"
+ARCHIVE_MD = (
+    Path(__file__).resolve().parents[2]
+    / "docs/developer-guide/technical-architecture.md"
+)
 _OWNER_YES = "the change needs the issue 769 owner's yes before the pin is refreshed"
 
 _SKILL_RULE = "## ABSOLUTE RULE: Custom Command Skill Invocation"
@@ -31,7 +36,7 @@ _SECTION_SHA256 = {
     _CLAUDE_DIR_RULE: "099034b26d015ee6177fc29f3940d9e0804e0123f9119e077d8e0779144d5649",
     _DEV_TASKS_RULE: "bc9ce6b9c6a46c16827c158245a37eb5728b597c42c47fdcfa10a33b1fa0ba60",
     _PR_RULE: "981aa71fde78a6a0a364672719bdf060f617a93af1f763b3a9d54e36d472b3a7",
-    _HARDCODE_RULE: "32f0f53afa06ac04820237a89ec473773b519749172318a1d318a5bc82f7ee66",
+    _HARDCODE_RULE: "ae94efc703eb9c6f707824bb03a757b07bbbe12b1d7a3bb2360c5094a7cc7caa",
     _WORKTREE: "c2d2576872fcd877220616c7209d0c117d32ced673556ad6f8cb58432570f207",
 }
 
@@ -80,9 +85,9 @@ def test_pin_detects_a_one_word_edit() -> None:
 
 
 # Size ratchet: the ceiling only ever moves down. A trim PR lowers it to the new size;
-# raising it needs the issue 769 owner's yes. Later targets from issue 769 (not enforced
-# here): about 20,000 characters after stage 1 and about 17,400 after stage 2.
-_MAX_CLAUDE_MD_BYTES = 29163
+# raising it needs the issue 769 owner's yes. Stage 1 of issue 769 is done (29,163 to
+# 22,046 bytes); the stage 2 target of about 17,400 is not enforced here.
+_MAX_CLAUDE_MD_BYTES = 22046
 
 
 def _over_ceiling(size: int) -> bool:
@@ -100,3 +105,65 @@ def test_claude_md_does_not_grow() -> None:
 def test_size_ratchet_detects_growth() -> None:
     assert not _over_ceiling(_MAX_CLAUDE_MD_BYTES)
     assert _over_ceiling(_MAX_CLAUDE_MD_BYTES + 1)
+
+
+# Stage 1 archive: the parts moved out of CLAUDE.md live verbatim in the developer guide,
+# each inside a four-backtick fence under "## Moved from CLAUDE.md". The hashes are of the
+# part text with trailing newlines stripped, as cut from the pre-trim CLAUDE.md.
+_REMOVED_PART_SHA256 = {
+    "## 📦 Core Architecture": "be4b158c3f1d37acca5bc185fdfc2bb59b9d26500a6e45779f99383b8174df67",
+    "## 🧪 Testing with PM Agent": "4d730b5c213a516d01956e9495f30dab6112428d32b9baa963f001d38424dc15",
+    "## 💡 Core Development Principles": "1f109854b42ecaa09b22bc0b4f36ee24684e115418d109140fda059bb468cb84",
+    "## 🔧 MCP Server Integration": "0b53b0adce6eb7dda03acbcb30a3a6c8bea7b0beab3f5f1a2a969b82560bc483",
+    "## 🚀 Development & Installation": "6928187071424e1cc1a8d37e27fe9578ffb15b7332280112e0478b839fbcd03d",
+    "## 📊 Package Information": "7b2b649414a5ded867174f32ebcd7d33b2dc89ab9e16982d8a0d05d6dc360f98",
+    "### Required Commands": "367b8ead5b89fb8fff80fe241950c1f52a28c16f7ebe779e967598bd482d6530",
+}
+_ARCHIVE_HEADING = "\n## Moved from CLAUDE.md\n"
+_FENCED_PART = re.compile(r"^````markdown\n(.*?)\n````$", re.S | re.M)
+
+
+def _archived_part_hashes(archive: str) -> list[str]:
+    assert archive.count(_ARCHIVE_HEADING) == 1, (
+        f"archive section '## Moved from CLAUDE.md' missing or repeated; {_OWNER_YES}"
+    )
+    # The section is the last one of the file; its fenced parts hold `## ` lines of their own.
+    section = archive[archive.index(_ARCHIVE_HEADING) + 1 :]
+    return [_sha256(m.rstrip("\n")) for m in _FENCED_PART.findall(section)]
+
+
+def _missing_parts(archive: str) -> list[str]:
+    held = set(_archived_part_hashes(archive))
+    return [h for h, digest in _REMOVED_PART_SHA256.items() if digest not in held]
+
+
+def test_archive_holds_every_removed_part_verbatim() -> None:
+    missing = _missing_parts(ARCHIVE_MD.read_text(encoding="utf-8"))
+    assert not missing, (
+        f"docs/developer-guide/technical-architecture.md lost or altered {missing}; "
+        f"{_OWNER_YES}"
+    )
+
+
+def test_archive_check_detects_an_altered_or_missing_part() -> None:
+    archive = ARCHIVE_MD.read_text(encoding="utf-8")
+    assert _missing_parts(archive) == [], f"archive already lacks a part; {_OWNER_YES}"
+    altered = archive.replace(
+        "Package name**: `superclaude`", "Package name**: `superclaudeX`"
+    )
+    assert altered != archive, f"the byte edit found nothing to alter; {_OWNER_YES}"
+    assert _missing_parts(altered) == ["## 📊 Package Information"], (
+        f"an altered part was not reported missing; {_OWNER_YES}"
+    )
+    unfenced = archive.replace("````markdown\n### Required", "````text\n### Required")
+    assert len(_missing_parts(unfenced)) == 1, (
+        f"a part missing from the archive was not reported; {_OWNER_YES}"
+    )
+
+
+@pytest.mark.parametrize("heading", list(_REMOVED_PART_SHA256))
+def test_removed_part_heading_is_gone_from_claude_md(heading: str) -> None:
+    lines = CLAUDE_MD.read_text(encoding="utf-8").splitlines()
+    assert heading not in lines, (
+        f"CLAUDE.md holds {heading!r} again; it lives in the archive now; {_OWNER_YES}"
+    )

Task-owned evidence: test run after the edit (uv run pytest on this file plus test_claude_md_worktree_rule.py, test_claude_md_routing_block.py and test_default_branch_agreement.py): 39 passed. The seven pinned digests equal the sha256 lines of .dev/tasks/to-do/TASK-WF-slice2OfIssue769-20261203-092354/artifacts/t1-part-hashes.txt (lines 1 to 7). `git diff` of the pinned data shows only the hardcode literal of _SECTION_SHA256 (32f0f53a... to ae94efc7...) and _MAX_CLAUDE_MD_BYTES (29163 to 22046) changed among the slice 1 pins.
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/tests/core/test_project_claude_md_absolute_rules.py b/tests/core/test_project_claude_md_absolute_rules.py
index 59033d6fb..b32e10dbb 100644
--- a/tests/core/test_project_claude_md_absolute_rules.py
+++ b/tests/core/test_project_claude_md_absolute_rules.py
@@ -124,7 +124,9 @@ _FENCED_PART = re.compile(r"^````markdown\n(.*?)\n````$", re.S | re.M)
 
 
 def _archived_part_hashes(archive: str) -> list[str]:
-    assert archive.count(_ARCHIVE_HEADING) == 1, "archive section missing or repeated"
+    assert archive.count(_ARCHIVE_HEADING) == 1, (
+        f"archive section '## Moved from CLAUDE.md' missing or repeated; {_OWNER_YES}"
+    )
     # The section is the last one of the file; its fenced parts hold `## ` lines of their own.
     section = archive[archive.index(_ARCHIVE_HEADING) + 1 :]
     return [_sha256(m.rstrip("\n")) for m in _FENCED_PART.findall(section)]
@@ -145,19 +147,17 @@ def test_archive_holds_every_removed_part_verbatim() -> None:
 
 def test_archive_check_detects_an_altered_or_missing_part() -> None:
     archive = ARCHIVE_MD.read_text(encoding="utf-8")
-    assert _missing_parts(archive) == []
+    assert _missing_parts(archive) == [], f"archive already lacks a part; {_OWNER_YES}"
     altered = archive.replace(
         "Package name**: `superclaude`", "Package name**: `superclaudeX`"
     )
-    assert altered != archive
-    assert _missing_parts(altered) == ["## 📊 Package Information"]
-    assert (
-        len(
-            _missing_parts(
-                archive.replace("````markdown\n### Required", "````text\n### Required")
-            )
-        )
-        == 1
+    assert altered != archive, f"the byte edit found nothing to alter; {_OWNER_YES}"
+    assert _missing_parts(altered) == ["## 📊 Package Information"], (
+        f"an altered part was not reported missing; {_OWNER_YES}"
+    )
+    unfenced = archive.replace("````markdown\n### Required", "````text\n### Required")
+    assert len(_missing_parts(unfenced)) == 1, (
+        f"a part missing from the archive was not reported; {_OWNER_YES}"
     )
 
 
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T3.AC3 at=tests/core/test_project_claude_md_absolute_rules.py:127 anchor="Every failure message of the new tests says the change needs the issue 769 owner's yes" chk=y,n,n,n family=ac3-message fix=append the owner-yes text to the archive-section assert first=start origin=new: the archive-section assert in _archived_part_hashes has a failure message without the owner's yes
Saved-probe re-check hit locations (may be empty): 
59:    assert text.count(heading) == 1, f"heading missing or repeated: {heading}"
69:    assert _sha256(_section(heading)) == _SECTION_SHA256[heading], (
76:    assert phrase in _section(heading), (
84:    assert _sha256(_section(_WORKTREE, text)) != _sha256(_section(_WORKTREE, edited))
99:    assert not _over_ceiling(size), (
106:    assert not _over_ceiling(_MAX_CLAUDE_MD_BYTES)
107:    assert _over_ceiling(_MAX_CLAUDE_MD_BYTES + 1)
127:    assert archive.count(_ARCHIVE_HEADING) == 1, (
142:    assert not missing, (
150:    assert _missing_parts(archive) == [], f"archive already lacks a part; {_OWNER_YES}"
154:    assert altered != archive, f"the byte edit found nothing to alter; {_OWNER_YES}"
155:    assert _missing_parts(altered) == ["## 📊 Package Information"], (
159:    assert len(_missing_parts(unfenced)) == 1, (
167:    assert heading not in lines, (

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
