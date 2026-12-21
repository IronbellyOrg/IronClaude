8f61570ef0659ad0c4f070a24d40625cf7b615b5
Review one task for spec compliance.

Task brief: Task 2: Add parser tests for the Security Review layout and the rejected cases.
Depends on: Task 1.
Edit `tests/pr_submit/test_codex_reviews.py`, in the "1. badge parsing" section next to `test_badge_priorities_parse` and `test_malformed_badges_give_no_priority`. Add a body builder for the live layout (marker line, blank line, heading line, blank line, then a badge line built like the existing `badge()` helper, then explanation text and the line `Useful? React with 👍 / 👎.`). Add a parametrized test for P0, P1, P2 and P3 in the security layout that asserts the priority, then asserts `codex_severity_hint` gives `critical`, `high`, `medium` and `low`, and for P1 and P2 asserts `route(remap_severity(finding_from_comment({...})))` is `--depth deep --fix` and `--fix` as `test_priority_routes_like_augment_severity` does. Add a parametrized test that every body below returns `None` from `parse_codex_priority`, with readable ids: the security layout with no badge; two badges; alt and URL numbers that differ; `P4`; a badge after `> ` in the first-line layout and in the security layout; a badge inside inline code; a badge inside a fenced block; a badge on a line indented four spaces; a badge only in a later paragraph; the marker without the heading; the heading without the marker; no line left after the marker and the heading, the heading line holding the badge (R2:M3). Add a test that the security layout still returns `"P1"` when the marker line ends with a carriage return and when it ends with a trailing space (R2:M2). Keep the existing cases, including `"An intro line first"`.
Acceptance criteria:
T2.AC1: The new security-layout cases for P0 to P3 are the cases the earlier first-line rule got wrong (it returned `None` for each), and the new quoted and inline-code first-line cases are the ones it got wrong the other way (it returned `"P1"`); each new case asserts the correct result, so the cases fail on the earlier rule and pass after Task 1.
T2.AC2: The P1 security-layout case asserts the priority `"P1"`, the hint `"high"` and the route `"--depth deep --fix"`; the no-badge, two-badge and mismatched-number security-layout cases assert `None`.
T2.AC3: Every existing test in `tests/pr_submit/test_codex_reviews.py` keeps its assertions and still passes.
T2.AC4: `uv run pytest tests/pr_submit/test_codex_reviews.py -q` passes and `uv run ruff check tests/pr_submit/test_codex_reviews.py` passes.
Global constraints: - Only the Codex badge reader changes. `codex_severity_hint`, the `_CODEX_HINTS` table, `src/superclaude/pr_submit/severity_router.py`, the merge guard and the package exports in `src/superclaude/pr_submit/__init__.py` stay as they are, and `parse_codex_priority` keeps its signature `parse_codex_priority(body: Any) -> str | None`.
- `src/superclaude/pr_submit/reviewers.py` holds no shell or version-control command tokens (its module docstring says so); added code and comments follow that.
- No unrestricted search of the whole comment body for a badge is added: the badge must be the leading construct of its line.
- Edit only the repo-relative paths named by each task; copies under `.claude/` are not edited.
Start sha: 8f61570ef0659ad0c4f070a24d40625cf7b615b5
Diff against the start snapshot: Output of `git diff 8f61570ef0659ad0c4f070a24d40625cf7b615b5 -- tests/pr_submit/test_codex_reviews.py` (the one product file the task touched; Task 1's change to `src/superclaude/pr_submit/reviewers.py` is already in the start snapshot). The live file is `/home/coder/workspaces/worktrees/IronClaude/issue-1327/tests/pr_submit/test_codex_reviews.py`, which you may Read.

```
@@ -63,2 +63,24 @@ def badge(alt: str, url: str, title: str = "Fix it") -> str:
 
+SECURITY_MARKER = "<!-- codex-security-review-finding:v1 -->"
+SECURITY_HEADING = "### 🛡️ Codex Security Review · _Automatically triggered_"
+
+
+def security_badge_line(alt: str, url: str, title: str = "Security: title") -> str:
+    return (
+        f"**<sub><sub>![{alt} Badge](https://img.shields.io/badge/{url}-orange"
+        f"?style=flat)</sub></sub> {title}**"
+    )
+
+
+def security_body(
+    badge_line: str,
+    *,
+    marker: str | None = SECURITY_MARKER,
+    heading: str | None = SECURITY_HEADING,
+) -> str:
+    """A Codex Security Review comment: marker, heading, badge line, then the text."""
+    parts = [p for p in (marker, heading, badge_line) if p is not None]
+    return "\n\n".join(parts) + "\n\nExplanation.\n\nUseful? React with 👍 / 👎."
+
+
 @pytest.fixture
@@ -114,2 +136,78 @@ def test_real_pr336_bodies_are_p2(findings336):
 
+@pytest.mark.parametrize(
+    ("priority", "hint", "expected_route"),
+    [
+        ("P0", "critical", "--depth deep --fix"),
+        ("P1", "high", "--depth deep --fix"),
+        ("P2", "medium", "--fix"),
+        ("P3", "low", "report-only"),
+    ],
+)
+def test_security_layout_priority_hint_and_route(priority, hint, expected_route):
+    body = security_body(security_badge_line(priority, priority))
+    assert parse_codex_priority(body) == priority
+    assert codex_severity_hint(priority) == hint
+    raw = {"path": "a.py", "line": 1, "body": body, "reviewer": "codex"}
+    finding = remap_severity(finding_from_comment({**raw, "severity_hint": hint}))
+    assert route(finding) == expected_route
+
+
+@pytest.mark.parametrize(
+    "body",
+    [
+        security_body("**Security: title**"),
+        security_body(
+            security_badge_line("P1", "P1") + "\n" + security_badge_line("P2", "P2")
+        ),
+        security_body(security_badge_line("P1", "P2")),
+        security_body(security_badge_line("P4", "P4")),
+        "> " + badge("P1", "P1"),
+        security_body("> " + security_badge_line("P1", "P1")),
+        "`![P1 Badge](https://img.shields.io/badge/P1-orange?style=flat)`",
+        security_body(
+            "`![P1 Badge](https://img.shields.io/badge/P1-orange?style=flat)`"
+        ),
+        security_body(
+            "```\n![P1 Badge](https://img.shields.io/badge/P1-orange?style=flat)\n```"
+        ),
+        security_body("    " + security_badge_line("P1", "P1")),
+        security_body("Intro prose.\n\n" + security_badge_line("P1", "P1")),
+        security_body(security_badge_line("P1", "P1"), heading=None),
+        security_body(security_badge_line("P1", "P1"), marker=None),
+        f"{SECURITY_MARKER}\n\n### Codex Security Review "
+        + security_badge_line("P1", "P1"),
+    ],
+    ids=[
+        "security-no-badge",
+        "security-two-badges",
+        "security-alt-url-mismatch",
+        "security-P4",
+        "quote-first-line",
+        "quote-security-layout",
+        "inline-code-first-line",
+        "inline-code",
+        "fenced-block",
+        "indented-four-spaces",
+        "later-paragraph",
+        "marker-without-heading",
+        "heading-without-marker",
+        "no-line-after-marker-and-heading",
+    ],
+)
+def test_security_layout_rejected_shapes_give_no_priority(body):
+    assert parse_codex_priority(body) is None
+
+
+@pytest.mark.parametrize(
+    "body",
+    [
+        security_body(security_badge_line("P1", "P1")).replace("\n", "\r\n"),
+        security_body(security_badge_line("P1", "P1"), marker=SECURITY_MARKER + "  "),
+    ],
+    ids=["carriage-return", "trailing-space"],
+)
+def test_security_marker_line_ending_is_ignored(body):
+    assert parse_codex_priority(body) == "P1"
+
+
 # --- 2. severity mapping -----------------------------------------------------------
```

Task-owned evidence files (new, untracked, in the package; Read them by path):
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t2_fail_before.py (a read-only script that runs the new test bodies against a copy of the earlier first-line rule)
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t2-fail-before.log (its output)
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t2-test.log (`80 passed` for tests/pr_submit/test_codex_reviews.py)
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t2-lint.log (ruff check and ruff format --check output)

Codegraph context
index_state: fresh
checked_at: 2026-12-20T22:53:46Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1327
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1327
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Dependents: this task changes only test code; no production symbol changed, so Q2b found no dependents to list.

Delta diff from the previous reviewed tree (empty on the first review): ```
@@ -165,2 +165,3 @@ def test_security_layout_priority_hint_and_route(priority, hint, expected_route)
         security_body("> " + security_badge_line("P1", "P1")),
+        "`![P1 Badge](https://img.shields.io/badge/P1-orange?style=flat)`",
         security_body(
@@ -185,2 +186,3 @@ def test_security_layout_priority_hint_and_route(priority, hint, expected_route)
         "quote-security-layout",
+        "inline-code-first-line",
         "inline-code",
```
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T2.AC1 at=tests/pr_submit/test_codex_reviews.py:166 anchor="the new quoted and inline-code first-line cases are the ones it got wrong the other way (it returned `"P1"`)" chk=amiss=y,false=n,harm=n,constraint=n family=ac1-first-line-inline-code-case-missing fix=Add a first-line inline-code body to the rejected-shapes list, give it an id such as inline-code-first-line, and keep the existing security-layout inline-code case. first=start origin=new: The inline-code case sits only in the security layout, where the earlier rule already returned None. No test-file case checks that an inline-code badge on the first line returns None, so t2-fail-before.log:6 describes a body the tests never use.
Saved-probe re-check hit locations (may be empty): probe-1-1 family ac1-first-line-inline-code-case-missing: tests/pr_submit/test_codex_reviews.py:166 (first-line inline-code body), tests/pr_submit/test_codex_reviews.py:168 (security-layout inline-code body)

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
