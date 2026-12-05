# HC1 Runtime-Entrypoint Card

| Field | Value |
|---|---|
| producer | `remediate.py mark --review-fail --open-blockers ...` (`remediate.py:557-607`) |
| transformers | Wave 5 contract merge (`SKILL.md:109`); the worker's commit step (`git add .dev/tasks`, `launch-prompt.md:51`) |
| consumer_or_evaluator | the publish chain: `git push origin <branch>` then `/sc:pr-submit --monitor 3` |
| boundary_crossed | persisted-state to publication (commit, push, pull request) |
| replay_command | none for a fix (no fix is built). For the unfixed behaviour the replay is the recorded sessions themselves |
| production_boundary_reach_proof | worker 881: `route` -> `escalate` at transcript L1426 (10:09:29), `mark` at L1455, commit L1516, push L1544/L1560, `sc:pr-submit` L1570, PR link L1641 (PR 1129). Worker 706: route -> `escalate` L5259 (13:01:24), commit L5332, push L5361-5390, `sc-pr-submit-protocol` L5444 (PR 1137). Real pushes and real pull requests, not a helper or a mock |
| forbidden_interpretation | "a plan package whose contract says `review_verdict: FAIL` is publishable" |
| negative_witness_command / result | accepted-substitute class `historical log`: the two transcript ranges above; result: the forbidden interpretation was accepted (the plans were published and merged as 1129, 1132, 1137) |
| positive_witness_command / result | ABSENT: no gate is built, so no fix-applied run exists |
| accepted_substitute_rationale | no literal revert is possible (the pre-fix behaviour is the current code); the recorded production sessions are the captured pre-fix replay |

Status: FAIL (NOT PROVEN). A green HC1 requires a positive witness through the real entrypoints (the launch-prompt step and `/sc:pr-submit` Wave 0) once the gate exists; the negative witness above is already in hand.
