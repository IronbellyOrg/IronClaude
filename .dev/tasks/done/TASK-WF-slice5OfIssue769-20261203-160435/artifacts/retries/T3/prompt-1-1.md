69802ec88197f55f23e902bdf70a3f0973e97fd9
Review one task for spec compliance.

Task brief: 
## Task 3: Pin the archive and the condensed sections, lower the size ceiling

Depends on: Task 1, Task 2

In `tests/core/test_project_claude_md_absolute_rules.py` keep every existing test and pin unchanged except `_MAX_CLAUDE_MD_BYTES` (line 90, now 22046), which becomes the new byte length of `CLAUDE.md` from `./artifacts/t2-size.log`, with the comment above it updated to say that stage 2 is done and give the two sizes. Update the module docstring to say it covers issue 769 stages 1 and 2. Generalise `_missing_parts` to take the dict of expected hashes as a second argument whose default is `_REMOVED_PART_SHA256`, so the stage 1 callers and `test_archive_check_detects_an_altered_or_missing_part` are unchanged. Add a dict `_CONDENSED_PART_SHA256` with the four original hashes of Task 1 under the keys `## 📂 Project Structure`, `## 🔧 Development Workflow`, `## 🔄 Component Sync` and `## Plugin Override — Skill-Creator Workspace Destination`. Add these tests: the archive holds each of the four original parts verbatim (reusing `_archived_part_hashes`); a negative test that an archive with one word of the Plugin Override part altered, and one with that part's fence changed from `markdown` to `text`, each report exactly that part missing; for each of the four headings, `CLAUDE.md` holds the heading exactly once, the section's sha256 differs from the original hash, and the section is under a per-section byte ceiling set to its new size rounded up to the next multiple of 50 (the four ceilings are written as literals in the test); and key-phrase checks that the condensed sections keep their load-bearing words: Plugin Override keeps `.dev/eval-workspaces/<skill-name>/` and `.claude/skills/*-workspace/**`, Component Sync keeps `make sync-dev`, `make verify-sync` and `src/superclaude/`, Development Workflow keeps `make install`, `make test`, `make lint`, `make sync-dev` and `make verify-sync`. Every assertion that pins text carries the existing `_OWNER_YES` message.

Acceptance criteria:
- T3.AC1: `uv run pytest tests/core/test_project_claude_md_absolute_rules.py -q` passes and reports the existing tests plus at least 14 new cases, and `uv run ruff check` and `uv run ruff format --check` pass on the file.
- T3.AC2: A one-off check logged to `./artifacts/t3-base-claude-check.log` shows the new tests tell the old file from the new: save the edited `CLAUDE.md` to `./artifacts/CLAUDE.edited.md`, put `git show origin/integration:CLAUDE.md` in its place, run the file, record that the size-ceiling test, the three or more section-differs cases and the section-ceiling cases fail (the archive and pinned-section cases still pass), then restore the edited file and record that `cmp` against the saved copy reports no difference.
- T3.AC3: `git diff` for the test file shows no change to any existing test function and no change to the six `_SECTION_SHA256` values or the seven `_REMOVED_PART_SHA256` values.
Global constraints: 
- Edit only `CLAUDE.md`, `docs/developer-guide/technical-architecture.md` and `tests/core/test_project_claude_md_absolute_rules.py`. Nothing under `src/superclaude` or `.claude` changes, no other doc changes, and no other section of `CLAUDE.md` changes. No live model run.
- These stay byte-identical in `CLAUDE.md`: the title and preamble, `## 🐍 Python Environment Rules`, the five `## ABSOLUTE RULE:` sections, `## 🌿 Git Workflow` with the integration branch text, and its `### Parallel Development with Git Worktrees` subsection (the Orca paragraph and the ban on Orca link flags). The `HOW-WE-WORK.md` paragraph of Key Documentation Files stays byte for byte.
- Every existing test and pin in `tests/core/test_project_claude_md_absolute_rules.py` stays unchanged except the size ceiling.
- The original text of each replaced section is taken from `git show origin/integration:CLAUDE.md`, never from a working-tree copy that may already be edited. A section is its heading line to the line before the next `## ` heading, with trailing newlines stripped.
- Run Python only through `uv run`. Do not stage anything under `.claude/` (edit the three files, then `make sync-dev` if a gate needs it).
- Work on branch `ironbelly/issue-769-md2`, based on origin/integration.
Start sha: 69802ec88197f55f23e902bdf70a3f0973e97fd9
Diff against the start snapshot: 
Codegraph context: index_state=fresh checked_at=2026-12-03T16:06:47Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (Q2b): the module is a test file; it reads CLAUDE.md (Task 2) and docs/developer-guide/technical-architecture.md (Task 1), neither changed by this task. No other module imports its helpers.
Package-relative paths: "./artifacts/<file>" in the task text means ".dev/tasks/to-do/TASK-WF-slice5OfIssue769-20261203-160435/artifacts/<file>" in the repository.

diff --git a/tests/core/test_project_claude_md_absolute_rules.py b/tests/core/test_project_claude_md_absolute_rules.py
index b32e10dbb..096cb6559 100644
--- a/tests/core/test_project_claude_md_absolute_rules.py
+++ b/tests/core/test_project_claude_md_absolute_rules.py
@@ -85,9 +85,9 @@ def test_pin_detects_a_one_word_edit() -> None:
 
 
 # Size ratchet: the ceiling only ever moves down. A trim PR lowers it to the new size;
-# raising it needs the issue 769 owner's yes. Stage 1 of issue 769 is done (29,163 to
-# 22,046 bytes); the stage 2 target of about 17,400 is not enforced here.
-_MAX_CLAUDE_MD_BYTES = 22046
+# raising it needs the issue 769 owner's yes. Issue 769 stages 1 and 2 are done: stage 1
+# took the file from 29,163 to 22,046 bytes, stage 2 from 22,046 to 18,563.
+_MAX_CLAUDE_MD_BYTES = 18563
 
 
 def _over_ceiling(size: int) -> bool:
@@ -132,9 +132,10 @@ def _archived_part_hashes(archive: str) -> list[str]:
     return [_sha256(m.rstrip("\n")) for m in _FENCED_PART.findall(section)]
 
 
-def _missing_parts(archive: str) -> list[str]:
+def _missing_parts(archive: str, expected: dict[str, str] | None = None) -> list[str]:
+    expected = _REMOVED_PART_SHA256 if expected is None else expected
     held = set(_archived_part_hashes(archive))
-    return [h for h, digest in _REMOVED_PART_SHA256.items() if digest not in held]
+    return [h for h, digest in expected.items() if digest not in held]
 
 
 def test_archive_holds_every_removed_part_verbatim() -> None:
@@ -167,3 +168,90 @@ def test_removed_part_heading_is_gone_from_claude_md(heading: str) -> None:
     assert heading not in lines, (
         f"CLAUDE.md holds {heading!r} again; it lives in the archive now; {_OWNER_YES}"
     )
+
+
+# Stage 2: four sections stay in CLAUDE.md as short texts; their full original text is held
+# verbatim in the same archive section, under "(before stage 2)" subheadings. The hashes are
+# of the original section (heading to the next `## ` heading, trailing newlines stripped),
+# as cut from the CLAUDE.md of origin/integration before stage 2.
+_PROJECT_STRUCTURE = "## 📂 Project Structure"
+_DEV_WORKFLOW = "## 🔧 Development Workflow"
+_COMPONENT_SYNC = "## 🔄 Component Sync"
+_PLUGIN_OVERRIDE = "## Plugin Override — Skill-Creator Workspace Destination"
+_CONDENSED_PART_SHA256 = {
+    _PROJECT_STRUCTURE: "8cc0a4c5720c4c4cc32cc4cb45402aa45601733e97cfd275c34506e646291031",
+    _DEV_WORKFLOW: "84b11166a091abfa10e70b8e2fca2f0dceb1f293222874dac6ff85309010dab2",
+    _COMPONENT_SYNC: "5b40bae35707a10e49c921319e01b120afe4d429baa8135f18dbb11be6d9b938",
+    _PLUGIN_OVERRIDE: "59928393b89ce77f54ec83faa05f287b3a7c8df34e234930b7435d3b12619589",
+}
+# Per-section byte ceilings: the new section size rounded up to the next multiple of 50.
+_CONDENSED_MAX_BYTES = {
+    _PROJECT_STRUCTURE: 300,
+    _DEV_WORKFLOW: 600,
+    _COMPONENT_SYNC: 300,
+    _PLUGIN_OVERRIDE: 650,
+}
+_CONDENSED_KEY_PHRASES = [
+    (_PLUGIN_OVERRIDE, ".dev/eval-workspaces/<skill-name>/"),
+    (_PLUGIN_OVERRIDE, ".claude/skills/*-workspace/**"),
+    (_COMPONENT_SYNC, "make sync-dev"),
+    (_COMPONENT_SYNC, "make verify-sync"),
+    (_COMPONENT_SYNC, "src/superclaude/"),
+    (_DEV_WORKFLOW, "make install"),
+    (_DEV_WORKFLOW, "make test"),
+    (_DEV_WORKFLOW, "make lint"),
+    (_DEV_WORKFLOW, "make sync-dev"),
+    (_DEV_WORKFLOW, "make verify-sync"),
+]
+
+
+def test_archive_holds_every_condensed_part_verbatim() -> None:
+    missing = _missing_parts(
+        ARCHIVE_MD.read_text(encoding="utf-8"), _CONDENSED_PART_SHA256
+    )
+    assert not missing, (
+        f"docs/developer-guide/technical-architecture.md lost or altered {missing}; "
+        f"{_OWNER_YES}"
+    )
+
+
+def test_condensed_archive_check_detects_an_altered_or_unfenced_part() -> None:
+    archive = ARCHIVE_MD.read_text(encoding="utf-8")
+    assert _missing_parts(archive, _CONDENSED_PART_SHA256) == [], (
+        f"archive already lacks a condensed part; {_OWNER_YES}"
+    )
+    altered = archive.replace(
+        "sibling-workspace behavior", "sibling-workspace behaviour"
+    )
+    assert altered != archive, f"the byte edit found nothing to alter; {_OWNER_YES}"
+    assert _missing_parts(altered, _CONDENSED_PART_SHA256) == [_PLUGIN_OVERRIDE], (
+        f"an altered part was not reported missing; {_OWNER_YES}"
+    )
+    fence = f"````markdown\n{_PLUGIN_OVERRIDE}"
+    unfenced = archive.replace(fence, f"````text\n{_PLUGIN_OVERRIDE}")
+    assert unfenced != archive, f"the fence edit found nothing to change; {_OWNER_YES}"
+    assert _missing_parts(unfenced, _CONDENSED_PART_SHA256) == [_PLUGIN_OVERRIDE], (
+        f"an unfenced part was not reported missing; {_OWNER_YES}"
+    )
+
+
+@pytest.mark.parametrize("heading", list(_CONDENSED_PART_SHA256))
+def test_condensed_section_is_short_and_is_not_the_original(heading: str) -> None:
+    section = _section(heading)  # also asserts the heading appears exactly once
+    assert _sha256(section.rstrip("\n")) != _CONDENSED_PART_SHA256[heading], (
+        f"CLAUDE.md holds the full original of {heading!r} again; {_OWNER_YES}"
+    )
+    size = len(section.encode())
+    assert size <= _CONDENSED_MAX_BYTES[heading], (
+        f"CLAUDE.md section {heading!r} is {size} bytes, over its ceiling of "
+        f"{_CONDENSED_MAX_BYTES[heading]}; {_OWNER_YES}"
+    )
+
+
+@pytest.mark.parametrize(("heading", "phrase"), _CONDENSED_KEY_PHRASES)
+def test_condensed_section_keeps_its_load_bearing_phrase(
+    heading: str, phrase: str
+) -> None:
+    assert phrase in _section(heading), (
+        f"CLAUDE.md section {heading!r} lost {phrase!r}; {_OWNER_YES}"
+    )

Evidence files (read from the repository under .dev/tasks/to-do/TASK-WF-slice5OfIssue769-20261203-160435/artifacts/):

--- t3-tests.log
     1	== pytest tests/core/test_project_claude_md_absolute_rules.py
     2	
     3	============================== 43 passed in 0.09s ==============================
     4	== ruff check
     5	All checks passed!
     6	== ruff format --check
     7	1 file already formatted
     8	== existing tests before the change: 27 (t1-tests.log line 3); now 43, so 16 new cases

--- t3-base-claude-check.log
     1	== origin/integration CLAUDE.md in place
     2	22046 CLAUDE.md
     3	== the test file against the old CLAUDE.md
     4	FAILED tests/core/test_project_claude_md_absolute_rules.py::test_claude_md_does_not_grow
     5	FAILED tests/core/test_project_claude_md_absolute_rules.py::test_condensed_section_is_short_and_is_not_the_original[## \U0001f4c2 Project Structure]
     6	FAILED tests/core/test_project_claude_md_absolute_rules.py::test_condensed_section_is_short_and_is_not_the_original[## \U0001f527 Development Workflow]
     7	FAILED tests/core/test_project_claude_md_absolute_rules.py::test_condensed_section_is_short_and_is_not_the_original[## \U0001f504 Component Sync]
     8	FAILED tests/core/test_project_claude_md_absolute_rules.py::test_condensed_section_is_short_and_is_not_the_original[## Plugin Override \u2014 Skill-Creator Workspace Destination]
     9	========================= 5 failed, 38 passed in 0.12s =========================
    10	== edited CLAUDE.md restored
    11	cmp: no difference
    12	18563 CLAUDE.md
    13	== the test file against the edited CLAUDE.md
    14	
    15	============================== 43 passed in 0.09s ==============================

--- t2-size.log
     1	CLAUDE.md before (origin/integration): 22046 bytes
     2	CLAUDE.md after: 18563 bytes
     3	ends with exactly one newline:  . \n
     4	valid UTF-8: yes

--- existing hash values unchanged: git diff -U0 for the two dicts and the six section pins shows no removed line other than the ceiling comment, the ceiling value and the _missing_parts signature lines.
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
