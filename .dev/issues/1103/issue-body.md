<!-- /sc:issue feature template (simple). Filled by issue-worker-t3 at quick depth from the description, scout.md, flags.md and a quick /sc:analyze-style codebase pass (codegraph tools unavailable in this session: graph:absent; floor Grep/Glob/Read; checked_at 2026-12-02T20:57:23Z; WORKER-CONTRACT WC-19 read from origin/integration via git show, the checkout is older). -->

## Feature Summary

Give `superclaude sweep run` (backing `/sc:sweep`) a project filter, so its collection reads only the worktrees and sessions of one project and the published report holds no row, path or transcript text of another project. Today the collection discovers every worktree on the host and reads transcript tails before any filtering happens.

## Problem Statement

A coordinator is bound by rule WC-19 (origin/integration `src/superclaude/core/WORKER-CONTRACT.md`, issue #1094, PR #1100) to read only its own project, but the sweep CLI it relies on has no project filter: `probes.collect` (src/superclaude/cli/sweep/probes.py) takes its worktree paths from `orca worktree ps`, which lists worktrees of every project on the host (the fixtures under tests/sweep/fixtures/ show IronClaude and Coder worktrees in one answer), and `read_transcript_tail` then reads the last 256 KiB of every session transcript found, including sessions of other projects. WC-19 could only be written as post-hoc wording ("filter the rows of the report before you read or act on any row"), because the cross-project data is already read into the report file and into the coordinator's context before the wording applies. Augment's review of PR #1100 flagged exactly this gap. Who has it: any coordinator running `/sc:sweep` on a multi-project host, and every other project whose worktrees and transcripts are read without its consent.

## User Story

As a coordinator of one project, I want the sweep command I run to collect only my project's worktrees and sessions, so that my report and my context contain no data of another project and I satisfy rule WC-19 by construction rather than by after-the-fact filtering.

## Proposed Solution

Add a project filter to the sweep collection itself. The owner's order of work: a quick brainstorm first (filter before reading versus after; which identifier is reliable: worktree folder prefix, repo id, or the Orca Run), then design, then workflow, then implement, then pr-submit. Requirements kept from the description:

- The collection reads only the project's own worktrees and sessions, identified by the worktree folder of the checkout given with `--root`, or by repo id.
- A report holds no row, path or transcript text of another project.
- Existing flags `--run`, `--window`, `--root`, `--output` keep their meaning (src/superclaude/cli/sweep/commands.py, the `run` command).
- A test with a fixture of two projects proves the filter: a worktree and a transcript of the second project are neither read nor listed.
- The filter is on by default for a coordinator's run; a deliberate host-wide read, if kept at all, needs an explicit flag and is out of the coordinator's allowed use (WC-19).

## Acceptance Criteria

- [ ] With a fixture of two projects, a worktree of the second project is not read (no git status call on it) and not listed in the report.
- [ ] With the same fixture, a transcript of the second project is not read (no tail read) and no text of it appears in the report.
- [ ] `--run`, `--window`, `--root`, `--output` keep their current meaning; existing sweep tests pass unchanged except where the contract wording changes.
- [ ] The filter is on by default for a coordinator's run; any host-wide escape hatch, if kept, is behind an explicit flag and documented as out of the coordinator's allowed use (WC-19).
- [ ] WC-19 in `src/superclaude/core/WORKER-CONTRACT.md` is updated: the sentence "The sweep command's own collection still reads every worktree it discovers, because the sweep CLI has no project filter" no longer holds once the filter ships, and the rule and its tests stay aligned.
- [ ] `/sc:sweep` docs (src/superclaude/commands/sweep.md, src/superclaude/skills/sc-sweep-protocol/SKILL.md, docs/user-guide/commands.md, docs/user-guide/orchestrator-mode.md) describe the filter and its default.

## Out of Scope

- Issue #1094's contract wording work itself (already merged as PR #1100); this issue only updates the one sentence the filter makes false.
- The external sweep scheduler of #757 and its exclusion of probe changes.
- Remote hosts (the sweep never read other hosts; backlog #604).
- Any change to the coordinator's liveness sweep cadence or other WC rules.

## Components Affected (from `/sc:analyze`)

Quick pass, codegraph unavailable (`graph:absent`), floor Grep/Glob/Read; the checkout is older than origin/integration, so WORKER-CONTRACT was read from `git show origin/integration:src/superclaude/core/WORKER-CONTRACT.md`.

- src/superclaude/cli/sweep/commands.py — the `run` command and flag validation (`_check_root`, `_check_run_ids`); the filter's flag surface and default live here.
- src/superclaude/cli/sweep/probes.py — worktree discovery `_worktree_paths` (root plus every distinct canonical path from `orca worktree ps`, line ~1309), `collect` (line ~1322), `_read_transcripts` (~1445) and `read_transcript_tail` (line 865): the place the filter must apply before any read.
- src/superclaude/cli/sweep/ledger.py — Run ledger and `worktree list --json` rows; relevant to the repo-id / Run identifier brainstorm.
- src/superclaude/cli/sweep/report.py — report rendering; must emit no row, path or transcript text of another project.
- src/superclaude/cli/sweep/models.py — `SweepContext`, `TranscriptTail`, `WorktreeState` dataclasses.
- src/superclaude/core/WORKER-CONTRACT.md — WC-19 (origin/integration copy): "The sweep command's own collection still reads every worktree it discovers, because the sweep CLI has no project filter... a project filter inside the sweep CLI is a separate follow-up."
- src/superclaude/commands/sweep.md and src/superclaude/skills/sc-sweep-protocol/SKILL.md — flag table and pass-through of flags.
- tests/sweep/ — conftest.py (checkouts, worktree stand-ins, transcript fixtures), test_cli_contract.py, test_probes_allowlist.py, test_report.py, test_readonly.py, test_ledger_input.py; fixtures under tests/sweep/fixtures/ (captured-worktree-ps.json already mixes IronClaude and Coder worktrees, usable as the two-project fixture base).
- docs/user-guide/commands.md, docs/user-guide/orchestrator-mode.md — user-facing sweep flag and behaviour docs.

## Related Issues/PRs

- #1094 — the WC-19 rule and its wording (related; explicitly assumes no sweep CLI change).
- #757 — external sweep scheduler (related; excludes changing sweep probes).
- #939 — sweep run output shortening (related, same command).
- #954, #755, #770, #771, #989, #409, #769, #603, #980 — surfaced by the scout search; related at most, none confirmed duplicates.
- PR #1100 — merged 2026-12-02, added WC-19; Augment review caught the collection gap this feature closes.
- `.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-184542/artifacts/coder-launch-prompt-requirements.md` — the Coder launch prompt note named in the description.

## Priority

Medium: a planned feature — the cross-project read has a documented workaround (WC-19's row filtering, merged in PR #1100), so no higher trigger is met.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: /sc:brainstorm (quick), /sc:design, /sc:workflow, /sc:implement, /sc:pr-submit --monitor 3 (claim at level full with submit).

Steps, in order:

- Step 1: Quick brainstorm (in the claim worktree, no source edits): decide filter before reading versus after (before: skip the git status call and transcript tail for foreign worktrees; after: only the report rows, which leaves the reads in place and fails WC-19) and which identifier is reliable — worktree folder prefix of the `--root` checkout (path-prefix match on the canonical paths `_worktree_paths` returns in src/superclaude/cli/sweep/probes.py), repo id (git config of each worktree; note tests/sweep/test_git_config_hole.py already covers a git-config read hole), or the Orca Run (`--run` already scopes Run reads in src/superclaude/cli/sweep/commands.py). Assumption: the brainstorm may pick a combination (folder prefix as primary, Run ids as already-scoped); the design step locks the choice.
- Step 2: /sc:design — the filter's data flow in probes.collect, the flag surface in commands.py (default on for a coordinator's run; any host-wide escape flag explicitly out of the coordinator's allowed use per WC-19), and the report guarantee (no row, path or transcript text of another project, report.py).
- Step 3: /sc:workflow — plan the tasks from the design.
- Step 4: /sc:implement — source edits only in src/superclaude (cli/sweep/{commands,probes,report,models,ledger}.py as the design says), then `make sync-dev`; never stage `.claude/`; update WC-19's now-false sentence in src/superclaude/core/WORKER-CONTRACT.md (the "sweep CLI has no project filter" line) and its tests; update src/superclaude/commands/sweep.md, src/superclaude/skills/sc-sweep-protocol/SKILL.md and docs/user-guide/{commands,orchestrator-mode}.md flag tables.
- Step 5: /sc:pr-submit --monitor 3 — PR to IronbellyOrg/IronClaude, base integration (rebase onto origin/integration first).

## Test plan

- Tests to add or change (tests/sweep/, fixture helpers in conftest.py, modelled on the captured-worktree-ps.json mix of IronClaude and Coder worktrees):
  - Two-project filter test: a fixture of two projects where a worktree and a transcript of the second project are neither read (assert no git-status call and no transcript-tail read recorded by the probe budget/coverage) nor listed (no row, path or text in the rendered report, report.py output).
  - Flag compatibility tests: `--run`, `--window`, `--root`, `--output` keep their meaning (extend test_cli_contract.py); filter on by default for a coordinator's run; host-wide escape flag, if kept, explicitly documented as out of the coordinator's allowed use.
  - WC-19 wording test: update the test(s) that pin the contract sentence saying the sweep command has no project filter (src/superclaude/core/WORKER-CONTRACT.md read from origin/integration; no WC-19 text exists in the current checkout's tests yet — new pins go in the same suite as the other contract-wording tests, found during implement). Assumption: such a wording-test suite exists or is added next to the existing sweep tests; the implementer locates the exact home.
- Regression gate: `uv run pytest`, `make lint`, `make verify-sync` (plus the full tests/sweep/ run: test_readonly.py, test_probes_allowlist.py, test_cli_registration.py, test_report.py, test_classify.py, test_ledger_input.py, test_git_config_hole.py, test_cli_contract.py).
- How a reviewer verifies: run `uv run pytest tests/sweep/ -v` and the two-project filter test specifically (a pass shows the second project's worktree and transcript with zero reads and zero report mentions), then `make lint` and `make verify-sync` clean, and read the updated WC-19 sentence in src/superclaude/core/WORKER-CONTRACT.md alongside its test.

<!-- sc:issue:create template=issue-feature-simple -->
