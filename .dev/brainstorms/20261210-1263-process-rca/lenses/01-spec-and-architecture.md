# Lens 01: Spec and architecture (issue 1263 process RCA)

Tags: VERIFIED (opened in this run), INFERRED (reasoned from verified facts), UNVERIFIED, MISSING (searched, not found).

## 1. Stage and scope

This stage is the written design that fixed what the relay, the Run rule and project scope must do: decision records, invariant tables and the contract text that shipped them.

- 980 spec: `.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm-decision.md`, `.../brainstorm/merged-requirements.md`, `.../brainstorm/adversarial/{invariant-probe,diff-analysis}.md`.
- 755 spec: `.dev/archive/worktree-leftovers-20261201/issue-755/.dev/issues/755/{run-policy-open-items.md,run-policy-debate/merged-recommendation.md,run-policy-debate/analyze-report.md,run-policy-debate/adversarial/diff-analysis.md}`.
- 1094 spec: `.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-184542/artifacts/scope-decision.md` and `coder-launch-prompt-requirements.md`.
- Shipped architecture text: `src/superclaude/core/WORKER-CONTRACT.md` (Run rule :97-109, ask safety net :153-158, WC-19 :372-379, claimed-session Run rule :450).
- Skills that govern specs: `src/superclaude/commands/spec-panel.md`, `src/superclaude/commands/design.md`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (UC-1) and `refs/coverage-mapping.md`.

## 2. Evidence reviewed

All VERIFIED (opened in this run):
- 980: brainstorm-decision.md (all), merged-requirements.md:135-174, 210-269, 330-384, invariant-probe.md (all), diff-analysis.md:70-94, debate-transcript grep.
- 755: merged-recommendation.md (all), open-items.md (all), analyze-report.md:14, diff-analysis.md:52, debate-transcript.md:37.
- 1094: scope-decision.md (all), coder-launch-prompt-requirements.md (all), `.dev/issues/1094/issue-summary.md:7`.
- WORKER-CONTRACT.md:95-160, :368-379, :446-451.
- `orca orchestration run-list --help` (2026-12-10): only `--limit`, `--cursor`, `--json`, pairing and environment options; no project filter.
- spec-panel.md:55-214, design.md (all), sc-reflect SKILL.md:39, :110, :278-299, coverage-mapping.md:1-40, sc-adversarial SKILL.md:1109-1133, 980 reflect REPORT.md grep.

## 3. What this stage should have caught, and why that expectation is fair

The spec had to say, for each component, who starts it, in what state it starts and where its inputs come from. The defect is an input with no stated source: the automation session sends to "the Run", but nothing says how a session that starts with no Run finds it. That expectation is fair on the stage's own terms:

- The 980 spec itself chose a fresh session: `--fresh-session` because `--extra-agent-args` cannot be combined with `--reuse-session` (merged-requirements.md:235, VERIFIED), and it called that agent "not a bound worker" (merged-requirements.md:249, VERIFIED). It then wrote the send verb as `--to run:<validated run id>` and noted "a sender in no Run must use `run:<id>`" (merged-requirements.md:248, VERIFIED). The spec knew the sender has no Run and left the id as a placeholder.
- The 755 debate knew the host held many Runs: "the issue reports 59 earlier Runs" (analyze-report.md:14, VERIFIED), and listed "UNVERIFIED: whether a Run is scoped to one project" (merged-recommendation.md:71, VERIFIED).
- 1094's own premise is that "The Orca inbox, terminal, worktree and prompt-wait listings cover every project on the host" (WORKER-CONTRACT.md:374, VERIFIED).
- spec-panel promises a "Zero/Empty Attack" on "every input, argument, and collection" (spec-panel.md:76, VERIFIED) and an Initial Value per state variable (:214, VERIFIED); a fresh session's bound Run starts as "none".

## 4. What it actually checked

**Issue 980.** The invariant probe raised the unbound agent as INV-002 but framed it as permission: "The fresh automation agent is permitted to send the relay (Bash permission, which verb)" (invariant-probe.md:8, VERIFIED). Its final row says the verb is named and only permission and output surface are unshown (invariant-probe.md:38, VERIFIED). Assumption A-008, "One coordinator owns the Run, and the automation's runs do not overlap", was surfaced (diff-analysis.md:82, VERIFIED) and settled as "QUALIFY: lock, not trust" (debate-transcript.md:153, VERIFIED), which answers only the overlap half. The residual list asks "Whether the unbound automation agent may send the relay" (merged-requirements.md:355, VERIFIED), not which Run. The decision record carries the placeholder `--to run:<id>` (brainstorm-decision.md:39, VERIFIED). The INV-003 gate table checks precheck, start time, send permission, receipt, owner output and dead coordinator (merged-requirements.md:338-345, VERIFIED); no gate is "the session found exactly one Run".

**Issue 755.** The binding rule was written as: null `run-current` and "one Run listed: bind it. Several: stop and report" (merged-recommendation.md:29, VERIFIED), shipped at WORKER-CONTRACT.md:102 (VERIFIED). `run-list` has no project filter (help output, VERIFIED), so on a host with 59 or more Runs the "exactly one" branch can never be taken and every unbound coordinator reaches "stop and report" (INFERRED). The restart line says "rebinds to the project's existing Run" with no lookup (WORKER-CONTRACT.md:103, VERIFIED). The unbound-after-restart case was listed as INV-003 and assigned to "The phrase-pinned test plus a disposable restart test" (open-items.md:28, VERIFIED); a phrase pin cannot settle a lookup (INFERRED). Assumption A-002 "The unit of the policy is the project (repository), not the coordinator session" was UNSTATED in both variants (diff-analysis.md:52, VERIFIED) and ACCEPTED without a mapping from project to Run (debate-transcript.md:37, VERIFIED).

**Issue 1094.** The spec-route was "design" (issue-summary.md:7, VERIFIED), but no `/sc:design` output exists; the design step became a three-option table inside the plan (scope-decision.md:5-13, VERIFIED; MISSING design file, per the enrichment search of `.dev/designs` and `docs/designs`, re-checked by name only). It defined project scope for messages as "the Run the coordinator is bound to" (scope-decision.md:26, VERIFIED), so project identity rests on a binding that 755 never made findable. The one sentence that asked the right question was filed as a question for the Coder owner: "is that guaranteed at launch, or should the prompt say to bind first under the Run rule of the contract?" (coder-launch-prompt-requirements.md:30, VERIFIED). WC-19 lists inbox, terminal, worktree and prompt-wait listings as host-wide (WORKER-CONTRACT.md:374, VERIFIED) but not `run-list`, so the Run rule's count was not re-read in light of WC-19 (INFERRED).

**Contract consistency.** The claimed-session Run rule says the coordinator "rebinds with `run-use` to the `run_id` of the last open handoff's `execution`" and in the same bullet "The Run id always comes from Orca, never from the handoff" and "Issues 755 and 786 own the Run lifecycle; this rule is the minimum until they settle it" (WORKER-CONTRACT.md:450, VERIFIED); 755 closed without settling it (INFERRED from :103). The safety net sends "to the Run's inbox" (:157, VERIFIED), "the Run" undefined for an automation session.

**Where the cases had to appear.** Fresh session: merged-requirements.md 4.4 and the INV-003 gates. Restart: WORKER-CONTRACT.md:103. Several Runs: the 755 binding rule and A-008. Several projects: scope-decision.md:26 and WC-19's listing list. Each exists and omits the Run source (VERIFIED presence, INFERRED effect).

**Skills.** `/sc:design` checks code callers and blast radius with codegraph (design.md:59-65, VERIFIED) and its only "fresh" hits are the codegraph `index_state` (design.md:47, :57, VERIFIED); it has no runtime launch-context or initial-state step. spec-panel has the right tools, Zero/Empty and Sequence attacks (spec-panel.md:76, :79) and a State Variable Registry under `--focus correctness` (spec-panel.md:212-214), all VERIFIED; it was not run on any of the three specs (MISSING: grep of the three task packages, `.dev/issues/980`, `.dev/issues/1094` and the 755 archive for `spec-panel` found only logs and overlay hashes). Reflect UC-1 maps spec requirements to tasks (coverage-mapping.md:18-40, VERIFIED) and skips the interaction scan in UC-1 (SKILL.md:299, VERIFIED); it can only find a gap that the spec states. The 980 UC-1 took the issue `source.md` as its spec (REPORT.md:3, VERIFIED) and has no hit for relay, automation, unbound or restart (grep, VERIFIED); the relay command was added later (brainstorm-decision.md:59, VERIFIED), so no spec gate reviewed it (INFERRED).

## 5. Why it missed

1. Every spec wrote "the Run" with a definite article (owner decision D3 "bound to the Run", brainstorm-decision.md:5; WORKER-CONTRACT.md:157), so the Run read as a given, not an input (VERIFIED text, INFERRED effect).
2. The 980 probe filed the fresh agent under a permission question (invariant-probe.md:8); no probe category asks where each input comes from (VERIFIED text, INFERRED effect).
3. A-008 (980) and A-002 (755) each joined two claims in one row; the debate settled the easier half (VERIFIED rows, INFERRED cause).
4. Open HIGH items went to checks that could not decide them: 755 INV-003 to a phrase pin (open-items.md:28); 980 INV-002 to pilot C0, and the paid harness passes `--run` (codebase-context.md section 3.3; UNVERIFIED in this run) (INFERRED).
5. 1094 skipped the design its spec-route named and sent the launch question to another owner (VERIFIED).
6. The relay entered the scope after the only spec gate that ran, so no gate read its spec (VERIFIED order, INFERRED effect).

## 6. Deficient characteristics

Never asked:
- N1. No spec lists, per component, its launch paths (person, `worker-start`, automation, restart) and the state each starts in.
- N2. No spec states the source of each runtime identifier (Run id, project, workspace).
- N3. No review applied the "listings are host-wide" fact (WC-19) to every listing the contract counts (`run-list`).
- N4. `/sc:design` has no runtime-context step; spec-panel never ran.

Asked and got wrong:
- W1. 980 INV-002: asked about the unbound agent, answered only permission.
- W2. 755 "whether a Run is scoped to one project" and INV-003: asked, left UNVERIFIED, then a count rule that depends on them shipped.
- W3. 980 A-008 and 755 A-002: two-part assumptions settled on one part.
- W4. 1094 Task 7: asked "is that guaranteed at launch", routed outside the project.

## 7. Refactor proposals

**P1 (rank 1). Launch-context table in every decision record and design.** Add a required section to the decision-record output of `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md` and to `src/superclaude/commands/design.md`: one row per component and launch path (person, `worker-start`, automation, restart or resume), with its starting binding and the command that supplies each identifier it uses. An empty or "assumed" cell is a HIGH open item. Cost: one table. Replay test: on the 980 record, `grep -n -E 'run:<(validated )?run[ -]id>|run:<id>' brainstorm-decision.md brainstorm/merged-requirements.md` hits brainstorm-decision.md:39 and merged-requirements.md:248, and no table row names the source of that id, so the check fails. Risk: filled by rote unless the review in P2 checks it.

**P2 (rank 2). An input-provenance category in the invariant probe.** The Round 2.5 probe has six categories (`sc-adversarial-protocol/SKILL.md:1113`, VERIFIED). Add a seventh: every angle-bracket placeholder in a command and every "the X" naming a runtime object needs a stated source, or it is HIGH UNADDRESSED; a two-claim assumption is split into one row per claim. Cost: small. Replay test: run it on 980 `merged-requirements.md`; `<validated run id>` (line 248) has no source, and A-008 splits so "one coordinator owns the Run" stands unsettled. Risk: noise on harmless documentation placeholders.

**P3 (rank 3). An UNVERIFIED item a shipped rule depends on blocks the design's acceptance.** In reflect UC-1 (`src/superclaude/skills/sc-reflect-protocol/SKILL.md`) extract the spec's UNVERIFIED list as requirements that need a task or a named owner acceptance. Cost: moderate. Replay test: 755 `merged-recommendation.md:71` ("whether a Run is scoped to one project") with no task and no acceptance, while the rule at :29 counts `run-list`, fails. Risk: slower plans.

**P4 (rank 4). Host-wide listing consistency test.** Add a case to `tests/skills/test_worker_contract.py` that fails when an `orca` listing the contract counts or filters is missing from the WC-19 host-wide sentence. Cost: one test. Replay test: `run-list` at WORKER-CONTRACT.md:102 is absent from :374, so it fails. Risk: text-level only.

## 8. Open questions and what could not be verified

- Whether Orca binds a Run for an automation or `--fresh-session` launch: UNVERIFIED (Orca code not read).
- Whether the owner read INV-002 as covering the Run lookup: UNVERIFIED.
- Issue 980, 755 and 1094 bodies and owner comments were not re-read; owner decisions are taken from the records' quotations (UNVERIFIED beyond that).
- Archived 755 copy equals the one the plan read: UNVERIFIED.
- spec-panel output for these three issues: MISSING.
