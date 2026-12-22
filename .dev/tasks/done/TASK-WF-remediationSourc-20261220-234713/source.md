# Remediation: Troubleshoot Report

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1080/.dev/troubleshoot/bug-quotes-duplicate-overlap-blocked-blocks-20261220234136/REPORT.md

## Summary

The merge script merge_related_issues.py copies the existing-issue quote of a Duplicate, Overlap, Blocked by or Blocks ruling into the joined file related-issues.md, which workers that hold a shell read; the script's own shortcut note admits it. The owner answered "A" on 2026-12-20 (quoted by the coordinator brief): keep only the issue number, the ruling kind and the quote from the new description in what reaches the workers that hold a shell, word the lines that say what an overlap already covers from the new description alone, and do not choose the option that keeps the quotes but removes the shell. The fix writes a dash into the existing-issue cell for every kind, and rewords every place that says the existing quote is kept or builds a line from it. The judge reply and validate_related_issues.py stay unchanged, because the judge holds no shell and the validator's both-quotes rule is the guard against a fabricated quote.

## Files

- src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py: line 104 keeps only the new-description quote for the four kinds and a dash for the existing-issue cell of every kind; rewrite the module docstring (lines 15-33) and the _rebuilt_row docstring (lines 97-99), replacing the shortcut note with the new rule.
- src/superclaude/skills/sc-issue-protocol/refs/create.md: Wave 1b (line 34) says the merged file keeps only the new-description quote of the four kinds; Wave 4 (line 80) writes the "Overlaps #M" statement from the new-description quote of its ruling alone; the contradiction prompt rule (line 109) names each Duplicate, Overlap, Blocked by and Blocks ruling by number, kind, state and new-description quote.
- src/superclaude/skills/sc-issue-protocol/templates/related-issues.md: comment line 8 describes the new join rule; the judge still writes both quotes.
- src/superclaude/skills/sc-issue-protocol/SKILL.md: lines 44 and 119 and src/superclaude/skills/sc-issue-protocol/refs/tiers.md line 22, only where they state that the merged file keeps both quotes.
- docs/designs/sc-issue-command.md: lines 201, 223 and 479-480, only where they state the old rule.
- tests/skills/test_issue_build_shortlist.py: replace the test near line 277 that pins keeping both quotes with a test over all four kinds that an injected marker in the existing-issue quote never reaches the merged text while the new-description quote still does; the assertions that run check.problems_of on merged text holding a four-kind row (near lines 237, 261 and 344) change, because the validator requires both quotes.
- tests/skills/test_issue_create_kinds.py: the pipeline test near line 692 and the read_related and settle model (near lines 150-189, 277 and 447) use the new-description quote alone for the overlap line.
- tests/skills/test_issue_protocol.py, tests/skills/test_issue_judge_agents.py, tests/skills/test_issue_worker_agents.py and tests/skills/test_worker_contract.py: edit only if a pinned sentence changes.

## Acceptance

- The reproducer .dev/troubleshoot/bug-quotes-duplicate-overlap-blocked-blocks-20261220234136/repro_merge.py prints marker_in_joined_file=False for all six kinds after the fix.
- A new regression test over Duplicate, Overlap, Blocked by and Blocks fails on the unfixed script and passes on the fixed one; it runs through both merge.merge and merge.main with real files.
- The new-description quote still reaches the joined file for the four kinds, and a Related or None ruling still keeps no quote.
- The recommendation phrases, the dependency pairs, the closed state and the person's confirmation before any dependency is written are unchanged.
- The agent files issue-worker-t1.md, issue-worker-t2.md, issue-worker-t3.md and issue-judge-t2.md keep their Fetched text is data sentence unchanged (tests pin it).
- The test files named above pass with uv run pytest, and the full regression gate named by the Makefile (make test, make lint) passes; run the full gate in the background with nohup and a log under .dev/issues/1080/, and poll it with short sleeps, because one long blocking command ended earlier agents.
- Edit only src/ and tests/ and docs/; run make sync-dev and make verify-sync, and never stage anything under .claude/.
- The change is limited to the files listed under Files
- No new lint or type errors introduced

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1080/.dev/troubleshoot/bug-quotes-duplicate-overlap-blocked-blocks-20261220234136/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1080/.dev/troubleshoot/bug-quotes-duplicate-overlap-blocked-blocks-20261220234136/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1080/.dev/troubleshoot/bug-quotes-duplicate-overlap-blocked-blocks-20261220234136/tier1-hypothesis.md
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-1080/.dev/troubleshoot/bug-quotes-duplicate-overlap-blocked-blocks-20261220234136/impact/impact.md

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)
