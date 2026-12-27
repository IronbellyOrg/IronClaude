---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-072942
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Offline Kingfisher secret scan in /sc:auggie-review

Source: ./source.md
Goal: `/sc:auggie-review` scans the reviewed files offline with the Kingfisher library, reports file and line without the value, never saves a detected value in its input copies or outputs, and says plainly when the scan did not run or did not finish.

## Constraints

- Nothing is added or installed until the owner approves the exact package: `kingfisher-secret-scanner` 1.7.5 (PyPI, Apache-2.0, Python 3.10 or later). Without that approval the run stops before Task 1.
- Never run the Kingfisher program, validate or revoke a found credential, make a scanner network call, or import or run reviewed code. The scan command may launch `git` and nothing else.
- No detected value is printed, logged, saved, or written into a task or evidence file. Values are held in memory only. Fake values in tests are built at run time from parts, as `tests/review/test_review_handoff_safety.py` does.
- `src/superclaude/agents/auggie-reviewer.md` is not changed (its body is locked by `tests/agents/test_agent_frontmatter_policy.py`).
- `.pre-commit-config.yaml` and `.secrets.baseline` are not changed.
- No installer change and no `superclaude install`. Generated `.claude/` copies are never staged.
- Exceptions to the source's allowed files: `src/superclaude/cli/secret_scan.py` and `src/superclaude/cli/main.py` (a skill script would not receive the package's dependencies).

## Phase 1: Approved dependency and measurement

## Task 1: Declare the optional scanner dependency

Add an optional extra `secret-scan = ["kingfisher-secret-scanner==1.7.5"]` to `[project.optional-dependencies]` in `pyproject.toml`. Do not add it to the required dependencies or to the `dev` or `test` extras. `uv.lock` is ignored by git, so it is refreshed locally and not committed.

Covers: REQ-1854008

Acceptance criteria:
- The owner's approval of this exact package and version is quoted, with date and channel, in `./artifacts/t1-approval.md`, written before the edit.
- `pyproject.toml` changes only by the new extra, and `uv pip install -e ".[dev,secret-scan]"` succeeds in this worktree's own environment.
- No installer file changes, and nothing is installed through `superclaude install`.

## Task 2: Measure the real library on a small fake-secret fixture

Depends on: Task 1

Create `tests/commands/test_auggie_review_secret_scan.py` with a fixture generator that writes fake secrets and harmless examples at run time: two hits on one line, a multiline private key, a hit after non-ASCII text, a hit in a CRLF file, and harmless look-alikes. Measure `kingfisher_sdk.Scanner` directly, before any review integration, and record which finding fields give rule, line and byte span. Check network and process use below Python, with `strace -f -e trace=%network,execve` around the scan, because a patch of Python's socket module cannot see compiled code.

Covers: REQ-1854001

Acceptance criteria:
- `./artifacts/t2-measurement.md` lists, by case label only, expected hits, actual hits, misses, mistaken findings, elapsed time and library version, with the result of the traced run. It holds no planted value.
- The real-library test is skipped when the library is not importable, and the evidence comes from a run where it was not skipped.
- The run stops and reports when the library gives no exact span, the trace shows a network connection or a started program, or tracing cannot be run.

## Phase 2: Scanner command

## Task 3: Add the superclaude secret-scan command

Depends on: Task 2

Add `src/superclaude/cli/secret_scan.py` (a click group) and register it in `src/superclaude/cli/main.py` beside the other deferred `main.add_command` lines. It imports `kingfisher_sdk` lazily. Subcommands:

- `check`: is the library usable.
- `collect`: the only producer of saved review inputs. It runs `git` itself, holds the output in memory, masks it, and only then writes each file, atomically, inside a `.dev/evidence/` folder: the diff (also the comparison diff), the numbered copies with their `manifest.tsv` lines in today's format, and the name search. A failed `git` call writes nothing and exits non-zero.
- `files --list <file> --root <dir>`: scan working tree files for local and snapshot reviews; never writes to them.
- `outputs --dir <output-dir>`: re-reads the reviewed sources named in the report to get the values in memory, replaces every exact value in the output files, and scans those files once more.

Hits come from scanning each whole source file (new side, and old side for deleted or removed lines). The same values, and the same path and line numbers, are then used to mask diff hunks and `git grep -C` blocks, so a fragment of a private key with no header is still masked. `redact()` from `src/superclaude/cli/evidence/secrets.py` runs as an extra safeguard one line at a time, so an unclosed key header cannot blank later text. Masking keeps every line break.

Each call merges into one `--report` JSON: state, scanned files, expected files, and per hit path, line, rule id and label (added, context, removed, or file for a snapshot). Hits are kept across calls and de-duplicated. States: completed, not available, failed, incomplete (an expected file not scanned: unusual name, too large, unreadable, outside the root, symbolic link). When the library is missing or fails, `collect` still writes its files, with only the per-line `redact()`, and records the state. Errors name the file and exception class only. Exit codes for the states differ from click's usage error code.

Covers: REQ-1854002, REQ-1854003, REQ-1854005

Acceptance criteria:
- Tests with a fake SDK cover two hits on one line, overlapping spans, a multiline value, non-ASCII byte offsets, CRLF, a key fragment inside a hunk and inside a search block, a lone key header followed by another file's text, each label, and harmless input.
- A test drives `collect` in a temporary git repository and checks that no planted value is ever written: every file write and rename is inspected, and a run interrupted or with a raising scanner leaves no unmasked file.
- A later `collect` call for one more copy keeps the earlier hits.
- Planted values appear in none of stdout, stderr, the report or written files, also when the scanner raises with the value in its message and when a command runs twice.
- A missing library, a raised scan, an unscanned expected file and a failed `git` call each give their own result, never completed with zero hits.
- With the real library, the traced run shows no network connection and no program other than `git`.
- `superclaude --help` lists the command and other commands load without the library installed.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:644

## Phase 3: Review integration and records

## Task 4: Connect the scan to the review

Depends on: Task 3

Edit `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` and add `Bash(superclaude secret-scan *)` to `allowed-tools`. Wave 0 runs `check`; when the command is missing or the library is not usable, the review uses today's steps unchanged and reports the scan as not run. Otherwise:

- Wave 1: `collect` replaces the diff command and the copy block. Order: diff and copies first; then the lead writes `names.txt` from the masked diff; then `collect` runs the name search.
- Copies added in Waves 2 and 3 are made by `collect` too.
- The Wave 3 comparison compares fingerprints of the unmasked content that `collect` records in the manifest folder, not the two masked diffs, so a changed secret is still seen.
- Local and snapshot modes run `files`, with the diff for labels in local mode. Pull requests pass the diff labels too.
- Scan hits become security findings graded High by default. They skip the excerpt match (the scanner gives the location) and are never dropped for having no visible text; a lead finding on the same line is merged into the hit. Context and removed hits are listed apart from added ones.
- Before the report is final or posted, run `outputs` over the output folder, including `inputs/` metadata and every inline comment file.
- One always-present report header line `**Secret scan**:` with forms completed (N hits), not run (reason), failed, incomplete. Failed or incomplete makes the run `partial`; not run does not lower the status.

Change `src/superclaude/commands/auggie-review.md` and `refs/auggie-prompts.md` only where behavior changes, and update `tests/commands/test_auggie_review_engine.py`.

Covers: REQ-1854004, REQ-1854005, REQ-1854009

Acceptance criteria:
- Tests read the skill text and check: the collection order, that `collect` makes later copies, that scan hits skip the excerpt match, that `outputs` runs before posting, the four header forms and their status rules, and that review continues without the scanner.
- The existing eight-shape check stays. A clean scan is never worded as proof that there is no secret.
- An end-to-end test runs `collect`, writes a report quoting a planted value, runs `outputs`, and finds the value in no file of the output or evidence folder.
- `uv run pytest tests/commands tests/skills tests/agents tests/unit/test_cli_install.py tests/pr_submit/test_static_grep.py tests/evidence tests/review/test_review_handoff_safety.py tests/audit/test_credential_scanner.py -q`, `make lint` and `make verify-sync` (after `make sync-dev`) pass.
- The full suite `uv run pytest` passes and its result is recorded; it is started only after the coordinator agrees, and the task stays incomplete until then.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:79

## Task 5: Write the coverage and commit-hook record and the user notes

Depends on: Task 4

Create `docs/developer-guide/auggie-review-secret-scan.md`: the Task 2 results; what issue 1793's live runs showed and did not show for database injection, browser injection and layering violations (read PR 1872's text and the issue 1793 comment of 2026-12-26), with a recommendation and no tool chosen; the three commit-hook choices (keep detect-secrets, replace it, run both), each one's effect on `.secrets.baseline` entries, a recommendation, and the owner's choice as recorded or "not yet decided". Send the three choices and the recommendation to the owner through the coordinator and record when it was sent. State the known limits: without the scanner the input copies are saved as today; in local and snapshot reviews the model reads the working tree unmasked, and its chat text is held back by instruction only; values the scanner misses are not masked; the `.github/workflows/test.yml` jobs install only the `dev` extra, so real-library tests are skipped there; the custom secret hook runs on YAML files only. Add the scan and the optional install to the `/sc:auggie-review` section of `docs/user-guide/commands.md` and one entry to `CHANGELOG.md`.

Covers: REQ-1854006, REQ-1854007

Acceptance criteria:
- Each coverage statement is marked observed or untested and names its source.
- All three hook choices and their baseline effects are present, the message to the coordinator is recorded, and no hook file changes.
- No planted value appears in any of the three documents.

## After merge

- Task 4: a live snapshot review reports a real scan status with safe locations; why after merge: the installed skill and command come from the merged branch, and installing needs the owner's word; runs: coordinator; check: `/sc:auggie-review --snapshot tests/commands/test_auggie_review_secret_scan.py --no-post-pr --no-remediation-offer`, then the same on a temporary file holding one fake secret made at run time; expected: a Secret scan line in both, one hit with the right line in the second, no Augment or Kingfisher program launch, no planted value in either report.
