# Issue 1764 part 2: reviewer findings fail `superclaude reflect run`

Base: `origin/integration` at 815b80dd0f (part 1 merged as pull request 2005). Priority: High.

## Problem

Every `reflect run` (depth standard or deep) takes the Tier-2 route. There the reviewers receive the task file and the name of a base ref, never the change itself. Their answers are free text that no code reads. `run_adversarial_scorer` fills only a score, a report path and a status, so `build_reflect_contract` emits `status: success`, zero deviations and every halt flag false. The check can pass work the reviewers reject (finding C-0384).

## Requirements

- R1: Every reviewer (primary and fallback) receives the change under review: tracked changes against the base plus new files git does not ignore, inside the existing data markers, with marker text neutralised.
- R2: What leaves the machine is bounded: files whose name marks them as secrets are never sent, and input that had to be cut or left out makes the result degraded, never a pass.
- R3: Every reviewer is asked to end with one structured block: verdict, needs-human-decision, and findings (class regression, drift, necessary or authorized; file; line; summary).
- R4: A reviewer whose block is missing or unreadable does not count as a reviewer.
- R5: The contract's deviation counts and halt flags come from those blocks, computed in Python. A regression or drift finding that cites a file in the change or the task file halts the check.
- R6: The findings are written to a file in the output folder so a person can read why the check halted.
- R7: Preview text, help and documents describe the new behaviour. `--fix` still changes nothing.

## Limits

- No change to the three behaviours of closed issue 556, to the review panel defaults (issue 1086) or to the scorer.
- The `reflect-review` lens stays as it is, because `swarm run` also uses it.
- File no follow-up issues. No file is removed or moved.
- Allowed files: `src/superclaude/cli/reflect/**`, `tests/cli/reflect/**`, and the documents that describe the changed behaviour.

## Choices made here (each open to the approver)

- C1: Send the change itself to the external reviewer models. Today only the task file leaves the machine.
- C2: One grounded regression or drift finding from any one reviewer halts. The alternative is that two reviewers must agree.
- C3: A finding that cites no file in the change and not the task file is written to the findings file and does not halt by itself. A reviewer whose verdict is fail, with no halt following from its answer, asks for a human decision.
- C4: `--fix` stays without effect. Making it work needs a remediation plan writer on this route.

## Not proven by tests

Whether real reviewer models write the block reliably is unknown until a paid live run. The coordinator owns paid runs.
