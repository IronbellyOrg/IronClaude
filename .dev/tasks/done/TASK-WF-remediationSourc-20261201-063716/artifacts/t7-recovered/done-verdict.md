verdict: not_done
issue: IronbellyOrg/IronClaude#915
pr: 964
checked:
- [issue_body] issue 915 | five acceptance criteria: route, agent calls and files, failover and attribution, policy with effort and context limits, first models with the Decide module as first consumer
- [issue_comments] owner decisions D1 to D13, accuracy check, claim, closeout of pull request 935 | the earlier closeout left three items open; the owner note says the model list is for Decide's own stage one, not this issue's pilot
- [target_pr] PR #964 | live test of 30 agent-file calls at five effort levels; glm-5.4 refuses medium; the policy test now enforces accepted efforts; context windows not tested; 6 of 6 checks pass
- [linked_pr] PR #935 | agent-file route, policy boundaries and failover documentation
- [linked_pr] PR #960 | per-call Agent model refused at run time, agent-file route served the requested models, four-model pilot scored
- [other_pr] PR #947 | packaged glm-5.4 and qwen4-max data used by the effort test
- [timeline] closed and reopened events | none after the merge
criteria:
- [acceptance] Establish whether an agent call can carry a ccsession ID and implement the smallest supported route | delivered | PR #960: docs/reference/model-aliases.md; PR #935: tests/skills/test_model_alias_policy.py
- [acceptance] Agent calls and agent files can name tier IDs and named model IDs | partly | PR #960: docs/reference/model-aliases.md; PR #935: tests/skills/test_model_alias_policy.py
- [acceptance] Resolve and document how failover affects named IDs and how requested versus served is recorded | delivered | PR #935: docs/reference/model-aliases.md; PR #960: docs/reference/model-aliases.md
- [acceptance] Decide and test the alias-policy changes including model-specific effort and context constraints | partly | PR #964: tests/skills/test_model_alias_policy.py, docs/reference/model-aliases.md
- [acceptance] Choose the first 3 or 4 models and a few configurations for role evals with the Decide module as first consumer | partly | PR #960: docs/reference/model-aliases.md
reason: Agent files now call the requested gateway models and effort limits are enforced, but agent calls stay alias-only by a limit of the agent tool, context windows are untested, and the Decide module is not built.
