# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Full evidence for each row is in `debate/invariant-probe-raw.md`.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | guard_conditions | The correction of the audit-test finding is enough if the new pull request skill line holds no `gh pr view` command | UNADDRESSED | MEDIUM | The audit pattern (`tests/skills/test_worker_contract.py` 3282-3285) matches any `gh pr` or `gh api` text, in prose too (3270-3271); the correction must ban both strings in any form, not one command |
| INV-002 | sufficiency_challenge | Forbidding the command text leaves the note workable at `--monitor 0` with `--pr <N>` | UNADDRESSED | MEDIUM | Plan line 144 requires reading the pull request's branch at every level; the only line that reads it is the head binding bullet (`SKILL.md` 350), skipped at level 0; the table-row option has no such gap |
| INV-003 | state_variables | A table row added for the new line stays valid | UNADDRESSED | MEDIUM | The key is the whole stripped line (3335, 3340-3342) and a second test fails on a key no longer present (5330-5335); the row must be written after the bullet's final text |
| INV-004 | guard_conditions | Other lines that the tasks edit or add could make an existing table key stale | ADDRESSED | LOW | Hits in the ten files of Tasks 5 to 9 sit only on lines no task changes; `WORKER-CONTRACT.md` and `RULES.md` are outside the audit roots (3274-3278) |
| INV-005 | interaction_effects | The correction of the release-branch finding has a place to go that breaks no limit | UNADDRESSED | MEDIUM | In the guide section it must fit in 2 words (498 of 500, plan lines 21, 65, 74) and would change "five other allowed names" (plan line 77); in the two skill notes only, the guide is no longer the single list |
| INV-006 | collection_boundaries | `.github/branch-roles.conf` exists wherever the note runs | UNADDRESSED | LOW | The skill is installed into other projects; its evidence bullet handles "when the roles file cannot be read" (`SKILL.md` 348); the correction states neither the empty case nor which copy |
| INV-007 | sufficiency_challenge | One Constraints sentence makes the two pull request statements appear | UNADDRESSED | MEDIUM | No gate between the Constraints and the pull request text checks the statements (`launch-prompt.md` submit steps 3 and 7); the fix restores the rule but nothing verifies delivery |
| INV-008 | sufficiency_challenge | The statement "nothing here creates an `auto/upstream/...` branch" is true | ADDRESSED | LOW | A search of src, scripts, .github, docs and Makefile returns no line; tests/ and the repository root were not searched |
| INV-009 | interaction_effects | Rewording the launch prompt paragraph is free of side effects | UNADDRESSED | LOW | The template is under the audit roots; a sentence naming the push as a git command gives an unclassified line; the whole-file digest must be taken after the final wording |
| INV-010 | count_divergence | The counts in the consensus agree with disk | ADDRESSED | LOW | All checked counts agree; one wording slip in the probe brief: the guide section is 499 words today and 498 after Task 2 |

## Summary

- **Total findings**: 10
- **ADDRESSED**: 3
- **UNADDRESSED**: 7
  - HIGH: 0
  - MEDIUM: 5 (INV-001, INV-002, INV-003, INV-005, INV-007)
  - LOW: 2 (INV-006, INV-009)

Convergence gate: 0 HIGH-severity UNADDRESSED items, so convergence is not blocked. The five MEDIUM items are warnings; they are carried as conditions on the corrections of the merged findings.
