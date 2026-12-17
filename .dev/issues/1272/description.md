# Description given to /sc:issue --create

Add a required launch-context matrix that every stage of the framework pipeline carries forward, so an unsourced runtime id (the Run in issue 1263) is caught at the spec stage and cannot be dropped by the plan, QA or PR review.

Why: a process study of issue 1263 (ask relay fails with "no single Run to send to" in a fresh, unbound session) found that issues 980, 755 and 1094 all wrote "the Run" as something the session already has. The 980 spec chose a fresh automation session and called it "not a bound worker" but wrote `--to run:<validated run id>` with no source for the id (merged-requirements.md:235,248,249 of the 980 package). The unbound case was raised at least five times (980 INV-002, 755 INV-003, 1094 Task 7, the paid-suite harness, 980 pilot C0) and each time was deferred, narrowed to a permission question or worked around. No template or gate asks where a session gets each runtime id per launch path.

Proposed change (a proposal, not an approved plan):
- A required "Launch contexts" table in the decision record the brainstorm writes (src/superclaude/skills/sc-brainstorm-protocol) and in the design output (src/superclaude/commands/design.md): one row per component and launch path (person, worker-start, automation or fresh session, restart or resume), the binding the session starts in, the command that supplies each runtime id it uses, and the result when that lookup finds 0, 1 or many. An empty or "assumed" cell is a HIGH open item.
- In sc-workflow-protocol (refs/quality-gates.md and the MDTM template): a task that adds or changes a CLI verb, automation prompt, hook or agent-followed rule needs a criterion with a `Start state:` clause (fresh session, restarted, no Run bound, several Runs, several projects) plus an evidence file. Add a narrow carve-out to the template rule at refs/00_mdtm_template_simple_task.md:18 so a final task that runs the shipped command unchanged in that state counts as delivery evidence, not "verification-only".
- In the PR template (.github/PULL_REQUEST_TEMPLATE.md) a "Launch contexts" table (context x works / not run / not applicable x evidence); "not run" rows name an issue.

Replay test (must FAIL on the existing artifacts): `grep -n -E 'run:<(validated )?run[ -]?id>|run:<id>'` over the 980 brainstorm-decision.md and merged-requirements.md hits line 39 and line 248 and no table row names the source of that id. 755 Task 2 and 1094 Task 3 name `run-current` with no `Start state:` clause.

Evidence: the root-cause report and seven lens reports are in the coordinator checkout, not committed: `.dev/brainstorms/20261210-1263-process-rca/root-cause-report.md` (section 6, rank 1) and `lenses/01-spec-and-architecture.md`, `02-design-and-brainstorm.md`, `03-workflow-and-tasklist.md`, `06-review-and-pr-submission.md`.

Risks: the table gets filled by rote unless a review checks it; adds a section to every spec. Out of scope: fixing issue 1263 itself, and the other process proposals of the report (parity rule, reviewer rules, debate mechanics, release gate).
