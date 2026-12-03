# Reviewer 1 brief (persona: analyzer, UC-1 pre-execution)

## T1 card excerpt

Verbatim slice of `.dev/reflect/pre-issuesummary-20261203223840/t1-card.md` (the "Deviation / risk findings" section):

F1 (Medium). Task 4 makes `Config.approvers_file` optional (plan:73) but leaves every consumer of it unchanged until Tasks 6 to 8. In between, `validate_setup` (src/superclaude/cli/issue_watch/cycle.py:422) passes `None` to `validate_approvers`, whose first call is `os.lstat(path)` (cycle.py:350), so a source-mode config raises a TypeError, not a closed `ConfigError`. The plan says "a source-mode config only loads" (plan:73) but gives no acceptance check that keeps the tasks independently green.

F2 (Medium). Task 8 contradicts itself. The prose prints `approvers_source: <repo>@<branch>:<path>` (plan:117) while the acceptance says the output carries "only ids and closed words" (plan:120). The repo, branch and path are config strings, not closed words, and `roster_report` states its output rule as "Only ids and closed words appear (NFR-005)" (cycle.py:454-455).

F3 (Medium, decision). The plan narrows the issue's fail-closed rule: with `approver_roles` on, a valid empty list is accepted and role holders still approve (plan:20, plan:97). The issue text says an empty list means no approval is accepted. The narrowing follows issue 753 but is an interpretation, and it is not one of the three open owner decisions listed in plan:19.

F4 (Medium). The issue's "Done when" asks for a live cycle that accepts and refuses approvals, a pull request that GitHub refuses to merge, and "a short Coder issue exists". The plan turns these into runbook text and a draft (plan:26, plan:169, plan:180). That is honest, but no task in the plan produces evidence that the live checks passed.

F5 (Note). Task 3 reads the branch tip commit and the file blob in one request, but the two are resolved separately inside that request (plan:59), so the recorded SHA is the branch tip, not the commit that last changed the file.

F6 (Note). Task 12 cites doc line numbers in a file the same task edits (plan:169); the numbers will drift.

`plan` below means `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222101/TASK-WF-issueSummary-20261203-222101.md`.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-03T22:21:16Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-900 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-900

### src/superclaude/cli/issue_watch/cycle.py:349-356

```python
    try:
        st = os.lstat(path)
    except OSError:
        raise _approvers_invalid(
            "the approvers file is missing or unreadable"
        ) from None
    if not stat.S_ISREG(st.st_mode):
        raise _approvers_invalid("the approvers file is not a regular file")
```

### src/superclaude/cli/issue_watch/cycle.py:402-404

```python
    if not ids and not allow_empty:
        raise _approvers_invalid("the approvers file holds no account id")
    return frozenset(ids)
```

### src/superclaude/cli/issue_watch/cycle.py:416-422

```python
def validate_setup(config: Config) -> frozenset[int]:
    """Check the worktree, then the approvers file; return the approver ids."""
    if not os.path.isdir(config.worktree):
        raise ConfigError(
            "worktree_invalid", "the worktree is not an existing directory"
        )
    return validate_approvers(config.approvers_file, allow_empty=config.approver_roles)
```

### src/superclaude/cli/issue_watch/cycle.py:450-456

```python
    """Return every operator line about the approvers; the one owner of them (DD-9).

    Writes nothing. ``read`` False makes no GitHub call. ``read`` True reads the
    role holders once with the role rule forced ``on`` (the configuration is not
    changed), so ``--roles`` works while the key is off. Only ids and closed words
    appear (NFR-005).
    """
```

### src/superclaude/cli/issue_watch/cycle.py:904-927

```python
    def run(self) -> CycleResult:
        deps = self.deps
        try:
            if not deps.config.enabled and not self.dry_run:
                raise _Stop("not_enabled")
            try:
                self.approvers = validate_setup(deps.config)
                self.snapshot = predicates.ApproverSnapshot.static(
                    self.approvers, deps.config.approval_excluded_ids
                )
            except ConfigError as exc:
                raise _Stop(exc.reason) from None
        except _Stop as stop:
            self._stopped(stop.reason)
            return self._conclude(locked=False)
        try:
            with deps.store.lock():
                self._locked_body()
                return self._conclude(locked=True)
        except LockHeld:
            self._stopped("lock_held")
        except LockError as exc:
            self._stopped(exc.reason)
        return self._conclude(locked=False)
```

### .dev/tasks/to-do/TASK-WF-issueSummary-20261203-222101/TASK-WF-issueSummary-20261203-222101.md:73

```text
In `src/superclaude/cli/issue_watch/cycle.py`, add `approvers_source` to `_TOP_KEYS` (cycle.py:59) and to `load_config` (cycle.py:208). The value is an object with exactly the keys `repo`, `branch` and `path`, parsed into a new frozen dataclass `ApproversSource`. `repo` must pass `github.valid_repo`; `branch` must be a plain branch name (non-empty, no `*`, `~`, `..`, whitespace or control character, not starting with `refs/` or a dash); `path` must be relative, contain no `..` and no leading `/`, start with `.github/issue-watch-approvers/` and end with `.txt`. Exactly one of `approvers_file` and `approvers_source` must be present, so the check at cycle.py:293 changes: `Config.approvers_file` (cycle.py:111) becomes `Path | None` and a new `Config.approvers_source: ApproversSource | None` is added. Until Tasks 6 to 8 land, a source-mode config only loads; file-mode behaviour is unchanged. Uses of `config.approvers_file` that must handle None are fixed in Task 6 (`validate_setup`, cycle.py:422), Task 8 (`check_config_command` cli.py:245-252, `_load_stage_inputs` issue_pipeline/cli.py:583-584, `_load_claim_inputs` issue_pipeline/cli.py:836-837) and Task 9 (generate.py:230).
```

### .dev/tasks/to-do/TASK-WF-issueSummary-20261203-222101/TASK-WF-issueSummary-20261203-222101.md:117-120

```text
Update the read-only callers to the same resolver with `write_cache` false. In `src/superclaude/cli/issue_watch/cli.py` `check_config_command` (cli.py:229-260), replace the `validate_setup` and `approvers_summary` pair (cli.py:244-247): file mode prints `approvers_file mtime` as today; source mode prints `approvers_source: <repo>@<branch>:<path>`, `approvers_commit: <sha>` and `approvers_origin: fresh` or `stale (<age>s)`, and its docstring says a source-mode run always reads GitHub once. ...

Acceptance criteria:
- `tests/issue_watch/test_cli.py` shows `check-config` output for a source-mode config (the three new lines and the `approvers_source static_ids` line, only ids and closed words) and for a file-mode config (output identical to today); a refusal exits with the same codes as today (`approvers_invalid` exit 2).
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-002: read each cycle through `approvers_source`, record commit SHA | F5 | mapped to Task 6 (ratio 0.625); also Tasks 3, 7 | plan:59, plan:94, plan:106 |
| INF-003: refuse approvals when the read fails or the list is bad | F3 | mapped to Task 8 (ratio 0.6667); substantively Tasks 6 and 7 | plan:94, plan:106 |
| INF-006: build on the combined list (issue 753) | F3 | unmapped by containment (0.5556); covered by Constraints | plan:20 |
| INF-011: three open owner decisions | F3 | mapped to Task 1 (ratio 0.7); decisions in Constraints | plan:19 |
