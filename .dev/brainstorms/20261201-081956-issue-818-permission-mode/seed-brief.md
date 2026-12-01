---
topic: "Issue watcher W10 (#818): how to record the permission mode of the launched session, and whether to block, flag or drop the second-approver check. The summary says the block half conflicts with the generated approver list, #753 and #722."
domain: code
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: design
created: 2026-12-01T08:25:00Z
---

# Seed Brief: issue-818-permission-mode

## Problem Statement

Issue 818 (watcher item W10, follow-up FU-6) asks for two things. First, read the permission mode of the session that the watcher's poll launches during the live test and write it into the go/no-go record. Second, refuse or flag a second approver until per-actor permission checks exist. Nothing is built. The owner must choose block, flag or drop for the second half before a design can be written. The ship gate is open (`GOVERNED_LEVELS_ALLOWED = True`, PR 851), so governed claims can now launch and the mode record matters more than when the issue was written.

## Known Context

- `launch_argv` (`src/superclaude/cli/issue_watch/launch.py:145`) builds a 12-element argv with no permission flag; tests (`tests/issue_watch/test_launch.py`, `test_security_invariants.py` T10) pin it.
- Runbook section 14.2 (`docs/designs/issue-watcher-setup.md` lines 621-629) says the session "runs in its default, interactive mode". That is UNVERIFIED and doubtful: `ccsession` adds `--dangerously-skip-permissions` unless `CCSESSION_PERMISSIONS=default` is set (`src/superclaude/skills/ccsession-tag/ccsession:159-164`). Whether a session launched by `orca agent launch --agent claude` goes through ccsession (and with which env) is what the live test must read.
- The record file `docs/designs/issue-watcher-live-test.md` does not exist; the issue's "S17 record" no longer exists (superseded plan).
- Owner acceptance 2026-11-14 ("first test session runs with permission checks off") names the first test session only; the claim session and the worker are not covered (runbook 14.2).
- Built approvers already number more than one: `BUILTIN_APPROVER_LOGINS = ("ironbelly", "clayphi")` (`defaults.py:28`) plus collaborators from `generate.py`. `cycle.validate_approvers` (`cycle.py:~321`) accepts any count of ids. Open #753: every maintainer and admin must always be allowed to approve.
- Open #722: owner and AI helpers share one GitHub login, so a per-actor check cannot tell a person from an agent.
- Open #823 (W15, runbook update after the live test) could absorb the record; #813 closed that way (owner precedent). #717 is the umbrella.
- `check-config` (`cli.py:~201-224`) already prints one warning (`approver_is_launch_account`), the lowest-risk place for another flag.

## Constraints

- No permission flag or default argument added to the launch argv (T10 pin, runbook rule).
- A refusal must not reject the generated approver list or contradict #753.
- No code may claim to read the session mode before the live test has shown how it can be read.
- The live test is owner-run; this work writes no record that the owner has not produced.
- Every GitHub write is the coordinator's; this work only produces files.

## Success Criteria

- A single recommended choice for block / flag / drop, with the reason tied to #753 and #722.
- A concrete, observable way to read the mode of the launched session (what is read, where, by whom) and where it is recorded.
- A statement of what happens to the runbook sentences "Record the mode you saw" and "Do not add a second approver before FU-6", and the unverified "default, interactive mode" claim.
- A list of files and tests a design would touch, with the argv pin kept.

## Enrichment Context

Codebase scan (quality_tier fallback_1, native Read/Grep): see `enrichment/codebase-context.md`. Key finding: the runbook's "default, interactive mode" claim conflicts with ccsession's default of `--dangerously-skip-permissions`; the live test must read the real mode. Research skipped (no external library involved).

## Open Questions

- Does a session launched via `orca agent launch --agent claude` run under ccsession, and with the bypass flag?
- Does the live test still run, and who records the mode?
- Does the 2026-11-14 acceptance extend to the claim session and the worker?
- Should the second-approver rule be dropped and folded into #823, or flagged in `check-config`?
- Is "second approver" even well defined, given the generated list already holds several and #722 blocks a per-actor test?
