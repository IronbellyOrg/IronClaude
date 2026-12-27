# Codegraph grounding

## Run state

- index_state: fresh (status call: 7,060 files indexed, changes since index 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-26T22:54:30Z
- worktree_root: the checkout this package is in
- projectPath: same as worktree_root
- access: mcp
- token: none. Files that are not code (`.gitignore`, `.pre-commit-config.yaml`, Markdown) were read with Grep and Read.

## Resolved symbols

| Named in the source | Found at | How |
|---|---|---|
| command registrations | `src/superclaude/cli/main.py:644` (`main.add_command(evidence_group, name="evidence")`, the last one) | Grep |
| `*.zip` ignore rule | `.gitignore:150` | Grep |
| ignored evidence spool | `.gitignore:94` (`.dev/evidence/`) | Grep |
| large-file hook | `.pre-commit-config.yaml:30-31`, `--maxkb=1000` | Read |
| hook exclusions that name `.dev` paths | `.pre-commit-config.yaml:15`, `:22`, `:23`, `:24` (written as regular expressions, with `\.`) | Read |
| evidence limits | `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:17` (`LINE_LIMIT = 1000`), `:62` (`*.tsv`), `:65` (`CAPTURE_DIRS`) | Grep |
| secret scan | `src/superclaude/cli/evidence/secrets.py:211` (`sanitize`), `:238` (`redact`), `:81-87` (`Sanitized`: `sha256` of the output, `redactions: int | None`), `:235` (`None` when the input already holds the marker of line 61) | codegraph, Read |
| member-name safety rule | `safe_target`, `scripts/archive_format_bench.py:113` | codegraph_search |
| test that needs `.dev` files | `tests/test_precommit_evidence_exclusions.py:12`, `:13`, `:15` (folder paths as literals; file paths are built from them at lines 60-62) | Read |
| frozen records in `.dev` today | nine tracked `freeze.json` or `frozen.sha256` files (for example `.dev/issues/1104/research/freeze.json`, `.dev/eval-workspaces/screen-injection-1459/frozen.sha256`) and five tracked files under a `frozen/` folder | `git ls-files` |
| documentation index entry | `docs/developer-guide/documentation-index.md:37` (`dev-archive-format.md`) | Grep |

Not present today (new): `src/superclaude/cli/dev_archive/`, `tests/dev_archive/`, `docs/developer-guide/dev-archive.md`.

## Dependents

- `sanitize` has 4 callers (shown 4 of 4): `redact` (`src/superclaude/cli/evidence/secrets.py:238`), `sanitize` method (`src/superclaude/cli/evidence/spool.py:212`), the import in `spool.py`, and `_clean` (`tests/evidence/test_redaction.py:32`). The plan only calls `sanitize` and `redact`; it changes neither, so no caller needs an update.
- `src/superclaude/cli/main.py` gains one import and one registration; no existing registration changes.
- `.gitignore:150` and `.pre-commit-config.yaml:30-31`: the hook run and the ignore check of Task 4 are the dependents; the pre-push guard (`src/superclaude/hooks/scripts/launch-level-pre-push.sh:292`) refuses a governed push of the ignore change.
- Counts that size the tasks: 417 test files mention `.dev/`; 106 files under `tests/`, `scripts/` and `src/superclaude/hooks/` hold `.dev` as a quoted string of its own (a sign of a path built from pieces). Direct children with tracked files: `.dev/tasks/done` 249, `.dev/tasks/archive` 759, `.dev/reflect` 384, `.dev/archive` 11.

## Pre-check

- Gate (Wave 3): passed. 4 phases, tasks 1 to 11 contiguous, every `Depends on` names a lower task, every task has acceptance criteria, no checkbox or numbered line, every `P01` criterion is on a `Covers:` line and on no other line, `Start state:` bullets on Tasks 3, 4, 7 and 8.
- Checked at 2026-12-26 (index fresh; Grep and Read for the files that are not code): every existing file a task names exists (`src/superclaude/cli/main.py`, `src/superclaude/cli/evidence/secrets.py`, `scripts/archive_format_bench.py`, `.gitignore`, `.pre-commit-config.yaml`, `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py`, `docs/developer-guide/documentation-index.md`, `.dev/tasks/done-archive/INDEX.tsv`, `tests/test_precommit_evidence_exclusions.py`).
- Symbols resolve: `safe_target` (`scripts/archive_format_bench.py:113`), `sanitize` (`src/superclaude/cli/evidence/secrets.py:211`), `redact` (same file, line 238), `Sanitized.sha256` and `Sanitized.redactions` (lines 84 and 87).
- Dependents no task names: none found. The plan calls `sanitize` and `redact` and changes neither.
- Not checked by a run: that `git add --pathspec-from-file` is allowed by the executor's launch guard, and that `origin/integration` exists in the executor's checkout (the default of `--shared-ref`).
