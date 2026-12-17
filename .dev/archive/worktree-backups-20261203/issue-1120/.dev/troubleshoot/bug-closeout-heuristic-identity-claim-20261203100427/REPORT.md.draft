# Troubleshoot Report

**Target**: Augment review finding (Medium) on pull request 1127: the `%at %s` identity check in `rebase_pairs` is described as exact ("never") but is a heuristic
**Type**: bug
**Tier reached**: 1
**Confidence**: 1.00 (calibrated, third independent pass; the first two passes gave 0.80 until the parent executed the card's own falsification test)
**Status**: success
**Escalation reason**: none
**Test is wrong**: false
**Behavior is documented**: false
**Doc context card**: .dev/troubleshoot/bug-closeout-heuristic-identity-claim-20261203100427/doc-context.md
**Duration**: about 700 seconds
**Date**: 2026-12-03T10:15:07Z

---

## Summary

The review finding is correct. The identity check compares only the author time (whole seconds) and the subject line, so it is a heuristic, and the statements that a squash "never" passes it (branch-landed.sh header and design line 282) are false as absolutes: a scratch run with the author second and subject made equal at every compared position let a squash that lost a file read `match=same`. The two-parent-merge half is exact. The smallest correct fix is to reword the two statements (and the plugin copy) to say what the check guarantees; no code change.

## Documentation Context

- **Relevant refs**: docs/designs/sc-closeout.md (design 4.4 step 4, line 282), .dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md (no limit on the wording), tests/skills/test_closeout_protocol.py and tests/commands/test_closeout_command.py (constraints)
- **Documented behavior**: the design says a squash and a two-parent merge never pass the identity check
- **Restrictions honored**: the script text may not contain the forbidden words or any dash character; the plugin copy stays byte-identical; the match= vocabulary and the merge_differs rule stay as they are
- **Restrictions overridden**: None
- **Card path**: .dev/troubleshoot/bug-closeout-heuristic-identity-claim-20261203100427/doc-context.md

## Diagnosability Context

**Verdict**: sufficient
**Complexity classification**: trivial
**Captured-bytes (failing run)**: n/a (static text claim, nothing is logged at runtime)

The observation is two sentences and an 11-line function, all readable from source. There is no runtime log to improve. The two audit branches of Wave 1.6 were not spawned; the orchestrator scored the 3-W's from source (see Grounding Gaps).

(Full card: /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/troubleshoot/bug-closeout-heuristic-identity-claim-20261203100427/diagnosability-context.md)

## Diagnosis

**Root cause**: the comparison `git diff-tree -s --format='%at %s'` of `${merge}~i` and `${head}~i` (branch-landed.sh lines 171-173) is documented as an exact identity, but it is a whole-second author time plus a subject line, which two unrelated commits can share.

**Cause class**: documentation or comment overclaim

**Detailed explanation**: `rebase_pairs` returns 0 when every compared pair prints the same non-empty line, and `same_sets` then compares file NAMES of the net change of the K commits. A two-parent merge prints no line (the empty test at line 173), so it always fails the first pair. A squash passes only if its author time and subject were made equal to the pull request's at every position; the scratch run in Evidence item 4 built exactly that and the script printed `match=same` for a squash that lost old.txt. In ordinary use a squash fails the first pair (Evidence item 5), so the risk is narrow, but the sentences "never passes" are wrong as stated.

## Evidence

1. `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:171` — `a=$(git diff-tree -s --no-renames --format='%at %s' "${merge}~${i}" </dev/null 2>/dev/null) || return 2`
2. `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:173` — `if [ -z "$a" ] || [ "$a" != "$b" ]; then`
3. `docs/designs/sc-closeout.md:282` — "A squash merge never passes (its author time or subject is its own) and a two-parent merge never passes (it prints no line)"
4. Command: `PYTHONPATH=. uv run pytest /tmp/ic1120/test_collision.py -k collision_of_author -s` (scratch test built on the real Scratch fixture, run 2026-12-03T10:11:21Z) → `.dev/troubleshoot/bug-closeout-heuristic-identity-claim-20261203100427/tier1-collision-run.log:1` shows `MERGED pr=70 ... match=same`
5. Command: `uv run pytest tests/skills/test_closeout_protocol.py -k "two_parent_merge_that_dropped or newest_pull_request_subject or squash_that_lost or rebase_that_adds_then_deletes"` → `.dev/troubleshoot/bug-closeout-heuristic-identity-claim-20261203100427/tier1-pytest-run.log:14` shows `4 passed`

## Proposed Fix

Reword two statements; leave the code, the `match=` vocabulary and the `merge_differs` rule unchanged.

**Files to change**:
- `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` — header lines 33-34: replace "...as the pull request's own commit at the same place; a squash or a two-parent merge never does." with wording that says the check is cheap and not proof (whole-second author time, a subject, two unrelated commits can share both), that a two-parent merge prints no line and never passes, that a squash fails the first pair unless its author time and subject were made equal to the pull request's, and that if every pair collides only the file names of the net change are compared, which can hide a lost file when another of those commits touches the same name. Plain words, no dash, none of the forbidden strings.
- `plugins/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` — the identical edit (byte-identical copy).
- `docs/designs/sc-closeout.md` — line 282: replace the sentence "A squash merge never passes ... stays `differs`." with the same statements (two-parent merge never passes; a squash fails the first pair unless both values were made equal; the check is a heuristic; the name-only comparison can hide a lost file; reproduced in a scratch repository).

**Test to verify**:
- `tests/skills/test_closeout_protocol.py` (all, including the forbidden-word, dash and never-in-a-script tests) and `tests/commands/test_closeout_command.py` (byte equality of the plugin copy) should still pass
- `make verify-sync` and `make lint` should pass

**Apply with**: applied by `sc:pr-submit` itself (the caller owns edit application); the Tier 3 plan route is declined by the caller.

## Alternative Fixes Considered

Tier 1 only: not applicable (no Tier 2). Rejected in the card: strengthen the code with a patch id or a tree comparison (a moved base changes trees; a patch id needs a pipeline and gives false `differs` after conflict-resolved rebases); add the author email or a distinct author second (still a heuristic); drop the identity check (would let squashes and merge commits into the retry).

## Risk + Rollback

- **Likelihood of regression**: low in a comment and a design sentence; the only risk is a forbidden string or a dash character failing the script text tests, or the plugin copy drifting from the source copy.
- **Test coverage of the changed code**: good (the text-scan tests and the byte-equality test cover exactly those constraints).
- **Rollback**: revert the commit.

## Follow-up tasks

- Real-world frequency of a collision, and whether a GitHub squash commit can ever match the pull request's author time and subject, were not examined. (Suggested type: `test`)

## Grounding Gaps

- The Wave 1.6 audit branches A and B were not spawned (static text claim, no runtime log); the orchestrator scored the 3-W's from source.
- Branch A found no release document that limits the wording; branch B and C verdicts for documents are `unknown` (no mtimes collected); PROVENANCE.md, refs/result.md, refs/settle.md and SKILL.md were found by count grep only.
- Codegraph index state `error` (the index run never finished); Grep and Read were used.
- The collision test lives in /tmp/ic1120/ (outside the repository) and asserts only that the result is `same` or `differs`; the proof is the captured output line.
- Real-world frequency of a collision and the behaviour of GitHub squash commits were not examined.

## Next Steps

- Apply the fix described above (the caller `sc:pr-submit` applies it), then run the checks listed under Test to verify.

## Audit

- **Hypothesis cards**: /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/troubleshoot/bug-closeout-heuristic-identity-claim-20261203100427/tier1-hypothesis.md
- **Adversarial artifacts** (Tier 2 only): Not invoked (Tier 1 stop)
- **Self-review** (Tier 2 only): not applicable
- **Audit log**: /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/troubleshoot/bug-closeout-heuristic-identity-claim-20261203100427/audit.log

## Pipeline Hardening Closure

Pipeline hardening not applicable: the finding concerns the wording of two statements, not a runtime, generated-artifact, shared-contract or review-input boundary (HC0 boundary scan: no CLI or subprocess delivery, no parser, no gate enum, no duplicated evaluator, no persisted state is changed).
