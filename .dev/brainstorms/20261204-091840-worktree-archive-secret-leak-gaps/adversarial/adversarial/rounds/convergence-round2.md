# Convergence tracking after Round 2

Source: the "Contested points" tables of `round2-advocate-A.md`, `round2-advocate-B.md`, `round2-advocate-C.md`. The 20 points that were already unanimous after Round 1 were not re-opened and no Round 2 text moved them (A and B restated C-003, C-006, X-003, X-004, X-005 and A-001, A-002, A-004, A-005, A-006 as settled; B's section 3b adds precision to C-004 without changing it).

| Point | A (R2) | B (R2) | C (R2) | Unanimous now | Merged resolution |
|---|---|---|---|---|---|
| S-003 | B order, commit 6 labelled fix, C mutate-restore | same | moves to B's ordered commits | yes | one behaviour-preserving commit per extraction, one commit per gap fix, red run recorded in the PR body |
| C-007 | item 5 fix + C link controls, item 7 in the `shortcut:` text | same | same | yes | item 5 FIX with controls; item 7 accepted in `_unread_git_data`'s shortcut comment |
| C-008 | moves to B fold + residual | B fold + residual | same | yes | one reader, 1024-byte tail, 500-byte JWT test, longer tokens an accepted limit |
| C-009 | moves to C (accept) | moves to C | C | yes | item 8 accepted (fails closed); `_c_unquote` a follow-up |
| C-010 | A/C reply interception + C spy control | moves to A/C | same | yes | deterministic reply interception for 9a and 9b; bound spy plus inert-callable control |
| C-011 | A wording + verbatim block + C test | A wording, verbatim | same | yes | "`archive` stops only for rules 1 to 5, plus a process inside under `--as`; ..." |
| X-006 | moves to C (one test) | moves to C | C | yes | one assertion in `tests/commands/test_worktrees_command.py` |
| A-003 | REJECT | REJECT | REJECT | yes | check every entry, split on newline, parity test |
| A-007 | QUALIFY | QUALIFY | QUALIFY | yes | in-test precondition asserts plus observed red runs |

New merged decisions from Round 2 (not diff points, carried into scoring and the merge): the gap 1 exemption regex of `round2-advocate-B.md` section 3a with its probe table as a no-git test; reword `scripts/worktree_cleanup.py:2433` to a documentation host; the tree-parser contract of B section 3b; commit 6 is a fix; the C feasibility, traceability and regression tables.

Result: 29 of 29 points unanimous (100%) after Round 2; 100% after Round 1 by the majority rule. Threshold 0.75 held in two consecutive rounds and all three taxonomy levels are covered, so Round 3 is skipped (log: "Round 3 skipped: convergence 100% >= 75%"). Status before the invariant gate: CONVERGED.
