persona: analyzer
model_class: sonnet
model: claude-gw-tier1b

**Verdict: PASS**

I found no blocking defect. The plan fixes all five earlier blockers in text, and each fix holds against the code I read. The remaining defects are Medium or Note.

## Verification of the first review's blocking findings

**F-01, closed role-read kind table: fixed.**
- `classify` can return `timeout`, `transient`, `scope_missing` and `failed` (`src/superclaude/cli/issue_watch/github.py:489-507`). `_failed` copies the kind into `Read.kind` (`github.py:158-159`). `_NO_CALL` has kind `budget_exhausted` (`github.py:166`).
- The `_ROLE_KINDS` table in Task 5 (`plan:105`) covers every one of these, and applies to the finished `Read`. So it also covers the `incomplete` and `non_json` results that never pass through `on_fail`, and `_NO_CALL`.
- `plan:115` has the test over every `classify` kind, plus `incomplete` and `_NO_CALL`. The test also requires `audit.line` to accept the kind.
- The `on_fail` mapper reads the status from stderr. A plain 403 or a 404 is not caught by `auth_stderr`, `scope_stderr` or the rate rules (`github.py:407-413`, `497-508`), so the mapper is the only place that can turn it into `cannot_list`.

**F-02, header path for the wait: fixed.**
- `_g1_header` returns None unless `--include` is in argv (`github.py:76-81`). Today only `argv_user` has `--include`, and without `--jq` (`github.py:284-286`). `_rest_read` never passes `include_headers` (`github.py:184-186`).
- Task 4 adds both pieces (`plan:88-89`). `_failed` already calls `retry_after(reply.result)` (`github.py:158-159`), so `Retry-After` reaches `Read.retry_after_s`.
- Task 5 reads `wait_s` from `retry_after_s` when it is 1 to 3600, and otherwise uses 3600 (`plan:106`). The 120 s and no-header-block cases are tested (`plan:114`).
- Gate U-10 is genuinely open, because no existing argv combines `--include` with `--jq`. A wrong layout gives `non_json` (`github.py:446-451`). That means every role read fails closed, not that anyone gains approval. Activation is gated on a `readable` report (Task 15), so this is acceptable.

**FR-024 keys: fixed.**
- Tasks 7 and 8 use `approver_role_state`, `approver_evidence_read_at`, `role_read_kind`, `launch_account` and `approver_evidence: verb_snapshot` (`plan:147`, `plan:165`). These match `source.md:447`.
- The `cannot_list` versus `failed` rename is stated (`plan:152`, `plan:170`).
- I did not re-read `merged-requirements.md:405-412` itself. I checked the keys against part 3 of `source.md`.

**Invalid-id parity rows: fixed.**
- Task 6 makes `implement_mover` judge the actor through `verdict`. This removes `newest.actor_id > 0`, which raises `TypeError` on `None` (`predicates.py:403`).
- Task 14 feeds `True`, 0, -5 and `None` as typed inputs (`plan:274`).
- For `claim_status`, `_pos_int` rejects `bool`, 0 and negatives (`github.py:657-661`). `_event` rejects a `None` actor id on a labeled event (`github.py:850-855`). So the expectation of `ClaimRefused` at parse is correct.

**Status roster warning: fixed.**
- Task 10's pending-then-last-cycle rule works, because warnings are appended to `self.lines` before the cycle line (`cycle.py:665-676`).
- A cycle with no such warning clears it, and the exit code is untouched. `_last_skip_reasons` (`cycle.py:1841-1861`) is the right model.

## New findings

**N-01. Medium. Verbs cannot deny the launch account by role when `owner_account_id` is unset.**
- The plan passes `launch_ids` only from `owner_account_id`. It prints `launch_account: unknown` and gives an empty `launch_ids` in that case (`plan:146`, `plan:166`, `plan:156`).
- Both verbs already hold the real account id. `_stage_status` reads `gh.user` (`src/superclaude/cli/issue_pipeline/cli.py:574`), and `claim_status` does at `claim_status.py:119`.
- The watcher uses `self.account_id` (`cycle.py:826`, and Task 9 `plan:180`). So with the key `on` and `owner_account_id` unset, the watcher denies the launch account through its role and the verbs accept it. That breaks the Goal's "one membership function" and owner decision 1 ("launch account: no").
- Task 14's parity table always sets `owner_account_id` 1 (`plan:273`), so no check catches it.
- The `owner_account_id_unset` warning in Task 11 (`plan:224`) and the activation gate soften this. I did not grade it Safety because the spec chose the "unknown" word (`source.md:286`, FR-005). Escalate it if the orchestrator reads FR-005 as requiring denial.
- Fix: in Tasks 7 and 8, add the account id from the `gh.user` read to `launch_ids`, and add a parity row with `owner_account_id` unset.

**N-02. Medium. Task 12 names no timeout source for the first-run roster read.**
- `plan:242` says `cycle.roster_report(config, static_ids, runner, <timeout>, ...)` and gives no value for `<timeout>`.
- `first_run.py` holds a `runner` (`first_run.py:187`) but no gh timeout callable. The grep shows none, and the lines I grepped (6, 20, 41, 187, 230-254) held no timeout.
- Task 11 builds the 60 s bound inside `roster_report`. Its signature has no clock parameter (`plan:221`), yet the text says the clock is "injectable for tests" (`plan:223`).
- Fix: in Task 12, name the callable (for example `lambda: 60.0`), and in Task 11 give `roster_report` a `clock` keyword or drop the injectable claim.

**N-03. Medium. Task 9's demotion check cannot pass as written for the retry re-check.**
- `plan:187` expects the retry re-check of an entry approved by 22 to give `retry_not_attempted`. It does not say `launch.AUTO_RETRY_ALLOWED` must be monkeypatched.
- The retry path returns at once while the flag is False (`cycle.py:1481-1482`, `launch.py:107-108`). Only `plan:189` names the monkeypatch.
- Fix: in Task 9, add the monkeypatch to `plan:187`.

**N-04. Medium. Task 7 reuses `now` in `_stage_status`, which already holds the plan hash.**
- The plan adds a `now: Callable[[], datetime] | None` parameter to `_stage_status` (`plan:146`). The function already assigns `now` to a plan-hash string (`cli.py:587`, `592`, `598`). The plan renamed `snapshot` to `approver_snap` for the same kind of clash but missed this one.
- Building the snapshot before line 587 still works. The reassignment then changes the type, and a later use of the parameter would break.
- Fix: in Task 7, name the parameter `clock_now`, or rename the local plan-hash variable.

**N-05. Note. The ordering inside `bounded_timeout_for` is not fixed.**
- `_tf_shared` counts a shared call whenever its own timeout is not None (`cycle.py:637-642`).
- If `bounded_timeout_for` calls `timeout_for()` before it checks the elapsed total, a call that never starts is still counted in `gh_calls`.
- Fix: in Task 5, say "check elapsed first, then call `timeout_for()`".

**N-06. Note. The `jq` projection must wrap its output in an array.**
- `_list(reply.payload)` needs a list. The existing filters wrap their output as `[.[] | {...}]` (`github.py:59-62`). `plan:88` says only "maps each row".
- Fix: in Task 4, add "wrapped in `[...]` like `EVENTS_JQ`".

**N-07. Note. The `excluded_ids=` grep in Task 6 will have hits.**
- The check at `plan:136` will match `ApproverPolicy(excluded_ids=...)` and `ClaimInputs(excluded_ids=...)`. Its wording ("no keyword passed to either function") tolerates them, but a literal grep reader may fail it.
- Fix: in Task 6, narrow the grep to the `approval_of` and `implement_mover_check` call sites.

I checked the two cases in the card's M2 and M3 and found no defect.
- First-launch `_revalidate`: `_Transient` is already raised there by `_rv`. The unreachable-branch argument holds, because `_approve` uses the same snapshot.
- Error replies without a header block: `_g1_header` returns None, `wait_s` falls to 3600, and `plan:114` tests it.

**What I checked.** I read every plan task and `source.md` part 3. I grep-verified the `classify` sign tables, `CallBudget`, `_tf_shared`, the `_rest_read` and `_call` signatures, the `_split_include` layout, `approval_of`, the `_replay` and retry catch points, `status_report`'s pattern, the pipeline `cli.py` structure, the callers of `approval_of`, `implement_mover_check` and `validate_approvers`, the module-boundary rules, `first_run.py`, and `audit.py` and `test_audit.py` pinned counts. I did not run anything. I did not read `merged-requirements.md`, the docs targets of Task 15, or `generate.py` and `dispatch.py`.

reviewer_model_self_report: claude-gw-tier1b
