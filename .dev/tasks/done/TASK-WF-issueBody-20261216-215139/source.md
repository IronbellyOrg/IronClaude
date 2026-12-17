<!-- /sc:issue bug template (simple). Keep every heading. -->

## Bug Summary

The release-testing record script cannot build or post the full catalogue because it passes all row issue bodies to jq, the JSON reader, as one command-line argument. Repair that data path and the five rehearsal runbook gaps found in the first live rehearsal.

## Environment (OS, version)

- OS: Linux. The drafting checkout runs Linux 6.8.0-155-generic (VERIFIED: `uname -sr`); the live rehearsal's kernel version is Not known yet.
- Version: checkout package 6.4.1 (VERIFIED: `pyproject.toml:7`), branch `clayphi/fix-record-sh-rehearsal-gaps`, commit `34ce1fded507c748852762c852fe1dc342e52276`, read 2026-12-16 (VERIFIED: `git branch --show-current` and `git rev-parse HEAD`). The affected rehearsal's installed package version is Not known yet, except for the separately reported old 6.1.0 prerequisite failure.

## Current Behavior

- UNVERIFIED live observation, supplied by the user: `record.sh build` and `record.sh post` fail with `jq: Argument list too long`, followed by `REFUSE gh_failed: jq failed while matching the rows to their issues`. The 47 row issue bodies total 156,408 bytes, above the reported Linux limit of 131,072 bytes for one argument. Evidence supplied: [issue 1267, the live rehearsal evidence comment](https://github.com/IronbellyOrg/IronClaude/issues/1267#issuecomment-7782654612). The comment was not fetched in this drafting pass.
- VERIFIED code mechanism: `record.sh:656` passes all sub-issue bodies in one `--argjson subs` argument. Both build and post use the same computation. The runbook's seed creates version files and a workflow that only prints success, and its first row-count probe has no pagination.
- UNVERIFIED live observations, supplied by the user: the old 6.1.0 package lacks the same-repository worktree check needed by pr-submit; an unregistered scratch clone stops claim with `W-ORCA-LIST-FAILED`; the parent missing from the Project stops open with `UNSET`; the product-free seed cannot prove rows that need real product code, tests or older guides; and the first probe reports 30 instead of 47. These are the five runbook gaps to address, not new observations from this pass.

## Expected Behavior

Build and post accept the full catalogue and accumulated evidence without passing growing data through one command-line argument. Existing validation, refusal messages, decision rules and posting behavior remain intact. The runbook gives the five missing prerequisites or limits, and its first probe counts every page.

## Acceptance Criteria

- [ ] A failing-first regression in `tests/skills/test_release_testing_record.py` uses row bodies whose combined UTF-8 size exceeds 131,072 bytes while each body remains below that limit. It proves both build and post fail before the repair and pass after it: `uv run pytest tests/skills/test_release_testing_record.py -v`.
- [ ] Every script in `src/superclaude/skills/sc-release-testing-protocol/scripts/` is checked for catalogue-sized or accumulated data passed as a single argument. Replace every such jq input, including sub-issues, expanded result rows, carry decisions, waivers and proposal rows/human-row lists, with file or standard-input reads. Cover other unbounded values found in the audit rather than repairing only the first failure.
- [ ] Existing error paths remain, including `REFUSE gh_failed: jq failed while matching the rows to their issues`; no weakened validation, partial report, or unintended post is accepted.
- [ ] `docs/testing/release/rehearsal.md` says to update the package first from a current checkout with `pipx install --force`, register the scratch clone with Orca, add the parent issue to the Project by hand, seed a minimal real product tree from this repository (or name exactly which rows the seed cannot prove), and paginate the first probe. Each added sentence or step has a test or check that fails when it is removed: `uv run pytest tests/skills/test_release_testing_step_files.py -v`.
- [ ] Tests read only tracked repository inputs, use temporary fixtures and fake GitHub responses, and require no live GitHub or Orca writes. Delete nothing with `rm`.
- [ ] Lint, the full test suite and source-to-development-copy checks pass: `make lint`, `uv run pytest -q`, and `make verify-sync` after `make sync-dev`.

## Steps to Reproduce

1. In the existing isolated test harness, use its copied skill and candidate fixture, then supply valid sub-issue markers and row bodies whose combined size exceeds 131,072 bytes, with each body below the limit. Supply passing row results for the same head so a failed decision does not hide the transport defect.
2. Run build through the harness's build runner. Run post through its post runner with GO. Both use fake GitHub responses; post captures the comment rather than writing to GitHub.
3. Before the fix, check that both fail at matching rows to their issues, emit the refusal below and post nothing. After the fix, check build returns success and prints the complete record, and post returns success and captures exactly one complete record comment.

Re-check: `uv run pytest tests/skills/test_release_testing_record.py -v` after adding the failing-first test. This runs isolated temporary fixtures; it must not change a live repository. The new test has not been written or run during drafting. The user's existing live rehearsal is the reported reproduction, not a run executed here.

## Impact Assessment (Severity, Blast Radius)

- Severity: high. A documented command fails for the reported full catalogue, preventing its record from being built or posted.
- Blast Radius: release-testing users with large combined row bodies or accumulated evidence, plus people following the scratch-repository rehearsal. INFERRED from the shared build/post computation; no data loss or security exposure was established.

## Error Messages

Reported by the user, not reproduced in this pass:

```text
jq: Argument list too long
REFUSE gh_failed: jq failed while matching the rows to their issues
```

## Codebase Context (from `/sc:analyze`)

Paths below are repository-relative. VERIFIED means the source was read; INFERRED means a conclusion from that source, not an observed run.

- VERIFIED: `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:255` reads all pages of sub-issues and retains each body in the sub-issue collection (`SUBS`), using standard input for jq at line 263. The script already paginates; the missing pagination is in the runbook probe.
- VERIFIED: `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:654` matches catalogue rows to issues and passes that entire collection through one argument at line 656. Its refusal at line 670 is exactly the reported `gh_failed` message.
- VERIFIED: `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:789` computes the shared build/post result. Line 812 passes expanded rows with evidence (`ROWSR`), carry decisions (`CARRY_JSON`) and waivers (`WAIVERS`) through separate `--argjson` arguments. Build calls it at line 820; post calls it at line 870. INFERRED: repairing only the sub-issue input leaves later size failures possible.
- VERIFIED: `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:682` already reads result data with `--slurpfile`, a file-reading pattern to reuse without adding a dependency.
- VERIFIED: `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:407` passes catalogue rows and the list of human-run rows as arguments when proposing assignees. On failure it marks the team invalid; preserve that path.
- VERIFIED: `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:375` already feeds the growing row array through standard input, but passes row metadata and combined acceptance criteria as arguments. INFERRED: the combined criteria can grow with the number of steps, so the audit must cover them too.
- VERIFIED: `docs/testing/release/rehearsal.md:26` lists scratch prerequisites but not package refresh or Orca registration; line 72 links the Project but does not add the parent issue; line 76 describes the minimal seed, with a print-only workflow at line 100; line 174 has the unpaginated count probe.
- VERIFIED: `tests/skills/test_release_testing_record.py:1058` supplies the copied-skill fixture (`world`); line 1120 supplies the fake responses with an explicit sub-issue list (`arm_build(..., subs=...)`); lines 1146 and 2974 supply build and post runners. `tests/skills/release_testing_fakes.py:88` implements fake GitHub responses and captures posted body files. Reuse these rather than live rehearsal files.
- VERIFIED: `tests/skills/test_release_testing_step_files.py:613` checks the rehearsal text; lines 656 and 697 test the runbook and deliberately damaged copies. Extend this existing check to pin all five additions. Its command-target check at line 641 also needs to recognize a correctly scoped Project item-add instruction without allowing untargeted GitHub writes.
- VERIFIED: `src/superclaude/pr_submit/fsm.py:692` defines the same-repository worktree check (`worktree_same_repo`), and `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:261` requires it before creating anything. `docs/getting-started/upgrading.md:105` documents installation from the current checkout with `pipx install --force ./`. The old 6.1.0 package was not inspected.

Codegraph: index_state=fresh, checked_at=2026-12-16T20:21:23Z; degraded: graph:unlisted. Access was CLI only; source inspection used Grep, Glob and Read, not graph lookups. Augment and Context7 tools were not exposed to this worker. No dynamic reproduction, live GitHub lookup or rehearsal command was run.

## Root Cause (from /sc:analyze)

INFERRED from VERIFIED `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:656`: the combined sub-issue JSON is placed in one process argument, so the reported size exceeds Linux's per-argument limit before jq can execute; the guarded command then emits the existing refusal. Reading the data from a file or standard input avoids that argument-size path. Line 812 and the assignee proposal have the same growing-data transport pattern.

## Related Issues

Related: #1387 (OPEN, [release preparation and its handoff to release-testing](https://github.com/IronbellyOrg/IronClaude/issues/1387)): shared release-testing handoff area, but not the large-data repair or these five rehearsal gaps.

Related: #1385 (OPEN, [tested-release work using the record reader](https://github.com/IronbellyOrg/IronClaude/issues/1385)): shared release-testing record reader, with no shared repair or required ordering established.

Related: #1388 (OPEN, [frozen promotion and release monitoring safeguards](https://github.com/IronbellyOrg/IronClaude/issues/1388)): release-process context only, separate from scratch-repository prerequisites.

Related: #1416 (OPEN, [release-testing limits and missing checks](https://github.com/IronbellyOrg/IronClaude/issues/1416)): may touch the same record script, but its counter changes and separate runbook corrections do not cover this argument-size defect or these five gaps.

These relationships and states come from the supplied related-issue rulings and scout, not a fresh issue read.

## Priority

High: the rule's documented-command-fails trigger applies because the full-catalogue build and post commands fail; no broken production release or security/data-loss trigger was established.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration, the development role in `.github/branch-roles.conf:6`.

Allowed files: `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh`, `docs/testing/release/rehearsal.md`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py`, and `tests/skills/test_release_testing_step_files.py`, with no stated size limit on the diff. Assumption: these files are enough for the transport repair, the five runbook corrections and their checks, with no new shared abstraction or fixture-harness change. Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording. Reuse the fake harness as-is. Generated planning artifacts follow the normal planning workflow; generated `.claude/` development copies are never staged.

Commands, in order: `/sc:workflow` (standard depth) for this bug and all five runbook requirements, then `/sc:implement <plan path printed by the planning step>`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: In `tests/skills/test_release_testing_record.py`, write the failing-first large-body test before changing scripts. Reuse the copied skill, sub-issue override and build/post runners. Keep each body below the limit and assert the combined byte count is above it. Capture both pre-fix failures and verify no fake post occurred.
- Step 2: Audit every script in the skill for values that grow with the catalogue, row criteria or accumulated evidence. In `record.sh`, `common.sh` and `file-tests.sh`, pass such data to jq through a file or standard input, for example `--slurpfile`, `--rawfile` or stdin, instead of `--arg`/`--argjson`. Cover sub-issues (`SUBS`), result rows (`ROWSR`), carry decisions, waivers, proposal rows/human-row lists and any other unbounded inputs found. Preserve JSON shapes, all error paths, and the exact `REFUSE gh_failed: jq failed while matching the rows to their issues` message. Keep already-safe here-strings or file reads. Do not truncate data, reduce the catalogue or raise the argument limit as a substitute.
- Step 3: Update `docs/testing/release/rehearsal.md` in execution order: update the superclaude package first using `pipx install --force <current-checkout>` and explain the reported old 6.1.0 package lacks `worktree_same_repo`; register the scratch clone with `orca repo add --path <clone> --kind git` before claim; have the person add the parent to the Project by hand using a correctly targeted `gh project item-add`; seed a minimal real product tree taken from tracked repository files, including the code/tests/guides needed by the rows, or say exactly which rows the seed cannot prove; and use `--paginate` in the first probe (or an explicit `?per_page=100` request for the current 47-row catalogue). Prefer pagination so growth does not reintroduce a partial count. These are instructions for a person, not GitHub or Orca operations to run during this fix.
- Step 4: In `tests/skills/test_release_testing_step_files.py`, add one check per added prerequisite, seed statement and count-probe change, and damage each added sentence/step to prove its check catches removal. Keep the existing repository-target and same-block variable checks; account narrowly for the Project command's explicit scratch-issue target, not a blanket exemption. In the record and filing tests, cover later growing-data inputs separately so fixing the first failure cannot hide the next one.
- Step 5: Run the targeted tests, then lint and the full suite, then regenerate local development copies with `make sync-dev` and check `make verify-sync`. Record failing-first and post-fix outputs for review. Delete nothing with `rm`.

Drawback: file-backed inputs add small temporary-file reads, and automated checks still cannot prove that live GitHub, Orca or every product row completes in a real rehearsal. Rollback: revert only this fix's script, test and runbook changes and regenerate local development copies; no remote state or catalogue data migration should need undoing.

## Test plan

- Tests to add or change: first add the combined-body regression in `tests/skills/test_release_testing_record.py`, using tracked source inputs and temporary synthetic responses, not `.dev/` files or a live scratch checkout. For both build and post, record the failure before changing scripts and the success after: build prints a full passing record; post with GO captures exactly one complete comment with the same computed fields. Assert byte counts explicitly, keep each body under 131,072 bytes, and assert both pre-fix failures leave the fake comment log empty.
- Additional coverage: in the same record tests, independently enlarge parsed result rows and waivers so the final computation is exercised past the argument limit rather than only enlarging discarded row-body text. In `tests/skills/test_release_testing_file_tests.py`, check growing proposal inputs and existing team-invalid behavior. Cover growing acceptance criteria through the existing filing fixtures. Add the five runbook checks and removal checks to `tests/skills/test_release_testing_step_files.py`. Keep malformed JSON, failed reads, secret scanning, decision refusal and duplicate-post protection covered by existing tests. Assumption: the existing fake harness can supply these large inputs without changes; if not, ask before expanding the allowed files.
- Regression gate, in order: `uv run pytest tests/skills/test_release_testing_record.py -v`; `uv run pytest tests/skills/test_release_testing_step_files.py -v`; `uv run pytest tests/skills/test_release_testing_file_tests.py -v`; `make lint`; `uv run pytest -q`; `make sync-dev`; `make verify-sync`. Do not substitute a manual live rehearsal for the automated regression or run destructive cleanup commands.
- How a reviewer verifies:
  - [ ] `uv run pytest tests/skills/test_release_testing_record.py -v` passes, and the submitted before/after evidence shows the new large-body test failed on unfixed code for both build and post, not because a fixture was missing.
  - [ ] `uv run pytest tests/skills/test_release_testing_step_files.py -v` passes and deliberately removing each of the five additions makes its check fail; pagination and the seed's stated coverage are pinned.
  - [ ] `uv run pytest tests/skills/test_release_testing_file_tests.py -v` passes, including growing proposal/criteria data and preserved failure behavior.
  - [ ] `make lint`, `uv run pytest -q`, and `make verify-sync` all pass after development-copy regeneration. No tests require untracked evidence or live writes.
  - [ ] `git diff --cached --name-only` lists only the allowed source/test/doc files and normal generated planning-package files, never `.claude/` development copies or `.dev/issues/` drafts; `git diff --check` reports no whitespace errors.

<!-- sc:issue:create template=issue-bug-simple -->

## Revision 1

- Replaces package: TASK-WF-issueBody-20261216-203255 (archived under .dev/tasks/archive/TASK-WF-issueBody-20261216-203255/)
- Review report: .dev/reflect/pre-issueBody-20261216203643/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issueBody-20261216-214655 (archived under .dev/tasks/archive/TASK-WF-issueBody-20261216-214655/)
- Review report: .dev/reflect/pre-issueBody-20261216203643/rereview-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
