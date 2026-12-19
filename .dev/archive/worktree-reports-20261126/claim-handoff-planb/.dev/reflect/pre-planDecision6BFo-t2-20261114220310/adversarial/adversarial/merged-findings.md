# Merged findings (base V3, provenance tags in brackets)

Plan: .dev/tasks/to-do/TASK-WF-planDecision6BFo-20261114-174909/TASK-WF-planDecision6BFo-20261114-174909.md (base 0406ef5b0)

| ID | Verdict | Severity | Task | Citation | One-line fix | Raised by |
|---|---|---|---|---|---|---|
| M1 | CONFIRMED | blocking | T9 (also T12) | plan line 168; claim.md:93 (a none claim writes no worktree.json and creates no worktree) | Name a source that exists at adoption (the watcher store's `claimed` entry in dispatch.json read-only, plus `.dev/issues/<N>/issue-summary.md` in the claiming checkout) and pin it with a test [V3] | V3 F1 |
| M2 | CONFIRMED | blocking | T3, T9 | plan lines 69, 168; record.py:380-419 (lock released at with-exit) | Add a per-issue adoption/start reservation keyed (issue, stage) before worker-start, with plan-hash rows beneath it; add a duplicate-adoption test [V3, V2] | V2 F2, V3 F2 |
| M3 | PARTIAL | medium | T3, T9 | plan lines 73-78, 168 | Add tests that duplicate approvals and a crash around worker-start or reply yield at most one start or continuation; define recovery after an uncertain launch [V2] | V2 F2 (second half) |
| M4 | CONFIRMED | medium | T3 | record.py:391-405 (no O_CREAT, lock_missing; LockHeld on contention) | Add an init step (0700 dir, 0600 lock file), say LockHeld means retry the append, test both [V1, V3] | V1 F1, V3 F3 |
| M5 | PARTIAL | medium | T4, T6, T16 | source.md:1; plan lines 90-93, 263 (T16 lists "label with Status move" as an input; T4 does not check it) | State in T4 whether a Status move is required evidence or reported-only, add a matching negative test, align T16; if required, label alone is refused [V2] | V2 F1 (graded blocking; downgraded) |
| M6 | PARTIAL | minor | T5, T6 | plan lines 108, 128; github.py:106-108, 228-244; test_security_invariants.py:239-241 | Reword the test: no `--method` other than GET, no mutation or write endpoint, fixed GraphQL queries allowed [V2] | V2 F3 (graded blocking; downgraded) |
| M7 | PARTIAL | minor | T11 | test_no_text.py:66, test_security_invariants.py:67,79-81, test_launch.py:36 | Name PROMPT_SHAPE, _PROMPT_RE, PROMPT and the accepted/rejected lists; "113 mentions" count unverified [V1] | V1 F2 |
| M8 | PARTIAL | minor | T8-T10 | plan lines 149-188 (Depends lines are acyclic) | Say the T8 live run uses a hand-written throwaway brief and T9/T10 are written after its receipt [V1] | V1 F3 |
| M9 | CONFIRMED | minor | T4 | predicates.py:85,96,109,137 (assignees are logins, actor_id is int, CommentEdit has author_login only) | State the login-to-id mapping and which fields T5 supplies [V1] | V1 F4 |
| M10 | REJECTED | - | T16, T17 | plan line 20 (lines are declared origin/master lines) | None; re-read after the rebase as the plan already says | V1 F5 |
| M11 | REJECTED | - | T18 | plan lines 290-297, 302 (Q35-Q41 recorded with options and answers) | None | V1 F6 |
| M12 | PARTIAL | medium | T11, T16 | SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:261-265 | Add the document to T16's check list (the "not supervised workers" part stays true for the claim session) [V3] | V3 F4 |
| M13 | PARTIAL | minor | T12 | tests/commands/test_issue_command.py:112-113 | Name the file and run it in T12 [V3] | V3 F5 |
| M14 | CONFIRMED | medium | T14, T15 | tests/hooks/test_launch_level_guard_l2_tokens.py:150 | List plugins/superclaude/hooks/scripts/launch-level-guard.sh and the test in both tasks [V3] | V3 F6 |
| M15 | CONFIRMED | medium | T14 | orca_worktree.py:1485,1747,1849-1866 | Add an `orca_worktree.py pending --level <w>` subcommand and split T14 into (a) guard allow-list and release, (b) binding [V3] | V3 F7 |
| M16 | CONFIRMED | medium | T7, T9 | WORKER-CONTRACT.md:304 | Extend the Worktree slot to `path:<existing worktree>` in T9; add a test that T7's Guard, Chain and Outward lines equal section 5 [V3] | V3 F8 |
| M17 | CONFIRMED | minor | T5 | github.py:201-225 | Say T5 calls `_argv_rest_page(n, "comments", page, <new jq>)` [V3] | V3 F9 |

DEBATE-FOUND: none.

## Overall verdict: FAIL
Confirmed blocking findings exist (M1: T9 names a discovery source that a `--pipeline none` claim never creates; M2: T9 takes its lock by creating an approval row whose key needs a plan hash that does not exist yet). Everything else is a medium or minor fix; the approval-core design, line citations and G1/G2 handling otherwise hold. Residual doubt on M5: the owner's Decision 3 text was not available to the debate.

## Convergence score: 0.53
(9 of 17 points where the cards' own grade equals the ruling; below the 0.80 default, resolved by evidence at quick depth.)
