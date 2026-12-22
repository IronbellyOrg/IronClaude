---
topic: "Make IronClaude's ruff version follow one source shared with the Coder image, so local runs, pre-commit and CI format the same way; reformat the Markdown files the newer ruff flags and keep Markdown in scope"
domain: code
strategy: systematic
depth: quick
proposals_target: 2
handoff_target: none
created: 2026-12-22T01:57:30Z
---

# Seed Brief: ruff-one-version-source

## Problem Statement

IronClaude pins its own ruff (0.15.20) in three places while the Coder workspace image ships 0.17.7 and keeps moving (0.17.3, 0.17.6, 0.17.7 in two weeks). The two versions disagree on Markdown: 0.15.20 skips Markdown, 0.17.7 formats the Python code blocks inside it. A format check run in a workspace can therefore fail where CI passes, which stopped a `/sc:pr-submit` run on 2026-11-17. Nothing in this repository follows the Coder pin, so the problem comes back at every Coder bump.

## Known Context

- Pin sites today: `pyproject.toml:54` (`ruff==0.15.20` in the `dev` extra), `.pre-commit-config.yaml:130-134` (`rev: v0.15.20`, hook `ruff-format`, `files: ^(src|tests)/`, comment names a `quick-check.yml` that does not exist), `.github/workflows/test.yml:96-106` (installs `.[dev]`, runs `ruff check` and `ruff format --check` on `src/ tests/`). `uv.lock` is git-ignored, so it is not a pin site. `Makefile:50,55` run `uv run ruff` on the whole repo.
- Workspace ruff is `/usr/local/bin/ruff` 0.17.7. The Coder repository is private; IronClaude CI cannot read it without a credential.
- At 0.17.7: 6 Markdown files flagged under `src/ tests/` (the issue named 12; 6 no longer exist), plus `repro/boundary_fork_repro.py` (Python, flagged by both versions, outside CI scope) under `ruff format --check .`.
- Owner decision 2026-12-22 (chat, quoted): "618 - reformat the six markdown files then and proceed without excluding markdown files". Coordinator decision: also reformat `repro/boundary_fork_repro.py` (layout only). Reformat with the ruff version that becomes the single source.
- Out of scope: any edit to the private Coder repository; the result file only describes the matching Coder change.
- Detail: `.dev/brainstorms/20261222-015649-ruff-one-version-source/enrichment/codebase-context.md` and `.dev/issues/618/analysis/analyze-pyproject.md`.

## Constraints

- Markdown stays in the formatter's scope (no `exclude` for `*.md`).
- Exactly one place names the ruff version; every other consumer follows it (REQ-618001, REQ-618002).
- CI must run the same version as a current Coder workspace without a private-repository credential (REQ-618003).
- A contributor outside Coder must still get a working, same-version check (REQ-618003).
- The reformat is version-sensitive: it must be produced by the version that becomes the source, in the same change as the switch.
- The six Markdown files include installed skill and template files under `src/superclaude/`: edit `src/`, run `make sync-dev`, never stage `.claude/`. One edit changes template text (`{{SC_PLACEHOLDER:data_model_code}}` gets a space after the colon).
- Release order between the two repositories must be stated so CI and workspaces never disagree (REQ-618006).

## Success Criteria

- `ruff format --check src/ tests/` and `ruff format --check .` pass at the single source version, in a workspace without the dev extra and in CI.
- No second ruff version string remains in `pyproject.toml`, `.pre-commit-config.yaml` or `test.yml`; the stale "must equal" comments are gone or true.
- The six Markdown files and `repro/boundary_fork_repro.py` are reformatted; tests and `make verify-sync` still pass.
- Docs (CONTRIBUTING, workflows README, the VG-4 line in the pr-submit skill) say which version applies, how CI learns it, what an outside contributor gets, and which repository changes first on a Coder bump.

## Enrichment Context

Codebase (quality_tier fallback_1: hand analysis with git, Grep, Read; full text in `enrichment/codebase-context.md`): all pin sites are in `pyproject.toml`, `.pre-commit-config.yaml` and `.github/workflows/test.yml`; CI runs only `src/ tests/`, `make lint` and `make format` run the whole repo; 0.15.20 never looks at Markdown, 0.17.7 flags 6 Markdown files. Research: skipped (`--no-research`).

## Open Questions

- Which single source: the ruff on PATH with no pin at all, or one version file in IronClaude (for example `.ruff-version`) that Coder's Renovate or release process updates? The 2026-12-09 claim comment records the owner's choice of one Coder-derived version file; this was not verified here.
- How do CI, pre-commit and `make` consume that source (version-file support of the ruff setup action, `uvx ruff@<version>`, a local pre-commit hook), and what does the `dev` extra do with ruff (drop it, or keep an unpinned entry)?
- Which repository changes first on a Coder bump, and is a contract check needed to catch the gap (CI at the new version while workspaces still have the old one)?
- Does `make lint` / `make format` (whole repo) stay as they are once `repro/boundary_fork_repro.py` is reformatted?
