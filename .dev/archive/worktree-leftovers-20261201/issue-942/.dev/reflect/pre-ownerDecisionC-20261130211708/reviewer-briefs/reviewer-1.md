# Reviewer brief 1 (persona: analyzer; UC-1 pre-execution review of a plan)

## T1 card excerpt

Verbatim from `.dev/reflect/pre-ownerDecisionC-20261130211708/t1-card.md` (sections 5 to 10: which findings of the first review the new plan fixes, claim checks, defects, gaps, risks, recommendations), headings lowered one level. The analyst did not write the plan. Your job is to attack these and find what they missed. The plan is the REGENERATED version of an earlier plan that failed its review (2 blocking, 11 medium findings).

### 5. Fixes of MF-01 to MF-13

| MF | Verdict | Evidence |
|---|---|---|
| 01 | Mostly fixed | plan:156-158 read before any prompt, with an unprepared control. Residuals D6, G3 and D7. |
| 02 | Fixed in form | plan:67, 73 and 167 use `sha256sum` before and after. The sha256sum command is observable: both `~/.claude/settings.json` and `~/.claude/WORKER-CONTRACT.md` exist (the first was modified on Nov 30 16:25). Residual D5. |
| 03 | Partly | plan:44 restores the mode with `os.chmod`. D2. |
| 04 | Fixed in code | plan:40 catches `OSError`, `ValueError` and `RecursionError`. G2: no test for the third. |
| 05 | Fixed | plan:22. `git check-ignore -v .claude/settings.local.json` printed `.gitignore:127:.claude/*`. |
| 06 | Fixed | plan:41, with the test at plan:121. `guarded_record_path` (`orca_worktree.py:372-381`) only checks the common dir, so a record at the main checkout passes (reproduced by reading the code). |
| 07 | Fixed | The "not copied as is" note path (`orca_worktree.py:569-570`) does not return before the writer. |
| 08 | Fixed | plan:65. |
| 09 | Partly | D3. |
| 10 | Fixed | plan:122. A new inode is guaranteed because `mkstemp` creates the temp file before `os.replace`. |
| 11 | Mostly | All 8 files exist. D8. |
| 12 | Not fixed | D1. |
| 13 | Fixed | `claim.md:109` ends with a colon. The table is at lines 111-120 and is followed by a blank line and `## Wave 8`. The paragraph goes after line 120. |

### 6. Claim checks (read against the code)

- `orca_worktree.py` lines hold at HEAD `aa48fb18e`:
  - `run` 132, `atomic_write_text` 183 (`os.chmod(tmp_name, 0o644)` at 197, `os.replace` at 198), `WARNING_ORDER` 230-239, `Outcome.as_dict` 276 (`WARNING_ORDER.index` at 279).
  - `first_symlink` 435 (it needs a target below `root`, and checks the final component too), `write_record` 518.
  - `finish` 538-576 (copy block 564, errors return 566-568, "not copied as is" note 569-570, `write_record` try 571-575).
  - Call sites 652 (`reuse_record`, nested in `cmd_worktree`), 676 and 737.
  - `read_settings` 957, `enforcement_preflight` 998 (settings loop 1045-1049, `disableAllHooks` 1050-1055), `cmd_launch` 1739. The launch argv is built at 1826-1829.
  - `stat`, `json`, `os` and `tempfile` are already imported, so no new import is needed.
- `git rev-parse --absolute-git-dir` against `--git-common-dir` does tell a main checkout from a linked worktree. In a main checkout they name the same folder. The common dir is printed relative, as `.git`, so the plan's "resolved against `wt`" step is needed. In a linked worktree the git dir is `<main>/.git/worktrees/<name>`, which differs. Git here is 2.47.3. The script already uses `--path-format=absolute` in `git_common_dir` (`orca_worktree.py:298-302`), which would give the common dir without the extra step (D9).
- `os.chmod` after `atomic_write_text` does restore the recorded mode. Between `os.replace` (198) and the chmod the new file sits at 0644 (D2).
- The both-warnings path is producible. `copy_issue_dir` names a tracked file as "tracked in the worktree, not copied" at `orca_worktree.py:487-489`, before it compares content, so the plan's "whose content differs" clause is unnecessary. `as_dict` then prints `W-WORKTREE-COPY-FAILED` as the warning, with `also W-WORKER-SETTINGS-FAILED: <reason>` in the detail, matching plan:136. `test_fo14_prev_files_and_tracked_files` (`tests/skills/test_issue_orca_worktree.py:732`) already builds such a scene.
- The eight consumer test files named in plan:143 all exist. Each contains at least one mention of `orca_worktree`, `refs/claim.md`, `WORKER-CONTRACT` or `sc-issue-protocol` (grep counts 1 to 6). I did not read each file, so whether each one loads the script or only names it is unchecked.
- Helpers and names confirmed in the test file:
  - Helpers: `launch_scene` 1345, `run_launch` 1383, `launch_calls` 1401, `tree_listing` 1405, `run_wt` 354, `orca_calls` 376, `created_scene` 397, `add_worktree` 333, `listing` 321, `row` 301, `main_row` 350, `git_repo` 181, `issue_dir` 341.
  - The `"effect"` mechanism is documented at lines 33-39 and run at lines 62-63. There are 118 test functions.
  - The test file at 2278-2290 compares `tree_listing(wt)` after `run_launch` only, so it is unaffected.
- `WORKER-CONTRACT.md`: line 124 is the S3 row, 132 is the S11 row, 139 is A3, 141 is the input veto and 316 is "Worktree, then worker." Lines 321-324 are the wake-order and continuation bullets. The `_check_repo_setup_gated` regex (`test_worker_contract.py:903-908`) does not match `` `.claude/settings.local.json` ``; a backticked `orca_worktree.py` would match. `_bullet` is at 3787 and the test at 4001 uses it.
- SKILL.md line 91 is the Wave 7 step and line 161 the Error handling row. `test_issue_protocol.py:449-460` and the assertions at 262-276 are as the plan says.
- Task 7 now captures before any prompt (plan:156). `orca agent launch --help` prints `Usage: ... [--prompt <text>] ...` and an example with no prompt, so a launch without `--prompt` is accepted by this Orca (D7).
- The plan's external-checksum procedure is observable. `Makefile` `sync-dev` writes under `.claude/` in the repository; I read only its first lines.
- Nothing in `src/` or `~/.claude/settings.json` mentions `promptSuggestion` or `PROMPT_SUGGESTION`, so no existing setting competes with the new file.

### 7. Defects D

- D1, Task 1 start condition (plan:35). The ref `origin/ironbelly/issue-949` does not exist. `git rev-parse --verify origin/ironbelly/issue-949` printed nothing and `git log origin/integration..origin/ironbelly/issue-949` failed with "bad revision". A local branch `ironbelly/issue-949` exists (at `8920e4c9b`, checked out in `/home/coder/workspaces/worktrees/IronClaude/issue-949`). It has no commit that touches `orca_worktree.py`, and its working tree shows no uncommitted change to that file. The literal command therefore hits the plan's own "branch does not exist, wait for the coordinator" clause and stalls the executor. The real evidence is that 949 has not edited the script yet.
- D2, Task 1 (plan:44). "A failure of the mkdir, the write or the mode restore … leaves the old file as it was" is wrong for the mode restore. `atomic_write_text` has already replaced the file by then, so a failed chmod leaves the new content at 0644. The 0644 window between replace and chmod is real for a 0600 file. A keyword `mode` on the helper would avoid both, but the plan declares the helper unchanged (plan:59).
- D3, Task 4 (plan:96). The bullet says "text after the prompt mark is never an empty prompt", which is a definition of "empty prompt". plan:28 puts that definition out of scope ("a separate change"). The new Task 4 test (plan:98) also pins "empty prompt" in the bullet.
- D4, delivery paths. plan:67, 143, 153, 164 and 167 use `./artifacts/...`, which is package-relative. The first card asked for repo-relative `.dev/tasks/to-do/<pkg>/artifacts/...`.
- D5, Task 2 (plan:67, 73, 167). The "before" reading is taken "before the first edit of this task", after Task 1's edit. It should precede the plan's first edit. Also `~/.claude/settings.json` changes with the owner's live sessions and `superclaude install` runs elsewhere; the file was modified on Nov 30 16:25. A difference then fails the plan's check for a cause outside the plan. The text should say to attribute a change before concluding.
- D6, Task 7 (plan:156). "At once, before anything is typed" does not allow for the ccsession wrapper question ("Session name (Enter or Ctrl+C = untagged; untagged after 30s):"), which `tests/skills/test_issue_orca_worktree.py:1326-1334` and the script docstring (lines 58-61) show on a launch screen. A read at that moment is not the Claude input box. [INFERRED: the prompt-less path was not run.]
- D7, Task 7 (plan:156, 165). The text calls the prompt-less launch UNVERIFIED. `orca agent launch --help` shows `--prompt` as optional, so the plan can state this and keep the fallback.
- D8, Task 6 (plan:143). "A failure that also occurs on `origin/integration` without this change" names no way to run the baseline. A checkout of `origin/integration` is not allowed by this repository's worktree rules without Orca.
- D9, Task 1 (plan:41). The two extra `git rev-parse` calls are avoidable. `finish()` already holds `main_common`, and `main_checkout(main_common)` (`orca_worktree.py:305-307`) gives the main checkout; comparing `real(wt)` with it is one comparison and no new command in the docstring.
- D10, plan:71 and 70. "When the copy step fails with errors, no file is written" is true. The same holds for a missing source (`orca_worktree.py:561-563`) and for the stale-worktree return (552-557), which the plan does not say.

### 8. Gaps G

- G1, INF-014 (no commit, push or PR): only in Constraints (plan:19), as before. `source.md:24`.
- G2, INF-021 (RecursionError): plan:40 lists it, but the refusal list in Task 5 (plan:118) has no deeply nested JSON case.
- G3, INF-011 and MF-01: the second read after a multi-step turn has no unprepared control (plan:158-159). The pass rule needs a control that shows a suggestion after the same turn, otherwise a bare `❯` proves nothing. Capture D2 (`SUMMARY.md:10`) shows an unprepared session also reads bare after one turn.
- G4, INF-007: the wrapper is covered by `git diff --name-only` only for the repository copy `src/superclaude/skills/ccsession-tag/ccsession-orca`, which exists. The installed Coder-image copy is not checked.

### 9. Risks R

- R1, overlap with 949: lower than before. 949's branch has no script commit and no uncommitted change. Its approved plan was not readable here, so what it will touch later is UNVERIFIED. Both plans append to the same test file.
- R2, blast radius: `finish()` runs on every claim and every coordinator worktree step. The writer returns "refused" and never changes `status`.
- R3, a refused file produces two failures. The writer reports `W-WORKER-SETTINGS-FAILED`, and the launch preflight reads the same invalid file through `read_settings` and fails (`orca_worktree.py:1045-1049`). The remedy text should say so. [INFERRED]
- R4, TOCTOU between the symlink check and `mkstemp`: only the final path component is protected (docstring of `atomic_write_text`). Low exploitability.
- R5, the settings `env` value type and its precedence against a process-level variable are UNVERIFIED (plan:26). Task 7 settles it, and it is run by a person.
- R6, `test_rule_check_fails_when_rule_removed` (`test_worker_contract.py:1241`) replaces each fragment everywhere in the text. A fragment that also occurs elsewhere is still removed, so the test is sound, but fragments should be unique to the bullet for the presence test to mean anything.
- R7, the `check-ignore` test depends on the checkout's `.gitignore`. It is skipped outside a git checkout.

### 10. Recommendations

1. Task 1 start condition (plan:35): replace `origin/ironbelly/issue-949` with the local branch `ironbelly/issue-949` and add its working tree. State that nothing touches the script today. Success: the command prints nothing and does not fail.
2. Task 1 (plan:44): move the mode restore into the write (a keyword `mode` on `atomic_write_text` with default 0o644), or say that a failed chmod leaves the new content. Success: no sentence claims "old file as it was" for a chmod failure.
3. Task 4 (plan:96, 98): drop the sentence "text after the prompt mark is never an empty prompt" and the "empty prompt" pin, and keep only the coverage limit. Success: plan:28 and the bullet agree.
4. Task 2 (plan:67): take the baseline `sha256sum` before Task 1 and add "if the two readings differ, check who changed the file before blaming the plan". Success: the baseline precedes the first edit.
5. Task 7 (plan:156-159): add a wait for the `❯` row, say how to answer the session-name question, add the same multi-step turn on the control, and make the pass rule require that the control shows text. State that `--prompt` is optional per `orca agent launch --help`. Success: a bare `❯` second read can only pass when the control shows text.
6. Task 5 (plan:118): add a deeply nested JSON case (RecursionError) with bytes unchanged. Success: the test passes and the function does not raise.
7. All `./artifacts/` paths (plan:67, 143, 153, 164, 167): write them repo-relative. Success: each path starts with `.dev/tasks/`.
8. Task 6 (plan:143): say how to get the `origin/integration` baseline (for example run the failing test file again after `git stash` is not allowed; use a new Orca worktree through a coordinator) or drop the clause. Success: the clause names a command that can run.
9. Task 6 acceptance: repeat "no commit, push or pull request". Success: the line appears in a task, not only in Constraints. Optionally use `main_checkout(main_common)` in Task 1 (D9).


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

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:538-576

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

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:372-381

```python
def guarded_record_path(source: Path, main_common: str) -> str | None:
    """The path in ``worktree.json`` when it exists and shares the main git dir."""
    record = read_record(source)
    path = record.get("path") if record else None
    if not isinstance(path, str) or not os.path.isdir(path):
        return None
    common = git_common_dir(path)
    if common is None or real(common) != real(main_common):
        return None
    return real(path)
```

### .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:33-74

````markdown
## Task 1: Add the worker settings writer to the worktree script

Start condition: from the worktree root run `git fetch origin`, then `git log origin/integration..origin/ironbelly/issue-949 --oneline -- src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`. If it prints nothing, continue. If it prints commits, read their hunks against the lines this task adds (one new function after `write_record`, plus the call, the code entry and the docstring lines of Task 2): continue only when none of those hunks touch those lines, otherwise rebase on `origin/integration` after 949 merges and say so to the coordinator. If the branch `origin/ironbelly/issue-949` does not exist, say so to the coordinator and continue only on the coordinator's word. Also run `git diff HEAD origin/integration -- src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`; when issue 949's pull request has merged and that diff is not empty, rebase on `origin/integration` before editing.

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, directly after `write_record` (defined at line 518 at HEAD aa48fb18e), add two module constants and one function. Reuse `atomic_write_text` (line 183), `first_symlink` (line 435) and `run` (line 132) as they are; add no new import beyond what the file already has.

- Constants: `SETTINGS_REL = (".claude", "settings.local.json")` and `SUGGESTION_ENV = "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"`.
- Function `prepare_worker_settings(wt: str) -> tuple[str, str]` returns `("written" | "unchanged" | "refused", reason)` and never raises: the whole body, including the read, the parse, the path checks, the mkdir, the write and the mode restore, sits inside one handler for `OSError`, `ValueError` (which covers `UnicodeDecodeError` and `JSONDecodeError`) and `RecursionError`, which returns `"refused"` with the error text.
- Refuse, writing nothing and returning the reason, when any of these holds: a component of the path below `wt` is a symlink (use `first_symlink(Path(wt), target)`); `git -C <wt> ls-files -- .claude/settings.local.json` fails or lists the path (the file is tracked or git cannot say); `wt` is the main checkout, shown when `git -C <wt> rev-parse --absolute-git-dir` and `git -C <wt> rev-parse --git-common-dir` (the second resolved against `wt` when it is relative) name the same folder, because a hand-edited `worktree.json` could otherwise aim the writer at the owner's own checkout; `.claude` exists and is not a directory; the existing file cannot be read or decoded or is not valid JSON; the parsed value is not an object; or the `env` entry exists and is not an object.
- Merge: start from the parsed object (or an empty one when the file is absent), set `promptSuggestionEnabled` to `false`, and set `env["CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"]` to the string `"false"`, creating `env` when missing. Every other key and every other `env` entry keeps its value and its position. These two keys are overwritten even when a person had set them differently, because the file is worker-only.
- Return `"unchanged"` without writing when the parsed file already holds both values exactly: compare with `is False` for the setting and `== "false"` for the environment entry, so a stored `0` or `0.0` does not count as `false`.
- Otherwise create `.claude` when missing (`mkdir(parents=True, exist_ok=True)`), record the mode of an existing file (`stat.S_IMODE`), write `json.dumps(data, indent=2) + "\n"` with `atomic_write_text`, and, when the file existed, restore its recorded mode with `os.chmod`, because the helper always leaves a rewritten file at mode 0644 (`atomic_write_text`, line 197) and a person's file that was narrower must not be widened. Return `"written"`. A failure of the mkdir, the write or the mode restore returns `"refused"` with the error text and leaves the old file as it was (the helper removes its temp file on failure).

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

- For a file such as `{"permissions": {"allow": ["Bash(ls)"]}, "env": {"FOO": "1"}}` the written result still holds `permissions` and `FOO` unchanged and adds the two keys; for an invalid, non-UTF-8 or non-object file the bytes on disk are unchanged and the function returns `refused` with a reason that names the file; an existing file with mode 0600 still has mode 0600 after the write; a stored `promptSuggestionEnabled` of `0` is rewritten to `false`.
- `atomic_write_text` (callers `cmd_prompt` line 805, `record_launch` line 1662, `write_record` line 518, `write_launch_result` line 244) and `read_settings` (caller `enforcement_preflight` line 998) are unchanged, so those callers behave as before; a file written by the new function parses with `read_settings` and carries no `disableAllHooks`, so `enforcement_preflight` (lines 1045-1055) adds no failure for it.

## Task 2: Call the writer from finish() and register its warning code

Depends on: Task 1

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, inside `finish()` (line 538), call the writer at function level, directly above the `try: write_record(...)` block and outside the `if real(str(source)) != real(str(dest)):` block that holds the copy (that block starts at line 564 and also holds the "not copied as is" note), so a claim run inside the issue worktree itself, where source equals destination, still gets the file. The call comes after the `if errors:` return, so a failed copy never reaches it. When the writer returns `refused`, call `out.note("W-WORKER-SETTINGS-FAILED", reason)`; never call `out.fail` and never change `out.status`. Add `"W-WORKER-SETTINGS-FAILED"` to `WARNING_ORDER` (line 230) directly after `"W-WORKTREE-COPY-FAILED"` and before `"W-ORIGIN-BASE-STALE"`; `Outcome.as_dict` (line 276) uses `WARNING_ORDER.index`, so an unlisted code would raise `ValueError`. In the module docstring paragraph that describes the `worktree` step (lines 23-40 at HEAD), add `git -C <wt> ls-files -- .claude/settings.local.json` and `git -C <wt> rev-parse` to the sentence that lists the only commands the step runs (lines 28-32), and add one sentence after "a reused worktree gets no `terminal` call." saying the step also writes the worker-only settings file and that a refusal is the non-fatal warning `W-WORKER-SETTINGS-FAILED`. The docstring has no code list, so nothing else there changes.

Before the first edit of this task and again after its last edit, run `sha256sum ~/.claude/settings.json ~/.claude/WORKER-CONTRACT.md` and save both outputs in `./artifacts/t2-external-checksums.md` with a `date -u` timestamp each (Task 7 adds a last reading to the same file). Do not run `superclaude install` at any point of this plan; `make sync-dev` writes only inside the repository `.claude/` folder, not `~/.claude`.

Acceptance criteria:
- `finish()` has two callers, `cmd_worktree` (calls at lines 676 and 737) and its inner `reuse_record` (call at line 652), so the file is prepared for a created worktree, a reused worktree and a worktree reused from the record when `orca worktree list` fails.
- When the copy step fails with errors (`W-WORKTREE-COPY-FAILED`, status `failed`), no settings file is written, because `finish()` returns before the call; a failed `write_record` after a successful settings write is a different path and keeps its own behaviour.
- The JSON keys printed by the `worktree` step are unchanged (`status`, `path`, `branch`, `match_key`, `warning`, `detail`, `tracked_files`, `tracked_known`); on the happy path `warning` stays `null`, so `test_fo18_exact_commands_and_no_forbidden_flag` in `tests/skills/test_issue_orca_worktree.py` still passes unedited, and the list of Orca calls it asserts is unchanged (the writer calls only `git`, never `orca`).
- `cmd_launch` (line 1739), `enforcement_preflight` (line 998) and `read_settings` (line 957) have no diff in this task, `git diff --name-only` for the whole change does not list `src/superclaude/skills/ccsession-tag/ccsession-orca`, and `./artifacts/t2-external-checksums.md` shows identical `sha256sum` output for `~/.claude/settings.json` and `~/.claude/WORKER-CONTRACT.md` before and after, so a change to either owner file makes the check fail.

````

### .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:92-104

````markdown
## Task 4: Add one coverage-limit bullet to the worker contract and pin it

Depends on: Task 2

Edit `src/superclaude/core/WORKER-CONTRACT.md`: add one bullet directly after the bullet that begins "Worktree, then worker." (line 316 at HEAD aa48fb18e), reading in substance: "Worker settings. For a claimed issue, the worktree step also writes a worker-only `.claude/settings.local.json` that is intended to switch Claude Code's prompt suggestions off in the worker started there; a live check has not yet confirmed the effect. It covers only worktrees that step prepared: a worker started in any other worktree, a worker already running and a person's own session are not covered. The input veto and the idle, empty prompt gates above apply unchanged: text after the prompt mark is never an empty prompt." Use the installed-skill wording of the neighbouring bullet; name no `src/superclaude/...` path in this text, do not put the script file name in backticks (a backticked script name makes the contract test ask for the child-setup phrases on that line), and do not write the substring `--worktree new-child` on the line.

Edit `tests/skills/test_worker_contract.py`: add one `RULE_PHRASES` entry (key without the `api-error-` prefix, for example `"worker-settings-coverage"`, value `(None, [fragments of the bullet])`) so the presence and removal tests that are parametrized over `RULE_PHRASES` cover it, and one test, in the style of the existing tests that call `_bullet(start)` (defined at line 3787; for example the test at line 4001), that the new bullet appears once, after the "Worktree, then worker" bullet, contains "empty prompt" and does not contain the word "normally".

Acceptance criteria:
- `git diff -U0 -- src/superclaude/core/WORKER-CONTRACT.md` shows exactly one added line and no removed line, so the input veto (line 141), the S3 and S11 gates (lines 124 and 132), the idle-prompt continuation lines (lines 321-324) and every line pinned by the tests at lines 241, 370, 531 and 3916 and 4007 keep their text.
- `uv run pytest tests/skills/test_worker_contract.py -v` passes in full, including the test that every line holding `--worktree new-child` also holds `--setup skip` (lines 920-932).
- `make sync-dev` and `make verify-sync` still exit 0 if the first needs a re-run after this edit.

````

### .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:149-175

````markdown
## Task 7: Write the live-check procedure for a prepared session

Depends on: Task 2

Write `./artifacts/t7-live-check-procedure.md` in this package. It is for a person or an authorized coordinator, not for the executor, and it must state that. Contents, in plain bullets:
- Purpose and expected result: the capture `D1` in `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/D1-idle-empty.raw.json` shows a fresh, unprepared session reading `❯ Try "refactor ccsession"`; a prepared session is expected to read a bare `❯` at startup, before any prompt, and after a multi-step turn is expected to show no suggestion text after `❯`.
- Setup: pick a throwaway issue number with no GitHub issue and a scratch source folder holding one file; run `uv run --no-project python src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py worktree --repo IronbellyOrg/IronClaude --number <throwaway> --base origin/integration --source <scratch folder>` from the repository root, read the printed `path`, `status` and `warning` (expect no `W-WORKER-SETTINGS-FAILED`), and print `<path>/.claude/settings.local.json` (expect the two keys). Make a second throwaway worktree the same way and delete its `.claude/settings.local.json`, so it is the unprepared control.
- First read, before any prompt: start one disposable agent in the prepared worktree with `orca agent launch --agent claude --worktree path:<path> --surface terminal --json` and no `--prompt`, and save `orca terminal read --terminal <handle> --screen --json` as raw JSON at once, before anything is typed, with the run, handle, Claude Code version, Orca version, command and a `date -u` timestamp. Whether Orca accepts a launch without `--prompt` is UNVERIFIED (the form at `orca_worktree.py` lines 1826-1829 always passes one). If Orca refuses, record its message, then start the session the way a person starts Claude Code by hand in that worktree and read the screen before typing anything; do not use a launch that sends a prompt for this first read, because a read taken after a finished turn cannot show the startup text (capture D2 shows an unprepared session also reads a bare `❯` after one turn).
- Control read: repeat the first read in the unprepared control worktree. The check is only meaningful when the control shows the startup suggestion text as in D1; when it does not, record that the startup text did not appear in this run and the result for the prepared session proves nothing.
- Second read after a multi-step turn: send the prepared session a prompt that makes it run two shell commands and then answer, wait until it is idle, and save a second read the same way.
- Pass and fail rules: pass when the first read (prepared) and the second read show a bare `❯` on the input row and no text after it, and the control read showed text; fail when text follows `❯` in a prepared read, and then record which of the two switches (the setting or the environment entry) was present and whether the startup example or the next-prompt suggestion appeared, which settles the open facts in the Constraints.
- Clean-up: remove the throwaway worktrees with `orca worktree rm --worktree name:issue-<throwaway>`; nothing from the check is committed, pushed or posted.
- A results section left empty for the person to fill in, with the saved file names to be listed there.

Acceptance criteria:
- The artifact exists at `./artifacts/t7-live-check-procedure.md`, names only commands that appear in this plan, in `orca_worktree.py` lines 1826-1829, in `src/superclaude/core/WORKER-CONTRACT.md` or in the project `CLAUDE.md`, and says in its first lines that the launch-level guard forbids an executor session from running it.
- It requires the first screen read of the prepared session before any prompt is sent, a control read of an unprepared session, and a second read after the multi-step turn, with a pass and fail rule for each, and it says the launch-without-prompt form is UNVERIFIED and names the fallback.
- It states that workers 468, 942, 949 and 950 keep suggestions until they are restarted, and that an unprepared worktree is not covered.
- Last, after the procedure file is written, run `sha256sum ~/.claude/settings.json ~/.claude/WORKER-CONTRACT.md` once more and append the output with a `date -u` timestamp to `./artifacts/t2-external-checksums.md`; the three readings are identical, so no task of this plan changed either owner file.
- It contains no numbered line and no checkbox, so the plan gate and `/sc:implement` do not read it as tasks.
````

## Coverage slice

| Requirement | Plan task | Status | Grounding |
|---|---|---|---|
| INF-007 do not edit ~/.claude/settings.json or ccsession-orca | Task 2 checksums | judged yes, residual D5 | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:67 |
| INF-010 live check, read before prompt | Task 7 | partly (D6, D7, G3) | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:156 |
| INF-011 session after a multi-step turn | Task 7 | partly (no control, G3) | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:158 |
| INF-012 overlap and order with issue 949 | Constraints, Task 1 start condition | partly (D1: ref does not exist) | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:35 |
| INF-014 no commit, push or PR | Constraints only | partly (G1) | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:19 |
| INF-019 observable outside-repo check | Task 2 | partly (D5) | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:67 |
| INF-020 keep the old file mode | Task 1 | partly (D2) | .dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md:44 |
