# Invariant gate resolution (Round 2.5)

Gate: 2 HIGH UNADDRESSED items (INV-003, INV-004) blocked convergence. Resolution by the orchestrator, after re-reading the evidence in this run:

- `source.md:21` (read): "Do not drop a protected record just to hit a byte target." Plan Task 4 (line 85, read) drops a row "when the length of the resulting document is still above `limit`". INV-004 stands: merged result B-3, Blocking (Safety).
- `src/superclaude/cli/issue_pipeline/discover.py:402-403` (probe evidence, matches the Tier 1 card F-05 citation) builds the file-scan set from `claimed` entries; the plan's Constraints line 19 says no production change to `discover.py`. INV-003 stands: merged result B-2, Blocking (Missing).

After these two items are in the merged result as Blocking, no HIGH invariant is unaddressed. MEDIUM items INV-002 and INV-012 become M-9 and M-10.
