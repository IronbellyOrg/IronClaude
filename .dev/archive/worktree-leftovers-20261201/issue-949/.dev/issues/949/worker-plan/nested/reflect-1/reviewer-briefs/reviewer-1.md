# Reviewer brief 1 (persona: analyzer)

## T1 card excerpt

## Findings

| id | claim | evidence | grade |
|---|---|---|---|
| T1-F1 | Task 7 needs a template section that Task 8 creates. Task 7 assembles `sections["launch"]` and its AC requires a governed brief to be returned. Task 8 depends on Task 7, so the order is backwards. Today `_sections()` only reads sections found in the template and `build` indexes `sections[row]`, so `sections["launch"]` raises KeyError until the template has it. | brief.py:31-46, 76-80; tasklist Task 7 and Task 8 | Medium: Task 7 fails its own QA when run first. Merge 7 and 8, or put the template edit first. |
| T1-F2 | Task 7 leaves the repo with a failing test. `test_the_brief_has_no_level_slot` pins the parameter list to four names. Adding `level` breaks it, and Task 7 defers the rewrite to Task 9. | test_brief.py:228-239; Task 7 last AC | Medium: red suite between tasks 7 and 9. Move the rewrite into Task 7. |
| T1-F3 | Task 2's AC needs Task 3's `mark` ("set to settled written through the Task 3 mark path") but Task 2 depends only on Task 1. | Task 2 AC 4, Task 3 | Medium: forward dependency. Have the test write the file directly, or move the AC to Task 3. |
| T1-F4 | Scope contradiction. Constraints say edit only under `src/superclaude/`, `tests/` and `docs/designs/`. Task 14 edits `docs/user-guide/commands.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`. Source A6 names only claim.md, issue.md and one design doc. | tasklist line 21 vs Task 14; source.md:256 | Medium: an implementer must break one of the two. Either widen the constraint or drop those two files. |
| T1-F5 | Nothing implements the H2 hash recheck (each `inputs` sha256 equals the file now on disk). Source says it replaces `stale_prompt`, which only `launch` runs. Task 5 reads hashes at create time only. `handoff-show` is specified without a recheck, and Task 15's "validate" is unspecific. The tasklist never mentions `stale_prompt` in a task body except Task 10's note that it has one caller. | source.md:144; orca_worktree.py:1709, 1771; Task 5; Task 15 | Medium: a stale or edited `launch-prompt.md` would now start a work agent unchecked, which is a safety check lost from the old path. Add the recheck to `handoff-show` or to the Task 15 H2 text with an AC. |
| T1-F6 | `mark` allows a same-state write only for `error_code`. Yet `approval_event_id` (H3), `cleanup.*` (H5) and `execution.nonce` (H7) are all written before `start-reserved`. They must all ride the single transition call, and the `cleanup.claim` precondition must read the `sets` of that same call. Task 3 does not say so. The source table has the same gap. | Task 3; source.md:110, 113; approval_record.py:268-298 (analogous row model) | Medium: ambiguity in the core state machine. State that `sets` apply atomically with the transition and are validated after applying. |
| T1-F7 | The intent file is created inside `mark(start-reserved)` (Task 4), but `pending` must already have run so that the nonce can be passed in the same `--set`. A crash between `pending` and `mark` leaves a published nonce with no intent, and the next wake calls `pending` again. This contradicts "pending is never retried" (Task 15 AC). The source order (pending, then intent, then mark, H7) has the same window. | source.md:149; orca_worktree.py:1531-1555 (a new nonce per call) | Medium: add a text rule that an orphan pending record is tolerated and that a retry before the intent exists is allowed, or reorder. |
| T1-F8 | `full-submit` is refused only inside `mark(start-reserved)` (Task 19). By then the coordinator has already run `enforce`, `adopt-create` (reservation row) and `pending` (H6, H7). A refused `full-submit` therefore leaves an adoption row `reserved`. The next wake gets `uncertain-launch` from `adopt-create` and can never be re-run once A5 is approved. Source puts the refusal at H3, before any reservation. | approval_record.py:246-253; source.md:145, 201; Task 19 | Medium: put the `full-submit` refusal at H3 in the Task 15 text with an AC, or have the check run before `adopt-create`. Not Blocking only because the level is refused by default. |
| T1-F9 | Head lines of the brief say `Local commit: not authorized`, `Outward actions: none`, and "run every Command: line". The launch row says to follow a prompt that, at level `full`, runs `/sc:implement`. Task 8 keeps the head lines unchanged and rewrites only the file comment. The agent receives contradictory instructions about commits. | worker-brief.txt:9-16; Task 8 | Medium: the governed agent may stall or ignore the head lines. Add a head-override sentence in the `[launch]` row, and extend the Task 16 definition to say which head lines apply. |
| T1-F10 | Task 7 cites "the 16 tests of test_brief.py". The file has 18 test definitions. | test_brief.py:64-322 (grep) | Note: wording only. |
| T1-F11 | Task 5 expects `lock-held, retry` / exit 75 for a held lock, but `_Guard` raises `ApprovalError("lock-held")`, not `HandoffError`. `_run_record` catches only `ApprovalError`. The plan does not say that `handoff.py` re-raises the lock error as `HandoffError`. | approval_record.py:108-123; cli.py:37-47 | Note: tests in Task 5 AC will catch it. |
| T1-F12 | Plan claims verified: `copy_issue_dir` 450 and skip test 477, `finish` 538, `close_first_tab` 579, `IR7_REFUSE` 865, `enforcement_preflight` 998, `publish_no_replace` 1166, `cmd_launch` enforcement block 1779-1807, `build_parser` 1906, `pending` 1936-1943, `main` guard 1950, brief.py 19/49/52/79-80, template head 8-17 / marker 18-19 / debug 29-30, WC lines 309/314/262/263, claim.md 99/101/122/139/143, guard case at 459 with comment 445-458, cli.py `adopt-*` 110-133. Hook test names exist at 333 and 338. | files as cited | Note: line numbers are accurate. |
| T1-F13 | Watcher gate: `GOVERNED_LEVELS_ALLOWED = True`, so the watcher will keep claiming `full` and `full-submit` issues. After the change a `full --submit` claim writes a handoff that the coordinator refuses, silently ending the pipeline for that issue until A5. This is owner-decided (OD-3 b and safe default), but Task 12 must say so in the final output. | launch.py:49; cycle.py:1172; Task 12 | Note: make Task 12's final-output text state "full-submit handoffs wait for A5". |

## Risk surface

- Regression candidates: `brief.build` golden output (byte-identity of level `none`); `cmd_launch` after the helper extraction (Task 10 AC lists the test lines; line 1950 `--submit` guard is untouched); `copy_issue_dir` skip test; the launch-level guard TAMPER pattern, which already over-matches (guard.sh:448-458), and the new patterns could block a bound worker that merely names `handoff-create` in a grep.
- Blast radius: the contract text (WORKER-CONTRACT.md:314 flips a rule that other tests read), installed docs, and the claim skill, which is the only entry point for `worktree` and `full` claims. All of those levels change owner of the start.
- Untested invariants: the guard's acceptance of a coordinator-started agent at stage `implement` and level `full`. The source admits it is unobserved (source.md:170, 217), and the plan only fail-closes it in prose. No task adds an end-to-end test of `worker-start` with the real guard; Task 9 covers `pending` plus `build` binding only. The `worker_done` fit with the `result` block (RK-2) is unchecked. Claim-terminal retirement will be `blocked` in nearly every run (no handle source), so the INV-001 residual is accepted rather than closed.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-11-30T20:12Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-949 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-949

### .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md:40-80

```markdown
## Task 2: Add the handoff create path with exclusive publication

Depends on: Task 1

In `src/superclaude/cli/issue_pipeline/handoff.py` add `create(issue_dir, fields)` from the first row of the state machine (source 3.2.4), write rules 1 and 3 (3.2.5) and rule L. It makes `<issue_dir>/handoff/` through `approval_record.init_dir`, holds `approval_record._Guard` on that folder, and then: returns `{"status": "blocked", "reason": "handoff-open"}` when any existing record of the same issue is not in state `settled` (rule L, invariant INV-004); returns `already` when the same `handoff_id` file exists; otherwise writes the record bytes to a private temp file in the same folder (`O_EXCL | O_NOFOLLOW`, mode 0600), fsyncs it, hard-links it to the final name `<handoff_id>.json` with `os.link(..., follow_symlinks=False)`, treats `FileExistsError` as `already`, unlinks the temp file and fsyncs the directory, copying the sequence of `publish_no_replace` (`src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1166-1201`). A new record has `state: handed-off`, `revision: 1`, `cleanup.claim: pending`, null `execution` keys and a stored `handoff_sha256` over the canonical JSON of the setup part. An `outcome` of `failed` or `blocked` with a closed `reason` is a valid record (a Wave 7 failure is reported, not silent). The result is the dict `{status: written|already|blocked|failed, state, revision, reason, handoff_id}`. Add the matching tests to `tests/issue_pipeline/test_handoff.py`.

Acceptance criteria:
- A created record is mode 0600 inside a mode 0700 folder, and its `state` is `handed-off` with `revision` 1.
- A second create with the same identifying fields returns `already` and leaves the first file's bytes unchanged.
- A create for the same issue while a record is not `settled` returns `blocked` with reason `handoff-open` and writes no file (acceptance criterion AC-3 of the source).
- After the first record is set to `settled` (written through the Task 3 mark path in the test), a create with a new `claim_started_at` writes a second file and the first file's bytes are unchanged (AC-11, attempts never overwrite).
- A record with `outcome: failed` and reason code is written and listed by `read_all` (AC-7 input).
- A process killed between the temp write and the link leaves no final file and no partial file visible to `read_all`.

## Task 3: Add the handoff mark path with revision check and state transitions

Depends on: Task 2

In `src/superclaude/cli/issue_pipeline/handoff.py` add `mark(issue_dir, handoff_id, expect_revision, to_state, sets)` from source 3.2.2 to 3.2.5. Under `approval_record._Guard` it reads the record, returns `{"status": "conflict"}` and writes nothing when `expect_revision` differs from the record's `revision`, allows only the forward transitions `handed-off` to `start-reserved`, `start-reserved` to `coordinator-agent-started`, `coordinator-agent-started` to `cleaned-up` and `cleaned-up` to `settled`, and allows a same-state write that sets `error_code` (a refusal never moves the state backward, FR-5.7). The closed `sets` keys are `approval_event_id`, `cleanup.claim`, `cleanup.reason`, `cleanup.by`, `cleanup.at`, `execution.nonce` (32 lowercase hex, the form checked by `_NONCE` in `src/superclaude/cli/issue_pipeline/brief.py:49`), `execution.start_intent_id`, `execution.dispatch_id` and `execution.run_id` (the `_ID` pattern of `approval_record.py:41`), `execution.terminal`, `coordinator_id` and `error_code`; any other key is refused, so a setup key can never be rewritten. Before a rewrite it recomputes the setup-part hash and compares it with `handoff_sha256` (partition check, RK-6). `start-reserved` requires `cleanup.claim` to be `retired`, `already_gone` or `blocked` (a closure attempt is recorded before any start) and `coordinator-agent-started` requires `execution.dispatch_id`. The rewrite goes to a temp file in the same folder (mode 0600), flush, fsync, `os.replace`, then `approval_record._fsync_dir` (not `atomic_write_text`, which sets mode 0644 at `orca_worktree.py:197`). Add the tests to `tests/issue_pipeline/test_handoff.py`.

Acceptance criteria:
- A stale `expect_revision` returns `conflict` and the file bytes are unchanged; a fresh one increments `revision` by exactly 1.
- A backward move, a skipped state, a setup key in `sets`, an unknown key and a malformed nonce are each refused with a closed reason.
- `start-reserved` without a recorded `cleanup.claim` result is refused, and `coordinator-agent-started` without `execution.dispatch_id` is refused.
- The three claim-closure outcomes of invariant INV-008 are each accepted and stored: handle unknown (`blocked`, `claim-handle-unknown`), not idle (`blocked`, `claim-not-idle`) and closed (`retired`).
- The rewritten file is mode 0600 and a tampered setup field makes the next mark fail the partition check.

## Task 4: Add the start-intent file and the by-dispatch pointer

Depends on: Task 3

In `src/superclaude/cli/issue_pipeline/handoff.py` add `create_start_intent(issue_dir, handoff_id)`, an exclusive create of `<issue_dir>/handoff/<handoff_id>.start-intent` by the same hard-link sequence as Task 2 (returns false when it exists), and make `mark(..., to_state="start-reserved")` create the intent before it updates the progress part: an existing intent returns `{"status": "blocked", "reason": "intent-exists"}` and changes nothing (invariant INV-003; `cmd_launch` unlinks its pending record on a timeout at `orca_worktree.py:1832`, and nothing in `handoff.py` may unlink an intent, on any path). Add `write_dispatch_pointer(issue_dir, dispatch_id, handoff_id)`, an exclusive create of the regular file `<issue_dir>/handoff/by-dispatch/<dispatch_id>` (folder 0700, file 0600, refused when any path part is a symlink, `dispatch_id` matching the `_ID` pattern of `approval_record.py:41`), idempotent for an identical content; `mark(..., to_state="coordinator-agent-started")` writes it. Add the tests to `tests/issue_pipeline/test_handoff.py`.

Acceptance criteria:
- The first `mark` to `start-reserved` creates the intent file and succeeds; a second `mark` to `start-reserved` for the same handoff returns `blocked` with reason `intent-exists` and the intent file is still present (AC-10).
- When `mark` raises after the intent was created, the intent file is still on disk; a repeated `mark` is still blocked.
- The pointer file holds only the handoff id, is never a symlink, and a second write with the same content returns `already`.
- `mark` to `coordinator-agent-started` leaves one pointer per dispatch id and never overwrites a pointer that names a different handoff (refused with a closed reason).

## Phase 2: Command-line verbs and crash tests

```

### .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md:201-212

```markdown
## Task 15: Write the Handoff duty, the closure clause and the Run rule into the worker contract

Depends on: Task 5, Task 10

Edit `src/superclaude/core/WORKER-CONTRACT.md`, section "Issue pipeline duties" (starting at line 309). Replace, in the "Status to command" bullet (line 314), the sentence that says the coordinator starts no worker for levels `worktree`, `full` and `full submit` with the Handoff duty of source Section 3.4: the ten steps H1 to H10 in order with their refusals (discover, validate, eligibility with `claim-status` and the watcher store read, count agents from `orca terminal list` and `worker-list`, retire the claim session, `enforce` plus `adopt-create`, `pending` once plus the start intent, `brief.build` plus `worker-start`, read back the Dispatch and Run from Orca, verify and mark). Add the closure clause (amendment A2): the coordinator may close another session's terminal only when its handle is recorded in the handoff, differs from the coordinator's own handle, the handoff is `handed-off` and the terminal shows an idle empty prompt on two reads 5 minutes apart, and nowhere else. Add the Run rule (amendment A3): one Run for work the coordinator starts, `run-use` to the last open handoff's `run_id` after a restart, no `run-create` because of a claim wake, read-only `worker-list --run` and `task-list --run` for other Runs, the Run id always from Orca, and issues 755 and 786 named as owners. Add the closeout rule (source Section 3.7): the Dispatch id the coordinator records in `handoff.execution` and in the adoption row is the id it passes to `/sc:closeout --dispatch`; a handoff no coordinator ever acted on has no Task, and closeout then ends the task item as `not_reached`, which is stated and is not a fault. Add the identity rule (amendment A1): the JSON handoff record is the identity, `handoff.md` and `new-session-prompt.md` are bodies only, and the order of authority on disagreement is Orca, then the adoption row, then `handoff.execution`, then a legacy `launch` entry. Do not touch the brief template lines in section 5 (the head lines are pinned by `tests/issue_pipeline/test_brief.py:252`). Level `full-submit` is written as refused until amendment A5 is approved by the owner.

Acceptance criteria:
- The contract no longer says the coordinator starts no worker for `worktree` and `full`, and names `handoff-show`, `handoff-mark`, `adopt-create`, `pending`, `enforce` and `worker-start` in the Handoff duty.
- The Handoff duty says a start is never retried for an `uncertain` adoption row and `pending` is never called twice for one start intent.
- The closure clause names the four conditions and says the coordinator never closes a terminal whose handle is unrecorded.
- `tests/issue_pipeline/test_brief.py::test_fixed_lines_equal_the_contract_template_word_for_word` and `test_brief_points_at_the_plan_approval_rule_of_the_contract` still pass.

```

### src/superclaude/cli/issue_pipeline/approval_record.py:235-298

```python
def adopt_create(
    directory: str | Path, issue: int, stage: str, now: str | None = None
) -> dict[str, Any]:
    """Reserve (issue, stage). Only the caller that gets ``created`` may start a worker.

    An existing ``reserved`` or ``uncertain`` row refuses with ``uncertain-launch``
    (a start may or may not have happened; never start again), a ``started`` row
    with ``already-started``.
    """
    d = Path(directory)
    path = _adoption_path(d, issue, stage)
    with _Guard(d):
        existing = _read_row(path, "adoption", issue, stage)
        if existing is not None:
            raise ApprovalError(
                "already-started"
                if existing["state"] == "started"
                else "uncertain-launch"
            )
        stamp = _need(_TIME, now or _now(), "bad-time")
        row = {
            "kind": "adoption",
            "issue": issue,
            "stage": stage,
            "state": "reserved",
            "dispatch_id": None,
            "created_at": stamp,
            "updated_at": stamp,
        }
        _write_row(path, row)
        return {"result": "created", "row": row}


def adopt_mark(
    directory: str | Path,
    issue: int,
    stage: str,
    state: str,
    dispatch_id: str | None = None,
    now: str | None = None,
) -> dict[str, Any]:
    """``reserved`` to ``started`` (needs a Dispatch id) or ``uncertain``; ``uncertain`` to ``started``."""
    d = Path(directory)
    path = _adoption_path(d, issue, stage)
    if state not in ("started", "uncertain"):
        raise ApprovalError("bad-move")
    if state == "started":
        _need(_ID, dispatch_id or "", "bad-dispatch-id")
    with _Guard(d):
        row = _read_row(path, "adoption", issue, stage)
        if row is None:
            raise ApprovalError("no-row")
        if (row["state"], state) not in (
            ("reserved", "started"),
            ("reserved", "uncertain"),
            ("uncertain", "started"),
        ):
            raise ApprovalError("bad-move")
        row["state"] = state
        if state == "started":
            row["dispatch_id"] = dispatch_id
        row["updated_at"] = _need(_TIME, now or _now(), "bad-time")
        _write_row(path, row)
        return {"result": "marked", "row": row}
```

### src/superclaude/cli/issue_pipeline/brief.py:31-80

```python
def _sections() -> dict[str, list[str]]:
    text = (
        resources.files(__package__)
        .joinpath("templates/worker-brief.txt")
        .read_text(encoding="utf-8")
    )
    sections: dict[str, list[str]] = {}
    current: list[str] | None = None
    for line in text.splitlines():
        if line.startswith("#") or not line:
            continue
        if line.startswith("[") and line.endswith("]"):
            current = sections.setdefault(line[1:-1], [])
        elif current is not None:
            current.append(line)
    return sections


_NONCE = re.compile(r"[0-9a-f]{32}")


def build(
    issue: object, stage: object, route: object = None, nonce: object = None
) -> str:
    """Return the brief for one Status of an issue, or raise ``BriefRefused`` with a closed reason.

    ``route`` is required for the spec stage and refused for every other stage. ``nonce`` is
    the launch nonce a governed worker is bound with (the coordinator gets it from
    ``orca_worktree.py pending``); only then does the brief carry the one
    ``[sc-launch:v1:<nonce>]`` marker line. The brief of the one G1 test issue has none.
    """
    if not valid_issue_number(issue):
        raise BriefRefused("bad-issue")
    if stage not in STAGES:
        raise BriefRefused("bad-stage")
    if stage == "spec":
        if route not in ROUTES:
            raise BriefRefused("bad-route")
        row = f"spec-{route}"
    else:
        if route is not None:
            raise BriefRefused("bad-route")
        row = str(stage)
    if nonce is not None and not (isinstance(nonce, str) and _NONCE.fullmatch(nonce)):
        raise BriefRefused("bad-nonce")
    sections = _sections()
    marker = sections["marker"] if nonce is not None else []
    lines = [*sections["head"], *marker, *sections[row]]
    text = "\n".join(lines).replace("{N}", str(issue)).replace("{STAGE}", str(stage))
    return text.replace("{NONCE}", str(nonce)) + "\n"
```

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1531-1566

```python
def publish_pending(word: str) -> tuple[str, Path]:
    """Write ``pending/<nonce>`` (mode 0600, directories 0700); return nonce, path."""
    base = home_dir()
    for part in PENDING_PARTS:
        base = base / part
        if base.is_symlink():
            raise OSError(f"{base} is a symlink")
        if not base.exists():
            os.mkdir(base, 0o700)
            os.chmod(base, 0o700)
        elif not base.is_dir():
            raise OSError(f"{base} is not a directory")
        elif part != PENDING_PARTS[0]:
            os.chmod(base, 0o700)
    nonce = secrets.token_hex(16)
    tmp = base / f".tmp-{nonce}"
    try:
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w") as handle:
            handle.write(word)
        os.replace(tmp, base / nonce)
    except OSError:
        tmp.unlink(missing_ok=True)
        raise
    return nonce, base / nonce


def cmd_pending(args: argparse.Namespace) -> int:
    """Write one ``pending/<nonce>`` record for a coordinator-started worker (G2)."""
    try:
        nonce, _path = publish_pending(args.level)
    except OSError as exc:
        return emit(
            {"ok": False, "detail": f"could not write the launch record: {exc}"}
        )
    return emit({"ok": True, "nonce": nonce, "level": args.level})
```

## Coverage slice

| Requirement | Spec line | Status | Matched task | Quote |
|---|---|---|---|---|
| INF-003 | 18 | UNMAPPED | - | required closure by recorded identity, after proving the session stopped; otherwise `cleanup-blocked` and esca |
| INF-008 | 58 | UNMAPPED | - | an `enforce` subcommand that gives the coordinator the IR-4 preflight and L2 check that only `launch` runs tod |
| INF-014 | 85 | UNMAPPED | - | a Wave 7 failure writes `failed` so the coordinator can report it instead of seeing silence (AC-7) |
| INF-022 | 123 | UNMAPPED | - | Orca wins on any disagreement about whether a Dispatch exists. |
| INF-023 | 127 | UNMAPPED | - | The claim skill reaches package behaviour only through the `superclaude` CLI, as the repository rule for insta |
| INF-025 | 144 | UNMAPPED | - | A malformed record, a hash mismatch or `outcome: failed/blocked` is reported to the person; no start (AC-5, AC |
| INF-027 | 146 | UNMAPPED | - | A foreign agent session: `blocked:foreign-agent`, report, no start (INV-001, INV-002, INV-013). |
| INF-028 | 148 | UNMAPPED | - | `W-ENFORCEMENT-ABSENT`: report, start nothing, leave the handoff unchanged (FR-6.14). |
| INF-029 | 149 | UNMAPPED | - | `pending --level <level>` once (it publishes a new nonce on every call, `$OW:1545-1555`, so it is never retrie |
| INF-031 | 151 | UNMAPPED | - | Zero or several matches: a person decides, no second start (FR-8.4). |
| INF-032 | 152 | UNMAPPED | - | A count of 2 is reported with the terminal handles; nothing is closed automatically (AC-1). |
| INF-033 | 154 | UNMAPPED | - | If the coordinator is down, records wait: nothing starts while it is down (`$WC:311`). |
| INF-038 | 168 | UNMAPPED | - | `cmd_launch` calls the same helper, so both paths agree (FR-6.13). |
| INF-039 | 170 | UNMAPPED | - | the rollout condition of the input stays. |
| INF-046 | 189 | UNMAPPED | - | a second attempt in the same worktree under another Run writes a new handoff file and never overwrites the fir |
| INF-047 | 201 | UNMAPPED | - | Safe default until A5 is approved: H3 refuses level `full-submit` with `blocked:submit-not-authorized`, so not |
| INF-056 | 268 | UNMAPPED | - | never stage `.claude/` paths. |
| INF-058 | 278 | UNMAPPED | - | Gates: `uv run pytest`, `make lint`, `make verify-sync`. |
