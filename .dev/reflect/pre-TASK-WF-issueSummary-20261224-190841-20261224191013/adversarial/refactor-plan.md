# Refactor plan: merge into the base card

Base: `variant-2-original.md` (qa, opus). Output: `merged-verdict.yaml` in this folder. Auto-approved.
Paths below are repo-relative. SIP = `src/superclaude/skills/sc-implement-protocol`. EVI = `src/superclaude/cli/evidence`.

## Header fields of the output

`merge_method: adversarial`, `verdict: FAIL`, `convergence_score: 1.0`, `base_variant: "opus:qa"`,
`source_cards:` the two files under `OUT/reviewer-cards/`,
`prior: {F1: resolved, F2: resolved, F3: resolved, Q1: resolved}`,
`plan:` `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-190841/TASK-WF-issueSummary-20261224-190841.md`,
`findings:` the list below; each item has `id, grade, claim (one sentence), plan_line, evidence (list of file:line), fix`.

## Changes

| # | Change | Source | Risk |
|---|--------|--------|------|
| 1 | N2 grade Medium to Blocking; verdict PASS to FAIL | Variant 1, scoring matrix C-002 and X-001 | Low |
| 2 | N2 fix gains: never re-run an earlier attempt's extras file; a test for the conditions | Variant 2 advocate | Low |
| 3 | N1 stays Medium; fix gains the rule position and table row | both, C-001 and C-003 | Low |
| 4 | QA1 to QA4 and N3 kept | base | Low |

## Findings

**N2, Blocking, plan line 61.** Claim: the planned header repair re-runs a command onto the same
`--out` with no cited check and no proof the file is new, so it can silently replace cited evidence
with output from a later state of the tree (for example an earlier attempt's `extras-<k>.md`
re-checked by the saved-prompt recovery).
Evidence: `EVI/cli.py:272` (cited refusal only for `--from`), `EVI/cli.py:290`, `EVI/cli.py:237`,
`SIP/refs/evidence.md:23`, `SIP/refs/qa.md:383`, `SIP/refs/commit-step.md:150`.
Fix: re-run onto the same file only when the cited check of `refs/commit-step.md` finds nothing,
the git checks of the Repair rule prove this task created the file, and the tree is the one the
original run saw (so never for an earlier attempt's `extras` file); otherwise leave it, name it in
no `evidence=` or `notes@` token and report it; never rewrite a legacy-run file at commit time; add
these conditions to Task 2's acceptance check.

**N1, Medium, plan line 30.** Claim: the plan does not say the header rule is tried before the size
rule, so an oversized damaged retry file could get the size refusal and be moved or copied into a
valid-looking summary.
Evidence: `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:21`, `:144`, `:152`.
Fix: state that H1 is tried after the existing early allow and spool exits for deleted, spool,
unchanged-move and fixture-log files and before E1; add an oversized damaged `attempt-<k>.md` row
expecting H1; say that raw output which only quotes a header line is left and reported.

**N3, Medium, plan line 70.** Claim: Task 2 edits a bullet whose wording a test pins, but does not
run that test.
Evidence: `tests/skills/test_implement_commit_rules.py:732`, `SIP/refs/commit-step.md:150`.
Fix: add the test file to Task 2's passing tests.

**QA1, Medium, plan line 69.** Claim: no acceptance check fails if the repair omits "without
`--task-start` and `--attempt`", although a named re-run reuses the saved copy and leaves the file
broken.
Evidence: `EVI/cli.py:288`, `EVI/spool.py:235`.
Fix: have the static test require that phrase too.

**QA2, Medium, plan line 106.** Claim: "new token tests fail on the unchanged file" is weak,
because the no-dots case is already true today and can fail only on a missing cap constant.
Evidence: `EVI/secrets.py:85`, `EVI/secrets.py:107`.
Fix: exempt the no-dots case and require the others to fail by a leaked part or a wrong count.

**QA3, Medium, plan line 97.** Claim: no listed test covers the rule that another pattern's match
does not cover a login-token candidate.
Evidence: `EVI/secrets.py:45`, plan line 105.
Fix: add a small-window case with `sk-` plus 20 characters running into a login token.

**QA4, Note, plan line 60.** Claim: the git skill still describes the `bulky-evidence` refusal as
only oversized or spool files.
Evidence: `src/superclaude/skills/sc-git-protocol/SKILL.md:62`.
Fix: add "or a missing or wrong summary header", in the plugin copy too.

## Changes not made

- Variant 1's N1 and N2 wording is not copied: the base claims plus the debate corrections are narrower.
- N1 is not raised to Blocking: the plan's file-selection rule already forces the header check before
  the "not generated" exit, and the move route keeps the whole damaged file in the spool.
