# Round 1: advocate 1 (variant 1, analyzer card)

## Position summary

Variant 1 finds more of the real defects, and most of them are verified against the code. Variant 2 adds one safety finding that I missed and should be merged in: QA-01, the staged version is lost. QA-03 is also right. QA-04, QA-05 and QA-06 are true facts but are graded too high. Of my own findings, I now grade D6 lower and D11 higher.

## Steelman

- **QA-01**: `git diff --binary HEAD` records only the difference between HEAD and the working files. Suppose a file has a staged version A and the working file holds B. The patch saves only B. Task 8 then runs `git restore --staged --worktree`, which throws A away (plan line 140). **Right.** I missed it. It is a separate loss path from my D2, so it is Blocking (safety).
- **QA-02**: if a process's working folder cannot be read, its command line does not prove the process is outside the worktree. **Right in substance.** The code fails closed today (worktree_cleanup.py:1187-1189, docstring :14-15). The spec asks to ignore entries "outside" but never says how to tell (source.md:11). So choosing the test is a decision for the owner, and Blocking (decision) is defensible.
- **QA-03**: Task 6 accepts symlinks, but the unchanged `first_secret` calls `file_has_secret`, which opens the path and so follows the link (:1971-1975, :1962). `_sha256` does the same (:1952, :2312). The scan therefore reads the link's target. A dangling link fails the save, and a link to a FIFO can hang it. **Right.** I would grade it Medium rather than safety, because only the link text is stored and nothing leaks.
- **QA-04**: the spec's cheatsheet names the run-evidence change (source.md:23), and Task 10 only writes the replacement text (plan :171, :176). **True, but overgraded.** source.md:23 is a "why it matters" table row, while the request itself (source.md:11) does not list this change. Deferring it is an owner decision of Medium weight, not a missing deliverable.
- **QA-05**: source.md:20 lists `test_pipeline.py` as a place for new cases, and no task adds any (plan :79, :142). **True, overgraded.** It is a location hint. Task 8 already adds full-run tests in `test_verbs.py`. This is a Note.
- **QA-06**: the Constraint says no command may contain `rm` (plan :22), yet the code runs `orca worktree rm` (:2606). **Wrong as a Blocking item.** The repo's existing test reads "rm" as the program name only (tests/worktree_cleanup/test_safety.py:84). It accepts `orca worktree rm` with exactly five arguments (:91, :123). The plan's check will follow that convention. At most a wording Note.

## Strengths

- **D1**: `archive_worktree` returns "nothing to save" before any save when there are no `.dev` files (:2304-2305). `remove_worktree` saves only `if _has_dev_files` (:2495). So a worktree whose only changes are tracked edits or local-only commits never gets a patch or a bundle. The Task 8 fixture hides this because it includes a `.superclaude` note (plan :146). Variant 2 has nothing on it.
- **D2**: `Runner._execute` decodes stdout as UTF-8 with "replace" (:584). Only the env var `GIT_EXTERNAL_DIFF` is removed (:562), so a `diff.external` setting in git config and textconv filters still run. The restore guard compares against the same lossy command (plan :140), so the digests match and the edits are discarded.
- **D3/D4**: the bundle and `.git-embedded` are pushed (:2198-2214) without a secret scan. `first_secret` reads only plain files (:1971-1976). The archive verb blocks only rules below 6 (:3140), so nested folders reach the `.git-embedded` save through `archive --as` even though rule 6 blocks retire (:1767). D4 is therefore reachable.
- **D7**: the `rev-list` shape allows only `--count` (:238), and any other option is refused (:189-190).
- **D8**: `RuleInputs` is pure and has no field for pull request N (:1594-1611).
- **D9**: `folder_name` needs a pull request (:2100-2113), and `_one_worktree` catches only OSError and RefusedCommand (:3154).
- **D10**: rule 1 always keeps a detached HEAD (:1673-1674).
- **D12**: for a rename, only the new path is kept (:963-965).

## Weaknesses of the other card

- All six findings are graded Blocking, and three of them are cheatsheet or wording points.
- It misses D1, D2, D3 and D4, the actual paths to data loss or a leak.
- QA-06 contradicts the repo's own test convention.
- The self-reported confidence of 0.94 does not match those misses.

## Concessions

- I missed QA-01; it should be merged as a Blocking finding.
- D6: the fact is right. `parse_args` runs first (:3185), and there is no `ArgumentParser.error` override; `EXIT_USAGE` is used only after parsing (:97, :3057). But the gap is a small fix the first test exposes. I lower it to Medium.
- D11: I raise it to Blocking (decision), agreeing with QA-02.
- D5: what the issue body says about symlinks and nested folders is unknown to me, so the drift claim is weak.
- D13 stays a Note.

## Point table

| Point | Winner | Conf. | Evidence |
|---|---|---|---|
| C-001 | both; variant 2's grade | 60 | :1187-1189 fail closed; source.md:11 gives no test for "outside" |
| C-002 | both | 85 | QA-01 index loss; D2 decode at :584 and only the env var dropped at :562 |
| C-003 | both | 75 | D3/D4 push unscanned (:2198-2214); QA-03 the scan follows links (:1962) |
| C-004 | variant 1 | 85 | early return :2304-2305; guard :2495 |
| C-005 | variant 1 (grade Medium) | 75 | :3185 parses before anything else; no error override |
| C-006 | variant 1 | 80 | :238, :189-190; RuleInputs :1594-1611 |
| C-007 | variant 2 (grade Medium) | 60 | source.md:23 vs plan :176 |
| C-008 | variant 2 (grade Note) | 55 | source.md:20; no task adds pipeline cases |
| C-009 | neither | 70 | test_safety.py:84 checks the program name; :123 accepts orca worktree rm |
| C-010 | variant 1 | 70 | :2100-2113, :1673-1674, :963-965, :1684-1687 |
| X-001 | variant 2 | 55 | the spec asks for the behaviour; the proxy test needs an owner choice |
| X-002 | variant 1 | 60 | source.md has no symlink or nested-folder text; QA-03 is still valid inside the plan |
| X-003 | variant 2 on existence, variant 1 on grade | 60 | source.md:23 is a cheatsheet row; plan :171 defers the change |

## A-002

QUALIFY. The patch bytes decide only what the patch covers. They do not cover a staged version (QA-01), and they are lossy if they are captured as decoded text (D2). Local-only commits depend on the bundle, not on the patch. The restore guard in Task 8 should require three things: a raw-byte patch of both the index and the working files, a pushed and verified copy, and a passing `git apply --check` of the saved patch. Matching digests alone are not enough.
