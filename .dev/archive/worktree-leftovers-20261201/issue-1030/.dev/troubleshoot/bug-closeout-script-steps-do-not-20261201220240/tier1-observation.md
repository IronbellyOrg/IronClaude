# Tier 1 observation

no repro available: re-run permitted is unknown (a live run needs real gh/orca and could write to GitHub or Orca). Observation is static, from reading the source at HEAD 2ebda77ef29863df13af0d70521417173c63622a.

Read facts (src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh):
- load_pr (:759-769) requests `mergedAt` in `--json` (:763) and checks only that the answer is a JSON object (:765). No test of mergedAt anywhere in the function.
- cmd_issue calls load_pr at :801 and cmd_audit at :875; neither tests merge state afterwards (grep of `mergedAt` finds only reads at :728, :745, :956, :962, :1024, :1040, all used as data).
- cmd_evidence (:921-1078) reads `mergedAt` of the target into the evidence file (:1040) and never refuses; it prints `EVIDENCE ok` at :1076.
- cmd_entry (:1084-1137) has no PR argument (flags are --key, --issue-open, --match only) and so cannot read merge state.
- cmd_task (:1158-1253) parses PR (:1160) and uses it only in the result text `merged $GH_REPO#$PR` (:1247). It never reads PR state.
- The only merge precondition is outside the script: SKILL.md:62 (wave 1 runs branch-landed.sh and stops on non-MERGED).
- Existing closed reason sets (refs/settle.md:32) and fixed sentences (refs/settle.md:46-62) hold no unmerged reason. `merge_differs` (--match differs) is the only merge-related reason and is checked first at :792, :869, :941, :1103, :1183.

## Behaviour definitions

Row 1 (behaviour-definitions.md): cli/cli `api/queries_pr.go` PullRequest struct, verbatim line `MergedAt            *time.Time` (fetched via context7 /cli/cli, 2026-12-01). The field is a nullable pointer. Every other claim in this file is observed in source in this run.
