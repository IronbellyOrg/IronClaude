# Summary: #706 Observer follow-up (criteria added to #409 with no code, test or ruling)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/706
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 40 hours
- spec-route: brainstorm — complex, and items 1, 5 and 7 wait on owner decisions about the data source, session navigation and recommendation text (hands off to `/sc:design`)

## What the issue asks for

Finish the parts of the observer dashboard (`superclaude observe`) that #409 left without code. The observer should show the same facts as the Orchestrator-mode sweep, a plain-English summary per session, issue and pull request links, named steps with state colours, and a way to open a session. It also needs scale tests at 5/8/10 orchestrators and 50/80/100 sessions. Three small guide fixes left over from #708 can be done now as a separate docs change. The observer stays read-only here until #727 is done.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/observe/` (`view.py`, `render.py`, `collector.py`, `export.py`, `parse.py`) | Observer model, rendering, collection and export; none of items 2 to 6 is built. |
| `src/superclaude/cli/observe/fixtures/` | Synthetic fixtures already cover uneven, shared-unmapped, historical, duplicate-out-of-order, missing-fields and source-loss cases. |
| `tests/observe/test_fixtures.py` | `make_rows` builds 50/80/100 rows over 5/8/10 Runs; item 6 maps these to the size-by-case grid. |
| `src/superclaude/cli/sweep/` (`models.py`, `report.py`, `probes.py`, `classify.py`, `scope.py`) | Sweep source for item 1; JSON is still `schema_version` 1 (`models.py:18`); changed by PRs #937, #945, #948, #1036, #1117, #1119. |
| `docs/user-guide/observer.md` (lines 47, 103, 123) | Needs the fixture-only FROZEN note and the same-second export overwrite note. |
| `docs/user-guide/orchestrator-mode.md` (line 24) | Child-worktree bullet lacks the parallel-experiment case. |
| `src/superclaude/core/WORKER-CONTRACT.md` (WC-11, line 47) | Rule text the guide fix must match; the issue cites line 49, which is out of date. |
| #409, #727, #726, #339, #534, #604 | Parent, architecture evaluation and adjacent work; #727 gates items 1, 5 and 7. |

## Analysis

None: the accuracy check found the issue current, so no analysis ran. See `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/706/accuracy-check.md`.
