---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-createTheSmalles-20261201-211829
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Restore the command opening delimiter with a live-folder guard

Source: ./source.md
Goal: Both agent command copies start with valid frontmatter, keep their existing name and body bytes, and a permanent test detects any future distributable command missing its opening delimiter.

## Constraints

- Deliver only `src/superclaude/commands/agent.md`, `plugins/superclaude/commands/agent.md` and new `tests/commands/test_frontmatter_delimiters.py`. Do not alter other product, test, settings or installed files. Generated `.claude/` changes come only from the required repository `make sync-dev`; never stage `.claude/` mirrors.
- Existing runtime discovery evidence is recorded in `./artifacts/runtime-evidence.md`: production client2.1.333 initialization preserves `sc:agent` before/after and changes its fallback description to the intended metadata description, with the same valid control. This is not controller execution, a model test, all-field validation or plugin-installed namespace proof. Do not repeat live client/model tests, install commands or weaken confinement.
- The prior denied namespace probe and combined bare/restricted attempt remain failed/inconclusive historical evidence, not the basis for repair. No new diagnosis is needed to create a plan from the supported normal-discovery comparison.
- Reuse the current installer convention `src/superclaude/cli/install_commands.py:_EXCLUDE_FILES` (`README.md`) and `glob("*.md")`. No new YAML parser/framework, dependency, source-folder allowlist, command rename or unrelated metadata cleanup.
- No dependency download, install, setup or environment synchronization. Existing `/opt/uv/tools/superclaude/bin/python` was verified to contain pytest, yaml and superclaude; `/usr/bin/python3` lacks them. Use the existing environment through UV with the explicit offline/no-project/no-managed-python command below. Stop and report a missing dependency instead of installing it.
- No git staging/commit/push/PR/claim/issue write/merge or worktree/worker creation in the implementation worker; coordinator handles authorized staging of `.dev/tasks` and any later outward decisions. Other diagnostic outputs and shared counter remain untouched.
- If the guard, related tests or synchronization exposes an unrelated defect, preserve exact file names, exit status and failure output under `./artifacts/` and report to the coordinator; do not silently repair out-of-scope files or label a failing check passed.

## Phase 1: Add the failing command-header regression

## Task 1: Add a dynamic opening-delimiter test and record the failure

Create only `tests/commands/test_frontmatter_delimiters.py`, following `tests/commands/test_closeout_command.py` and `tests/commands/test_routing_plugin_parity.py` for repository-root `Path` resolution and plain pytest assertions. Reuse `_EXCLUDE_FILES` from `superclaude.cli.install_commands` rather than maintaining a separate exclusion list. Enumerate the actual `src/superclaude/commands/*.md` files inside the test, filter using that installer convention, assert eligible commands exist, and report every path whose text does not start with `---` followed by newline. Do not restrict enumeration to known filenames or parse the full YAML document.

The source and plugin header correction belongs to Task2; leave both malformed originals unchanged during this task so the permanent regression itself supplies the required failure-before evidence. Fold current-folder discovery into this deliverable: if present, the same dynamic scan includes `spec-panel-armb.md`, `spec-panel-diffgate.md`, `spec-panel-ledger.md`, `spec-panel-ponytail.md` and `spec-panel-stoprule.md`. These five were absent at planning time; their absence is not a blocker, and #877 is not a prerequisite.

Acceptance criteria:
- The new runnable pytest test reads the live folder dynamically, skips README using the existing installer exclusion, fails non-vacuously on missing opening delimiters, and does not invoke or install a command. The installer and its other consumers remain unchanged.
- Run `PYTHONPATH=src uv run --offline --no-project --no-managed-python --python /opt/uv/tools/superclaude/bin/python python -m pytest tests/commands/test_frontmatter_delimiters.py -q` before editing either command header. Save complete output and exit status in `./artifacts/t1-red.txt`; an assertion failure identifying current `agent.md` is the expected checkpoint, not an infrastructure/import failure.
- Record any other named command failures and stop for coordinator scope resolution before fixing files beyond the two agent copies. Record present/absent status of each of the five named spec-panel variants in `./artifacts/t1-variants.txt`; any present variant is subject to the same new guard, not a separate optional allowlist.
- Read `./artifacts/runtime-evidence.md` and retain its observed name/description/control comparison in the implementation evidence; do not replace it with a mock parser, startup banner or a new live-session test. Task1 completes with the intended red regression and source/plugin originals unchanged; final green behavior is Task2.

## Phase 2: Restore only the missing delimiter and synchronize development copies

## Task 2: Prepend the delimiter to both copies and prove the regression passes

Depends on: Task 1

Prepend exactly `---` plus one LF byte to `src/superclaude/commands/agent.md` and `plugins/superclaude/commands/agent.md`. Preserve every original byte after that prefix, including `name: sc:agent`, description, remaining metadata, closing delimiter and command body. Use the initial contents captured before edits or the unchanged baseline at commit `3773751b7ab0de2d1d9b35856b7c1bc168d94258` for the byte comparison. Do not modify `src/superclaude/cli/install_commands.py`, any other command or a real installed command.

Run the focused and related test commands below with the same existing offline environment, then repository `make sync-dev` and `make verify-sync` (M-01: Makefile309 runs bare `uv run python -c` inside `verify-sync`, so it is not shell-only; use the constrained invocation in Task2 acceptance). The sync target deliberately creates/updates generated project skill/agent/command/hook/template mirrors; it must not be replaced with manual `.claude/` edits. Final whole-plan review and archive are executor-owned, not another verification-only task.

Acceptance criteria:
- For each of the two corrected command files, a byte check proves `updated_bytes == b"---\n" + original_bytes`, and the two corrected copies agree. Record both checks in `./artifacts/t2-byte-check.txt`. No body/name/metadata rewrite is accepted as a delimiter-only correction.
- Repeat the focused command from Task1 and save output/status in `./artifacts/t2-green.txt`; it exits0. Then run `PYTHONPATH=src uv run --offline --no-project --no-managed-python --python /opt/uv/tools/superclaude/bin/python python -m pytest tests/commands tests/cli/test_how_we_work_install.py -q`, saving actual results in `./artifacts/t2-related.txt`. Preserve failures rather than silently broadening repairs.
- M-01: Before `make verify-sync`, preflight that `/opt/uv/tools/superclaude/bin/python` exists and is executable; if absent, STOP and report, never create or install it. Then run `PYTHONPATH=src UV_NO_SYNC=1 UV_OFFLINE=1 UV_PYTHON_DOWNLOADS=never UV_PROJECT_ENVIRONMENT=/opt/uv/tools/superclaude uv run python -c "from superclaude.cli.install_hooks import _FRESHNESS_SCRIPTS"` with stderr visible and saved; a failed import must STOP, since the Makefile hides that stderr and it would look like registration drift. Run `make sync-dev`, then `PYTHONPATH=src UV_NO_SYNC=1 UV_OFFLINE=1 UV_PYTHON_DOWNLOADS=never UV_PROJECT_ENVIRONMENT=/opt/uv/tools/superclaude make verify-sync`, retaining their outputs/statuses in `./artifacts/t2-sync.txt` and `./artifacts/t2-verify-sync.txt`; verification exits0. The generated project `.claude/commands/sc/agent.md` matches corrected source, but no `.claude/` mirror is staged and the real global installed command/settings remain untouched.
- Re-evaluate the live-folder guard after synchronization, including any of the five named spec-panel variants that are now present. A later merged #877 file is covered automatically by the same guard. Do not claim absent variants were tested.
- The complete tracked product diff is the two one-line prefix additions plus the new regression file, with package-local evidence retained. Existing runtime evidence still supports same-name discovery and intended description parsing only; no operational controller execution or model call is claimed. Any unsatisfied acceptance criterion stays explicitly blocked for the coordinator.
