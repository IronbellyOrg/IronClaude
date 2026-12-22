# Merge Execution Log

## Metadata
- Base: Variant 1 (opus:architect)
- Executor: merge-executor agent
- Changes applied: 6 of 6
- Status: success
- Timestamp: 2026-12-22T02:13:15Z
- Output: /home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/brainstorms/20261222-015649-ruff-one-version-source/adversarial/merged-output.md
- Renumbering (base to merged): REQ-1 to REQ-1; new REQ-2 (launcher, Change 1); REQ-2 to REQ-3; REQ-3 to REQ-4; REQ-4 to REQ-5; REQ-5 to REQ-6; REQ-6 to REQ-7; REQ-7 deleted (Change 2); REQ-8 to REQ-8; REQ-9 to REQ-9; new REQ-10, REQ-11, REQ-12 (Change 5); REQ-10 to REQ-13.
- Status markers: validation lines use the words PASS/FAIL in place of the template's check-mark symbols.

## Changes Applied

### Change 1: One validated launcher, `scripts/ruff.sh`
- **Status**: Applied
- **Source**: Variant 2, REQ-2 "Wrapper" and section "How CI, pre-commit and make consume the version"
- **Target**: Base, Decision summary, REQ-2 to REQ-6 (merged REQ-2 to REQ-7), REQ-9(a) and (b), section "How CI, pre-commit and make consume the version"
- **Before**: Every consumer ran `uvx "ruff@$(cat .ruff-version)"` inline (CI steps, `RUFF := uvx ruff@$(shell cat .ruff-version)`, a `bash -c` hook entry, test command lists built from `RUFF_VERSION`); nothing validated the file.
- **After**: New REQ-2 Launcher (V2 REQ-2 text: repo root from script path, whitespace strip, exit 2 unless `^[0-9]+\.[0-9]+\.[0-9]+$`, `exec uvx "ruff@${version}" "$@"`). CI steps, `RUFF := scripts/ruff.sh`, hook `entry: scripts/ruff.sh format --force-exclude` with `language: system` and the base `files:` regex, and test command lists `[str(REPO_ROOT / "scripts" / "ruff.sh"), "check", ...]` all call it. Decision summary and section 3 intro state the one exception: the `/sc:pr-submit` VG-4 text keeps the inline `uvx` form with its fallback. Consistency edits made under this change so no statement contradicts the launcher: section 4 (bash needed for the launcher; CONTRIBUTING names the launcher form), section 5 step 1 and the disagreement-window gate bullet, base REQ-8 and REQ-10 format commands (plan rationale: the launcher replaces "about ten hand-written copies"), and base risk 3 (Windows note now covers the launcher, as the plan's Change 1 risk says). `REPO_ROOT` already exists in both test files (`tests/cli/eval/test_claude_process_adapter.py:59`, `tests/cli/eval/test_ban_import_rule.py:34`, read 2026-12-22).
- **Provenance tag**: `<!-- Source: Variant 2 (sonnet:refactorer), REQ-2 "Wrapper" — merged per Change #1 -->` plus `Base (original, modified) ... per Change #1` tags on each touched block
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 2: Remove the guard test
- **Status**: Applied
- **Source**: Variant 1 (base), REQ-7; Variant 2 has none
- **Target**: Base, REQ-7 and the "Contract check" paragraph
- **Before**: Base REQ-7 added a new test file with three asserts; the Contract check paragraph cited it as the in-repository guard; base REQ-10's pytest list ran it.
- **After**: REQ-7 deleted and requirements renumbered (see Metadata). The Contract check paragraph is kept (it also states that no cross-repository check exists and points to the Coder build check); only its guard sentence is replaced. The plan's wording "the grep checks in REQ-1 to REQ-5" uses base numbering; after renumbering the same five grep checks are merged REQ-1 and REQ-3 to REQ-6 (REQ-2 is the launcher, whose check is not a grep), so the sentence reads "The grep checks in REQ-1 and REQ-3 to REQ-6 keep the one copy single." The test file was removed from the verification pytest list (merged REQ-13). No mention of the deleted test remains in the merged file (Grep for `guard`, `test_ruff_version_source`: 0 hits).
- **Provenance tag**: `<!-- Source: Base (original, modified) — sentence on the in-repository test replaced per Change #2 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 3: Docs and skill edits, in the right order
- **Status**: Applied
- **Source**: Variant 2, REQ-7 ordering sentence, REQ-9(c), Risks ("Skill edit and reformat touch the same file")
- **Target**: Base, REQ-8 and REQ-9
- **Before**: REQ-8 gave no order between the SKILL.md text edit and the reformat; REQ-9 missed `docs/developer-guide/test-suite-and-ci.md:55`.
- **After**: REQ-8 opens with "apply every docs and skill text edit (REQ-9) before running the reformat, so the final bytes are formatted". REQ-9 gains (d): `docs/developer-guide/test-suite-and-ci.md:55` names `scripts/ruff.sh check src/ tests/` and `scripts/ruff.sh format --check src/ tests/`; the REQ-9 check gains `grep -n 'scripts/ruff.sh' docs/developer-guide/test-suite-and-ci.md`. REQ-9(c) keeps the base fallback word for word and adds "it does not call `scripts/ruff.sh`". Line 55 of that doc was read on 2026-12-22 and is the `lint` row naming `ruff check src/ tests/`.
- **Provenance tag**: `<!-- Source: Base (original, modified) — base REQ-8 ... "edit first, format last" ordering added per Change #3 -->` and the REQ-9 tag citing Change #3 (C-005, C-008)
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 4: Offline first-use risk and cache pre-warm
- **Status**: Applied
- **Source**: Variant 2, Risks and open items ("`uvx` needs the package index")
- **Target**: Base, Risks and open items item 2; section "Out of scope and the matching Coder change"
- **Before**: Risk 2 named the PyPI outage and offline contributors only.
- **After**: Risk 2 gains one sentence (open pre-warm question, no PATH fallback); section 6 gains one bullet asking whether the Coder image should pre-warm the uv cache with the `.ruff-version` release.
- **Provenance tag**: `<!-- Source: Variant 2 (sonnet:refactorer), Risks and open items ("`uvx` needs the package index") — merged per Change #4 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 5: Requirements the debate added
- **Status**: Applied
- **Source**: Debate transcript, "Items the advocates added that no diff point named" (1) to (4) and the A-002 discussion
- **Target**: Base, Requirements (after REQ-9) and Risks
- **Before**: Section did not exist.
- **After**: REQ-10 Decision record holds (a) the choice and reason in the pull request body and result file for REQ-618001, (b) `uv.lock` untracked (`.gitignore:176`, `:229`) for REQ-618002, (c) six of the twelve named files gone and the seven-path reformat set for REQ-618004. REQ-11 updates the docstring at `src/superclaude/pr_submit/fsm.py:551` to name the REQ-9(c) VG-4 command. REQ-12 puts the REQ-618005 literal-command statement in the REQ-9(a) contributor docs (the plan says only "in the docs"; CONTRIBUTING was chosen because REQ-9(a) already edits its pre-PR block). New risk 8 records the A-002 point. Each new requirement got a Check line in the base's format, derived only from the plan item. Facts re-read on 2026-12-22: `.gitignore` lines 176 and 229 both read `uv.lock`, `git ls-files uv.lock` prints nothing; `fsm.py:551` names `uv run ruff format --check`; the directories `src/superclaude/skills/sc-cli-portify-protocol/refs/`, `src/superclaude/skills/sc-roadmap-protocol/refs/` and `tests/roadmap/fixtures/recurrence` do not exist. The transcript has a conflict on item (c) (V1 advocate: six missing; V2 advocate: five "already pass"); the plan says six, and the missing directories confirm it.
- **Provenance tag**: `<!-- Source: Debate transcript, ... — merged per Change #5 (a), (b), (c) -->`, `... per Change #5 (d)`, `... per Change #5 (e)`, `... per Change #5 (Risks target)`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 6: Fix the base's own contradicting check
- **Status**: Applied
- **Source**: Variant 2, REQ-5 check form; quantitative layer (quant.json) contradiction
- **Target**: Base, REQ-4 check (merged REQ-5)
- **Before**: "`grep -n 'ruff' .github/workflows/test.yml` shows only lines that contain `.ruff-version`", which the kept step names "Run ruff linter" and "Check ruff formatting" break.
- **After**: "`git grep -nE '^\s+(uvx )?ruff ' .github/workflows` prints nothing and `grep -c 'scripts/ruff.sh' .github/workflows/test.yml` prints `2`." Today the first command hits exactly `test.yml:102` and `:106`; `.github/workflows/README.md` lines 20, 55, 58, 61 do not match the pattern (line 20 starts with "- `ruff", lines 55-61 start at column 0), so after the change it prints nothing.
- **Provenance tag**: `<!-- Source: Base (original, modified) — ... check replaced per Change #6 (Variant 2 REQ-5 check form) ... -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Changes NOT made (plan table, respected)
- Unpinned `ruff` in the `dev` extra: not added (merged REQ-3 keeps base text).
- Leaving the two `tests/cli/eval` tests unchanged: not done (merged REQ-7 edits them, now to the launcher).
- Hook without `--force-exclude`: not done (hook entry keeps the flag).
- VG-4 hard-coded to `scripts/ruff.sh`: not done (REQ-9(c) keeps the fallback).
- Coder follows the file "by hand or by Renovate": not done (base build-time assertion kept).
- Targeted tests only in verification: not done (merged REQ-13 keeps `make test` and the frozen-scorer status check).
- `language: script` plus `types_or`: not used (hook keeps `language: system` and the `files:` regex).

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: PASS. One H1 followed by seven H2 sections, no H3 or deeper, no skipped level (0 gaps).
- Section ordering: PASS. The base order is kept (Decision summary, Requirements, How CI..., Contributor outside Coder, Release order, Out of scope and Coder change, Risks), so the base's ordinal section references ("section 3", "section 5", "section 6", "sections 2 to 4") still point at the same content.
- Document flow: PASS. YAML frontmatter with the six requested keys is at the very top, then the four provenance header comments, then the requested H1. Every section or significant block carries a `<!-- Source: ... -->` tag (34 tags).

### Internal References
- Total references: 74 (59 REQ-n cross-references, excluding the 13 definitions; 15 section references). Issue criteria REQ-618001 to REQ-618005 (9 mentions) are external and not counted.
- Resolved: 74 (every REQ-n is within REQ-1 to REQ-13, all defined; every section number is within 1 to 7)
- Broken: 0

### Contradiction Re-Scan
- New contradictions introduced: 0
- Details (pairs checked):
  - Consumer table vs REQ-5 check: the table gives two CI commands, both `scripts/ruff.sh`; the check expects `grep -c 'scripts/ruff.sh'` = `2` and no line starting with `ruff ` or `uvx ruff `. Consistent.
  - Hook YAML vs REQ-4 check: the new hook text contains none of `ruff-pre-commit`, `quick-check`, `v0.15`. Consistent.
  - Hook YAML vs the `--force-exclude` paragraph and the Changes NOT made table: entry keeps `--force-exclude`, `language: system`, base `files:` regex. Consistent.
  - Launcher vs inline `uvx`: the inline `uvx "ruff@$(cat .ruff-version)"` form appears only in three places, all describing the `/sc:pr-submit` VG-4 exception (Decision summary, REQ-9(c), section 3 intro); every other consumer statement (table, REQ-5, REQ-6, REQ-7, hook, section 4, section 5, risk 3) names `scripts/ruff.sh`.
  - REQ-9(c) fallback vs REQ-11 docstring vs REQ-12: the docstring names the REQ-9(c) pair including the `uv run ruff` fallback; REQ-12's grep for `uv run ruff format --check` targets CONTRIBUTING.md only. Consistent.
  - REQ-10(c) vs REQ-8 and REQ-13: six Markdown files plus `repro/boundary_fork_repro.py` = the seven REQ-8 paths; REQ-13's "7 on `.`" matches. Consistent.
  - Base risk 1 (direction) kept word for word; base UNVERIFIED markers kept (preamble, risk 1, risk 3, the `pull_request` checkout, the Coder precedent and visibility).

## Summary
- Total changes planned: 6
- Successfully applied: 6
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
