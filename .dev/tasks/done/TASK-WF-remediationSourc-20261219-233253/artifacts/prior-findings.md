```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.81
citations_total: 26
citations_revalidated: 26
citations_dropped: 0
citations_inferred: 0   # no [INFERRED]-tagged report claims; the 8 Pass-2 inferred requirement rows are counted in citations_total
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (pre-execution): plan TASK-WF-remediationSourc-20261219-224742 against its source

## In plain words

Background: This review checked a five-task plan that moves the IronClaude workspace-write guard to its installed copy and registers the /sc:recommend reminder through the installer (issue 1552), against the source document it was built from. Two reviewers (sonnet and haiku classes) and a debate looked for defects before anyone runs the plan.
What each answer does: No answer needed from a person. The plan builder (`sc:workflow`) uses the two blocking findings to repair the plan once; if it is not repaired, an executor following the plan would run the full test suite before `make sync-dev` and would see a file-change check that prints nothing once the file is staged.
Risks: The review was by reading; nobody ran the commands. The debate did not converge (50% agreement against an 80% threshold) and one HIGH item (the regression-list order) was never answered by either reviewer card, so the grading of the first finding (F1) is a judgment.

## Summary

Verdict: FAIL (the plan needs a revision pass). The tasks themselves name real files, symbols and line numbers, and the tail-order pins of the hook list hold with the planned entry. Two blocking defects are in the verification text, not in the code the plan produces: F1 (final regression order) and F2 (Task 3's unstaged `git diff` criterion plus the missing staged-scope check). Three advisory findings follow (F3 uncarried risks, F4 Task 4's two-assertion criterion, F5 Task 5's scratch-copy check).

Coverage: parsed requirements 4 of 4 (coverage_pct 1.00); union with inferred rows 10 of 12 (coverage_pct_union 0.83); unmapped inferred rows INF-007 (the staged-scope check, source.md:28) and INF-008 (the out-of-scope list, source.md:32). `coverage_degraded: parsed-sparse` forced Tier 2 (inferred rows 8 exceed parsed rows 4).

## Findings

F1 (MAJOR, blocking, unpassable-check). Plan line 23 lists the final regression commands and attaches "needs `make sync-dev` first in this worktree" only to `make verify-sync`; `uv run pytest` comes first. source.md:28 says tests that read `.claude/` need `make sync-dev` first. This worktree's `.claude/` holds no generated copies, and `tests/audit/test_axis_column_populated.py:27` (read at line 52) names `.claude/agents/rf-qa-qualitative.md` and `tests/cli/test_verify_sync_hooks.py:44` (used at line 148) names `.claude/hooks/`, so the full suite fails for reasons unrelated to the change. If corrected, line 23 would put `make sync-dev` before the first test command.

F2 (MAJOR, blocking, unpassable-check). Plan line 67 requires `git diff --name-only` to list `.claude/settings.json`; once the file is staged that command prints nothing, so a correct result fails the criterion. The source's check, `git diff --cached --name-only` (source.md:28), is missing from plan line 23; copied verbatim it passes on an empty staged set and would false-fail if the untracked, not-gitignored `.dev/` run folders were ever staged. If corrected, the criterion would compare `git status --porcelain` against the four allowed files plus `.dev/`.

F3 (MAJOR, not blocking, missing-requirement). source.md:34-39 says to carry the Known risks into the plan; the Constraints (plan lines 17-23) carry none, including the rollback line (source.md:39) and the unobserved `$HOME` expansion and PreToolUse stdout assumptions (source.md:38). Plan line 66 runs the installed guard, so it exits 127, not 2, without `superclaude install`, and the installer skips an existing script without `--force` (install_hooks.py:293-295). Plan line 61 already states the reminder's dependency on the installer-written user settings, so that part is not missing. If corrected, the Constraints would add the three risks and the rollback line.

F4 (MAJOR, not blocking, unpassable-check). Plan line 82 expects one scratch run to fail on both the presence and the prefix assertion of the Task 4 test; the test's first assertion (plan line 78 describes the order) stops it at the first failure. If corrected, the criterion would name one assertion or two single-assertion mutations.

F5 (MINOR, not blocking, other). Plan line 95 removes the Task 1 entry in a scratch copy and expects the test to fail, but `_get_hooks_source` reads `hooks.json` relative to the imported package (install_hooks.py:551-555), so a copy that imports the original package misses the change; a `cp -r` copy of a worktree also shares its git index through the `.git` file. If corrected, the criterion would require running the check where `superclaude` resolves from the copy.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Only these four files may change (stop and ask before leaving them; assumption: fewer than 100 changed lines) | source.md:11 | Constraints (0.85) |
| INF-002 | line 10 guard command becomes `$HOME/.claude/hooks/reject-workspace-writes.sh` (matcher Write\|Edit, timeout 3 and the description stay); delete the whole Skill registration (lines 15-25) | source.md:12 | Task 3 (0.89) |
| INF-003 | add to PreToolUse the registration with matcher `Skill`, one command hook `~/.claude/hooks/sc-recommend-phase0.sh`, timeout 3, no `description` key | source.md:13 | Task 1 (1.00) |
| INF-004 | rewrite the comments at lines 54-65 and 69-78 | source.md:14 | Task 2 (1.00) |
| INF-005 | read `.claude/settings.json` from the repo root (`Path(__file__).resolve().parents[2]`) | source.md:16 | Task 4 (0.75) |
| INF-006 | install twice with the real hooks.json into a temporary settings file | source.md:17 | Task 5 (0.71) |
| INF-007 | `git diff --cached --name-only` shows only the four allowed files plus `.dev/tasks` | source.md:28 | none (0.30) |
| INF-008 | The plugin copy `plugins/superclaude/hooks/hooks.json` (already differs from the source; no script copy there) | source.md:32 | none (0.38) |

## Recommendations

R-1. Reorder plan line 23 so `make sync-dev` runs before `uv run pytest` and before `make verify-sync` (resolves F1).
R-2. Replace Task 3's criterion at plan line 67 and the missing staged-scope command with one check: `git status --porcelain` lists only the four allowed files plus `.dev/` paths (resolves F2).
R-3. Add the three Known risks and the rollback line to the plan's Constraints (resolves F3).
R-4. Reword Task 4's mutation criterion and Task 5's scratch-copy criterion (resolves F4 and F5).

## Grounding Gaps

- G-1: No reviewer ran any command or test; F1 rests on reading the two test files named above; the fault-finder checked the installed copy byte-for-byte (`cmp`) and `git check-ignore`.
- G-2: `$HOME` expansion in a project-settings hook command and delivery of PreToolUse stdout to the model are unobserved by anyone (source.md:38).
- G-3: The reviewer pinned to haiku self-reported an OpenAI GPT model (reviewer-2-calibration.md notes the mismatch); the executor class was not resolved, so anti-self-confirmation is weakened.
- G-4: The debate converged on 6 of 12 diff points (50%); the invariant gate was blocked by INV-006 (HIGH), which both reviewer cards missed and only the fault-finder raised.

## Audit

Reviewer cards: `.dev/reflect/pre-remediationSourc-20261219225528/reviewer-cards/reviewer-1-card.yaml`, `reviewer-2-card.yaml`; merged card `.dev/reflect/pre-remediationSourc-20261219225528/adversarial/merged-output.md`; merged verdict `.dev/reflect/pre-remediationSourc-20261219225528/adversarial/merged-verdict.yaml`; debate artifacts `.dev/reflect/pre-remediationSourc-20261219225528/adversarial/adversarial/`; calibrations (class opus, disjoint from reviewer classes): Tier 1 card 0.75, reviewer 1 card 0.88, reviewer 2 card 0.81.
