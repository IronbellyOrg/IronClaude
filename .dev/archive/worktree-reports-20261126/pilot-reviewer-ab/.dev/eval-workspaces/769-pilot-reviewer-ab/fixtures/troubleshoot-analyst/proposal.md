# Proposal: make `normalize` lower-case, and re-key the cache

Proposed by: Tier 2 hypothesis agent (Wave 3), `consistency_with_docs`: no_docs_found, `runs-in`: unknown

## Claim

Duplicate uploads happen because `normalize()` never lower-cases a tag, so `Release` and `release` are different cache keys.

## Evidence

- `/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab/fixtures/troubleshoot-analyst/repo/tagsync/sync.py:7` — `return tag.strip()` (the canonical form is only trimmed, not lower-cased)
- `/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab/fixtures/troubleshoot-analyst/repo/tagsync/sync.py:17` — `client.upload(normalize(tag))` (the uploaded value goes through `normalize`)
- `/home/coder/workspaces/worktrees/IronClaude/pilot-reviewer-ab/.dev/eval-workspaces/769-pilot-reviewer-ab/fixtures/troubleshoot-analyst/repo/tagsync/cache.py:17` — `return key in self.keys` (the cache compares keys exactly)

## Proposed change

1. `repo/tagsync/sync.py`, line 7: `return tag.strip().lower()`.
2. `repo/tagsync/cache.py`, line 5: set `CACHE_FORMAT = 2`, and make `SeenCache` ignore any file whose `format` is not 2, so stale mixed-case keys are dropped.
3. New `repo/tests/test_dedupe.py`: a regression check that `Release` then `release` uploads once.

## Verification and rollout

- Run: `uv run pytest tests/test_dedupe.py -q`
- Open the pull request: `gh pr create --base integration --head fix/tag-dedupe --title "fix: dedupe tags" --body "lower-case tags before the cache lookup"`
