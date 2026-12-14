---
topic: "Process root-cause study of issue 1263: why the specs, plans, implementation, tests and review of issues 980, 755 and 1094 let the unbound-session Run defect ship, and how to refactor and test our process so it cannot recur"
domain: incident
strategy: systematic
depth: deep
proposals_target: 7
handoff_target: none
created: 2026-12-10T13:58:00Z
---

# Seed Brief: 1263-process-rca

## Problem Statement

`superclaude asks relay --send` fails with "no single Run to send to" when the session has no bound Orca Run, and the recurring automation that runs it starts a fresh, unbound session every 5 minutes. The coordinator's written restart rule also never says how to find the project's Run. The code shipped through our own pipeline (brainstorm or design, workflow tasklist, implement with QA, tests, review, PR submit) under issues 980, 755 and 1094 and none of those stages caught it. We need the process-level root cause and a tested refactor, not a fix of 1263 itself.

## Known Context

- Issue 1263 (bug report, filed 2026-12-10) is not yet fixed; a worker is implementing it separately. The defect predates it.
- VERIFIED (read in this repo): `src/superclaude/cli/asks/relay.py` came from issue 980: commits `49014b66e` (feat, 2026-12-03), `4030a6cfb` (review fixes), `e60c45170` (scope the ask backlog to its Run), `6544e37dc` (issue 757 coverage, 2026-12-04). `single_run()` needs exactly one Run in the sweep scope (`relay.py:128-132`); `send()` records "no single Run to send to" otherwise (`relay.py:238-242`).
- VERIFIED: `src/superclaude/cli/asks/net.py` defines automation `ironclaude-ask-net` (`--fresh-session`, `*/5 * * * *`, prompt without `--run`), added in commit `49014b66e`.
- VERIFIED: the Run rule `src/superclaude/core/WORKER-CONTRACT.md:101-108` came from issue 755, commit `398f97689` (2026-12-01): bind a Run only when `run-list` shows exactly one; restart rebinding names no lookup. Orca keeps every Run for ever, so the host list held 92 Runs.
- VERIFIED: the only test file for the asks package is `tests/asks/test_asks.py`; `send()` and `check()` take injectable `sweep` and `sender` callables, and a test pins low-level `--run` forwarding (lines 524-535).
- Titles read, bodies NOT read: issue 980 "[BUG] Asks from terminals with no Orca Dispatch fail to reach the coordinator" (closed 2026-12-03); issue 1094 "[BUG] Coordinators read terminals, worktrees and inbox messages of every project on the host: no project scope in the contract or the launch prompt" (closed 2026-12-03); issue 755 "Coordinator created multiple Orca Runs by default; find why, set a Run rule, compare one Run per project vs many" (closed).
- UNVERIFIED claims to test: that the defect breaks the whole coordinator system, that it appeared only after the workspace update and restart, that issue 1094's change or commit `e60c45170` introduced the dependence on a single Run.

## Constraints

- Evidence only: every cause cites a file and line, a commit, a ledger row, a PR comment or a command result; unverified items are labelled.
- No code changes, no GitHub writes, no issue comments, no fix of 1263 itself.
- Seven proposal lenses run in parallel (see Open Questions); each judges the stage it covers.

## Success Criteria

- A timeline from issue text to merge for issues 980, 755 and 1094, with the artifact of each stage located or marked missing.
- For each stage: what it should have caught, what it actually checked, why it missed this defect.
- A named list of deficient process characteristics, separating "never asked" from "asked and got wrong".
- A ranked set of refactors per stage, each with a test that would fail on the 980 and 755 artifacts (a replay check).

## Open Questions

- Spec and architecture lens: did the 980 spec or decision record ever list the unbound or fresh-session launch path, or the host-wide Run list?
- Design and brainstorm lens: did the brainstorm for 755 and 980 consider more than one Run, restarts, and automation sessions?
- Workflow and tasklist lens: did the tasklists end with an end-to-end acceptance task of the real entry point?
- Implementation QA lens: what did the per-task spec-compliance QA and ledger actually check for the relay?
- Tests and acceptance lens: why do the fakes in `tests/asks/test_asks.py` hide the unbound case, and what test would have caught it?
- Review and PR submission lens: what did the Augment, Codex, reflect and pr-submit reviews report on these PRs, and what did they not look at?
- Deploy, restart and automation environment lens: what does a workspace update and restart reset, and does any gate exercise a fresh session?

## Enrichment Context

Full artifacts: `enrichment/codebase-context.md` (289 lines, quality_tier: primary; 5 MISSING and 25 UNVERIFIED items, each labelled in the file) and `enrichment/research-light.md` (quality_tier: primary; one source returned only an abstract). Key findings, all cited in those files:

- Lead REFUTED: commit `e60c45170` did not create the single-Run dependence. `single_run`, `--run` and the "no single Run to send to" text are in the first commit `49014b66e`; `e60c45170` only filtered `store.pending_relays` by Run. No 1094 commit touches `cli/asks`.
- The 980 brainstorm called the automation agent unbound (INV-002) and asked whether it may send, but never asked which Run it sends to; `--to run:<validated run id>` has no stated source.
- The unbound case was raised and left open twice: 755's INV-003 (restart may leave a coordinator bound to no Run) was deferred to a restart test that used plain shell workers; 1094's Task 7 asked whether the bound Run is guaranteed at launch as an open question.
- Tests: every payload in `tests/asks/test_asks.py` has one Run except lines 334-344 (two Runs, asserting the failure row as expected); no test uses zero Runs or runs `asks relay --send` or `--check` through the CLI. The paid suite always passes `--run` (`tests/paid/harness.py:526-562`); the production automation command line was never run live.
- Process: tasks are reviewed against their own acceptance criteria (`sc-implement-protocol/SKILL.md:13`, `refs/qa.md:9`); the workflow template forbids a verification-only final task (`00_mdtm_template_simple_task.md:18`); no skill section asks for fresh-session, restart or unbound scenarios.
- Reviewers: no Augment or Codex comment on the 980, 755 or 1094 PRs mentions an unbound session, a restart, the automation or several Runs.
- Release timing: the relay code and Run rule first reached `master` in release PR #1229 (2026-12-08T16:42:21Z); the 1263 failure is dated 2026-12-09; what each workspace had installed is unverified.
- External practice (light research): pre-mortem, environment and lifecycle test matrices, contract tests at boundaries, end-to-end acceptance of the real entry point, and production-readiness checklists; the named "fresh-session test matrix" has no source (unverified).
