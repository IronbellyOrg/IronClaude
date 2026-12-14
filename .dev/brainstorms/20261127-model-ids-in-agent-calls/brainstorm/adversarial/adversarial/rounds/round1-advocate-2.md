# Round 1 advocate: Variant 2, refactorer

## Position summary

Use V2's existing-process route, owner-approval order and fail-closed evidence rules as the backbone, then add V3's sharper acceptance tests and deployment warning. This best fits the owner's small first evaluation and eventual all-agent migration without pretending the native Agent schema can be changed here (Brief, Constraints and Problem Statement; Probe, Result; V2 FR-025, FR-032 to FR-035).

### Citation keys

Every key below identifies a full source path; subsequent citations name its section or requirement, not an unverified source line.
- V1: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/adversarial/adversarial/variant-1-sonnet-architect.md
- V2: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/adversarial/adversarial/variant-2-haiku-refactorer.md
- V3: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/adversarial/adversarial/variant-3-sonnet-qa.md
- Diff: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/adversarial/adversarial/diff-analysis.md
- Context: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/enrichment/codebase-context.md
- Failover: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/enrichment/failover-research.md
- Probe: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/enrichment/agent-call-probe.md
- Brief: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/seed-brief.md
- Process: /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/pipeline/process.py
- Tier rule: /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-issue-protocol/refs/tiers.md

## Steelman

### V1, architect

V1's strongest argument is that humans, skills and Python callers should ask one shared selection interface rather than each interpret model strings themselves. Its P1 to P5, resolver table and N1 to N8 give selection, validation and records a common contract; Option R also identifies the real maintenance cost of repeatedly editing installed agents (V1 sections 1, 3.3 and 8.3). This directly serves the Brief's requirement that the result work for humans and other skills. I support that common contract, V1's separate requested and launched values, and its deterministic log-parser test, even though a new hand-kept catalog is not the smallest way to obtain them (V1 FR-002, NFR-001; Context sections 4 and 5).

### V3, QA

V3's strongest argument is that selection is not finished until wrong ids, precedence, effort, unavailable service and deployment outside the gateway have observable outcomes. Its section 2.4 edge cases, FR-052 named-id adoption gate and section 6.2 deployment warning cover failures a successful process launch alone misses (Context sections 4 and 6; Tier rule, E-TIER-UNAVAILABLE). V3 is better than V2 at spelling out test inputs and expected failures, and its deployment warning deserves to be a mandatory migration gate, not just an owner question (V3 sections 2.4, 6.2 and 8; V2 FR-032.1).

## Strengths claimed

1. **Reuse before another registry.** V2 FR-010 says "do not maintain a third list of model spellings" and FR-025 reuses the process helper. Context sections 4 and 5 already identify ccsession model data, alias assignment and engine tier data. Adding validation at that boundary avoids V1's additional hand-kept inventory while still allowing a shared interface (V1 section 1).
2. **Do not score evidence that cannot identify the request.** V2 FR-008 requires evidence for "every scored role request" and FR-009 stops scoring if isolation cannot prove attribution. Failover (d) confirms shared logs, absent run ids and missing served lines. Detecting only an unexpected model cannot detect somebody else's concurrent request to the same model, so V1 FR-004 is not an adequate fallback join.
3. **Stop rather than quietly compare a substitute.** V2 FR-019 and FR-020 stop new scoring on substitution and never retry under an alias. This follows Brief Constraints, "a model that is not served must stop with E-TIER-UNAVAILABLE", while preserving the proxy's existing production failover (Failover (b)). Listing plus an attributable smoke request is stronger than V3's zero-call SERVED result (V3 FR-020, NFR-004).
4. **Approval before relaxing policy.** V2 section 2 step 4 explicitly says "Obtain owner policy approval, then add narrow policy-test acceptance". V1 section 3.4 step 2 and V3 section 2.6 step 3 widen policy before their later owner gates. V2 preserves the decision boundary rather than treating an unused relaxation as permission (Brief Constraints; Diff X-001).
5. **First answer one affordable question.** V2 FR-022 to FR-024 isolate the judge, freeze other roles, count 12 attempts and call the 360-call figure conditional. They also refuse to build Decide merely to run this study and say "A winning judge configuration does not establish a winner for the other agent roles". This is a first pilot, not proof of every role's best model (Brief Problem Statement and Constraints).
6. **Migration includes effective callers, not just file edits.** V2 FR-034 inventories call-level overrides; FR-035 accounts for all 50 agents and requires an explicit target revision if inheritance stays. Context section 6 confirms a call-level model normally overrides frontmatter. That directly addresses the owner's all-agent goal, unlike silently leaving 33 outside the migration target (Brief Problem Statement; V3 section 6.3 step 8).
7. **Keep unrelated launch contracts stable.** V2 FR-026 keeps gateway dispatch separate from reflect's alias-only validation, and FR-025 preserves prompts, tools and permission controls. Context section 5 confirms null gateway launch values and the separate reflect alias restriction; Process build_command confirms the existing unrestricted default is not a safe reviewer default.

## Weaknesses identified in other variants

1. **V1's new catalog duplicates an existing authority.** Its section 1 and FR-001 copy ids and fallback metadata into a new maintained file, while Failover (b) says the real fallback is chosen from current accessible ccsession tiers. V1's shared interface is valuable, but it should consume maintained data and save immutable run snapshots, not introduce another editable catalog (V2 FR-004 and FR-010).
2. **V1's emergency evidence path can falsely validate a run.** FR-005 falls back to FR-004 timestamp slices if isolated logging fails. Other requests can use the same expected model, and the TIER line is only the proxy's chosen destination. Failover (d) distinguishes this from the backend-reported identity. Keep V1's parser tests, but use V2's stop-and-correlate gate instead.
3. **V3 calls discovery proof.** FR-020 returns SERVED from a list without a model call; Failover (a) and (b) show that a listed named model can be parked or skipped and a backup can answer. Preserve V3's cheap list check as LISTED or ELIGIBLE, then require V2 FR-019 smoke evidence and per-request checks.
4. **V1 and V3 defer the mandate until after widening policy.** Their migration sequences contradict their own owner questions (V1 section 3.4 and D1; V3 sections 2.6 and 6.4 D1). Move confirmation before acceptance-rule changes; additive fixtures can precede approval (V2 section 2 step 4).
5. **The larger pilot contains an undefined mixed cell.** V1 section 5.2 P and V3 section 4.2 C2 do not explain how five Decide roles occupy the three wonsol seats. Context section 5 describes three slots, distinctness and first-only application, not a five-role mapping. V2's fixed non-judge baseline avoids inventing that mapping for the first pilot (V2 FR-022).
6. **V3's migration evidence gate overpromises.** FR-061 demands an evaluation result for each migrating role, but its section 4 evaluates Decide configurations, not the audit, workflow or suite-author agents in section 6.3. Keep role checks, but distinguish a judge pilot, a role-specific smoke check and a later quality evaluation (V2 FR-024, FR-032 and FR-033).
7. **Two V1 claims need correction, not compromise.** Route (b)'s fourth fable slot has no export in Context sections 3 and 4. Its section 5.3 "about 2 percent" comparison is wrong: its own 744 calls divided by 1,170 is about 64 percent, as Diff X-010 notes. V2's two controlled aliases and conditional arithmetic avoid both claims (V2 FR-023 and FR-027).
8. **Neither string-based Opus guard closes the tier path.** V1 N5 and V3 FR-016 need resolved tier membership, because tier1a reaches Opus without containing its name (Context sections 4 and 5; Diff A-018). V2 flags that path in FR-032 but also needs a test, not merely prose.

## Concessions

1. **V2 needs better acceptance structure.** Its bundled FR-019 and FR-023 should be separated into independently checkable clauses. Borrow V3's input-and-expected-result style and V1's pure log-parser tests without pretending proposed test names already exist (V3 sections 2.4 and 8; V1 NFR-001).
2. **V2 is not a full role comparison.** Twelve judge-swap attempts cannot select all production agents. Keep that first phase, and require a separately approved role-specific study before making quality claims about other roles (V2 FR-024; Brief Problem Statement). V1 and V3 offer useful broader evaluation ideas once their role mapping is specified.
3. **V2 underspecifies a reusable human-facing interface and deployment compatibility.** A shared dispatch function must have a callable contract for skills and humans, but not necessarily V1's three new CLI verbs. Before migration, adopt V3's explicit outside-gateway deployment gate, and resolve whether the all-agent target itself changes (V1 P2; V3 section 6.2; V2 FR-032.1 and FR-035).
4. **V2's evidence gate still needs implementation details.** Isolation alone does not separate consecutive same-second requests or survive log rotation. Capture request-bounded output positions and durable records, or add real request correlation; unknown or incomplete capture must stay unscored (Failover (d); V2 FR-008 and FR-009). A requested-name log line alone, as proposed by V3 FR-004, is not a request join.
5. **V2's error and permission contracts are incomplete.** E-TIER-UNAVAILABLE is currently a skill instruction in Tier rule, not an established Python exception contract. The new dispatch path needs a tested nonzero outcome, role/id/reason fields and retained diagnostics; the process helper's unrestricted default must be overridden deliberately (V2 FR-017 to FR-020 and FR-025; Process constructor and build_command).
6. **Prefer V3's frontmatter-only rule within V2's approved-file boundary.** V2 FR-014's narrow path exceptions alone could allow body mentions in an approved file. Combine that approval boundary with V3 FR-011 and its negative body fixture, also covering approved skill surfaces rather than agents alone.
7. **Keep checks stricter unless a consumer needs relaxation.** V2 section 2 permits an undated-id exception in Python if truly needed, but Context section 3 shows the existing process helper accepts a supplied string. Keep Python's ban for this pilot; change the Markdown flag check only where an approved native-id example is actually required (V2 FR-010 and FR-012; V3 section 2.5).
8. **Do not force through a failing model or a default change.** V2's two replacements require owner approval and a cleared park, not immediate retries; moving the two Opus agents still requires their own checks. A legacy-entry regression set is not evidence of fresh owner approval (V2 FR-023 and FR-033; Failover (a); V3 FR-016 and section 2.6 step 2).

## Shared assumption responses

Each response addresses the underlying precondition in Diff, Shared Assumptions, not merely its shared headline.

- A-001: QUALIFY. The process route is the smallest candidate, but every selected named id still needs attributable live service proof before adoption (Probe, What it proves; V2 FR-019 and FR-025).
- A-002: REJECT. A GLM pass proves only that route/model pair; selected pilot ids have independent availability, effort and alias mappings, so smoke every selected id (Context section 4 caveat; V2 FR-019).
- A-003: QUALIFY. Process build_env copies the environment and then applies caller overrides, so inheritance is proven in code, but the effective base URL, exports and proxy ownership must be checked for the actual child, without recording credentials (Process build_env; V2 FR-009).
- A-004: QUALIFY. Isolation must be demonstrated, not inferred from sequential cells or matching names; otherwise stop scoring and add request correlation (Failover (d); V2 FR-009).
- A-005: REJECT. Second-resolution timestamps cannot uniquely separate adjacent or concurrent requests, and lexical timezone compatibility is not established; require request-bounded capture or correlation instead (Failover (d); Diff A-005).
- A-006: REJECT. The log rotates at 5 MB with one old copy, so a single-file slice can lose evidence; capture durably across rotation or mark the result unknown (Failover (d)).
- A-007: QUALIFY. Compare through the actual alias-to-backend mapping, including native ids and collision suffixes, with tested backend equivalences; unknown names stay unknown, not guessed matches (Context section 4; V2 FR-007 and FR-008).
- A-008: QUALIFY. Not every response yields a served line: absence from the first 8192 bytes gives no record; detection is only possible with evidence, and missing evidence is unscored (Failover (d); V2 FR-008).
- A-009: QUALIFY. Frontmatter is a documented full-id surface, but gateway naming, discovery and actual service need an isolated named-id test before migration (Context section 6; Probe, What it proves; V2 FR-028).
- A-010: QUALIFY. Inventory caller overrides, subagent environment settings and model-setting hooks before trusting frontmatter as effective selection (Context section 6; Tier rule, override warning; V2 FR-034).
- A-011: ACCEPT. Owner confirmation is a required gate, not something the brainstorm or evaluator can supply (Brief Constraints; V2 FR-032.1).
- A-012: ACCEPT. Confirmation must precede policy widening; move the conflicting V1 and V3 steps behind that gate (Diff X-001; V2 section 2 step 4).
- A-013: QUALIFY. Gateway-dependent deployment requires an explicit compatibility decision; other-project installations cannot silently lose service, and any narrowed migration target needs owner approval (V3 section 6.2; V2 FR-032.1 and FR-035).
- A-014: QUALIFY. Thirty calls is only a quoted planning estimate; count actual requests, retries, failover forwards and replacement attempts separately before approving spend (Diff A-014; V2 FR-023).
- A-015: QUALIFY. Require an existing runnable Decide judge path and frozen role prompts; if absent, block the pilot rather than implement Decide inside this scope (V2 FR-022).
- A-016: REJECT. No five-role-to-three-seat mapping is specified; the three wonsol slots and first-only application do not establish one, so defer that mixed cell (Context section 5; Diff A-016).
- A-017: QUALIFY. Treat entitlement as granted, but prove current Ember membership, live listing and actual service before scoring; closure alone is not rollout proof (Failover (f); V2 FR-018 and FR-019).
- A-018: REJECT. Tier1a can select Opus without an Opus string in the request; enforce policy on resolved start candidates and recorded fallback exposure, not spelling alone (Context sections 4 and 5; V2 FR-032).
- A-019: QUALIFY. A Sonnet replacement is a recommendation pending owner choice and role-specific checks, not a quality conclusion from the judge pilot (V2 FR-024, FR-032.3 and FR-033).
- A-020: REJECT. The cited E-TIER-UNAVAILABLE rule is prose, not evidence of a Python handler; implement and test the dispatch outcome, nonzero exit and role/id/reason message before claiming runtime enforcement (Tier rule, E-TIER-UNAVAILABLE; Diff A-020; V2 FR-017 to FR-020).

## Point positions

MERGE names the variants supplying the combined approach; the reason states which parts survive. Confidence concerns the preferred design, not unperformed live tests. Shared assumptions are answered above; U points are discussed in the argument and concessions, not required table rows.

| point id | preferred approach | confidence 50-100 | one-line reason |
|---|---|---|---|
| S-001 | MERGE=V2+V3 | 94 | Lead with the bounded decision, then define terms so alias and named id cannot be confused (V2 opening; V3 section 0). |
| S-002 | MERGE=V2+V3 | 95 | Keep continuous numbering but give each rule an observable acceptance condition (V2 FR sequence; V3 section 0). |
| S-003 | V3 | 96 | Split bundled requirements into separately checkable rules, especially service checks and budget (V3 section 0; V2 FR-019 and FR-023). |
| S-004 | V2 | 95 | Reuse existing process and maintained data before introducing catalog, map and CLI verbs (V2 FR-010 and NFR-002). |
| S-005 | MERGE=V1+V3 | 95 | Combine V1's route pass/fail table with V3's deterministic edge fixtures, marking proposed test names as proposals (V1 section 7; V3 sections 2.4 and 8). |
| S-006 | MERGE=V2+V3 | 90 | Use V3 discovery reasons separately from V2 substitution/unknown outcomes, and never label list membership SERVED (V3 FR-020; V2 FR-008 and FR-019). |
| S-007 | V1 | 93 | Distinguish directly proven evidence, cited evidence and unknowns with an explicit test for each unknown (V1 section 0). |
| S-008 | MERGE=V1+V2 | 95 | Give owner gates their own numbered list and keep Decide construction outside scope (V1 section 8.4; V2 FR-032 and Parent/sub-issue split). |
| S-009 | MERGE=V2+V3 | 92 | Combine V2's bounded issue split with V3's explicit done-when presentation (V2 Parent/sub-issue split; V3 section 7). |
| C-001 | V2 | 98 | Reuse the existing process helper with explicit prompts, restrictions and model input (V2 FR-025). |
| C-002 | V2 | 95 | Routes are deliberate use-case choices, not an automatic rescue chain after availability failure (V2 FR-030). |
| C-003 | V2 | 97 | Limit controlled remaps to sonnet and haiku; do not invent a fable export or use opus (V2 FR-027; Context section 4). |
| C-004 | V2 | 97 | Keep the native call route closed until a build/schema change justifies repeating the probe (V2 route table; Probe Result). |
| C-005 | MERGE=V2+V3 | 88 | Use static caller-complete batches only after deployment compatibility is resolved; defer installer rendering (V2 FR-033 and FR-034; V3 section 6.2). |
| C-006 | V2 | 96 | Test actual pilot ids; a GLM mechanism pass does not establish their availability (V2 FR-019 and route table). |
| C-007 | V2 | 93 | Retain the common four-model choice, subject to runtime spelling and service checks (V2 FR-021; Context section 4 caveat). |
| C-008 | V2 | 91 | Four judge-swap configurations answer one first question without an undefined five-role mixed panel (V2 FR-022; V1 section 5.2). |
| C-009 | V2 | 96 | Report 12 attempts and conditional request totals, with probes and replacements separately counted (V2 FR-023). |
| C-010 | V2 | 97 | Existing ccsession data plus alias assignment is the id authority; reject engine-data disagreement (V2 FR-010). |
| C-011 | MERGE=V2+V3 | 94 | Retain approved surfaces and exact worker pins, adding empty, quoted and suffix cases (V2 FR-014 and FR-015; V3 section 2.4). |
| C-012 | MERGE=V2+V3 | 95 | Allow only approved files and only validated model frontmatter lines, never a whole directory or file body (V2 FR-014; V3 FR-011). |
| C-013 | MERGE=V2+V3 | 91 | Keep Python ids in data; explicitly change the Markdown guard only for required approved undated-native examples (V2 section 2; V3 section 2.5). |
| C-014 | MERGE=V2+V3 | 97 | Separate dated suffix rejection from approved undated native ids and test both (V2 FR-012; V3 FR-013). |
| C-015 | MERGE=V2+V3 | 91 | Add V3's mechanical guard but inspect resolved tier starts and fallback exposure as V2 warns (V3 FR-016; V2 FR-032). |
| C-016 | MERGE=V1+V2+V3 | 94 | Combine mutation tests, negative compatibility fixtures and collision/format edge cases without a third catalog (V1 N8; V2 FR-015; V3 section 2.4). |
| C-017 | V3 | 96 | V3 provides the most complete inventory of policy-file checks and unchanged neighbours (V3 sections 2.1 and 2.5). |
| C-018 | V2 | 98 | Validate and probe first, secure owner mandate before policy widening, then migrate one consumer (V2 section 2 migration order). |
| C-019 | MERGE=V2+V3 | 92 | Use exact pins as controls and a low-risk canary, then caller-complete batches with inherited roles last (V2 FR-033; V3 section 6.3). |
| C-020 | MERGE=V1+V2+V3 | 90 | Share one dispatch check with a reusable caller contract, not a frontmatter parser or per-skill shell logic (V1 P2; V2 FR-017; V3 FR-024). |
| C-021 | MERGE=V1+V2 | 98 | Resolve lists and access, then require actual attributable smoke service before scoring (V1 section 4.2; V2 FR-018 and FR-019). |
| C-022 | V2 | 98 | Stop new scoring on unavailable, substituted or unknown service; never silently change the configuration (V2 FR-019 and FR-020). |
| C-023 | MERGE=V1+V2+V3 | 95 | Keep V2's per-request evidence and mapping, plus schema version, effort, repeat and retained redacted capture (V1 FR-002; V2 FR-007; V3 FR-005 and FR-031). |
| C-024 | V2 | 98 | Prove isolation and request attribution or stop; timestamp slices are not a safe fallback (V2 FR-009). |
| C-025 | MERGE=V2+V3 | 98 | Only backend identity evidence counts, mapped through actual alias assignment rather than prefix stripping alone (V2 FR-008; V3 section 8.1; Failover (d)). |
| C-026 | V2 | 96 | Keep invalid attempts visible, cap approved replacements and accept an incomplete result instead of endless reruns (V2 FR-023 and NFR-008). |
| C-027 | MERGE=V2+V3 | 94 | Preserve effort, test the actual tool/effort workload and classify skips without silently lowering effort (V2 FR-024 and FR-035; V3 FR-040). |
| C-028 | V2 | 97 | Account for all 50 agents; retained inheritance requires an explicit owner-approved change to the target (V2 FR-031 and FR-035). |
| C-029 | MERGE=V1+V2+V3 | 95 | Merge owner questions covering mandate, deployment, per-role intent, native ids, pins, skill behavior and budget (V1 section 8.4; V2 FR-032; V3 section 6.4). |
| C-030 | V2 | 95 | Recommend a checked Sonnet replacement only after explicit owner choice and role checks, not a tier1a rename (V2 FR-032 and FR-033). |
| C-031 | V3 | 98 | Outside-gateway deployment is a real migration gate; documentation alone does not make an incompatible install work (V3 section 6.2). |
| C-032 | V2 | 96 | Keep support and evidence in 915, complete caller-aware migration in 916, and Decide implementation outside both (V2 Parent/sub-issue split). |
| C-033 | V2 | 98 | Say explicitly that this repository does not change the native Agent schema (V2 Parent/sub-issue split; Probe Result). |
| C-034 | V2 | 97 | Add gateway process dispatch only for the approved consumer, leaving reflect's alias validation untouched (V2 FR-026). |
| X-001 | V2 | 99 | Owner confirmation precedes acceptance-rule widening, not merely production file edits (V2 section 2 step 4). |
| X-002 | V2 | 98 | Reuse maintained model data and save snapshots rather than hand-maintaining a third catalog (V2 FR-010). |
| X-003 | V2 | 96 | Permit scoped proxy correlation if isolation fails, but stop scoring until attribution works (V2 FR-009). |
| X-004 | MERGE=V1+V2 | 99 | A model listing is not proof of service; a named request can be answered by its backup (V1 section 4.1; V2 FR-019). |
| X-005 | V2 | 98 | Record substitution and stop this pilot rather than continuing under an unavailable selection (V2 FR-019 and FR-020; Brief Constraints). |
| X-006 | V2 | 97 | Judge results cannot choose unrelated production roles; require appropriate role checks or later evaluation (V2 FR-024 and FR-033). |
| X-007 | V2 | 91 | Move the Opus agents only after their owner choices and role checks; do not make their quality an assumption (V2 FR-033). |
| X-008 | V2 | 99 | The 33 inherited agents remain part of the stated goal unless the owner explicitly revises it (V2 FR-035). |
| X-009 | MERGE=V2+V3 | 98 | Three exports are evidenced; the controlled pilot deliberately uses only two, with no fable fourth slot (V2 FR-027; V3 section 5.1). |
| X-010 | MERGE=V2+V3 | 99 | Keep correct counts and conditional estimates; discard V1's 2-percent comparison (V2 FR-023; V3 section 4.3; Diff X-010). |
| X-011 | V2 | 96 | Report incomplete work and allow only approved replacements after recovery, never immediate park-loop retries (V2 FR-023; Failover (a)). |
| X-012 | V2 | 98 | If an approved native-id Markdown example is needed, update the existing rejecting guard in the same change (V2 section 2). |
| X-013 | MERGE=V2+V3 | 94 | Use an explicit legacy regression baseline while decisions are pending; do not call existing entries fresh owner approvals (V2 FR-032; V3 FR-016 and section 2.6). |
| X-014 | V2 | 97 | The production canary belongs to 916; 915's temporary mechanism probes need no agent migration (V2 Parent/sub-issue split). |
| X-015 | MERGE=V2+V3 | 94 | Test reflect topology for environment-remap consumers, not for frontmatter changes that the counter does not read (V2 FR-027; V3 section 6.3; Context section 3). |
| X-016 | MERGE=V2+V3 | 99 | The proxy's forwarded choice is not backend confirmation; missing backend identity remains unknown (V2 FR-008; V3 section 8.1; Failover (d)). |

Unchecked work: no live model calls, route probes, migration tests or production changes were run in this debate. The unresolved risk is still attribution: without request-level identity evidence, no model-quality score is valid (V2 FR-008 and FR-009; Failover (d)).
