# Complexity rating: claim rules (rule set 1.0)

Read after the reader rules. The issue file shows the issue as filed and what was added by the time it was claimed.
Your filing record for it is the JSON line in the filing results file named in your task.

1. Start from the filing record. Do not rate from scratch.
2. For each factor, ask whether the added material gives new evidence for it: it narrows or widens the work, shows the
   cause, settles an option, or reveals a trap. If it does, score that factor again with the new evidence. If not,
   carry its score and evidence over unchanged. An old `"unknown"` stays unknown until new evidence settles it.
3. Judge the level again over all six factors, even when no score changed. This level is the firm one and replaces
   the filing level.
4. Set confidence and warnings again.
5. Add `"changed"` to the JSON line: a list of `{"factor","old","new","source"}`, or `[]`.
