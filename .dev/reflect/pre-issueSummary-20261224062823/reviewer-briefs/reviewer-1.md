## T1 card excerpt

Your persona: analyzer (root cause and design correctness: does the planned change produce the right report in every config mode, can a task break something).
This is a review of a plan before any code is written (UC-1). Report only real defects, each with a plan or spec citation; zero findings is a valid result.

The report's loss loop judges both sides over one list (`cycle.py`, `_roster_read_lines`), so losses cannot occur. Task 1 judges the "after" side over an empty list when `config.approvers_source` is set. `config.approvers_source` is None once roles are on (`load_config`), so only the roles-off source config changes. In the "before" snapshot the launch account is already dropped from a source list, so it is a gain by default and nothing when `approval_launch_account_allowed` is false. The design meaning comes from a coordinator message that the plan quotes; the source says a person must decide it.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-24T06:26:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1734 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1734
Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1734. Plan under review: .dev/tasks/to-do/TASK-WF-issueSummary-20261224-062634/TASK-WF-issueSummary-20261224-062634.md. Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261224-062634/source.md.

### .dev/tasks/to-do/TASK-WF-issueSummary-20261224-062634/TASK-WF-issueSummary-20261224-062634.md:1-93

````markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-062634
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Issue watcher: make the role report show lost approval, and close three leftovers

Source: ./source.md
Goal: `check-config --roles` names the people who would stop approving, the stop on an unreadable role list is pinned by tests, and the skip wording, two code comments and the setup guide are correct.

## Constraints

- Change only `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/first_run.py`, `src/superclaude/cli/issue_watch/dispatch.py`, files under `tests/issue_watch/` and `docs/designs/issue-watcher-setup.md`.
- Change no approval rule and do not edit `src/superclaude/cli/issue_watch/predicates.py`. Add no per-project entry anywhere.
- Keep the report's line names, order and format, and keep every reason code.
- Change no wording that an existing test pins.
- Meaning of the loss report, as sent by the coordinator on 2026-12-24 (it reports Decide's recommendation with high confidence; it is not an owner decision): "a real before-and-after. Change only _roster_read_lines in cycle.py, not predicates.py, and keep the output lines and their format. Before = roles off with the list as it is read today. After = for a config on the old shared list, roles on and no list; for a local file, roles on and the list kept; build it with the existing approver_policy function. Keep this separate from the no_approver_evidence check, which is about the config as it is now."

## Phase 1: The role report

## Task 1: Compare the list as read today with what role approval leaves

In `_roster_read_lines` of `src/superclaude/cli/issue_watch/cycle.py`, the gain and loss loop judges `before` with the role rule off and `after` with it on, both over the same list, so nobody can ever lose. Keep `before` as it is. Judge `after` against a second snapshot: the same role read, with a policy built by the existing `approver_policy` function from an empty list when `config.approvers_source` is set (the old shared list, which role approval drops) and from `static_ids` otherwise, with the role rule `on`. `config.approvers_source` is already None once roles are on, so such a config is unchanged. Leave the first snapshot in place for the `no_approver_evidence` and launch-account warnings. Update the comment above the loop. Add the test to `tests/issue_watch/test_cli.py` beside the source-mode tests, and write it before the code change so it is seen to fail.

Covers: REQ-1734001, REQ-1734002

Acceptance criteria:
- A new test uses an old-shared-list config with roles off and `check-config --roles`, with five accounts: listed with the role (no gain or loss line), listed without the role (one loss line), listed, without the role and in `approval_excluded_ids` (no line), a role holder who is not listed (one gain line), and the launch account, listed and holding the role (a gain line by default, no line when `approval_launch_account_allowed` is false). It asserts both count lines for both settings, and it failed on the loss line before the code change.
- `test_check_config_roles_reports_who_gains_authority__t_cfgcmd` in `tests/issue_watch/test_cli.py` and the first-run test in `tests/issue_watch/test_first_run.py` that expects `approver_loses_authority_count: 0` pass unchanged.
- The callers `roster_report` (the only caller of `_roster_read_lines`), `check_config_command` in `src/superclaude/cli/issue_watch/cli.py` and `first_run` in `src/superclaude/cli/issue_watch/first_run.py` need no change, and the warning lines they print are the same as before.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:325
- `uv run pytest tests/issue_watch/test_cli.py tests/issue_watch/test_first_run.py -q` passes.

## Phase 2: Stop-order tests

## Task 2: Make the roles-only stop tests notice a changed order

In `tests/issue_watch/test_cycle.py`, extend `test_a_roles_only_cycle_stops_when_the_role_list_cannot_be_read`: before the first run, store an old `pending` entry for an issue number other than 9 with the existing `_seed` helper. The code order in `_Cycle._steps` of `src/superclaude/cli/issue_watch/cycle.py` (cleanup, then the stop, then the issue search) is already correct and does not change. Replace the assertion that there are no decision lines with one that the only decision line is the cleanup of the seeded entry, and assert that the issue search command (`_discover_argv(world)`) was not run.

Covers: REQ-1734001, REQ-1734002

Acceptance criteria:
- For every parameter case, the stopped cycle writes exactly one decision line, the `pending_orphan` cleanup of the seeded entry, and `_discover_argv(world)` is not among the commands run.
- On a real run the seeded entry is stored as `abandoned`; on a dry run the stored entry stays `pending`.
- The rest of the test, including the approval after the wait, still passes.
- Temporarily moving the `self._sweep()` call below the pending stop makes the test fail, and so does temporarily running `self._discover()` before that stop. `./artifacts/t2-order-mutations.log` records both failing runs, and `git diff` shows no change to `cycle.py` from these two trials afterwards.
- `uv run pytest tests/issue_watch/test_cycle.py -q` passes.

## Phase 3: Small leftovers

## Task 3: Reword the skip message for an owner this computer leaves out

In `src/superclaude/cli/issue_watch/dispatch.py`, the `foreign_owner` entry of `SKIP_REASONS` opens by saying the owner is not `IronbellyOrg` or `IronbellyGroup`, which is false when this computer's `allowed_owners` leaves one of the two out. Replace the text with: "this computer does not serve the repo's owner: only IronbellyOrg or IronbellyGroup can be served, and this computer's allowed_owners setting may leave one of the two out; a personal repository, another organization or a fork held outside them is refused (the owner comes from the repo list or from the repo named in the config)". The only reader of the text is the `run-all` report in `src/superclaude/cli/issue_watch/cli.py`.

Covers: REQ-1734001, REQ-1734002

Acceptance criteria:
- `test_run_all_says_why_an_owner_is_refused` in `tests/issue_watch/test_cli.py` keeps its five pinned phrases and also asserts that the reason text starts with `this computer does not serve the repo's owner`.
- The reason code `foreign_owner` is unchanged and `tests/issue_watch/test_dispatch.py` and `tests/issue_watch/test_repos.py` pass unchanged.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:596
- `uv run pytest tests/issue_watch -q` passes.

## Task 4: Give each first-run step its own comment number

In `first_run` of `src/superclaude/cli/issue_watch/first_run.py`, two step comments are numbered 4. Renumber the dry-run, lock and restart comments to 5, 6 and 7, which matches the numbered list in the module docstring. Change no code.

Covers: REQ-1734001, REQ-1734002

Acceptance criteria:
- The step comments in `first_run` read 1 to 7 once each, in order.
- The diff of `first_run.py` touches comment lines only, and `uv run pytest tests/issue_watch/test_first_run.py -q` passes.

## Phase 4: Guide

## Task 5: Correct the setup guide

Depends on: Task 1

In `docs/designs/issue-watcher-setup.md`, section 3.3 (the bullet that starts `When readable:`): say that the loss lines compare who can approve today with who could with role approval on; that for a config naming the retired IronClaude list with roles off, the after side has no list, so the loss lines name the listed people who would stop approving; and that with a local `approvers_file` the list is kept. Remove the sentence saying these lines do not show the loss for the retired list. Say there that once roles are on, the report cannot show this loss, because the list is no longer read, so a person reads the `approvers_file_id_without_role` lines with the installed version before upgrading (section 3.8). In section 12, the bullet that starts "Under `run-all`, the sweep writes no `cycle` line": remove the `dispatch.py` line numbers and the sentence about line numbers moving, and name the code instead (`run_sweep` in `dispatch.py`, with the skip reason or condition already written beside each case).

Covers: REQ-1734001, REQ-1734002

Acceptance criteria:
- Section 3.3 matches what the report from Task 1 prints, and contains the sentence about reading the `approvers_file_id_without_role` lines before upgrading, with a pointer to section 3.8.
- No `dispatch.py` line number remains anywhere in the guide, and every function, file and reason code the changed bullet names exists in `src/superclaude/cli/issue_watch/`.
- The diff of the guide touches only those two bullets.
- `uv run pytest tests/issue_watch -q` passes.
````

### src/superclaude/cli/issue_watch/cycle.py:768-830

````python
def _roster_read_lines(
    config: Config,
    static_ids: frozenset[int],
    runner: Runner,
    timeout_for: Callable[[], float | None],
    clock: Clock | None,
    warnings: list[str],
) -> list[str]:
    """The lines of one role read; appends its warnings to ``warnings``."""
    clock = clock or SystemClock()
    owner = config.owner_account_id
    policy = replace(
        approver_policy(config, static_ids, launch_ids=_owner_ids(config)),
        role_rule="on",
    )
    snap = github.approver_snapshot(
        policy,
        runner,
        github.bounded_timeout_for(timeout_for, clock.now, github.ROLE_READ_TOTAL_S),
        now=clock.now(),
    )
    readable = snap.role_state == "ok"
    kind = snap.role_read_kind
    holders = snap.role_ids or frozenset()
    lines: list[str] = []
    if readable:
        lines.append(f"approver_roles_read: readable ({len(holders)} holders)")
        if not config.roles_only:
            missing = sorted(i for i in static_ids if i not in holders)
            lines.append(f"approvers_file_ids_without_role: {len(missing)}")
            lines.extend(f"approvers_file_id_without_role: {i}" for i in missing)
        # Gains and losses come from the one membership function: the same role
        # ids judged once with the rule off and once with it on.
        off = replace(snap, policy=replace(policy, role_rule="off"))
        gains: list[int] = []
        loses: list[int] = []
        for i in sorted(static_ids | holders):
            before = predicates.verdict(off, i).allowed
            after = predicates.verdict(snap, i).allowed
            if after and not before:
                gains.append(i)
            elif before and not after:
                loses.append(i)
        lines.append(f"approver_gains_authority_count: {len(gains)}")
        lines.extend(f"approver_gains_authority: {i}" for i in gains)
        lines.append(f"approver_loses_authority_count: {len(loses)}")
        lines.extend(f"approver_loses_authority: {i}" for i in loses)
    else:
        if kind == "cannot_list":
            lines.append("approver_roles_read: token cannot list")
        else:
            lines.append(f"approver_roles_read: unreadable ({kind})")
        if not config.roles_only:
            lines.append(f"approvers_file_ids_without_role: unknown ({kind})")
        lines.append(f"transition: incomplete ({kind})")
    if not _anyone_approves(config, snap, static_ids | holders):
        warnings.append("warning: no_approver_evidence")
    if config.approver_roles and not readable:
        warnings.append("warning: approver_roles_on_unreadable")
    if (
        config.roles_only
        and readable
        and owner is not None
````

### src/superclaude/cli/issue_watch/cycle.py:676-702

````python
def approver_policy(
    config: Config,
    static_ids: frozenset[int],
    *,
    launch_ids: frozenset[int],
) -> predicates.ApproverPolicy:
    """Build the approver policy for ``config``: the one seam issue 900 changes.

    Without a local file (a source list or a roles-only config) nothing was listed for
    this host by hand, so the launch accounts are dropped from the list ids: a host
    signed in as a listed approver does not approve its own launches by that list. On
    a roles-only config it still can by role, when ``approval_launch_account_allowed``
    is not set to false; a config that reads the source list has roles off, so there
    it cannot. File mode keeps its hand-listing rule.
    """
    if config.approvers_file is None:
        static_ids = static_ids - launch_ids
    return predicates.ApproverPolicy(
        repo=config.repo,
        static_ids=static_ids,
        excluded_ids=config.approval_excluded_ids,
        launch_ids=launch_ids,
        role_rule="on" if config.approver_roles else "off",
        launch_by_role=config.approval_launch_account_allowed,
        drop_launch_from_static=config.approvers_file is None,
    )

````

### src/superclaude/cli/issue_watch/cycle.py:704-750

````python
def roster_report(
    config: Config,
    static_ids: frozenset[int],
    runner: Runner,
    timeout_for: Callable[[], float | None],
    *,
    read: bool,
    clock: Clock | None = None,
) -> list[str]:
    """Return every operator line about the approvers; the one owner of them (DD-9).

    Writes nothing. ``read`` False makes no GitHub call. ``read`` True reads the
    role holders once with the role rule forced ``on`` (the configuration is not
    changed), so ``--roles`` works while the key is off. Only ids and closed words
    appear (NFR-005).
    """
    owner = config.owner_account_id
    roles_on = config.approver_roles
    where = (
        "approvers_source" if config.approvers_source is not None else "approvers_file"
    )
    lines = [
        "approvers: maintain and admin role holders only"
        if config.roles_only
        else f"{where} static_ids: {len(static_ids)}",
        f"approver_roles: {'on' if roles_on else 'off'}",
    ]
    if owner is None:
        lines.append("launch_account: unknown")
    elif owner not in config.approval_excluded_ids:
        if owner in static_ids:
            kind = "static_list_ignored" if config.approvers_source else "static_list"
            lines.append(f"warning: approver_is_launch_account ({kind})")
    warnings: list[str] = []
    if roles_on and owner is None:
        warnings.append("warning: owner_account_id_unset")
    if read:
        lines.extend(
            _roster_read_lines(config, static_ids, runner, timeout_for, clock, warnings)
        )
    else:
        policy = approver_policy(config, static_ids, launch_ids=_owner_ids(config))
        if not _anyone_approves(
            config, predicates.ApproverSnapshot(policy), static_ids
        ):
            warnings.append("warning: no_approver_evidence")
    return lines + warnings
````

### src/superclaude/cli/issue_watch/predicates.py:298-318

````python
def verdict(snapshot: ApproverSnapshot, actor_id: object) -> Verdict:
    """Decide whether ``actor_id`` may approve; the one membership function."""
    if type(actor_id) is not int or actor_id <= 0:
        return Verdict(False, "invalid_actor", "none")
    policy = snapshot.policy
    if actor_id in policy.excluded_ids:
        return Verdict(False, "excluded", "none")
    if actor_id in policy.static_ids:
        return Verdict(True, "allowed", "static")
    if not policy.launch_by_role and actor_id in policy.launch_ids:
        return Verdict(False, "launch_account", "none")
    if policy.role_rule == "on":
        if snapshot.role_state != "ok":
            return Verdict(False, "roles_unreadable", "none")
        if actor_id in (snapshot.role_ids or frozenset()):
            return Verdict(True, "allowed", "role")
    return Verdict(False, "not_member", "none")


def is_intended_owner(
    assignees: Iterable[str], own_login: str
````

## Coverage slice

| Row | Source | Citation | Requirement | Task | Status |
|---|---|---|---|---|---|
| REQ-1734001 | parsed | source.md:56 | The report, tests, guide and wording address the four points | 1-5 | covered |
| REQ-1734002 | parsed | source.md:57 | Address each point without changing scope | 1-5, Constraints | covered |
| INF-001 | inferred | source.md:33 | "Make the role-check report accurately explain who gains or loses approval, including when the retired shared list stops being used." | 1 | covered |
| INF-002 | inferred | source.md:33 | "Strengthen the tests for a failed role read so they catch cleanup being skipped or the issue search starting too early" | 2 | covered |
| INF-003 | inferred | source.md:33 | "Correct the guide's outdated source references" | 5 | covered |
| INF-004 | inferred | source.md:33 | "the repeated step number in the first-run comments" | 4 | covered |
| INF-005 | inferred | source.md:33 | "the skip wording for an organization the computer has left out" | 3 | covered |
| INF-006 | inferred | source.md:33 | "Keep the work within the issue's listed files and preserve the existing approval rules" | Constraints | covered |
