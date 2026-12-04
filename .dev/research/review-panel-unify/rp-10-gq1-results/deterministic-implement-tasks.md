# Tasks: implement the deterministic changes (issue 1007)

Source of truth: `/home/coder/workspaces/worktrees/IronClaude/issue-1007/.dev/research/review-panel-unify/rp-10-gq1-results/deterministic-design.md` (read it first; section numbers below point into it). Repo root: `/home/coder/workspaces/worktrees/IronClaude/issue-1007`. Use `uv run` for Python. Run `make sync-dev` after any change under `src/superclaude/`. Never stage or commit anything (the person pushes). Do not touch `panel.py`, `review-tiers.default.json`, `contract.py`, `panel_lint.py`, the `review panel resolve` lines of `SKILL.md`, or the frozen decision rule.

## Constraints

- Contract 1.9.0 and the stable contract fields are unchanged; the default engine stays `legacy`.
- Shadow and legacy manifests must behave exactly as before.
- `SKILL.md` may change only inside section 4.3a (the shadow-confinement test enforces it).
- Only these files may change: `src/superclaude/cli/review/manifest.py`, `tests/review/test_review_manifest.py`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, `tests/cli/reflect/test_panel_engine.py`, and new files under `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/`.

## Task 1: the manifest gate (design section 1.1 to 1.3)

In `src/superclaude/cli/review/manifest.py`, function `advance_stage`, refuse advancing `collected` when `m["t2_engine_effective"] == "panel"` and the number of distinct `reviewer_id` values with a recorded `collected` attempt (any completion) is below `m["reviewers_resolved"]`. Raise `Invalid` with the fixed message of design section 1.2. Add the 7 tests of design section 1.3 to `tests/review/test_review_manifest.py`, in the style of the neighbouring tests.

Acceptance criteria:
- AC1: `advance_stage` on a panel manifest at state `dispatched` with `reviewers_resolved` 3 and no attempts raises `mf.Invalid` whose text contains `0 recorded, 3 resolved` and `--stage collected --reviewer-id`.
- AC2: the same manifest advances `collected` once all three reviewers have a `collected` attempt, including one recorded `failed` and one `timed_out`.
- AC3: shadow and legacy manifests advance `collected` with no attempts, and an identical replay of a committed `collected` stage on a panel manifest returns `False`.
- AC4: the CLI `superclaude review manifest advance --stage collected` exits non-zero and prints the message on a panel manifest with no attempts.
- AC5: `uv run pytest tests/review/test_review_manifest.py` and `uv run pytest tests/review` pass, and `make lint` is clean.

## Task 2: the skill text (design section 1.4 and 2.5)

In the panel block of `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (section 4.3a): replace rule (h) by the short pointer of design section 1.4 (it must name `--reviewer-id`, `--attempt-id 1` and `--completion`, both stages `dispatched` and `collected`, and that advancing `collected` is refused until every resolved reviewer has an attempt, a failed reviewer being recorded as failed; it must no longer say "before you advance `calibrated`"); remove rule (g) "Run to the end" entirely. Update `tests/cli/reflect/test_panel_engine.py`: the (h) test checks the new wording and the three flags on the manifest command; the (g) test becomes a test that the panel block carries no `(g) Run to the end` rule and still carries (h) and (f). Run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- AC1: the panel block contains `**(h) Record every attempt.**` with the pointer wording and does not contain `before you advance` and `calibrated` together in that rule.
- AC2: the panel block does not contain `Run to the end`, and the legacy and shadow part of `SKILL.md` is byte-identical to before (the shadow-confinement test passes).
- AC3: `uv run pytest tests/cli/reflect tests/review tests/skills/test_codegraph_adoption.py tests/unit/test_cli_install.py` passes, `make lint`, `uv run ruff format --check tests/cli/reflect/test_panel_engine.py tests/review/test_review_manifest.py src/superclaude/cli/review/manifest.py` and `make verify-sync` pass.

## Task 3: the Stop-hook guard and the runner (design section 2.2 to 2.4)

Create in `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/`: `stop-guard.sh` (design 2.2, both forms behind `GQ1_STOP_FORM`, default `json`; it allows the stop when the stdin JSON has a non-empty `background_tasks` array), `stop-guard-selftest.sh` (a bash test: feeds the guard a temporary output folder with neither file, with one file, with both, and with a non-empty `background_tasks` array; checks exit codes, stdout JSON or stderr text, the counter file, the log lines, the cap at 6 blocks, and that `stop_hook_active` in the input does not change the result), `run-set-h.sh` (design 2.4; copy `run-set-n.sh` as the base (it already exports `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0`); do not edit `run-set-n.sh`, `run-set.sh` or `run-set-u.sh`: scripts may be running), and `run-A-panel-trial-3.sh` (wrapper for set AH, 2 runs `h01`, `h02`, status `status-A-panel-trial-3.tsv`). Add the AH schedule to `gq2.py` (runs `h01`, `h02`, arm P) and treat AH like the other A-type sets in `check_run`. Do not start any Claude process; the selftest must not call `claude`.

Acceptance criteria:
- AC1: `bash stop-guard-selftest.sh` exits 0 and prints one PASS line per case.
- AC2: `bash -n` passes for `stop-guard.sh`, `run-set-h.sh` and `run-A-panel-trial-3.sh`; `uv run --frozen python -I gq2.py schedule AH` writes 2 rows.
- AC3: `run-set-h.sh` refuses to start (preflight) when the synced skill copy still has `(g) Run to the end`, and writes the hook settings into the sandbox `.claude/settings.json` before the sandbox snapshot, exports `GQ1_OUT`, `GQ1_STOP_FORM` and `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0`, and puts the number of guard blocks into each status line.
- AC4: the guard message text is exactly the one of design section 2.2.

## Task 4: final check

Run the full gate once: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/cli/reflect tests/review tests/skills/test_codegraph_adoption.py tests/unit/test_cli_install.py`, `bash .dev/eval-workspaces/tasklist-review-panel/20261202-gq1/stop-guard-selftest.sh`. Write the results to `.dev/research/review-panel-unify/rp-10-gq1-results/deterministic-implement-gate.txt` (the literal command outputs, last lines).

Acceptance criteria:
- AC1: every command above exits 0 and the file holds the literal tail of each output.
- AC2: `git status --short` lists changes only in the allowed files of the Constraints section plus the new harness files and the gate file.
