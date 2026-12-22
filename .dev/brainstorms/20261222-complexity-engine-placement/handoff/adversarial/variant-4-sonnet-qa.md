# Design 4: Factor specialists with a script-run interaction check

## In plain words

Background: Each judgment factor gets one accountable owner, code counts what it can, and a script checks factor pairs that can contradict. [Fact] is cited, [Hypothesis] untested, [Example] illustrative.
What each answer does: No answer needed. Design only.
Risks: Owners can share a blind spot; a role split may cost more without gaining accuracy. Nothing here is measured.

## 1. Mechanism (R-001, R-002)

- **Code counts facts once.** Size, Breadth areas and Coupling links (linked issues, pull requests, changed files) are counted by script wherever the fixed rubric allows. [Hypothesis: the rubric allows it; `docs/reference/complexity-framework.md`, "The seven factors".]
- **Role U** owns Unknowns and Options. **Role S** owns Consequence and Authority. Both read the same complete eligible evidence, answer only their two factors, and quote the evidence for each answer.
- **Interaction check, no model.** A fixed pair list (for example Unknowns 3 beside Options 0) flags a suspicious pair. A model never settles it: the flagged factor's owner gets one re-read with the counts and the other owner's quotation, never its score. If still contradictory, the factor is unsettled and the level withheld.
- **Mapping fixed** in every arm: the sum and bands, including "Consequence 3 makes Simple Medium" (`docs/reference/complexity-framework.md`, "Bands").
- **Filing:** one pass on the one verified filing record. **Claim:** a fixed table maps each changed piece of evidence to its factor owner; only that owner re-reads and the rest carry over. Old ratings, routes, hours and future evidence never enter.
- **Comment failure after creation:** keep the posting error and creation status as separate records; the rating stays on the created issue, marked incomplete if the snapshot cannot be shown (`../architecture.md`, "Filing", INV-006). No hours, route, approval or launch is output.

**Worked counterexample [Example].** A one-line fix changes who may approve a payment. Code counts Size 1, Breadth 1, Coupling 0; Role S gives Consequence 3, Authority 3; Role U gives Unknowns 0, Options 0. The pair rule records "small but hard" and fires no re-read. Now suppose a linked issue already rejected the obvious fix, and Role U misreads it as settled. Nobody else owns Options, so the sum stays low: single ownership means no second look. Section 3 must count this failure.

## 2. Boundaries and withholding (R-003)

Withhold the level, keeping settled factors, when: an assigned answer is missing, duplicate, extra, stale or abstained; an affirmative answer lacks a quotation found in its source; evidence reads are incomplete; a flag stays unresolved after the one re-read; a secret scan hits. In a named-model arm, also on unserved, substituted or unknown served identity, or two roles on one model. An owner-cited Consequence 3 can never finish as Simple. Default stays "withhold on disagreement" (merged output, "Accept only a complete reply"). The one-time re-read is a change to that policy and is experimental only. Roles on one model share errors, so same-model and mixed-model runs are reported separately.

## 3. Comparison test (R-005, R-006)

Arms, on identical development cases: script only; strong single reader; Haiku, Ember and Luna singly (`src/superclaude/cli/review/data/review-tiers.default.json`, line 10); role split on one model; role split on two models, roles swapped; two undifferentiated all-factor readers; the two-of-three vote.

Effects separated: **adding readers** (single against the undifferentiated pair); **role benefit** (role split against that pair, same models); **who reads** (swap models between roles); **combining** (per-factor ownership against the vote). Repeat three times. Measure exact level, corrections against regressions, severe misses (Complex rated Simple), stability, withheld or missing ratings, latency and tokens.

[Fact] Two scorers agreed on 11 of 12 bands but matched 7 and 6 of 12 provisional labels, which are one agent's reading (`docs/reference/complexity-rescore-evidence.md`, "Totals for all 12 holdout items", "What was not checked"). Agreement is not accuracy. [Hypothesis] Ownership helps most on unstable Unknowns (8 of 17 differed) and Breadth (7 of 17), though the same document calls Breadth a wording decision that a role cannot fix.

**Reference ratings.** Two independent blind human raters each rate verified completed work per scope, filing and claim separately, with no access to predictions, labels, old ratings or each other. Freeze rules, pair list, scorers, cases and group split before any scored call. Choose one candidate on development evidence only. One untouched confirmation needs at least 80% exact, separately at filing and at claim. Totals are fixed, missing predictions are misses, no automatic reruns; no evidence, no claim of success.

## 4. Costs (R-004)

| Design | Calls best/worst | Sequential waits best/worst |
|---|---|---|
| Single | 1 / 1 | 1 / 1 |
| Parallel | 3 / 3 | 1 / 1 |
| Adaptive | 2 / 3 | 1 / 2 |
| Specialists, filing | 2 / 4 | 1 / 2 |
| Specialists, claim | 0 / 4 | 0 / 2 |

Time to a usable result is the waits plus script time. [Hypothesis] Input tokens run about twice the single reader's, outputs shorter; measure it. Maintenance is three small tables: factor owners, change-to-owner map, pair list.

The panel selects models; it does not prove who answered. Gateway lists are configuration, not live availability, and unserved or substituted identity makes a scored call INVALID (`review-tiers.default.json`, line 31). Anthropic-only stand-ins collapse tiers to one model (line 39), so duplicates are real. Record requested and observed identity per call. Controls: no role sees another's output; evidence is data, not instructions; reference answers stay out of readers' reach; randomize which model takes which role.

## 5. Reversal conditions

This design loses to the single reader if on development cases: the role split beats the strong single control by less than a margin frozen beforehand; regressions match or exceed corrections; severe misses rise; interaction withholding exceeds a frozen share; or one-model role split equals the mixed split (the extra reader adds cost, not accuracy). If swapping models moves results more than swapping roles, the finding is about models, a separate decision. A development win is an evaluation result, not a deployment decision; only the section 3 confirmation gate can support one.
