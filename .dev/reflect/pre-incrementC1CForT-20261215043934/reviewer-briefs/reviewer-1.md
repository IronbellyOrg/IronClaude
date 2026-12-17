# Reviewer 1 brief (persona: analyzer)

Review a PLAN (a tasklist) against its SPEC before execution. Audit the supplied hunks and tables; you are read-only. Plan: .dev/tasks/to-do/TASK-WF-incrementC1CForT-20261215-043640/TASK-WF-incrementC1CForT-20261215-043640.md. Spec: .dev/tasks/to-do/TASK-WF-incrementC1CForT-20261215-043640/source.md (an inline prompt that points at the brief named in the hunks below). Also Read the plan fully.

## T1 card excerpt

### analyzer slice (deviation and risk)

- The plan covers each finding of the brief with a task: F-1 Task 3, F-2 Tasks 1, 4, 5, F-4 Tasks 1 and 2, F-3 Tasks 6, 7 and the row edit of Task 8, F-5 Task 10, N-1 and N-2 Tasks 8 and 9 (tasklist lines 31 to 150).
- Deviation candidate (Necessary or Drift, needs a reviewer's call): Task 8 rewords the `refs/return-contract.md` row of the design page ("what the planning skill reads" becomes "what this skill reads of a planning run (`iteration-plan-read/1`)"). The brief orders a restored paragraph and does not order a reworded page row. Page line 957 (`docs/designs/sc-iteration-clickup.md:957`) says the files the called skill reads are stated in `refs/return-contract.md`, so the new wording agrees with it. The other possible reading of the old words is the four contract keys that the planning skill's wave 13 reads (the same line 957).
- Risk: the design rows `E-CLK-RATE-LIMITED` and `E-CLK-READ` of the page (lines 865 and 866) still say "stop (in S9 a note only)" while Task 1 makes the data say stop. The plan's Constraints name this and leave the rows alone (tasklist line 24), and Task 11 records it as an open question. The page and the data will disagree until the owner answers.
- Risk: Task 5 asserts what the driver does before the data is fixed; the plan says to run the verb first and stop if the driver does something other than a stop (tasklist lines 83 to 85). That is the brief's own rule.
- Risk: the second design copy (Task 10) is overwritten whole; the plan checks nothing about its content before the copy except `cmp` afterwards.

### qa slice (coverage and acceptance)

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-15T04:37:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1

### .dev/tasks/to-do/TASK-WF-incrementC1CForT-20261215-043640/TASK-WF-incrementC1CForT-20261215-043640.md:1-29

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-incrementC1CForT-20261215-043640
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Increment C-1c: fix what the independent verification of C-1b found in the ClickUp skill

Source: ./source.md
Goal: The data file, the tests, the refs and the design text of the ClickUp skill `sc-iteration-clickup-protocol` agree with what the driver really does at S9 and with each other: no exact code count fails a data test, the S9 flags and the told sentence of `E-CLK-STATE-INVALID` say only what the skill can back, `refs/return-contract.md` states what this skill reads of a planning run, the design citations and wording are corrected in both design copies, and the second design copy in the planning worktree is identical to the tracked one.

## Constraints

- The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1c.md`; its evidence is the verification file `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup.md` (findings F-1 to F-5, N-1, N-2). Verify each cited line before editing it; the lines in the brief were true at commit `1ba4ac196`.
- No replacement size number anywhere: a count may appear only as a measured fact, never as a limit, and a closed list is compared by name.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Do not edit: any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, the planning skill or its tests (`tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), anything under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` (the driver's behaviour is fixed; the S9 test only documents it), the audit items 9 to 11, or the brainstorm history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md` and the result file.
- Finding F-6 (the C-1b plan review ran as Tier 1 with one reviewer) is not fixed here. It is recorded in the result file only.
- The design rows `E-CLK-RATE-LIMITED` and `E-CLK-READ` of the design page and design copy (section 14 error table, "stop (in S9 a note only)") say what the driver does not do. The brief orders the data to follow the driver, not the design rows. Leave those design rows and the Page cap row of the failure table as they are, and write the conflict as an open question in the result file (what the design says, what the driver does, which one the owner wants).
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`). No em dash or en dash anywhere; plain English.
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch. Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the ruff pinned by the project (`uvx ruff@0.15.20`).
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1c.md`.

## Phase 1: The data file says what the driver does
```

### src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json:109-170

```json
      "told": "The token's account and the writer in the team file must be the same person."
    },
    {
      "code": "E-CLK-STATE-INVALID",
      "exit": 4,
      "kind": "stop",
      "steps": ["S0 to S9"],
      "meaning": "The state root is unusable, or one iteration's journal or mapping is unreadable or contradicts itself; the stop applies to that iteration.",
      "told": "The state folder or one iteration's records cannot be trusted at the path shown; nothing was written for that iteration."
    },
    {
      "code": "E-CLK-ITERATION-KEY",
      "exit": 5,
      "kind": "wait",
      "steps": ["S0 of a plan-run start"],
      "meaning": "The iteration key is bound to another iteration id, or another id has the same dates.",
      "told": "This iteration's key is already bound to another iteration; give the iteration-key answer shown and send the same command again."
    },
    {
      "code": "E-CLK-PREVIOUS-MISSING",
      "exit": 2,
      "kind": "stop",
      "steps": ["S0"],
      "meaning": "The previous iteration named or found has no mapping and no receipt import.",
      "told": "The previous iteration cannot be read; add its receipt to the receipt imports, correct the state root, or pass previous none."
    },
    {
      "code": "E-CLK-IMPORT-UNMATCHED",
      "exit": 4,
      "kind": "stop",
      "steps": ["S0", "S2"],
      "meaning": "A receipt item of this run's iteration matches no wanted item, so a push could create its twin.",
      "told": "A receipt item matches nothing the plan wants, so a push could create a twin of it; fix the receipt or the plan."
    },
    {
      "code": "E-CLK-PAGE-CAP",
      "exit": 3,
      "kind": "stop",
      "note_in_s9": true,
      "steps": ["S1", "S2", "S6", "S9"],
      "meaning": "A listing reached the page limit before ClickUp's last page flag or an empty page.",
      "told": "A ClickUp listing is longer than the page limit, so no duplicate can be ruled out; raise the page limit and run again."
    },
    {
      "code": "E-CLK-RATE-LIMITED",
      "exit": 3,
      "kind": "stop",
      "note_in_s9": true,
      "steps": ["S0", "S1", "S6 to S9"],
      "meaning": "HTTP 429 that the helper's rule does not absorb.",
      "told": "ClickUp asked us to slow down; run resume after the time shown."
    },
    {
      "code": "E-CLK-READ",
      "exit": 3,
      "kind": "stop",
      "note_in_s9": true,
      "steps": ["S0", "S1", "S6 to S9"],
      "meaning": "A read failed after its retries; in S9 the duplicate scan is marked incomplete instead.",
      "told": "A ClickUp read failed after its retries, so nothing more was written; run resume when ClickUp answers again."
    },
    {
```

### tests/skills/iteration_clickup/test_data_files.py:60-70

```python
SECOND_FIELDS = {
    "E-CLK-AMBIGUOUS": ("kind_in_plan_run", "finding"),
    "E-CLK-UNMAPPED-MATCH": ("kind_in_derive", "finding"),
    "E-CLK-PAGE-CAP": ("note_in_s9", True),
    "E-CLK-RATE-LIMITED": ("note_in_s9", True),
    "E-CLK-READ": ("note_in_s9", True),
    "E-CLK-CONFIG-MISSING": ("contract_status", "skipped"),
    "E-CLK-NO-TOKEN": ("contract_status", "skipped"),
}
KIND_COUNTS = {"wait": 2, "finding": 3, "stop-no-block": 1, "stop": 26}

```

### tests/skills/iteration_clickup/test_data_files.py:123-170

```python
def check_error_codes(data):
    problems = []
    codes = data.get("codes")
    if not isinstance(codes, list):
        return ["codes is not a list"]
    names = [c.get("code") for c in codes]
    for name in {n for n in names if names.count(n) > 1}:
        problems.append(f"{name}: listed twice")
    if len(codes) != 32:
        problems.append(f"{len(codes)} codes, not 32")
    for name in set(EXPECTED_CODES) - set(names):
        problems.append(f"{name}: missing from the data file")
    for name in set(names) - set(EXPECTED_CODES):
        problems.append(f"{name}: not in the expected table")
    counts = {}
    for item in codes:
        name = item.get("code")
        if not isinstance(name, str) or not name.startswith("E-CLK-"):
            problems.append(f"{name!r}: does not start with E-CLK-")
        code_exit = item.get("exit")
        in_range = isinstance(code_exit, int) and not isinstance(code_exit, bool)
        if code_exit is not None and not (in_range and 0 <= code_exit <= 5):
            problems.append(f"{name}: exit {code_exit!r} is not null or 0 to 5")
        kind = item.get("kind")
        if kind not in KINDS:
            problems.append(f"{name}: kind {kind!r} is not one of {sorted(KINDS)}")
        counts[kind] = counts.get(kind, 0) + 1
        if name in EXPECTED_CODES and (code_exit, kind) != EXPECTED_CODES[name]:
            problems.append(
                f"{name}: exit and kind are {(code_exit, kind)}, expected {EXPECTED_CODES[name]}"
            )
        steps = item.get("steps")
        if not (
            isinstance(steps, list)
            and steps
            and all(isinstance(s, str) and s.strip() for s in steps)
        ):
            problems.append(f"{name}: steps is not a non-empty list of words")
        for field in ("meaning", "told"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                problems.append(f"{name}: {field} is empty")
        extras = {k: v for k, v in item.items() if k not in CODE_KEYS}
        wanted = SECOND_FIELDS.get(name)
        if extras != ({wanted[0]: wanted[1]} if wanted else {}):
            problems.append(f"{name}: second fields are {extras}, expected {wanted}")
    for kind, number in KIND_COUNTS.items():
        if counts.get(kind, 0) != number:
            problems.append(f"{counts.get(kind, 0)} codes of kind {kind}, not {number}")
```

### src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:785-803

```python
def _as_stop(error, verb):
    """The ``_Stop`` a typed error stands for, or None when the error is not one this skill names."""
    if isinstance(error, _Stop):
        return error
    if isinstance(error, state.StateError):
        stop = _Stop(
            error.code, **({"iteration": error.iteration} if error.iteration else {})
        )
        stop.detail, stop.message = error.detail, error.message
        return stop
    if isinstance(error, team_config.ConfigError):
        return _Stop(error.code, key=error.key_path)
    if isinstance(error, inputs.InputError):
        return _Stop(error.code, detail=error.detail)
    if isinstance(error, clickup_api.ClickUpError) and error.reason != "not_allowed":
        stop = _stop_for(clickup_api, error, verb)
        if error.retry_at:
            stop.fields["retry_after"] = _iso(error.retry_at)
        return stop
```

### src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py:41-107

```python
SCHEMA = "iteration-plan-read/1"
MAP_SCHEMAS = ("iteration-plan-map/1",)
RECORD_FIRST_LINES = ("Status: incomplete", "Status: complete")
UNBUILT_LINE = "wave {n} not built in this version"
WAVES = range(
    13
)  # waves 0 to 12; wave 13 is the wave that calls this skill and is never checked

# Every file this module may open in a planning run folder (a pattern relative to the run folder; ``*`` also crosses
# folders), with the keys of each and whether the planning skill's first increment (I-1) really writes the key.
# ``False`` is UNVERIFIED against a real run: the design's contract names the key, the built planning skill does not
# write it. The first block of ``plan/map.json`` and ``state.json`` are the shapes I-1 really has (a replay of I-1
# in ``test_inputs_contract.py`` checks them); the keys flagged ``False`` are not read by this module.
READ_CONTRACT = {
    "schema": SCHEMA,
    "files": {
        "state.json": {
            "waves.<n>.status": True,  # "ok" once the wave's last verb ended ok (waves 0 to 7 and 10 in a real run)
            "qa.plan": True,  # wave 9 has no waves.9 record in I-1: a plan review round was prepared
            "waves.<n>.ended": False,  # design 12.6: ends_<n>() held on the current input hashes
            "plan_hash": False,  # design 12.6: the current plan hash (recomputed here instead)
        },
        "record.md": {
            "first line": True,  # Status: incomplete or Status: complete
            "wave <n> not built in this version": True,  # waves 8, 11 and 12 in I-1
        },
        "facts.json": {
            "iteration.id": True,
            "iteration.title": True,
            "iteration.start": True,
            "iteration.end": True,  # always written by I-1; may be missing (E-CLK-NO-DUE-DATE is the intake verb's)
        },
        "approvals.tsv": {"plan_hash": True, "line": True},
        "config.lock.json": {
            "people[].id": True,
            "people[].name": True,
            "people[].role": True,
            "features[].id": True,
            "features[].name": True,
            "time_zone": True,
            "clickup_skill": True,  # only when the team file sets it
        },
        "keys.tsv": {"key": True, "repo": True, "number": True},
        "plan/map.json": {
            "schema": True,
            "features[].id": True,
            "features[].stories": True,
            "tasks[].id": True,
            "tasks[].feature": True,
            "tasks[].person": True,
            "tasks[].themes[].stories": True,
            "stories.<key>.title": True,
            "stories.<key>.task": True,
            "iteration": True,  # I-1: the iteration's title only
            "iteration id": False,
            "iteration start": False,
            "iteration end": False,
        },
        "handoff/features/*.md": {"the feature's text for the S3 worker": False},
        # read only to compute the plan hash
        "rulings.tsv": {"whole file": True},
        "apply-plan.tsv": {"whole file": True},
        "cards/*": {"whole file": True},
        "plan/*": {"whole file": True},
        "handoff/*": {"text between BUILT-START and BUILT-END": True},
    },
}
```

## Coverage slice

| id | verbatim quote (source.md:1) | match | best task, ratio |
|---|---|---|---|
| INF-001 | "Fix what the independent verification found" | none | Task 1, 0.20 |
| INF-002 | "findings F-1 to F-5, N-1, N-2; F-6 is recorded in the result file only" | containment | Task 11, 0.80 |
| INF-003 | "No replacement size number anywhere" | none | Task 8, 0.25 |
| INF-004 | "do not touch the planning skill, the driver's behaviour, or finished plan packages" | none | Task 6, 0.38 |
| INF-005 | "result file .dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1c.md" | containment | Task 11, 1.00 |

parsed_count 0, inferred_count 5, coverage_pct_union 0.4000, coverage_degraded parsed-sparse.
