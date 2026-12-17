# DRAFT (not filed). Repo: IronbellyOrg/IronClaude

Title: Run ledger for /sc:sweep: sweep only Orca Runs that have live work

Proposed: assignee ironbelly, label enhancement, Complexity Medium (a script, a sweep change, a hook file and tests; owner earlier set Simple on the combined Coder issue 545), no issue-watch:trigger label (the owner adds it if wanted). Companion issue: IronbellyOrg/Coder#545 (schedule and hook registration only).

## What was tried

**Problem.** The coordinator's periodic sweep (`/sc:sweep`, WORKER-CONTRACT WC-16) needs Orca Run ids passed with repeatable `--run`, and exits 2 with `no Run bound: pass --run <id>` because a coordinator terminal has no Run bound. Orca keeps every Run forever, has no Run delete, and `run-list` and `run-show` carry no open or settled status.

**Measured on 2026-11-26 (one run each):**

| Step | Time | Report |
|---|---|---|
| `superclaude sweep run` with 1 Run | 3.5 s | 442 lines, 123 sessions |
| with 5 Runs updated in the last 2 days | 17 s | 1,027 lines, 234 sessions |
| with all 62 Runs (`run_legacy_local` removed; the sweep rejects it: `invalid --run value`) | 48.6 s | 3,666 lines, 685 sessions, count stopped at 508 ("lower bound") |
| Orca `run-list` / `run-show` / `worker-list`, one call | about 0.18 s | `run-list` returned 63 Runs |

The report size is the real cost: the sweep skill reads it 150 lines at a time, so 3,666 lines is about 25 reads per sweep.

**Facts about Orca** (CLI and https://orca.dev/docs/cli/orchestration): `reset` is runtime-global (`--all`, `--tasks`, `--messages`), Orca advises per-worker `worker-release` and `worker-list --run`, and `worker-list` rows carry `runId` and `resource.worktreeId` (100 rows per page; 8 pages here). Of 63 Runs, 53 have workers and 10 have none; 155 worktrees were used and 152 are gone; 50 Runs point only at deleted worktrees, 2 at a mix, 1 only at live ones.

**Rejected:** a date window (for example Runs updated in the last 3 days). The owner wants Runs chosen by whether they have active work.

**Approach (to refine in the brainstorm):**
1. A deterministic script (`uv run`, no model), preferably a `superclaude sweep` subcommand, rebuilds a Run ledger from scratch. Output: a JSON file with a "built at" time.
2. A Run is in when at least one of its workers used a worktree that `orca worktree list` still shows, OR it has an unfinished Task (`task-list --run`), OR it was created since the previous build (one cycle of grace). Otherwise it is out. Excluded Runs are never deleted and return on a later build if they gain work.
3. Fail safe: if any Orca call fails or returns an implausible empty result, keep the old ledger and exit non-zero. Never write an empty ledger. Always exclude `run_legacy_local`.
4. `/sc:sweep` takes its `--run` ids from the ledger only and says so when the ledger is older than 90 minutes.
5. A Claude Code `PostToolUse` hook file (delivered by `superclaude install`, like `require-orca-worktree-agent.sh`) on `orca orchestration run-create` and `worker-start` appends a new Run id at once. First test what the hook actually receives from `run-create`.

**Not yet verified:** what a `PostToolUse` hook receives from `run-create` (in particular whether the Run id is in the output); the whole-pipeline time of a rebuild (estimate about 2 s from the single-call timings) and of a sweep over the ledger (expected 3 to 17 s).

## Relevant files and links

- Companion issue, the schedule and hook registration: https://github.com/IronbellyOrg/Coder/issues/545. In Coder the crontab is "managed: rewritten on every boot", so a hand-edited crontab is lost.
- `~/.claude/WORKER-CONTRACT.md` WC-16; `src/superclaude/cli/sweep/`; `src/superclaude/skills/sc-sweep-protocol/SKILL.md`; `src/superclaude/commands/sc/sweep.md`.
- `src/superclaude/hooks/` (existing Orca-aware hook to copy the method from: `require-orca-worktree-agent.sh`).
- Orca commands used: `orca orchestration run-list`, `run-show --id`, `worker-list --run --limit 100 --cursor`, `task-list --run`, `orca worktree list`.
- Work is in progress in worktree `/home/coder/workspaces/worktrees/IronClaude/run-ledger` (branch `ironbelly/run-ledger`).

## Done when

- The rebuild script exists with a regression test that fails if the rules break: a Run with a live worktree, a Run with only deleted worktrees (excluded), a Run with an unfinished Task, a Run created since the last build, `run_legacy_local`, and an Orca failure keeping the old ledger.
- Run once by hand against the real Runs it writes a ledger (3 at the time of measurement, or a few more with the Task and new-Run rules) and the rebuild time is reported.
- `/sc:sweep` takes its `--run` ids from the ledger, and a sweep over the ledger runs without the `no Run bound` error.
- The hook file is tested for what `run-create` gives it, then either shown to append a new Run id or dropped with the reason written down.
- No Run is deleted and `orca orchestration reset` is not run. The schedule and the hook registration are left to the Coder issue.

## Who it is for

The owner (ironbelly), through a worker agent. The Coder side (schedule) is handled in Coder#545.
