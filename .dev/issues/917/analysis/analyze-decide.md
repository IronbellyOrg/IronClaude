# Analysis of the code and systems issue 917 (Decide) touches

- Command run: /sc:analyze src/superclaude/cli/review/ (with the other paths named below) --depth deep, run by following `~/.claude/commands/sc/analyze.md`
- Target: the review engine and the surrounding systems that the posted Decide spec (2026-11-27) builds on or extends
- Checked against: `origin/integration` at fb5cf075a (2026-12-17); files were read with `git show origin/integration:<path>` because the checked-out branch is behind it
- Focus: architecture and quality drift between the spec and today's code; no security scan was in scope
- Codegraph: index_state=absent, checked_at=2026-12-17T14:20:01Z; degraded: graph:absent (no codegraph tool in this worker's tool list; the CLI check was not tried; Glob, Grep, Read and git were used)

## 1. Scope and method

The issue proposes a new module (`src/superclaude/cli/review/decide/`), a skill, a command, five agents, a role map and tests. None of them exists, so there is no Decide code to analyse. The analysis therefore covers what Decide would sit on, and compares the spec's claims with the code and docs on `origin/integration`. The claim-by-claim table is in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/917/accuracy-check.md`; this report adds the structure, the findings with severity, and what each means for refactoring the spec.

Metrics:

- 1203 commits and 285 pull-request merges on `origin/integration` since `14a72a60c` (the last commit before the spec).
- `src/superclaude/cli/review/` changed in 10 files, +664 and -116 lines, since `14a72a60c` (`git diff --stat`): `findings.py`, `findings_v2.py`, `ledger.py`, `manifest.py`, `manifest_cmd.py`, `merge_cmd.py`, `telemetry.py`, `telemetry_cmd.py`, `verify_cmd.py` and `data/review-tiers.default.json`.
- No file of the proposed Decide layout exists on `origin/integration` (module, skill, command, five agents, role map, tests).

## 2. What exists today (structure of the review engine)

| Area | Where | State today |
|---|---|---|
| Command group | `src/superclaude/cli/review/__init__.py` lines 19 to 38 | Registers 11 optional modules; a missing module is skipped. `lint_cmd` and `estimate_cmd` are named and absent. A `decide_cmd` would be the twelfth. |
| Panel | `panel.py`, `panel_cmd.py`, `data/review-panel.*.json` (classic, live7, reflect-enterprise, reflect-lite, reflect-pre, reflect-pre-x2, reflect-post, reflect-post-x2, wonsol) | A panel template holds slots with a tier, a count and a strategy (fixed, random, round_robin) and a `distinct_across_slots` flag; `panel resolve` picks one model per slot from the tier file. `wonsol` is the production panel (provisional by owner order): three independent reviewers, `muse-wonder-1.0` fixed (falls back to `claude-sonnet-5-5`), `gpt-6.1-sol`, `muse-ember-1.0`. |
| Tiers | `data/review-tiers.default.json` (version 1.4.0) | Six gateway tier aliases plus three review-seat keys (`tier5a`, `tier5b`, `tier5c`). Two environments: `gateway` (all models available, `launch` map empty) and `anthropic-only` (four models, `launch` maps to `opus`, `sonnet`, `haiku`, `fable`). |
| Findings | `findings.py` (findings-v1 core, shared citation check), `findings_v2.py` (reflect's extension, `LENSES` closed tuple at line 39) | One shared finding model since PR #1068; the grading statement names which rules are core and which are reflect-only. |
| Manifest | `manifest.py` (`STATES`, nine names, line 39) | Coordinator-owned run manifest for a panel run; pinned by `tests/review/test_review_manifest.py`. |
| Ledger | `ledger.py`, `ledger_cmd.py`, `merge_cmd.py` | Typed finding rows and the PASS, REVISE, ESCALATE decision; cap of 4 reviews (3 fix cycles); exit codes 0, 10, 11. |
| Telemetry | `telemetry.py` (`review-telemetry/1`) | `append_record` plus optional evidence groups for the served model (`served`, `substituted`, `unserved`, `unknown`), token lanes, reconciliation and formats. |
| Dispatch | `sc-reflect-protocol/SKILL.md` section 4.3a, panel-mode steps | Not in the CLI. A skill resolves the panel with `superclaude review panel resolve --template @wonsol ... --strict-distinct`, launches each reviewer by its resolved `launch` alias, records each attempt with `review manifest`, and falls back to the old rotation when a `launch` is null. |
| Plan review | `sc-workflow-protocol/SKILL.md` Waves 4 and 4R; `scripts/remediate.py` | Every plan is reviewed by `/sc:reflect --mode pre` (panel by default), repaired by `workflow-reviser` for up to 3 fix cycles, then one Medium pass and one final review. |
| Model rules | `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md` | Skills and commands: aliases only. Ordinary agents: aliases, tier picker ids, or any gateway picker id. Per-call `model` enum: `sonnet`, `opus`, `haiku`, `fable`. |
| Ask detection and relay | `src/superclaude/cli/sweep/asks.py`, `src/superclaude/cli/asks/relay.py`, `module.py` | Sweep finds open asks in session transcripts (a `DECISION NEEDED:` line, an `AskUserQuestion` with no result, an `orca orchestration ask` with no answer) and the relay sends each once to the coordinator Run; both run as engine modules. The sweep's list of injected-text prefixes is marked UNVERIFIED in its own docstring. |

## 3. Findings

Severity is the effect on the spec and on the plan that will be built from it, not a code defect rating.

### High

**H1. The spec's engine-dependency model is obsolete.** The spec calls the engine "a target, not built" with issues 520 and 549 open, so Decide's dependence is "soft" and the first slice must change no engine behaviour. Both issues closed on 2026-12-01 and 2026-12-02, and the engine is in production: the panel is reflect's default Tier 2 engine (PR #1110) and the plan review of `/sc:workflow` runs through it. Evidence: `docs/reference/review-panel-callers.md`, `.dev/research/review-panel-unify/rp-14-closeout-record.md`. Effect: section 11 (engine table), section 14 (the risk rows about 520 and 549) and decision 6 need rewriting as a design on a live kernel. The "five engine needs" table should be redone against today's code: need 1 (manifest stage list) unchanged, need 2 (lens) unchanged, need 3 (shared quote check) half done with no `hard_fail`, need 4 (repair cap) unchanged, need 5 (dispatch) defined for aliases only.

**H2. The model-naming rules the spec rests on have changed.** The spec says agent files are alias-only, that the eval layer is blocked by issues 915 and 916, that a named id cannot reach an agent, and that Route B is untested. Today an ordinary agent file may name a tier picker id or any gateway picker id (`tests/skills/test_model_alias_policy.py`), the 12 sonnet agents already say `claude-gw-tier1b`, and the agent-file route is documented and observed with a catch: a file must exist before the session starts. Effect: the "two layers" design (aliases in agent files, a role map resolved at dispatch) may be replaced by per-role agent files that name a picker id, or kept for the eval's need to change a model without editing files. This is a real design choice, not a wording fix. Also, the spec's rule "native ids only in eval code" (owner answer D8) is compatible with picker ids in agent files, because picker ids are not native ids; the test allows them under `src/superclaude/agents/` and `src/superclaude/cli/review/data/`.

**H3. Dispatch of a panel is still undefined for the gateway environment.** `review-tiers.default.json` has `"launch": {}` for `gateway`, and reflect's panel mode treats a null launch as "run the legacy rotation". So the working panel dispatch only covers the four aliases of `anthropic-only`. A Decide panel of named gateway models has no existing launch path in the engine; it would use the agent-file route (per-model agent files written before the session starts) or a per-call process. Effect: how a Decide review panel of several small models is launched must be settled before the pipeline core is planned, and the answer decides whether Decide can reuse `panel resolve` as is.

### Medium

**M1. Telemetry already has a place for the served model.** `telemetry.py` lines 122 to 132 define `call_evidence` and `grader_evidence` with `served_model`, `proof` (gateway, transcript, label-only, none) and `status` (served, substituted, unserved, unknown). The spec's `models.jsonl` (requested, launched, served, INVALID when they differ) overlaps with this. Decide should either write `review-telemetry/1` records or give a reason to keep its own file.

**M2. The plan-review loop is a new fact for the spec's own cost and process sections.** The spec has no mention of it. Plans for Decide go through panel review and up to 3 fix cycles (4 reviews), then a Medium pass and a final review. The engine's loop cap (4 reviews) and Decide's per-card cap (initial read plus two repairs) now read as two different rules; the spec should say why, or align them.

**M3. D11 is still in the resolver but the main caller works around it.** `resolve_slot` re-admits a used model when a random or round-robin pool is empty unless `strict_distinct` is set (`panel.py` lines 520 to 583), and reflect's panel mode passes `--strict-distinct`. The spec's "ignore D11, report independence unknown after the fact" is a weaker position than the production caller's. It is a decision for the owner, not a code fault.

**M4. Eval model list is partly stale.** `muse-ember-1.1` replaced 1.0 in Tier 4 (2026-12-10); `muse-ember-1.0` survives only as review seat `tier5c`. `glm-5.4` and `qwen4-max` are now ordinary model data, so the "smoke call confirms the id" caveat and the "owner-stated, not in repository data" label can go, while the effort limit (`glm-5.4` refuses `medium`) must enter the role map. `claude-haiku-5-5` now has a score in `MODEL-TIERS.md`. The cost arithmetic of spec section 11 item 9 (343 calls) is unmeasured and unchanged.

**M5. The replay inputs are not in the repository.** The exemplar, counterexample and handoff files (`.dev/issues/409/alignment-review-20261127/handoff/`) and the whole brainstorm folder (`.dev/brainstorms/20261127-decide-pipeline/`) exist only as untracked local files. Only the issue 409 decision record is on `origin/integration`. The spec's test plan needs frozen, tracked fixtures (`tests/skills/decide/fixtures/`, proposed); until then every replay test depends on local files. Issue 409 is closed, so these inputs will not change underneath the test.

**M6. The spec has no invocation path.** Nothing in the spec says who runs `/sc:decide`, or how an open question reaches it. The code that detects open asks and relays them exists (sweep asks and the ask relay, both engine modules, PR #1410) and is the natural starting point; its transcript-prefix list is UNVERIFIED, and issue 1399 (coordinator not resumed after a restart) is open.

### Low

**L1. Line references in the spec have moved.** `__init__.py` lines 19 to 38 still hold; the proxy lines 706 to 711 are now 725 (`_proxy(body=body)`) and 443 (`named_fallback`).

**L2. Name reuse.** `src/superclaude/cli/coord_standing/decide.py` already uses the word `decide` for another command group (`superclaude coordinator-standing decide`). `superclaude review decide` and `/sc:decide` do not collide with it, but the shared word can confuse a search or a reader.

**L3. Exit codes 20 to 29.** Two pattern searches found no use of these codes in `src/superclaude`. The engine, sweep and release code is new since the spec, and the search is not exhaustive, so spec test 12 (no code collides) should stay as written.

**L4. `sc-review-ledger`.** An installed copy exists on this machine; the source tree on `origin/integration` has none. The spec's choice not to depend on it is sound, and the reason can be stated plainly.

### Still true (checked)

`LENSES` is a closed tuple with no test pinning it (the spec's UNVERIFIED item can close as "no pin found"); the manifest's nine-name `STATES` is pinned and edits stay additive; the module loader skips a missing module; `finding-grader` has `tools: Read` (blind by instruction); `evidence-validator.md` line 71 still passes command citations through; the issue 409 record's legend and rows are at the cited lines of `open-decisions.md`; aliases `sonnet` and `haiku` map to `claude-gw-tier1b[1m]` and `claude-gw-tier2[1m]`; nothing of Decide is built.

## 4. Recommendations for refactoring the spec

Refactor, do not rewrite: most sections (card schema, authority labels, the stages, verification, sensitivity, recording, failure-mode table, test plan) describe the pipeline and depend on none of the changed facts.

1. Section 0 and the issue's first lines: delete the "Blocked by #915 and #916" and "alias page out of date" lines; state that both issues and 922 are closed.
2. Sections 11 and 14: replace the "engine unification is a target" text with the live-kernel facts of section 2 above; redo the five-needs table (H1); close the `LENSES` unverified item.
3. Section 11, "Model teams and evals": rewrite the two layers and the launch routes against H2 and H3; decide between per-role agent files with picker ids and a role map resolved at dispatch; record the `glm-5.4` effort limit; update the Ember version, the model list and the claimed scores (M4).
4. Section 11, `models.jsonl`: decide reuse of the telemetry evidence groups (M1).
5. Add a short section on how plans for Decide are reviewed (M2) and align the two cap rules.
6. Add an invocation section (M6) before any plan is written; reuse the sweep and ask-relay code rather than designing detection again.
7. Decide whether D11 stays ignored (M3).
8. Track the replay fixtures in the repository with a hash manifest before the first replay test is written (M5).
9. Keep the exit codes 20, 21 and 22 and their collision test (L3).

## 5. What this analysis could not verify

- No live run was made. The behaviour of `claude -p --model <id>` (Route C) and the "headless hold" named in `review-tiers.default.json` were not examined.
- Whether the gateway serves a given model to a given user, and Luna's current score, were not checked.
- Whether the sweep engine's modules are running on this host was not checked (code only).
- The 285 merges were filtered by title; a merge with an unrelated title could still touch a path above.
- Codegraph was not available, so call-site and dependent counts were not produced; every citation above was read from the file.
