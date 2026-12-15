## Accuracy check for #1102

**Verdict:** out_of_date

Checked against `origin/integration` at `6edf3355ef6b5769af343df9517d9745208374a4`, and the pull requests merged since the issue was opened (93 in the scout's date query, list truncated: no). The default 4/cap 6 request is still unimplemented. The verdict concerns the live-test fallback description and a stale documentation line reference, not an already-delivered feature. The issue has no comments.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | “The default repair budget is 2 rounds (hard cap 5)” | still true | At the inspected commit, `src/superclaude/pr_submit/fsm.py` declares default 2, cap 5 and the cap-5 error. `loop_guard.py` independently declares 2/5 and uses its default in `RoundCounter`. |
| 2 | “monitor default of 3 is a different setting” | still true | `fsm.py` declares monitor default 3 and choices 0–3. `src/superclaude/commands/pr-submit.md` describes 0 as open-only, 1 as propose-only, 2 as local repair, and 3 as the push/reply/resolve loop. |
| 3 | “parser and error enforce the cap” | still true | `fsm.py`, `parse_args`: values above 5 raise “--max-rounds hard cap is 5”. Zero is valid and negative values are rejected. The issue's statement that explicit budgets 1–6 should remain valid does not require removing zero-budget support. |
| 4 | “protocol defaults, cap and cycle counting; preserve fallback clamp” | still true | `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` option table and Wave 6b; `refs/loop-guard.md` INV-001; `refs/auggie-fallback.md` section 3. The gate is `>=`, increments require an observed re-review attributed to the push, and fallback has an independent single-shot counter clamped to 1. |
| 5 | “Avoid the silent-review fallback, which clamps the budget to one.” | changed — inaccurate trigger description | The clamp is an **oversized-PR decline fallback**, triggered by Augment's “abnormally large” decline, not silence (`refs/auggie-fallback.md`, sections 1 and 3; protocol Wave 6b). Silence with another reviewer present marks the silent reviewer absent and continues; no configured reviewer responding ends in `terminal_augment_no_response` and wait-only CI (protocol terminal table). Correct the live-test wording to avoid the decline fallback and require a present reviewer. |
| 6 | “tests/pr_submit/test_skill_parse.py … both defaults and cap” and the named loop/edge tests | still true | `test_skill_parse.py` pins rounds 2/cap 5 and monitor 3, accepts 5, rejects 6, and tests zero-budget mode. `test_loop_guard.py` has the explicit smaller-budget canonical case, cap-5 fence-post row, and fallback preservation tests. `test_edge_cases.py` has the residual cap-5 case. Explicit lower-budget fixtures need not all change. |
| 7 | “docs/user-guide/flags.md:179” and “commands.md:497,508” | changed — flags line reference drifted | The current flags guide rounds row is at `docs/user-guide/flags.md:182`, still default 2/cap 5. The command guide still contains the cap-5 synopsis at line 497. Both guide paths and their content remain relevant. |
| 8 | “docs/testing/v5.0.0/user/D07-pr-submit.md … historical release test that pins the old values” | still true | The release test includes the default-2 command check and refusal of 6. It is historical test documentation, not evidence that new defaults have been tested; assess without rewriting past results. |
| 9 | “Possible search match, not a confirmed duplicate: #1047.” | still true as a related issue, not a duplicate | #1047 is OPEN and titled “[BUG] pr-submit's draft merge guard leaves the PR mergeable while it waits for reviews”. It concerns whole-run draft protection, not the rounds default/cap. |
| 10 | “A real-world test observes a fourth repair round” and “Assumption: an available reviewer can be arranged” | still true as an unmet requirement, not an observed result | Acceptance boxes are unchecked and the current default remains 2. No live test ran in this read-only check; reviewer coordination remains an assumption. The owner answer is recorded in the issue; independent chat provenance is not known yet. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1178 | feat(observe): sweep latest.json with one hour of history, join, collapsible items, export fields (issue 706, stage 2) | `docs/user-guide/commands.md`; observe/sweep source, docs and tests; task artifacts | File list and shared-guide patch checked. The guide change describes sweep output/history, not pr-submit. No effect on this request. |
| #1130 | feat(issue-pipeline): stage-claim check, one Full meaning and a corrected relaunch rule (issue 772) | `docs/user-guide/commands.md`; issue-pipeline source, protocol, docs and tests; task artifacts | File list and shared-guide patch checked. Changes describe claim launch levels and staging, not pr-submit rounds. No effect on this request. |
| #1119 | feat(sweep): read only the project of --root (#1103) | `docs/user-guide/commands.md`; sweep source, protocol, docs and tests; task artifacts | File list and shared-guide patch checked. Changes describe sweep project scope, not pr-submit rounds. No effect on this request. |

The scout's other listed commits, merge `6edf3355e` and `262627a14` (`docs/designs/issue-watcher-setup.md`), concern the issue-watcher runbook rather than this subsystem. No relevant merged delivery was found in the scout's listed overlaps. Codegraph/Auggie MCP lookup tools are unavailable; checks used revision-qualified git inspection. Standard-depth analysis is saved in `.dev/issues/1102/analysis/analyze-pr_submit.md`. No tests or live review runs were performed.

<!-- sc:issue:accuracy-check -->
