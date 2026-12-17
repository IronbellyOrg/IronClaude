# Variant brief (shared by all three variant authors)

You are one of three independent authors. Each of you writes a **design specification** (type: spec) for implementing the change described in the seed brief. Your spec will be compared against two others in an adversarial debate, so it must be concrete, falsifiable and grounded in the real files. Work alone; do not look for the other variants.

## Inputs to read first (all paths relative to the repository root, which is your working directory)

1. `.dev/brainstorms/20261213-regen-surgical-fix/seed-brief.md` (requirements, constraints, open questions OQ-A, OQ-1 to OQ-8)
2. `.dev/brainstorms/20261213-regen-surgical-fix/socratic-dialogue.md`
3. `.dev/brainstorms/20261213-regen-surgical-fix/enrichment/codebase-context.md` and `enrichment/research-deep.md`
4. `.dev/issues/1319/issue-summary.md` (acceptance criteria REQ-1319001 to REQ-1319010; the owner decisions are settled and are NOT to be reopened)
5. The real files, which you must read yourself before you cite them: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (route(), place, mark, gate, CLI), `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (Wave 4R), `src/superclaude/agents/workflow-reviser.md`, `src/superclaude/core/WORKER-CONTRACT.md` (rule O8), `src/superclaude/output-styles/pragmatic.md` (S1 to S5 and the Medium bullet), `tests/skills/test_review_severity_rule.py`, `tests/skills/test_implement_severity_static.py` (around line 509), `tests/skills/test_workflow_remediation.py`, `tests/agents/test_workflow_reviser_readonly.py`.

## Hard rules

- Read-only on the repository. The ONLY file you may create is your own output file (path given in your prompt). Run no git write command, no tests that write, no install.
- Blind mode is on: never write a model name or vendor name (opus, sonnet, haiku, claude, gpt, gemini) anywhere in your spec, and never refer to yourself as anything but "this variant".
- Every claim about existing code carries a `file:line` you read from disk in this run. Mark anything you did not read as UNVERIFIED.
- Do not reopen the owner decisions: regeneration only after the first review; zero blockers with ten or more Medium on the first review regenerates; after a regeneration every later review is surgical whatever the counts; one Medium-only surgical pass, then exactly one final review, outside the cap of 2 fix cycles / 3 reviews; a new blocker in the final review returns to the blocker process within the existing caps; further Medium findings there are reported not fixed; the `/sc:implement` severity model is unchanged.
- No stubs, no "TBD". Where you choose, say why and name the alternative you rejected.
- Length: at most 320 lines of markdown. Plain English. Tables where they carry a decision.

## Required sections, in this order (the debate compares section by section)

1. **Route model.** The new `route()` signature, every input, the printed output, and a complete truth table (rows = situations, columns = inputs and printed route) covering: first review; later review after a surgical cycle; later review after a regeneration; zero blockers with Medium findings (first review with fewer than ten, first review with ten or more, later review with any number); the Medium pass already used; blockers found in the final review; `forced` values; `owner_order`; `regenerated_already`; the `regenerations` counter and `REGEN_CAP` (keep, change or remove, with the reason); the fix-cycle cap (2 cycles, 3 reviews) and what prints at the cap.
2. **State.** How the script and the coordinator learn "which review is this", "was a regeneration run", "was the Medium pass used" and "how many blocker cycles are used". Name every CLI flag and every contract key (new or changed), who writes it (`mark` is the one writer of verdict keys) and what happens to packages written before this change.
3. **Wave 4R sequencing.** The ordered steps from the first review to the end, as a numbered list with the decision at each step, including the Medium pass, its re-review brief, the single final review, a new blocker in the final review, and the unattended/worker stop definition. State exactly how `fix_cycles`, `mark`, `place`, `archive`, `reserve` and `gate` are used in the Medium pass.
4. **Reviser design.** How `agents/workflow-reviser.md` and the brief in `refs/remediation.md` section 3 handle a blocker pass and a Medium pass without widening the tool allowlist (`Read, Edit, Grep, Glob`), with the exact wording changes, the effect on the plugin mirror and `tests/agents/test_workflow_reviser_readonly.py`, and how a pass keeps blocking and Medium ids apart.
5. **Shared wording.** The exact plan for the canonical S2 bullet and the Medium bullet of `output-styles/pragmatic.md`, the 11 verbatim copies, the other listed copies (`docs/designs/surgical-remediation.md`, `docs/developer-guide/review-severity-rule.md`, `refs/remediation.md:3,19`, `docs/user-guide/commands.md`, `commands/workflow.md`), which stay unchanged with a reason, and how the pins in `test_review_severity_rule.py` and `test_implement_severity_static.py:509` still pass. Give the proposed replacement sentences word for word.
6. **Other prose.** What changes in `refs/remediation.md`, `SKILL.md`, `commands/workflow.md`, `core/WORKER-CONTRACT.md` rule O8 (and its pin in `tests/skills/test_worker_contract.py`), with the new wording of rule O8 word for word.
7. **Tests.** Names of the tests to add or change, what each asserts, and which fail on today's code. Include one scenario test that walks full review sequences through `route()`.
8. **Files and sync.** Every file touched with a rough changed-line count, the order of work, and the verification commands (`uv run pytest ...`, `make lint`, `make sync-dev`, `make verify-sync`). Say which files are outside the issue's allowed list and why.
9. **Risks and rejected alternatives.** At least five, each with a consequence.
10. **Open questions you could not settle** and what evidence would settle each.
