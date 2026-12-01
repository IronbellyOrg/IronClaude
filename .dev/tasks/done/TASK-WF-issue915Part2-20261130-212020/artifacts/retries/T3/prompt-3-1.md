eb7d022f236fe2aa04072a4fc1c6afb8a2234661
Review one task for spec compliance.

Task brief: ## Task 3: Replace the Agent-call limit text of the reference page with the verified facts

Depends on: Task 2

In `docs/reference/model-aliases.md`, rewrite the section "Agent-call limit and agent-file route" (starts at line 60) so that it states, from `.dev/issues/915/part2/probe-evidence.md`: the Agent-call `model` parameter refuses a tier or named id at run time (`InputValidationError`, 2026-11-30); the agent-file route works only when the file exists before the session starts, because a call made in the same turn that wrote the file said the type was not found (the type was listed at the next turn boundary of the same session; state exactly what was observed and when, from `.dev/issues/915/part2/in-session-sol1m.md`); six scratch types (one alias, one tier id, four named ids) were discovered and answered from a fresh session; the proxy log showed each named request served by the requested model with attribution by time order only; and a model that is in no tier (`muse-ember-1.0`) was forwarded and served for this user on 2026-11-30 (one observation, not a guarantee for other users). Remove the sentences "A named or tier ID is excluded by that schema; no invalid-schema call was sent", "The route is documented, not proved to deliver a named backend", and the sentence saying fresh scratch launches returned type-not-found. Update the paragraph "A named request outside every allowed tier ..." so it no longer says acceptance is UNVERIFIED but cites the single observation. Re-check every claim that pull request 935 put on this page about the route against `.dev/issues/915/part2/probe-evidence.md` and the Task 2 results, and correct each wrong one: at least the steps of the route (the file must exist before the session starts, so "once the type is discoverable" needs the start condition), the statement that ordinary agent frontmatter may end a model id in `[1m]` (checked by the `issue915-probe-sol1m` row of Task 2; reword it if the row shows otherwise), and the statement that maintained named ids come only from tier rows (a model in no tier was served, but the policy test still rejects such an id in `src/superclaude/agents/`; say both, and say the owner decides whether to widen it). Record each correction in a short list under the section heading "Corrections to the route of pull request 935". Keep the allow-list, the owner decisions table and the failover section as they are, keep the three export lines that `test_mapping_document_states_the_exports_and_tiers_exist` looks for, and keep the one line that says the Agent-call parameter "takes the aliases" with exactly the backticked words `sonnet`, `opus`, `haiku` and `fable` (plus `model`, `inherit`): `tests/skills/test_implement_launch_alias.py::test_alias_set_matches_doc` reads it. Put the new run-time refusal and discovery facts in separate sentences, not on that line.

Acceptance criteria:
- `grep -n "no invalid-schema call was sent" docs/reference/model-aliases.md` finds nothing, and the page names the discovery wall and the Ember observation with its date. [T3.AC1]
- `uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_implement_launch_alias.py -q` passes. [T3.AC2]
- The page does not say that a skill or command may carry a model id, and it keeps the sentence "A named ID is not a pin" and says nowhere that a named id pins a backend. [T3.AC3]
- The list "Corrections to the route of pull request 935" names each claim that changed, with the old wording, the new wording and the evidence file that supports it; a claim found right is listed as confirmed. [T3.AC4]
Global constraints: ## Constraints

- Do not change skill or command frontmatter, the 32 agents without a `model:` line, the 14 alias agents, reflect's default model, `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md`, `src/superclaude/cli/review/data/review-tiers.default.json`, the proxy or the launcher.
- No headless `claude -p`, no direct HTTP to the gateway, no environment remap. Pilot calls come only from `Agent(subagent_type=...)` in a fresh terminal session started with `orca agent launch --surface terminal`.
- Scratch agent files `.claude/agents/issue915-probe-{base,tier,sol,terra,wonder,ember,sol1m}.md` are gitignored: never stage them, and remove them at the end of Task 2. Every file a test needs is written BEFORE the fresh session starts; a type that is missing in that session is a defect of the setup to fix and rerun, never a result.
- Owner direction of 2026-11-30 (Clay): every model is called through the gateway, and the proof of a call is the proxy log line `RESPONSE backend served model=<native id>` matching the requested model. "INVALID, unscored" is a failure, not a result: an INVALID row is diagnosed, the cause fixed and the pilot rerun (at most 2 reruns of the whole pilot); if a row is still INVALID after that, stop and report a blocker to the supervising session instead of recording it as a finding. Nothing is pushed and no pull request is opened until Task 2 shows the local end-to-end run working.
- Discovery observed on 2026-11-30: a call in the same turn that wrote an agent file said the type was not found; the type was listed as available at the next turn boundary of the same running session. So the wall is "not visible until the next turn", not "never loads". The pilot still runs from a fresh session as directed, and Task 3 states the observed rule exactly (including the one in-session call in `.dev/issues/915/part2/in-session-sol1m.md`), not the stronger claim.
- The route documented in merged pull request 935 (`docs/reference/model-aliases.md`, section "Agent-call limit and agent-file route", and the allow-list text) is re-checked against the real result in Task 3 and every wrong claim is corrected.
- No test is added: the verified facts are behaviour of Claude Code and the gateway, not of repository code, and the existing policy test already allows tier and named ids in agent files. The existing test file must still pass after the docs edits.
- The Decide module (issue 917) is not built. The pilot uses the grader role of Decide as a stand-in on fixed synthetic cards; the docs and the pull request say so.
Start sha: eb7d022f236fe2aa04072a4fc1c6afb8a2234661
Diff against the start snapshot: New untracked evidence files (restored after the revert): .dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/probe/{probe-evidence.md,in-session-sol1m.md,smoke-proxy-window.log,smoke-results.json,smoke-results.md}. Pilot evidence from Task 2: .dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/run2/ (raw/calls.jsonl, proxy-window.log, results.md) and .dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/results.md.

== git diff of docs/reference/model-aliases.md against the start snapshot ==
diff --git a/docs/reference/model-aliases.md b/docs/reference/model-aliases.md
index 0ca039942..7a9214d68 100644
--- a/docs/reference/model-aliases.md
+++ b/docs/reference/model-aliases.md
@@ -32,7 +32,7 @@ The [model-policy test](../../tests/skills/test_model_alias_policy.py) enforces
 
 - Skill and command `model:` frontmatter remains `opus`, `sonnet`, `haiku` or `inherit`. Existing per-call alias exceptions stay. A missing model field is still skipped; issue #916 owns migration, not this documentation change.
 - Ordinary agent frontmatter may also use a known tier picker ID or maintained named picker ID, optionally ending in `[1m]`. Unknown names/tiers and raw native IDs fail. Exact worker and owner pins below take precedence.
-- Known tier names come from packaged [ccsession-models.json](../../src/superclaude/skills/ccsession-tag/ccsession-models.json). Maintained named IDs come from the gateway-tier rows of packaged review data, in file order, through `assign_aliases`. Review seats, image-picker entries and display metadata do not add agent IDs. This static allowance establishes neither workspace access nor gateway availability.
+- Known tier names come from packaged [ccsession-models.json](../../src/superclaude/skills/ccsession-tag/ccsession-models.json). Maintained named IDs come from the gateway-tier rows of packaged review data, in file order, through `assign_aliases`. Review seats, image-picker entries and display metadata do not add agent IDs. This static allowance establishes neither workspace access nor gateway availability. A model outside those rows can still be served (see "What was observed on 2026-11-30"), but the policy test rejects such an ID in `src/superclaude/agents/`; widening it is an owner decision, not made here.
 - `MODEL_ID_LOCATIONS` permits tier and named gateway text in `src/superclaude/agents/` and `src/superclaude/cli/review/data/`. Its `src/superclaude/cli/eval/slots/` entry is an **UNVERIFIED conditional reserve**, only if slot data later ships there; the folder need not exist. No shipped eval framework is inferred from that reserve.
 - The text scanner covers the existing `agents`, `commands`, `skills`, `cli`, `hooks` and `core` subtrees and listed text suffixes. Gateway-ID text outside approved folders or retained launcher/protocol exceptions fails; trailing-slash folder boundaries reject neighboring names such as `data.json` and `slots-extra/`.
 - Existing Python native-ID selection, Markdown native-ID model-flag, reflect alias/default, cleanup-audit pin and issue-chain alias guards remain unchanged.
@@ -59,21 +59,52 @@ These short quotes record the decisions, not new approvals. PR #935 shipped the
 
 ## Agent-call limit and agent-file route
 
-The exposed Agent-call `model` parameter takes the aliases `sonnet`, `opus`, `haiku` or `fable` in the 2026-11-29 schema probe. A named or tier ID is excluded by that schema; no invalid-schema call was sent. This enum does not expand the repository's alias-only skill/command frontmatter policy.
+The exposed Agent-call `model` parameter takes the aliases `sonnet`, `opus`, `haiku` or `fable` (schema read on 2026-11-29, refused at run time on 2026-11-30; see below).
 
-The [subagent documentation](https://code.claude.com/docs/en/sub-agents) permits a full model ID in an agent definition. The route uses an authored project file, not generated files or remapped aliases:
+On 2026-11-30 an Agent call with `model: "claude-gw-tier2"` was refused before any agent started, with `InputValidationError: Invalid option: expected one of "sonnet"|"opus"|"haiku"|"fable"`. A tier ID or a named ID therefore cannot ride on a per-call `model`, and per-call IDs stay alias-only. This enum does not expand the repository's alias-only skill/command frontmatter policy.
 
-1. Create `.claude/agents/<name>.md` with matching `name:` and a literal maintained picker ID in `model:`, for example `model: claude-gw-tier2`. Include the normal instructions and tool limits.
-2. Once the type is discoverable, call `Agent(subagent_type="<name>", prompt="...")` **without** a `model` argument. People author the file; skills and agents select that same type. Existing alias calls are unchanged.
-3. A per-call model overrides frontmatter, so omit it for this route. Environment overrides and installed model-setting spawn hooks also need checking when diagnosing a mismatch. No environment remap or headless subprocess is part of this route.
+The [subagent documentation](https://code.claude.com/docs/en/sub-agents) permits a full model ID in an agent definition, and that is the supported route. It uses an authored project file, not generated files or remapped aliases:
 
-The route is documented, not proved to deliver a named backend. Issue #915's fresh tier/named scratch launches returned type-not-found; existing issue-worker calls demonstrated only frontend acceptance of known tier-pinned definitions. Neither establishes served identity. Check discovery and availability in the running session, not just file existence. The issue #915 pilot was unscored; no dispatcher or eval framework was built by it. Historical [issue #384](https://github.com/IronbellyOrg/IronClaude/issues/384) alias-frontmatter/command-line probes likewise do not prove current Agent-call backend identity.
+1. Create `.claude/agents/<name>.md` with matching `name:` and a literal maintained picker ID in `model:`, for example `model: claude-gw-tier2`. Include the normal instructions and tool limits. Write the file before the session starts. On 2026-11-30 a call in the turn that wrote the file said the type was not found, and the same running session listed it at its next turn (see "What was observed on 2026-11-30").
+2. Call `Agent(subagent_type="<name>", prompt="...")` **without** a `model` argument. People author the file; skills and agents select that same type. Existing alias calls are unchanged.
+3. A per-call model overrides frontmatter, so omit it for this route. Environment overrides and installed model-setting spawn hooks also need checking when diagnosing a mismatch; `CLAUDE_CODE_SUBAGENT_MODEL` was not set in the parent session on 2026-11-30, and the child sessions inherit that environment (not inspected separately; `artifacts/probe/in-session-sol1m.md`, "Further observations"). No environment remap or headless subprocess is part of this route.
+
+### What was observed on 2026-11-30
+
+These are observations from issue #915 part 2, made through the agent-file route only (no `claude -p`, no direct HTTP, no environment remap). The evidence is in the plan package `TASK-WF-issue915Part2-20261130-212020` (`artifacts/probe/` for the probes, `artifacts/pilot/` for the pilot and its proxy log windows).
+
+- **Discovery.** A call made in the same turn that wrote the file said `Agent type ... not found`. The same running session listed the new type at its next turn, and dropped the deleted types at the turn after their files were deleted (`artifacts/probe/in-session-sol1m.md`). Three fresh terminal sessions (the probe, pilot run 1 and pilot run 2), each started with `orca agent launch --surface terminal` after the files existed, found every scratch type they used and answered every call.
+- **Served model.** For each named-ID call the proxy log showed `REQUEST alias=<picker id> -> real=<native id>`, then `RESPONSE backend served model=<native id>` with the requested native model, then a `TIER ...: ... -> <native id>; answered status=200` line. Models: `gpt-6.1-sol`, `gpt-6.1-terra`, `muse-wonder-1.0`. A tier ID (`claude-gw-tier2`) was served by the first model of tier 2, `gpt-6.1-sol`. The `sonnet` alias baseline was served by `claude-sonnet-5-5`, but its log lines look the same as the session's own traffic, so it is attributed, not proved.
+- **`[1m]` suffix.** `model: claude-gw-gpt-6.1-sol[1m]` in an agent file was accepted and served by `gpt-6.1-sol`. The proxy strips the suffix before it logs, so the log cannot show that the suffix was sent; only the accepted file and the served model are evidenced.
+- **A model in no tier.** `claude-gw-muse-ember-1.0` is in no allowed tier of this workspace. It was forwarded and served by `muse-ember-1.0`, with no `TIER` line, for the workspace owner on 2026-11-30. This is one observation for one user, not a guarantee for other users or other gateway states.
+- **Attribution limit.** The log has no request id and is shared with other sessions. Rows were matched by time order from one call at a time, requiring exactly one `REQUEST` line in the call's window. That is consistent evidence, not proof.
+
+### Corrections to the route of pull request 935
+
+Pull request #935 documented the route before any run showed which model served a call. Compared with the observations above:
+
+Evidence files are in the plan package `TASK-WF-issue915Part2-20261130-212020`, under `artifacts/`.
+
+| Old wording (pull request #935) | New wording or result | Evidence file |
+|---|---|---|
+| "A named or tier ID is excluded by that schema" (the rest of that sentence said no schema-breaking call had been sent) | Changed: "was refused before any agent started, with `InputValidationError`". Per-call IDs stay alias-only (confirmed). | `probe/probe-evidence.md` (Fact 1) |
+| Route step 2: "Once the type is discoverable, call `Agent(subagent_type=...)` ..." | Changed: "Write the file before the session starts. On 2026-11-30 a call in the turn that wrote the file said the type was not found, and the same running session listed it at its next turn." | `probe/in-session-sol1m.md`; `probe/smoke-results.md` |
+| "The route is documented, not proved to deliver a named backend." | Changed: the route served the requested model for three named IDs, one tier ID and one `[1m]` ID, matched to the proxy log by time order only. | `pilot/run2/results.md`; `probe/smoke-proxy-window.log` |
+| "Issue #915's fresh tier/named scratch launches returned type-not-found." | Removed. The cause of part 1's not-found results was not established. On 2026-11-30 a call made in the same turn that wrote the agent file said the type was not found, and the same session listed the type at its next turn. | `probe/in-session-sol1m.md` |
+| "existing issue-worker calls demonstrated only frontend acceptance of known tier-pinned definitions. Neither establishes served identity." and "The issue #915 pilot was unscored" | Changed: in part 2 the proxy log showed the served model for each named request (time order only), and the part 2 pilot ran from a fresh session with every row VALID; no dispatcher or eval framework was built. | `pilot/run2/results.md` |
+| "Check discovery and availability in the running session, not just file existence." | Confirmed: a type written in a turn is not callable in that turn. | `probe/in-session-sol1m.md` |
+| "optionally ending in `[1m]`" (agent frontmatter) | Confirmed for a named ID: accepted and served by `gpt-6.1-sol`. The proxy strips the suffix before it logs, so the log cannot show it. | `pilot/run2/results.md` (the `issue915-probe-sol1m` row) |
+| "The issue #915 probe could not observe excluded-tier acceptance; it remains **UNVERIFIED**." | Changed: `claude-gw-muse-ember-1.0` (in no tier) was served on 2026-11-30, one observation. | `probe/probe-evidence.md` (Fact 3, the `ember` row); `probe/smoke-proxy-window.log` |
+| "Maintained named IDs come from the gateway-tier rows of packaged review data" | Unchanged as policy, incomplete as a fact: a model outside those rows can be served, and the policy test rejects such an ID in `src/superclaude/agents/`. Widening it is an owner decision, not made here. | `probe/probe-evidence.md`; `tests/skills/test_model_alias_policy.py` (the `muse-ember-1.0` assertion) |
+| "A **named ID is not a pin**" and "Production accepts silent failover." | Not retested. No failover or substitution appeared in the pilot's named requests. | `pilot/run2/proxy-window.log` |
+
+Historical [issue #384](https://github.com/IronbellyOrg/IronClaude/issues/384) alias-frontmatter and command-line probes still do not prove current Agent-call backend identity.
 
 ## Named requests, failover and evaluation attribution
 
 A **named ID is not a pin**. In [local-gateway-alias-proxy.py](../../src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py), `named_fallback` chooses the allowed tier where the requested native model has the best position, breaking ties by tier number and suffix. It tries that model first, then the other unique models in that tier. Production accepts silent failover.
 
-A named request outside every allowed tier has no local tier fallback and reaches ordinary forwarding. This is not proof the downstream gateway accepts it. The issue #915 probe could not observe excluded-tier acceptance; it remains **UNVERIFIED**. Configured membership, picker listing and an attributable successful response are separate evidence.
+A named request outside every allowed tier has no local tier fallback and reaches ordinary forwarding. One such request, `claude-gw-muse-ember-1.0`, was served on 2026-11-30 (see "What was observed on 2026-11-30"); that is a single observation, not proof the downstream gateway accepts it for every user. Configured membership, picker listing and an attributable successful response are separate evidence.
 
 ### When the proxy tries another model
 

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/reference/model-aliases.md b/docs/reference/model-aliases.md
index 1c152b10a..7a9214d68 100644
--- a/docs/reference/model-aliases.md
+++ b/docs/reference/model-aliases.md
@@ -65,7 +65,7 @@ On 2026-11-30 an Agent call with `model: "claude-gw-tier2"` was refused before a
 
 The [subagent documentation](https://code.claude.com/docs/en/sub-agents) permits a full model ID in an agent definition, and that is the supported route. It uses an authored project file, not generated files or remapped aliases:
 
-1. Create `.claude/agents/<name>.md` with matching `name:` and a literal maintained picker ID in `model:`, for example `model: claude-gw-tier2`. Include the normal instructions and tool limits. Write the file before the session starts. A running session lists a new type from its next turn on, never in the turn that wrote it (see "What was observed on 2026-11-30").
+1. Create `.claude/agents/<name>.md` with matching `name:` and a literal maintained picker ID in `model:`, for example `model: claude-gw-tier2`. Include the normal instructions and tool limits. Write the file before the session starts. On 2026-11-30 a call in the turn that wrote the file said the type was not found, and the same running session listed it at its next turn (see "What was observed on 2026-11-30").
 2. Call `Agent(subagent_type="<name>", prompt="...")` **without** a `model` argument. People author the file; skills and agents select that same type. Existing alias calls are unchanged.
 3. A per-call model overrides frontmatter, so omit it for this route. Environment overrides and installed model-setting spawn hooks also need checking when diagnosing a mismatch; `CLAUDE_CODE_SUBAGENT_MODEL` was not set in the parent session on 2026-11-30, and the child sessions inherit that environment (not inspected separately; `artifacts/probe/in-session-sol1m.md`, "Further observations"). No environment remap or headless subprocess is part of this route.
 
@@ -81,15 +81,18 @@ These are observations from issue #915 part 2, made through the agent-file route
 
 ### Corrections to the route of pull request 935
 
-Pull request #935 documented the route before any live check. Compared with the observations above:
+Pull request #935 documented the route before any run showed which model served a call. Compared with the observations above:
 
 Evidence files are in the plan package `TASK-WF-issue915Part2-20261130-212020`, under `artifacts/`.
 
 | Old wording (pull request #935) | New wording or result | Evidence file |
 |---|---|---|
 | "A named or tier ID is excluded by that schema" (the rest of that sentence said no schema-breaking call had been sent) | Changed: "was refused before any agent started, with `InputValidationError`". Per-call IDs stay alias-only (confirmed). | `probe/probe-evidence.md` (Fact 1) |
-| Route step 2: "Once the type is discoverable, call `Agent(subagent_type=...)` ..." | Changed: "Write the file before the session starts. A running session lists a new type from its next turn on, never in the turn that wrote it." | `probe/in-session-sol1m.md`; `probe/smoke-results.md` |
-| "The route is documented, not proved to deliver a named backend." and "Issue #915's fresh tier/named scratch launches returned type-not-found." | Changed: the not-found was a same-turn call. The route served the requested model for three named IDs, one tier ID and one `[1m]` ID. | `pilot/run2/results.md`; `probe/smoke-proxy-window.log` |
+| Route step 2: "Once the type is discoverable, call `Agent(subagent_type=...)` ..." | Changed: "Write the file before the session starts. On 2026-11-30 a call in the turn that wrote the file said the type was not found, and the same running session listed it at its next turn." | `probe/in-session-sol1m.md`; `probe/smoke-results.md` |
+| "The route is documented, not proved to deliver a named backend." | Changed: the route served the requested model for three named IDs, one tier ID and one `[1m]` ID, matched to the proxy log by time order only. | `pilot/run2/results.md`; `probe/smoke-proxy-window.log` |
+| "Issue #915's fresh tier/named scratch launches returned type-not-found." | Removed. The cause of part 1's not-found results was not established. On 2026-11-30 a call made in the same turn that wrote the agent file said the type was not found, and the same session listed the type at its next turn. | `probe/in-session-sol1m.md` |
+| "existing issue-worker calls demonstrated only frontend acceptance of known tier-pinned definitions. Neither establishes served identity." and "The issue #915 pilot was unscored" | Changed: in part 2 the proxy log showed the served model for each named request (time order only), and the part 2 pilot ran from a fresh session with every row VALID; no dispatcher or eval framework was built. | `pilot/run2/results.md` |
+| "Check discovery and availability in the running session, not just file existence." | Confirmed: a type written in a turn is not callable in that turn. | `probe/in-session-sol1m.md` |
 | "optionally ending in `[1m]`" (agent frontmatter) | Confirmed for a named ID: accepted and served by `gpt-6.1-sol`. The proxy strips the suffix before it logs, so the log cannot show it. | `pilot/run2/results.md` (the `issue915-probe-sol1m` row) |
 | "The issue #915 probe could not observe excluded-tier acceptance; it remains **UNVERIFIED**." | Changed: `claude-gw-muse-ember-1.0` (in no tier) was served on 2026-11-30, one observation. | `probe/probe-evidence.md` (Fact 3, the `ember` row); `probe/smoke-proxy-window.log` |
 | "Maintained named IDs come from the gateway-tier rows of packaged review data" | Unchanged as policy, incomplete as a fact: a model outside those rows can be served, and the policy test rejects such an ID in `src/superclaude/agents/`. Widening it is an owner decision, not made here. | `probe/probe-evidence.md`; `tests/skills/test_model_alias_policy.py` (the `muse-ember-1.0` assertion) |

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T3.AC4 at=docs/reference/model-aliases.md:86-94 anchor="with the old wording, the new wording and the evidence file that supports it" chk=y,n,n,n family=ac4-table fix=add an Evidence file column with one named file per row and quote the old and new wording in the cells first=start origin=new: the corrections table has only the columns Claim and Result; no row names an evidence file; rows paraphrase the old wording and some give no new wording.
F2.1 sev=blocking trigger=B1 ac=T3.AC4 at=docs/reference/model-aliases.md:92 anchor="the evidence file that supports it" chk=y,n,n,n family=pr935-history fix=drop the cause "the not-found was a same-turn call" for the part-1 launches; say a call in the turn that wrote the file gives not-found and that the cause of part 1's results was not established first=A1 origin=late: row 3 of the corrections table states a cause for the not-found that PR 935 reported; the cited evidence shows only that the requested model was served; the same-turn timing was seen in this session, nothing ties it to the part-1 launches.
F2.2 sev=blocking trigger=B2 ac=T3.AC4 at=docs/reference/model-aliases.md:84 anchor=docs/reference/model-aliases.md:92 chk=n,y,n,n family=pr935-history fix=reword "documented the route before any live check" to "documented the route before any run showed which model served a call" first=A1 origin=late: the lead-in says PR 935 had no live check, while the old wording quoted at line 92 reports live launches and issue-worker calls.

Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
