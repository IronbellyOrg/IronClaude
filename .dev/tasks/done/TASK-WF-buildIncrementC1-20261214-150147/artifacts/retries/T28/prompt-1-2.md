051c9c48b729504ca7188be5b6cd598dd13d570a
Review one task for spec compliance.

Task brief: 
Depends on: Task 25

Create `src/superclaude/commands/iteration-clickup.md` (at most 100 lines) and `tests/commands/test_iteration_clickup_command.py`, from DESIGN section 3 (the first table, the flags table, usage stops, who may run it) and section 17 (rules R1, R5, R7, R8, R14, R22). Use `src/superclaude/commands/iteration-plan.md` as the layout model. Parts in order: frontmatter (opens with `---`; `name: iteration-clickup`, `version: "1.0.0"`, `description`, `category: workflow`, `complexity: advanced`, `mcp-servers: []`, `personas: []`, `argument-hint: "--plan-run <dir> --iteration <id> | --resume <run id> | --status <run id>"`, `allowed-tools: Skill`); the title line `# /sc:iteration-clickup: Build and settle an iteration's ClickUp items`; two sentences saying what it does and that it is for a person or a coordinator on the person's recorded authorization and never a worker, plus one sentence that this version is read only; `## Triggers`; `## Usage` (the three start forms and the flags table exactly as DESIGN 3 lists them); `## Outputs`; `## Boundaries` with `**Will:**` and `**Will Not:**` bullets equal word for word to the skill's `## Will Do` and `## Will Not Do`; `## Activation` (exactly the DESIGN 3 text: `> Skill sc:iteration-clickup-protocol`, "Do NOT proceed with protocol execution using only this command file.", both copies of the skill named); `## STOP rules (checked after Activation)` (the worker stop `E-CLK-NOT-A-PERSON-SESSION` printing no block, the usage stops, `E-CLK-RUN-NOT-FOUND`); `## Related Commands` (`/sc:iteration-plan`, `/sc:issue`). The test is built from the I-1 command test (`tests/commands/test_iteration_plan_command.py`): section order, size, opening `---`, Activation names both copies, STOP rules after Activation, Boundaries equal the skill's bullets word for word, the flag table exactly, each usage stop (`--plan-run` without `--iteration`, `--refresh` or `--take-over` without `--resume`, two start forms, and each removed flag `--import-receipt`, `--default-repo`, `--due`, `--list`, `--caller`, `--output-dir`, `--unattended`), and the worker STOP rule names `E-CLK-NOT-A-PERSON-SESSION` and prints no block, each with a paired negative on a copy.

Acceptance criteria:
T28.AC1: The command has at most 100 lines, opens with `---`, and `tests/commands/test_frontmatter_delimiters.py` passes with it present.
T28.AC2: `E0 uv run pytest tests/commands/test_iteration_clickup_command.py tests/commands/test_frontmatter_delimiters.py tests/skills/test_turn_end_marker.py -q` passes.
T28.AC3: The command holds no em dash or en dash, no `src/superclaude` path and no person or id literal.
T28.AC4: `make lint-architecture` Check 2 no longer reports "no matching command" for `sc-iteration-clickup-protocol` after `make sync-dev` (checked in task 31).
Global constraints: 
- Scope. Only increment C-1 (design section 18, row C-1). Not built here: the C-0 write half (scratch task, `probe --cleanup`, probe journal and run folder, the `probe-delete` line, the `parse`, `record` and `current` parts of `lib/approvals.py`, `test_no_delete_no_time.py`, the write part of `test_live_smoke.py`), and C-2, C-3 and C-4 (`apply`, `ruling add`, `ruling approve`, any code that sends a ClickUp request other than a read, `recreate`, the push, rollover and hand-made writes, the nested call). The C-1 verbs are `intake`, `import`, `resume`, `read`, `derive`, `texts`, `preview`, `status`, `finish` (the C-0 verb `probe` stays and its tests must keep passing). Every C-1 verb passes no write allow-list entry to the ClickUp client; the fake transport must record no `POST`, `PUT` or `DELETE` in any test of a C-1 verb. Writing to the team's local state folder and to the run folder is not a ClickUp write and is in scope; so are the pieces of `writer.lock` and of the reconcile that S0 step 10 (import) and S2 (derive) need (the lock helper, and the reconcile's read side that adopts a task found by its recovery line); the send-side reconcile (`failed` with `not-sent` resend, `recreate`) and the push are C-2.
- Shorthand used by every task. SB is `src/superclaude/skills/sc-iteration-clickup-protocol`. TD is `tests/skills/iteration_clickup`. DESIGN is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (each task names the sections it needs). PLAN-DESIGN is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`. C0-RESULT is `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md`. PLANSKILL is `src/superclaude/skills/sc-iteration-plan-protocol` (built by I-1, merged into this branch). IRONFLOW is `/home/coder/workspaces/IronFlow` (the IronFlow checkout; the real Iteration 3 and 4 files are under `IRONFLOW/.dev/onboarding-doc-20260831/clickup/`). E0 is the command prefix `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`; every command, test run and script run of every task uses E0 and `uv run`.
- Hard limits for every task. No live ClickUp call and no live GitHub write. The variable `CLICKUP_API_TOKEN` is never printed, written to a file, put in a fixture, a log, a prompt or an argv; its name appears in no skill file but `SB/scripts/lib/clickup_api.py`. Never touch `~/.claude`, other worktrees or any real ClickUp list: a test that needs an installed agent or planning driver builds a temporary home folder and sets `HOME` to it, and lookups take an explicit `home` and `project_root` argument so tests never read the real ones. Fixtures hold made-up ids, names and urls only (the C-0 helper `TD/idrules.py` is the rule; read it before writing fixtures). The real Iteration 3 and 4 files in IRONFLOW may be read, read only, to copy a layout or a fixed wording; no real id, name, login or url is copied into the repository.
- Decisions the request already made (stated here so no task treats them as open, and so the result file can repeat them). First, the request orders C-1 built now, says the planning skill's I-1 is merged into this branch and says C-1 calls its `worker` verb. The built `worker` verb (`PLANSKILL/scripts/iterplan.py`, `_worker`, lines 834 to 896) takes `--wave` (an integer, required), works only inside a planning run and has no step name, caller run folder, end mode for a caller or cleanup form, which design section 15 (its "change request") says C-1 needs and design section 18 lists as a condition for starting C-1. The planning-side change is not C-1's to make and is not made here. C-1 builds `lib/texts.py` `worker_step` to the design's contract, with the argument names below, and tests it against a fake planning driver that records its argv; whether the real driver accepts those arguments is UNVERIFIED and the result file says so as its first open question. The arguments (constants in one place, documented as the request to the planning side): `worker --step S3 --id <worker id> --prompt <file> --stub <file> --input <file> (repeatable) --root <dir> --caller-run <run dir> --caller-base <skill base> --caller-config <team file copy>`, the end mode `worker --step S3 --end-check --caller-run <run dir>` and the cleanup form `worker --cleanup --caller-run <run dir>`. Second, the live read probe (C-0 read half) was never run, so rows `get_list` and `get_task` of `SB/data/api-surface.json` stay UNVERIFIED and C-1 does not mark them verified; the request orders a fixtures-only C-1 ("C-1 runs on fixtures"), so task 24 keeps the raw guard of `test_api_facts.py` failing for any built verb and adds only an exact, shrinking table of the five pending read pairs, each printed by the preview as a finding.
- Where the design and the built code disagree, the built code and the facts here win, and the task records one line per deviation in `./artifacts/deviations.md` (package-relative file; append, never rewrite) with its reason, for the build's result file.
- Section 16 mixes cases that need a ClickUp write with cases that do not. C-1 builds the read-only cases of each test file and names the rest as not built: `test_reconcile_resume.py` (crash points of a push) and `test_inv001_fresh_state_root.py` (the refusal at S6) are C-2; the intent-before-send case of `test_mapping_journal.py`, the recording cases of `test_approvals.py` (`parse`, `record`, `current`, channels, the `probe-delete` line), the write cases of `test_drift.py` and the apply cases of `test_handmade.py` are C-2 or C-3. A C-1 `derive` that meets an unmapped match or an ambiguous recovery line reports it as a finding in part 4 of the preview and prints no push line, as design sections 7 and 12 say.
- Fixture folders. The folder `TD/fixtures/recorded/` and its `index.json` belong to the C-0 test `scan_fixtures` (`test_api_facts.py` lines 191 to 227: every file there must be listed once in `index.json` and pass the strict id rule); no C-1 task adds a file there. C-1 fixtures go in `TD/fixtures/planning/`, `TD/fixtures/receipts/`, `TD/fixtures/handoff/`, `TD/fixtures/preview/`, `TD/fixtures/golden/`, `TD/fixtures/result/` and `TD/fixtures/config/`. The strict id rule of `TD/idrules.py` refuses any token of four or more digits that is not a made-up form; keep provenance and prose text in fixtures free of such tokens (no calendar years), and where a fixture must hold a date or a millisecond value, scan that file in the non-strict mode as `scan_fixtures` does for `index.json` and say so in `./artifacts/deviations.md`.
- The read contract `iteration-plan-read/1` (design section 12.6) is not built on the planning side either: I-1 writes no `handoff/features/*.md` and no `schema` key in `plan/map.json`. `lib/inputs.py` reads the shapes the I-1 run really has (read the writers first: `PLANSKILL/scripts/lib/state.py`, `intake.py`, `workmap.py`, `data/tsv-schemas.json`), states the rest as the contract's keys, and the fixture planning runs follow the contract. Each key the real I-1 run lacks is named in `./artifacts/deviations.md` and as UNVERIFIED in the result.
- Notes carried from the review of the design (`.dev/brainstorms/20261210-iteration-clickup-skill/review/review-r1-4.md`, via C0-RESULT): the owner's "only the writer can open" statement is made once and not re-checked at cleanup; the approved sentence says "only you" where the yes says "only the writer"; "hold the sentence" does not say whether the match is an exact substring or which refusal wins. All three concern the C-0 write half, not C-1; no C-1 task acts on them, and the result file repeats them.
- Repository rules. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (byte copy only) and `.gitignore`; run `make sync-dev` after skill edits and never stage anything under `.claude/`. Skill text holds no `src/superclaude` path, no `orca ` command, no em dash or en dash, and avoids the words `gh api` and `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py` reads them; build the argv from separate words, as C-0 did). Data files that need a dash character hold it as a JSON escape. Caps: `SKILL.md` at most 127 lines, each ref at most 60, the command at most 100. Scripts import only the standard library and their own `lib/`, and every `lib` import sits at the top of its module (task 1 explains why). Lint with the CI version: `uv run --no-project --with ruff==0.15.20 ruff check <paths>` and `ruff format --check <paths>`.
- Every task's tests run without network: the folder guard `TD/conftest.py` already clears the three variables and refuses real sockets; new test modules keep that guard. Acceptance commands never use `-x`: C0-RESULT records three environment failures that exist on the base commit (`tests/cli/eval/test_claude_process_adapter.py` two ruff-module tests and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`); a task names any failure it meets that also fails on the base commit and does not fix it.
Start sha: 051c9c48b729504ca7188be5b6cd598dd13d570a
Diff against the start snapshot: # diff against the start snapshot 051c9c48b729504ca7188be5b6cd598dd13d570a (tracked changes)

# untracked, non-ignored files created since the start (full contents)
## FILE src/superclaude/commands/iteration-clickup.md
```
---
name: iteration-clickup
version: "1.0.0"
description: "Turn one approved iteration plan into ClickUp items and settle the previous iteration's items, under the owner's exact approval lines; this version is read only and ends at the preview"
category: workflow
complexity: advanced
mcp-servers: []
personas: []
argument-hint: "--plan-run <dir> --iteration <id> | --resume <run id> | --status <run id>"
allowed-tools: Skill
---

# /sc:iteration-clickup: Build and settle an iteration's ClickUp items

`/sc:iteration-clickup` reads one approved iteration plan, the previous iteration's records and live ClickUp and GitHub, and writes a plain-English preview of the items to create and the old items to settle. It is for a person, or for a coordinator session on the person's recorded authorization. It is never a worker.

This version is read only: it builds steps S0 to S4, S9 and `--status`, and it sends no write to ClickUp. Steps S5 to S8 are not built.

## Triggers

Explicit only: a person types `/sc:iteration-clickup`, a coordinator session starts it on the person's recorded authorization, or the planning skill's wave 13 calls it through the Skill tool. A wake file, an assignment or a message from another session is not a trigger.

## Usage

```text
/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id> [--previous <absolute previous handoff dir>|--previous none] [--config <path>]
/sc:iteration-clickup --resume <run id> [--config <path>] [--refresh] [--take-over]
/sc:iteration-clickup --status <run id> [--config <path>]
```

Exactly one start form per call:

| Form | What it does |
|---|---|
| `--plan-run <absolute planning run dir> --iteration <iteration id> [--previous <absolute previous handoff dir> \| --previous none] [--config <path>]` | Starts a new run from a planning run that passes the intake test. Reads live state, writes the preview and the contract `<planning run dir>/clickup/return-contract.yaml`, and ends at the preview. Never writes to ClickUp and never resumes an earlier run. The planning skill's wave 13 uses it with `--plan-run` and `--iteration` only. The one ruling it accepts is `iteration-key <iteration id> <key>`, in the person's own words |
| `--resume <run id> [--config <path>] [--refresh] [--take-over]` | Continues a run at its first unfinished or stale step. Writes nothing to ClickUp in this version: an approval line, or any ruling but the iteration key, is answered with "not built in this version". `--refresh` takes fresh live snapshots and builds a new preview. `--take-over` takes the run's locks from a session that ended without releasing them, and needs the person's quoted words |
| `--status <run id> [--config <path>]` | Read only toward ClickUp and GitHub: rereads live state, writes `status/<stamp>.md`, prints the result block |

`--config` names the team file; on `--resume` and `--status` it must name the file the run started with when that was not the default. `--previous` names the previous iteration's published handoff folder, or `none`; without it the team's index finds it. Receipts made by hand are imported through the team file's `receipt_imports`, not by a flag.

## Outputs

One run folder under the team's `state_root`; on a `--plan-run` start, also one return contract file in the planning run folder. Every run file starts as a stub with all its headers. One result block is printed last, also after a stop, except after a usage stop and `E-CLK-NOT-A-PERSON-SESSION`.

## Boundaries

**Will:**
- Read one approved planning run, the previous iteration's records and live ClickUp and GitHub, and write a plain-English preview of every item to create, every old item to close, comment on or reassign, and every hand-made task it can see.
- Write to ClickUp only under `--resume`, only what the approver's exact line for that part approved, and read every write back.
- Record each write in the iteration's journal under the team's shared `state_root` before sending it, so a half-finished push resumes without creating anything twice.
- Refuse every create while a task in ClickUp looks like one of its items but no mapping or imported receipt holds it.
- Close an old item only by a verified comment that states each story's outcome, then the closed status.
- Write one return contract in the planning run folder on every `--plan-run` start, and print one result block at the end of every run.

**Will Not:**
- Delete anything in ClickUp, except the one scratch task of the build's first probe after the owner's own `probe-delete` line, or touch logged time.
- Write to ClickUp during a `--plan-run` start, or before the matching approval line is recorded.
- Change a hand-made task without a named approval, or remove an assignee another tool added.
- Create a ClickUp list, status, tag, custom field or option, or move or re-parent an item.
- Write to GitHub, commit, push, open a pull request or call Orca.
- Print, log, store or put the ClickUp token in a prompt.
- Write inside the planning run folder except its one return contract, or inside any checkout.
- Resend a create whose outcome is unknown, except after the approver's `recreate` ruling.
- Run as a worker.

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:iteration-clickup-protocol

Do NOT proceed with protocol execution using only this command file.
The full behavioral specification is in `~/.claude/skills/sc-iteration-clickup-protocol/SKILL.md` (the project `.claude/skills/sc-iteration-clickup-protocol/SKILL.md` copy in a dev checkout). Pass the arguments unchanged.

## STOP rules (checked after Activation)

The skill is loaded first, so no output comes before it. Then:

- Started as a worker: stop with `E-CLK-NOT-A-PERSON-SESSION`, print no block.
- Any flag not in the table (including `--unattended`, `--import-receipt`, `--default-repo`, `--due`, `--list`, `--caller` and `--output-dir`), no start form or two of them, `--plan-run` without `--iteration`, `--iteration` or `--previous` without `--plan-run`, `--refresh` or `--take-over` without `--resume`, or a relative `--plan-run` or `--previous` path: print the usage block and stop, with no write and no block.
- A run id with no run folder under the team's `state_root`: stop with `E-CLK-RUN-NOT-FOUND`.

## Related Commands

| Command | Difference |
|---|---|
| `/sc:iteration-plan` | Makes the plan this command reads, and calls it at wave 13; this command plans nothing |
| `/sc:issue` | Its `--claim` adds an assignee in ClickUp, which this command treats as drift |
```
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/apply.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/approve.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/derive.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/files.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/handmade.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/import.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/intake.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/preview.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/read.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/rollover.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/texts.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/approvals.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/gh_read.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/journal.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/preview.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/close-comment.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/handmade.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-parent.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-subtask.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/parent-close-comment.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/preview.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/probe-results.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/receipt.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/result.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/rollover.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/status.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/prompts/prompt-clickup-text.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/record.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/texts.md
## FILE tests/commands/test_iteration_clickup_command.py
```
"""Static tests for the /sc:iteration-clickup command file (design section 3, rules R1, R5, R7, R8, R14, R22).

Enforcement type: STATIC (command file text). The Activation section lives in the command file, not in the skill's SKILL.md,
so these tests read the command. Each check is a function of the command and skill text, so a negative test breaks one
thing in a copy of the text and asserts that the same check raises.
"""

import re
from pathlib import Path

import pytest

from tests.skills.test_iteration_plan_protocol import DENY_BRANCHES, DENY_NAMES

ROOT = Path(__file__).resolve().parents[2]
COMMAND = ROOT / "src/superclaude/commands/iteration-clickup.md"
SKILL = ROOT / "src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md"

SKILL_NAME = "sc-iteration-clickup-protocol"
STOP_HEADING = "STOP rules (checked after Activation)"
SECTIONS = [
    "Triggers",
    "Usage",
    "Outputs",
    "Boundaries",
    "Activation",
    STOP_HEADING,
    "Related Commands",
]
TITLE = "# /sc:iteration-clickup: Build and settle an iteration's ClickUp items"
USAGE_FLAGS = {
    "--plan-run",
    "--iteration",
    "--previous",
    "--config",
    "--resume",
    "--refresh",
    "--take-over",
    "--status",
}
# The first column of the flags table, exactly as design section 3 lists the forms.
TABLE_FORMS = [
    "`--plan-run <absolute planning run dir> --iteration <iteration id> [--previous <absolute previous handoff dir> \\| --previous none] [--config <path>]`",
    "`--resume <run id> [--config <path>] [--refresh] [--take-over]`",
    "`--status <run id> [--config <path>]`",
]
REMOVED_FLAGS = [
    "--import-receipt",
    "--default-repo",
    "--due",
    "--list",
    "--caller",
    "--output-dir",
    "--unattended",
]
# Each usage stop as the STOP rules word it.
USAGE_STOPS = [
    "Any flag not in the table",
    "no start form or two of them",
    "`--plan-run` without `--iteration`",
    "`--iteration` or `--previous` without `--plan-run`",
    "`--refresh` or `--take-over` without `--resume`",
    "a relative `--plan-run` or `--previous` path",
    "print the usage block and stop, with no write and no block",
]
FRONTMATTER = {
    "name": "iteration-clickup",
    "version": '"1.0.0"',
    "category": "workflow",
    "complexity": "advanced",
    "mcp-servers": "[]",
    "personas": "[]",
    "argument-hint": '"--plan-run <dir> --iteration <id> | --resume <run id> | --status <run id>"',
    "allowed-tools": "Skill",
}
WORKER_RULE = "- Started as a worker:"
WIDE_DASH_RE = re.compile("[" + chr(0x2013) + chr(0x2014) + "]")
MAX_LINES = 100


def _command() -> str:
    return COMMAND.read_text(encoding="utf-8")


def _skill() -> str:
    return SKILL.read_text(encoding="utf-8")


def _frontmatter(text: str) -> dict:
    head = text.split("\n---\n", 1)[0]
    assert head.startswith("---\n")
    fields = {}
    for line in head[4:].splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def _bullets(text: str, start: str, end: str) -> list[str]:
    block = text.split(start, 1)[1].split(end, 1)[0]
    return [ln[2:].strip() for ln in block.splitlines() if ln.startswith("- ")]


def _section(text: str, heading: str) -> str:
    head = text.index(f"\n## {heading}\n") + 1
    tail = text.find("\n## ", head)
    return text[head : tail if tail != -1 else len(text)]


def _break_stop_rules(text: str, old: str, new: str) -> str:
    """Replace `old` inside the STOP rules section only (some words also occur in Outputs)."""
    rules = _section(text, STOP_HEADING)
    assert old in rules, f"the STOP rules do not hold {old!r}"
    return text.replace(rules, rules.replace(old, new, 1), 1)


def _table_forms(text: str) -> list[str]:
    forms = []
    for row in _section(text, "Usage").splitlines():
        if not row.startswith("| `"):
            continue
        forms.append(re.split(r"(?<!\\)\|", row)[1].strip())
    return forms


# -- the checks --------------------------------------------------------------------


def check_frontmatter(text: str) -> None:
    assert text.startswith("---\n"), "the file must open with ---"
    fields = _frontmatter(text)
    for key, value in FRONTMATTER.items():
        assert fields.get(key) == value, f"frontmatter {key} is {fields.get(key)!r}"
    assert fields["description"], "frontmatter lacks a description"


def check_title(text: str) -> None:
    assert TITLE in text.splitlines(), "the title line"


def check_section_order(text: str) -> None:
    headings = re.findall(r"^## (.+)$", text, re.M)
    assert headings == SECTIONS, f"sections are {headings}"


def check_activation(text: str) -> None:
    assert "\n## Activation\n" in text, "the command has no Activation section"
    activation = _section(text, "Activation")
    assert "> Skill sc:iteration-clickup-protocol" in activation
    assert (
        "Do NOT proceed with protocol execution using only this command file."
        in activation
    )
    assert f"~/.claude/skills/{SKILL_NAME}/SKILL.md" in activation, "the installed path"
    assert f".claude/skills/{SKILL_NAME}/SKILL.md" in activation.replace(
        f"~/.claude/skills/{SKILL_NAME}/SKILL.md", ""
    ), "the project path"
    assert "Pass the arguments unchanged." in activation


def check_usage(text: str) -> None:
    usage = _section(text, "Usage")
    block = usage.split("```text", 1)[1].split("```", 1)[0]
    lines = [ln for ln in block.splitlines() if ln.strip()]
    assert len(lines) == 3, "the usage block has the three start forms"
    assert all(ln.startswith("/sc:iteration-clickup --") for ln in lines), (
        "usage lines start with the command"
    )
    assert set(re.findall(r"--[a-z][a-z-]*", block)) == USAGE_FLAGS, (
        "the usage block names the eight flags and no other"
    )
    assert set(re.findall(r"--[a-z][a-z-]*", usage)) == USAGE_FLAGS, (
        "the Usage section names the eight flags and no other"
    )
    assert _table_forms(text) == TABLE_FORMS, "the flags table forms"


def check_removed_flag(text: str, flag: str) -> None:
    rules = _section(text, STOP_HEADING)
    assert f"`{flag}`" in rules, f"STOP rules do not name {flag}"
    assert flag not in _section(text, "Usage"), f"the Usage section names {flag}"
    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)


def check_stop_rules_after_activation(text: str) -> None:
    assert text.index("## Activation") < text.index("## STOP rules"), (
        "the usage stop comes after Activation"
    )
    rules = _section(text, STOP_HEADING)
    for needle in (*USAGE_STOPS, "E-CLK-RUN-NOT-FOUND", "E-CLK-NOT-A-PERSON-SESSION"):
        assert needle in rules, f"STOP rules lack: {needle}"


def check_worker_stop(text: str) -> None:
    rules = _section(text, STOP_HEADING)
    line = next((ln for ln in rules.splitlines() if ln.startswith(WORKER_RULE)), "")
    assert line, "no worker stop rule"
    assert "`E-CLK-NOT-A-PERSON-SESSION`" in line, "the worker stop code"
    assert line.endswith("print no block."), "the worker stop prints no block"
    outputs = _section(text, "Outputs")
    assert "except after a usage stop and `E-CLK-NOT-A-PERSON-SESSION`" in outputs


def check_boundaries(command: str, skill: str) -> None:
    will = _bullets(command, "**Will:**", "**Will Not:**")
    will_not = _bullets(command, "**Will Not:**", "## Activation")
    skill_will = _bullets(skill, "## Will Do", "## Will Not Do")
    skill_will_not = _bullets(skill, "## Will Not Do", "\n## ")
    assert will and will_not
    assert will == skill_will, "Will bullets differ from the skill's Will Do"
    assert will_not == skill_will_not, (
        "Will Not bullets differ from the skill's Will Not Do"
    )


def check_read_only_and_triggers(text: str) -> None:
    assert "This version is read only" in text, "the read only sentence"
    triggers = _section(text, "Triggers")
    assert "Explicit only" in triggers
    assert "on the person's recorded authorization" in triggers


def check_text_rules(text: str) -> None:
    assert len(text.splitlines()) <= MAX_LINES, "more than 100 lines"
    assert "src/superclaude" not in text
    assert not WIDE_DASH_RE.search(text), "an em dash or an en dash"
    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
    assert "never a worker" in text
    names = re.compile(r"\b(?:%s)\b" % "|".join(re.escape(n) for n in DENY_NAMES), re.I)
    assert not names.search(text), "a name of the deny list"
    assert not re.search(
        r"`(?:%s)`|\borigin/\w+|--repo[ =]+[\w.-]+/[\w.-]+" % "|".join(DENY_BRANCHES),
        text,
    ), "a branch or repository literal"
    assert not re.search(r"(?<![\w.-])\d{5}(?![\w.-])", text), "a run of five digits"


# -- positive tests -----------------------------------------------------------------


def test_frontmatter_fields():
    check_frontmatter(_command())


def test_the_title_line():
    check_title(_command())


def test_the_sections_are_in_the_order_of_the_coordinator_command():
    check_section_order(_command())


def test_activation_names_the_skill_and_both_paths():
    check_activation(_command())


def test_usage_names_the_eight_flags_and_the_table_forms():
    check_usage(_command())


@pytest.mark.parametrize("flag", REMOVED_FLAGS)
def test_each_removed_flag_is_a_usage_stop_and_not_in_usage(flag):
    check_removed_flag(_command(), flag)


def test_the_usage_stops_come_after_activation_and_name_every_case():
    check_stop_rules_after_activation(_command())


def test_the_worker_stop_names_its_code_and_prints_no_block():
    check_worker_stop(_command())


def test_boundaries_match_the_skill_will_do_and_will_not_do():
    check_boundaries(_command(), _skill())


def test_read_only_sentence_and_triggers():
    check_read_only_and_triggers(_command())


def test_size_dashes_worker_rule_and_no_literal():
    check_text_rules(_command())


# -- negative tests: break one thing and the check raises -----------------------------


def test_removing_the_activation_section_fails():
    text = _command()
    broken = (
        text.split("## Activation", 1)[0]
        + "## STOP rules"
        + text.split("## STOP rules", 1)[1]
    )
    with pytest.raises(AssertionError):
        check_activation(broken)


def test_a_missing_project_path_fails_the_activation_check():
    broken = _command().replace(
        f" (the project `.claude/skills/{SKILL_NAME}/SKILL.md` copy in a dev checkout)",
        "",
    )
    with pytest.raises(AssertionError, match="project path"):
        check_activation(broken)


def test_a_missing_installed_path_fails_the_activation_check():
    broken = _command().replace(
        f"`~/.claude/skills/{SKILL_NAME}/SKILL.md`", "`SKILL.md`"
    )
    with pytest.raises(AssertionError):
        check_activation(broken)


@pytest.mark.parametrize(
    "old",
    [
        "> Skill sc:iteration-clickup-protocol",
        "Do NOT proceed with protocol execution using only this command file.",
        "Pass the arguments unchanged.",
    ],
)
def test_dropping_an_activation_line_fails(old):
    with pytest.raises(AssertionError):
        check_activation(_command().replace(old, "x", 1))


def test_swapped_sections_fail_the_order_check():
    broken = _command().replace("## Outputs", "## Outputsx", 1)
    with pytest.raises(AssertionError, match="sections are"):
        check_section_order(broken)


def test_a_changed_title_fails():
    with pytest.raises(AssertionError, match="title"):
        check_title(_command().replace("# /sc:iteration-clickup:", "# /sc:other:", 1))


def test_changing_one_boundary_bullet_fails():
    command = _command()
    will = _bullets(command, "**Will:**", "**Will Not:**")
    with pytest.raises(AssertionError, match="Will bullets"):
        check_boundaries(command.replace(will[0], will[0] + " now", 1), _skill())
    will_not = _bullets(command, "**Will Not:**", "## Activation")
    with pytest.raises(AssertionError, match="Will Not bullets"):
        check_boundaries(
            command.replace(will_not[-1], will_not[-1] + " now", 1), _skill()
        )


def test_dropping_a_boundary_bullet_fails():
    command = _command()
    will = _bullets(command, "**Will:**", "**Will Not:**")
    with pytest.raises(AssertionError, match="Will bullets"):
        check_boundaries(command.replace(f"- {will[1]}\n", "", 1), _skill())


@pytest.mark.parametrize("key", sorted(FRONTMATTER))
def test_a_changed_frontmatter_field_fails(key):
    text = _command()
    line = next(ln for ln in text.splitlines() if ln.startswith(f"{key}:"))
    with pytest.raises(AssertionError, match=re.escape(key)):
        check_frontmatter(text.replace(line, f"{key}: changed", 1))


def test_a_frontmatter_that_does_not_open_with_dashes_fails():
    with pytest.raises(AssertionError, match="open with"):
        check_frontmatter(_command().replace("---\n", "--\n", 1))


@pytest.mark.parametrize("flag", REMOVED_FLAGS + ["--wave 3", "--step 4"])
def test_an_extra_flag_in_the_usage_block_fails(flag):
    with pytest.raises(AssertionError):
        check_usage(
            _command().replace(
                "--status <run id> [--config <path>]\n```",
                f"--status <run id> [--config <path>] {flag}\n```",
                1,
            )
        )


def test_a_dropped_flag_fails_the_usage_check():
    text = _command()
    usage = _section(text, "Usage")
    with pytest.raises(AssertionError, match="eight flags"):
        check_usage(text.replace(usage, usage.replace("--take-over", ""), 1))


def test_a_changed_table_form_fails_the_usage_check():
    text = _command()
    with pytest.raises(AssertionError, match="flags table"):
        check_usage(
            text.replace(
                "| `--status <run id> [--config <path>]` |",
                "| `--status <run id>` |",
                1,
            )
        )
    with pytest.raises(AssertionError, match="flags table"):
        check_usage(text.replace(" \\| --previous none]", "]", 1))


def test_a_dropped_table_row_fails_the_usage_check():
    text = _command()
    row = next(ln for ln in text.splitlines() if ln.startswith("| `--resume"))
    with pytest.raises(AssertionError, match="flags table"):
        check_usage(text.replace(row + "\n", "", 1))


def test_a_fourth_start_form_fails_the_usage_check():
    with pytest.raises(AssertionError, match="three start forms"):
        check_usage(
            _command().replace(
                "--status <run id> [--config <path>]\n```",
                "--status <run id> [--config <path>]\n/sc:iteration-clickup --resume <run id>\n```",
                1,
            )
        )


@pytest.mark.parametrize("flag", REMOVED_FLAGS)
def test_a_removed_flag_missing_from_the_stop_rules_fails(flag):
    with pytest.raises(AssertionError, match="STOP rules do not name"):
        check_removed_flag(_break_stop_rules(_command(), f"`{flag}`", "`x`"), flag)


@pytest.mark.parametrize("flag", REMOVED_FLAGS)
def test_a_removed_flag_added_to_the_usage_section_fails(flag):
    text = _command().replace(
        "Exactly one start form per call:",
        f"Exactly one start form per call, or {flag}:",
        1,
    )
    with pytest.raises(AssertionError, match="the Usage section names"):
        check_removed_flag(text, flag)


@pytest.mark.parametrize("case", USAGE_STOPS + ["E-CLK-RUN-NOT-FOUND"])
def test_dropping_a_usage_stop_fails(case):
    with pytest.raises(AssertionError, match="STOP rules lack"):
        check_stop_rules_after_activation(_break_stop_rules(_command(), case, "x"))


def test_stop_rules_before_activation_fail():
    text = _command()
    head, tail = text.split("## Activation", 1)
    stop = tail.split("## STOP rules", 1)[1].split("## Related Commands", 1)[0]
    activation = tail.split("## STOP rules", 1)[0]
    broken = (
        head
        + "## STOP rules"
        + stop
        + "## Activation"
        + activation
        + "## Related Commands"
        + tail.split("## Related Commands", 1)[1]
    )
    with pytest.raises(AssertionError, match="after Activation"):
        check_stop_rules_after_activation(broken)


def test_a_worker_stop_without_its_code_fails():
    broken = _break_stop_rules(_command(), "`E-CLK-NOT-A-PERSON-SESSION`", "`E-CLK-X`")
    with pytest.raises(AssertionError, match="worker stop code"):
        check_worker_stop(broken)


def test_a_worker_stop_that_prints_a_block_fails():
    broken = _break_stop_rules(_command(), "print no block.", "print the block.")
    with pytest.raises(AssertionError, match="prints no block"):
        check_worker_stop(broken)


def test_a_missing_worker_stop_rule_fails():
    broken = _break_stop_rules(_command(), WORKER_RULE, "- Started by anyone:")
    with pytest.raises(AssertionError, match="no worker stop rule"):
        check_worker_stop(broken)


def test_an_outputs_section_that_lets_the_worker_stop_print_a_block_fails():
    broken = _command().replace(
        "except after a usage stop and `E-CLK-NOT-A-PERSON-SESSION`", "always", 1
    )
    with pytest.raises(AssertionError):
        check_worker_stop(broken)


@pytest.mark.parametrize(
    "extra",
    [
        "\n## Unattended mode\n",
        "\nsrc/superclaude/skills/x\n",
        "\nAsk Clay first.\n",
        "\nUse `integration` as the base.\n",
        "\nrun with --repo some-org/some-repo\n",
        "\nthe list 90123 is used\n",
        "\nfirst, then " + chr(0x2014) + " next\n",
        "\n1" + chr(0x2013) + "2\n",
        "\n" + "x\n" * 100,
    ],
)
def test_an_unattended_section_a_source_path_a_literal_a_dash_or_a_long_file_fails(
    extra,
):
    with pytest.raises(AssertionError):
        check_text_rules(_command() + extra)


def test_a_missing_never_a_worker_line_fails():
    with pytest.raises(AssertionError):
        check_text_rules(
            _command().replace("never a worker", "free to run as anything")
        )


def test_a_missing_read_only_sentence_fails():
    with pytest.raises(AssertionError, match="read only sentence"):
        check_read_only_and_triggers(
            _command().replace("This version is read only", "This version", 1)
        )


def test_triggers_that_drop_the_recorded_authorization_fail():
    text = _command()
    triggers = _section(text, "Triggers")
    broken = text.replace(
        triggers,
        triggers.replace("on the person's recorded authorization", "freely"),
        1,
    )
    with pytest.raises(AssertionError):
        check_read_only_and_triggers(broken)
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/finish_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/config/team-full.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-feature.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-closed-issue.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-many-issues.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-one-issue.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/301.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/302.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/303.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/304.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/305.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/306.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/307.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/308.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/309.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/310.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/311.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/321.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/322.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/611.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/701.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/702.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/docs-26.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/ops-3.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/ops-5.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/tools-552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/1.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/129.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/17.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/35.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/docs-26.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/tools-552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/preview/iteration4-items-golden.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/receipts/iteration3-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/receipts/iteration4-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/awaiting_approval.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/complete.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/partial.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/skipped.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/stopped.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/journal_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun_replay.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/preview_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/replay_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/runs.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_approvals.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_derive.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_drift.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_driver.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_finish.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_gh_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_handmade.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_receipt.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_verb.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_inputs_contract.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_intake.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_item_templates.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_mapping_journal.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_no_write_calls.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_preview.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_preview_iteration4.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_real_planning_run.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_reconcile_read_side.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_resume_status.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_rollover_rules.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_rollover_worked_example.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_state_root.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts_verbs.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_token_never_leaks.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/verbs.py
## CHANGED-SINCE-START tests/skills/test_iteration_clickup_return_contract.py

Codegraph context: index_state=fresh checked_at=2026-12-14T15:08:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: none found (the task adds new files or changes nothing that other files call).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-buildIncrementC1-20261214-150147/artifacts/deviations.md b/.dev/tasks/to-do/TASK-WF-buildIncrementC1-20261214-150147/artifacts/deviations.md
index 6ba87797e..4c09a87ee 100644
--- a/.dev/tasks/to-do/TASK-WF-buildIncrementC1-20261214-150147/artifacts/deviations.md
+++ b/.dev/tasks/to-do/TASK-WF-buildIncrementC1-20261214-150147/artifacts/deviations.md
@@ -230,3 +230,11 @@ after: tests/skills/iteration_clickup/test_request_parity.py:158: (one hit, the
 - T26 attempt 5: a freshness hook kept refusing Write on ten refs because old Read records of those paths survived the revert (the files no longer existed, so a fresh Read failed). I created the ten files empty with `touch` so the hook's own rule (Read, then Write) could be followed; the hook was not changed or bypassed.
 - T26 finished compliant at attempt 5 after one repair (repair-5-1.md). Task 26 used the whole retry ladder: sentences in the refs that restate what a verb computes were false in one edge case each time (attempt 3: five, attempt 4: five, attempt 5: one). Follow-ups (not edited here, recorded in notes.md line F7.2): SKILL.md lines 31, 33, 41, 57 and data/error-codes.json:123-125 say the iteration-key wait is answered by sending the ruling and starting again; that holds for the step 5 wait only, and the step 10 wait raised by import_receipts (iterclick.py:1167) passes no ruling, so a retry raises it again. This is a driver gap.
 - Task 27: DESIGN section 16 requires all fourteen templates to be present at C-1, so `templates/build/probe-results.md` exists now although it is only a scaffold for the C-0 write half, which is not built in this version; `refs/files.md` marks its row that way, and no verb fills it.
+- Task 28: the `--plan-run` row of the flags table (command line 35) is condensed from DESIGN section 3: it drops the "(section 6)" and "section 10" pointers (an installed command cannot point into the design, so "by a channel of section 10" became "in the person's own words"), the clause "even one that holds valid approvals" (approvals are not built in this version, so no run holds one), and the sentence that S0 records the iteration-key ruling in `iterations.jsonl` under `writer.lock` with the quoted words (a protocol detail that belongs to the skill, which the command must not repeat).
+- Task 28: the `--resume` row (command line 36) departs from DESIGN section 3 because C-1 is read only: it says it writes nothing to ClickUp in this version and that an approval line, or any ruling but the iteration key, is answered with "not built in this version", where DESIGN says an approval line is recorded first (S5) and that this is the only form that writes to ClickUp. `--refresh` is shortened (no "new codes for each bound file that differs, section 10.4" and no byte-identical rule, both belong to approvals, which are not built), and `--take-over` says "the run's locks" and "needs the person's quoted words" instead of naming `run.lock`, `writer.lock` and `record.md` (protocol detail kept in the skill). The `--status` row is word for word DESIGN.
+- Task 28: the command file has a code block of the three usage forms that DESIGN section 3 does not have (the iteration-plan command has one, and the Task 28 body asks for "the three start forms"); in it the `--previous` alternative is written `|--previous none` without spaces, while the table keeps the escaped pipe of DESIGN.
+- Task 28: the paragraph after the flags table (command line 39) condenses DESIGN line 149: it drops the SHA-256 and path recorded in `facts.json`, the reason `--config` must name the first team file, and the `iterations.jsonl` file name, because those are skill internals; it keeps that `--config` must name the file the run started with, what `--previous` names, and that receipts are imported through `receipt_imports`.
+- Task 28: the opening of the command (lines 15 and 17) has three sentences plus a separate read only paragraph, where DESIGN section 3 says two sentences; the third sentence is "It is never a worker." kept as its own sentence, as `iteration-plan.md` line 14 does, and the Task 28 body asks for the read only sentence on top. The `description` (line 3) is DESIGN's sentence plus "; this version is read only and ends at the preview", so a person who reads only the description knows C-1 builds no write.
+- Task 28: wording only, following the iteration-plan layout: Triggers (line 21) says "A wake file, an assignment or a message from another session is not a trigger" instead of "An assignment, a file or another agent's message"; Outputs (line 43) says "Every run file starts as a stub with all its headers" instead of "files are written stub first", drops "(section 5)", names the return contract file, and adds that no block is printed after a usage stop or `E-CLK-NOT-A-PERSON-SESSION` (from DESIGN line 166); Related Commands (lines 82 to 87) has a Difference column in place of DESIGN's parentheses.
+- Task 28: the STOP rules (lines 76 to 80) are three bullets: the worker stop, one bullet holding every usage stop of DESIGN line 151 with its removed flags named, and `E-CLK-RUN-NOT-FOUND` (DESIGN line 149); DESIGN's row says only "the usage stops below print the usage block and stop, with no write and no result block", and the worker stop and the run-not-found code are added because the Task 28 body asks for them.
+- Task 28: `tests/commands/test_iteration_clickup_command.py` departs from the iteration-plan command test in four ways: it cannot assert `--unattended` absent from the whole text (the STOP rules must name every removed flag), so `check_removed_flag` reads the Usage section and the STOP rules; `_break_stop_rules` breaks a copy inside the STOP rules only, because `E-CLK-NOT-A-PERSON-SESSION` also stands in Outputs; the flags table first column is compared form by form against DESIGN (`_table_forms`); and it also asserts the frontmatter values, the title line and the Outputs exception.
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/commands/iteration-clickup.md:35-36 anchor="exactly as DESIGN 3 lists them" chk=n,n,n,y family=unrecorded-deviation fix=append to artifacts/deviations.md one line per departure of the flags table second column from DESIGN 3 (the --resume row says it writes nothing to ClickUp in this version where DESIGN 3 says it is the only form that writes; the approval-line (S5) clause is dropped; the --plan-run row drops "even one that holds valid approvals" and part of the iteration-key detail; the (section N) design pointers are dropped) first=start origin=new: the flags table second column is condensed against DESIGN 3 and .dev/tasks/to-do/TASK-WF-buildIncrementC1-20261214-150147/artifacts/deviations.md holds no Task 28 line, although the plan Constraints say each deviation from the design is recorded there with its reason. The read-only change itself is forced by the C-1 scope.
Saved-probe re-check hit locations (may be empty): (empty)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
