# Research (deep route): derived routing field and headline-figure presentation

Run: `/sc:research ... --depth deep --strategy planning`, 4 parallel Tavily searches (2 advanced-depth on the derived-field question, 1 advanced and 1 basic on the estimate-presentation question), 2026-12-04. One hop only: the results were general and none named a pipeline like this one, so no second hop was spent. The report is stored here (not under `claudedocs/`) because the brainstorm owns its artifact paths.

Executive summary: the sources agree on one rule that bears on item 2 and give weak, general support for items 4 and 5. They add nothing specific to this repository; the codebase facts in `codebase-context.md` outweigh them wherever the two meet.

## Findings

1. **Derived value stored beside its source goes stale; derive on read, or store it with an explicit sync step and a rule that the source wins.** Sources: designpatternsinaction.com "Single Source of Truth" (derived storage acceptable "with an explicit sync mechanism", "the canonical source is always authoritative"); codemia.io "Derived Data Systems" ("every materialized view and every denormalized table is a function of the source data"); Aalto OpenCS "Denormalization as a Deliberate Trade-Off" ("derive by default"; a point-in-time fact such as a grade at grading time is stored, not derived). Confidence: high that the principle is standard; low that it is decisive here. Bearing on item 2: `spec-route:` is a function of the complexity word (and of whether an acceptance criterion is stated). Today it is stored by the accuracy worker while the complexity word is rewritten later by `estimate_lookup.py`, which is the stale-copy shape. Two shapes follow: (a) the same writer that rewrites `Complexity:` also rewrites `spec-route:` in the same `apply` step (one sync point, the canonical source wins), or (b) the consumers (`launch-prompt.md`, `brief.py`) derive the route from `Complexity:` at read time and the stored line is advisory. The Aalto point cuts the other way for part of the line: the worker's one-line reason is a point-in-time judgment, so a rewrite should replace the route word and keep or replace the reason, not discard it silently.

2. **A label-to-route mapping that is purely mechanical is best kept in deterministic rules, with a model only for the fuzzy part.** Source: a Linear triage skill (github.com/mgrabovskyi/skills, `linear-triage-automation`): "anything mechanical and rule-based ... Configure these ... they are cheaper and more reliable than agent logic." Confidence: medium (one practitioner source). Bearing: the complexity-to-route table in `refs/claim.md:61` is mechanical except for "stated acceptance criterion", so the mechanical half can be code and the criterion check stays with the worker (the worker already extracts criteria through `issue_criteria.py`).

3. **Errors in a complexity label propagate straight into routing mistakes.** Source: arXiv 2511.09373 (Routesplain): oracle complexity labels raise routing accuracy by 3.04-4.05 points while other concept errors are absorbed downstream. Confidence: medium; it concerns model routing, not issue routing, so it is an analogy only. Bearing: supports treating the complexity word as the single input of the route and re-deriving the route whenever the word changes.

4. **Reference class forecasting reports a median or percentile from actual past durations and warns against presenting small samples as precise.** Sources: roadbase.io (a median-based quote "about 94.3 hours, rounded to 94 hours for this illustration"; "six projects cannot establish a reliable P80"); ever-works awesome-time-tracking notes (median plus range; adjust moderately). Confidence: medium. Bearing on items 4 and 5: published examples round to whole or 1-2 figures, and none shows six decimals; a headline that agrees with its basis line (`5.08`) is consistent with that practice. The two-decimal basis figure already in `format_decimal` is a defensible target; whole hours is also defensible but would differ from the basis line.

5. **Cycle time (active working time of one item) and lead time (elapsed time from request) are different quantities that teams confuse; the usual advice is to name which one is meant.** Sources: waydev.co, rock.so, 6sigma.us, isixsigma.com. The DevLin 2025 talk transcript (YouTube) adds that teams "estimate effort not time" while capacity planning really predicts time-in-box, and that cycle time should say from which point to which point. Confidence: high that the confusion is common. Bearing on item 5: the class median here is active working time at a 900 s idle threshold (`refs/estimate.md:21-29`), which is neither a planning estimate nor elapsed time; the sources support adding one plain sentence that says so wherever the figure is read as a size.

## Not found

- No source describes re-deriving a design-versus-brainstorm route after an automated re-estimate; item 2's rule has to come from this repository's own rules (`refs/claim.md:61`, `templates/issue-summary.md:10`).
- No source on rebuild refusals caused by a changed local survey file; item 6 rests on the repository's own evidence (`.dev/estimation/evidence/dataset-rebuild-20261203.md`).
- No source was opened in full (search excerpts only); each cited claim above is an excerpt reading and is UNVERIFIED beyond that.

## Sources

- https://www.designpatternsinaction.com/dry/ssot
- https://codemia.io/courses/data_intensive_applications/derived_data_systems
- https://fitech101.aalto.fi/en/courses/databases/part-8/5-denormalization-as-a-deliberate-trade-off
- https://github.com/mgrabovskyi/skills/blob/main/skills/management/linear-triage-automation/SKILL.md
- https://arxiv.org/html/2511.09373v1
- https://roadbase.io/blog/reference-class-forecasting
- https://github.com/ever-works/awesome-time-tracking/blob/develop/details/reference-class-forecasting.md
- https://waydev.co/lead-time-vs-cycle-time
- https://www.rock.so/blog/cycle-time
- https://www.6sigma.us/manufacturing/cycle-time-vs-lead-time
- https://www.youtube.com/watch?v=90JYjCupzH4
