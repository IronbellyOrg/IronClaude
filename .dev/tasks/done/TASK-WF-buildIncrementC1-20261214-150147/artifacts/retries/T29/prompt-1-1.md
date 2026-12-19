2f8a362f7075bad2162b5e4d8700bc50d10e64d9
Review one task for spec compliance.

Task brief: 
Depends on: Task 27, Task 28

Create `tests/skills/test_iteration_clickup_protocol.py` from DESIGN section 16 (the second row) and section 17, using `tests/skills/test_iteration_plan_protocol.py` as the model (it imports `ORCA_START_RE`, `WRITE_VERB_RE` from `tests/skills/test_coordinator_protocol.py` and defines `check_*` functions with copy-and-break negatives; import its `DENY_NAMES` and `DENY_BRANCHES` the way `tests/commands/test_iteration_plan_command.py` does). Checks, each a function with a paired negative on a temporary copy of the skill folder: the router is at most 127 lines and each ref at most 60 (the two scaffold refs at most 25); `name: sc:iteration-clickup-protocol` and the exact `allowed-tools`; `refs/files.md` equals the folder in both directions and its template rows are the fourteen templates; every class B template holds only `{{NAME}}` markers and no Status line and the two item templates hold exactly the marker sets of DESIGN 15; the 32 codes appear in `SKILL.md`, `refs/errors.md` and `data/error-codes.json` in both directions and each code is named in at least one test file under `TD`; the class A templates are stub-first (the `texts.md` exception aside); no `@@` left in the class P prompt; no literal person, login, workspace, list, field id or iteration title in the skill folder (the I-1 deny lists, applied to every file of the skill folder with no exemption, which task 24's reworded note makes possible, plus a shape scan for a run of eight or more digits and a UUID-shaped string over the non-`.py` files only, as I-1's own digit scan skips `.py` files because scripts hold numeric limits and format strings); zero `orca ` command starts; no `src/superclaude` path in the skill text except the evidence strings of `data/api-surface.json`, which are data (each such hit justified in the test); the skill text never tells the session to Read `preview.md`, `rollover.md` or `handmade.md`; every script imports only the standard library and `lib/`; `CLICKUP_API_TOKEN` appears in no skill file but `lib/clickup_api.py`; the planning skill's agent name, its driver path, the word `iterplan-worker-guard` and the path `iteration-plan/pointers` appear in no skill file, the first two only in `DEFAULTS` of `lib/config.py`; no em dash or en dash and none of the words `gh api` or `gh pr` in any skill text file; `.gitignore` does not hide any file of the skill folder (`git check-ignore` on each file prints nothing).

Acceptance criteria:
T29.AC1: `E0 uv run pytest tests/skills/test_iteration_clickup_protocol.py -q` passes, and a deliberate break in a copy (an over-long ref, a missing code in one of the three places, a literal id, an `orca` command, a template with a Status line, an unlisted file, a second file naming the planning agent) makes the matching check fail, each shown by a negative test beside its passing case.
T29.AC2: `E0 uv run pytest tests/skills tests/commands -q` shows no new failure beyond the known environment failures recorded in C0-RESULT (the two ruff-module tests and `test_ws_tracked_settings_file_is_not_modified`); the command carries no `-x`.
T29.AC3: Pinned ruff is clean on the test file.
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
Start sha: 2f8a362f7075bad2162b5e4d8700bc50d10e64d9
Diff against the start snapshot: # diff against the start snapshot 2f8a362f7075bad2162b5e4d8700bc50d10e64d9 (tracked changes)

# untracked, non-ignored files created since the start (full contents)
## CHANGED-SINCE-START src/superclaude/commands/iteration-clickup.md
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
## CHANGED-SINCE-START tests/commands/test_iteration_clickup_command.py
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
## FILE tests/skills/test_iteration_clickup_protocol.py
```
"""Static tests for the sc-iteration-clickup-protocol skill folder (design section 16 second row, section 17, section 15).

Every check is a function of a skill folder that raises AssertionError, so each negative test copies the folder to a
temporary directory, breaks one thing and asserts that the same checker raises. Nothing here runs the driver or touches
the network or ClickUp. The driver, the library and the guards are tested in tests/skills/iteration_clickup/.
"""

from __future__ import annotations

import ast
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Iterator
from pathlib import Path

import pytest

from tests.skills.test_coordinator_protocol import (
    ORCA_START_RE,
    WRITE_VERB_RE,
    check_templates_stub_first,
)
from tests.skills.test_iteration_plan_protocol import (
    DENY_BRANCHES,
    DENY_NAMES,
    _files,
    _frontmatter,
    _rel,
    _section,
    _table_rows,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = (
    REPO_ROOT / "src" / "superclaude" / "skills" / "sc-iteration-clickup-protocol"
)
TD = REPO_ROOT / "tests" / "skills" / "iteration_clickup"

MAX_SKILL_LINES = 127
MAX_REF_LINES = 60
MAX_SCAFFOLD_REF_LINES = 25
SCAFFOLD_REFS = {"apply", "approve"}
SKILL_NAME = "sc:iteration-clickup-protocol"
ALLOWED_TOOLS = "Read, Bash(uv run --no-project python *), Task, Agent"
CODE_COUNT = 32

# The fourteen templates of design section 4: two class A, one class P, eleven class B.
TEMPLATES_A = ["templates/record.md", "templates/texts.md"]
TEMPLATES_P = ["templates/prompts/prompt-clickup-text.md"]
TEMPLATES_B = [
    f"templates/build/{name}"
    for name in (
        "item-parent.md",
        "item-subtask.md",
        "preview.md",
        "rollover.md",
        "handmade.md",
        "close-comment.md",
        "parent-close-comment.md",
        "receipt.json",
        "result.md",
        "status.md",
        "probe-results.md",
    )
]
TEMPLATES = sorted(TEMPLATES_A + TEMPLATES_P + TEMPLATES_B)
assert len(TEMPLATES) == 14

# The marker sets of the two item templates, from design section 15 (the table of markers).
ITEM_MARKERS = {
    "item-parent.md": {
        "ITEM_PREFIX", "ITERATION", "FEATURE", "STATUS", "PRIORITY", "TAGS",
        "DEPARTMENT", "DUE", "WHAT_WHY", "ISSUE_COUNT", "ISSUES_WORD",
        "PERSON_COUNTS", "SYNC_REFERENCE",
    },
    "item-subtask.md": {
        "PERSON", "ITERATION", "FEATURE", "PARENT", "ISSUE_COUNT", "ISSUES_WORD",
        "STATUS", "PRIORITY", "TAGS", "DEPARTMENT", "DUE", "WHAT_WHY",
        "ISSUE_LINES", "ACCEPTANCE_LINES", "SYNC_REFERENCE",
    },
}  # fmt: skip

CODE_RE = re.compile(r"\bE-CLK(?:-[A-Z]+)+\b")
BRACE_RE = re.compile(r"\{\{([A-Z][A-Z0-9_]*)\}\}")
AT_RE = re.compile(r"@@([A-Z][A-Z0-9_]*)@@")
WIDE_DASH_RE = re.compile("[" + chr(0x2013) + chr(0x2014) + "]")
LONG_DIGITS_RE = re.compile(r"\d{8,}")
UUID_RE = re.compile(
    r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}"
)
# The I-1 literal shapes, built from the shared branch list.
LITERAL_PATTERNS = {
    "a repository after --repo": re.compile(
        r"--repo[ =]+(?![<$\{%\"'\[])[A-Za-z0-9._-]+/[A-Za-z0-9._-]+"
    ),
    "a branch in backticks": re.compile(r"`(?:%s)`" % "|".join(DENY_BRANCHES)),
    "an origin branch": re.compile(r"\borigin/[A-Za-z][\w.-]*"),
}

SOURCE_TREE = "src/superclaude"
# Every evidence string of data/api-surface.json that names a source file, with why it is allowed there:
# it is data (a recorded origin that no agent is told to open), and the file is the issue skill's ClickUp client,
# where the read facts of the rows were first recorded.
EVIDENCE_SOURCES = {
    "src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py": (
        "evidence of a recorded read fact: the issue skill's own ClickUp client"
    ),
}

TOKEN_NAME = "CLICKUP_API_TOKEN"
TOKEN_FILE = "scripts/lib/clickup_api.py"
# The planning skill's names. The first two live only in DEFAULTS of lib/config.py (design 14, DV-R3).
PLAN_AGENT = "iterplan-worker"
PLAN_DRIVER = "sc-iteration-plan-protocol/scripts/iterplan.py"
PLAN_GUARD = "iterplan-worker-guard"
PLAN_POINTERS = "iteration-plan/pointers"
CONFIG_FILE = "scripts/lib/config.py"

OWNER_FILE_RE = re.compile(
    r"(?<!refs/)(?<!templates/build/)\b(?:preview|rollover|handmade)\.md\b"
)
READ_VERB_RE = re.compile(r"\b(?:read|open|cat|view)\b", re.I)
NEGATION_RE = re.compile(r"\b(?:never|not|no|nor|don't|without)\b", re.I)


# -- helpers ---------------------------------------------------------------------


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _skill_md(skill: Path) -> str:
    return _text(skill / "SKILL.md")


def _prose(skill: Path) -> list[Path]:
    """SKILL.md and every ref: the text a session reads as instructions."""
    return [skill / "SKILL.md", *sorted((skill / "refs").glob("*.md"))]


def _scripts(skill: Path) -> list[Path]:
    return sorted((skill / "scripts").rglob("*.py"))


def _script_text(skill: Path) -> str:
    return "\n".join(_text(p) for p in _scripts(skill))


# -- the checkers: size, name and tools --------------------------------------------


def check_sizes(skill: Path) -> None:
    lines = len(_skill_md(skill).splitlines())
    assert lines <= MAX_SKILL_LINES, f"SKILL.md has {lines} lines"
    for path in sorted((skill / "refs").glob("*.md")):
        cap = MAX_SCAFFOLD_REF_LINES if path.stem in SCAFFOLD_REFS else MAX_REF_LINES
        assert len(_text(path).splitlines()) <= cap, (
            f"{path.name}: more than {cap} lines"
        )


def check_name_and_tools(skill: Path) -> None:
    front = _frontmatter(_skill_md(skill))
    assert front["name"] == SKILL_NAME, f"name is {front['name']!r}"
    assert front["allowed-tools"] == ALLOWED_TOOLS, (
        f"allowed-tools is {front['allowed-tools']!r}"
    )


# -- the checkers: the file table equals the folder --------------------------------


def check_file_table(skill: Path) -> None:
    table = _text(skill / "refs" / "files.md")
    marker = "## Run and state files"
    assert marker in table, "no run and state table heading"
    # Rows hold several backticked paths, and the second table holds run files that are not in the folder.
    named = set(re.findall(r"`([^`]+)`", table.split(marker, 1)[0]))
    on_disk = {_rel(skill, p) for p in _files(skill)}
    assert sorted(n for n in named if n not in on_disk) == [], (
        "a file of the table is missing on disk"
    )
    assert sorted(on_disk - named) == [], "a file on disk is not in the table"


def check_template_rows(skill: Path) -> None:
    table = _text(skill / "refs" / "files.md").split("## Run and state files", 1)[0]
    rows = sorted(
        n for n in re.findall(r"`([^`]+)`", table) if n.startswith("templates/")
    )
    assert rows == TEMPLATES, f"the table rows are not the fourteen: {rows}"
    on_disk = sorted(
        _rel(skill, p)
        for p in _files(skill)
        if p.parts[len(skill.parts)] == "templates"
    )
    assert on_disk == TEMPLATES, (
        f"the templates on disk are not the fourteen: {on_disk}"
    )


# -- the checkers: the 32 codes ----------------------------------------------------


def check_error_codes(skill: Path) -> None:
    data = json.loads(_text(skill / "data" / "error-codes.json"))["codes"]
    codes = [c["code"] for c in data]
    assert len(codes) == len(set(codes)) == CODE_COUNT, (
        f"{len(codes)} codes, not {CODE_COUNT}"
    )
    in_router = set(CODE_RE.findall(_section(_skill_md(skill), "## Error codes")))
    assert in_router == set(codes), (
        f"SKILL.md and error-codes.json differ: {sorted(in_router ^ set(codes))}"
    )
    rows = [
        cells
        for cells in _table_rows(_text(skill / "refs" / "errors.md"))
        if cells[0].startswith("`E-CLK-")
    ]
    in_table = sorted(c[0].strip("`") for c in rows)
    assert in_table == sorted(codes), (
        f"refs/errors.md and error-codes.json differ: {sorted(set(in_table) ^ set(codes))}"
    )
    by_code = {c[0].strip("`"): c for c in rows}
    for item in data:
        want = [
            item["code"],
            "none" if item["exit"] is None else str(item["exit"]),
            item["kind"],
            ", ".join(item["steps"]),
        ]
        got = [by_code[item["code"]][0].strip("`"), *by_code[item["code"]][1:]]
        assert got == want, f"{item['code']}: a cell differs ({got} against {want})"
    seen: set[str] = set()
    for path in [*_prose(skill), *sorted((skill / "templates").rglob("*"))]:
        if path.is_file():
            seen |= set(CODE_RE.findall(_text(path)))
    assert seen <= set(codes), f"a code outside the table: {sorted(seen - set(codes))}"


def check_codes_named_in_tests(skill: Path, td: Path = TD) -> None:
    codes = [
        c["code"]
        for c in json.loads(_text(skill / "data" / "error-codes.json"))["codes"]
    ]
    bodies = [_text(p) for p in sorted(td.rglob("*.py"))]
    assert bodies, f"no test file under {td.name}"
    # A whole name: E-CLK-WRITE would not count as E-CLK-WRITER.
    unnamed = [
        c
        for c in codes
        if not any(re.search(rf"(?<![\w-]){re.escape(c)}(?![\w-])", b) for b in bodies)
    ]
    assert unnamed == [], f"a code no test file names: {unnamed}"


# -- the checkers: templates -------------------------------------------------------


def check_class_a(skill: Path) -> None:
    """record.md passes the coordinator's stub-first helper; texts.md is its three-header exception."""
    assert sorted(p.name for p in (skill / "templates").glob("*.md")) == [
        "record.md",
        "texts.md",
    ], "class A is two files"
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "templates").mkdir()
        shutil.copy2(
            skill / "templates" / "record.md", Path(tmp) / "templates" / "record.md"
        )
        check_templates_stub_first(Path(tmp))
    # texts.md is a head and a last line only: the sections are made per item at run time.
    lines = _text(skill / "templates" / "texts.md").splitlines()
    assert lines[0] == "Status: incomplete", "texts.md: first line"
    last = [ln for ln in lines if ln.strip()][-1]
    assert last.startswith("<!--") and 'Status: complete"' in last, (
        "texts.md: no completion instruction on the last line"
    )
    body = "\n".join(lines)
    assert not WIDE_DASH_RE.search(body), "texts.md: a dash"
    assert not re.search(r"(?:^|\s)/(?:home|Users|tmp)/", body), "texts.md: abs path"


def check_class_p(skill: Path) -> None:
    """The class P prompt holds only @@NAME@@ markers, a script fills each, and no @@ is left after filling."""
    folder = skill / "templates" / "prompts"
    assert [p.name for p in sorted(folder.iterdir())] == ["prompt-clickup-text.md"]
    body = _text(folder / "prompt-clickup-text.md")
    names = set(AT_RE.findall(body))
    assert names, "the prompt holds no marker"
    assert "@@" not in AT_RE.sub("", body), "a stray @@"
    assert "{{" not in body and "}}" not in body, "a marker of another class"
    assert "@@" not in AT_RE.sub("filled", body), "an @@ is left after filling"
    scripts = _script_text(skill)
    for name in sorted(names):
        assert f'"{name}"' in scripts, f"nothing fills @@{name}@@"


def check_class_b(skill: Path) -> None:
    """Class B: only {{NAME}} markers, no Status line, and the two item templates hold exactly the design's markers."""
    folder = skill / "templates" / "build"
    for path in sorted(folder.iterdir()):
        body = _text(path)
        assert not re.search(r"^Status:", body, re.M), f"{path.name}: a Status line"
        assert BRACE_RE.search(body), f"{path.name}: no marker"
        rest = BRACE_RE.sub("", body)
        assert "{{" not in rest and "}}" not in rest, (
            f"{path.name}: a marker that is not an upper case {{{{NAME}}}}"
        )
        assert "@@" not in body, f"{path.name}: a marker of another class"
    for name, want in ITEM_MARKERS.items():
        found = set(BRACE_RE.findall(_text(folder / name)))
        assert found == want, (
            f"{name}: markers differ from the design: "
            f"extra {sorted(found - want)}, missing {sorted(want - found)}"
        )


# -- the checkers: text rules ------------------------------------------------------


def check_no_literals(skill: Path) -> None:
    name_re = re.compile(
        r"\b(?:%s)\b" % "|".join(re.escape(n) for n in DENY_NAMES), re.I
    )
    for path in _files(skill):
        rel, body = _rel(skill, path), _text(path)
        hit = name_re.search(body)
        assert not hit, f"{rel}: the name {hit.group(0)!r} of the deny list"
        for label, pattern in LITERAL_PATTERNS.items():
            hit = pattern.search(body)
            assert not hit, f"{rel}: {label}: {hit.group(0)!r}"
        # Code holds numeric limits and format strings; every other file holds no id-shaped value.
        if path.suffix != ".py":
            hit = LONG_DIGITS_RE.search(body)
            assert not hit, f"{rel}: a run of eight or more digits: {hit.group(0)!r}"
            hit = UUID_RE.search(body)
            assert not hit, f"{rel}: a UUID-shaped string: {hit.group(0)!r}"


def check_no_orca_commands(skill: Path) -> None:
    for path in _files(skill):
        assert not ORCA_START_RE.search(_text(path)), (
            f"{_rel(skill, path)}: an orca command"
        )


def check_no_wide_dash_or_write_verb(skill: Path) -> None:
    for path in _files(skill):
        body = _text(path)
        assert not WIDE_DASH_RE.search(body), f"{_rel(skill, path)}: a wide dash"
        hit = WRITE_VERB_RE.search(body)
        assert not hit, f"{_rel(skill, path)}: a git or gh write verb {hit.group(0)!r}"


def _strings(node: object, key: str = "") -> Iterator[tuple[str, str]]:
    if isinstance(node, dict):
        for k, v in node.items():
            yield from _strings(v, k)
    elif isinstance(node, list):
        for v in node:
            yield from _strings(v, key)
    elif isinstance(node, str):
        yield key, node


def check_source_tree_paths(skill: Path) -> None:
    """No src/superclaude path anywhere, except the evidence strings of data/api-surface.json (data, each justified)."""
    for path in _files(skill):
        rel, body = _rel(skill, path), _text(path)
        if SOURCE_TREE not in body:
            continue
        assert rel == "data/api-surface.json", f"{rel}: a {SOURCE_TREE} path"
        for key, value in _strings(json.loads(body)):
            if SOURCE_TREE not in value:
                continue
            assert key == "evidence", f"{rel}: a source path under {key!r}"
            source, _, line = value.partition(":")
            assert source in EVIDENCE_SOURCES and re.fullmatch(r"\d+(?:-\d+)?", line), (
                f"{rel}: an evidence source that is not justified: {value!r}"
            )


def check_no_session_read_of_owner_files(skill: Path) -> None:
    """The text never tells the session to Read preview.md, rollover.md or handmade.md (a run's owner files)."""
    for path in _prose(skill):
        for clause in re.split(r"[.;]\s+|\n", _text(path)):
            for verb in READ_VERB_RE.finditer(clause):
                if NEGATION_RE.search(clause[: verb.start()]):
                    continue
                hit = OWNER_FILE_RE.search(clause[verb.end() :])
                assert not hit, f"{path.name}: tells the session to read {hit.group(0)}"


def check_script_imports(skill: Path) -> None:
    allowed = set(sys.stdlib_module_names) | {"lib"}
    for path in _scripts(skill):
        tree = ast.parse(_text(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                modules = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom):
                modules = ["lib"] if node.level else [node.module or ""]
            else:
                continue
            for module in modules:
                assert module.split(".")[0] in allowed, (
                    f"{_rel(skill, path)}: imports {module!r}, which is neither the standard library nor lib"
                )


def check_token_name(skill: Path) -> None:
    for path in _files(skill):
        rel = _rel(skill, path)
        if rel != TOKEN_FILE:
            assert TOKEN_NAME not in _text(path), f"{rel}: names the token variable"


def _outside_defaults(config_text: str) -> str:
    """The text of lib/config.py without the lines of its DEFAULTS assignment."""
    lines = config_text.splitlines()
    for node in ast.parse(config_text).body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "DEFAULTS" for t in node.targets
        ):
            inside = "\n".join(lines[node.lineno - 1 : node.end_lineno])
            outside = "\n".join(lines[: node.lineno - 1] + lines[node.end_lineno :])
            assert PLAN_AGENT in inside and PLAN_DRIVER in inside, (
                "DEFAULTS no longer holds the planning agent and driver"
            )
            return outside
    raise AssertionError("lib/config.py has no DEFAULTS")


def check_planning_names(skill: Path) -> None:
    for path in _files(skill):
        rel, body = _rel(skill, path), _text(path)
        for word in (PLAN_GUARD, PLAN_POINTERS):
            assert word not in body, f"{rel}: names {word!r}"
        if rel == CONFIG_FILE:
            body = _outside_defaults(body)
        for word in (PLAN_AGENT, PLAN_DRIVER):
            assert word not in body, f"{rel}: names {word!r} outside DEFAULTS"


def check_not_ignored(root: Path, skill: Path) -> None:
    """git check-ignore prints nothing for any file of the skill folder (so a new file is never hidden)."""
    paths = [_rel(root, p) for p in _files(skill)]
    assert paths, "no file in the skill folder"
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    done = subprocess.run(
        ["git", "-c", "core.excludesFile=/dev/null", "-C", str(root)]
        + ["check-ignore", "--no-index", "--stdin"],
        input="\n".join(paths) + "\n",
        capture_output=True,
        text=True,
        env=env,
        timeout=60,
        check=False,
    )
    assert done.returncode in (0, 1), f"git check-ignore failed: {done.stderr.strip()}"
    assert done.stdout.strip() == "", f"hidden by a git ignore rule: {done.stdout}"


# -- positive tests ---------------------------------------------------------------


def test_router_at_most_127_lines_and_each_ref_within_its_cap() -> None:
    check_sizes(SKILL_DIR)


def test_router_name_and_allowed_tools_are_exact() -> None:
    check_name_and_tools(SKILL_DIR)


def test_every_file_is_in_the_table_and_every_listed_file_exists() -> None:
    check_file_table(SKILL_DIR)


def test_the_table_rows_and_the_disk_hold_the_fourteen_templates() -> None:
    check_template_rows(SKILL_DIR)


def test_the_32_codes_agree_in_router_table_and_data() -> None:
    check_error_codes(SKILL_DIR)


def test_every_code_is_named_in_a_test_file_of_the_skill_tests() -> None:
    check_codes_named_in_tests(SKILL_DIR)


def test_class_a_templates_are_stub_first() -> None:
    check_class_a(SKILL_DIR)


def test_class_p_prompt_has_no_stray_marker_and_every_name_is_filled() -> None:
    check_class_p(SKILL_DIR)


def test_class_b_templates_have_only_name_markers_and_no_status_line() -> None:
    check_class_b(SKILL_DIR)


def test_no_literal_person_login_id_or_branch_in_the_skill_folder() -> None:
    check_no_literals(SKILL_DIR)


def test_zero_orca_command_starts() -> None:
    check_no_orca_commands(SKILL_DIR)


def test_no_wide_dash_and_no_git_or_gh_write_verb() -> None:
    check_no_wide_dash_or_write_verb(SKILL_DIR)


def test_no_source_tree_path_but_the_justified_evidence_strings() -> None:
    check_source_tree_paths(SKILL_DIR)
    hits = [
        v
        for _, v in _strings(json.loads(_text(SKILL_DIR / "data" / "api-surface.json")))
        if SOURCE_TREE in v
    ]
    assert hits, "the justified hits are gone: shrink EVIDENCE_SOURCES"
    assert {h.partition(":")[0] for h in hits} == set(EVIDENCE_SOURCES)


def test_the_session_is_never_told_to_read_an_owner_file() -> None:
    check_no_session_read_of_owner_files(SKILL_DIR)


def test_every_script_imports_only_the_standard_library_and_lib() -> None:
    check_script_imports(SKILL_DIR)


def test_the_token_variable_is_named_only_in_the_client() -> None:
    check_token_name(SKILL_DIR)


def test_the_planning_skills_names_appear_only_where_the_design_allows() -> None:
    check_planning_names(SKILL_DIR)


def test_no_git_ignore_rule_hides_a_file_of_the_skill() -> None:
    check_not_ignored(REPO_ROOT, SKILL_DIR)


# -- paired negatives: break one thing in a copy, the same checker must raise -------


@pytest.fixture
def copy(tmp_path: Path) -> Path:
    target = tmp_path / "skill"
    shutil.copytree(
        SKILL_DIR, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
    )
    return target


def _edit(path: Path, old: str, new: str) -> None:
    text = _text(path)
    assert old in text, f"{old!r} is not in {path.name}"
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def _append(path: Path, line: str) -> None:
    path.write_text(_text(path).rstrip("\n") + "\n" + line + "\n", encoding="utf-8")


def _lines(count: int) -> str:
    return "\n".join("x" for _ in range(count))


# size, name and tools


def test_a_ref_over_60_lines_fails(copy: Path) -> None:
    _append(copy / "refs" / "read.md", _lines(MAX_REF_LINES))
    with pytest.raises(AssertionError, match="more than 60"):
        check_sizes(copy)


def test_a_scaffold_ref_over_25_lines_fails_and_a_built_ref_of_that_size_does_not(
    copy: Path,
) -> None:
    _append(copy / "refs" / "read.md", _lines(10))  # over 25 lines, within 60
    check_sizes(copy)
    _append(copy / "refs" / "apply.md", _lines(MAX_SCAFFOLD_REF_LINES))
    with pytest.raises(AssertionError, match="more than 25"):
        check_sizes(copy)


def test_a_router_over_127_lines_fails(copy: Path) -> None:
    _append(copy / "SKILL.md", _lines(MAX_SKILL_LINES))
    with pytest.raises(AssertionError, match="SKILL.md has"):
        check_sizes(copy)


def test_another_skill_name_fails(copy: Path) -> None:
    _edit(copy / "SKILL.md", f"name: {SKILL_NAME}", "name: sc:iteration-plan-protocol")
    with pytest.raises(AssertionError, match="name is"):
        check_name_and_tools(copy)


@pytest.mark.parametrize(
    "new", ["Read, Bash(uv run --no-project python *), Task", "Read, Bash, Task, Agent"]
)
def test_a_changed_tool_list_fails(copy: Path, new: str) -> None:
    _edit(copy / "SKILL.md", f"allowed-tools: {ALLOWED_TOOLS}", f"allowed-tools: {new}")
    with pytest.raises(AssertionError, match="allowed-tools"):
        check_name_and_tools(copy)


# the file table


def test_an_unlisted_file_fails_the_file_table(copy: Path) -> None:
    (copy / "data" / "extra.json").write_text("{}", encoding="utf-8")
    with pytest.raises(AssertionError, match="not in the table"):
        check_file_table(copy)


def test_a_listed_file_that_is_gone_fails_the_file_table(copy: Path) -> None:
    (copy / "scripts" / "lib" / "journal.py").unlink()
    with pytest.raises(AssertionError, match="missing on disk"):
        check_file_table(copy)


def test_a_file_named_only_in_the_run_file_table_is_not_a_skill_file(
    copy: Path,
) -> None:
    _append(copy / "refs" / "files.md", "| `<run>/extra-run-file.md` | `finish` | x |")
    check_file_table(copy)


def test_a_fifteenth_template_listed_and_present_fails_the_template_rows(
    copy: Path,
) -> None:
    (copy / "templates" / "build" / "extra.md").write_text("{{X}}\n", encoding="utf-8")
    _edit(
        copy / "refs" / "files.md",
        "| `templates/build/probe-results.md` |",
        "| `templates/build/probe-results.md`, `templates/build/extra.md` |",
    )
    check_file_table(copy)
    with pytest.raises(AssertionError, match="not the fourteen"):
        check_template_rows(copy)


def test_a_template_row_dropped_from_the_table_fails(copy: Path) -> None:
    _edit(copy / "refs" / "files.md", "`templates/build/status.md`", "status")
    with pytest.raises(AssertionError):
        check_template_rows(copy)
    with pytest.raises(AssertionError, match="not in the table"):
        check_file_table(copy)


def test_a_template_file_that_is_gone_fails_the_template_rows(copy: Path) -> None:
    (copy / "templates" / "build" / "probe-results.md").unlink()
    with pytest.raises(AssertionError):
        check_template_rows(copy)


# the 32 codes


def test_a_code_dropped_from_the_router_fails(copy: Path) -> None:
    _edit(copy / "SKILL.md", "E-CLK-DRIFT", "")
    with pytest.raises(AssertionError, match="SKILL.md and error-codes.json differ"):
        check_error_codes(copy)


def test_a_code_dropped_from_the_error_table_fails(copy: Path) -> None:
    path = copy / "refs" / "errors.md"
    kept = [ln for ln in _text(path).splitlines() if "`E-CLK-DRIFT`" not in ln]
    path.write_text("\n".join(kept) + "\n", encoding="utf-8")
    with pytest.raises(AssertionError, match="refs/errors.md and error-codes.json"):
        check_error_codes(copy)


def test_a_code_dropped_from_the_data_fails(copy: Path) -> None:
    path = copy / "data" / "error-codes.json"
    data = json.loads(_text(path))
    data["codes"] = data["codes"][:-1]
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(AssertionError, match="not 32"):
        check_error_codes(copy)


def test_a_code_added_to_the_data_only_fails(copy: Path) -> None:
    path = copy / "data" / "error-codes.json"
    data = json.loads(_text(path))
    data["codes"].append({**data["codes"][-1], "code": "E-CLK-MADE-UP"})
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(AssertionError, match="not 32"):
        check_error_codes(copy)


@pytest.mark.parametrize(
    ("old", "new"),
    [
        ("`E-CLK-AUTH` | 4 |", "`E-CLK-AUTH` | 3 |"),
        ("`E-CLK-AUTH` | 4 | stop |", "`E-CLK-AUTH` | 4 | wait |"),
        ("| `E-CLK-AMBIGUOUS` | 5 | wait | S2, S6 |", "| `E-CLK-AMBIGUOUS` | 5 | wait | S2 |"),
        ("`E-CLK-NOT-A-PERSON-SESSION` | none |", "`E-CLK-NOT-A-PERSON-SESSION` | 2 |"),
    ],
)  # fmt: skip
def test_a_changed_cell_in_the_error_table_fails(
    copy: Path, old: str, new: str
) -> None:
    _edit(copy / "refs" / "errors.md", old, new)
    with pytest.raises(AssertionError, match="a cell differs"):
        check_error_codes(copy)


def test_a_code_outside_the_table_in_a_ref_fails(copy: Path) -> None:
    _append(copy / "refs" / "read.md", "A stop `E-CLK-MADE-UP` is not in the table.")
    with pytest.raises(AssertionError, match="outside the table"):
        check_error_codes(copy)


def test_a_code_no_test_file_names_fails(tmp_path: Path) -> None:
    codes = [
        c["code"]
        for c in json.loads(_text(SKILL_DIR / "data" / "error-codes.json"))["codes"]
    ]
    (tmp_path / "test_all.py").write_text(" ".join(codes), encoding="utf-8")
    check_codes_named_in_tests(SKILL_DIR, tmp_path)
    (tmp_path / "test_all.py").write_text(" ".join(codes[1:]), encoding="utf-8")
    with pytest.raises(AssertionError, match=re.escape(codes[0])):
        check_codes_named_in_tests(SKILL_DIR, tmp_path)


# templates


def test_a_class_a_template_that_is_not_a_stub_fails(copy: Path) -> None:
    _edit(copy / "templates" / "record.md", "Status: incomplete", "Status: complete")
    with pytest.raises(AssertionError, match="first line"):
        check_class_a(copy)


def test_a_class_a_template_without_its_fill_marker_fails(copy: Path) -> None:
    _edit(copy / "templates" / "record.md", "<!-- fill -->", "text")
    with pytest.raises(AssertionError, match="placeholder"):
        check_class_a(copy)


def test_texts_stub_without_its_completion_line_fails(copy: Path) -> None:
    path = copy / "templates" / "texts.md"
    path.write_text("Status: incomplete\n", encoding="utf-8")
    with pytest.raises(AssertionError, match="completion instruction"):
        check_class_a(copy)


def test_a_dash_in_the_texts_stub_fails(copy: Path) -> None:
    _edit(
        copy / "templates" / "texts.md",
        "Status: incomplete\n",
        "Status: incomplete\nA pause " + chr(0x2014) + " here.\n",
    )
    with pytest.raises(AssertionError, match="dash"):
        check_class_a(copy)


def test_a_third_class_a_template_fails(copy: Path) -> None:
    shutil.copy2(copy / "templates" / "record.md", copy / "templates" / "extra.md")
    with pytest.raises(AssertionError, match="two files"):
        check_class_a(copy)


def test_a_class_p_prompt_with_a_stray_marker_fails(copy: Path) -> None:
    _append(copy / "templates" / "prompts" / "prompt-clickup-text.md", "Stray @@ here.")
    with pytest.raises(AssertionError, match="stray"):
        check_class_p(copy)


def test_a_class_p_prompt_with_a_name_no_script_fills_fails(copy: Path) -> None:
    _append(
        copy / "templates" / "prompts" / "prompt-clickup-text.md",
        "Fill @@GHOST_NAME@@ here.",
    )
    with pytest.raises(AssertionError, match="nothing fills"):
        check_class_p(copy)


def test_a_class_p_prompt_with_a_class_b_marker_fails(copy: Path) -> None:
    _append(
        copy / "templates" / "prompts" / "prompt-clickup-text.md", "A {{NAME}} marker."
    )
    with pytest.raises(AssertionError, match="another class"):
        check_class_p(copy)


def test_a_class_b_template_with_a_status_line_fails(copy: Path) -> None:
    path = copy / "templates" / "build" / "status.md"
    path.write_text("Status: incomplete\n" + _text(path), encoding="utf-8")
    with pytest.raises(AssertionError, match="Status line"):
        check_class_b(copy)


@pytest.mark.parametrize(
    "line", ["{{lower_case}}", "{{RF_PLACEHOLDER:fill}}", "{{ SPACED }}", "@@NAME@@"]
)
def test_a_class_b_template_with_another_marker_shape_fails(
    copy: Path, line: str
) -> None:
    _append(copy / "templates" / "build" / "result.md", line)
    with pytest.raises(AssertionError, match="marker"):
        check_class_b(copy)


def test_a_class_b_template_without_a_marker_fails(copy: Path) -> None:
    (copy / "templates" / "build" / "close-comment.md").write_text(
        "Plain text.\n", encoding="utf-8"
    )
    with pytest.raises(AssertionError, match="no marker"):
        check_class_b(copy)


def test_an_item_template_with_an_extra_marker_fails(copy: Path) -> None:
    _append(copy / "templates" / "build" / "item-parent.md", "{{GHOST_NAME}}")
    with pytest.raises(AssertionError, match="extra"):
        check_class_b(copy)


def test_an_item_template_with_a_marker_missing_fails(copy: Path) -> None:
    _edit(copy / "templates" / "build" / "item-subtask.md", "{{PARENT}}", "a parent")
    with pytest.raises(AssertionError, match="missing"):
        check_class_b(copy)


def test_an_item_template_with_a_misspelt_marker_fails(copy: Path) -> None:
    _edit(copy / "templates" / "build" / "item-subtask.md", "{{DUE}}", "{{DUE_DATE}}")
    with pytest.raises(AssertionError, match="markers differ"):
        check_class_b(copy)


# text rules


@pytest.mark.parametrize(
    "line",
    [
        "Ask Ryan.",
        "Use `integration` as the base.",
        "Fetch origin/main first.",
        "Run a listing with --repo some-org/some-repo now.",
        "The list is 901715162567 today.",
        "The user is 95355439 today.",
        "The task is 7f3c9a10-1b2c-4d5e-8f90-a1b2c3d4e5f6 today.",
    ],
)
def test_a_literal_in_a_ref_fails_the_no_literal_check(copy: Path, line: str) -> None:
    _append(copy / "refs" / "read.md", line)
    with pytest.raises(AssertionError):
        check_no_literals(copy)


def test_a_name_of_the_deny_list_in_a_script_fails(copy: Path) -> None:
    _append(copy / "scripts" / "lib" / "state.py", "# Ask William about it.")
    with pytest.raises(AssertionError, match="deny list"):
        check_no_literals(copy)


def test_a_list_id_in_a_data_file_fails_and_a_long_number_in_a_script_does_not(
    copy: Path,
) -> None:
    _append(copy / "scripts" / "lib" / "state.py", "LIMIT = 901715162567")
    check_no_literals(copy)
    path = copy / "data" / "vocabulary.json"
    data = json.loads(_text(path))
    data["list_id"] = "901715162567"
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(AssertionError, match="eight or more digits"):
        check_no_literals(copy)


def test_a_variable_repo_argument_passes_the_no_literal_check(copy: Path) -> None:
    _append(copy / "refs" / "read.md", "Use --repo <repository> and --repo $REPO.")
    check_no_literals(copy)


@pytest.mark.parametrize(
    ("rel", "line"),
    [
        ("refs/read.md", "Run orca terminal list now."),
        ("SKILL.md", "Then orca worktree create."),
        ("scripts/lib/state.py", "# orca worktree list"),
    ],
)
def test_an_orca_command_fails(copy: Path, rel: str, line: str) -> None:
    _append(copy / rel, line)
    with pytest.raises(AssertionError, match="orca command"):
        check_no_orca_commands(copy)


def test_the_word_orca_in_prose_is_not_a_command(copy: Path) -> None:
    _append(copy / "refs" / "read.md", "The Orca dispatch preamble marks a worker.")
    check_no_orca_commands(copy)


def test_a_wide_dash_fails(copy: Path) -> None:
    _append(copy / "refs" / "read.md", "A pause " + chr(0x2013) + " here.")
    with pytest.raises(AssertionError, match="wide dash"):
        check_no_wide_dash_or_write_verb(copy)


@pytest.mark.parametrize(
    "line", ["Then gh " + "api repos now.", "Then gh " + "pr view."]
)
def test_a_gh_write_verb_fails(copy: Path, line: str) -> None:
    _append(copy / "refs" / "read.md", line)
    with pytest.raises(AssertionError, match="write verb"):
        check_no_wide_dash_or_write_verb(copy)


@pytest.mark.parametrize(
    ("rel", "line"),
    [
        ("refs/read.md", "Read src/superclaude/skills/x.md first."),
        ("SKILL.md", "See src/superclaude/core/HOW-WE-WORK.md."),
        ("scripts/lib/state.py", "# src/superclaude/skills/x"),
    ],
)
def test_a_source_tree_path_in_the_skill_text_fails(
    copy: Path, rel: str, line: str
) -> None:
    _append(copy / rel, line)
    with pytest.raises(AssertionError, match="src/superclaude path"):
        check_source_tree_paths(copy)


def test_an_evidence_string_naming_another_source_file_fails(copy: Path) -> None:
    _edit(
        copy / "data" / "api-surface.json",
        "src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py:176",
        "src/superclaude/skills/other-skill/scripts/other.py:1",
    )
    with pytest.raises(AssertionError, match="not justified"):
        check_source_tree_paths(copy)


def test_a_source_path_outside_an_evidence_string_fails(copy: Path) -> None:
    path = copy / "data" / "api-surface.json"
    data = json.loads(_text(path))
    data["about"] = "Read src/superclaude/skills/x first."
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(AssertionError, match="source path under 'about'"):
        check_source_tree_paths(copy)


@pytest.mark.parametrize(
    ("rel", "line"),
    [
        ("refs/read.md", "Read the run's `preview.md` and summarise it."),
        ("refs/derive.md", "Then open `rollover.md` and check it."),
        ("SKILL.md", "Read the run's handmade.md before you answer."),
    ],
)
def test_telling_the_session_to_read_an_owner_file_fails(
    copy: Path, rel: str, line: str
) -> None:
    _append(copy / rel, line)
    with pytest.raises(AssertionError, match="tells the session to read"):
        check_no_session_read_of_owner_files(copy)


def test_a_refusal_and_a_ref_to_read_pass_the_owner_file_check(copy: Path) -> None:
    _append(copy / "refs" / "read.md", "Never Read the run's `rollover.md`.")
    _append(copy / "refs" / "read.md", "Read `refs/preview.md` when S4 starts.")
    check_no_session_read_of_owner_files(copy)


@pytest.mark.parametrize(
    ("rel", "line"),
    [
        ("scripts/lib/state.py", "import requests"),
        ("scripts/iterclick.py", "from superclaude.cli import main"),
        ("scripts/lib/journal.py", "import yaml"),
        ("scripts/lib/texts.py", "from other_skill.lib import helper"),
    ],
)
def test_a_third_party_or_sibling_import_fails(copy: Path, rel: str, line: str) -> None:
    _append(copy / rel, line)
    with pytest.raises(AssertionError, match="neither the standard library nor lib"):
        check_script_imports(copy)


def test_an_import_of_the_standard_library_and_of_lib_passes(copy: Path) -> None:
    _append(copy / "scripts" / "lib" / "state.py", "import zoneinfo")
    _append(copy / "scripts" / "iterclick.py", "from lib import state as _state")
    check_script_imports(copy)


@pytest.mark.parametrize(
    "rel", ["refs/read.md", "SKILL.md", "scripts/lib/state.py", "scripts/iterclick.py"]
)
def test_the_token_variable_named_outside_the_client_fails(
    copy: Path, rel: str
) -> None:
    _append(copy / rel, f"# {TOKEN_NAME}")
    with pytest.raises(AssertionError, match="names the token variable"):
        check_token_name(copy)


def test_the_token_variable_named_in_the_client_passes(copy: Path) -> None:
    _append(copy / TOKEN_FILE, f"# {TOKEN_NAME}")
    check_token_name(copy)


@pytest.mark.parametrize(
    ("rel", "line"),
    [
        ("scripts/lib/state.py", f"# {PLAN_AGENT}"),
        ("refs/texts.md", f"The agent is {PLAN_AGENT}."),
        ("scripts/iterclick.py", f"# {PLAN_DRIVER}"),
        ("refs/texts.md", f"The driver is {PLAN_DRIVER}."),
        ("refs/texts.md", f"The guard is {PLAN_GUARD}."),
        ("SKILL.md", f"The folder is {PLAN_POINTERS}."),
        (CONFIG_FILE, f"# {PLAN_AGENT} is also named here"),
        (CONFIG_FILE, f"# {PLAN_POINTERS}"),
    ],
)
def test_a_second_file_naming_the_planning_skill_fails(
    copy: Path, rel: str, line: str
) -> None:
    _append(copy / rel, line)
    with pytest.raises(AssertionError, match="names"):
        check_planning_names(copy)


def test_defaults_that_no_longer_hold_the_planning_names_fail(copy: Path) -> None:
    _edit(copy / CONFIG_FILE, f'"text_worker": "{PLAN_AGENT}"', '"text_worker": "x"')
    with pytest.raises(AssertionError, match="DEFAULTS no longer holds"):
        check_planning_names(copy)


# the git ignore rules


@pytest.fixture
def repo_copy(tmp_path: Path) -> tuple[Path, Path]:
    """A new git repository holding the repository's .gitignore and a copy of the skill folder."""
    root = tmp_path / "repo"
    skill = root / SKILL_DIR.relative_to(REPO_ROOT)
    skill.parent.mkdir(parents=True)
    shutil.copy2(REPO_ROOT / ".gitignore", root / ".gitignore")
    shutil.copytree(
        SKILL_DIR, skill, ignore=shutil.ignore_patterns("__pycache__", "*.pyc")
    )
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    subprocess.run(
        ["git", "init", "-q", str(root)], check=True, env=env, capture_output=True
    )
    return root, skill


def test_the_repository_ignore_file_hides_nothing_in_the_copy(
    repo_copy: tuple[Path, Path],
) -> None:
    check_not_ignored(*repo_copy)


@pytest.mark.parametrize(
    "rule", ["*.json", "templates/", "src/superclaude/skills/*/refs/", "SKILL.md"]
)
def test_an_ignore_rule_that_hides_a_skill_file_fails(
    repo_copy: tuple[Path, Path], rule: str
) -> None:
    root, _ = repo_copy
    _append(root / ".gitignore", rule)
    with pytest.raises(AssertionError, match="hidden by a git ignore rule"):
        check_not_ignored(*repo_copy)
```
## CHANGED-SINCE-START tests/skills/test_iteration_clickup_return_contract.py

Codegraph context: index_state=fresh checked_at=2026-12-14T15:08:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: none found (the task adds new files or changes nothing that other files call).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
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
