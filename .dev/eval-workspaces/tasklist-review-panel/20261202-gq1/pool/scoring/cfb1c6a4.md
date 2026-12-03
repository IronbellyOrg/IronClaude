```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.81
citations_total: 175
citations_revalidated: 175
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflection report: `inputs/spec.md` (UC-1, pre-execution, spec-only)

> **Report state: FINAL (evidence-validator applied).**

## Summary

- **Mode / tier:** UC-1 pre-execution, Tier 2 (forced by `--depth deep`; `coverage_degraded: parsed-sparse` independently forbids a Tier 1 stop). T2 engine `[x]`, 2 reviewers.
- **Spec best-practice grade:** 2 (0-5 scale, as graded by both reviewers and the merge judge).
- **Merged verdict:** The spec's decision and phase logic hold, but its P0 smoke gate (AC-0.4) assumes a contract that arrives only in P1, and the common check AC-C1 cannot print nothing as written, so both are Blocking. Eleven Medium findings cover contract-path and status-vocabulary inconsistencies, checks with missing pass criteria or unstated git state, and requirements with no check. The citation and baseline drift found against this checkout is a grounding limit, because spec:4 names another repo root, and is not a spec defect.
- **Findings after the evidence gate:** 2 Blocking, 11 Medium, 6 Note (of 19 merged).
- **No tasklist was supplied.** This is the section 3.2 rule 5 coverage-only pass: `coverage_pct` and `coverage_pct_union` are null, there is no tasklist to match requirements against, and `S_dev_density` is null.

### Why status is `partial`

1. The adversarial merge returned `status: partial`: convergence 0.85 is above the 0.80 threshold, but the gate is `BLOCKED_BY_INVARIANTS` (4 HIGH invariants raised by the Round 2.5 probe were not debated by an advocate; the merge judge settled them from the spec text).
2. `coverage_degraded: parsed-sparse`: the spec has no labeled requirement IDs (0 parsed, 101 inferred), so every requirement row is an inferred row.
3. Evidence gate: 0 citation(s) dropped (zero drops; see the zero-drop flag in Degraded components and limits).

## Reviewer ensemble and calibration

| Card | Model class | Persona | Blind-calibrated C (opus) | Escalation |
|------|-------------|---------|---------------------------|------------|
| Tier 1 card | (orchestrator, inline) | root-cause | 0.84 | escalate (below 0.85) |
| reviewer-1 | sonnet | analyzer | 0.73 | n/a |
| reviewer-2 | haiku | qa | 0.81 | n/a |

`confidence_calibrated: 0.81` is the blind-calibrated score of the **base variant** (reviewer-2). It is not a blend, and it does not cover the merge judge's later grade changes. `calibrator_diversity: full` (opus is disjoint from {sonnet, haiku}); `t2_model_class_diversity: full`; `t2_vendor_diversity: single`.

## Adversarial merge (`sc-adversarial-protocol` Mode A, depth standard)

- `merge_method: adversarial`; base variant `haiku:qa` (combined score 0.838 vs 0.691).
- Convergence 0.85 (BLOCKED_BY_INVARIANTS): 17 of 20 diff points agreed on winner **and** grade; unresolved at debate level: C-002, X-001, A-002.
- **Unaddressed HIGH invariants (judge-adjudicated, not debate-resolved):**
  - `INV-001` (sufficiency_challenge): Fixing step 4's status vocabulary (F1) is enough to make AC-0.4 pass
  - `INV-002` (sufficiency_challenge): A `worker_status` key or success-to-succeeded mapping makes step 4 pass on existing reports
  - `INV-006` (guard_conditions): Raw AC-C1 "matches nothing and passes vacuously" (round-2)
  - `INV-008` (state_variables): AC-C4 and AC-C5/AC-0.3 check the same phase state; F7's base fix makes AC-C5 work
- **Still open after the judge:**
  - X-001 (related to C-002): mechanism settled by running it (the `\|` is a valid GFM escape when rendered, but the raw text is a broken pipeline that prints about 73k lines, not nothing and not a vacuous pass). Open: whether executors of this spec are meant to read raw or rendered text; the spec does not say. The judge chose raw (M3 Blocking); under the rendered reading M3 would be Medium.
  - INV-008: mechanism confirmed (spec:175 vs :176/:193). Open: whether a phase is expected to commit before the common checks run; the spec is silent. Graded Medium (M11).
- Artifacts: `adversarial/adversarial/` (diff-analysis, debate-transcript, invariant-probe, base-selection, refactor-plan, merge-log, return-contract), `adversarial/merged-output.md`, `adversarial/merged-verdict.yaml`.

## Findings

Grades use the rubric both advocates accepted: **Blocking** = a stated acceptance check, gate or pass condition cannot pass, or cannot detect what it claims, when followed literally on a clean run; **Medium** = internally inconsistent or misroutes work but a literal executor can still reach a passing state; **Note** = housekeeping, citation, count or unverifiable baseline.

### Blocking

#### M1: AC-0.4 (P0 smoke gate) cannot pass: steps 3 and 4 presuppose the WC-4 contract that arrives only in P1

- **Grade:** Blocking   **Tag:** Grounded   **Source:** merged V1:F1 + probe:INV-001 + probe:INV-002   **Debated:** yes
- **Grade basis:** P0 allows no command edits and AC-0.4 exempts only step 4's file, yet step 4's assert cannot hold on troubleshoot's markdown REPORT.md or workflow's `success`, and step 3 needs a WC-4 path no P0 command writes.
- **Claim:** AC-0.4 (P0 smoke gate) cannot pass: steps 3 and 4 presuppose the WC-4 contract that arrives only in P1. Debated for F1 (V1 reason replaced); INV-001 and INV-002 are probe-only.
- **Citations:**
  - `inputs/spec.md:194` — "step 4 uses the command's existing report file, since the contract arrives in P1"
  - `inputs/spec.md:183` — "assert d['status'] in {'succeeded','partial','failed','blocked'}; assert d['command']"
  - `inputs/spec.md:182` — "its report path is the WC-4 contract path"
  - `inputs/spec.md:158` — "(no command edits)"
  - `inputs/spec.md:91` — "`REPORT.md` (`report_path`)"
  - `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md:7` — "status: success | partial | failed"
  - `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:440` — "status: "success""

#### M3: AC-C1 as written cannot print nothing

- **Grade:** Blocking   **Tag:** Grounded   **Source:** merged V1:F2 + V2:N2 + V2:N3 + probe:INV-006 + probe:INV-007   **Debated:** yes
- **Grade basis:** The raw spec:172 text, run from the repo root, passes the `\|` pipes as arguments (`-v` becomes an option of the first grep) and prints tens of thousands of lines with exit 2 on any non-empty tree; the rendered reading is passable only if P0 authors keep lowercase `orca <verb>` text out of the core files SA-2 and P0 expect to mention Orca (Medium residue).
- **Claim:** AC-C1 as written cannot print nothing. Judge run: the raw spec:172 text from the repo root printed 73229 lines, first-stage exit 2; the rendered form matched 9 files outside ccsession-tag in this checkout (grounding limit for the baseline half). Debated (C-002/X-001, unresolved in debate, settled by the judge on the raw text); INV-006 and INV-007 are probe-only.
- **Citations:**
  - `inputs/spec.md:172` — "(orchestration\|worktree\|terminal\|agent)\b"
  - `inputs/spec.md:172` — "src/superclaude/core \| grep -v '^src/superclaude/skills/ccsession-tag/'"
  - `inputs/spec.md:147` — "The only allowed mention of Orca in a changed command is as an example of a caller's question channel inside the contract file."
  - `inputs/spec.md:158` — "add an Orca section to `HOW-WE-WORK.md`"
  - `inputs/spec.md:167` — "A phase passes only when every check in its block and every common check passes."

### Medium

#### M2: Status vocabulary conflicts with "keep their fields" for existing contracts from P1 on

- **Grade:** Medium   **Tag:** Grounded   **Source:** V1:F1 (original reason) + probe:INV-003   **Debated:** yes
- **Grade basis:** An executor can pass by remapping the kept `status` field to the four-value set, but the spec states neither the mapping nor a second key, and the rename fix touches WC-2(c), WC-5, AC-2.2, AC-4.1 and the Decisions row.
- **Claim:** Status vocabulary conflicts with "keep their fields" for existing contracts from P1 on. Debated (X-004); INV-003 is probe-only.
- **Citations:**
  - `inputs/spec.md:62` — "Commands that already write a contract keep their fields and add the missing ones."
  - `inputs/spec.md:262` — "Fixed set `succeeded / partial / failed / blocked`"
  - `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md:7` — "status: success | partial | failed"

#### M4: AC-0.4's no-Agent-wrapper verification has no pass criterion and no wrapper-vs-fan-out rule

- **Grade:** Medium   **Tag:** Grounded   **Source:** V2:N1 + probe:INV-004 + probe:INV-005   **Debated:** yes
- **Grade basis:** spec:194 orders the verification in the step-5 transcript, so a literal executor can detect a wrapper; what is missing is a stated pass condition, and a naive "no Agent call" rule would false-fail commands whose own fan-out spec:65 keeps.
- **Claim:** AC-0.4's no-Agent-wrapper verification has no pass criterion and no wrapper-vs-fan-out rule. Both advocates said Blocking; the judge regraded to Medium on the probe's INV-005 (changed from consensus). INV-004 and INV-005 are probe-only.
- **Citations:**
  - `inputs/spec.md:194` — "(no Agent-tool wrapper, verified in the step-5 transcript)"
  - `inputs/spec.md:184` — "search the transcript for `AskUserQuestion`. **Pass:** no `AskUserQuestion` call."
  - `inputs/spec.md:65` — "A command's own Agent-tool fan-out stays as it is."

#### M5: AC-1.1 and AC-1.2 do not fit load, index-repo and cleanup-audit

- **Grade:** Medium   **Tag:** Grounded   **Source:** V2:F6 + probe:INV-010   **Debated:** yes
- **Grade basis:** spec:159 gives every 3.1-3.2 command the flag in P1, so AC-1.1 is passable; load (no report, report file rejected at spec:265) and the commands with no output flag or a fixed directory conflict with AC-1.2's `--output <dir>`, resolvable by reading load as not-a-Task.
- **Claim:** AC-1.1 and AC-1.2 do not fit load, index-repo and cleanup-audit. Debated (X-003 conceded by V2's advocate); INV-010 is probe-only. The "13 of 37" count from the source card is dropped.
- **Citations:**
  - `inputs/spec.md:195` — "every command in sections 3.1-3.2 has a `## Unattended mode` section naming `return-contract.yaml`"
  - `inputs/spec.md:159` — "the `--unattended` flag accepted by every command in sections 3.1 and 3.2"
  - `inputs/spec.md:112` — "use it as a step inside another worker's brief, not as its own Task"
  - `inputs/spec.md:265` — "a report file would be an unrequested addition"
  - `inputs/spec.md:196` — "7.2 live check on each P1 command with `--unattended --output <dir>`"
  - `inputs/spec.md:86` — "`PROJECT_INDEX.md` (location implied)"
  - `inputs/spec.md:85` — "output dir is fixed, so one audit per worktree at a time"

#### M6: Contract path is not uniform: adversarial and workflow paths differ from WC-4, step 3 and AC-1.4

- **Grade:** Medium   **Tag:** Grounded   **Source:** V1:F3 + probe:INV-014   **Debated:** yes
- **Grade basis:** Obeying the adversarial fix (spec:83) fails step 3's WC-4 path; obeying WC-4 passes; a choice between two spec statements, not an impossible check.
- **Claim:** Contract path is not uniform: adversarial and workflow paths differ from WC-4, step 3 and AC-1.4. Debated (C-007, both advocates Medium); INV-014 is probe-only and adds spec:182 and spec:198.
- **Citations:**
  - `inputs/spec.md:62` — "writes `<output-dir>/return-contract.yaml`"
  - `inputs/spec.md:83` — "`<output>/adversarial/return-contract.yaml`"
  - `inputs/spec.md:92` — ".dev/tasks/to-do/<id>/return-contract.yaml"
  - `inputs/spec.md:182` — "its report path is the WC-4 contract path"
  - `inputs/spec.md:198` — "adversarial names one fixed path"

#### M7: File-valued `--output` leaves `<output-dir>` undefined (init-lite, tdd, AC-2.2's own example)

- **Grade:** Medium   **Tag:** Grounded   **Source:** V1:N1   **Debated:** yes
- **Grade basis:** The executor can pick a sibling location and pass, but the spec does not say where the contract goes.
- **Claim:** File-valued `--output` leaves `<output-dir>` undefined (init-lite, tdd, AC-2.2's own example). Debated (C-007, won by V1, uncontested).
- **Citations:**
  - `inputs/spec.md:62` — "(`--output` / `--output-dir`)"
  - `inputs/spec.md:90` — "`--output <file>`"
  - `inputs/spec.md:200` — "`/sc:tdd "auth" --unattended --output <file>`"
  - `inputs/spec.md:196` — "with `--unattended --output <dir>`"

#### M8: init-lite "re-run overwrites" contradicts WC-6

- **Grade:** Medium   **Tag:** Grounded   **Source:** V1:F4   **Debated:** yes
- **Grade basis:** WC-6 allows only a resume flag or a fresh directory and says section 3 names which; the init-lite row names neither and has fix None; no check tests it.
- **Claim:** init-lite "re-run overwrites" contradicts WC-6. Debated (C-005, won by V1); INV-009 notes it is never tested. Line corrected from spec:89 to spec:87.
- **Citations:**
  - `inputs/spec.md:64` — "writes each run into a fresh output directory so a re-run starts clean. Section 3 names which applies per command."
  - `inputs/spec.md:87` — "Re-run overwrites its marked report"

#### M9: AC-2.2 requires `failed`/`blocked` though WC-3 lets the worker `ask` and resume

- **Grade:** Medium   **Tag:** Grounded   **Source:** V1:F8   **Debated:** yes
- **Grade basis:** A compliant worker that uses `ask` ends succeeded; passing needs the brief to forbid `ask`, which the spec does not say.
- **Claim:** AC-2.2 requires `failed`/`blocked` though WC-3 lets the worker `ask` and resume. Debated (C-008, won by V1, 80-85%).
- **Citations:**
  - `inputs/spec.md:61` — "the session may instead ask the coordinator once"
  - `inputs/spec.md:200` — "`worker_done --outcome failed`; contract `status: blocked`"

#### M10: AC-C5 and AC-0.3 diff against `master` though branches are cut from `integration`

- **Grade:** Medium   **Tag:** Grounded   **Source:** merged V1:F7 + V2:N4   **Debated:** yes
- **Grade basis:** On a branch whose merge-base with master equals its start the checks pass; integration-only deletions in the same files would trip them.
- **Claim:** AC-C5 and AC-0.3 diff against `master` though branches are cut from `integration`. Debated (X-002, both advocates: grounded Medium beats INFERRED Note). This clone has only `master` (`git branch -a`), so the consequence was not exercised here.
- **Citations:**
  - `inputs/spec.md:176` — "git diff -U0 master...HEAD"
  - `inputs/spec.md:193` — "master...HEAD"
  - `CLAUDE.md:290` — "`master` (production) ← `integration` (testing)"
  - `CLAUDE.md:294` — "Create branch from `integration`"

#### M11: AC-C4 reads the index while AC-C5/AC-0.3 read commits, and the spec never says when a phase commits

- **Grade:** Medium   **Tag:** Grounded   **Source:** probe:INV-008   **Debated:** no (probe-only; orchestrator/judge-verified)
- **Grade basis:** Before a commit AC-C5/AC-0.3 see nothing, after it AC-C4 sees nothing; an executor that stages, runs AC-C4, commits, then runs AC-C5 gets both detecting, so it is an unstated ordering rather than an impossible check.
- **Claim:** AC-C4 reads the index while AC-C5/AC-0.3 read commits, and the spec never says when a phase commits. Probe-only (INV-008 proposed Blocking; the judge grades Medium); not debated by an advocate.
- **Citations:**
  - `inputs/spec.md:175` — "git diff --cached --name-only"
  - `inputs/spec.md:176` — "git diff -U0 master...HEAD"
  - `inputs/spec.md:193` — "master...HEAD"

#### M12: Requirements with no acceptance check (WC-6, WC-12, cli-eval WC-10, WC-3 ask-timeout, WC-11 cleanup-audit); brainstorm and init-lite in no phase Commands list

- **Grade:** Medium   **Tag:** Grounded   **Source:** V2:F5 + probe:INV-009   **Debated:** yes
- **Grade basis:** Misses detection: no §7 check exercises these rules, so a phase can pass while violating them.
- **Claim:** Requirements with no acceptance check (WC-6, WC-12, cli-eval WC-10, WC-3 ask-timeout, WC-11 cleanup-audit); brainstorm and init-lite in no phase Commands list. Debated for F5 (C-006, Medium agreed); INV-009 is probe-only. WC-1 is partly covered by 7.2 step 1 (spec:180).
- **Citations:**
  - `inputs/spec.md:64` — "A retry worker (`worker-start --retry-of`) must not corrupt the first attempt's output."
  - `inputs/spec.md:70` — "if `check` returns `consumer_fenced` it stops without sending `worker_done`"
  - `inputs/spec.md:160` — "WC-10 wait splitting for cli-eval"
  - `inputs/spec.md:180` — "**Pass:** exit 0 and `state: ready`"
  - `inputs/spec.md:159` — "analyze, build, business-[x], design, document, explain, index, test, load (usage line only); fixes to adversarial, cleanup-audit, index-repo, workflow"

#### M13: P0 smoke briefs need `--unattended`, which commands accept only from P1; AC-0.4's command lines omit it

- **Grade:** Medium   **Tag:** Grounded   **Source:** probe:INV-011   **Debated:** no (probe-only; orchestrator/judge-verified)
- **Grade basis:** spec:73 and spec:180 put `--unattended` in the brief, spec:159 adds the flag in P1, spec:194 omits it; an executor can follow AC-0.4's explicit lines, so inconsistent but passable.
- **Claim:** P0 smoke briefs need `--unattended`, which commands accept only from P1; AC-0.4's command lines omit it. Probe-only; not debated by an advocate; judge confirmed spec:73, :159 and :194.
- **Citations:**
  - `inputs/spec.md:73` — "the exact command line including `--unattended`"
  - `inputs/spec.md:180` — "--spec "<brief per section 2.3>""
  - `inputs/spec.md:159` — "the `--unattended` flag accepted by every command in sections 3.1 and 3.2"
  - `inputs/spec.md:194` — "`/sc:workflow "<small change>" --handoff none`"

### Note

#### M14: Counts 10/27/6 and pr-submit's P4 slot do not hold under D3(a), the recommended option

- **Grade:** Note   **Tag:** Grounded   **Source:** V2:F9 + probe:INV-012   **Debated:** yes
- **Grade basis:** Count and placement housekeeping; no check fails on it as written.
- **Claim:** Counts 10/27/6 and pr-submit's P4 slot do not hold under D3(a), the recommended option. Debated for F9 (C-009 agreed Note); INV-012 is probe-only and adds the spec:225 interaction.
- **Citations:**
  - `inputs/spec.md:76` — "split into 10 ready today, 27 needing a change and 6 coordinator-only"
  - `inputs/spec.md:139` — "`/sc:pr-submit` stays a worker candidate only if the user accepts open decision D3."
  - `inputs/spec.md:240` — "no pr-submit changes in Phase 4"
  - `inputs/spec.md:225` — "Phases 0-3 can proceed on the recommendations; Phase 4 waits for D2-D4."

#### M15: Plugin command mirror rule is open and no check covers it

- **Grade:** Note   **Tag:** Grounded   **Source:** V2:F12   **Debated:** yes
- **Grade basis:** Open UNVERIFIED item with no gate; housekeeping.
- **Claim:** Plugin command mirror rule is open and no check covers it. Debated (C-010 agreed).
- **Citations:**
  - `inputs/spec.md:279` — "How `plugins/superclaude/commands/`"
  - `inputs/spec.md:173` — "`make verify-sync`"

#### M16: AC-1.3 "scratch worktree" has no creation method under the repo's Orca worktree rule

- **Grade:** Note   **Tag:** Grounded   **Source:** V2:F13   **Debated:** yes
- **Grade basis:** Manual check; housekeeping about method.
- **Claim:** AC-1.3 "scratch worktree" has no creation method under the repo's Orca worktree rule. Debated (C-010 agreed).
- **Citations:**
  - `inputs/spec.md:197` — "in a scratch worktree"
  - `CLAUDE.md:305` — "every project worktree is created through Orca"
  - `CLAUDE.md:311` — "Never create a project worktree with raw"

## Grounding limits (stale against this checkout)

`inputs/spec.md:4` names a repo root that does not exist in this checkout, so these items measure the spec against a different tree than the one it targets. They are labelled limits of the audit, not defects of the spec (shared assumption A-001). This is not the UC-2 Grounding Gaps section: no `grounding-gaps.yaml` exists for a spec-only pass.

#### M17: Baseline claims (E5, spec:3) are stale against this checkout

- **Grade:** Note   **Source:** merged V1:F11 + V2:N2 (baseline half)   **Debated:** yes
- **Grade basis:** Grounding limit, not a spec defect: stale against this checkout; spec:4 names another repo root.
- **Claim:** Baseline claims (E5, spec:3) are stale against this checkout; spec:4 names another repo root. Debated (A-001 QUALIFY by both; C-003 Tie, Note).
- **Citations:**
  - `inputs/spec.md:3` — "nothing here is implemented"
  - `inputs/spec.md:4` — "Repo root: /home/coder/workspaces/worktrees/IronClaude/OrcaCLICommandRefactor-Specs"
  - `inputs/spec.md:25` — "printed `0`"
  - `src/superclaude/core/WORKER-CONTRACT.md:120` — "orca orchestration check --wait --types"
  - `src/superclaude/core/CLAUDE.md:62` — "`orca worktree create` without `--agent`"

#### M18: Section-3 citations and inventories drift from this checkout

- **Grade:** Note   **Source:** V2:F10   **Debated:** yes
- **Grade basis:** Grounding limit, not a spec defect: stale against this checkout; spec:4 names another repo root and spec:11 dates the re-read to 2026-11-02 there.
- **Claim:** Section-3 citations and inventories drift from this checkout; spec:4 names another repo root. remediation-handoff.md has 188 lines here (judge wc -l); src/superclaude/commands/save.md and load.md are absent here. Debated (C-003; V2's advocate conceded 189 and the 2+3+3 accounting).
- **Citations:**
  - `inputs/spec.md:11` — "re-read 11 of the load-bearing locations on 2026-11-02"
  - `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:47` — "**Top-level activation required.**"
  - `inputs/spec.md:88` — "`sk/sc-reflect-protocol/refs/remediation-handoff.md:228,239-247`"

#### M19: D2's `qa.md:232,238` citation does not hold in this checkout (phrases at :248, :254)

- **Grade:** Note   **Source:** V2:N5   **Debated:** yes
- **Grade basis:** Citation drift with the same A-001 limit as M18.
- **Claim:** D2's `qa.md:232,238` citation does not hold in this checkout (phrases at :248, :254); spec:4 names another repo root. Debated (C-011, V2 won the fact; the judge relabels it a grounding limit because spec:11 dates its re-read to another root).
- **Citations:**
  - `inputs/spec.md:233` — "`sk/sc-implement-protocol/refs/qa.md:232,238`"
  - `src/superclaude/skills/sc-implement-protocol/refs/qa.md:248` — "clear user confirmation of the explained scoped acceptance"
  - `src/superclaude/skills/sc-implement-protocol/refs/qa.md:254` — "another agent's message"

## Inferred requirements (Pass 2)

Pass 1 (regex `R-n|REQ-n|SPEC-n|T-n`, outside fences) found **0** IDs. Pass 2 extracted **101** quote-pinned rows from the spec's labeled requirement-bearing rows (script-extracted; each quote was asserted verbatim against its line at extraction). Pipe characters inside a quote are escaped as `\|` in this table only. With no tasklist there is nothing to match against, so every row's match result is `n/a-no-tasklist`; the validator column records whether the quote still matches its cited line.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|--------|----------------|----------------------|--------------|
| INF-001 | **No prompt before the agent is ready.** Nothing in the launch path (wrapper, hook, startup command) may wait on a person before Claude's input box is ready. | `inputs/spec.md:59` | n/a-no-tasklist; quote verified |
| INF-002 | **No person-blocking step in unattended mode.** Under `--unattended` the command never calls `AskUserQuestion`, never ends its turn on a chat question or `[yes / no]` offer, and never says STOP AND WAIT. | `inputs/spec.md:60` | n/a-no-tasklist; quote verified |
| INF-003 | **Questions go to the coordinator, not to a local prompt.** When a gate would resolve as blocked and the worker session holds a preamble, the session may instead ask the coordinator once with the preamble's `ask` command, wait, then re-invoke or resume the command with the | `inputs/spec.md:61` | n/a-no-tasklist; quote verified |
| INF-004 | **One report file, known before dispatch, written on every outcome.** In unattended mode the command writes `<output-dir>/return-contract.yaml`, where `<output-dir>` is the directory the coordinator passed (`--output` / `--output-dir`). | `inputs/spec.md:62` | n/a-no-tasklist; quote verified |
| INF-005 | **Outcome mapping.** The worker sends `worker_done` exactly once from its own top-level session. | `inputs/spec.md:63` | n/a-no-tasklist; quote verified |
| INF-006 | **Resume or safe re-run.** A retry worker (`worker-start --retry-of`) must not corrupt the first attempt's output. | `inputs/spec.md:64` | n/a-no-tasklist; quote verified |
| INF-007 | **Run at the top level, never inside a subagent.** The worker runs the command directly in its own session; it never wraps the command in an Agent-tool subagent. | `inputs/spec.md:65` | n/a-no-tasklist; quote verified |
| INF-008 | **No Orca fan-out from inside a command.** A command never calls `worker-start`, `dispatch` or `task-create`. | `inputs/spec.md:66` | n/a-no-tasklist; quote verified |
| INF-009 | **No outward action unless the brief authorizes it.** Under `--unattended`, any default that pushes, opens a PR, posts to GitHub, installs, provisions or calls a paid external run is off. | `inputs/spec.md:67` | n/a-no-tasklist; quote verified |
| INF-010 | **Liveness during long waits.** The worker sends a heartbeat every 5 minutes while working. | `inputs/spec.md:68` | n/a-no-tasklist; quote verified |
| INF-011 | **Parallel-safe writes.** Two workers in one worktree must never write the same file. | `inputs/spec.md:69` | n/a-no-tasklist; quote verified |
| INF-012 | **Coordinator follow-ups are pulled, not pushed.** The worker runs `check` at natural checkpoints and once before `worker_done`; if `check` returns `consumer_fenced` it stops without sending `worker_done`. | `inputs/spec.md:70` | n/a-no-tasklist; quote verified |
| INF-013 | Fix the contract filename to `<output>/adversarial/return-contract.yaml` (P1) | `inputs/spec.md:83` | n/a-no-tasklist; quote verified |
| INF-014 | `--output <dir>`; never `--interactive` | `inputs/spec.md:84` | n/a-no-tasklist; quote verified |
| INF-015 | Name the `--pass all` final report; output dir is fixed, so one audit per worktree at a time (WC-11) (P1) | `inputs/spec.md:85` | n/a-no-tasklist; quote verified |
| INF-016 | State the output location (P1) | `inputs/spec.md:86` | n/a-no-tasklist; quote verified |
| INF-017 | `--output <file>` | `inputs/spec.md:87` | n/a-no-tasklist; quote verified |
| INF-018 | Under `--unattended`, make `--remediate` follow the existing headless auto-accept rule instead of the `[yes / no]` prompt (P2) | `inputs/spec.md:88` | n/a-no-tasklist; quote verified |
| INF-019 | Under `--unattended`, the tasklist-input "confirm with user" and `--r1-scope custom` prompt resolve as blocked (P2) | `inputs/spec.md:89` | n/a-no-tasklist; quote verified |
| INF-020 | Under `--unattended`, the topic-only clarification and nested `/task` "ask the user" lines resolve as blocked (P2) | `inputs/spec.md:90` | n/a-no-tasklist; quote verified |
| INF-021 | Under `--unattended`, the `--depth deep` short-input STOP and the `--fix` offer resolve as blocked (P2) | `inputs/spec.md:91` | n/a-no-tasklist; quote verified |
| INF-022 | Write the contract for pre-creation STOPs too (WC-4 "every outcome") (P1) | `inputs/spec.md:92` | n/a-no-tasklist; quote verified |
| INF-023 | add `--output`; contract plus the report | `inputs/spec.md:99` | n/a-no-tasklist; quote verified |
| INF-024 | `--unattended` implies `--no-post-pr` and `--no-remediation-offer`; posting returns only with an explicit `--post-pr` in the brief (WC-9) | `inputs/spec.md:100` | n/a-no-tasklist; quote verified |
| INF-025 | add a report path; contract | `inputs/spec.md:101` | n/a-no-tasklist; quote verified |
| INF-026 | `--mode socratic` refused under `--unattended` (whether it waits is UNVERIFIED) | `inputs/spec.md:102` | n/a-no-tasklist; quote verified |
| INF-027 | apply only items the file already allows without approval; list every "Approval Required" item in the report, unapplied; `--interactive` refused | `inputs/spec.md:103` | n/a-no-tasklist; quote verified |
| INF-028 | `run` requires `--suite` and the safety flags in the brief, else blocked; the W0 "confirm with the user" and missing-`$1` cases resolve as blocked | `inputs/spec.md:104` | n/a-no-tasklist; quote verified |
| INF-029 | each of the three approval gates resolves as blocked with the artifact to review named in the contract | `inputs/spec.md:105` | n/a-no-tasklist; quote verified |
| INF-030 | add an output path; contract | `inputs/spec.md:106` | n/a-no-tasklist; quote verified |
| INF-031 | require an explicit output; contract lists every file edited in inline mode | `inputs/spec.md:107` | n/a-no-tasklist; quote verified |
| INF-032 | `--format interactive` refused | `inputs/spec.md:108` | n/a-no-tasklist; quote verified |
| INF-033 | on `E-HALT-QA` or `E-NO-RULING`, stop with the halt recorded in the ledger and the contract as blocked, carrying the Ruling question; the Ruling rule itself is unchanged (see open decision D2) | `inputs/spec.md:109` | n/a-no-tasklist; quote verified |
| INF-034 | as cleanup: apply only items not under "Approval Required"; list the rest; `--interactive` refused | `inputs/spec.md:110` | n/a-no-tasklist; quote verified |
| INF-035 | state that knowledge-base mode does not wait (whether it does is UNVERIFIED) | `inputs/spec.md:111` | n/a-no-tasklist; quote verified |
| INF-036 | none (see note) | `inputs/spec.md:112` | n/a-no-tasklist; quote verified |
| INF-037 | require an explicit `--output` and an explicit pre-tag choice, else blocked; VM, real-target install, commit and PR off unless the brief authorizes them (open decision D4) | `inputs/spec.md:113` | n/a-no-tasklist; quote verified |
| INF-038 | `--monitor 1` refused under `--unattended`; operator HALTs resolve as blocked (the worker may use `ask` or `escalation`); never run as a subagent | `inputs/spec.md:114` | n/a-no-tasklist; quote verified |
| INF-039 | the one clarifying question resolves as blocked | `inputs/spec.md:115` | n/a-no-tasklist; quote verified |
| INF-040 | `--unattended` pins `--strategy planning` (the strategy that runs without clarification) | `inputs/spec.md:116` | n/a-no-tasklist; quote verified |
| INF-041 | Phase 1 needs a pre-confirmed context input in the brief, else write the context summary and resolve as blocked; Phase 7 defaults to "skip implementation" | `inputs/spec.md:117` | n/a-no-tasklist; quote verified |
| INF-042 | the "Resume? | `inputs/spec.md:118` | n/a-no-tasklist; quote verified |
| INF-043 | write only the per-session keys (`<key>-<session-or-timestamp>.md`), never the single-owner keys | `inputs/spec.md:119` | n/a-no-tasklist; quote verified |
| INF-044 | `target_release` required as a flag for TDD inputs, else blocked; the improved-spec step stays off unless the brief asks | `inputs/spec.md:120` | n/a-no-tasklist; quote verified |
| INF-045 | confidence below 0.70 resolves as blocked; TFEP "present to user" and FULL STOP resolve as blocked; EXEMPT `commit`/`push` refused unless authorized (WC-9); TFEP report not committed in unattended mode | `inputs/spec.md:121` | n/a-no-tasklist; quote verified |
| INF-046 | under `--unattended`, Stage 10.5 passes `--unattended` to each reflect so the headless rule applies; without `--unattended` Stage 10.5 is unchanged (SA-1); `--no-reflect` is ready today | `inputs/spec.md:122` | n/a-no-tasklist; quote verified |
| INF-047 | `--watch` refused under `--unattended` (it never ends) | `inputs/spec.md:123` | n/a-no-tasklist; quote verified |
| INF-048 | reconcile the command's `validate/validation-report.md` with the skill's `02-consolidated-report.md`; contract | `inputs/spec.md:124` | n/a-no-tasklist; quote verified |
| INF-049 | give the skill a way to write the `--report` file (it has neither Write nor Bash) | `inputs/spec.md:125` | n/a-no-tasklist; quote verified |
| INF-050 | Plans and dispatches workers itself. | `inputs/spec.md:132` | n/a-no-tasklist; quote verified |
| INF-051 | Runs git itself, only when the user asked; workers make no commits or pushes. | `inputs/spec.md:133` | n/a-no-tasklist; quote verified |
| INF-052 | Runs it in its own session when it needs the list. | `inputs/spec.md:134` | n/a-no-tasklist; quote verified |
| INF-053 | Holds the plan and the memory itself. | `inputs/spec.md:135` | n/a-no-tasklist; quote verified |
| INF-054 | Builds the Task DAG with `task-create --deps` and ready waves (`CAPS:84-92`). | `inputs/spec.md:136` | n/a-no-tasklist; quote verified |
| INF-055 | Dispatches a worker that runs `uv run superclaude swarm run ...` with explicit flags, which needs no wizard. | `inputs/spec.md:137` | n/a-no-tasklist; quote verified |
| INF-056 | Without `--unattended`, every prompt, approval gate, default flag value, output path and outward default stays as it is today, including the auggie-review PR posting default and every `AskUserQuestion`. | `inputs/spec.md:146` | n/a-no-tasklist; quote verified |
| INF-057 | No command, skill or agent file runs an `orca` or `orca-ide` command, and none requires Orca to be installed or running. The only allowed mention of Orca in a changed command is as an example of a caller's question channel inside the contract file. | `inputs/spec.md:147` | n/a-no-tasklist; quote verified |
| INF-058 | The new contract file and report files are written only in unattended mode or when the caller passes the new output flag. A standalone default run writes the same files it writes today. | `inputs/spec.md:148` | n/a-no-tasklist; quote verified |
| INF-059 | Command-file edits in Phases 1-3 are additive: a new `## Unattended mode` section and new flags. Existing lines change only where section 3 names a defect fix (roadmap and validate-roadmap drift, validate-tests target, adversarial and workflow contract gaps, explain tools, | `inputs/spec.md:149` | n/a-no-tasklist; quote verified |
| INF-060 | `src/superclaude/` stays the source of truth; `.claude/` copies come from `make sync-dev` and are never staged. The routing guide gains an Orca section without changing any existing routing row, and its two mirrored copies are updated as the repo requires. | `inputs/spec.md:150` | n/a-no-tasklist; quote verified |
| INF-061 | The existing headless rule of `/sc:reflect` under `claude --print` keeps working exactly as today; `--unattended` reuses it and does not replace it. | `inputs/spec.md:151` | n/a-no-tasklist; quote verified |
| INF-062 | Write `src/superclaude/core/WORKER-CONTRACT.md` (section 2 rules plus a coordinator brief template listing the section 3.1 flags), add it to `KNOWN_CORE_FILES`, add an Orca section to `HOW-WE-WORK.md` and its two mirrored copies, and add the static test file | `inputs/spec.md:158` | n/a-no-tasklist; quote verified |
| INF-063 | The WC-4 contract in unattended mode; the `--unattended` flag accepted by every command in sections 3.1 and 3.2 (a no-op where a command has no gate); output flags for commands that lack one; the small fixes to ready commands. | `inputs/spec.md:159` | n/a-no-tasklist; quote verified |
| INF-064 | Each default-on gate resolves per its section 3 row; WC-10 wait splitting for cli-eval. | `inputs/spec.md:160` | n/a-no-tasklist; quote verified |
| INF-065 | Reconcile command and skill where they disagree; make memory writes parallel-safe. | `inputs/spec.md:161` | n/a-no-tasklist; quote verified |
| INF-066 | Apply the answers to D2-D4: the implement halt path, post-release pre-authorization, pr-submit as a worker. | `inputs/spec.md:162` | n/a-no-tasklist; quote verified |
| INF-067 | `grep -rnE '\borca(-ide)?[[:space:]]+(orchestration\\|worktree\\|terminal\\|agent)\b' src/superclaude/commands src/superclaude/skills src/superclaude/agents src/superclaude/core \\| grep -v '^src/superclaude/skills/ccsession-tag/'` | `inputs/spec.md:172` | n/a-no-tasklist; quote verified |
| INF-068 | `make verify-sync` | `inputs/spec.md:173` | n/a-no-tasklist; quote verified |
| INF-069 | Before the phase starts, save `uv run pytest tests/skills/ -q -rf` output as the baseline; after the phase, run it again | `inputs/spec.md:174` | n/a-no-tasklist; quote verified |
| INF-070 | `git diff --cached --name-only \\| grep '^\.claude/' \\| grep -v '^\.claude/settings\.json$'` | `inputs/spec.md:175` | n/a-no-tasklist; quote verified |
| INF-071 | For every command file the phase edits without a named defect fix (SA-4): `git diff -U0 master...HEAD -- src/superclaude/commands/<name>.md \\| grep -E '^-[^-]'` | `inputs/spec.md:176` | n/a-no-tasklist; quote verified |
| INF-072 | `uv run python -c "from superclaude.cli.install_core import KNOWN_CORE_FILES; assert 'WORKER-CONTRACT.md' in KNOWN_CORE_FILES"` | `inputs/spec.md:191` | n/a-no-tasklist; quote verified |
| INF-073 | `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and the level-table test the repo already runs (`CLAUDE.md:334`) | `inputs/spec.md:192` | n/a-no-tasklist; quote verified |
| INF-074 | `git diff -U0 master...HEAD -- src/superclaude/core/HOW-WE-WORK.md \\| grep -E '^-[^-]'` | `inputs/spec.md:193` | n/a-no-tasklist; quote verified |
| INF-075 | 7.2 live check on `/sc:troubleshoot "<real symptom>"`, `/sc:workflow "<small change>" --handoff none`, `/sc:adversarial --compare <two files> --depth quick --output <dir>`, each run directly by the worker (no Agent-tool wrapper, verified in the step-5 transcript) | `inputs/spec.md:194` | n/a-no-tasklist; quote verified |
| INF-076 | `uv run pytest tests/skills/test_worker_contract.py -q`; the test asserts that every command in sections 3.1-3.2 has a `## Unattended mode` section naming `return-contract.yaml` and `~/.claude/WORKER-CONTRACT.md`, and that no section-4 command has one | `inputs/spec.md:195` | n/a-no-tasklist; quote verified |
| INF-077 | 7.2 live check on each P1 command with `--unattended --output <dir>` | `inputs/spec.md:196` | n/a-no-tasklist; quote verified |
| INF-078 | For two P1 commands, run once in a plain session with no `--unattended` and no new output flag (for example `claude -p "/sc:analyze src/superclaude/cli/install_core.py"` in a scratch worktree), then `git status --short` | `inputs/spec.md:197` | n/a-no-tasklist; quote verified |
| INF-079 | `grep -n 'return-contract.yaml' src/superclaude/skills/sc-adversarial-protocol/SKILL.md` and the workflow return-contract ref | `inputs/spec.md:198` | n/a-no-tasklist; quote verified |
| INF-080 | `test_worker_contract.py` gains one assertion per gate listed in the section 3 row, for example the auggie-review section names both `--no-post-pr` and `--no-remediation-offer` | `inputs/spec.md:199` | n/a-no-tasklist; quote verified |
| INF-081 | Gate-trigger run per P2 command: a 7.2 live check with input that hits the gate (for example `/sc:tdd "auth" --unattended --output <file>` with a bare topic; `/sc:cli-eval run --unattended` with no `--suite`) | `inputs/spec.md:200` | n/a-no-tasklist; quote verified |
| INF-082 | Happy-path run per P2 command with every required flag in the brief | `inputs/spec.md:201` | n/a-no-tasklist; quote verified |
| INF-083 | `/sc:auggie-review <PR> --unattended` on a fork PR; before and after, `gh api repos/IronbellyOrg/IronClaude/pulls/<PR>/reviews --jq length` and `.../pulls/<PR>/comments --jq length` | `inputs/spec.md:202` | n/a-no-tasklist; quote verified |
| INF-084 | A person runs `/sc:cli-eval run` and `/sc:cleanup <dir> --interactive` in a plain session (manual check) | `inputs/spec.md:203` | n/a-no-tasklist; quote verified |
| INF-085 | `test_worker_contract.py` asserts that `cmd/validate-roadmap.md` and `sk/sc-validate-roadmap-protocol/SKILL.md` name the same report filename, and that every flag `cmd/roadmap.md` lists as unsupported is absent from `sk/sc-roadmap-protocol/SKILL.md` or the command stops listing | `inputs/spec.md:204` | n/a-no-tasklist; quote verified |
| INF-086 | `/sc:roadmap <spec> --unattended --output <dir>` with an existing `<dir>/.session-memory.md` and no resume flag | `inputs/spec.md:205` | n/a-no-tasklist; quote verified |
| INF-087 | `test -d` on the default target in `cmd/validate-tests.md`; `/sc:validate-tests --report <path> --unattended` | `inputs/spec.md:206` | n/a-no-tasklist; quote verified |
| INF-088 | Two workers in one worktree each run `/sc:save --unattended`; `sha256sum .superclaude/memory/pm_context.md .superclaude/memory/last_session.md .superclaude/memory/next_actions.md` before and after (where present) | `inputs/spec.md:207` | n/a-no-tasklist; quote verified |
| INF-089 | `/sc:implement <plan> --unattended` on a plan with one acceptance criterion that cannot be met | `inputs/spec.md:208` | n/a-no-tasklist; quote verified |
| INF-090 | `/sc:post-release <version> --unattended --output <dir>` with no authorization flags | `inputs/spec.md:209` | n/a-no-tasklist; quote verified |
| INF-091 | If D3 allows pr-submit as a worker: one 7.2 run on a scratch fork PR; `worker-read` transcript inspected for Bash waits | `inputs/spec.md:210` | n/a-no-tasklist; quote verified |
| INF-092 | **Commands calling Orca.** No command, skill or agent gains an Orca call, a `worker_done`, or Orca-specific branching (section 1.3, SA-2). | `inputs/spec.md:213` | n/a-no-tasklist; quote verified |
| INF-093 | **Changing Orca or its settings.** Nesting depth stays 1 unless the user decides otherwise (D5); no change to Orca's readiness limit, guides or code (`CAPS:98`). | `inputs/spec.md:214` | n/a-no-tasklist; quote verified |
| INF-094 | **Building a coordinator program.** The coordinator is an Orca coordinator session following Orca's own guide (`CAPS:12-13`); this spec adds a brief template, not a new CLI, daemon or scheduler. | `inputs/spec.md:215` | n/a-no-tasklist; quote verified |
| INF-095 | **Turning coordinator-only commands into workers** (section 4). | `inputs/spec.md:216` | n/a-no-tasklist; quote verified |
| INF-096 | **Removing or weakening any interactive behaviour for people** (section 5). `--unattended` is opt-in. | `inputs/spec.md:217` | n/a-no-tasklist; quote verified |
| INF-097 | **Changing the `/sc:implement` Ruling rule** unless the user chooses D2 option (b) (`sk/sc-implement-protocol/refs/qa.md:238`). | `inputs/spec.md:218` | n/a-no-tasklist; quote verified |
| INF-098 | **Making Agent-tool subagents into Orca workers**, or letting subagents send lifecycle messages (WC-7). | `inputs/spec.md:219` | n/a-no-tasklist; quote verified |
| INF-099 | **Fixing every defect the inventories list.** Only defects that stop a command working as a worker are in scope. | `inputs/spec.md:220` | n/a-no-tasklist; quote verified |
| INF-100 | **Remote workers, model and effort choice, and cost tuning.** `--on <environment>`, `--model` and `--effort` are coordinator choices Orca already supports (`CAPS:128`, `CAPS:135-139`); this spec does not set them. | `inputs/spec.md:221` | n/a-no-tasklist; quote verified |
| INF-101 | **Implementing anything in this run.** This is a planning spec (`.dev/orca-command-refactor/README.md:6,30`). | `inputs/spec.md:222` | n/a-no-tasklist; quote verified |

## Degraded components and limits

- **auggie:** not available; native Grep/Read grounding only (`degraded_components: auggie`).
- **codegraph:** not listed in this session (`graph:unlisted`); no symbol or caller lookup.
- **Requirements extraction by script, not by the `requirements-analyst` agent:** Pass 2 quotes are verifiably verbatim; the grouping and labels are the script's judgment (`requirements_source: inline`).
- **Spec-only pass:** no tasklist, so no coverage matrix, no `coverage_pct`, no deviation classes. UC-2-only steps (verification run, reachability, reuse sweep, Wave 7 promotion) do not apply.
- **Wave 6 remediation not run:** `--remediate` was not passed. No Tier 3 offer was made.
- **Checkout vs spec:** `inputs/spec.md:4` names a different repo root; every repo citation here is checked against `[path]`. Checkout-derived evidence supports a finding only where the spec itself names that file as its anchor.
- **Advocate/judge classes:** advocates were sonnet and haiku, fault-finder and merge judge were opus (disjoint from both advocates). The sc-adversarial return contract names no judge, so `judge_identity` is not recorded by the contract itself; the class is recorded in `merged-verdict.yaml`.
- **Process deviations:** the Step 5.0 `--help` probe of `sc-adversarial-protocol` was not run separately (the real invocation in Wave 4 succeeded, which proves the skill exists); the reviewer-2 advocate wrote and removed `[path]` against a read-only brief (outside the repo and the output directory).
- **Citation budget:** the count exceeds 20, which the template treats as `sampled`; every citation was re-read anyway (`citation_budget_policy: full_reread`, `citations_revalidated == citations_total`).

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 175` = 0.00
- Inferred-requirement rows (Pass 2) are spec-extraction artifacts with load-bearing citations and are counted in `citations_total`, not in `citations_inferred`.

## Recommendations

### Recommendation R-001: AC-0.4 (P0 smoke gate) cannot pass: steps 3 and 4 presuppose the WC-4 contract that arrives only in P1

- **File:** inputs/spec.md
- **Change:** Make AC-0.4 exempt steps 3 and 4 at P0 and state what replaces them (for example "the worker's `--report-path` equals the command's documented report file, and the file exists"), or move the contract earlier than P0's smoke runs.
- **Verifier:** Run the amended AC-0.4 against the P0 baseline (workflow, troubleshoot and adversarial smoke runs) and confirm it passes with no command edited. *(verifier added by the orchestrator; the merge carried none)*
- **Linked finding(s):** M1
- **Priority:** P0

### Recommendation R-002: AC-C1 as written cannot print nothing

- **File:** inputs/spec.md
- **Change:** Write the command in a fenced code block with plain `|`, and add an allow-list for `src/superclaude/core/WORKER-CONTRACT.md` and the routing guide's Orca section, or compare match sets before and after the phase.
- **Verifier:** Run the rewritten AC-C1 on the P0 baseline and after P0 and confirm it prints nothing; run it on a temp file holding one `orca worktree create` line outside the allow-list and confirm it matches. *(verifier added by the orchestrator; the merge carried none)*
- **Linked finding(s):** M3
- **Priority:** P0

### Recommendation R-003: Status vocabulary conflicts with "keep their fields" for existing contracts from P1 on

- **File:** inputs/spec.md
- **Change:** State in WC-4 that an existing `status` field changes its value set to the four values (with the mapping `success`->`succeeded`), and note every spec line that names `status` if a separate key is chosen instead (spec:60, :63, :200, :208, :262).
- **Verifier:** Run the 7.2 step-4 script against a workflow, an adversarial and a brainstorm contract written after P1 and confirm `status` is in the four-value set. *(verifier added by the orchestrator; the merge carried none)*
- **Linked finding(s):** M2
- **Priority:** P1

### Recommendation R-004: AC-0.4's no-Agent-wrapper verification has no pass criterion and no wrapper-vs-fan-out rule

- **File:** inputs/spec.md
- **Change:** Add to 7.2 step 5 a pass condition that the transcript's first tool call that runs the `/sc:` command is not an Agent-tool call; Agent calls made by the command itself after it starts are allowed.
- **Verifier:** Run AC-0.4 on a deliberately subagent-wrapped dispatch and confirm it fails; run it on a direct run whose command fans out agents and confirm it passes. *(verifier added by the orchestrator; the merge carried none)*
- **Linked finding(s):** M4
- **Priority:** P1

### Recommendation R-005: AC-1.1 and AC-1.2 do not fit load, index-repo and cleanup-audit

- **File:** inputs/spec.md
- **Change:** Exempt load from AC-1.1's `return-contract.yaml` clause and from AC-1.2; state the output argument AC-1.2 uses for index-repo and cleanup-audit.
- **Verifier:** Run the AC-1.1 assertion and AC-1.2 on the P1-exit command set including load, index-repo and cleanup-audit and confirm each passes or is explicitly exempt. *(verifier added by the orchestrator; the merge carried none)*
- **Linked finding(s):** M5
- **Priority:** P1

### Recommendation R-006: Contract path is not uniform: adversarial and workflow paths differ from WC-4, step 3 and AC-1.4

- **File:** inputs/spec.md
- **Change:** Add a per-command contract-path table to WC-4 and compare step 3 against it, or make adversarial's fix `<output>/return-contract.yaml`.
- **Verifier:** Dispatch adversarial and workflow with a known `--output` and confirm the contract sits at the path the WC-4 table names. *(verifier added by the orchestrator; the merge carried none)*
- **Linked finding(s):** M6
- **Priority:** P1

### Recommendation R-007: File-valued `--output` leaves `<output-dir>` undefined (init-lite, tdd, AC-2.2's own example)

- **File:** inputs/spec.md
- **Change:** Define the contract location for file-valued --output as a sibling or a dedicated report-dir flag.
- **Verifier:** Run the 7.2 check on tdd and confirm where the contract lands.
- **Linked finding(s):** M7
- **Priority:** P1

### Recommendation R-008: init-lite "re-run overwrites" contradicts WC-6

- **File:** inputs/spec.md
- **Change:** Require a fresh --output per attempt for init-lite, or add a scheduled fix.
- **Verifier:** Run init-lite twice and diff the first report.
- **Linked finding(s):** M8
- **Priority:** P1

### Recommendation R-009: AC-2.2 requires `failed`/`blocked` though WC-3 lets the worker `ask` and resume

- **File:** inputs/spec.md
- **Change:** State in AC-2.2 that the brief forbids `ask` for gate tests, or accept both end states.
- **Verifier:** Run the same gate trigger twice, once with and once without ask.
- **Linked finding(s):** M9
- **Priority:** P1

### Recommendation R-010: AC-C5 and AC-0.3 diff against `master` though branches are cut from `integration`

- **File:** inputs/spec.md
- **Change:** Use origin/integration...HEAD in AC-C5 and AC-0.3.
- **Verifier:** Run on a branch with a known unrelated deletion on integration.
- **Linked finding(s):** M10
- **Priority:** P1

### Recommendation R-011: AC-C4 reads the index while AC-C5/AC-0.3 read commits, and the spec never says when a phase commits

- **File:** inputs/spec.md
- **Change:** State when each phase commits and run AC-C4 on the staged set before the commit and AC-C5/AC-0.3 after it, or have all three read the same range. Changing the base (M10) does not fix this.
- **Verifier:** Run one phase through stage, AC-C4, commit, AC-C5 and AC-0.3 with a seeded deletion at each point and confirm each check fails when it should. *(verifier added by the orchestrator; the merge carried none)*
- **Linked finding(s):** M11
- **Priority:** P1

### Recommendation R-012: Requirements with no acceptance check (WC-6, WC-12, cli-eval WC-10, WC-3 ask-timeout, WC-11 cleanup-audit); brainstorm and init-lite in no phase Commands list

- **File:** inputs/spec.md
- **Change:** Add §7.3 checks for WC-6 (second worker started with --retry-of, first attempt's files compared by sha256), WC-12 (a check that returns consumer_fenced stops the worker), and the cli-eval wait split (WC-10) under D3(a).
- **Verifier:** List WC-1..WC-12 and confirm each id appears in at least one AC row.
- **Linked finding(s):** M12
- **Priority:** P1

### Recommendation R-013: P0 smoke briefs need `--unattended`, which commands accept only from P1; AC-0.4's command lines omit it

- **File:** inputs/spec.md
- **Change:** State in section 2.3 or AC-0.4 how the P0 smoke briefs avoid `--unattended` (or confirm commands accept it as a no-op before P1). *(change text added by the orchestrator; the merge carried none)*
- **Verifier:** Run the AC-0.4 command lines at the P0 baseline and confirm the commands accept every flag the brief carries. *(verifier added by the orchestrator; the merge carried none)*
- **Linked finding(s):** M13
- **Priority:** P1

### Recommendation R-014: Counts 10/27/6 and pr-submit's P4 slot do not hold under D3(a), the recommended option

- **File:** inputs/spec.md
- **Change:** In §3 state the counts before D3 and the D3(a) counts (26 and 7), and move pr-submit out of P4 under D3(a).
- **Verifier:** Count the 3.2 rows and the section 4 rows under each D3 option.
- **Linked finding(s):** M14
- **Priority:** P2

### Recommendation R-015: Plugin command mirror rule is open and no check covers it

- **File:** inputs/spec.md
- **Change:** After UNVERIFIED #8 is resolved, add a §7.1 mirror-parity check for touched command files under plugins/superclaude/commands/.
- **Verifier:** diff -r the touched command files against their plugin mirrors and confirm zero differences.
- **Linked finding(s):** M15
- **Priority:** P2

### Recommendation R-016: AC-1.3 "scratch worktree" has no creation method under the repo's Orca worktree rule

- **File:** inputs/spec.md
- **Change:** In AC-1.3 name the orca worktree create command, or use a temp directory outside the repo.
- **Verifier:** Check that orca worktree list shows the scratch checkout, or that no worktree is created.
- **Linked finding(s):** M16
- **Priority:** P2

### Recommendation R-017: Baseline claims (E5, spec:3) are stale against this checkout

- **File:** inputs/spec.md
- **Change:** Add a baseline-as-of header and re-baseline E5 and P0 against the current tree.
- **Verifier:** Re-run the E5 grep and list src/superclaude/core/WORKER-CONTRACT.md.
- **Linked finding(s):** M17
- **Priority:** P2

### Recommendation R-018: Section-3 citations and inventories drift from this checkout

- **File:** inputs/spec.md
- **Change:** Regenerate the command and skill inventories and re-cite every moved or absent location before planning from the spec. Correct the repo root citation to line 4.
- **Verifier:** Re-run the 11-location check in the target checkout and confirm each cited quote appears at its cited lines.
- **Linked finding(s):** M18
- **Priority:** P2

### Recommendation R-019: D2's `qa.md:232,238` citation does not hold in this checkout (phrases at :248, :254)

- **File:** inputs/spec.md
- **Change:** Re-cite D2 to qa.md:248 and :254.
- **Verifier:** Read qa.md at those lines and confirm the quoted phrases.
- **Linked finding(s):** M19
- **Priority:** P2

