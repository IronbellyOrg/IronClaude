# Code analysis: sc-closeout-protocol

## Scope and method

Standard `/sc:analyze` pass, no depth flag, following `~/.claude/commands/sc/analyze.md`. Baseline: `origin/integration` at `cfb2db6333b4ae05d137c466311ef6362b8e99cf`. Inspected the closeout skill, settle script/reference, design, tracked command, plugin mirrors and targeted test surfaces. Used `git show origin/integration:<path>` for baseline content, scoped Git history/diffs for later changes, and tracked Read/Grep/Glob for confirmation. Closeout target files in this checkout matched the baseline; the locally modified worker-contract test was not used as baseline evidence.

Codegraph: index_state=fresh, checked_at=2026-12-11T02:10:26Z; degraded: graph:unlisted

Graph access was CLI-only (version 1.6.2); no graph MCP lookup tools were listed, so the command's CLI-only fallback kept discovery/scanning on Glob, Grep and Read. Augment/auggie tools were also unavailable. No graph initialization or indexing was performed. This is static analysis, not a live execution of closeout.

## Findings

### Medium: the general merge-gate wording does not describe the per-step order

The reference promises refusal “before any other read or write of the step” (`src/superclaude/skills/sc-closeout-protocol/refs/settle.md:36`). The skill's Wave 2 (`SKILL.md:63`), script header (`scripts/settle.sh:20-26`) and design (`docs/designs/sc-closeout.md:187`) also describe the PR read as immediately following the match gate.

Current behavior differs in specific, intentional ways:

- Evidence first checks the match, resolves the repo, makes a private temporary directory, reads the issue, then reads the PR. An unmerged PR removes that directory and exits 1 without retaining evidence (`scripts/settle.sh:983-1006`).
- Task first checks the match, resolves the repo/title and checks eligibility. With neither dispatch nor a done-issue signal it returns `not_reached`, not `not_merged`, before any PR read. An eligible task then reads the PR and refuses an empty merge time before any Orca call (`scripts/settle.sh:1246-1272`).
- Issue and audit also make temporary work directories before loading the PR (`scripts/settle.sh:839-844`, `:916-918`). Thus “no writes” must distinguish temporary filesystem work from changing the issue or task.

Impact: readers can infer a stronger read/write ordering than the code supplies, and hand-run task results can appear to violate the documented contract. This is a documentation defect, not a request to move the gates.

Recommendation: state that the match refusal precedes step work, and that an eligible step refuses an unmerged PR before changing an issue/task; explicitly document temporary setup, evidence's issue read and task's earlier eligibility stop. Keep existing output lines, tokens, exit codes and execution order.

### Medium: task lookup failure can advise completion before merge state is known

The task PR read and JSON check both map failures to `task_lookup_failed` (`scripts/settle.sh:1263-1264`). The fixed sentence still ends with “set it by hand” (`refs/settle.md:59`), and the design repeats it (`docs/designs/sc-closeout.md:411`). That instruction can therefore be shown when the pull request could not be read at all, not only when an Orca lookup failed.

Impact: a person could complete a task without first establishing that the PR merged. The script itself still refuses to update such a task.

Recommendation: revise both sentence copies to require checking that the PR merged before any manual task completion, while retaining the same reason token and table layout. Do not change the entry sentence: #1053 explicitly excludes it in favor of #1088.

### Low: design section 5.4 omits the PR read and eligibility gate

`docs/designs/sc-closeout.md:377-384` begins task preflight with Orca, while the code performs the eligibility stop and PR read before checking Orca (`scripts/settle.sh:1257-1272`). Add those existing steps in their actual order. No Orca behavior needs changing.

### Low, optional within the issue: AUDIT missing-field explanation and draft-test label

- `refs/settle.md:28` names `not_merged` as a reason but does not explain its missing `n=`/`links=` fields alongside other early lookup stops. The merge gate has only the explicit issue argument, if any, and no link (`scripts/settle.sh:805-807`). The explicit-issue fixture expects no `links=` (`tests/skills/test_closeout_protocol.py:4552-4554`). Narrow the explanation to what is actually known at that point.
- The draft-named test only constructs an OPEN PR with a different title (`tests/skills/test_closeout_protocol.py:4620-4627`); no `isDraft` field occurs in the module. It does not establish separate draft-state coverage. The smallest change is accurate test description/documentation, not a new production branch.

### Informational: the main requested fixes remain undone despite later PRs

The issue's matrix locator is stale: `NOT_MERGED_REFUSAL` is now at `tests/skills/test_closeout_protocol.py:4547`, and the file continues with criteria-source tests after line 4714. That limited drift makes the accuracy verdict `out_of_date`; it does not mean the main defect is fixed.

Relevant later changes to preserve:

- #1127: net multi-commit comparison and same-second reopen handling, plus design corrections (`a7c9d209d`, `7b093654a`, `ad8cd75b8`).
- #1136: credential-shaped-text refusal and checking flattened `--what` text (`7dc20f2ba`, `afe9ec3fb`, `08044ed1b`).
- #1107: Fix approach is not a done criterion, with new tests after the prior file ending (`429196cba`).

The 147-PR scout capture has 31 records with exactly 100 listed files. The scoped default-branch history was therefore also checked; it identifies these three post-creation closeout merges rather than treating unlisted files as absent.

## Quality metrics

- Main unresolved findings: 2 Medium; 1 Low task-design omission.
- Optional small gaps from the issue: 2 Low.
- Existing unmerged-refusal matrix: 7 step variants across OPEN and CLOSED fixtures, plus unreadable-response, match-precedence and token-check tests. Entry variants remain present but must not be changed under this issue.
- Source/plugin skill-tree differences at the inspected revision: 0. Source/plugin command differences: 0.
- Runtime tests executed in this pass: 0. Lint/sync checks executed: 0. Present pass/fail status: Not known yet.

## Security, performance and architecture

No security implementation change is needed for #1053. The wording fix must retain #1136's text refusal rules and avoid adding live writes during validation. No performance defect was established by this scoped static pass, and no timing measurements were taken.

The closeout system already separates the model's judgment from guarded script writes. This issue needs no new helper, abstraction, CLI option or status token. Preserve source as the authoring surface, the byte-identical plugin distribution and the generated project mirror. The tracked command is `src/superclaude/commands/closeout.md`; `commands/sc/closeout.md` is its installed layout, not the source-tree layout.

#1088 is still OPEN and its entry-removal change is not in this baseline. Keep the entry implementation, tests, section 5.3 table and `entry_command_failed` sentence outside #1053. Coordinate if #1088 lands before implementation.

## Recommendations

1. Make the smallest complete text change across the reference, skill Wave 2, settle header and design. Account for issue/audit temporary setup as well as evidence and task exceptions. Do not move production gates or alter existing line output/exit behavior.
2. Replace the task-lookup-failure sentence in both the reference and design with merge-first guidance; preserve its table row shape and token. Add a focused text assertion where needed, since `settle.sh check` extracts reason tokens rather than validating every sentence's meaning.
3. Add or retain focused checks of evidence read order, task `not_reached` before PR lookup, and eligible-task PR lookup before Orca. Reuse the existing fake-call recording and matrix, not a second harness. Exclude entry changes. Optional documentation/test-label cleanup must remain small.
4. Copy changed skill files to the plugin mirror, regenerate the development mirror through the normal maintainer sync, then run the issue's requested lint, sync and three-file regression suite in the implementation worktree. Existing plugin equality coverage is `tests/commands/test_closeout_command.py:135-152`.

Validation targets from the issue, not executed here: `make lint`; `make verify-sync`; `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py`. Use a clean implementation baseline so unrelated Coordinator edits cannot be mistaken for the result of this fix.

## Unchecked items

The untracked historical reflect report was not available from default-branch Git; PR #1046's description corroborates its follow-up list, not every line of the report. A live closed-without-merge `mergedAt` response remains Not known yet; fake CLOSED coverage is not a substitute. This pass did not run tests, lint, sync, closeout, Orca task updates, GitHub writes or builds, and it made no source edits.
