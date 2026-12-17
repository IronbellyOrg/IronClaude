# Summary: #1120 [BUG] closeout: file-set retry ignores the merge kind, and the reopen guard misses a same-second reopen (from 674)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1120
- Type: bug
- Complexity: medium (rubric: `refs/claim.md`; one closeout subsystem, three related defects and targeted regression coverage)
- Effort estimate: 10 hours
- spec-route: design — Medium bug with explicit acceptance criteria for four regression scenarios and preservation of the no-write refusal rule.

## What the issue asks for

Fix closeout's file-name comparison so its multi-commit retry does not treat squash or two-parent merges as rebase merges, and so a correctly rebased branch that adds then deletes a file is not rejected. Also prevent closeout from closing an issue again when a person reopened it in the same second as the marker note. Add failing regressions for both non-rebase merge kinds, the rebase add-then-delete case and equal-timestamp reopen before fixing the scripts; keep the existing rule that differing file sets escalate without writing. The per-finding reconciliation of issue 674, evidence caps and evidence-policy decisions are explicitly outside this issue.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` | `files_held`, `files_merged` and `same_sets` compare net branch changes with a union of per-commit changes; the retry checks commit count but not merge kind. |
| `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` | `reopen_guard` ignores events equal to the marker timestamp. Issue, work-report entry and Orca task settlement must retain their `merge_differs` no-write guards. |
| `tests/skills/test_closeout_protocol.py` | Scratch repositories and fake GitHub/Orca tools exercise real scripts without live services. Existing happy-path merge and later-reopen tests provide fixtures; PR 1046's 32 refusal cases protect unmerged-PR behavior, not these bugs. |
| `src/superclaude/skills/sc-closeout-protocol/refs/settle.md` | Settlement contract reference if a fix changes documented behavior; preserve the existing refusal rules. |
| `docs/designs/sc-closeout.md` | Design reference for comparison and settlement behavior; consult for consistency rather than reopening the excluded evidence-policy work. |
| Component sync and validation | The issue requires editing canonical source, syncing development copies, verifying sync and lint, and running the closeout test module. Never stage the generated `.claude/` mirrors. |
| Issue #674 and PRs #683, #1018, #1029, #1046 | Closed parent and merged implementation/hardening history. The parent comments substantiate the retry and reopen defects; none removes the current work. |

The estimate allows approximately 4 hours for regression fixtures and negative witnesses, 4 hours for merge-comparison and timestamp fixes, and 2 hours for focused testing and required validation. This is an estimate, not measured work. The smallest complete scope is the two scripts and their regression tests, with contract text updated only if necessary.

## Analysis

None: the accuracy check found the issue current, so no analysis ran. Verification was against `origin/integration` at `806810a3a91b02f13f5289da0cb729291c49a641`, not the older local settlement/test copies. See [accuracy-check.md](accuracy-check.md) for per-claim evidence. No existing files were found under `.dev/issues/1120/analysis/`.

Codegraph and Augment tools were unavailable; Read, Grep and Git object reads were used instead. Tests and live closeout execution were not run; runtime reproduction and current pass status are not known yet.
