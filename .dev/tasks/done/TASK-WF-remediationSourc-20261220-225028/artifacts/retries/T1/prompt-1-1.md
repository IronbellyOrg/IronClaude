c7d80d39f64b2ae12348b864c37ffdcc76750cbd
Review one task for spec compliance.

Task brief: Task 1: Replace the first-line badge test in parse_codex_priority with an anchored rule.
Edit `src/superclaude/pr_submit/reviewers.py`: `parse_codex_priority` (lines 82-99), its docstring, and new module-level patterns next to `_BADGE` (line 45). Keep the whole-body checks that exist today: the body is a string, exactly one badge image is found, its alt number equals its URL number, and the number is 0 to 3. Replace the test of the first non-blank line (lines 96-98) with this rule over the non-blank lines of the body. First, when the first non-blank line, compared after stripping surrounding whitespace (a trailing space or a carriage return does not matter; R2:M2), is exactly `<!-- codex-security-review-finding:v1 -->` and the second non-blank line fully matches `" {0,3}### .*Codex Security Review.*"`, set those two lines aside. Second, if no non-blank line remains, return `None` (look up the first remaining line with a default of `""`, so there is no IndexError; R2:M3); otherwise the first remaining non-blank line must start with the badge as its own construct, matched from the start of the line (a `match`, not a `search`): up to three leading spaces, an optional `**`, optional `<sub>` tags, then the badge image. This accepts the live layout `**<sub><sub>![P1 Badge](https://img.shields.io/badge/P1-orange?style=flat)</sub></sub> Security: title**` after the marker and heading, accepts the ordinary first-line layout and the fixture layout `**![P2 Badge](https://img.shields.io/badge/P2-yellow?style=flat) Security: a finding**` from `tests/pr_submit/test_open_bot_threads.py:25-26` (whose heading has no emoji), and rejects a badge preceded by a quote marker, a backtick, a code fence, four leading spaces or prose. Update the docstring to describe the two accepted layouts.
Acceptance criteria:
T1.AC1: `parse_codex_priority` returns `"P1"` for a body made of the line `<!-- codex-security-review-finding:v1 -->`, a blank line, the line `### 🛡️ Codex Security Review · _Automatically triggered_`, a blank line, and a badge line `**<sub><sub>![P1 Badge](https://img.shields.io/badge/P1-orange?style=flat)</sub></sub> Security: title**` followed by explanation text (checked with `uv run python` on that body, or by the Task 2 tests).
T1.AC2: It returns `None` for each of: the same layout with no badge; two badges; alt number differing from the URL number; `P4`; the badge preceded by `> ` on its line; the badge inside backticks; the badge inside a fenced block; the badge on a line indented four spaces; the badge only in a later paragraph; the marker without the heading; the heading without the marker.
T1.AC3: The ordinary first-line bodies keep their results: `parse_codex_priority` still returns `"P0"` to `"P3"` for the `badge()` bodies of `tests/pr_submit/test_codex_reviews.py` and still returns `None` for `"An intro line first\n"` followed by a badge; `uv run pytest tests/pr_submit/test_codex_reviews.py tests/pr_submit/test_open_bot_threads.py -q` passes with the tests of Task 2 and Task 3 not yet added or already added.
T1.AC4: The dependents `_codex_selection` (calls it at `src/superclaude/pr_submit/reviewers.py:354`) and `list_review_threads` (calls it at `src/superclaude/pr_submit/reviewers.py:409`) are not edited, and their transitive users `classify_codex`, `codex_finding_comments` and `open_bot_threads` keep working: `uv run pytest tests/pr_submit -q` shows no new failure from this change.
T1.AC5: `uv run ruff check src/superclaude/pr_submit/reviewers.py` and `uv run ruff format --check src/superclaude/pr_submit/reviewers.py` pass, and the signature, return values and exports of `parse_codex_priority` and `codex_severity_hint` are unchanged.
Global constraints: - Only the Codex badge reader changes. `codex_severity_hint`, the `_CODEX_HINTS` table, `src/superclaude/pr_submit/severity_router.py`, the merge guard and the package exports in `src/superclaude/pr_submit/__init__.py` stay as they are, and `parse_codex_priority` keeps its signature `parse_codex_priority(body: Any) -> str | None`.
- `src/superclaude/pr_submit/reviewers.py` holds no shell or version-control command tokens (its module docstring says so); added code and comments follow that.
- No unrestricted search of the whole comment body for a badge is added: the badge must be the leading construct of its line.
- Edit only the repo-relative paths named by each task; copies under `.claude/` are not edited.
Start sha: c7d80d39f64b2ae12348b864c37ffdcc76750cbd
Diff against the start snapshot: Output of `git diff c7d80d39f64b2ae12348b864c37ffdcc76750cbd -- src/superclaude/pr_submit/reviewers.py` (the one product file the task touched); the numbered line positions are in the live file `/home/coder/workspaces/worktrees/IronClaude/issue-1327/src/superclaude/pr_submit/reviewers.py`, which you may Read.

```
@@ -45,2 +45,7 @@ _CODEX_HINTS = {"P0": "critical", "P1": "high", "P2": "medium", "P3": "low"}
 _BADGE = re.compile(r"!\[P(\d) Badge\]\(https://img\.shields\.io/badge/P(\d)-[^)\s]*\)")
+# A Codex Security Review comment opens with this marker and a heading line; the badge
+# line follows. The badge must lead its line, so a quote, code or prose badge is refused.
+_FINDING_MARKER = "<!-- codex-security-review-finding:v1 -->"
+_SECURITY_HEADING = re.compile(r" {0,3}### .*Codex Security Review.*")
+_BADGE_LINE = re.compile(r" {0,3}(?:\*\*)?(?:<sub>)*" + _BADGE.pattern)
 
@@ -82,6 +87,10 @@ def reviewer_activity(payload: dict, contract: Any) -> dict[str, bool]:
 def parse_codex_priority(body: Any) -> str | None:
-    """``"P0".."P3"`` from the one Codex badge on the first non-blank line, else None.
+    """``"P0".."P3"`` from the one Codex badge on its badge line, else None.
 
     The body must hold exactly one ``![P<n> Badge](https://img.shields.io/badge/P<m>-...)``
-    image with ``n == m`` in 0-3, on the first non-blank line. Colour is ignored.
+    image with ``n == m`` in 0-3. Colour is ignored. The badge must lead its line (up to
+    three spaces, an optional ``**`` and ``<sub>`` tags may come first), and that line is
+    either the first non-blank line, or the first non-blank line after the finding marker
+    ``<!-- codex-security-review-finding:v1 -->`` and a ``###`` heading that names
+    ``Codex Security Review``. A badge in a quote, in code or in later prose gives None.
     """
@@ -95,4 +104,11 @@ def parse_codex_priority(body: Any) -> str | None:
         return None
-    first = next((line for line in body.splitlines() if line.strip()), "")
-    if not _BADGE.search(first):
+    lines = [line for line in body.splitlines() if line.strip()]
+    if (
+        len(lines) > 1
+        and lines[0].strip() == _FINDING_MARKER
+        and _SECURITY_HEADING.fullmatch(lines[1])
+    ):
+        lines = lines[2:]
+    first = lines[0] if lines else ""
+    if not _BADGE_LINE.match(first):
         return None
```

Task-owned evidence files (new, untracked, in the package; Read them by path):
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t1_probe.py (a read-only script that calls `parse_codex_priority` on the AC1 and AC2 layouts and more)
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t1-probe.log (its output: 22 cases ok, `failures: 0`)
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t1-test.log (`77 passed` for test_codex_reviews.py and test_open_bot_threads.py)
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t1-full-test.log (`2706 passed, 1 skipped, 6 xfailed` for tests/pr_submit)
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t1-lint.log (ruff check and ruff format --check output)

Codegraph context
index_state: fresh
checked_at: 2026-12-20T22:53:46Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1327
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1327
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Dependents of the changed symbol `parse_codex_priority` outside the touched set: none outside `reviewers.py`'s own two callers (`_codex_selection`, `list_review_threads`, both in the touched file and not edited), plus test callers in tests/pr_submit. The index was built before this edit, so these rows are leads (confirmed by Grep and Read earlier in the run).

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
