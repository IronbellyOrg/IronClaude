# Reviewer brief 3 (persona: refactorer)

## T1 card excerpt

| T1-F1 | Task 7 needs a template section that Task 8 creates. Task 7 assembles `sections["launch"]` and its AC requires a governed brief to be returned. Task 8 depends on Task 7, so the order is backwards. Today `_sections()` only reads sections found in the template and `build` indexes `sections[row]`, so `sections["launch"]` raises KeyError until the template has it. | brief.py:31-46, 76-80; tasklist Task 7 and Task 8 | Medium: Task 7 fails its own QA when run first. Merge 7 and 8, or put the template edit first. |
| T1-F2 | Task 7 leaves the repo with a failing test. `test_the_brief_has_no_level_slot` pins the parameter list to four names. Adding `level` breaks it, and Task 7 defers the rewrite to Task 9. | test_brief.py:228-239; Task 7 last AC | Medium: red suite between tasks 7 and 9. Move the rewrite into Task 7. |
| T1-F3 | Task 2's AC needs Task 3's `mark` ("set to settled written through the Task 3 mark path") but Task 2 depends only on Task 1. | Task 2 AC 4, Task 3 | Medium: forward dependency. Have the test write the file directly, or move the AC to Task 3. |
| T1-F5 | Nothing implements the H2 hash recheck (each `inputs` sha256 equals the file now on disk). Source says it replaces `stale_prompt`, which only `launch` runs. Task 5 reads hashes at create time only. `handoff-show` is specified without a recheck, and Task 15's "validate" is unspecific. The tasklist never mentions `stale_prompt` in a task body except Task 10's note that it has one caller. | source.md:144; orca_worktree.py:1709, 1771; Task 5; Task 15 | Medium: a stale or edited `launch-prompt.md` would now start a work agent unchecked, which is a safety check lost from the old path. Add the recheck to `handoff-show` or to the Task 15 H2 text with an AC. |
| T1-F6 | `mark` allows a same-state write only for `error_code`. Yet `approval_event_id` (H3), `cleanup.*` (H5) and `execution.nonce` (H7) are all written before `start-reserved`. They must all ride the single transition call, and the `cleanup.claim` precondition must read the `sets` of that same call. Task 3 does not say so. The source table has the same gap. | Task 3; source.md:110, 113; approval_record.py:268-298 (analogous row model) | Medium: ambiguity in the core state machine. State that `sets` apply atomically with the transition and are validated after applying. |
| T1-F8 | `full-submit` is refused only inside `mark(start-reserved)` (Task 19). By then the coordinator has already run `enforce`, `adopt-create` (reservation row) and `pending` (H6, H7). A refused `full-submit` therefore leaves an adoption row `reserved`. The next wake gets `uncertain-launch` from `adopt-create` and can never be re-run once A5 is approved. Source puts the refusal at H3, before any reservation. | approval_record.py:246-253; source.md:145, 201; Task 19 | Medium: put the `full-submit` refusal at H3 in the Task 15 text with an AC, or have the check run before `adopt-create`. Not Blocking only because the level is refused by default. |
| T1-F9 | Head lines of the brief say `Local commit: not authorized`, `Outward actions: none`, and "run every Command: line". The launch row says to follow a prompt that, at level `full`, runs `/sc:implement`. Task 8 keeps the head lines unchanged and rewrites only the file comment. The agent receives contradictory instructions about commits. | worker-brief.txt:9-16; Task 8 | Medium: the governed agent may stall or ignore the head lines. Add a head-override sentence in the `[launch]` row, and extend the Task 16 definition to say which head lines apply. |

## Best-practice grade

Grade: 3.5 of 5, rounded to 3.

Met: tasks are standalone with named files and line numbers; there are no checkbox or numbered lines; acceptance criteria are mostly observable (file bytes, exit codes, reasons); no bulk tasks except Task 14 (about 20 doc locations, borderline); dependencies are declared and mostly correct; the scope is bounded with an explicit out-of-scope list; the source's errors are corrected (the `publish_no_replace` import problem, the standalone script).

Missed: three ordering defects (T1-F1, F2, F3); test-only tasks split from their implementation (Tasks 6, 9, 18), which causes the red-suite gap; Task 14 is a bulk multi-file documentation task that also breaks the Constraints (T1-F4); no task runs the repository gates; Task 19 is tiny and could be folded into Task 4 or Task 15.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-11-30T20:12Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-949 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-949

### .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md:109-142

```markdown
## Task 7: Add the level slot and governed validation to the brief builder

In `src/superclaude/cli/issue_pipeline/brief.py` change `build(issue, stage, route=None, nonce=None)` (line 52) to `build(issue, stage, route=None, nonce=None, level="none")`. Add `LEVELS = ("none", "worktree", "full", "full-submit")` (the words `pending --level` takes, `orca_worktree.py:1936-1943`) and `GOVERNED_STAGES = (*STAGES, "implement")` (`STAGES` at line 19 stays unchanged). An unknown level raises `BriefRefused("bad-level")`. Level `none` takes the existing path unchanged (stage in `STAGES`, the route rules, optional nonce) so its output is byte-identical. A governed level requires stage in `GOVERNED_STAGES` (else `bad-stage`), a `route` of `None` (else `bad-route`, because the spec route is already inside `launch-prompt.md`), and a nonce that matches `_NONCE` (line 49; a missing nonce raises `BriefRefused("no-nonce")`, a malformed one `bad-nonce`); it assembles `[*sections["head"], *sections["marker"], *sections["launch"]]` and substitutes `{N}`, `{STAGE}` and `{NONCE}` as lines 79-80 do. Update the module docstring (lines 1-10, which says the brief is used only at level none) to describe the governed `launch` row. Do not add a `{LEVEL}` placeholder.

Acceptance criteria:
- `brief.build(452, "plan")` and every row of `ROWS` in `tests/issue_pipeline/test_brief.py` produce the same text as before the change (AC-8).
- `build(9, "implement", None, nonce, "full")` returns a brief with exactly one marker line holding the nonce; without the nonce it raises `BriefRefused` with reason `no-nonce`.
- `build(9, "implement")` at the default level raises `bad-stage`; `build(9, "plan", "design", nonce, "worktree")` raises `bad-route`; level `"auto"` raises `bad-level`.
- The 16 tests of `tests/issue_pipeline/test_brief.py` and `test_a_brief_built_with_a_pending_nonce_binds_the_worker_and_one_without_does_not` (`tests/hooks/test_launch_level_guard_worker.py:338`) keep calling `build` with two to four arguments without change; only `test_the_brief_has_no_level_slot` (test_brief.py:228) is rewritten, in Task 9.

## Task 8: Add the launch row to the worker brief template

Depends on: Task 7

In `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` add a section `[launch]` after `[debug]` (line 29-30) holding two lines: `Launch prompt: read .dev/issues/{N}/launch-prompt.md in this worktree and follow it. It replaces the Command: lines of this brief.` and `Report: when its result step is done, send worker_done with --report-path .dev/issues/{N}/result.md.` Leave `[head]` (lines 8-17) and `[marker]` (lines 18-19) untouched: `test_fixed_lines_equal_the_contract_template_word_for_word` (`tests/issue_pipeline/test_brief.py:252`) pins the head lines to section 5 of `src/superclaude/core/WORKER-CONTRACT.md`. Rewrite the header comment (lines 1-7: "a coordinator's worker at level none", "No row runs /sc:implement, a commit or a push") to say that the `launch` row runs the chain of the rendered launch prompt, which can include `/sc:implement` and, at level `full-submit`, a commit and a push.

Acceptance criteria:
- A governed brief contains the head lines, the marker line exactly once, the two launch lines, and no line that starts with `Command:`.
- Level `none` briefs are unchanged: `test_golden_brief_per_allowed_status` (test_brief.py:64) and `test_fixed_lines_equal_the_contract_template_word_for_word` still pass.
- The launch lines name only the issue number placeholder `{N}` and add no issue text (the closed-input rule in the `brief.py` docstring holds).

## Task 9: Update and extend the brief and guard-binding tests

Depends on: Task 7, Task 8

Edit `tests/issue_pipeline/test_brief.py`: rewrite `test_the_brief_has_no_level_slot` (lines 228-239) so it asserts the parameter list `["issue", "stage", "route", "nonce", "level"]`, that the default of `level` is `"none"`, that `"{LEVEL}" not in TEMPLATE.read_text()` and that `"--pipeline" not in brief.build(452, "plan")`. Leave `test_no_row_runs_implement_commit_push_or_submit_and_every_command_is_unattended` (lines 209-223) iterating level `none`. Add tests for the governed rows: for each level in `worktree`, `full`, `full-submit` and each stage in `GOVERNED_STAGES`, a 32-hex nonce gives one marker line, no `Command:` line, the path `.dev/issues/452/launch-prompt.md`, and none of `/sc:implement`, `/task`, `git commit`, `git push`, `/sc:pr-submit` (they live in the prompt, not the brief); and the refusals `no-nonce`, `bad-route`, `bad-level`, `bad-stage`. Extend `tests/hooks/test_launch_level_guard_worker.py` after line 366 with a test, built from the helpers of `test_a_brief_built_with_a_pending_nonce_binds_the_worker_and_one_without_does_not` (lines 338-366), that `pending --level full` and `pending --level full-submit` plus `brief.build(9, "implement", None, nonce, level)` bind the worker session at that level.

Acceptance criteria:
- `uv run pytest tests/issue_pipeline/test_brief.py tests/hooks/test_launch_level_guard_worker.py -v` passes.
- The rewritten signature test fails when `level` is removed from `build`, and the governed-row test fails when a `Command:` line is added to the `[launch]` section.
- The binding test asserts the bound level word equals the level passed to `pending`.

## Phase 4: Skill script changes

```

### .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md:187-200

```markdown
## Task 14: Update the issue command, the user guide, the architecture reference and the design records

Depends on: Task 12

Edit `src/superclaude/commands/issue.md` where it says the claim launches an agent (lines 4, 43, 45, 84, 87, 101 and 121 mention a launched agent; the `--pipeline` option row is at line 43) so that `worktree` and `full` create the worktree and a coordinator-started agent works in it, and `none` still creates no worktree. Edit `docs/designs/sc-issue-claim-pipeline-flag.md` (rule B17 describes the launch through `orca agent launch --surface terminal`) with a dated amendment line that records the handoff, and in that document list the three facts that stay unverified (guard acceptance of a coordinator-started agent at stage `implement` and level `full-submit`, the source of a session's own terminal handle, whether a claim can read `dispatch.json`). Update the two living documents that describe the old launch so they say the coordinator starts the agent for `worktree` and `full`: `docs/user-guide/commands.md` (lines 102, 327, 336 and 357) and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (lines 263, 1083, 1111, 1134, 1441, 1477, 1806, 1808, 1948 and 2225). Add one dated amendment line, and change no existing decision line, to each design record that describes the launched agent: `docs/designs/sc-issue-command.md` (lines 499 and 501), `docs/designs/sc-issue-launch-level-hook.md` (line 23), `docs/designs/issue-watcher-status-pipelines.md` (lines 26, 28, 84, 88 and 134), `docs/designs/issue-watcher-zero-setup-coder-handoff.md` (lines 53 and 61) and `docs/designs/issue-watcher-setup.md` (line 628).

Acceptance criteria:
- `src/superclaude/commands/issue.md`, `docs/user-guide/commands.md` and the architecture reference no longer say the claim launches the agent for `worktree` and `full`; each of their listed lines now names the coordinator-started agent or is unchanged because it describes level `none`.
- Each design record named above carries one dated amendment line that points at the handoff design, and no existing decision line is deleted or reworded.
- `docs/designs/sc-issue-claim-pipeline-flag.md` carries the amendment and the three open facts.
- `grep -rn 'src/superclaude' src/superclaude/commands/issue.md` finds no new hit.

## Phase 6: Coordinator contract and guard

```

### src/superclaude/cli/issue_pipeline/brief.py:19-80

```python
STAGES = ("research", "spec", "plan", "debug")
ROUTES = ("design", "brainstorm")


class BriefRefused(Exception):
    """A closed refusal; no brief is produced. ``reason`` never holds input text."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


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

### src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:1-30

```text
# Worker brief template for a coordinator's worker at level none (issue pipeline, plan Tasks 7 and 11).
# One row per allowed Status (research, spec, plan, debug); the spec row has two routes, chosen from
# the `spec-route:` line of issue-summary.md. Slots: {N} (a validated issue number) and {STAGE} (one
# of the four closed stage words) only. The five fixed lines below are copied from section 5 of
# src/superclaude/core/WORKER-CONTRACT.md; a test keeps the two copies equal. The Worktree line
# differs on purpose: the coordinator fills the path of the worktree the claim script made. No row
# runs /sc:implement, /task, a commit or a push. The debug row has no --fix.
[head]
Guard: before running anything, check every Command: line below under the brief guard in ~/.claude/WORKER-CONTRACT.md; on a refusal run nothing and send worker_done --outcome failed with a body starting "guard refused:".
Chain: run every Command: line in one turn without stopping between them (WC-14); write a handoff file after each (WC-15); send ack lines for coordinator answers (WC-12).
On a blocked gate: report blocked
Plan approval: after writing the plan, follow rule WC-17 in ~/.claude/WORKER-CONTRACT.md before any further step.
Local commit: not authorized
Report directory: .dev/issues/{N}/worker-{STAGE}
Worktree: path:<existing worktree>
Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.
Relaunch: In review fails the project check, so after the coordinator's move to In review a relaunch needs the owner to move the Status back to an allowed value.
[marker]
Launch marker: [sc-launch:v1:{NONCE}]
[research]
Command: /sc:research "issue {N} @.dev/issues/{N}/issue-summary.md" --unattended --report-dir .dev/issues/{N}/worker-research
[spec-design]
Command: /sc:design .dev/issues/{N}/issue-summary.md --type architecture --format spec --unattended --report-dir .dev/issues/{N}/worker-spec
[spec-brainstorm]
Command: /sc:brainstorm "issue {N} @.dev/issues/{N}/issue-summary.md" --blind --handoff design --unattended --output .dev/issues/{N}/worker-spec
Command: /sc:design .dev/issues/{N}/worker-spec/merged-requirements.md --type architecture --format spec --unattended --report-dir .dev/issues/{N}/worker-spec-design
[plan]
Command: /sc:workflow .dev/issues/{N}/issue-summary.md --depth standard --handoff none --unattended --report-dir .dev/issues/{N}/worker-plan
[debug]
Command: /sc:troubleshoot "issue {N} @.dev/issues/{N}/issue-summary.md" --unattended --report-dir .dev/issues/{N}/worker-debug
```

### tests/issue_pipeline/test_brief.py:209-239

```python
def test_no_row_runs_implement_commit_push_or_submit_and_every_command_is_unattended() -> (
    None
):
    forbidden = ("/sc:implement", "/task", "git commit", "git push", "/sc:pr-submit")
    for stage, route in ROWS:
        text = brief.build(452, stage, route)
        commands = [line for line in text.splitlines() if line.startswith("Command:")]
        assert len(commands) == (2 if (stage, route) == ("spec", "brainstorm") else 1)
        for token in forbidden:
            assert token not in text, (stage, token)
        for line in commands:
            assert "--unattended" in line
            assert (
                len(re.findall(r"--(?:output|report-dir) ", line)) == 1
            )  # exactly one report directory
            if line.startswith("Command: /sc:workflow"):
                assert "--handoff none" in line


def test_the_brief_has_no_level_slot() -> None:
    """The brief is used only at level none: it names no level and offers no level argument."""
    import inspect

    assert list(inspect.signature(brief.build).parameters) == [
        "issue",
        "stage",
        "route",
        "nonce",
    ]
    assert "{LEVEL}" not in TEMPLATE.read_text()
    assert "--pipeline" not in brief.build(452, "plan")
```

## Coverage slice

| Requirement | Spec line | Status | Matched task | Quote |
|---|---|---|---|---|
| INF-001 | 17 | matched | T4 | No second, restricted agent is ever started. |
| INF-002 | 17 | matched | T12 | The claim agent finishes after it has made the worktree and written a handoff. |
| INF-003 | 18 | UNMAPPED | - | required closure by recorded identity, after proving the session stopped; otherwise `cleanup-blocked` and esca |
| INF-004 | 19 | matched | T12 | The coordinator starts the work agent at level `full-submit` too. |
| INF-005 | 20 | matched | T15 | The `launch` subcommand is no longer called by the claim. |
| INF-008 | 58 | UNMAPPED | - | an `enforce` subcommand that gives the coordinator the IR-4 preflight and L2 check that only `launch` runs tod |
| INF-036 | 163 | matched | T15 | New template section `[launch]`, used instead of a `Command:` row |
| INF-037 | 168 | matched | T10 | New subcommand `orca_worktree.py enforce --number <N> --source <D> --level <worktree/full/full-submit>` |
| INF-043 | 183 | matched | T15 | `$WC` needs an explicit clause that lets the coordinator close another session's terminal under rule 2 and now |
| INF-049 | 251 | matched | T15 | add the one-line identity rule (the JSON record is identity; markdown handoffs are bodies). |
| INF-050 | 252 | matched | T15 | Add the clause that lets the coordinator close the claim terminal under the rule of 3.6 and nowhere else. |
| INF-051 | 253 | matched | T15 | Add the Run rule of 3.7 and name issues 755 and 786 as owners. |
| INF-052 | 254 | matched | T16 | State that the commands in the prompt are not forced to carry `--unattended`, and that every outward action st |
| INF-053 | 255 | matched | T15 | Until it is approved, H3 refuses `full-submit`. |
| INF-054 | 256 | matched | T12 | add that the `worker-start` path is not yet observed |
| INF-055 | 262 | matched | T2 | `$SRC/cli/issue_pipeline/handoff.py` (new): record, state machine, locks, writes. |
