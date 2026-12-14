Owner answers for decisions D2 to D10 of the brainstorm on this issue, recorded from the owner's chat answers of 2026-11-27 (D1 and the access override are already recorded in the earlier comment on this issue, so they are not repeated here). The list of decisions is the "Owner decisions list" section of `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/merged-requirements.md` (a local file, not committed).

| ID | Owner answer | How it was read |
|---|---|---|
| D2 | Yes, `muse-ember-1.0` exists. | It stays in stage one. The pilot's smoke call still runs; an unserved Ember stops the plan and restarts it with 3 models. |
| D3 | Second option: the 32 agents with no `model:` line keep inheriting and get an explicit `model: inherit` line. | A completeness test can then enforce 49 explicit outcomes. Migrating any of the 32 is not approved. |
| D4 | A: production accepts failover silently. | Named ids are no stronger than aliases in production. Eval runs still stop on substitution (D9). |
| D5 | Yes; "I don't care about breaking anyone outside the gateway." | Read broadly: general shipped agents may require the gateway. The D4 and D5 gates on issue 916 are cleared. |
| D6 | b: keep `opus` as owner-approved exceptions. | Applied to both `auggie-reviewer` and `eval-suite-author`. `/sc:auggie-review --revagent sonnet` still overrides per run. |
| D7 | Follow the caller. | `sc-bare-review` keeps its alias (`model: sonnet`) and its plugin mirror stays equal. No edit. |
| D8 | No. | Undated native ids appear only as the `--model` argument inside eval code, never in files. |
| D9 | Yes, accepted; the pilot may run. | The stop rule (an unserved, substituted or unknown answer stops new scoring) and the budget of 364 calls (ceiling 424) stand. |
| D10 | Keep the pin map. | The three `issue-worker` tier pins stay as exact matches with their tests and the `E-TIER-UNAVAILABLE` stop rule. |

Not yet answered: D11 (reflect's default model), D12 (per-call aliases inside skills) and D13 (named id first or tier ladder). The agent does not hold answers for them.
