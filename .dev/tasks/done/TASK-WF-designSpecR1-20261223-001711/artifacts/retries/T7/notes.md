7757629ccbce02f24c2c4e613551591bb5d5cde0
A3 r3-1 N3.1 minor src/superclaude/cli/sweep/probes.py:1573 ac=scope n,n,n,n The excluded-contract pattern matches only an unindented, unquoted status or review_verdict line; this fits the real contract format.
A3 r3-1 N3.2 minor src/superclaude/cli/sweep/probes.py:1634 ac=scope n,n,n,n The memo key covers source.md only, so a contract that turns failed during one collect call is not seen; this follows the task text.
A3 r3-1 N3.3 minor src/superclaude/cli/sweep/probes.py:1713 ac=scope n,n,n,n A failed read of the main checkout gets the label main checkout through unknown_worktree while main_checkout stays False; outside the task's activity rule.
superseded A1 r1-1 F1.2 minor tests/sweep/test_probes_allowlist.py:4926 ac=T7.AC2 n,n,n,n Only the start shape of the tied package was tested at attempt 1; attempt 3 added the complete-ended test.
superseded A1 r1-1 F1.3 minor src/superclaude/cli/sweep/probes.py:1573 ac=scope n,n,n,n The excluded-contract pattern misses a quoted status or a trailing comment that the gate reader accepts; the writers emit bare column-0 lines.
superseded A1 r1-1 F1.4 note src/superclaude/cli/sweep/probes.py:1634 ac=scope n,n,n,n The memo caches the contract exclusion under a key that tracks only source.md.
superseded A1 r1-1 F1.5 minor src/superclaude/cli/sweep/probes.py:1699 ac=T7.AC4 n,n,n,n An ambiguous worktree with a plan-stage word and no bound package carries package-unbound instead of a null reason; untested edge case.
