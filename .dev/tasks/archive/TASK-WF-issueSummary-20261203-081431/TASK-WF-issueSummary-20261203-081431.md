---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-081431
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Coordinator startup loads Orca's orchestration guide at run time (issue 785)

Source: ./source.md
Goal: A coordinator session reads the running Orca's orchestration guide with `orca skills get orchestration` before its first worker start, refuses to dispatch when that read fails or is blank, lets the worker contract and the approved plan override the guide, and keeps no copy of the guide in the repository; the Coder launch-prompt change is handed over as a drafted follow-up.

## Constraints

- No copy, excerpt or paraphrase of Orca's guide is stored anywhere under `src/superclaude/skills/sc-coordinator-protocol/` or `tests/`; the guide text lives only in the loader's standard output at run time.
- The skill directory name and wave-0 filename are provisional until issue 782 (skill layout) lands; follow the layout of `src/superclaude/skills/sc-sweep-protocol/SKILL.md` (frontmatter, `## Boundaries`) and the `refs/` convention of `src/superclaude/skills/sc-workflow-protocol/`. The refusal code `E-COORD-NO-GUIDE` is provisional until issue 783 (STOP codes) names its row.
- Do not edit `src/superclaude/core/WORKER-CONTRACT.md` or `src/superclaude/hooks/scripts/launch-level-guard.sh`. Whether the guard accepts `orca skills get` for a standing coordinator is unverified (the coordinator is not a claim-launched session); the skill records it as an open check.
- Do not add a coordinator command, Run startup logic (issue 786) or per-step verb lists (issue 787). Out of scope for this issue.
- Do not touch the Coder repository, and do not create or comment on a GitHub issue: the follow-up is drafted as a file for the coordinator to file.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.

## Phase 1: Guide loader

## Task 1: Add the guide loader script

Create `src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh` (bash, `set -u -o pipefail`, executable). It runs `orca skills get orchestration` under `timeout 60`, captures standard output in a shell variable (never a file in the repository or in `/tmp`), and:

- exits 0 and prints the captured guide to standard output only when the command exited 0 and the output holds at least one non-whitespace character;
- exits 3 and prints `E-COORD-NO-GUIDE: command failed (exit <n>)` to standard error when the command is missing, times out or exits non-zero;
- exits 4 and prints `E-COORD-NO-GUIDE: empty guide text` to standard error when the command exits 0 with empty or whitespace-only output.

The script contains no guide text, takes no arguments and runs no other `orca` verb.

Acceptance criteria:
- `src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh` exists, is executable and contains the single `orca skills get orchestration` call and the two refusal messages above.
- Running it with a fake `orca` that prints text exits 0 with that text on standard output; with a failing or blank fake it exits 3 or 4 with the matching `E-COORD-NO-GUIDE:` line on standard error and nothing on standard output (checked by Task 3).

## Phase 2: Startup skill and precedence

## Task 2: Add the coordinator skill with a wave-0 load step and the precedence rule

Depends on: Task 1

Create `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` with frontmatter (`name: sc:coordinator-protocol`, a one-line `description`, `allowed-tools` limited to `Bash(bash ~/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh:*)` and `Read`) and a numbered-wave body whose first wave is Wave 0, followed by a placeholder-free `## Boundaries` section. Create `src/superclaude/skills/sc-coordinator-protocol/refs/wave-0-load-orchestration.md` holding the Wave 0 rules:

- Wave 0 runs `load-guide.sh` once, before any Run lookup, `task-create`, `worker-start` or `dispatch`; every later wave states that it starts only after Wave 0 succeeded.
- Exit 3 or 4 stops startup: the coordinator dispatches nothing, reports `E-COORD-NO-GUIDE` and the reason to the person (L5 of `WORKER-CONTRACT.md` section 4), and does not retry in a loop.
- On success the coordinator follows the guide's supervised loop, task-spec requirements and completion accounting, and keeps the text in context only; it never writes it to a file.
- Precedence: `src/superclaude/core/WORKER-CONTRACT.md` (installed as `~/.claude/WORKER-CONTRACT.md`) and the approved plan override any broader permission in the guide. The ref names the three rules that must survive a guide update: the `Run rule` (reuse the project's one Run; never `run-create` on the guide's example), `WC-8`/`WC-13` (no `worker-start`, `dispatch` or `task-create` from a worker, no worker fan-out), and the closed per-step verbs the plan allows.
- Open check, recorded as UNVERIFIED: whether `launch-level-guard.sh` accepts `orca skills get` for a standing coordinator.

The ref quotes no sentence of Orca's guide.

Acceptance criteria:
- `SKILL.md` and `refs/wave-0-load-orchestration.md` exist under `src/superclaude/skills/sc-coordinator-protocol/`; Wave 0 is the first wave and the first Bash call it names is `load-guide.sh`.
- The ref contains the strings `E-COORD-NO-GUIDE`, `Run rule`, `WC-8` and `WC-13`, each of which exists in `src/superclaude/core/WORKER-CONTRACT.md` (checked by Task 4).
- `make sync-dev` copies the skill to `.claude/skills/sc-coordinator-protocol/` and `make verify-sync` passes; nothing under `.claude/` is staged.

## Phase 3: Tests

## Task 3: Test the loader's success and fail-closed behavior

Depends on: Task 1

Create `tests/skills/test_coordinator_guide_load.py`, following `tests/skills/test_closeout_protocol.py`: a fake `orca` script first on `PATH` inside a pytest `tmp_path`, `HOME` pointing into it, no network. Cases: a nonempty guide passes through unchanged (exit 0); the fake exits 1 (exit 3); the fake is absent from `PATH` (exit 3); the fake sleeps past a shortened timeout if the script reads an override from `LOAD_GUIDE_TIMEOUT` (exit 3; add that one environment variable to the script only if needed for the test); empty output (exit 4); whitespace-only output (exit 4); and in every case no new file appears in the working directory and standard output is empty on a refusal.

Acceptance criteria:
- `uv run pytest tests/skills/test_coordinator_guide_load.py -v` passes with at least six cases covering success, non-zero exit, missing command, empty output and whitespace-only output.
- A refusal case asserts the `E-COORD-NO-GUIDE:` line is on standard error, standard output is empty, and the temporary working directory holds no new file.

## Task 4: Test startup ordering, precedence and the absence of a vendored guide

Depends on: Task 2, Task 3

Create `tests/skills/test_coordinator_startup_contract.py` that reads the skill files as text and checks, with `SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-coordinator-protocol"`:

- Ordering: in `SKILL.md` the wave headings are numbered from Wave 0 with no gaps; the Wave 0 section names `load-guide.sh`; every occurrence of `worker-start`, `task-create`, `dispatch` or `run-create` in the skill files sits in a wave after Wave 0 or inside a sentence that forbids it before Wave 0.
- Refusal: the ref says exit 3 and exit 4 dispatch nothing and report `E-COORD-NO-GUIDE`.
- Precedence, with a fixture guide that grants helper fan-out and a `run-create` example (a plain string in the test, never saved under `src/`): the ref states that the contract and the plan win, and each of `Run rule`, `WC-8` and `WC-13` named in the ref is found as a heading or rule label in `src/superclaude/core/WORKER-CONTRACT.md`.
- No vendored guide: no file under the skill directory is named `*orchestration*`, none exceeds 200 lines of guide-like text, and none contains the guide's role headings `Handoff owner` or `Classify the role`; no file under `tests/skills/fixtures/` was added for this issue that holds the guide.
- Dual-surface rule: `grep`-style check that no skill file points at a `src/superclaude/` path, as `CLAUDE.md` requires for installed primitives.

Acceptance criteria:
- `uv run pytest tests/skills/test_coordinator_startup_contract.py -v` passes and fails when Wave 0 is moved after a `worker-start` mention, when `E-COORD-NO-GUIDE` is removed from the ref, or when a file containing `Handoff owner` is added to the skill directory (each checked once by temporarily editing a copy in the test through `tmp_path`, not the real files).
- `uv run pytest tests/skills -q` passes with the two new files added, and `uv run pytest tests/skills/test_worker_contract.py -q` still passes unchanged.

## Phase 4: Launch-prompt coverage

## Task 5: Draft the Coder launch-prompt follow-up

Depends on: Task 2

Write `./artifacts/coder-launch-prompt-followup.md` in this package: a ready-to-file issue body for the Coder repository that asks `templates/VSCode-AIDev02/image/bin/coordinator-ensure` to make the coordinator's launch prompt call the `sc-coordinator-protocol` skill first (so Wave 0 runs), states that a launch prompt that skips the skill leaves the guide unloaded, links issue 785 on `IronbellyOrg/IronClaude`, and says the Coder file path comes from the issue comment of 2026-12-02 and was not checked from this repository. It follows `~/.claude/ISSUE-HANDOFF.md` section headings (read the template, fill every section in this file). The worker does not file it: the coordinator does.

Acceptance criteria:
- `./artifacts/coder-launch-prompt-followup.md` exists, fills every section of the handoff template, names the skill `sc-coordinator-protocol`, and carries no `.claude/` path as something to stage.
- The final chat report and the result file list this path and say the follow-up is drafted, not filed.
