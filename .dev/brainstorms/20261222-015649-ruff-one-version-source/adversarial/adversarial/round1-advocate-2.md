# Round 1 advocate statement: Variant 2 (sonnet:refactorer)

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
