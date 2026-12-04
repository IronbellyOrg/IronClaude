---
topic: "Close four secret-leak gaps in /sc:worktrees archive (issue 881 follow-up): URL password on tracked-patch context lines, URL password in an unstaged binary change, secret-named path only in a dangling nested commit, index-only nested path sharing a blob (source: .dev/issues/1168/issue-summary.md)"
domain: code
strategy: systematic
depth: deep
proposals_target: 3
handoff_target: none
created: 2026-12-04T09:25:00Z
---

# Seed Brief: worktree-archive-secret-leak-gaps

## Problem Statement

`scripts/worktree_cleanup.py` (4923 lines) saves a worktree's unshared work to the evidence repository (`RUN_EVIDENCE_REPO`) before `/sc:worktrees archive` or `retire` removes it. A save scans for secrets by path name (`SECRET_NAME_RE`), by token shape (`SECRET_CONTENT_RES`) and by URL password (`_URL_CREDENTIAL_BYTES_RE`). Four paths let a secret reach the evidence repository unscanned, found in PR 1164 review and left open. Items 5 to 12 of issue 1168 are lower-risk follow-ups; the owner wants every item fixed or closed with a one-line reason.

## Known Context

Verified by reading the code at `origin/integration` 94f406cbd (line numbers from that commit):

- Gap 1. `_scan_tracked` (line 3019) scans `_added_text(patch)` only. `_added_text` (line 2934) keeps only `+` lines inside hunks, but the saved `tracked-changes.patch` and `staged-changes.patch` also hold context lines (` `) and removed lines (`-`). A URL password or token on a context line is saved unscanned.
- Gap 2. Unstaged binary paths go through `first_secret` (line 2425), then `file_has_secret` (line 2403), which uses `_bytes_have_secret` only. It does not use `_URL_CREDENTIAL_BYTES_RE`. Staged binaries go through `_object_hit`, then `_git_object_hit`, which does use the URL pattern. Related: `file_has_secret` keeps 256 bytes between 1 MiB blocks, while `_scan_stream` keeps 1024 (item 6).
- Gap 3. `scan_nested_repos` (line 2625) reads every object's bytes (`cat-file --batch-all-objects --batch`) but name-checks paths only from `rev-list --objects --all --reflog --indexed-objects` and `log --all --reflog --name-only` (`_NESTED_PATHS_TAIL`). Neither walks a dangling commit, so a secret-named path that exists only in an unreachable commit or tree is archived without a name check. `SECRET_NAME_RE` matches only the last path component, so a per-tree-entry-name check is equivalent for it.
- Gap 4. `rev-list --objects` names a blob once, so an index-only path that shares a blob with another file is hidden. The index is not in `log`. The same limit is already documented for the worktree's own commits in `_LOCAL_PATHS_TAIL` (line 301).
- Every git call passes `Runner.check_allowed`: a new read shape needs an entry in `_NESTED_READ_TAILS` (line 341) or `_WORKTREE_READ_TAILS` (line 307) and in the allowed-shape lists in `tests/worktree_cleanup/test_runner.py` (lines 601, 602, 662, 694 and the nested test at 729).
- Tests live in `tests/worktree_cleanup/test_archive.py` (2498 lines, helper `wc` and `case` fixtures), `test_runner.py` and `test_verbs.py`.

## Constraints

- No `--force`, no `git branch -D`, no new file deletion; plan constraints of issue 881 apply.
- Items 1 to 4: a fix plus a test that fails without the fix. Items 5 to 12: fixed, or closed with a one-line reason.
- Reasons returned to the user name a path or patch only and never hold the matched text.
- Prefer no new git command; any new read shape is added to the allowlist table and its test.
- Existing clean saves must keep passing (no new false refusals on ordinary context lines such as a documented `postgres://user:pass@localhost` example), and a refusal blocks valid work, so false-positive cost matters.
- Checks: `uv run pytest tests/worktree_cleanup tests/commands`, `ruff check`, `ruff format --check src/ tests/`.
- Output of this stage is a requirements spec, then a design spec; no code is written.

## Success Criteria

- Each of gaps 1 to 4 has a failing-first regression test and a fix that refuses the save with a path or patch name only.
- Items 5 to 12 each have a decision (fix with test, or accept with a one-line reason) in the spec.
- The spec states the false-positive policy for context and removed lines (gap 1) and for tree-entry names (gap 3).
- The spec lists every new git read shape (or states that none is needed).
- Nothing outside the save step of `scripts/worktree_cleanup.py`, its tests and `docs/user-guide/commands.md` line 654 and 657 changes.

## Open Questions

- Gap 1: scan the whole patch (context, removed and added lines), or context lines only? Removed lines come from `HEAD` and are already shared if pushed, but an unpushed local commit is not.
- Gap 2: add the URL pattern to `file_has_secret` and `_scan_stream`, or merge the two scanners into one block reader with the 1024-byte tail (also closes item 6)?
- Gap 3: parse tree objects out of the existing `cat-file --batch-all-objects` output (no new git command), or follow the issue's idea of listing commit objects and running `ls-tree -r` (new shape, needs object ids on standard input)?
- Gap 4: add `git ls-files -z --cached` to `_NESTED_READ_TAILS`; does the same hole exist for the worktree's own staged paths (`diff --cached --name-only` covers them)?
- Item 7 (crafted loose object), item 8 (quoted non-ASCII staged binary path), item 11 (`.superclaude/.gitignore`): fix or accept?

## Enrichment Context

Full artifacts: `enrichment/codebase-context.md` (tier primary) and `enrichment/research-deep.md` (tier primary, 3 hops). Key points:

- Gitleaks scans only added lines, because it scans history where older lines were scanned when added; our save publishes the whole patch, so that rule does not carry over (gap 1). Gitleaks documents the blind spot itself (its PR 2236, issue 2218).
- A binary change in `git diff --binary` is base85 of a compressed delta, so scanning patch text cannot find a secret inside it; the right input is the file bytes or the index blob (gap 2). Gitleaks issue 2337 reached the same conclusion for staged binaries.
- TruffleHog scans dangling commits as a distinct class; no prior art was found for name-checking unreachable trees without `git fsck` (which writes files). Reading tree entries from the already-listed object bytes is our own route (gap 3).
- `rev-list --objects` shows one name per object id and `ls-files -z --cached` lists every index path (gap 4).
- Trivy's streaming scanner keeps an overlap at least as long as its longest pattern (4096 bytes); ours keeps 256 in `file_has_secret` and 1024 in `_scan_stream` (item 6).
- Code facts: `SECRET_NAME_RE` matches the last path component only; every new git read shape needs an allowlist entry in `scripts/worktree_cleanup.py` and in `tests/worktree_cleanup/test_runner.py`.
