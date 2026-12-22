# Related issues

<!-- Returned as text by each judging agent in create Wave 1b, one per judge group (issue-judge-t2 at every depth), saved by the orchestrator as related-<g>.md and checked with validate_related_issues.py; merge_related_issues.py then joins every group's reply into related-issues.md. The judging agent has no Bash tool and no Write tool.
One row for every issue of the judge's group: every flagged issue is judged. Kind is exactly one of: Duplicate, Overlap, Related, Blocked by, Blocks, None (not related; use None for a candidate with no shared work). Only Duplicate, Overlap, Blocked by and Blocks reach the issue, the question and the output; Related and None are kept in this file only, so a loose relation is never posted.
Duplicate: the existing issue already asks for the same outcome. Overlap: part of the new issue is already covered by the existing one. Related: same area, no shared work. Blocked by: the new issue cannot be done until the existing one is done. Blocks: an existing issue would depend on the new one.
Evidence rule: Duplicate, Overlap, Blocked by and Blocks need a short quote from the new description AND a short quote from the existing issue. Related needs one quote naming the shared area. A ruling missing its required quotes drops to Related when it has a shared-area quote, else to None. Title similarity alone is never evidence.
A closed candidate may be ruled Duplicate; say that it is closed in the Why cell.
merge_related_issues.py rebuilds the joined file from each row's issue and kind, and keeps only the quote of the new description of a Duplicate, Overlap, Blocked by or Blocks row (a Related or None row keeps none); the quote of the existing issue is read by the check script and never reaches the joined file, which workers that hold a shell read: the Why text, the reason of the recommendation and any text after a dependency's number are dropped too, so write nothing there that a later step needs. -->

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
