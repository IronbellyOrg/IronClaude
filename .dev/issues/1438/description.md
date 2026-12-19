# Description given to /sc:issue --create

Test and Add multi-model capability to Review Panel Grader and Judge

Context: issue 917 (Decide) found that at deep depth the Decide judge and the constant grader run on the same model (Claude Sonnet 5.5), so the grade is not independent of the judge. The owner chose option (a) "for now" (record the overlap, exempt the grader from the collision warning) and asked for this follow-up. The owner's words, verbatim (2026-12-17):

- Research the feasibility, cost and advantages of grader panels using 2-3 smaller models to achieve consensus or the average.
- Evals would be required to compare grader scores with small multi-model grader panels versus large ones.
- combinations of 1-3 model panels, comprised of 1x or 2x combinations of different tier 1b through tier 5 models
  - The first hypothesis to settle is if bigger models are needed to generate the same consistent results as opus
  - the next is to determine if combinations of smaller models can match opus and at what time/token cost
- Use 5 opus runs to set the gold standard to compare against.
- If results are sub-par in terms of quality and reliability and we do need a tier 1b model then the backup is to
  - Have 2-3 different grader templates, each is a different model based on the results above, with a prefernce for GLM/QWEN if they perform as good as opus, if not then a choice between sonnet, sol, wonder)
  - The specific grader is chosen based on the judge to ensure a different family is always used.

Scope: the review panel (review engine) grader and judge roles, used by /sc:reflect's default Tier 2 engine, the /sc:workflow plan review and the planned Decide skill (issue 917, Track B section 18). The eval must freeze its scorers, arms and cases by hash before any scored call (the owner's standing rule of 2026-12-12). Cost is not a reason to drop an option.

Related: #917 (Decide skill; Track B section 18.10 item 1), #531 (Shadow Run Module).
