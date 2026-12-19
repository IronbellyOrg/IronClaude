# Debate Transcript (depth quick: Round 1 only)

Process note (fallback): advocate Task agents were NOT spawned. Each diff point was adjudicated by the orchestrator re-reading the cited plan and repo lines (the brief allows "yourself or via advocates"). Each point below states the steelman of the opposing card before the ruling. No Round 2 or 2.5 (quick).

## Evidence re-read
- Plan: all 18 tasks. Source: ./source.md line 1.
- claim.md:93 (none claim: no worktree, no `<D>/worktree.json`); orca_worktree.py write_record (worktree.json written by the `worktree` step the coordinator runs later).
- record.py:380-419 (lock needs existing file, no O_CREAT; LockHeld on contention; released on with-exit).
- github.py:106-108, 228-244; tests/issue_watch/test_github.py:255-258; test_security_invariants.py:239-241, 273.
- WORKER-CONTRACT.md:304; orca_worktree.py:1485,1747,1849-1866; tests/hooks/test_launch_level_guard_l2_tokens.py:150; tests/commands/test_issue_command.py:112-113; SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:261-265; predicates.py:85,96,137,163-169,254.

## Per-point ruling
| Pt | Steelman of the other side | Ruling | Evidence |
|---|---|---|---|
| M1 | "or Orca's worktree list" is an alternative source, so T9 is not wrong | CONFIRMED blocking. Under B1b neither source exists at adoption: the claim writes no worktree.json (claim.md:93) and the coordinator's own `worktree` step creates both. The plan never names a source that exists (dispatch.json claimed entry, issue-summary.md). | claim.md:93; T9 plan line 168 |
| M2 | "Per-issue lock by creating the row first" may mean a stage-level adoption row | CONFIRMED blocking. T3 line 69 keys rows by (issue, stage, plan hash); no hash exists before the worker writes the plan; FileStore.lock releases at with-exit (record.py:415-419) so it cannot span adoption to start. | plan 69, 168; record.py |
| M3 | One row per key already bounds approvals | PARTIAL medium. Row uniqueness is not start uniqueness; T3/T9 have no test of at most one instruct/start across a crash between row, worker-start and reply. V2 right in substance; "blocking" folded into M2. | plan 73-78, 168 |
| M4 | Init may be assumed from FileStore use | CONFIRMED medium. No O_CREAT; lock_missing on a fresh dir; LockHeld means retry. T3 names neither init nor retry. | record.py:391-405 |
| M5 | V2: source line 1 says "approval label with Status move"; T16 repeats it | PARTIAL medium (not blocking). T4 label rule has no Status condition and line 93 only reports a Status move back, while T16 lists "label with Status move" as an input: doc and code disagree. But the Decision 3 text is not in this checkout, the source's own list of predicates (label/comment after reply, unedited, actor not bot) names no Status check, and T9 has the coordinator mirror Status itself (validation.md:36). Plan must say explicitly: required evidence or reported-only. Residual doubt, see unresolved. | source.md:1; plan 90-93, 168, 263 |
| M6 | V2: argv_edits is GraphQL (POST), so "never other than GET" cannot pass | PARTIAL minor. Existing precedent already allows GraphQL: security invariants assert only that any `--method` present is GET and no mutation (test_security_invariants.py:239-241), and test_github.py:255 pins GraphQL carrying no `--method`. So the criterion is satisfiable; wording should say "no --method other than GET, no mutation, no write endpoint". | tests above |
| M7 | Full-suite-green acceptance catches omissions | PARTIAL minor. Citations hold (PROMPT_SHAPE test_no_text.py:66, _PROMPT_RE security:67, PROMPT test_launch.py:36; "/sc:issue --claim 1" at :81); the acceptance `uv run pytest tests/issue_watch/` would catch them. Count "113 mentions" not verified by the debate. | greps |
| M8 | Dependencies could be read circularly | PARTIAL minor. Depends lines are acyclic (T8 depends on 3,6,7; T9 on 8-run; T10 on 9). Only the wording on which brief the T8 run uses is unclear. | plan 149-170 |
| M9 | - | CONFIRMED minor. assignees are logins (predicates.py:85,109), actor_id int (:96), CommentEdit has author_login only (:137). | predicates.py |
| M10 | Plan itself says origin/master lines | REJECTED. No defect; plan states these lines are on origin/master and rebase is task zero. | plan 20 |
| M11 | - | REJECTED. Plan T18 records each Q35-Q41 with options and the owner's answer; acceptance allows "owner's answer or a default"; G2 route and PR go sit in Q38 and Q40. | plan 290-297, 302 |
| M12 | "Not supervised workers" is still true for the claim session | PARTIAL medium. Line 265 quotes `/sc:issue --claim <n>`, stale after T11; no task checks the document. | tech-ref :261-265 |
| M13 | T12 edits column 4, test pins column 2 default | PARTIAL minor. Test pins the `--pipeline` row (:112-113); T12 edits that row text; the file should be named. | test_issue_command.py |
| M14 | The -k launch_level run would catch it | CONFIRMED medium. Mirror byte-identity test exists (:150); T14 and T15 edit the guard and name neither mirror nor test. | l2_tokens test |
| M15 | Coordinator can re-implement | CONFIRMED medium. publish_pending is called only from `launch` (:1747); subcommands are preflight/worktree/prompt/launch only; package code cannot import an installed skill script; T14 bundles guard, route, binding, helper. | orca_worktree.py |
| M16 | - | CONFIRMED medium. Section 5 Worktree slot allows only the shared worktree or new-child (:304), T9 uses `path:<existing>`; T7 adds a second copy of the brief text with no equality test. | WORKER-CONTRACT.md:304 |
| M17 | - | CONFIRMED minor. argv_comments uses _argv_rest_page (github.py:201-225); T5 names only argv_events/argv_edits. | github.py |

## Convergence
17 points; the cards' own grade equals the ruling on 9 (M1, M2, M4, M9, M12, M14, M15, M16, M17). Convergence 0.53 (below the 0.80 default; quick depth forbids more rounds, so non-convergence is resolved by evidence, documented here).

## Taxonomy gate
L1: M7, M10, M11, M17. L2: M5, M8, M12-M16. L3: M1-M4, M6, M9. All covered.

## DEBATE-FOUND
None.
