```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 1
confidence_calibrated: null
citations_total: 0
citations_revalidated: 0
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: null
```

review: 1 of 4

## In plain words

Background: This is the advisory review of the plan for issue 1477 (remove the helper-agent rule from post-release and leave `.dev/` out of its change lists). One independent read-only reviewer compared the plan with the issue text and the real files.
What each answer does: No answer needed.
Risks: This was a single-reviewer pass (Tier 1). The blind confidence grading and the separate evidence-validator agent did not run, so the status is partial. I re-read the one blocking finding on disk myself and it is real.

## Coverage

Every requirement of the issue maps to a task: helper-start conditions (Task 1), pinned asserts (Task 2), additive diff command and categorize rule (Task 3), `drift` excludes `.dev/` (Task 4), one drift test (Task 5), CHANGELOG entry (Task 6). No task is extra. The size report belongs to `/sc:pr-submit`, not the plan.

## Findings

- F1 Blocking (Missing): Task 6 says `make verify-sync` "still" passes, but the plan never runs `make sync-dev`. In this worktree `.claude/` holds only `cache` and `settings.json` (checked on disk, 2026-12-19), and `Makefile` `verify-sync` fails for a skill missing from `.claude/skills/`. Following the plan as written, that acceptance check cannot pass. Fix: Task 6 runs `make sync-dev` first (its output stays unstaged) and then `make verify-sync`.
- F2 Note: `src/superclaude/skills/sc-post-release-protocol/SKILL.md` (Drift route section) says the route prints one `PATH` line for every path that changed. After Task 4 that skips `.dev/`. The issue's file list does not include `SKILL.md`, so it is left alone and named in the pull request.
- F3 Note: Task 2 says "the four kept asserts"; there are three assert statements covering four phrases. Wording only.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: 0 / 0

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "`make verify-sync` and `make lint` still pass", "refs": ["Task 6"], "claim": "Task 6 expects make verify-sync to pass but never runs make sync-dev, and .claude/skills is absent in this worktree, so the check fails."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`make verify-sync` and `make lint` still pass", "refs": ["SKILL.md Drift route"], "claim": "The Drift route prose in SKILL.md says every changed path is printed; after Task 4 paths under .dev/ are not. Outside the issue's file list, so left alone."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Keep the asserts for \"exactly `Read, Grep, Glob`\"", "refs": ["Task 2"], "claim": "Task 2 says four kept asserts; there are three assert statements covering four phrases."}
```
