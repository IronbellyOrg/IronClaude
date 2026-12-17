---
title: "Decide: engine module or skill? Merged recommendation"
status: merged-draft
date: 2026-11-27
base: variant-2
convergence: "1.00 on voted rows (36 of 36, 16 of 16 assumptions)"
adversarial_status: success, pending owner review
---

# Decide: engine module or skill? Merged recommendation

Base paper: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/adversarial/variant-2-sonnet-backend.md`. Other paper: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/adversarial/variant-1-sonnet-architect.md`. Nothing here is built. Facts are tagged VERIFIED, UNVERIFIED or FALSE.

## Contents
0. Question, answer and terms
1. Recommendation
2. Pros and cons
3. Reuse by other skills, by agents and by humans
4. Dependency on issues 520 and 549
5. Operations
6. Models and evals
7. Risks
8. Residual disagreements
9. Impact on the Decide spec
10. Owner decisions needed

## 0. Question, answer and terms
**Question.** Decide is the planned pipeline that turns open decisions into a pack a stranger can decide from. Should its code live inside the shared review engine (Option I), or in a skill that calls the engine (Option S)?

**Answer in one paragraph.** Both advocates ended on the same sentence (section 1): Decide's checks live in the engine's code as a `decide` module, but until the engine can launch agents itself, a Decide skill runs the whole pipeline and calls those checks. Confidence is 58 to 60 percent. The first slice changes no engine behaviour. Dependence on the open engine issues is soft, not hard (section 4).

**Terms.**
- **Module:** a folder of code inside the engine package, here proposed as `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/decide/`.
- **Engine:** the shared review code in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/`, reached by the `superclaude review ...` commands.
- **CLI:** the `superclaude` command-line program.
- **Skill:** a protocol folder under `~/.claude/skills/` that a Claude session loads and follows; here `sc-decide-protocol`, started by the command `/sc:decide`.
- **Lens:** a named review type in the engine; the engine accepts three today (spec, reflect-pre, reflect-post) in a fixed list called `LENSES`.
- **Contract:** the files and codes a caller may depend on (section 3).
- **Sweep pattern:** the repo's `sweep` feature, where the CLI does all the work and a thin skill only starts it and relays two facts (VERIFIED, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/adversarial/debate/claims-verification.md`, question 3).
- **Issues 520 and 549:** GitHub issue 520 (Centralized Review Panel, one shared review panel) and issue 549 (Review-Panel Merged Efforts, the owner's tracker for unifying the review engine). Both are open and unassigned, with 0 of 14 boxes ticked.
- **D11:** a known fault where the model-slot resolver re-admits a used model when its pool is empty. The owner said to ignore it for now.
- **INV rows:** numbered assumptions (INV-001 to INV-030) in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/adversarial/invariant-probe.md`, each probed after the debate. Nine were rated HIGH and unaddressed; section 7 closes each.
- **Spec:** `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/merged-requirements.md`.
- **Assessment:** `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/dependency-assessment-520-549.md`.
- **MS-22:** the research report's note that ownership of `cli/review/` is undecided.
- **M1-04, M1-12:** step ids in the engine unification research plan; M1-04 makes lenses data files, M1-12 makes the manifest stage list profile-declared.
- **READY, PARTIAL, EMPTY, AWAITING_OWNER:** Decide result states: all cards pass, some cards blocked, no input, and waiting for an owner answer.

## 1. Recommendation
**The sentence:** "Decide's checks live in the review engine's code as a `decide` module, but until the engine can launch agents itself, the Decide skill runs the whole pipeline and calls those checks."

**Confidence:** 58 percent (advocate 2) to 60 percent (advocate 1). This is a judgement, not a measurement.

**What it means in practice.**
- The human command is `/sc:decide`. No `decide` command exists today (checked 2026-11-27: nothing named decide in `/home/coder/.claude/commands/sc/`). Every command lives in `~/.claude/commands/sc/<name>.md`, and that file must invoke the skill first (repository rule, VERIFIED).
- It is a skill plus a module. It is NOT a thin skill and NOT yet the sweep pattern, because the engine's review commands cannot start agents today, so the skill must run the stages (probe row INV-028, accepted by both advocates).
- The first slice lives in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/decide/` and changes no engine behaviour. It holds the 7 new components, the card schema, the checks, `models.jsonl` and the five `decide-*` agent files (aliases only), registered by one name in the module list at `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/__init__.py` lines 19 to 38 (VERIFIED: the loader skips a missing module).
- It matches the owner's direction of 2026-11-27 that Decide is an engine module (spec section 11). That direction is not used as evidence for the choice.
- The skill folder holds the stage order, briefs, rubric and the one-card chat rules. The module holds everything a script can check.

**Why not the alternatives.** Pure Option S keeps a permanent fork of engine shapes; the repo already holds one unreconciled twin of that kind (section 2). Pure Option I needs `decide run` to start agents, which nobody has proven for Decide (section 3).

## 2. Pros and cons
Tags: VERIFIED (checked in code or files, source named), UNVERIFIED (judgement or not checked), FALSE (a claim a paper made that the check disproved). The source of every VERIFIED and FALSE tag is a row of `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/adversarial/debate/claims-verification.md` ("CV row N") or the assessment.

| # | Option | Pro or con | Point | Tag and source |
|---|---|---|---|---|
| 1 | I (inside the engine) | Pro | One package version and one test suite, so no skew between skill and CLI | VERIFIED qualified: install is two steps, skew is inferred, not observed (CV row 41) |
| 2 | I | Pro | A caller with no Claude session can run the deterministic checks as one command | VERIFIED qualified: a `uv` script is also session-less, so the edge is one command name (CV row 38) |
| 3 | I | Pro | Full model ids may live only under `cli/review/data/` | VERIFIED (CV row 18) |
| 4 | I | Pro | Matches the research target "one shared core, thin per-use-case modules" | VERIFIED as a target; not built (CV row 27) |
| 5 | I | Pro | Fewer copies to reconcile when unification lands | UNVERIFIED (judgement) |
| 6 | I | Con | A stage-list edit meets a test that pins the 9 stage names and 13 recorded manifests | VERIFIED (assessment sections D and E) |
| 7 | I | Con | Collides with planned steps M1-04 and M1-12; five branch layouts unchosen | VERIFIED as plan; no unification branch exists today (assessment section B) |
| 8 | I | Con | The engine package has no recorded owner; 520 and 549 are unassigned | VERIFIED (CV row 45) |
| 9 | I | Con | A Decide fix waits for a package release | UNVERIFIED (advocate 1's own admission) |
| 10 | I | Con (claim withdrawn) | "Engine tests protect spec review" | FALSE: spec review does not call the engine (CV row 37) |
| 11 | S (skill integrating the engine) | Pro | The trust-bearing checks need no engine change | VERIFIED (assessment section E, "earliest Decide work"); the list is location-neutral |
| 12 | S | Pro | Skill scripts need only `uv`, not a matching package | VERIFIED (CV row 38) |
| 13 | S | Pro | An adapter that fails closed on a wrong engine schema string; temp-then-rename writes, `run.lock`, per-card digest | UNVERIFIED: proposals, nothing built; the advocates adopted them for either option |
| 14 | S | Con | Copies of engine shapes drift; the repo already holds an unreconciled twin (skill scripts `review_ledger.py` and `stoprule.py` against `cli/review/ledger.py`) | VERIFIED (CV question 4) |
| 15 | S | Con | A later swap of `roles.json` for `panel resolve` has no plan step; the gateway launch map stays empty on purpose | VERIFIED (assessment section D, row 5) |
| 16 | S | Con | A sub-agent does not inherit the parent's loaded skill; it needs Bash and the Skill tool | VERIFIED (CV row 35) |
| 17 | S | Con | The only engine-first precedent with a thin skill is sweep; there is no precedent for adding a lens or moving skill scripts into `cli/review/` | VERIFIED (CV question 4) |

**Three verified false claims, withdrawn from both papers.**
1. "A CLI cannot launch agents": FALSE. `superclaude reflect run` and the pipeline runner start `claude -p` processes (CV row 33). It is true only for the `review` group as it stands.
2. "Spec review runs on the engine" (paper 1): FALSE. It uses skill scripts `review_ledger.py` and `stoprule.py` (CV row 37).
3. "Skill scripts need a matching package version" (paper 2): FALSE. They need `uv` only (CV row 38).

**Counting correction.** The reuse audit splits 14 components as 2 import, 4 mirror or extract, 1 reuse-agent and 7 new (CV row 28). Both papers wrote 5 mirrors by counting the identity record twice; the source file summed to 15. So 4 components, 5 pieces.

**Not used as arguments:** paper 2's "five gates" overclaim and paper 1's isolation argument against Option S (narrower than stated, row 10).

## 3. Reuse by other skills, by agents and by humans
**The contract.** Callers may depend only on three file formats: `decide-request/1` (input), `decide-card/1` (one card) and `decide-result/1` (output, carrying a state, the absolute path of the pack, `blocked_ids[]` and the engine output schemas it saw). Script paths, imports and agent file names are private. Adding an optional field keeps `/1`; renaming, removing or changing the meaning of a field bumps the number. Files that name their schema keep old runs readable.

**Humans.** Type `/sc:decide --request <abs path> --out <abs dir>`, then read `pack.md` by absolute path. At a terminal with no session, the deterministic subcommands re-check or re-render a finished run. Running `/sc:decide` headless through `claude -p` is UNVERIFIED (CV row 46); there READY means "cards pass the gates", not "decided" (INV-010).

**Other skills.** Load `sc-decide-protocol`; the stage order lives there. The CLI alone gives only the deterministic checks. No other reuse claim stands until `decide run` is piloted (INV-027).

**Agents and sub-agents.**
- An agent needs Bash in its `tools:` list to call the CLI (VERIFIED, CV question 2).
- A sub-agent does not inherit the parent's loaded skills (CV row 35).
- An agent with no tools, such as the blind reader `decide-reader`, can run neither a CLI nor a skill script. Its parent runs the check and passes the result in. This is true under both options.
- Whether a sub-agent may start sub-agents on this gateway is UNVERIFIED locally; the Claude Code documentation says nesting is allowed by default (CV row 36).

**Subcommands named in the contract.** `contract` (prints the schema strings, module version and minimum CLI version), `answer` (an owner answer re-enters a card at the earliest affected stage, only for a card named in `edges.json`), `record-plan`, plus the deterministic checks `intake`, `legend`, `evidence`, `deps`, `claims`, `pack`, `blind-score` and `render`. `run` is listed as "reserved, not available until piloted" (advocate 2 would omit it; section 8).

**Version guard.** Before any other call the skill runs `superclaude review decide contract` and compares every schema string, the module version, a minimum CLI version, and the sha256 digests of the rubric, the stage table and the `decide-*` agent files. On any difference it stops with a named error. An older CLI has no `decide` command at all, and click (the CLI library) then exits 2 with "No such command", the same code as a usage error. So the skill detects that itself and says "installed CLI too old: run the install step" (INV-006).

**Exit codes are Decide's own:** 0 READY, 10 PARTIAL, 11 EMPTY, 12 engine or schema mismatch, 1 failure, 2 usage. AWAITING_OWNER is a delivery state in `result.json`, not an exit code. Warning: 10 and 11 already mean REVISE and ESCALATE in the ledger command, and exit 3 and 4 are used by `stoprule` (advocate 1, round 2, final recommendation item 4; exit 3 also shown in CV question 3). The contract therefore names Decide's meanings and tests them. Existing review commands use 0, 1, 2 and the ledger uses 0, 10, 11, so a fourth convention is not added (paper 1's 0, 1, 2 proposal is dropped).

## 4. Dependency on issues 520 and 549
**Verdict: soft, not hard (verified 2026-11-27 in the assessment).** Both issues are open and unassigned, 0 of 14 boxes are ticked (6 in 520, 8 in 549), no unification plan is written, and no unification branch or open review pull request exists on origin. None of the five engine needs is named in either issue's text. Waiting for them to close would block Decide with no end date, and Decide need not wait. Paper 2's "bounded below by unowned engine work" and paper 1's "no wait at all" are both wrong as written.

**The five engine needs (Decide spec section 11), each with its handling.** The sub-item numbers are proposals for filing under issue 549.

| # | Need | In the plan? | Handling |
|---|---|---|---|
| 1 | Profile-declared stage list with per-card digests | Stage list: planned (M1-12), not started. Per-card digests: not planned | Decide-owned copy inside `review/decide/`, deleted when the M1-12 edit merges. The 9-name `STATES` tuple in `manifest.py` is pinned by `test_review_manifest.py`, so any engine edit must be additive |
| 2 | `decide` lens entry | Planned as a data registry (M1-04), not started; a tuple entry works today | Open choice (section 8): add the tuple entry now, or only when a Decide card goes through the engine's own validation. If added: engine edit, sub-item 2 under 549, replaced when M1-04 merges |
| 3 | Shared hard-fail quotation check | Partly: the plan's check flags and drops nothing | Engine edit, sub-item 1 under 549: lift `_check` from `verify_cmd.py` with a `hard_fail` parameter, when needed |
| 4 | Per-card repair cap | Not planned | Decide-owned. No engine edit exists to delete it, so the record says it stays in Decide until the owner files one under 549 |
| 5 | Dispatch per named model | Left undefined on purpose (owner item O-2 in the research plan: the target environment, still open) | Decide-owned: Decide picks its own launch route first (section 6) |

So the earlier "at most two engine edits" count is not used: two are possible edits, three are Decide-owned (INV-012).

**First slice.** It lives inside `review/decide/` with no engine behaviour change. Any engine edit is a separate small pull request, additive, with a test that the default manifest output, the pinned stage list and the 13 recorded manifests are unchanged. That test widens paper 1's "byte-identical default output" guard.

**Governance.**
- The owner names the reviewer of engine edits and sets a dated checkpoint by chat answer. This replaces "unreviewed for a week", which cannot be observed (INV-030).
- Sub-items under 549 do not change 549's close rule (its item 8).
- The package `cli/review/` has no recorded owner (MS-22), and the unreconciled ledger twin already exists. So every Decide-owned copy carries a recorded deletion trigger in a copy register inside the module.
- A Decide slice with no mention in 549 would bypass the owner's tracker (assessment risk 4). No Decide issue exists yet (checked 2026-11-27).

## 5. Operations
- **Long runs.** `decide run` (if it is ever built) and any stage over 120 seconds run in the background and write a state file that the skill polls. The Bash tool's foreground cap is 600,000 ms and sweep uses 120,000 ms (VERIFIED from the tool description and CV question 3). Run time for 40 cards, 5 agent roles and up to two repairs per card is unmeasured (UNVERIFIED; spec section 15). The contract states a per-stage timeout and a per-run call cap. The thresholds stay provisional until a 40-card dry run is measured before the first release. Advocate 2 would add background polling only after a pilot shows it is needed (section 8).
- **Owner answers.** `decide answer` re-enters a card at the earliest affected stage, only for cards the answer names in `edges.json`. A result state AWAITING_OWNER marks a run waiting for an answer.
- **Write safety.** Writes are temp-then-rename. `run.lock` is created by exclusive create. Each card keeps a digest and revision, and resume reuses a stage output only when digests match. Resume refuses a run whose recorded hashes (rubric, stage table, card template, legend parser, agent files) differ from the files on disk (INV-002). A stale-lock rule and a lock for the skill session's own writes are not yet defined (INV-003, rated Medium; recorded in section 7).

## 6. Models and evals
- **Agent files stay alias-only** (`sonnet`, `haiku`). The alias-policy test `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_model_alias_policy.py` covers the new `decide-*` agent files with no change (VERIFIED, CV row 18). No Opus model is used in this design.
- **Full model ids** may live only under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/data/`; Python files may not hold them (CV row 18).
- **Per-call record.** Decide writes `models.jsonl` itself (requested, launched, served model per call). The engine has a telemetry writer command, but no pipeline step calls it (CV row 13). A served-model collision is reported as "independence unknown".
- **Dispatch.** The engine's tier file says dispatch per model is "not defined yet". Decide owns a dispatch choice first (generated agent files with a full id written outside `src`, or one `claude -p --model <id>` process per role); both are UNVERIFIED for Decide and need a pilot (CV row 48). The pilot is the judge role across 13 models, 3 repeats, 39 runs. A staged eval is 61 runs and 1,830 calls per repeat (CV row 19). A run is INVALID when the proxy-logged served model differs from the requested one.
- **Two dispatchers must not diverge** (INV-023): the skill session uses Agent-call aliases, while a later `decide run` would use named ids that the proxy may serve with another model of the tier. Results are comparable only when the served model is recorded for both.
- **Links.** Risk evaluation: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/model-alias-risk-evaluation.md`. The two model-id issues being filed on 2026-11-27 are recorded in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/DONE.txt`; that file did not exist when this was merged. The orchestrator then checked GitHub (2026-11-27 17:35 UTC): they are issue 915 (Allow agent calls to accept ccsession model IDs as well as standard CC model aliases) and issue 916 (Refactor all agents to use ccsession model IDs instead of CC aliases), both open, with 916 linked as a sub-issue of 915 (VERIFIED).

## 7. Risks
Likelihood and impact (Low, Medium, High) are the orchestrator's judgement, not measurements. The first nine rows are the probe rows rated HIGH and unaddressed; the closing in each is what both advocates accepted or qualified.

| Risk | Likelihood | Impact | Closing |
|---|---|---|---|
| INV-001: skill, agent files, CLI and engine data carry versions, only the engine schema is checked | Medium | High | ACCEPTED. The version guard of section 3, which also compares the `decide-*` agent file digests and a minimum CLI version |
| INV-002: the rubric lives in the skill but the CLI computes the verdict, so one card could flip with no record | Medium | High | ACCEPTED. `result.json` records sha256 digests of the rubric, stage table, card template, legend parser and agent files; verdict and resume refuse mixed hashes |
| INV-004: owner answers arrive days after the run ended, and no subcommand re-enters a card | High | High | QUALIFIED. `decide answer` and `record-plan` exist; an answer counts only for a card it names; AWAITING_OWNER is a state, not an exit code |
| INV-006: an older CLI has no `decide` command, so click exits 2, not 12 | Medium | High | ACCEPTED. Exit 12 is reserved for schema mismatch; the skill's own probe reports "installed CLI too old" with the fix command |
| INV-012: "two engine edits" hides five needs | High | High | ACCEPTED. All five are listed with their handling (section 4); dispatch and the per-card cap are Decide-owned, not planned |
| INV-018: 40 cards cannot be assumed to finish in one foreground call | Medium | High | QUALIFIED. Background and poll (section 5); thresholds unmeasured until the dry run; advocate 2 adds it only after a pilot shows the need |
| INV-027: reuse by other skills is claimed for the arrangement alone | High | High | ACCEPTED. Other skills load `sc-decide-protocol`; the CLI alone gives deterministic checks only |
| INV-028: "thin skill" and "skill runs the orchestration" are different skills | High | High | ACCEPTED. The wording is "skill plus module", not "thin" and not the sweep pattern |
| INV-030: "filed under 549" assumes someone reviews it | High | High | QUALIFIED. The owner names the reviewer and a dated checkpoint by chat answer; 549's close rule is unchanged |
| Collision with the unification (M1-04, M1-12, five branch layouts) | Medium | High | Small additive pull requests while no unification branch exists (assessment); deletion trigger on every copy |
| A test pins the `LENSES` tuple | Medium | Medium | UNVERIFIED whether any test pins it; check before any lens edit (INV-022) |
| Skill and CLI drift (install is two steps) | Medium | Medium | The version guard; skew is inferred, not observed |
| Ownership of `cli/review/` is undecided (MS-22), and an unreconciled ledger twin exists | High | Medium | Copy register with deletion triggers; owner names the reviewer (section 10) |
| Exit codes 10 and 11 collide with the ledger's meanings | Medium | Medium | Contract names Decide's meanings and tests them (INV-013) |
| A module that fails to import is skipped silently by the loader, so Decide vanishes | Medium | Medium | The skill's own probe treats a missing `decide contract` as an error, not as "not installed" (INV-007) |
| No owner list given, so every premise is labelled non-owner yet the run can exit READY | Medium | Medium | The owner-identity input is still undesigned (spec section 15); no state for "owner list missing" yet (INV-009) |

Probe rows rated Medium or Low and not listed above are recorded in the probe file and are not closed here.

## 8. Residual disagreements
The two advocates agree on everything voted (36 of 36 rows, 16 of 16 assumptions). They still differ on three points; both views are recorded.

| # | Point | Advocate 1 (module first) | Advocate 2 (skill first) |
|---|---|---|---|
| a | The `decide` entry in `LENSES` and the lift of `_check` | Do both now, as two small pull requests | Only when a Decide card goes through the engine's own validation or a second consumer appears; UNVERIFIED whether the first slice needs either |
| b | `decide run` in the first contract | List it as "reserved, not available until piloted" | Omit it; whether one `claude -p` process per role keeps Decide's tool limits (a reader with no tools) is UNVERIFIED |
| c | Confidence | 60 percent | 58 percent |

**What would flip the recommendation to a standalone skill.** Any of: the owner will not accept the engine edits under 549; the edits cannot be made additive; `cli/review/` ownership settles toward skill scripts (MS-22), which would make the skill route the repo's norm. Advocate 2 adds: the `__init__.py` edit sits unreviewed, or a unification branch appears and touches `manifest.py`, `findings_v2.py` or `verify_cmd.py`. Advocate 2 would flip to the pure engine route if a pilot shows one `claude -p` process per role keeps Decide's tool limits.

## 9. Impact on the Decide spec
These edits to `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/merged-requirements.md` are listed only. None is applied.

1. **Section 11, layout.** Replace "The one checking script, `decide_check.py`" with a module under `review/decide/` that holds the checks. Keep `/sc:decide` as the command and the skill as the orchestrator. State "skill plus module", not "thin skill".
2. **Section 11, subcommands.** Add `contract`, `answer` and `record-plan` (the last moves out of `decide_check.py`); keep `intake`, `legend`, `evidence`, `deps`, `claims`, `pack`, `blind-score`, add `render`. List `run` as "reserved, not available until piloted".
3. **Section 11, contract.** Add the three file formats, the result states (READY, PARTIAL, EMPTY, AWAITING_OWNER), the exit codes (0, 10, 11, 12, 1, 2) with the warning about the ledger's 10 and 11 and the stoprule's 3 and 4, and the version guard with sha256 digests.
4. **Section 11, components table.** Replace "the module work includes" wording for the five engine needs with the handling table of section 4 of this document.
5. **Section 9.** State that the recording plan is checked by the `record-plan` subcommand of the module, run through the CLI, not by hand.
6. **Section 12.** Add tests for the contract and version guard, version skew (older CLI gives "installed CLI too old"), the exit-code collision, the 40-card dry run, and the background poll. Add a byte-identical test over the default manifest, the pinned stage list and the 13 recorded manifests for any engine edit.
7. **Section 14.** Add the risk rows of section 7 of this document.
8. **Section 15.** Rewrite decision 6 as the sequencing recommendation of section 1 of this document. The spec lists 7 decisions today, so add a new decision 8 (reviewer and dated checkpoint for engine edits, section 10 of this document).

## 10. Owner decisions needed
Each question is yours alone to answer in chat; I record the answer.

1. **Adopt the recommendation of section 1 (skill plus module)?** Yes: the spec is revised as in section 9 and the first slice starts inside `review/decide/`. No: say which option you prefer, and the flip conditions of section 8 decide the rework.
2. **Who reviews engine edits, and by what date is the first checkpoint?** Name a person and a date. This answer replaces "unreviewed for a week" and is the control for the HIGH risk INV-030. No answer: engine edits are not filed and Decide keeps every copy inside its module.
3. **May Decide file its engine edits as sub-items under issue 549, leaving 549's close rule unchanged?** Yes: the sub-items are filed and the owner's tracker stays the single record. No: the engine edits wait for the unification plan, which has no date.
4. **Add the `decide` entry to the `LENSES` list and lift `_check` now, or only when needed?** Now: two small pull requests go first. Only when needed: neither is made until a Decide card uses the engine's own validation.
5. **List `decide run` in the first contract as reserved, or omit it?** Reserved: callers see where it will go. Omit: nothing is promised before a pilot.
6. **Approve Decide's own exit codes (0, 10, 11, 12, 1, 2)?** Yes: they are written into the contract and tested. No: tell me the scheme and the tests change.
7. **Approve a measured 40-card dry run before the first release?** Yes: the run time and the call cap are set from data. No: the thresholds stay provisional.
