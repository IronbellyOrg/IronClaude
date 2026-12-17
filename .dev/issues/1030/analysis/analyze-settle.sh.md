## Accuracy check for #1030

**Verdict:** out_of_date

Checked against `origin/integration` at `2ebda77ef29863df13af0d70521417173c63622a`, and the pull requests merged since the issue was opened (9, list truncated: no).

This analysis input starts from the accuracy-check-comment template and extends it with the Discover, Scan, Evaluate, Recommend and Report stages specified by the installed `/sc:analyze` command. Standard pass: no --depth option. Scope: closeout step implementation, contracts, callers, tests and shipped plugin copy. No source changes or dynamic analysis were performed.

Codegraph: index_state=stale, checked_at=2026-12-01T21:54:59Z; degraded: graph:stale

Graph access: none used. The MCP status/search tools and Auggie are not exposed in this worker session. The readiness process check returned an active init/index PID, so CLI status was skipped as required. Current integration content was obtained using git show and searched directly; Read inspected the captured numbered source. The graph would describe the older Coordinator worktree rather than establish the integration snapshot anyway.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | “before merge” / “open #1029 branch” | changed | #1029 merged at 2026-12-01T21:29:48Z; implementation now exists on integration. |
| 2 | “load_pr reads mergedAt but does not test it” | still true | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:759-769`; calls remain at 801 and 875. |
| 3 | “cmd_entry has no pull-request argument” / “cmd_task does not call load_pr” | still true | Same script:1084-1137 and 1158-1253. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1029 | Closeout audit and worker brief additions | Source closeout script, skill, refs, result template and tests | Audit is now merged; guard remains absent. All issue-quoted line anchors are unchanged. |
| #1025 | Ship closeout plugin byte copies | Plugin closeout tree and tests/commands/test_closeout_command.py | Adds a distribution surface and exact-byte parity test that must be accounted for. |
| #1012 | Coordinator post-merge finish route | Core routing/worker contract, worktrees command and docs | Related finish route, not a step-level guard fix. |

Other six scout PRs were checked by complete returned file list; none changes the closeout guard. See the sibling accuracy-check input for the complete nine-PR relevance table.

## Discover

One implementation area owns the defect: the closeout protocol. The Bash script dispatches six commands: issue, audit, evidence, entry, task and check. The skill orchestrates them; refs/settle.md defines output reasons and fixed sentences; refs/result.md defines consumption and direct-call examples. Tests use a scratch repository and fake service commands rather than writing to real GitHub or Orca.

The plugin tree is a shipped copy, not a second implementation to redesign. The caller scope is SKILL.md wave 2 plus refs/result.md direct script examples and test invocations; a changed entry interface must reach these. The design document also contains script examples and the distribution-parity requirement.

## Scan and evaluate

### Medium: Direct step invocation bypasses the merge prerequisite

The skill's normal wave 1 permits only MERGED (`src/superclaude/skills/sc-closeout-protocol/SKILL.md:62`). The script does not independently enforce it:

- issue and audit share load_pr, which requests mergedAt but validates only the JSON object's shape. Audit can reach flagged at script:891 or clear at 883/890 without any merge predicate. Issue can return already_final at 813 or reach note/close paths after its other gates.
- evidence at script:921-1078 reads target mergedAt as data, does not require it, creates EV_DIR at 947 and ultimately reports EVIDENCE ok at 1076. A guard added only to load_pr will not cover it.
- entry at script:1084 has no PR argument or repository lookup. It can return already_final for --issue-open at 1108 or invoke the report-entry write at 1116.
- task at script:1158 parses PR but never reads merge state. A supplied dispatch bypasses the title/issue-done gate, and can reach task-update at 1247 with result text asserting merged.
- check at script:127 is an offline stdin validator and explicitly accepts no arguments. It has no target PR to verify. Assumption: “applicable steps” means the five PR-related operational commands, not check. State this explicitly in design instead of silently changing the validator.

Impact: misleading closeout output or premature writes through direct script calls. No live unsafe reproduction was attempted. The audit itself performs no external mutation, although make_work creates a temporary directory; distinguish external writes from temporary filesystem activity in acceptance tests.

### Medium: Interfaces and closed output sets must change together

refs/settle.md:32 and its section 3 table do not define an unmerged-PR reason. refs/result.md:27 lists audit reasons explicitly; :29 consumes fixed escalation sentences. SKILL.md:67 separately lists audit reasons and handles only the existing evidence failure shape. Adding a reason in Bash alone would leave inconsistent consumer contracts.

--match differs currently precedes repository/service reads and wins over --issue-open and a done verdict. Retain that precedence. Adding merge validation after --issue-open would still allow success-like output for unmerged entry invocations, so the new guard must precede that return while remaining after the differs check.

### Low: Existing tests can be misread as open-PR coverage

The audit test at tests/skills/test_closeout_protocol.py:3915 parameterizes the issue's OPEN/CLOSED state. make_world at 1103-1127 passes that state to the issue fixture, not the target PR fixture. Do not treat it as an unmerged-PR regression test. The source scan remains at 1231; differs precedence cases exist at 1648, 2905, 3124 and 4001. Keep the write-verb classification and safety scans intact when adding read calls.

### Integration note: Shipped mirror already differs

#1025 added exact-byte parity enforcement in tests/commands/test_closeout_command.py:135-152. At the inspected integration snapshot the plugin script has cmd_issue at 752 and no cmd_audit/load_pr helper, whereas source has the #1029 audit/refactor. #1029's returned file list changes source but not the plugin. This is a pre-existing integration mismatch, not evidence that this worker ran and failed tests. Synchronize the affected closeout twins and include the parity test in validation; do not redesign plugin packaging.

## Recommend

Use the smallest complete fix inside the closeout protocol: one shared merge-state decision used by all five applicable operational commands, with per-command output adapters where line shapes differ. Reuse existing PR reads where practical rather than running branch-landed.sh again, and leave branch-landed.sh unchanged as requested. entry must receive the target PR through an explicit interface change; a key or caller-supplied match word is not proof of merge.

The design must choose the closed reason and sentence, distinguish lookup failure from an unmerged/null merge result, and define evidence refusal consumption. Require refusal before success-like output or external mutation. Assumption: guard before allocating the evidence output directory as well, to satisfy a strict interpretation of “before making a write.” Apply the new reason consistently to refs, skill handling and check compatibility. Avoid changing unrelated watcher, coordinator, report storage or Orca behavior.

Update skill callers, direct-call examples, relevant design examples, tests and plugin copies. Retain existing merged behavior, idempotent read-before-write safeguards, mismatch precedence and safety scans.

## Validation plan and metrics

Planned checks, not executed in this read-only analysis:

1. Parameterize issue, audit, evidence, entry and task against target PR states OPEN and CLOSED-without-merge (mergedAt null); assert the documented refusal, non-success exit and no GitHub/report-entry/Orca writes. Also assert no success-like result for --issue-open, refs-only audit, already-closed issue or already-final task paths.
2. For task, cover both dispatch and title/--issue-done routes. For issue, cover usable done/not_done verdicts and existing marker paths. Build required evidence while PR is merged, then change the PR fixture to unmerged for verdict-based regression cases.
3. Cover target read failure, malformed/non-object responses and absent/null mergedAt without classifying an unreadable PR as merged. Confirm --match differs wins before all extra reads and writes.
4. Retain merged happy paths, all existing audit and marker/idempotency tests, source scan, write-verb checks and Will Do/Will Not Do tests. Verify the newly closed reason is accepted where required and maps to its fixed sentence.
5. Run targeted closeout skill tests and closeout command/plugin parity tests, then the issue's existing full test, lint and sync gates. The inspected Makefile defines these targets; no passing result is claimed here.

Static coverage reviewed: 6 command entrypoints; 5 operational commands without an independent merge guard; 1 offline validator excluded by a labelled scope assumption; 9 merged PR file lists examined. No benchmark was needed: this is correctness and interface consistency, not a measured performance defect. No new security vulnerability or migration requirement was established by this pass.

Effort assumption: 12 hours (2 design/contract, 4 guard and interface/caller/mirror updates, 4 regression tests, 2 full validation and review). Medium: one closeout subsystem, over 4 and at most 16 hours. The scout's complex guess conflated closeout's service adapters with changes to independent subsystems; no changes to GitHub, Orca, watcher or coordinator implementations are currently required.

Limits: static analysis only; no tests, live PR reproduction, real report-entry service or Orca Run checks. Exact behavior of newly chosen reason tokens and the entry interface is not known yet because they have not been designed or implemented.

<!-- sc:issue:accuracy-check -->
