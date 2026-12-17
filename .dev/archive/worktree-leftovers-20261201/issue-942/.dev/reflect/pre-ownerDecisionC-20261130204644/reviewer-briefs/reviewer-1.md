# Reviewer brief 1 (persona: analyzer; UC-1 pre-execution review of a plan)

## T1 card excerpt

Verbatim from `.dev/reflect/pre-ownerDecisionC-20261130204644/t1-card.md`: risk register, recommendations and defects found by the Tier 1 analyst (the analyst did not write the plan). Your job is to attack these and find what they missed.

### (iii) Risk register

- R1, overlap with issue 949: the "separate lines" claim depends on 949's edits (plan:23), which the plan could not read. The new tests are appended at the end of `tests/skills/test_issue_orca_worktree.py` (plan:106); if 949 also appends there, the merge conflicts at the end of that file. `finish()`, `WARNING_ORDER`, docstring lines 23-40, the `SKILL.md` Error handling row and the `claim.md` Wave 7 table are shared surfaces. [INFERRED]
- R2, tests outside the plan's run list import the script: `tests/skills/test_issue_l2_install.py:25,585`, `tests/hooks/test_launch_level_pre_push.py:31`, `tests/hooks/test_launch_level_guard_worker.py:347`. Task 6 runs only two test files (plan:134). Grounded for the imports; the regression itself is [INFERRED].
- R3, blast radius: `finish()` runs on every claim and every coordinator worktree step; a bug in the writer reaches both. Mitigation in the plan: the writer returns "refused" and never changes `status`.
- R4, an invalid settings file now causes two failures: the writer refuses (`W-WORKER-SETTINGS-FAILED`), then the launch preflight reads the same file with `read_settings` and fails at `orca_worktree.py:1047-1048` (`W-ENFORCEMENT-ABSENT`). The remedy text should say so. [INFERRED]
- R5, hand-off to the coordinator path: a worker started through `worker-start` never runs the preflight; the file is read only by Claude Code.
- R6, the contract bullet rides on an unverified fact (G3). If Task 7 finds the setting does not remove the text, the bullet is wrong in a normative file.
- R7, ordering: Task 4 edits the contract before Task 7 can show the behaviour; Tasks 3 and 4 each run `make sync-dev` and `make verify-sync` (repeated, harmless).
- R8, the plan can halt `/sc:implement`: Task 6's launch-order test needs `launch_scene`, a re-`respond` of `worktree-list` and `agent-launch` with an `effect`, then `run_wt` and `run_launch`; if response counters are not reset between `run_wt` and `run_launch` the wrong response is served. The read-only `.claude` test leaves a directory that `tmp_path` cleanup may fail to remove unless the test restores the mode. [INFERRED]

### (iv) Recommendations

- Task 1 (plan:40): add "catch `(OSError, ValueError)` around read and parse"; add a Task 5 case for a non-UTF-8 file (bytes unchanged, status unchanged, warning `W-WORKER-SETTINGS-FAILED`). Criterion: the new test passes and the function never raises.
- Task 1, "unchanged" test (plan:42): compare with `is False` and `== "false"`; Python's `0 == False` would otherwise count `0` as already set. Criterion: a test with `"promptSuggestionEnabled": 0` yields "written".
- Task 3 (plan:80): insert the new `claim.md` paragraph after the remedy table, or before the "Remedy lines of the worktree warning codes" sentence; `claim.md:109` ends with a colon that introduces the table at `claim.md:111`. Criterion: `claim.md:109` still ends directly above the table.
- Task 2 acceptance (plan:70): replace the "no file outside the repository" check with a before and after hash of `~/.claude/settings.json`, or drop that clause. Criterion: the line names a command that can fail.
- Task 4 (plan:91): add `Depends on: Task 2`; either reword the bullet to "is intended to" or move Task 4 after the Task 7 live-check results. Criterion: no sentence in the contract states observed behaviour before it has been observed.
- Task 6 (plan:134): extend the run command to `tests/skills/test_issue_l2_install.py tests/hooks/test_launch_level_pre_push.py tests/hooks/test_launch_level_guard_worker.py`. Criterion: they pass.
- Task 7 (plan:144): write the artifact path repo-relative. Criterion: the path starts with `.dev/tasks/`.
- Constraints (plan:19): repeat "no commit, push or PR" in Task 6's acceptance. Criterion: the line appears in a task, not only in Constraints.
- Task 5, read-only test (plan:115): require restoring `.claude` to mode 0o755 in a `finally`. Criterion: `tmp_path` cleanup raises nothing.


### Defects only visible at implementation

- D1, paragraph placement (Task 3): `claim.md:109` ends "…Remedy lines of the worktree warning codes (printed in the final output below):" and the table starts at `claim.md:111`. The plan says to add a paragraph "after the paragraph that describes the copy and the first-tab close" (plan:80); done literally it separates the colon from the table.
- D2, `_check_repo_setup_gated` risk in Task 4: none found. The regex at `test_worker_contract.py:903-908` does not match `` `.claude/settings.local.json` ``. The bullet is inside `_duties()` (`test_worker_contract.py:3617-3620`), so `_bullet` finds exactly one line.
- D3, fake git trap: none found. The suite uses real git with `GIT_CONFIG_*` isolation (`test_issue_orca_worktree.py:127-128`); the new `ls-files -- .claude/settings.local.json` is a separate invocation from `tracked_under` (`orca_worktree.py:425-432`), so the existing "git cannot say" test (`:760-775`) is unaffected.
- D4, existing tests the new code would break: none found. `test_fo18_exact_commands_and_no_forbidden_flag` (`:853-886`) asserts only the Orca calls; the `launch` tests that compare `tree_listing(wt)` and `git status --porcelain` (`:2278-2290`) never run the worktree step; `test_st4_script_has_no_forbidden_orca_flag…` (`test_issue_protocol.py:486-516`) matches only `--[a-z]…` strings.
- D5, weak acceptance line (Task 2): `git diff --name-only` cannot list files outside the repository (plan:70).
- D6, TOCTOU: check order is `first_symlink`, `ls-files` (subprocess), read and parse, `mkdir`, `mkstemp` and `os.replace`. `atomic_write_text` protects only the final path component (docstring `orca_worktree.py:186-190`). If `.claude` is swapped for a symlink after the check, `mkstemp(dir=path.parent…)` and `os.replace` go through it. There is also a lost-update window between read and replace (Claude Code can write `settings.local.json` itself when a person chooses "always allow", for example in a reused worktree with a running agent). Re-running `first_symlink` just before the write narrows the window and does not close it; no agent has started in a newly created worktree, so exploitability is low. [INFERRED]
- D7, Task 6 launch-order test: works in principle (`launch_scene` supplies worktree, record and prompt, `run_wt` reuses it); the executor must reset or re-`respond` `worktree-list` and `agent-launch` after `launch_scene` set them; the plan says this for `agent-launch` only (plan:127). [INFERRED]
- D8, not run: the plan's tests were not run and no code exists, so none of the new behaviour is verified beyond the reads.


## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-11-30T20:39:52Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-942 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-942

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:183-201

```python
def atomic_write_text(path: Path, text: str) -> None:
    """Write ``text`` to ``path`` through a random, exclusive temp file and a rename.

    A fixed temp name next to the target could be a planted symlink that a plain
    ``write_text`` would follow. ``mkstemp`` creates a fresh name with O_EXCL, and
    ``os.replace`` swaps the directory entry, so a symlink or hard link at the
    final name is replaced, never written through.
    """
    fd, tmp_name = tempfile.mkstemp(
        dir=path.parent, prefix=path.name + ".", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, path)
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise
```

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:435-447

```python
def first_symlink(root: Path, target: Path) -> Path | None:
    """The first symlink among the components of ``target`` below ``root``, if any.

    A symlinked directory in the worktree (a tracked symlink arrives through git)
    would send the copy to wherever it points, so every component is checked, not
    only the ones that resolve outside the worktree.
    """
    current = root
    for part in target.relative_to(root).parts:
        current = current / part
        if current.is_symlink():
            return current
    return None
```

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:538-577

```python
def finish(
    out: Outcome,
    row: dict | None,
    wt: str,
    source: Path,
    number: int,
    main_common: str,
    status: str,
    key: str | None,
) -> None:
    """Check the worktree, copy the issue directory into it, write the record."""
    out.path, out.match_key = wt, key
    out.branch = short_branch(row) if row else None
    common = git_common_dir(wt)
    if common is None or real(common) != real(main_common):
        out.fail(
            "W-WORKTREE-STALE",
            f"{wt} does not belong to this repository (git common dir differs)",
        )
        return
    tracked, known = tracked_under(wt, number)
    out.tracked_files, out.tracked_known = sorted(tracked), known
    dest = Path(wt) / ".dev" / "issues" / str(number)
    if not source.is_dir():
        out.fail("W-WORKTREE-COPY-FAILED", f"source directory {source} is missing")
        return
    if real(str(source)) != real(str(dest)):
        named, errors = copy_issue_dir(source, dest, number, tracked, known, Path(wt))
        if errors:
            out.fail("W-WORKTREE-COPY-FAILED", "; ".join(errors))
            return
        if named:
            out.note("W-WORKTREE-COPY-FAILED", "not copied as is: " + "; ".join(named))
    try:
        write_record(source, str(Path(wt).resolve()), status)
    except OSError as exc:
        out.fail("W-WORKTREE-COPY-FAILED", f"could not write {RECORD_NAME}: {exc}")
        return
    out.status = status

```

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:957-970

```python
def read_settings(path: Path, required: bool) -> tuple[dict, str | None]:
    """The settings object at ``path`` and why it could not be used, else None."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return (
            {},
            f"{path} does not exist (run superclaude install)" if required else None,
        )
    except (OSError, ValueError) as exc:
        return {}, f"{path} cannot be read as JSON: {exc} (fix that file)"
    if not isinstance(data, dict):
        return {}, f"{path} is not a JSON object (fix that file)"
    return data, None
```

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1045-1055

```python
    for name in ("settings.json", "settings.local.json"):
        path = Path(wt) / ".claude" / name
        data, why = read_settings(path, required=False)
        failures += [why] if why else []
        files.append((path, data))
    for path, data in files:
        if data.get("disableAllHooks") is True:
            failures.append(
                f"{path} sets disableAllHooks to true, so no hook runs (remove that "
                "setting; the claim never edits it)"
            )
```

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:230-239

```python
WARNING_ORDER = [
    "W-ORCA-LIST-FAILED",
    "W-ORIGIN-BASE-MISSING",
    "W-WORKTREE-CREATE-FAILED",
    "W-WORKTREE-AMBIGUOUS",
    "W-WORKTREE-STALE",
    "W-WORKTREE-COPY-FAILED",
    "W-ORIGIN-BASE-STALE",
    "W-FIRST-TAB-LEFT",  # cosmetic: an empty tab to close by hand, so it ranks last
]
```

### .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:32-59

````markdown
## Task 1: Add the worker settings writer to the worktree script

Start condition: from the worktree root run `git fetch origin` and `git diff HEAD origin/integration -- src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`. If issue 949's pull request has merged and the diff is not empty, rebase on `origin/integration` before editing; if it has not merged, continue, because the code below is a separate function that edits none of the lines 949 is described as changing.

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, directly after `write_record` (defined at line 518 at HEAD aa48fb18e), add two module constants and one function. Reuse `atomic_write_text` (line 183), `first_symlink` (line 435) and `run` (line 132) as they are; add no new import beyond what the file already has.

- Constants: `SETTINGS_REL = (".claude", "settings.local.json")` and `SUGGESTION_ENV = "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"`.
- Function `prepare_worker_settings(wt: str) -> tuple[str, str]` returns `("written" | "unchanged" | "refused", reason)` and never raises.
- Refuse, writing nothing and returning the reason, when any of these holds: a component of the path below `wt` is a symlink (use `first_symlink(Path(wt), target)`); `git -C <wt> ls-files -- .claude/settings.local.json` fails or lists the path (the file is tracked or git cannot say); `.claude` exists and is not a directory; the existing file cannot be read or is not valid JSON; the parsed value is not an object; or the `env` entry exists and is not an object.
- Merge: start from the parsed object (or an empty one when the file is absent), set `promptSuggestionEnabled` to `false`, and set `env["CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"]` to the string `"false"`, creating `env` when missing. Every other key and every other `env` entry keeps its value and its position. These two keys are overwritten even when a person had set them differently, because the file is worker-only.
- Return `"unchanged"` without writing when the parsed file already holds both values exactly (`false` and `"false"`).
- Otherwise create `.claude` when missing (`mkdir(parents=True, exist_ok=True)`), then write `json.dumps(data, indent=2) + "\n"` with `atomic_write_text`, and return `"written"`. Any `OSError` from the mkdir or the write returns `"refused"` with the error text and leaves the old file as it was (the helper removes its temp file on failure).

Acceptance criteria:
- For an absent file the function writes exactly this text and returns `written`:

```json
{
  "promptSuggestionEnabled": false,
  "env": {
    "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION": "false"
  }
}
```

- For a file such as `{"permissions": {"allow": ["Bash(ls)"]}, "env": {"FOO": "1"}}` the written result still holds `permissions` and `FOO` unchanged and adds the two keys; for an invalid or non-object file the bytes on disk are unchanged and the function returns `refused` with a reason that names the file.
- `atomic_write_text` (callers `cmd_prompt` line 805, `record_launch` line 1662, `write_record` line 518, `write_launch_result` line 244) and `read_settings` (caller `enforcement_preflight` line 998) are unchanged, so those callers behave as before; a file written by the new function parses with `read_settings` and carries no `disableAllHooks`, so `enforcement_preflight` (lines 1045-1055) adds no failure for it.

````

### .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:60-71

````markdown
## Task 2: Call the writer from finish() and register its warning code

Depends on: Task 1

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, inside `finish()` (line 538), call the writer after the issue-folder copy block succeeds (after the `if errors:` return and the optional `out.note` for copied files, before the `try: write_record(...)` block). When it returns `refused`, call `out.note("W-WORKER-SETTINGS-FAILED", reason)`; never call `out.fail` and never change `out.status`. Add `"W-WORKER-SETTINGS-FAILED"` to `WARNING_ORDER` (line 230) directly after `"W-WORKTREE-COPY-FAILED"` and before `"W-ORIGIN-BASE-STALE"`; `Outcome.as_dict` (line 276) uses `WARNING_ORDER.index`, so an unlisted code would raise `ValueError`. In the module docstring paragraph that describes the `worktree` step (lines 23-40 at HEAD), add `git -C <wt> ls-files -- .claude/settings.local.json` to the sentence that lists the only commands the step runs (lines 28-32), and add one sentence after "a reused worktree gets no `terminal` call." saying the step also writes the worker-only settings file and that a refusal is the non-fatal warning `W-WORKER-SETTINGS-FAILED`. The docstring has no code list, so nothing else there changes.

Acceptance criteria:
- `finish()` has two callers, `cmd_worktree` (calls at lines 676 and 737) and its inner `reuse_record` (call at line 652), so the file is prepared for a created worktree, a reused worktree and a worktree reused from the record when `orca worktree list` fails.
- When the copy fails (`W-WORKTREE-COPY-FAILED`, status `failed`), no settings file is written, because `finish()` returns before the call.
- The JSON keys printed by the `worktree` step are unchanged (`status`, `path`, `branch`, `match_key`, `warning`, `detail`, `tracked_files`, `tracked_known`); on the happy path `warning` stays `null`, so `test_fo18_exact_commands_and_no_forbidden_flag` in `tests/skills/test_issue_orca_worktree.py` still passes unedited, and the list of Orca calls it asserts is unchanged (the writer calls only `git`, never `orca`).
- `cmd_launch` (line 1739), `enforcement_preflight` (line 998) and `read_settings` (line 957) have no diff in this task, and `git diff --name-only` for the whole change lists neither `src/superclaude/skills/ccsession-tag/ccsession-orca` nor any file outside the repository (the owner's `~/.claude/settings.json` is not edited).

````

### .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:89-99

````markdown
## Task 4: Add one coverage-limit bullet to the worker contract and pin it

Edit `src/superclaude/core/WORKER-CONTRACT.md`: add one bullet directly after the bullet that begins "Worktree, then worker." (line 316 at HEAD aa48fb18e), reading in substance: "Worker settings. The worktree step also writes a worker-only `.claude/settings.local.json` that sets Claude Code's prompt suggestions off, so the input box of the worker started there normally shows no grey suggestion. It covers only worktrees that step prepared; a worker started in any other worktree, a worker already running and a person's own session keep suggestions, and for them the rule is unchanged: when the input box holds text that the read cannot tell from a person's unsent draft, the coordinator types nothing." Use the installed-skill wording of the neighbouring bullet; name no `src/superclaude/...` path in this text, and do not write the substring `--worktree new-child` on the line.

Edit `tests/skills/test_worker_contract.py`: add one `RULE_PHRASES` entry (key without the `api-error-` prefix, for example `"worker-settings-coverage"`, value `(None, [fragments of the bullet])`) so the presence and removal tests that are parametrized over `RULE_PHRASES` cover it, and one test, in the style of the existing tests that call `_bullet(start)` (defined at line 3787; for example the test at line 4001), that the new bullet appears once and after the "Worktree, then worker" bullet.

Acceptance criteria:
- `git diff -U0 -- src/superclaude/core/WORKER-CONTRACT.md` shows exactly one added line and no removed line, so the input veto (line 141), the S3 and S11 gates (lines 124 and 132), the idle-prompt continuation lines (lines 321-324) and every line pinned by the tests at lines 241, 370, 531 and 3916 and 4007 keep their text.
- `uv run pytest tests/skills/test_worker_contract.py -v` passes in full, including the test that every line holding `--worktree new-child` also holds `--setup skip` (lines 920-932).
- `make sync-dev` and `make verify-sync` still exit 0 if the first needs a re-run after this edit.

````

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| INF-003 merge, valid JSON, atomic rename | T1 (writer) | covered (mechanical 0.769 to Task 5; real owner Task 1) | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:32 |
| INF-004 file untracked, never staged | T1, T3, T6 | covered | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:32 |
| INF-005 where: worktree step, covers claim launch and coordinator start | T1, T2 | covered (mechanical match picked Task 7) | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:60 |
| INF-007 do not edit ~/.claude/settings.json or ccsession-orca | Constraints, T2 acceptance | partly (check cannot see files outside the repo) | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:60 |
| INF-012 overlap and order with issue 949 | Constraints, T1 start condition | covered, 949 line ranges UNVERIFIED | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:32 |
