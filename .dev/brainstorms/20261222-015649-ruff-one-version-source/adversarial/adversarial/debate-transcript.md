# Adversarial Debate Transcript

## Metadata
- Depth: quick
- Rounds completed: 1 (Round 2 skipped: depth=quick; Round 2.5 invariant probe skipped: depth=quick; Round 3 skipped: depth=quick)
- Convergence achieved: 83.3%
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 2 (opus:architect for Variant 1, sonnet:refactorer for Variant 2)
- Taxonomy levels (auto-tagged): L1 surface = S-001 to S-003; L2 structural = C-001, C-002, C-003, C-005, C-006, C-007, C-008, X-001, X-003, A-001, A-002; L3 state mechanics/guards = C-004, C-009, X-002, A-004. All three levels were debated, so no forced round was needed.

## Round 1: Advocate Statements

### Variant 1 Advocate (opus:architect)


**Position**
V1 should be the base. Its three High-impact choices (no `--force-exclude` regression, an installed skill that still works outside this repo, no floating ruff in the venv) are correct on facts I re-checked today; V2's best idea (a version-format check, U-006) and its extra docs line (C-008) should be grafted onto V1.

**Steelman of Variant 2**
V2 says: the version file is single, but V1 copies the reading logic (`$(cat .ruff-version)`) into the Makefile, two CI steps, the hook, two tests, the docs and the skill, which is duplication of a different kind. One wrapper, `scripts/ruff.sh` (V2 REQ-2), gives one launcher to audit, fails loudly with exit 2 on a malformed file, and makes every consumer line short and identical. Keeping an unpinned `ruff` in the `dev` extra (V2 REQ-3) leaves the two TID251 import-ban tests untouched, because they test a lint rule, not formatting. V2 adds no guard test the issue did not ask for (scope discipline), and it also updates `docs/developer-guide/test-suite-and-ci.md:55`, which V1 missed. These points are real: the wrapper's validation and the docs line are better than V1.

**Key strengths claimed**
- Frozen scorers stay frozen (U-001). Re-checked today with ruff 0.17.7: `ruff format --check src/superclaude/cli/review/decide/eval/_proc.py` prints "1 file would be reformatted" (exit 1); with `--force-exclude` it exits 0. Pre-commit passes file names explicitly, so V1's `--force-exclude` (V1 section 3) is what keeps `pyproject.toml:186` "frozen eval scorers: formatting would change their hash" true.
- The installed skill keeps working elsewhere (U-002). V1 REQ-9(c) runs the `uvx` form only "when the repository root has `.ruff-version`, otherwise `uv run ruff format --check src/ tests/`"; today's VG-4 text at `SKILL.md:356` is that fallback, so other projects see no change.
- No second ruff in the venv (V1 REQ-2): with no ruff in `.venv/bin`, nothing can shadow the pinned one, which is the exact failure the `pyproject.toml:50-53` comment describes.
- Gates are checked end to end: V1 REQ-10 runs full `make test` in a venv without ruff (catches a missed ruff caller, A-005) and checks `git status --porcelain src/superclaude/cli/review/decide/eval/` is empty after pre-commit.
- Coder side is closed mechanically (C-007): the image build installs the file's version and fails if `ruff --version` differs, so bare `ruff` in a workspace cannot drift silently.

**Weaknesses identified in Variant 2**
- X-002, blocking: V2 REQ-4's hook has no `--force-exclude`, while V2 REQ-8 assumes the `[tool.ruff.format] exclude` list is enough. It is not (measurement above). Staging any frozen scorer, or V2's own check `pre-commit run ruff-format --all-files`, would rewrite the six scorers. The current stock hook is believed to pass `--force-exclude` itself (UNVERIFIED, no web access), so V2 would remove a protection that exists today.
- X-003, High: V2 REQ-9(d) makes VG-4 `scripts/ruff.sh format --check src/ tests/` with no fallback. The skill is installed to `~/.claude/skills/` and runs in other projects (CLAUDE.md, "Never Hardcode `src/superclaude/` Paths in Installed Primitives": installed primitives "run in OTHER projects"). There the script does not exist, VG-4 fails every time, and pr-submit can never reach "validated" (`src/superclaude/pr_submit/fsm.py:545-548` requires VG-4 green).
- X-001, High: an unpinned `ruff` in `dev` (V2 REQ-3) installs the newest ruff into `.venv/bin`. Then `uv run ruff format --check src/ tests/`, the literal command of REQ-618005, runs that floating version, not 0.17.7, in any workspace that ran `make install`. This brings back the drift the issue is about, through the very command the issue names.
- C-009: V2 REQ-10 skips `make test` and the pre-commit run, so neither the scorer regression nor a missed ruff caller would show up before merge.
- V2 REQ-4 relies on `language: script` plus `types_or: [markdown]`, both marked UNVERIFIED by V2 itself.

**Concessions**
- C-001: V1 repeats `$(cat .ruff-version)` in about ten places and never validates the file; a malformed file gives an obscure `uvx` error. V2's wrapper with an exit-2 format check is better; V1 should adopt the check (inline or as a tiny wrapper, used by everything except the skill fallback).
- C-006/U-004: the guard test (V1 REQ-7) is not asked for by issue 618; it is a scope addition, defensible but optional.
- C-003: V1 REQ-6 edits two tests V2 leaves alone, so V1's diff is larger.
- C-008: V1 misses `docs/developer-guide/test-suite-and-ci.md:55`. Both miss the docstring at `src/superclaude/pr_submit/fsm.py:551` that still names `uv run ruff format --check` (text only, no behaviour).
- V1 risk 3: the `bash -c` hook entry is unproven on Windows.
- Direction: issue wording offers "ruff on PATH" or "derive from Coder's `RUFF_VERSION`"; V1 inverts the second (IronClaude authoritative) and flags it only as risk 1.

**Shared assumptions**
- A-001: QUALIFY. An IronClaude-owned file is a third option that meets REQ-618003's CI constraint better than either listed one, but REQ-618001's wording names Coder as the origin, so the spec must record the choice and why, and the owner must confirm it.
- A-002: QUALIFY. With no dev extra, the literal `uv run ruff format --check src/ tests/` runs PATH ruff, which equals the file only once Coder installs from it; V1's Coder build-time check makes that hold after rollout, but the spec must say so explicitly.
- A-004: QUALIFY. V1 REQ-10's `format --check` after REQ-8's format proves a second run changes nothing (idempotence), but "touches only code blocks" inside each Markdown file is unchecked beyond limiting the diff to seven files.

**Per-point positions**
- S-001 to S-003: winner=EITHER; confidence=60%; cosmetic only, though V1's inline YAML (S-003) makes its hook reviewable as written.
- C-001: winner=V2; confidence=65%; one launcher with format validation (U-006) beats ten copies of `$(cat ...)`, provided the skill keeps V1's fallback.
- C-002: winner=V1; confidence=80%; a floating venv ruff is what `uv run ruff` (REQ-618005's command) and `python -m ruff` would pick first.
- C-003: winner=V1; confidence=70%; needed once ruff leaves the venv, and pins the TID251 tests to the same version as CI.
- C-004: winner=V1; confidence=90%; measured today, `_proc.py` gets reformatted without `--force-exclude` and not with it.
- C-005: winner=V1; confidence=85%; the skill is installed into projects with no `scripts/ruff.sh` and no `.ruff-version`.
- C-006: winner=EITHER; confidence=55%; the guard test is useful but beyond the issue's asks.
- C-007: winner=V1; confidence=70%; a build that fails on mismatch is enforceable, a checklist line is not; both leave how Coder reads IronClaude UNVERIFIED.
- C-008: winner=V2; confidence=75%; `docs/developer-guide/test-suite-and-ci.md:55` names the ruff commands and V1 skips it.
- C-009: winner=V1; confidence=80%; only V1's run would catch the scorer rewrite and a missed ruff caller.
- X-001: winner=V1; confidence=80%; same evidence as C-002.
- X-002: winner=V1; confidence=90%; same measurement as C-004.
- X-003: winner=V1; confidence=85%; installed primitives "run in OTHER projects" (CLAUDE.md).
- A-001: winner=EITHER; confidence=60%; both make the same unconfirmed direction choice; V1 at least spells out the flip if the owner disagrees (V1 risk 1).
- A-002: winner=V1; confidence=65%; V1's Coder build check is what makes the literal command agree with CI; V2's floating venv ruff breaks it.
- A-004: winner=EITHER; confidence=55%; both rely on the same 2026-12-22 run; V1 also runs `format --check .` after.

**Issue requirements left open by Variant 1**
- REQ-618001: partly met; the version has one source, but it is IronClaude-derived, not Coder-derived as worded, pending the owner's confirmation.
- REQ-618002: partly met; `uv.lock` is one of the three named pin sites, yet it is not tracked here (`.gitignore:176` and `:229` list it, `git ls-files` shows nothing); V1 never says so. V2 has the same gap.
- REQ-618004: partly met; V1 reformats seven paths but does not record that the other six of the twelve flagged files no longer exist (ruff 0.17.7 today reports "No such file or directory" for both `sc-cli-portify-protocol/refs/*.md`, both `sc-roadmap-protocol/refs/*.md` and both `tests/roadmap/fixtures/recurrence/*` files). V2 has the same gap.
- REQ-618005: partly met; it holds only after the Coder image change lands (A-002), and the VG-4 pass on an unrelated PR is left to REQ-10's CI run, not stated as a check.
- REQ-618003 and REQ-618006: met (CI reads `.ruff-version` via `uvx`; outside-Coder contributors need only `uv`; IronClaude changes first).

### Variant 2 Advocate (sonnet:refactorer)


**Position**

Variant 2 is the smaller, more maintainable core: one file (`.ruff-version`) plus one launcher (`scripts/ruff.sh`, V2 REQ-2) that every gate calls, so the `uvx ruff@` incantation exists in exactly one place instead of five (CI x2, Makefile, hook, docs in V1). It also touches fewer tests and adds no new test file. But I checked three of V1's complaints and they are correct: V2's hook lacks `--force-exclude`, V2's skill text breaks outside this repository, and V2's unpinned `ruff` in the `dev` extra leaves a floating ruff on `uv run ruff`. A merged result should be V2's wrapper with V1's hook flag, V1's VG-4 fallback and (optionally) V1's guard test.

**Steelman of Variant 1**

V1 makes every gate independent of both PATH and the venv: "Every consumer runs ruff as `uvx "ruff@$(cat .ruff-version)"`" (Decision summary) and removes ruff from the `dev` extra (REQ-2) so no floating ruff can sit in `.venv/bin`. It spots a real hazard: pre-commit passes file names explicitly, and ruff ignores `exclude` for explicit paths unless `--force-exclude` is given (confirmed: `ruff format --help` line 70-71, "Enforce exclusions, even for paths passed to Ruff directly"). The six frozen scorers (`pyproject.toml:185-194`, "formatting would change their hash") sit under `src/`, inside the hook's `files:` scope. It keeps the installed `/sc:pr-submit` skill working in other projects (REQ-9c fallback). It adds a durable guard test (REQ-7), a fuller verification run including `make test` and a frozen-scorer `git status` check (REQ-10), and a concrete Coder-side mechanism with a build-time version assertion (section 6). Its release-order section names three disagreement windows exactly, including the stale-feature-branch case.

**Key strengths claimed**

- Single wrapper means one edit point for the launcher, plus a validated version string (exit 2 on a malformed `.ruff-version`, V2 REQ-2). V1 has no format validation: `cat` of a bad file becomes `ruff@abc` at gate time.
- Smaller footprint: no test edits, no new test file; the two venv-ruff tests keep working unchanged (V2 REQ-3, `test_claude_process_adapter.py:435-443`, `test_ban_import_rule.py:50`). V1's REQ-6 makes unit tests need the network and `uvx` at test time.
- Wider docs coverage: V2 REQ-9(c) also fixes `docs/developer-guide/test-suite-and-ci.md:55`, which V1 leaves stale.
- Honest UNVERIFIED flags: offline `uvx` first use and a cache pre-warm in the Coder image (V2 Risks).

**Weaknesses identified in Variant 1**

- Five hand-written copies of `uvx "ruff@$(cat .ruff-version)"` (V1 table plus REQ-5, REQ-9) are the duplication V1 then needs a guard test (REQ-7) to police. A wrapper removes the need.
- V1 REQ-6 rewrites two tests to shell out to `uvx` with network access, making unit tests depend on PyPI.
- V1's guard test is a file the issue did not ask for (diff-analysis U-004: "not asked for by the issue").
- V1's pre-commit hook uses `bash -c ...` with `language: system`; V1 itself flags Windows as UNVERIFIED risk 3.
- V1's `files: '^(src|tests)/.*\.(py|pyi|md)$'` drops `.pyi`-vs-`types_or` precision and hardcodes extensions; V2's `types_or` keeps pre-commit's own type detection.

**Concessions**

- X-002 is a real V2 defect. V2 REQ-4 has no `--force-exclude` and REQ-8 only says the `exclude` list is "untouched". Under pre-commit's explicit paths it would not apply. Fix: add `--force-exclude` inside `scripts/ruff.sh` (one line, still one place).
- X-003 is a real V2 defect. V2 REQ-9(d) rewrites VG-4 to `scripts/ruff.sh ...`, a path that exists only here, in a skill installed into other projects (CLAUDE.md "Never Hardcode ... Installed Primitives" spirit; V1 REQ-9c). It breaks VG-4 on any other repository.
- X-001: an unpinned `"ruff"` in `dev` puts the newest ruff in the venv; `uv run ruff format --check` (the literal command in REQ-618005) then differs from CI for anyone who installed dev. V2 answers only "not a supported gate".
- V2 REQ-10 skips `make test`, a pre-commit run, and the frozen-scorer check (C-009). V2 left the Coder side vague (C-007: "how Coder reads IronClaude is UNVERIFIED").
- Several V2 facts are marked UNVERIFIED (the hook's `types_or`, `language: script` behaviour).

**Shared assumptions**

- A-001: ACCEPT. REQ-618003 itself offers "a version file in IronClaude that Coder's Renovate or release process updates", but the issue must record the choice and why (REQ-618001), which neither variant schedules.
- A-002: QUALIFY. REQ-618005's literal `uv run ruff format --check src/ tests/` falls back to the PATH ruff in a fresh workspace, so replacing it with a file-pinned gate is sound only if the criterion text is amended on the issue.
- A-004: ACCEPT. I ran `ruff 0.17.7 format` twice on /tmp copies of the seven files: first pass "7 files reformatted", second pass "7 files already formatted", so the result is stable.

**Per-point positions**

- S-001..S-003: winner=EITHER; confidence=90%; cosmetic only (same 7 sections; V1's inline YAML block is a useful illustration).
- C-001: winner=V2; confidence=65%; one wrapper (V2 REQ-2) replaces five inline copies and validates the string, but V2 must stop calling it from the skill (see C-005).
- C-002: winner=V1; confidence=60%; V1 REQ-2 prevents a floating venv ruff that `uv run ruff` picks up, at the cost of C-003.
- C-003: winner=V2; confidence=55%; V1 REQ-6 puts PyPI into unit tests, but this holds only if C-002 goes V2's way, so the two are coupled.
- C-004: winner=V1; confidence=80%; `--force-exclude` is needed (`ruff format --help` line 70) and V2 omits it.
- C-005: winner=V1; confidence=85%; V1 REQ-9c keeps a fallback, V2 REQ-9d hardcodes a repo-only path.
- C-006: winner=V1; confidence=55%; a test keeps "one place" true after merge while V2's greps run once, though it is added scope.
- C-007: winner=V1; confidence=70%; V1 section 6 gives a build-time assertion, V2 section 7 gives "by hand or by its Renovate rule".
- C-008: winner=V2; confidence=70%; V2 REQ-9(c) covers `test-suite-and-ci.md:55`, V1 does not.
- C-009: winner=V1; confidence=75%; V1 REQ-10 runs `make test`, pre-commit and the frozen-scorer status check.
- X-001: winner=V1; confidence=55%; a floating ruff in `.venv/bin` defeats "one version", though V2's tests concern is real.
- X-002: winner=V1; confidence=85%; verified by `ruff format --help` and `pyproject.toml:185-194`.
- X-003: winner=V1; confidence=85%; an installed skill cannot name a repo-local script.
- A-001: winner=EITHER; confidence=80%; REQ-618003 names this option, the unrecorded owner choice is flagged by both.
- A-002: winner=EITHER; confidence=70%; both make the same swap, the issue text needs amending.
- A-004: winner=EITHER; confidence=90%; idempotence confirmed by my two-pass run on copies.

**Issue requirements left open by Variant 2**

- REQ-618005 (partly met): VG-4 becomes a repo-only path (X-003), so VG-4 does not pass on an unrelated PR in a project without `scripts/ruff.sh`; the literal `uv run ruff` command is replaced, not satisfied.
- REQ-618001 (partly met): V2 chooses a file but plans no step to record the choice and reason on the issue. REQ-618002 (partly met): `uv.lock` is gitignored and absent here (`.gitignore:229`), yet V2 never says so; the extra still names `ruff`, unpinned.
- REQ-618004 (partly met): V2 reformats 7 of the 12 listed files and never states that the other 5 (`code-templates.md`, `pipeline-spec.md`, `adversarial-integration.md`, `extraction-pipeline.md` and the two `tests/roadmap/fixtures` files) already pass at 0.17.7. Both variants share this gap.
- REQ-618003 and REQ-618006: met; the frozen-scorer hash risk (X-002) is an additional defect, not a criterion.

## Scoring Matrix

Confidence rule: mean of the two advocates' stated confidences, +10 when the losing advocate conceded the point in its own statement, capped below 100. A point where the advocates' winners differ is recorded as unresolved at 50%.

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | EITHER | 75% | Same seven sections in the same order; both advocates call it cosmetic |
| S-002 | EITHER | 75% | Different requirement numbering only |
| S-003 | EITHER | 75% | V1's inline hook YAML helps review; no effect on outcome |
| C-001 | V2 | 65% | One validated launcher beats ten inline copies of `$(cat .ruff-version)`; both advocates agree, provided the skill keeps V1's fallback (C-005) |
| C-002 | V1 | 70% | A floating ruff in `.venv/bin` is what `uv run ruff` (REQ-618005's command) would run; V2's advocate conceded the point in X-001 |
| C-003 | V1 (derived) | 50% | UNRESOLVED as stated: V1 advocate says V1, V2 advocate says V2 only if C-002 goes V2's way; both advocates give C-002 to V1, so V1's test edits follow |
| C-004 | V1 | 95% | Measured: without `--force-exclude` the hook reformats a frozen scorer (`_proc.py`), with it exit 0; V2's advocate conceded |
| C-005 | V1 | 95% | An installed skill cannot name `scripts/ruff.sh`; V2's advocate conceded |
| C-006 | EITHER | 50% | UNRESOLVED: V1 advocate "EITHER", V2 advocate "V1" at 55%; guard test is useful but beyond the issue text |
| C-007 | V1 | 80% | Build-time version assertion on the Coder side is enforceable; V2's advocate conceded its Coder side is vague |
| C-008 | V2 | 83% | V2 also updates `docs/developer-guide/test-suite-and-ci.md:55`; V1's advocate conceded |
| C-009 | V1 | 88% | Only V1 runs `make test` in a venv without ruff and the frozen-scorer status check; V2's advocate conceded |
| X-001 | V1 | 78% | Unpinned ruff in the extra re-creates the drift; V2's advocate conceded the literal REQ-618005 command differs |
| X-002 | V1 | 97% | `ruff format --help` line 70 and `pyproject.toml:185-194`; both advocates verified |
| X-003 | V1 | 95% | CLAUDE.md rule on installed primitives; both advocates agree |
| A-001 | EITHER | 70% | Both QUALIFY/ACCEPT: the IronClaude-owned file is a third option; the owner must confirm direction |
| A-002 | UNRESOLVED | 50% | V1 advocate: V1 (Coder build check makes the literal command agree); V2 advocate: EITHER. The criterion text needs amending on the issue |
| A-004 | EITHER | 73% | V2's advocate ran the format twice on copies: second pass "already formatted"; V1's advocate notes "only code blocks" is unchecked |

## Convergence Assessment
- Points resolved: 15 of 18
- Alignment: 83.3%
- Threshold: 75%
- Status: CONVERGED
- Gates: taxonomy coverage passed (L1, L2, L3 all debated); invariant probe not applied (depth=quick)
- Unresolved points: C-003 (derived V1), C-006, A-002
- Items the advocates added that no diff point named: (1) neither variant records the choice and reason on the issue (REQ-618001); (2) neither says `uv.lock` is untracked (REQ-618002); (3) neither records that six of the twelve listed Markdown files no longer exist (REQ-618004); (4) `src/superclaude/pr_submit/fsm.py:551` docstring still names `uv run ruff format --check`.
