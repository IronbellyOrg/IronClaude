## What this changes

Fixes the findings of the conformance review of `/sc:release` (issue 1385; the review was filed against issue 1269). The review has 23 graded findings: 4 Blocking, 12 Medium, 7 Note. Every one has a line in `.dev/issues/1385/findings-ledger.md`.

Counts: FIXED 16, FIXED-BY-1397 1 (M12), OWNER-GATED 3 (B1, M11, N3), NO-CHANGE 3 (N1, N4, N7).

### Script (`release.sh`)
- B2: `open --kind back` now also runs after an untagged merge (state `MERGED`), so a declined tag can still be merged back.
- B3: a tagged resume no longer depends on the live staging tip. It finds the merged pull request from the tag and reads the parent issue from the end of the tag message.
- B4: the prep checks (all but the tag-absent check) now run in `merge`, and in `tag` while the state is `MERGED`, before anything permanent is written.
- M3: the shell prep checks now agree with `release_prep.py` on a shared corpus of 47 texts; nine disagreements were fixed.
- M10: a remote lightweight tag on the release merge is refused (`remote_tag_not_annotated`).

### Skill (`SKILL.md`), template and command
- B2: a Return contract defines `complete`, `partial`, `stopped` and `checked`; a row for every failed-read token; a declined or unanswered go ends the run. The reason goes in `next`. No new result key and no new stop code.
- M1, N5, N6: a source and a null rule for every result key; stub-first wording; the evidence file location; the merge commit sha is 40 characters.
- M2: the merge-back reads CI before it merges. M7: the evidence comment is read back after posting. M8: a relayed go counts when it quotes the person word for word and names the scope. M9: the title text has a named source and appears in the go prompt. M6: both `REVIEW` hand-offs and the go prompt end with a `DECISION NEEDED:` line after the result block. N2: a Will Do list.
- `release.md` and the procedure page (`docs/developer-guide/release-procedure.md`) match the new text, including a row for "right shape, no tag wanted".

### Tests
- M4: the real `record.sh` is the default in the test harness (no more skip). M5: the fake `gh` honors `--limit`; boundary tests at 199, 200 and 201 commits; the `--check` route is pinned; the four failed-write cases are seeded.
- Each FIXED line in the ledger names a test that failed first (logs under `.dev/issues/1385/artifacts/`), or a recorded mutation run.
- No size or line-count assertion was added.

`record.sh` was not changed.

## Waiting for people (OWNER-GATED)
- B1, the live rehearsal: needs a scratch repository with a `staging` branch and a person to run the five cycles of the design. Runbook: `.dev/issues/1385/artifacts/rehearsal-runbook-B1.md`.
- M11, the CI poller reads only required checks when any exist: latent (the release ruleset lists none). Note for the owner of `poll-ci-checks.sh`: `.dev/issues/1385/artifacts/poller-note-M11.md`.
- N3, `CLAUDE.md` still describes the old release model and a four-case list without `release.sh open`: waiting for the issue 769 owner. Patch text: `.dev/issues/1385/artifacts/claude-md-patch-N3.md`. `CLAUDE.md` is not edited here.

## Choices the review left to the owner
Recorded under "Answered by the builder" in `.dev/issues/1385/progress.md`, with what flipping each would change. Practice comparison behind them: `.dev/issues/1385/artifacts/practice-comparison.md`.

## Generator-Constraint note
This pull request touches no `gates.py`, `structural_checkers.py` or `*_validator.py` file.

## Scope check (finding N7: pull request 1377 went outside the issue's file list; this one says so up front)
Changed files (`git diff --cached --name-only`, outside `.dev/`):
- In the issue's allowed list: `src/superclaude/commands/release.md`, `src/superclaude/skills/sc-release-protocol/SKILL.md`, `.../scripts/release.sh`, `.../templates/result.md`, `docs/developer-guide/release-procedure.md`, `tests/skills/test_release_protocol.py`, `tests/commands/test_release_command.py`.
- Two files not named in the issue's list, both needed, nothing unrelated in them:
  - `tests/docs/test_release_procedure.py`: the test that pins the procedure page; it must change with the new "right shape, no tag wanted" row (B2).
  - `tests/skills/test_worker_contract.py`: 5 added lines, a registration pin for the new wave-5 text of the skill (shared registration file, necessary addition only).
- Under `.dev/`: this issue's ledger, progress, `pr-body.md` and artifacts, and the plan packages under `.dev/tasks/`.
- Not touched: `CLAUDE.md`, `record.sh`, `poll-ci-checks.sh`, any `.claude/` copy.

## Checked
- Focused release tests: 2144 passed. `make lint`, `make sync-dev`, `make verify-sync` and `git diff --check` pass. Logs: `.dev/issues/1385/artifacts/t14-*.log`.
- The full-suite result is in `.dev/issues/1385/progress.md`.
- This pull request is opened by `/sc:pr-submit --monitor 3`; nothing is merged by it.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
