# Round 1, advocate for Variant 1 (opus:architect)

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
