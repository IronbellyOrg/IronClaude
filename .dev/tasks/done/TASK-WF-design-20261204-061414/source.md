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

## Revision 1

- Replaces package: TASK-WF-design-20261204-054924 (archived under .dev/tasks/archive/TASK-WF-design-20261204-054924/)
- Review report: .dev/reflect/pre-design-20261204055304/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
