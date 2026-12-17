# Design: release-worker approval check and approvers-file-only rule (issue 698)

Grounding: index_state: fresh (codegraph_status, `codegraph_callers` for `release`, `_is_allowed_actor`, `_load_stage_inputs`, `codegraph_impact` for `evaluate`; checked_at 2026-11-28T13:35:56Z, projectPath `/home/coder/workspaces/worktrees/IronClaude/issue-698`). Every `file:line` below was re-read in this run, except `docs/designs/sc-issue-launch-level-hook.md:174` (not read; the doc step rereads it). Nothing was run and no source was edited.

Input: `/home/coder/workspaces/worktrees/IronClaude/issue-698/.dev/brainstorms/20261128-131943-release-approver-protection/merged-requirements.md` (adversarial status partial, see its header) and `.dev/issues/698/analysis/analyze-issue_pipeline.md`. This file is a design, not code. It is written to a file only because the step list needs a plan path.

## 1. Decisions this design assumes (owner answered "Yes to all" in chat on 2026-11-29; recorded on issue 698, comment 7248244633)

1. Release: option (b) plus (d). Check an approval row inside `release()`; call the guard a seatbelt in the docs.
2. Approvers: approvers file only (assignee clause removed).
3. 2a: the pipeline subtracts `approval_excluded_ids`, as the watcher does.
4. 2b: "assigned at the time of approval" is recorded as a later option only.

The owner confirmed all four, so no section is dropped.

## 2. Structure today (verified)

- `release.release(session_id, store=None)` (`src/superclaude/cli/issue_pipeline/release.py:38-66`) checks id shape, store directory, session record, worktree level, then creates `<id>.ok` with `O_EXCL` (`:57-66`). It reads no approval row. Module rule: closed words only (`:9`).
- `release_worker_command` (`cli.py:201-215`) takes `session_id` and `--store` and calls `release.release` once (`:212`).
- Sibling verbs share click decorators: `_DIR` (positional `approvals_dir`, `cli.py:49`), `_ISSUE` (`IntRange(min=1)`, `:50`), `_PLAN_HASH` (`:52-54`, no pattern check). `_run_record` prints `refused:<reason>` and exits 1 (`:36-46`).
- `approval_record.record_show(dir, issue, stage, plan_hash)` (`approval_record.py:374-386`) is a lock-free read. It raises `ApprovalError("bad-issue" | "bad-stage" | "bad-hash")` for bad keys (`:67-70`, `:132-134`), `row-invalid` for a malformed row (`:206-222`), `no-row` when absent. A valid row always has non-empty evidence (`:160-161`) and a state in `recorded | instructed | acked | revoked` (`:45`, `:198`).
- `_is_allowed_actor(login, account_id, assignees, approvers)` (`stage_predicates.py:130-138`) is called only from `_label_channel` (`:180`) and `_comment_channel` (`:208-209`); `evaluate` calls both (`:272-275`) and uses `assignees` again only for `assignee_is_host_login` (`:300`).
- `_load_stage_inputs` (`cli.py:266-276`) returns the raw approvers set; its only caller is `stage_status_command` (`cli.py:450`). The watcher passes `excluded_ids=cfg.approval_excluded_ids` to its approval predicate (`issue_watch/cycle.py:950`, `:1083`; field at `:111`).

Blast radius (graph rows confirmed by Read): `release()` has 8 callers, shown 8 of 8: `release_worker_command` (`cli.py:212`), `tests/hooks/test_launch_level_guard_worker.py:254`, and six tests in `tests/issue_pipeline/test_release.py` (`:25`, `:33`, `:40`, `:46`, `:53`, `:61`). `evaluate` affects 36 symbols in the graph's impact answer: itself, the test functions and helpers in `tests/issue_pipeline/test_stage_predicates.py`, and `cli._stage_status` and `stage_status_command`.

## 3. Release check

### Interface

```
release(session_id: str, store: str | Path | None = None, *,
        approvals_dir: str | Path, issue: int, plan_hash: str) -> str   # "released" | "already-released"
```
The three new arguments are required and keyword-only; there is no unchecked sibling function. The stage is `stage_predicates.STAGE` (`"plan"`, `stage_predicates.py:45`), not a second literal.

### Flow

```
coordinator --> release-worker SID APPROVALS_DIR --issue N --plan-hash H [--store S]
   click: missing / non-integer / non-positive issue  --> usage error, exit 2, nothing written
   release():
     1. existing checks, unchanged order: id shape -> sessions dir -> session record -> worktree level
     2. _require_approval(approvals_dir, issue, plan_hash)
          a. _real_dir(approvals_dir) false (missing, symlink, not a dir, other owner) -> approval-invalid
          b. record_show(...) ApprovalError: no-row -> no-approval
             bad-issue | bad-stage | bad-hash -> bad-approval-key; anything else -> approval-invalid
          c. row["state"] == "revoked" -> approval-revoked
     3. open <id>.ok with O_EXCL  -> "released" | FileExistsError -> "already-released"
   any ReleaseError -> "refused:<word>", exit 1
```
Step 2 runs before step 3, so a revoked row refuses even when `.ok` already exists, and the existing file is kept (nothing deletes it). A repeat call with a live row still returns `already-released`.

### Design choices and why

- Closed words: `no-approval`, `approval-invalid`, `approval-revoked`, `bad-approval-key`. One mapping table sits in `release.py`, so direct importers get the same words as the CLI. The empty-evidence refusal is not built: a row without evidence is already `row-invalid` (`approval_record.py:160-161`).
- The approvals directory is checked with the existing `_real_dir` (`release.py:34-35`), which also requires the caller to own it. `init_dir` creates it 0700 for the coordinator (`approval_record.py:81-98`), so a correct setup passes; a directory owned by someone else is refused.
- No lock. Authorization is sampled when the row is read; a revoke that overlaps the release can lose; a revoke after release does not retract it. This is written in the `release()` docstring and in the docs. If the owner wants a lock, the smallest route is one public alias of `approval_record._Guard` (`:108-123`); it is not designed here.
- Two different words for "the key you passed is malformed" versus "the row is malformed" keep a typo distinct from a corrupt file.

### CLI verb

`release-worker SESSION_ID APPROVALS_DIR --issue N --plan-hash H [--store S]`. It reuses `_DIR`, `_ISSUE` and `_PLAN_HASH`, the same convention as `adopt-create` and `record-*`. The guard text match (`launch-level-guard.sh:455`, pattern `*release-worker*`) still matches the new form; the guard files are not touched.

## 4. Approver rule

- New policy: `_is_allowed_actor(account_id: int | None, approvers: Collection[int]) -> bool` returns `account_id is not None and account_id in approvers`. Both `login` and `assignees` parameters are removed.
- `_label_channel(reply, events, approval_label, approvers, host_login)` passes `latest.actor_id` (`:180`); `_comment_channel(reply, comments, edits, approvers, host_login)` passes `comment.author_id` (`:208-209`). Both are module-private, so no outside caller changes.
- `evaluate` keeps its signature, including `assignees`, because `assignee_is_host_login` still reads it (`:300`, reported at `cli.py:371`). The `stage-status` JSON keys do not change. Keeping the signature means the tests that call `evaluate` break only where a fixture approved through the assignee.
- Failure words stay `actor-not-allowed` and `author-not-allowed`; no new reason is added.

## 5. Approver parity with the watcher (decision 2a)

`_load_stage_inputs` returns `cycle.validate_approvers(config.approvers_file) - config.approval_excluded_ids`. The subtraction equals the watcher's rule, which refuses an approval whose actor is excluded (`issue_watch/predicates.py:233`, `:259`). If it empties the set, no one approves and `stage-status` reports `actor-not-allowed`: fail closed. `validate_approvers` itself already refuses an empty file (`cycle.py:323-330`, per its docstring "hold at least one id"), so an empty set can only come from exclusions. The watcher's existing `approver_is_launch_account` warning (`docs/designs/issue-watcher.md:979`) is unchanged.

## 6. Documentation

- `docs/designs/issue-pipeline-fu1.md` section 4 (`:30-32`): add "Release protection" and "Approver rule" subsections, the lines `RELEASE-SEATBELT: the launch-level guard is a text match, not a control` and `APPROVER-RULE: approvers file only`, the stops and does-not-stop lists (merged-requirements section 5), the sampling contract, and the migration steps. The claim is the narrow one: the change closes the assignee shortcut and makes the `release-worker` command require a live approval row; direct creation of the `.ok` file by a same-user worker stays a seatbelt-level limit.
- `docs/designs/issue-pipeline-guard-g2.md`: one paragraph that the guard is a seatbelt and `release-worker` now needs a recorded approval row.
- `docs/user-guide/cli-groups.md:84`: add the new positional and the two options to the `release-worker` entry, and the four refusal words.
- `docs/designs/sc-issue-launch-level-hook.md:174` and `docs/designs/issue-pipeline-guard-g2-no-to.md:57`: reread; edit only where the old one-argument form appears. The second only says the guard design changes nothing in `release-worker`; it likely needs no edit.
- `.dev/issues/698/decision-record.md`: options a, b, c, d, the approver choice, and the 2b follow-up (needs `EVENTS_JQ` widened, `issue_watch/github.py:57-60`).

## 7. Tests (four groups, all offline)

1. `tests/issue_pipeline/test_release.py`: matrix over no row, `recorded`, `instructed`, `acked`, `revoked`, revoked with `.ok` present (refused, file kept), approvals dir missing / symlink, bad hash, bad issue. Every refusal asserts no new `.ok` and no row change. The six existing callers get a shared helper that builds a real row (`approval_record.init_dir`, `adopt_create`, `record_create`). CLI cases: only `SID --store` exits 2; a missing row prints exactly `refused:no-approval` and exits 1. `test_the_cli_verb_prints_closed_words_only` (`:80-89`) is rewritten with the new arguments. Removing step 2 of the flow must fail the no-row case.
2. `tests/issue_pipeline/test_stage_predicates.py`: unlisted assignee refused on both channels; listed approver passes; later-assigned commenter refused while the same fixture with the id in `approvers` is approved; an id in both the approvers set and the excluded set approves nowhere (this case belongs to the `_load_stage_inputs` path, so it is a `stage-status` test in `tests/issue_pipeline/test_stage_status.py`). Fixture audit (an implementation step, which fixtures approve via the assignee is not yet traced): `:108-109`, `:203-204`, `:298`, `:353-354`, `:461-473`, `:517-518`.
3. `tests/hooks/test_launch_level_guard_worker.py`: the chain at `:248-256` gets an approvals fixture; add a no-row step that shows release refuses and `sc:implement` stays blocked. The text-match cases at `:270-287` stay as the seatbelt's own pin.
4. `tests/issue_pipeline/test_release_docs.py` (new): reads fu1 and asserts the two marker lines and the words "same login".

## 8. Does not stop (carried into the docs)

A same-user worker that builds the `.ok` path at run time, forges an adoption plus approval row by a split name, posts the approval as the one shared login, or edits the approvers file; supplied issue and hash are neither bound to the session nor recomputed (`release.py:38-66`); a row proves the coordinator wrote it, not that a person approved; the store-owner check identifies an OS user, not coordinator versus worker. Option (c) (store, approvals dir and approvers file owned by a different OS user than the worker) is owner-run work outside this repo.

## 9. Migration, risk, rollback

Before deploy on the live host: run `stage-status` on each open plan-only issue; confirm the owner's numeric id is in the approvers file and not in `approval_excluded_ids` (UNVERIFIED until run); inspect and revoke rows written under the old rule for unreleased workers. Update every `release-worker` call to the new form (loud failure, nothing released). Risks: approvals that relied on assignment stall at `awaiting-approval` (fail closed); false confidence (docs markers). Rollback is a revert; the two changes (release check; approver rule) revert separately; no row, session record, approvers file or guard script is rewritten.

## 10. Deviations from merged-requirements.md

| Merged text | This design | Reason |
|---|---|---|
| FR-6: `--approvals-dir` option and click validation of a 64-hex plan hash | Positional `APPROVALS_DIR` via `_DIR`; hash shape checked once in `release()` through `record_show`, mapped to `bad-approval-key` | Matches `adopt-create` and `record-*`; one check covers direct importers too (a click check would not) |
| FR-5: symlink or not-a-directory | `_real_dir`, which also requires caller ownership | Existing helper, same module |
| FR-13: sentence in `issue-watcher.md` near `:142` | No edit | `docs/designs/issue-watcher.md:962` already says only a person in the approvers file counts |
| FR-8: remove `assignees` only | Remove `login` as well | It would be unused |

## 11. Owner questions still open

None. Decisions 1, 2, 2a and 2b of the merged requirements were answered "Yes to all" by the owner in chat on 2026-11-29 (recorded on issue 698, https://github.com/IronbellyOrg/IronClaude/issues/698#issuecomment-7248244633). The one open check is operational: whether the owner's numeric account id is in the approvers file on the live host (UNVERIFIED until run there).
