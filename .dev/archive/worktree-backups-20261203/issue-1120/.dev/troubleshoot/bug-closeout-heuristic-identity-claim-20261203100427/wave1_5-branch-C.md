# Wave 1.5 branch C (semantic-restriction extraction), returned by troubleshoot-analyst, persisted by the parent

Entries relevant to the fix (the analyst returned 22; the rest restate the script's output contract and the design's write surface and are not affected by a wording change):

| source_file | file_line | quoted_text (verbatim, shortened with ...) | applies_to |
|---|---|---|---|
| src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh | 29-34 | "... one retry compares the net change of that many newest commits on the base, but only after each of them reads the same (author time and subject) as the pull request's own commit at the same place; a squash or a two-parent merge never does." | the claim under review (overclaim) |
| src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh | 164-166, 173 | "rebase_pairs <K>: 0 when each of the K newest commits on the base reads the same as the pull request commit at the same place (author time and subject), 1 when one differs or prints nothing (a two-parent merge prints no line), 2 when a call fails." | the identity check |
| docs/designs/sc-closeout.md | 282 | "... A squash merge never passes (its author time or subject is its own) and a two-parent merge never passes (it prints no line), so for them `match` stays `differs`. ... Any failed step, the identity check included, gives `match=unchecked`." | the claim under review (overclaim) |
| docs/designs/sc-closeout.md | 286 | "`differs` stops the writes: each `settle.sh` step, given `--match differs`, prints `escalated why=merge_differs` and writes nothing (decision D17 ...)" | merge_differs rule (unchanged) |
| tests/skills/test_closeout_protocol.py | 828-836, 941-947 | FORBIDDEN_IN_SCRIPT = ("merge-base", "--is-ancestor", "branch --merged", "rev-list", "git log", "python3"); no em or en dash; no /home/ or /Users/; file executable | branch-landed.sh text, comments included |
| tests/skills/test_closeout_protocol.py | 3969-3993 | NEVER_IN_A_SCRIPT = ("worker-release", "worker-stop", "worker-abandon", "worker-start", "orchestration send", "gh pr merge", "git push", "git commit", "git add", "gh issue reopen", "gh issue edit", "gh api -X", "--method") | branch-landed.sh and settle.sh text, comments included |
| tests/commands/test_closeout_command.py | 135-152 | plugin copies are byte copies of the src files and executable | plugins/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh must equal the src copy |

Analyst notes: line numbers come from the worktree file (the Augment snapshot on integration is older); the exact line of the Contract comment is approximate; the target of the second forbidden-word scan at test line 1441 was not confirmed.
