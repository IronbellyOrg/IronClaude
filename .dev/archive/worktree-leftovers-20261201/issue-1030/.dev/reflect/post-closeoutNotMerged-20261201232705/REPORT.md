# Reflect report (UC-2 post, Tier 2, degraded)

Spec: `.dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/REPORT.md` (plan source: `.dev/tasks/done/TASK-WF-remediationSourc-20261201-224834/source.md`)
Tasklist: `.dev/tasks/done/TASK-WF-remediationSourc-20261201-224834/TASK-WF-remediationSourc-20261201-224834.md`
Task log: `.dev/tasks/done/TASK-WF-remediationSourc-20261201-224834/progress.md`
Diff: `git diff ca3435a9b` over src, plugins, docs, tests (13 files, 307 insertions, 43 deletions); saved at `artifacts/diff.patch`.
Verdict: PASS. Blocking findings: 0. Status: partial (degraded run, see below). Promotion: not run (`--no-promote`; the package was already archived by `/sc:implement`).

## Degraded components (stated plainly)

Run by the implementing session as coordinator, with three read-only `reflect-reviewer` agents on three model classes (sonnet, haiku, opus). NOT run: per-card blind calibration, the adversarial merge through the adversarial protocol, the evidence-validator agent. The reviewers' findings were merged by hand. The coordinator re-checked the citations behind the findings it acts on against live files. Medium and Note findings below were not each independently re-verified. The three reviewers were not given the same lens: analyzer, qa and refactorer. Executor class was not resolved, so the anti-self-confirmation guarantee is weaker than the protocol intends.

## Verification (reflect-owned run)

`timeout 600 env -u SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py -q`: 1241 passed, exit 0 (`verify-logs/pytest.out`, lines 31 and 32). `make lint` and `make verify-sync` passed in the implementer's run (`t7-positive-witness.log`), not repeated here.

## Deviations

Counts: authorized 0, necessary 3, drift 0 (after the coordinator's classification, see below), regression 0.

Necessary deviations (documented inline, no acceptance criterion contradicted):
- N1 `rsync` is not installed here, so Task 7 copied the skill with `cp -a`; src and plugins are identical (`t7-positive-witness.log:20-23`).
- N2 `tests/skills/test_worker_contract.py` is not in the source's file list, but its exact-text classification needs a row for each new `gh pr view` line; the repaired plan added it (plan line 19).
- N3 Evidence reads the issue before the pull request, so the refusal cannot be "the only gh call" for evidence; the plan's own placement (no new read, no reorder) requires it and the test allows the issue read for evidence only.

## Medium findings (recorded as follow-up candidates, none repaired)

- M1 (sonnet D1, opus D1) Documentation says each step refuses "right after" the `--match differs` check "before any other read or write of the step". False for evidence (it creates its temporary folder and reads the issue first, `settle.sh:954,960,963-971`) and for task without `--dispatch` or `--issue-done` (stops with `not_reached` first, `settle.sh:1221-1224`). Places: `refs/settle.md:36`, `docs/designs/sc-closeout.md:187`, and the same text in the plugin copy. No behaviour is wrong.
- M2 (opus D2) No test runs `entry --key k --pr 34 --match differs`; the entry precedence test passes no `--pr`, so a wrong order that reads the pull request first only when `--pr` is given would pass.
- M3 (opus D3) The design document's section 5.3 entry table has no row for the new pull request read (`not_merged`, or `entry_command_failed` when the read fails), and the section 5.4 task preflight does not list the new read.
- M4 (opus G1) The fixed sentences of `entry_command_failed` and `task_lookup_failed` tell a person to close the entry or set the task by hand; with the new read they can also mean "the merge state is unknown".

## Notes

- The draft pull request test equals the OPEN row (the fake `gh` has no draft flag); "PR absent" is covered by the `gh` failure rule only (sonnet D4, opus D4 and D6).
- `refs/settle.md` section 2 does not list `not_merged` among the cases where the AUDIT line has no `n=` or `links=` (opus D5).
- Entry now needs a GitHub origin remote and `jq`; the skill's wave 0 already checks both (opus G3).
- opus G2 (does real `gh` return an empty `mergedAt` for an open pull request?) was checked by the coordinator on 2026-12-01 with a read-only call on the fork: pull request 1039 (state OPEN) returned `"mergedAt": null`. No closed-without-merge pull request was found among the last 30 closed ones, so that state is unverified against real `gh`.

## Hardening closure

HC1 negative then positive witness: `t1-negative-witness.log:152` (21 failed, 11 passed) then `t7-positive-witness.log:101,133` (32 passed, 1241 passed). HC2 ledger re-check: `t7-positive-witness.log:139`. HC3 sibling sweep: 5 of 5 steps in the matrix. HC5 off-path review: this report.

finding_counts: blocking 0, label_high 0, medium 4, note 3
