# Reviewer 1 brief (persona: analyzer, class: sonnet, seat t5a-1)

You audit a PLAN before it is executed. Spec: `.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/source.md`. Plan: `.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md`. You are read-only: use Read, Grep and Glob only (the codegraph index is stale, do not call codegraph). Return your whole card as your final message; write no file. Look for concrete defects of the plan: a task that would break existing behaviour or tests, a statement about the code that is false, an acceptance bullet that cannot be met or cannot fail, a missing step, a contradiction between tasks, a safety weakening (an executable git filter reaching a status call, an unread reply treated as read). Verify every claim about `src/superclaude/cli/sweep/probes.py` and the tests by reading the cited lines. Grade each finding by what changes if the text is corrected: blocking only when a named decision, required behaviour or acceptance check rests on it, a required deliverable is missing, or following the plan would lose data or weaken a safety boundary; wording problems are MINOR. A review that finds no defect must say what it checked.

## T1 card excerpt

(Analyzer slice of `.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/artifacts/reflect-pre-1/t1-card.md`, observations O1 to O7.)

- O1. Task 2 batches `check-attr` input by 1 MiB and 20,000 paths (tasklist:50). The probes.py walk today passes the whole `ls-files` output at once (probes.py:1389 to 1392); the plan keeps `ALLOWED_GIT` unchanged (tasklist:19) and so reaches the same argv.
- O2. Task 1 adds `limit` to `_git` (probes.py:411) and keeps the default message `output over 8388608 bytes` (probes.py:448), which the existing boundary test pins (test_probes_allowlist.py:2173).
- O3. `GitFake.__call__` has the signature `(cwd, *args, timeout=10.0, stdin=None, binary=False)` (tests/sweep/conftest.py:78); Task 1 adds `limit` there, which is needed before Task 2 passes `limit=` to `_git`.
- O4. The deadline for the attribute walk uses `time.monotonic` (Task 2) while `Budget` has its own injectable clock (probes.py:198); Task 3 patches `probes.time.monotonic`.
- O5. Task 4 builds more than 8 MiB of `ls-files` output with `git update-index --index-info`; status over the same index would also exceed 8 MiB, so one test covers both calls.
- O6. Task 5 calls `probes.read_worktree` with a stand-in `_git` and feeds the observation (tests/coord_watch/test_observation.py uses `source`, `payload`, `settled`, `gone`).
- O7. No finding of the single-agent pass is a blocker; residual risk is the strictness change in Task 2 (count equality of attribute triples) against fakes in existing tests.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-22T17:38:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1443 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1443

### src/superclaude/cli/sweep/probes.py:411-454

```python
def _git(
    cwd: Path,
    *args: str,
    timeout: float,
    stdin: bytes | None = None,
    binary: bool = False,
) -> str | bytes:
    check_git_args(args)
    argv = ["git", "--no-optional-locks", "-C", str(cwd), "-c", "core.fsmonitor=false", *args]
    env = {**os.environ, "GIT_OPTIONAL_LOCKS": "0"}
    extra = {} if stdin is None else {"input": stdin}
    try:
        proc = subprocess.run(argv, capture_output=True, timeout=timeout, check=False, env=env, **extra)
    except subprocess.TimeoutExpired as exc:
        raise GitCallFailed(f"timeout after {timeout:g} s") from exc
    except OSError as exc:
        raise GitCallFailed(f"could not start git: {exc}") from exc
    if len(proc.stdout) + len(proc.stderr) > OUTPUT_LIMIT:
        raise GitCallFailed(f"output over {OUTPUT_LIMIT} bytes")
    if proc.returncode != 0:
        ...
    return proc.stdout if binary else proc.stdout.decode("utf-8", "replace")
```

(Condensed; read the file for the full text.)

### src/superclaude/cli/sweep/probes.py:1373-1430

Read this range directly: `_filter_blocks_status` (config read, driver set, `ls-files`, `check-attr` with the whole list on stdin, the multiple-of-three check) and `_read_worktree` (the status call and the `worktree not readable` handling).

### tests/sweep/conftest.py:52-118

Read this range directly: `GitFake` and `patch_git`.

### tests/sweep/test_probes_allowlist.py:3159-3275

Read this range directly: the existing filter tests the plan must keep passing.

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| REQ-1443003 to Task 1, 2, 3, 4 | parsed | covered (exact) | tasklist:30, 50, 68, 87 |
| REQ-1443004 to Task 2, 3, 4, 5 | parsed | covered (exact) | tasklist:50, 68, 87, 104 |
| REQ-1443005 to Task 2 | parsed | covered (exact) | tasklist:50 |
| INF-001 to INF-006 | inferred | none by the containment rule (prose restatements; judge them against the tasks) | source.md:18, 35, 37 |
