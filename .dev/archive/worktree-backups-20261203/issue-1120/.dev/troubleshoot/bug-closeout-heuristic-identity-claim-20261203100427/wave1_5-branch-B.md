# Wave 1.5 branch B (architectural-doc lookup), returned by troubleshoot-analyst, persisted by the parent

Currency verdicts stay `unknown` for every hit: the parent did not collect mtimes for this run (the files are the ones this very pull request edits, so a currency check against themselves carries no information) and the analyst cannot read mtimes.

```json
[
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1120/docs/designs/sc-closeout.md",
    "summary": "The design spec for /sc:closeout. Sections 2.2 and 4.3 to 4.4 describe branch-landed.sh as the only place that decides whether a PR merged. match= is set only for MERGED. It compares the PR's file set (three-dot diff) with the merge's file set (diff-tree). For a rebase merge with K > 1 there is an identity check on the %at %s pair. Line 282 holds the claim under review (A squash merge never passes ... and a two-parent merge never passes). Lines 284 and 296 refer to the same identity check.",
    "currency_verdict": "unknown",
    "reason": "No line-start header markers (Last reviewed, Status, Owner, Updated). Line 3 is a bold Status line saying the design is not built (stale, the script exists now); line 6 gives Revision 5 (2026-11-19)."
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1120/docs/designs/issue-closeout-coordinator-route.md",
    "summary": "A design for routing issue closeout through the coordinator. It mentions branch-landed.sh seven times and uses the MERGED and match= output as an input. It does not define the match= or identity-check logic.",
    "currency_verdict": "unknown",
    "reason": "Line 3 starts with Status: design, revised 2026-12-01; its baseline is an older commit, so its line citations may not match the current script."
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1120/src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md",
    "summary": "Lists the changes IronClaude made to the adapted branch-landed.sh, including the added held-versus-merged match= check. Not read in full by the analyst (count grep only).",
    "currency_verdict": "unknown",
    "reason": "Header not read; markers unconfirmed."
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1120/src/superclaude/skills/sc-closeout-protocol/refs/result.md",
    "summary": "The result-block reference; a consumer of the match= value (count grep only).",
    "currency_verdict": "unknown",
    "reason": "Header not read; markers unconfirmed."
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1120/src/superclaude/skills/sc-closeout-protocol/refs/settle.md",
    "summary": "The settle reference; consumes match= (differs escalates and writes nothing) (count grep only).",
    "currency_verdict": "unknown",
    "reason": "Header not read; markers unconfirmed."
  },
  {
    "doc_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1120/src/superclaude/skills/sc-closeout-protocol/SKILL.md",
    "summary": "The skill entry point; runs branch-landed.sh as step 1, the truth check, and acts on the token (count grep only).",
    "currency_verdict": "unknown",
    "reason": "Header not read; markers unconfirmed."
  }
]
```

Analyst note: the plugin mirror of branch-landed.sh carries the same header text, so a fix to line 34 needs a matching change there.
