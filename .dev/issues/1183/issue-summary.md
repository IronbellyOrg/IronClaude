# Summary: #1183 Follow-ups from the issue 721 wrap-up (pull request 1181)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1183
- Type: bug
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 14 hours
- spec-route: brainstorm — Complex always goes to brainstorm; the issue states a "Done when" list, but it spans two subsystems (the claim skill and the estimate package) and holds owner decisions (items 2, 5, 6) that need a design step (design: Simple or Medium with a stated acceptance criterion; brainstorm: anything else, and always for Complex, which then hands off to `/sc:design`)

## What the issue asks for

Pull request 1181 switched the claim to the evidence-based estimator and adopted the class median as the effort estimate. Its reviews left seven items that were not fixed there because none was High, P1 or security. The issue asks to state the owner's 3 Dec decision on issue 721, to make a claim step derive `spec-route:` from the new complexity word (the one item that can send a launched agent to the wrong stage), to fix the hardcoded table header and the unrounded headline, to explain or accept the small working-hours figures and the refused dataset rebuild, and to clean up five minor review notes. Every item is still open on origin/integration.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/sc-issue-protocol/refs/estimate.md` | Phases text (line 63), constants block (lines 76-99) and the `spec-route:` ownership table (lines 33, 40); items 1, 2, 5 |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md` | Claim steps (Step 4b estimate job, line 64; summary rules, line 61); where a `spec-route:` derivation step would go (item 2) |
| `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py` | `_headline` (line 1470; unrounded hours at line 1484), `format_decimal` (317), `_show` (765), docstring (240-262); items 2, 4, 7 |
| `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md` and `templates/launch-prompt.md` (line 59) | The `spec-route:` line and the launch stage that reads it (item 2) |
| `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` | Reference table; header shows null `primary_idle_s` and `clock_end` (item 3); class medians 5.079722 and 6.736667 (item 5) |
| `src/superclaude/cli/estimate/estimate_table.py` | Lines 122-124 hardcode the header policy values (item 3) |
| `src/superclaude/cli/estimate/rebuild.py` | Module docstring without the rescan (item 7); the refused rebuild (item 6) |
| `tests/skills/test_issue_estimate_record.py`, `tests/estimate/` | Missing `overhead is None` assertion (item 7); tests for any header or headline change |
| `.dev/estimation/evidence/` (`dataset-rebuild-20261203.md`, `launch-before-after.md`, `band-simple-medium.md`, `estimator-status.md`) | Evidence for items 5, 6, 7; stale `fresh-build.py` path at `dataset-rebuild-20261203.md:47` |
| Issue 721 (closed 2026-12-04) | Item 1: its comments do not state the 3 Dec decision |
| PR #1181 (merge commit 2a73d55) | The source of all seven items |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.
