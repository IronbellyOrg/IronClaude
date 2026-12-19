# Diff Analysis: position paper comparison (Decide inside the engine vs Decide as a skill)

## Metadata
- Generated: 2026-11-27
- Variants compared: 2 (V1 = variant-1-sonnet-architect.md, Option I, inside the engine; V2 = variant-2-sonnet-backend.md, Option S, skill that integrates the engine)
- Requirements: source.md "Points every paper must cover" R1 to R8 (R1 architecture and interface; R2 reuse by skills, agents, humans, versioning; R3 dependency on 520 and 549 and time to first Decide; R4 engine changes, coupling, divergence; R5 testing and alias-policy test; R6 model configuration and evals; R7 maintainability and migration; R8 failure modes and recommendation)
- Level tags: L1 surface (names, wording, layout), L2 structural (where code lives, module boundaries, dependencies, contracts), L3 state-mechanics (state, guard, boundary, invariant, concurrency, validation rule, transition)
- Context file used for repo progress (neither paper read it): dependency-assessment-520-549.md, cited below as "assessment"
- Total differences found: 66 (plus 16 shared assumptions)
- Categories: structural (10), content (22), contradictions (14), unique (20)

## Structural Differences
| # | Area (point) | V1 Option I | V2 Option S | Level | Severity |
|---|---|---|---|---|---|
| S-001 | Paper outline (R8) | Steelman of S first (section 1), architecture second, recommendation last | Position first (section 1), steelman of I second (section 2) | L1 | Low |
| S-002 | Where code lives (R1) | New `review/decide_cmd.py` plus `review/decide/` folder inside the engine package; agents in `src/superclaude/agents/` | Skill folder `sc-decide-protocol` with `scripts/decide_check.py`, `engine_adapter.py`, `refs/`, `templates/`; agents in `~/.claude/agents/` | L2 | High |
| S-003 | Primary public interface (R1) | CLI subcommands `superclaude review decide intake/evidence/claims/deps/legend/pack/blind-score/render/contract` printing JSON | Three layers: `/sc:decide --request --out`; script entry `decide_check.py <sub>`; and a file contract `request.json` in, `result.json` out (the one V2 says matters) | L2 | High |
| S-004 | Run-data write discipline and concurrency (R1, R8) | Silent. Relies on the engine manifest's hash chain, atomic save and resume (names `manifest.py`) | Explicit: write-temp-then-rename, `run.lock` by exclusive create, digest and revision on each card, resume from digest-carrying stage files | L3 | High |
| S-005 | How the engine is touched (R4) | In-package edits at three seams (stage list, lens registry, quote check) plus one import (`panel.resolve`) | Only `engine_adapter.py` calls the CLI (`panel resolve`, maybe `manifest`, `ledger`); checks the printed schema string; fails closed | L2 | High |
| S-006 | Command file role (R1) | `/sc:decide` is a short file that starts the runner and tells it which subcommands to call | `/sc:decide` must invoke the skill first (repo rule); skill carries stages, rubric, roles, copy register | L2 | Medium |
| S-007 | Version surface (R2) | Schema string per file (`review-decide-card/1` style) and a `decide contract` subcommand that prints versions read and written | Three schema strings (`decide-request/1`, `decide-card/1`, `decide-result/1`); `result.json` lists `engine_contracts[]` with the output schema each engine command printed | L2 | Medium |
| S-008 | Exit codes (R1) | 0 pass, 1 check failed, 2 usage error | 0 READY, 10 PARTIAL, 11 EMPTY, 1 error, 2 engine contract broken | L1 | Low |
| S-009 | Role-to-model map location (R6) | `decide` profile in package data resolved by the engine at dispatch | `refs/roles.json` in the skill folder, later replaced by a `panel resolve` call | L2 | Medium |
| S-010 | Test location and reach (R5) | `tests/review/decide/` inside the package suite; tests import code | `tests/skills/decide/fixtures/` and `tests/skills/test_decide_protocol.py`; tests reach scripts by file path | L2 | Medium |

## Content Differences
| # | Topic (point) | V1 Option I approach | V2 Option S approach | Level | Severity |
|---|---|---|---|---|---|
| C-001 | Another skill calls Decide (R2a) | Protocol text says "run `superclaude review decide pack --cards <dir>` and read the JSON"; relies on exit code and schema string; compares to reflect calling `panel resolve`, `cluster`, `verify-citations` | Runs the Skill tool on `sc-decide-protocol` or `/sc:decide` with a `request.json`, then reads `result.json`; relies on request, result, card schemas and exit codes; compares to reflect calling `review cluster` | L2 | High |
| C-002 | Agent and sub-agent calls Decide (R2b) | Needs a shell tool and one command; sub-agent starts with fresh context, does not inherit a loaded skill; agents with no shell (`reflect-reviewer`) get the result from the parent | Runner needs the Agent tool (Decide launches collector, advocates, judge, grader, reader); a sub-agent without it writes `request.json` and hands the path to its parent; with Bash it can re-run `decide_check.py pack` | L2 | High |
| C-003 | Human calls Decide (R2c) | `/sc:decide`, or the CLI directly, for example in a pre-commit hook; script-only checks need no Claude session | `/sc:decide --request ... --out ...` then read `pack.md`; at a terminal `decide_check.py pack|claims|evidence`; headless `claude -p` UNVERIFIED | L1 | Medium |
| C-004 | Versioning and what breaks (R2) | One package version for engine and Decide; additive fields keep `/1`, breaking change goes to `/2`; skew possible only for Option S (skill and CLI update by different actions) | Major-number refusal by `decide_check.py`; `CHANGES` section; old runs readable because files name their schema; engine drift caught by the adapter schema check | L2 | High |
| C-005 | Dependence on 520 and 549 (R3) | None for the first build: three default-preserving edits, rest parallel; progress of 520 and 549 beyond "open, unassigned" UNVERIFIED | Option S depends on neither; Option I gated by five engine changes that have no owner; progress UNVERIFIED | L2 | High |
| C-006 | Time to first working Decide (R3) | No estimate; structural comparison only; Option I adds three small edits to the critical path of the engine-dependent steps only | No day count; Option I time bounded below by unowned engine work | L2 | Medium |
| C-007 | What can start now (R3) | 7 new components, card schema, 5 agent files, fixtures; one-word edit to the module list; run on frozen issue 409 inputs | First slice `decide_check.py pack`, `claims`, `evidence`, card template, exemplar and counterexample tests, all with fixtures and no model call | L2 | Medium |
| C-008 | Engine changes needed (R4) | Three: stage list, lens registry, shared quote check plus per-card repair cap; dispatch discussed only in section 7 | Five: stage list, lens registry, quote check, repair cap, defined dispatch per model (matches source.md) | L2 | High |
| C-009 | Coupling to an unfinished engine (R4) | Real but bounded: three named seams, one imported function; Decide is the first consumer that proves the seams | Decide's gates would sit on moving parts (no recount or `deps.prev` check, no telemetry writer, `validate_panel` without profile rules); adapter shields it | L2 | High |
| C-010 | Divergence from copying (R4) | Five copies (manifest, quote check, repair cap, claim schema, identity record) drift; four engine defects (D11, D12, caller-supplied hashes, no telemetry writer) rediscovered per copy | Five copies controlled by `refs/engine-copies.md` (source function, reason, retirement trigger) plus a contract test on one shared fixture set; copies are small | L2 | High |
| C-011 | Guard for the engine's other consumers (R4, R5) | Each edit ships a test that default output of the 9-state manifest and the 3 lenses is byte-identical | Notes 23 test files under `tests/review/` pin behaviour; each stage-list or lens change must keep them green; treats this as Option I's cost | L3 | High |
| C-012 | Alias-policy test (R5) | Decide agents in `src/superclaude/agents/` are covered; adds a role map in package data so no model id enters frontmatter | Same coverage as long as agents stay alias-only; no change under either option | L2 | Low |
| C-013 | Exemplar replay and mutation tests (R5) | Replay of accepted pack (03) must pass `decide pack` and `claims`; counterexample (04) must fail with named reasons; mutation tests (delete a quotation, forge owner label, drop do-nothing option, unexplained code) | Replay fixtures plus counterexample; mutations: delete each required field, forge owner label, remove one claim of forty, force a card past two repairs; deterministic parts in CI, live-agent steps on release | L3 | Medium |
| C-014 | Production model dispatch (R6) | Fill the engine `launch` map and write requested, launched, served record so every consumer benefits; "belongs inside the Decide module work" | Role map is data in `refs/roles.json`; `models.jsonl` written by Decide because the engine has no telemetry writer; map replaced later by `panel resolve` | L2 | High |
| C-015 | Evals across tiers (R6) | 13 models in Tiers 1 to 4; 61 runs and 1,830 calls per repeat; pilot is the judge role across 13 models, 3 repeats, 39 runs; INVALID when served differs from requested | Per-run agent files with full model id written outside `src`; pilot first (one role, few models, 3 repeats); served-model join with proxy log is a hard gate | L3 | Medium |
| C-016 | Migration cost (R7) | I to S cheap (wrap CLI in a skill); S to I dearer and breaks callers (script paths, five copies reconciled after drift) | S to I cheap by design (schemas unchanged, shim for one release, copy register as checklist); I to S dearer | L2 | High |
| C-017 | Maintainability (R7) | One package, one suite, one release train; cost is hot fix waits for a package release and engine maintainers review Decide | One folder holds all of Decide; under Option I a Decide fix is an engine release | L2 | Medium |
| C-018 | Failure modes (R8) | Engine edit changes spec review or reflect; 520 or 549 reshape seams; release coupling; reviewer time; CLI cannot launch agents so Option I is a hybrid | Engine output changes; copy drifts; CLI absent or older; two writers on one `<out>`; sub-agent without Agent tool; permanent fork | L3 | High |
| C-019 | Recommendation and flip conditions (R8) | Option I, 62 percent; flips on seam replacement by 520 or 549, spike showing wider stage-list edit, no reviewer in a week, sub-agents cannot run the CLI, owner reverses | Option S, 70 percent; flips on 520 and 549 assigned and in review, a second module needing the same edits, two copies failing contract tests in three releases, a caller with no Claude session | L2 | High |
| C-020 | Use of the reuse-audit counts (R3, R4) | 2 import, 5 mirror or extract, 1 agent with new rubric, 7 new; "7 new cost the same in both" | Same counts; concludes "8 of 14 need no engine change under either option" | L2 | Medium |
| C-021 | Quality of the steelman | Section 1 lists five strengths of S then says where S is weakest | Section 2 lists five strengths of I, concludes "My answer is about order and risk, not about the end state" | L1 | Low |
| C-022 | Role of the owner's direction as evidence | Uses it in migration: "The owner's current direction is already Option I, so under S that bill is the expected outcome" | Lists it as a strength of I, then argues order, not end state | L2 | Medium |

## Contradictions
Context column: what the assessment (checked on origin/integration, 2026-11-27) says, where it speaks to the point.

| # | Point of conflict (point, level) | V1 position (quote) | V2 position (quote) | Context from assessment | Impact |
|---|---|---|---|---|---|
| X-001 | Does Option I wait for engine work? (R3, L2) | "Option I does not wait for issues 520 or 549." | "Option I makes Decide's first release wait on five engine changes. Option S makes it wait on none." | Dependence is "soft, not hard": 520 and 549 are an unscheduled plan, nothing assigned; tuple entry for `decide` is possible today; stage list planned (M1-12) not started; repair cap not planned; dispatch left undefined on purpose. Neither paper is fully right: not no wait, not five hard gates | High |
| X-002 | Cost or time of waiting (R3, L2) | "Neither wait is needed." and "No estimate of days was made (UNVERIFIED)" | "Time to a first working Decide under Option I is therefore bounded below by engine work that has no owner today." | Plan not written, 14 of 14 boxes unticked, so waiting for closure is open-ended; but Decide need not wait for closure | High |
| X-003 | How many engine changes Option I needs (R4, L2) | "Decide needs three things from the engine" and "Decide touches the engine at three named seams" | "Option I needs five engine changes before Decide runs inside the engine" | Assessment section D lists five (stage list, lens, quote check, repair cap, dispatch); same as source.md. V1 folds repair cap into the quote check item and omits dispatch from section 4 while selling it in section 7 | Medium |
| X-004 | Who owns engine edits (R4, L2) | "The Decide build owns them, as part of the Decide issue. No other owner exists: 520 and 549 are unassigned." | "the five above, owned by whoever owns issues 520 and 549 (no assignee today)" | Governance risk: 549 is the owner's tracker with an approved shape; a Decide slice outside it bypasses it; recommends filing under 549. No Decide issue found | High |
| X-005 | Cost of moving between options later (R7, L2) | "S to I later. Dearer, and it breaks callers." and "I to S later. Cheap." | "Moving later, S to I. Cheap by design." and "Moving the other way, I to S. Dearer" | Not addressed. Each paper assumes callers key on its own contract (V1: CLI line, V2: schemas and `/sc:decide`), see A-011 | High |
| X-006 | Does one package reduce or increase risk when the engine changes? (R2, R4, L2) | "so a caller never gets a new `decide` subcommand paired with an old resolver" | "Under Option I the same engine change lands inside Decide and reaches every caller at once, because they share one package and one release." | Same fact (one release), opposite value judgment | Medium |
| X-007 | Evals and dispatch: gated by the engine? (R6, L2) | "Filling the `launch` map and writing the requested, launched and served record ... fixes the gap for every engine consumer" | "Under Option I the pilot cannot start until the engine defines dispatch" | Plan keeps the gateway `launch` empty on purpose (owner item O-2, open) and reserves `cli-model`; so V1's fix has no plan step and V2's wait is real only if dispatch is done in the engine | High |
| X-008 | What the engine's defects and shadow-gate failure imply (R4, R8, L2) | "would each be fixed once in the engine and rediscovered in each copy" | "Decide's own correctness depends on code that is still changing. Under Option S the adapter shields Decide" | Gate failure concerns reflect Stage 2 quality (13 of 20 runs), not the manifest, lens or citation code; but D11 and D12 live in the resolver V2's adapter calls | Medium |
| X-009 | Must an agent load a skill to use Option S? (R2b, L2) | "With Option S it must load the skill first." | "A sub-agent that only needs a re-check or re-render can run `decide_check.py pack` itself if it has Bash." | Not addressed | Medium |
| X-010 | Is the skill reachable from another project? (R2, L2) | "a path under `~/.claude/skills/` is installed state that another project may not have." | "installed skills run in other projects where the source tree does not exist." (and the script entry is `uv run python ~/.claude/skills/sc-decide-protocol/scripts/decide_check.py`) | Installed by `superclaude install`, same as the CLI; both depend on install state | Medium |
| X-011 | Size and drift burden of the copies (R4, L2) | "The manifest already has a hash chain, an atomic save and resume (`manifest.py`); a second copy has to be kept equal to it by hand." | "Copies are small. The quote check is one function; the hash chain is `sha256_json` plus an atomic save." | Not addressed | Medium |
| X-012 | Is regression risk to reflect and spec review small? (R4, R5, L3) | "Each of the three edits ships with a test that the default output of the existing 9-state manifest and the three existing lenses is byte-identical before and after." | "Option I's cost includes regression risk to reflect, a working consumer, for the benefit of a consumer that does not exist yet." | `STATES` is pinned by `test_review_manifest.py` and read by an exit script over 13 recorded manifests; changes must be additive and deliberate | High |
| X-013 | Does the alias-policy test favor either option? (R5, L2) | "Option I adds one rule that Option S cannot enforce as cheaply: the role-to-model map lives in package data" | "Nothing about Option S weakens this test; Option I does not change it either." | The test reads only `src/superclaude`; V2's `refs/roles.json` is also data, so V1's rule is available to S | Low |
| X-014 | Is the lens registry "new, no engine edit" or an engine edit? (R3, R4, L2) | "What starts now, with zero engine edits except one word in the module list: the 7 new components (lens data, debate, ...)" and "A lens registry in place of the `LENSES` tuple" | "8 of 14 need no engine change under either option" (lens registry listed among the 7 new) and "Option I's gate ... a lens registry" | Source puts lens registry in both lists; assessment: tuple entry now, registry (M1-04) later | Medium |

## Unique Contributions
| # | Variant | Contribution (point, level) | Value Assessment |
|---|---|---|---|
| U-001 | V1 | Byte-identical default-output tests for the 9-state manifest and 3 lenses guard each engine edit (R4, L3) | High |
| U-002 | V1 | `decide contract` subcommand prints schema versions read and written so a caller fails early (R2, L2) | Medium |
| U-003 | V1 | Interim hybrid: first Decide PR touches only the module list, keeps its own stage list and quote check inside `review/decide/`, switches to shared versions when engine edits merge (R3, R8, L2) | High |
| U-004 | V1 | Eval arithmetic: 13 models, 61 runs, 1,830 calls per repeat, judge pilot of 39 runs (R6, L2) | Medium |
| U-005 | V1 | Mark a run INVALID when the proxy-logged served model differs from requested (R6, L3) | Medium |
| U-006 | V1 | Folder boundary plus a code-owners rule so engine maintainers review Decide changes in one place (R7, L2) | Low |
| U-007 | V1 | Admits Option I is a hybrid: CLI cannot launch agents, runner prose stays in the command file (R1, R8, L2) | Medium |
| U-008 | V1 | Flip condition: pilot shows sub-agents cannot run `superclaude` (R8, L2) | Medium |
| U-009 | V1 | Hot fixes to rubric and profile ship as data, not as releases (R7, L2) | Low |
| U-010 | V2 | `request.json` in, `result.json` out with states READY, PARTIAL, EMPTY, FAILED and `blocked_ids[]` (R1, R2, L2) | High |
| U-011 | V2 | `run.lock` by exclusive create, write-temp-then-rename, card digest and revision, resume from stage files (R1, R8, L3) | High |
| U-012 | V2 | Fail closed with `E-ENGINE-CONTRACT` when the engine's printed schema string is not the expected one (R2, R8, L3) | High |
| U-013 | V2 | `refs/engine-copies.md` register (source function, reason, retirement trigger) plus a contract test on a shared fixture set (R4, L2) | High |
| U-014 | V2 | Sub-agent hand-off by files: write `request.json`, parent runs Decide and returns `result.json` (R2b, L2) | Medium |
| U-015 | V2 | Counts 23 test files under `tests/review/` as the concrete regression surface of Option I (R4, L1) | Low |
| U-016 | V2 | Step list for S to I (move pieces, swap adapter calls for imports, retire each copy, keep script path as shim one release) (R7, L2) | Medium |
| U-017 | V2 | Flip condition: a caller with no Claude session needing plain CLI stages (R8, L2) | Medium |
| U-018 | V2 | Concedes the end state is Decide in the engine; argues order only (R8, L2) | Medium |
| U-019 | V2 | `edges.json` drives invalidation of dependent cards when an owner answers one (R1, L3) | Medium |
| U-020 | V2 | Deterministic stages run in CI; live-agent steps run on release (R5, L2) | Low |

## Shared Assumptions
Classification is per paper: STATED (the paper says it), UNSTATED (relied on, not said), CONTRADICTED (the paper or the assessment says otherwise).

| # | Precondition both rely on (point, level) | V1 | V2 | Risk if false |
|---|---|---|---|---|
| A-001 | The engine's CLI output (`panel resolve`, manifest) is stable enough to build on (R4, L2) | UNSTATED (relies on tests guarding `panel resolve`) | STATED (adapter schema check, fail closed) | High: V1 breaks silently, V2 stops with a named error |
| A-002 | Callers (agents) can run a shell (R2b, L2) | STATED ("needs a shell tool"; Skill tool for sub-agents UNVERIFIED) | STATED ("if it has Bash") | Medium: both fall back to parent-runs-it |
| A-003 | One owner decides and engine reviewers are available (R4, L2) | STATED as risk (reviewer time) | UNSTATED (assumes the 520 and 549 owner will act on five edits) | High: Option I loses its edge if edits cannot be reviewed |
| A-004 | Decide's interface will be versioned and callers honor the version (R2, L2) | STATED (schema strings, `decide contract`) | STATED (three schemas, major-number refusal) | Medium |
| A-005 | The unification will not rename or reshape the seams Decide touches (R4, L2) | UNSTATED (lists reshaping as a flip condition only) | UNSTATED | High: assessment shows M1-04 moves lenses to `data/lenses/` and M1-12 changes the stage list; collision risk with branch layouts A to E |
| A-006 | The reuse-audit counts are right (R3, R4, L1) | UNSTATED | UNSTATED | Low: the buckets add to 15 (2+5+1+7), not 14, in source.md and both papers |
| A-007 | A hard-fail quote check can be shared with the engine's check (R4, L3) | UNSTATED (plans to lift `verify_cmd._check`) | UNSTATED (copies it) | Medium: assessment says the plan's version flags and drops nothing, so Decide needs a parameter or a copy |
| A-008 | The failed reflect shadow gate says the engine seams are unstable (R4, L2) | UNSTATED (uses it to doubt the base) | UNSTATED (uses it to justify shielding) | Medium: the gate measures reflect panel quality, not manifest or lens code |
| A-009 | The `superclaude` CLI is installed at a matching version wherever Decide runs (R2, L2) | UNSTATED for Option I; says S has skew | STATED (adapter checks schema before any run) | Medium |
| A-010 | Model-launching stages cannot live in a CLI; the runner needs the Agent tool (R1, R2b, L2) | STATED (section 9, item 5) | STATED (section 4) | Medium: "module in the engine" covers only the deterministic checks under both options |
| A-011 | Callers key on the contract each paper offers, so a later move does not change them (R7, L2) | CONTRADICTED by V2 (S to I breaks callers) | CONTRADICTED by V1 (I to S dearer) | High: the migration claims in X-005 each rest on it |
| A-012 | Decide can be built with alias-only agents on this gateway (R6, L2) | STATED (eval route UNVERIFIED) | STATED (eval route UNVERIFIED) | Medium |
| A-013 | Engine edits can merge in parallel with an unplanned unification without conflict (R4, L3) | UNSTATED | UNSTATED | High: assessment risk 1 and 2: pinned tests on `STATES` and the lens tuple, golden-file conflicts across branches |
| A-014 | Decide can proceed without being filed under issue 549 (R4, L2) | UNSTATED | UNSTATED | Medium: assessment names bypassing the owner's tracker as a governance risk; no Decide issue exists yet |
| A-015 | A sub-agent may invoke the Skill tool or start sub-agents (R2b, L2) | STATED as UNVERIFIED | STATED as UNVERIFIED | Medium |
| A-016 | The end state is Decide inside the engine (R7, L2) | STATED (owner direction) | STATED (S to I "later") | Medium: the papers differ only on order; the source asked for evidence, not direction |

## Summary
- Total structural differences: 10
- Total content differences: 22
- Total contradictions: 14
- Total unique contributions: 20
- Shared assumptions: 16 (STATED in both: A-002, A-004, A-010, A-012, A-015, A-016; UNSTATED in both: A-005, A-006, A-007, A-008, A-013, A-014; stated by one only: A-001, A-003, A-009; CONTRADICTED between papers: A-011)
- Total differences found (S + C + X + U): 66
- Highest-severity items: X-001, X-002, X-004, X-005, X-007, X-012 (contradictions on waiting, ownership, migration cost, dispatch, regression risk); S-002, S-003, S-004, S-005 (where code lives, the interface, concurrency, engine touchpoint); C-008, C-009, C-010, C-011, C-014, C-018 (engine changes, coupling, copies, regression guard, dispatch, failure modes)
- Levels by point:

| Point | L1 surface | L2 structural | L3 state-mechanics |
|---|---|---|---|
| R1 architecture, interface | S-001, S-008 | S-002, S-003, S-006 | S-004 (run.lock, atomic write, digest, resume), U-011, U-019 |
| R2 reuse, versioning | C-003 | C-001, C-002, C-004, S-007, X-006, X-009, X-010 | U-012 (fail-closed schema check) |
| R3 dependency, time | none | C-005, C-006, C-007, C-020, X-001, X-002, X-014 | none |
| R4 engine changes, coupling, divergence | U-015 | C-008, C-009, C-010, S-005, X-003, X-004, X-008, X-011 | C-011, X-012, U-001, A-007, A-013 |
| R5 testing, alias policy | none | C-012, S-010, X-013 | C-013 (mutation and replay rules) |
| R6 model configuration, evals | none | C-014, S-009, X-007 | C-015 (served-model INVALID rule), U-005 |
| R7 maintainability, migration | none | C-016, C-017, X-005 | none |
| R8 failure modes, recommendation | S-001, C-021 | C-019, C-022 | C-018 |

Reading for the next step: the two papers agree on the end state (Decide in the engine), on the 7 new components and 5 agent files costing the same in both, and on the CLI not launching agents. The real disagreements are: whether Option I waits on engine work (the assessment says soft: both overstate), who owns the edits, the direction of migration cost, and whether evals are gated by engine dispatch. Neither paper read the assessment, and neither flip condition is met by it as written. The L3 gaps (V1 on concurrency and write discipline; V2 on regression pinning of the engine's 9 states) are the least argued.

## Unverified repo claims
Every repo fact either paper asserts. "Assessment" means dependency-assessment-520-549.md, which checked origin/integration (not necessarily this checkout). A verifier should re-check each against the current tree or branch named. Paths are under /home/coder/workspaces/worktrees/IronClaude/Coordinator/ unless absolute.

| # | Paper | Claim | Verify by | Assessment cross-check |
|---|---|---|---|---|
| R-01 | V1 | `src/superclaude/cli/review/` is the engine package; `superclaude review decide` does not exist | Glob the package; run `superclaude review --help` | Not checked |
| R-02 | V1 | `review/__init__.py` lines 19 to 38 load subcommand modules from a name list and skip a missing one, so registering is a one-word edit | Read the file | Not checked |
| R-03 | V1, V2 | `manifest.py` lines 39 to 49 hold `STATES`, a fixed 9-name tuple (V2 cites line 39) | Read `manifest.py` | Confirmed at 39-49 on origin/integration |
| R-04 | V1 | The manifest is frozen to "published", has a hash chain, atomic save and resume | Read `manifest.py` | Not checked |
| R-05 | V1 | `manifest_cmd.py` builds its `--stage` choice from `mf.STATES[1:]` | Read `manifest_cmd.py` | Not checked |
| R-06 | V1, V2 | `findings_v2.py` line 36 `LENSES = ("spec", "reflect-pre", "reflect-post")` | Read line 36 | Confirmed |
| R-07 | V1 | `findings_v2.py` line 144 tests membership in `LENSES` | Read line 144 | Not checked |
| R-08 | V1, V2 | `verify_cmd.py` `_check` (V2: line 42) handles missing-file, out-of-range, quote-not-found; `verify-citations` is advisory and reads findings-v2 cards | Read `verify_cmd.py` | Confirmed line 42; "advisory/flag-only" matches plan, not Decide's hard fail |
| R-09 | V1 | `panel.resolve` can be imported by Decide (audit component C2) | Read `panel.py`; reuse-audit.md | Not checked |
| R-10 | V2 | `panel_cmd.py` options `--template`, `--tiers`, `--env`, `--run-id`, `--strict-distinct`; prints schema `review-panel-resolution/1` | Run `superclaude review panel resolve --help`; read `panel_cmd.py` | Not checked |
| R-11 | V2 | `panel_cmd.py` calls `validate_panel` with no profile rules (defect D12) | Read `panel_cmd.py` | Not checked |
| R-12 | V2 | `src/superclaude/cli/main.py` line 592 registers the `review` group | Read the line | Not checked |
| R-13 | V1 | Reflect `SKILL.md` lines 338 to 349 call `panel resolve`, `cluster`, `verify-citations` | Read the sc-reflect-protocol SKILL.md | Not checked (assessment cites `SKILL.md:87` for Stage 3 only) |
| R-14 | V2 | Reflect `SKILL.md` line 347 calls `superclaude review cluster` (path `src/superclaude/skills/sc-reflect-protocol/SKILL.md`) | Read the file | Not checked |
| R-15 | V1 | `data/review-tiers.default.json` lines 31 to 34: empty `launch` map for the gateway, "dispatch mechanism per model not defined yet"; line 40 another environment lists four aliases | Read the JSON | Note at line 31 confirmed; line 40 not checked |
| R-16 | V1 | Schema strings `review-panel-manifest/1`, `review-ledger/1`, `review-precheck/1` exist in the engine | Grep the package | Not checked |
| R-17 | V1 | Whether existing review commands share exit codes 0, 1, 2 (marked UNVERIFIED by V1) | Run the commands, read their code | Not checked |
| R-18 | V1, V2 | `tests/skills/test_model_alias_policy.py` (line 83 per V1) rejects frontmatter models other than opus, sonnet, haiku, inherit, with three `issue-worker` exceptions; reads `src/superclaude` only | Read the test | Not checked |
| R-19 | V2 | 23 test files under `tests/review/`, including `test_review_manifest.py` and `test_review_findings_v2.py`, pin current behaviour | Glob `tests/review/` | Confirms `STATES` pinned by `test_review_manifest.py` |
| R-20 | V2 | The manifest does not check the recount or `deps.prev` links; nothing writes telemetry (V2 marks the first UNVERIFIED) | Read `manifest.py`, grep for a telemetry writer | Research says telemetry has no writer; manifest checks not checked |
| R-21 | V1 | `reflect-reviewer` has Read, Grep and Glob only | Read `~/.claude/agents/reflect-reviewer.md` | Matches the agent list in this session |
| R-22 | V1, V2 | Issues 520 and 549 are open and unassigned; reflect shadow Stage 2 exit gate failed on 2026-11-13 with 13 of 20 runs | `gh issue view` with `--repo IronbellyOrg/IronClaude` | Confirmed open, unassigned, 13 of 20 |
| R-23 | V1, V2 | Research report section 7.1 (lines 2880 to 2975): target "one shared core, thin per-use-case modules", no research file shows it built | Read the report | Confirmed at line 2882 |
| R-24 | V1, V2 | The reuse audit (`.dev/brainstorms/20261127-decide-pipeline/adversarial/debate/reuse-audit.md`) classifies 14 components as 2, 5, 1, 7 (adds to 15), lists defects D11, D12, caller-supplied hashes, no telemetry writer | Read the audit | Not checked |
| R-25 | V1 | Fact 1 (13 distinct models in Tiers 1 to 4), fact 8 (dispatch "belongs inside the Decide module work") and the 61 runs and 1,830 calls arithmetic in `model-alias-risk-evaluation.md` | Read the file, recompute 1 + 5 x 12 runs, 30 calls each | Not checked |
| R-26 | V1 | Proxy log records `RESPONSE backend served model=` | Grep the proxy log format | Not checked |
| R-27 | V1 | Exemplar `03-EXEMPLAR-decision-pack.md` and counterexample `04-COUNTEREXAMPLE-original-summary.md` under `.dev/issues/409/alignment-review-20261127/handoff/` | Glob the folder | Not checked |
| R-28 | V2 | Repo rule: a `/sc:` command must invoke its skill; installed primitives never name a `src/superclaude` path | Read project CLAUDE.md | Matches CLAUDE.md in this session |
| R-29 | V1, V2 | `superclaude install` copies skills to `~/.claude/`, and the CLI updates by a separate action (V1 says inferred, not observed) | Read the install code | Not checked |
| R-30 | V2 | A skill's scripts depend on `uv` and a matching package version being present | Read the skill conventions | Not checked |
| R-31 | V2 | Running `/sc:decide` headless through `claude -p` (marked UNVERIFIED) | Try it | Not checked |
| R-32 | V1, V2 | Per-run agent files with a full model id written outside `src` pin the model on this gateway (both mark UNVERIFIED); named ids can fall back within the tier | Pilot run with proxy log | Not checked |
| R-33 | V1, V2 | Whether a sub-agent can invoke the Skill tool (V1) or start sub-agents (V2) on this gateway | Pilot | Not checked |
| R-34 | V1, V2 | Proposed paths that do not exist yet and must not be cited as fact: `review/decide_cmd.py`, `review/decide/`, `tests/review/decide/`, `tests/skills/decide/fixtures/`, `tests/skills/test_decide_protocol.py`, `scripts/decide_check.py`, `scripts/engine_adapter.py`, `refs/roles.json`, `refs/engine-copies.md` | Glob each; expect none | Not applicable |
| R-35 | V1 | Owner's current direction is Option I (cited as fact in section 8) | Source.md states it; source also says argue from evidence | Matches source.md |
