# SPEC: model selection with the smallest safe change

Status: proposed requirements, not approval to implement.
Date: 2026-11-27.
Lens: refactorer, reuse existing dispatch and keep transformations reversible.
Parent: issue 915, model selection support. Child: issue 916, agent-file migration.
Output scope: this file only. No source changes, launches, GitHub writes or staging.

## Decision and evidence boundary

Choose one existing ClaudeProcess child process per role for the first evaluation.
It already passes an arbitrary model string to the Claude CLI through --model.
Do not build another launcher, another model registry or a replacement Agent tool.
The native Agent-call model field cannot accept named ids on the tested build.
This proposal meets the selection goal through supported dispatch surfaces, not by changing that field.
Literal acceptance of ids by the native tool remains outside this repository's control.

FR-001: Accept a maintained named id or tier id in the engine's role selection input.
Keep native Agent-call aliases as a separate input type with their present constraints.
FR-002: Resolve a role once before launch and retain its requested id unchanged in the run record.
Translate picker ids to backend ids using existing ccsession alias rules, not string guesses.
FR-003: Preserve ordinary alias-based callers until the owner approves the production policy change.
No evaluator result alone authorizes migration of installed agents.

Assumptions: owner access is granted; availability still needs a real check.
The supplied research is evidence about the checkout and observations on 2026-11-27.
It is not proof that every live gateway model or route works today.
UNVERIFIED means no qualifying live proof was supplied or obtained for this proposal.
Conflicting older statements are superseded by the later Agent-call probe.
The launch brief's source-edit prohibition applies to this research, not the proposed future work.
No dates or model versions are inferred from training knowledge.

## 1. Failover and requested versus served

| Work | State supported by the supplied evidence | Effect |
|---|---|---|
| Named and tier fallback, issue 392 and merged change 481 | FINISHED | A named model goes first, then its best accessible tier |
| Immediate out-of-usage switching | FINISHED | Matches switch rules and parks the failed model |
| Other server-error handling | FINISHED | Third consecutive failure switches after parking |
| Image rejection, issue 737 and merged change 738 | FINISHED | Skips that model for this request without parking |
| Thinking-effort rejection, issue 517 and merged change 865 | FINISHED | Same request-local skip, no park |
| Tier 2b and member access, Coder issue 494 | FINISHED per research | Changes which fallback lists can apply |
| Served-model log | FINISHED | Reports backend model when the response contains it |
| Run-to-request-to-served join, issue 489 follow-up | NOT STARTED per research | Existing shared log cannot safely label concurrent runs |
| Model-policy hook, issues 546 and 551 | NOT STARTED, dropped | No enforcement or failover effect today |
| Dispatch support and agent migration, issues 915 and 916 | Proposal stage | No completed implementation established |

No relevant implementation is verified as IN PROGRESS by these sources.
Open issues mean outstanding work, not evidence that implementation has begun.
Coder issue 445 concerns the starting tier; its fix details remain UNVERIFIED.
Coder issue 477 concerns workspace routing, not model serving.
Muse Ember's live rollout from issue 523 remains UNVERIFIED despite reported closure.
Older member-access text omits Tier 2b; use current resolved access data, not that text.

FR-004: Record the named fallback rule at resolution time using current accessible tiers.
The best tier is the model's lowest list position, with ties going to the higher tier.
Snapshot the requested model first and that tier's remaining ordered candidates and windows.
Record explicit no-fallback forwarding for an id outside all accessible tiers.
FR-005: Preserve existing proxy switching, window checks and cooldown rules unchanged.
Repeated server failures park for 5 minutes, doubling to at most 60 minutes.
Out-of-usage parking uses Retry-After or the default hour; transport failures need not switch.
A request may skip its named model immediately if that model is already parked.
FR-006: Never describe a named id as a strict pin or a tier id as a single model.
No per-call failover-off setting was found in tier mode.
CCSESSION_TIERS=0 changes the entire mode and is not this evaluation's workaround.

FR-007: Retain run id, role, attempt, requested id, launch value, backend id mapping,
all observed served ids, exit result, timestamps, model-data digest and fallback snapshot.
Record unavailable or unknown evidence explicitly rather than filling it with the request value.
FR-008: Require attributable evidence for every scored role request, not just the final reply.
Compare normalized backend ids so a picker prefix does not create a false mismatch.
Any substituted request makes that role result INVALID-MODEL-SUBSTITUTION and unscored.
Missing or ambiguous served evidence makes it INVALID-MODEL-UNKNOWN and unscored.

Existing evidence is incomplete: the backend-reported model comes from an early response slice.
The proxy's successful-forwarding line records its choice, not independent backend confirmation.
Neither is currently joined to a run id; a timestamp-only join is insufficient under concurrency.
FR-009: First test one isolated proxy instance and log destination for a sequential pilot.
Isolation of port, process and log ownership is UNVERIFIED until demonstrated.
A child-only GW_PROXY_LOGFILE override does not reconfigure an already-running shared proxy.
If isolation cannot prove attribution, stop scoring and add request correlation in the existing proxy.
Do not create a separate logging service or claim that the current shared log is sufficient.

## 2. Alias-policy test impact and safe migration

The four checks do not all inspect the same surface.
| Existing check | Current effect | Required change |
|---|---|---|
| Frontmatter alias check | A new non-pin named or tier id fails; a changed pin fails exact equality | Accept maintained ids only on approved model-bearing surfaces; preserve three worker bindings |
| Tier-text allow-list check | A new tier string outside approved paths fails; named gateway ids do not trigger it | Admit only migrated files and necessary dispatch metadata, with reasons |
| Python full-id constant check | Native versioned ids fail in non-docstring constants, except existing exclusions; frontmatter is not inspected | Keep ids in maintained data; narrowly allow catalog-validated undated ids if code truly needs them |
| Markdown --model full-id check | Native versioned ids after --model or --models fail; frontmatter is not inspected | Allow catalog-validated undated native ids in approved dispatch examples; still reject dated ids |

A non-pin model: claude-gw-glm-5.3 fails only the first of these checks today.
A non-pin model: claude-gw-tier2 fails the first and second checks today.
A frontmatter model: claude-sonnet-5-5 fails the first, not the last two.
The current full-id regular expression matches undated native version ids too.
Changing its wording to 'dated' alone would not change its behavior.

FR-010: Reuse ccsession's maintained model data and alias generator as the id authority.
Reuse the engine's tier data for role selection; do not maintain a third list of model spellings.
A mismatch between model data and engine selection must fail validation with both versions recorded.
FR-011: Require every selected id to exist in the maintained catalog or supported alias set.
Catalog presence is a static check, not proof of service availability.
A named id must have the recorded fallback rule required by FR-004.
FR-012: Reject dated Anthropic model ids in production selection surfaces, including frontmatter.
Permit maintained undated native ids such as claude-sonnet-5-5 only where explicitly approved.
Test date-shaped suffixes separately from ordinary numeric version segments.
FR-013: Keep Agent-call values limited to the actual tool schema.
Frontmatter acceptance must not be reused as validation for native Agent-call arguments.
The tool allows fable today; the existing policy set omits it, so any inclusion needs an explicit test.
FR-014: Keep the three issue-worker tier bindings exact and documented during migration.
Keep the tier-text allow-list narrow; never allow the whole agents or skills tree merely for convenience.
Remove a migrated path exception when its last tier reference is removed.

FR-015: Add negative fixtures for unknown ids, dated ids, missing fallback records,
unauthorized tier strings, mismatched pins and unsupported native Agent-call inputs.
Retain compatibility fixtures for existing aliases, absent model fields and current worker pins.
FR-016: Update the audit-scanner assertion alongside its eventual migration and matching audit docs.
Keep reflect's alias-default assertion and launcher-export checks until their own approved change.
The existing reflect default is opus in the supplied context; do not inherit it into this pilot.
Other checks about retry variables, issue-chain defaults and obsolete ids remain active.

Safe migration order, each step independently shippable and revertable:
1. Add catalog-validation and dispatch tests using existing behavior; change no production selections.
   Revert by removing additive tests and validation not yet used by a consumer.
2. Add evidence capture and unavailable-result handling to the existing engine launch boundary.
   Keep named-id evaluation disabled by default; revert this isolated dispatch change.
3. Prove the existing process route using temporary run configuration and public fixtures.
   Revert by deleting that run configuration, with no installed agent changes.
4. Obtain owner policy approval, then add narrow policy-test acceptance and negative fixtures.
   Keep all old aliases valid; revert the acceptance change while production files are unchanged.
5. Migrate one agent and its callers, tests and docs together, then release that coherent batch.
   Revert the batch to its prior alias or inherited behavior without changing the dispatcher.
6. Repeat small batches, migrate the skill, sync development copies and verify packaging parity.
   Revert any batch separately; retire obsolete exceptions only after its consumers migrate.
Do not remove compatibility support until rollback no longer needs it.

## 3. Access and models that are not served

FR-017: Put selection checks in the shared engine dispatch boundary before ClaudeProcess starts.
Do not add a parser for agent frontmatter to ClaudeProcess or a new global policy hook.
Static policy tests validate files; the runtime boundary validates this runner's resolved selection.
FR-018: Resolve current model data, actual proxy model listing and usable tiers before role work.
Treat the owner's entitlement as granted, without silently changing the runner's identity or access.
A model absent from usable data or the live listing stops with E-TIER-UNAVAILABLE.
FR-019: Run a bounded text smoke request for each distinct selected id before scoring.
A listed id is not enough: service rejection, exhausted candidates or observed substitution
must stop this pilot with E-TIER-UNAVAILABLE rather than count as the requested model's success.
A transport timeout also stops this attempt, with its underlying diagnostic retained.
FR-020: Never replace an unavailable id with sonnet, haiku or another launcher alias.
Proxy failover may still occur internally; classify it, stop new scoring work and retain evidence.
A changed configuration requires a new explicitly selected run, never a hidden retry substitution.

## 4. Evaluation size and selected models

FR-021: Start with four models, not all 13 and not a full role combination matrix.
Use claude-gw-muse-wonder-1.0, claude-gw-gpt-6.1-sol,
claude-gw-muse-ember-1.0 and native claude-sonnet-5-5.
The first three come from the current provisional review panel; Sonnet is the Claude comparison.
Use runtime catalog mapping to confirm these picker spellings and any collision suffix.
Opus is neither a default nor an evaluation cell in this proposal.

FR-022: Freeze the existing Decide role prompts, five-card public fixture set and deterministic checks.
For this pilot, select one existing role, the judge, as the only role varied across configurations.
Judge-role wiring and a runnable Decide path remain UNVERIFIED; block the pilot if absent.
Do not implement the entire Decide module under issue 915 merely to satisfy this evaluation.
All other roles request native Sonnet 5.5, never the reflect CLI's implicit default.
| Configuration | Judge request | All other roles |
|---|---|---|
| C0 | Claude Sonnet 5.5 | Claude Sonnet 5.5 |
| C1 | Muse Wonder 1.0 | Claude Sonnet 5.5 |
| C2 | GPT-6.1 Sol | Claude Sonnet 5.5 |
| C3 | Muse Ember 1.0 | Claude Sonnet 5.5 |

FR-023: Run three repeats of four configurations: 4 x 3 = 12 scored-run attempts.
At five cards each that is 60 card evaluations, not 60 independent configurations.
If the existing five-role workflow makes 30 calls per run as the risk study assumes,
the conditional budget is 12 x 30 = 360 calls; measure the real count before spending it.
Four model smoke requests precede those runs, for 364 calls only under that 30-call assumption.
Mechanism probes are separate and must be reported, never hidden in the scored denominator.
Permit at most two owner-authorized replacement attempts; otherwise report an incomplete pilot.
FR-024: Report quality, failures, substitutions, latency, token use and measured cost separately.
Do not rank invalid attempts or use the judge's self-score as the sole quality measure.
Keep repeat order balanced and preserve effort settings; no automatic escalation to a larger model.
A winning judge configuration does not establish a winner for the other agent roles.

## 5. Mechanism selection and minimal route tests

FR-025: Use route (d), one claude -p --model <id> child per role, for the pilot.
Reuse ClaudeProcess's model argument, child environment, timeout and output handling.
Its existing command builder needs no model-specific branch for a gateway id.
This is the smallest supported route that avoids changing 50 agents and reaches four named models.
Historical raw-id process evidence exists; this gateway's four pilot models still need smoke tests.
Preserve role prompts and tool restrictions explicitly; a process is not an automatic subagent equivalent.
Use the existing restricted reviewer profile where appropriate; never adopt blanket permission bypass by default.

FR-026: Keep gateway dispatch separate from reflect's alias-only launch contract.
The gateway environment currently resolves seats with null launch values.
Do not put raw ids into reflect's sonnet/opus/haiku-only launch validation to bypass it.
Populate a process launch only for the new approved consumer and test existing reflect behavior unchanged.

| Route | Status and use | Smallest qualifying test |
|---|---|---|
| (a) Id on native Agent call | CLOSED on tested build | Existing named GLM probe already fails input validation before spawn; repeat only after a build/schema change |
| (b) Per-run alias remap | Existing launcher exports work; named remap for Agent calls UNVERIFIED | Fresh child, sonnet mapped to Wonder and haiku to Sol; invoke both aliases and audit both served ids |
| (c) Generated frontmatter | Documented full-id surface; gateway portability UNVERIFIED | One temporary project agent naming Wonder, spawn by name with no call-level model, audit served id |
| (d) Per-role CLI process | Selected, existing implementation and historical evidence | One bounded child per pilot id, require exit success, expected response and attributable served id |
| (e) CLAUDE_CODE_SUBAGENT_MODEL | Documented environment surface; gateway behavior UNVERIFIED | Fresh child with Wonder override, spawn without model, verify child served id and unchanged parent selection |

The probe proves a named id is refused locally, not refused by the gateway.
The enum also excludes tier ids, but a tier-id invocation itself was not executed: UNVERIFIED live test.
A newer build widening the schema is UNVERIFIED and not a dependency of the chosen route.
No repository shim can make the current native tool accept values outside its input schema.

FR-027: For route (b), set remaps on the fresh Claude child after ccsession's tier exports.
Do not edit the shared shell or workspace defaults; a later ccsession launch may overwrite remaps.
Repeat the sonnet test under a Sonnet parent to expose the documented family-inheritance caveat.
Use only sonnet and haiku as controlled aliases, limiting this fallback to two mapped models per child.
The theoretical third remappable alias is opus; this pilot deliberately does not use it.
FR-028: For route (c), write generated agents only in an isolated run directory outside source.
Copy existing role content and change only model selection; preserve tool and effort restrictions.
Test discovery and clean removal; do not pass a call-level alias that overrides frontmatter.
FR-029: For route (e), test normal precedence against one explicitly modeled agent.
Separately test CLAUDE_CODE_SUBAGENT_MODEL_FORCE if needed, including suppression of call overrides.
A global child override selects one model for that child's subagents, not heterogeneous roles.
Never assume that it changes the parent model or that FORCE is harmless to worker tier pins.
FR-030: Use (c) only if native subagent behavior is essential and its probe passes.
Use (b) only for existing alias callers in fresh isolated runs that fit the two-alias limit.
Use (e) only for a uniform-model run after precedence proof; it is not a four-seat dispatcher.
Do not automatically fall back between routes after an availability failure.
Each candidate test must capture launch input, tool/schema outcome, exit, served evidence and cleanup.
Unknown evidence means that route stays UNVERIFIED, not that another model may answer instead.

## 6. Agent refactor, issue 916

FR-031: Treat 50 agents as the inventory, not 51; README.md is not an agent.
Partition it as 12 sonnet + 2 opus + 3 tier-pinned + 33 without model = 50.
Include the sc-bare-review skill as an additional model-bearing surface, not a 51st agent.
The existing plugin workflow-reviser mirror must remain consistent with its source.
FR-032: Obtain owner decisions in chat before changing production assignments:
1. Confirm which part of the prior alias-only decision is reversed and whether non-ccsession use must remain supported.
2. Choose named-first versus tier-ladder intent for each role, including the 33 inherited agents.
3. Approve replacements for auggie-reviewer and eval-suite-author, currently the two opus agents.
4. Approve whether sc-bare-review follows its caller or receives an explicit maintained id.
5. Accept the substitute-invalid evaluation rule and the proposed small pilot budget.
Do not treat this proposal or an issue description as an answer to those decisions.
Recommend a verified Sonnet option for the two opus agents, pending owner approval and role checks.
Do not silently preserve an Opus default through a tier1a replacement.

FR-033: Reuse the three existing worker pins unchanged as compatibility controls first.
Next migrate one sonnet-pinned agent, then the remaining 11 in small caller-complete batches.
Migrate the two opus agents only after their explicit decisions and role smoke checks.
Migrate the 33 inherited agents last because adding a model changes caller-dependent behavior.
Group them by real caller and permitted tools, not by alphabetical filename.
Migrate sc-bare-review with its caller and align the plugin mirror in the same relevant batch.
FR-034: Inventory call-level model overrides before each batch; remove only overrides that would defeat the approved frontmatter choice.
A migrated frontmatter id is not effective if every caller still overrides it with sonnet.
FR-035: Count and reconcile every agent after migration; no unexplained missing model fields.
If the owner retains inheritance for some roles, record those exceptions and revise the all-ids acceptance target explicitly.
Preserve current effort settings unless a separate tested change is approved.
Do not remove issue-worker-t3's low effort merely because request-local fallback now exists.

## Parent/sub-issue split

Issue 915 owns resolution inputs, maintained-id validation, the selected existing dispatch route,
availability errors, requested/served evidence, bounded mechanism probes and the small evaluation.
It also owns the narrow policy acceptance needed before any production file can migrate.
It does not promise a change to Claude Code's native Agent schema.
Issue 916 depends on that support and owner decisions; it owns the 50-agent inventory,
caller overrides, role assignments, sc-bare-review, mirrors, matching docs and migration checks.
Keep Decide's implementation and broad model comparisons outside both issues unless separately authorized.
Do not restart the dropped model-policy hook or add an independent launcher framework.

## Non-functional requirements and acceptance

NFR-001: Keep existing alias callers and reflect behavior unchanged until their explicit migration.
NFR-002: Reuse ClaudeProcess and ccsession data; add no dependency, registry service or duplicate launcher.
NFR-003: Make each migration batch revertable without deleting run evidence or changing tier semantics.
NFR-004: Keep credentials, request bodies and private evidence out of logs; evaluate only approved public fixtures.
NFR-005: Require timeouts, normal permission controls and cleanup for every temporary child and agent file.
NFR-006: Store data digests and actual served observations so an audit does not depend on mutable tier text.
NFR-007: Run model-policy, process, launcher and affected caller tests before each relevant release batch.
Sync development copies through the existing process; never stage generated .claude mirrors.
NFR-008: Report attempted, valid, invalid and unavailable counts separately; no successful-run-only summaries.

Acceptance requires all four smoke checks, accountable served evidence and the 12-attempt pilot report.
Issue 916 completion additionally requires all 50 inventory rows and the skill to have approved outcomes.
This document does not claim those gates have run.

## Risks

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Shared-log attribution credits another model | High | High | Prove isolated evidence first; otherwise add correlation before scoring |
| Named-id failover silently changes the evaluated model | Medium | High | Compare every served request, invalidate substitution and stop new work |
| Process route loses subagent tools or role behavior | Medium | High | Preserve prompts and restrictions; probe one real role before the pilot |
| Policy relaxation admits arbitrary or dated ids | Medium | High | Catalog membership, narrow exceptions and negative fixtures |
| Inheritance migration changes 33 callers unexpectedly | High | High | Migrate last, inspect overrides and ship small revertable batches |
| Model listing or rollout is stale | Medium | Medium | Snapshot current data and require real smoke success |
| Scope grows into a new execution framework | Medium | Medium | Reuse existing process helper; defer unneeded routes and full matrices |

## Evidence locations and remaining unknowns

All six supplied source documents were read in full; the probe supersedes their earlier uncertainty about route (a).
Directly checked source also includes the policy test, launcher export block and ClaudeProcess command/environment code.
Source anchors, deliberately without potentially stale line numbers:
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_model_alias_policy.py
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/pipeline/process.py
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/ccsession-tag/ccsession
- /home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/reference/model-aliases.md
UNVERIFIED: current live service inventory, Ember rollout, evidence isolation, backend identity fidelity,
Decide judge readiness, named alias remaps, generated-agent portability and environment-override precedence.
Skipped deliberately: full model matrix, new launcher, new policy hook and production edits.
The principal remaining risk is scoring a model without proof that it served the request.
