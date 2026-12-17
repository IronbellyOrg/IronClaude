## Accuracy check for #1144

**Verdict:** current

Checked against `origin/integration` at `27e91dc2d3e70d3da4e1c62e165f54983313793e` after fetching origin on 2026-12-03, and the pull requests merged since the issue was opened (1, list truncated: no). The issue has no comments. All three text defects remain. The issue explicitly warns that its historical line numbers may have moved; the citations below are today's integration line numbers, not this older Coordinator checkout's line numbers.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "Follow-up of issue #771 (amendment A5), PR #1125." | still true | PR #1125 merged on 2026-12-03 at 11:53:14Z. Its body explicitly lists these three Medium findings as unrepaired follow-up candidates. It changed both named source documents and `docs/designs/issue-closeout-coordinator-route.md`. |
| 2 | "the reason given for the manual `--submit` ban is now only that the coordinator starts level full-submit" | still true | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:191` still says "never pass `--submit` by hand: the coordinator starts level `full-submit` through the handoff duty". The issue's line 183 is historical. `src/superclaude/cli/issue_pipeline/handoff.py:528` sets `SUBMIT_AUTHORIZED = True`; line 623 checks that switch for full-submit. The wording still needs the approved route's actual rule, not an implication that A5 remains disabled. |
| 3 | "The design's F12 row mixes baseline line numbers with this branch's line numbers (marked in the row)." | still true | The unnamed design is `docs/designs/issue-closeout-coordinator-route.md`. Line 3 says every line number below belongs to baseline commit `2eba2d81fabbfcc8e437470500e4b21cbb446237`. F12 at line 26 instead marks its handoff, contract and launch-prompt citations as "this branch". Its contract citation is also now one line behind the relevant push paragraph. |
| 4 | "still says a worker never types the run line, while the full-submit agent now has an exception" | still true | `src/superclaude/core/WORKER-CONTRACT.md:301` still contains "A worker or the coordinator never types the run line." Line 300 explicitly grants the full-submit governed work agent exception. Line 301 itself describes the launched agent's own run and records the approved A5 go. The issue's line 300 is historical. |
| 5 | "the contract tests that pin these sentences are updated" | still true | This remains an acceptance requirement, not completed work. `tests/skills/test_worker_contract.py:4418-4443` pins the push paragraph, including "worker or the coordinator never types the run line." A5 exception pins are at lines 93-116. No exact F12 or "never pass" pin was found in the inspected issue-pipeline, handoff-agreement and worker-contract tests; do not assume every reported sentence already has a pin. |
| 6 | "Text only. Line numbers above are from PR #1125 and may have moved; find the sentences by content." | still true | The defects were found by content at claim.md:191, design:26 and WORKER-CONTRACT.md:301. Scope is document correction and related text tests, not changing the enabled A5 switch. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1125 | feat(issue-pipeline): approve amendment A5, open level full-submit (#771) | `src/superclaude/skills/sc-issue-protocol/refs/claim.md`; `src/superclaude/core/WORKER-CONTRACT.md`; `docs/designs/issue-closeout-coordinator-route.md`; handoff and brief code; related tests | Relevant predecessor, merged before issue creation. It enabled A5 and explicitly deferred these three findings. |
| #1136 | feat(closeout): refuse token-shaped strings in the closeout text gate (issue 802) | None of the three documents. Changed closeout done-check and settle instructions, settle script, plugin mirrors, `tests/skills/test_closeout_protocol.py`, and review/task evidence. | Only PR merged since creation. Every changed-file group listed in scout.md concerns closeout filtering or its evidence, not A5 wording, citations or worker-contract pins. It does not repair or supersede this issue. |

The scout's merge commit `27e91dc2d3e70d3da4e1c62e165f54983313793e` and test commit `08044ed1b7e6704febada3142c7d9ea35f63d4e0` likewise concern #1136, not these texts. Codegraph and Augment tools were unavailable in this worker session; verification used remote Git content, Git searches, Read and read-only GitHub calls. Tests and live launches were not run.

<!-- sc:issue:accuracy-check -->
