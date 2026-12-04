# Reviewer 2 brief (qa): issue 753 plan, pre-execution

## T1 card excerpt

You are reviewer persona **qa** auditing a PLAN before it runs (UC-1, pre-execution). Focus: coverage and acceptance checks: can each acceptance criterion actually pass with the interfaces the plan defines, is every required test owned by a task, and is any required behaviour or operator output absent. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Audit the supplied hunks and read the cited files yourself (Read, Grep, Glob only; you cannot run anything and must not write any file). Return one card in this order: a one-line verdict **PASS** or **FAIL** (binary); a section "Verification of the first review's blocking findings" saying for each of F-01, F-02, FR-024 keys, invalid-id parity rows and the status roster warning whether the new plan text really fixes it and why; a section "New findings" with one entry each, giving: id, grade (Blocking (Decision) or Blocking (Missing) or Blocking (Safety) or Medium or Note), the plan line(s) and the code or spec line(s) that prove it, the consequence, and a one-sentence fix naming the task. Grade by consequence: a finding is blocking only when correcting it changes a named decision, acceptance check or number the plan rests on (Decision), a required behaviour or step is absent in substance (Missing), or following the plan would widen approval authority, lose data or break a safety boundary (Safety). Real defects that nothing named rests on are Medium; wording or label slips are Notes. Every finding needs a real file:line citation or an [INFERRED] tag; findings you cannot tag either way are dropped. A zero-finding verdict is valid only if you state what you checked. End with a line reviewer_model_self_report: followed by the model you are running as.

Verbatim excerpt of the T1 card follows.

#### Summary

The plan keeps the sound structure of the first one (expand, migrate, contract; every task inside the import-graph rule; `release.py` untouched) and folds the old Task 11 into Task 6, so there is no transitional keyword. Each of the five earlier blockers now has a named task and a check:

- Kind words outside the closed set: a `_ROLE_KINDS` table in Task 5 (`plan:105`) maps `timeout` and `transient` to `gh_timeout`, `scope_missing` and `failed` to `failed`, and `_NO_CALL` (`budget_exhausted`) to itself, with a test over every Reply kind (`plan:115`). The code facts hold: `classify` returns `timeout`, `transient`, `scope_missing` (`src/superclaude/cli/issue_watch/github.py:489-507`) and `_NO_CALL` has kind `budget_exhausted` (`github.py:725`).
- No header path: Task 4 adds `--include` before `--jq` and an `include_headers` parameter to `_rest_read` (`plan:88-89`); `Retry-After` reaches `Read.retry_after_s` through `_failed` (`github.py:717-718`) once `--include` is in argv (`github.py:517-535`). Gate U-10 (does `--include` combine with `--jq`) is open and fails closed.
- FR-024 keys: Tasks 7 and 8 now use `approver_role_state`, `approver_evidence_read_at`, `role_read_kind`, `launch_account` and `approver_evidence: verb_snapshot` (`plan:147`, `plan:165`), the keys of `merged-requirements.md:405-412`.
- Invalid-id rows: the mover judges the actor through `verdict` (Task 6) and Task 14 feeds `True`, 0, -5 and `None` as typed inputs, with `claim_status` asserted to refuse them at parse (`plan:274`; `github.py:657-660`, `github.py:852-855`).
- Roster warning on `status`: Task 10 adds `approver_roles_warning` to `status_report` with a pending-then-last-cycle rule (`plan:202`; `cycle.py:1864-1967`).

Counts for this card: BLOCKING 0, MEDIUM 3, NOTE 3. I found no defect I would grade blocking, but the reviewers should test the three Medium points below, because two of them touch new interfaces that no code has yet.

#### Coverage (from the matrix)

| Field | Value |
|---|---|
| parsed_count | 8 (R-1 to R-8; R-2 dropped by owner decision 5) |
| inferred_count | 131 (121 live) |
| coverage_pct (parsed only) | 0.1429 |
| coverage_pct_union | 0.8828 (below the 0.90 floor, so the card reviews the unmapped rows by hand) |
| unmapped_requirements_union | R-1, R-3, R-4, R-6, R-7, R-8 and INF-002, 003, 004, 013, 029, 034, 074, 078, 108 |
| S_scope / S_domains | 15 tasks / 3 (code, tests, docs) |
| S_dev_density | 0.1172 |
| coverage_degraded | parsed-sparse (131 inferred is more than 8 parsed) |

The unmapped parsed rows R-1, R-3, R-4, R-6 to R-8 are design-versus-requirements deviation rows (`spec:412-419`) whose content is carried by the tasks that build the design (Tasks 1, 3, 11, 5, 9); I checked R-1, R-3 and R-4 by hand against Tasks 1, 3 and 11. INF-002 and INF-003 quote the stale part-2 sentence that forbids the collaborator check, which part 3 supersedes (`spec:437`), so they are intentionally unmapped. INF-013, INF-029, INF-034 and INF-078 are Part 2 sentences about phase 0 fixture collection and the "five" rollout steps that the plan covers only in prose (`plan:21`, `plan:288`) [INFERRED].

#### Findings

##### MEDIUM

- M1. Task 11 builds `bounded_timeout_for(timeout_for, clock.now, ...)` from `cycle.SystemClock()` (`plan:223`), but `first_run` (Task 12, `plan:236-247`) names only `<timeout>` for its call, so the first run has no stated clock or timeout source for the roster read. Task 12 says "using the `runner` the function already holds" and nothing about time. Consumer: `roster_report(..., read=True)` from `first_run`. [INFERRED: I did not read `first_run.py` for an existing timeout parameter this run.]
- M2. Task 9 raises `_Transient` from `_revalidate` when the verdict detail is `roles_unreadable` (`plan:181`). `_revalidate` is also called by `_launch` for a first launch; the plan argues `_approve` has already denied such a candidate with the same snapshot, so the branch is unreachable there. That argument holds only while the snapshot is built once per cycle (`plan:180`); a test for the first-launch path with an unreadable roster is not listed in Task 9's checks (`plan:185-191`). Consumer: the first-launch path in `cycle.py` `_launch`. [INFERRED]
- M3. Task 4 says `_failed` "keeps recovering `Retry-After` from the reply" once the header block is split (`plan:89`), but `classify(..., include_headers=True)` is applied for every reply kind (`github.py:482-508`), including a failing reply whose stdout holds headers but whose JSON body is an error object; Task 5's check for the 429 and the 403 in the `--include` layout (`plan:115`) covers it, but Task 4's own acceptance (`plan:95`) tests only a "failing reply of that layout" without naming the status line. The behaviour for an error reply that carries no header block (stdout empty) is not stated: `_g1_header` returns None, so `wait_s` falls to 3600, which Task 5 does state (`plan:115`).

##### NOTE

- N1. Task 5 says a failed read "makes at most `PAGE_CAP` calls" (`plan:103`); with two reads of five pages the complete-read maximum is 10 and a failure in the first read stops at 5, which is what it says, but the maintain-then-admin order is not stated as "second read does not start after the first fails".
- N2. Task 14 depends on Task 12 for the scan (`plan:269`) but the scan's own text says it covers "every module"; Task 15 (docs) is not in its scope, which is right.
- N3. Task 15's acceptance names six doc lines (`plan:292`) that the first review found; line numbers can drift. The plan says "read and none still describes the old rule", which is the right wording.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-03T13:14:39Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753

Plan under review: `.dev/tasks/to-do/TASK-WF-approverRoles-20261203-141304/TASK-WF-approverRoles-20261203-141304.md` (cited as plan:N). Source it was built from: `.dev/tasks/to-do/TASK-WF-approverRoles-20261203-141304/source.md` (cited as spec:N). The first plan failed with five blocking findings; part 3 of the source (spec:433-460) lists them and the required fixes. Code paths below are repo-relative; bare names (github.py, cycle.py, audit.py, predicates.py, cli.py) are under `src/superclaude/cli/issue_watch/`, and P/ is `src/superclaude/cli/issue_pipeline/`. Read any cited range before relying on it. The collaborator-listing check was run once on 2026-12-03 with the owner's go (plan:21); do not ask for another.

### src/superclaude/cli/issue_watch/github.py:482-508

```python
def classify(result: CommandResult, *, include_headers: bool = False) -> Reply:
    """Map one runner result to a ``Reply`` (design table 8.2, rows in order).

    ``include_headers`` is True only for G1, whose JSON follows the header
    block. There is no exit-code rule beyond exit 0 (DF-37); a spawn error has
    no output and falls to ``failed``.
    """
    if result.timed_out:
        return Reply("timeout", result, None)
    body = _body(result, include_headers)
    if result.returncode == 0:
        ok, value = _parse_json(body)
        return Reply("ok", result, value) if ok else Reply("non_json", result, None)
    stderr = result.stderr
    types = _graphql_error_types(body)
    if _any_in("auth_stderr", stderr):
        return Reply("auth_failed", result, None)
    if types & set(GH_ERROR_SIGNS["scope_types"]) or _any_in("scope_stderr", stderr):
        return Reply("scope_missing", result, None)
    rate_text = any(s in stderr.lower() for s in GH_ERROR_SIGNS["rate_text_stderr"])
    if (_any_in("rate_status_stderr", stderr) and rate_text) or types & set(
        GH_ERROR_SIGNS["rate_types"]
    ):
        return Reply("rate_limited", result, None)
    if any(re.search(p, stderr) for p in GH_ERROR_SIGNS["transient_stderr_re"]):
        return Reply("transient", result, None)
    return Reply("failed", result, None)
```

### src/superclaude/cli/issue_watch/github.py:517-535

```python
def _g1_header(result: CommandResult, name: str) -> str | None:
    """Return header ``name`` of a G1 (``--include``) result, else None."""
    if "--include" not in result.argv:
        return None
    split = _split_include(result.stdout)
    return None if split is None else split[0].get(name)


def _header_int(result: CommandResult, name: str) -> int | None:
    """Return a G1 header as a non-negative ``int``, or None when unparseable."""
    value = _g1_header(result, name)
    if value is None or not re.fullmatch(r"[0-9]+", value):
        return None
    return int(value)


def retry_after(result: CommandResult) -> int | None:
    """Return the ``Retry-After`` seconds of a G1 result, or None when absent."""
    return _header_int(result, "retry-after")
```

### src/superclaude/cli/issue_watch/github.py:604-633

```python
class Read:
    """The result of one typed read.

    ``value`` is the parsed data, ``reason`` the skip reason (None when read),
    ``kind`` the ``Reply`` kind and ``retry_after_s`` a G1 ``Retry-After`` value.
    """

    value: object
    reason: str | None = None
    kind: str = "ok"
    retry_after_s: int | None = None


# --- typed reads: shared machinery (design 8.2, DF-18, DF-19) ----------------
# A failed read has ``value`` None. Its ``kind`` is the ``Reply`` kind, or
# ``non_json`` (an ok reply of the wrong shape), ``incomplete`` (page cap,
# repeated id or cursor), ``budget_exhausted`` (no call made) and, for
# discovery only, ``truncated`` or ``discovery_duplicate``.

DISCOVERY_BOUND = 100
"""Discovery results at or above this count fail closed (FR-004)."""

_SHARED_REASONS = {
    "timeout": "gh_timeout",
    "transient": "gh_timeout",
    "non_json": "gh_non_json",
    "rate_limited": "rate_limited",
    "scope_missing": "project_read_failed",
}
"""Cycle reason of a failed G1 or G2 reply; anything else is ``gh_auth_failed``."""
```

### src/superclaude/cli/issue_watch/github.py:694-765

```python
def _call(
    runner: Runner,
    budget: CallBudget | None,
    timeout_for: Callable[[], float | None],
    argv: list[str],
    *,
    reserved: bool = False,
    include_headers: bool = False,
) -> Reply | None:
    """Spend one call, then run ``argv``; None when no call may start.

    ``budget`` is None for the shared calls G1 and G2, which the cycle counts
    with ``CallBudget.spend_shared``.
    """
    timeout = timeout_for()
    if timeout is None:
        return None
    if budget is not None and not budget.spend(reserved):
        return None
    result = runner.run(argv, timeout)
    return classify(result, include_headers=include_headers)


def _failed(reply: Reply, reason: str) -> Read:
    return Read(None, reason, reply.kind, retry_after(reply.result))


def _shared_failed(reply: Reply) -> Read:
    return _failed(reply, _SHARED_REASONS.get(reply.kind, "gh_auth_failed"))


_NO_CALL = Read(None, "budget_exhausted", "budget_exhausted")
_SHARED_NO_CALL = Read(None, "gh_timeout", "timeout")


def _rest_read(
    runner: Runner,
    budget: CallBudget,
    timeout_for: Callable[[], float | None],
    argv_for_page: Callable[[int], list[str]],
    parse: Callable[[dict], object | None],
    unreadable: str,
    incomplete: str,
    reserved: bool,
) -> Read:
    """Page a G3 or G4 read (design 8.2 table, DF-19); ``parse`` None drops an item."""
    values: list[object] = []
    seen: set[int] = set()
    for page in range(1, PAGE_CAP + 1):
        reply = _call(
            runner, budget, timeout_for, argv_for_page(page), reserved=reserved
        )
        if reply is None:
            return _NO_CALL
        if reply.kind != "ok":
            return _failed(reply, unreadable)
        try:
            items = _list(reply.payload)
            _check(len(items) <= PAGE_SIZE)
            for item in items:
                item_id = _pos_int(_obj(item).get("id"))
                if item_id in seen:
                    return Read(None, incomplete, "incomplete")
                seen.add(item_id)
                parsed = parse(item)
                if parsed is not None:
                    values.append(parsed)
        except _Malformed:
            return Read(None, unreadable, "non_json")
        if len(items) < PAGE_SIZE:
            return Read(tuple(values))
    return Read(None, incomplete, "incomplete")
```

### src/superclaude/cli/issue_watch/cycle.py:1240-1280

```python
    def _revalidate(self, c: _Cand) -> predicates.ProjectItem:
        """FR-011: G7, G3' and G6' with the 3 reserved calls.

        Returns the live Project item the re-read confirmed: the Status and
        Pipeline must equal the ones examined (``revalidation_failed``).
        """
        d, cfg = self.deps, self.deps.config
        snap: predicates.IssueSnapshot = self._rv(  # type: ignore[assignment]
            github.reread(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
        )
        if (
            snap.state.lower() != "open"
            or cfg.trigger_label not in snap.labels
            or cfg.approval_label not in snap.labels
        ):
            raise _Skip("revalidation_failed")
        owned, why = predicates.is_intended_owner(snap.assignees, self.login or "")
        if not owned:
            raise _Skip(why or "assigned_other")
        assert self.doc is not None and c.approval is not None
        events = self._events(c.n, reserved=True)
        again = predicates.approval_of(
            events,  # type: ignore[arg-type]
            labels_now=snap.labels,
            trigger_label=cfg.trigger_label,
            approval_label=cfg.approval_label,
            approvers=self.approvers,
            store_created_at=self.doc.created_at,
            excluded_ids=cfg.approval_excluded_ids,
        )
        # A voided approval, or a newer approval event (edits are not re-read), fails.
        if (
            not again.approved
            or again.approval_event_id != c.approval.approval_event_id
        ):
            raise _Skip("revalidation_failed")
        items = self._rv(
            github.project_items(
                d.runner, self.budget, c.n, self._tf, reserved=True, repo=cfg.repo
            )
        )
```

### src/superclaude/cli/issue_watch/cycle.py:1328-1366

```python
    def _approval_still_binds(self, c: _Cand, approved_at: datetime) -> str | None:
        """Read edits and events now; the reason to close the allowance, or None.

        A withdrawn or replaced approval, a trigger or approval label taken off
        (the labels present come from these events, not a fixed set), or an edit
        by someone else after ``approved_at``. A failed read raises (defers).
        """
        d, cfg = self.deps, self.deps.config
        assert self.doc is not None and c.approval is not None
        edits = self._val(
            github.edits(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
        )
        events = self._events(c.n)
        labels_now = _labels_after(events, (cfg.trigger_label, cfg.approval_label))
        if cfg.trigger_label not in labels_now:
            return "retry_not_attempted"
        again = predicates.approval_of(
            events,
            labels_now=labels_now,
            trigger_label=cfg.trigger_label,
            approval_label=cfg.approval_label,
            approvers=self.approvers,
            store_created_at=self.doc.created_at,
            excluded_ids=cfg.approval_excluded_ids,
        )
        if (
            not again.approved
            or again.approval_event_id != c.approval.approval_event_id
            or again.approver_id != c.approval.approver_id
        ):
            return "retry_not_attempted"
        if (
            predicates.unchanged_since(
                approved_at,
                edits,  # type: ignore[arg-type]
                events,
                own_login=self.login or "",
            )
            is not None
```

### src/superclaude/cli/issue_watch/cycle.py:1525-1531

```python
            try:
                self._issue_line(c, *self._replay(c))
            except _Skip as skip:
                self._issue_line(c, skip.reason)
            except _Transient:
                pass  # a transient re-read defers with no write and no line
            return  # D-2: one revalidation per cycle, whatever the result
```

### src/superclaude/cli/issue_watch/cycle.py:1560-1578

```python
            self.would_retry = True
            self.halt = True  # as a dry-run candidate launch does: no fresh launch
            return "retry_due", None
        orca = self._find_orca_or_skip()  # step 2
        try:
            item = self._revalidate(c)  # step 3
        except _Skip as skip:
            if skip.reason in _DEFINITE_NO:
                return self._close_unspent(c, "retry_not_attempted")
            raise
        # Step 4: the approval binds the content. A body, comment or title change
        # after approved_at is a definite no (``/sc:issue --claim`` would read it).
        # Unreserved reads: a transient or budget failure defers, no store write.
        approved_at = c.approval.approved_at if c.approval is not None else None
        if approved_at is None:
            return self._close_unspent(c, "retry_not_attempted")
        closed = self._approval_still_binds(c, approved_at)
        if closed is not None:
            return self._close_unspent(c, closed)
```

### src/superclaude/cli/issue_watch/cycle.py:1841-1861

```python
def _last_skip_reasons(log: audit.AuditLog | None) -> dict[int, str]:
    """Issue number to the reason of its newest ``skip`` decision in the audit tail.

    Read-only; an unreadable tail reads as none (same errors as ``_streak_for``).
    """
    if log is None:
        return {}
    try:
        tail = log.read_tail()
    except (OSError, ValueError, RecursionError):
        return {}
    out: dict[int, str] = {}
    for item in tail.lines:  # oldest first, so a later line wins
        reason, issue = item.get("reason"), item.get("issue")
        if (
            item.get("kind") == "decision"
            and type(issue) is int
            and audit.REASON_TABLE.get(reason, ("",))[0] == "skip"
        ):
            out[issue] = reason
    return out
```

### src/superclaude/cli/issue_watch/cycle.py:1953-1967

```python
    if pending_items:  # D-11: the issue's last skip reason in the audit tail
        skips = _last_skip_reasons(audit)
        for n, item in pending_items.items():
            item["retry_reason"] = skips.get(n)
    return {
        "healthy": age is not None and age <= HEALTH_AGE_S,
        "last_completed_cycle_age_seconds": age,
        "disabled_since": None if since is None else format_utc(since),
        "next_permitted_at": None if next_at is None else format_utc(next_at),
        "counts": counts,
        "day_cap_used": record.day_cap_count(doc, now),
        "stale": stale,
        "retry": retry,
        "cycle_streak": _streak_for(audit).as_json(),
    }
```

### src/superclaude/cli/issue_watch/predicates.py:382-405

```python
def implement_mover_check(
    events: Iterable[StatusEvent], project_id: str, approvers: Collection[int]
) -> str | None:
    """None when the move that re-arms an issue was an approver's, else the reason.

    Only the Status changes of the configured Project count. The newest of them by
    ``created_at`` decides (a later position in ``events`` wins a tie), and the move
    is authorized only when it is to ``Implement``, was not automated, and its actor
    is a ``User`` with a ``databaseId`` on the approver allow-list. No event for the
    Project, a newest event that is not a move to Implement, a bot, a deleted actor,
    an automated move and a non-approver all give ``implement_mover_unauthorized``.
    """
    newest = _newest_project_status_event(events, project_id)
    if (
        project_id
        and newest is not None
        and newest.status == "Implement"
        and not newest.automated
        and newest.actor_type == "User"
        and newest.actor_id > 0
        and newest.actor_id in approvers
    ):
        return None
    return IMPLEMENT_MOVER_UNAUTHORIZED
```

### src/superclaude/cli/issue_pipeline/claim_status.py:63-137

```python
@dataclass(frozen=True)
class ClaimStatus:
    issue: int
    approval: str
    assignee: str
    labels: str
    edited_since_approval: str
    status: str
    state: str = "open"

    @property
    def ok(self) -> bool:
        """True when the five gates hold; the Status never decides."""
        return (
            self.approval == ACCEPTED
            and self.assignee == "own"
            and self.labels == "ok"
            and self.edited_since_approval == "no"
            and self.state == "open"
        )

    def lines(self) -> list[str]:
        return [
            f"issue: {self.issue}",
            f"approval: {self.approval}",
            f"assignee: {self.assignee}",
            f"labels: {self.labels}",
            f"edited_since_approval: {self.edited_since_approval}",
            f"state: {self.state}",
            f"status: {self.status}",
        ]


def _value(read: gh.Read) -> object:
    if read.value is None:
        raise ClaimRefused(read.reason)
    return read.value


def _labels_word(trigger_present: bool, approval_present: bool) -> str:
    if trigger_present and approval_present:
        return "ok"
    if approval_present:
        return "missing_trigger"
    return "missing_approval" if trigger_present else "missing_both"


def claim_status(
    issue: int,
    runner: Runner,
    inputs: ClaimInputs,
    repo: str,
    timeout_for: Callable[[], float | None],
) -> ClaimStatus:
    """Read the issue and return its closed claim-time status; raises ``ClaimRefused``."""
    budget = gh.CallBudget()
    login = _value(gh.user(runner, timeout_for)).login  # type: ignore[attr-defined]
    snap: predicates.IssueSnapshot = _value(  # type: ignore[assignment]
        gh.reread(runner, budget, issue, timeout_for, repo=repo)
    )
    label_events = _value(gh.events(runner, budget, issue, timeout_for, repo=repo))
    field_events = _value(
        gh.approval_events(runner, budget, issue, timeout_for, repo=repo)
    )
    events = predicates.merge_approval_events(label_events, field_events)  # type: ignore[arg-type]
    labels_now = predicates.with_approval_field(snap.labels, events)
    approval = predicates.approval_of(
        events,
        labels_now=labels_now,
        trigger_label=inputs.trigger_label,
        approval_label=inputs.approval_label,
        approvers=inputs.approvers,
        store_created_at=inputs.store_created_at,
        excluded_ids=inputs.excluded_ids,
    )
```

### src/superclaude/cli/issue_watch/cli.py:198-247

```python
@issue_watch_group.command("status")
@click.option("--json", "as_json", is_flag=True, help="Print the report as JSON.")
@_config_option
def status_command(as_json: bool, config_path: Path) -> None:
    """Report health, counts, stale entries and retry commands (read-only)."""
    config = _load_config(config_path, platform=False)
    clock = cycle.SystemClock()
    try:
        report = cycle.status_report(
            FileStore(config.state_dir), audit.AuditLog(config.state_dir), clock.now()
        )
    except StoreError as exc:
        click.echo(f"issue-watch: {exc.reason}", err=True)
        sys.exit(_EXIT_STORE)
    if as_json:
        click.echo(json.dumps(report, indent=2, sort_keys=True))
    else:
        _print_status(report)
    sys.exit(
        _EXIT_UNHEALTHY
        if not report["healthy"] or report["cycle_streak"]["alert"]
        else 0
    )


@issue_watch_group.command("check-config")
@_config_option
def check_config_command(config_path: Path) -> None:
    """Validate the configuration, worktree and approvers file; write nothing."""
    config = _load_config(config_path)
    try:
        cycle.validate_setup(config)
        mtime, count = cycle.approvers_summary(config.approvers_file)
    except cycle.ConfigError as exc:
        _config_exit(exc)
    click.echo("configuration is valid")
    click.echo(f"state_dir: {config.state_dir}")
    click.echo(f"approvers_file mtime: {mtime}")
    click.echo(f"approvers_file entries: {count}")
    # The launch account is also an approver: its own approval would count (R33).
    # Setting approval_excluded_ids in the configuration excludes it.
    try:
        approvers = cycle.validate_approvers(config.approvers_file)
    except cycle.ConfigError as exc:
        _config_exit(exc)
    if (
        config.owner_account_id in approvers
        and config.owner_account_id not in config.approval_excluded_ids
    ):
        click.echo("warning: approver_is_launch_account")
```

### src/superclaude/cli/issue_watch/launch.py:105-108

```python
"""Orca's error code for a launch whose reply was lost (C16, UNVERIFIED)."""

AUTO_RETRY_ALLOWED = False
"""The retry gate (W11): while False the cycle never replays an ``unknown`` launch.
```

### tests/issue_watch/conftest.py:56-111

```python
class FakeClock:
    """A clock that only moves when ``advance`` is called (no sleeping)."""

    def __init__(self, now: datetime, mono: float = 0.0) -> None:
        if now.tzinfo is None:
            now = now.replace(tzinfo=timezone.utc)
        self._now = now
        self._mono = float(mono)

    def now(self) -> datetime:
        """Return the current UTC time."""
        return self._now

    def monotonic(self) -> float:
        """Return the monotonic reading in seconds."""
        return self._mono

    def advance(self, seconds: float) -> None:
        """Move both readings forward by ``seconds``."""
        self._now = self._now + timedelta(seconds=seconds)
        self._mono += float(seconds)


class FakeRunner:
    """A ``Runner`` that answers from a script and records every call.

    The script maps a full argv tuple to a ``CommandResult`` or to a callable
    ``(argv, cwd) -> CommandResult``. An argv missing from the script gets
    return code 99 and is added to ``unexpected``. ``timeouts`` holds the
    ``timeout`` of every call, in call order, so a test can show which value
    reached the runner.
    """

    def __init__(self, script: Script | None = None) -> None:
        self.script: Script = dict(script or {})
        self.calls: list[tuple[tuple[str, ...], str | None]] = []
        self.timeouts: list[float] = []
        self.unexpected: list[tuple[str, ...]] = []

    def run(
        self, argv: list[str], timeout: float, *, cwd: str | None = None
    ) -> CommandResult:
        """Record the call and its timeout, and return the scripted reply."""
        # The caller must test Deadline.timeout_for for None before it calls a
        # Runner (design 8.5, FR-029); a None here is a missing guard (Gate C C-11).
        key = tuple(argv)
        self.calls.append((key, cwd))
        self.timeouts.append(timeout)
        assert timeout is not None, f"a None timeout reached the runner: {argv!r}"
        reply = self.script.get(key)
        if reply is None:
            self.unexpected.append(key)
            return result(stderr="fake: unscripted argv", returncode=99, argv=key)
        if callable(reply):
            return reply(list(argv), cwd)
        return reply
```

### tests/issue_watch/test_no_text.py:73-120

```python
# The closed audit schema, written out here so the test does not read it from the
# module it checks (audit.py ``_COMMON`` and ``_KEYS``).
_COMMON_KEYS = {"kind", "ts", "host", "login", "cycle_id", "dry_run", "reason"}
CLOSED_KEYS = {
    "cycle": _COMMON_KEYS
    | {"exit", "gh_calls", "duration_ms", "discovery_count", "clock_skew_s"},
    "decision": _COMMON_KEYS
    | {"issue", "approver_id", "approval_event_id", "approved_at", "state", "note"},
    "warning": _COMMON_KEYS | {"issue", "discovery_count", "clock_skew_s"},
}
FALLBACK_KEYS = {"kind", "ts", "host", "exit", "reason"}


def hostile_stderr(sign: str = "") -> str:
    """More than 500 bytes of stderr with the canary first and ``sign`` after it."""
    text = f"{SENT} {sign} {HOSTILE_PAD}"
    assert len(text.encode("utf-8")) > 500
    return text


# ==============================================================================
# The checkers
# ==============================================================================


def audit_files(state_dir: Path) -> list[Path]:
    """``audit.jsonl`` and every rotated file."""
    return sorted(state_dir.glob("audit.jsonl*"))


def read_audit(state_dir: Path) -> list[dict]:
    """Every audit line of every audit file, parsed; padding lines are skipped."""
    lines: list[dict] = []
    for path in audit_files(state_dir):
        for raw in path.read_text("utf-8").splitlines():
            if not raw.startswith(FILLER):
                lines.append(json.loads(raw))
    return lines


def assert_closed_audit(lines: Iterable[dict]) -> None:
    """Every line has a known kind, only keys of that kind, scalars and a known reason."""
    for ln in lines:
        assert ln["kind"] in CLOSED_KEYS, ln
        extra = set(ln) - CLOSED_KEYS[ln["kind"]]
        assert not extra, f"audit keys outside the closed set: {sorted(extra)}"
        assert ln["reason"] in audit.REASONS, ln
        assert all(isinstance(v, (str, int, bool, type(None))) for v in ln.values()), ln
```

### tests/issue_watch/test_security_invariants.py:86-95

```python
    "/sc:issue --claim 9 --pipeline full",
    "/sc:issue --claim 9 --pipeline full --submit",
]
_TEXT_FIELD = re.compile(r"(?i)\b(?:title|body\w*)\b")
_REST_PATH = re.compile(
    r"repos/IronbellyOrg/IronClaude/issues/[1-9][0-9]{0,8}(?:/(?:events|comments))?"
)
_QUERIES = (
    "query=" + github.EDITS_QUERY,
    "query=" + github.PROJECT_ITEMS_QUERY,
```

### tests/issue_watch/test_security_invariants.py:305-320

```python
            "number,labels,assignees,state",
            "-L",
            "100",
        ], shown
        return "discover"
    if argv[:2] == ["gh", "api"] and argv[2:4] == ["--method", "GET"]:
        assert _REST_PATH.fullmatch(argv[4]), shown
        assert argv[-2] == "--jq", shown
        if argv[4].endswith("/comments"):
            assert argv[-1] in (github.MARKER_JQ, github.ADVANCE_MARKER_JQ), shown
        elif argv[4].endswith("/events"):
            assert argv[-1] == github.EVENTS_JQ, shown
        else:
            assert argv[-1] == github.REREAD_JQ and len(argv) == 7, shown
        return "rest"
    if argv[:4] == ["gh", "api", "graphql", "-f"]:
```

### .dev/tasks/to-do/TASK-WF-approverRoles-20261203-141304/source.md:433-460 (part 3, the revision requirements)

```markdown
---

# PART 3: revision 1 (binding over parts 1 and 2 where they differ)

The first plan built from parts 1 and 2 (package TASK-WF-planSource-20261203-131231) was reviewed on 2026-12-03 and failed: 5 blocking findings, 13 Medium, 14 Notes. The review report is `.dev/reflect/pre-planSource-20261203132132/REPORT.md` and the merged findings are in `.dev/reflect/pre-planSource-20261203132132/adversarial/merged-verdict.yaml`. This part lists what the new plan must do instead. Where it differs from parts 1 and 2 it wins, except that it never overrides an owner decision in part 1.

## Owner go and check result recorded after part 1 was written

The owner gave the go for one read-only collaborator listing on 2026-12-03 (recorded in `.dev/issues/753/owner-decisions.md`, "Second answers"); this supersedes the header rule above that forbids it. It was run once with the host's `gh` credential. Result: the list read works for that credential (gate U-3 confirmed for it only, not for a watcher on another host); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1 observed once: "maintain and above"); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6). A new gate, U-10, is added: whether `gh api --include` combined with `--jq` prints the header block before the filtered body. It has not been run; the read fails closed if the layout is wrong (kind `non_json`). The owner also decided that no follow-up issue is filed for the accepted gap of answer 5.

## Blocking findings to fix

- F-01. Every failure of the role read must end in one of the eight closed kind words. `classify` also returns `timeout`, `transient` and `scope_missing` (`github.py:489-507`), `_failed` copies them into `Read.kind`, and a word outside the closed set raises `ValueError` in `audit.line` inside `_steps`, which `_locked_body` does not catch (`cycle.py:756-767`). Required: one table `_ROLE_KINDS` beside `_SHARED_REASONS` in `github.py` that maps `timeout` and `transient` to `gh_timeout`, `scope_missing` and `failed` to `failed`, `auth_failed`, `rate_limited`, `non_json`, `incomplete`, `budget_exhausted` and `cannot_list` to themselves; the no-time result of `_NO_CALL` (kind `budget_exhausted`) maps to `budget_exhausted`, not `gh_timeout`, and the acceptance checks of the verbs are corrected to say so (a call that times out gives `gh_timeout`; a call that never starts because the total budget is spent gives `budget_exhausted`). A test runs every Reply kind and `_NO_CALL` through `approver_snapshot` and asserts the kind is in `predicates.ROLE_READ_KINDS` and that `audit.line` accepts a warning carrying it.
- F-02. The 120 s wait cannot be read because no header path exists: headers are read only when `--include` is in argv (`github.py:517-535`) and `_rest_read` never passes `include_headers` (`github.py:743-745`). Required: `argv_role_holders` puts `--include` directly before `--jq`; `_rest_read` gains a third additive parameter `include_headers: bool = False` passed to `_call` (and `_call` already splits the header block through `classify`); `approver_snapshot` takes `wait_s` from the failed `Read.retry_after_s` when it is in 1 to 3600, else 3600 (the module clamp); the argv scan (`test_security_invariants.py`, pinned `--jq` as the second last argument) and the no-text scan accept the new form; the acceptance check `wait_s` 120 stays and uses a scripted reply in the `--include` layout (status line, headers, blank line, body) like the existing `argv_user` replies. Whether `--include` combines with `--jq` is gate U-10.
- R2-02 and R3-01 (one finding). The verb output keys must be those of FR-024 (`merged-requirements.md:405-412`): `approver_role_state` (`ok`, `unreadable`, `rate_limited` or `off`), `approver_evidence_read_at` (UTC string or null), `role_read_kind` only when the state is `unreadable` or `rate_limited`, `launch_account` (`known` or `unknown`), and the fixed note `approver_evidence: verb_snapshot`. AC-024.1 and AC-024.2 become acceptance checks; AC-024.2's word `failed` is `cannot_list` under design R-5 (section 5 of part 2), and the check says so. These replace `roles_state`, `roles_read_at` and the `roles` line of the first plan. Exit codes and existing keys do not change.
- R2-03. The invalid-id rows (`True`, 0, -5, `None`) cannot pass through `claim-status`, because `_pos_int` and `_event` refuse such ids at parse time (`github.py:657-660`, `github.py:852-855`), so the parity test must feed them as typed inputs. The Implement mover judges the actor through `verdict` (whose first row is the `type is int and > 0` test), so the old `actor_id > 0` precondition is removed and a `None` or Boolean id is a denial with verdict `invalid_actor`, never a `TypeError`. The parity test runs the invalid rows through `approval_of`, `implement_mover`, `verdict` and the stage channels with typed inputs, and asserts that `claim-status` refuses them at parse with `ClaimRefused`. The id check at the trust boundary is not loosened.
- R2-08 and F-17 (one finding). `status` must show the latest roster warning (`merged-requirements.md` FR-015, line 288; design source of this plan). `cycle.status_report` (`cycle.py:1864-1967`) gains a key `approver_roles_warning`: null, or `{"role_read_kind": <closed word>, "wait_s": <int or null>}`, read from the audit tail with the `_last_skip_reasons` pattern (`cycle.py:1841-1861`). The warning line is written before its cycle's `cycle` line, so the rule is: walk the tail oldest first, keep the newest `approver_roles_unreadable` warning line as pending, move pending to `last_cycle_warning` when a `cycle` line is read, and report pending when one is left at the end (a cycle in progress), else `last_cycle_warning`; a cycle that wrote no such warning therefore clears it. `_print_status` (`W/cli.py:152`) prints one line for it. The exit code of `status` does not change. Tests: an outage, a recovered roster, and a cycle with no candidate (which still writes its warning).

## Medium and Note findings the new plan must not repeat

- Fold into the same tasks that touch the same text: `tests/issue_watch/test_no_text.py` holds its own closed key copy (`CLOSED_KEYS`, lines 73-82), and the task that adds the decision and warning keys must update it (F-03); Task order and dependencies are real: the task that uses the verb budget helper depends on the task that defines it (F-04); the 60 s total budget is a helper that takes an injected clock (`now` callable) and is tested with `FakeClock.advance` called from callable `FakeRunner` replies (F-07, `conftest.py:73-76`, `conftest.py:95-111`); the same helper bounds the watcher's own role read so ten slow calls cannot use the 120 s launch window (INV-005).
- Docs: the stale statements at `docs/designs/issue-watcher-setup.md:126`, `:661`, `docs/designs/issue-watcher.md:157`, `:886`, `:997` and `docs/designs/issue-watcher-zero-setup-coder-handoff.md:61` are edited and a check confirms none still describes the old rule (F-09). The activation procedure says that a `check-config --roles` report other than `readable` blocks activation and that the owner reads the report and answers in chat before the agent sets `approver_roles` to `on` (R2-07, F-10).
- A roster that is unreadable at the retry re-check must not close a retry allowance: `_revalidate` and `_approval_still_binds` treat verdict reason `roles_unreadable` as a deferral through `_Transient` (no store write, no line), keyed on the verdict reason and not on the snapshot state, tested with `AUTO_RETRY_ALLOWED` monkeypatched True (R1-01; latent while `launch.AUTO_RETRY_ALLOWED` is False, `launch.py:107`). An unreadable roster denies a role-only re-arm mover with `implement_mover_unauthorized` and writes nothing before `record.rearm` (R1-04).
- `check-config --roles` with the key off builds its read policy with the role rule forced to `on`, leaving the configuration unchanged (R2-01).
- One owner for the report lines: `roster_report` returns the count line, the `approver_roles` line, the launch-account warning with its path and the roster lines, and `check_config_command` and the first run only print what it returns (R2-06, F-06, F-18: use `_make_runner()`). It computes the transition report by calling `predicates.verdict` for every id in the static list and the role holders on a rule-off and a rule-on snapshot, never by set arithmetic (R3-02).
- Test ownership: the T-FAIL cases (429, timeout, non-JSON, repeated id, redirect) belong to the role-read task, the credential-change case to the cycle task, and every parity row is also run with the rule off (R2-04; the `role_reply` fixture is built in the role-read task).
- One step, not a transitional form: the task that changes `approval_of` and `implement_mover_check` to take only a snapshot also moves all five production call sites (`cycle.py` `_approve`, `_revalidate`, `_approval_still_binds`, `_rearm`, and `claim_status.py`) onto `ApproverSnapshot.static(...)`, so there is no legacy keyword, no second source of truth and no removal task (R2-05, F-05, F-15, R3-05).
- Notes: the role-list `jq` projection maps fields and never filters rows, so a full page cannot look short (R3-07); say "at most 10 list calls" (F-08) and that the test passes a `timeout_for` that spends a shared call (R1-03); name the path form `repos/<repo>/collaborators` for the argv scan (F-11); fixtures live in `tests/issue_watch/fixtures/_assumed_shape/` (F-12); the closed-value check in `audit.py` uses the `_RULES` table and `_check_value` pattern (F-13); the accepted approval path also sets the `_Cand` detail fields (F-14); the audit tests are reworded to name the reason count and `EXPECTED_TABLE` updates (R3-04); the approver snapshot variable in `_stage_status` is named `approver_snap`, because `snapshot` already holds the issue re-read (R3-06); `_rearm` calls `implement_mover` directly (R3-03).
```

Spec body for the coverage audit (read these ranges from the file; the whole file is 460 lines): `.dev/tasks/to-do/TASK-WF-approverRoles-20261203-141304/source.md:1-47` (owner decisions, part 1), `.dev/tasks/to-do/TASK-WF-approverRoles-20261203-141304/source.md:49-142` (design sections 1 to 3), `.dev/tasks/to-do/TASK-WF-approverRoles-20261203-141304/source.md:143-290` (interfaces and vocabularies), `.dev/tasks/to-do/TASK-WF-approverRoles-20261203-141304/source.md:289-368` (change map, blast radius, test design), `.dev/tasks/to-do/TASK-WF-approverRoles-20261203-141304/source.md:369-431` (delivery, rollout, deviations, verification status).

## Coverage slice

Matrix file: `.dev/reflect/pre-approverRoles-20261203141851/coverage-matrix.yaml` (131 inferred rows, 8 parsed). Union coverage 0.8828 (below the 0.90 floor); coverage_degraded is parsed-sparse.

| Requirement | Task | Status |
|---|---|---|
| F-01 closed role-read kind table | Task 5 | covered (plan:105, plan:115) |
| F-02 header path for the wait | Tasks 4 and 5 | covered (plan:88-89, plan:107, plan:115) |
| FR-024 verb keys (R2-02, R3-01) | Tasks 7 and 8 | covered (plan:147, plan:151-152, plan:165, plan:170) |
| Invalid-id parity rows (R2-03) | Tasks 6 and 14 | covered (plan:135, plan:274) |
| Roster warning on status (R2-08) | Task 10 | covered (plan:202, plan:210) |
| Retry re-check defers on unreadable roster (R1-01) | Task 9 | covered (plan:181, plan:187) |
| Unmapped rows to check by hand | | R-1, R-3, R-4, R-6, R-7, R-8, INF-002, INF-003, INF-004, INF-013, INF-029, INF-034, INF-074, INF-078, INF-108 |
