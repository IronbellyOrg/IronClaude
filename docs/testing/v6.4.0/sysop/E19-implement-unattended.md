# Sysop E2E Test Guide: `/sc:implement --unattended` and its helper `unattended_report.py` (`v6.4.0`)

Anchor: v6.4.0 (tag `f06c16c61`)

- **Capability:** `/sc:implement --unattended` runs the implement executor with no person present, as a worker for a coordinator (the Orca session that hands out tasks). It takes one report directory (`--report-dir`), needs proof that the plan passed the stop-rule review panel (`--plan-review <report>`), and ends by writing one machine-readable file, `<report-dir>/return-contract.yaml`, whatever the outcome. `--plan-only` runs every start check and builds nothing. `--waive-plan-review` starts without a review report and is passed only by the coordinator after the owner approved the waiver for that issue. The helper script `unattended_report.py` does the checkable parts: `parse` (reads the argument line), `check-dir` (checks the report directory), `gate` (checks the review report against the plan) and `write` (writes the contract). This guide tests the helper on a plain host and lists the session steps.
- **Audience:** system operator / coordinator operator (the person who dispatches workers and reads their contracts).
- **Supersedes:** nothing. This is a new guide (the mode is new since the 6.1.0 baseline). The attended command is covered by the release catalogue row `cmd: implement` (`docs/testing/release/G02-plan-implement.md`); this guide does not repeat it.
- **Gate:** the mode is selected by the flag `--unattended` alone, as a standalone argument outside any quoted argument, and in the option prefix or after one existing file path (`src/superclaude/commands/implement.md:103`); it detects no Orca and no launch level. `--waive-plan-review` is valid only with `--unattended`, never together with `--plan-review`, and only after the owner approved the waiver for that issue (`implement.md:69,109`). The plan must carry a PASS review from `/sc:spec-panel-stoprule`, bound to the plan's current text (`implement.md:109`; `unattended_report.py:358-436`). The shared worker rules are in `~/.claude/WORKER-CONTRACT.md`.
- **Source of truth:** `src/superclaude/commands/implement.md:7,48-69,99-111`; `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` (the whole file; usage text at `:1-49`); the step-by-step run in `~/.claude/skills/sc-implement-protocol/refs/unattended.md`; real command output at the tag.
- **Est. time:** 20 minutes plain-host (steps 1 to 9); the session steps (10 to 13) are not estimated.

## Which steps need what

Steps 1 to 9 are plain-host: no Claude session, no GitHub, no Orca, no model. They run the helper script with `uv` in a throwaway HOME and a throwaway git checkout. Steps 10 to 13 run the real `/sc:implement` command and need a Claude session; they are marked `UNVERIFIED (not run: needs a Claude session ...)`. One more result cannot be produced by hand: a review report that the stop-rule verifier accepts (step 12), because the verifier is installed under `~/.claude` and checks a report that only a real review run writes.

## Preconditions

- `superclaude --version` prints `SuperClaude, version 6.4.0`; `uv`, `git`, `sha256sum`.
- The script path: in a checkout it is `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py`; installed it is `~/.claude/skills/sc-implement-protocol/scripts/unattended_report.py`. Set `S` below to the one you test.
- **Privilege/gate satisfied:** none for steps 1 to 9. Steps 10 to 13: a Claude session in a git checkout that has a plan file; the review report (step 12) comes from `/sc:spec-panel-stoprule`.
- **Safety.** The helper runs as `uv run --offline --no-project python <script> ...` under `env -i`, with a throwaway `HOME`; the only thing the helper writes is `return-contract.yaml` (steps 7 and 8); `uv` itself writes its cache under the throwaway home. Never `export HOME`. The only deletion is a guarded `rm -rf` of the throwaway folder at the end. In a throwaway HOME `uv` cannot find a Python interpreter unless told where the host's is, so the setup passes `UV_PYTHON_INSTALL_DIR` (only read).

## What you're verifying

- `parse` accepts the documented forms and refuses the documented mistakes with exit 2 and the exact text, and `--unattended` alone selects the mode.
- `check-dir` refuses every report directory the command file lists as unusable.
- `gate` never lets a build start without a passing, current review report, and never lets `--waive-plan-review` ride together with a report.
- `write` writes the contract once, atomically, and refuses to write twice; a `--plan-only` run writes a preflight contract that says it is not permission to build.

---

## Steps

### Step 1: set up

**Do:**

```bash
T=$(mktemp -d /tmp/e19.XXXXXX) && echo "T=$T"
case "$T" in /tmp/e19.*) ;; *) echo "T not under /tmp"; false ;; esac
mkdir -p "$T/home" "$T/bin"
ln -s "$(command -v uv)" "$T/bin/uv"; ln -s "$(command -v git)" "$T/bin/git"
PYDIR=${UV_PYTHON_INSTALL_DIR:-$HOME/.local/share/uv/python}
S="$PWD/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py"   # run from the repository checkout; or use the installed path
test -f "$S" && echo "script found"
git init -q "$T/co"; mkdir -p "$T/co/.dev" "$T/co/docs"
printf '# Plan\n\n- [ ] T1 something\n' > "$T/co/docs/a.md"
ur() { env -i HOME="$T/home" PATH="$T/bin" UV_PYTHON_INSTALL_DIR="$PYDIR" uv run --offline --no-project python "$S" "$@"; }
cd "$T/co"
ur --help | sed -n 1,3p
```

**Expected result:** `T=/tmp/e19.<random>`, `script found`, then the first three lines of the argparse help: `usage: unattended_report.py [-h] {parse,check-dir,gate,write} ...`, a blank line, and `Helper for the unattended mode of /sc:implement (stdlib only).` (real run at the tag; the subcommands are `unattended_report.py:1217-1251`). The next steps run from `$T/co`, because `parse` tests whether the source file exists relative to the current folder.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 2: `parse` accepts the documented forms

**Do:**

```bash
ur parse -- "--unattended --report-dir .dev/r1 --plan-only docs/a.md"; echo "exit=$?"
ur parse -- "--unattended --report-dir .dev/r1 --plan-review rep.md docs/a.md --resume"; echo "exit=$?"
ur parse -- "docs/a.md"; echo "exit=$?"
ur parse -- '--unattended --report-dir .dev/r1 "inline prompt text"'; echo "exit=$?"
```

**Expected result:** (real run; `parse_line`, `:172-234`; each prints one JSON line, all with `exit=0`)

1. `{"unattended": true, "report_dir": ".dev/r1", "report_dir_count": 1, "plan_review": null, "plan_only": true, "waive_plan_review": false, "source": ["docs/a.md"], "rest": []}`
2. The same keys with `"plan_review": "rep.md"`, `"plan_only": false` and `"rest": ["--resume"]`: after a single existing file, a trailing known option is read as an option.
3. `{"unattended": false, "report_dir": null, "report_dir_count": 0, "plan_review": null, "plan_only": false, "waive_plan_review": false, "source": ["docs/a.md"], "rest": []}`: with no `--unattended` and no new flag, nothing here applies.
4. `"source": ["inline prompt text"]`, `"unattended": true`, `exit=0`: `parse` does not classify the source. The refusal of an inline prompt (`E-NO-SOURCE`, `implement.md:108`) belongs to the executor, which step 13 covers.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 3: `parse` refusals

**Do:**

```bash
ur parse -- "--report-dir .dev/r1 docs/a.md"; echo "exit=$?"
ur parse -- "--waive-plan-review docs/a.md"; echo "exit=$?"
ur parse -- "--unattended docs/a.md"; echo "exit=$?"
ur parse -- "--unattended --report-dir .dev/r1 --report-dir .dev/r2 docs/a.md"; echo "exit=$?"
ur parse -- "--unattended --report-dir .dev/r1 --plan-review rep.md --waive-plan-review docs/a.md"; echo "exit=$?"
ur parse -- "--unattended --report-dir .dev/r1 --plan-review a.md --plan-review b.md docs/a.md"; echo "exit=$?"
ur parse -- "--unattended --report-dir .dev/r1 --force docs/a.md"; echo "exit=$?"
ur parse -- "--unattended --report-dir .dev/r1 --type x docs/a.md"; echo "exit=$?"
```

**Expected result:** (real run; each prints one JSON line with the keys of step 2 plus `refusal`, `stop_code` and `reason`; all `exit=2`; texts from `unattended_report.py:64-76`, flow `:219-233`)

| command (flags only) | `refusal` | `stop_code` / `reason` |
|---|---|---|
| `--report-dir` without `--unattended` | `--report-dir, --plan-review and --plan-only need --unattended` | `null` / `null` (chat-only refusal) |
| `--waive-plan-review` without `--unattended` | `--waive-plan-review needs --unattended` | `null` / `null` |
| `--unattended` with no `--report-dir` | `unattended mode needs exactly one report directory: --report-dir <dir>, or this command's own directory output flag` | `null` / `null` |
| two `--report-dir` | the same text; `"report_dir": null`, `"report_dir_count": 2` | `null` / `null` |
| `--plan-review` with `--waive-plan-review` | `--waive-plan-review and --plan-review cannot be given together` | `E-PLAN-NOT-REVIEWED` / `waiver-conflict` |
| two `--plan-review` | `--plan-review may be given only once` | `null` / `null`; `"plan_review": null` |
| `--force` | `--force is refused: the protocol never continues past a non-compliant verdict without a recorded Ruling` | `E-NO-RULING` / `null` |
| `--type x` | `Removed flags: --type/--framework/--safe/--with-tests. Pass a spec path.` | `E-LEGACY` / `null`; `"source": ["x", "docs/a.md"]` |

These match the "New flags", "Report directory" and "Person-mode flags" bullets of `implement.md:104-107`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 4: `check-dir`

**Do:**

```bash
for d in .dev/r1 .git/x .codegraph/x /tmp/elsewhere out .dev/../x .dev/tasks/x .dev/implement/x .claude/skills/x ""; do
  echo "--- [$d]"; ur check-dir --report-dir "$d" --root .; echo "exit=$?"
done
mkdir -p .dev/ok; echo y > .dev/ok/return-contract.yaml
ur check-dir --report-dir .dev/ok --root .; echo "exit=$?"
ln -s /tmp .dev/lnk; ur check-dir --report-dir .dev/lnk/z --root .; echo "exit=$?"
ur check-dir --report-dir .dev/r1 --root . --source docs/a.md; echo "exit=$?"
mkdir -p .dev/withsrc; cp docs/a.md .dev/withsrc/
ur check-dir --report-dir .dev/withsrc --root . --source .dev/withsrc/a.md; echo "exit=$?"
ur check-dir --report-dir .dev/r1 --root . --package .dev/r1/pkg; echo "exit=$?"
```

**Expected result:** (real run; `check_dir`, `:245-297`; the rules are `implement.md:105`)

| directory | line printed | exit |
|---|---|---|
| `.dev/r1` | `OK` | 0 |
| `.git/x` | `unusable report directory: it is inside .git/ or .codegraph/` | 2 |
| `.codegraph/x` | the same | 2 |
| `/tmp/elsewhere` | `unusable report directory: it is outside <checkout>/.dev/` | 2 |
| `out` | the same | 2 |
| `.dev/../x` | `unusable report directory: the path contains ..` | 2 |
| `.dev/tasks/x` | `unusable report directory: it is inside .dev/implement/ or .dev/tasks/` | 2 |
| `.dev/implement/x` | the same | 2 |
| `.claude/skills/x` | `unusable report directory: it is under a skills/, agents/ or commands/ folder of a .claude/ folder` | 2 |
| `""` (empty) | `unusable report directory: the directory name is empty` | 2 |
| `.dev/ok` (holds a contract) | `unusable report directory: it already holds a return-contract.yaml` | 2 |
| `.dev/lnk/z` | `unusable report directory: a path component is a symlink: <T>/co/.dev/lnk` | 2 |
| `.dev/r1` with `--source docs/a.md` | `OK` | 0 |
| `.dev/withsrc` with the source inside it | `unusable report directory: it contains, or is, the source file: .dev/withsrc/a.md` | 2 |
| `.dev/r1` with `--package .dev/r1/pkg` | `unusable report directory: it contains, or is, the package: .dev/r1/pkg` | 2 |

`check-dir` creates nothing: `.dev/r1` does not exist afterwards.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 5: `gate`, the refusals

**Do:**

```bash
ur gate --report /nonexistent/r.md --plan /nonexistent/p.md; echo "exit=$?"
ur gate --plan docs/a.md; echo "exit=$?"
printf 'hello\n' > rep-bad.md; ur gate --report rep-bad.md --plan docs/a.md; echo "exit=$?"
SPEC=$(sha256sum docs/a.md | cut -c1-12); echo "SPEC=$SPEC"
mkrep() { printf 'review notes\n\n<!-- stoprule v1 review=%s confirmed=%s spec=%s -->\nverdict: %s\n' "$1" "$2" "$SPEC" "$3" > "$4"; }
mkrep 2/4 1 FAIL rep-fail2.md;  ur gate --report rep-fail2.md --plan docs/a.md; echo "exit=$?"
mkrep 4/4 1 FAIL rep-fail4.md;  ur gate --report rep-fail4.md --plan docs/a.md | jq -r '.reason, .hint'
mkrep 5/4 0 PASS rep-over.md;   ur gate --report rep-over.md --plan docs/a.md | jq -c '[.status,.reason,.review]'
mkrep 1/4 0 PASS rep-pass.md;   ur gate --report rep-pass.md --plan docs/a.md; echo "exit=$?"
```

**Expected result:** (real run; `gate`, `:358-436`; every result is one JSON object with the keys `ok`, `status`, `reason`, `review`, `spec12`, `confirmed`, `check_exit`, `hint`, `waived`; only the changed values are named)

| command | `ok` / `status` / `reason` | exit |
|---|---|---|
| report and plan missing files | `false` / `failed` / `unreadable` | 2 |
| no `--report` | `false` / `failed` / `no-report` | 2 |
| a report with no stop-rule sentinel and verdict line | `false` / `failed` / `not-stoprule` | 2 |
| `review=2/4`, verdict FAIL | `false` / `blocked` / `fail-review-2`, `review` 2, `confirmed` 1, `hint` `Revise the plan, then run the next review; implement runs none.` | 2 |
| `review=4/4`, verdict FAIL | `blocked` / `fail-review-4`; `hint` `The loop ended with open blocking findings: read the section '## Escalation to the user' of rep-fail4.md; the owner decides, run no fifth review.` | 2 |
| `review=5/4`, verdict PASS | `failed` / `over-cap`, `review` 5 | 2 |
| `review=1/4 confirmed=0 spec=<right hash>`, verdict PASS | `false` / `failed` / `verifier-missing`, `review` 1, `spec12` equal to `$SPEC`, `confirmed` 0, `check_exit` null | 2 |

The last row is the honest result of a hand-made report: the plan hash matches, but the stop-rule verifier is looked up only under the user's installed `~/.claude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`, never in the checkout (`:327-339`), and the throwaway home has none, so the gate fails closed. With the verifier installed, a hand-made report would fail the verifier's own check (`tampered`): a passing report can only come from a real review (step 12).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 6: `gate`, the plan changed and the waiver

**Do:**

```bash
printf 'edited\n' >> docs/a.md
ur gate --report rep-pass.md --plan docs/a.md | jq -c '[.status,.reason,.spec12]'
ur gate --waive-plan-review --plan docs/a.md; echo "exit=$?"
ur gate --waive-plan-review --report rep-pass.md --plan docs/a.md | jq -c '[.ok,.status,.reason]'
ur gate --waive-plan-review --plan /nonexistent/p.md | jq -c '[.ok,.status,.reason]'
```

**Expected result:** (real run; `:366-372,409-410`)

1. `["failed","plan-changed","<12 hex of the edited plan>"]`: the report binds the plan's old text, so any edit voids it.
2. `{"ok": true, "status": "ok", "reason": "waived", "review": null, "spec12": "<12 hex>", "confirmed": null, "check_exit": null, "hint": null, "waived": true}`, `exit=0`: the waiver opens the gate by itself and runs no review (the helper trusts the caller: the rule that only the coordinator passes it, after the owner's approval, is a brief rule, not a check of this script).
3. `[false,"failed","waiver-conflict"]`.
4. `[false,"failed","plan-unreadable"]`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 7: `write`, a refusal before any plan (the contract)

**Do:**

```bash
ur write --report-dir .dev/w1 --stop E-NO-SOURCE --command '/sc:implement --unattended --report-dir .dev/w1 "inline prompt"' --root .; echo "exit=$?"
stat -c '%a %n' .dev/w1/return-contract.yaml
cat .dev/w1/return-contract.yaml
ur write --report-dir .dev/w1 --stop E-NO-SOURCE --command '/sc:implement --unattended --report-dir .dev/w1 "inline prompt"' --root .; echo "exit=$?"
```

**Expected result:** (real run; `write_contract`, `:1174-1213`)

- First call: `{"contract": ".dev/w1/return-contract.yaml", "worker_status": "failed", "reason": "E-NO-SOURCE", "tasks_total": 0, "tasks_complete": 0}` and `exit=0`. `stat` prints `644 .dev/w1/return-contract.yaml`.
- The file:

```text
worker_contract_version: "1"
worker_status: "failed"
command: "/sc:implement --unattended --report-dir .dev/w1 \"inline prompt\""
report_path: null
artifacts: []
blocked_question: null
reason: "E-NO-SOURCE"
implement:
  mode: null
  ledger_path: null
  plan_path: null
  plan_sha256: null
  plan_review: null
  tasks_total: 0
  tasks_complete: 0
  halted_task: null
  halt_reason: null
  stop_code: "E-NO-SOURCE"
  final_review: "n/a"
  archive: "n/a"
  followups:
    notes_files: []
    minor_count: 0
    safety_scan: "not-run"
  unresolved: []
  staging: "deferred"
```

- Second call: `write refused: return-contract.yaml already exists in the report directory` on standard error, `exit=2`: the contract is written once.

`staging: deferred` is the fixed value the command file names (`implement.md:106`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 8: `write --plan-only`, the preflight contract

**Do:**

```bash
ur write --report-dir .dev/w2 --stop none --command '/sc:implement --unattended --report-dir .dev/w2 --plan-only docs/a.md' --root . --plan docs/a.md --tasks-total 1 --mode legacy-file --final-review n/a --archive n/a --plan-only; echo "exit=$?"
grep -E '^(worker_status|report_path|artifacts|  plan_only|  preflight|  stop_code)' .dev/w2/return-contract.yaml
ur write --report-dir .dev/w4 --stop E-NOPE --command 'x' --root .; echo "exit=$?"; ls .dev/w4 2>&1 | head -1
```

**Expected result:** (real run; `:29-43` of the usage text, `implement.md:106,109`) First call: `{"contract": ".dev/w2/return-contract.yaml", "worker_status": "succeeded", "reason": null, "tasks_total": 1, "tasks_complete": 0}`, `exit=0`. The `grep` prints `worker_status: "succeeded"`, `report_path: null`, `artifacts: []`, `  stop_code: null`, `  plan_only: true`, `  preflight: "ready-gate-not-checked"`. The full file also holds `preflight_note: "ready-gate-not-checked is not permission to build: a real run still needs a passing --plan-review, or the coordinator's --waive-plan-review"`, and `plan_sha256` of the plan's current text. A `--plan-only` run without a review report ends `ready-gate-not-checked`, which is not permission to build (`implement.md:109`). Third call: `write refused: missing --plan, --tasks-total, --mode, --final-review, --archive` on standard error, `exit=2`, and `ls` prints `ls: cannot access '.dev/w4': No such file or directory` (nothing written: an unknown stop code is not accepted as a pre-plan stop).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 9: the helper wrote nothing else

**Do:**

```bash
find "$T/home" -type f -not -path "$T/home/.cache/uv/*" | wc -l
find .dev -name return-contract.yaml | sort
git status --short | head
```

**Expected result:** (real run) `0` (the only files under the throwaway home are `uv`'s own cache, `.cache/uv/...`, 6 files in the writer's run, which the `find` leaves out); then `.dev/ok/return-contract.yaml` (the file you made by hand in step 4), `.dev/w1/return-contract.yaml` and `.dev/w2/return-contract.yaml`; then `git status` lists `?? .dev/`, `?? docs/` and the five `?? rep-*.md` report files you made in step 5 (all untracked, all yours). The helper writes only the contract files named by `--report-dir`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 10: a real `--plan-only` run

**Do:** in a Claude session in a git checkout that has a plan file `docs/a.md` and an empty `.dev/` folder: `/sc:implement --unattended --report-dir .dev/p1 --plan-only docs/a.md`.

**Expected result:** UNVERIFIED (not run: needs a Claude session). Per the command file (`implement.md:68,106,109`): nothing is built; `.dev/p1/return-contract.yaml` is written with `report_path: null` and `artifacts: []`, and says whether a real run would start. Without `--plan-review` it ends `ready-gate-not-checked`, which is not permission to build.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 11: a run with no review report

**Do:** in the same session: `/sc:implement --unattended --report-dir .dev/p2 docs/a.md` (no `--plan-review`, no `--plan-only`, no waiver).

**Expected result:** UNVERIFIED (not run: needs a Claude session). Per the command file (`implement.md:109`): the run stops with `E-PLAN-NOT-REVIEWED` before any ledger or product write; `worker_status` is `failed` (or `blocked` when the panel's last verdict was FAIL), it builds nothing and never runs or grades a review itself; the contract is still written.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 12: a run with a real passing review

**Do:** in the same session: run `/sc:spec-panel-stoprule` on the plan until it ends `verdict: PASS`, then `/sc:implement --unattended --report-dir .dev/p3 --plan-review <the review's final report> docs/a.md`.

**Expected result:** UNVERIFIED (not run: needs a Claude session and a real review run; the writer cannot produce a report the installed verifier accepts). Per code: `gate` prints `{"ok": true, "status": "ok", "reason": "ok", "review": <n>, "spec12": "<12 hex>", "confirmed": 0, "check_exit": 0, ...}` (`unattended_report.py:436`); the run builds the tasks, writes the ledger, and ends with a contract whose `implement` block lists the tasks. Edit the plan afterwards and run again: `plan-changed`, as in step 6.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 13: inline prompt and outward actions

**Do:** `/sc:implement --unattended --report-dir .dev/p4 "add a function"` and, with a passing review, a plan whose acceptance criteria say "commit the change".

**Expected result:** UNVERIFIED (not run: needs a Claude session). Per the command file: an inline prompt as the source is refused with `E-NO-SOURCE` (`implement.md:108`) and the contract has `stop_code: "E-NO-SOURCE"`, as in step 7. Outward actions are off (`implement.md:111`): the run commits, pushes, merges, stages (including `.dev/tasks`) and calls Orca for nothing; a criterion that needs one is found unmet by the review and the normal path applies. Check with `git log` and `git status` after a run: no new commit, nothing staged by the run.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

---

## Negative / gate check

| Try this (without the privilege) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `--report-dir`, `--plan-review` or `--plan-only` without `--unattended` | refused in chat only, exit 2 (step 3) | `unattended_report.py:219-224` | ☐ |
| `--waive-plan-review` with a review report | refused, `waiver-conflict` (steps 3 and 6) | `:228-229,366-368` | ☐ |
| a build with no review report | `no-report`, never `ok` (step 5) | `:373-374` | ☐ |
| a build after the plan was edited | `plan-changed` (step 6) | `:409-410` | ☐ |
| a hand-made PASS report | `verifier-missing` or `tampered`, never `ok` (step 5) | `:411-435` | ☐ |
| a report directory outside `.dev/`, in `.git/`, or with a symlink | refused (step 4) | `:245-297` | ☐ |

## Cleanup

```bash
cd /tmp && case "$T" in /tmp/e19.*) rm -rf -- "$T" ;; *) echo "skip $T" ;; esac
```

## Overall result

☐ **PASS**: the helper parses, checks, gates and writes as above for `v6.4.0` (steps 10 to 13 stay UNVERIFIED until run in a Claude session)
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `v6.4.0 (f06c16c61)`
