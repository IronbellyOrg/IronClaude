## Accuracy check for #802

**Verdict:** current

Checked against `origin/integration` at `37d470350c999b97a150c8b50de76ebb981bbfe0`, after fetching origin, and the pull requests merged since the issue was opened (171 recorded by scout.md, list truncated: no). Only the 2026-12-03 kept scope is build work. PR #1127 is present: settle.sh's latest integration change is `a7c9d209d7a2395256f02d374b55fe734e92b3ef`. It did not add secret-pattern refusal.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "extend text_refused in src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh" | still true | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:168-195` is the existing shared gate. Calls at lines 564 and 727 check verdict text and the what sentence. Keep this target, not the dropped write-path survey. |
| 2 | "already refuses em and en dashes" | still true | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:170-172` checks both, prints a fixed message and returns 0, which means refused for this helper. |
| 3 | "so it also refuses token-shaped strings" | still true as an unbuilt requirement | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:168-195` checks dashes, owned markers, PR titles and denied names, but no credential patterns. Existing no-secret-output tests are not an arbitrary outgoing-text scanner. |
| 4 | "using the patterns src/superclaude/cli/audit/credential_scanner.py already has" | still true | `src/superclaude/cli/audit/credential_scanner.py:18-49` defines AWS, GitHub, generic credential, private-key-header, Slack and Stripe patterns. Placeholder exclusions at lines 51-62 and masking at line 64 are separate behavior, not permission to mask and send. |
| 5 | "only a closed reason is printed and the match is never printed or logged" | still true as acceptance policy | Existing refusal messages at `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:170-192` are fixed prose. The secret branch must preserve that property: no printing input or serializing scanner detections. |
| 6 | "one test feeds text_refused a text with a dash, a text with a token-shaped string and a normal sentence" | still true as missing acceptance coverage | `tests/skills/test_closeout_protocol.py:2065` covers dash/name refusal; no-secret tests at lines 3400 and 3852 protect fixture/output behavior, not this missing credential-refusal branch. Add synthetic-token and captured-output assertions to the existing harness. |
| 7 | "Agent-written PR and issue text stays under the existing written rule" | still true as the kept boundary | `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:27` already forbids writing/logging secrets. The shrink leaves agent-written text under that rule; no complete.py or brief.py scan is required. |
| 8 | "This item does not depend on" the old plan files | still true | Scout found no dedicated plan. `.dev/tasks/done/TASK-WF-design-20261201-072839/source.md:243` mentions #802 only as a deferred redactor limit, not an executable plan. Its older masking wording is superseded by the owner's fail-closed ruling. |
| 9 | Comment: "The full round 2 findings file ... is ... a permalink by commit SHA" | still true, historical only | GitHub resolves `.dev/issuecleanup/b/7/802/findings.md` at `51bcc505def530e035cb30113ef7128a1cd7fda5`. The later ruling controls the kept scope. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1127 | Fix multi-commit retry and same-second reopen in settle.sh | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, `branch-landed.sh`; plugin mirrors; `tests/skills/test_closeout_protocol.py`; `docs/designs/sc-closeout.md` | Today's retry/reopen fix is already in the inspected branch. It does not add token detection or change text_refused; retain the fix. |
| #1046 | Refuse an unmerged pull request in every settle step | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`; plugin mirror, closeout refs/templates and tests | Adds merged-state refusal, not secret detection; retain existing safety checks. |
| #1018 | Stop settle.sh refusing a listed file when the evidence table is large | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`; closeout tests and design | Fixes evidence handling, not secret refusal; does not satisfy the new acceptance test. |

Codegraph and Augment tools were unavailable; inspection used git show/git grep and file reads. No tests or live posts ran. No analysis report was required because the kept scope is current. The summary records Complex because the claim rubric explicitly treats a security change as Complex, despite this small effort estimate.

<!-- sc:issue:accuracy-check -->
