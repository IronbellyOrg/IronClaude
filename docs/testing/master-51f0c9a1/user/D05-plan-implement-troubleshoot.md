# E2E Test Guide: `Plan then implement, and /sc:troubleshoot --fix` (`master 51f0c9a1`)

Anchor: 51f0c9a1 (untagged, version metadata 6.1.0)

- **Capability:** ordinary level-3 work runs as `/sc:workflow` (writes a checked plan package under `.dev/tasks/to-do/<id>/`) and then `/sc:implement` (runs the plan task by task, keeps a `progress.md` ledger, warns before a rename, and archives the finished package to `.dev/tasks/done/<id>/` on Linux). `/sc:troubleshoot --fix` offers only this plan route, at every depth; nothing is edited before you accept. `/sc:brainstorm --handoff task` is refused. Every subagent starts with the helper version of the Pragmatic style (`pragmatic-helper.md`); the review cap (at most 2 fix cycles, then escalate) is in the full `pragmatic.md` that main sessions load through the `outputStyle` setting, not in the helper version.
- **Audience:** end user
- **Supersedes:** `docs/testing/v5.0.0/user/D06-plan-implement-review-cap.md`. Changes since that guide: the second `/sc:troubleshoot --fix --depth deep` route that built a `task-builder` file is gone (one plan route at every depth, and the offer text no longer carries a `Route:` line); `/sc:brainstorm --handoff task` is now a refusal; the Pragmatic review-cap rules moved to other line numbers and gained a blocking-or-minor grading text; `/sc:workflow` now also repairs blocking review findings on a copy of the plan (at most 2 fix cycles).
- **Source of truth:** `src/superclaude/core/HOW-WE-WORK.md:17,19,118-130`; `src/superclaude/commands/troubleshoot.md:51,54,56`; `src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md:5-61`; `src/superclaude/commands/workflow.md`; `src/superclaude/skills/sc-workflow-protocol/SKILL.md` and `refs/input-parse.md`, `refs/return-contract.md`; `src/superclaude/commands/implement.md`; `src/superclaude/skills/sc-implement-protocol/SKILL.md` and `refs/ledger.md`, `refs/managed-workspace.md`, `scripts/archive_workspace.py`; `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:107`; `src/superclaude/output-styles/pragmatic.md:241-246`; `src/superclaude/hooks/scripts/pragmatic-subagent.js`; `src/superclaude/hooks/hooks.json:159-180`
- **Est. time:** Tier A 3 minutes. Tier B 2 minutes. Tier C cheap checks (steps 5 to 8): 25 to 45 minutes. Tier C long run (steps 9 and 10): 45 to 120 minutes. The Tier C times are estimates (UNVERIFIED): they depend on the number of plan phases, review rounds and your model.
- **What needs what:** Tier A and B need only `node`, `jq`, `git` and `uv`; no GitHub, no model call, no Orca, no Coder workspace. Tier C needs the `claude` CLI and a login; every step uses model tokens, steps 9 and 10 use many (they start many subagents). No step touches GitHub. Archive in step 10 needs Linux. All Tier C expected results are derived from the command, skill and reference text; none was run in a Claude session for this guide, so judge them on files on disk and the fixed strings, not on Claude's wording.

## Preconditions

- `superclaude` built from `master` at commit `51f0c9a1` and installed (`superclaude install` done). `superclaude --version` prints `SuperClaude, version 6.1.0`, but the `v6.1.0` tag prints the same; `superclaude install --list` ending its commands block with `Commands: 38 available` matches the anchor. The install puts the hook scripts in `~/.claude/hooks/`, merges their registrations into `~/.claude/settings.json` and copies `pragmatic.md` to `~/.claude/output-styles/`.
- A plain `superclaude install` keeps an existing output style and existing core files (`src/superclaude/cli/install_core.py:75-77`). If step 1 finds your `pragmatic.md` without the lines listed there, it predates this build: refresh with `superclaude install --force` (it saves a differing file next to itself as `<name>.bak.<UTC time>`, and it overwrites every file it ships) or `superclaude update`, or record "older install" and stop at step 1.
- `node` and `jq` on `PATH` (the Pragmatic subagent hook is a Node script, `hooks.json:173`; the Bash-policy subagent hook needs `jq`), `git`, `uv` (the archive helper runs as `uv run --no-project python`, `managed-workspace.md:54`), and for Tier C the `claude` CLI with a login.
- Linux for step 10's archive check. On macOS or any other system the archive is refused on purpose; step 10 gives that expected result too (`HOW-WE-WORK.md:17`).
- `/tmp/ic-d05` and `/tmp/ic-d05-emptyhome` do not exist. Every file this guide creates is under `/tmp/ic-d05`, plus the one empty folder of step 2 which the step removes again. No step edits your real `~/.claude`. The Tier C sessions still write there in ways no step controls: Claude Code saves each session's history, the hooks that `superclaude install` registers write state and log files under `~/.claude/state/` and `~/.claude/logs/`, and each subagent start adds a counter file under `~/.claude/state/`.
- The Tier C sessions are started with `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` so the codegraph session-start hook does not index the fixture (the fixture ignores `.codegraph/` anyway). Without codegraph, `/sc:impact` falls back to Grep and the guide still passes (`src/superclaude/commands/impact.md:13`).

## What you're verifying

- Every subagent starts with an injected block whose first line is `PRAGMATIC MODE ACTIVE` and which is the helper version of the Pragmatic style (`pragmatic-helper.md`, at most 9,600 characters). The review rules (grade findings blocking or minor, minor never fails a review, at most 2 fix cycles (3 reviews) then escalate, `/sc:implement` keeps its own severity model) are in the full `pragmatic.md` that main sessions load through the `outputStyle` setting; the helper version does not carry them.
- `/sc:troubleshoot --fix` offers the plan route (`sc:workflow`, then you run `/sc:implement`) at standard and at deep depth, with no `task-builder` route; `--depth quick --fix` stops; nothing is edited before you accept.
- `/sc:brainstorm --handoff task` stops with a message naming the replacement.
- `/sc:workflow "<feature>" --depth standard --handoff none` writes one package `.dev/tasks/to-do/<id>/` with `<id>.md`, `source.md` and `return-contract.yaml`, prints the plan path and the advisory check result, and changes no product file.
- `/sc:implement <plan path>` writes `progress.md` in the package, warns before a rename, ends with a fresh `FINAL: pass` review, and moves the package to `.dev/tasks/done/<id>/` (Linux) or reports archive-blocked (other systems).

---

## Steps

### Tier A: free checks (read-only) `[FREE]`

#### Step 1: The Pragmatic subagent hook and the review-cap rules

**Do:**

```bash
superclaude --version
node ~/.claude/hooks/pragmatic-subagent.js </dev/null | jq -r '.hookSpecificOutput.hookEventName, (.hookSpecificOutput.additionalContext | split("\n")[0:3][])'
grep -n -o -e 'Grade every review finding as blocking or minor' -e 'Minor findings never fail a review' -e 'at most 2 fix cycles (3 reviews)' -e 'defines its own severity model' -e 'On a CRITICAL / IMPORTANT / MINOR scale' -e 'follow-up candidates' ~/.claude/output-styles/pragmatic.md
jq -r '.hooks.SubagentStart[].hooks[].command' ~/.claude/settings.json | grep -E 'freshness-subagent-start|pragmatic-subagent'
```

**Expected result:**
- `SuperClaude, version 6.1.0`.
- Four lines: `SubagentStart`, `PRAGMATIC MODE ACTIVE`, an empty line, `### REQUIRED RESPONSE STYLE. MANDATORY`. The script reads `~/.claude/output-styles/pragmatic-helper.md` (the helper version generated from marked sections of `pragmatic.md`, at most 9,600 characters), strips its front matter and puts `PRAGMATIC MODE ACTIVE` and a blank line in front. The `grep` below reads the full `pragmatic.md`, which main sessions load.
- Six lines, in this order, numbered `241:` to `246:`: `241:Grade every review finding as blocking or minor`, `242:Minor findings never fail a review`, `243:at most 2 fix cycles (3 reviews)`, `244:defines its own severity model`, `245:On a CRITICAL / IMPORTANT / MINOR scale`, `246:follow-up candidates`. In words: findings are graded blocking or minor; minor findings never fail a review; a review loop runs at most 2 fix cycles (3 reviews) and then escalates to you; a protocol with its own severity model, such as `/sc:implement`, keeps it; on a CRITICAL / IMPORTANT / MINOR scale the label is information, not the grade; real but non-blocking weaknesses go to a `follow-up candidates` list. If the lines are missing or numbered differently, your copy predates this build (see Preconditions).
- Two lines: `~/.claude/hooks/freshness-subagent-start.sh` and `node "$HOME/.claude/hooks/pragmatic-subagent.js"`. Other SubagentStart hooks you or other tools added may also be registered; the `grep` hides them.

Source: `src/superclaude/hooks/scripts/pragmatic-subagent.js:7-15`; `src/superclaude/output-styles/pragmatic.md:241-246`; `src/superclaude/hooks/hooks.json:159-180`. Observed on the issue 1273 branch: the hook run in a throwaway home after `install_output_styles` printed `PRAGMATIC MODE ACTIVE`, an empty line and `### REQUIRED RESPONSE STYLE. MANDATORY` (9,359 characters delivered). Observed at the anchor: the `grep -n -o` over that file printed the six lines above with those numbers. The `~/.claude/settings.json` registrations were not run (needs your real install).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 2: The hook fails loudly without the style file

**Do:**

```bash
mkdir -p /tmp/ic-d05-emptyhome && HOME=/tmp/ic-d05-emptyhome node ~/.claude/hooks/pragmatic-subagent.js </dev/null; echo "exit=$?"; rmdir /tmp/ic-d05-emptyhome
```

**Expected result:** nothing on standard output; on standard error exactly `Failed to load Pragmatic instructions from /tmp/ic-d05-emptyhome/.claude/output-styles/pragmatic-helper.md: ENOENT: no such file or directory, open '/tmp/ic-d05-emptyhome/.claude/output-styles/pragmatic-helper.md'`; then `exit=1`. The empty folder is removed again; your real `~/.claude` is neither read nor changed by this step's `HOME` setting.
Source: `src/superclaude/hooks/scripts/pragmatic-subagent.js:7,19-21`. Observed at the anchor: the same script with a home that had no style file printed the same message and `exit=1` (with another temp path).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier B: local writes under /tmp/ic-d05 `[LOCAL-WRITE]`

#### Step 3: Create the scratch repository

**Do:** (bash; keep this terminal open, Tier C uses a second one)

```bash
[ ! -e /tmp/ic-d05 ] || { echo "remove /tmp/ic-d05 first"; false; }
umask 077
mkdir -p /tmp/ic-d05/proj/src/calc /tmp/ic-d05/proj/tests && cd /tmp/ic-d05/proj && git init -q .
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
```

**Expected result:** `5`, then `NameError: name 'Path' is not defined` (the seeded bug for steps 5 to 7), then `5` (the uses of `add_nums` that step 10 renames), and `git status` prints nothing. `/tmp/ic-d05/proj` is a git repository with one commit (`/sc:implement` snapshots against `HEAD`).
Source: the fixture itself; Python's own `NameError` text. Observed at the anchor: these exact outputs from a fixture built from the files above.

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
grep -E '^(contract_version|status|slug|plan_path|handoff_action|reflect_status|reflect_report_path):' ".dev/tasks/to-do/$ID/return-contract.yaml"
git status --porcelain -- src tests
```

**Expected result:**
- In chat: the plan path `.dev/tasks/to-do/<id>/<id>.md` and the advisory check result (`reflect_status` and its report path).
- One package in `to-do/`. Its id matches `TASK-WF-<subject>-<YYYYMMDD>-<HHMMSS>` (time in UTC), and for this prompt the subject is `renameTheFunctio` (the first words in lower camelCase, cut to 16 characters). If the review found blocking problems, the workflow repairs the plan on a copy and places it as a new package, archiving the one it replaced: the id you use is the one printed last, and the replaced package sits under `.dev/tasks/archive/` (for example when the printed result mentions a repair or `supersedes`).
- The package holds `<id>.md`, `source.md` and `return-contract.yaml` (it may hold other files, such as an `artifacts` folder). The plan front matter has `schema: workflow-plan/1.2`, `slug: <id>` and `source: ./source.md`; the plan has at least one `## Task N:` heading; standard depth caps the plan at 4 to 8 phases.
- The contract shows `contract_version: "1.1"`, `status: success`, `slug: <id>`, `plan_path: ./<id>.md`, `handoff_action: none`, a `reflect_status` of `success`, `partial`, `failed` or `skipped`, and a `reflect_report_path` (an absolute path, or `null` when reflect was skipped or failed).
- `git status -- src tests` prints nothing: `/sc:workflow` plans only and writes no product code.

Source: id and subject rule `src/superclaude/skills/sc-workflow-protocol/refs/input-parse.md:24-26`; package files `input-parse.md:44`; front matter and `## Task N:` headings `src/superclaude/skills/sc-workflow-protocol/SKILL.md:73,75`; depth caps `SKILL.md:69`; contract fields `refs/return-contract.md:5-21`; advisory pre-review `src/superclaude/commands/workflow.md:53` and `SKILL.md:91-95`; repair and archive of a replaced package `workflow.md:54`, `SKILL.md:115`, `HOW-WE-WORK.md:17`; plan only `workflow.md:113`. Derived, not run (UNVERIFIED: needs a Claude session and model use). I worked out the subject `renameTheFunctio` by applying the rule at `input-parse.md:24` to the first words of the prompt.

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

**Expected result:**
- During the run, before the edit that renames `add_nums`, Claude prints one warning line with the production and test dependent counts from `/sc:impact` (the wording of that line is not fixed: UNVERIFIED); it never adds files or changes a verdict.
- **On Linux:** `ls` reports `No such file or directory` for the `to-do` path and lists the `done` path: the package moved. The run prints the actual `done/` path.
- `progress.md` line 1 is `# implement ledger — source: ./<id>.md — created: <YYYY-MM-DDTHH:MM:SSZ>` and line 2 is `PLAN: sha256=<64 hex> source_sha256=<64 hex>`.
- For every `## Task N:` of the plan: one `TN: start sha=<40 hex>` line and a latest `TN: complete verdict=compliant ...` line (a non-compliant `complete` is valid only after a `TN: Ruling:` line you approved).
- The last two lines are `FINAL: pass evidence=... state=<64 hex>` and `ARCHIVE: start id=<id> token=<hex>`: a fresh independent review ran before the move.
- The `impact` listing shows a folder per rename task (for example `impact/T1/`) holding `impact.md` and `return-contract.yaml`; a second `<task>-tests` folder may appear from the optional advisory test list. The `grep` prints nothing and the CLI prints `5`: the plan's done-when holds.
- **On macOS or another non-Linux system:** the package stays in `.dev/tasks/to-do/<id>/`, the run reports `archive-blocked` with the helper's `E-ARCHIVE-PLATFORM` (`archiving needs Linux renameat2; no fallback`), and the ledger ends with the `FINAL:` line. That is the expected PASS; never move the folder by hand.
- FAIL if any task's latest record is `blocked` or `halt` without your Ruling, if the package exists in both `to-do/` and `done/`, or if the package moved while `FINAL` is not `pass`.

Source: ledger line formats `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:18,24,34,38,57,60,256-261` (the worked example at `:256-261` has the header, `PLAN:`, `start`, `FINAL: pass` and `ARCHIVE: start` lines); `FINAL` must be the last record before the helper's `ARCHIVE:` line `ledger.md:250`; archive gate and move `refs/managed-workspace.md:46-72`; the rename warning `src/superclaude/skills/sc-implement-protocol/SKILL.md:139-141` and output folder `<package>/impact/<task-id>`; the helper `scripts/archive_workspace.py:88-93` (Linux only, `E-ARCHIVE-PLATFORM`); done wording `SKILL.md:211`; `HOW-WE-WORK.md:17`. Derived, not run (UNVERIFIED: needs a Claude session, many subagents and, for the archive, Linux).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

---

## Edge cases (optional)

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[CLAUDE-SESSION]` `/sc:workflow "Rename add_nums" --output /tmp/ic-d05/x` | a stop `E-LEGACY` with "`--output` removed; every plan is written to `.dev/tasks/to-do/<id>/`"; no new package folder (derived, not run) | `sc-workflow-protocol/refs/input-parse.md:14`; `workflow.md:49` | ☐ |
| `[CLAUDE-SESSION]` After step 10 on Linux, run `/sc:implement .dev/tasks/to-do/<id>/<id>.md` again (the old path) | `already archived: <actual done path>`; no task runs and no ledger line is added (derived, not run) | `sc-implement-protocol/refs/managed-workspace.md:25` | ☐ |
| `[API-LONG]` Interrupt step 10 with Esc after the first `T1: complete` line appears, then run the same `/sc:implement` command again | it continues at the first task without a `complete` line; a task that already has a `start` line gets no second one (derived, not run) | `src/superclaude/core/HOW-WE-WORK.md:17`; `sc-implement-protocol/refs/ledger.md:31` | ☐ |
| `[CLAUDE-SESSION]` Answer `yes` to the step 5 offer instead of `no` | it writes `remediation-source.md` in the report folder, builds a new `.dev/tasks/to-do/<id>/` package with `sc:workflow --depth standard --handoff none`, shows the pre-review result, and stops with the literal `/sc:implement <pkg>/<id>.md` command; `src/calc/report.py` is still unchanged (derived, not run) | `remediation-handoff.md:63-130` | ☐ |
| `[CLAUDE-SESSION]` `/sc:implement` with no argument | a stop `E-NO-SOURCE` with the usage line `Usage: /sc:implement <path-to-spec\|prd\|tasklist\|notes> \| /sc:implement <prompt>` (derived, not run) | `commands/implement.md:30-35`; `sc-implement-protocol/SKILL.md:35` | ☐ |

## Cleanup

```bash
cd /tmp && case /tmp/ic-d05 in /tmp/ic-d05) rm -rf -- /tmp/ic-d05 ;; esac
```

This removes the scratch repository, its plan packages, ledgers, troubleshoot reports, impact reports and the id file. The Tier C sessions stay in Claude Code's own session history, and the hook state and log files they wrote under `~/.claude/state/` and `~/.claude/logs/` stay, like those of any session. No step changed your IronClaude install.

## Overall result

☐ **PASS**: capability works as documented for `master 51f0c9a1` (version metadata 6.1.0)
☐ **FAIL**: see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `master 51f0c9a1 (untagged; version metadata 6.1.0)`
