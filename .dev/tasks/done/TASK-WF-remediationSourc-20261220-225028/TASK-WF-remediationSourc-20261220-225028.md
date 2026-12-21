---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261220-225028
version: "1"
priority: Medium
created_date: "2026-12-20"
---

# Read the Codex priority badge in the Security Review layout

Source: ./source.md
Goal: A Codex Security Review comment (marker line, heading line, then the badge line) is graded by its real priority, so a P1 gives the `high` hint and routes as `--depth deep --fix`; quoted, code and later-prose badges, missing badges, two badges and mismatched badge numbers still give no priority; the ordinary first-line layout and every other reviewer's grading are unchanged.

## Constraints

- Only the Codex badge reader changes. `codex_severity_hint`, the `_CODEX_HINTS` table, `src/superclaude/pr_submit/severity_router.py`, the merge guard and the package exports in `src/superclaude/pr_submit/__init__.py` stay as they are, and `parse_codex_priority` keeps its signature `parse_codex_priority(body: Any) -> str | None`.
- `src/superclaude/pr_submit/reviewers.py` holds no shell or version-control command tokens (its module docstring says so); added code and comments follow that.
- No unrestricted search of the whole comment body for a badge is added: the badge must be the leading construct of its line.
- Edit only the repo-relative paths named by each task; copies under `.claude/` are not edited.

## Phase 1: Anchored badge reader

## Task 1: Replace the first-line badge test in parse_codex_priority with an anchored rule

Edit `src/superclaude/pr_submit/reviewers.py`: `parse_codex_priority` (lines 82-99), its docstring, and new module-level patterns next to `_BADGE` (line 45). Keep the whole-body checks that exist today: the body is a string, exactly one badge image is found, its alt number equals its URL number, and the number is 0 to 3. Replace the test of the first non-blank line (lines 96-98) with this rule over the non-blank lines of the body. First, when the first non-blank line, compared after stripping surrounding whitespace (a trailing space or a carriage return does not matter; R2:M2), is exactly `<!-- codex-security-review-finding:v1 -->` and the second non-blank line fully matches `" {0,3}### .*Codex Security Review.*"`, set those two lines aside. Second, if no non-blank line remains, return `None` (look up the first remaining line with a default of `""`, so there is no IndexError; R2:M3); otherwise the first remaining non-blank line must start with the badge as its own construct, matched from the start of the line (a `match`, not a `search`): up to three leading spaces, an optional `**`, optional `<sub>` tags, then the badge image. This accepts the live layout `**<sub><sub>![P1 Badge](https://img.shields.io/badge/P1-orange?style=flat)</sub></sub> Security: title**` after the marker and heading, accepts the ordinary first-line layout and the fixture layout `**![P2 Badge](https://img.shields.io/badge/P2-yellow?style=flat) Security: a finding**` from `tests/pr_submit/test_open_bot_threads.py:25-26` (whose heading has no emoji), and rejects a badge preceded by a quote marker, a backtick, a code fence, four leading spaces or prose. Update the docstring to describe the two accepted layouts.

Acceptance criteria:
- `parse_codex_priority` returns `"P1"` for a body made of the line `<!-- codex-security-review-finding:v1 -->`, a blank line, the line `### 🛡️ Codex Security Review · _Automatically triggered_`, a blank line, and a badge line `**<sub><sub>![P1 Badge](https://img.shields.io/badge/P1-orange?style=flat)</sub></sub> Security: title**` followed by explanation text (checked with `uv run python` on that body, or by the Task 2 tests).
- It returns `None` for each of: the same layout with no badge; two badges; alt number differing from the URL number; `P4`; the badge preceded by `> ` on its line; the badge inside backticks; the badge inside a fenced block; the badge on a line indented four spaces; the badge only in a later paragraph; the marker without the heading; the heading without the marker.
- The ordinary first-line bodies keep their results: `parse_codex_priority` still returns `"P0"` to `"P3"` for the `badge()` bodies of `tests/pr_submit/test_codex_reviews.py` and still returns `None` for `"An intro line first\n"` followed by a badge; `uv run pytest tests/pr_submit/test_codex_reviews.py tests/pr_submit/test_open_bot_threads.py -q` passes with the tests of Task 2 and Task 3 not yet added or already added.
- The dependents `_codex_selection` (calls it at `src/superclaude/pr_submit/reviewers.py:354`) and `list_review_threads` (calls it at `src/superclaude/pr_submit/reviewers.py:409`) are not edited, and their transitive users `classify_codex`, `codex_finding_comments` and `open_bot_threads` keep working: `uv run pytest tests/pr_submit -q` shows no new failure from this change.
- `uv run ruff check src/superclaude/pr_submit/reviewers.py` and `uv run ruff format --check src/superclaude/pr_submit/reviewers.py` pass, and the signature, return values and exports of `parse_codex_priority` and `codex_severity_hint` are unchanged.

## Phase 2: Parser regression tests

## Task 2: Add parser tests for the Security Review layout and the rejected cases

Depends on: Task 1

Edit `tests/pr_submit/test_codex_reviews.py`, in the "1. badge parsing" section next to `test_badge_priorities_parse` and `test_malformed_badges_give_no_priority`. Add a body builder for the live layout (marker line, blank line, heading line, blank line, then a badge line built like the existing `badge()` helper, then explanation text and the line `Useful? React with 👍 / 👎.`). Add a parametrized test for P0, P1, P2 and P3 in the security layout that asserts the priority, then asserts `codex_severity_hint` gives `critical`, `high`, `medium` and `low`, and for P1 and P2 asserts `route(remap_severity(finding_from_comment({...})))` is `--depth deep --fix` and `--fix` as `test_priority_routes_like_augment_severity` does. Add a parametrized test that every body below returns `None` from `parse_codex_priority`, with readable ids: the security layout with no badge; two badges; alt and URL numbers that differ; `P4`; a badge after `> ` in the first-line layout and in the security layout; a badge inside inline code; a badge inside a fenced block; a badge on a line indented four spaces; a badge only in a later paragraph; the marker without the heading; the heading without the marker; no line left after the marker and the heading, the heading line holding the badge (R2:M3). Add a test that the security layout still returns `"P1"` when the marker line ends with a carriage return and when it ends with a trailing space (R2:M2). Keep the existing cases, including `"An intro line first"`.

Acceptance criteria:
- The new security-layout cases for P0 to P3 are the cases the earlier first-line rule got wrong (it returned `None` for each), and the new quoted and inline-code first-line cases are the ones it got wrong the other way (it returned `"P1"`); each new case asserts the correct result, so the cases fail on the earlier rule and pass after Task 1.
- The P1 security-layout case asserts the priority `"P1"`, the hint `"high"` and the route `"--depth deep --fix"`; the no-badge, two-badge and mismatched-number security-layout cases assert `None`.
- Every existing test in `tests/pr_submit/test_codex_reviews.py` keeps its assertions and still passes.
- `uv run pytest tests/pr_submit/test_codex_reviews.py -q` passes and `uv run ruff check tests/pr_submit/test_codex_reviews.py` passes.

## Phase 3: Caller regression tests

## Task 3: Add caller tests for finding selection and review-thread reporting on the Security Review layout

Depends on: Task 1

Edit `tests/pr_submit/test_codex_reviews.py`, in the Codex gate-state section near `test_pr336_shape_has_three_p2_findings`. Using the `findings336` fixture, replace the root body of one of the three Codex-authored threads (any one of them may be the one edited; `findings336["threads"][i]["comments"]["nodes"][0]["body"]`, the author login is `CODEX`) with the P1 security-layout body from Task 2, leaving the other two Codex threads as they are. Assert `classify_codex(findings336, CONTRACT) == "findings"`, that `codex_finding_comments(findings336, CONTRACT)` returns the changed root with `codex_priority == "P1"` and `severity_hint == "high"` while the other two keep `("P2", "medium")`, and that `route(remap_severity(finding_from_comment(root)))` for the changed root is `--depth deep --fix`. Then call `list_review_threads(findings336, CONTRACT)` (exported from `superclaude.pr_submit`; no test in `tests/` calls it today) and assert the row for the changed thread has `priority == "P1"` and `severity == "High"` while the other two rows with reviewer "codex" have `priority == "P2"` and `severity == "Medium"`, and the 4 Augment rows (7 rows in all) keep `priority is None` and `severity == "Medium"`. Import `list_review_threads` in the existing import block of the file.

Acceptance criteria:
- `_codex_selection` through `codex_finding_comments`, and `list_review_threads`, are both exercised on a Security Review body and both report the P1 priority and its High severity, so a regression in either caller of `parse_codex_priority` fails a test.
- The two unchanged Codex threads still report priority `"P2"`, hint `"medium"` and severity Medium, and the 4 Augment rows from `list_review_threads` keep priority None and severity Medium.
- `uv run pytest tests/pr_submit/test_codex_reviews.py -q` passes, then `uv run pytest tests/pr_submit -q` passes in full (no other reviewer's grading changes), and `uv run ruff check tests/pr_submit/test_codex_reviews.py` passes.

## Phase 4: Reader description

## Task 4: Update the badge-parser description in the detection contract

Depends on: Task 1

Edit `src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md`, the "Badge parser" paragraph at lines 142-150. Replace "the first non-blank line must hold exactly one" description with the two accepted layouts: the badge line is the first non-blank line, or, when the comment starts with the exact marker `<!-- codex-security-review-finding:v1 -->` followed by a heading line containing `Codex Security Review`, the first non-blank line after that heading. The badge must lead its line (an optional `**` and `<sub>` tags may come first), so a badge in a quote, in code or in later prose does not count. Keep the statements that exactly one badge image is required, `n == m` with `n` in 0 to 3, that zero or two badges, `P4` or an alt and URL disagreement give `None` (the Medium fail-safe), that colour is not checked (P0 and P3 colours unverified; P1 orange and P2 yellow observed), and that the badge and marker formats are observed integration formats and not a stable public API. Say once that the finding marker `codex-security-review-finding:v1` is a different marker from the completion marker `codex-security-review:v1` read by `codex_security_review`.

Acceptance criteria:
- The paragraph in `src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md` describes both accepted layouts exactly as the code accepts them (Task 1), names the Medium fail-safe for every rejected shape, and keeps the "observed integration formats, not a stable public API" statement.
- No other section of that file changes, and no test pins the old wording: `uv run pytest tests/pr_submit/test_detection_contract.py -q` passes.

## Task 5: Update the Codex priority wording in the severity routing reference

Depends on: Task 1

Edit `src/superclaude/skills/sc-pr-submit-protocol/refs/severity-routing.md`, the sentence at lines 23-25 that says Codex marks each finding "with a P0-P3 badge on its first line". Say instead that the badge is read from the badge line (the first line, or the line after the Codex Security Review marker and heading; see `detection-contract.md`). Leave the mapping table at lines 27-33 and every other line unchanged. This file is in `CORE_PURE_FILES` of `tests/pr_submit/test_static_grep.py` (line 37), so the new words contain no shell or version-control command token and no `gh`-style command text.

Acceptance criteria:
- The sentence in `src/superclaude/skills/sc-pr-submit-protocol/refs/severity-routing.md` names the badge line and both layouts, and the P0 to P3 table (`critical`, `high`, `medium`, `low`, and the Medium fallback row) is byte-identical to before.
- `uv run pytest tests/pr_submit/test_static_grep.py -q` passes, and `uv run pytest tests/pr_submit -q` passes in full.
