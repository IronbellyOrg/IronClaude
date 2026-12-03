---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-approverRoles-20261203-144324
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Issue 753: the issue watcher always accepts maintainers and admins as approvers

Source: ./source.md
Goal: A person who holds maintain or admin on the repository can approve for the issue watcher with no hand edit, a demoted person stops approving within one watcher cycle, a failed or incomplete GitHub read means no approval through roles, `approval_excluded_ids` overrides every other source, and the watcher approval check, the Implement re-arm mover check, the `stage-status` plan-approval route and `claim-status` all decide through one membership function.

## Constraints

- The owner decisions in part 1 of the source are binding over everything in parts 2 and 3. Launch account: no (denied through its role by default; hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes. No follow-up issue is filed for the accepted gap of that answer 5.
- Part 3 of the source (revision 1) records why the first plan failed its review and wins over parts 1 and 2 where they differ, except for the owner decisions. This plan implements each of its five blocking fixes: the closed role-read kind table (Task 5), the header path for the wait (Tasks 4 and 5), the FR-024 verb keys (Tasks 7 and 8), the invalid-id parity rows (Tasks 6 and 14) and the roster warning on `status` (Task 10).
- No task makes a live GitHub call with a real token. The one read-only collaborator listing was run on 2026-12-03 with the owner's go (`.dev/issues/753/owner-decisions.md`, "Second answers"). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so both reads stay); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6) and gate U-10, whether `gh api --include` combined with `--jq` prints the header block before the filtered body. Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, `status` gains one key, and verb outputs gain additive keys. No new file, cache or state key holds role data (NFR-006); the existing first-run report and the audit log may carry the lines `roster_report` returns and closed words, and nothing else is stored.
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.

## Phase 1: Membership core, configuration and audit schema (additive; nothing consumes them yet)

## Task 1: Add the approver membership types and `verdict` to predicates.py

Edit `src/superclaude/cli/issue_watch/predicates.py` (pure module, standard library imports only) next to `ApprovalResult` (about line 182), and add tests to `tests/issue_watch/test_predicates.py`. Source sections: 4.1, 5, owner decisions 1 and 4; AC-003.2, AC-004.1, T-VERDICT.

Add frozen dataclasses and constants:
- `ApproverPolicy(repo: str, static_ids: frozenset[int], excluded_ids: frozenset[int], launch_ids: frozenset[int], role_rule: str = "off", launch_by_role: bool = False)`.
- `ApproverSnapshot(policy: ApproverPolicy, host: str = "github.com", role_ids: frozenset[int] | None = None, role_state: str = "off", role_read_kind: str | None = None, wait_s: int | None = None, read_at: datetime | None = None)` with a static method `static(ids, excluded=frozenset(), launch=frozenset())` that returns a roles-off snapshot (`repo` empty string). This is the one constructor every roles-off test and path uses.
- `Verdict(allowed: bool, reason: str, source: str)`.
- Closed sets `VERDICT_REASONS`, `VERDICT_SOURCES`, `ROLE_STATES`, `ROLE_READ_KINDS`, `ROLE_RULES` holding the words in the Constraints.
- `verdict(snapshot, actor_id: object) -> Verdict`. First match wins. First: an actor id that is not `type(x) is int` with `x > 0` (a `bool` is not an int here, as in the existing test at `predicates.py:278`) gives `invalid_actor`, source `none`. Second: an id in `policy.excluded_ids` gives `excluded`. Third: an id in `policy.static_ids` gives `allowed`, source `static`. Fourth, unless `policy.launch_by_role` is true: an id in `policy.launch_ids` gives `launch_account`. Fifth, only when `policy.role_rule == "on"`: `role_state` other than `ok` gives `roles_unreadable`. Sixth, only when the rule is `on`: an id in `role_ids` gives `allowed`, source `role`. Last: `not_member`. Excluded wins under both rule values.

Acceptance criteria:
- A table test in `tests/issue_watch/test_predicates.py` covers every rule and these combinations: excluded and static gives `excluded`; excluded and role gives `excluded`; launch account and static gives `allowed` with source `static`; launch account and role gives `launch_account`; launch account with `launch_by_role` true and a role gives `allowed`; role rule `off` and a role-only actor gives `not_member`; role state `unreadable` and `rate_limited` give `roles_unreadable` for a non-static actor and `allowed` for a static one.
- `True`, `False`, `0`, `-5`, `None`, `"7"` and `7.0` as actor id give `invalid_actor` in every snapshot.
- `ApproverSnapshot.static({1})` has `role_state == "off"`, `role_ids is None` and `policy.role_rule == "off"`.
- `uv run pytest tests/issue_watch/test_module_boundaries.py -q` passes with no edit to that file.

## Task 2: Add the `approver_roles` and `approval_launch_account_allowed` config keys, the empty-file validator mode and `approver_policy`

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/cycle.py` and `tests/issue_watch/test_cycle.py`. Source sections: 4.3, 5 (config), FR-020, FR-022, owner decisions 1, 4 and 6; T-CFG.

- Add `"approver_roles"` and `"approval_launch_account_allowed"` to `_TOP_KEYS` (about lines 59-72).
- Add to the frozen `Config` dataclass (about lines 99-114), with defaults so existing constructors keep working: `approver_roles: bool = False` and `approval_launch_account_allowed: bool = False`. In `load_config` (about lines 262-308) parse `approver_roles` as the string `"off"` or `"on"` only (absent means off) and `approval_launch_account_allowed` as a JSON boolean only; anything else raises the existing `config_invalid` through `_invalid(...)`.
- Change `validate_approvers(path, *, allow_empty: bool = False)` (about lines 323-385): `allow_empty` lifts only the refusal for a file that holds no id (about lines 384-385); the symlink, regular-file, owner, mode, size and line-format refusals stay. A file with only comment and blank lines is valid with `allow_empty`.
- Change `approvers_summary(path, *, allow_empty: bool = False)` (about line 389) to pass the flag through, and `validate_setup(config)` (about line 396) to pass `allow_empty=config.approver_roles`.
- Add `approver_policy(config, static_ids, *, launch_ids) -> predicates.ApproverPolicy` returning a policy with `repo=config.repo`, `excluded_ids=config.approval_excluded_ids`, `role_rule="on"` when `config.approver_roles` else `"off"`, and `launch_by_role=config.approval_launch_account_allowed`. This is the single seam that issue 900 will later change.

Acceptance criteria:
- A config with `approver_roles: "yes"`, `"ON"`, `true` or `1` is `config_invalid`; absent gives `Config.approver_roles is False`; `"on"` gives True. `approval_launch_account_allowed: "true"` is `config_invalid`; `true` is accepted.
- A config with an unknown top-level key is still `config_invalid` (the closed key set test keeps passing).
- `validate_approvers` on an empty file raises `approvers_invalid` by default and returns an empty `frozenset` with `allow_empty=True`; a file holding `12x` raises `approvers_invalid` in both modes; a symlinked or group-writable file is refused in both modes.
- `validate_setup` on a config with `approver_roles: "on"` and a comment-only approvers file returns an empty frozenset; with the key absent it raises `approvers_invalid`.
- `approver_policy` returns the fields above for a sample config, covered by a test in `tests/issue_watch/test_cycle.py`. Existing tests of `validate_approvers` (37 callers, mostly in `test_cycle.py`) pass unchanged.

## Task 3: Extend the audit schema with the approver detail keys and the `approver_roles_unreadable` warning

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/audit.py` and `tests/issue_watch/test_audit.py`. Source sections: 5 (audit changes), FR-015, DD-11; T-AUDIT.

- Add `"approver_roles_unreadable": ("warning", 0)` to `REASON_TABLE` beside the other warning reasons (about lines 119-123). It is the only new reason.
- In `_KEYS` (about lines 331-344) add `approver_source`, `approver_detail`, `role_read_kind` to the optional keys of `decision`, and `role_read_kind`, `wait_s` to the optional keys of `warning`. In `_TYPES` (about lines 347-366) add the three string keys as non-null `str` and `wait_s` as non-null `int`.
- Check the closed values with the module's own pattern, the `_RULES` table and `_check_value` (about lines 398-427), not with new branches in `line()` (about lines 430-455): `approver_source` (`role`, `static`, `none`), `approver_detail` (`allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`) and `role_read_kind` (the eight kind words in the Constraints). `audit.py` imports nothing, so it holds its own copies of these sets.
- Extend `decision_line` (about lines 491-520) with optional keyword parameters `approver_source`, `approver_detail`, `role_read_kind`, and `warning_line` (about lines 523-547) with `role_read_kind` and `wait_s`, passed through `_optional(...)` so absent values are omitted.

Acceptance criteria:
- `audit.line("warning", ...)` with reason `approver_roles_unreadable`, `role_read_kind="rate_limited"` and `wait_s=120` is accepted; an unknown `role_read_kind`, a non-int `wait_s` or an unknown `approver_detail` raises `ValueError`.
- A decision line without the new keys is built exactly as today. The tests that pin the reason count (76) and the ordered reason list (`test_audit.py:250-256`) and `EXPECTED_TABLE` (`test_audit.py:286-290`) are updated for the one new reason; every other existing audit test passes unchanged.
- A test in `tests/issue_watch/test_audit.py` asserts the audit closed sets equal `predicates.VERDICT_REASONS`, `VERDICT_SOURCES` and `ROLE_READ_KINDS` from Task 1, so the two copies cannot drift.

## Phase 2: The role read (additive in github.py)

## Task 4: Add `argv_role_holders` with the header option and the three additive `_rest_read` parameters

Edit `src/superclaude/cli/issue_watch/github.py`, `tests/issue_watch/test_github.py`, `tests/issue_watch/test_security_invariants.py` and `tests/issue_watch/test_no_text.py`. Source sections: 4.2, DD-6, DD-7, FR-001, FR-002, NFR-001, part 3 (F-02); T-ARGV.

- Add `ROLE_PERMISSIONS = ("maintain", "admin")` and `argv_role_holders(repo: str, permission: str, page: int) -> list[str]` built like `_argv_rest_page` (about lines 310-326): `gh api --method GET repos/<repo>/collaborators -F permission=<p> -F affiliation=all -F per_page=100 -F page=<n> --include --jq <projection>`. `--include` sits directly before `--jq`, so `--jq` and its filter stay the last two arguments. The projection maps each row to `id`, `type`, `role_name` and `permissions.admin` and `permissions.maintain` (an absent optional boolean stays `null`, so absent and `false` stay different); it maps fields and never filters rows, because `_rest_read` treats a page shorter than `PAGE_SIZE` as the last page (about line 763). `repo` goes through `_repo_arg`; a `permission` outside `ROLE_PERMISSIONS` or a bad `page` raises `ValueError`.
- Change `_rest_read` (about lines 729-765) to accept `budget: CallBudget | None`, a keyword `on_fail: Callable[[Reply], Read] | None = None` and a keyword `include_headers: bool = False` that it passes to `_call` (which already forwards it to `classify`, about lines 694-714). With `budget=None` no per-issue call is spent; with `on_fail` set it replaces `_failed(reply, unreadable)` for a non-`ok` reply; with `include_headers` the header block is split from the body and `_failed` keeps recovering `Retry-After` from the reply through `retry_after(...)` (about lines 533-535). Every existing caller passes none of the three and behaves exactly as before.

Acceptance criteria:
- `argv_role_holders("IronbellyOrg/IronClaude", "maintain", 1)` carries `--method GET`, the configured repo, `--include` immediately before `--jq`, and no free-text field in its projection; `argv_role_holders("bad repo", "admin", 1)` and `argv_role_holders(repo, "write", 1)` raise `ValueError`.
- The argv scan in `tests/issue_watch/test_security_invariants.py` (the list of builders near line 763, and the path pattern `_REST_PATH` at about lines 90-92 that today accepts only issue paths) is extended with the path form `repos/<repo>/collaborators` and the `--include` option, includes the new builder and accepts it as an allowed REST read while still rejecting a bad repo or a write verb; `tests/issue_watch/test_no_text.py` accepts its projection as a no-text read.
- `src/superclaude/cli/issue_pipeline/reads.py` also calls `_rest_read` (for the stage evidence reads); it is not edited and `tests/issue_pipeline/test_reads.py` passes unchanged.
- Every existing `_rest_read` test in `tests/issue_watch/test_github.py` passes unchanged. New tests show that `_rest_read(..., budget=None, ...)` leaves a `CallBudget`'s `calls` at 0, that `on_fail` receives the failing `Reply`, and that with `include_headers=True` a scripted reply in the `--include` layout (status line, headers, blank line, JSON body) parses to the same items as the bare body and a failing reply of that layout yields `retry_after_s` from its `Retry-After` header.

## Task 5: Add `repo_role_holders`, the closed kind table, `approver_snapshot` and the bounded timeout helper

Depends on: Task 1, Task 4

Edit `src/superclaude/cli/issue_watch/github.py` and `tests/issue_watch/conftest.py`; add fixtures under `tests/issue_watch/fixtures/_assumed_shape/` (JSON, loaded through the fixture loader near lines 342-369 of `conftest.py`, where `FIXTURE_DIR` is `_assumed_shape`); add tests to `tests/issue_watch/test_github.py`. Source sections: 4.2, 3.3, FR-001, FR-002, FR-018, NFR-001, DD-2, DD-7, part 3 (F-01, F-02, R2-04); T-ROLE, T-FAIL, T-COST.

- `repo_role_holders(runner, timeout_for, *, repo: str) -> Read` runs two paged reads through `_rest_read` (permission `maintain`, then `admin`) with `budget=None` (shared calls; never `CallBudget.spend`), `include_headers=True` and an `on_fail` mapper, and returns the union of qualifying ids as a `frozenset[int]`. A row qualifies only when its `id` is a positive non-Boolean int, `type` is `User` and `role_name` is exactly `maintain` or `admin`. A row with no `role_name`, a non-string or empty `role_name`, a Boolean or null `id`, or a present `permissions.admin` or `permissions.maintain` that disagrees with `role_name` (present and false for the matching role) makes the whole read unreadable (raise the module's `_Malformed` from the row parser so `_rest_read` returns kind `non_json`). An absent optional boolean is no information. A repeated id inside one read is unreadable (`incomplete`, existing behaviour). A row present in both reads is one id in the union. A read that fails stops at once, so a failed read makes at most `PAGE_CAP` calls and a complete one at most `2 x PAGE_CAP`.
- The `on_fail` mapper reads the HTTP status of a failed reply from its stderr (use the existing sign tables beside `GH_ERROR_SIGNS`, about lines 406-410; locate by name): a plain HTTP 403 without rate-limit text, or HTTP 404, gives `Read(None, "cannot_list", "cannot_list", ...)`; every other failed reply is `_failed(reply, ...)` with the reply kind. A redirect and a 304 without a body are not `ok` JSON, so they fall to `non_json` or `failed`.
- One table `_ROLE_KINDS` beside `_SHARED_REASONS` (about line 626) maps every kind the read can return onto the closed role read kinds: `timeout` and `transient` to `gh_timeout`; `scope_missing` and `failed` to `failed`; `auth_failed`, `rate_limited`, `non_json`, `incomplete`, `budget_exhausted` and `cannot_list` to themselves. `repo_role_holders` applies it to the finished `Read`, so `_NO_CALL` (kind `budget_exhausted`, returned when `timeout_for()` gives None) and the `incomplete` and `non_json` results that never pass through `on_fail` are mapped too; an unknown kind maps to `failed`. A role read never returns a kind outside `predicates.ROLE_READ_KINDS`.
- `approver_snapshot(policy, runner, timeout_for, *, now) -> ApproverSnapshot`: with `policy.role_rule == "off"` it makes no call and returns role state `off`; with `"on"` it calls `repo_role_holders`; success gives `role_ids` and state `ok` with `read_at=now`; `rate_limited` gives state `rate_limited` and `wait_s` taken from the failed read's `retry_after_s` when it is 1 to 3600 and otherwise 3600 (`RATE_LIMIT_MAX_WAIT_S`); every other failure gives state `unreadable` with the mapped `role_read_kind` (including `cannot_list`).
- `bounded_timeout_for(timeout_for, now: Callable[[], datetime], total_s: float) -> Callable[[], float | None]` returns a timeout function that takes its start time from the first call and, on each call, returns None once `total_s` has elapsed and otherwise the smaller of `timeout_for()` and the time left. `ROLE_READ_TOTAL_S = 60` is its one value for roles. Verbs and the watcher both use it, so the role read has a total time budget everywhere.
- Add the shared fixture `role_reply(...)` to `tests/issue_watch/conftest.py`: it builds a scripted list reply (rows plus an optional header block) for `FakeRunner`.

Acceptance criteria:
- The new fixtures follow the observed row shape (keys `id`, `type`, `role_name`, `permissions` with `admin`, `maintain`, `pull`, `push`, `triage`) and include one fixture where the maintain read also returns the admin row, as observed on 2026-12-03; the union is still exactly one id per person. Plain 403 and 404 stderr fixtures are added next to the existing `gh_stderr_*` fixtures in `fixtures/_assumed_shape/`.
- With the maintain read returning ids 11 and 12 and the admin read returning 12 and 13, all with matching `role_name`, the snapshot's role set is {11, 12, 13} and state is `ok`.
- A `maintain`-filter row whose `role_name` is `write`, `triage` or a custom name is not a holder; a row of type `Bot` or `Organization` is not a holder; a `maintain` row with no `permissions.maintain` key is a holder; a `maintain` row with `permissions.maintain` false makes the snapshot unreadable; a row without `role_name` makes it unreadable.
- Page one full and page two failing with a transient error: state `unreadable`, kind `gh_timeout`, and no id from page one is in `role_ids`. Five full pages: unreadable with kind `incomplete`. Stderr HTTP 401: `auth_failed`. Plain HTTP 403 and HTTP 404: `cannot_list`. A rate-limited 403 in the `--include` layout with `Retry-After: 120`: state `rate_limited`, `wait_s` 120; the same reply without a header block gives `wait_s` 3600. A rate-limited reply with HTTP 429 and `Retry-After` gives the same. A timed-out call, a non-JSON body, a repeated id and a redirect each give `unreadable` with the kind the table above names.
- A test runs every kind `classify` can return (`timeout`, `non_json`, `auth_failed`, `scope_missing`, `rate_limited`, `transient`, `failed`), `incomplete` and `_NO_CALL` through `approver_snapshot` and asserts the resulting `role_read_kind` is in `predicates.ROLE_READ_KINDS` and that `audit.line` accepts a warning line carrying it.
- A runner that answers full pages forever stops after at most 10 list calls with state `unreadable`; the test passes a `timeout_for` that calls `CallBudget.spend_shared` for each call (as the cycle's `_tf_shared` does), and then `CallBudget.calls` is unchanged and `shared_calls` rose by the number of calls made.
- With the rule off a `FakeRunner` with an empty script records no call (its `unexpected` list stays empty).
- `bounded_timeout_for` with `total_s` 60 and an injected clock advanced by 35 s per call gives 60 on the first call, 25 on the second and None on the third; a test shows it.

## Phase 3: Move every consumer onto the snapshot (expand, migrate, contract)

## Task 6: Make `approval_of` and `implement_mover_check` snapshot-only and move every production caller

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/predicates.py`, `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_pipeline/claim_status.py`, `tests/issue_watch/test_predicates.py` and `tests/issue_watch/test_github.py`. Source sections: 4.1, DD-4, DD-5, FR-003, FR-004, FR-006, FR-007, part 3 (R2-03, R2-05); T-VERDICT.

- `predicates.py`: add `approver_source: str | None = None` and `approver_detail: str | None = None` as trailing defaulted fields of `ApprovalResult` (about lines 182-189) and an optional `detail` parameter to `_not_approved` (about line 207). `approval_of` (about lines 241-293) takes `snapshot: ApproverSnapshot` in place of `approvers` and `excluded_ids` (both removed); the `actor_type == "User"`, login present and no `[bot]` suffix checks stay, and the membership and exclusion tests at about lines 274-282 become one `verdict` call; a denial returns `_not_approved("not_approved", detail=<verdict reason>)`; an accepted result carries `approver_source` and `approver_detail` `allowed`. Add `MoverResult(reason: str | None, verdict: Verdict | None)` and `implement_mover(events, project_id, snapshot) -> MoverResult` with today's conditions (about lines 394-405: project id present, a newest Status event of that project, status `Implement`, not automated, `actor_type == "User"`) and the membership test replaced by `verdict` on the actor id, which also replaces the old `actor_id > 0` test (so a `None` or Boolean id is a denial with verdict `invalid_actor`, never a `TypeError`, and exclusion now applies). `implement_mover_check(events, project_id, snapshot)` stays as a thin wrapper that returns `implement_mover(...).reason`.
- Move all five production call sites in this same task, each passing a roles-off snapshot built with `ApproverSnapshot.static(...)`: in `cycle.py`, `_Cycle.run` stores `self.snapshot = predicates.ApproverSnapshot.static(self.approvers, cfg.approval_excluded_ids)` right after `validate_setup(...)` (about lines 740-748), and `_approve` (about line 978), `_revalidate` (about line 1261), `_approval_still_binds` (about line 1344) and `_rearm` (about line 1086) pass `snapshot=self.snapshot` and drop their `approvers=` and `excluded_ids=` arguments; in `claim_status.py` the call at about lines 129-137 passes `snapshot=predicates.ApproverSnapshot.static(inputs.approvers, inputs.excluded_ids)`. No keyword `approvers` or `excluded_ids` is left on either function and there is no transitional form.
- Tests: change the `decide()` helper in `tests/issue_watch/test_predicates.py` (about line 91) to pass `snapshot=ApproverSnapshot.static({APPROVER_ID})`; update its direct callers (about lines 103 and 232), the mover matrix (about lines 776-783), the exclusion cases (about lines 113-119) and the call in `tests/issue_watch/test_github.py` (about lines 1538 and 1572).

Acceptance criteria:
- Every existing test of `approval_of` and the mover matrix (`test_implement_mover_check_matrix__i891`) passes through the new form with the same expected results.
- New tests: `approval_of(snapshot=...)` approves a role-only actor in a snapshot built with `role_state="ok"` and `role_ids={12}`; denies an excluded static id with `reason == "not_approved"` and `approver_detail == "excluded"`.
- `implement_mover` with a snapshot whose `excluded_ids` holds the mover returns `reason == "implement_mover_unauthorized"` and a verdict with reason `excluded`; the same through `_rearm` in `tests/issue_watch/test_cycle.py` (an excluded id that moves an issue to Implement is now refused). A mover event with actor id `None`, `True`, `0` and `-5` (built directly, as typed input) is refused with verdict `invalid_actor` and no exception.
- `approval_of` and `implement_mover_check` called with the old keywords or without a snapshot raise `TypeError`; `grep -rn "excluded_ids=" src/superclaude/cli/issue_watch src/superclaude/cli/issue_pipeline` finds no keyword passed to either function.
- The whole of `tests/issue_watch` and `tests/issue_pipeline` passes.

## Task 7: Move the `stage-status` plan-approval route onto the snapshot

Depends on: Task 1, Task 2, Task 5

Edit `src/superclaude/cli/issue_pipeline/stage_predicates.py`, `src/superclaude/cli/issue_pipeline/cli.py`, `tests/issue_pipeline/test_stage_predicates.py` and `tests/issue_pipeline/test_stage_status.py`. Source sections: 3.2 (pipeline verbs), 4.4, FR-005, FR-008, FR-011, FR-016, FR-024, DD-3, part 3 (FR-024 keys); AC-024.1, AC-024.2.

- `stage_predicates.py`: `_is_allowed_actor(account_id, snapshot) -> Verdict` (about lines 131-139) returns `predicates.verdict(snapshot, account_id)`; `ChannelResult` (about lines 73-78) gains trailing defaulted fields `approver_source: str | None = None` and `approver_detail: str | None = None`; `_label_channel` (about lines 146-189), `_comment_channel` (about lines 192-224) and `evaluate` (about lines 246-304) take `snapshot` instead of `approvers` and use the verdict. Every deny keeps today's channel reasons (`actor-not-allowed`, `author-not-allowed`); the verdict reason goes to `approver_detail`, the source to `approver_source`. Import `Verdict`, `ApproverSnapshot` and `verdict` from `superclaude.cli.issue_watch.predicates` only.
- `cli.py` (pipeline): `_load_stage_inputs(config_path)` (about lines 512-525) returns `(label, policy, repo)` where `policy` is `cycle.approver_policy(config, cycle.validate_approvers(config.approvers_file, allow_empty=config.approver_roles), launch_ids=frozenset({config.owner_account_id}) if set else frozenset())`; it no longer subtracts exclusions. `_stage_status` (about lines 563-603) takes the policy and reads `gh.user` as today (about line 574). It then builds the snapshot once, in a variable named `approver_snap` (the name `snapshot` already holds the issue re-read there, about line 577), with `github.approver_snapshot(policy, runner, roles_timeout, now=...)`, where `roles_timeout = github.bounded_timeout_for(_timeout, now, github.ROLE_READ_TOTAL_S)` is one total budget of 60 s across all pages of both reads (today `_timeout`, about lines 528-529, returns 60 s for each call). `_stage_status` and `claim_status` accept an optional `now: Callable[[], datetime] | None = None`, defaulting to the current UTC time, so tests can inject a clock. `_channel` (about lines 532-539) adds `approver_source` and `approver_detail`.
- The result dict gains the FR-024 keys (merged requirements, lines 405-412): `approver_role_state` (`off`, `ok`, `unreadable` or `rate_limited`), `approver_evidence_read_at` (UTC string, or null when the state is `off` or unreadable), `role_read_kind` only when the state is `unreadable` or `rate_limited`, `launch_account` (`known`, or `unknown` when `owner_account_id` is unset) and the fixed note `approver_evidence` with the value `verb_snapshot`. The exit code and every existing key are unchanged.

Acceptance criteria:
- With the rule off, a role-only actor is refused on both channels with `actor-not-allowed` and `author-not-allowed`; with the rule on and a readable roster the same actor is accepted on both channels with `approver_source` `role`.
- AC-024.1 for this verb: with a readable roster the output holds `approver_role_state: ok`, an ISO time in `approver_evidence_read_at` and `approver_evidence: verb_snapshot`.
- AC-024.2 for this verb: with the list call failing as a plain 403 the output holds `approver_role_state: unreadable` and `role_read_kind: cannot_list` (design R-5 renames the requirement's word `failed`), and the verb exits 0.
- With an unreadable roster a role-only actor is refused with today's reason and `approver_detail` `roles_unreadable`, and a static actor is accepted.
- An excluded id is refused on both channels whatever its role or file membership. `_load_stage_inputs` no longer returns a bare `frozenset[int]` of approvers.
- A fake runner whose scripted replies are callables that advance an injected `FakeClock` by 35 s per call (callable replies are supported by `FakeRunner`, `conftest.py:95-111`; the clock is `conftest.py:73-76`): the second page call gets at most the 25 s left of the 60 s total (assert `FakeRunner.timeouts == [60, 25]` for two calls), a call that times out gives `gh_timeout`, and a third call that never starts because the total is spent gives `budget_exhausted`; the snapshot is unreadable in both cases.
- `stage-status` with `owner_account_id` unset prints `"launch_account": "unknown"`. Existing tests in `tests/issue_pipeline/test_stage_predicates.py` and `tests/issue_pipeline/test_stage_status.py` are updated to build `ApproverSnapshot.static(...)` and to expect the new additive keys; assertions on every existing key stay.

## Task 8: Move `claim-status` onto the snapshot

Depends on: Task 2, Task 5, Task 6, Task 7

Edit `src/superclaude/cli/issue_pipeline/claim_status.py`, `src/superclaude/cli/issue_pipeline/cli.py` and `tests/issue_pipeline/test_claim_status.py`. Source sections: 3.2 (pipeline verbs), 4.4, FR-009, FR-011, FR-024, DD-3, part 3 (FR-024 keys); AC-024.1, AC-024.2.

- `ClaimInputs` (about lines 51-60): replace `approvers` and `excluded_ids` by `policy: ApproverPolicy` (keep `trigger_label`, `approval_label`, `project_id`, `store_created_at`).
- `claim_status(issue, runner, inputs, repo, timeout_for)` (about lines 110-137) keeps its `gh.user` read (about line 119), then builds the snapshot once with `github.approver_snapshot(inputs.policy, runner, roles_timeout, now=...)` (add the optional keywords `roles_timeout_for: Callable[[], float | None] | None = None`, defaulting to `github.bounded_timeout_for(timeout_for, now, github.ROLE_READ_TOTAL_S)`, and `now`) and calls `predicates.approval_of(..., snapshot=snapshot)`, replacing the static snapshot Task 6 put there. `ClaimStatus` (about lines 63-93) gains optional fields for the approver source, detail, role state, read time, read kind and launch-account knowledge; `lines()` keeps the existing seven lines in their order and appends `approver_source`, `approver_detail`, then the FR-024 lines `approver_role_state`, `approver_evidence_read_at`, `role_read_kind` (only when the state is `unreadable` or `rate_limited`), `launch_account` (`known` or `unknown`) and `approver_evidence: verb_snapshot`.
- `cli.py`: `_load_claim_inputs` (about lines 744-765) builds the same policy as Task 7 (static ids read with `allow_empty=config.approver_roles`, `launch_ids` from `owner_account_id`).

Acceptance criteria:
- `claim-status` and `approval_of` give the same approval word for the same actor and snapshot (a role-only maintainer is accepted with the rule on and readable roster, refused with the rule off, refused with an unreadable roster).
- AC-024.1: with a readable roster the output holds `approver_role_state: ok`, an ISO time in `approver_evidence_read_at` and `approver_evidence: verb_snapshot`. AC-024.2: with the list call failing as a plain 403 it holds `approver_role_state: unreadable`, `role_read_kind: cannot_list` and the exit code is unchanged.
- An excluded id is refused whatever its role; `ClaimInputs` has no `approvers` or `excluded_ids`.
- The first seven lines of `ClaimStatus.lines()` and their order are unchanged for existing scenarios in `tests/issue_pipeline/test_claim_status.py`; new tests cover the appended lines. With `owner_account_id` unset the output holds `launch_account: unknown`.

## Task 9: Make the watcher cycle build one snapshot per cycle and defer an unreadable roster at the retry re-checks

Depends on: Task 2, Task 5, Task 6

Edit `src/superclaude/cli/issue_watch/cycle.py` and `tests/issue_watch/test_cycle.py`. Source sections: 3.2 (watcher cycle), DD-8, FR-006, FR-007, FR-011, FR-012, FR-013, FR-018, NFR-001, NFR-004, part 3 (R1-01, R1-04, INV-005); T-CYCLE, T-OFF, T-ISO, T-REPLAY.

- In `_steps` (about lines 769-796) after the origin check (about lines 779-780) and before `_sweep()` (about line 781), replace the roles-off `self.snapshot` of Task 6 by `github.approver_snapshot(policy, self.deps.runner, github.bounded_timeout_for(self._tf_shared, self.now, github.ROLE_READ_TOTAL_S), now=self.now())`, where `policy = approver_policy(cfg, self.approvers, launch_ids=<self.account_id and cfg.owner_account_id, whichever are not None>)`. The snapshot is built once and lives in memory only. A failed role read does not stop the cycle: nothing here may call `_val` or `_Stop` for it, and `next_permitted_at` is not changed by it (FR-018). The 60 s total keeps ten slow calls from using the 120 s launch window.
- `_revalidate` (about lines 1240-1275): after `approval_of` returns, when the result is not approved and its `approver_detail` is `roles_unreadable`, raise `_Transient` (a deferral: no store write and no line; `_replay` already catches it, about lines 1525-1531) before the `revalidation_failed` skip. `_approval_still_binds` (about lines 1328-1358) does the same instead of returning `retry_not_attempted`. The test is on the verdict detail, not on the snapshot state, so a roster that is readable but does not list the actor still closes the allowance as today. `_approve` already denied a role-only candidate with the same snapshot, so no first launch reaches these re-checks with an unreadable roster.
- `_rearm` (about lines 1083-1092) calls `predicates.implement_mover(status_events, cfg.project_id, self.snapshot)` directly and keeps the reason it returns, so the exclusion list applies and the verdict is available for Task 10.

Acceptance criteria:
- With `approver_roles` absent the cycle makes no role read (the `FakeRunner` records no `collaborators` argv) and every existing `test_cycle.py` scenario gives its old answer, except the mover-exclusion case of Task 6.
- With `approver_roles: "on"`: a role-only approver (not in the file) is accepted at the first-approval, revalidation and retry call sites in one cycle; the cycle makes exactly 2 more `gh` calls than with the rule off for one candidate (one page per filter).
- Promotion: cycle N denies an approval by actor 21 (`not_approved`); the fixture adds 21 to the maintain read; cycle N+1 accepts the same approval event with no file change. Demotion: cycle N accepts actor 22 by role; between cycles 22 leaves both reads; in cycle N+1 a new candidate approved by 22 is `not_approved`, a re-arm move by 22 is `implement_mover_unauthorized`, and the retry re-check of an entry approved by 22 gives `retry_not_attempted`.
- A role read that fails before a decision (unreadable or rate limited) records no entry and no dispatch record for the candidate, a static approver is still accepted in the same cycle, and the cycle does not stop (its conclusion reason is not `rate_limited`).
- With `launch.AUTO_RETRY_ALLOWED` monkeypatched to True: an unreadable roster at the retry re-check of a role-approved entry leaves the allowance unspent (no `mark_retry_closed`, store unchanged, no decision line) at both `_revalidate` and `_approval_still_binds`; an unreadable roster denies a role-only re-arm mover with `implement_mover_unauthorized` and writes nothing before `record.rearm`.
- A role read of ten calls that each take 35 s on an injected clock stops after the 60 s total and leaves the launch window unspent (assert through `FakeRunner.timeouts` and the clock).
- Two repositories or hosts never share a snapshot, a credential change (a different login or `owner_account_id` between cycles) builds a fresh snapshot, and a duplicate event replay or a crash between read and commit keeps the fail-closed answer; each has a test in `tests/issue_watch/test_cycle.py`.

## Task 10: Write the approver detail on decision lines, the once-per-cycle roster warning and the `status` roster warning

Depends on: Task 3, Task 9

Edit `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/cli.py`, `tests/issue_watch/test_cycle.py`, `tests/issue_watch/test_cli.py` and `tests/issue_watch/test_no_text.py`. Source sections: 5 (audit changes), FR-015, FR-016, INV-020, part 3 (F-03, R2-08); T-CYCLE.

- Add two optional attributes to the `_Cand` dataclass (about lines 565-580): `approver_source: str | None = None` and `approver_detail: str | None = None`. In `_approve` set them from the `ApprovalResult` on the accepted path as well as on a denial (an accepted approval returns without raising, about lines 996-999); in `_rearm` set them from `implement_mover(...).verdict` before raising `_Skip`.
- `_decision` (about lines 678-701) and `_issue_line` (about lines 703-718) pass `approver_source`, `approver_detail` (and `role_read_kind` only when the detail is `roles_unreadable`, taken from the snapshot) to `audit.decision_line`.
- `_warn` (about lines 665-676) accepts closed string fields as well as ints. After the snapshot is built in `_steps`, when the rule is `on` and `role_state` is `unreadable` or `rate_limited`, write exactly one warning line with reason `approver_roles_unreadable`, `role_read_kind` and, for `rate_limited`, `wait_s`, whether or not any candidate needs a role. No raw API text, token or roster is written.
- `status_report` (about lines 1864-1967) gains the key `approver_roles_warning`: null, or `{"role_read_kind": <closed word>, "wait_s": <int or null>}`, read from the audit tail with the `_last_skip_reasons` pattern (about lines 1841-1861). The warning line is written before its cycle's `cycle` line, so the rule is: walk the tail oldest first, keep the newest `approver_roles_unreadable` warning as pending, move pending to `last_cycle_warning` when a `cycle` line is read, and report pending when one is left at the end (a cycle in progress), else `last_cycle_warning`. A cycle that wrote no such warning therefore clears it. `_print_status` in `cli.py` (about line 152) prints one line for it; the exit code of `status` (about lines 216-220) does not change.
- In `tests/issue_watch/test_no_text.py` add `approver_source`, `approver_detail` and `role_read_kind` to the decision keys and `role_read_kind` and `wait_s` to the warning keys of its own `CLOSED_KEYS` copy (about lines 73-82). Tests that pin the key set of `status --json` are updated for the one new key.

Acceptance criteria:
- An unreadable roster with two role-only approved candidates gives two `not_approved` decision lines, each with `approver_detail` `roles_unreadable` and the read kind, and exactly one `approver_roles_unreadable` warning line.
- An unreadable roster in a cycle with no candidate still writes one warning line with its `role_read_kind`.
- A rate-limited roster read with `Retry-After: 120` in the `--include` layout writes one warning line with `role_read_kind` `rate_limited` and `wait_s` 120, and `next_permitted_at` in the store document is unchanged.
- An accepted role approval's decision line carries `approver_source` `role`; an accepted static approval carries `static`; an excluded actor's denial carries `approver_detail` `excluded`. With the rule off no warning line is written and decision lines carry `approver_source` and `approver_detail` only.
- `status` after a cycle with an outage shows `approver_roles_warning` with the kind; after a following cycle with a readable roster it shows null; after an outage cycle with no candidate it still shows the warning; with the rule off it is null.
- The cycle scenarios of `tests/issue_watch/test_no_text.py` that run `assert_no_text` pass with the new decision and warning keys.

## Phase 4: Operator surface and generator

## Task 11: Add `cycle.roster_report` and the `check-config --roles` flag with the report lines

Depends on: Task 1, Task 2, Task 5

Edit `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/cli.py` and `tests/issue_watch/test_cli.py`. Source sections: 3.2 (check-config), DD-9, DD-12, FR-005, FR-017, FR-022, FR-023, INV-007, INV-011, part 3 (R2-01, R2-06, R3-02); T-CFGCMD.

- `cycle.roster_report(config, static_ids, runner, timeout_for, *, read: bool) -> list[str]` is the one owner of every operator line and returns them; it writes nothing. `cli.py` may import `cycle` but not `github` or `predicates` (module boundary rule), so all GitHub and predicate work happens inside `cycle.py`.
- With `read` false it returns `approvers_file static_ids: <n>`, `approver_roles: off|on`, the launch-account warning (`warning: approver_is_launch_account (static_list)` when the launch account is in the file and not excluded, `(role_opt_in)` when `approval_launch_account_allowed` is true) and `launch_account: unknown` when `owner_account_id` is unset, and makes no GitHub call.
- With `read` true it builds the read policy from `approver_policy(...)` with the role rule forced to `on` through `dataclasses.replace` (the configuration is not changed, so `--roles` works while the key is off), takes `launch_ids` from `owner_account_id` only, builds the snapshot with `github.approver_snapshot(..., github.bounded_timeout_for(timeout_for, clock.now, github.ROLE_READ_TOTAL_S), ...)` (`clock` is a `cycle.SystemClock()`, the one `status_command` builds at about line 204, injectable for tests), and adds one of `approver_roles_read: readable (<n> holders)`, `approver_roles_read: unreadable (<kind>)`, `approver_roles_read: token cannot list`; `approvers_file_ids_without_role: <count>` followed by one `approvers_file_id_without_role: <id>` line per static id that holds no current role (`approvers_file_ids_without_role: unknown` plus the read kind when the roster is unreadable, never a count of 0); the transition report `approver_gains_authority: <id>` and `approver_loses_authority: <id>` lines with the two counts, or `transition: incomplete` with the read kind when the read failed. The transition sets come from the one membership function: build a snapshot with the rule `off` and one with the rule `on` over the same role ids and call `predicates.verdict` for every id in the static list plus the role holders; an id that is allowed only under `on` gains, one allowed only under `off` loses. No set arithmetic of static ids and exclusions is written in `cycle.py`.
- It also adds `warning: no_approver_evidence` when the static list is empty and the roster is unreadable or yields no holder after exclusions and the launch-account rule; `warning: approver_roles_on_unreadable` when the key is `on` and the report is not `readable`; and `warning: owner_account_id_unset` when the key is `on` and `owner_account_id` is unset.
- `check_config_command` (about lines 223-247 of `cli.py`) gains `--roles` (flag, default off). It builds its runner with `_make_runner()` (about lines 79-81), reads the roster when the flag is given or `config.approver_roles` is true (otherwise it makes no GitHub call), and prints only what `roster_report` returns, in place of its own `approvers_file entries: <n>` line and inline launch-account test. It uses `cycle.validate_setup` and `cycle.approvers_summary(..., allow_empty=config.approver_roles)` so a comment-only file passes with the rule on. Exit code stays 0 for a valid config whatever the read says. Rename any local variable named `approvers` in these paths to `static_ids`.

Acceptance criteria:
- A legacy file {11, 99} with role set {11}: with `--roles` the output has `approvers_file_ids_without_role: 1` and `approvers_file_id_without_role: 99`; with an unreadable roster it has `approvers_file_ids_without_role: unknown` and the kind.
- File {11, 99}, roster {11, 12, 13}, excluded {13}: the output has `approver_gains_authority: 12` and no line for 13 or 99; with an unreadable roster it prints `transition: incomplete`.
- The key absent plus `--roles` reads the roster (the `FakeRunner` records the two `collaborators` calls) and the configuration object is unchanged.
- A comment-only file with `approver_roles: "on"` and a readable roster exits 0 and prints `approvers_file static_ids: 0`; the same file with the key absent exits with `approvers_invalid` as today; an empty file with the key `on` and an unreadable roster prints `warning: no_approver_evidence`.
- Without `--roles` and with the key absent `check-config` makes no `gh` call (a `FakeRunner` with an empty script records none). The line pinned at `tests/issue_watch/test_cli.py:373` is updated to the new wording.
- A plain HTTP 403 on the list read prints `approver_roles_read: token cannot list` and the exit code is 0.
- `grep` finds no `approvers_file entries` text and no launch-account warning text in `src/superclaude/cli/issue_watch/cli.py` other than the printing of what `roster_report` returns.

## Task 12: Print the same roster and launch-account lines in the first run

Depends on: Task 11

Edit `src/superclaude/cli/issue_watch/first_run.py` and `tests/issue_watch/test_first_run.py`. Source sections: FR-017, FR-023, DD-9, DD-12, part 3 (R2-06); T-CFGCMD.

At the config step (about lines 230-245) keep `cycle.validate_setup(config)` and replace the inline launch-account test and the count line by `cycle.roster_report(config, static_ids, runner, <timeout>, read=config.approver_roles)` using the `runner` the function already holds, appending exactly the lines it returns to the report `lines` list. The first run creates no new file and makes no role read when the key is off.

Acceptance criteria:
- With the rule off, the first-run report differs from today's in exactly these lines and no others: the count line now reads `approvers_file static_ids: <n>`, the new `approver_roles: off` line is present, and the launch-account warning carries its path; no role read occurs (empty-script `FakeRunner` records none).
- With the rule on, the report contains the roster line and the gains and loses lines from a scripted roster reply, and `warning: approver_is_launch_account (static_list)` when the launch account is hand-listed.
- `grep -rn approver_is_launch_account src/superclaude/cli/issue_watch` finds the warning text only inside `roster_report` in `cycle.py`, and the mention in the `first_run.py` module docstring is updated or removed.
- Every existing test in `tests/issue_watch/test_first_run.py` passes after updating only the wording lines named above.

## Task 13: Stop the generator reading maintainers, write `approver_roles: "on"`, and drop the old reason texts

Depends on: Task 2

Edit `src/superclaude/cli/issue_watch/generate.py`, `src/superclaude/cli/issue_watch/dispatch.py`, `tests/issue_watch/test_generate.py`, `tests/issue_watch/test_security_invariants.py` and `tests/issue_watch/test_dispatch.py`. Source sections: 6 (rows 5 and 6), FR-014, FR-020, FR-022, owner decisions 4 and 6; T-GEN.

- In `ensure_config` (about lines 196-288) remove the maintainer union (about lines 239-242) and the helpers `argv_maintainers` (about lines 117-126) and `_maintainers` (about lines 172-179). Keep the fixed-login id reads and `approvers.discard(account)` (the generated file never holds the launch account). Remove the `no_approvers` skip (about lines 246-247). The approvers file holds the sorted fixed-login ids, or one comment line (`# approvers for the issue watcher`) when none remain. Add `"approver_roles": "on"` to the generated config (about lines 250-259; `enabled` stays false). Validate with `cycle.validate_approvers(approvers_path, allow_empty=True)` (about line 273).
- Keep the exclusive-create writes and the skips when the config or approvers file exists (about lines 211-214): an existing file is never overwritten, rewritten or deleted.
- In `dispatch.py` remove the reason texts for `maintainers_read_failed` and `no_approvers` (about lines 91-92) and make sure no other reference to either remains. The two reasons leave `generate.py` and `dispatch.py` in this same task, so the dispatch reason table test stays consistent.

Acceptance criteria:
- Generation makes no `collaborators` call (the `FakeRunner` script has no such argv and `unexpected` stays empty) and produces a config holding `approver_roles: "on"` and `enabled: false` that `cycle.load_config` accepts.
- Generation with fixed logins equal to only the launch account produces a comment-only approvers file and a valid config; `cycle.validate_setup` accepts it.
- Running generation when the approvers file already exists leaves the file's bytes, mode and mtime unchanged and returns the reason `approvers_file_exists`.
- `grep -rn "maintainers_read_failed\|no_approvers\|argv_maintainers" src tests` finds no remaining reference; the tests that listed the generator argv builders (`tests/issue_watch/test_security_invariants.py` near lines 1136-1164) and the dispatch reason table are updated.

## Phase 5: Cross-consumer parity and documentation

## Task 14: Add the cross-consumer parity matrix and the single-membership-path scan

Depends on: Task 7, Task 8, Task 9, Task 11, Task 12

Create `tests/issue_pipeline/test_membership_parity.py` and `tests/issue_watch/test_membership_single_path.py`. Source sections: 8 (T-PAR table, T-ONE), FR-003, AC-003.1, AC-008.1, AC-009.1, part 3 (R2-03, R2-04); T-PAR, T-ONE, T-OFF.

- The parity test builds one roles-on, readable snapshot (`owner_account_id` 1 as launch account, excluded {9}) and runs this actor table through `predicates.approval_of`, `predicates.implement_mover`, `predicates.verdict`, the `stage_predicates` label channel and comment channel, and `claim_status` (scripted `FakeRunner`), asserting the same allow or deny and the same verdict reason: 11 static only gives allowed with source `static`; 12 maintain gives allowed `role`; 13 admin gives allowed `role`; 14 with role name `write` gives `not_member`; 9 static and admin gives `excluded`; 1 launch account with admin and not listed gives `launch_account`; 1 hand-listed gives allowed `static`; 12 with an unreadable roster gives `roles_unreadable`; 11 with an unreadable roster gives allowed `static`; 12 with the rule off gives `not_member`. Every one of these rows is also run with the rule off, where only the role-dependent rows change (rows with a role-only actor give `not_member`).
- The invalid-id rows (`True`, 0, -5, `None`) are run as typed inputs through `approval_of`, `implement_mover`, `verdict` and the stage channels, each giving `invalid_actor`; for `claim_status` they are asserted as refused at parse time with `ClaimRefused`, because `_pos_int` and `_event` reject them before any verdict (`github.py:657-660`, `github.py:852-855`). Bots and deleted actors are refused by each consumer's own type checks before the verdict.
- The scan test parses every module under `src/superclaude/cli/issue_watch/` and `src/superclaude/cli/issue_pipeline/` with `ast` and fails on a comparison `x in approvers` and on a subtraction whose right operand is `config.approval_excluded_ids` anywhere except `predicates.py`. Prove it fails on a synthetic source, as `tests/issue_watch/test_module_boundaries.py` does. It is a heuristic guard.

Acceptance criteria:
- The parity test passes for every row, with the rule on and with it off, and fails if any one consumer is changed to keep a private membership test (demonstrated by a synthetic negative in the scan test).
- The scan finds nothing in the current tree (so `roster_report` and the cycle contain no such expression) and fails on the synthetic sources `if actor in approvers:` and `ids = file_ids - config.approval_excluded_ids`.
- The whole of `tests/issue_watch` and `tests/issue_pipeline` and `make lint` pass.

## Task 15: Update the runbook and the design documents for the new rule

Depends on: Task 10, Task 11, Task 13

Edit `docs/designs/issue-watcher-setup.md` (section 3 about lines 107-122, line 126, line 661, risk R10 about line 763, R19 about line 772, follow-up FU-9 about line 802, the reason tables about lines 388 and 409), `docs/designs/issue-watcher.md` (lines 157, 886 and 997, the launch-account warning text near line 979, and every place it describes `approval_of` taking an approver set or `validate_approvers` refusing an empty file), `docs/designs/issue-watcher-status-pipelines.md` (where it describes `approval_of` and `implement_mover_check`, which now take a snapshot and honour the exclusion list) and `docs/designs/issue-watcher-zero-setup-coder-handoff.md` (line 61 and wherever it repeats the generator's maintainer read). Source sections: FR-019, AC-019.1, AC-019.2, section 10 (rollout), owner decisions, part 3 (F-09, R2-07).

State the rule: role holders always approve; the approvers file is an additional static list; exclusions win; the launch account does not approve through its role unless hand-listed or `approval_launch_account_allowed` is true. Name the two list reads, the fail-closed rule, the staleness bound (one cron period plus 240 s) and the cost (2 extra calls per cycle, at most 10). Mark R10 closed for role holders (a generated file that still holds a demoted person's id is the remaining residue, tracked by issue 1138) and re-scope FU-9 to the token check. Document the activation procedure in order: install the code on every host first, run `check-config --roles`, read the roster and transition reports, then set `approver_roles` to `on`. A report other than `readable` blocks activation, and the owner reads the report and answers in chat before the agent sets the key; the rollback is to set it to `off`. Say that `status` shows the latest `approver_roles_warning` and that a total roster outage is a cycle-level warning, not only per-candidate denials. Record the accepted gap that a stored plan approval row still releases a worker after its approver is demoted (owner decision 5; no issue is filed for it by the owner's choice). Record the 2026-12-03 read-only check in the rollout gates: gate U-3 confirmed once for the host's `gh` credential, U-2 and U-1 observed on one organization repository, U-7 limit 5000 per hour, and the still-open gates U-4, U-5, U-6, U-8, U-9 and U-10 (whether `--include` combines with `--jq`), each with the date and the exact scope of what was checked. Update the reason tables for the new warning `approver_roles_unreadable` and the removed generator reasons.

Acceptance criteria:
- The setup runbook contains the two read filters, the fail-closed sentence, the activation order with the readable-report gate and the owner's chat answer, and the rollback step, and no longer says the generator reads maintainers.
- Every statement named above at `issue-watcher-setup.md:126`, `:661`, `issue-watcher.md:157`, `:886`, `:997` and `issue-watcher-zero-setup-coder-handoff.md:61` was read and none still describes the old rule (a file that still says the approvers file is the only list of who can approve, or that check-config prints only the mtime and count, fails this check).
- Every docs test that pins these documents passes (run the whole suite; find them by running it), and no reference to `maintainers_read_failed` or `no_approvers` remains in the docs.
- The launch-account warning text matches the output wording of Task 11.
