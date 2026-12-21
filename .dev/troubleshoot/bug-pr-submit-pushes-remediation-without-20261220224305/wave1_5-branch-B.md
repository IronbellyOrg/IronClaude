# Wave 1.5 branch B: architectural-doc lookup (analyst result, currency finalized by the parent)

Currency method (refs/doc-discovery.md section 2): the parent read every mtime with `stat`. All listed docs and all component files share the checkout mtime 1797806513 (2026-12-19 checkout time), so step 1 is "fresh" (0 days behind the code) for every row. Git agrees: `git log -1` on `src/superclaude/pr_submit/merge_guard.py` and on `docs/developer-guide/pr-submit-merge-guard.md` both give commit 36dccc59e at 2026-12-19T23:30:18Z. The analyst found no `Status:`/`Last reviewed:` header markers on any doc except the unrelated line 285 of branch-protection.md. Combination rule: fresh + no markers = `current`. A caveat the rule does not capture: `pr-submit-merge-guard.md` pins its line references to tag v6.4.0 (commit f06c16c61), so its line numbers are not current-code line numbers and are not used as citations here.

```json
[
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1153/docs/developer-guide/pr-submit-merge-guard.md",
    "summary": "The one developer page on the draft merge guard. It says the guard acts only at --monitor 3, and that --merge-guard off makes the guard a no-op (NOOP, reason mode_off) and prints 'Remediation is unprotected: --merge-guard off.' once. checkpoint_decision answers HALT_PR_NOT_OPEN when the PR is not open and is called at four sites, one of them the Wave 6 pre-push head guard; engage_decision and final_release_decision answer it through the shared read gate. It does not describe the pre-push OPEN check as its own contract, the lowercase stop codes, or what a push does for a merged or closed PR.",
    "currency_verdict": "current",
    "reason": "mtime fresh, no header markers; caveat: line references are pinned to tag v6.4.0"
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1153/docs/user-guide/commands.md",
    "summary": "Section /sc:pr-submit, lines 735-752. Merge guard defaults to draft and acts only at monitor 3; --merge-guard off leaves the PR untouched. The Worktree paragraph (line 752) is the only doc naming pr_head_mismatch as a stop code. It does not mention pr_not_open or a pre-push OPEN check.",
    "currency_verdict": "current",
    "reason": "mtime fresh, no header markers"
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1153/docs/user-guide/flags.md",
    "summary": "PR Submit flags table. Line 228 defines --merge-guard (draft default, off) at monitor 3 only; line 235 lists the guard's limits and says --merge-guard off is the supported path for draft-skipping workflows. No mention of a pre-push head or OPEN check, pr_not_open or pr_head_mismatch.",
    "currency_verdict": "current",
    "reason": "mtime fresh, no header markers"
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1153/docs/developer-guide/branch-protection.md",
    "summary": "Incidental: line 131 says a frozen proof run does not exercise the level 3 draft path. No head guard, stop code or OPEN check.",
    "currency_verdict": "current",
    "reason": "mtime fresh; the one 'Status:' match (line 285) belongs to an unrelated section"
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1153/docs/getting-started/upgrading.md",
    "summary": "Line 546, 6.4.0 upgrade row: the merge guard, --frozen-head, --worktree, and --merge-guard off as the way back to no guard. No head-guard detail.",
    "currency_verdict": "current",
    "reason": "mtime fresh, no header markers"
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1153/docs/developer-guide/release-pipeline.md",
    "summary": "Pointer only (line 15): --frozen-head built; links to the merge guard page. No head-guard content.",
    "currency_verdict": "current",
    "reason": "mtime fresh, no header markers"
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1153/docs/developer-guide/test-suite-and-ci.md",
    "summary": "Pointer only (line 45): tests/pr_submit/test_static_grep.py pins the pr-submit text for --frozen-head. No head-guard test is documented.",
    "currency_verdict": "current",
    "reason": "mtime fresh, no header markers"
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1153/docs/developer-guide/contributing-code.md",
    "summary": "Pointer only (line 81): src/superclaude/pr_submit/ is the pure decision core of /sc:pr-submit.",
    "currency_verdict": "current",
    "reason": "mtime fresh, no header markers"
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1153/docs/developer-guide/README.md",
    "summary": "Index entry (line 60) linking the merge guard page. No behavioural content.",
    "currency_verdict": "current",
    "reason": "mtime fresh, no header markers"
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1153/docs/developer-guide/documentation-index.md",
    "summary": "Index entry (line 121) for the merge guard page, added in 6.4.0. No behavioural content.",
    "currency_verdict": "current",
    "reason": "mtime fresh, no header markers"
  }
]
```

Searches with no hit (analyst): repo-root PLANNING.md, CLAUDE.md and KNOWLEDGE.md; everything under docs/reference, docs/analysis and docs/troubleshooting. Gap: no document states the contract that a remediation push first re-checks the PR is OPEN; the lowercase code `pr_not_open` appears in none of the docs.
