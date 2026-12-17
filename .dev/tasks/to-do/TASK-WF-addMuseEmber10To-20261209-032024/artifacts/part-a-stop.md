# Part A stops: models that stay in the v4.3.2 table although a score was read

Rule (Task 15): if a page does not show Intelligence Index v5.0.2 for a model, or prints no Intelligence Index score for it while other fields have values, or Terminal-Bench 4.1 feeds the Terminal-Bench 4.0 value, the model is recorded here, its number is not labeled v5.0.2, and it stays in table 2b with its old numbers.

## Claude Haiku 4.5 (reasoning)

- Page: https://artificialanalysis.ai/models/claude-4-5-haiku (also listed at https://artificialanalysis.ai/models/creators/anthropic)
- Quote: "Claude 4.5 Haiku (Reasoning) scores 7 on the Artificial Analysis Intelligence Index"
- Why: neither the model page, the creator page nor the https://artificialanalysis.ai/models leaderboard text prints an index version for this model or names it, so a v5.0.2 score is not proved. The older v4.3.2 provider listing (https://artificialanalysis.ai/providers/anthropic) shows no score for it. The value 7 stays in ./v5-evidence.csv for the record and is not written to table 2a.

## DeepSeek V4.1 Flash

- Page: https://artificialanalysis.ai/models/deepseek-v4-1-flash
- Quote: "Artificial Analysis Intelligence Index N/A" (the page also prints "HLE-Diamond (19.1%)", "Terminal-Bench 4.0 (26.8%)" and "In $0.30 Out $1.20 Cache discount 98%")
- Why: the page prints v5.0.2 but no Intelligence Index score for this model, so there is no v5.0.2 score to put in table 2a. The separate release "DeepSeek V4.1 Flash 1017" scores 32; it is a different model and is not used. The page values stay in ./v5-evidence.csv for the record and the model keeps its old row in table 2b.
