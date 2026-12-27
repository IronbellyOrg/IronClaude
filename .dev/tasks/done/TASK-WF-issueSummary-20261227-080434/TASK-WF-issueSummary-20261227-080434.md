---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-080434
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
- `collect`: the only producer of saved review inputs. It runs `git` itself, holds the output in memory, masks it, and only then writes each file, atomically, inside a `.dev/evidence/` folder: the diff (also the comparison diff), the numbered copies with their `manifest.tsv` lines in today's format, and the name search. Local and snapshot reviews use `collect` too: it copies and searches the working tree and never writes to it (M1). A failed `git` call writes nothing and exits non-zero.
- `outputs --dir <output-dir> --wrote <file>` (`--wrote` repeats, F5): scans every file in the output folder and reads no source (M7); it replaces the whole content of each file with a hit that `--wrote` names (F5) with a short notice that holds no value, and changes no other file (F1); a hit in any other file is reported by path (F5); exit 0 only when every file was scanned and nothing was found (M2).

Hits come from scanning each whole source file (new side, and old side for deleted or removed lines). Before the name search is written, every file shown in it is scanned the same way (M4). The same values, and the same path and line numbers, are then used to mask diff hunks and `git grep -C` blocks, so a fragment of a private key with no header is still masked. A value is matched whole, by each non-blank line and in its JSON-escaped form, so indented copies are covered too (M1). Every later `collect` call scans the reviewed files again for their values, and writes nothing when one no longer has the fingerprint the first call recorded (M8). `redact()` from `src/superclaude/cli/evidence/secrets.py` runs as an extra safeguard one line at a time, so an unclosed key header cannot blank later text. Masking keeps every line break.

Each call merges into one `--report` JSON: state, scanned files, expected files, and per hit path, line, rule id and label (added, context, removed, or file for a snapshot). Hits are kept across calls and de-duplicated. States: completed, not available, failed, incomplete (an expected file not scanned: unusual name, too large, unreadable, outside the root, symbolic link). When the library is missing or a scan fails, `collect` puts a placeholder for each line of every file it could not scan (in copies, diff and search), keeps the hits already found and records the state; if it cannot do that, it writes nothing (M3). Errors name the file and exception class only. Exit codes for the states differ from click's usage error code.

Covers: REQ-1854002, REQ-1854003, REQ-1854005

Acceptance criteria:
- Tests with a fake SDK cover two hits on one line, overlapping spans, a multiline value, non-ASCII byte offsets, CRLF, a key fragment inside a hunk and inside a search block, a lone key header followed by another file's text, each label, and harmless input.
- A test drives `collect` in a temporary git repository and checks that no planted value is ever written: every file write and rename is inspected, and a run interrupted or with a raising scanner leaves no unmasked file.
- A later `collect` call for one more copy keeps the earlier hits.
- Replacing or deleting a reviewed file between two calls makes the later call write nothing and save no value (M8).
- A planted value in an unchanged file shown by the name search is masked (M4).
- A value found before the scanner raises is saved nowhere, and an unscanned file shows only placeholders (M3).
- `outputs` exits non-zero on a planted value, a scanner failure and a file it cannot scan (M2); a file named by `--wrote` (F5) with a hit is left holding only the notice, and no other file changes (F1); an existing file with a planted value, not named, stays unchanged and the exit is non-zero (F5).
- Each line, the JSON-escaped form and an indented copy of a multiline value are masked (M1).
- Planted values appear in none of stdout, stderr, the report or written files, also when the scanner raises with the value in its message and when a command runs twice.
- A missing library, a raised scan, an unscanned expected file and a failed `git` call each give their own result, never completed with zero hits.
- With the real library, the traced run shows no network connection and no program other than `git`.
- `superclaude --help` lists the command and other commands load without the library installed.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:644

## Phase 3: Review integration and records

## Task 4: Connect the scan to the review

Depends on: Task 3

Edit `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` and add `Bash(superclaude secret-scan *)` to `allowed-tools`. Wave 0 runs `check`; when the command is missing or the library is not usable, the review uses today's steps unchanged and reports the scan as not run. Otherwise:

- Wave 1: `collect` replaces the diff command and the copy block. Order: diff and copies first; then the lead writes `names.txt` from the masked diff; then `collect` runs the name search. `inputs/metadata.json` holds neither the pull request title nor body (F1).
- Copies added in Waves 2 and 3 are made by `collect` too.
- The Wave 3 comparison compares fingerprints of the unmasked content that `collect` records in the manifest folder, not the two masked diffs, so a changed secret is still seen.
- In every mode the lead reads files and checks cited lines only in the numbered copies, without `codegraph_node`. The reviewer brief passes `manifest_path` and `checkout_is_reviewed: no` and says the same, also for local and snapshot reviews (M1).
- Every later text search by the lead, answers to reviewer questions included, runs through `collect`: no `git grep`, `git show` or content Grep on the checkout. The Wave 1 impact call is skipped, because it reads the checkout (M5).
- Scan hits become security findings graded High by default. They skip the excerpt match (the scanner gives the location) and are never dropped for having no visible text; a lead finding on the same line is merged into the hit. Context and removed hits are listed apart from added ones.
- Before the report is final or posted, run `outputs` over the output folder, including `inputs/` metadata and every inline comment file, naming in `--wrote` only files this run wrote (F5). Unless it exits 0, post nothing and set the run `partial` (M2). Under `--unattended`, `SKILL.md` and `auggie-review.md` say the coordinator does not post after a non-zero exit (F1).
- One always-present report header line `**Secret scan**:` with forms completed (N hits), not run (reason), failed, incomplete. Failed or incomplete makes the run `partial`; not run does not lower the status.

Change `src/superclaude/commands/auggie-review.md` and `refs/auggie-prompts.md` only where behavior changes, and update `tests/commands/test_auggie_review_engine.py`.

Covers: REQ-1854004, REQ-1854005, REQ-1854009

Acceptance criteria:
- Tests read the skill text and check: the collection order, that `collect` makes later copies, that scan hits skip the excerpt match, that `outputs` runs before posting, that searches go through `collect` (M5), that nothing is posted unless it exits 0 (M2), that the coordinator does not post after a non-zero exit and that saved metadata has no title or body (F1), that every mode reads only copies (M1), the four header forms and their status rules, and that review continues without the scanner.
- The existing eight-shape check stays. A clean scan is never worded as proof that there is no secret.
- An end-to-end test runs `collect`, interrupted and not, and finds no planted value in the evidence folder; a report made to quote one makes `outputs` exit non-zero (M7), after which the value is nowhere in the output folder (F1).
- `uv run pytest tests/commands tests/skills tests/agents tests/unit/test_cli_install.py tests/pr_submit/test_static_grep.py tests/evidence tests/review/test_review_handoff_safety.py tests/audit/test_credential_scanner.py -q`, `make lint` and `make verify-sync` (after `make sync-dev`) pass.
- The full suite `uv run pytest` passes and its result is recorded; it is started only after the coordinator agrees, and the task stays incomplete until then.
- Before landing, `/sc:auggie-review --snapshot tests/commands/test_auggie_review_secret_scan.py --no-post-pr --no-remediation-offer`, then the same on a temporary file inside the worktree holding one fake secret made at run time, run from this worktree's project copies (`make sync-dev`, no install, its environment first on `PATH`). `./artifacts/t4-live.md` records that the project copies were the ones loaded (a run on the `~/.claude` copies does not count), a Secret scan line in both, one hit with the right line in the second, no Augment or Kingfisher program launch and no planted value in either report (M6).
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:79

## Task 5: Write the coverage and commit-hook record and the user notes

Depends on: Task 4

Create `docs/developer-guide/auggie-review-secret-scan.md`: the Task 2 results; what issue 1793's live runs showed and did not show for database injection, browser injection and layering violations (read PR 1872's text and the issue 1793 comment of 2026-12-26), with a recommendation and no tool chosen; the three commit-hook choices (keep detect-secrets, replace it, run both), each one's effect on `.secrets.baseline` entries, a recommendation, and the owner's choice as recorded or "not yet decided". Send the three choices and the recommendation to the owner through the coordinator and record when it was sent. State the known limits: without the scanner the input copies are saved as today; that the lead and reviewer read only the copies rests on instruction, not tool permissions; code search and `codegraph_search` results are not masked (M1); values the scanner misses are not masked; the `.github/workflows/test.yml` jobs install only the `dev` extra, so real-library tests are skipped there; the custom secret hook runs on YAML files only. Add the scan and the optional install to the `/sc:auggie-review` section of `docs/user-guide/commands.md` and one entry to `CHANGELOG.md`.

Covers: REQ-1854006, REQ-1854007

Acceptance criteria:
- Each coverage statement is marked observed or untested and names its source.
- All three hook choices and their baseline effects are present, the message to the coordinator is recorded, and no hook file changes.
- No planted value appears in any of the three documents.
