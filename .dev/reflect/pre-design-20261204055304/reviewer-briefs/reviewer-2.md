# Reviewer brief 2 (qa)

Review task (read-only): audit the tasklist (plan) in the first grounding hunk against the spec (`./source.md`). Return ONE card in markdown with: a verdict line (PASS or FAIL), a findings table (id, grade, claim, file:line evidence), then `reviewer_model_self_report`. Grade each finding exactly one of: `Blocking (Decision):`, `Blocking (Missing):`, `Blocking (Safety):`, `Medium:` or `Note:`. A finding is Blocking only when correcting the plan would change a named decision, outcome or acceptance check the plan rests on (Decision), a required deliverable of the spec is absent in substance (Missing), or following the plan would lose data or break a safety boundary (Safety). A defect of wording only is a Note. Tag every claim Grounded (with a real `file:line` you could Read) or `[INFERRED]`; drop what fits neither. A zero-finding result is valid if you state what you checked. Do not edit, write or run anything.

Persona: qa: audit coverage and acceptance criteria. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

## T1 card excerpt

## Coverage

- Pass 1 (labelled IDs): 0 rows. Pass 2 (inferred, quote-pinned): 16 rows INF-001 to INF-016, matrix at `<output>/artifacts/coverage-matrix.yaml`.
- Deterministic containment match (threshold 0.6): 11 of 16 matched, `coverage_pct_union` 0.6875, `S_dev_density` 0.3125.
- Unmatched by the string rule: INF-004 (stage text unchanged; the plan carries it as a Constraint, not a task), INF-005 (`cmd_launch` calls `start_refusal`; Task 1 body says it in other words), INF-011 (regression command; Task 9 holds the command), INF-015 (network test text assert; Task 9 holds it), INF-016 (`make sync-dev` and `make verify-sync`; Task 9 holds them). [INFERRED] four of the five are covered in substance by the tasks named, and only the wording differs.
- `coverage_degraded: parsed-sparse` (0 parsed rows, 16 inferred rows).

### Recommendations

- Proceed to Tier 2: `coverage_degraded` is set, `S_domains` is 3 (code, docs, tests) and `S_dev_density` is above 0.20.

Self-reported confidence: 0.80.


## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-04T05:49:24Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1108 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1108

### .dev/tasks/to-do/TASK-WF-design-20261204-054924/TASK-WF-design-20261204-054924.md:1-119

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-design-20261204-054924
version: "1"
priority: Medium
created_date: "2026-12-04"
---

# Route floor follow-ups from PR 1107 (issue 1108)

Source: ./source.md
Goal: The seven Medium review findings left open by the route floor work of issue 1083 are each fixed or closed with a stated reason: the coordinator start path runs the same route floor check as `launch`, the guarantee text says a hand-edited launch prompt exempts a claim, the wording and test gaps are closed, and one regression command passes.

## Constraints

- Option B of the source decides item 1: no rendered marker line is added; the guarantee text and a docstring say that a hand-edited `Stage:` line exempts the claim.
- The stage text of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` and `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` stays unchanged for stage claims (owner decision 1 of issue 1083).
- Edit only `src/superclaude/` and `tests/` files named by a task, then refresh the gitignored `.claude/` mirror with `make sync-dev`; stage nothing under `.claude/`.
- The finished plan package of issue 1083 is not edited: items 2 and 4 are closed with the reasons in section 4 of `./source.md` (its items 2 and 4).
- No installed primitive gains a `src/superclaude/...` path.
- Keep the existing wording that tests pin: `an agent started outside `launch``, `a typed `--stage``, `--pipeline none`, `a misjudged type or complexity`, `does not follow `next-steps.md` in order`, and the H6 rule that the step names `adopt-create` and never names `full-submit`.

## Phase 1: Shared pre-start check for launch and enforce

## Task 1: Add start_refusal and use it in cmd_launch and cmd_enforce

Source section 3 (item 7). In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, add `start_refusal(source: Path, wt: Path, number: int) -> str | None` directly after `route_floor_refusal`; it returns `stale_prompt(source, wt, number) or route_floor_refusal(wt, number)`. In `cmd_launch`, replace the two consecutive checks (the `stale_prompt` call and the `route_floor_refusal` call with their comment) by one call to `start_refusal`, keeping the refusal shape `finish(launch_result("failed", [(failed, text)]))`, the order (stale prompt first, then route floor) and the comment that the check reads the worktree copies. In `cmd_enforce`, replace the `stale_prompt` call by `start_refusal` and build the refusal the same way as today (`launch_result("failed", [("W-LAUNCH-FAILED", text)])`, `layers` null). Update the `cmd_enforce` docstring and its inline comment to say it also runs the route floor check and still writes no pending record, no launch entry and no `launch-result.json`. `stale_prompt` and `route_floor_refusal` have no other caller than these two commands, so no other file changes.

Acceptance criteria:
- `start_refusal` exists once in `orca_worktree.py`; `stale_prompt(` and `route_floor_refusal(` are called nowhere except inside `start_refusal`.
- `cmd_launch` still refuses a stale prompt first and a route floor violation second, with the same `W-LAUNCH-FAILED` detail text as before, and writes `launch-result.json` through `finish` as before.
- `cmd_enforce` on a worktree whose `next-steps.md` breaks the floor returns status `failed`, warning `W-LAUNCH-FAILED`, a detail containing `route floor: <reason>` and `layers` null, and writes nothing.
- The existing launch and enforce tests still pass: `uv run pytest tests/skills/test_issue_orca_worktree.py -k "route_floor or enforce or launch"`.

## Task 2: Test the route floor check in enforce

Depends on: Task 1

Source section 3, Tests (item 7). In `tests/skills/test_issue_orca_worktree.py`, change `run_enforce` (next to `test_enforce_ok_changes_nothing_and_starts_no_agent`) to accept `**env: str` and pass it to `fake.env(SC_ORCA_SHIM_INTERVAL="0", **env)`, as `run_launch` does. Add four tests after `test_enforce_refuses_a_worktree_prompt_that_differs_from_the_source`, using the existing `launch_scene`, `floor_files`, `REAL_FLOOR`, `FLOOR_BAD_STEPS`, `ROWS`, `folder_bytes`, `launch_calls` and `no_launch_happened`-style checks of that file: the floor-breaking chain is refused with `route floor: missing-brainstorm`, `layers` null, unchanged claim folder bytes and no launch call; a missing `superclaude` command (`fake_orca.path_without("superclaude")` as `PATH`) gives `route floor: not checked`; the held chain `ROWS["Feature, complex"]` with the real check gives status `ok`; a rendered `Stage: spec. ` line written to both the claim folder prompt and the worktree prompt exempts a floor-breaking chain.

Acceptance criteria:
- Four new `test_enforce_*` tests exist in `tests/skills/test_issue_orca_worktree.py`; the floor-breaking chain test and the missing `superclaude` test fail when the `start_refusal` call in `cmd_enforce` is replaced by `stale_prompt` alone.
- `run_enforce` keeps its existing callers working: the existing `test_enforce_ok_changes_nothing_and_starts_no_agent`, `test_enforce_names_w_l2_absent_exactly_when_l2_is_not_owned`, `test_enforce_fails_with_w_enforcement_absent_and_names_the_condition`, `test_enforce_refuses_a_worktree_prompt_that_differs_from_the_source` and `test_enforce_without_a_worktree_record_fails` pass unchanged.
- `uv run pytest tests/skills/test_issue_orca_worktree.py -k enforce` passes.

## Phase 2: Contract and claim text

## Task 3: State the route floor check in H2 and H6 of the worker contract

Depends on: Task 1

Source section 3, Contract and claim text (item 7). In `src/superclaude/core/WORKER-CONTRACT.md`, in step H6 (Enforce and reserve) add after the sentence that `enforce` must return `ok` and writes no pending record: `enforce` also runs the offline route floor check on the worktree's copies of `issue-summary.md`, `next-steps.md` and `launch-prompt.md`, the files the worker reads; a refusal comes back as `W-LAUNCH-FAILED` with the detail `route floor: <reason>`, starts nothing, leaves the handoff unchanged and is reported to the person. In step H2 (Validate), where it says `enforce` runs the same stale-prompt comparison as `launch`, add that it also runs the same route floor check, which judges the worktree's own `next-steps.md` that H2 does not hash. Do not put the word `full-submit` in H6 and keep the `adopt-create` wording of H6.

Acceptance criteria:
- H2 and H6 in `src/superclaude/core/WORKER-CONTRACT.md` both name the route floor check of `enforce`.
- `uv run pytest tests/skills/test_issue_handoff_agreement.py tests/skills/test_issue_protocol.py` passes (the H1 to H10 order, the H2 hash sentence and the H6 `adopt-create` and no `full-submit` rules are unchanged).

## Task 4: Say that a hand-edited prompt and enforce are covered in the guarantee

Depends on: Task 1

Source section 2, Required text changes (item 1), and section 3 (item 7). In `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, in the paragraph that starts `What the check guarantees` (Wave 5, after step 2a): change `` `handoff-create` and `launch` refuse `` to `` `handoff-create`, `launch` and `enforce` refuse ``; change the end of the Not covered list to `` a typed `--stage`, a launch prompt edited by hand to hold a `Stage:` line (the check reads that line as proof of a typed `--stage`), an agent started outside `launch` and `enforce`, a misjudged type or complexity, and an agent that does not follow `next-steps.md` in order ``. In `tests/skills/test_issue_protocol.py`, add `"a launch prompt edited by hand"` to `GUARANTEE_LIMITS`. Use no overclaim word of `GUARANTEE_OVERCLAIMS`.

Acceptance criteria:
- The guarantee paragraph names `enforce` among the commands that refuse and names a hand-edited launch prompt as not covered.
- `GUARANTEE_LIMITS` holds the new phrase, and `test_route_floor_guarantee_problems_catch_each_mutation` fails if that sentence is removed from the paragraph.
- `uv run pytest tests/skills/test_issue_protocol.py -k "route_floor or guarantee"` passes, and `guarantee_problems` still reports nothing for the edited paragraph.

## Task 5: Reword step 4a and pin the wording

In `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, step 4a (Wave 5): replace `keep its `next_steps_sha256` and its result line for Wave 6` by `keep its `next_steps_sha256` and the `floor` and `reason` values it prints for Wave 6`, because `route-floor check --json` prints one JSON object and no result line (source section 4, item 5). In `tests/skills/test_issue_protocol.py`, in `test_route_floor_step_4a_sits_between_wave_5_steps_4_and_5`, add assertions that `result line` is not in the step 4a line and that the line names `floor` and `reason`. The Wave 6 sentence about the claim comment (`the route floor result`) stays as it is.

Acceptance criteria:
- Step 4a no longer contains the words `result line` and names `floor` and `reason`.
- `uv run pytest tests/skills/test_issue_protocol.py -k step_4a` passes and fails when the old wording is restored.

## Task 6: Pin the Feature complex clause of step 2a

In `tests/skills/test_issue_protocol.py`, in `test_route_floor_step_2a_sits_between_wave_5_steps_2_and_3`, add `assert "the Feature complex row when either cannot be read" in block` (source section 4, item 3). The phrase is already in step 2a of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, so no text changes.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py -k step_2a` passes.
- Removing the parenthesis `(the Feature complex row when either cannot be read)` from step 2a makes that test fail.

## Phase 3: Docstrings and comments

## Task 7: Correct the stage block docstring and comment in route_floor.py

In `src/superclaude/cli/issue_pipeline/route_floor.py`, edit the docstring of `stage_of_prompt`: replace `so only the block that the code rendered counts` by text that says any line `Stage: <stage>. ` in the prompt counts, that the function cannot tell a line the render step wrote from one added by hand, and that a hand-edited prompt therefore exempts the claim (source section 2, item 1). Edit the comment above `_STAGE_BLOCK` (`A rendered stage block of templates/launch-prompt.md (the code writes it, never the agent).`) so it no longer says the agent never writes it. No regular expression and no behavior changes.

Acceptance criteria:
- The docstring and the comment match the behavior of `stage_of_prompt` and `decide` (the stage exemption at the start of `decide`).
- `uv run pytest tests/issue_pipeline/test_route_floor.py` passes unchanged, including the tests that call `stage_of_prompt` and `decide` with a launch prompt text.

## Task 8: Correct the order comment in handoff-create and pin the order

In `src/superclaude/cli/issue_pipeline/cli.py`, in `handoff_create_command.action`, replace the comment before `_route_floor_gate(texts)` (`The floor check runs after every refusal made above ...`) by one that says the check runs after the refusals this function makes (`input-missing`, `input-unreadable`, `ready-fields-missing` and the `--submit` `bad-level`) and before the setup refusals inside `handoff.create` (`bad-repo`, `bad-stage`, an unknown level as `bad-level` and the rest), so an input that breaks the floor and also carries a `handoff.create` fault reports `route-floor` (source section 4, item 4). In `tests/issue_pipeline/test_handoff_cli.py`, add a test next to `test_an_unknown_level_with_a_violating_chain_is_bad_level` that creates a handoff with `--repo not-a-repo` (rejected by `_REPO` in `src/superclaude/cli/issue_pipeline/handoff.py`): with the violating chain `NO_BRAINSTORM` for `FEATURE_COMPLEX` the output is `refused:route-floor`, with the held chain `HELD` it is `refused:bad-repo`, and no record is written in either case.

Acceptance criteria:
- The comment in `cli.py` matches the code order of `handoff_create_command.action`.
- The new test passes and fails when `_route_floor_gate(texts)` is moved after `handoff.create`.
- `uv run pytest tests/issue_pipeline/test_handoff_cli.py` passes.

## Phase 4: Network test and regression run

## Task 9: Assert the refusal text in the network test and run the regression command

Depends on: Task 8

In `tests/issue_pipeline/test_handoff_cli.py`, in `test_handoff_create_makes_no_network_call`, change the last line so the refusing call is stored as `res`, asserts `res.exit_code == 1` and asserts `res.output.strip() == "refused:route-floor"`; a patched `AssertionError` also gives exit 1 but prints no such text (source section 4, item 6).

Acceptance criteria:
- The test asserts the refusal text, so it tells an exit 1 caused by the route floor refusal apart from an exit 1 caused by the `AssertionError` that the `refuse` stub raises (that case prints no `refused:route-floor`).
- The regression command of item 2 passes: `uv run pytest tests/issue_pipeline tests/skills/test_issue_protocol.py tests/skills/test_issue_orca_worktree.py tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_handoff_agreement.py`.
- `make sync-dev` then `make verify-sync` pass, and `make lint` passes.
- `git status --short` shows no path under `.claude/` as staged.
```

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1940-1962

```python
def route_floor_refusal(wt: Path, number: int) -> str | None:
    """Why the worktree's copies of the claim files break the route floor, else None.

    Runs the offline ``superclaude issue-pipeline route-floor check`` on the three copies
    in the worktree, the files the launched agent reads. Exit 0 passes; exit 1 is a
    violation (the reason word is read from the JSON); anything else, a missing command
    or a timeout is "not checked", which also refuses.
    """
    base = wt / ".dev" / "issues" / str(number)
    argv = ["superclaude", "issue-pipeline", "route-floor", "check", "--json"]
    argv += ["--summary", str(base / "issue-summary.md")]
    argv += ["--next-steps", str(base / "next-steps.md")]
    argv += ["--launch-prompt", str(base / "launch-prompt.md")]
    res = run(argv)
    if res.ok:
        return None
    if res.rc == 1 and not res.timed_out and not res.missing:
        data = parse_json(res.out)
        reason = data.get("reason") if isinstance(data, dict) else None
        if not isinstance(reason, str) or not reason:
            reason = next((ln.strip() for ln in res.out.splitlines() if ln.strip()), "")
        return f"route floor: {reason or 'violated'}"
    return "route floor: not checked"
```

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2006-2042

```python
def cmd_enforce(args: argparse.Namespace) -> int:
    """Check (and install) the enforcement layers for the issue worktree; start nothing.

    Writes no pending record, no launch entry and no launch-result.json.
    """
    main_common = git_common_dir()
    wt = guarded_record_path(Path(args.source), main_common) if main_common else None
    if wt is None:
        result = launch_result(
            "failed", [("W-LAUNCH-FAILED", "no usable worktree record")]
        )
        layers = None
    else:
        # The same stale-prompt refusal as launch (the handoff worker reads this
        # worktree copy), then the enforcement layers.
        stale = stale_prompt(Path(args.source), Path(wt), args.number)
        if stale:
            refused, l2, l2_notes = (
                launch_result("failed", [("W-LAUNCH-FAILED", stale)]),
                None,
                [],
            )
        else:
            refused, l2, l2_notes = check_enforcement(wt)
        if refused:
            result, layers = refused, None
        else:
            result = launch_result("ok", l2_notes)
            layers = session_report(wt, l2)[1]
    return emit(
        {
            "status": result["status"],
            "warning": result["warning"],
            "detail": result["detail"],
            "layers": layers,
        }
    )
```

### src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2077-2087

```python
    stale = stale_prompt(source, Path(wt), number)
    if stale:
        return finish(launch_result("failed", [(failed, stale)]))
    # The route floor check reads the worktree copies, so a stale or edited copy is judged.
    floor = route_floor_refusal(Path(wt), number)
    if floor:
        return finish(launch_result("failed", [(failed, floor)]))
    # Order: the already-launched, stale-prompt and route-floor checks above come first,
    # the enforcement helper next, and only then publish_pending, so a refusal leaves
    # no launch record and starts no agent.
    refused, (l2, l2_reason), l2_notes = check_enforcement(wt)
```

### src/superclaude/skills/sc-issue-protocol/refs/claim.md:104-109

```markdown
2a. Route floor (without `--stage` only; a `--stage` claim skips this step and nothing in it changes for that claim). Run `superclaude issue-pipeline route-floor check --json --summary <D>/issue-summary.md --next-steps <D>/next-steps.md` and read its JSON. Exit 0: add the line `Route floor: held` (or `Route floor: not applicable` when the `floor` key says `not-applicable`) under the title of `<D>/next-steps.md` and continue. Exit 1: rewrite `<D>/next-steps.md` once from the default row of `refs/chains.md` for the type and complexity read from the summary (the Feature complex row when either cannot be read), drop any `Default row not used` line, add the line `Route floor: applied, /sc:recommend started at <command>` (`<command>` is the first command `/sc:recommend` had chosen), and run the check again. A second exit 1, an exit 2 or a missing `superclaude` command is STOP `E-ROUTE-FLOOR` before Wave 6, naming the reason; nothing is posted and the assignment stays.

   What the check guarantees: for a feature whose `issue-summary.md` says medium or complex, or cannot be read, claimed without `--stage`, `handoff-create` and `launch` refuse unless the steps of `next-steps.md` put `/sc:brainstorm` and then `/sc:design` before the first `/sc:workflow`, `/sc:implement`, `/task` or `/sc:task` step. A malformed or shell step is refused for any claim without `--stage`, bug and simple claims included. How far an agent runs after that stays as it is today: the `--pipeline` level sets it. Not covered: `--pipeline none` (only this model-run check), a typed `--stage`, an agent started outside `launch`, a misjudged type or complexity, and an agent that does not follow `next-steps.md` in order.
3. Launch level rule: Resolve the level `<L>`. When `--pipeline` was given, `<L>` is its value (an explicit value always wins) and no rule runs. When it was omitted, read `Type`, `Complexity` and `Effort estimate` from `<D>/issue-summary.md`. If any of the three cannot be read (a missing line, a value that is not one of the allowed words, or hours that are not a number), `<L>` is `worktree` and no other check runs; this check comes first, so a bug whose hours cannot be read also gets `worktree`. Otherwise `<L>` is `full` for a bug (every bug, including a complex one), `full` for a feature whose complexity is `simple` or `medium` and whose effort is 16 hours or less, and `worktree` for a feature whose complexity is `complex` or whose effort is over 16 hours. Hold one line and print nothing yet; the Final output prints it once, with the launch result: `Level: <L> (explicit)` for a given flag, or `Level: <L> (default: <reason>)` with the reason one of `bug`, `simple or medium feature of 16 hours or less`, `complex feature`, `feature over 16 hours` or `could not read type, complexity or hours`. `--pipeline none` prints no level line. The `--submit` check of the command has already run: `--submit` needs an explicit `--pipeline full`. What the levels mean: `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. Manual versus watcher: the steps of a manual claim come from the recommended chain and its level may be picked from the issue; the steps of a watcher claim come from the stage table and its level is the Pipeline value.
4. Set the plan boundary. `next-steps.md` carries the line `Plan boundary: after step <K>` under its title. `<K>` is the number of the last step before the first step whose command is `/sc:implement` or `/task` (default D7); when the first step is itself the implementation step the line reads `Plan boundary: before step 1` (so it does for the implement stage at level `worktree`). Level `worktree` stops there until a human approves; `--pipeline full` ignores the line.
4a. Without `--stage`, run `superclaude issue-pipeline route-floor check --json --summary <D>/issue-summary.md --next-steps <D>/next-steps.md` again on the final `<D>/next-steps.md` (step 4 has set the `Plan boundary` line and the `Route floor:` line is in place) and keep its `next_steps_sha256` and its result line for Wave 6. A non-zero exit of this run is STOP `E-ROUTE-FLOOR` before Wave 6.
```

### src/superclaude/cli/issue_pipeline/cli.py:258-266

```python
        texts: dict[str, bytes] = {}
        for name, p in paths.items():
            entries[name], texts[name] = _read_input(name, p, ready)
        # The floor check runs after every refusal made above and after the input reads, and
        # only for a ready handoff with a known level; an unknown level is refused by
        # handoff.create as bad-level, exactly as before. It runs before handoff.create writes.
        if ready and eff_level in handoff.LEVELS:
            _route_floor_gate(texts)
        return handoff.create(
```

### src/superclaude/cli/issue_pipeline/route_floor.py:92-96

```python
# A rendered stage block of templates/launch-prompt.md (the code writes it, never the agent).
_STAGE_BLOCK = re.compile(
    r"^Stage: (research|spec|plan|implement|debug)\. ", re.MULTILINE
)
_SLASH_COMMAND = re.compile(r"/sc:[a-z][a-z0-9-]*")
```

### src/superclaude/cli/issue_pipeline/route_floor.py:206-215

```python
def stage_of_prompt(launch_prompt_text: str | None) -> str | None:
    """The stage of a rendered ``Stage: <stage>. `` block of the launch prompt, else ``None``.

    The ``--stage`` option of the CLI is never an input: Wave 8 always passes a stage (its
    default is ``plan``), so only the block that the code rendered counts.
    """
    if not launch_prompt_text:
        return None
    match = _STAGE_BLOCK.search(launch_prompt_text)
    return match.group(1) if match else None
```

### tests/skills/test_issue_orca_worktree.py:2089-2094

```python
def run_enforce(
    fake: FakeOrca, git_repo: Path, source: Path, level: str = "full"
) -> dict:
    args = ["enforce", "--number", str(NUMBER), "--source", str(source)]
    args += ["--level", level]
    return run_json(*args, env=fake.env(SC_ORCA_SHIM_INTERVAL="0"), cwd=git_repo)
```

### tests/skills/test_issue_protocol.py:2543-2549

```python
GUARANTEE_LIMITS = (
    "`--pipeline none`",
    "a typed `--stage`",
    "an agent started outside `launch`",
    "a misjudged type or complexity",
    "does not follow `next-steps.md` in order",
)
```

### tests/skills/test_issue_protocol.py:2593-2614

```python
def test_route_floor_step_2a_sits_between_wave_5_steps_2_and_3():
    lines = _wave(_claim(), 5).splitlines()
    two = _unique_line_index(lines, "2. Write `<D>/next-steps.md`")
    two_a = _unique_line_index(lines, "2a. ")
    three = _unique_line_index(lines, "3. Launch level rule:")
    assert two < two_a < three
    block = "\n".join(lines[two_a:three])
    assert "route-floor check" in block and "E-ROUTE-FLOOR" in block
    assert "without `--stage` only" in block and "skips this step" in block
    assert "rewrite `<D>/next-steps.md` once" in block
    assert "STOP `E-ROUTE-FLOOR` before Wave 6" in block


def test_route_floor_step_4a_sits_between_wave_5_steps_4_and_5():
    lines = _wave(_claim(), 5).splitlines()
    four = _unique_line_index(lines, "4. Set the plan boundary.")
    four_a = _unique_line_index(lines, "4a. ")
    five = _unique_line_index(lines, "5. Render the launch prompt")
    assert four < four_a < five
    assert "route-floor check --json" in lines[four_a]
    assert "next_steps_sha256" in lines[four_a]
    assert "STOP `E-ROUTE-FLOOR` before Wave 6" in lines[four_a]
```

### tests/issue_pipeline/test_handoff_cli.py:443-455

```python
def test_handoff_create_makes_no_network_call(folder, tmp_path, monkeypatch) -> None:
    def refuse(*args, **kwargs):
        raise AssertionError("handoff-create reached for the network or a process")

    monkeypatch.setattr(socket.socket, "connect", refuse)
    monkeypatch.setattr(socket, "create_connection", refuse)
    monkeypatch.setattr(subprocess, "Popen", refuse)
    files = _floor_inputs(tmp_path, FEATURE_COMPLEX, HELD)
    assert _run(*_create_args(folder, files)).exit_code == 0
    other = tmp_path / "second"
    other.mkdir()
    bad = _floor_inputs(other, FEATURE_COMPLEX, NO_BRAINSTORM)
    assert _run(*_create_args(folder, bad)).exit_code == 1
```

### src/superclaude/core/WORKER-CONTRACT.md:427-427

```markdown
  2. **H2 Validate.** A handoff that is already `cleaned-up` skips this step and goes straight to the settlement part of H10, because its worktree may be gone by then and settling must not wait for it. For any other state the record must have a known schema, closed enums, a mode of 0600, no symlink in its parents, a `worktree_path` that is a canonical Orca worktree of this repository, and an `outcome` equal to `ready`. Each `inputs` hash must equal the sha256 of the file now on disk: `handoff-show` prints the stored path and sha256 of `launch-prompt.md`, `next-steps.md` and `issue-summary.md`, and the coordinator hashes each of those files and compares. The hash covers the claim's copy of each file only; the worktree's own copy of the launch prompt is compared with the claim's at step H6, where `enforce` runs the same stale-prompt comparison as `launch` and a stale prompt refuses the start. A hash mismatch, a malformed record, or an `outcome` of `failed` or `blocked` is reported to the person and nothing starts. For every record, also run `superclaude issue-pipeline steps-check --next-steps <the claim's copy of next-steps.md> --stage <the record's stage> --level <the record's level>`: the `sha256` it prints must equal the stored hash of `next-steps.md`, and a `refused:<reason>` is a refusal. The stage and level of a record are real for a claim made with `--stage`, because the coordinator adopts only issues the watcher claimed; a claim the watcher did not make is never adopted. A claim of a Ready issue (issue 1057) carries no `--stage`: its chain is the recommended chain, not a stage chain, and Wave 5 step 4b of the claim does not check it, so when the watcher's launch prompt for the issue (the `launch_prompt` of the `claimed` entry, or for an older entry the kept claim line) has no `--stage` word, H2 skips `steps-check` for that record. The live Status is not the test, because the Status of a Ready claim moves to In progress once its worker begins, and a later H2 of the same handoff must keep the exemption. The worktree's own copy of `next-steps.md` is not hashed. A different `steps-check` hash or a `steps-check` refusal is likewise reported to the person and nothing starts. A person's decision to close such a handoff is `handoff-mark --to settled` (allowed from `handed-off` for those two outcomes only).
```

### src/superclaude/core/WORKER-CONTRACT.md:431-431

```markdown
  6. **H6 Enforce and reserve.** Run the `enforce` subcommand of the installed `sc-issue-protocol` script (`--number <N> --source <the claim's issue folder> --level <level>`); it must return `ok`, and it writes no pending record and starts no agent. On `W-ENFORCEMENT-ABSENT` report, start nothing and leave the handoff unchanged. Then run `adopt-create`; only a `created` result allows a start. An `uncertain-launch` or `already-started` result starts nothing and goes to H9. The adoption row is keyed by issue and stage only and nothing retires it, so a new attempt at the same issue and stage after an earlier handoff settled also gets `already-started` here: it starts nothing and a person decides (this feature does not change that key).
```

### .dev/tasks/to-do/TASK-WF-design-20261204-054924/source.md:1-153

```markdown
# Design: route floor follow-ups from PR 1107 (issue 1108)

Grounding: graph:stale (an index build was still running after the 60 s wait at 2026-12-04T05:38:45Z, so every lookup used Glob, Grep and Read; no codegraph tool was called).

Type: component, format: spec. Scope: the seven Medium findings of issue 1108. No implementation code is written here.

## 1. Summary of decisions

| Item | Decision | Kind of change |
|---|---|---|
| 1. A hand-edited `Stage:` line exempts a claim | Say so plainly in the guarantee text and the code docstring; add no marker line | Text, one test pin |
| 2. Criterion 2 not run as one command | Close with a reason; run one named pytest command as this issue's regression gate | None in code |
| 3. Step 2a "Feature complex" clause not pinned | Add one assertion to the existing step 2a wiring test | Test |
| 4. Order sentence of the plan contradicts where refusals live | Close the plan sentence (frozen, done package); correct the live code comment in `cli.py` | One comment, one test |
| 5. Step 4a keeps a "result line" the JSON does not print | Reword step 4a to read `floor` and `reason` from the JSON; pin it | Text, one test pin |
| 6. Network test asserts only exit code 1 | Assert the refusal text `refused:route-floor` | Test |
| 7. `enforce` never runs the route floor check | One shared pre-start check used by both `launch` and `enforce`; update H2 and H6 text | Code, contract text, tests |

## 2. Item 1: the `Stage:` line (decision)

### What happens today (read this turn)

- `_STAGE_BLOCK` is `^Stage: (research|spec|plan|implement|debug)\. ` with `re.MULTILINE` (`src/superclaude/cli/issue_pipeline/route_floor.py:93-95`). `stage_of_prompt` returns the stage of the first match (`:206-215`). `decide` returns `not-applicable` with reason `stage` before it parses anything (`:297-298`).
- Both callers pass the whole launch prompt: `_route_floor_gate` in `handoff-create` (`src/superclaude/cli/issue_pipeline/cli.py:175-190`) and `route_floor_refusal` in `launch` (`src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1940-1962`, which passes `--launch-prompt`).
- The template `templates/launch-prompt.md` renders a `Stage: <stage>. ` line only from a stage block, and only when the claim passed `--stage` (`render_prompt`, `orca_worktree.py:914-923`). The `common`, level, `round` and `submit` blocks contain no line that starts `Stage: `. So a no-stage claim never gets such a line from code; only a hand edit adds one.

### Who can make that edit, and what already catches it

- The worktree copy: `stale_prompt` compares the worktree's `launch-prompt.md` byte for byte with the claim folder's copy (`orca_worktree.py:1910-1937`), and `launch` runs it first (`:2077-2079`). A later edit in the worktree is refused.
- The claim folder copy: H2 hashes the claim's copy of the three files, and the handoff stores the hashes. An edit after `handoff-create` is caught at H2.
- The one open window is the claim folder between the render step (Wave 5 step 5) and `handoff-create` or `launch`, by the claim session or a person with write access. That is the same trust level as a typed `--stage`, which the guarantee already lists as not covered.

### Options

| Option | What it does | Why it is or is not chosen |
|---|---|---|
| A. Rendered marker line | The render step writes a marker line; `stage_of_prompt` requires it | Rejected. The marker is text in the same file, so whoever can type `Stage: spec. ` can type the marker. It adds a template change, a render change, a regex, a parser branch and tests, and it changes the launch prompt bytes for every claim. It would also need a rule for prompts rendered before it existed. It guards against nothing the guarantee does not already disclaim. A real defence would need a secret the agent cannot read, which is out of scope for this issue |
| B. Say it plainly (chosen) | The guarantee text and the docstring state that a launch prompt edited by hand to carry a `Stage:` line exempts the claim | Matches the issue's own second option and the design's stated trust model; no code path changes; stage claims stay byte-identical (owner decision 1 of issue 1083) |

### Required text changes (option B)

1. `refs/claim.md`, guarantee paragraph (line 106 today): extend the "Not covered" list with "a launch prompt edited by hand to hold a `Stage:` line (the check reads that line as proof of a typed `--stage`)". Keep every existing limit word: the test pins `--pipeline none`, `a typed --stage`, `an agent started outside launch`, `a misjudged type or complexity` and `does not follow next-steps.md in order`.
2. `route_floor.py`, docstring of `stage_of_prompt` (`:206-211`): add one sentence that a hand-edited line counts the same and the function cannot tell the difference.
3. `tests/skills/test_issue_protocol.py`, `GUARANTEE_LIMITS` (`:2543-2549`): add the new limit phrase `a launch prompt edited by hand`, so the existing mutation test (`test_route_floor_guarantee_problems_catch_each_mutation`, `:2630`) fails when the sentence is removed.
4. The stage text of `refs/claim.md`, `refs/chains.md` and `templates/next-steps.md` is not touched for stage claims.

## 3. Item 7: run the floor from `enforce` (code)

### Facts (read this turn)

- `cmd_launch` order: already-launched check, `stale_prompt` (`orca_worktree.py:2077-2079`), `route_floor_refusal` (`:2081-2083`), `check_enforcement` (`:2087`), then `publish_pending` and the agent start.
- `cmd_enforce` (`:2006-2042`) runs `stale_prompt` and then `check_enforcement` only. It writes no pending record, no launch entry and no `launch-result.json`.
- The coordinator path is H6 then H7 then H8 of `src/superclaude/core/WORKER-CONTRACT.md`: H6 runs `enforce` and requires `ok`; H8 runs `worker-start`, which never reaches `launch`. H2 hashes only the claim's copies and says the worktree's own `next-steps.md` is not hashed. `copy_issue_dir` never overwrites a tracked file (as the issue states), so an older tracked `next-steps.md` in the worktree can differ from the claim's and reach the worker unchecked.

### Design

Add one helper in `orca_worktree.py` next to `route_floor_refusal`:

```text
start_refusal(source: Path, wt: Path, number: int) -> str | None
    returns stale_prompt(source, wt, number) or route_floor_refusal(wt, number)
```

- `cmd_launch` calls it where it now calls the two functions in turn. The order (stale prompt first, then floor) and the refusal word (`W-LAUNCH-FAILED`, detail unchanged) stay as they are. `finish(...)` still writes `launch-result.json` for launch only.
- `cmd_enforce` replaces its `stale_prompt` call with `start_refusal`. A refusal gives `launch_result("failed", [("W-LAUNCH-FAILED", text)])`, the same shape the stale-prompt refusal gives today, with `layers: null`. Nothing is written, so the docstring "writes no pending record, no launch entry and no launch-result.json" stays true; `superclaude issue-pipeline route-floor check` reads files and makes no network call.
- Anything that cannot be checked (missing `superclaude` command, timeout, exit 2) is the existing `route floor: not checked` refusal, as in launch. This is deliberate: a start the check could not judge does not go ahead.
- The check reads the worktree's three copies, the files the worker reads. It judges the worktree's own `next-steps.md`, which closes the gap H2 leaves.
- `--level` is not an input of the check (it never was), so `enforce` needs no new argument.

Why a shared helper and not a second inline call: item 7 asks for "a shared pre-start validation", and with one function `launch` and `enforce` cannot drift apart again.

### Contract and claim text

- `WORKER-CONTRACT.md` H6: say that `enforce` also runs the offline route floor check on the worktree's copies, that a refusal (`W-LAUNCH-FAILED`, detail `route floor: <reason>`) starts nothing and is reported to the person, and that the handoff stays unchanged (as for a stale prompt). H2 text "where `enforce` runs the same stale-prompt comparison as `launch`" gains "and the same route floor check".
- `refs/claim.md` guarantee paragraph: "`handoff-create` and `launch` refuse" becomes "`handoff-create`, `launch` and `enforce` refuse"; the limit "an agent started outside `launch`" becomes "an agent started outside `launch` and `enforce`" (the pinned substring "an agent started outside `launch`" still matches).

### Tests (item 7)

In `tests/skills/test_issue_orca_worktree.py`, next to the existing `test_enforce_*` tests (`:2103-2165`), using `launch_scene`, `floor_files`, `REAL_FLOOR` and `FLOOR_BAD_STEPS` already defined in that file:

1. `enforce` on a worktree whose `next-steps.md` has no brainstorm or design: `status` is `failed`, `warning` is `W-LAUNCH-FAILED`, `detail` contains `route floor: missing-brainstorm`, `layers` is `None`, the claim folder bytes are unchanged, and no launch call was made.
2. `enforce` with `superclaude` removed from `PATH`: detail contains `route floor: not checked`.
3. `enforce` with a held chain stays `ok` (the existing `test_enforce_ok_changes_nothing_and_starts_no_agent` covers the default stub; add the real-check variant with `ROWS["Feature, complex"]`).
4. A rendered stage block in the worktree prompt exempts `enforce` as it does `launch`.

`run_enforce` takes no extra environment today (`:2089-2094` passes `fake.env(SC_ORCA_SHIM_INTERVAL="0")`); the tests need it to accept the `REAL_FLOOR` and `PATH` overrides that `run_launch` accepts.

## 4. Items 2 to 6

### Item 2 (criterion 2 not run as one command): close with a reason

The finding concerns the plan package `.dev/tasks/done/TASK-WF-designSpec-20261202-201552/`, which is finished and filed in `done/`. The plan's own review recorded the consequence as low: the plan could not turn `tests/skills/test_launch_prompt_handoff.py` red, and the other files ran in task acceptances (`artifacts/prior-findings.md`, M-01). The text of a closed plan is not edited. The substance, one run of the route floor test files together, is done once for this issue as its regression gate:

```text
uv run pytest tests/issue_pipeline tests/skills/test_issue_protocol.py tests/skills/test_issue_orca_worktree.py tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_handoff_agreement.py
```

The eight-file command of the old criterion is not recoverable from a tracked file (`merged-requirements.md` of issue 1083 is not in the repository), so this is a stated replacement and not a copy of it.

### Item 3 (step 2a "Feature complex" clause): test

In `test_route_floor_step_2a_sits_between_wave_5_steps_2_and_3` (`tests/skills/test_issue_protocol.py:2593-2603`), add `assert "the Feature complex row when either cannot be read" in block`. The phrase is in step 2a today (`refs/claim.md:104`, "(the Feature complex row when either cannot be read)"), so the test passes now and fails if the clause is dropped.

### Item 4 (order sentence): close the plan text, fix the live comment

The sentence is in the done plan (`.dev/tasks/done/TASK-WF-designSpec-20261202-201552/TASK-WF-designSpec-20261202-201552.md:154`) and is not edited. Its live counterpart is the comment in `handoff_create_command` (`cli.py:261-263`): "The floor check runs after every refusal made above ... an unknown level is refused by handoff.create as bad-level". What the code does: refusals made in `cli.py` (`input-missing`, `input-unreadable`, `ready-fields-missing`, and `bad-level` for `--submit` with a level other than `full` or `full-submit`) come first, then the floor check, then `handoff.create`, whose `_validate_setup` holds the other refusals (`bad-repo`, `bad-stage`, `bad-level` for an unknown level and the rest). New comment text: the check runs after the refusals this function makes and before the ones inside `handoff.create`, so an input that breaks the floor and also carries a `handoff.create` fault reports `route-floor`. Add one test to `tests/issue_pipeline/test_handoff_cli.py` that pins this: a floor-violating chain with an invalid `--repo` returns `refused:route-floor`. Read `handoff.py` `_validate_setup` before writing the test, to use a repo value it really refuses.

### Item 5 ("result line" in step 4a): reword and pin

`refs/claim.md:109`: replace "keep its `next_steps_sha256` and its result line for Wave 6" with "keep its `next_steps_sha256` and the `floor` and `reason` values it prints for Wave 6". In `test_route_floor_step_4a_sits_between_wave_5_steps_4_and_5` (`tests/skills/test_issue_protocol.py:2606-2614`) add `assert "result line" not in lines[four_a]` and an assert that the line names `floor` and `reason`. Wave 6 (`refs/claim.md:131`) says "the route floor result", which names a result and not a line, so it stays.

### Item 6 (network test): assert the text

In `test_handoff_create_makes_no_network_call` (`tests/issue_pipeline/test_handoff_cli.py:443-455`), keep the first call as is and change the last line to:

```text
res = _run(*_create_args(folder, bad))
assert res.exit_code == 1
assert res.output.strip() == "refused:route-floor"
```

A patched `AssertionError` from `refuse` is turned into exit 1 by the CLI runner but prints no `refused:route-floor`, so the test now tells the two exit-1 causes apart. `refused:route-floor` is the text the existing tests assert for the same input shape (`:423`).

## 5. Files changed (for the implementer)

| File | Change |
|---|---|
| `src/superclaude/cli/issue_pipeline/route_floor.py` | docstring sentence (item 1) |
| `src/superclaude/cli/issue_pipeline/cli.py` | comment at `:261-263` (item 4) |
| `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` | `start_refusal` helper; `cmd_launch` and `cmd_enforce` use it (item 7) |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md` | guarantee paragraph (items 1, 7); step 4a wording (item 5) |
| `src/superclaude/core/WORKER-CONTRACT.md` | H2 and H6 sentences (item 7) |
| `tests/skills/test_issue_protocol.py` | `GUARANTEE_LIMITS`, step 2a and step 4a assertions (items 1, 3, 5) |
| `tests/skills/test_issue_orca_worktree.py` | four `enforce` tests and the `run_enforce` environment argument (item 7) |
| `tests/issue_pipeline/test_handoff_cli.py` | refusal text assert; order pin (items 4, 6) |

After editing `src/superclaude/`, run `make sync-dev` and `make verify-sync`. Stage nothing under `.claude/`. No installed primitive gains a `src/superclaude/...` path.

## 6. Risks and limits

- `enforce` now refuses when `superclaude` is not on the coordinator's `PATH`. `launch` already does, and the coordinator runs the same CLI for `handoff-show` and `steps-check`, so the command is expected to be present; the refusal text names the cause.
- The hand-edit exemption stays by design (option B). The guarantee states it. A secret-backed marker is the only real fix and is not proposed here.
- Item 7 closes the older-tracked-`next-steps.md` path only for coordinator starts that run H6. An agent started by hand is still outside both commands, which the guarantee keeps saying.

## 7. Acceptance mapping (issue "Done when")

| Done-when clause | Met by |
|---|---|
| Item 1: text says an edited prompt exempts the claim | Section 2, changes 1 to 3 |
| Items 2 and 3 have a test or a stated closure | Item 2 closed with reason and one regression command; item 3 test |
| Items 4 and 5 reworded to match the code | Item 4 code comment plus plan text closed; item 5 reworded and pinned |
| Item 6 asserts the refusal text | Section 4, item 6 |
| Item 7 fixed | Section 3 |
```

## Coverage slice

| Requirement | Citation | Match | Tasks |
|---|---|---|---|
| INF-009 | ./source.md:81 | containment | [1] |
| INF-010 | ./source.md:86 | containment | [2] |
| INF-011 | ./source.md:92 | none | [] |
| INF-012 | ./source.md:102 | containment | [6] |
| INF-013 | ./source.md:106 | containment | [8] |
| INF-014 | ./source.md:110 | containment | [5] |
| INF-015 | ./source.md:122 | none | [] |
| INF-016 | ./source.md:137 | none | [] |
