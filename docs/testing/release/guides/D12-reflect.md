# E2E Test Guide — `superclaude reflect` (contract-status, run) and `/sc:reflect` (`5.0.0`)

- **Capability:** `superclaude reflect contract-status` reports whether the `/sc:pr-submit` detection contract is ready, without launching an audit; `superclaude reflect run` audits a finished MDTM task file with a Tier-2 reviewer ensemble, turns the result into a fail-closed verdict (pass 0, halted 10, degraded 11, blocked 2), writes a `reflect_post:` block into the task file's frontmatter and a `wrapper-result.yaml` sidecar; `/sc:reflect` is the interactive Claude Code command behind the same audit.
- **Audience:** end user / operator
- **Source of truth:** `src/superclaude/cli/reflect/commands.py:26-483`; `src/superclaude/cli/reflect/config.py:81-109,227-234,242-394`; `src/superclaude/cli/reflect/runner.py:136-268,313-398,453-509,538-610,643-834`; `src/superclaude/cli/reflect/ensemble.py:74-83,127-182,296-511,537-598,601-630,722-835`; `src/superclaude/cli/reflect/contract.py:138-420`; `src/superclaude/cli/reflect/models.py:26-49`; `src/superclaude/pr_submit/contract_setup/diagnosis.py:63-97`; `src/superclaude/pr_submit/detection.py:28-40`; `src/superclaude/cli/swarm/transports/openai_compat.py:149-165,237-264`; `src/superclaude/cli/swarm/commands.py:589-609`; `src/superclaude/cli/pipeline/process.py:134-166,218,231`; `src/superclaude/commands/reflect.md:10,73-80`; `src/superclaude/skills/sc-reflect-protocol/SKILL.md:87,114-120,668-676`; `superclaude reflect --help`; `superclaude reflect run --help`; `superclaude reflect contract-status --help`
- **Est. time:** `Tier A: 2 minutes. Tier B: 10 minutes (no Claude call, no proxy). Tier C: 20-60 minutes (one or two headless Claude sessions, optional proxy reviewers, one interactive session).`

## Preconditions

- IronClaude 5.0.0 installed for your user: `superclaude --version` prints `SuperClaude, version 5.0.0`.
- `git` on your `PATH`. A bash shell.
- `/tmp/d12` does not exist (`[ ! -e /tmp/d12 ] && echo OK` prints `OK`). Every file Tier B and Tier C create is under `/tmp/d12`.
- `SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE` is not set in your shell: `env | grep -c '^SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE='` prints `0`. When it is exported as `1`, every `reflect` command exits 0 without doing anything (Step 4, follow-up O8).
- Run Tier B in one terminal, in the order given: later steps use the repository and files the earlier ones create, and Step 11 needs the pass written by Step 10.
- Tier B never calls Claude or a proxy. `reflect run --transport stub` answers the three reviewer slots in-process, then starts one `claude` session for the adversarial scorer (`ensemble.py:424-440,537-553`). Tier B puts a stand-in `claude` script first on the `PATH` for single commands. The pipeline starts whatever `claude` the `PATH` finds first and sends the prompt on standard input (`process.py:134-166,218,231`), so the stand-in decides the scorer's result and each verdict rule is checked on a fixed input.
- Tier C only: the `claude` CLI on your `PATH` and logged in (Steps 17-19). Step 18 also needs proxy credentials issued by your operator: `T2ProxyUrl`, `T2ProxyKey` and at least three `T2Model0N` slots (`T2Model01`..`T2Model09`) holding three different models; the fallback reviewers need `T1ProxyUrl`, `T1ProxyKey`, `T1Model01` and `T1Model02` (`openai_compat.py:149-165`; `ensemble.py:185-198`).
- Tier C sessions use your real `~/.claude`. The headless sessions pass `--no-session-persistence`, so Claude Code saves no transcript for them (`process.py:152`), but the hooks installed in `~/.claude/settings.json` still run for every session and write `~/.claude/state/` and `~/.claude/logs/`: the freshness hooks at session start and on each prompt (`src/superclaude/hooks/hooks.json:18,49`; `src/superclaude/hooks/scripts/freshness-session-start.sh:8-9`; `freshness-user-prompt.sh:8-10`) and `auggie-flag-clear.sh` after auggie tool calls (`hooks.json:104`; `auggie-flag-clear.sh:10-12`). No step installs, registers or edits anything under `~/.claude`.

## What you're verifying

- `reflect contract-status` prints the readiness fields (`state:`, `checked_paths:`, `blocker_count:`, `next_command:`, `validation_requested:`), writes nothing without evidence, and exits 0.
- `SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE=1` makes every `reflect` subcommand print `reflect-wrapper recursion breaker: nested gate suppressed` and exit 0 before anything else runs. Only the exact value `1` does this (`commands.py:43-49,67-78`).
- `reflect run --print-command` and `--dry-run` print the composed `claude` command line and `/sc:reflect` prompt and write nothing. `--depth`, `--promote` / `--no-promote`, `--reachability` / `--no-reachability` and `--max-fix-iterations` have no effect on a real run, and a run prints a note when you type one; `--fix` prints a warning on stderr that nothing will be fixed; `--depth` accepts only `standard` and `deep`. On the current review route (every CLI run) a reviewer's regression or drift finding halts the check, but no remediation plan is written there, so `--fix` only prints a warning and nothing is fixed.
- The exit code is the verdict: `pass` 0, `halted` 10, `degraded` 11, `blocked` 2 (`models.py:38-49`; `commands.py:469-483`). Only a clean Tier-2 result with an adversarial convergence score of 0.80 or more passes; a missing or low score, a partial adversarial run or a single reviewer is `degraded`; a missing `claude`, an incomplete phase, a task file without frontmatter or a bad `--output` is `blocked`.
- Every run that gets past the configuration check, except `--print-command` and `--dry-run` (they print and return before any file is written, `runner.py:653-668`), writes `wrapper-result.yaml` in the output folder; every run that reaches the verdict writes a `reflect_post:` block into the task file, `degraded` included; `--resume` skips the audit when the task file already records a pass on the current `HEAD` and the task file text is the same and there is no other uncommitted or untracked change (untracked files in the output folder aside).
- **Observed-as-coded in 5.0.0** (record, do not mark FAIL):
  - Every `reflect run` takes the Tier-2 ensemble path: three reviewers (stub or proxy) plus one headless `/sc:adversarial` scorer session. The `/sc:reflect` prompt that `--print-command` prints is the Tier-1 prompt, which the shipped code launches only when the process class is replaced by a test double (`runner.py:538-572`).
  - The Tier-2 reviewers receive the task file text and the base commit id, not the code diff (`ensemble.py:601-630`, docstring "full git-diff materialization is a rollout refinement").
  - The ensemble contract always has `status: success`, clean deviation flags and no remediation path (`ensemble.py:787-835`; `run_adversarial_scorer` fills only the score, report path and status, `ensemble.py:514-561`). So `halted` (exit 10) cannot come out of a 5.0.0 run, and `--fix` never reaches its apply step: the loop applies a remediation only after a `halted` audit classified auto-fixable with a remediation path (`runner.py:748-793`). The plan route (`/sc:implement <remediation_plan_path>`, used whenever the contract has no `remediation_task_path`) and the MDTM route (`/task <remediation_task_path>`) exist in code (`runner.py:584-609,768-781`) but are not reachable by hand. Exit 10 and the apply step are therefore checked as code only (Step 15).
  - With the default `--transport openai_compat` and no proxy credentials, the run ends in a Python traceback and exit 1, not exit 2; the sidecar still records `blocked` / `runner-error` (Step 16).
    - Historical for 5.0.0: this was repaired after the tag (issue 564). On a build that includes the repair the same command ends with `exit=2`, a first log line `reflect: blocked (runner-error): T2 proxy env contract incomplete; missing: ...`, no traceback, and the same `verdict: blocked` / `reason: runner-error` sidecar.
- `/sc:reflect` has no `--onboard` flag; the skill's contract keeps `onboarding_ran: false` as a constant (`SKILL.md:676`).

Settings this guide does not exercise: `--tmux` (a detached tmux window that reads its exit code back from `.reflect-exitcode`, `commands.py:429-431,560-584`), `--timeout`, `--base` beyond one edge row, `--isolate-reviewers`, `--allow-single-vendor` beyond Step 18, `--max-fix-iterations` and `--tier2-fallback`. All are listed by `superclaude reflect run --help`.

---

## Steps

### Tier A — free smoke (read-only)

#### Step 1 — Version, subcommands and `run` defaults `[FREE]`

**Do:**

```bash
superclaude --version
superclaude reflect --help | sed -n '/^Commands:/,$p'
superclaude reflect run --help | grep -E -- '^  --(promote|timeout|depth|transport|reviewers|fix|max-fix-iterations) '
superclaude reflect run --help | grep -F 'pass 0 / halted 10'
```

**Expected result:**

```text
SuperClaude, version 5.0.0
Commands:
  contract-status  Report detection-contract readiness without launching...
  run              Execute the POST reflect gate for TASKLIST.
  --promote / --no-promote        Has no effect: this route never promotes the
  --timeout INTEGER               Subprocess timeout seconds (default 3600).
  --depth [standard|deep]         Has no effect: standard and deep run the
  --transport [openai_compat|stub]
  --reviewers INTEGER             Tier-2 reviewer slots; default 3; 1 is the
  --fix / --no-fix                Does nothing: nothing is fixed, because the
  --max-fix-iterations INTEGER    No effect, like --fix: nothing is applied
  fail-closed verdict code (pass 0 / halted 10 / degraded 11 / blocked 2).
```

The full help says `--depth`, `--promote` and `--reachability` have no effect, states `(default: --promote)`, `default --no-fix` and `default 2` for `--max-fix-iterations`. It shows no default for `--transport`; the code default is `openai_compat`, the live proxy (Step 16). (source: `pyproject.toml:7`; commands `commands.py:81,221`; options `commands.py:234-305`; docstring `commands.py:355-360`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

#### Step 2 — `contract-status` reports a missing contract `[FREE]`

**Do:** (from `/tmp`, which has no `.dev/pr-monitor` folder; `ls -d /tmp/.dev` must fail first)

```bash
cd /tmp && ls -d /tmp/.dev 2>/dev/null || echo "no /tmp/.dev"
superclaude reflect contract-status; echo "exit=$?"
```

**Expected result:** `no /tmp/.dev`, then:

```text
state: missing
override_present: False
override_locked: None
shipped_locked: True
checked_paths:
  - /tmp/.dev/pr-monitor/detection-contract.locked.md
  - <install dir>/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md
blocker_count: 1
blockers:
  - No local locked detection contract override exists.
next_command: superclaude reflect contract-status --repo <owner/repo> --pr <number>
validation_requested: false
exit=0
```

`<install dir>` is the `site-packages` folder of your install (for a pipx install, `~/.local/share/pipx/venvs/superclaude/lib/python3.<N>/site-packages`). The first checked path is always `<current folder>/.dev/pr-monitor/detection-contract.locked.md`. (source: fields `commands.py:150-191`; no override → `missing` `diagnosis.py:75-97`; paths `detection.py:28-40,55-63`; next command `commands.py:194-218`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

#### Step 3 — `--repo`, `--pr` and `--validate` without evidence `[FREE]`

**Do:**

```bash
cd /tmp && superclaude reflect contract-status --validate --repo IronbellyOrg/IronClaude --pr 7 | tail -4; echo "exit=${PIPESTATUS[0]}"
ls -d /tmp/.dev 2>/dev/null || echo "no /tmp/.dev"
```

**Expected result:**

```text
  - No local locked detection contract override exists.
next_command: superclaude reflect contract-status --repo IronbellyOrg/IronClaude --pr 7
validation_requested: true
validation_error: validation skipped: no evidence path is available
exit=0
no /tmp/.dev
```

The values you pass replace the placeholders in `next_command`. With no contract there is no evidence path, so `--validate` writes no report. (source: `commands.py:118-120,180-189,198-218`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

#### Step 4 — The recursion breaker silences every `reflect` command (O8) `[FREE]`

**Do:**

```bash
cd /tmp
SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE=1 superclaude reflect contract-status; echo "exit=$?"
SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE=1 superclaude reflect run /tmp/no-such-task.md; echo "exit=$?"
SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE=0 superclaude reflect run /tmp/no-such-task.md; echo "exit=$?"
```

**Expected result:**

```text
reflect-wrapper recursion breaker: nested gate suppressed
exit=0
reflect-wrapper recursion breaker: nested gate suppressed
exit=0
Usage: superclaude reflect run [OPTIONS] TASKLIST
Try 'superclaude reflect run --help' for help.

Error: Invalid value for 'TASKLIST': File '/tmp/no-such-task.md' does not exist.
exit=2
```

The breaker line goes to stderr. With the value `1` even a missing task file exits 0, because the group callback runs before Click checks the argument; any other value runs normally. The wrapper sets the variable in the Claude sessions it starts so that a nested gate stops itself; exported in your own shell, it makes a gate look like a pass (follow-up O8). (source: `commands.py:43-49,67-78`; marker passed to children `runner.py:51-56,560,606`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

#### Step 5 — `/sc:reflect` has no `--onboard` `[FREE]`

**Do:**

```bash
grep -c -- '--onboard' ~/.claude/commands/sc/reflect.md
grep -n '^onboarding_ran' ~/.claude/skills/sc-reflect-protocol/SKILL.md
```

**Expected result:**

```text
0
676:onboarding_ran: false                 # constant false since #323: the one-shot onboarding bootstrap was removed; kept for contract stability
```

The first command exits 1 (no match). The argument hint of the installed command lists no `--onboard`. (source: `src/superclaude/commands/reflect.md:10`; `src/superclaude/skills/sc-reflect-protocol/SKILL.md:676`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

### Tier B — local runs with the stub transport and a stand-in `claude` (no API call)

#### Step 6 — Create the sandbox repository, the task file and the stand-in `claude` `[LOCAL-WRITE]`

**Do:**

```bash
[ ! -e /tmp/d12 ] || echo "STOP: remove /tmp/d12 first"
mkdir -p /tmp/d12/repo /tmp/d12/stub /tmp/d12/out && cd /tmp/d12/repo
git init -q -b master . && printf 'hello\n' > app.txt && git add app.txt
git -c user.name=d12 -c user.email=d12@example.invalid commit -q -m "d12 base"
cat > TASK.md <<'EOF'
---
id: TASK-D12
status: Doing
---

# Task: say hello

- [x] Write app.txt
- [ ] Final gate: superclaude reflect run TASK.md
EOF
cat > /tmp/d12/stub/claude <<'EOF'
#!/bin/sh
# Stand-in for the claude CLI. Reads the prompt from stdin and logs it. When
# D12_SCORE is set, writes an adversarial return contract into the folder named
# by the prompt's --output, then exits with D12_STUB_EXIT (default 0).
prompt=$(cat)
printf '%s\n' "$prompt" >> /tmp/d12/stub/prompts.log
out=$(printf '%s\n' "$prompt" | sed -n 's/.* --output \([^ ]*\)$/\1/p')
if [ -n "${D12_SCORE:-}" ] && [ -n "$out" ]; then
  mkdir -p "$out/adversarial"
  printf 'return_contract:\n  status: %s\n  convergence_score: %s\n' \
    "${D12_ADV_STATUS:-success}" "$D12_SCORE" > "$out/adversarial/return-contract.yaml"
fi
exit "${D12_STUB_EXIT:-0}"
EOF
chmod +x /tmp/d12/stub/claude
PATH="/tmp/d12/stub:$PATH" command -v claude
git rev-parse HEAD
```

**Expected result:** no `STOP` line, then `/tmp/d12/stub/claude`, then the 40-character commit id. Write it down: later expected results call it `<HEAD>` and its first 12 characters `<HEAD12>`. The repository is on `master`, so the audit base (`git merge-base HEAD master`) is `<HEAD>`. The unchecked item is the gate line itself, which the phase check ignores. (source: base chain `config.py:81-109`; phase check `runner.py:313-370`; the scorer prompt ends with `--output <dir>`, `ensemble.py:582-598`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

#### Step 7 — `--print-command` prints the command and writes nothing `[LOCAL-WRITE]`

**Do:** (from `/tmp/d12/repo`; `env -u ANTHROPIC_MODEL` shows the built-in default model)

```bash
env -u ANTHROPIC_MODEL superclaude reflect run TASK.md --print-command; echo "exit=$?"
ls -A
```

**Expected result:**

```text
claude --print --verbose --no-session-persistence --max-turns 250 --output-format stream-json --model opus
/sc:reflect --mode post --diff <HEAD> --tasklist /tmp/d12/repo/TASK.md --depth standard --output /tmp/d12/repo/reflect/post/<HEAD12>
exit=0
.git
TASK.md
app.txt
```

No `reflect/` folder: print and dry-run return before any launch and skip the `.reflect-exitcode` file. The command line has no `--dangerously-skip-permissions` and no `--tools default` (reviewer profile). The prompt has no `--no-promote`, because `--promote` is the default. The default output folder is `<task folder>/reflect/post/<HEAD12>`. This prompt is the Tier-1 prompt; the shipped run path does not send it (see "What you're verifying"). (source: model `commands.py:36,364`; turns `config.py:39`; argv `runner.py:485-509`; prompt `runner.py:453-483`; print path `runner.py:655-668`; sentinel skipped `commands.py:471-474`; output default `config.py:355-361`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

#### Step 8 — `--dry-run` with `--fix --depth deep --no-promote --no-reachability` `[LOCAL-WRITE]`

**Do:**

```bash
ANTHROPIC_MODEL=my-model superclaude reflect run TASK.md --dry-run --fix --depth deep --no-promote --no-reachability; echo "exit=$?"
ls -A
```

**Expected result:**

```text
Note: --depth has no effect: standard and deep run the same review.
Note: --no-promote has no effect: this route never promotes the task.
Note: --no-reachability has no effect: this route runs no reachability check.
Warning: --fix does nothing on the current review route, which writes no remediation plan. Nothing will be fixed; the review runs as usual.
claude --print --verbose --no-session-persistence --max-turns 250 --output-format stream-json --model my-model
/sc:reflect --mode post --no-promote --no-reachability --diff <HEAD> --tasklist /tmp/d12/repo/TASK.md --depth deep --remediate --output /tmp/d12/repo/reflect/post/<HEAD12>
exit=0
.git
TASK.md
app.txt
```

`ANTHROPIC_MODEL` replaces the model; `--fix` prints `Warning: --fix does nothing on the current review route, which writes no remediation plan. Nothing will be fixed; the review runs as usual.` on stderr; `--no-promote` and `--no-reachability` are passed through; `TASK.md` is not edited. (source: `run` in `src/superclaude/cli/reflect/commands.py`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

#### Step 9 — Stub run with no scorer result: `degraded`, exit 11 `[LOCAL-WRITE]`

**Do:** (the stand-in writes no adversarial contract)

```bash
PATH="/tmp/d12/stub:$PATH" superclaude reflect run TASK.md --transport stub --output /tmp/d12/out/s9; echo "exit=$?"
ls -A /tmp/d12/out/s9; ls /tmp/d12/out/s9/t2-swarm; cat /tmp/d12/out/s9/.reflect-exitcode; echo
grep -E '^(verdict|status|tier_reached|reason|write_status|fix_iterations):' /tmp/d12/out/s9/wrapper-result.yaml
grep -E '^(contract_version|status|tier_reached|reviewer_count|t2_model_class_diversity|t2_vendor_diversity|merge_method|adversarial_convergence_score):' /tmp/d12/out/s9/return-contract.yaml
sed -n '/^reflect_post:/,/^  reason:/p' TASK.md
cut -c1-30 /tmp/d12/stub/prompts.log
```

**Expected result:**

```text
reflect: degraded (null-convergence)
  report: /tmp/d12/out/s9/t2-swarm/merged.md
  contract: /tmp/d12/out/s9/return-contract.yaml
exit=11
.reflect-exitcode
return-contract.yaml
t2-adversarial
t2-swarm
wrapper-result.yaml
done.json
merged.md
reflect-review-00-qwen-stub-00.final.md
reflect-review-00-qwen-stub-00.meta.json
reflect-review-01-deepseek-stub-01.final.md
reflect-review-01-deepseek-stub-01.meta.json
reflect-review-02-gpt-stub-02.final.md
reflect-review-02-gpt-stub-02.meta.json
return-contract.yaml
11
verdict: degraded
status: success
tier_reached: 2
reason: null-convergence
write_status: written
fix_iterations: 0
contract_version: '1.0'
status: success
tier_reached: 2
reviewer_count: 3
t2_model_class_diversity: full
t2_vendor_diversity: multi
merge_method: adversarial
adversarial_convergence_score: null
reflect_post:
  verdict: degraded
  status: success
  run_id: s9
  tier_reached: 2
  report: /tmp/d12/out/s9/t2-swarm/merged.md
  contract: /tmp/d12/out/s9/return-contract.yaml
  reason: null-convergence
/sc:adversarial --compare /tmp
```

The three stub reviewers use different vendor names, so diversity is `full` and `multi`; each review body is one line (`stub:<model>:<hash>`), so a stub run proves the plumbing, not a review. Three reviewers succeeded, so one `/sc:adversarial` session was started (the only line in `prompts.log`). It wrote no contract, so the score is `null` and the verdict is `degraded`. The three stderr lines appear only for a non-zero exit. The `reflect_post:` block also records `head: <HEAD>` and `reviewed_at`. (source: stub pool `ensemble.py:127-133,169-174`; folders `ensemble.py:81-83,320-323`; scorer only with 2 or more reviewers `ensemble.py:424-440`; contract `ensemble.py:772-835`; null score `contract.py:298-300`; stderr `commands.py:476-481`; write-back `runner.py:103-133,811-818`; sidecar `runner.py:207-268`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

#### Step 10 — Stub run with a 0.9 score: `pass`, exit 0 `[LOCAL-WRITE]`

**Do:**

```bash
D12_SCORE=0.9 PATH="/tmp/d12/stub:$PATH" superclaude reflect run TASK.md --transport stub --output /tmp/d12/out/s10; echo "exit=$?"
grep -E '^(verdict|reason|write_status):' /tmp/d12/out/s10/wrapper-result.yaml
grep -E '^adversarial_(convergence_score|subrun_status):' /tmp/d12/out/s10/return-contract.yaml
grep -E '^  (verdict|run_id|reason):' TASK.md
```

**Expected result:**

```text
exit=0
verdict: pass
reason: pass
write_status: written
adversarial_subrun_status: success
adversarial_convergence_score: 0.9
  verdict: pass
  run_id: s10
  reason: pass
```

Nothing on stderr. The wrapper reads the scorer's `<output>/t2-adversarial/adversarial/return-contract.yaml` (fields under `return_contract:`). With a score of 0.80 or more and no other trigger the verdict is `pass`, the only exit-0 verdict. (source: contract lookup `ensemble.py:564-579,633-679`; derivation order `contract.py:138-260`; pass rule `contract.py:248-252`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

#### Step 11 — `--resume` skips the audit on a clean `HEAD` `[LOCAL-WRITE]`

**Do:**

```bash
PATH="/tmp/d12/stub:$PATH" superclaude reflect run TASK.md --transport stub --resume --output /tmp/d12/out/s11; echo "exit=$?"
ls -A /tmp/d12/out/s11
grep -E '^(verdict|reason|write_status):' /tmp/d12/out/s11/wrapper-result.yaml
grep -E '^  run_id:' TASK.md
```

**Expected result:**

```text
exit=0
.reflect-exitcode
wrapper-result.yaml
verdict: pass
reason: resume-clean-head
write_status: resume-skipped-clean-head
  run_id: s10
```

No reviewers, no scorer session, and `TASK.md` keeps the Step 10 block. The skip needs the recorded `verdict: pass` and `head` equal to the current `HEAD`. (source: `runner.py:401-437,694-719`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

#### Step 12 — Three `degraded` rules: low score, partial scorer, one reviewer `[LOCAL-WRITE]`

**Do:**

```bash
D12_SCORE=0.5 PATH="/tmp/d12/stub:$PATH" superclaude reflect run TASK.md --transport stub --output /tmp/d12/out/s12a; echo "exit=$?"
D12_SCORE=0.95 D12_ADV_STATUS=partial PATH="/tmp/d12/stub:$PATH" superclaude reflect run TASK.md --transport stub --output /tmp/d12/out/s12b; echo "exit=$?"
PATH="/tmp/d12/stub:$PATH" superclaude reflect run TASK.md --transport stub --reviewers 1 --output /tmp/d12/out/s12c; echo "exit=$?"
grep -E '^(tier_reached|reviewer_count|merge_method):' /tmp/d12/out/s12c/return-contract.yaml
ls -A /tmp/d12/out/s12c
```

**Expected result:**

```text
reflect: degraded (low-convergence)
  report: /tmp/d12/out/s12a/t2-swarm/merged.md
  contract: /tmp/d12/out/s12a/return-contract.yaml
exit=11
reflect: degraded (degraded-subrun-partial)
  report: /tmp/d12/out/s12b/t2-swarm/merged.md
  contract: /tmp/d12/out/s12b/return-contract.yaml
exit=11
reflect: degraded (degraded-tier1)
  report: /tmp/d12/out/s12c/t2-swarm/reflect-review-00-qwen-stub-00.final.md
  contract: /tmp/d12/out/s12c/return-contract.yaml
exit=11
tier_reached: 1
reviewer_count: 1
merge_method: single-reviewer-fallback
.reflect-exitcode
return-contract.yaml
t2-swarm
wrapper-result.yaml
```

A score below 0.80 degrades even when present; a scorer status `partial` (or `failed`) degrades even with a high score; one reviewer gives Tier 1 and no scorer session (no `t2-adversarial` folder). `--reviewers 1` is kept as the "negative witness"; other values are clamped to 2-4. (source: `contract.py:263-326`; tier and merge method `ensemble.py:772-773`; clamp `config.py:332-333`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

#### Step 13 — Three `blocked` preflight and write-back rules, exit 2 `[LOCAL-WRITE]`

**Do:**

```bash
cat > INCOMPLETE.md <<'EOF'
---
id: TASK-D12-INCOMPLETE
status: Doing
---

# Task: unfinished

- [ ] Write app.txt
- [ ] Final gate: superclaude reflect run INCOMPLETE.md
EOF
printf '# Task without frontmatter\n\n- [x] Write app.txt\n' > NOFM.md
cp INCOMPLETE.md /tmp/d12/incomplete.before; cp NOFM.md /tmp/d12/nofm.before
D12_SCORE=0.9 PATH="/tmp/d12/stub:$PATH" superclaude reflect run INCOMPLETE.md --transport stub --output /tmp/d12/out/s13a; echo "exit=$?"
ls -A /tmp/d12/out/s13a
D12_SCORE=0.9 PATH="/tmp/d12/stub:$PATH" superclaude reflect run NOFM.md --transport stub --output /tmp/d12/out/s13b; echo "exit=$?"
SCBIN=$(command -v superclaude); PATH=/usr/bin:/bin command -v claude || echo "no claude on the reduced PATH"
PATH=/usr/bin:/bin "$SCBIN" reflect run TASK.md --transport stub --output /tmp/d12/out/s13c; echo "exit=$?"
for d in s13a s13b s13c; do grep -E '^(verdict|reason|write_status):' /tmp/d12/out/$d/wrapper-result.yaml | paste -sd' ' -; done
cmp INCOMPLETE.md /tmp/d12/incomplete.before && cmp NOFM.md /tmp/d12/nofm.before && echo "both task files unchanged"
```

**Expected result:** (if the reduced `PATH` still finds a `claude`, skip the third run and note it)

```text
reflect: blocked (phase-incomplete)
exit=2
.reflect-exitcode
wrapper-result.yaml
reflect: blocked (frontmatter-missing)
  report: /tmp/d12/out/s13b/t2-swarm/merged.md
  contract: /tmp/d12/out/s13b/return-contract.yaml
exit=2
no claude on the reduced PATH
reflect: blocked (claude-binary-missing)
exit=2
verdict: blocked reason: phase-incomplete write_status: not-attempted
verdict: blocked reason: frontmatter-missing write_status: frontmatter-missing
verdict: blocked reason: claude-binary-missing write_status: not-attempted
both task files unchanged
```

An unchecked item before the gate line blocks before any reviewer runs. A task file without frontmatter is audited (the scores pass) but cannot take the `reflect_post:` block, so the pass is turned into `blocked`. A missing `claude` blocks before any launch. (source: preflight `runner.py:373-398`; phase rule `runner.py:313-370`; blocker sidecar `runner.py:673-692`; `frontmatter-missing` `runner.py:165-167`, pass turned into blocked `runner.py:819-822`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

#### Step 14 — Configuration stops, exit 2 `[LOCAL-WRITE]`

**Do:**

```bash
PATH="/tmp/d12/stub:$PATH" superclaude reflect run TASK.md --transport stub --output /tmp/d12/out/.claude/skills/x; echo "exit=$?"
ls -A /tmp/d12/out/.claude/skills/x; grep -E '^(verdict|reason):' /tmp/d12/out/.claude/skills/x/wrapper-result.yaml
mkdir -p /tmp/d12/nogit && cp TASK.md /tmp/d12/nogit/TASK.md
PATH="/tmp/d12/stub:$PATH" superclaude reflect run /tmp/d12/nogit/TASK.md --transport stub; echo "exit=$?"
ls -A /tmp/d12/nogit
```

**Expected result:**

```text
Error: --output must not be under .claude/{skills,agents,commands}: /tmp/d12/out/.claude/skills/x
exit=2
wrapper-result.yaml
verdict: blocked
reason: config-error
Error: base-unresolved: 'master' did not resolve; pass --base <ref> or set frontmatter start_commit
exit=2
TASK.md
```

A configuration stop happens before the runner. When `--output` was given, the wrapper still writes a `blocked` / `config-error` sidecar there, even for the refused `.claude/skills` path; without `--output` it writes none. Outside a git repository there is no base. (source: `.claude` check `config.py:227-234,362-366`; base `config.py:81-109`; config stop and sidecar `commands.py:388-427`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

#### Step 15 — `--fix` on a `degraded` audit applies nothing; exit 10 is code-only `[LOCAL-WRITE]`

**Do:**

```bash
before=$(wc -l < /tmp/d12/stub/prompts.log)
PATH="/tmp/d12/stub:$PATH" superclaude reflect run TASK.md --transport stub --fix --depth deep --output /tmp/d12/out/s15; echo "exit=$?"
ls -A /tmp/d12/out/s15
grep -E '^(reason|fix_iterations|fix_converged):' /tmp/d12/out/s15/wrapper-result.yaml
echo "new prompts: $(( $(wc -l < /tmp/d12/stub/prompts.log) - before ))"; tail -1 /tmp/d12/stub/prompts.log | cut -c1-15
grep -c remediation /tmp/d12/out/s15/return-contract.yaml
```

**Expected result:**

```text
Note: --depth has no effect: standard and deep run the same review.
Warning: --fix does nothing on the current review route, which writes no remediation plan. Nothing will be fixed; the review runs as usual.
reflect: degraded (null-convergence)
  report: /tmp/d12/out/s15/t2-swarm/merged.md
  contract: /tmp/d12/out/s15/return-contract.yaml
exit=11
.reflect-exitcode
return-contract.yaml
t2-adversarial
t2-swarm
wrapper-result.yaml
reason: null-convergence
fix_iterations: 0
fix_converged: false
new prompts: 1
/sc:adversarial
0
```

The only new session is the scorer: no `/task` or `/sc:implement` session and no `fix-1-*` files. A `degraded` or `blocked` audit is never auto-fixed. The loop would apply a corrective artifact only after a `halted` audit classified auto-fixable (drift or necessary deviations, no regression or human-decision flag) that names a remediation path: `/sc:implement <remediation_plan_path>` when the contract has no `remediation_task_path`, else `/task <remediation_task_path>`, at most `--max-fix-iterations` times, with the breaker variable set in that session. The 5.0.0 ensemble contract has no remediation field (`0` above) and is never `halted`, so exit 10 and the apply step cannot be produced by hand; record them as checked by code reading. (source: loop `runner.py:748-797`; never-fix rule `runner.py:759-763`; classification `contract.py:385-420`; route `runner.py:768-781`; apply `runner.py:584-609`; halted rules `contract.py:361-382`; ensemble contract `ensemble.py:787-835`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

#### Step 16 — Default `openai_compat` transport without credentials: traceback, exit 1 `[LOCAL-WRITE]`

**Do:**

```bash
env -u T2ProxyUrl -u T2ProxyKey -u T2Model01 -u T2Model02 -u T2Model03 -u T2Model04 -u T2Model05 -u T2Model06 -u T2Model07 -u T2Model08 -u T2Model09 PATH="/tmp/d12/stub:$PATH" superclaude reflect run TASK.md --output /tmp/d12/out/s16 > /tmp/d12/out/s16.log 2>&1; echo "exit=$?"
head -1 /tmp/d12/out/s16.log; tail -1 /tmp/d12/out/s16.log
ls -A /tmp/d12/out/s16; grep -E '^(verdict|reason):' /tmp/d12/out/s16/wrapper-result.yaml
```

**Expected result:**

```text
exit=1
Traceback (most recent call last):
superclaude.cli.swarm.transports.openai_compat.TransportEnvError: T2 proxy env contract incomplete; missing: T2ProxyUrl, T2ProxyKey, T2Model01..9. Set T2ProxyUrl, T2ProxyKey, and at least one T2Model01..9 slot.
t2-swarm
wrapper-result.yaml
verdict: blocked
reason: runner-error
```

**Historical record (5.0.0).** The `exit=1` and the traceback in the expected result above are what 5.0.0 did. This was repaired after the tag (issue 564): on a build that includes the repair the same command prints `exit=2`, a first log line `reflect: blocked (runner-error): T2 proxy env contract incomplete; missing: ...`, no traceback, and the same `verdict: blocked` / `reason: runner-error` in `wrapper-result.yaml`.

The missing-credential error is raised inside the run, after the configuration check, so the crash handler writes a `blocked` / `runner-error` sidecar (with `error_detail`) and re-raises: the exit code is Python's 1, not the verdict code 2. Scripts must treat any non-zero exit as a failure. Record as observed-as-coded. (source: crash handler `commands.py:434-468`; eager env read `ensemble.py:154-182,333-338`; message `openai_compat.py:149-165`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

### Tier C — real sessions and proxy reviewers

#### Step 17 — Stub reviewers with the real `claude` scorer `[API-LONG]`

**Do:** (no stand-in on the `PATH`; one headless `claude --print` session, a few minutes)

```bash
cd /tmp/d12/repo
superclaude reflect run TASK.md --transport stub --output /tmp/d12/out/s17; echo "exit=$?"
grep -E '^(verdict|reason):' /tmp/d12/out/s17/wrapper-result.yaml
grep -E '^adversarial_(convergence_score|subrun_status):' /tmp/d12/out/s17/return-contract.yaml
ls /tmp/d12/out/s17/t2-adversarial; [ -s /tmp/d12/out/s17/t2-adversarial/adversarial-stdout.json ] && echo "session output present"
```

**Expected result:** `exit=0` or `exit=11`, never a traceback. `session output present` (the session's stream-json). The scorer session runs `/sc:adversarial --compare <three reviewer files> --suspect-source <same> --output /tmp/d12/out/s17/t2-adversarial` under the reviewer profile: no `--dangerously-skip-permissions`, no `--tools default`. If it writes `t2-adversarial/adversarial/return-contract.yaml` with a status `success` and a score of 0.80 or more, the verdict is `pass` (exit 0); with no contract `null-convergence`, with a lower score `low-convergence`, with status `partial`/`failed` `degraded-subrun-partial` (all exit 11). Which one you get is UNVERIFIED: it depends on the model and on whether your permission settings let a headless session without the bypass write that file; the stub review bodies are one hash line each. The sidecar `verdict` must match the exit code (pass 0, degraded 11). (source: `ensemble.py:514-561,582-598`; `process.py:134-166`; `contract.py:263-326`; `models.py:38-49`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

#### Step 18 — Live proxy reviewers (`openai_compat`) `[PROXY]` `[API-LONG]`

**Do:** (credentials in your shell as listed in Preconditions; three proxy calls plus one scorer session)

```bash
cd /tmp/d12/repo
for v in T2ProxyUrl T2ProxyKey T2Model01 T2Model02 T2Model03; do [ -n "$(printenv "$v")" ] && echo "$v set" || echo "$v MISSING"; done
superclaude reflect run TASK.md --output /tmp/d12/out/s18; echo "exit=$?"
ls /tmp/d12/out/s18/t2-swarm
grep -E '^(reviewer_count|t2_model_class_diversity|t2_vendor_diversity|adversarial_convergence_score):' /tmp/d12/out/s18/return-contract.yaml
grep -E '^(verdict|reason):' /tmp/d12/out/s18/wrapper-result.yaml
```

**Expected result:** five `set` lines (stop if any is `MISSING`; with fewer than three model slots the run stops with `T2 model pool has <n> model(s) but the job requests 3 worker(s)` and a traceback). `t2-swarm` holds `reflect-review-00-<model>.final.md`, `-01-` and `-02-` files named after your `T2Model01`..`03` values, with real review text, plus `merged.md`, `return-contract.yaml` and `done.json`. With three successful reviewers: `reviewer_count: 3` and `t2_model_class_diversity: full`. When all three models come from one vendor, `t2_vendor_diversity: single` gives `degraded` / `single-vendor` (exit 11) unless you add `--allow-single-vendor`. When a reviewer fails, up to two fallback reviewers from `T1Model01`/`T1Model02` are tried and the contract gains a `t2_fallback:` block. The final verdict depends on the scorer as in Step 17 (UNVERIFIED); the sidecar `verdict` must match the exit code. (source: env pool `ensemble.py:154-182`, `openai_compat.py:237-264`; pool size `swarm/commands.py:589-609`; diversity and vendor rules `contract.py:281-288`, `ensemble.py:803-804`; fallback `ensemble.py:359-390,833-834`; `--allow-single-vendor` `commands.py:279-283`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

#### Step 19 — `/sc:reflect` in Claude Code `[CLAUDE-SESSION]`

**Do:** start `claude` in `/tmp/d12/repo` and send these two prompts, one at a time (replace `<HEAD>` with the Step 6 commit id):

```text
/sc:reflect --mode pre --tasklist TASK.md
```

```text
/sc:reflect --mode post --diff <HEAD> --tasklist TASK.md --no-promote --output /tmp/d12/out/s19
```

Then, in a shell:

```bash
grep -E '^(contract_version|status|mode|onboarding_ran):' /tmp/d12/out/s19/return-contract.yaml
```

**Expected result:**

- First prompt: the skill stops without an audit, because `--mode pre` needs `--spec` ("pre-execution reflection has nothing to reflect against"), and reports `status: stopped-precondition`. The wording is the model's; the stop is the rule.
- Second prompt: an audit of the task file against `<HEAD>`; no promotion move (`--no-promote`). The shell check prints `contract_version: "1.8.0"` (or without quotes), a `status:` of `success`, `partial` or `failed`, `mode: post` and `onboarding_ran: false`. The findings are the model's judgement and are not fixed; the field names are. If the file is missing, mark FAIL and note what the session printed. (source: `src/superclaude/commands/reflect.md:23-34`; `src/superclaude/skills/sc-reflect-protocol/SKILL.md:87,114-120,661-676`)

**Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`

---

## Edge cases (optional but recommended)

Run these from `/tmp/d12/repo` after Step 16.

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[FREE]` `superclaude reflect run TASK.md --depth quick --print-command; echo "exit=$?"` | `Error: Invalid value for '--depth': 'quick' is not one of 'standard', 'deep'.` and `exit=2` | `commands.py:252-257` | ☐ |
| `[FREE]` `superclaude reflect run TASK.md --transport http; echo "exit=$?"` | `Error: Invalid value for '--transport': 'http' is not one of 'openai_compat', 'stub'.` and `exit=2` | `commands.py:258-267` | ☐ |
| `[LOCAL-WRITE]` `D12_SCORE=0.9 PATH="/tmp/d12/stub:$PATH" superclaude reflect run TASK.md --transport stub --reviewers 9 --output /tmp/d12/out/e1; echo "exit=$?"; grep '^reviewer_count' /tmp/d12/out/e1/return-contract.yaml` | `exit=0`, `reviewer_count: 4` (clamped to 4) | `config.py:332-333` | ☐ |
| `[LOCAL-WRITE]` `D12_SCORE=0.9 D12_STUB_EXIT=1 PATH="/tmp/d12/stub:$PATH" superclaude reflect run TASK.md --transport stub --output /tmp/d12/out/e2; echo "exit=$?"` | `reflect: degraded (null-convergence)` and `exit=11`: a scorer session that exits non-zero is ignored even if it wrote a contract | `ensemble.py:553-555` | ☐ |
| `[FREE]` `PATH="/tmp/d12/stub:$PATH" superclaude reflect run /tmp/d12/nogit/TASK.md --base HEAD --print-command; echo "exit=$?"` | `Error: head-unresolved` and `exit=2`: `--base` replaces the merge-base, but `HEAD` must still resolve | `config.py:98-99,311-314` | ☐ |

## Cleanup

```bash
cd /tmp && rm -rf /tmp/d12
```

The stand-in `claude` lived only in `/tmp/d12/stub` and was on the `PATH` only for the commands that set it. Tier A wrote nothing. What stays under your real `~/.claude` after Tier C is what the installed hooks write for any Claude Code session: rows in `~/.claude/state/` and `~/.claude/logs/`; the headless sessions of Steps 17-18 saved no transcript (`--no-session-persistence`, `src/superclaude/cli/pipeline/process.py:152`), the interactive session of Step 19 is in your normal Claude Code history.

## Overall result

☐ **PASS** — capability works as documented for `5.0.0`
☐ **FAIL** — see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `5.0.0 (tag v5.0.0, commit d953b983)`
