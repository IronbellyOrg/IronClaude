---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planSource-20261203-131231
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Issue 753: the issue watcher always accepts maintainers and admins as approvers

Source: ./source.md
Goal: A person who holds maintain or admin on the repository can approve for the issue watcher with no hand edit, a demoted person stops approving within one watcher cycle, a failed or incomplete GitHub read means no approval through roles, `approval_excluded_ids` overrides every other source, and the watcher approval check, the Implement re-arm mover check, the `stage-status` plan-approval route and `claim-status` all decide through one membership function.

## Constraints

- The owner decisions in part 1 of the source are binding over everything in part 2. Launch account: no (denied through its role by default, hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes.
- No task makes a live GitHub call with a real token. The collaborator-listing check was run once, read-only, by the planner on 2026-12-03 with the owner's go (owner answer 2 of the second answers, recorded in `.dev/issues/753/owner-decisions.md`, which supersedes the sentence in the source that says not to run it). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only, not for a watcher on another host); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 confirmed on one organization repository, the optional-key-absent case not observed); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so the design keeps both reads); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5) and propagation delay (U-6). Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`; role-list row fixtures follow the observed key set above, plus hand-made variants (no `permissions.maintain` key, a row without `role_name`, a Boolean `id`) for the cases that were not observed.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, and verb outputs gain additive keys. No role data is ever written to disk, to a cache file or to the store (NFR-006).
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers quoted below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.

## Phase 1: Membership core, configuration and audit schema (additive; nothing consumes them yet)

## Task 1: Add the approver membership types and `verdict` to predicates.py

Edit `src/superclaude/cli/issue_watch/predicates.py` (pure module, standard library imports only) next to `ApprovalResult` (about line 182), and add tests to `tests/issue_watch/test_predicates.py`. Source sections: 4.1, 5, owner decisions 1 and 4.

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

Edit `src/superclaude/cli/issue_watch/cycle.py` and `tests/issue_watch/test_cycle.py`. Source sections: 4.3, 5 (config), FR-020, FR-022, owner decisions 1, 4 and 6.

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

Edit `src/superclaude/cli/issue_watch/audit.py` and `tests/issue_watch/test_audit.py`. Source sections: 5 (audit changes), FR-015, DD-11.

- Add `"approver_roles_unreadable": ("warning", 0)` to `REASON_TABLE` beside the other warning reasons (about lines 119-123). It is the only new reason.
- In `_KEYS` (about lines 331-344) add `approver_source`, `approver_detail`, `role_read_kind` to the optional keys of `decision`, and `role_read_kind`, `wait_s` to the optional keys of `warning`. In `_TYPES` (about lines 347-366) add the three string keys as non-null `str` and `wait_s` as non-null `int`.
- In `line()` (about lines 430-455) reject a value outside the closed sets for `approver_source` (`role`, `static`, `none`), `approver_detail` (`allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`) and `role_read_kind` (the eight kind words in the Constraints), with the same error style as an unknown reason. `audit.py` imports nothing, so it holds its own copies of these sets.
- Extend `decision_line` (about lines 491-520) with optional keyword parameters `approver_source`, `approver_detail`, `role_read_kind`, and `warning_line` (about lines 523-547) with `role_read_kind` and `wait_s`, passed through `_optional(...)` so absent values are omitted.

Acceptance criteria:
- `audit.line("warning", ...)` with reason `approver_roles_unreadable`, `role_read_kind="rate_limited"` and `wait_s=120` is accepted; an unknown `role_read_kind`, a non-int `wait_s` or an unknown `approver_detail` raises `ValueError`.
- A decision line without the new keys is built exactly as today (the existing audit tests pass unchanged).
- A test in `tests/issue_watch/test_audit.py` asserts the audit closed sets equal `predicates.VERDICT_REASONS`, `VERDICT_SOURCES` and `ROLE_READ_KINDS` from Task 1, so the two copies cannot drift.

## Phase 2: The role read (additive in github.py)

## Task 4: Add `argv_role_holders` and the two additive `_rest_read` parameters

Edit `src/superclaude/cli/issue_watch/github.py`, `tests/issue_watch/test_github.py`, `tests/issue_watch/test_security_invariants.py` and `tests/issue_watch/test_no_text.py`. Source sections: 4.2, DD-6, DD-7, FR-001, FR-002, NFR-001.

- Add `ROLE_PERMISSIONS = ("maintain", "admin")` and `argv_role_holders(repo: str, permission: str, page: int) -> list[str]` built like `_argv_rest_page` (about lines 310-326): `gh api --method GET repos/<repo>/collaborators -F permission=<p> -F affiliation=all -F per_page=100 -F page=<n> --jq <projection>`. The `jq` projection keeps only `id`, `type`, `role_name` and `permissions.admin` and `permissions.maintain` (an absent optional boolean stays `null`, so absent and `false` stay different). `repo` goes through `_repo_arg`; a `permission` outside `ROLE_PERMISSIONS` or a bad `page` raises `ValueError`.
- Change `_rest_read` (about lines 729-765) to accept `budget: CallBudget | None` and a new keyword `on_fail: Callable[[Reply], Read] | None = None`. With `budget=None` no per-issue call is spent (`_call` already supports it, about lines 694-714); with `on_fail` set it replaces `_failed(reply, unreadable)` for a non-`ok` reply. Every existing caller passes neither and behaves exactly as before.

Acceptance criteria:
- `argv_role_holders("IronbellyOrg/IronClaude", "maintain", 1)` carries `--method GET`, the configured repo, and no free-text field in its projection; `argv_role_holders("bad repo", "admin", 1)` and `argv_role_holders(repo, "write", 1)` raise `ValueError`.
- The argv scan in `tests/issue_watch/test_security_invariants.py` (the list of builders near line 763) includes the new builder and accepts it as an allowed REST read; `tests/issue_watch/test_no_text.py` accepts its projection as a no-text read.
- `src/superclaude/cli/issue_pipeline/reads.py` also calls `_rest_read` (for the stage evidence reads); it is not edited and `tests/issue_pipeline/test_reads.py` passes unchanged.
- Every existing `_rest_read` test in `tests/issue_watch/test_github.py` passes unchanged; a new test shows `_rest_read(..., budget=None, ...)` leaves a `CallBudget`'s `calls` at 0 and that `on_fail` receives the failing `Reply`.

## Task 5: Add `repo_role_holders` and `approver_snapshot` to github.py with assumed-shape fixtures

Depends on: Task 1, Task 4

Edit `src/superclaude/cli/issue_watch/github.py`; add fixtures under `tests/issue_watch/fixtures/_assumed_shape/` (JSON, loaded through the fixture loader in `tests/issue_watch/conftest.py` near line 342-369); add tests to `tests/issue_watch/test_github.py`. Source sections: 4.2, 3.3, FR-001, FR-002, FR-018, NFR-001, DD-2, DD-7.

- `repo_role_holders(runner, timeout_for, *, repo: str) -> Read` runs two paged reads through `_rest_read` (permission `maintain`, then `admin`), passes `budget=None` (shared calls; never `CallBudget.spend`) and an `on_fail` mapper, and returns the union of qualifying ids as a `frozenset[int]`. A row qualifies only when its `id` is a positive non-Boolean int, `type` is `User` and `role_name` is exactly `maintain` or `admin`. A row with no `role_name`, a non-string or empty `role_name`, a Boolean or null `id`, or a present `permissions.admin` or `permissions.maintain` that disagrees with `role_name` (present and false for the matching role) makes the whole read unreadable (raise the module's `_Malformed` from the row parser so `_rest_read` returns kind `non_json`). An absent optional boolean is no information. A repeated id inside one read is unreadable (`incomplete`, existing behaviour). A row present in both reads is one id in the union.
- The failure mapper reads the HTTP status of the failed reply from its stderr (use the existing sign tables near `GH_ERROR_SIGNS`, about lines 406-410, and the stderr fixtures `gh_stderr_*` in `tests/issue_watch/fixtures/captured`): HTTP 401 gives kind `auth_failed`; a plain HTTP 403 without rate-limit text, or HTTP 404, gives kind `failed` with `reason` `cannot_list`; rate limited keeps kind `rate_limited` with the wait; timeout, transport error, 5xx, non-JSON, a redirect and a 304 without a body are unreadable with their existing kinds. No partial result is ever returned.
- `approver_snapshot(policy, runner, timeout_for, *, now) -> ApproverSnapshot`: with `policy.role_rule == "off"` it makes no call and returns role state `off`; with `"on"` it calls `repo_role_holders`; success gives `role_ids` and state `ok` with `read_at=now`; `rate_limited` gives state `rate_limited` and `wait_s` computed with `rate_limit_wait` (about line 555); every other failure gives state `unreadable` with `role_read_kind` (including `cannot_list`).
- The role read makes at most `2 x PAGE_CAP` list calls and each call is inside `timeout_for`; when `timeout_for()` returns None the snapshot is unreadable with kind `gh_timeout`.

Acceptance criteria:
- The new fixtures under `tests/issue_watch/fixtures/_assumed_shape/` follow the observed row shape (keys `id`, `type`, `role_name`, `permissions` with `admin`, `maintain`, `pull`, `push`, `triage`) and include one fixture where the maintain read also returns the admin row, as observed on 2026-12-03; the union is still exactly one id per person.
- With the maintain read returning ids 11 and 12 and the admin read returning 12 and 13, all with matching `role_name`, the snapshot's role set is {11, 12, 13} and state is `ok`.
- A `maintain`-filter row whose `role_name` is `write`, `triage` or a custom name is not a holder; a row of type `Bot` or `Organization` is not a holder; a `maintain` row with no `permissions.maintain` key is a holder; a `maintain` row with `permissions.maintain` false makes the snapshot unreadable; a row without `role_name` makes it unreadable.
- Page one full and page two failing with a transient error: state `unreadable` and no id from page one is in `role_ids`. Five full pages: unreadable with kind `incomplete`. Stderr HTTP 401: `auth_failed`. Plain HTTP 403 and HTTP 404: kind `failed`, `role_read_kind` `cannot_list`. A rate-limited 403 with `Retry-After: 120`: state `rate_limited`, `wait_s` 120.
- A runner that answers full pages forever stops after 10 list calls with state `unreadable`; the `CallBudget.calls` counter is unchanged and `shared_calls` rose by the number of calls made.
- With the rule off a `FakeRunner` with an empty script records no call (its `unexpected` list stays empty).

## Phase 3: Move every consumer onto the snapshot (expand, migrate, contract)

## Task 6: Let `approval_of` and `implement_mover_check` take a snapshot, and add `implement_mover`

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/predicates.py` and `tests/issue_watch/test_predicates.py`. Source sections: 4.1, DD-4, DD-5, FR-003, FR-004, FR-007.

- Add `approver_source: str | None = None` and `approver_detail: str | None = None` as trailing defaulted fields of `ApprovalResult` (about lines 182-189) and an optional `detail` parameter to `_not_approved` (about line 207). Positional constructors in existing tests keep working.
- `approval_of` (about lines 241-293) gains a keyword `snapshot: ApproverSnapshot | None = None` while still accepting the legacy keywords `approvers` and `excluded_ids` (transitional, removed in Task 11). Exactly one source must be given: `snapshot`, or `approvers` (with optional `excluded_ids`, which builds `ApproverSnapshot.static(approvers, excluded_ids)`); giving both, or neither, raises `TypeError`. The id-in-set tests at the actor check (about lines 274-282) keep the `actor_type == "User"`, login present, no `[bot]` suffix checks and replace the membership and exclusion tests by one `verdict` call; a denial returns `_not_approved("not_approved", detail=<verdict reason>)`; an accepted result carries `approver_source` and `approver_detail` `allowed`.
- Add `MoverResult(reason: str | None, verdict: Verdict | None)` and `implement_mover(events, project_id, snapshot) -> MoverResult` with today's conditions (about lines 394-405: project id present, a newest Status event of that project, status `Implement`, not automated, `actor_type == "User"`, `actor_id > 0`) and the membership test replaced by `verdict` (so exclusion now applies). `implement_mover_check(events, project_id, approvers_or_snapshot)` stays as a thin wrapper that returns `implement_mover(...).reason`; a collection argument is wrapped with `ApproverSnapshot.static` (no exclusion, today's behaviour) until Task 11 makes it snapshot-only.

Acceptance criteria:
- Every existing test in `tests/issue_watch/test_predicates.py` passes unchanged (they still use the legacy keywords).
- New tests: `approval_of(snapshot=...)` approves a role-only actor in a snapshot built from `ApproverSnapshot(...)` with `role_state="ok"` and `role_ids={12}`; denies an excluded static id with `reason == "not_approved"` and `approver_detail == "excluded"`; passing both `snapshot` and `approvers` raises `TypeError`.
- `implement_mover` with a snapshot whose `excluded_ids` holds the mover returns `reason == "implement_mover_unauthorized"` and a verdict with reason `excluded`; the same mover through the legacy collection form is still authorized (documents the transitional gap that Task 9 closes in the watcher).
- A bot or deleted actor, an automated move and a non-Implement status are denied exactly as in the existing mover matrix (`test_implement_mover_check_matrix__i891` unchanged and passing).

## Task 7: Move the `stage-status` plan-approval route onto the snapshot

Depends on: Task 1, Task 2, Task 5

Edit `src/superclaude/cli/issue_pipeline/stage_predicates.py`, `src/superclaude/cli/issue_pipeline/cli.py`, `tests/issue_pipeline/test_stage_predicates.py` and `tests/issue_pipeline/test_stage_status.py`. Source sections: 3.2 (pipeline verbs), 4.4, FR-005, FR-008, FR-011, FR-016, FR-024, DD-3.

- `stage_predicates.py`: `_is_allowed_actor(account_id, snapshot) -> Verdict` (about lines 131-139) returns `predicates.verdict(snapshot, account_id)`; `ChannelResult` (about lines 73-78) gains trailing defaulted fields `approver_source: str | None = None` and `approver_detail: str | None = None`; `_label_channel` (about lines 146-189), `_comment_channel` (about lines 192-224) and `evaluate` (about lines 246-304) take `snapshot` instead of `approvers` and use the verdict. Every deny keeps today's channel reasons (`actor-not-allowed`, `author-not-allowed`); the verdict reason goes to `approver_detail`, the source to `approver_source`. Import `Verdict`, `ApproverSnapshot` and `verdict` from `superclaude.cli.issue_watch.predicates` only.
- `cli.py` (pipeline): `_load_stage_inputs(config_path)` (about lines 512-525) returns `(label, policy, repo)` where `policy` is `cycle.approver_policy(config, cycle.validate_approvers(config.approvers_file, allow_empty=config.approver_roles), launch_ids=frozenset({config.owner_account_id}) if set else frozenset())`; it no longer subtracts exclusions. `_stage_status` (about lines 563-603) takes the policy, reads `gh.user` as today (about line 574), then builds the snapshot once with `github.approver_snapshot(policy, runner, <role timeout>, now=...)` where the role timeout is one total budget of `_GH_TIMEOUT_S` (60 s) across all pages of both reads (add a small helper beside `_timeout` at about lines 528-529; today `_timeout` returns 60 s for each call). `_channel` (about lines 532-539) adds `approver_source` and `approver_detail`. The result dict gains `approver_roles` (`"off"` or `"on"`), `roles_state`, `roles_read_at` (UTC string or null) and `launch_account` (`"known"`, or `"unknown"` when `owner_account_id` is unset).

Acceptance criteria:
- With the rule off, a role-only actor is refused on both channels with `actor-not-allowed` and `author-not-allowed`; with the rule on and a readable roster the same actor is accepted on both channels with `approver_source` `role`.
- With an unreadable roster a role-only actor is refused with today's reason and `approver_detail` `roles_unreadable`, the verb still exits 0 (it is a read-only report), and a static actor is accepted.
- An excluded id is refused on both channels whatever its role or file membership. `_load_stage_inputs` no longer returns a bare `frozenset[int]` of approvers.
- A fake runner needing 35 s for each of two page calls: the second call gets at most the 25 s left of the 60 s total, times out, and the snapshot is unreadable with kind `gh_timeout` (assert through `FakeRunner.timeouts`).
- `stage-status` with `owner_account_id` unset prints `"launch_account": "unknown"`. Existing tests in `tests/issue_pipeline/test_stage_predicates.py` and `tests/issue_pipeline/test_stage_status.py` are updated to build `ApproverSnapshot.static(...)` and to expect the new additive keys; assertions on every existing key stay.

## Task 8: Move `claim-status` onto the snapshot

Depends on: Task 2, Task 5, Task 6

Edit `src/superclaude/cli/issue_pipeline/claim_status.py`, `src/superclaude/cli/issue_pipeline/cli.py` and `tests/issue_pipeline/test_claim_status.py`. Source sections: 3.2 (pipeline verbs), 4.4, FR-009, FR-011, FR-024, DD-3.

- `ClaimInputs` (about lines 51-60): replace `approvers` and `excluded_ids` by `policy: ApproverPolicy` (keep `trigger_label`, `approval_label`, `project_id`, `store_created_at`).
- `claim_status(issue, runner, inputs, repo, timeout_for)` (about lines 110-137) keeps its `gh.user` read (about line 119), then builds the snapshot once with `github.approver_snapshot(inputs.policy, runner, roles_timeout_for, now=...)` (add an optional keyword `roles_timeout_for: Callable[[], float | None] | None = None`, defaulting to `timeout_for`) and calls `predicates.approval_of(..., snapshot=snapshot)` (uses the Task 6 keyword). `ClaimStatus` (about lines 63-93) gains optional fields for the approver source, detail, role state and launch-account knowledge; `lines()` keeps the existing seven lines in their order and appends `approver_source`, `approver_detail`, `roles` (only when the rule is on) and `launch_account: unknown` (only when unknown) when applicable.
- `cli.py`: `_load_claim_inputs` (about lines 744-765) builds the same policy as Task 7 (static ids read with `allow_empty=config.approver_roles`, `launch_ids` from `owner_account_id`) and passes the 60 s total role-read budget helper from Task 7 to `claim_status`.

Acceptance criteria:
- `claim-status` and `approval_of` give the same approval word for the same actor and snapshot (a role-only maintainer is accepted with the rule on and readable roster, refused with the rule off, refused with an unreadable roster).
- An excluded id is refused whatever its role; the earlier gap, where the verb passed exclusions separately from the approver set, no longer exists (`ClaimInputs` has no `approvers` or `excluded_ids`).
- The first seven lines of `ClaimStatus.lines()` and their order are unchanged for existing scenarios in `tests/issue_pipeline/test_claim_status.py`; new tests cover the appended lines.
- `claim-status` with `owner_account_id` unset prints the line `launch_account: unknown`.

## Task 9: Make the watcher cycle build one snapshot per cycle and use it for approval, revalidation, retry and re-arm

Depends on: Task 2, Task 5, Task 6

Edit `src/superclaude/cli/issue_watch/cycle.py` and `tests/issue_watch/test_cycle.py`. Source sections: 3.2 (watcher cycle), DD-8, FR-006, FR-007, FR-011, FR-012, FR-013, FR-018, NFR-001, NFR-004.

- In `_Cycle.run` (about lines 740-748) keep `validate_setup(config)` but store its result as `self.static_ids` instead of `self.approvers` (the attribute is initialised in `_Cycle.__init__` at about line 609); add `self.snapshot` initialised to a roles-off `predicates.ApproverSnapshot.static(frozenset())`.
- In `_steps` (about lines 769-796) after the origin check (about lines 779-780) and before `_sweep()` (about line 781), build `self.snapshot = github.approver_snapshot(cycle policy, self.deps.runner, self._tf_shared, now=self.now())` where the policy is `approver_policy(cfg, self.static_ids, launch_ids=<self.account_id and cfg.owner_account_id, whichever are not None>)`. The snapshot is built once and lives in memory only. A failed role read does not stop the cycle: nothing here may call `_val` or `_Stop` for it, and `next_permitted_at` is not changed by it (FR-018).
- Replace the four uses of `self.approvers`: `_approve` (about lines 978-999) passes `snapshot=self.snapshot` to `approval_of`; `_revalidate` (about lines 1240-1274, call near 1261) and `_approval_still_binds` (about lines 1328-1358, call near 1344) do the same; `_rearm` (about lines 1083-1092) calls `predicates.implement_mover_check(status_events, cfg.project_id, self.snapshot)` so the exclusion list now applies to the re-arm mover. Remove the now-unused `excluded_ids=cfg.approval_excluded_ids` arguments.

Acceptance criteria:
- With `approver_roles` absent the cycle makes no role read (the `FakeRunner` records no `collaborators` argv) and every existing `test_cycle.py` scenario gives its old answer, except that an excluded id that moves an issue to Implement now yields `implement_mover_unauthorized`.
- With `approver_roles: "on"`: a role-only approver (not in the file) is accepted at the first-approval, revalidation and retry call sites in one cycle; the cycle makes exactly 2 more `gh` calls than with the rule off for one candidate (one page per filter).
- Promotion: cycle N denies an approval by actor 21 (`not_approved`); the fixture adds 21 to the maintain read; cycle N+1 accepts the same approval event with no file change. Demotion: cycle N accepts actor 22 by role; between cycles 22 leaves both reads; in cycle N+1 a new candidate approved by 22 is `not_approved`, a re-arm move by 22 is `implement_mover_unauthorized`, and the retry re-check of an entry approved by 22 gives `retry_not_attempted`.
- A role read that fails before a decision (unreadable or rate limited) records no entry and no dispatch record for the candidate, a static approver is still accepted in the same cycle, and the cycle does not stop (its conclusion reason is not `rate_limited`).
- Two repositories or hosts never share a snapshot (a snapshot built for one policy is not consulted for another), and a duplicate event replay or a crash between read and commit keeps the fail-closed answer; each has a test in `tests/issue_watch/test_cycle.py`.

## Task 10: Write the approver detail on decision lines and the once-per-cycle roster warning

Depends on: Task 3, Task 9

Edit `src/superclaude/cli/issue_watch/cycle.py` and `tests/issue_watch/test_cycle.py`. Source sections: 5 (audit changes), FR-015, FR-016, INV-020.

- Add two optional attributes to the `_Cand` dataclass (about lines 565-580): `approver_source: str | None = None` and `approver_detail: str | None = None`. In `_approve` set them from the `ApprovalResult` (accepted or denied) before raising `_Skip`; in `_rearm` set them from `implement_mover(...).verdict` before raising `_Skip`.
- `_decision` (about lines 678-701) and `_issue_line` (about lines 703-718) pass `approver_source`, `approver_detail` (and none for `role_read_kind` unless the detail is `roles_unreadable`, then the snapshot's `role_read_kind`) to `audit.decision_line`.
- `_warn` (about lines 665-676) accepts closed string fields as well as ints. After the snapshot is built in `_steps`, when the rule is `on` and `role_state` is `unreadable` or `rate_limited`, write exactly one warning line with reason `approver_roles_unreadable`, `role_read_kind` and, for `rate_limited`, `wait_s`, whether or not any candidate needs a role. No raw API text, token or roster is written.

Acceptance criteria:
- An unreadable roster with two role-only approved candidates gives two `not_approved` decision lines, each with `approver_detail` `roles_unreadable` and the read kind, and exactly one `approver_roles_unreadable` warning line.
- An unreadable roster in a cycle with no candidate still writes one warning line with its `role_read_kind`.
- A rate-limited roster read with `Retry-After: 120` writes one warning line with `role_read_kind` `rate_limited` and `wait_s` 120, and `next_permitted_at` in the store document is unchanged.
- An accepted role approval's decision line carries `approver_source` `role`; an accepted static approval carries `static`; an excluded actor's denial carries `approver_detail` `excluded`.
- With the rule off no warning line is written and decision lines carry `approver_source` and `approver_detail` only.

## Task 11: Remove the legacy `approvers` parameters from `approval_of` and `implement_mover_check`

Depends on: Task 8, Task 9

Edit `src/superclaude/cli/issue_watch/predicates.py`, `tests/issue_watch/test_predicates.py` and `tests/issue_watch/test_github.py`. Source sections: DD-4, FR-003, FR-006, FR-007.

Remove the transitional keywords `approvers` and `excluded_ids` from `approval_of` and the collection form of the third argument of `implement_mover_check`, so `snapshot` is required in both. Change the `decide()` helper in `tests/issue_watch/test_predicates.py` (about line 91) to pass `snapshot=ApproverSnapshot.static({APPROVER_ID})`, update the direct callers at about lines 103 and 232 and the mover matrix at about lines 776 and 780, and the call in `tests/issue_watch/test_github.py` (about line 1538).

Acceptance criteria:
- `grep -rn "approvers=" src/superclaude/cli/issue_watch src/superclaude/cli/issue_pipeline` finds no keyword argument named `approvers` passed to `approval_of`, and no `excluded_ids=` passed to it.
- `approval_of` and `implement_mover_check` called without a snapshot raise `TypeError`.
- The whole of `tests/issue_watch` and `tests/issue_pipeline` passes, including every existing predicate case through the new `decide()`.

## Phase 4: Operator surface and generator

## Task 12: Add `cycle.roster_report` and the `check-config --roles` flag with the new report lines

Depends on: Task 2, Task 5

Edit `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/cli.py` and `tests/issue_watch/test_cli.py`. Source sections: 3.2 (check-config), DD-9, DD-12, FR-005, FR-017, FR-022, FR-023, INV-007, INV-011.

- `cycle.roster_report(config, static_ids, runner, timeout_for, *, read: bool) -> list[str]` returns the operator lines and writes nothing. `cli.py` may import `cycle` but not `github` or `predicates` (module boundary rule), so all GitHub and predicate work happens inside `cycle.py`.
- With `read` false it returns `approvers_file static_ids: <n>`, `approver_roles: off|on` and no GitHub call. With `read` true it builds the policy (launch ids from `owner_account_id` only) and a snapshot, then adds one of `approver_roles_read: readable (<n> holders)`, `approver_roles_read: unreadable (<kind>)`, `approver_roles_read: token cannot list`; `approvers_file_ids_without_role: <count>` followed by one `approvers_file_id_without_role: <id>` line per static id that holds no current role (`approvers_file_ids_without_role: unknown` plus the read kind when the roster is unreadable, never a count of 0); the transition report `approver_gains_authority: <id>` and `approver_loses_authority: <id>` lines with the two counts, comparing the authority set with the rule off (static ids minus exclusions) against the set with the rule on, or `transition: incomplete` with the read kind when the read failed; `warning: no_approver_evidence` when the static list is empty and the roster is unreadable or yields no holder after exclusions and the launch-account rule; `warning: approver_roles_on_unreadable` when the key is `on` and the report is not `readable`; `warning: owner_account_id_unset` when the key is `on` and `owner_account_id` is unset; and `launch_account: unknown` when it is unset.
- `check_config_command` (about lines 223-247 of `cli.py`) gains `--roles` (flag, default off). It reads the roster when the flag is given or `config.approver_roles` is true; otherwise it makes no GitHub call. The line `approvers_file entries: <n>` becomes `approvers_file static_ids: <n>`; the warning keeps its token and gains its path: `warning: approver_is_launch_account (static_list)` when the launch account is in the file and not excluded, and `(role_opt_in)` when `approval_launch_account_allowed` is true. It uses `cycle.validate_setup` and `cycle.approvers_summary(..., allow_empty=config.approver_roles)` so a comment-only file passes with the rule on. Exit code stays 0 for a valid config whatever the read says. Rename any local variable named `approvers` in these paths to `static_ids`.

Acceptance criteria:
- A legacy file {11, 99} with role set {11}: with `--roles` the output has `approvers_file_ids_without_role: 1` and `approvers_file_id_without_role: 99`; with an unreadable roster it has `approvers_file_ids_without_role: unknown` and the kind.
- File {11, 99}, roster {11, 12, 13}, excluded {13}: the output has `approver_gains_authority: 12` and no line for 13 or 99; with an unreadable roster it prints `transition: incomplete`.
- A comment-only file with `approver_roles: "on"` and a readable roster exits 0 and prints `approvers_file static_ids: 0`; the same file with the key absent exits with `approvers_invalid` as today; an empty file with the key `on` and an unreadable roster prints `warning: no_approver_evidence`.
- Without `--roles` and with the key absent `check-config` makes no `gh` call (a `FakeRunner` with an empty script records none). The line pinned at `tests/issue_watch/test_cli.py:373` is updated to the new wording.
- A plain HTTP 403 on the list read prints `approver_roles_read: token cannot list` and the exit code is 0.

## Task 13: Print the same roster and launch-account lines in the first run

Depends on: Task 12

Edit `src/superclaude/cli/issue_watch/first_run.py` and `tests/issue_watch/test_first_run.py`. Source sections: FR-017, FR-023, DD-9, DD-12.

At the config step (about lines 230-245) keep `cycle.validate_setup(config)` and replace the inline launch-account test with `cycle.roster_report(config, static_ids, runner, <timeout>, read=config.approver_roles)` using the `runner` the function already holds, appending its lines to the report `lines` list; the launch-account warning text and path are the ones of Task 12. When the key is off print `approver_roles: off`. The first run writes nothing new and makes no role read when the key is off.

Acceptance criteria:
- With the rule off, the first-run report differs from today's only in the renamed count wording and the `approver_roles: off` line, and no role read occurs (empty-script `FakeRunner` records none).
- With the rule on, the report contains the roster line and the gains and loses lines from a scripted roster reply, and `warning: approver_is_launch_account (static_list)` when the launch account is hand-listed.
- Every existing test in `tests/issue_watch/test_first_run.py` passes after updating only the wording lines named above.

## Task 14: Stop the generator reading maintainers, write `approver_roles: "on"`, and drop the old reason texts

Depends on: Task 2

Edit `src/superclaude/cli/issue_watch/generate.py`, `src/superclaude/cli/issue_watch/dispatch.py`, `tests/issue_watch/test_generate.py`, `tests/issue_watch/test_security_invariants.py` and `tests/issue_watch/test_dispatch.py`. Source sections: 6 (rows 5 and 6), FR-014, FR-020, FR-022, owner decisions 4 and 6.

- In `ensure_config` (about lines 196-288) remove the maintainer union (about lines 239-242) and the helpers `argv_maintainers` (about lines 117-126) and `_maintainers` (about lines 172-179). Keep the fixed-login id reads and `approvers.discard(account)` (the generated file never holds the launch account). Remove the `no_approvers` skip (about lines 246-247). The approvers file holds the sorted fixed-login ids, or one comment line (`# approvers for the issue watcher`) when none remain. Add `"approver_roles": "on"` to the generated config (about lines 250-259; `enabled` stays false). Validate with `cycle.validate_approvers(approvers_path, allow_empty=True)` (about line 273).
- Keep the exclusive-create writes and the skips when the config or approvers file exists (about lines 211-214): an existing file is never overwritten, rewritten or deleted.
- In `dispatch.py` remove the reason texts for `maintainers_read_failed` and `no_approvers` (about lines 91-92) and make sure no other reference to either remains.

Acceptance criteria:
- Generation makes no `collaborators` call (the `FakeRunner` script has no such argv and `unexpected` stays empty) and produces a config holding `approver_roles: "on"` and `enabled: false` that `cycle.load_config` accepts.
- Generation with fixed logins equal to only the launch account produces a comment-only approvers file and a valid config; `cycle.validate_setup` accepts it.
- Running generation when the approvers file already exists leaves the file's bytes, mode and mtime unchanged and returns the reason `approvers_file_exists`.
- `grep -rn "maintainers_read_failed\|no_approvers\|argv_maintainers" src tests` finds no remaining reference; the tests that listed the generator argv builders (`tests/issue_watch/test_security_invariants.py` near lines 1136-1164) and the dispatch reason table are updated.

## Phase 5: Cross-consumer parity and documentation

## Task 15: Add the cross-consumer parity matrix and the single-membership-path scan

Depends on: Task 7, Task 8, Task 9, Task 11, Task 13

Create `tests/issue_pipeline/test_membership_parity.py` and `tests/issue_watch/test_membership_single_path.py`. Source sections: 8 (T-PAR table, T-ONE), FR-003, AC-003.1, AC-008.1, AC-009.1.

- The parity test builds one roles-on, readable snapshot (`owner_account_id` 1 as launch account, excluded {9}) and runs this actor table through `predicates.approval_of`, `predicates.implement_mover`, the `stage_predicates` label channel, the comment channel and `claim_status` (scripted `FakeRunner`), asserting the same allow or deny and the same verdict reason: 11 static only gives allowed with source `static`; 12 maintain gives allowed `role`; 13 admin gives allowed `role`; 14 with role name `write` gives `not_member`; 9 static and admin gives `excluded`; 1 launch account with admin and not listed gives `launch_account`; 1 hand-listed gives allowed `static`; ids `True`, 0, -5 and `None` give `invalid_actor`; 12 with an unreadable roster gives `roles_unreadable`; 11 with an unreadable roster gives allowed `static`; 12 with the rule off gives `not_member`. Bots and deleted actors are refused by each consumer's own type checks before the verdict.
- The scan test parses every module under `src/superclaude/cli/issue_watch/` and `src/superclaude/cli/issue_pipeline/` with `ast` and fails on a comparison `x in approvers` and on a subtraction whose right operand is `config.approval_excluded_ids` anywhere except `predicates.py`. Prove it fails on a synthetic source, as `tests/issue_watch/test_module_boundaries.py` does. It is a heuristic guard.

Acceptance criteria:
- The parity test passes for every row and fails if any one consumer is changed to keep a private membership test (demonstrated by a synthetic negative in the scan test).
- The scan finds nothing in the current tree and fails on the synthetic sources `if actor in approvers:` and `ids = file_ids - config.approval_excluded_ids`.
- The whole of `tests/issue_watch` and `tests/issue_pipeline` and `make lint` pass.

## Task 16: Update the runbook and the design documents for the new rule

Depends on: Task 12, Task 14

Edit `docs/designs/issue-watcher-setup.md` (section 3 about lines 107-122, risk R10 about line 763, R19 about line 772, follow-up FU-9 about line 802, the reason tables about lines 388 and 409), `docs/designs/issue-watcher.md` (the launch-account warning text near line 979, and every place it describes `approval_of` taking an approver set or `validate_approvers` refusing an empty file), `docs/designs/issue-watcher-status-pipelines.md` (where it describes `approval_of` and `implement_mover_check`, which now take a snapshot and honour the exclusion list) and `docs/designs/issue-watcher-zero-setup-coder-handoff.md` only where it repeats the generator's maintainer read. Source sections: FR-019, AC-019.1, AC-019.2, section 10 (rollout), owner decisions.

State the rule: role holders always approve; the approvers file is an additional static list; exclusions win; the launch account does not approve through its role unless hand-listed or `approval_launch_account_allowed` is true. Name the two list reads, the fail-closed rule, the staleness bound (one cron period plus 240 s) and the cost (2 extra calls per cycle, at most 10). Mark R10 closed for role holders (a generated file that still holds a demoted person's id is the remaining residue, tracked by issue 1138) and re-scope FU-9 to the token check. Document the activation procedure in order: install the code on every host first, run `check-config --roles`, read the roster and transition reports, then set `approver_roles` to `on`; and the rollback: set it to `off`. Record the accepted gap that a stored plan approval row still releases a worker after its approver is demoted (owner decision 5; no issue is filed for it by the owner's choice). Record the 2026-12-03 read-only check in the rollout gates: gate U-3 confirmed once for the host's `gh` credential, U-2 and U-1 observed on one organization repository, U-7 limit 5000 per hour, and the still-open gates U-4, U-5, U-6, U-8 and U-9, each with the date and the exact scope of what was checked. Update the reason tables for the new warning `approver_roles_unreadable` and the removed generator reasons.

Acceptance criteria:
- The setup runbook contains the two read filters, the fail-closed sentence, the activation order and the rollback step, and no longer says the generator reads maintainers.
- Every docs test that pins these documents passes (run the whole suite; find them by running it), and no reference to `maintainers_read_failed` or `no_approvers` remains in the docs.
- The launch-account warning text matches the output wording of Task 12.
