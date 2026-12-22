# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (opus:architect), file `variant-1-opus-architect.md`
- Incorporating strengths from: Variant 2 (sonnet:refactorer) and from points the debate added (see Change 5)
- Planned changes: 6
- Risk level: Medium (overall; Change 1 touches every consumer of the version)

## Planned Changes

### Change 1: One validated launcher, `scripts/ruff.sh` (from Variant 2)
- **Source**: Variant 2, REQ-2 and "How CI, pre-commit and make consume the version"
- **Target**: Base, Decision summary, REQ-2 to REQ-6, REQ-9(a) and (b), section "How CI, pre-commit and make consume the version" (restructure)
- **Rationale**: Debate scoring matrix C-001, winner V2 at 65%; both advocates agreed. It replaces about ten hand-written copies of `uvx "ruff@$(cat .ruff-version)"` and rejects a malformed `.ruff-version` with exit 2 (V1's advocate conceded V1 never validates the file).
- **Integration point**: New requirement "Launcher": `scripts/ruff.sh` (mode 755, `set -euo pipefail`) reads `.ruff-version`, fails with exit 2 unless it matches `^[0-9]+\.[0-9]+\.[0-9]+$`, then runs `exec uvx "ruff@${version}" "$@"`. CI steps become `scripts/ruff.sh check src/ tests/` and `scripts/ruff.sh format --check src/ tests/`; `Makefile` gets `RUFF := scripts/ruff.sh`; the hook becomes `repo: local`, `language: system`, `entry: scripts/ruff.sh format --force-exclude`, base `files:` regex kept (this keeps base's `--force-exclude`, C-004, and drops its `bash -c`); the two `tests/cli/eval` files call the wrapper path. The `/sc:pr-submit` skill text does NOT call the wrapper (Change 3 keeps the fallback).
- **Risk**: Medium: one more file in the version path; the wrapper itself is a bash script (the Windows note in base risk 3 now covers the wrapper too).

### Change 2: Remove the guard test (base weakness; no variant needed)
- **Source**: Variant 1, REQ-7 (base), judged against Variant 2, which has none
- **Target**: Base, REQ-7 and the "Contract check" paragraph (delete)
- **Rationale**: C-006 was unresolved in the debate (50%), and both advocates and the diff analysis (U-004) say the test is beyond what issue 618 asks. The wrapper (Change 1) plus the grep checks in each requirement's acceptance line keep "one place" verifiable without a new test file. Scope discipline applies.
- **Integration point**: Delete REQ-7 and renumber; in section 5 replace the sentence on the in-repository guard with "the grep checks in REQ-1 to REQ-5 keep the one copy single".
- **Risk**: Low: a future change can add a second pin without a test failing; the PR checks in REQ-1 and REQ-4 catch it at review time.

### Change 3: Docs and skill edits, in the right order (from Variant 2)
- **Source**: Variant 2, REQ-7 ordering sentence ("edit first, format last"), REQ-9(c) and Risks (skill edit and reformat touch the same file)
- **Target**: Base, REQ-8 and REQ-9 (insert)
- **Rationale**: C-008, winner V2 at 83% (V1's advocate conceded `docs/developer-guide/test-suite-and-ci.md:55` is missed); `sc-pr-submit-protocol/SKILL.md` is both edited (VG-4) and reformatted, so the edit must come first.
- **Integration point**: REQ-9 gains (d) `docs/developer-guide/test-suite-and-ci.md:55` names the wrapper commands; REQ-8 gains "apply every docs and skill text edit (REQ-9) before running the reformat, so the final bytes are formatted". Base REQ-9(c) keeps its fallback: use the file-pinned form when the repository root has `.ruff-version`, otherwise `uv run ruff format --check src/ tests/`.
- **Risk**: Low: additive text.

### Change 4: Offline first-use risk and cache pre-warm (from Variant 2)
- **Source**: Variant 2, Risks and open items ("`uvx` needs the package index")
- **Target**: Base, Risks and open items, item 2 (append)
- **Rationale**: Unique contribution U-007, Medium value. Base risk 2 already names a PyPI outage; V2 adds the open question of pre-warming the uv cache in the Coder image, which belongs in the described Coder change.
- **Integration point**: Append one sentence to risk 2 and one bullet to section 6.
- **Risk**: Low: text only.

### Change 5: Requirements the debate added (neither variant had them)
- **Source**: Debate transcript, "Items the advocates added" and the A-002 discussion
- **Target**: Base, Requirements (insert after REQ-9) and Risks
- **Rationale**: Both advocates listed them as gaps against REQ-618001, REQ-618002, REQ-618004 and REQ-618005.
- **Integration point**: (a) the pull request body and result file state the chosen option and the reason (the coordinator copies them to the issue; REQ-618001); (b) state that `uv.lock` is not tracked (`.gitignore:176,229`), so it is not a pin site (REQ-618002); (c) state that six of the twelve files named in the issue no longer exist, and that the six present Markdown files plus `repro/boundary_fork_repro.py` are the reformat set (REQ-618004); (d) update the docstring at `src/superclaude/pr_submit/fsm.py:551` that names `uv run ruff format --check`; (e) in the docs, say the literal REQ-618005 command `uv run ruff format --check src/ tests/` equals the gate only while the workspace ruff equals `.ruff-version`, and that the criterion text needs amending on the issue.
- **Risk**: Low: text and one docstring; (d) is verified by `make test`.

### Change 6: Fix the base's own contradicting check (base weakness; V2's check form)
- **Source**: Variant 2, REQ-5 check (`git grep -nE '^\s+ruff ' .github/workflows` prints nothing); the quantitative layer found the base contradiction
- **Target**: Base, REQ-4 check (replace)
- **Rationale**: Base REQ-4 says `grep -n 'ruff' .github/workflows/test.yml` shows only lines containing `.ruff-version`, but the retained step names "Run ruff linter" and "Check ruff formatting" contain "ruff" (IC contradiction, quant.json).
- **Integration point**: Replace with `git grep -nE '^\s+(uvx )?ruff ' .github/workflows` prints nothing and `grep -c 'scripts/ruff.sh' .github/workflows/test.yml` prints `2`.
- **Risk**: Low.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-002, X-001 | Keep an unpinned `ruff` in the `dev` extra | A floating ruff in `.venv/bin` is what `uv run ruff format --check` (REQ-618005) would run; V2's advocate conceded (78%) |
| C-003 | Leave the two `tests/cli/eval` tests unchanged | They follow C-002: with no ruff in the venv they would break; derived V1 (unresolved at 50%, follows C-002) |
| C-004, X-002 | Hook without `--force-exclude` | Measured: the frozen scorer is reformatted without the flag; conceded (95%, 97%) |
| C-005, X-003 | VG-4 text hard-coded to `scripts/ruff.sh` | An installed skill runs in projects without that file; conceded (95%) |
| C-007 | Coder follows the file "by hand or by its Renovate rule" | Base's build-time version assertion is enforceable; V2 admitted its Coder side is vague (80%) |
| C-009 | Targeted tests only in the verification run | Base runs `make test` in a venv without ruff and the frozen-scorer status check; conceded (88%) |
| `language: script` plus `types_or` | V2 hook form | Unverified by V2 itself; base's `language: system` with a `files:` regex keeps Markdown in scope and is the form Change 1 builds on |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | Every gate calls a wrapper that fails or mis-parses the file | Revert the wrapper and restore inline `uvx "ruff@$(cat .ruff-version)"` in the six call sites |
| 2 | Low | A second pin can slip in without a failing test | Add the guard test back as a follow-up |
| 3 | Low | Wrong order leaves `SKILL.md` unformatted and CI red | Re-run the reformat last |
| 4 | Low | None (text) | Delete the sentence |
| 5 | Low | Docstring edit breaks a test that matches it | Revert the docstring line |
| 6 | Low | Check never matches | Revert to the earlier check text |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-22T02:12:00Z
