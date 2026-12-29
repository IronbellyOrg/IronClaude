# Task

Count the distinct replies that named each comment target and annotate a repeat

Covers: REQ-1051001

In `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py`, function `merge` (defined at line 112), keep each reply's recommendation lines as their own list instead of one flat list: replace `recs += part_recs` (line 127) so that `recs` becomes a list of per-reply lists. In the recommendation loop (lines 149 to 161) keep the existing rules that decide which phrase a line becomes (`_REC.match` of `_line_text(line)`; `post with the overlap stated`; `comment on #<M> instead` only when #<M> is in the combined `overlaps`; every other line dropped), but for each reply count a phrase at most once, and keep an insertion-ordered count of replies per phrase. Write the section at line 171 from that count: a `comment on #<M> instead` phrase named by N replies with N above 1 is written as `comment on #<M> instead (recommended by <N> replies)`; a count of 1 stays the bare phrase; `post with the overlap stated` stays one bare deduplicated line. Do not add a rejection for a target that another reply ruled, and keep the refusal at lines 124 and 125 (`merge: issue #<N> has two rulings`) and the checks at lines 129 to 137 unchanged. Update the module docstring (lines 22 to 27) so it says a recommendation keeps only the phrase, and that a comment phrase named by more than one reply also keeps that number of replies; the number is built from an integer, so a judge's free text still never reaches the merged file.

Constraints:
- Change only these files: `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py`, `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py`, `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `tests/skills/test_issue_build_shortlist.py` and `tests/skills/test_issue_post_guards.py`. Do not touch `src/superclaude/skills/sc-issue-protocol/templates/related-issues.md`, `src/superclaude/agents/issue-judge-t2.md`, `tests/skills/test_worker_contract.py` or any quote-retention behaviour (that is issue 1080).
- Owner ruling (issue 1051, 2026-12-20): two comment recommendations that name one existing issue count once, lead to one comment there, and the second agreement is recorded. The merge keeps its refusal of two identical complete replies and never rejects a comment target that another reply ruled; only the validator binds a comment line to its own reply.

Acceptance criteria:
- One reply that repeats `comment on #2 instead` twice gives the bare line `comment on #2 instead`.
- Two Overlaps (#2 and #3) that each recommend their own comment give two bare lines, one per target, in the order first seen.
- Two identical complete replies still give `merge: issue #2 has two rulings` and empty text.
