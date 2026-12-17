# Pull request split for issue 1269 (`/sc:release`), written 14 Dec 2026

Status when this note was written: no pull request was opened, nothing was pushed and nothing was merged. The build branch is `clayphi/issue-1269`, cut from `origin/integration` at `9c2a1dd08`. Every change below is in the working tree and nothing is committed.

Later order from the coordinator (14 Dec 2026, after 1:57 PM Central): release-testing pull request 1357 (the real `record.sh`) is merged into `integration`, so the hold on pull requests ends once the plan is built. The steps below are the ones to run then.

## The pull requests

### A: the release page (branch idea `clayphi/issue-1269-page`)

Built by Tasks 15, 16 and 17.

- `docs/developer-guide/release-procedure.md` (rewritten page)
- `tests/docs/test_release_procedure.py`
- `CONTRIBUTING.md`
- `src/superclaude/rules/core/changelog_maintenance.md`
- `docs/developer-guide/documentation-index.md` and `docs/developer-guide/README.md` (stale go/no-go wording removed; Task 17)
- `docs/developer-guide/git-standards-protocols.md` was not edited.

The body of A lists `./artifacts/claude-md-patch.md` as waiting for the issue 769 owner. The `CLAUDE.md` edits need that owner's yes and a refresh of the sha256 pin, so they are not in A or in any pull request here. Open A only after prep's pull request D (1353) is on `integration`; it is, as of 14 Dec 2026.

### B: the command, the skill and their registration (branch idea `clayphi/issue-1269-skill`)

Built by Tasks 2 to 14.

- Skill folder `src/superclaude/skills/sc-release-protocol/`: `SKILL.md`, `scripts/release.sh`, `templates/result.md`
- `src/superclaude/commands/release.md`
- Tests: `tests/skills/test_release_protocol.py`, `tests/commands/test_release_command.py`
- Registration: `src/superclaude/core/WORKER-CONTRACT.md`, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, `tests/skills/test_worker_contract.py`, `src/superclaude/core/HOW-WE-WORK.md` and its byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/core/test_how_we_work_routing_table.py`, `tests/recommend/test_routing_refresh.py`, `docs/user-guide/commands.md`, `CHANGELOG.md`

### C: owner settings (not built here)

An optional `fetch-tags: true` on the test job and the Coder monitor sentence. These are the owner's settings, so no task built them.

### D: `/sc:release-prep` (issue 1321, pull request 1353)

Already merged into `integration`. Nothing precedes A.

## Landing order

A, then B (D is already done). Each is cut from `origin/integration` and opened straight against `integration`; never stacked on another pull request's branch.

## Not in any pull request file list

- `.dev/designs/20261210-release` and `.dev/brainstorms/20261210-release` (restored design folders): they stay in the build branch's working tree only.
- `.dev/issues/1269/`, `.dev/reflect/*` and anything under `.claude/` (sync output).
- `release.sh open` is named only in the `CLAUDE.md` patch (`./artifacts/claude-md-patch.md`), which waits for the issue 769 owner. Pull request B either waits for that patch or is opened with the gap named in its body. Meanwhile the general clause of `CLAUDE.md:152` (a script that creates and removes its own checkout) covers `release.sh open`.

## Steps once the real `record.sh` is on `integration`

1. `git fetch origin`, then for each pull request commit its files on its own branch cut from `origin/integration` (a rebase needs a clean tree), then rebase onto `origin/integration`.
2. Make a full copy of the real `sc-release-testing-protocol` skill folder (it needs its sibling `file-tests.sh` and `../templates/record.md`), for example with `git archive origin/integration` into a `mktemp -d` folder. Point `RELEASE_TEST_RECORD_SH` at the `record.sh` inside it.
3. Rerun, with `RELEASE_TEST_RECORD_SH` set:
   `uv run pytest tests/skills/test_release_protocol.py tests/commands/test_release_command.py tests/docs/test_release_procedure.py tests/skills/test_worker_contract.py tests/core tests/recommend`, then `make lint` and `make lint-architecture`.
4. Tasks to rerun against the real `record.sh` (they used the fixture stub): **Tasks 2, 4, 6, 7 and 10**.
5. Where the harness's fake `gh` cannot answer the real script's own reads, run `record.sh check --staging <staging> --repo IronbellyOrg/IronClaude --head <head-sha>` once by hand against a real candidate and compare its printed line (`RECORD ok commit=<sha> version=X.Y.Z parent=<n>`) with the stub's line.
6. Tasks **15 and 16**: compare the page's record line and its pinned row with the real script's usage line.
7. Known gap: the `before`, `merge` and `tag` tests run on the stub only; the real-script gaps are in `./build-notes.md`. The one known failing test, `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`, fails the same way on a clean `origin/integration` (see `./known-failures.md`).
8. Open each pull request with `/sc:pr-submit --monitor 3` (page A first, then B), after the pre-pull-request checks in `CLAUDE.md`. Never `--admin`, never approve, never merge.
