# Design 1: one reader answers every judgment, code does the rest

## In plain words

Background: Code counts the countable facts; one model answers the fixed yes/no questions. Nothing here has been run. "ENGINE-EXPLAINED" means `earlier illustrative design, summarized in ../architecture.md`; its five-factor example is an illustration, not the chosen rubric.
What each answer does: No answer needed. This proposes what to measure, not what to deploy.
Risks: One reader has no internal check on its own mistakes. The earlier cross-family check agreed on 11 of 12 ratings but matched the provisional labels on only 7 and 6 of 12 (`docs/reference/complexity-rescore-evidence.md`, "Totals for all 12 holdout items"). Agreement is not accuracy.

## 1. Decision rule (R-001)

Fact (ENGINE-EXPLAINED, lines 28-51): code counts criteria, repository parts and linked work once each; one reader answers five fixed yes/no questions (two for Unknowns, three for Consequence). Each "yes" must quote the issue; code confirms the quote exists, adds the five 0-3 scores, and maps the total with cutoffs held fixed in every treatment (up to 6 Simple, 7-9 Medium, 10 or more Complex).
Counterexample (illustration, not a formula): an issue changes an unattended hook. Code gives Size 1, Breadth 2, Coupling 1; the reader gives Unknowns 2 and wrongly answers "no" to the unattended-hook question. Total 6, Simple. The true total is 7, Medium. A "no" needs no quote, so the quote check cannot catch it. The earlier hand check found 3 wrong lowest Consequence scores among 9 (ENGINE-EXPLAINED, lines 131-133).

## 2. Evidence scope at filing and claim (R-002)

At filing the reader gets the same eligible evidence as any other arm: one verified filing record, read after creation. At claim it gets one current revision and only the changed-evidence factors are re-asked; unchanged factors carry over. Old ratings, routes, hours and future evidence never enter the reader's input. If the rating comment fails after the issue exists, keep that failure as unresolved and never treat the stop as "no issue" (`../architecture.md`, "Filing", INV-006, still open; "merged-output" below). Nothing is launched, approved or sized.

## 3. Checks and when to withhold (R-003)

Withhold the level (no guess, no default to "no") when: an answer is missing, duplicated, stale or extra; the reader abstains ("cannot tell" is missing, never "no"); a quote fails twice (one fresh attempt is allowed, never a merge of replies); evidence is unreadable or incomplete; or the requested model is not shown as the model that served. The gateway accepts silent failover for named requests, and the review-tiers file says scoring must stop as invalid when identity is unserved, substituted or unknown (`src/superclaude/cli/review/data/review-tiers.default.json`, `environments.gateway.note`). In its `anthropic-only` environment every `tier4` stand-in is Haiku, so Ember and Luna would be duplicates, not candidates.

Conflicts between factors (for example Consequence "yes" with zero criteria) are flagged, not resolved. One reader cannot tie, so the prior no-majority policy is unchanged; any second read is experimental only. Shared errors and severe underestimates (two levels off) are invisible inside one run; section 5 measures them.

## 4. Cost, identity and controls (R-004)

Calls: best 1, worst 2 (the one fresh attempt). Sequential waits: 1 to 2, which is also the time to a usable result. Token work: one read per attempt, about a third of a three-reader vote. Maintainability: one code path, no combining rules. These are plan estimates, not measurements.

Choosing a model is not proof of who answered. The panel selector (`src/superclaude/cli/review/panel.py`) picks names; it shows neither the serving model nor the delivered text. Record per call: requested model, served model with its evidence, and a fingerprint of the delivered evidence and questions. Unknown identity cannot support a named-model comparison (merged-output, "Proving what actually ran").

Controls. Bias: no prior rating, hours or route in the input. Secrecy: reference answers kept where the reader cannot open them, and a read-only reader modelled on `src/superclaude/agents/issue-judge-t2.md`. Independence: this design has none between readers; that is its stated weakness. It keeps independence between the reader and the human raters.

## 5. Comparison and what would make this lose (R-005)

Arms on identical development cases, frozen inputs and cutoffs: (a) script only, every judgment answered "no"; (b) a stronger single-reader control from `tier1b`; (c) Haiku, (d) Ember, (e) Luna (all in `tier4`). Repeat each reader three times. Measure exact accuracy at filing and claim separately, corrections versus regressions against arm (a), severe misses, stability across repeats (the earlier same-model agreement of about 9 in 10 is a small-sample hypothesis, ENGINE-EXPLAINED line 116), missing ratings, latency and tokens.

Effects: who reads is compared across (b) to (e). Adding readers is tested by comparing the other designs on these same cases. Combining answers does not exist here.

This design loses if: no reader beats arm (a) by more than its own repeat noise; severe misses stay concentrated in Consequence; or a two-reader or escalation design corrects more cases than it breaks on the same paired cases, beyond repeat noise.
## 6. Reference ratings and confirmation (R-006)

Two independent blind human raters give reference ratings per scope (filing, claim) from verified completed work, with no answer leakage. Rater disagreements are reported separately; missing references are disclosed before scoring. Before any scored call, freeze rules, scorers, cases and the group split (related work stays together). Choose one candidate on development evidence only. Run one untouched confirmation: at least 80% exact at filing and, separately, at claim, with fixed totals, missing predictions counted as misses, safeguards kept and no automatic reruns. Without that run there is no claim of success, and a passing candidate is still not a deployment decision.
