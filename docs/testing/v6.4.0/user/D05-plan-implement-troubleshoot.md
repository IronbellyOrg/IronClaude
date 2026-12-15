# E2E Test Guide: `Plan then implement, and /sc:troubleshoot --fix` (`6.4.0`, tag `v6.4.0`, commit `f06c16c61`)

Anchor: v6.4.0 (f06c16c61), version 6.4.0

- **Capability:** ordinary level-3 work runs as `/sc:workflow` (writes a checked plan package under `.dev/tasks/to-do/<id>/`) and then `/sc:implement` (runs the plan task by task, keeps a `progress.md` ledger, warns before a rename, and archives the finished package to `.dev/tasks/done/<id>/` on Linux). `/sc:troubleshoot --fix` offers only this plan route, at every depth; nothing is edited before you accept. `/sc:brainstorm --handoff task` is refused. Every subagent starts with the helper version of the Pragmatic style (`pragmatic-helper.md`); the review cap (at most 3 fix cycles, so at most 4 reviews, then escalate) is in the full `pragmatic.md` that main sessions load through the `outputStyle` setting, not in the helper version. When a plan's review finds problems, `/sc:workflow` repairs blocking findings first and then runs one Medium-only pass. `/sc:implement --unattended` is the no-person form that a coordinator dispatches; it refuses to build without a passing plan review.
- **Audience:** end user (the `--unattended` checks in Steps 3b and 11 are for an operator who dispatches workers)
- **Supersedes:** `docs/testing/master-51f0c9a1/user/D05-plan-implement-troubleshoot.md`, which stays as history. Changes since that guide: the Pragmatic review cap is now at most 3 fix cycles (4 reviews) and the six rule lines moved to `pragmatic.md` lines 318 to 323; `/sc:workflow` now runs one Medium-only repair pass after the blocking repairs and a final review (route `medium`, contract fields `medium_pass` and the `medium` value of `remediation_route`); `/sc:implement` has `--unattended --report-dir <dir> --plan-review <report> [--plan-only] [--waive-plan-review]` and the stop `E-PLAN-NOT-REVIEWED`; the rename-warning text in the implement skill moved. Steps 3a, 3b and 11 are new.
- **Source of truth:** `src/superclaude/core/HOW-WE-WORK.md` (level 3 row at line 17, "Hard limit" at line 19, sections 3.3 and 3.4); `src/superclaude/commands/troubleshoot.md:51,54,56`; `src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md:5-61`; `src/superclaude/commands/workflow.md:49-54,102`; `src/superclaude/skills/sc-workflow-protocol/SKILL.md` and `refs/input-parse.md`, `refs/return-contract.md`, `refs/remediation.md`, `scripts/remediate.py` (`route`); `src/superclaude/commands/implement.md:7,57-69,99-111`; `src/superclaude/skills/sc-implement-protocol/SKILL.md`, `refs/ledger.md`, `refs/managed-workspace.md`, `refs/unattended.md`, `scripts/archive_workspace.py`, `scripts/unattended_report.py`; `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:107`; `src/superclaude/output-styles/pragmatic.md:318-323`; `src/superclaude/hooks/scripts/pragmatic-subagent.js`; `src/superclaude/hooks/hooks.json:159-180`
- **Est. time:** Tier A 3 minutes. Tier B 5 minutes. Tier C cheap checks (steps 5 to 8 and 11): 30 to 55 minutes. Tier C long run (steps 9 and 10): 45 to 120 minutes. The Tier C times are estimates (UNVERIFIED): they depend on the number of plan phases, review rounds and your model.
- **What needs what:** Tier A and B need only `node`, `jq`, `git` and `uv`; no GitHub, no model call, no Orca, no Coder workspace. Tier C needs the `claude` CLI and a login; every step uses model tokens, steps 9 and 10 use many (they start many subagents). No step touches GitHub. Archive in step 10 needs Linux. All Tier C expected results are derived from the command, skill and reference text; none was run in a Claude session for this guide, so judge them on files on disk and the fixed strings, not on Claude's wording.

## Preconditions

- `superclaude` 6.4.0 installed (`superclaude install` done). `superclaude --version` prints `SuperClaude, version 6.4.0`; `superclaude install --list` showing `Commands: 41 available` (and `Skills: 33 available`) matches the tag (writer's run of `install --list` in a throwaway home printed `Commands: 41 available, 0 installed`). The install puts the hook scripts in `~/.claude/hooks/`, merges their registrations into `~/.claude/settings.json` and copies `pragmatic.md` to `~/.claude/output-styles/`.
- A plain `superclaude install` keeps an existing output style and existing core files (`src/superclaude/cli/install_core.py:75-77`). If step 1 finds your `pragmatic.md` without the lines listed there, it predates this build: refresh with `superclaude install --force` (it saves a differing file next to itself as `<name>.bak.<UTC time>`, and it overwrites every file it ships) or `superclaude update`, or record "older install" and stop at step 1.
- `node` and `jq` on `PATH` (the Pragmatic subagent hook is a Node script, `hooks.json:173`; the Bash-policy subagent hook needs `jq`), `git`, `uv` (the archive helper runs as `uv run --no-project python`, `managed-workspace.md:54`), and for Tier C the `claude` CLI with a login.
- Linux for step 10's archive check. On macOS or any other system the archive is refused on purpose; step 10 gives that expected result too (`HOW-WE-WORK.md:17`).
- `/tmp/ic-d05` and `/tmp/ic-d05-emptyhome` do not exist. Every file this guide creates is under `/tmp/ic-d05`, plus the one empty folder of step 2 which the step removes again. No step edits your real `~/.claude`. The Tier C sessions still write there in ways no step controls: Claude Code saves each session's history, the hooks that `superclaude install` registers write state and log files under `~/.claude/state/` and `~/.claude/logs/`, and each subagent start adds a counter file under `~/.claude/state/`.
- The Tier C sessions are started with `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` so the codegraph session-start hook does not index the fixture (the fixture ignores `.codegraph/` anyway). Without codegraph, `/sc:impact` falls back to Grep and the guide still passes (`src/superclaude/commands/impact.md:13`).

## What you're verifying

- Every subagent starts with an injected block whose first line is `PRAGMATIC MODE ACTIVE` and which is the helper version of the Pragmatic style (`pragmatic-helper.md`, at most 9,600 characters). The review rules (grade findings blocking or minor, minor never fails a review, at most 3 fix cycles (4 reviews) then escalate, `/sc:implement` keeps its own severity model) are in the full `pragmatic.md` that main sessions load through the `outputStyle` setting; the helper version does not carry them.
- `/sc:troubleshoot --fix` offers the plan route (`sc:workflow`, then you run `/sc:implement`) at standard and at deep depth, with no `task-builder` route; `--depth quick --fix` stops; nothing is edited before you accept.
- `/sc:brainstorm --handoff task` stops with a message naming the replacement.
- `/sc:workflow "<feature>" --depth standard --handoff none` writes one package `.dev/tasks/to-do/<id>/` with `<id>.md`, `source.md` and `return-contract.yaml`, prints the plan path and the advisory check result, and changes no product file.
- `/sc:implement <plan path>` writes `progress.md` in the package, warns before a rename, ends with a fresh `FINAL: pass` review, and moves the package to `.dev/tasks/done/<id>/` (Linux) or reports archive-blocked (other systems).
- The plan route's repair order: blocking findings first (at most 2 fix cycles), then one Medium-only pass and a final review, and never a repair for a Note finding (checked on the routing rule in Step 3a).
- `/sc:implement --unattended` refuses a request that lacks its flags or a passing plan review, writes one `return-contract.yaml` in the report folder and nothing else (Steps 3b and 11).

---

## Steps

### Tier A: free checks (read-only) `[FREE]`

#### Step 1: The Pragmatic subagent hook and the review-cap rules

**Do:**

```bash
superclaude --version
node ~/.claude/hooks/pragmatic-subagent.js </dev/null | jq -r '.hookSpecificOutput.hookEventName, (.hookSpecificOutput.additionalContext | split("\n")[0:3][])'
grep -n -o -e 'Grade every review finding as blocking or minor' -e 'Minor findings never fail a review' -e 'at most 3 fix cycles (4 reviews)' -e 'defines its own severity model' -e 'On a CRITICAL / IMPORTANT / MINOR scale' -e 'follow-up candidates' ~/.claude/output-styles/pragmatic.md
jq -r '.hooks.SubagentStart[].hooks[].command' ~/.claude/settings.json | grep -E 'freshness-subagent-start|pragmatic-subagent'
```

**Expected result:**
- `SuperClaude, version 6.4.0`.
- Four lines: `SubagentStart`, `PRAGMATIC MODE ACTIVE`, an empty line, `### REQUIRED RESPONSE STYLE. MANDATORY`. The script reads `~/.claude/output-styles/pragmatic-helper.md` (the helper version generated from marked sections of `pragmatic.md`, at most 9,600 characters), strips its front matter and puts `PRAGMATIC MODE ACTIVE` and a blank line in front. The `grep` below reads the full `pragmatic.md`, which main sessions load.
- Six lines, in this order, numbered `318:` to `323:`: `318:Grade every review finding as blocking or minor`, `319:Minor findings never fail a review`, `320:at most 3 fix cycles (4 reviews)`, `321:defines its own severity model`, `322:On a CRITICAL / IMPORTANT / MINOR scale`, `323:follow-up candidates`. In words: findings are graded blocking or minor; minor findings never fail a review; a review loop runs at most 3 fix cycles (4 reviews) and then escalates to you (the rule text adds: never run a fifth review and never pass open blocking findings); a protocol with its own severity model, such as `/sc:implement`, keeps it; on a CRITICAL / IMPORTANT / MINOR scale the label is information, not the grade; real but non-blocking weaknesses go to a `follow-up candidates` list. If the lines are missing or numbered differently, your copy predates this build (see Preconditions).
- Two lines: `~/.claude/hooks/freshness-subagent-start.sh` and `node "$HOME/.claude/hooks/pragmatic-subagent.js"`. Other SubagentStart hooks you or other tools added may also be registered; the `grep` hides them.

Source: `src/superclaude/hooks/scripts/pragmatic-subagent.js:7-15`; `src/superclaude/output-styles/pragmatic.md:318-323`; `src/superclaude/hooks/hooks.json:159-180`. Observed at the tag by the writer, in a throwaway home holding a copy of `src/superclaude/output-styles/pragmatic-helper.md`: the hook printed `SubagentStart`, `PRAGMATIC MODE ACTIVE`, an empty line and `### REQUIRED RESPONSE STYLE. MANDATORY`, and delivered 9,359 characters (the file is 9,486 bytes; the cap is 9,600 characters, `src/superclaude/cli/pragmatic_helper.py:20`). The `grep -n -o` over the tag's `pragmatic.md` printed the six lines above with those numbers; the helper file holds none of those rules (a case-insensitive count of `blocking`, `review loop` and `fix cycle` in it is 0). The `~/.claude/settings.json` registrations were not run (needs your real install).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 2: The hook fails loudly without the style file

**Do:**

```bash
mkdir -p /tmp/ic-d05-emptyhome && HOME=/tmp/ic-d05-emptyhome node ~/.claude/hooks/pragmatic-subagent.js </dev/null; echo "exit=$?"; rmdir /tmp/ic-d05-emptyhome
```

**Expected result:** nothing on standard output; on standard error exactly `Failed to load Pragmatic instructions from /tmp/ic-d05-emptyhome/.claude/output-styles/pragmatic-helper.md: ENOENT: no such file or directory, open '/tmp/ic-d05-emptyhome/.claude/output-styles/pragmatic-helper.md'`; then `exit=1`. The empty folder is removed again; your real `~/.claude` is neither read nor changed by this step's `HOME` setting.
Source: `src/superclaude/hooks/scripts/pragmatic-subagent.js:7,19-21`. Observed at the tag by the writer: the same script with an empty home printed exactly that message (with another temp path) and `exit=1`, and nothing on standard output.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier B: local writes under /tmp/ic-d05 `[LOCAL-WRITE]`

#### Step 3: Create the scratch repository

**Do:** (bash; keep this terminal open, Tier C uses a second one). Run the first line of the block on its own first; if it prints `remove ... first`, stop and do not run the rest (the rest would write into a folder that already holds someone's files).

```bash
[ ! -e /tmp/ic-d05 ] || { echo "remove /tmp/ic-d05 first"; false; }
umask 077
mkdir -p /tmp/ic-d05/proj/src/calc /tmp/ic-d05/proj/tests && cd /tmp/ic-d05/proj && {
git init -q .
printf '.codegraph/\n__pycache__/\n' > .gitignore
: > src/calc/__init__.py
cat > src/calc/core.py <<'EOF'
def add_nums(a, b):
    return a + b
EOF
cat > src/calc/cli.py <<'EOF'
import sys

from calc.core import add_nums


def main(argv):
    print(add_nums(int(argv[1]), int(argv[2])))


if __name__ == "__main__":
    main(sys.argv)
EOF
cat > src/calc/report.py <<'EOF'
def report_path(name):
    return Path("reports") / f"{name}.txt"


if __name__ == "__main__":
    print(report_path("daily"))
EOF
cat > tests/test_core.py <<'EOF'
from calc.core import add_nums


def test_add():
    assert add_nums(2, 3) == 5
EOF
git add -A && git -c user.name=d05 -c user.email=d05@example.invalid commit -qm fixture
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src uv run --no-project python src/calc/cli.py 2 3
PYTHONDONTWRITEBYTECODE=1 uv run --no-project python src/calc/report.py 2>&1 | tail -n 1
grep -rn add_nums src tests | wc -l
git status --porcelain
}
```

**Expected result:** `5`, then `NameError: name 'Path' is not defined` (the seeded bug for steps 5 to 7), then `5` (the uses of `add_nums` that step 10 renames), and `git status` prints nothing. `/tmp/ic-d05/proj` is a git repository with one commit (`/sc:implement` snapshots against `HEAD`).
Source: the fixture itself; Python's own `NameError` text. Observed at the tag by the writer: these exact outputs from a fixture built from the files above (in a throwaway home with `uv run --offline`).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 3a: The plan repair route: blocking first, then one Medium-only pass `[LOCAL-WRITE]` (new)

`/sc:workflow` picks a repair route after it reviews its own plan. The pick is a small read-only function, `remediate.py route`, which prints one JSON line and writes nothing. This step feeds it counts and a throwaway package, so you see the rule without a model call (skill `refs/remediation.md`, section "routing rule").

**Do:**

```bash
R=~/.claude/skills/sc-workflow-protocol/scripts/remediate.py
mkdir -p /tmp/ic-d05/rt && cd /tmp/ic-d05/rt && {
git init -q .
P=.dev/tasks/to-do/TASK-WF-demo-20260101-000000; mkdir -p "$P"; printf '# plan\n' > "$P/TASK-WF-demo-20260101-000000.md"
rt() { uv run --no-project python -I -B "$R" route "$@"; }
echo "--- first review, no blocking, 2 Medium";  rt --blocking 0 --label-high 0 --medium 2 --package "$P" --fix-cycles 0
echo "--- no blocking, no Medium";               rt --blocking 0 --label-high 0 --medium 0 --package "$P" --fix-cycles 0
echo "--- first review, 10 Medium";              rt --blocking 0 --label-high 0 --medium 10 --package "$P" --fix-cycles 0
echo "--- 2 blocking";                           rt --blocking 2 --label-high 0 --medium 2 --package "$P" --fix-cycles 0
printf 'remediation_route: surgical\nmedium_pass: used\n' > "$P/return-contract.yaml"
echo "--- Medium pass already used";             rt --blocking 0 --label-high 0 --medium 2 --package "$P" --fix-cycles 1
printf 'remediation_route: surgical\n' > "$P/return-contract.yaml"
echo "--- after a blocking repair, pass unused"; rt --blocking 0 --label-high 0 --medium 2 --package "$P" --fix-cycles 1
}
```

**Expected result:** six lines of JSON in this order, each `forced` false (the writer ran this block unchanged against the tag):

- `{"route": "medium", "forced": false}`: with no blocking finding and at least one Medium finding at a first review, the route is the one Medium-only pass.
- `{"route": "none", "forced": false}`: nothing to repair.
- `{"route": "regenerate", "forced": false}`: ten or more Medium findings at a first review regenerate the plan once.
- `{"route": "surgical", "forced": false}`: blocking findings are repaired first.
- `{"route": "none", "forced": false}`: the Medium pass is used (`medium_pass: used` in the package contract), so a second one never runs.
- `{"route": "medium", "forced": false}`: after a blocking repair has cleared, one Medium pass still runs.
- Nothing is written under `.dev` by the `route` calls (the package folder and files are the ones you made). In a real run the Medium route repairs only the findings graded `Medium:`, on a copy, and ends with one more review; Note findings are never repaired (source: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` rows R4 and R7 and the section on the Medium route; `commands/workflow.md:54,102`; `refs/return-contract.md`, fields `remediation_route`, `medium_pass`, `fix_cycles`). The six outputs were produced by the writer's run against the tag's `remediate.py`; a real run's repair and final review are UNVERIFIED (not run: needs a Claude session).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 3b: The `/sc:implement --unattended` helper: refusals, gate and contract `[LOCAL-WRITE]` (new)

A coordinator that dispatches `/sc:implement --unattended` relies on one helper script, `unattended_report.py`, to read the argument line, check the report folder, check the plan review and write the one `return-contract.yaml`. Its subcommands are plain Python and run without a model (source: `src/superclaude/commands/implement.md:99-111`; `refs/unattended.md` sections 1, 2, 4, 5). The "gate" subcommand needs a real review report to pass; this step only exercises its refusals and the waiver, because a passing report comes from the `/sc:spec-panel-stoprule` review loop (UNVERIFIED here, see Step 11).

**Do:**

```bash
U=~/.claude/skills/sc-implement-protocol/scripts/unattended_report.py
mkdir -p /tmp/ic-d05/un && cd /tmp/ic-d05/un && {
git init -q . && printf '# plan\n\n## Task 1: x\n\nAC: y\n' > plan.md && printf 'not a review\n' > rep.md
git add plan.md && git -c user.name=d05 -c user.email=d05@example.invalid commit -qm plan
h() { uv run --no-project python -I -B "$U" "$@"; echo "exit=$?"; }
echo "--- parse: good line";           h parse -- "--unattended --report-dir .dev/r1 --plan-review rep.md plan.md"
echo "--- parse: --report-dir alone";  h parse -- "--report-dir .dev/r1 plan.md"
echo "--- parse: waiver alone";        h parse -- "--waive-plan-review plan.md"
echo "--- parse: waiver and report";   h parse -- "--unattended --report-dir .dev/r1 --waive-plan-review --plan-review r.md plan.md"
echo "--- parse: --force";             h parse -- "--unattended --report-dir .dev/r1 --force plan.md"
echo "--- check-dir: outside .dev";    h check-dir --report-dir /tmp/ic-d05/out
echo "--- check-dir: inside .dev";     h check-dir --report-dir .dev/r1
echo "--- check-dir: inside .dev/tasks"; h check-dir --report-dir .dev/tasks/r1
echo "--- gate: no report";            h gate --plan plan.md
echo "--- gate: unreadable report";    h gate --report nofile.md --plan plan.md
echo "--- gate: not a review report";  h gate --report rep.md --plan plan.md
echo "--- gate: waiver";               h gate --plan plan.md --waive-plan-review
echo "--- gate: waiver plus report";   h gate --report rep.md --plan plan.md --waive-plan-review
echo "--- write: --plan-only";         h write --report-dir .dev/r1 --root . --stop none --command "/sc:implement --unattended --report-dir .dev/r1 --plan-only plan.md" --plan plan.md --tasks-total 1 --mode legacy-file --final-review n/a --archive n/a --plan-only
cat .dev/r1/return-contract.yaml
echo "--- write: gate refusal";        h write --report-dir .dev/r2 --root . --stop E-PLAN-NOT-REVIEWED --reason no-report --command "/sc:implement --unattended --report-dir .dev/r2 plan.md" --plan plan.md --tasks-total 1 --mode legacy-file --final-review not-run --archive n/a
grep -E '^(worker_status|reason):|stop_code|final_review' .dev/r2/return-contract.yaml
echo "--- write: second time, same folder"; h write --report-dir .dev/r2 --root . --stop E-PLAN-NOT-REVIEWED --reason no-report --command x --plan plan.md --tasks-total 1 --mode legacy-file --final-review not-run --archive n/a
git status --short; sha256sum plan.md | cut -c1-12
}
```

**Expected result:** (all outputs were produced by the writer's run against the tag's helper in a throwaway home; exit codes are part of the output)

- parse, good line: one JSON object with `"unattended": true`, `"report_dir": ".dev/r1"`, `"report_dir_count": 1`, `"plan_review": "rep.md"`, `"plan_only": false`, `"waive_plan_review": false`, `"source": ["plan.md"]`, `"rest": []`; `exit=0`.
- parse, `--report-dir` alone: the same object with `"unattended": false` and `"refusal": "--report-dir, --plan-review and --plan-only need --unattended"`; `exit=2`.
- parse, waiver alone: `"refusal": "--waive-plan-review needs --unattended"`; `exit=2`.
- parse, waiver and report: `"refusal": "--waive-plan-review and --plan-review cannot be given together"`, `"stop_code": "E-PLAN-NOT-REVIEWED"`, `"reason": "waiver-conflict"`; `exit=2`.
- parse, `--force`: `"refusal": "--force is refused: the protocol never continues past a non-compliant verdict without a recorded Ruling"`, `"stop_code": "E-NO-RULING"`; `exit=2`.
- check-dir, outside `.dev`: `unusable report directory: it is outside <checkout>/.dev/`, `exit=2`. Inside `.dev/r1`: `OK`, `exit=0`, and the folder is not created by the check. Inside `.dev/tasks/r1`: `unusable report directory: it is inside .dev/implement/ or .dev/tasks/`, `exit=2`.
- gate, no report: `{"ok": false, "status": "failed", "reason": "no-report", ...}`, `exit=2`. An unreadable report gives `"reason": "unreadable"`; a file that is not a review report gives `"reason": "not-stoprule"`; both `exit=2`.
- gate, waiver: `{"ok": true, "status": "ok", "reason": "waived", ..., "spec12": "e382b56b95b6", ..., "waived": true}`, `exit=0` (the last command of this step prints the same twelve characters: the first 12 of the plan's SHA-256). Waiver plus report: `"reason": "waiver-conflict"`, `exit=2`.
- write, `--plan-only`: `{"contract": ".dev/r1/return-contract.yaml", "worker_status": "succeeded", "reason": null, "tasks_total": 1, "tasks_complete": 0}`, `exit=0`. The file has `worker_contract_version: "1"`, `report_path: null`, `artifacts: []`, `staging: "deferred"`, `plan_only: true`, `preflight: "ready-gate-not-checked"` and a `preflight_note` saying that is not permission to build.
- write, gate refusal: `worker_status` `failed`, `reason: "E-PLAN-NOT-REVIEWED reason=no-report"`, `stop_code: "E-PLAN-NOT-REVIEWED"`, `final_review: "not-run"`. Second write to the same folder: `write refused: return-contract.yaml already exists in the report directory`, `exit=2`.
- `git status --short` prints `?? .dev/` and `?? rep.md` (`rep.md` is the file you made; the helper wrote only under `.dev/`); no ledger, no `.dev/implement/` and no product file exists.

Source: `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` (subcommands `parse`, `check-dir`, `gate`, `write`); `refs/unattended.md` sections 1 to 5; `commands/implement.md:104-109`. A passing `gate` result and the model-driven run are UNVERIFIED (not run: needs a review report from the stoprule loop and a Claude session).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier C: interactive Claude Code sessions `[CLAUDE-SESSION]`

Run these in a second terminal, starting each session with `cd /tmp/ic-d05/proj && SUPERCLAUDE_CODEGRAPH_AUTOINIT=0 claude`. Type each `/sc:` line at the Claude Code prompt exactly as shown and allow the tool calls it asks about inside `/tmp/ic-d05/proj`. Steps 4 to 8 are cheap checks; steps 9 and 10 start many subagents and take tens of minutes to hours (`[API-LONG]`).

#### Step 4: A subagent receives the Pragmatic block

**Do:**

```bash
cd /tmp/ic-d05/proj && SUPERCLAUDE_CODEGRAPH_AUTOINIT=0 claude
```

```text
Use the Agent tool to start one general-purpose subagent. Its only job: for each block of additional context that its SubagentStart hooks injected, reply with the first line of that block, quoted exactly, and nothing else. Show me the subagent's reply word for word.
/exit
```

**Expected result:** the subagent reports a block whose first line is exactly `PRAGMATIC MODE ACTIVE`. It may also report a block whose first line is `# Bash Inspection Batching Policy` (the first SubagentStart hook injects it when `jq` is present and the file is readable) and blocks from other hooks or plugins you have installed, so the Pragmatic block need not be the first. UNVERIFIED (not run: needs a Claude session): the reply is the model's own report of its context; step 1 is the mechanical check of the same text. FAIL if no block starts with `PRAGMATIC MODE ACTIVE`.
Source: `src/superclaude/hooks/scripts/pragmatic-subagent.js:15`; registration `src/superclaude/hooks/hooks.json:159-180`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 5: `/sc:troubleshoot --fix` offers the plan route

**Do:**

```bash
cd /tmp/ic-d05/proj && SUPERCLAUDE_CODEGRAPH_AUTOINIT=0 claude
```

```text
/sc:troubleshoot "NameError: name 'Path' is not defined when running uv run --no-project python src/calc/report.py" --type bug --fix
```

When the offer appears, answer `no`. Keep the session open for step 6. Then, in the first terminal:

```bash
cd /tmp/ic-d05/proj && ls -d .dev/troubleshoot/*/ && ls .dev/troubleshoot/*/REPORT.md
ls .dev/tasks/to-do 2>&1
git status --porcelain -- src tests
```

**Expected result:**
- Diagnosis first: a report under `.dev/troubleshoot/<slug>-<timestamp>/REPORT.md`. Tier 1 should diagnose the missing `from pathlib import Path` in `src/calc/report.py`.
- When the report status is `success`, the offer is printed from a fixed template. Its first line is `Tier 3 remediation chain is available for this fix.`; then "The chain will:" with four numbered steps (build a phased tasklist package from the report via `/sc:workflow`, which runs its own advisory `/sc:reflect --mode pre`; show the pre-review result and ask refactor vs proceed; stop and show the literal `/sc:implement <pkg>/<id>.md` command; after you run it, run `/sc:reflect --mode post`); then "Fix to be applied:", "Files that will change:", the line `Pipeline hardening verdict: <pass | blocked | advisory | not_applicable>   (waiver_status: <none | latched>)`; and the last line `Proceed with sc:workflow?  [yes / no]`. There is no `task-builder`, no MDTM step list and no `Route:` line.
- After `no`: `Tier 3 declined — report at <path>`. The shell checks show the report, `ls: cannot access '.dev/tasks/to-do': No such file or directory` (no plan package was built) and nothing from `git status`: no code changed.
- If the report status is `partial` or another non-success value, no offer appears. Record that as inconclusive, not as a routing failure, and repeat the step with `--scope src/calc/report.py` added.

Source: one route, keyed on `--fix` alone `src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md:5-13`; offer template `remediation-handoff.md:25-49`; decision matrix (`no` text) `:55-59`; default report folder `src/superclaude/commands/troubleshoot.md:56`; the `--fix` text `troubleshoot.md:54`; diagnosis first and "Will Not apply code changes without `--fix` AND explicit user confirmation" `troubleshoot.md:197`; level 3 for an ordinary fix `src/superclaude/core/HOW-WE-WORK.md:122-129`. Derived, not run (UNVERIFIED: needs a Claude session).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 6: `--fix --depth deep` offers the same plan route

**Do:** in the step 5 session (Tier 2 is forced, so this costs more: about 15 to 60 thousand extra tokens and 4 to 15 extra minutes, `troubleshoot.md:78`):

```text
/sc:troubleshoot "NameError: name 'Path' is not defined when running uv run --no-project python src/calc/report.py" --type bug --depth deep --fix --scope src/calc/report.py
```

Answer `no` to the offer, then `/exit`. In the first terminal: `cd /tmp/ic-d05/proj && ls .dev/tasks 2>&1; git status --porcelain -- src tests`.

**Expected result:** a second report folder under `.dev/troubleshoot/`; the offer is the same as in step 5 and ends `Proceed with sc:workflow?  [yes / no]`. There is no `task-builder` offer at deep depth (the old deep route was removed), and no `Route: mdtm` line. After `no`: `Tier 3 declined — report at <path>`, no `.dev/tasks` folder (the `ls` reports it missing) and no code change.
Source: "There is one route, at every depth (an auto-escalation to Tier 2 does not change it either)" `remediation-handoff.md:7`; `--depth deep` only sets the review depth `HOW-WE-WORK.md:123`; the removal of the old route is stated in `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:586`. Derived, not run (UNVERIFIED: needs a Claude session).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 7: `--depth quick --fix` stops

**Do:** in a session in the fixture:

```text
/sc:troubleshoot "report.py fails with NameError" --depth quick --fix
```

**Expected result:** a stop before any diagnosis, naming the conflict between `--depth quick` and `--fix`; no report folder is created and no offer is shown. (The exact stop wording is not fixed in the text: judge on "stops, names the two flags, writes nothing".)
Source: `src/superclaude/commands/troubleshoot.md:51` ("`quick` with `--fix` is a STOP"); stop conditions `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:183`; `remediation-handoff.md:7`. Derived, not run (UNVERIFIED: needs a Claude session).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 8: `/sc:brainstorm --handoff task` is refused

**Do:** in a session in the fixture:

```text
/sc:brainstorm "add a logout button to the calc report" --handoff task
```

**Expected result:** a stop with this message: `--handoff task was removed in 6.1.0. Use --handoff design or none; once the brainstorm has written merged-requirements.md, plan from it with /sc:workflow @<output>/merged-requirements.md.` No question dialogue starts and no folder is created under `.dev/brainstorms/` (the check runs before the output folder is created). The accepted values are `none` and `design`.
Source: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:107` (the message; the check is step 7 of Wave 0, the output folder is step 8, `:108`); option table `src/superclaude/commands/brainstorm.md:61`. Derived, not run (UNVERIFIED: needs a Claude session). The message text itself says "6.1.0": it is the product's own wording and is quoted as it is.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 9: `/sc:workflow` writes a checked plan package `[API-LONG]`

**Do:**

```bash
cd /tmp/ic-d05/proj && SUPERCLAUDE_CODEGRAPH_AUTOINIT=0 claude
```

```text
/sc:workflow "Rename the function add_nums to add_numbers in src/calc/core.py and update every use in src/calc/cli.py and tests/test_core.py. Why: the name should say what it adds. Done when grep -rn add_nums src tests prints nothing and PYTHONPATH=src uv run --no-project python src/calc/cli.py 2 3 prints 5." --depth standard --handoff none
```

Keep the session open for step 10. When Claude prints the plan path, check the package in the first terminal:

```bash
cd /tmp/ic-d05/proj && ls -d .dev/tasks/to-do/*/
ID=$(basename "$(ls -d .dev/tasks/to-do/TASK-WF-* | head -n 1)"); echo "$ID" > /tmp/ic-d05/id; echo "$ID"
ls ".dev/tasks/to-do/$ID"
sed -n '1,12p' ".dev/tasks/to-do/$ID/$ID.md"
grep -c '^## Task [0-9]' ".dev/tasks/to-do/$ID/$ID.md"
grep -E '^(contract_version|status|slug|plan_path|handoff_action|reflect_status|reflect_report_path|remediation_route|medium_pass|fix_cycles):' ".dev/tasks/to-do/$ID/return-contract.yaml"
git status --porcelain -- src tests
```

**Expected result:** UNVERIFIED (not run: needs a Claude Code session).
- In chat: the plan path `.dev/tasks/to-do/<id>/<id>.md` and the advisory check result (`reflect_status` and its report path).
- One package in `to-do/`. Its id matches `TASK-WF-<subject>-<YYYYMMDD>-<HHMMSS>` (time in UTC), and for this prompt the subject is `renameTheFunctio` (the first words in lower camelCase, cut to 16 characters). If the review found blocking problems, the workflow repairs the plan on a copy and places it as a new package, archiving the one it replaced (at most 2 fix cycles; a plan is regenerated only after its first review). Once no blocking finding is open, Medium findings get one Medium-only pass on a copy and one final review (route `medium`); Note findings are never repaired. Each repair places a new package, so the id you use is the one printed last, and the replaced packages sit under `.dev/tasks/archive/` (for example when the printed result mentions a repair or `supersedes`).
- The package holds `<id>.md`, `source.md` and `return-contract.yaml` (it may hold other files, such as an `artifacts` folder). The plan front matter has `schema: workflow-plan/1.2`, `slug: <id>` and `source: ./source.md`; the plan has at least one `## Task N:` heading; standard depth caps the plan at 4 to 8 phases.
- The contract shows `contract_version: "1.1"`, `status: success`, `slug: <id>`, `plan_path: ./<id>.md`, `handoff_action: none`, a `reflect_status` of `success`, `partial`, `failed` or `skipped`, and a `reflect_report_path` (an absolute path, or `null` when reflect was skipped or failed). Only a plan that was repaired also carries `remediation_route` (`surgical`, `regenerate` or `medium`), `fix_cycles` (0 to 2) and, once the one Medium pass ran, `medium_pass: used`; a plan that passed its review has none of the three, so the extra `grep` names print nothing for it.
- `git status -- src tests` prints nothing: `/sc:workflow` plans only and writes no product code.

Source: id and subject rule `src/superclaude/skills/sc-workflow-protocol/refs/input-parse.md:24-26`; package files `input-parse.md:44`; front matter and `## Task N:` headings `src/superclaude/skills/sc-workflow-protocol/SKILL.md:73,75`; depth caps `SKILL.md:68`; contract fields `refs/return-contract.md:5-34` (the three remediation fields are the additive ones); advisory pre-review `src/superclaude/commands/workflow.md:53` and section "Wave 4 — Reflect" of `SKILL.md`; repair order and the Medium pass `workflow.md:54,102`, "Wave 4R" of `SKILL.md`, `refs/remediation.md` (routing rule R1 to R7); archive of a replaced package `HOW-WE-WORK.md:17`; plan only `workflow.md:102` ("Will Not: mutate product code"). Derived, not run (UNVERIFIED: needs a Claude session and model use). I worked out the subject `renameTheFunctio` by applying the rule at `input-parse.md:24` to the first words of the prompt.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 10: `/sc:implement` runs the plan, warns before the rename, reviews and archives `[API-LONG]`

**Do:** in the step 9 session, with `<id>` from `/tmp/ic-d05/id`:

```text
/sc:implement .dev/tasks/to-do/<id>/<id>.md
```

Wait until it finishes (it may take an hour or more), then `/exit`. In the first terminal:

```bash
cd /tmp/ic-d05/proj && ID=$(cat /tmp/ic-d05/id)
ls -d ".dev/tasks/to-do/$ID" ".dev/tasks/done/$ID" 2>&1
P=".dev/tasks/done/$ID/progress.md"; [ -f "$P" ] || P=".dev/tasks/to-do/$ID/progress.md"
sed -n '1,2p' "$P" | cut -c1-100
grep -E '^T[0-9A-Za-z.-]+: (start|complete|blocked|halt)' "$P" | cut -c1-70
tail -n 2 "$P" | cut -c1-100
ls "$(dirname "$P")"/impact/*/
grep -rn add_nums src tests; PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src uv run --no-project python src/calc/cli.py 2 3
```

**Expected result:** UNVERIFIED (not run: needs a Claude Code session).
- During the run, before the edit that renames `add_nums`, Claude prints one warning line with the production and test dependent counts from `/sc:impact` (the wording of that line is not fixed: UNVERIFIED); it never adds files or changes a verdict.
- **On Linux:** `ls` reports `No such file or directory` for the `to-do` path and lists the `done` path: the package moved. The run prints the actual `done/` path.
- `progress.md` line 1 is `# implement ledger — source: ./<id>.md — created: <YYYY-MM-DDTHH:MM:SSZ>` and line 2 is `PLAN: sha256=<64 hex> source_sha256=<64 hex>`.
- For every `## Task N:` of the plan: one `TN: start sha=<40 hex>` line and a latest `TN: complete verdict=compliant ...` line (a non-compliant `complete` is valid only after a `TN: Ruling:` line you approved).
- The last two lines are `FINAL: pass evidence=... state=<64 hex>` and `ARCHIVE: start id=<id> token=<hex>`: a fresh independent review ran before the move.
- The `impact` listing shows a folder per rename task (for example `impact/T1/`) holding `impact.md` and `return-contract.yaml`; a second `<task>-tests` folder may appear from the optional advisory test list. The `grep` prints nothing and the CLI prints `5`: the plan's done-when holds.
- **On macOS or another non-Linux system:** the package stays in `.dev/tasks/to-do/<id>/`, the run reports `archive-blocked` with the helper's `E-ARCHIVE-PLATFORM` (`archiving needs Linux renameat2; no fallback`), and the ledger ends with the `FINAL:` line. That is the expected PASS; never move the folder by hand.
- FAIL if any task's latest record is `blocked` or `halt` without your Ruling, if the package exists in both `to-do/` and `done/`, or if the package moved while `FINAL` is not `pass`.

Source: ledger line formats `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:18,24,34,38,57,60,256-261` (the worked example at `:256-261` has the header, `PLAN:`, `start`, `FINAL: pass` and `ARCHIVE: start` lines); `FINAL` must be the last record before the helper's `ARCHIVE:` line `ledger.md:250`; archive gate and move `refs/managed-workspace.md:46-72`; the rename warning `src/superclaude/skills/sc-implement-protocol/SKILL.md:142-148` (step Q1 EXEC) and output folder `<package>/impact/<task-id>`; the helper `scripts/archive_workspace.py:88-93` (Linux only, `E-ARCHIVE-PLATFORM`); done wording `SKILL.md:214`; `HOW-WE-WORK.md:17`. Derived, not run (UNVERIFIED: needs a Claude session, many subagents and, for the archive, Linux).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 11: `/sc:implement --unattended --plan-only` writes one contract and builds nothing `[CLAUDE-SESSION]` (new)

This is the model-driven form of Step 3b. It is the way a coordinator starts a worker, so it is for an operator; a person can still run it to see the behaviour. It needs a plan package from Step 9 (use `<id>` from `/tmp/ic-d05/id`) that is still in `.dev/tasks/to-do/`, so **run it after Step 9 and before Step 10** (Step 10 moves the package to `done/` on Linux). It does not need a plan review report, because `--plan-only` makes the report optional.

**Do:** in a session started with `cd /tmp/ic-d05/proj && SUPERCLAUDE_CODEGRAPH_AUTOINIT=0 claude`:

```text
/sc:implement --unattended --report-dir .dev/d05-report --plan-only .dev/tasks/to-do/<id>/<id>.md
```

`/exit`, then in the first terminal:

```bash
cd /tmp/ic-d05/proj && ID=$(cat /tmp/ic-d05/id)
ls .dev/d05-report; ls .dev/implement 2>&1; ls ".dev/tasks/to-do/$ID"
grep -E '^(worker_status|report_path|reason):|plan_only|preflight|staging|stop_code' .dev/d05-report/return-contract.yaml
git status --porcelain -- src tests
```

**Expected result:** UNVERIFIED (not run: needs a Claude Code session).

- `ls .dev/d05-report` prints `return-contract.yaml` and nothing else. `ls .dev/implement` reports `No such file or directory`: a `--plan-only` run opens no ledger and creates no `.dev/implement/` folder. The package still holds `<id>.md`, `source.md` and `return-contract.yaml` (no `progress.md` was added). `git status` prints nothing for `src` and `tests`.
- The contract has `worker_status: "succeeded"`, `report_path: null`, `plan_only: true`, `staging: "deferred"` and `preflight: "ready-gate-not-checked"`, and `stop_code: null`. `ready-gate-not-checked` is not permission to build: a real run still needs a passing `--plan-review` or the coordinator's `--waive-plan-review`. In chat the run prints the path of `return-contract.yaml`.
- A managed plan that is not yet archived stays in `.dev/tasks/to-do/<id>/` (the preflight moves nothing).
- A run without `--plan-only` and without `--plan-review` on the same plan stops with `E-PLAN-NOT-REVIEWED` (`worker_status` `failed`, reason `no-report`) and builds nothing; run it as a second check: `/sc:implement --unattended --report-dir .dev/d05-report2 .dev/tasks/to-do/<id>/<id>.md`, then `grep -E 'worker_status|reason|stop_code' .dev/d05-report2/return-contract.yaml` shows `failed`, `E-PLAN-NOT-REVIEWED reason=no-report` and the stop code, and `ls .dev/implement` still reports the folder missing.
- The chat wording is Claude's; judge on the files and the strings above.

Source: `src/superclaude/commands/implement.md:7,65-69,99-111`; `src/superclaude/skills/sc-implement-protocol/refs/unattended.md` sections 2 (gate refusals), 4 (preflight) and 5 (`write`); the contract keys are the ones Step 3b printed from the same helper. Derived, not run (UNVERIFIED: needs a Claude session; the helper alone was run in Step 3b). The `--unattended` mode is selected by the flag alone and does not need Orca (`implement.md:103`).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

---

## Edge cases (optional)

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[CLAUDE-SESSION]` `/sc:workflow "Rename add_nums" --output /tmp/ic-d05/x` | a stop `E-LEGACY` with "`--output` removed; every plan is written to `.dev/tasks/to-do/<id>/`"; no new package folder (derived, not run) | `sc-workflow-protocol/refs/input-parse.md:14`; `workflow.md:49` | ☐ |
| `[CLAUDE-SESSION]` After step 10 on Linux, run `/sc:implement .dev/tasks/to-do/<id>/<id>.md` again (the old path) | `already archived: <actual done path>`; no task runs and no ledger line is added (derived, not run) | `sc-implement-protocol/refs/managed-workspace.md:25` | ☐ |
| `[API-LONG]` Interrupt step 10 with Esc after the first `T1: complete` line appears, then run the same `/sc:implement` command again | it continues at the first task without a `complete` line; a task that already has a `start` line gets no second one (derived, not run) | `src/superclaude/core/HOW-WE-WORK.md:17`; `sc-implement-protocol/refs/ledger.md:31` | ☐ |
| `[CLAUDE-SESSION]` Answer `yes` to the step 5 offer instead of `no` | it writes `remediation-source.md` in the report folder, builds a new `.dev/tasks/to-do/<id>/` package with `sc:workflow --depth standard --handoff none`, shows the pre-review result, and stops with the literal `/sc:implement <pkg>/<id>.md` command; `src/calc/report.py` is still unchanged (derived, not run) | `remediation-handoff.md:63-130` | ☐ |
| `[CLAUDE-SESSION]` `/sc:implement` with no argument | a stop `E-NO-SOURCE` with the usage line `Usage: /sc:implement <path-to-spec\|prd\|tasklist\|notes> \| /sc:implement <prompt>` (derived, not run) | `commands/implement.md:30-35`; `sc-implement-protocol/SKILL.md:29` | ☐ |
| `[CLAUDE-SESSION]` `/sc:implement --report-dir .dev/x <path>` (no `--unattended`) | refused before any work, in chat only: `--report-dir, --plan-review and --plan-only need --unattended`; `--waive-plan-review` alone gives `--waive-plan-review needs --unattended`. The same two texts are what Step 3b's `parse` printed (derived for the session; the helper text was run) | `commands/implement.md:104`; `refs/unattended.md` section 1 | ☐ |
| `[CLAUDE-SESSION]` `/sc:implement --unattended --report-dir .dev/x --waive-plan-review --plan-review <report> <path>` | refused: `--waive-plan-review and --plan-review cannot be given together`, stop code `E-PLAN-NOT-REVIEWED`, reason `waiver-conflict` (helper text was run; the session is derived). The waiver is only for a coordinator that passes it after the owner approved it for that issue; do not use it to get a plan through | `refs/unattended.md` sections 1 and 3 | ☐ |
| `[CLAUDE-SESSION]` `/sc:workflow` on a plan whose review lists Medium findings and no blocking finding | one Medium-only repair pass and one final review, no repair for Note findings; the new package's contract has `remediation_route: medium` and `medium_pass: used`; a second Medium pass never runs (Step 3a shows the rule; the session is derived, not run) | `commands/workflow.md:54`; `refs/remediation.md` rows R4, R7; `refs/return-contract.md` | ☐ |

## Cleanup

```bash
cd /tmp && case /tmp/ic-d05 in /tmp/ic-d05) rm -rf -- /tmp/ic-d05 ;; esac
```

This removes the scratch repository, its plan packages, ledgers, troubleshoot reports, impact reports and the id file. The Tier C sessions stay in Claude Code's own session history, and the hook state and log files they wrote under `~/.claude/state/` and `~/.claude/logs/` stay, like those of any session. No step changed your IronClaude install.

## Overall result

☐ **PASS**: capability works as documented for `6.4.0` (tag `v6.4.0`)
☐ **FAIL**: see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `v6.4.0 f06c16c616e3ad767b18319465cbd1cb9be7d78c (version 6.4.0)`
