# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

`plan:N` and `spec:N` are lines of the plan and of source.md. I ran ruff 0.17.7 read-only (`--no-cache`) and Read or Grepped the other files cited.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|-----------|--------|----------|----------|
| INV-001 | state_variables | The PATH ruff and the venv cannot make a check pass for the wrong reason | ADDRESSED | LOW | `.venv/bin/ruff` absent (count 0), PATH ruff is 0.17.7; every ruff check goes through the launcher and plan:133 greps the old command text away |
| INV-002 | state_variables | The first run of 0.17.7 finds it in the uv cache or on PyPI | ADDRESSED | LOW | Only a documented risk, not a check: spec:171, plan:218 open item "first use of a version needs PyPI" |
| INV-003 | state_variables | The untracked `uv.lock` stays harmless while Tasks 6, 7 and 11 run `uv run` | ADDRESSED | LOW | The file exists on disk and `git ls-files uv.lock` finds nothing; plan:26 says no edit |
| INV-004 | guard_conditions | The two readers of `.ruff-version` agree | UNADDRESSED | MEDIUM | The launcher strips CR and trailing space (plan:48, spec:44). The VG-4 text `uvx "ruff@$(cat .ruff-version)"` (plan:157, spec:77) keeps a CR, so a CRLF checkout gives `ruff@0.17.7\r` and VG-4 fails while CI passes. No bullet runs the skill form with a CRLF file (plan:164-166) |
| INV-005 | guard_conditions | A well-formed version is a real version | UNADDRESSED | LOW | Regex `^[0-9]+\.[0-9]+\.[0-9]+$` (plan:48) accepts `9.9.9`; the failure then carries uv's exit code, not the launcher's 2. The plan:58 bullet list has no such case |
| INV-006 | guard_conditions | The hook check is not vacuous about `--force-exclude` | ADDRESSED | LOW | spec:63 measured `_proc.py` exit 1 without the flag, so `git status --porcelain` on the scorer folder (plan:116) would show it |
| INV-007 | guard_conditions | The placeholder change cannot reach a consumer | ADDRESSED | LOW | plan:209 greps only `*.py` in three folders, but my Grep over src, tests, scripts and plugins finds `SC_PLACEHOLDER` only in the two templates |
| INV-008 | count_divergence | Seven paths equal six present Markdown files plus one Python file | ADDRESSED | LOW | `ruff format --check .` flags exactly the seven plan:203 paths (6 with `src/ tests/`); the six frozen scorers match `pyproject.toml:185-194` |
| INV-009 | count_divergence | Twelve issue files minus six missing leaves six | ADDRESSED | LOW | The four cli-portify and roadmap refs and `tests/roadmap/` do not exist (Glob/ls); 12 tasks each have one Covers line |
| INV-010 | count_divergence | Spec says four documentation files and lists three | UNADDRESSED | LOW | spec:16 against spec:81-83; no fourth live doc names the ruff commands (the other hits are dated records and `CLAUDE.md:111`, which stays true); Task 12 does not note the gap |
| INV-011 | collection_boundaries | `repro/` (one file) and `tests/roadmap/` (gone) are handled | ADDRESSED | LOW | `ls repro` shows one file; the hook and CI scope `^(src\|tests)/` never see it (spec:17 keeps CI scope); plan:203 passes exactly seven existing paths |
| INV-012 | collection_boundaries | An empty or no-change task still has a checkable end state | UNADDRESSED | LOW | plan:39 ("no other file is edited") and plan:226 have no command; plan:209 `git diff --stat` ignores untracked new files unless the executor uses `--no-index` (implement SKILL:145-147) |
| INV-013 | interaction_effects | Python edits of Tasks 6 and 8 are format-stable | UNADDRESSED | MEDIUM | Only Task 11 checks them (plan:208) and it formats seven fixed paths (plan:203), so a failure has no owner. Mitigations seen: the new `_run_ruff` list is 85 columns; `sys` is used only at adapter lines 45, 437 and 468, and plan:128 removes the import |
| INV-014 | interaction_effects | The Task 11 reformat of SKILL.md breaks no pinned text | ADDRESSED | LOW | The diff touches only Python fences (lines 96-150); the pinned lines of `test_worker_contract.py:3433-3917` are prose; Grep of tests for the changed fragments finds nothing |
| INV-015 | interaction_effects | Tests that now call the launcher still run where they ran before | UNADDRESSED | MEDIUM | plan:126-128 swaps a venv ruff for `uvx ruff@0.17.7` inside `tests/cli/eval/`; the CI `test` job (test.yml:10-30, with xdist) and any offline `make test` run now need cache or PyPI. No bullet covers it |
| INV-016 | sufficiency_challenge | The launcher is committed as 100755, so CI can run it | UNADDRESSED | MEDIUM | CI runs `scripts/ruff.sh` directly (plan:69). A 100644 commit gives exit 126 on both ruff steps whatever the format. plan:57 checks `test -x` only; spec:150 row missing; plan:203 stages only `src/` and `repro/`; siblings are 100755 (`git ls-files -s`) |
| INV-017 | sufficiency_challenge | The 6 and 7 baseline still holds at pull-request time | UNADDRESSED | MEDIUM | Measured at HEAD e133ffb45 (2189 files in `src/ tests/`). The mandatory rebase onto `origin/integration` (CLAUDE.md pre-PR step 2, spec:128) can bring in a Markdown file with a Python fence that 0.17.7 flags; nothing re-runs plan:208 after it |
| INV-018 | sufficiency_challenge | 0.17.7 lint and the later CI steps stay green | ADDRESSED | LOW | `check src/ tests/` and `check .` both print "All checks passed!" (my run); `verify_deps.py:83` treats an allow-listed but missing package as informational |
| INV-019 | sufficiency_challenge | `format --check .` cannot be broken by the Markdown that Tasks 9 to 12 write | ADDRESSED | LOW | `.dev/` and `docs/` are excluded (`pyproject.toml:177-182`); CONTRIBUTING.md's fence is `bash` (line 38), so ruff skips it |

## Summary

- Total findings: 19 (ADDRESSED 11, UNADDRESSED 8)
- UNADDRESSED by severity: HIGH 0, MEDIUM 5, LOW 3
- Falsifiers of "the planned fixes alone suffice": INV-016 (mode bit) and INV-017 (rebase drift); INV-004 and INV-015 break VG-4 or the CI `test` job without touching the two format commands.
