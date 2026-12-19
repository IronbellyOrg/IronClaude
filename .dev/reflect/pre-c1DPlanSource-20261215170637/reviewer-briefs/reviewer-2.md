# Reviewer 2 brief (persona: qa)

Review a PLAN (a tasklist) against its SPEC before execution. Audit the supplied hunks and tables; you are read-only (no Bash, no git, no edits). Plan: .dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-170234/TASK-WF-c1DPlanSource-20261215-170234.md. Spec: .dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-170234/source.md (a prompt with the requirement ids R-1 to R-10 and a section of facts checked against the code). Also Read the plan fully, and Read any file named in a hunk when a hunk is not enough. Grade a finding blocking only if correcting it would change a named decision, required behaviour, acceptance check or quoted number the plan rests on; or a required deliverable is absent; or following the plan would lose data, expose a secret or act outside its declared scope. Wording and formatting defects are MINOR and never blocking.

## T1 card excerpt

### qa slice (coverage and acceptance)

- Every task has `Acceptance criteria:` with at least one bullet; `Depends on` names only lower tasks; no checkbox or numbered line; the gate checks hold (grep).
- The files and symbols the tasks name exist at head `519bba5da` (pre-check in `artifacts/codegraph-grounding.md`), with one correction already made: `tests/commands/test_frontmatter_delimiters.py`.
- R-8 and R-9 are covered in substance (Task 9 and the Constraints) but not named by id.
- The brief's items: M-1 Task 1; M-2 Tasks 1 and 2; M-3 Tasks 7 and 8; M-4 Tasks 4 to 6; N-1 Tasks 3 and 7 (page line 103 deliberately kept as a quotation, listed as a deviation in Task 9); N-4 Tasks 1 and 2; N-2, N-3 skipped and recorded (Task 9); N-5 Task 2; M-5 the plan Constraints and Task 9.
- Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.


End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-15T17:08:47Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1

### .dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-170234/TASK-WF-c1DPlanSource-20261215-170234.md:1-40

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-c1DPlanSource-20261215-170234
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Increment C-1d: make the false sentences of the ClickUp skill true to the code

Source: ./source.md
Goal: Every sentence that the second verification of C-1c found false is true to the driver (R-1 to R-6): `refs/return-contract.md` says the planning run folder is read except for the one file this skill writes and says exactly how the feature files are used; a test ties that ref to the driver's own use of planning-run files; the told sentence of `E-CLK-READ` and the other told sentences that overpromise say only what happened; the design page and both design copies agree with the driver on S9 and on retries; and the result file records everything, including what was skipped and what fell back (R-7 to R-10).

## Constraints

- The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1d.md`; its evidence is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup-2.md`, section 5. Verify each cited line against the file before editing it: the verification's line numbers for `refs/return-contract.md` (151 to 156, 170 to 183) do not exist in the 127-line file; the real places are lines 50 and 52 and the blocks `handoff/features/*.md`, `cards/*`, `plan/*` and `handoff/*` (found by heading, not by line number).
- The driver is the truth: nothing under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` is edited, and neither is the planning skill (`src/superclaude/skills/sc-iteration-plan-protocol/`, `tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, or the history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md`, the new audit and the new result file.
- No size number is a limit anywhere: a count may appear only as a measured fact, and a closed list is compared by name. No em dash or en dash; plain English.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Both design copies stay byte-identical to each other (the tracked `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` and the untracked copy in the planning worktree); the public page `docs/designs/sc-iteration-clickup.md` differs from them on purpose (names left out) and receives the same text edits.
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`).
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch (Task 9). Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the project's pinned ruff (`uvx ruff@0.15.20`). No pull request is opened.
- Tasks 1 to 8 leave their edits uncommitted, so no task undoes an edit with `git checkout`, `git restore` or `git stash`; a temporary edit is made and undone with the Edit tool only, with `sha256sum` before and after.
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1d.md`.
- The plan review of C-1c fell back to one reviewer (finding M-5); the result file records that (Task 9). This plan's own review runs with full reviewers.

## Phase 1: The read contract says what the code does

## Task 1: Correct the sentences of the read section of `refs/return-contract.md` (R-1, R-2 text, R-6 clause)

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md`, section `## What this skill reads of a planning run`. Read first `scripts/lib/inputs.py` (`READ_CONTRACT`, `unwritten_keys`, `_files_under` at about line 325, `plan_hash` at about line 346), `scripts/lib/state.py` (`write_contract`, about line 770: "the only write the skill makes in a planning run folder") and `scripts/iterclick.py` (`_feature_files` at about line 2328 and the text step at about line 2459, where each existing path is passed to the S3 text worker as an input). Then make these changes, and no other:

- The first sentence ("The planning run folder is read, never written.") says the folder is read, except for the one file this skill writes, `clickup/return-contract.yaml` (see `## The contract file`).
- The paragraph that explains the two bullets (about line 52): "read" lists every key `inputs.py` reads from that file; "not read" lists the keys `inputs.py` does not look up, because the planning skill's first increment does not write them (`READ_CONTRACT` flags them False; `unwritten_keys()` lists them) or because another part of this skill, named in that block, uses the file itself. Remove "the code never reads them" and the words "or that this skill does not use".
- The block `handoff/features/*.md`: under "not read" put `the feature's text for the S3 worker` as before (a key of `READ_CONTRACT`; the parser and `test_inputs_contract.py` depend on it) and add a sentence under the block saying exactly: `inputs.py` does not look the feature files up; the driver checks whether `handoff/features/<feature id>.md` exists for each feature item and the S3 text worker is given the path of each file that exists, a missing file being the usual case and no error; the text between `BUILT-START` and `BUILT-END` of each file also enters the plan hash through `handoff/*`. Delete "Only the feature text that the S3 worker would use is unread."
- The blocks `cards/*`, `plan/*` and `handoff/*`: add the clause that a file whose name starts `.tmp-` is left out of the plan hash (`_files_under`). Keep the two bullets and every backticked token of those blocks unchanged.

```

### src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md:46-127

```markdown
`worker_status` is `succeeded`, `partial` or `failed`.

## What this skill reads of a planning run

The planning run folder is read, never written. The read contract is `iteration-plan-read/1`; its single source is the table `READ_CONTRACT` in `scripts/lib/inputs.py`, and every file and key below is taken from that table and from the readers that use it (`intake_test`, `plan_projection`, `plan_hash`). A run that fails the intake test is `E-CLK-PLAN-NOT-READY` (the detail names the first failed condition); a file whose shape the contract does not know is `E-CLK-PLAN-SHAPE`.

Each file has one block of two bullets. "read" lists every key the code reads from that file; a key marked "(plan hash only)" is not looked up by name and only enters the plan hash, and every other key is looked up by name. "not read" lists the keys the design asked for that the planning skill does not write or that this skill does not use; the code never reads them. A key appears in exactly one of the two bullets of its file's block, and a file name that appears in several blocks (`plan/map.json` and `plan/*`) is judged per block.

### `state.json`

- read: `waves.<n>.status`, `qa.plan`
- not read: `waves.<n>.ended`, `plan_hash`

### `record.md`

- read: `first line`, `wave <n> not built in this version`
- not read: none

### `facts.json`

- read: `iteration.id`, `iteration.title`, `iteration.start`, `iteration.end`
- not read: none

### `approvals.tsv`

- read: `plan_hash`, `line`
- not read: none

### `config.lock.json`

- read: `people[].id`, `people[].name`, `people[].role`, `features[].id`, `features[].name`, `time_zone`, `clickup_skill`
- not read: none

The keys of this file that feed the waves up to the plan approval also enter the plan hash.

### `keys.tsv`

- read: `key`, `repo`, `number`
- not read: none

The whole file also enters the plan hash.

### `plan/map.json`

- read: `schema`, `features[].id`, `features[].stories`, `tasks[].id`, `tasks[].feature`, `tasks[].person`, `tasks[].themes[].stories`, `stories.<key>.title`, `stories.<key>.task`, `iteration` (plan hash only)
- not read: `iteration id`, `iteration start`, `iteration end`

The iteration's title and dates come from `facts.json`, not from this file. The whole file also enters the plan hash through `plan/*`.

### `handoff/features/*.md`

- read: `text between BUILT-START and BUILT-END` (plan hash only)
- not read: `the feature's text for the S3 worker`

These files are hashed as part of `handoff/*`: the text between `BUILT-START` and `BUILT-END` of each enters the plan hash. Only the feature text that the S3 worker would use is unread.

### `rulings.tsv`

- read: `whole file` (plan hash only)
- not read: none

Its `config-change` rows are left out of the hash.

### `apply-plan.tsv`

- read: `whole file` (plan hash only)
- not read: none

### `cards/*`

- read: `whole file` (plan hash only)
- not read: none

### `plan/*`

- read: `whole file` (plan hash only)
- not read: none

### `handoff/*`

- read: `text between BUILT-START and BUILT-END` (plan hash only)
- not read: none
```

### src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py:320-362

```python
        if "BUILT-START" in line:
            inside = True
    return "\n".join(out)


def _files_under(run, sub):
    base = run / sub
    if not base.is_dir():
        return []
    return sorted(
        f for f in base.rglob("*") if f.is_file() and not f.name.startswith(".tmp-")
    )


def plan_hash(plan_run):
    """The SHA-256 (hex) of the plan: config slice, rulings, keys, cards, plan files, write plan and handoff bodies."""
    run = _run(plan_run)
    pairs = []
    for name in PLAN_FILES:
        raw = _bytes(run, name)
        if raw is None:
            continue
        if name == "config.lock.json":
            pairs.append((name, _config_slice(raw)))
        elif name == "rulings.tsv":
            data = _rulings_bytes(raw)
            if data is not None:
                pairs.append((name, data))
        else:
            pairs.append((name, raw))
    for sub in ("cards", "plan"):
        for f in _files_under(run, sub):
            rel = f.relative_to(run).as_posix()
            pairs.append((rel, _bytes(run, rel)))
    for f in _files_under(run, "handoff"):
        rel = f.relative_to(run).as_posix()
        pairs.append((rel, _fenced_body(_text(_bytes(run, rel))).encode()))
    digest = hashlib.sha256()
    for name, data in sorted(pairs, key=lambda pair: pair[0]):
        digest.update(
            name.encode() + b"\0" + str(len(data)).encode() + b"\0" + data + b"\0"
        )
    return digest.hexdigest()
```

### src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:2326-2348

```python


def _feature_files(facts, desired):
    """``(paths, omitted ids)``: the planning run's ``handoff/features/<feature id>.md`` that exist, and the ids that have none.

    The planning skill's first increment writes none of these files (design 12.6), so a missing file is the usual case
    and is recorded, never an error."""
    flags = facts.get("flags")
    plan_run = flags.get("plan_run") if isinstance(flags, dict) else None
    found, omitted = [], []
    for item in desired["items"]:
        if item["key"][0] != "feature":
            continue
        fid = item["key"][1]
        path = None
        if isinstance(fid, str) and _ID.fullmatch(fid) and plan_run:
            path = Path(plan_run) / "handoff" / "features" / f"{fid}.md"
        if path is not None and path.is_absolute() and path.is_file():
            found.append(str(path))
        else:
            omitted.append(fid)
    return found, omitted

```

### src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:2458-2474

```python
        job, failures = 2, doc["failures"]
        if doc.get("restore") == "all":
            filled = None
        else:
            keys = [f["key"] for f in failures if f["key"] is not None]
            filled = _restore(_read_text(run_dir / _STUB), stub, keys)
    found, omitted = _feature_files(facts, desired)
    paths = [str(run_dir / "desired.json"), *found]
    prompt_rel = _PROMPT_FILES[job - 1]
    template = (
        state.SKILL_BASE / "templates" / "prompts" / "prompt-clickup-text.md"
    ).read_text(encoding="utf-8")
    values = {
        "STUB": str(run_dir / _STUB),
        "INPUTS": "\n".join(f"- {p}" for p in paths),
        "ITEM_COUNT": str(len(desired["items"])),
        "RULES": texts.rules_text(_jargon()),
```

### src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:932-952

```python


def _write_contract(ctx, values):
    flags = ctx.start_flags()
    plan_run = flags.get("plan_run")
    if not plan_run or not Path(plan_run).is_dir():
        return  # no planning folder: nothing can be written and the caller sees no contract
    report = None
    if values["stop"] != state.ITERATION_KEY:
        if values["preview"]:
            report = values["preview"]
        elif ctx.run_dir is not None and (ctx.run_dir / "result.md").is_file():
            report = str(ctx.run_dir / "result.md")
    full = dict(
        values, command=_command(ctx), report_path=report
    )  # intake: flags known
    try:
        state.write_contract(plan_run, state.contract_text(full))
    except state.StateError:
        pass  # the planning folder cannot be written: the caller sees no contract and says so

```

### src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py:768-792

```python


# ---------------------------------------------------------------- the one file written in a planning run folder
def write_contract(planning_run_dir, text):
    """Write ``<planning run dir>/clickup/return-contract.yaml`` whole: make ``clickup/``, write ``.tmp``, rename it over.

    This is the only write the skill makes in a planning run folder. The planning run folder itself is never made here.
    """
    base = Path(planning_run_dir)
    if not base.is_dir():
        raise StateError(
            PLAN_NOT_READY, f"the planning run folder {base} does not exist"
        )
    folder = base / "clickup"
    try:
        folder.mkdir(exist_ok=True)
        if not folder.is_dir():
            raise OSError("clickup is not a folder")
        _atomic_write(folder / "return-contract.yaml", text)
    except OSError:
        raise StateError(
            PLAN_NOT_READY, f"cannot write the contract in {folder}"
        ) from None
    return folder / "return-contract.yaml"

```

### tests/skills/iteration_clickup/test_inputs_contract.py:466-536

```python
    after = re.search(r"(?m)^## ", body)
    return body[: after.start()] if after else body


def _read_blocks(section):
    """File name -> the whole backticked tokens of its ``- read:`` and ``- not read:`` bullets."""
    blocks = {}
    for part in re.split(r"(?m)^### ", section)[1:]:
        heading, _, rest = part.partition("\n")
        lists = {}
        for line in rest.splitlines():
            found = re.match(r"- (read|not read): (.*)$", line)
            if found:
                lists[found.group(1)] = re.findall(r"`([^`]+)`", found.group(2))
        blocks[heading.strip().strip("`")] = lists
    return blocks


def check_read_section(text, contract):
    """Problems of the ref's section against ``READ_CONTRACT``, judged per file block: a file with no block, a key flagged
    True that is not a token under ``read`` in its file's block, a key flagged False that is, a missing schema word."""
    section = _read_section(text)
    if section is None:
        return [f"no section {READ_SECTION!r}"]
    found = []
    if contract["schema"] not in section:
        found.append(f"the schema word {contract['schema']} is not named")
    blocks = _read_blocks(section)
    for name, keys in contract["files"].items():
        block = blocks.get(name)
        if block is None:
            found.append(f"{name}: no block")
            continue
        for key, flagged in keys.items():
            listed = key in block.get("read", [])
            if flagged and not listed:
                found.append(f"{name}: {key!r} is flagged True and is not under read")
            if not flagged and listed:
                found.append(f"{name}: {key!r} is flagged False and is under read")
    return found


READ_SECTION_BREAKS = {
    "a file's block is gone": lambda t: re.sub(
        r"(?ms)^### `facts.json`.*?(?=^### )", "", t
    ),
    "a True key is gone from read": lambda t: t.replace(", `iteration.end`", ""),
    "a False key is listed under read": lambda t: t.replace(
        "- read: `waves.<n>.status`, `qa.plan`",
        "- read: `waves.<n>.status`, `qa.plan`, `waves.<n>.ended`",
    ),
    "the schema word is gone": lambda t: t.replace("iteration-plan-read/1", "x"),
    "the section is gone": lambda t: t.replace(READ_SECTION, "## Something else"),
}


def test_the_return_contract_ref_states_what_the_contract_says_per_file():
    text = RETURN_CONTRACT_REF.read_text(encoding="utf-8")
    assert check_read_section(text, inputs.READ_CONTRACT) == []
    # a key flagged False in one file and True in another is judged per file
    assert "plan_hash" in _read_blocks(_read_section(text))["approvals.tsv"]["read"]
    assert "plan_hash" in _read_blocks(_read_section(text))["state.json"]["not read"]


@pytest.mark.parametrize("name", sorted(READ_SECTION_BREAKS))
def test_the_read_section_check_fails_on(name):
    text = RETURN_CONTRACT_REF.read_text(encoding="utf-8")
    broken = READ_SECTION_BREAKS[name](text)
    assert broken != text
    assert check_read_section(broken, inputs.READ_CONTRACT) != []

```

### src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json:160-169

```json
    {
      "code": "E-CLK-READ",
      "exit": 3,
      "kind": "stop",
      "steps": ["S0", "S1", "S6 to S9"],
      "meaning": "A ClickUp read failed; the run stops, at S9 as at every other step.",
      "told": "A ClickUp read failed after its retries, so nothing more was written; run resume when ClickUp answers again."
    },
    {
      "code": "E-CLK-AMBIGUOUS",
```

### src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md:24-33

```markdown
| `E-CLK-PAGE-CAP` | 3 | stop | S1, S2, S6, S9 | A ClickUp listing is longer than the page limit, so no duplicate can be ruled out; raise the page limit and run again. |
| `E-CLK-RATE-LIMITED` | 3 | stop | S0, S1, S6 to S9 | ClickUp asked us to slow down; run resume after the time shown. |
| `E-CLK-READ` | 3 | stop | S0, S1, S6 to S9 | A ClickUp read failed after its retries, so nothing more was written; run resume when ClickUp answers again. |
| `E-CLK-AMBIGUOUS` | 5 | wait | S2, S6 | Two or more ClickUp tasks look like the same item; settle them in ClickUp. |
| `E-CLK-WORKER-STALLED` | 4 | stop | S3 | The text writer could not finish its job, for the cause shown; no other writer is used. Fix the cause and run resume. |
| `E-CLK-TEXT-CHECK` | 4 | stop | S3 | The written text for the item shown failed the rule shown twice; run resume to try that step again. |
| `E-CLK-APPROVAL-REFUSED` | 4 | stop | S5, C-0 probe write half, C-0 probe-delete line | That line was not accepted: it must be exact, for this run, from the approver, and sent by chat or a coordinator's relay. |
| `E-CLK-APPROVAL-STALE` | 4 | stop | S6 to S8, probe --cleanup | The files you approved have changed since, so nothing was written; read the new preview and approve again. |
| `E-CLK-NOT-APPROVED` | 4 | stop | S6 to S8, probe --cleanup | That part has no recorded approval, so nothing was written; send the approval line first. |
| `E-CLK-DELETE-REFUSED` | 4 | stop | C-0 probe, probe --cleanup | The scratch task was not deleted, for the condition shown; nothing was sent, so remove it by hand. |
```

### .dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-170234/source.md:1-38 (the whole spec body, as one hunk)

```markdown
Increment C-1d for the ClickUp skill (`src/superclaude/skills/sc-iteration-clickup-protocol`, called SKILL below). Fix the false sentences that the second independent verification of C-1c found. The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1d.md`; the evidence is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup-2.md` (its section 5). Worktree `/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1`, branch `clayphi/iteration-clickup-build-c1`, head `519bba5da`. Result file `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1d.md` (stub first). Clay's bar: a rule text that misstates what the code does is Blocking, so every finding below is fixed, and the text is made true to the code. The driver's behaviour is NOT changed, and neither is the planning skill.

## Facts checked against the current head (the plan must use these, not the verification's line numbers, where they differ)

- `SKILL/refs/return-contract.md` has 127 lines. The verification cited lines 151-156 and 170-183, which do not exist; the real places are: line 50 (first sentence of the section `## What this skill reads of a planning run`), line 52 (the paragraph on "not read"), lines 95-100 (block `handoff/features/*.md`), lines 114-127 (blocks `cards/*`, `plan/*`, `handoff/*`, which hold the whole-file marks). Line 34 and the section `## The contract file` say the skill writes `<planning run dir>/clickup/return-contract.yaml`; `scripts/lib/state.py:770-791` (`write_contract`) says it is the only write the skill makes in a planning run folder.
- `scripts/lib/inputs.py` `READ_CONTRACT` flags `handoff/features/*.md` `"the feature's text for the S3 worker": False`, meaning `inputs.py` does not look it up. The driver does use it: `scripts/iterclick.py` `_feature_files` (about lines 2328-2347) checks whether `<plan run>/handoff/features/<feature id>.md` exists, and the text step (about lines 2464-2472) puts each existing path into the S3 text worker's prompt as an input. Those files are also hashed (the text between `BUILT-START` and `BUILT-END`) through `handoff/*`.
- `scripts/lib/inputs.py:330` (`_files_under`) leaves out files whose name starts `.tmp-` from the plan hash, for `cards/*`, `plan/*` and `handoff/*` (and every other folder it lists).
- `scripts/lib/clickup_api.py`: a GET has two attempts, but only a 429 whose wait is within the maximum wait is retried (lines about 172 and 216-221); a timeout, a network error, an unreadable answer or a 5xx raises on the first failure (lines about 186-195 and 222-223). A write is never retried. So "after its retries" is false for every failed read but a second 429.
- Design page `docs/designs/sc-iteration-clickup.md` rows 865 and 866 (copy rows 867 and 868) say `E-CLK-RATE-LIMITED` and `E-CLK-READ` are "stop (in S9 a note only)" and that in S9 "the duplicate scan is marked incomplete instead". The driver, `data/error-codes.json`, `SKILL.md:111` and the tests of C-1c say both are stops at S9 as everywhere; only `E-CLK-PAGE-CAP` is a note at S9 (row 864, which is right; row 493 and row 819 are right for the page cap). Row 821 and rows 817 agree with the driver. The page also says "a read failed after its retries" at lines 499, 843 and 866.
- The page `docs/designs/sc-iteration-clickup.md` is the public version of the design; the tracked copy `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` and the untracked copy in the planning worktree `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` must stay byte-identical to each other (hash `c81721a4...`), but the page differs from them on purpose (names left out, lines 5 and 7). So the same text edits are made in the page and in the tracked copy, and the tracked copy is then copied over the planning worktree copy (the one allowed write outside this worktree).
- The word "router": `refs/intake.md:25` ("Build the folder by the router's rule"); page lines 103 and 176; page line 239 names the old word on purpose and is left alone. The tracked copy has the same words (page line numbers are shifted by 2 in the copy).
- The driver has no S5 to S8 verbs in this version (`SKILL.md` lines 29-30, 62, 77-80: "not built in this version"). So the told sentences of codes that only those steps (and the C-0 probe) raise cannot be compared with driver code; they are backed only by the design (page lines 751, 755, 800, 838 say each refusal comes before the step's first call). Codes the driver does raise: `E-CLK-RATE-LIMITED` (the stop carries `retry_after`, `iterclick.py` about lines 801-802), `E-CLK-READ`, `E-CLK-PAGE-CAP`, `E-CLK-DUPLICATE-FOUND`, `E-CLK-TEXT-CHECK`, `E-CLK-WORKER-STALLED`, `E-CLK-STATE-INVALID` and the S0 codes.

## Requirements

- R-1 (M-1). `refs/return-contract.md` line 50: the first sentence says the planning run folder is "read, never written". Say it is read, except for the one file this skill writes, `clickup/return-contract.yaml` (see `## The contract file`).
- R-2 (M-2). In `refs/return-contract.md` (line 52 and the block `handoff/features/*.md`, lines 95-100) say exactly what is true: `inputs.py` does not look the feature files up; the S3 text worker is given the path of each `handoff/features/<feature id>.md` that exists; the files are also hashed through `handoff/*`. The sentences "the code never reads them" and "Only the feature text that the S3 worker would use is unread" must go. Then make `check_read_section` in `tests/skills/iteration_clickup/test_inputs_contract.py` (and the tests next to it) unable to let such a sentence through again: tie the ref's "not read" claims to the driver's own use of planning-run files. Required: (a) a test that calls the driver's `_feature_files` on a temporary planning run holding `handoff/features/<id>.md` and asserts the path is found (so the day the driver stops using the file, or starts using another planning-run file, the test fails and sends the reader to the ref); (b) a scan of `scripts/**/*.py` other than `lib/inputs.py` for expressions that join a path to the planning run folder (for example `Path(plan_run) / "handoff"`), failing when a folder or file name is joined that is not listed in a small table in the test (`DRIVER_USES`, one entry for `handoff/features/*.md`, naming "S3 text worker"); (c) `check_read_section` also checks that the ref's block of every file in `DRIVER_USES` names the driver's use (the words "S3 text worker") and does not say "never read"; (d) failing cases for (c): the words are removed, the block says "never read". The scan in (b) must pass on the current driver and must have its own failing case (a synthetic source line that joins a new name).
- R-3 (M-3). Correct rows 865 and 866 of the page (rows 867 and 868 of the tracked copy, and the planning-worktree copy by copying the tracked copy over it): the kind column of both rows reads `stop`; the `E-CLK-READ` meaning says "a GET failed; only a 429 is retried (once), so any other failure stops at the first" and no longer says "after its retries" or that the duplicate scan is marked incomplete; the `E-CLK-RATE-LIMITED` row loses "(in S9 a note only)". Row 864 (page cap) stays. Also make the page's exit-code lines 499 and 843 true ("3 a read failed after its retries"): say a read did not finish (a 429 on a read is waited for and retried once; any other failure stops at once). Re-read rows 493, 817, 819, 821 and 864-866 afterwards: the page must no longer disagree with itself on S9. If the driver's behaviour contradicts a stated safety rule of the design (a rule that says a failed read at S9 must not stop), stop and write the question in the result file instead of editing the rows; the check is: does any design line say the receipt or `Status: complete` may be written after a failed read at S9? The expected answer is no.
- R-4 (M-4). Reword the told sentence of `E-CLK-READ` so it says only what happened: "A ClickUp read failed, so the run stopped there; run resume when ClickUp answers again." in `data/error-codes.json` (about line 166) and in the row of `refs/errors.md` (line 26), equal cell by cell (a test compares them). Then audit every told sentence of `data/error-codes.json` and `refs/errors.md`, every row of the Error handling table in `SKILL.md` and every matrix row of the design page for the same kind of claim (retries; "nothing was written", "nothing was sent", "nothing is sent twice"; "marked incomplete"; "the other changes went on"; "after the time shown"), against the driver code for the codes the driver raises. Record the audit in `.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md` (stub first): one row per code with a claim, the driver site or "not built in this version", the verdict and what changed. For a code that only S5 to S8 or the C-0 probe raises, the claim is backed by the design only: reword `E-CLK-APPROVAL-STALE` and `E-CLK-NOT-APPROVED` ("so nothing was written") to say "so this step wrote nothing" (a stop at S7 comes after S6 wrote, so the whole-run reading is false), and `E-CLK-DELETE-REFUSED` ("nothing was sent") to say that no delete was sent; leave the rest and record each as "design-backed, driver not built". Reword in the data and in `refs/errors.md` together; any SKILL.md row or design row that repeats a reworded sentence is made equal. Tests that pin an old sentence are updated, with a failing case that shows the new check catches the old sentence.
- R-5 (N-1). "router" in `refs/intake.md:25` and in the page at lines 103 and 176 (the tracked copy at 105 and 178) becomes "protocol file" ("by the protocol file's rule"; "The protocol file writes the `DECISION NEEDED:` instruction"). Page line 239 (copy 241) stays. In the DV-C2 line 103 the word sits inside a quotation of another document ("router, 18 refs, 9 scripts, 30 template files"): keep a quoted phrase as quoted, and change only the words that are this design's own.
- R-6 (N-4). `refs/return-contract.md` blocks `cards/*`, `plan/*`, `handoff/*` (and the sentence of the `config.lock.json` and `keys.tsv` blocks only where it is a whole-file claim): add the clause that files whose name starts `.tmp-` are left out of the plan hash (`inputs.py:330`). Add a check or a failing case so the clause cannot be dropped silently.
- R-7 (N-2, N-3, N-5). N-3 (the wording slips of the C-1c result file) is not fixed in that finished file; it is recorded in the new result file. N-2 (the section is 13 two-bullet blocks) is not restructured: the test parser needs the layout; record it as skipped with the reason. N-5 is done by R-2.
- R-8 (M-5 / F-6). The result file records that the plan review of C-1c fell back to one reviewer (merge method `single-reviewer-fallback`, `.dev/reflect/pre-incrementC1Cv2-20261215055234/adversarial/merged-verdict.yaml`). This increment's own plan review runs with full reviewers; if the debate orchestrator does not resume within 15 minutes, the result file says what happened and the single-reviewer route with a second independent reviewer on the repaired plan is used.
- R-9 (rules of the brief and the house). No size number is a limit anywhere (no new "at most N", no count of lines or files as a rule); do not touch the planning skill or its tests, the driver's behaviour, or finished plan packages; `uv run`; ruff pinned `0.15.20` (`uvx ruff@0.15.20 check` and `format --check` on every changed Python file); never stage `.claude/`; `make sync-dev` and `make verify-sync` (the `.claude/` mirror is made by sync-dev and not staged); stub-first for every file that is reported; plain English; no em dashes; a normal push of the branch, no pull request; no live ClickUp call and no GitHub write other than the push. `.dev/tasks` is staged (`git add .dev/tasks`).
- R-10 (result file). `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1d.md`: what changed per finding (M-1 to M-5, N-1 to N-5), test and lint output, the audit of R-4, deviations, what is not verified. Review cap: three attempts per task, then stop and write it down.

## Test runs

The ClickUp tests named in the C-1c plan (`tests/skills/iteration_clickup`, `tests/skills/test_iteration_clickup_protocol.py`, `tests/skills/test_iteration_clickup_return_contract.py`, `tests/commands/test_iteration_clickup_command.py`, `tests/skills/test_worker_contract.py`, `tests/skills/test_turn_end_marker.py`) with `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG uv run pytest ... -q`; the C-1c result (`result-build-c1c.md`) recorded 3497 passed, 2 skipped (the verifier got 3498 with `test_frontmatter_delimiters.py` added). A failure that also occurs on the base is judged against the recorded run `.dev/tasks/done/TASK-WF-incrementC1Cv2-20261215-055028/artifacts/t11-tests.log`, never by checking out, stashing or resetting.
```

### docs/designs/sc-iteration-clickup.md:862-866

```markdown
| `E-CLK-PREVIOUS-MISSING` | 2 | stop | S0 | the previous iteration named or found has no mapping and no receipt import |
| `E-CLK-IMPORT-UNMATCHED` | 4 | stop | S0, S2 | a receipt item of the run's iteration matches no desired item, so the push could create its twin |
| `E-CLK-PAGE-CAP` | 3 | stop (in S9 a note only) | S1, S2, S6, S9 | a listing reached `max_pages` before ClickUp's `last_page` flag or an empty page |
| `E-CLK-RATE-LIMITED` | 3 | stop (in S9 a note only) | S0, S1, S6 to S9 | HTTP 429 that the helper's rule does not absorb |
| `E-CLK-READ` | 3 | stop (in S9 a note only) | S0, S1, S6 to S9 | a GET failed after its retries; in S9 the duplicate scan is marked incomplete instead |
```

### src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:168-200

```python
        self._honor_pause()
        if write:
            self._pace()
        data = None if body is None else json.dumps(body).encode("utf-8")
        attempts = 1 if write else 2
        for attempt in range(attempts):
            req = urllib.request.Request(API + path, data=data, method=method)
            req.add_header("Authorization", token)
            req.add_header("Accept", "application/json")
            if data is not None:
                req.add_header("Content-Type", "application/json")
            try:
                with self._transport(req, timeout=TIMEOUT_SECONDS) as resp:
                    raw = resp.read()
                    headers = getattr(resp, "headers", None)
            except urllib.error.HTTPError as exc:
                self._on_http_error(method, exc, attempt, attempts)
                continue  # a GET 429 that waited: retry once
            except (
                urllib.error.URLError,
                TimeoutError,
                OSError,
                http.client.HTTPException,
                # http.client refuses a header value it cannot send (an inner newline in the
                # token) with a ValueError whose text holds that value: never let it out
                ValueError,
            ):
                raise ClickUpError("unknown" if write else "network") from None
            self._note_rate_limit(headers)
            if not raw:
                return {}
            try:
                return json.loads(raw.decode("utf-8"))
```

### src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:214-232

```python
        if code in (401, 403):
            raise ClickUpError("auth") from None
        if code == 429:
            delay, retry_at = self._delay(headers)
            if write or attempt + 1 >= attempts or delay > MAX_WAIT_SECONDS:
                raise ClickUpError("rate_limited", retry_at) from None
            self._sleep(delay)
            return
        if code >= 500:
            raise ClickUpError("unknown" if write else f"http_{code}") from None
        raise ClickUpError(f"http_{code}") from None

    # --- rate limit and pacing -------------------------------------------------

    def _delay(self, headers):
        """``(seconds to wait, epoch time to retry at)`` from the answer's headers: until
        the time ``X-RateLimit-Reset`` names plus one second, else ``Retry-After``, else 1."""
        now = self._now()
        try:
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| R-1 refs/return-contract.md line 50 "read, never written" | Task 1 | covered | plan Task 1 |
| R-2 feature files text + pin test | Tasks 1, 2 | covered | plan Tasks 1, 2 |
| R-3 design rows 865, 866, exit lines, copies | Tasks 7, 8 | covered | plan Tasks 7, 8 |
| R-4 told sentence of E-CLK-READ + audit of other sentences | Tasks 4, 5, 6 | covered | plan Tasks 4 to 6 |
| R-5 word "router" | Tasks 3, 7 | covered (page line 103 kept as quotation) | plan Tasks 3, 7 |
| R-6 `.tmp-` clause | Tasks 1, 2 | covered | plan Tasks 1, 2 |
| R-7 N-2, N-3, N-5 | Task 2 (N-5), Task 9 (N-2, N-3 recorded) | covered | plan Tasks 2, 9 |
| R-8 M-5 / F-6 record | Task 9 (not named by id) | unmapped by id, covered in substance [INFERRED] | plan Task 9, Constraints |
| R-9 house rules | Constraints (not named by id) | unmapped by id, covered in substance [INFERRED] | plan Constraints |
| R-10 result file | Task 9 | covered | plan Task 9 |

Inferred rows (Pass 2): INF-001 "The driver's behaviour is NOT changed" (none; plan Constraints), INF-002 "every finding below is fixed" (none; plan Goal), INF-003 result file path (Task 9), INF-004 base-failure rule (Task 9), INF-005 design copies byte-identical (Task 8).
