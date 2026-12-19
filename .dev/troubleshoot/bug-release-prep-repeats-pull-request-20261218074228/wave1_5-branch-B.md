# Wave 1.5 branch B: architectural-doc lookup (preliminary, as received)

Worker: troubleshoot-analyst (lens: documentation branch B). Persisted by the parent on receipt, 2026-12-18T07:44:40Z. Not degraded. Every verdict is the worker's preliminary `unknown`; the parent finalizes below.

```json
[
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/docs/developer-guide/release-pipeline.md",
    "summary": "Architecture page for the release pipeline. Line 88 says release prep ends at its open pull request and prints no command; line 97 says prep is not run again after the merge; lines 98 and 101 say prep goes through /sc:pr-submit --monitor 3 and stops at the person's merge. It does not mention pr-submit's held draft report or its gh pr ready clear command.",
    "currency_verdict": "unknown",
    "reason": "no header markers with the pattern. Line 5: every line reference is to tag v6.4.0 (commit f06c16c61) and the docs-update parts are newer than that tag."
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/docs/user-guide/commands.md",
    "summary": "User guide section for /sc:release-prep (lines 465-500). Says the command never prints a command for you to run for the docs, and that PREP_PR_OPEN means prep ends here and prints no command for you to run. Does not describe what prep says when pr-submit holds the pull request as a draft.",
    "currency_verdict": "unknown",
    "reason": "no header markers with the pattern. Line 9: Last Updated 2026-12-16, checked against tag v6.4.1 (commit 34ce1fded). Lines 467 and 484 still say to run prep again after the merge, while line 486 and release-pipeline.md lines 97 and 105 say it is not (internal contradiction in the guide)."
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/docs/developer-guide/pr-submit-merge-guard.md",
    "summary": "Design page for the pr-submit merge guard. Section 6 (line 83) says every exit that made no confirmed final release leaves the pull request a draft and reports merge_guard: held with the clear command gh pr ready <N> --repo \"$REPO\". Source of the command prep repeated. Does not mention release prep.",
    "currency_verdict": "unknown",
    "reason": "no header markers found"
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/docs/developer-guide/release-procedure.md",
    "summary": "Operator steps for a release done by hand. Step 7 (line 84) opens the release-prep pull request with /sc:pr-submit --monitor 3; step 8 (line 90) merges it by hand after reading the review state. Says nothing about a held draft or relaying gh pr ready.",
    "currency_verdict": "unknown",
    "reason": "no header markers found"
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/docs/testing/v6.4.0/sysop/E15-release-prep.md",
    "summary": "Test script for /sc:release-prep at tag v6.4.0: five edited paths, early check with at most 2 repairs, one prep commit, stop at the owner's hand merge. A grep for held, draft and gh pr ready found nothing.",
    "currency_verdict": "unknown",
    "reason": "no header markers found. Text says all paths and line numbers are at tag v6.4.0 (commit f06c16c61)."
  }
]
```

Worker notes (data): `CLAUDE.md` and `KNOWLEDGE.md` have no release-prep or `gh pr ready` hits; `PLANNING.md` was not confirmed to exist. `release-pipeline.md` and `commands.md` already say "prints no command", so the held-draft case is a gap in them, not a contradiction. Also mentioning release-prep and not opened: `docs/releases/v6.4.1.md`, `docs/getting-started/upgrading.md`, `docs/designs/sc-release-testing.md`, `docs/testing/release/G06-pr-git-closeout.md`.

## Finalized currency verdicts (parent, 2026-12-18T07:45:00Z)

Step 1 (file times): every doc and both code files report the same filesystem time (epoch 1797579315, the checkout time), so no doc is 90 days or more behind the code. Last-commit dates for context: release-pipeline.md 2026-12-17T23:35:50Z, commands.md 2026-12-18T00:01:53Z, release-procedure.md 2026-12-17T23:02:59Z, pr-submit-merge-guard.md 2026-12-15T17:51:56Z, E15-release-prep.md 2026-12-15T14:09:41Z; the prep skill 2026-12-17T23:35:50Z and the prep command 2026-12-17T23:02:59Z.
Step 2 (header markers): none of the five docs has a Status:, Last reviewed: or Owner: header, so no stale marker applies.

| doc | final verdict | note |
|---|---|---|
| docs/developer-guide/release-pipeline.md | current | already says prep prints no command; silent on a held draft |
| docs/user-guide/commands.md | current | already says prep prints no command; lines 467 and 484 still say to run prep again after the merge, which contradicts line 486 (not this bug) |
| docs/developer-guide/pr-submit-merge-guard.md | current | source of the clear command; no change wanted here |
| docs/developer-guide/release-procedure.md | current | silent on a held draft |
| docs/testing/v6.4.0/sysop/E15-release-prep.md | current | pinned to tag v6.4.0 line numbers; treat its line numbers as advisory |
