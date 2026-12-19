<!-- /sc:issue bug template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Bug Summary

`/sc:troubleshoot` indexes too hard on prose fixes: it does not require an early evaluation of whether a defect lives in deterministic primitives or whether a deterministic fix fits better than a model-followed instruction.

## Environment (OS, version)

- OS: Not known yet for the pilot.
- Version: Issue-1007 branch `ironbelly/issue-1007`; pilot dated 2026-12-02. Package version: Not known yet.

## Current Behavior

The protocol diagnoses and proposes fixes without a named step distinguishing the inference layer (skill prose, prompts and instructions a model may skip) from the deterministic layer (code, CLI commands, hooks, settings and scripts). In the reported pilot, fixes initially favored prose, including a rule that checked too late.

Evidence reported from issue 1007, G-Q1 pilot (2026-12-02); the following research files live on another branch, in the issue-1007 worktree `/home/coder/workspaces/worktrees/IronClaude/issue-1007/.dev/research/review-panel-unify/rp-10-gq1-results/`, not necessarily this checkout:

1. **P1, headless runs ending early.** Troubleshoot diagnosed “the model ends its turn” and proposed rule (g), “Run to the end” (commit `b7f445e7c`). The draft cites `stophook-facts.md` F2: Claude Code headless runs wait 10 idle minutes for background subagents unless `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0`; F3 cites a `Stop` hook that can refuse an early stop. The options were found only after the owner asked whether troubleshoot had proposed deterministic fixes. Report on the issue-1007 branch: `.dev/troubleshoot/bug-panel-arm-stops-after-wave4-20261202163040/REPORT.md` (diagnosis UNDETERMINED, conditional prose fix).
2. **P5, reviewer attempts not recorded.** The draft reports that `src/superclaude/cli/review/manifest.py` `advance_stage` already knew `reviewers_resolved` and recorded attempts; proposed prose rule (h), “Record every attempt”, checked `reviewers_complete` before `calibrated`, too late because `record_attempt` refuses attempts once the stage is committed (`manifest.py:371` on the issue-1007 branch). The draft identifies a code gate when advancing `collected` as the right fix: `deterministic-alternatives.md`, `deterministic-design.md`, and `debug-log.md` P5.
3. **Scale of the miss.** Of four pilot fixes, three were first written as prose: P1 rule (g), P5 rule (h), and the P2 fence-label sentence. Rule (h) was wrong in a way the draft says a code test would have caught that day.

## Expected Behavior

Before settling on a fix, add a named step that decides the layer:

1. Find and list deterministic primitives involved in the failing behavior: code, CLI commands, hooks, settings, environment variables and scripts, using codegraph, Grep or platform docs as appropriate; record them in the report.
2. If any exist, first evaluate whether the defect lies in a primitive. Fix a primitive defect, such as wrong order, a missing check or too-small limit, in that primitive.
3. Compare a deterministic fix with a prose fix. Deterministic fixes include both correcting deterministic code and moving an inference-layer instruction into a gate, check, hook or setting. The report names both options, their compatibility and effects, and a reasoned choice. Choose prose only when no deterministic option fits, and explain why.
4. If the failing system has no deterministic primitives, aim first to fix the issue in the inference layer.
5. If it has none and creating primitives would provide significant value, suggest that change and explicitly ask the user for approval before any work; never create primitives silently, because this changes architectural direction.

Acceptance criteria:

- The protocol and report template carry this evaluation as a named step with a table of primitives, the options and the pick.
- A prose-fix diagnosis includes “no deterministic option fits because ...” with a reason; otherwise the report is incomplete.
- Step 5 explicitly asks the user and stops for approval; it never creates primitives silently.
- A test or fixture replays both pilot cases: the headless early stop with a documented setting, and the recorded-attempt skip with a manifest gate; each report names the deterministic fix first.
- The step is in Wave 1 or Wave 1.5 so it shapes the hypothesis; no new wave is added for a simple bug, and super simple fixes stay inline.

## Steps to Reproduce

1. Examine the issue-1007 G-Q1 pilot P1 and P5 evidence and the cited troubleshoot report on the issue-1007 branch.
2. Compare the initially proposed prose fixes with the documented headless setting and hook, and with the manifest gate available before `collected` is advanced.
3. Observe the reported missing deterministic-first evaluation and the too-late P5 prose check; exact replay commands are Not known yet.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium — the reported diagnosis process can miss stronger deterministic fixes and propose a wrong prose fix; manual investigation is a workaround.
- Blast Radius: troubleshoot users and systems diagnosed by the protocol, particularly model-driven workflows with available deterministic controls.

## Error Messages

```text
Not known yet
```

## Codebase Context (from `/sc:analyze`)

- `src/superclaude/commands/troubleshoot.md:64` delegates diagnosis to the skill; `:83` mandates skill activation.
- `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:124` orders grounding in Waves 1 and 1.5 before hypothesis formation in Wave 1.7; `:187` describes Wave 1 grounding; `:228` describes Wave 1.5 documentation grounding. The existing Wave 1.6 primitive classification at `:286` concerns producer expressions, not the requested general fix-layer comparison.
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/triage-checklist.md:60` asks for one Tier 1 fix sketch; `refs/hypothesis-card-template.md:3` describes one proposed cause-and-fix per card.
- `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:99` describes the proposed fix; `:115` omits alternative fixes in Tier 1. This makes the requested comparison relevant even when Tier 2 does not run.
- `src/superclaude/agents/troubleshoot-analyst.md:37` returns a single proposed fix per requested hypothesis card; `src/superclaude/agents/confidence-calibrator.md:59` scores cards and does not propose fixes (`:145`).
- Quick static pass only; Auggie and codegraph MCP lookup tools were unavailable, so Glob/Grep/Read were used. Codegraph: index_state=fresh, access=cli, checked_at=2026-12-02T18:30:25Z; degraded: graph:unlisted. No pilot replay or external documentation verification was performed.
- Description complexity guess: medium (protocol text, report template and one replay test). Quick-depth filing flags separately select Simple.

## Related Issues

Related search hits, not confirmed duplicates: #601 (troubleshoot remediation route), #973 (carry acceptance criteria into troubleshoot remediation), #578 (investigation disposition), #610 and #612 (troubleshoot preflight), #609 and #611 (preflight approach). Also #1007 (pilot) and #1086 (gateway default; fixes classified in `debug-log.md` G1–G3 on the issue-1007 branch).

## Priority

Medium: degraded behaviour with a workaround — manual deterministic-layer investigation can identify alternatives the protocol missed. Assumption: the pilot's manual investigation is an available workaround and this defect does not itself establish a fully failing command or blocked gate.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:brainstorm` to compare how to add the step without preselecting a design, `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Compare placements and designs in `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md`, `refs/triage-checklist.md`, `refs/hypothesis-card-template.md` and `refs/report-template.md`, preserving Wave 1/1.5 timing, simple-bug handling, inconclusive-diagnosis safeguards and the explicit architectural approval gate.
- Step 2: Plan and implement the chosen approach, examining whether the thin command `src/superclaude/commands/troubleshoot.md` and agents `src/superclaude/agents/troubleshoot-analyst.md` and `src/superclaude/agents/confidence-calibrator.md` need corresponding contract updates; add replay coverage and run the gates below. Assumption: those command and agent changes are conditional on the chosen design, not predetermined.

## Test plan

- Tests to add or change: replay the two reported P1/P5 cases in a test or fixture; verify each report names the deterministic fix first, covers the table/options/pick and prose rationale, and stops for explicit approval before creating new primitives. Also check simple bugs add no wave and inconclusive diagnoses remain inconclusive. Assumption: the replay fixture location and mechanism will be chosen during planning.
- Regression gate: `uv run pytest`, `make lint`, `make verify-sync`.
- How a reviewer verifies: run the chosen replay test plus the regression gate; both cases must produce the required deterministic-first report and all gates must pass. No replay was run in this drafting pass.

<!-- sc:issue:create template=issue-bug-simple -->
