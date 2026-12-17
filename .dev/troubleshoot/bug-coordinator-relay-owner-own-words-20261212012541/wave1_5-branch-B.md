# Wave 1.5 branch B (architectural-doc lookup), returned by troubleshoot-analyst, currency finalized by the parent

Currency method: file mtimes in this checkout are all `2026-12-09T21:46:18Z` (the checkout time), so they carry no information; the parent used `git log -1 --format=%cI -- <doc>` as the doc date and the commit dates of the rule change (ecea0ba3a, 2026-12-08) as the code date. No doc declares `Status: deprecated|archived` or `Last reviewed:` older than 6 months. Where the date source is not decisive the verdict stays `unknown`.

```json
[
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1078/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md",
    "summary": "Documents the Ruling rule end to end: E-HALT-QA and E-NO-RULING halts are never asked; a person's confirmation counts as their own chat message, a dashboard response or a coordinator's specific relay that quotes the person's words and names the exact scope (relay has no release gate, dashboard clause applies once the answer path is released); anything else is executor-invented approval. Key lines 720, 725, 2207, 888-896, 1942 (L17), 2042 (C10). Parent verified line 719 and line 888 still say 'only the person gives a Ruling (D2)' with no relay channel, while lines 720 and 725 give the three-channel text.",
    "currency_verdict": "current",
    "reason": "Last commit 61c132c7e on 2026-12-08T04:11:13Z (glossary Ruling row names the three channels), the same day as the rule change; no deprecated/archived marker (frontmatter is lowercase YAML status: Draft, updated_date 2026-11-12). CAUTION: internally inconsistent, lines 719 and 888 are older wording."
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1078/docs/designs/orchestrator-mode.md",
    "summary": "Design for the orchestrator sweep and decline rules; line 492 treats a Ruling halt as person-only; it does not discuss relay.",
    "currency_verdict": "unknown",
    "reason": "Header 'Status: design for review, issue #339 Phase 1, written 2026-11-08'; predates the 2026-11-17 and 2026-11-26 D2 amendments and the 2026-12-08 relay clause; tangential."
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1078/docs/designs/issue-closeout-coordinator-route.md",
    "summary": "Closeout route design; line 49 says the person's words never replace the branch-landed token; line 131 mentions Ruling in a long line the worker did not read. Low relevance.",
    "currency_verdict": "unknown",
    "reason": "Has a Status: line (content too long to show); no Last reviewed, Owner or Updated markers."
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1078/docs/designs/sc-closeout.md",
    "summary": "Numbered owner/orchestrator Rulings that bind the closeout design; design decisions, not the /sc:implement Ruling ledger. Likely a false positive.",
    "currency_verdict": "unknown",
    "reason": "No header markers; line 15 dates its Rulings 2026-11-18 and 2026-11-19."
  }
]
```

Worker caveat: it read `WORKER-CONTRACT.md` only through Grep for this branch; the parent has read WC-3 lines 55-67 directly.
