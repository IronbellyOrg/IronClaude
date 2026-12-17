# Owner direction for issue 917, addendum 2 (2026-12-17, 18:58 UTC)

Recorded by the coordinator COORD-IronClaude. The owner answered the open questions as numbered in the coordinator's message of 18:42 UTC (1 = Step 0 question 3; 2 to 5 = Track C OD-2 to OD-5; 6 = Track B section 18.10 item 1; 7 = Track B item 6; 8 = Track B item 7). The owner's words are quoted verbatim in the appendix. Where this addendum disagrees with earlier direction, it wins.

## Answers

| # | Question | Answer (Owner answer) | Effect on the spec |
|---|---|---|---|
| 1 | Step 0 question 3: strict or loose verbatim quote check | **Loose** | Task 2 loses the `strict` option; Decide uses the engine's existing whitespace-normalising check; spec line 201 is amended to say "same words, any spacing". |
| 2 | Track C OD-2: may the coordinator answer a question of fact from a cited source without asking | **Yes**, with a condition: "the worker is responsible for validating that the evidence provided is accurate and exists, utilizing determistic tool calls where possible" | Class F replies by `reply --id` with a cited fact, labelled "Not an owner decision" (row C2 ships). The receiving worker validates the cited evidence (that it exists and says what is claimed) with deterministic tool calls where possible (file reads, grep, git show, citation checks) before acting on it. |
| 3 | Track C OD-3: reuse an earlier owner answer for exactly the same question | **Not yet** | Class P is handled as class D; the earlier quote is shown beside the new question. Revisit after Track B shows quick verifies an owner label for an exact scope. |
| 4 | Track C OD-4: questions written in files count as tracked asks | **Yes** | Rows S2, S3, S4 and the two new store inputs are built after the sweep engine runs (issue 1399). Coordinate the file format with issues 1298 (ask template) and 989 (ledger) so there is one format. |
| 5 | Track C OD-5: one typed copy of a sent reply into an idle worker | **Yes** | One copy at step A1b or A3 (Contract lines 190, 192), supervised (Dispatch) workers only, never for a Ruling. |
| 6 | Track B 18.10 item 1: the constant grader equals the deep judge | **(a), for now** | Spec edit exempts the grader, reader and collector from the collision warning; the overlap is recorded in `models.jsonl`. "For now": a new issue tests multi-model grader and judge panels (below); its result may replace (a). |
| 7 | Track B 18.10 item 6: Opus in the deep panel | (19:27 UTC) **Eval-only unless the evals show Opus outperforms any other model by a wide margin** | `deep-opus` stays eval-only; Opus enters the production deep panel only if the eval shows it beats every other model by a wide margin. The spec defines "wide margin" as a number in Track A's frozen scoring formula before any scored call (owner rule of 2026-12-12); that number is a proposal for the owner to confirm, not a decision. |
| 8 | Track B 18.10 item 7: adoption rule and its thresholds | (19:27 UTC) **Keep "every depth goes through the panel" only if a one-model panel does not cost significantly more time or tokens** | The adoption rule stands with a reversal test on both time and tokens (Track B proposed time only: 2 s and 10 percent of the median quick run). Add a token threshold; both thresholds are frozen before scoring and offered to the owner as the meaning of "significantly". |

Answers 7 and 8, the owner's words verbatim (chat, 2026-12-17 19:27 UTC):

> 917 - Track B Item 6 - Only if the evals come back and show opus outperforms any other model by a wide margin
> Item 7 - Only if a review panel with a single model on it doesn't cost significantly more time/tokens

## The two thresholds (owner, chat, 2026-12-17 19:37 UTC)

The owner's words, verbatim:

> wide margin = 25%
> significantly more = 40%

How they are applied (coordinator's reading, relative percentages; the owner can correct it):
- **Item 6, wide margin = 25%: settled 19:49 UTC as "25% fewer bad decisions".** The owner asked what 25% better means ("25% better - That is a good question,I don't know what that means..25% more consistent maybe?  What is the kpi to measure the grader?"), the coordinator offered three readings, and the owner chose, verbatim: "count 25% fewer bad decisions". Rule: a bad decision is an arm's call that the Track A judges rate worse than the owner's answer (the complement of the not-worse rate Q, FR-A-071). Opus enters the production deep panel only if its count of bad decisions is at least 25 percent lower than that of the best non-Opus configuration on the same cases (bad_opus <= 0.75 x bad_best_other), and its consistency (share of cases where all repeats agree, FR-A-056) is no lower; the consistency clause was part of the option the owner picked. The first reading (score_opus >= 1.25 x best other score) is withdrawn: the not-worse rate is capped at 100 percent, so it could almost never be met.
- **Item 7, significantly more = 40%.** Quick keeps the panel path unless the one-model panel arm costs more than 40 percent more than the same model called directly (the `direct` arm), in median wall time or in median tokens per decision, on Track A's 30 cases. Either one over 40 percent reverses the path for quick. This replaces Track B's proposed 2 s and 10 percent thresholds.
Both thresholds are frozen with the scorers before any scored call.

## New follow-up issue (filed by the coordinator with `/sc:issue --create`)

"Test and Add multi-model capability to Review Panel Grader and Judge": research and evals of grader (and judge) panels of 2 to 3 smaller models against large ones, with 5 Opus runs as the gold standard; fallback of 2 to 3 grader templates chosen so the grader is always from a different model family than the judge. Filed as issue 1438: https://github.com/IronbellyOrg/IronClaude/issues/1438

## Appendix: the owner's words, verbatim (2026-12-17, 18:58 UTC)

> 1 Q3: Loose
> 2 Yes, the worker is responsible for validating that the evidence provided is accurate and exists, utilizing determistic tool calls where possible
> 3 Not yet
> 4 Yes
> 5 yes
> 6 A FOR NOW
>  - invoke /sc:issue --create "Test and Add multi-model capability to Review Panel Grader and Judge" --model feature
>  -- Research the feasibility, cost and advantages of grader panels using 2-3 smaller models to achieve consensus or the average.
>  -- Evals would be required to compare grader scores with small multi-model grader panels versus large ones.
>  -- combinations of 1-3 model panels, comprised of 1x or 2x combinations of different tier 1b through tier 5 models
>  --- The first hypothesis to settle is if bigger models are needed to generate the same consistent results as opus
>  --- the next is to determine if combinations of smaller models can match opus and at what time/token cost
>  -- Use 5 opus runs to set the gold standard to compare against.
>  - If results are sub-par in terms of quality and reliability and we do need a tier 1b model then the backup is to
>  -- Have 2-3 different grader templates, each is a different model based on the results above, with a prefernce for GLM/QWEN if they perform as good as opus, if not then a choice between sonnet, sol, wonder)
>  -- The specific grader is chosen based on the judge to ensure a different family is always used.
