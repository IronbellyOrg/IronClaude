---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-foldDiffgate2-20261202-000932
version: "1"
priority: Medium
created_date: 2026-12-01
---

# Fold the Diffgate variant into the /sc:spec-panel Review Loop and record the retired variants

Source: ./source.md
Goal: Review Loop bullets 5 and 6 of `src/superclaude/commands/spec-panel.md` and `plugins/superclaude/commands/spec-panel.md` state three contracts that today's text states only partly (a disclosed count of held-back critical or major findings, a fix map that names the changed hunk per finding, and a re-review surface limited to changed hunks plus prior blockers); a static test pins them and proves that nothing else in the two commands moved, including the unattended section; the Ledger, Ponytail and Armb retirements are written down; every check can fail.

## Constraints

- Files that may change: the two command files above, one new test file `tests/skills/test_spec_panel_diffgate_fold.py`, and expectation lines in existing tests only where one fails because of the new wording (the wording below keeps every phrase those tests pin, so no such edit is expected). The files of this package (its `artifacts/` folder and progress ledger) change as well.
- Edit only Review Loop bullets 5 and 6 in each command copy. Bullets 1 to 4 and 7, the `## Review-loop prompts (hard gate)` section and the `## Unattended mode` section stay byte-identical. No new section, flag, ledger or helper program. Nothing from the Diffgate archive is copied.
- The plugin copy is already out of step with the source copy (it has no `## Unattended mode` section and `--unattended` appears on 1 line there against 4 in the source copy). Record that difference in the test; do not bring the rest of the plugin copy in step.
- `src/superclaude/rules/prompts/document_review_loop_prompts.md` and its `fixmap-v1` block are not edited.
- Five cases exist only for the archived Diffgate program and are not written, in the plan and in the test docstring: stale baseline, duplicated finding id, out-of-order review, edit spanning a section boundary, incorrect fix mapping. A prose fold has nothing to run them against.
- The tests are static text checks of both command copies. They do not claim that a model obeys the prose.
- Never stage anything under `.claude/` (the output of `make sync-dev`). The pull request goes to `IronbellyOrg/IronClaude`, base `integration`. Pull request 1035 is merged and is not touched.
- The base commit is named only as the output of `git merge-base HEAD origin/integration` (today `ca3435a9b`), never by the moving ref alone. Every shell call starts a fresh shell, so no variable survives from one call to the next: each block that needs the base locates the package with `PKG=$(ls -d .dev/tasks/*/TASK-WF-foldDiffgate2-20261202-000932 | head -n 1)`, reads `MB=$(cat "$PKG/artifacts/base-sha.txt")` and stops unless `: "${MB:?}"` and `git cat-file -e "$MB^{commit}"` both succeed.
- Never use the git stash or `git worktree add`. A temporary directory is made with `T=$(mktemp -d)` and removed only with `rm -rf -- "${T:?}"`, and only after the thing it protects has been verified.
- A check that fails also on the base commit is reported as pre-existing, not marked invalid. A failure only on this branch is fixed inside the allowed files or written to `.dev/issues/877/blocker.md`.

## Phase 1: The command prose carries the three contracts

## Task 1: Tighten Review Loop bullets 5 and 6 in the source command

Covers R-001, R-002, R-003, R-004 and the source-copy side of R-005.

First write the base commit: run `git merge-base HEAD origin/integration` and save its output as `./artifacts/base-sha.txt` (one line). Then edit `src/superclaude/commands/spec-panel.md` (bullet 5 is line 262, bullet 6 is line 263 at the base; each stays one single line). Read the archive bullets in `.dev/experiments/346-validation/phase5/final-bundle/builds/diffgate/source/spec-panel-diffgate.md` at lines 260, 261 and 271 for intent only; copy none of their program-specific text.

Bullet 5, change A (changed-surface review, R-004). Replace this fragment:

- `then findings on lines changed against the baseline, ignoring whitespace-only changes, each with `origin=changed|unchanged`; an `origin=unchanged` finding is a minor note unless it quotes the changed line that depends on it;`

with:

- `then findings on the review surface, which is the hunks changed against the baseline (ignoring whitespace-only changes) plus the prior blocking findings, each with `origin=changed|unchanged`; the rest of the specification is read-only context that cannot widen that surface, so an unchanged line is reviewed only when a changed hunk breaks it, and an `origin=unchanged` finding is a minor note unless it quotes the changed line that depends on it; a finding outside the surface is never blocking;`

Bullet 5, change B (held-count disclosure, R-002). Replace this fragment:

- `with the coverage line `scoped PASS: changed lines + prior blockers`, and whole-document assurance`

with:

- `with the coverage line `scoped PASS: changed lines + prior blockers`, extended by `; <N> critical or major finding(s) deferred, demoted or withdrawn` where <N> counts the critical or major findings deferred, demoted or withdrawn in this review (zero is written as 0), and whole-document assurance`

Bullet 6 (fix map per hunk, R-003). Replace the final fragment `and reports the byte size before and after, with the bytes added and deleted per finding id.` with:

- `and reports the byte size before and after, with the bytes added and deleted per finding id; the reviser also ends its output with a fix map that names, for each blocking finding id it applied, the changed hunk it edited (inside the one-sentence reason of that id's line in the `fixmap-v1` block), and `declined <id>` with a reason for each it did not apply (the `rejected` line of that block), so a re-review can see which changed hunk answers which finding.`

Keep unchanged every phrase the existing tests pin: `each keeps its id from the prior report`, `deferred or withdrew`, `cannot match to a prior id with certainty, counts as open`, `` `resolved|open|regressed` ``, `` `scoped PASS: changed lines + prior blockers` `` (with both backticks), `whole-document assurance needs a separate, labelled first review`, `never start a fourth review`, `listing only blocking finding ids`, `prefers deleting or narrowing to adding`, `byte size before and after`, `bytes added and deleted per finding id`. The words parser, script, state machine, transcript and asynchronous must not appear anywhere in the section, and bullet 6 must hold no `<number> bytes` or `<number> words` budget.

Acceptance criteria:
- `./artifacts/base-sha.txt` holds one 40-character commit id that `git cat-file -e` accepts and that is an ancestor of `HEAD`.
- In `src/superclaude/commands/spec-panel.md` the line starting `5. **Re-review output**` contains both new fragments and the line starting `6. **Reviser contract**` contains the fix map sentence. With `MB` read and guarded as the Constraints say, `git diff --numstat "$MB" -- src/superclaude/commands/spec-panel.md` prints `2`, `2` and the path (two lines added, two deleted), and `git diff -U0 "$MB" -- src/superclaude/commands/spec-panel.md | grep '^@@'` prints exactly one header, `@@ -262,2 +262,2 @@` (the two bullets are adjacent lines, so git reports them as one hunk).
- Bullets 1 to 4 and 7, the hard-gate section and the `## Unattended mode` section are unchanged against the base (the single-hunk check above: any change outside lines 262 and 263 adds a second hunk header), and `grep -c -- '--unattended' src/superclaude/commands/spec-panel.md` still prints 4.
- `uv run pytest tests/skills/test_spec_panel_review_loop.py tests/skills/test_review_loop_extension.py tests/skills/test_review_severity_mapping.py tests/skills/test_review_severity_rule.py -q` passes for the source-copy cases with no edit to those test files.

## Task 2: Apply the same two-bullet edit to the plugin command

Depends on: Task 1

Covers R-006 and the plugin-copy side of R-005.

Edit `plugins/superclaude/commands/spec-panel.md` (bullets 5 and 6 are lines 260 and 261 at the base; their text is identical to the source copy's before Task 1). Apply the same three replacements as Task 1, character for character, so both copies' bullets 5 and 6 are identical. Do not copy the rest of the source file and do not add an `## Unattended mode` section.

Acceptance criteria:
- Bullets 5 and 6 of the plugin copy are byte-identical to the same bullets of the source copy: `diff <(sed -n '/^5\. \*\*Re-review output/p;/^6\. \*\*Reviser contract/p' src/superclaude/commands/spec-panel.md) <(sed -n '/^5\. \*\*Re-review output/p;/^6\. \*\*Reviser contract/p' plugins/superclaude/commands/spec-panel.md)` prints nothing.
- With `MB` read and guarded, `git diff --numstat "$MB" -- plugins/superclaude/commands/spec-panel.md` prints `2`, `2` and the path, and its `-U0` diff has the single header `@@ -260,2 +260,2 @@`; `grep -c -- '--unattended' plugins/superclaude/commands/spec-panel.md` still prints 1 and the file still has no `## Unattended mode` heading.
- `uv run pytest tests/skills/test_spec_panel_review_loop.py tests/skills/test_review_loop_extension.py tests/skills/test_review_severity_mapping.py -q` passes for both copies.

## Phase 2: Static tests pin the fold

## Task 3: Add the fold test file and prove its checks can fail

Depends on: Task 2

Covers R-008, the survival side of R-005 and the test-file part of R-007.

Create `tests/skills/test_spec_panel_diffgate_fold.py`, parametrized over both command copies the way `tests/skills/test_review_loop_extension.py` does (same `_flat` and `_bullet` helpers, written locally; import nothing from another test module). Its module docstring says these are static text checks and names all five not-written cases of the Constraints with the reason (they exist only for the archived program). Cases, each one test function parametrized over the two copies (the changed-surface case is one function, not one function per phrase):

- Held-count disclosure: bullet 5 holds `` `scoped PASS: changed lines + prior blockers` ``, then `; <N> critical or major finding(s) deferred, demoted or withdrawn`, and `zero is written as 0`.
- Fix map per hunk: bullet 6 holds `fix map`, `the changed hunk it edited`, `declined <id>` and `which changed hunk answers which finding`.
- Changed-surface review: bullet 5 holds `the hunks changed against the baseline`, `plus the prior blocking findings`, `read-only context that cannot widen that surface`, `an unchanged line is reviewed only when a changed hunk breaks it`, `quotes the changed line that depends on it`, `a finding outside the surface is never blocking` and `an empty diff leaves every prior blocking finding open`.
- Fold survival, with pins computed once while writing the test: apply the very helper the test uses on the live files to the base text from `git show "$MB:<path>"` (with `MB` read and guarded). Pin the sha256 of the text of bullets 1, 2, 3, 4 and 7 (identical in both copies: one constant each, checked against both); the sha256 of the hard-gate section of each copy (the heading line through the line before the next `## ` heading, lines joined with a newline; two constants, which differ); the sha256 of the source copy's `## Unattended mode` section by the same definition (the heading `## Unattended mode` at line 453 through line 464, the line before `## Boundaries`, at the base) and of the source copy's line 23, its second usage line, which lists `[--unattended]`; the counts of lines containing `--unattended` (4 in the source copy, 1 in the plugin copy); the `## Unattended mode` heading present in the source copy only, with a comment that the plugin copy lacking it is an existing difference this change does not fix and the test never forces; and exactly seven single-line bullets in order in each copy. A comment names the base commit id.

Prove the checks can fail, in two scratch steps that edit no repository file except through the probe below:

- Pin sensitivity (MF-1): one shell block with `MB` read and guarded, then one scratch `uv run python` call that reads `MB` from its environment and loads `tests/skills/test_spec_panel_diffgate_fold.py` by file path (`importlib.util.spec_from_file_location`), so that it runs the new test's own section helper and its own pin. The test file defines them under fixed names: the module-level function `_unattended_section_sha256(text)` (the sha256 of the section by the definition above) and the constant `UNATTENDED_SECTION_SHA256`. The call makes these assertions in this order: (a) `_unattended_section_sha256(base_text) == UNATTENDED_SECTION_SHA256`, where `base_text` is the output of `git show "$MB:src/superclaude/commands/spec-panel.md"`; (b) the non-blank lines of the section after its heading line (NF-1: the heading line is not deleted and not counted) that hold no `--unattended` are exactly six, at base lines 455, 458, 459, 460, 462 and 463 (the flag is on 457 and 461); (c) for each of those six, delete only that line from `base_text`, assert by content, not by number alone, that the deleted line is the intended one (its text starts with `The shared rules are in`, `- **Report directory.**`, `- **Contract.**`, `- **Person-mode flags.**`, `- **Nested invocations.**` or `- **Outward actions.**` respectively), and assert `_unattended_section_sha256(mutated_text) != UNATTENDED_SECTION_SHA256`. It prints one line per mutation (line number, the first 40 characters of the deleted line, result); a failed assertion fails the step. Save the output to `./artifacts/t3-mutation-check.log`.
- Revert probe, run as one shell block with `MB` read and guarded: `T=$(mktemp -d)`; save the two live command files as `$T/src.md` and `$T/plugin.md` (both are named `spec-panel.md`, so never copy them into one directory under their own names) and record `sha256sum "$T/src.md" "$T/plugin.md" > "$T/saved.sha256"`; overwrite each live command file with `git show "$MB:<its path>" > <its path>`; run the new test file and save the output to `./artifacts/t3-revert-probe.log`; copy `$T/src.md` and `$T/plugin.md` back to their paths; compare `sha256sum` of the two live files with `$T/saved.sha256`; only if both match, run `rm -rf -- "${T:?}"`; if either differs, keep `T`, write its path to the log and fail the task. Do not use the git stash.

Acceptance criteria:
- `uv run pytest tests/skills/test_spec_panel_diffgate_fold.py -q` passes for both copies.
- `./artifacts/t3-revert-probe.log` shows the held-count, fix map and changed-surface cases failing and the survival cases passing on the base text; `./artifacts/t3-mutation-check.log` shows the assertion `_unattended_section_sha256(base_text) == UNATTENDED_SECTION_SHA256` holding and, for each of the six non-flag lines (455, 458, 459, 460, 462, 463), the content check of the deleted line and the assertion `_unattended_section_sha256(mutated_text) != UNATTENDED_SECTION_SHA256` holding (MF-1); the log ends with `RESTORE VERIFIED` printed only after the checksum comparison succeeded; after the probe `git diff --stat` lists both command files again.
- `uv run ruff check tests/skills/test_spec_panel_diffgate_fold.py` and `uv run ruff format --check tests/skills/test_spec_panel_diffgate_fold.py` exit 0.
- No existing test file is edited, or, if one of the four pinned-bullet test files fails because of the new wording, only the expectation line it pins is edited and the edit is listed in `./artifacts/t3-revert-probe.log`.

## Phase 3: The written record of the retired variants

## Task 4: Write the retirement record for Ledger, Ponytail and Armb

Covers the written record the source revision asks for.

Write `./artifacts/retirements.md` (package-relative, so it is part of the staged change set). Sources: the findings summary table at `.dev/research/spec-panel-variants-877/findings.md` lines 12 to 15, the Ledger, Ponytail and Armb decision records of that file, its "Promotion manifests" section (heading line 562; line 564 says a retire record has no manifest and no row is copied, the archive under `.dev/` being the record) and its Approval record (outcome approved 2026-11-29). For each variant write one section with: the outcome `retire`; the reason from the findings table in plain words; the sentence that no file is promoted and no manifest row exists; and the archive location under `.dev/` that remains the record. Copy no archive file.

Acceptance criteria:
- `./artifacts/retirements.md` has exactly three variant sections (Ledger, Ponytail, Armb), each with the outcome `retire`, a reason that matches its row of the findings table (lines 12 to 15), and the sentence that no file is promoted.
- `grep -c 'retire' ./artifacts/retirements.md` is at least 3, and the file cites `findings.md` line 564 (not line 560).

## Phase 4: Repository checks and the pre-existing failure record

## Task 5: Run the repository checks, replay failures on a real clone of the base, and write the PRE-EXISTING block

Depends on: Task 3, Task 4

Covers R-009.

Run, from the worktree root, and save the combined output to `./artifacts/t5-checks.log`: `uv run pytest tests/skills/test_spec_panel_diffgate_fold.py tests/skills/test_spec_panel_review_loop.py tests/skills/test_review_severity_mapping.py tests/skills/test_review_loop_extension.py tests/skills/test_review_severity_rule.py tests/review tests/commands tests/recommend tests/core -q`, `make lint`, `make sync-dev` then `make verify-sync` (`make sync-dev` writes under `.claude/`, which is never staged), and the #878 front-matter check on both command copies (the first line is `---` and a later line is `---`: `awk 'NR==1{ if ($0!="---") exit 1; next } /^---$/{f=1; exit} END{exit !f}' <file>` exits 0 for each).

For each failing check, not only pytest (MF-2), replay it on the base with the same command form on the branch and on the base: a pytest failure by its node id alone; `make lint`; `make sync-dev` then `make verify-sync` as one pair, in that order (the clone has no `.claude/` until `make sync-dev` has run there); the front-matter awk command on the clone's copy of each command file (`$T/base/src/superclaude/commands/spec-panel.md` and `$T/base/plugins/superclaude/commands/spec-panel.md`). Base method, one shell block with `MB` read and guarded: `T=$(mktemp -d)`; `git clone -q --no-hardlinks --no-checkout "$PWD" "$T/base"`; `git -C "$T/base" checkout -q --detach "$MB"` (never name `origin/integration` inside the clone: there it is the worktree's local branch); copy `uv.lock` into `$T/base`; run the replay inside `$T/base` (for pytest, `uv run --frozen pytest <node id> -q`); remove the clone last with `rm -rf -- "${T:?}"`. A `git archive` extraction is not used: it has no `.git` and no `uv.lock`, and `tests/skills/test_review_severity_rule.py` (lines 35 to 44) runs `git ls-files` with `check=True`. Label a failure "also fails on the base" by check type (MF-2). Pytest: only when the base run exits 1 and the node id was collected there (exit 2, 4 or 5, or an uncollected id, such as the new fold test that does not exist at the base, means branch-only) and the branch's failure lines are a subset of the base's failure lines. A `make` check (`make lint`, or the `make sync-dev` then `make verify-sync` pair): only when the base output holds a recipe-error line (a line starting `make: ***`) and the branch's failure lines are a subset of the base's failure lines; the exit status is not the test, because GNU make exits 2 on a failed recipe. The awk check: only when it exits 1 on the clone's copy of that command file.

The log ends with a fixed block: a line `BASE: <full sha>` and then one line `PRE-EXISTING: <node id or check command>` (MF-2: a node id for pytest, the failing command for any other check) for every failure labelled "also fails on the base"; the pull request body quotes this block ("in the pull request body"). A failure only on this branch is fixed inside the allowed files, or written to `.dev/issues/877/blocker.md`, and the task stops.

Acceptance criteria:
- `./artifacts/t5-checks.log` shows each of `make lint`, `make verify-sync` and both front-matter checks either passing or listed as `PRE-EXISTING:` in the `BASE:` block (MF-2), and ends with the `BASE:` block.
- Every pytest failure in the log appears either as a `PRE-EXISTING:` line (MF-2: for a pytest node the base replay exited 1 and collected it; for a `make` check the base output held a recipe-error line; for the awk check the base replay exited 1) or as fixed; any number of pre-existing failures is allowed, none is excluded by name, and none is labelled pre-existing from a pytest replay that exited 2, 4 or 5.
- `git status --short` lists no path under `.claude/` as staged.

## Phase 5: Scope check and staging

## Task 6: Check that nothing outside the allowed files changed, then stage the package

Depends on: Task 5

Covers R-007 and R-010.

Run as one shell block with `PKG` located and `MB` read and guarded, saving the output to `./artifacts/t6-scope.log`. Capture git's own exit status before any filtering, because a trailing `grep -v` exits 1 when nothing passes through; judge each half with `test -z "$(...)"`:

- Tracked changes against the base, committed or not: `git diff --name-only "$MB"` must print no path other than `src/superclaude/commands/spec-panel.md`, `plugins/superclaude/commands/spec-panel.md`, `tests/skills/test_spec_panel_diffgate_fold.py`, a path under `$PKG/` or under the folders of the packages this one supersedes (matched as `'^\.dev/tasks/[a-z-]+/TASK-WF-foldDiffgate2?-[0-9]{8}-[0-9]{6}/'`: the superseded packages `TASK-WF-foldDiffgate-20261201-215521`, `TASK-WF-foldDiffgate2-20261201-230039` and `TASK-WF-foldDiffgate2-20261202-000149` sit in the archive folder, are untracked until staged, and the standing archive rule keeps them), and the four pinned-bullet test files `tests/skills/test_spec_panel_review_loop.py`, `tests/skills/test_review_loop_extension.py`, `tests/skills/test_review_severity_mapping.py` and `tests/skills/test_review_severity_rule.py`; each such test file path printed must also be listed, with its edit, in `./artifacts/t3-revert-probe.log`.
- Untracked, not ignored: `git ls-files --others --exclude-standard` must print no path other than `tests/skills/test_spec_panel_diffgate_fold.py`, a path matching `'^\.dev/tasks/[a-z-]+/TASK-WF-foldDiffgate2?-[0-9]{8}-[0-9]{6}/'` (this package and the three superseded ones), a path under `.dev/issues/` and a path under `.dev/reflect/`.
- Nothing from the archive is copied: the sha256 of every file under `$PKG/` (`find "$PKG" -type f -exec sha256sum {} +`) must share no value with the 64-character hashes in `.dev/research/spec-panel-variants-877/findings.md` (`grep -oE '[0-9a-f]{64}'`), checked with `comm -12` on the two sorted lists, which must print nothing.
- Stage the package: `git add .dev/tasks`.

Hand-off for the owner's session (MF-3; carried text: no task commits, pushes or opens the pull request). HEAD still equals the base and the staged set holds only `.dev/tasks/`, so the owner's session does these steps: (1) commit and push the two command files, `tests/skills/test_spec_panel_diffgate_fold.py` and the package to `clayphi/issue-877-diffgate`; (2) open the change set with `/sc:pr-submit --monitor 3 --base integration` for `IronbellyOrg/IronClaude`, with `Refs #877` (`Fixes #877` only if the change set completes the issue), and never merge; (3) write a body that quotes `artifacts/retirements.md` and the closing `BASE:` / `PRE-EXISTING:` block of `artifacts/t5-checks.log`; (4) re-run `git add .dev/tasks` after any archive move of the package, finding the package again with `ls -d .dev/tasks/*/TASK-WF-foldDiffgate2-20261202-000932` and not from a stored `$PKG`; (5) (NF-2) after the pull request opens, run `gh pr view clayphi/issue-877-diffgate --repo IronbellyOrg/IronClaude --json body,baseRefName,state` (the branch name is the pull request argument) and confirm the issue reference in `body`, `baseRefName` equal to `integration` and `state` equal to `OPEN`.

Acceptance criteria:
- `./artifacts/t6-scope.log` shows the tracked half, the untracked half and the hash half each printing nothing, each with its own exit status captured, and was produced after `MB` was read back from `./artifacts/base-sha.txt` (the log's first line names it).
- Placing a copy of `src/superclaude/rules/prompts/document_review_loop_prompts.md` at an untracked path in the worktree makes the untracked half print that path (a scratch check, removed afterwards with `rm -- <that one path>`), so the scope check is shown able to fail.
- `git diff --cached --name-only` lists only paths under `.dev/tasks/` (this package and the three superseded packages) and nothing under `.claude/`; the untracked half printed nothing for the superseded packages before staging, which shows the allow-list accepts it.
- Hand-off (MF-3): the hand-off text above matches the owner direction quoted at `source.md` line 36 on each point (open with `/sc:pr-submit --monitor 3 --base integration`, `Refs #877` or `Fixes #877` only if it completes the issue, never merge); `test -f` succeeds on both quoted files, `artifacts/retirements.md` and `artifacts/t5-checks.log` in the located package folder.
