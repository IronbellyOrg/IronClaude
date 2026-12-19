# Summary: #695 Static analysis of the archived agent-work-report clock test

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/695
- Type: bug
- Complexity: simple (rubric: `refs/claim.md`; one test-fixture area, not restoration of the whole skill)
- Effort estimate: 3 hours
- spec-route: design — the issue states a concrete acceptance criterion: the test must pass regardless of the execution clock.

## What the issue asks for

Make the local morning-gate test independent of the real clock while keeping its daylight-saving assertions. The test and implementation were deleted by PR #700, so this analysis checks the current absence and the archived defect rather than pretending there is a live file to edit. Repair is useful only in an authorized #720 restoration; this analysis neither restores the skill nor establishes that its trigger has occurred.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `tests/skills/test_agent_work_report.py`, archived at `d7d645dddd42e49a72a734f9c8b6952bcbcb4527` | Contains `root`, `new_run` and `test_local_gate_keeps_only_the_firing_at_local_time`; absent from today's tree. |
| `src/superclaude/skills/agent-work-report/scripts/waker.py`, same archive | `local_gate` enforces weekdays and cutoff; `daily_run_started` matches daily metadata by local date. |
| `src/superclaude/skills/agent-work-report/scripts/run.py`, same archive | `now()` uses the real UTC clock; `open_run` persists that clock as `started`. |
| `src/superclaude/skills/agent-work-report/config.json`, same archive | Configures America/Chicago, weekdays Monday through Friday, and a 07:00 morning cutoff. |
| `tests/skills/test_worker_contract.py` | Existing adjacent contract checks; include the relevant restored integration checks when #720 proceeds, without expanding this bug into a contract redesign. |
| #720 and archive tag `archive/pr-684-agent-work-report` | Conditional restoration context and preserved source; the tag peels to #684's commit. |
| #719 | Separate security gate named by #720; not repaired or independently audited here. |

## Analysis

### Method and discovery

Followed the installed `/sc:analyze` command's Discover, Scan, Evaluate, Recommend and Report sequence without a depth flag. This file uses the issue-summary template scaffold because the issue-protocol template directory supplies no separate analysis template.

Codegraph: index_state=fresh, checked_at=2026-12-01T08:23:29Z; degraded: graph:unlisted

Access was CLI-only (`codegraph` version 1.6.2; status reported this worktree's index up to date). The command requires Glob/Grep/Read rather than graph lookups with CLI-only access. No codegraph or Augment MCP search tools were available in the worker tool list. Current-tree checks used Glob/Grep/Read; Git object excerpts were necessary for deleted source because Read cannot address a historical revision. No index initialization, source edit, installation or test execution occurred.

Current checkout: `e20e8cce6d4ed41657556467783f4ffee71f3171`. Fetched comparison tip: `origin/integration` at `6cc2e8291258e25d6fce531a72137ee8a7b0002e`. Neither contains the report test or skill. At the fetched tip, affected-path history consists of introduction #684 and deletion #700. The archived test is preserved at the tag, not relocated to another active test path.

### Scan: verified call and data flow

1. The archived test's `root` fixture isolates filesystem and external-service calls but does not freeze the run clock.
2. `test_local_gate_keeps_only_the_firing_at_local_time` has fixed daylight-saving checks, then calls `new_run(root, ITEMS)` with its default daily kind.
3. `new_run` calls `runmod.open_run(kind)`. `run.py`'s `now()` returns `datetime.now(timezone.utc)`, and `open_run` stores its value in the lock and `run.json`.
4. The test reads that persisted `started` field and calls `waker.local_gate("morning", started + timedelta(hours=1))` while asserting the result contains "already started".
5. `local_gate` first converts to the configured zone and checks the report weekday. In morning mode it rejects an early hour before it calls `daily_run_started`.
6. `daily_run_started` requires kind `daily` and a matching local calendar date. A real start time therefore also exposes the assertion to weekend and midnight boundaries, not just the reported early hour.

These are source-confirmed direct calls in the archived test and scripts, not inferred graph edges. PR #694's failed run 44725551250 confirms the concrete early-hour result: the assertion received "too early: it is 06:15 local, the report runs at 07:00" instead of "already started". PR #696 independently acknowledges the unrelated flaky test in its body.

### Evaluate: severity and scope

| Finding | Severity and current impact | Evidence and boundary |
|---|---|---|
| Wall-clock-dependent already-started assertion | Low current urgency: no active test remains to fail. It becomes a CI reliability defect if restored unchanged. | Archived test, `run.py` clock helper and `waker.py` gate; historical failed CI run. |
| Fixing only the supplied gate time can still fail | Repair requirement | Existing daily run must have the same local date as the gate input, and the selected day must be configured for reporting. Freeze fixture creation or set its persisted metadata as well. |
| Treating the old file location as live invites an unauthorized standalone restoration | Workflow risk, not a new runtime bug | PR #700 deletion; OPEN #720 explicitly parks restoration behind an owner request or report-entry-build trigger. |

Security: no new security conclusion is drawn from this clock defect. #719 remains a separate restoration gate; a deterministic test does not satisfy it. Performance: no performance problem was established. Architecture: changing production gate precedence is unnecessary for the requested test repair and could change scheduler behaviour.

Metrics are bounded to this issue: one defective assertion in one archived test, using two archived script modules and their config; zero active matching test definitions found in the checkout; no dynamic pass rate measured. This is not a security audit, whole-skill quality score or complete census of clock usage elsewhere.

### Recommend: smallest complete repair

When #720's documented trigger and required approval are satisfied, include this fix in its trim-and-fix change. Do not recreate the deleted file merely to make #695 look implemented.

Assumption: restoration retains an equivalent daily-run metadata field and local gate. If it changes them, adapt the test to the restored interface while preserving the acceptance criterion.

Within the named test, set the run clock before creating its daily fixture, or deliberately replace its persisted `started` value. Supply a fixed gate time on the same configured weekday and local date, after the morning cutoff. Choose the date from the restored fixture configuration rather than blindly retaining user-specific defaults. Prefer a test-local clock override, so unrelated tests and production code remain unchanged. Preserve the existing daylight-saving examples and production early-time guard.

### Test plan and improvement roadmap

1. Before changing restored code, confirm the existing historical failure under a controlled early clock; do not depend on when CI happens to run.
2. Verify a configured weekday before the morning cutoff returns "too early" and a fixed eligible morning time without a daily run is permitted.
3. Create a daily run using fixed metadata on that same local date; verify a fixed eligible later time returns "already started".
4. Keep the existing October/November daylight-saving assertions and check a non-report weekday explicitly if that behaviour remains in the restored configuration.
5. Run the target restored test with controlled early, late and weekend execution clocks to prove the target's result no longer depends on the outside clock. Then run the restored report suite and relevant worker-contract checks required by #720. These are future validation steps, not results of this pass.

Estimate: 3 hours for local fixture repair, boundary assertions and focused validation once the skill exists. Waiting for approval, restoring the skill, its security repair, person-neutral configuration and broader #720 acceptance are excluded. The issue is simple under the rubric of up to 4 hours in one area; expanding the estimate to the whole restoration would misstate this bug's scope.
