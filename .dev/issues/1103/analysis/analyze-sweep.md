# /sc:analyze — sweep project boundary

Target: sweep collection, CLI, report, command/skill, WC-19 and regression tests at `origin/integration` commit `82d5d5990f6a764455b3de23cd3f729e2e90d932`. Standard analysis; no depth flag.

Codegraph: index_state=fresh, access=cli, checked_at=2026-12-02T21:08:04Z; degraded: graph:unlisted. The CLI status reports a current index for the Coordinator checkout, not the newer integration revision. MCP codegraph and Augment tools are not exposed in this session. Analysis therefore uses git show/git grep for integration source and Read for captured source; no graph lookup is used as evidence.

## Discovery and call path

Python Click entry point `commands.run` checks root, window, Run ids and output, selects explicit/bound/ledger Runs, builds SweepContext, calls probes.collect, classifies, renders and publishes. The collection calls `_orca_reads` before discovering worktrees, then `worktree ps`, `_worktree_paths`, `_read_worktree` for each discovered path, `_read_contracts`, `_read_transcripts` and `_tab_map`. Report rendering is pure and does not remove foreign rows.

Evidence: `src/superclaude/cli/sweep/commands.py:245-298`; `src/superclaude/cli/sweep/probes.py:1551-1638`; `src/superclaude/cli/sweep/report.py:426-500,630-635`.

## Findings, by severity

### High — project isolation is absent before local reads

`_worktree_paths` includes root plus every canonical path returned by the host-wide listing. `collect` passes every path through `_read_worktree`, contract discovery and transcript discovery. `_read_transcripts` visits each path's Claude project folder and invokes `_transcript` for every JSONL file. `_transcript` reads up to 256 KiB, with no project ownership check. Filtering rendered rows cannot undo those reads.

Evidence: `probes.py:1551-1562,1603-1611,1702-1734,906-949`; `TRANSCRIPT_TAIL` at line 107. The two-project captured fixture already includes IronClaude and Coder. PR #1100's Augment review explicitly identifies this boundary failure. WC-19 at `src/superclaude/core/WORKER-CONTRACT.md:330-335` documents, rather than fixes, the collection gap.

Recommendation: establish accepted project paths before any worktree status, package, contract or transcript read. Use canonical directory containment, not a textual prefix or issue-title match. A repo id alone cannot be the authority: WC-19 expressly says older worktrees may have stale ids. Unknown ownership must not expand the read scope.

### High — filtering only discovered paths does not meet the report guarantee

`collect` calls `_orca_reads` before `_worktree_paths`. `_orca_reads` fetches workers and Tasks and invokes `_read_shows`; the Run list can come from the host-level Run ledger. Removing foreign worktree paths alone leaves foreign worker/Task rows, evidence or source names available to classification and report rendering. `_tab_map` also reads the host-level ccsession map. The stated guarantee must cover these inputs and the report's source-coverage and diagnostic sections, not only its Worktrees table.

Evidence: `probes.py:1314-1385,1495-1533,1574,1615-1623,957-963`; `commands.py:273-284`; `report.py:426-500,635` and source-coverage rendering. The ledger's default path is in XDG state, not the selected repository (`ledger.py`, `ledger_path`); ledger inclusion considers all live worktrees and unfinished Tasks, not a project predicate.

Recommendation: design the ownership decision and filtering order for Runs, worker details, ready Tasks, contracts and tab-map entries. Preserve explicit --run semantics without silently treating a Run id as proof of project ownership. Decide how conflicting/unknown project evidence behaves before implementation. A permitted host-wide listing for discovery is not permission to read a foreign worker's details or local files.

### Medium — issue references and test-location assumptions are stale

The issue's approximate probe locations refer to older source: `_worktree_paths` is now at 1551, collect at 1565, `_read_transcripts` at 1702 and read_transcript_tail at 952. More importantly, collection calls `_transcript` directly, not the public read_transcript_tail wrapper. Spying only on the wrapper would not prove absence of reads.

WC-19 wording tests already exist at `tests/skills/test_worker_contract.py:740-827,1573-1616`. In particular, `scope-sweep-collection-host-wide` pins the exact sentence to replace at 788-793. PR #1100 added these pins; they are not a future suite to locate or add under tests/sweep.

Recommendation: update the existing contract pins and instrument `_transcript`/file reads and both GitFake.calls and GitFake.precheck_calls. Assert absence of foreign report strings across the whole Markdown and JSON payload, not only a row count.

## Smallest complete approach and affected surfaces

Keep the existing collect → classify → render → publish structure. Add the project admission decision at the read boundaries rather than a report-only cleanup. Do not introduce a separate framework or change the scheduler. The identity and fallback rules remain design choices, not verified implementation facts.

Affected implementation: `cli/sweep/commands.py`, `probes.py`, and potentially `models.py` if scope must travel with context. `ledger.py` is an integration input to inspect, not automatically a required rewrite. `report.py` needs scope/coverage correctness; a renderer-side filter is not sufficient.

Affected protocol and docs: `commands/sweep.md`, `skills/sc-sweep-protocol/SKILL.md`, `core/WORKER-CONTRACT.md`, `docs/user-guide/commands.md`, `docs/user-guide/orchestrator-mode.md`. WC-19's existing repo-id warning remains binding. Keep WC-16's host-wide report wording aligned if it becomes false; changing only the single WC-19 sentence may leave contradictory wording at WORKER-CONTRACT.md:324,334. Review HOW-WE-WORK and its recommendation mirror from PR #1100 for the same wording; do not change unrelated coordination rules.

## Test and validation roadmap

1. Add a two-project fixture using the existing captured worktree shape and SweepRoot builders. Assert no status/precheck, package, contract or transcript file read of the foreign project. Check both own sibling worktrees and the main checkout.
2. Cover stale/missing repo ids, unknown project, sibling path-prefix collisions and canonical paths. Reject or exclude ambiguous ownership rather than falling back to all projects.
3. Test explicit Run selection and ledger fallback, foreign worker-show calls, ready Tasks and source coverage. A local-path-only test does not cover the entire report promise.
4. Assert no foreign path, row, evidence text or diagnostic appears in Markdown or JSON. Preserve settled/no-contract behavior added in PR #1036.
5. Extend tests/sweep/test_cli_contract.py and test_ledger_input.py for compatible flag behavior. Update existing WC-19 pins in tests/skills/test_worker_contract.py and relevant guide pins in tests/core/test_how_we_work_routing_table.py.
6. Run the sweep and contract tests against the implementation revision, followed by the repository regression/lint/sync gates. No tests were run in this read-only assessment; the local checkout is older than the target revision.

## Estimate and route

16 hours estimated: 3 hours identity/data-flow design, 6 hours collection/CLI work, 4 hours negative-read and regression tests, 3 hours wording/docs and validation. Complexity is complex under the supplied rubric because this changes a cross-project confidentiality boundary, irrespective of the estimate being within 16 hours. Route: quick brainstorm requested in the issue, then design. The recorded order is context, not approval granted by this analysis.

## Limits

Static analysis only. No live host sweep, foreign session inspection, source edits, test execution or external-host verification. Historical claims about other issue scopes are not independently established here; they do not show that this feature is implemented.
