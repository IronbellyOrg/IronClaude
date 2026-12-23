# Remediation: Four Greptile findings merged unfixed (issue 1618)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1618/.dev/troubleshoot/bug-four-greptile-findings-merged-unfixed-20261222171857/REPORT.md

## Summary

Four independent defects were diagnosed in src/superclaude. G3: config.py line 87 passes the short name origin/HEAD to git show, a local branch, tag or refs/origin/HEAD of that name wins, and the audited branch then chooses its own base (observed: the base equals the audited HEAD). G1: an accepted resend of an older pending wake restores a record whose grace hold a newer tick had cleared, and one unneeded new_row wake follows (observed). G2: the coordinator-Run lookup of the sweep inbox source runs on the module deadline only, started with a 25 s Budget it left the Budget overrun (observed with a fake clock). P1601: the claim step copies only official-spec files while the routing guide lets a linked spec or design file start a medium feature. Each has a chosen fix and a regression test that fails before the fix. Every new test is first run on the unfixed tree and must fail, then pass after its fix.

Impact warning (sc:impact-protocol, status partial, advisory false): find_coordinator_run has 3 production callers and 5 test callers (24 transitive dependents) but its signature and target.py stay unchanged; _coordinator_run has 1 caller (the read function of inbox_source.py); _accept has 1 graph-listed production caller (deliver) plus the call at pending.py line 532, and only its carry branch changes; Budget has 63 callers (3 production instantiations) and only gains a read-only method. Report: /home/coder/workspaces/worktrees/IronClaude/issue-1618/.dev/troubleshoot/bug-four-greptile-findings-merged-unfixed-20261222171857/impact/impact.md

## Files

- src/superclaude/cli/reflect/config.py
- src/superclaude/skills/sc-issue-protocol/refs/claim.md
- src/superclaude/cli/sweep/probes.py
- src/superclaude/cli/sweep/inbox_source.py
- src/superclaude/cli/coord_watch/pending.py
- docs/developer-guide/sweep-engine.md
- tests/cli/reflect/test_base_precedence.py
- tests/cli/reflect/test_cli_smoke.py
- tests/core/test_default_branch_agreement.py
- tests/skills/test_issue_protocol.py
- tests/sweep/test_inbox_source.py
- tests/coord_watch/test_changes.py

## Fix details

G3 (reflect audit base), file src/superclaude/cli/reflect/config.py. Line 87 passes refs/remotes/origin/HEAD:ROLES_FILE instead of origin/HEAD:ROLES_FILE. The docstrings at lines 14 and 82 say the fully qualified ref is read (the message text at line 90 stays). The merge-base HEAD role call at line 136 is deliberately unchanged because the role value comes from the trusted file and changing it needs a local integration branch and breaks pins at test_base_precedence.py lines 84, 104, 196 and test_cli_smoke.py line 281. Tests: change the pinned argv at tests/cli/reflect/test_base_precedence.py line 77, tests/cli/reflect/test_cli_smoke.py lines 263 and 288 and tests/core/test_default_branch_agreement.py line 42 (outside the issue's acceptance command, so run it explicitly). Add to test_base_precedence.py beside line 112 a real-repository test over the three shadow shapes (refs/heads/origin/HEAD, refs/tags/origin/HEAD, refs/origin/HEAD) with a feature branch whose roles say development = origin/HEAD, asserting base equals trunk, base differs from HEAD, and that git diff --name-only against the base contains the feature's committed file (the effective-input intersection). Run this new test on the unfixed tree first; it must fail.

P1601 (claim evidence copy), file src/superclaude/skills/sc-issue-protocol/refs/claim.md line 69. Insert one clause before the words "a ## Fix approach section alone": a spec or design word that rests on a linked markdown file (a .md path to a regular file inside the checkout, not a section of the issue and not a URL) gets the same three checks as the official-spec file (test -f, test ! -L, realpath); the file that passes is copied with cp -- path D/linked-evidence.md, never to D/design-spec.md (no copy when the path already is D/linked-evidence.md); the copy is named on the Spec evidence line because Wave 7 copies only D; a path that fails a check is judged without it. Test: a new test in tests/skills/test_issue_protocol.py after test_claim_marks_the_criteria_block_as_untrusted_data that reads the clause (the existing tests that read claim.md are the model) and fails on the unfixed text. Then run make sync-dev and make verify-sync. Never stage anything under .claude/. HOW-WE-WORK.md and its plugin mirror stay unchanged.

G2 (sweep inbox lookup budget), design B. In src/superclaude/cli/sweep/probes.py add a public non-mutating Budget.left() that returns the existing remaining-time value. In src/superclaude/cli/sweep/inbox_source.py add imports dataclasses and time; make _coordinator_run take the budget; compute room as time.monotonic() plus budget.left() minus budget.per_call_s; call find_coordinator_run with dataclasses.replace(ctx, deadline=min(ctx.deadline, room)); when the answer is unreadable with message equal to NO_TIME (imported inside the function) and room is below ctx.deadline, return the Budget reason (the existing budget reason helper), otherwise the module's own text. Files target.py, engine/orca.py, asks/module.py and coord_watch/module.py do not change. Add one sentence beside docs/developer-guide/sweep-engine.md line 58 giving the arithmetic (git 10 s plus Orca 30 s; the peek keeps per_call_s; the Budget must hold 30 s plus per_call_s at the re-check) and a line in the inbox_source.py header saying the Budget reason shows the whole total. Tests in tests/sweep/test_inbox_source.py: the 25 s slow-Orca test from the experiment; a parametrized test with 35 s left (no process starts, reason is time budget reached) and 45 s left (lookup and peek run, budget not spent); move the test at line 678 to Budget(total_s=50.0, per_call_s=1.0); rewrite the test at line 390 so the fake run-list hook advances the Budget clock (start at total_s=45, add about 38 s) and the cut-peek branch at inbox_source.py lines 142 and 143 stays covered. Keep green: tests/coord_watch/test_target.py, tests/engine/test_callsite_inventory.py, tests/engine/test_callsite_static.py.

G1 (resend carry), file src/superclaude/cli/coord_watch/pending.py. Add a helper _marked(record) (true when any CARRY_KEYS key is present) above _accept. In the carry branch, for every key present in both the slot snapshot and the live baseline whose snapshot record is marked, take the live record; extend the docstring; the existing clause for keys missing from the snapshot stays. Tests in tests/coord_watch/test_changes.py next to the test at line 1163: two experiment tests (seed orca:a at t=minus 10; hold orca:h unknown at t=0; refuse a wake for orca:n at t=100 with Send(pending.REFUSED); promote orca:h to working with the resend accepted at t=700; orca:h unknown again at t=800). One test asserts held_at is absent and the class is working; the other asserts only two sends and no new_row for orca:h. Run both on the unfixed tree first (they fail). Add a guard test that a row announced meanwhile keeps the snapshot's record.

## Acceptance

- Run uv run pytest tests/cli/reflect tests/skills/test_issue_protocol.py tests/sweep tests/coord_watch -q and expect all green
- Run uv run pytest tests/core/test_default_branch_agreement.py tests/engine/test_callsite_inventory.py tests/engine/test_callsite_static.py tests/core/test_approved_plan_rule_copies.py -q and expect all green
- Run make lint and make verify-sync and expect both to pass
- Every new regression test fails on the unfixed code and passes after its fix, and the failing run is recorded in the task log
- The change is limited to the files listed under Files
- No new lint or type errors introduced
- Nothing under .claude/ is staged and .dev/issues/ is never staged

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1618/.dev/troubleshoot/bug-four-greptile-findings-merged-unfixed-20261222171857/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1618/.dev/troubleshoot/bug-four-greptile-findings-merged-unfixed-20261222171857/audit.log
- Hypothesis cards (chosen): tier2-security-engineer-hypothesis.md, tier2-system-architect-hypothesis.md, tier2-performance-engineer-hypothesis.md, tier2-quality-engineer-hypothesis.md in the same folder
- Adjudicated G2 design: nested/adversarial-1/merged-output.md in the same folder
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-1618/.dev/troubleshoot/bug-four-greptile-findings-merged-unfixed-20261222171857/impact/impact.md
- Experiments: experiments/results.md in the same folder

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked or advisory closure.)

Hardening obligations carried into the plan: record the paired positive witnesses (the new tests passing on the fixed tree) next to the negative witnesses of the unfixed tree; include the G3 effective-input intersection assertion (base equals trunk and the diff contains the feature's file); and obtain an independent off-path review of the finished change (an agent that did not write it) before the closure can be called proven. Known limit: these obligations are not met by the plan alone, so the closure stays blocked until they are done and recorded.

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261222-181522 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-181522/)
- Review report: .dev/reflect/pre-remediationSourc-20261222181703/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-remediationSourc-20261222-182435 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-182435/)
- Review report: .dev/reflect/pre-remediationSourc-20261222181703/REPORT-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
