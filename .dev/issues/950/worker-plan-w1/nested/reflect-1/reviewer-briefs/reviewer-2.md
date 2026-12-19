# Reviewer brief 2 (persona: qa)

## T1 card excerpt

# Tier 1 reflection card (UC-1, orchestrator inline pass)

Mode: pre. Spec: `.dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-045225/source.md` (1 line). Tasklist: `.dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-045225/TASK-WF-planWorkPackageW-20261201-045225.md` (7 tasks, 4 phases).

### Coverage and acceptance (qa slice)

Pass 1 found 0 parsed ids (the source has no R-, REQ-, SPEC- or T- ids). Pass 2 inferred 8 rows, each quote-pinned to `source.md:1`; containment matching (threshold 0.6, best single task) mapped 4 of 8: INF-001 to INF-005 where the ratio held, with the rest carried by the Constraints section. Rows and ratios are in `artifacts/coverage-matrix.md`. `coverage_pct` (parsed-only) is null and `coverage_pct_union` is 0.5. `inferred_count` (8) is greater than `parsed_count` (0), so the parse-density guard sets `coverage_degraded: parsed-sparse` and forbids the Tier 1 stop.

Content-level reading of the unmatched rows: INF-006 (exclusions of W4, W8, the StopFailure hook, E9, W10) and INF-008 (plan only) are constraints carried by the plan's Constraints bullets 1 to 3 and by the file list of Task 7; they have no deliverable task. INF-005 says the hook "logs would-block decisions"; the plan states in Constraints bullet 5 that W1 cannot decide a would-block (K4 to K8 belong to W2 to W4), so every row says `allow` with unknown signals. That is a stated difference from the coordinator's wording, not an omission.

### Recommendations (actionability slice)

- Give Task 2 a size fallback that works without `stat -c` (for example the shell builtin read of the file length), or state that Linux is the only target.
- Restate Task 4's "throwaway copy" line as a check the diff can show, for example by naming the assertion that fails.
- Restate Task 7's baseline claim to what was observed, or name the command that proves it.

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T04:53:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-950 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-950

### src/superclaude/hooks/hooks.json:179-191

```json
    "SubagentStop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "~/.claude/hooks/freshness-subagent-stop.sh",
            "timeout": 1,
            "async": true
          }
        ]
      }
    ]
  }
```

### src/superclaude/cli/install_hooks.py:86-99

```python
    # PreToolUse(Bash) gate: blocks `orca worktree create` without `--agent` with
    # exit 2 and the exact form to use; fails open (exit 0) on anything it cannot judge.
    "require-orca-worktree-agent.sh",
    # PreToolUse Bash identity adapter; ordinary sessions stay unmodified.
    "launch-job-identity.sh",
    # UserPromptSubmit + PreToolUse launch-level guard (L1); ordinary sessions
    # are allowed, only a bound governed session is restricted.
    "launch-level-guard.sh",
    # L2 git pre-push hook source; installed into a worktree's hooks/pre-push
    # by the Orca launcher, never registered in settings.json.
    "launch-level-pre-push.sh",
    # PostToolUse(Bash) Run-ledger appender; not registered in hooks.json, Coder#545 registers it
    "run-ledger-record.sh",
]
```

### src/superclaude/cli/install_hooks.py:386-392

```python
    for event, registrations in source_hooks.items():
        if not isinstance(registrations, list):
            continue
        event_list = existing_hooks.setdefault(event, [])
        if not isinstance(event_list, list):
            return (
                False,
```

### src/superclaude/cli/install_hooks.py:409-424

```python
            if managed_commands:
                owns_existing = any(
                    _owns_registration(existing_reg, managed_commands, event)
                    for existing_reg in event_list
                )
            else:
                new_signature = _registration_signature(new_reg)
                owns_existing = any(
                    isinstance(existing_reg, dict)
                    and _registration_signature(existing_reg) == new_signature
                    for existing_reg in event_list
                )

            if owns_existing and not force:
                skipped_collision += 1
                continue
```

### tests/cli/test_install_hooks.py:982-1018

```python
    user_stop = {
        "hooks": [{"type": "command", "command": "/user/stop-policy", "timeout": 2}]
    }
    permissions = {"deny": ["Bash(rm *)"], "ask": ["Bash(git push *)"]}
    original = {
        "permissions": permissions,
        "customSetting": [1, "keep"],
        "hooks": {"PreToolUse": prior_policy + [user_bash], "Stop": [user_stop]},
    }
    target.write_text(json.dumps(original))

    for _ in range(2):
        ok, message = install_hooks(target_path=target, force=force)
        assert ok, message
        settings = json.loads(target.read_text())
        assert settings["permissions"] == permissions
        assert settings["customSetting"] == original["customSetting"]
        assert settings["hooks"]["Stop"] == [user_stop]
        registrations = settings["hooks"]["PreToolUse"]
        assert all(reg in registrations for reg in prior_policy + [user_bash])
        identity = [
            reg
            for reg in registrations
            if any(h.get("command") == _LAUNCH_IDENTITY_HOOK for h in reg["hooks"])
        ]
        assert identity == [
            {
                "matcher": "Bash",
                "hooks": [
                    {"type": "command", "command": _LAUNCH_IDENTITY_HOOK, "timeout": 5}
                ],
            }
        ]
        if _ == 0:
            first_install = settings
        else:
            assert settings == first_install
```

### tests/cli/test_install_hooks.py:1182-1193

```python
    assert settings["permissions"] == permissions
    hooks = settings["hooks"]
    assert hooks["Stop"][0] == user_stop
    assert hooks["UserPromptSubmit"][0] == user_prompt
    assert hooks["PreToolUse"][0] == user_bash
    for event in _GUARD_EVENTS:
        assert _guard_count(hooks[event]) == 1
    for event, registrations in source_hooks.items():
        assert all(reg in hooks[event] for reg in registrations), event
    assert _LAUNCH_IDENTITY_HOOK in [
        h["command"] for h in hooks["PreToolUse"][-1]["hooks"]
    ]
```

### src/superclaude/hooks/scripts/launch-level-guard.sh:1-16

```bash
#!/bin/bash
# Launch-level guard (L1), IronbellyOrg/IronClaude issue #394.
# Design: docs/designs/sc-issue-launch-level-hook.md (sections 2, 3, 8, 9).
# Registered on UserPromptSubmit and PreToolUse. Exit 0 allows; exit 2 blocks
# with a message on stderr; never exit 1, no onFailure. Only a session that the
# claim script launched (a valid top-level session_id bound in the store) is
# governed; every other session is ordinary and never blocked (FR-L-53).
# Ten-part layout (DD-1); part 8 holds the section 5.2 classifiers (Skill, Bash,
# Monitor, edits, Agent/Task, Cron/Schedule, escape and MCP tools); others NONE.
# launch-level-guard-version: 2

# 1. Settings
export LC_ALL=C
set -u -o pipefail
set -f
umask 077
```

### src/superclaude/hooks/scripts/launch-level-guard.sh:146-167

```bash
# Any exit other than 0 or a deliberate deny is an internal failure. A governed
# session fails closed (LL-BROKEN, LL-NOBIND in the prompt branch); an ordinary
# session is never blocked by a failure.
LL_GOVERNED=0
LL_BRANCH=
ll_on_exit() {
    local rc=$?
    trap - EXIT
    if [ "$rc" = 0 ] || { [ "$rc" = 2 ] && [ "$LL_DENIED" = 1 ]; }; then
        exit "$rc"
    fi
    if [ "$LL_GOVERNED" != 1 ]; then
        exit 0
    fi
    if [ "$LL_BRANCH" = prompt ]; then
        ll_say LL-NOBIND
    else
        ll_say LL-BROKEN
    fi
    exit 2
}
trap ll_on_exit EXIT
```

### tests/hooks/test_launch_level_guard.py:112-145

```python
def _bin(tmp_path: Path, with_jq: bool = True) -> Path:
    bindir = tmp_path / "bin"
    bindir.mkdir(exist_ok=True)
    tools = ["cat", "sed", "tr", "mkdir", "mv", "ln", "rm"] + (
        ["jq"] if with_jq else []
    )
    for tool in tools:
        found = shutil.which(tool)
        assert found, tool
        (bindir / tool).symlink_to(found)
    return bindir


def _env(home: Path, bindir: Path) -> dict[str, str]:
    env = {k: v for k, v in os.environ.items() if k != "CLAUDE_CONFIG_DIR"}
    env["HOME"] = str(home)
    env["PATH"] = str(bindir)
    return env


def _run(payload, tmp_path: Path, script: Path = HOOK, with_jq: bool = True):
    home = tmp_path / "home"
    home.mkdir(exist_ok=True)
    stdin = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
    bindir = tmp_path / "bin"
    if not bindir.exists():
        _bin(tmp_path, with_jq)
    return subprocess.run(
        [BASH, str(script)],
        input=stdin,
        capture_output=True,
        env=_env(home, bindir),
        timeout=10,
    )
```

### tests/hooks/test_launch_level_guard.py:248-273

```python
def _faulty_copy(tmp_path: Path, stub: str) -> Path:
    """Copy of the script with one line made "exit 7", to drive the EXIT trap."""
    text = HOOK.read_text()
    marker = FAULT_LINES[stub]
    assert text.count(marker) == 1
    copy = tmp_path / "guard-fault.sh"
    copy.write_text(text.replace(marker, "exit 7"))
    return copy


# --- script text -----------------------------------------------------------


def test_script_is_executable_with_version_line():
    assert os.access(HOOK, os.X_OK)
    lines = HOOK.read_text().splitlines()
    assert lines[0] == "#!/bin/bash"
    assert "# launch-level-guard-version: 2" in lines[:10]


def test_script_text_never_names_the_joined_store_path():
    assert ".claude/state" not in HOOK.read_text()


def test_script_passes_bash_syntax_check():
    assert subprocess.run([BASH, "-n", str(HOOK)]).returncode == 0
```

### tests/cli/test_verify_sync_hooks.py:155-161

```python
def test_V3_missing_from_freshness_scripts():  # noqa: N802 — V1-V7 are release-spec §9 scenario IDs
    """V3 (release-spec §9): remove one entry from _FRESHNESS_SCRIPTS → verify-sync reports MISSING-from-installer error. Maps to: AC-1.3."""
    with _temporarily_mutate_freshness_list(remove=("auggie-flag-clear.sh",)):
        result = _run_verify_sync()
    assert result.returncode != 0
    assert "MISSING from _FRESHNESS_SCRIPTS" in result.stdout
    assert "auggie-flag-clear.sh" in result.stdout
```

### .dev/issues/950/worker-design/design-report.md:245-248

```text
| WP | Content | Depends on | Exit check |
|---|---|---|---|
| W1 | Skeleton in log mode only: K1, K2, K3, K10, the `hooks.json` entry, `_FRESHNESS_SCRIPTS` entry, rewritten `:999` test, registration tests. The script records, for sessions with a handle, the facts the later packages need: payload field names, whether `orca` is on PATH, which `ORCA_*` and `CLAUDE_CODE_*` variables exist, elapsed time. It cannot block | none | `make verify-sync` clean; `tests [line cut at 400 chars for the brief; full line in the file]
| W0 | Capture fixtures from W1's log and from one live worker run: preamble wording, transcript entry shapes (user message, tool call, tool result, compaction summary, queued interrupt), Stop-time transcript completeness (is the final `worker_done` call and result already in the file when Stop fires?) | W1 | Fixture files in `tests/hooks/fixtures/` (path to be confirmed against the existing folde [line cut at 400 chars for the brief; full line in the file]
```

### .dev/issues/950/worker-spec/merged-requirements.md:213-226

```text
Values: `off`, `log`, `enforce`. First hit wins:

| Order | Source | Rule |
|---|---|---|
| 1 | File `~/.claude/state/worker-stop/mode` (NEW, account-wide) holding `off` | Always wins, even over env `enforce` |
| 2 | Env `SUPERCLAUDE_WORKER_STOP_GUARD` (NEW) | Lets the owner test `enforce` on one session; it replaces the earlier name `SC_WORKER_STOP_GUARD` |
| 3 | The same file, any other valid value | `log` or `enforce` |
| 4 | Default | `log` |

- An invalid or unreadable value means `log`, never `off` and never `enforce`.
- There is no `disabled` file.
- Every log row records `mode_source` and the mode file's mtime.
- Writing `off` to the file disables the hook on the next stop without editing `settings.json`. In `off` the hook performs no Orca lookup.
- Only the owner or a maintainer flips the mode. The hook never writes the mode file, and this spec forbids a worker from writing it. This is a behavioural rule, not a security boundary: same-account permissions cannot stop a write, and the mtime does not prove authorship.
```

### .dev/issues/950/worker-spec/merged-requirements.md:231-243

```text
NEW log `~/.claude/state/worker-stop/decisions.jsonl`, one JSON line per event key:

| Group | Fields |
|---|---|
| Identity | version, time, session ID, task ID, dispatch ID |
| Mode | mode, `mode_source`, mode-file mtime |
| Signals | each signal as `yes`, `no` or `unknown` (identity, settled, fenced, pending ask, interrupt) |
| Verdict | decision, reason code, blocks |
| Cost | elapsed ms, `orca_exit` |
| Ask | ask message ID |
| Diagnostics | env session ID, payload session ID |

The log holds no transcript text, tokens or report contents. It rotates at 1 MiB keeping one prior file. A logging failure allows.
```

### .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-045225/source.md:1-1

```text
Plan work package W1 of issue 950: the log-only skeleton of the worker-stop hook, as in .dev/issues/950/worker-design/design-report.md work package table lines 247-254 (row W1) and .dev/issues/950/worker-design/design-addendum-answer4.md. Scope: K1, K2, K3, K10, the hooks.json entry, the _FRESHNESS_SCRIPTS entry, the rewritten test at tests/cli/test_install_hooks.py:999 and the registration tests; the script records, for sessions with an Orca terminal handle, the facts later packages need (payload field names, whether orca is on PATH, which ORCA_* and CLAUDE_CODE_* variables exist, elapsed time); a Stop with no handle writes nothing. The hook stays log-only: it logs would-block decisions and never blocks, never sends an Orca message, and keeps the rule that a file set to off beats an environment value enforce (owner answer 6). Exclude W4, W8, the StopFailure retry hook, the answer 5 allow row E9 and W10. Exit check: make verify-sync clean; tests/cli and tests/hooks pass; a no-handle Stop writes nothing. Plan only: no code edit, no commit, no push.
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| INF-001: the log-only skeleton of the worker-stop hook, as in .dev/issues/950/worker-design/design-report.md work packa... | T1 card | not matched by containment (ratio 0.3846) | .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-045225/source.md:1 |
| INF-002: Scope: K1, K2, K3, K10, the hooks.json entry, the _FRESHNESS_SCRIPTS entry, the rewritten test at tests/cli/te... | T1 card | covered (Task 3, ratio 0.6429) | .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-045225/source.md:1 |
| INF-003: the script records, for sessions with an Orca terminal handle, the facts later packages need (payload field na... | T1 card | covered (Task 2, ratio 0.619) | .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-045225/source.md:1 |
| INF-004: a Stop with no handle writes nothing... | T1 card | covered (Task 7, ratio 1.0) | .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-045225/source.md:1 |
| INF-005: The hook stays log-only: it logs would-block decisions and never blocks, never sends an Orca message, and keep... | T1 card | not matched by containment (ratio 0.4545) | .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-045225/source.md:1 |
| INF-006: Exclude W4, W8, the StopFailure retry hook, the answer 5 allow row E9 and W10.... | T1 card | not matched by containment (ratio 0.1818) | .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-045225/source.md:1 |
| INF-007: Exit check: make verify-sync clean; tests/cli and tests/hooks pass; a no-handle Stop writes nothing.... | T1 card | covered (Task 7, ratio 0.6667) | .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-045225/source.md:1 |
| INF-008: Plan only: no code edit, no commit, no push.... | T1 card | not matched by containment (ratio 0.2) | .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-045225/source.md:1 |
