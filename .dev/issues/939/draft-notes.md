# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. -->

- Coordinator user story and observable acceptance criteria restate the requested outcome (source: description.md).
- DESIGN 7.4's location and v1 shape: `docs/designs/orchestrator-mode.md:567-605`; implementation `src/superclaude/cli/sweep/report.py:614-695`.
- Consumer search: skill takes only two fields (`src/superclaude/skills/sc-sweep-protocol/SKILL.md:23-26`); CLI contract tests consume full stdout (`tests/sweep/test_cli_contract.py:179-185,214-220,997-1039`); read-only tests consume report path (`tests/sweep/test_readonly.py:375-386`); report tests consume builder directly (`tests/sweep/test_report.py:941-951,959-978`). Limited searches of `src/`, `tests/`, `docs/`, `scripts/` and skills found no additional production stdout reader; external and actual coordinator use remain unverified. Issue #757 describes a proposed future JSON-builder consumer (source: `gh issue view 757 --repo IronbellyOrg/IronClaude --json title,state,body`).
- Cap is an internal constructor default, split and redistributed by Run, with no CLI option: `src/superclaude/cli/sweep/probes.py:124-169,207-208`, `src/superclaude/cli/sweep/commands.py:222-246,266`.
- The footer also repeats source entries: `src/superclaude/cli/sweep/report.py:541-558`.
- #590 and #766 concern classification coverage, not smaller output; #757 concerns external scheduling and wake-on-change, not smaller output (sources: `gh issue view 590`, `766`, `757` with `--repo IronbellyOrg/IronClaude --json title,state,body`).
- Related #706, #895, #409 and #339 and their titles are from scout.md; #534 remains a possible overlap.
- Quick pass used Glob/Grep/Read because graph lookups and Auggie were unavailable; graph CLI status was fresh at 2026-11-29T14:14:40Z. No live sweep was run (source: tool availability and guarded `codegraph status`).
- Medium priority, integration base, workflow/implement/PR steps, regression checks and test targets are added planning material (sources: `/home/coder/.claude/skills/sc-issue-protocol/refs/create.md:61-80`, task brief, `tests/sweep/test_cli_contract.py`, `tests/sweep/test_report.py`, `tests/sweep/test_readonly.py`).
- Assumption: the plan must explicitly decide migration rather than silently breaking v1 (source: v1 contract, `docs/designs/orchestrator-mode.md:567-605`).
- Assumption: synthetic fixtures with multiple sessions and worktrees are sufficient to exercise size scaling and preserve information (source: existing fixture tests in `tests/sweep/test_cli_contract.py:997-1039`).

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, with category, quoted words and conflicting evidence. -->

- None
