# Codegraph grounding

## Run state

- index_state: stale (the status call listed files pending sync after the branch was fast-forwarded, and "Changes since index: unknown")
- checked_at: 2026-12-26T22:12:55Z
- worktree_root: the checkout this package is in
- projectPath: same as worktree_root
- access: mcp listed, not used
- token: graph:stale. Every lookup below used Grep and Read.

## Resolved symbols

| Named in the source | Found at | How |
|---|---|---|
| command registrations | `src/superclaude/cli/main.py:583-644`, 16 `main.add_command` lines, last is `evidence_group` at 644 | Grep, Read |
| `*.zip` ignore rule | `.gitignore:150` (`*.tar.gz` at 149) | Grep |
| large-file hook | `.pre-commit-config.yaml:30-31`, `--maxkb=1000` | Grep |
| evidence limits | `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:17` (`LINE_LIMIT = 1000`), `:18` (`BYTE_LIMIT = 200000`), `:62` (`*.tsv` is a generated name), `:65-66` (`CAPTURE_DIRS`, `CAPTURE_NAMES`) | Read |
| secret scan inside the installed package | `src/superclaude/cli/evidence/secrets.py:211` (`sanitize`), `:238` (`redact`) | Grep |
| ignore-rule push refusal | `src/superclaude/hooks/scripts/launch-level-pre-push.sh:292` | Grep |
| test that needs `.dev` files | `tests/test_precommit_evidence_exclusions.py:12`, `:13`, `:15`, `:62` | Grep |
| member-name safety rule | `safe_target` in `scripts/archive_format_bench.py` | Read earlier in this session |
| existing archives | `.dev/tasks/done-archive/` (seven `.tgz`, `INDEX.tsv`, `README.md`) | Read |

Not present today (new): `src/superclaude/cli/dev_archive/`, `tests/dev_archive/`, `docs/developer-guide/dev-archive.md`.

## Dependents

- `src/superclaude/cli/main.py` is changed by one added import and one added registration; no existing registration changes.
- `.gitignore:150` and `.pre-commit-config.yaml:30-31`: the hook run and the ignore check of Task 3 are the dependents; the pre-push guard refuses a governed push of the ignore change.
- `scripts/worktree_cleanup.py` has its own secret scan (`file_has_secret`, line 2901); it is not imported, because `scripts/` is not part of the installed package.

## Pre-check

- Checked at 2026-12-26 with Grep and Read (index stale): 9 tasks; every existing file a task names exists (`src/superclaude/cli/main.py`, `src/superclaude/cli/evidence/secrets.py`, `scripts/archive_format_bench.py`, `.gitignore`, `.pre-commit-config.yaml`, `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py`, `docs/developer-guide/documentation-index.md`, `.dev/tasks/done-archive/INDEX.tsv`, the three kept `.dev` paths, `.dev/archive`).
- Symbols resolve: `safe_target` (`scripts/archive_format_bench.py:113`), `sanitize` (`src/superclaude/cli/evidence/secrets.py:211`), `redact` (same file, line 238).
- Dependents no task names: none found. `main.py` gains one registration; nothing imports the new package yet.
- Gate (Wave 3): passed. 4 phases, tasks 1 to 9 contiguous, every task has acceptance criteria, no checkbox or numbered line, every P01 item is on a Covers line, Start state bullets on Tasks 2, 3 and 6.
