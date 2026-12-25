review: final, outside the 4-review cap

# Final review: TASK-WF-issueSummary-20261225-050709

## In plain words

Background: this is the plan for moving `.dev` (the folder of plans and records) into its own repository, checked after the repair pass for lesser findings.
What each answer does: No answer needed. The coordinator acts on the verdict, which is FAIL with one blocking finding.
Risks: as written, the move would leave some tracked files out of the new `.dev` repository, and the new safety comparison would let that pass.

## What I covered

- Every changed hunk in `/tmp/r1442/rev2.diff`, read against the whole candidate, `source.md` and `artifacts/revision-log.md`.
- Repository code and files the changed hunks rely on:
  - the plan gate (`remediate.py` 1785-1929 and 2211-2264);
  - the worktree cleanup rules for Decide results and for removal (`scripts/worktree_cleanup.py` 2370-2436 and 2568-2611);
  - the issue launcher (`orca_worktree.py` 438-530);
  - `.gitignore`.
- For F1, I searched this worktree's git index (the list of tracked files) for sample paths under `.dev/`.
- I ran no commands and did not count how many tracked files are affected.

## Findings

### F1 (blocking, data loss), origin=changed: tracked files are dropped by the move and the new check accepts it

- Line 190 (Task 10, the check for the new repository) now says the new repository keeps every ignore rule of this repository's `.gitignore` that applies under `.dev/`.
- Line 274 (Task 15, the move) now halts only on a difference "that no recorded conversion or ignore rule explains". It then stops tracking `.dev/` here.
- Several of those rules apply at any depth: `build/` (`.gitignore:7`), `lib/` (`:13`), `*.log` (`:86`, re-included only under `.dev/tasks/` and for some release fixtures) and `*.zip` (`:150`).
- Files matching them are tracked today. I found these in the git index:
  - `.dev/cleanup/build/dependency-map.md`
  - `.dev/eval-workspaces/tasklist-review-panel/20261113-collab/r3-axis-flip-challenge/lib/common.sh`
  - `.dev/issues/409/orca-observer-design-package.zip`
  - `.dev/issues/392/full-suite.log`
  - `.dev/issues/392/e2e/live-run.log`
  - `.dev/issues/1385/artifacts/t1-tests.log`
- An ordinary `git add` in the new repository skips all of them. The comparison counts each one as explained by an ignore rule, so the executor does not halt.
- The move then removes them from this repository's tracked files. They are in neither current tree and survive only in this repository's old history.
- Affected action: Task 15's content push, its comparison, and the acceptance check at line 280. The goal is to move `.dev` (REQ-1442013), not to thin it.
- Fix direction: every tracked `.dev` file is force-added to the new repository. The comparison halts on any tracked path that is missing or changed, apart from recorded conversions and recorded branch copies. Ignore rules excuse nothing that is tracked today.

### F2 (Medium), origin=changed: the halt rule does not allow differences the plan itself creates

- Line 272 allows an open branch's `.dev` changes to be copied into the new content.
- Line 274 excuses only conversions and ignore rules. A copied branch change therefore halts the move, although the plan permits it.
- The added ignore rules and workflow files from Task 10 are also not named as expected differences.
- The result is a needless stop with no data loss.

### F3 (Medium), origin=changed: the owner is not told the installed rule must also work for a plain folder

- Line 253 recommends wording that applies only to a submodule ("records are staged inside the `.dev` repository").
- Line 255 requires the installed wording, including `src/superclaude/core/CLAUDE.md`, to stay true where `.dev` is a plain folder.
- Line 260 also requires that file to carry the owner's chosen wording.
- If the owner accepts the wording exactly as recommended, both cannot clearly hold. The question should say that the installed copy is conditional ("where `.dev` is a submodule").

## Changed hunks with no finding

- Task 3 (finish date from git, archive folder), Task 7 (extra worktree removal case) and Task 8 (which branch counts for Decide results) are consistent with the plan and source.
- Task 9: the compare base, the committed-copy read and their new acceptance checks agree with how the gate collects paths today.
- Task 12: the removed pass condition could not fail, because the scratch clone is always kept as "not our repo". Removal is still proven by Task 8's tests and repeated on the real repository in Task 15.
- Task 13: the cited launcher lines say what the plan claims.
- Task 15: the move-aside and put-back step neither deletes nor overwrites.
- No changed hunk lets a task create a repository, add a submodule, rewrite history or change tracked `.dev` content without the owner's go.
- The four choices you asked me to check do not contradict `source.md`.

## Follow-up candidates

F2 and F3.

verdict: FAIL

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "data-loss", "anchor": "halt on any difference that no recorded conversion or ignore rule explains (R2:M10)", "anchor2": "the ignore rules keep every rule of this repository's `.gitignore` that applies under `.dev/`, rewritten for the new root", "refs": ["REQ-1442013", "Task 10", "Task 15"], "claim": "Tracked .dev files that match the copied ignore rules are left out of the new repository, the comparison counts them as explained, and the move removes them from this repository's tracked files."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "each one is merged before the move, or its `.dev` changes are copied into the `.dev` repository content and recorded", "anchor2": "halt on any difference that no recorded conversion or ignore rule explains", "refs": ["Task 15"], "claim": "A permitted copy of branch changes, and the added template files, are differences the halt rule does not excuse, so the move stops needlessly."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "The wording installed for other projects (`src/superclaude/`, `plugins/superclaude/`) stays true where `.dev` is still a plain folder (R2:M14).", "refs": ["REQ-1442017", "Task 14"], "claim": "The staging rule question does not say the installed wording must be conditional, so accepting the recommended submodule-only wording conflicts with the plain-folder requirement."}
```
