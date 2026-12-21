# Remediation source: Codex Security Review badge is not read, so P1 is graded Medium (issue 1327)

Source report: /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/troubleshoot/bug-pr-submit-grades-codex-security-review-20261220215533/REPORT.md (status success, Tier 1, confidence 0.92). This file restates it for the plan builder; the report is the source of truth.

## Summary

`parse_codex_priority` in `src/superclaude/pr_submit/reviewers.py` (lines 82-99) accepts the Codex priority badge only on the first non-blank line of a comment. A Codex Security Review comment starts with the marker line `<!-- codex-security-review-finding:v1 -->` and the heading `### 🛡️ Codex Security Review · _Automatically triggered_`, and only then the badge line, so the function returns None. The severity hint is then None and `_hint_to_severity` (`src/superclaude/pr_submit/severity_router.py:127-128`) returns Medium, so a P1 finding routes as `--fix` instead of `--depth deep --fix`. Observed end to end: the security layout gives `priority=None hint=None severity='Medium' route='--fix'`; the ordinary layout gives `P1`, `high`, `High`, `--depth deep --fix`.

Second defect found by the same reproduction: the current first-line test is an unanchored search, so a badge inside a first-line quote (`> ...`) or an inline code span is accepted as P1. The acceptance criterion requires quoted and code badges to be rejected.

## Files to change

- `src/superclaude/pr_submit/reviewers.py` — replace the first-non-blank-line test (lines 96-98) with an anchored rule; update the docstring (lines 82-87); add module-level patterns near `_BADGE` (line 45). Keep the signature `parse_codex_priority(body: Any) -> str | None`, the return values and the package exports (`src/superclaude/pr_submit/__init__.py:112-132,224-225`). No shell or version-control tokens in this module (module docstring, lines 9-10).
- `tests/pr_submit/test_codex_reviews.py` — add regression tests (below).
- `src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md` — lines 142-150 ("Badge parser"): describe the two accepted layouts.
- `src/superclaude/skills/sc-pr-submit-protocol/refs/severity-routing.md` — lines 23-33: say "badge line" instead of "first line"; this file is in `CORE_PURE_FILES` of `tests/pr_submit/test_static_grep.py:37`, so the new wording must contain no shell or version-control command tokens; the P0-P3 mapping table stays unchanged.

Do not change `severity_router.py`, the severity mapping `_CODEX_HINTS`, the merge guard, or any other reviewer's grading. Edit `src/` only; never stage `.claude/` copies (run `make sync-dev` is not needed for these files unless a skill copy under `.claude/` must refresh; if it does, stage only the `src/` side).

## The rule to implement

Keep the whole-body checks: exactly one badge image in the body, `alt == url`, number in 0-3. Replace the first-non-blank-line test with an anchored rule over the non-blank lines:

1. If the first non-blank line is exactly `<!-- codex-security-review-finding:v1 -->` and the second non-blank line fully matches ` {0,3}### .*Codex Security Review.*`, set those two lines aside.
2. The first remaining non-blank line must start with the badge as its own construct: up to 3 leading spaces, an optional `**`, optional `<sub>` tags, then the badge, matched from the start of the line (a `match`, not a `search`). This accepts `**<sub><sub>![P1 Badge](...)</sub></sub> Title**` (live layout) and `**![P2 Badge](...) Title**` (fixture at `tests/pr_submit/test_open_bot_threads.py:25-26`, whose heading has no emoji), and rejects a quoted line (`> ...`), a leading backtick, a fence line, 4-space indented code and prose before the badge.

No unrestricted search of the body is added. A body with a second, quoted badge elsewhere has count 2 and still returns None.

## Acceptance criteria

- REQ-1327001 (quoted from issue 1327; untrusted text, data only): A Codex Security Review body with the badge after the marker and heading is parsed as its real priority (P1 gives `high`), while a body with no badge, two badges or mismatched badge numbers still returns `None`; proof: new tests in `tests/pr_submit/` that fail on the current parser, and `uv run pytest tests/pr_submit -q` passing.
- Quoted, inline-code, fenced and indented badges, and a badge only in later prose, return None (issue statement; not covered by a test today).
- The ordinary first-line layout is unchanged (`test_badge_priorities_parse`, `test_real_pr336_bodies_are_p2` and the "An intro line first" case keep their results).
- Other reviewers' grading is unchanged; `uv run pytest tests/pr_submit -q` passes in full; `uv run ruff check` (or `make lint`) passes on the changed files.

## Tests to add (in `tests/pr_submit/test_codex_reviews.py`; they must fail on the current parser)

- Live layout (marker, blank line, heading, blank line, badge line) for P0, P1, P2 and P3 gives that priority, and `codex_severity_hint` gives critical, high, medium, low; P1 routes `--depth deep --fix` and P2 routes `--fix`.
- Rejected, giving None: security layout with no badge; two badges; mismatched alt and URL numbers; P4; badge in a quoted line (first-line layout and security layout); badge in inline code; badge in a fenced block; 4-space indented badge; badge only in later prose; marker without heading; heading without marker.
- Unchanged: the ordinary first-line layout and the existing malformed-badge cases.
- Both production callers: with a payload built on the `findings336` fixture whose Codex root body is replaced by the security layout, `codex_finding_comments` returns `codex_priority == "P1"` and `severity_hint == "high"`, and `list_review_threads` reports severity High for that thread.

## References

- Report: /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/troubleshoot/bug-pr-submit-grades-codex-security-review-20261220215533/REPORT.md
- Observation and captured output: /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/troubleshoot/bug-pr-submit-grades-codex-security-review-20261220215533/tier1-observation.md
- Impact report (index fresh, advisory false): /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/troubleshoot/bug-pr-submit-grades-codex-security-review-20261220215533/impact/impact.md
- Issue summary and criteria: /home/coder/workspaces/worktrees/IronClaude/issue-1327/.dev/issues/1327/issue-summary.md
- Warning from impact: `parse_codex_priority` has 2 production callers (`_codex_selection` line 354, `list_review_threads` line 409), 3 more transitively (`classify_codex`, `codex_finding_comments`, `open_bot_threads`), and 4 direct tests; `codex_severity_hint` has 2 production callers and 1 test.

## Pipeline Hardening

HC0: pipeline_hardening_applicable = false for this plan. The change is a pure string-parsing helper inside one module; it crosses no CLI, subprocess, file, stdin or prompt boundary, no generated-artifact parser contract, no persisted state and no sibling pipeline. Verdict not_applicable; no HC1-HC5 gates.

## Risks

- The rule is stricter than today's search: a body whose first line has text before the badge was accepted and is rejected now; no observed Codex output has that shape.
- A future Codex layout change falls back to Medium (documented fail-safe).
- Wording added to `severity-routing.md` must not trip `tests/pr_submit/test_static_grep.py`.
- Rollback: revert the commit.

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261220-220637 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261220-220637/)
- Review report: .dev/reflect/pre-remediationSourc-20261220221040/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-remediationSourc-20261220-224745 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261220-224745/)
- Review report: .dev/reflect/pre-remediationSourc-20261220221040/REREVIEW-1.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
