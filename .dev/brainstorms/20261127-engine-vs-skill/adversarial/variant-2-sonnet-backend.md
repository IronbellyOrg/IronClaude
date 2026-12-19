# Position paper: build Decide as a skill that integrates the Review Panel engine (Option S)

Persona: backend engineer (data integrity, scalability, fault tolerance). Date: 2026-11-27. Status: position paper for an adversarial debate, not a decision. Nothing here is built. Facts I checked in code on 2026-11-27 are cited by path; anything I did not check is marked UNVERIFIED. I did not read the dependency assessment for issues 520 and 549, so every statement about their progress is UNVERIFIED unless it comes from the source brief.

Terms used once and explained here: "Decide" is the pipeline that turns open decisions into a pack a stranger can decide from. "The engine" is the shared review code in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/`, reached by `superclaude review ...`. Issue 520 (Centralized Review Panel) and issue 549 (Review-Panel Merged Efforts) are the two open, unassigned GitHub issues that would unify the engine. Option I builds Decide inside the engine; Option S builds a skill (`sc-decide-protocol`, command `/sc:decide`) that calls the engine as a service. Defect D11 is the known fault where the model-slot resolver re-admits a used model when its pool is empty; the owner said to ignore it for now.

## 1. Position

Build Decide as a skill. Let it call the engine only through the commands that already exist and are tested, keep its own copies of the few shapes the engine lacks, and put a contract test between each copy and its engine original. Do not change the engine for Decide. Move Decide into the engine later, when the engine's unification is real and a second module needs the same changes.

The reasoning is a backend one. Decide's value is that its checks are trustworthy: a card is done only when a script gate and a blind-reader gate both pass. A component that must be trustworthy should depend on interfaces that are stable and tested today, not on an engine whose unification is a target and whose own shadow-mode exit gate failed on 2026-11-13 (13 of 20 runs passed). Option I makes Decide's first release wait on five engine changes. Option S makes it wait on none.

## 2. The strongest case for Option I

I state it as its owner would.

- One source of truth. A copied function can drift from its original; a shared one cannot. Option I has zero copies.
- One install path. Every caller reaches Decide through the `superclaude` CLI, which has an installed entry point (`src/superclaude/cli/main.py` line 592 registers the `review` group). A skill's scripts run from `~/.claude/skills/`, which depends on `uv` and a matching package version being present.
- The engine gets better for everyone. A profile-declared stage list, a lens registry and a shared hard-fail quotation check help reflect and spec review too. The engine's tier file admits "dispatch mechanism per model not defined yet"; defining it once serves all modules.
- It matches the owner's direction of 2026-11-27 and the research report's target architecture (section 7.1, "one shared core, thin per-use-case modules").
- Machine callers get exit codes and JSON from a CLI, with no model session needed for the deterministic stages.

These are real. My answer is about order and risk, not about the end state.

## 3. Architecture and public interface (point 1)

All paths below are proposals. Maintainers edit under `src/superclaude/` and run `make sync-dev`; installed files never name a `src/superclaude` path, per the repository rule.

| Piece | Where it lives |
|---|---|
| Command | `~/.claude/commands/sc/decide.md`, which must invoke the skill first (repository rule) |
| Skill | `~/.claude/skills/sc-decide-protocol/SKILL.md`, with `refs/stages.md`, `refs/rubric.md`, `refs/roles.json`, `refs/engine-copies.md`, `templates/card.json` |
| Scripts | `scripts/decide_check.py` in that skill folder (subcommands `intake`, `legend`, `evidence`, `deps`, `claims`, `pack`, `blind-score`, `record-plan`) and `scripts/engine_adapter.py` (the only file that calls `superclaude review`) |
| Agents | `~/.claude/agents/decide-collector.md`, `decide-advocate.md`, `decide-judge.md`, `decide-grader.md`, `decide-reader.md`, aliases only |
| Run data | `<out>/` chosen by the caller as an absolute directory: `request.json`, `cards/<id>.json`, `edges.json`, `claims.json`, `checks.json`, `models.jsonl`, `pack.md`, `result.json`, `run.lock` |

**Public interface, three layers.**
1. Human or skill entry: `/sc:decide --request <abs path to request.json> --out <abs dir>`.
2. Script entry, for anything that can run Bash: `uv run python ~/.claude/skills/sc-decide-protocol/scripts/decide_check.py <subcommand> --out <abs dir>`. Exit codes (proposed): 0 READY, 10 PARTIAL, 11 EMPTY, 1 error, 2 engine contract broken.
3. File contract, the one that matters: `request.json` in, `result.json` out. `result.json` carries `schema: "decide-result/1"`, `state` (READY, PARTIAL, EMPTY, FAILED), absolute `pack_path`, `cards_total`, `blocked_ids[]`, and `engine_contracts[]` (each engine command used, with the output schema string it saw). Cards carry `schema: "decide-card/1"`.

**How the engine is used.** `engine_adapter.py` calls `superclaude review panel resolve` (verified in `panel_cmd.py`: options `--template`, `--tiers`, `--env`, `--run-id`, `--strict-distinct`; it prints schema `review-panel-resolution/1`). It may call `manifest` and `ledger` where they fit. It checks the printed schema string and fails closed with `E-ENGINE-CONTRACT` if it is not the one it was built against. Nothing else in Decide imports engine code.

**Data integrity, where I would spend the effort.** Every write is write-temp-then-rename. `run.lock` is created with exclusive-create so two callers cannot write the same `<out>`. Each card stores a digest and a revision; `edges.json` drives which dependent cards are invalidated when an owner answers one. A run that dies midway resumes because stage outputs are files with digests, not session memory.

## 4. Reuse by a skill, an agent and a human; versioning (point 2)

**Another skill.** It runs the Skill tool on `sc-decide-protocol`, or tells its session to run `/sc:decide` with a `request.json`, then reads `result.json`. This is how reflect already uses the engine: its skill calls `superclaude review cluster` from numbered steps in `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (line 347 is one such call). It relies on the request schema, the result schema, the exit codes and, if it reads cards, the card schema.

**An agent, including a sub-agent started by an agent call.** Decide launches its own agents (collector, advocates, judge, grader, reader), so its runner needs the Agent tool. A sub-agent with only Read, or one whose parent did not give it the Agent tool, cannot be the runner. Whether a sub-agent may start sub-agents on this gateway is UNVERIFIED. The contract that works in every case: the sub-agent writes `request.json` and returns its path to its parent, and the parent (or any session with the Agent tool) runs Decide and hands back `result.json`. A sub-agent that only needs a re-check or re-render can run `decide_check.py pack` itself if it has Bash. Option I has the same limit for model calls, because a CLI cannot launch Claude agents either; only the deterministic stages get easier.

**A human.** In chat: `/sc:decide --request ... --out ...`, then read `pack.md` by absolute path and answer one card at a time. At a terminal with no session: `decide_check.py pack|claims|evidence --out <dir>` re-checks or re-renders any finished run. Running `/sc:decide` headless through `claude -p` is UNVERIFIED.

**Versioning and what breaks.**
- Three version strings: `decide-request/1`, `decide-card/1`, `decide-result/1`. Adding an optional field keeps the number. Renaming, removing or changing the meaning of a field bumps it. `decide_check.py` refuses a file whose major number it does not know instead of guessing.
- If Decide changes, callers break only on a major bump, which the skill lists in a `CHANGES` section. Old run folders stay readable because every file names its schema.
- If the engine changes, only `engine_adapter.py` can be affected. A changed `panel resolve` output fails closed at the schema check with a named error, so the caller sees "engine contract broken" and not a silently wrong model pick. Under Option I the same engine change lands inside Decide and reaches every caller at once, because they share one package and one release.

## 5. Dependency on issues 520 and 549, and what can start now (point 3)

**Dependency.** Option S depends on neither issue. Of 14 Decide components in the reuse audit (`.dev/brainstorms/20261127-decide-pipeline/adversarial/debate/reuse-audit.md`), 2 reuse the engine by import or call today (model-slot resolution, the alias-policy test), 5 mirror or extract engine shapes (manifest, citation check, repair cap, claim schema, identity record), 1 reuses an agent with a new rubric, and 7 are new with nothing comparable in the engine (lens registry, debate, recording writer, pack checker, authority labels and legend parser, card rendering, dependency graph). So 8 of 14 need no engine change under either option, and the remaining 5 mirrors work as copies.

**Option I's gate.** Option I needs five engine changes before Decide runs inside the engine: a profile-declared stage list (the manifest's `STATES` is a fixed 9-name tuple, `manifest.py` line 39), a lens registry (`LENSES` is a closed 3-name tuple, `findings_v2.py` line 36), a shared hard-fail quotation check, a per-card repair cap, and a defined dispatch per model. Issues 520 and 549 are open and unassigned (source brief). Whether any of these five is scheduled is UNVERIFIED; I did not read the dependency assessment. Time to a first working Decide under Option I is therefore bounded below by engine work that has no owner today. I give no day count: none is measured, and anyone who gives one is guessing.

**What can start now under Option S.** The 7 new components and the 5 mirrors are all inside the skill folder. The first slice I would build is the one that carries the trust: `decide_check.py` `pack`, `claims` and `evidence`, the card template, and the exemplar and counterexample tests. Those need no model call and can be proven with fixtures in `tests/skills/decide/fixtures/` before any agent is written.

## 6. Engine changes, coupling and divergence (point 4)

**Engine changes needed.** Option S: none. Option I: the five above, owned by whoever owns issues 520 and 549 (no assignee today) and reviewed against reflect, which uses the same manifest and cluster code. The engine has 23 test files under `tests/review/` that pin current behaviour (for example `test_review_manifest.py`, `test_review_findings_v2.py`); each stage-list or lens change must keep them green, so Option I's cost includes regression risk to reflect, a working consumer, for the benefit of a consumer that does not exist yet.

**Coupling to an unfinished engine.** The engine is moving. Its manifest does not yet check the recount or `deps.prev` links (listed as missing in the research, UNVERIFIED by me), nothing writes its telemetry, and its panel validation takes no profile rules (`panel_cmd.py` calls `validate_panel` without one, audit defect D12). Putting Decide's pass-or-fail gates on top of those parts means Decide's own correctness depends on code that is still changing. Under Option S the adapter shields Decide: it consumes one command's schema-tagged output and nothing else.

**Divergence from copying.** This is Option S's real cost, and I will not hide it. Five shapes are copied: manifest hash chain, quote check, repair cap, claim schema, identity record. Three controls:
1. `refs/engine-copies.md` lists every copy with the engine source function it mirrors, the reason, and the retirement trigger (the engine exposes a shared function).
2. A contract test runs each copy and its engine original on one shared fixture set and fails if results differ. The test lives in the repository where both exist. Example: Decide's quote check against `verify_cmd._check` (`verify_cmd.py` line 42) on missing-file, out-of-range and quote-not-found cases.
3. Copies are small. The quote check is one function; the hash chain is `sha256_json` plus an atomic save.

The skill never imports engine internals, only calls the CLI, because installed skills run in other projects where the source tree does not exist.

## 7. Testing, the alias-policy test, replay and mutation (point 5)

**Alias-policy test.** `tests/skills/test_model_alias_policy.py` fails any agent, skill or command frontmatter model that is not `opus`, `sonnet`, `haiku` or `inherit` (three issue-worker pins excepted), and it reads `src/superclaude` only. Decide's five agent files fall under it automatically as long as they stay alias-only. The opus alias is not used by Decide. Nothing about Option S weakens this test; Option I does not change it either.

**Exemplar replay and counterexample.** Fixtures at `tests/skills/decide/fixtures/` (proposed): the accepted exemplar converted to cards, the rejected counterexample, and frozen issue 409 inputs. Runner: `uv run pytest tests/skills/test_decide_protocol.py`. Deterministic parts (`pack`, `claims`, `evidence`, `deps`, `blind-score` on canned reader output) run in ordinary CI. Live-agent steps run on release, not in CI, as the spec already says.

**Mutation tests.** Each is a script-level assertion: delete each required card field in turn and `pack` must fail naming card and field; forge an owner label on an agent default and the check must fail; remove one claim row among forty and `claims` must fail coverage; force one card past two repairs and the pack must be PARTIAL with its dependents BLOCKED. All of these test Decide's own scripts, so none needs engine code. That is the practical argument for the skill: the tests that prove trust run in seconds and break only when Decide breaks.
## 8. Model configuration and evals (point 6)

**Facts.** The aliases `sonnet`, `haiku` and the opus alias map to Tiers 1b, 2 and 1a in this workspace. The Agent-call `model` parameter takes only aliases. A named model id is not a pin: the proxy can fall back to another model of the same tier. The engine's own tier file says dispatch per model "not defined yet", and telemetry has no writer. The owner wants evals across Tiers 1 to 4 through ccsession ids, starting with 3 or 4 models.

**Option S's answer, in two layers.**
- Production: agent files are alias-only, so the policy test passes. The role-to-alias map is data in `refs/roles.json`. Decide records requested, launched and served model per call in `<out>/models.jsonl` itself, because the engine has no telemetry writer. A served-model collision is reported as "independence unknown", as the spec requires.
- Evals: a script generates per-run agent files with a full model id in frontmatter, written under the run directory and outside `src/superclaude`, so the policy test does not read them. That route is UNVERIFIED on this gateway; a pilot (one role, a few models, three repeats) must confirm it before the matrix. The served-model join against the proxy log is a hard gate either way, since a named id can be served by another model.

**Why this does not wait for the engine.** The dispatch gap is real, but evals need a working mechanism now, not a general one. If the skill proves a mechanism in the pilot, that is exactly the evidence the engine needs to define dispatch correctly. Under Option I the pilot cannot start until the engine defines dispatch, so the evals would wait on the thing they are meant to inform. When the engine's `launch` map is filled in, `roles.json` is replaced by a call to `panel resolve` and nothing else changes for callers.

## 9. Maintainability and migration (point 7)

**Moving later, S to I.** Cheap by design. The card, request and result schemas do not change, so run folders and callers stay valid. The steps: move `decide_check.py` pieces into a `decide` package under the engine; replace `engine_adapter.py` calls with imports; delete each mirrored copy as the engine function becomes shared (the `engine-copies.md` list is the checklist); keep `/sc:decide` and make the skill a thin caller of `superclaude review decide`; leave the script path as a shim for one release. The engine changes that Option I needs up front are then done once, with a working Decide to test them against, which is a better test than a spec.

**Moving the other way, I to S.** Dearer: Decide would be entangled with engine stage lists and lens tuples, and extracting it means undoing edits other modules may depend on.

**Maintainability.** One folder holds all of Decide. Under Option I a Decide fix is an engine release.

## 10. Failure modes, recommendation, confidence (point 8)

**Failure modes under Option S, with controls.**
- Engine output changes: fails closed with `E-ENGINE-CONTRACT`.
- Copy drifts from original: contract test and register (section 6).
- CLI absent or older: the adapter checks the schema string before any run and stops with a named error.
- Two callers write one `<out>`, or a run dies midway: `run.lock` and digest-carrying stage files (section 3).
- Sub-agent without the Agent tool: request and result hand-off to the parent (section 4).
- Permanent fork: the copies never retire. This is my paper's main weakness (below).

**Recommendation.** Build Decide as a skill now (Option S), with the adapter, the copy register and the contract tests, and plan the move into the engine as a later step triggered by evidence, not a deadline. Confidence: 70 percent that this is the better path for the first release. It is a judgment from the audit and the code I read, not a measurement.

**Evidence that would flip me to Option I.**
1. The dependency assessment (not read by me) shows issues 520 and 549 assigned, with the stage-profile and lens-registry changes in review within the window Decide is meant to ship in.
2. A second module besides reflect and Decide that needs the same engine changes, so the engine work pays for itself.
3. Two or more of the five mirrored copies fail their contract test in the first three engine releases, showing that copying is costing more than it saves.
4. A required caller that cannot run a skill at all (for example a CI job with no Claude session) and needs the deterministic stages as a plain `superclaude review decide` command.

**Main weakness of this paper, and its cheapest control.** The weakness is that "temporary" copies become permanent and quietly diverge. The cheapest control is the contract test plus the `engine-copies.md` register, because it costs one fixture set and one test file, and turns divergence from a silent fault into a failing build. If the debate judges that control too weak, that is the strongest point for Option I.
