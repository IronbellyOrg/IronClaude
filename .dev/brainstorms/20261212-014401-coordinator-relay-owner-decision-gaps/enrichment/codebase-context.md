# Codebase context (Wave 2A, quality_tier: primary)

Source: two `mcp__litellm__augment_code-augment_code_search` queries against `IronbellyOrg/IronClaude`, branch `integration` (pushed code only), run 2026-12-12T01:46Z, plus the parent's direct reads of the live checkout (HEAD 8ba750f63) listed in the troubleshoot report. Search results are leads; every `file:line` below was read directly in this session, either in the report's evidence list or in the troubleshoot run.

## Relevant code and text (read directly)

- `src/superclaude/core/WORKER-CONTRACT.md:55-67` WC-3 (person's confirmation, clause (c) relay, never-counts list, timing, recording) and WC-17; `:341-362` "After an `/sc:implement` stop" (freeze, lift, pre-resume check, placement); `:387-412` WC-18 peer coordinators; `:469` Publish order (coordinator records a Ruling line after the owner's own chat order).
- `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:62-75` Ruling line and `<what>` provenance, `:205-208` relay example; `refs/qa.md:217,248,249,254,256` Halt table and Ruling paragraphs; `refs/retry.md:504` Ruling eligibility rule; `SKILL.md:42` E-NO-RULING row.
- `tests/skills/test_confirmation_channels.py` pins clause (c) (`CHANNELS`), the never-counts list, the timing sentence, the `RELAY` negator rule (`:240-248`) and the `qa.md` Ruling paragraph with byte-equality to its plugin copy.
- `plugins/superclaude/skills/sc-implement-protocol/{SKILL.md,refs/ledger.md,refs/qa.md}` mirror the source; `WORKER-CONTRACT.md` has no plugin mirror.

## Integration points and conventions

- `make sync-dev` copies `src/superclaude/{skills,agents,commands,hooks,templates}` to `.claude/` and `make verify-sync` checks they agree (Makefile lines 109 and 166); the contract lives under `src/superclaude/core/` and is installed to `~/.claude/WORKER-CONTRACT.md`.
- The same relay rule is restated in `HOW-WE-WORK.md:114` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (lines 719, 720, 725, 888); a byte copy of `HOW-WE-WORK.md` exists at `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (per the project rules; tests check it).
- `src/superclaude/hooks/scripts/launch-level-guard.sh:639-679` denies routing flags on a bound worker's `send` and `ask`; `src/superclaude/cli/issue_pipeline/approval_record.py:43` lists the approval channels (`label`, `comment`, `reply`) and has no relay channel.

## Search noise

The search also returned archived research copies under `.dev/research/` and `.dev/experiments/` (older D2 text: "Keep the rule ... the person gives the Ruling by running `/sc:implement <plan>` in their own session"). They are history of the rule that PR 1227 replaced and are not current source.
