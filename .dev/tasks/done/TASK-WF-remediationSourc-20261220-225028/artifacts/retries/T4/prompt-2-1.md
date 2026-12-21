ccceedd057bc8920fbc0fe0cdd4c336e86d2b7f2
Review one task for spec compliance.

Task brief: Task 4: Update the badge-parser description in the detection contract.
Depends on: Task 1.
Edit `src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md`, the "Badge parser" paragraph at lines 142-150. Replace "the first non-blank line must hold exactly one" description with the two accepted layouts: the badge line is the first non-blank line, or, when the comment starts with the exact marker `<!-- codex-security-review-finding:v1 -->` followed by a heading line containing `Codex Security Review`, the first non-blank line after that heading. The badge must lead its line (an optional `**` and `<sub>` tags may come first), so a badge in a quote, in code or in later prose does not count. Keep the statements that exactly one badge image is required, `n == m` with `n` in 0 to 3, that zero or two badges, `P4` or an alt and URL disagreement give `None` (the Medium fail-safe), that colour is not checked (P0 and P3 colours unverified; P1 orange and P2 yellow observed), and that the badge and marker formats are observed integration formats and not a stable public API. Say once that the finding marker `codex-security-review-finding:v1` is a different marker from the completion marker `codex-security-review:v1` read by `codex_security_review`.
Acceptance criteria:
T4.AC1: The paragraph in `src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md` describes both accepted layouts exactly as the code accepts them (Task 1), names the Medium fail-safe for every rejected shape, and keeps the "observed integration formats, not a stable public API" statement.
T4.AC2: No other section of that file changes, and no test pins the old wording: `uv run pytest tests/pr_submit/test_detection_contract.py -q` passes.
Global constraints: - Only the Codex badge reader changes. `codex_severity_hint`, the `_CODEX_HINTS` table, `src/superclaude/pr_submit/severity_router.py`, the merge guard and the package exports in `src/superclaude/pr_submit/__init__.py` stay as they are, and `parse_codex_priority` keeps its signature `parse_codex_priority(body: Any) -> str | None`.
- `src/superclaude/pr_submit/reviewers.py` holds no shell or version-control command tokens (its module docstring says so); added code and comments follow that.
- No unrestricted search of the whole comment body for a badge is added: the badge must be the leading construct of its line.
- Edit only the repo-relative paths named by each task; copies under `.claude/` are not edited.
Start sha: ccceedd057bc8920fbc0fe0cdd4c336e86d2b7f2
Diff against the start snapshot: Output of `git diff ccceedd057bc8920fbc0fe0cdd4c336e86d2b7f2 -- src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md` (the one product file the task touched; the Task 1 to Task 3 changes are already in the start snapshot). The code rule the paragraph describes is `parse_codex_priority` in `/home/coder/workspaces/worktrees/IronClaude/issue-1327/src/superclaude/pr_submit/reviewers.py` (lines 87-115), which you may Read.

```
@@ -141,6 +141,14 @@ excluded; older unresolved Codex roots stay visible. Each selected root gets `re
 
-**Badge parser** (`parse_codex_priority(body)`): the first non-blank line must hold exactly one
-`![P<n> Badge](https://img.shields.io/badge/P<m>-<colour>...)` image with `n == m` and `n` in 0-3.
-Zero or two badges, `P4`, or alt/URL disagreement give `None` (the Medium fail-safe). Colour is not
-checked (only P2 yellow has been observed; P0, P1 and P3 colours are UNVERIFIED).
+**Badge parser** (`parse_codex_priority(body)`): the body must hold exactly one
+`![P<n> Badge](https://img.shields.io/badge/P<m>-<colour>...)` image with `n == m` and `n` in 0-3,
+and that image must lead its badge line (up to three spaces, then an optional `**` and `<sub>` tags
+may come first). The badge line is the first non-blank line, or, when the comment starts with the
+exact marker `<!-- codex-security-review-finding:v1 -->` followed by a `###` heading line (up to
+three leading spaces) containing `Codex Security Review`, the first non-blank line after that
+heading. A badge in a quote, in code or
+in later prose does not count. Zero or two badges, `P4`, alt/URL disagreement, or a badge that is not
+on the badge line give `None` (the Medium fail-safe). Colour is not checked (P0 and P3 colours
+unverified; P1 orange and P2 yellow observed). The finding marker `codex-security-review-finding:v1`
+is a different marker from the completion marker `codex-security-review:v1` read by
+`codex_security_review`.
```

The paragraph that follows the changed one in the file (the "The `codex-review-state:v1` marker and the badge are **observed integration formats, not a stable public API**..." paragraph) is unchanged and still holds the "observed integration formats" statement.

Task-owned evidence files (new, untracked, in the package; Read them by path):
- /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-225028/artifacts/t4-test.log (`91 passed` for tests/pr_submit/test_detection_contract.py, test_cosmos_protocol.py and test_static_grep.py)

Codegraph context
index_state: fresh
checked_at: 2026-12-20T22:53:46Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1327
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1327
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Dependents: this task changes only a Markdown reference; no production symbol changed, so Q2b found no dependents to list.

Delta diff from the previous reviewed tree (empty on the first review): ```
@@ -143,6 +143,7 @@ excluded; older unresolved Codex roots stay visible. Each selected root gets `re
 `![P<n> Badge](https://img.shields.io/badge/P<m>-<colour>...)` image with `n == m` and `n` in 0-3,
-and that image must lead its badge line (an optional `**` and `<sub>` tags may come first). The badge
-line is the first non-blank line, or, when the comment starts with the exact marker
-`<!-- codex-security-review-finding:v1 -->` followed by a heading line containing
-`Codex Security Review`, the first non-blank line after that heading. A badge in a quote, in code or
+and that image must lead its badge line (up to three spaces, then an optional `**` and `<sub>` tags
+may come first). The badge line is the first non-blank line, or, when the comment starts with the
+exact marker `<!-- codex-security-review-finding:v1 -->` followed by a `###` heading line (up to
+three leading spaces) containing `Codex Security Review`, the first non-blank line after that
+heading. A badge in a quote, in code or
 in later prose does not count. Zero or two badges, `P4`, alt/URL disagreement, or a badge that is not
```
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T4.AC1 at=src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md:146 anchor="describes both accepted layouts exactly as the code accepts them" chk=amiss=y,false=n,harm=n,constraint=n family=badge-heading-shape fix=Change "a heading line containing `Codex Security Review`" to "a `###` heading line (up to three leading spaces) containing `Codex Security Review`". Optionally add "up to three leading spaces" to the badge-lead description at line 144. first=start origin=new: The doc accepts any heading level, but the code accepts only a ### heading (reviewers.py:49). A ## or #### heading gives None, the Medium fail-safe, so it is not unsafe, but the doc is less exact than the code.
Saved-probe re-check hit locations (may be empty): probe-1-1 family badge-heading-shape: src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md:146 (the heading clause; one hit)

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
