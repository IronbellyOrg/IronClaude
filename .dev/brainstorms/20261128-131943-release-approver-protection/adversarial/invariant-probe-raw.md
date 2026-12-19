# Invariant probe, round 2.5 (issue 698)

Method: read the live source and the debate files. The Bash tool was blocked by the launch guard, so all checks used Read and Grep. All six categories have at least one finding.

ID: INV-001
CATEGORY: count_divergence
ASSUMPTION: "Only the numeric id in the approvers file counts" gives the same approver set on the watcher and on the pipeline.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: The watcher passes `excluded_ids=cfg.approval_excluded_ids` to its approval predicate (`issue_watch/cycle.py:950`, `:1083`). The pipeline loads the raw file only (`issue_pipeline/cli.py:266-276`), and `evaluate` has no excluded-ids input (`stage_predicates.py:247-258`). An id the owner excluded on purpose (the launch account, `first_run.py:242-245`) still approves in `stage-status` and so can still feed a row. Once the assignee clause is gone, this is the only guard against the shared account, and it is skipped.

ID: INV-002
CATEGORY: interaction_effects
ASSUMPTION: A row in the store means an approver approved under the new rule.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `record_create` checks only the pattern of channel, id and actor and that an adoption row exists (`approval_record.py:313-371`). `record-create` accepts any `--actor` and the channel `reply` (`cli.py:135-159`, `approval_record.py:43`). Nothing re-checks the approvers. Rows written under the old assignee rule stay `recorded` and pass the new release check. The consensus has no migration step; only V3 mentioned one (diff-analysis C-012). Release therefore proves "the coordinator wrote a row" (A-002), not "an approver approved".

ID: INV-003
CATEGORY: collection_boundaries
ASSUMPTION: Every refusal from the row check surfaces as a closed `refused:<word>`.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `record_show` raises `ApprovalError` for `bad-hash` (not 64 lowercase hex), `bad-issue` (zero, negative or bool), `bad-stage`, `row-invalid` and `no-row` (`approval_record.py:61-70`, `:132-134`, `:206-222`, `:374-386`). `release_worker_command` catches only `ReleaseError` (`cli.py:209-215`). The new `--plan-hash` would have no click check (the sibling option at `cli.py:52-54` has none). A plan hash with capitals or the wrong length would escape as a traceback. Direct callers of `release()` see an unexpected exception type. The consensus names only no-row, invalid row and revoked. Missing required options give click usage exit 2, not the refusal exit 1 (`cli.py:30`), so tests must tell them apart.

ID: INV-004
CATEGORY: collection_boundaries
ASSUMPTION: The approvals directory handed to `release()` is a trusted directory.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The read path checks only `lstat` of the row file (`approval_record.py:210-215`). The symlink and not-a-directory test lives in `_locked` (`:101-105`), which `record_show` never calls. `release._real_dir` (`release.py:34-35`) guards only the sessions directory. A symlinked approvals directory, or a row owned by another user, is accepted. A directory with zero rows fails closed as `no-row`.

ID: INV-005
CATEGORY: state_variables
ASSUMPTION: The supplied (issue, plan hash) pair is the current one for the session being released.
STATUS: UNADDRESSED (documented limit only)
SEVERITY: MEDIUM
EVIDENCE: `release(session_id, ...)` takes the session id and the key independently (`release.py:38-66`). It never recomputes the hash from the plan files, so an `acked` row for an old hash passes after `stage-status` reports `plan-changed` (`stage_predicates.py:279-287`). Any issue's row can release any session. `debate-r2-v3.md:38-39` accepts this as a limit and no code gate follows (V2's FR-4a was dropped).

ID: INV-006
CATEGORY: guard_conditions
ASSUMPTION: The check runs before the `already-released` return, and revoke/reopen behave as stated.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Today `FileExistsError` returns `already-released` at `release.py:63-64`; the consensus puts the check ahead of it. `record_mark` allows `revoked` from any live state (`approval_record.py:408-410`). A reopen needs genuinely new evidence (`:362-368`). The unlocked check-then-create race is recorded as "authorization is sampled when the row is read".

ID: INV-007
CATEGORY: collection_boundaries
ASSUMPTION: An empty or zero-id approvers set cannot approve anyone.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `validate_approvers` refuses an empty or id-less file (`cycle.py:384-385`), so `stage-status` never sees an empty set. A direct `evaluate(approvers=frozenset())` fails closed to `actor-not-allowed` once the assignee clause is removed. Existing tests that approve through the assignee will fail and need new fixtures: `test_stage_predicates.py:108-109`, `:203-204`, `:298`, `:353-354`, `:461-473`, `:517-518`.

ID: INV-008
CATEGORY: interaction_effects
ASSUMPTION: Dropping the assignee clause breaks no other reader.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `_is_allowed_actor` is called only at `stage_predicates.py:180` and `:208`. `evaluate` is called only at `cli.py:344` and in tests. `assignee_is_host_login` is read at `cli.py:371` and `test_stage_status.py:48`. The watcher's approval path already uses approvers only; its only assignee use is `is_intended_owner` (`issue_watch/predicates.py:172-178`, `cycle.py:1001`, `:1071`). The `assignees` parameters of `_label_channel` and `_comment_channel` become unused apart from the diagnostic flag.

ID: INV-009
CATEGORY: interaction_effects
ASSUMPTION: The `release()` signature change reaches all callers.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Callers of `release.release` are `tests/issue_pipeline/test_release.py:27-76` and `tests/hooks/test_launch_level_guard_worker.py:254`. The CLI is exercised at `test_release.py:83`, `:87`. No skill, command or runbook runs `release-worker` outside docs and tests (repo-wide Grep). `docs/designs/issue-pipeline-fu1.md` never names the verb, so its edit must add the full command with the new options. The two guard copies are identical and unchanged (`launch-level-guard.sh:455`, plugins copy `:455`).

ID: INV-010
CATEGORY: sufficiency_challenge
ASSUMPTION: Claim 4, "this change alone makes the two reported problems no longer exploitable by a worker that is NOT running arbitrary code as the coordinator's OS user and NOT sharing the approver's GitHub account".
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Gates enumerated: (1) the row check in `release()`; (2) the approvers-only rule; (3) the guard text match; (4) the coordinator writing rows. Falsifying conditions:
(a) The guard reads only the existence of `sessions/<id>.ok` (`release.py:4-7`). Problem 1 is "build the call another way" (`issue-summary.md:11`). A worker that creates the `.ok` file by any command line 455 does not match bypasses the new check entirely. The guard comment says "Best effort, not a control" and "Not matched: names built from strings" (`launch-level-guard.sh:451-454`). The store must be owned by the caller's uid (`release.py:34-35`), so the worker's OS user can write it. The claim excludes this case by wording, yet a Bash-capable agent on the same OS user is the actual worker (A-001, `diff-analysis.md:57`), so the exclusion covers the deployed setup and the claim is nearly vacuous.
(b) The second exclusion is the documented single-account setup. Putting the launch account in the approvers file only warns (`first_run.py:242-245`), and INV-001 shows the exclusion list is ignored by the pipeline.
(c) Rows are coordinator assertions (INV-002).
Problem 2 (an old comment valid after its author is assigned) is closed by removing the assignee clause (`stage_predicates.py:136-138`). Problem 1 is closed only for the `release-worker` route. Recommend rewording claim 4 to "closes the assignee shortcut and makes the release-worker command require a live approval row; direct creation of the `.ok` file stays a seatbelt-level limit".
