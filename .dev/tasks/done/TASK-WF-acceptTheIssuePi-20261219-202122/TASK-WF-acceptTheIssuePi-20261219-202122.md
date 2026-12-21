---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-acceptTheIssuePi-20261219-202122
version: "1"
priority: Medium
created_date: "2026-12-19"
---

# Accept the plan approval comment in any letter case with surrounding whitespace ignored

Source: ./source.md
Goal: A plan approval comment such as `Approved`, `APPROVED` or ` approved\n` counts as the short form, and the long form counts with `Approved` and surrounding whitespace, in both the Python parser and the jq projection that reads GitHub comments.

## Constraints

- Only the word `approved` loses its letter-case rule, and only spaces, tabs, carriage returns and line breaks are trimmed from both ends. The record id (`ap-<issue>-plan-<12 lower-case hex>`) and the 64-hex plan hash still match exactly, so an upper-case hash does not count.
- The comment must still be the whole text after trimming: `approved, thanks` and `not approved` do not count.
- The approver, after-the-plan-reply and unedited rules in `src/superclaude/cli/issue_pipeline/stage_predicates.py` keep their logic; only its docstring line 23 is reworded.
- Do not change anything outside `src/superclaude/cli/issue_pipeline/approval_line.py`, `src/superclaude/cli/issue_pipeline/reads.py`, the one docstring line in `stage_predicates.py`, and the two test files `tests/issue_pipeline/test_approval_line.py` and `tests/issue_pipeline/test_reads.py`.

## Phase 1: Python approval parser

## Task 1: Make `approval_line.parse` ignore case of `approved` and surrounding whitespace

Edit `src/superclaude/cli/issue_pipeline/approval_line.py`. In `parse` (line 33) trim the text with `text.strip(" \t\r\n")` before matching. Replace the `text == SHORT` test at line 35 with a full match of `(?i:approved)` (keep the name `SHORT = "approved"` for the canonical form, and add one compiled pattern for the short form beside `_LONG`). In `_LONG` (lines 19 to 21) write the word as `(?i:approved)` and leave `ap-([1-9][0-9]*)-plan-([0-9a-f]{12})`, the single space separators and `plan-sha256=([0-9a-f]{64})` exactly as they are, so the hex stays lower case; keep `fullmatch`. Rewrite the module docstring (lines 1 to 9) so it says the word `approved` is matched in any letter case and the text is matched as the whole text after spaces, tabs and line breaks are trimmed from both ends, while the record id and hash are exact. `check` (line 43) and `cli.py:99` call `parse`, so `check-approval` now also accepts a long form with `Approved` and surrounding whitespace, and a short form of any case still returns `refused:bare`.

Update `tests/issue_pipeline/test_approval_line.py`: move `" approved"`, `"approved "`, `"approved\n"`, `"Approved"`, `"APPROVED"` out of `test_every_variant_is_rejected` into the accepted test as short forms, and add `" approved\n"`, `"\tApproved\r\n"` to it. Add long-form accepted cases: `_long()` with `Approved` instead of `approved`, `"  " + _long() + "\n"`, and `"APPROVED " + RID + " plan-sha256=" + H`. Keep rejected: `"approved, thanks"`, `"not approved"`, `"approved\napproved"`, `_long() + " extra"`, `_long() + "\nsecond line"`, the wrong-id, short-hash, 63 and 65 character hash cases, `_long(h=H.upper())`, `_long(rid=RID.upper())` and `""`. Add a case that `approval_line.check(plan_dir, ["plan.md", "design.md"], "Approved")` returns `refused:bare`, and that `check` returns `ok` for the good long line with `Approved` and a trailing newline.

Acceptance criteria:
- `approval_line.parse("Approved")`, `parse("APPROVED")` and `parse(" approved\n")` each return `("short", None, None)`; `parse("Approved " + RID + " plan-sha256=" + H)` with surrounding whitespace returns `("long", RID, H)`.
- `parse("approved, thanks")`, `parse("not approved")` and a long form with `H.upper()` as the hash each return `("none", None, None)`.
- The module docstring no longer says "no trimming" and states the case and whitespace rule.
- `uv run pytest tests/issue_pipeline/test_approval_line.py -v` passes, including the `check-approval` CLI test at the end of the file, which still gets `refused:bare` for a bare `approved`.

## Phase 2: jq projection and wording

## Task 2: Make `COMMENTS_JQ` accept the same texts as the parser

Depends on: Task 1

Edit `src/superclaude/cli/issue_pipeline/reads.py` lines 44 to 59. In `COMMENTS_JQ` bind the trimmed body once, for example `($b | sub("\\A[ \\t\\r\\n]+"; "") | sub("[ \\t\\r\\n]+\\z"; "")) as $t` (the string is a raw f-string, so keep the backslash doubling the file already uses), and use `$t` in place of `$b` for `$long`, for the short test and for the `split(" ")[1]` and `split("=")[1]` captures of the record id and hash. Change `_LONG_LINE` (line 45) to start with `\\A(?i:approved) ` and keep `{_RECORD_ID}`, ` plan-sha256=[0-9a-f]{{64}}` and `\\z` as they are. Replace `$b == "approved"` at lines 53 and 54 with `($t | test("\\A(?i:approved)\\z"))`. Leave `_MARKER` and the plan-marker fields on `$b`, and leave `_comment_fact` unchanged: it re-validates `approval_record_id` with `_RECORD_ID_RE` and `approval_hash` with `_HASH_RE`, which are lower-case only, so the captured values stay exact. Update the module docstring (lines 1 to 16) only where it says the body matches "an approval form" if it implies exact text; the gojq note there still holds because `(?i:...)`, `\A` and `\z` work in both jq and gojq.

Update `tests/issue_pipeline/test_reads.py` `test_matches_approval_line_only_for_the_two_exact_forms` (lines 126 to 145): rename it to say "the two forms", and change the body list so that `"approved"`, `"Approved"`, `"APPROVED"`, `" approved\n"`, `"approved "`, `"\tApproved\r\n"` and `LONG` project as `approval_form` `"short"` or `"long"` with `matches_approval_line` true. Add `"Approved " + RID + " plan-sha256=" + H` and `"  " + LONG + "\n"` as long forms whose `approval_record_id` equals `RID` and `approval_hash` equals `H`. Keep false: `"> approved"`, `f"> {LONG}"`, `"I approved this"`, `LONG + " x"`, `"approved, thanks"`, `"not approved"`, the long form with `H.upper()` as the hash, the long form with `RID.upper()`, and `None`. Assert the position of every row explicitly, not by a count of `False`.

Reword `src/superclaude/cli/issue_pipeline/stage_predicates.py` docstring line 23 from "the whole comment is ``approved`` or the long form" to say the whole comment, after surrounding whitespace is trimmed, is ``approved`` in any letter case or the long form; change no code in that file.

Acceptance criteria:
- `project(["Approved"])`, `project(["APPROVED"])` and `project([" approved\n"])` each give `matches_approval_line` true and `approval_form` `"short"`; `project(["Approved " + RID + " plan-sha256=" + H])` and the same text with surrounding whitespace give `approval_form` `"long"` with the exact `RID` and `H`.
- `approved, thanks`, `not approved` and the long form with an upper-case hash give `matches_approval_line` false and `approval_form` null; the projection output still has no `body` key.
- `uv run pytest tests/issue_pipeline -v` passes (jq is installed at `/usr/bin/jq`), `make lint` passes, and after `make sync-dev` the command `make verify-sync` reports no difference.
- `git diff --stat` lists only `approval_line.py`, `reads.py`, `stage_predicates.py`, `tests/issue_pipeline/test_approval_line.py` and `tests/issue_pipeline/test_reads.py` outside `.dev/tasks`, and `git status` shows nothing staged under `.claude/`.
