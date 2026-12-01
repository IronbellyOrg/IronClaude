# Related issues

<!-- Returned as text by the judging agent in create Wave 1b (issue-judge-t3 at quick depth, issue-judge-t2 at standard, issue-judge-t1 at deep, with the T1 to T2 fallback) and saved by the orchestrator, which checks it with validate_related_issues.py. The judging agents have no Bash tool and no Write tool. When issue-judge-t2 handled a deep job because tier1b is not available to this user, the first lines of this file say: Handled by issue-judge-t2 (tier 2): tier1b is not available to this user.
One row per judged candidate. Kind is exactly one of: Duplicate, Overlap, Related, Blocked by, Blocks, None (not related; use None for a candidate with no shared work, so it is left out of the body).
Duplicate: the existing issue already asks for the same outcome. Overlap: part of the new issue is already covered by the existing one. Related: same area, no shared work. Blocked by: the new issue cannot be done until the existing one is done. Blocks: an existing issue would depend on the new one.
Evidence rule: Duplicate, Overlap, Blocked by and Blocks need a short quote from the new description AND a short quote from the existing issue. Related needs one quote naming the shared area. A ruling missing its required quotes drops to Related when it has a shared-area quote, else to None. Title similarity alone is never evidence.
A closed candidate may be ruled Duplicate; say that it is closed in the Why cell. -->

## Rulings

| Issue | Kind | Why | Evidence in the new description | Evidence in the existing issue |
|---|---|---|---|---|
| #<number> | <Duplicate \| Overlap \| Related \| Blocked by \| Blocks \| None> | <one line, and "closed" when the candidate is closed> | "<short quote>" | "<short quote>" |

## Recommendation

<!-- For an Overlap, one line: `post with the overlap stated` or `comment on #<M> instead`, with the reason. Write None when there is no Overlap. -->

None

## Dependencies

<!-- One line per Blocked by and Blocks pair, with the direction written out, for example: `Blocked by #<M>: the new issue cannot be done until #<M> is done` or `Blocks #<M>: #<M> would depend on the new issue`. Write None when there is no pair. -->

None

## Unjudged

<!-- Shortlisted candidates that were beyond the judging budget (quick 5, standard 10, deep 15), one `unjudged: #<M>` line each. Write None when every shortlisted candidate was judged. -->

None
