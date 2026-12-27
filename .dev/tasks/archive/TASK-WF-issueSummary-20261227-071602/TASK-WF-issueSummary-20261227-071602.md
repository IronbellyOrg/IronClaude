---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-071602
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Offline Kingfisher secret scan in /sc:auggie-review

Source: ./source.md
Goal: `/sc:auggie-review` scans the reviewed files offline with the Kingfisher library, reports file and line without the value, masks the review's saved input copies, and says plainly when the scan did not run or did not finish.

## Constraints

- Nothing is added or installed until the owner approves the exact package: `kingfisher-secret-scanner` 1.7.5 (PyPI, Apache-2.0, Python 3.10 or later). Without that approval the run stops before Task 1.
- Never run the Kingfisher program, validate or revoke a found credential, make a scanner network call, or import or run reviewed code.
- No detected value is printed, logged, saved in a result, or written into a task file or evidence file. Fake values in tests are built at run time from parts, as `tests/review/test_review_handoff_safety.py` does.
- The reviewer agent file `src/superclaude/agents/auggie-reviewer.md` is not changed (its body is locked by `tests/agents/test_agent_frontmatter_policy.py`).
- `.pre-commit-config.yaml` and `.secrets.baseline` are not changed.
- No installer change and no `superclaude install`. Generated `.claude/` copies are never staged.
- Exceptions to the source's allowed files: `src/superclaude/cli/secret_scan.py` and `src/superclaude/cli/main.py` (a skill script would not receive the package's dependencies).
- Run focused tests freely; `make test` (the full suite) only after the coordinator agrees.

## Phase 1: Approved dependency and measurement

## Task 1: Declare the optional scanner dependency

Add an optional extra named `secret-scan` to `[project.optional-dependencies]` in `pyproject.toml`, holding `kingfisher-secret-scanner==1.7.5`. Do not add it to the required dependencies or to the `dev` or `test` extras. `uv.lock` is ignored by git, so it is refreshed locally and not committed.

Covers: REQ-1854008

Acceptance criteria:
- The owner's approval of this exact package and version is quoted, with date and channel, in `./artifacts/t1-approval.md`, written before the edit.
- `pyproject.toml` changes only by the new extra, and `uv pip install -e ".[dev,secret-scan]"` succeeds in this worktree's own environment.
- No installer file changes; installing on machines through `superclaude install` is not done.

## Task 2: Measure the real library on a small fake-secret fixture

Depends on: Task 1

Create `tests/commands/test_auggie_review_secret_scan.py` with a fixture generator that writes a few planted fake secrets and harmless examples at run time: two hits on one line, one multiline private key, one hit after non-ASCII text, one hit in a CRLF file, and harmless look-alikes. Measure `kingfisher_sdk.Scanner` directly against it, before any review integration, and record which fields of a finding give the rule, the line and the byte span, and whether a scan opens a network socket.

Covers: REQ-1854001

Acceptance criteria:
- `./artifacts/t2-measurement.md` lists, by case label only, expected hits, actual hits, misses, mistaken findings and elapsed time, plus the library version.
- The evidence file holds no planted value and no matched text.
- The real-library test is skipped when the library is not importable, and the evidence comes from a run where it was not skipped.
- If the library cannot give an exact byte span for each hit, or contacts the network during a scan, the run stops here and reports it.

## Phase 2: Scanner command

## Task 3: Add the superclaude secret-scan command

Depends on: Task 2

Add `src/superclaude/cli/secret_scan.py` (one click command) and register it in `src/superclaude/cli/main.py` beside the other deferred `main.add_command` lines. It imports `kingfisher_sdk` lazily and launches no program. Inputs: `--check` (is the library usable), `--manifest <file>` (the review's `manifest.tsv` of numbered pull request copies: scan each and mask it in place), `--files <list>` with `--root <dir>` (scan working tree files, never modify them), `--mask <file>` repeatable (mask `diff.patch` and `name-search.txt` in place), `--diff <file>` (mark each hit as added or context) and `--report <file>` (safe JSON: state, counts, and per hit path, line, rule id, added or context).

Masking replaces each returned byte span with `[REDACTED]` and keeps every line break. Overlapping spans are merged. `redact()` from `src/superclaude/cli/evidence/secrets.py` runs afterwards as an extra safeguard only. For diff and `git grep -C` text, the line prefixes are removed for scanning and spans are mapped back, so a multiline value inside a hunk is still found (old and new side scanned separately).

States: completed, not available, failed, incomplete (a file that is too large, unreadable, outside the root or behind a symbolic link), each with its own exit code. Errors name the file and the exception class only, never the exception text. In-place writes are refused for any path that is not inside a `.dev/evidence/` folder.

Covers: REQ-1854002, REQ-1854003, REQ-1854005

Acceptance criteria:
- Tests in `tests/commands/test_auggie_review_secret_scan.py` use a fake SDK object for the adapter and cover: two hits on one line, overlapping spans, a multiline value, non-ASCII byte offsets, CRLF, a multiline value inside a diff hunk, added against context lines, and harmless input.
- Each hit carries the reviewed path and source line, including for a numbered copy mapped through the manifest.
- A test that makes socket creation and process launch raise passes with the real library; reviewed files are read as bytes and never imported or executed.
- Planted values appear in none of the captured stdout, stderr, report file or masked files, also when the scanner raises with the value in its message and when the command runs twice.
- A missing library, a raised scan and a refused path each give their own state, never completed with zero hits.
- Paths that leave the root, symbolic links and in-place targets outside `.dev/evidence/` are refused.
- `superclaude --help` lists the command and the other commands still load without the library installed.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:644

## Phase 3: Review integration and records

## Task 4: Connect the scan to the review

Depends on: Task 3

Edit `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`: add `Bash(superclaude secret-scan *)` to `allowed-tools`; in Wave 1, after the diff, numbered copies and name search are saved and before anything reads them, run the command (`--check` first; pull request: `--manifest` and `--mask`; local diff: `--files`, `--mask`, `--diff`; snapshot: `--files`). The Wave 3 comparison diff is masked the same way before it is compared. The scan also covers `.dev/**` files left out of the review for size. In Wave 3, each scan hit becomes a finding of category security with the excerpt `[REDACTED]`, graded and de-duplicated by the existing rules; hits on lines the change did not add are listed separately as context. Add one always-present report header line `**Secret scan**:` with the forms completed (N hits), not run (scanner not available), failed, and incomplete. Failed or incomplete makes the run `partial`; not available does not lower the status.

Update the sentences that say no other program is run. Change `src/superclaude/commands/auggie-review.md` and `refs/auggie-prompts.md` only where behavior changes. Update `tests/commands/test_auggie_review_engine.py` for the new pattern, program and header line.

Covers: REQ-1854004, REQ-1854005, REQ-1854009

Acceptance criteria:
- Tests read the skill text and check the scan step comes before the first read of a saved copy, the four status forms, the status rule for each, and that review continues when the scanner is absent.
- The existing eight-shape check of the output files stays.
- A clean scan is never worded as proof that there is no secret.
- `uv run pytest tests/commands tests/skills tests/agents tests/unit/test_cli_install.py tests/pr_submit/test_static_grep.py tests/evidence tests/review/test_review_handoff_safety.py tests/audit/test_credential_scanner.py -q`, `make lint` and `make verify-sync` (after `make sync-dev`) pass.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:79

## Task 5: Write the coverage and commit-hook record and the user notes

Depends on: Task 4

Create `docs/developer-guide/auggie-review-secret-scan.md`: the Task 2 results; what issue 1793's live runs showed and did not show for database injection, browser injection and layering violations (read PR 1872's text and the issue 1793 comment of 2026-12-26), with a recommendation and no tool chosen; the three commit-hook choices (keep detect-secrets, replace it, run both), the effect of each on `.secrets.baseline` entries, a recommendation, and the owner's choice as recorded or "not yet decided". State the known limits: for a local diff or snapshot the model reads the working tree unmasked; saved copies are unmasked for the moment between saving and masking, and stay so if the run is interrupted there; the custom secret hook runs on YAML files only. Add the scan and the optional install to the `/sc:auggie-review` section of `docs/user-guide/commands.md` and one entry to `CHANGELOG.md`.

Covers: REQ-1854006, REQ-1854007

Acceptance criteria:
- Each coverage statement is marked observed or untested and names its source.
- All three hook choices and their baseline effects are present, and no hook file changes.
- No planted value or matched text appears in any of the three documents.

## After merge

- Task 4: a live snapshot review reports a real scan status with safe locations; why after merge: the installed skill and command come from the merged branch, and installing needs the owner's word; runs: coordinator; check: `/sc:auggie-review --snapshot tests/commands/test_auggie_review_secret_scan.py --no-post-pr --no-remediation-offer`; expected: a Secret scan line, no Augment or Kingfisher program launch, no planted value in the report.
