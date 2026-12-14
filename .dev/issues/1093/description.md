# Description given to /sc:issue --create

/sc:troubleshoot indexes too hard on prose fixes: it never asks whether the failing system has deterministic primitives

Draft for `/sc:issue --create @<this file> --mode bug`. Written 2026-12-02 in the session of issue 1007 (the launch-level guard of that session blocks `/sc:issue`, so a person files it).

## Problem

`/sc:troubleshoot` (skill `sc-troubleshoot-protocol`) diagnoses and proposes fixes, but it has no step that asks where the failing behaviour lives: in the **inference layer** (skill prose, prompts, instructions a model reads and may or may not follow) or in the **deterministic layer** (code, CLI commands, hooks, settings, scripts that behave the same whatever the model decides). In practice its fixes come out as prose: "add a sentence telling the model to ...". A prose fix is a request; it fixes nothing when the model skips it.

## Evidence (issue 1007, G-Q1 pilot, 2026-12-02)

Files are under `.dev/research/review-panel-unify/rp-10-gq1-results/` of the issue-1007 branch `ironbelly/issue-1007`.

1. **P1, headless runs ending early.** Troubleshoot diagnosed it as "the model ends its turn" and proposed a skill sentence (rule (g) "Run to the end", commit `b7f445e7c`). The Claude Code headless documentation names a setting for exactly this: `claude -p` waits for background subagents only 10 idle minutes unless `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` (`stophook-facts.md`, F2), and a `Stop` hook can refuse an early stop (F3). The deterministic options were found only after the owner asked "did your troubleshoot propose any fixes in the deterministic layer?". Report: `.dev/troubleshoot/bug-panel-arm-stops-after-wave4-20261202163040/REPORT.md` (diagnosis UNDETERMINED, conditional prose fix).
2. **P5, reviewer attempts not recorded.** The manifest command (`src/superclaude/cli/review/manifest.py`, `advance_stage`) already knew `reviewers_resolved` and the recorded attempts; the proposed fix was a prose rule (h) "Record every attempt" that told the model to check `reviewers_complete` before `calibrated`, which is **too late**: `record_attempt` refuses attempts once the stage is committed (`manifest.py:371`). A code gate at advancing `collected` was the right fix (`deterministic-alternatives.md`, `deterministic-design.md`). Debug log entry: `debug-log.md` P5.
3. **Scale of the miss.** Of 4 fixes made for this pilot, 3 were first written as prose (P1 rule (g), P5 rule (h), P2 fence-label sentence); one prose fix (h) was wrong in a way a code test would have caught on the day.

## Expected behaviour

Add a step to the protocol, before it settles on a fix, that decides the layer:

1. **Find the deterministic primitives of the failing system.** List the code, CLI commands, hooks, settings, environment variables and scripts that take part in the failing behaviour (for example with codegraph, Grep, the docs of the platform the system runs on). Record them in the report.
2. **If there are any, the first task is to evaluate whether the defect lies there.** A bug in a primitive (wrong order, a missing check, a limit that is too small) is fixed in the primitive.
3. **Then evaluate a deterministic fix against a prose fix.** Two kinds of deterministic fix count: correcting problematic code in the deterministic layer, and moving a component out of the inference layer into the deterministic layer (for example a model-followed instruction becomes a gate, a check, a hook or a setting). The report names both options, with their compatibility and effect, and picks one with a reason. A prose fix is chosen only when no deterministic option fits, and the report says why.
4. **If the failing system has no deterministic primitives, aim first to fix the issue in the inference layer.**
5. **If it has none and creating primitives would be worth it** (significant value), the report **suggests** it and **requires the user's approval** before any work, because it changes the architectural direction of the system being worked on. Never create the primitives on its own.

## Acceptance criteria

- The protocol and its report template carry the deterministic-versus-prose evaluation as a named step with its output (a table of primitives, the options and the pick).
- A diagnosis whose fix is prose carries the sentence "no deterministic option fits because ..." with a reason; a report without it is incomplete.
- Step 5 stops for approval (an explicit question to the user) and never creates primitives silently.
- A test or a fixture replays the two cases above (a headless early stop with a documented setting; a recorded-attempt skip with a manifest gate) and shows the report names the deterministic fix first.
- The step sits in Wave 1 or Wave 1.5 so it shapes the hypothesis, and does not add a wave for a simple bug (super simple fixes stay inline).

## Notes

- Related: issue 1007 (the pilot), issue 1086 (gateway default; its fixes are classified in `debug-log.md` G1 to G3).
- Complexity guess: medium (protocol text, report template, one replay test).
