# Hypothesis: The `%at %s` pair in `rebase_pairs` is a cheap heuristic, but the header comment and design line 282 describe it as exact. Only the wording needs fixing, not the code.

(Returned by troubleshoot-analyst, lens root-cause-analyst; persisted by the parent on receipt.)

**Agent**: root-cause-analyst
**Tier**: 1
**Timestamp**: 2026-12-03T10:08:04Z (replaced by the parent: the analyst wrote a time from memory, which is later than the real receipt time)
**Cause class**: Documentation or comment overclaim (text says "never", code gives a probabilistic check)
**Claim class**: `doc_contract`
**Evidence class**: `runtime_repro` (parent added E8 after the first calibration asked for an executed observation; the analyst's own class was `source_static`)
**Verdict direction**: `AFFIRM`
**Consistency with docs**: conflicts. The design (`docs/designs/sc-closeout.md:282`) and the header say a squash "never" passes. The code compares only whole-second author time plus the subject line, so that is not guaranteed. Only the two-parent-merge half is exact, and the docs and code agree on it.
(No `runs-in` line: SAME-ENV is yes.)

## Claim

`rebase_pairs` (`branch-landed.sh:168-178`) accepts a pair of commits when `git diff-tree -s --format='%at %s'` prints the same non-empty line for both. `%at` is the author time in whole seconds and `%s` is the subject only, so two unrelated commits can share both values. The header comment (lines 33-34) and design line 282 say a squash "never" passes, which is false as an absolute. The root cause is wording that describes a heuristic as an exact identity. The smallest correct fix is to reword those two places and leave the code, the `match=` vocabulary and the `merge_differs` rule unchanged.

## Evidence

| # | Kind | Source | Content |
|---|------|--------|---------|
| E1 | `source_citation` | `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:171-173` | `a=$(git diff-tree -s --no-renames --format='%at %s' "${merge}~${i}" ...)`, the same for `b` with `${head}~${i}`, then `if [ -z "$a" ] || [ "$a" != "$b" ]; then return 1`. The identity is the string `<author-seconds> <subject>`. |
| E2 | `source_citation` | `branch-landed.sh:33-34` | "...but only after each of them reads the same (author time and subject) as the pull request's own commit at the same place; a squash or a two-parent merge never does." This is the overclaim. |
| E3 | `source_citation` | `docs/designs/sc-closeout.md:282` | "A squash merge never passes (its author time or subject is its own) and a two-parent merge never passes (it prints no line), so for them `match` stays `differs`." This is the same overclaim. |
| E4 | `source_citation` | `branch-landed.sh:164-166` and `:205-207` | Both say "reads the same ... (author time and subject)" and make no "never" claim. The design lines 284 and 296 only say "identity check" and "after the identity check" and make no "never" claim. |
| E5 | `source_citation` | Grep over the repo outside `.dev/`, then a context check | The only other hits for `never passes` (`sc-issue-command.md:513`, `cycle.py:731`, `sc-reflect-protocol/SKILL.md:1873`) are unrelated sentences. The `never passes` text for this check lives in 3 files: the src script, the plugin copy (line 34) and the design. |
| E6 | `source_citation` | `branch-landed.sh:173` | The two-parent half is exact. A merge commit prints no line under `diff-tree -s --format`, so `[ -z "$a" ]` returns 1. |
| E7 | `source_citation` | Grep of `tests/skills/test_closeout_protocol.py` and `tests/commands/test_closeout_command.py` for the claim phrases | No test pins the comment or design wording. The only constraints are the forbidden-string list, no em or en dash, and src/plugin byte equality. |

| E8 | `runtime_repro` (parent-run, captured) | `.dev/troubleshoot/bug-closeout-heuristic-identity-claim-20261203100427/tier1-pytest-run.log:9-14`, run 2026-12-03T10:09:28Z, command `uv run pytest tests/skills/test_closeout_protocol.py -k "two_parent_merge_that_dropped or newest_pull_request_subject or squash_that_lost or rebase_that_adds_then_deletes"` (rc=0) | 4 passed. `test_truth_two_parent_merge_that_dropped_a_file_is_differs` and `test_truth_squash_that_lost_a_file_is_differs` exercise `rebase_pairs` against a real scratch repository and end in `match=differs`: a two-parent merge fails the first pair and a squash does not pass (the executed form of E2 and E3 for the practical cases). `test_truth_squash_with_the_newest_pull_request_subject_still_differs` shows a squash with the same subject is still told apart by author time. `test_truth_rebase_that_adds_then_deletes_a_file_is_same` shows a real rebase passes. No test builds a same-second, same-subject collision at every pair, so the "never" for a squash stays unproven as an absolute. |

| E9 | `runtime_repro` (parent-run, captured; the card's own falsification standard, executed) | `.dev/troubleshoot/bug-closeout-heuristic-identity-claim-20261203100427/tier1-collision-run.log:1-5`, run 2026-12-03T10:11:21Z, scratch test `/tmp/ic1120/test_collision.py` (outside the repository, imports the real Scratch fixture and runs the real `branch-landed.sh`) | Builds a two-commit pull request (old.txt, then keep.txt), a base commit that changes old.txt, and a squash that drops old.txt, with the same author second (2001-02-03T04:05:06Z) on every commit and the subjects `pr 70 commit 0` (base commit) and `pr 70 commit 1` (squash). Observed output line: `MERGED pr=70 ... match=same`. So the check passed a squash that lost a file: the identity is a heuristic, a false `same` is reachable once the author second and subject collide at every compared pair, and the statement "a squash ... never does" is false as an absolute. In ordinary use a squash is authored at merge time with its own subject, so it fails the first pair (E8). |

Producer citation: skipped. `producers.md` has no surviving rows (`producer-count=0`, a static text claim).

## Proposed Fix

A code change is not warranted. A collision needs all of these: every one of the K newest base commits matches its pull request commit on author second and subject, position by position from the newest commit up; only then does `same_sets(K)` run, and it compares file NAMES only. The K=1 path already accepts `match=same` on a name-only comparison, so a collision never lowers the bar below what the script already trusts.

A stronger identity would cost more than it buys: a tree comparison would break real rebases (a moved base changes trees); a patch id needs `diff-tree -p` piped into `git patch-id`, adds a pipeline and new failure modes and gives false `differs` after conflict-resolved rebases; author email or a distinct author second is still a heuristic. The failure direction is safe: `differs` and `unchecked` hold the writes, only a false `same` could release them.

Files to change (the plugin copy must receive byte-identical text):
- `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh`, header lines 29-34
- `plugins/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh`, the identical edit
- `docs/designs/sc-closeout.md`, line 282

(1) Header wording (keep the original sentence start; plain words, no dash characters, none of the forbidden strings): say that the retry runs only after each of the K commits has the same author time (whole seconds) and the same subject as the pull request's own commit at the same place; that this is a cheap check and not proof that the commits are the same (two unrelated commits can share both values, and the file names compared afterward are the only other guard); that a two-parent merge prints no line, so it never passes; and that a squash merge has its own author time and subject, so it does not pass in practice.

(2) Design line 282: replace only the sentence "A squash merge never passes ... stays `differs`." with: "A two-parent merge never passes (it prints no line), so for it `match` stays `differs`. A squash merge does not pass in practice (its author time and subject are its own), so for it `match` also stays `differs`. The identity check is a heuristic, not a unique identity: `%at` has whole-second precision and two unrelated commits can share both values. A false pass needs every one of the `K` pairs to collide, and it only lets the file-name comparison run on those `K` commits; that comparison stays names only, as in the `K` = 1 case."

(3) The comment above `rebase_pairs` (lines 164-166) and design lines 284 and 296 make no "never" claim: no edit needed.

Tests: existing forbidden-string, dash and never-in-a-script tests (test_closeout_protocol.py near 828-836, 941-947, 3969-3993) and the src/plugin byte-equality test (test_closeout_command.py 135-152) must still pass. New tests: none (wording only; no test pins that wording, E7).

## Confidence

Self-reported confidence: 0.9 (evidence grounding 1.0; runtime check 1.0; symptom coverage 1.0; reproducibility fit 0.5; fix directness 1.0; domain coherence 1.0).

## Risks

- A comment edit that contains any forbidden string, a dash character or a `/home/` path fails the script text tests. The plugin copy must stay byte-identical or the command test fails.
- Reflowing the header shifts line numbers; other docs citing `branch-landed.sh:<line>` for later lines could go stale (not checked).
- The real residual risk stays after the fix and is small: a collision needs the same author second and the same subject on every compared pair, then equal file-name sets; a dropped version could still be accepted if the names agree (the same weakness `match=same` has at K=1).

## If I'm wrong, it's probably because...

The owner wants the heuristic strengthened rather than described honestly (for example a patch-id check or an added author email). This card rejects that on cost and on the failure direction.

## Falsification standard

A scratch-repository run of `branch-landed.sh` against a fake `gh` that builds a squash merge whose commit has the same `%at` and `%s` as the pull request's last commit, with a matching pair at every earlier position. If `rebase_pairs` returns 1 despite equal pairs, or the squash cannot be made to pass, the "heuristic" claim is wrong. EXECUTED by the parent (E9): the squash passed and the line read `match=same`, so the claim survived its falsification test. A passing test that pins the "never" wording would also contradict it (E7 shows none exists).

## Evidence classification

- **Claim class**: `doc_contract`. **Evidence class**: `runtime_repro`. **Runtime check performed?**: yes, by the parent (E8: four existing tests that execute rebase_pairs on real scratch repositories, output captured at tier1-pytest-run.log, 4 passed). The analyst itself had no shell and ran nothing. **If REFUTE**: not applicable (verdict AFFIRM).

## Alternatives considered

- Strengthen the code with a patch id or tree compare: rejected (cost, false `differs`).
- Require a distinct author second or add `%ae`: rejected (still not an exact identity).
- Drop the identity check and trust `ncommits` alone: rejected (lets squashes and merges into the retry).

## Grounding gaps

- The collision was executed by the parent (E9, tier1-collision-run.log): with the same author second and subject at both compared positions a squash that lost a file read `match=same`. What stays unexecuted is any real-world frequency of such a collision.
- Whether GitHub's squash commit always has a different author time or subject was not checked, hence "in practice" for squash and "never" kept only for the two-parent merge.
- PROVENANCE.md, refs/result.md and refs/settle.md were not read; other docs citing `branch-landed.sh:<line>` were not checked.
- Diagnosability verdict: sufficient (orchestrator synthesis; the audit branches were not spawned).
