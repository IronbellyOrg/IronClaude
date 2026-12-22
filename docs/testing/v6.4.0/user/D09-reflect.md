# E2E Test Guide, `superclaude reflect` (contract-status, run) and `/sc:reflect` (`v6.4.0`, tag f06c16c61)

Anchor: v6.4.0 (tag f06c16c61; `superclaude --version` prints 6.4.0). Supersedes `docs/testing/master-51f0c9a1/user/D09-reflect.md`, which stays as history.

- **Supersedes:** `docs/testing/v5.0.0/user/D12-reflect.md` (the v5.0.0 guide). This guide was rebuilt by re-running every free step of D12 against the tag v6.4.0; what changed is listed under "What changed since the v5.0.0 guide".
- **Capability:** `superclaude reflect contract-status` reports whether the `/sc:pr-submit` detection contract is ready, without launching an audit; `superclaude reflect run` audits a finished MDTM task file (a Markdown task file with a frontmatter block) with a Tier-2 reviewer ensemble (several reviewers on different models, then one scoring session), turns the result into a fail-closed verdict (pass 0, halted 10, degraded 11, blocked 2), writes a `reflect_post:` block into the task file's frontmatter and a `wrapper-result.yaml` sidecar; `/sc:reflect` is the interactive Claude Code command behind the same audit.
- **Audience:** end user / operator
- **Source of truth (all paths at the tag, `src/superclaude/...`):** `cli/reflect/commands.py` (group callback `:54-79`, `contract_status` `:101-218`, options `:222-330`, `run` `:336-484`, tmux `:505-585`); `cli/reflect/config.py` (default base `:44`, `_resolve_base` `:81-109`, `_audit_tree_dirty` `:112-152`, `resolve_config` `:244-396`); `cli/reflect/runner.py` (phase check `:313-370`, preflight `:373-390`, `_audit_once` `:511-580`, `_apply_remediation` `:582-608`, `run` `:637-824`); `cli/reflect/contract.py` (`derive_verdict` `:137-330`, `classify_fix` `:384-419`); `cli/reflect/models.py:26-49`; `cli/reflect/ensemble.py` (unchanged since v5.0.0: `git diff v5.0.0 51f0c9a1` is empty); `cli/pipeline/process.py`; `commands/reflect.md`; `skills/sc-reflect-protocol/SKILL.md`; `superclaude reflect --help`; `superclaude reflect run --help`; `superclaude reflect contract-status --help`
- **Est. time:** Tier A: 2 minutes. Tier B: 15 minutes (no Claude call, no proxy, no paid model). Tier C: 20 to 70 minutes (needs `claude`, optional proxy reviewers; not run by the guide author).

## Which steps need what

| Tag | Meaning |
|---|---|
| `[FREE]` | Read-only. No file is written outside your shell. |
| `[LOCAL-WRITE]` | Writes only under `/tmp/d09` (and a throwaway home). No network, no paid model. |
| `[CLAUDE-SESSION]` | Needs the `claude` CLI logged in; model use. |
| `[PROXY]` | Needs T2 proxy credentials from your operator; model use. |

Tier A and Tier B (Steps 1 to 17) were run by the guide author at the tag and need nothing paid. Tier C (Steps 18 to 21) was **not run** by the guide author: its expected results marked `UNVERIFIED (not run: needs ...)` come from code reading only.

## Preconditions

- `superclaude` at this build installed for your user. `superclaude --version` prints `SuperClaude, version 6.4.0` (the tag v6.4.0, commit f06c16c61).
- `git` on your `PATH`. A bash shell.
- `/tmp/d09` does not exist (`[ ! -e /tmp/d09 ] && echo OK` prints `OK`). Every file Tier B and Tier C create is under `/tmp/d09`.
- A throwaway home for `superclaude` itself. `reflect` does not need to write to your home, but to be safe run each command as `HOME="$(mktemp -d)" superclaude ...` or, in one terminal, define a function once (this changes nothing outside your shell session):

  ```bash
  sc() { HOME="$TH" superclaude "$@"; }; TH=$(mktemp -d)
  ```

  The steps below write plain `superclaude`; read it as `sc` if you use the function. (The guide author ran every step with a throwaway home.)
- `SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE` is not set in your shell: `env | grep -c '^SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE='` prints `0`. When it is exported as `1`, every `reflect` command exits 0 without doing anything (Step 4).
- Run Tier B in one terminal, in the order given: later steps use the repository and files the earlier ones create, and Step 11 needs the pass written by Step 10.
- Tier B never calls Claude or a proxy. `reflect run --transport stub` answers the three reviewer slots in-process, then starts one `claude` session for the scoring step (`ensemble.py:424-440`). Tier B puts a stand-in `claude` script first on the `PATH` for single commands. The pipeline starts whatever `claude` the `PATH` finds first and sends the prompt on standard input, so the stand-in decides the scorer's result and each verdict rule is checked on a fixed input.
- Tier C only: the `claude` CLI on your `PATH` and logged in (Steps 18 and 20). Step 19 also needs proxy credentials issued by your operator: `T2ProxyUrl`, `T2ProxyKey` and at least three `T2Model0N` slots (`T2Model01`..`T2Model09`) holding three different models; the fallback reviewers need `T1ProxyUrl`, `T1ProxyKey`, `T1Model01` and `T1Model02` (`cli/swarm/transports/openai_compat.py:149-165`, `ensemble.py:154-198`).
- Tier C sessions use your real `~/.claude`. The headless sessions pass `--no-session-persistence`, so Claude Code saves no transcript for them, but the hooks installed in your `~/.claude/settings.json` still run for every session. No step installs, registers or edits anything under `~/.claude`.

## What you're verifying

- `reflect contract-status` prints the readiness fields (`state:`, `checked_paths:`, `blocker_count:`, `next_command:`, `validation_requested:`), writes nothing without evidence, and exits 0.
- `SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE=1` makes every `reflect` subcommand print `reflect-wrapper recursion breaker: nested gate suppressed` and exit 0 before anything else runs. Only the exact value `1` does this (`commands.py:50,54-79`).
- `reflect run --print-command` and `--dry-run` print the composed `claude` command line and `/sc:reflect` prompt and write nothing. `--promote` is the default (the prompt carries `--no-promote` only when you pass it); `--fix` adds `--remediate`; `--depth` accepts only `standard` and `deep`.
- **The audit base defaults to the branch `integration`** (`config.py:44`), no longer `master`. In a repository without an `integration` branch the run stops with `base-unresolved` unless you pass `--base <ref>` or set `start_commit` in the task file's frontmatter (Steps 7, 14 and the edge cases).
- The exit code is the verdict: `pass` 0, `halted` 10, `degraded` 11, `blocked` 2 (`models.py:26-49`; `commands.py:469-484`). Only a clean Tier-2 result with an adversarial convergence score of 0.80 or more passes; a missing or low score, a partial adversarial run or a single reviewer is `degraded`; a missing `claude`, an incomplete phase, a task file without frontmatter, a bad `--output` or a dirty tree under `--isolate-reviewers` is `blocked`.
- Every run that gets past the configuration check, except `--print-command` and `--dry-run` (they print and return before any file is written, `runner.py:649-662`), writes `wrapper-result.yaml` in the output folder; every run that reaches the verdict writes a `reflect_post:` block into the task file, `degraded` included; `--resume` skips the audit when the task file already records a pass on the current `HEAD`.
- **Observed-as-coded at the tag** (record, do not mark FAIL):
  - Every `reflect run` at the default depth takes the Tier-2 ensemble path: three reviewers (stub or proxy) plus one headless `/sc:adversarial` scoring session. The `/sc:reflect` prompt that `--print-command` prints is the Tier-1 prompt, which the shipped code launches only when the process class is replaced by a test double (`runner.py:538-570`).
  - The ensemble contract always has `status: success`, clean deviation flags and no remediation path (`ensemble.py:787-835`; Step 16 counts 0 `remediation` lines in it). So `halted` (exit 10) cannot come out of a `reflect run` by hand, and `--fix` never reaches its apply step: the loop applies a remediation only after a `halted` audit classified auto-fixable that names a `remediation_plan_path` (`runner.py:744-770`). The apply step launches `/sc:implement <remediation_plan_path>` (`runner.py:582-608`); the older MDTM route (`/task <remediation_task_path>`) no longer exists (the code comment at `runner.py:762-764` says it was removed in 6.1.0). Exit 10 and the apply step are therefore checked as code only (Step 16).
  - With the default `--transport openai_compat` and no proxy credentials, the run ends in a Python traceback and exit 1, not exit 2; the sidecar still records `blocked` / `runner-error` (Step 17).
    - Historical for tag v6.4.0: this was repaired after the tag (issue 564). On a build that includes the repair the same command ends with `exit=2`, a first log line `reflect: blocked (runner-error): T2 proxy env contract incomplete; missing: ...`, no traceback, and the same `verdict: blocked` / `reason: runner-error` sidecar.
  - `--isolate-reviewers` misses a lone **unstaged** edit when that file is the first line of `git status --short` (Step 13 and the note there). This is a defect found by this guide's author; see the ledger entry. The guide's step uses a staged edit, which is detected.
- `/sc:reflect` has no `--onboard` flag; the skill's contract keeps `onboarding_ran: false` as a constant (`SKILL.md:736`).

Settings this guide does not exercise: `--tmux` (a detached tmux window that reads its exit code back from `.reflect-exitcode`, `commands.py:505-585`), `--timeout`, `--max-fix-iterations` and `--tier2-fallback`. All are listed by `superclaude reflect run --help`.

## What changed since the v5.0.0 guide (D12)

| Item | v5.0.0 guide | This guide (v6.4.0) | Evidence |
|---|---|---|---|
| Version line | `SuperClaude, version 5.0.0` | `SuperClaude, version 6.4.0` | Step 1 run |
| Default audit base | `master` (sandbox repo on `master`) | `integration` (sandbox repo on `integration`); a repo with only `master` stops with `base-unresolved: 'integration' did not resolve` | `config.py:44,105-109`; Steps 7, 14, edge cases (real runs) |
| Remediation route under `--fix` | plan route, or MDTM route with `--depth deep` | plan route at every depth (`/sc:implement <remediation_plan_path>`); MDTM route removed | `reflect.md:60-69`; `runner.py:582-608,762-766` |
| `--depth deep --fix --print-command` text | `--remediate` added | unchanged: prompt still has `--remediate` | Step 8 (real run) |
| `/sc:reflect` return-contract version | `1.8.0` | `1.9.0` | `SKILL.md:725-728` |
| `onboarding_ran` line | `SKILL.md:676` | `SKILL.md:736` | grep at the tag |
| Reviewer isolation | not exercised | new Step 13 (staged change blocks with `dirty`; clean tree passes) | real runs |

## What changed since the master-51f0c9a1 guide

- Nothing in the CLI path: `git diff 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998 v6.4.0` is empty for `src/superclaude/cli/reflect/`, `src/superclaude/commands/reflect.md` and `src/superclaude/skills/sc-reflect-protocol/`. Steps 1 to 17 and the edge cases were re-run at the tag (editable install, `env -i` throwaway home) and every printed line matched the expected result below; only the version line and the `<install dir>` path differ from the old guide.
- New Step 21 (Tier C, not run): the `--t2-engine legacy|shadow|panel` option of `/sc:reflect`, default `panel` (`SKILL.md:87,309-311`). It is a skill option: `superclaude reflect run --help` does not list it (checked: no `t2-engine` line), and the command file's `argument-hint` (`commands/reflect.md:10`) does not list it either.
- `agents/reflect-reviewer.md:121` now states the review-loop cap as 3 fix cycles (4 reviews). This guide runs no review loop, so no step changed.
- The unstaged-edit defect of Step 13 is still present at the tag (re-run: ` M app.txt` alone gave `verdict: pass`, `audit_tree_dirty: false`).

---

## Steps

### Tier A: free smoke (read-only)

#### Step 1, Version, subcommands and `run` defaults `[FREE]`

**Do:**

```bash
superclaude --version
superclaude reflect --help | sed -n '/^Commands:/,$p'
superclaude reflect run --help | grep -E -- '^  --(promote|timeout|depth|transport|reviewers|fix|max-fix-iterations|base) '
superclaude reflect run --help | grep -F 'pass 0 / halted 10'
```

**Expected result:**

```text
SuperClaude, version 6.4.0
Commands:
  contract-status  Report detection-contract readiness without launching...
  run              Execute the POST reflect gate for TASKLIST.
  --promote / --no-promote        Allow reflect's gated Wave-7 promotion
  --timeout INTEGER               Subprocess timeout seconds (default 3600).
  --depth [standard|deep]         Reflect depth passthrough (POST never runs
  --transport [openai_compat|stub]
  --reviewers INTEGER             Tier-2 reviewer slots; default 3; 1 is the
  --fix / --no-fix                Run the bounded audit->apply->re-verify
  --max-fix-iterations INTEGER    Max apply->verify cycles before terminal
  --base TEXT                     Explicit audit base ref (single ref vs
  fail-closed verdict code (pass 0 / halted 10 / degraded 11 / blocked 2).
```

The full `run --help` also lists `--tmux`, `--print-command`, `--reachability / --no-reachability`, `--output`, `--allow-single-vendor`, `--dry-run`, `--resume`, `--isolate-reviewers / --no-isolate-reviewers` and `--tier2-fallback / --no-tier2-fallback`. It states `(default: --promote)`, `Click default --no-fix` and `default 2` for `--max-fix-iterations`. It shows no default for `--transport`; the code default is `openai_compat`, the live proxy (Step 17). (source: real `superclaude reflect run --help` at the tag; options `commands.py:222-330`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 2, `contract-status` reports a missing contract `[FREE]`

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

`<install dir>` is the folder that holds the `superclaude` package of your install (`site-packages` for a normal install; the guide author ran from a source checkout, so it was `<checkout>/src`). The first checked path is always `<current folder>/.dev/pr-monitor/detection-contract.locked.md`. (source: real run at the tag; fields `commands.py:150-191`; next command `commands.py:195-218`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 3, `--repo`, `--pr` and `--validate` without evidence `[FREE]`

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

The values you pass replace the placeholders in `next_command`. With no contract there is no evidence path, so `--validate` writes no report. (source: real run at the tag; `commands.py:117-121,189-190`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 4, The recursion breaker silences every `reflect` command `[FREE]`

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

The breaker line goes to stderr. With the value `1` even a missing task file exits 0, because the group callback runs before Click checks the argument; any other value runs normally. The wrapper sets the variable in the Claude sessions it starts so that a nested gate stops itself; exported in your own shell, it makes a gate look like a pass. (source: real run at the tag; `commands.py:50,54-79`; marker passed to children `runner.py:56,558,600`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 5, `/sc:reflect` has no `--onboard` `[FREE]`

This step reads the installed command and skill files, so it needs an install that has copied them to `~/.claude`. If you have none, read the same files in a checkout (`src/superclaude/commands/reflect.md`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md`) and mark the step `n/a`.

**Do:**

```bash
grep -c -- '--onboard' ~/.claude/commands/sc/reflect.md
grep -n '^onboarding_ran' ~/.claude/skills/sc-reflect-protocol/SKILL.md
```

**Expected result:**

```text
0
736:onboarding_ran: false                 # constant false since #323: the one-shot onboarding bootstrap was removed; kept for contract stability
```

The first command exits 1 (no match). The argument hint of the command lists no `--onboard`. (source: the same two greps run against `src/superclaude/commands/reflect.md` and `src/superclaude/skills/sc-reflect-protocol/SKILL.md` at the tag printed `0` and the `736:` line; command front matter `reflect.md:10`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier B: local runs with the stub transport and a stand-in `claude` (no API call)

#### Step 6, Create the sandbox repository, the task file and the stand-in `claude` `[LOCAL-WRITE]`

**Do:** run the first line of the block on its own first; if it prints `STOP`, stop and do not run the rest (the rest would write into a folder that already holds someone's files).

```bash
[ ! -e /tmp/d09 ] || echo "STOP: remove /tmp/d09 first"
mkdir -p /tmp/d09/repo /tmp/d09/stub /tmp/d09/out && cd /tmp/d09/repo && {
git init -q -b integration . && printf 'hello\n' > app.txt && git add app.txt
git -c user.name=d09 -c user.email=d09@example.invalid commit -q -m "d09 base"
cat > TASK.md <<'EOF'
---
id: TASK-D09
status: Doing
---

# Task: say hello

- [x] Write app.txt
- [ ] Final gate: superclaude reflect run TASK.md
EOF
cat > /tmp/d09/stub/claude <<'EOF'
#!/bin/sh
# Stand-in for the claude CLI. Reads the prompt from stdin and logs it. When
# D09_SCORE is set, writes an adversarial return contract into the folder named
# by the prompt's --output, then exits with D09_STUB_EXIT (default 0).
prompt=$(cat)
printf '%s\n' "$prompt" >> /tmp/d09/stub/prompts.log
out=$(printf '%s\n' "$prompt" | sed -n 's/.* --output \([^ ]*\)$/\1/p')
if [ -n "${D09_SCORE:-}" ] && [ -n "$out" ]; then
  mkdir -p "$out/adversarial"
  printf 'return_contract:\n  status: %s\n  convergence_score: %s\n' \
    "${D09_ADV_STATUS:-success}" "$D09_SCORE" > "$out/adversarial/return-contract.yaml"
fi
exit "${D09_STUB_EXIT:-0}"
EOF
chmod +x /tmp/d09/stub/claude
PATH="/tmp/d09/stub:$PATH" command -v claude
git rev-parse HEAD
}
```

**Expected result:** no `STOP` line, then `/tmp/d09/stub/claude`, then the 40-character commit id. Write it down: later expected results call it `<HEAD>` and its first 12 characters `<HEAD12>`. The branch is named `integration` on purpose: the audit base (`git merge-base HEAD integration`) is then `<HEAD>`. The unchecked item is the gate line itself, which the phase check ignores. (source: real run at the tag; base chain `config.py:81-109`; phase check `runner.py:313-370`; the scorer prompt ends with `--output <dir>`, `ensemble.py:582-598`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 7, `--print-command` prints the command and writes nothing `[LOCAL-WRITE]`

**Do:** (from `/tmp/d09/repo`; `env -u ANTHROPIC_MODEL` shows the built-in default model)

```bash
env -u ANTHROPIC_MODEL superclaude reflect run TASK.md --print-command; echo "exit=$?"
ls -A
```

**Expected result:**

```text
claude --print --verbose --no-session-persistence --max-turns 250 --output-format stream-json --model opus
/sc:reflect --mode post --diff <HEAD> --tasklist /tmp/d09/repo/TASK.md --depth standard --output /tmp/d09/repo/reflect/post/<HEAD12>
exit=0
.git
TASK.md
app.txt
```

No `reflect/` folder: print and dry-run return before any launch and skip the `.reflect-exitcode` file. The command line has no `--dangerously-skip-permissions` and no `--tools default` (reviewer profile). The prompt has no `--no-promote`, because `--promote` is the default. The default output folder is `<task folder>/reflect/post/<HEAD12>`. The default model is the plain alias `opus`. This prompt is the Tier-1 prompt; the shipped run path does not send it (see "What you're verifying"). (source: real run at the tag; model `commands.py:37,365`; turns `config.py:39`; print path `runner.py:649-662`; sentinel skipped `commands.py:472-475`; output default `config.py:357-362`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 8, `--dry-run` with `--fix --depth deep --no-promote --no-reachability` `[LOCAL-WRITE]`

**Do:**

```bash
ANTHROPIC_MODEL=my-model superclaude reflect run TASK.md --dry-run --fix --depth deep --no-promote --no-reachability; echo "exit=$?"
ls -A
```

**Expected result:**

```text
claude --print --verbose --no-session-persistence --max-turns 250 --output-format stream-json --model my-model
/sc:reflect --mode post --no-promote --no-reachability --diff <HEAD> --tasklist /tmp/d09/repo/TASK.md --depth deep --remediate --output /tmp/d09/repo/reflect/post/<HEAD12>
exit=0
.git
TASK.md
app.txt
```

`ANTHROPIC_MODEL` replaces the model; `--fix` adds `--remediate`; `--no-promote` and `--no-reachability` are passed through; `TASK.md` is not edited. Under `--fix`, `/sc:reflect` writes the corrective plan on the plan route at every depth; `--depth deep` only sets the review depth (`commands/reflect.md:60-69,107`). (source: real run at the tag; `commands.py:365`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 9, Stub run with no scorer result: `degraded`, exit 11 `[LOCAL-WRITE]`

**Do:** (the stand-in writes no adversarial contract)

```bash
PATH="/tmp/d09/stub:$PATH" superclaude reflect run TASK.md --transport stub --output /tmp/d09/out/s9; echo "exit=$?"
ls -A /tmp/d09/out/s9; ls /tmp/d09/out/s9/t2-swarm; cat /tmp/d09/out/s9/.reflect-exitcode; echo
grep -E '^(verdict|status|tier_reached|reason|write_status|fix_iterations):' /tmp/d09/out/s9/wrapper-result.yaml
grep -E '^(contract_version|status|tier_reached|reviewer_count|t2_model_class_diversity|t2_vendor_diversity|merge_method|adversarial_convergence_score):' /tmp/d09/out/s9/return-contract.yaml
sed -n '/^reflect_post:/,/^  reason:/p' TASK.md
cut -c1-30 /tmp/d09/stub/prompts.log
```

**Expected result:**

```text
reflect: degraded (null-convergence)
  report: /tmp/d09/out/s9/t2-swarm/merged.md
  contract: /tmp/d09/out/s9/return-contract.yaml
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
  report: /tmp/d09/out/s9/t2-swarm/merged.md
  contract: /tmp/d09/out/s9/return-contract.yaml
  reason: null-convergence
/sc:adversarial --compare /tmp
```

The three stub reviewers use different vendor names, so diversity is `full` and `multi`; each review body is one line (`stub:<model>:<hash>`), so a stub run proves the plumbing, not a review. Three reviewers succeeded, so one `/sc:adversarial` session was started (the only line in `prompts.log`). It wrote no contract, so the score is `null` and the verdict is `degraded`. The three stderr lines appear only for a non-zero exit. The `reflect_post:` block also records `head: <HEAD>` and `reviewed_at`. Note that `contract_version` in this ensemble contract is `'1.0'`; the `/sc:reflect` skill's own contract is a different file at version 1.9.0 (Step 20). (source: real run at the tag; stub pool `ensemble.py:127-133,169-174`; scorer only with 2 or more reviewers `ensemble.py:424-440`; contract `ensemble.py:772-835`; null score `contract.py:298-300`; stderr `commands.py:477-483`; write-back and sidecar `runner.py:103-133,207-268`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 10, Stub run with a 0.9 score: `pass`, exit 0 `[LOCAL-WRITE]`

**Do:**

```bash
D09_SCORE=0.9 PATH="/tmp/d09/stub:$PATH" superclaude reflect run TASK.md --transport stub --output /tmp/d09/out/s10; echo "exit=$?"
grep -E '^(verdict|reason|write_status):' /tmp/d09/out/s10/wrapper-result.yaml
grep -E '^adversarial_(convergence_score|subrun_status):' /tmp/d09/out/s10/return-contract.yaml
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

Nothing on stderr. The wrapper reads the scorer's `<output>/t2-adversarial/adversarial/return-contract.yaml` (fields under `return_contract:`). With a score of 0.80 or more and no other trigger the verdict is `pass`, the only exit-0 verdict. (source: real run at the tag; contract lookup `ensemble.py:564-579,633-679`; threshold `contract.py:309-325`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 11, `--resume` skips the audit on a clean `HEAD` `[LOCAL-WRITE]`

**Do:**

```bash
PATH="/tmp/d09/stub:$PATH" superclaude reflect run TASK.md --transport stub --resume --output /tmp/d09/out/s11; echo "exit=$?"
ls -A /tmp/d09/out/s11
grep -E '^(verdict|reason|write_status):' /tmp/d09/out/s11/wrapper-result.yaml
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

No reviewers, no scorer session, and `TASK.md` keeps the Step 10 block. The skip needs the recorded `verdict: pass` and `head` equal to the current `HEAD`. (source: real run at the tag; `runner.py:689-712`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 12, Three `degraded` rules: low score, partial scorer, one reviewer `[LOCAL-WRITE]`

**Do:**

```bash
D09_SCORE=0.5 PATH="/tmp/d09/stub:$PATH" superclaude reflect run TASK.md --transport stub --output /tmp/d09/out/s12a; echo "exit=$?"
D09_SCORE=0.95 D09_ADV_STATUS=partial PATH="/tmp/d09/stub:$PATH" superclaude reflect run TASK.md --transport stub --output /tmp/d09/out/s12b; echo "exit=$?"
PATH="/tmp/d09/stub:$PATH" superclaude reflect run TASK.md --transport stub --reviewers 1 --output /tmp/d09/out/s12c; echo "exit=$?"
grep -E '^(tier_reached|reviewer_count|merge_method):' /tmp/d09/out/s12c/return-contract.yaml
ls -A /tmp/d09/out/s12c
```

**Expected result:**

```text
reflect: degraded (low-convergence)
  report: /tmp/d09/out/s12a/t2-swarm/merged.md
  contract: /tmp/d09/out/s12a/return-contract.yaml
exit=11
reflect: degraded (degraded-subrun-partial)
  report: /tmp/d09/out/s12b/t2-swarm/merged.md
  contract: /tmp/d09/out/s12b/return-contract.yaml
exit=11
reflect: degraded (degraded-tier1)
  report: /tmp/d09/out/s12c/t2-swarm/reflect-review-00-qwen-stub-00.final.md
  contract: /tmp/d09/out/s12c/return-contract.yaml
exit=11
tier_reached: 1
reviewer_count: 1
merge_method: single-reviewer-fallback
.reflect-exitcode
return-contract.yaml
t2-swarm
wrapper-result.yaml
```

A score below 0.80 degrades even when present; a scorer status `partial` (or `failed`) degrades even with a high score; one reviewer gives Tier 1 and no scorer session (no `t2-adversarial` folder). `--reviewers 1` is kept as the "negative witness"; other values are clamped to 2 to 4. (source: real run at the tag; `contract.py:278,299,306,325`; tier and merge method `ensemble.py:772-773`; clamp `config.py:335`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 13, Reviewer isolation: a staged change blocks with `dirty`, a clean tree passes `[LOCAL-WRITE]`

`--isolate-reviewers` is off by default. When on, the wrapper checks that the files the audit covers have no tracked uncommitted change, then runs the reviewers against a temporary `git worktree` of the audited commit. A dirty file stops the run before any reviewer starts.

**Do:**

```bash
cd /tmp/d09/repo && {
printf 'dirty\n' >> app.txt && git add app.txt && git status --short
D09_SCORE=0.9 PATH="/tmp/d09/stub:$PATH" superclaude reflect run TASK.md --transport stub --isolate-reviewers --output /tmp/d09/out/s13a; echo "exit=$?"
ls -A /tmp/d09/out/s13a
grep -E '^(verdict|status|reason|reviewer_isolation|audit_tree_dirty|write_status):' /tmp/d09/out/s13a/wrapper-result.yaml
git reset -q HEAD app.txt && git checkout -q -- app.txt && git status --short
D09_SCORE=0.9 PATH="/tmp/d09/stub:$PATH" superclaude reflect run TASK.md --transport stub --isolate-reviewers --output /tmp/d09/out/s13b; echo "exit=$?"
grep -E '^(verdict|reason|reviewer_isolation|audit_tree_dirty):' /tmp/d09/out/s13b/wrapper-result.yaml
git worktree list
}
```

(If the `cd` fails, the braces make the whole group skip, so `git checkout -- app.txt` never runs in a repository that is not the fixture.)

**Expected result:**

```text
M  app.txt
?? TASK.md
reflect: blocked (dirty)
exit=2
.reflect-exitcode
wrapper-result.yaml
verdict: blocked
status: stopped-precondition
reason: dirty
write_status: not-attempted
reviewer_isolation: stopped-precondition
audit_tree_dirty: true
?? TASK.md
exit=0
verdict: pass
reason: pass
reviewer_isolation: snapshot-children-only
audit_tree_dirty: false
/tmp/d09/repo  <HEAD7> [integration]
```

`TASK.md` shows as untracked (`??`) because it was never committed; untracked files never count as dirty. The last line shows the first 7 characters of `<HEAD>`. The blocked run writes no reviewer folders and no `reflect_post:` block. After the clean run, `git worktree list` shows only the sandbox repository: the temporary snapshot is removed. (source: real runs at the tag; dirty probe `config.py:112-152`; STOP and `stopped-precondition` `runner.py:724-730`; snapshot `config.py:155-240`; `SKILL.md:251-258`)

**Known defect, record as a note (do not mark FAIL):** if the only tracked change is an **unstaged** edit (status ` M app.txt`) and it is the first line of `git status --short`, the dirty probe misses it and the run goes ahead (`audit_tree_dirty: false`, verdict `pass`). The author reproduced this at the tag. Cause by code reading: `_git` strips the whole output (`config.py:78`), which removes the leading space of the first status line, and the path is then read from the wrong column (`config.py:141`). With two unstaged edits the second one is detected (the author's run printed `blocked (dirty)`). The step above uses `git add` so that the status code has no leading space.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 14, Three `blocked` preflight and write-back rules, exit 2 `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d09/repo
cat > INCOMPLETE.md <<'EOF'
---
id: TASK-D09-INCOMPLETE
status: Doing
---

# Task: unfinished

- [ ] Write app.txt
- [ ] Final gate: superclaude reflect run INCOMPLETE.md
EOF
printf '# Task without frontmatter\n\n- [x] Write app.txt\n' > NOFM.md
cp INCOMPLETE.md /tmp/d09/incomplete.before; cp NOFM.md /tmp/d09/nofm.before
D09_SCORE=0.9 PATH="/tmp/d09/stub:$PATH" superclaude reflect run INCOMPLETE.md --transport stub --output /tmp/d09/out/s14a; echo "exit=$?"
ls -A /tmp/d09/out/s14a
D09_SCORE=0.9 PATH="/tmp/d09/stub:$PATH" superclaude reflect run NOFM.md --transport stub --output /tmp/d09/out/s14b; echo "exit=$?"
SCBIN=$(command -v superclaude); PATH=/usr/bin:/bin command -v claude || echo "no claude on the reduced PATH"
if ! PATH=/usr/bin:/bin command -v claude >/dev/null; then
  PATH=/usr/bin:/bin "$SCBIN" reflect run TASK.md --transport stub --output /tmp/d09/out/s14c; echo "exit=$?"
else
  echo "SKIPPED: a real claude is on /usr/bin:/bin; mark s14c UNVERIFIED instead of running it"
fi
for d in s14a s14b s14c; do grep -E '^(verdict|reason|write_status):' /tmp/d09/out/$d/wrapper-result.yaml | paste -sd' ' -; done
cmp INCOMPLETE.md /tmp/d09/incomplete.before && cmp NOFM.md /tmp/d09/nofm.before && echo "both task files unchanged"
```

**Expected result:** (if the reduced `PATH` still finds a `claude`, skip the third run and note it)

```text
reflect: blocked (phase-incomplete)
exit=2
.reflect-exitcode
wrapper-result.yaml
reflect: blocked (frontmatter-missing)
  report: /tmp/d09/out/s14b/t2-swarm/merged.md
  contract: /tmp/d09/out/s14b/return-contract.yaml
exit=2
no claude on the reduced PATH
reflect: blocked (claude-binary-missing)
exit=2
verdict: blocked reason: phase-incomplete write_status: not-attempted
verdict: blocked reason: frontmatter-missing write_status: frontmatter-missing
verdict: blocked reason: claude-binary-missing write_status: not-attempted
both task files unchanged
```

An unchecked item before the gate line blocks before any reviewer runs. A task file without frontmatter is audited (the scores pass) but cannot take the `reflect_post:` block, so the pass is turned into `blocked`. A missing `claude` blocks before any launch. (The guide author ran the third command with the venv's `superclaude` by absolute path, which is what `SCBIN` does here.) (source: real run at the tag; phase rule `runner.py:313-370`; preflight `runner.py:373-390`; `frontmatter-missing` `runner.py:165-167`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 15, Configuration stops, exit 2 `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d09/repo && {
PATH="/tmp/d09/stub:$PATH" superclaude reflect run TASK.md --transport stub --output /tmp/d09/out/.claude/skills/x; echo "exit=$?"
ls -A /tmp/d09/out/.claude/skills/x; grep -E '^(verdict|reason):' /tmp/d09/out/.claude/skills/x/wrapper-result.yaml
mkdir -p /tmp/d09/nogit && cp TASK.md /tmp/d09/nogit/TASK.md
PATH="/tmp/d09/stub:$PATH" superclaude reflect run /tmp/d09/nogit/TASK.md --transport stub; echo "exit=$?"
ls -A /tmp/d09/nogit
mkdir -p /tmp/d09/mrepo && cd /tmp/d09/mrepo && git init -q -b master . && printf 'x\n' > a.txt && git add a.txt
git -c user.name=d09 -c user.email=d09@example.invalid commit -q -m "d09 master base" && cp /tmp/d09/repo/TASK.md .
superclaude reflect run TASK.md --print-command; echo "exit=$?"
superclaude reflect run TASK.md --base master --print-command; echo "exit=$?"
}
```

**Expected result:**

```text
Error: --output must not be under .claude/{skills,agents,commands}: /tmp/d09/out/.claude/skills/x
exit=2
wrapper-result.yaml
verdict: blocked
reason: config-error
Error: base-unresolved: 'integration' did not resolve; pass --base <ref> or set frontmatter start_commit
exit=2
TASK.md
Error: base-unresolved: 'integration' did not resolve; pass --base <ref> or set frontmatter start_commit
exit=2
claude --print --verbose --no-session-persistence --max-turns 250 --output-format stream-json --model opus
/sc:reflect --mode post --diff master --tasklist /tmp/d09/mrepo/TASK.md --depth standard --output /tmp/d09/mrepo/reflect/post/<12 hex>
exit=0
```

A configuration stop happens before the runner. When `--output` was given, the wrapper still writes a `blocked` / `config-error` sidecar there, even for the refused `.claude/skills` path; without `--output` it writes none. Outside a git repository, and in a repository that has no `integration` branch, there is no base: the message names `'integration'`, the new default. `--base master` supplies the base explicitly and the prompt then carries `--diff master`. (source: real runs at the tag; `.claude` check `config.py:365-368`; base `config.py:44,81-109`; config stop and sidecar `commands.py:388-428`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 16, `--fix` on a `degraded` audit applies nothing; exit 10 is code-only `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d09/repo
before=$(wc -l < /tmp/d09/stub/prompts.log)
PATH="/tmp/d09/stub:$PATH" superclaude reflect run TASK.md --transport stub --fix --depth deep --output /tmp/d09/out/s16; echo "exit=$?"
ls -A /tmp/d09/out/s16
grep -E '^(reason|fix_iterations|fix_converged):' /tmp/d09/out/s16/wrapper-result.yaml
echo "new prompts: $(( $(wc -l < /tmp/d09/stub/prompts.log) - before ))"; tail -1 /tmp/d09/stub/prompts.log | cut -c1-15
grep -c remediation /tmp/d09/out/s16/return-contract.yaml
```

**Expected result:**

```text
reflect: degraded (null-convergence)
  report: /tmp/d09/out/s16/t2-swarm/merged.md
  contract: /tmp/d09/out/s16/return-contract.yaml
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

The only new session is the scorer: no `/sc:implement` session and no `fix-1-*` files. A `degraded` or `blocked` audit is never auto-fixed. The loop would apply a corrective plan only after a `halted` audit classified auto-fixable (drift or necessary deviations, no regression or human-decision flag) that names a `remediation_plan_path`: it then starts `/sc:implement <remediation_plan_path>` with the breaker variable set, at most `--max-fix-iterations` times (default 2). The ensemble contract has no remediation field (`0` above) and is never `halted`, so exit 10 and the apply step cannot be produced by hand; record them as checked by code reading. (source: real run at the tag; loop `runner.py:744-790`; never-fix rule `runner.py:754-759`; classification `contract.py:384-419`; apply `runner.py:582-608`; ensemble contract `ensemble.py:787-835`)

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 17, Default `openai_compat` transport without credentials: traceback, exit 1 `[LOCAL-WRITE]`

**Do:**

```bash
cd /tmp/d09/repo
env -u T2ProxyUrl -u T2ProxyKey -u T2Model01 -u T2Model02 -u T2Model03 -u T2Model04 -u T2Model05 -u T2Model06 -u T2Model07 -u T2Model08 -u T2Model09 PATH="/tmp/d09/stub:$PATH" superclaude reflect run TASK.md --output /tmp/d09/out/s17 > /tmp/d09/out/s17.log 2>&1; echo "exit=$?"
head -1 /tmp/d09/out/s17.log; tail -1 /tmp/d09/out/s17.log
ls -A /tmp/d09/out/s17; grep -E '^(verdict|reason):' /tmp/d09/out/s17/wrapper-result.yaml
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

The missing-credential error is raised inside the run, after the configuration check, so the crash handler writes a `blocked` / `runner-error` sidecar and re-raises: the exit code is Python's 1, not the verdict code 2. Scripts must treat any non-zero exit as a failure. Record as observed-as-coded. (source: real run at the tag; crash handler `commands.py:435-468`; message `cli/swarm/transports/openai_compat.py:149-165`)

**Historical record (tag v6.4.0).** The `exit=1` and the traceback in the expected result above are what the tag did. This was repaired after the tag (issue 564): on a build that includes the repair the same command prints `exit=2`, a first log line `reflect: blocked (runner-error): T2 proxy env contract incomplete; missing: ...`, no traceback, and the same `verdict: blocked` / `reason: runner-error` in `wrapper-result.yaml`.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

### Tier C: real sessions and proxy reviewers (not run by the guide author)

#### Step 18, Stub reviewers with the real `claude` scorer `[CLAUDE-SESSION]`

**Do:** (no stand-in on the `PATH`; one headless `claude --print` session, a few minutes)

```bash
cd /tmp/d09/repo
superclaude reflect run TASK.md --transport stub --output /tmp/d09/out/s18; echo "exit=$?"
grep -E '^(verdict|reason):' /tmp/d09/out/s18/wrapper-result.yaml
grep -E '^adversarial_(convergence_score|subrun_status):' /tmp/d09/out/s18/return-contract.yaml
ls /tmp/d09/out/s18/t2-adversarial; [ -s /tmp/d09/out/s18/t2-adversarial/adversarial-stdout.json ] && echo "session output present"
```

**Expected result:** `UNVERIFIED (not run: needs the claude CLI and a model call)`. By code reading (`ensemble.py:514-561,582-598`; `contract.py:263-326`): `exit=0` or `exit=11`, never a traceback. The scoring session runs `/sc:adversarial --compare <three reviewer files> --suspect-source <same> --output /tmp/d09/out/s18/t2-adversarial` under the reviewer profile (no `--dangerously-skip-permissions`, no `--tools default`). If it writes `t2-adversarial/adversarial/return-contract.yaml` with status `success` and a score of 0.80 or more, the verdict is `pass` (exit 0); with no contract `null-convergence`, with a lower score `low-convergence`, with status `partial` or `failed` `degraded-subrun-partial` (all exit 11). Which one you get depends on the model and on your permission settings. The sidecar `verdict` must match the exit code (pass 0, degraded 11).

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 19, Live proxy reviewers (`openai_compat`) `[PROXY]` `[CLAUDE-SESSION]`

**Do:** (credentials in your shell as listed in Preconditions; three proxy calls plus one scorer session)

```bash
cd /tmp/d09/repo
for v in T2ProxyUrl T2ProxyKey T2Model01 T2Model02 T2Model03; do [ -n "$(printenv "$v")" ] && echo "$v set" || echo "$v MISSING"; done
superclaude reflect run TASK.md --output /tmp/d09/out/s19; echo "exit=$?"
ls /tmp/d09/out/s19/t2-swarm
grep -E '^(reviewer_count|t2_model_class_diversity|t2_vendor_diversity|adversarial_convergence_score):' /tmp/d09/out/s19/return-contract.yaml
grep -E '^(verdict|reason):' /tmp/d09/out/s19/wrapper-result.yaml
```

**Expected result:** `UNVERIFIED (not run: needs proxy credentials and paid model calls)`. By code reading: five `set` lines (stop if any is `MISSING`; with fewer than three model slots the run stops with a traceback naming the pool size, `cli/swarm/commands.py:589-609`). `t2-swarm` holds `reflect-review-00-<model>.final.md`, `-01-` and `-02-` files named after your `T2Model01`..`03` values, plus `merged.md`, `return-contract.yaml` and `done.json`. With three successful reviewers: `reviewer_count: 3` and `t2_model_class_diversity: full`. When all three models come from one vendor, `t2_vendor_diversity: single` gives `degraded` / `single-vendor` (exit 11) unless you add `--allow-single-vendor` (`contract.py:285-287`). When a reviewer fails, up to two fallback reviewers from `T1Model01`/`T1Model02` are tried and the contract gains a `t2_fallback:` block (`ensemble.py:359-390,833-834`). The final verdict depends on the scorer as in Step 18. The sidecar `verdict` must match the exit code.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 20, `/sc:reflect` in Claude Code `[CLAUDE-SESSION]`

**Do:** start `claude` in `/tmp/d09/repo` and send these two prompts, one at a time (replace `<HEAD>` with the Step 6 commit id):

```text
/sc:reflect --mode pre --tasklist TASK.md
```

```text
/sc:reflect --mode post --diff <HEAD> --tasklist TASK.md --no-promote --output /tmp/d09/out/s20
```

Then, in a shell:

```bash
grep -E '^(contract_version|status|mode|onboarding_ran):' /tmp/d09/out/s20/return-contract.yaml
```

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session and model use)`. By code reading:

- First prompt: the skill stops without an audit, because `--mode pre` needs `--spec` ("pre-execution reflection has nothing to reflect against"), and reports `status: stopped-precondition`. The wording is the model's; the stop is the rule (`commands/reflect.md:30-32`; `SKILL.md:118`).
- Second prompt: an audit of the task file against `<HEAD>`; no promotion move (`--no-promote`). The shell check prints `contract_version: "1.9.0"`, a `status:` of `success`, `partial` or `failed`, `mode: post` and `onboarding_ran: false` (`SKILL.md:725-736`). The findings are the model's judgement and are not fixed; the field names are. If the file is missing, mark FAIL and note what the session printed.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

#### Step 21, `/sc:reflect --t2-engine` selects the Tier 2 engine `[CLAUDE-SESSION]`

**Do:** in the Claude Code session of Step 20, send each prompt (the `--mode pre` form needs a spec, so write `/tmp/d09/spec.md` with any two sentences first):

```text
/sc:reflect --mode pre --spec /tmp/d09/spec.md --tier 2 --t2-engine legacy --output /tmp/d09/out/s21a
```

```text
/sc:reflect --mode pre --spec /tmp/d09/spec.md --tier 2 --t2-engine bogus --output /tmp/d09/out/s21b
```

**Expected result:** `UNVERIFIED (not run: needs a Claude Code session and model use)`. By code reading (`SKILL.md:87,309-317,472`): the flag is read at the start of Wave 3 and only when the final tier is 2; `legacy` never calls the panel code and runs the Wave 3 rotation, `panel` is the default when the flag is absent, `shadow` also runs the panel offline under `<output>/panel/`; any other value stops the skill (`SKILL.md:87`: "any other value STOPs"). Both the requested and effective engine are written to `tier_decision.yaml`, and the contract line `t2_engine_requested:` holds the value as passed (`panel` when absent, `null` when the final tier is 1). A `--depth quick` or `--tier 1` run never reads the flag (`SKILL.md:317,325`). The wording of the stop is the model's; the rule is the skill's.

**Pass/Fail:** ☐ PASS ☐ FAIL, notes: `______`

---

## Edge cases (optional but recommended)

Run these from `/tmp/d09/repo` after Step 17.

| Try this | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `[FREE]` `superclaude reflect run TASK.md --depth quick --print-command; echo "exit=$?"` | `Error: Invalid value for '--depth': 'quick' is not one of 'standard', 'deep'.` and `exit=2` (real run) | `commands.py:254` | ☐ |
| `[FREE]` `superclaude reflect run TASK.md --transport http; echo "exit=$?"` | `Error: Invalid value for '--transport': 'http' is not one of 'openai_compat', 'stub'.` and `exit=2` (real run) | `commands.py:264` | ☐ |
| `[LOCAL-WRITE]` `D09_SCORE=0.9 PATH="/tmp/d09/stub:$PATH" superclaude reflect run TASK.md --transport stub --reviewers 9 --output /tmp/d09/out/e1; echo "exit=$?"; grep '^reviewer_count' /tmp/d09/out/e1/return-contract.yaml` | `exit=0`, `reviewer_count: 4` (clamped to 4; real run) | `config.py:335` | ☐ |
| `[LOCAL-WRITE]` `D09_SCORE=0.9 D09_STUB_EXIT=1 PATH="/tmp/d09/stub:$PATH" superclaude reflect run TASK.md --transport stub --output /tmp/d09/out/e2; echo "exit=$?"` | `reflect: degraded (null-convergence)` and `exit=11`: a scorer session that exits non-zero is ignored even if it wrote a contract (real run) | `ensemble.py:553-555` | ☐ |
| `[FREE]` `PATH="/tmp/d09/stub:$PATH" superclaude reflect run /tmp/d09/nogit/TASK.md --base HEAD --print-command; echo "exit=$?"` | `Error: head-unresolved` and `exit=2` (real run): `--base` replaces the merge-base, but `HEAD` must still resolve | `config.py:98-99,316` | ☐ |

## Cleanup

```bash
cd /tmp && rm -rf /tmp/d09
```

The stand-in `claude` lived only in `/tmp/d09/stub` and was on the `PATH` only for the commands that set it. Tier A wrote nothing. If you used the `sc` function, also remove its throwaway home (`case "$TH" in /tmp/*) rm -rf -- "$TH";; esac`, which removes it only if `$TH` starts with `/tmp/`). What stays under your real `~/.claude` after Tier C is what the installed hooks write for any Claude Code session.

## Overall result

☐ **PASS**: capability works as documented for `v6.4.0` (tag f06c16c61)
☐ **FAIL**: see failing step(s) above

**Tester:** `<name>`  **Date:** `<date>`  **Build:** `v6.4.0 (f06c16c61)`
