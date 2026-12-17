# Description given to /sc:issue --create

Python 3.10 Workflow Step takes 19 minutes
Not really a bug but in desperate need of optimization
- Break down the workflow locally into as many sub-steps as possible, grouped logically
- fan out with sub-agents to use ponytail on normal or ultra mode to determine simplification or optimization potential for each batch
- run global ponytail to propose simplification/optimization to apply to all batches
- invoke /sc:brainstorm --depth quick to propose 10 optimization strategies, implement each on a different batch to test results.
- Implement and test with small batches in parallel to eval the impact and assess risk.

- Target Should be reduction of 5x or more
