# Reflect CLI Tools — Reflect Gate Guide

> **Not reachable today.** On the current review route (every CLI run) no remediation
> plan is written, so the apply loop described here never runs; `--fix` only prints a warning and nothing is fixed.

This guide covers the `superclaude reflect run` CLI gate, whose apply loop was
introduced by PR #159. It explains:

- what the command does,
- when to use it,
- how to run it,
- the full flag surface and defaults,
- the auto-fixable vs human-required carve-out of the apply loop,
- exit codes and fail-closed semantics,
- how it fits into the **task / per-phase gate → audit → verdict → promote** workflow,
- and the `superclaude reflect contract-status` readiness check.

---

## 1) Release Summary (What was finalized)

### What PR #159 added to the audit-only v1

> **Not reachable today.** On the current review route (every CLI run) no remediation
> plan is written, so the apply loop described here never runs; `--fix` only prints a warning and nothing is fixed.

The shipped v1 of `superclaude reflect run` was **audit-only**: it launched a
single `/sc:reflect --mode post` pass, parsed `return-contract.yaml`, derived a
fail-closed 4-state verdict, and wrote a `reflect_post:` block back into the
tasklist frontmatter. It never repaired anything — a HALTED audit was terminal.

PR #159 evolves that command into a **bounded auto-fix engine** while keeping the
v1 fail-closed contract intact. The new engine runs a state machine:

```text
audit → derive 4-state verdict → classify (auto-fixable vs human-required)
      → [auto-run the corrective artifact → re-verify] (bounded) → promote (gated)
```

The corrective artifact is a `/sc:workflow` plan at every `--depth`: reflect
writes it and the wrapper runs it with `/sc:implement <remediation_plan_path>`.
(Before 6.1.0, `--depth deep` wrote an MDTM task file run with `/task`; that
route was removed.)

The new wrapper surface is intentionally narrow (the heavy reflect logic — waves,
tiers, the 4-category deviation taxonomy, promotion mechanics — stays inside the
`sc-reflect-protocol` skill). What PR #159 adds is **only**:

- the bounded **auto-fix loop** (`--fix/--no-fix`, `--max-fix-iterations`; not reachable today),
- the **`SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE` recursion breaker**,
- the **`--base`** per-phase audit-scope override,
- the **`--promote` default flip** (promotion is now on by default),
- and consumption of the `remediation_plan_path` contract field (the older
  `remediation_task_path` field stays in the schema so old reports load, but the
  wrapper ignores it).

The wrapper consumes `return-contract.yaml`; it never re-derives a verdict from
raw diffs. Implementation lives in `src/superclaude/cli/reflect/` (`commands.py`,
`config.py`, `runner.py`, `contract.py`, `models.py`).

### The state machine (the heart of the engine)

> **Not reachable today.** On the current review route (every CLI run) no remediation
> plan is written, so the apply loop described here never runs; `--fix` only prints a warning and nothing is fixed.

1. **Recursion-breaker check.** If `SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE=1`, exit
   `0` immediately ("nested gate suppressed") before any audit runs.
2. **Audit (A).** Launch `/sc:reflect --mode post --diff <BASE> --tasklist <file>
   --depth <d>` (plus `--remediate` on the single-process route when `--fix` is set) as a top-level
   `claude --print` subprocess.
3. **Derive verdict.** Parse `return-contract.yaml` into one of four states:
   `pass` / `halted` / `degraded` / `blocked` (first-match-wins ordering:
   `blocked → degraded → halted → pass`).
4. **Classify + act.**
   - `PASS` → converged. Promote if eligible.
   - `HALTED` **auto-fixable** (drift/necessary only) → auto-run the corrective
     artifact (B), then re-verify (back to A):
     `/sc:implement <remediation_plan_path>`.
   - `HALTED` **human-required** (regression / human-decision / gaps) → terminal
     HALT, no auto-fix, no promote.
   - `DEGRADED` / `BLOCKED` → audit untrusted, never auto-fixed.
5. **Bound.** The loop runs at most `--max-fix-iterations` apply→verify cycles
   (default 2). Non-convergence after the bound → terminal HALT.

Convergence = the loop reaches `PASS`. Only a clean (or successfully auto-fixed)
`PASS` exits `0`.

---

## 2) Command Reference — When and How to Use

## `superclaude reflect run`

### What it does

Runs the post-execution reflect gate for a single MDTM task file. For Tier 2
(`--depth standard|deep`), it routes through the local ensemble driver, which
uses the swarm dispatch surface to fan out across heterogeneous reviewers and
writes the pinned `return-contract.yaml`. The Tier-1 grounded path remains the
single `/sc:reflect --mode post` top-level `claude --print` subprocess path. The
wrapper parses `return-contract.yaml`, derives a fail-closed 4-state verdict,
and writes a
`reflect_post:` block back into the tasklist frontmatter. Only a clean, full,
non-degraded Tier-2 pass exits `0`.

### Use when

- You are gating a completed MDTM task (O1) or an end-of-phase tasklist (O2) and
  want an independent, anti-bias adherence audit before promotion.
- You want a fail-closed gate: regression, human-decision items, degraded audits,
  and crashes must HALT rather than silently pass.

### Syntax

```bash
superclaude reflect run <tasklist_path> [options]
```

`<tasklist_path>` is the absolute (or resolvable) path to the MDTM task file whose
`reflect_post:` frontmatter block this command writes back. The process exit code
**is** the fail-closed verdict code.

### Key options

The exact option set and defaults below are read from
`src/superclaude/cli/reflect/commands.py`.

- `--fix` / `--no-fix` — does nothing: nothing is fixed.
  **Default: `--no-fix`**. With `--fix` the run prints a warning and reviews as usual,
  because the current review route writes no remediation plan to apply.

**What the reviewers receive.** The task file and the change itself (the working tree against the base, plus new files git does not ignore) are sent to the configured external reviewer models. A file is never sent when its name or folder marks it as a secret (for example `.env*`, `*.pem`, `*.key`, `id_rsa*`, `*secret*`, `*credential*`, anything under `.ssh/`, `.aws/`, `secrets/` or `private/`). When such a file was removed or altered, no file content is sent at all. When the change edits a `.gitignore`, no untracked file is sent, so the change cannot decide which local files leave the machine. Without `--base`, a `start_commit` in the task file is used only when it is at or before the fork point from the remote's development branch (else its default branch); otherwise that fork point is used, and with neither nothing is sent. With `--isolate-reviewers` only committed content is sent; an untracked file is listed as left out. A name filter cannot find a secret written inside an ordinary file, and cannot catch a copied secret or an ignored secret file renamed to an ordinary name.

**What decides the verdict.** Each reviewer ends with a structured block. A regression or drift finding that cites a changed file or the task file halts the check, and so does a `fail` verdict or a request for a human decision. An answer without a readable block does not count as a reviewer. When anything was left out or cut, or the change is empty, the result is degraded, never a pass. All findings are written to `t2-findings.yaml` in the output folder.
- `--max-fix-iterations N` — no effect today; it bounds the apply loop, which does not run.
  **Default: `2`.**
- `--base <ref>` — explicit audit base ref (a single ref vs the working tree).
  **Highest precedence** over frontmatter `start_commit` and the
  `git merge-base HEAD integration` fallback (`integration` is the default base
  branch; `master` would compute the wrong base). Stored verbatim as a single ref
  (never a `<ref>..HEAD` range).
- `--promote` / `--no-promote` — allow reflect's gated Wave-7 promotion.
  **Default: `--promote`.** O2 (per-phase) callers pass `--no-promote`.
- `--reachability` / `--no-reachability` — enable the §6.1 step-5.6 contracted-sink
  reachability & oracle-admissibility gate (UC-2). **Default: `--reachability`.** Pass
  `--no-reachability` for a telemetry-only skip.
- `--depth standard|deep` — reflect depth passthrough (POST never runs quick).
  **Default: `standard`.** Both values take the Tier-2 ensemble route.
- `--transport openai_compat|stub` — Tier-2 reviewer transport.
  **Default: `openai_compat`.** Use `stub` for deterministic, credit-free CI.
- `--reviewers N` — Tier-2 reviewer slots. **Default: `3`.** Values 2-4 are
  clamped to the supported range; `1` is preserved for the negative witness path.
- `--isolate-reviewers` / `--no-isolate-reviewers` — opt in to L2 reviewer
  isolation: ground the Wave-3 reviewers (Tier-1 audit child + adversarial scorer)
  in an isolated `git worktree` snapshot of the committed audit ref, never the live
  shared worktree, so a reviewer can never read another session's mid-commit state
  or mutate the repository it is auditing. **Default: `--no-isolate-reviewers`** —
  OFF preserves today's dirty-tree-audit behavior (#153) byte-for-byte. When ON, a
  non-committable (dirty / uncommitted / unresolvable-base / HEAD-moved) audit
  target STOPs with `status: stopped-precondition` → **BLOCKED** (exit 2).
- `--tier2-fallback` / `--no-tier2-fallback` — enable the Tier-2 reviewer fallback
  model ladder: after primary reviewer retry + salvage, a bounded
  `T1Model01` → `T1Model02` quorum top-up dispatches one more reviewer against a
  distinct fallback model so a single transient primary Tier-2 reviewer failure no
  longer collapses a deep run to Tier-1 (**DEGRADED**, exit 11). **Default:
  `--tier2-fallback`.** It is derived OFF automatically for `--transport stub` (the
  vendor-distinct stub pool already certifies), and `--no-tier2-fallback` forces the
  credit-free / deterministic lane. The fallback is additive and
  **verdict-honesty-preserving**: it never flips a verdict — when a genuine failure
  cannot be repaired the run STAYS **DEGRADED** (exit 11), and the emitted
  `t2_fallback` contract block only explains *why* it could not help. See the
  subsection below.
- `--tmux` — run inside a detached tmux window so you can watch the run live.
  A preview (`--dry-run` or `--print-command`) never opens a window.
- `--resume` — skip the launch when the prior `reflect_post` is a `pass` on the
  current HEAD and nothing changed since: the task file text is the same (its
  `reflect_post` block aside) and there is no other uncommitted or untracked
  change, apart from untracked files in the output folder.
- `--dry-run` — derive + preflight + print the plan of the route that would run
  (same text as `--print-command`), but do **not** launch the subprocess or edit
  the task file. A preview that finds a startup blocker exits 2.
- `--print-command` — print the plan of the route that would run and exit without
  launching. For `--depth standard|deep` (every CLI run) that is the Tier-2
  reviewer brief plus the conditional scorer: its `claude` argv and its
  `/sc:adversarial` stdin, with symbolic reviewer paths. The Tier-1
  `/sc:reflect --mode post` prompt is printed only on the single-process route,
  which no CLI run takes.
- `--output <dir>` — pinned output directory.
  **Default: `<task-dir>/reflect/post/<short-sha>/`** (the short SHA is `HEAD[:12]`,
  the 12-char prefix of the resolved HEAD). It must **not** resolve under
  `.claude/{skills,agents,commands}` (a reflect STOP → exit 2).
- `--allow-single-vendor` — do not flag **DEGRADED** (exit 11) on single-vendor
  Tier-2 reviewer diversity (suppresses the single-vendor degradation trigger;
  single-vendor is a DEGRADED signal, not a HALTED one).
- `--timeout <seconds>` — subprocess timeout. **Default: `3600`.** A child
  timeout (rc `124`) routes to `blocked` (exit 2).

> **On the executor model.** The `run` command does **not** expose an
> `--executor-model` flag. The anti-self-confirmation executor class is resolved
> internally (`config.py`): first from the `EXECUTOR_MODEL_CLASS` environment
> variable, then from the tasklist frontmatter key `executor_model_class`, and is
> passed through to reflect as `--executor-model` only when present. Persist
> `executor_model_class` in the tasklist frontmatter so reviewers differ from the
> executor.

### Tier-2 fallback model ladder

A `--depth deep` run fans out N Tier-2 reviewers, each bound to a distinct external
model. Before the fallback ladder, a single transient reviewer failure (timeout /
proxy error / unsalvageable parse error) could drop the surviving quorum below two
heterogeneous reviewers, collapsing the run to Tier-1 and routing **DEGRADED**
(exit 11) even when one more reviewer against a different model would have restored
the quorum.

The fallback ladder (`--tier2-fallback`, default ON) closes that reliability gap. It
runs **after** primary retry + salvage, as a bounded, sequential top-up:

- If the surviving primaries already satisfy the Tier-2 gate (≥2 reviewers, full
  model-class diversity, multi-vendor unless `--allow-single-vendor`), it is a no-op.
- Otherwise it dispatches **at most one** `T1Model01` reviewer, re-evaluates the
  quorum, and only then escalates to **at most one** `T1Model02` reviewer — never
  more than one attempt per ladder slot, and bounded by the run's own wall-clock
  budget (`--timeout`).
- A successful fallback reviewer is appended to the contributing set **before** the
  contract is built, so `reviewer_count`, both diversity axes, and `merge_method`
  recompute over the augmented set and the **unchanged** verdict chain certifies
  Tier-2 on its own existing rules.

**Verdict honesty.** The ladder is additive telemetry — it never sets a degraded
field itself. When a genuine failure cannot be repaired (both ladder slots
attempted and still short, the T1 pool unconfigured, or the wall-clock spent), the
run STAYS **DEGRADED** (exit 11) via the existing first-match `degraded-tier1`
trigger; the emitted `t2_fallback` contract block records only *why* the top-up
could not help (`terminal_reason`, the per-attempt ledger, and the preserved
primary failures). No proxy credential value ever appears in the contract.

**Transport lanes.** `--transport stub` certifies on its own vendor-distinct stub
pool, so the ladder is derived OFF there (credit-free / deterministic CI). On the
default `--transport openai_compat` lane, real fallback dispatch rides a **dedicated
T1 proxy contract** (`T1ProxyUrl` / `T1ProxyKey` / `T1Model0N`), enabled after a
`needs_human_decision` confirmation of that contract; if the T1 environment is
incomplete at dispatch the ladder degrades gracefully to `fallback_config_missing`
rather than failing the run.

### Examples

```bash
# Audit-only: one reflect pass, no promote
superclaude reflect run path/to/TASK.md --no-fix --no-promote

# O1 — whole-tasklist gate: deep Tier-2 audit, promote by default
superclaude reflect run .dev/tasks/to-do/TASK-RF-XXXX/TASK.md --depth deep --promote

# O2 — per-phase gate: scope the audit to phase-N work, verify but do NOT promote
superclaude reflect run path/to/phase-3-tasklist.md \
  --depth deep --no-promote --base <phase-3-start-sha>

# Watch a run live in a detached tmux window
superclaude reflect run path/to/TASK.md --tmux

# Preview the route that would run (reviewer brief + conditional scorer argv and stdin) without launching anything
superclaude reflect run path/to/TASK.md --depth deep --print-command

# Skip the launch when the prior verdict is a clean pass on the current HEAD
superclaude reflect run path/to/TASK.md --resume
```

## `superclaude reflect contract-status`

### What it does

Reports whether the `/sc:pr-submit` review-detection contract is ready to use.
It does not launch any reflect audit, start a `claude` subprocess, or touch a
tasklist.

### Syntax

```bash
superclaude reflect contract-status [--validate] [--repo OWNER/NAME] [--pr N]
```

- `--validate` — validate the existing file-based evidence before reporting.
  This writes a validation report next to the evidence it checked.
- `--repo OWNER/NAME` — the repository to compare against the validation
  metadata.
- `--pr N` — the pull request number to compare against the validation metadata.

### Output

The command prints plain `key: value` lines, including:

- `state:` — one of `missing`, `unlocked`, `unparseable`, `evidence_missing`,
  `validation_missing`, `validation_failed`, `stale`, `ready` or
  `declined_by_user`.
- `checked_paths:` — the files it looked at.
- `blocker_count:` (and a `blockers:` list when there are any).
- `next_command:` — what to run next. When the state is `ready` it suggests
  `/sc:pr-submit --monitor 3 --pr <N>`; for `validation_missing`,
  `validation_failed`, `stale`, `unlocked` or `evidence_missing` it suggests
  the same `contract-status` command with `--validate`.

```bash
# Check readiness for PR 123 on the fork
superclaude reflect contract-status --repo IronbellyOrg/IronClaude --pr 123

# Validate the evidence first, then report
superclaude reflect contract-status --validate --repo IronbellyOrg/IronClaude --pr 123
```

If `SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE=1` is set in your shell, this command
exits `0` at once without printing a report (see section 5.1).

---

## 3) The Auto-Fixable vs Human-Required Carve-Out

> **Not reachable today.** On the current review route (every CLI run) no remediation
> plan is written, so the apply loop described here never runs; `--fix` only prints a warning and nothing is fixed.

The engine never auto-applies a change a human must review. After a HALTED audit,
the wrapper classifies the result using **only existing contract fields** (no new
logic) via `classify_fix` in `contract.py`. It returns one of `auto-fixable`,
`human-required`, or `none`.

### HUMAN-REQUIRED → terminal HALT (no auto-fix, no promote)

The verdict is classified `human-required` (and the loop stops, exit `10`) on
**any** of these hard signals:

- `regression_present: true`
- `needs_human_decision: true` — the contract guarantees this is true **iff**
  `grounding-gaps.yaml` is non-empty, so a grounding-gaps-only audit lands here.
- `user_decision_required: true`
- `unauthorized_deviation_present: true`
- `deviation_count_by_class.regression > 0`

### AUTO-FIXABLE → auto-run the corrective artifact, then re-verify

The verdict is classified `auto-fixable` **only when no hard signal above is
present** and the deviation register is solely drift and/or necessary-class:

- `deviation_count_by_class.drift > 0`, **or**
- `deviation_count_by_class.necessary > 0`

On `auto-fixable`, the wrapper reads the remediation pointer from the contract
and runs it as its own top-level subprocess, then re-audits against the same
base:

- At every `--depth`, reflect writes a `/sc:workflow` plan and sets
  `remediation_plan_path`; the wrapper runs `/sc:implement <remediation_plan_path>`.
- `remediation_task_path` (an old report's MDTM pointer) is ignored.

If `remediation_plan_path` is absent on an auto-fixable verdict, the wrapper
**cannot repair** → terminal HALT (exit 10).

### `none` → clean

No drift, no necessary, no hard signal — nothing to fix.

> **The classifier is consulted only on a trustworthy HALTED result.** DEGRADED
> and BLOCKED verdicts are terminal upstream in `derive_verdict` and re-guarded in
> the runner loop, so they are never auto-fixed even if their deviation dict
> coincidentally carries `drift > 0`.

### Verdict → action summary

| Contract signal (post-audit)                            | Verdict   | `--fix` action                                | Promote?         |
|---------------------------------------------------------|-----------|-----------------------------------------------|------------------|
| `status: success` AND tier reached as expected          | PASS      | none (converged)                              | O1: yes / O2: no |
| `drift>0` and/or `necessary` only; no reg/human/gaps    | HALTED    | auto-run the plan pointer, re-verify          | only after PASS  |
| `regression_present: true` or `deviations.regression>0` | HALTED    | **none — terminal HALT**                      | never            |
| `needs_human_decision: true` (grounding-gaps non-empty) | HALTED    | **none — terminal HALT**                      | never            |
| `user_decision_required: true`                          | HALTED    | **none — terminal HALT**                      | never            |
| `unauthorized_deviation_present: true`                  | HALTED    | **none — terminal HALT**                      | never            |
| any degraded trigger                                    | DEGRADED  | **none — exit 11**                            | never            |
| child crash / timeout / contract-missing / bad-version  | BLOCKED   | **none — exit 2**                             | never            |

---

## 4) Exit Codes (the fail-closed contract)

The process exit code **is** the verdict code. Only `PASS` exits `0`. The mapping
is defined once on `Verdict.exit_code` in `models.py` and is never hardcoded a
second time.

| Verdict   | Exit code | Meaning                                                                    |
|-----------|-----------|----------------------------------------------------------------------------|
| `pass`    | **0**     | Clean (or successfully auto-fixed) full, non-degraded Tier-2 pass. The **only** exit-0 path. |
| `halted`  | **10**    | A trustworthy audit found deviations/partial work; human-required or non-convergent after the fix bound. |
| `degraded`| **11**    | Chain-critical reviewer/tooling loss made the audit untrustworthy — never auto-fixed. |
| `blocked` | **2**     | Child crash, timeout (rc 124), missing/unparseable contract, bad contract version, or a config/preflight STOP. |

A config or preflight STOP (for example, an `--output` resolving under
`.claude/{skills,agents,commands}`) routes to `blocked` (exit 2) before the
runner launches anything.

---

## 5) The Dual Termination Guarantee

The engine cannot loop forever. Two independent mechanisms jointly guarantee
termination.

### 5.1 The recursion breaker — `SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE`

When the wrapper spawns a child subprocess inside the fix subtree — both the
reflect audit AND every auto-run `/sc:implement` — it exports
`SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE=1` into that child's environment.

If a child's own terminal reflect gate then fires `superclaude reflect run` again,
the group callback in `commands.py` reads the marker at parse time and **exits `0`
immediately** ("nested gate suppressed") **before any audit runs** — and before
Click validates the tasklist path argument, so a nested gate on a since-moved file
still exits cleanly.

The truthy value is **exactly the string `"1"`**. Absent, empty, `"0"`, `"2"`, or
any other value does **not** suppress — those run normally. This prevents an
infinite wrapper ↔ remediation-tasklist recursion: the corrective tasklist
self-suppresses its own gate, and the **outer** wrapper owns the real
re-verification.

> **Warning.** The check runs in the `reflect` group, so it covers every
> `reflect` subcommand, `contract-status` included. If
> `SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE=1` is exported in your own shell, every
> `superclaude reflect ...` command prints
> `reflect-wrapper recursion breaker: nested gate suppressed` and exits `0` at
> once without doing anything. Run `unset SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE`
> before you run `reflect` by hand.

### 5.2 The iteration bound — `--max-fix-iterations`

> **Not reachable today.** On the current review route (every CLI run) no remediation
> plan is written, so the apply loop described here never runs; `--fix` only prints a warning and nothing is fixed.

Even with the recursion breaker, a non-converging fix loop is bounded by
`--max-fix-iterations` (default `2`). After N apply→verify cycles without reaching
`PASS`, the wrapper performs a terminal HALT (exit `10`), does **not** promote,
and surfaces the last `report_path` plus the `wrapper-result.yaml` sidecar. The
sidecar records `fix_iterations` (completed cycles) and `fix_converged` (a bool).

The marker kills *nested* gates; `--max-fix-iterations` kills a non-converging
*outer* loop. Together they guarantee the engine always terminates.

---

## 6) O1 vs O2 — The Two Gate Sites

The engine serves two gate sites with different invocation shapes. The wrapper has
no O2-detection surface, so the **caller** (generator) selects the shape.

### O1 — whole tasklist (terminal gate)

```bash
superclaude reflect run <tasklist.md> --depth deep --promote
```

- `--base` is omitted → the base resolves from the frontmatter `start_commit`
  (the whole-task base).
- Promote-by-default: the `task` adapter promotes
  `.dev/tasks/to-do/TASK-* → done/` once the verdict is a clean
  PASS.

### O2 — per-phase (end-of-phase gate)

```bash
superclaude reflect run <phase-N-file.md> --depth deep --no-promote --base <phase-N-start-sha>
```

- `--base <phase-N-start-sha>` pins the audit to phase-N work only (a single ref
  vs the working tree), so a phase-N gate does not audit whole-task scope.
- The **generator passes `--no-promote` explicitly** — there is no per-phase
  promotion adapter. Per-phase gates audit only; promotion lands once at
  the tasklist/release level.

> **Why `--no-promote` is the generator's job, not the wrapper's.** Since the
> `--promote` default flipped to on, an absent flag would default to promote-on.
> The wrapper does **not** force `--no-promote` for O2 (that would require
> thickening it with O2 detection). If the generator omits `--no-promote`,
> reflect's Wave-7 finds no per-phase adapter and safely skips
> (`adapter-unresolved`) — a defaulted O2 promote is a harmless no-op, never a
> mis-promote. The `--tmux` inner reinvocation forwards `--no-promote` explicitly
> for exactly this reason.

---

## 7) Fail-Closed Semantics (Important)

The engine is fail-closed by construction. The following invariants always hold.

- **DEGRADED and BLOCKED are never auto-fixed.** Only a *trustworthy* HALTED
  result is classified for repair. A degraded audit (chain-critical reviewer or
  tooling loss) or a blocked audit (crash, timeout, missing/bad contract) is
  terminal — even if its deviation dict carries `drift > 0`.
- **A failed apply HALTs — never PASSes.** If the auto-run corrective
  `/sc:implement` returns a non-zero exit code, the loop does **not**
  re-audit (a partial
  state would score garbage and risk a misleading verdict). The verdict is left at
  its HALTED state, the sidecar `reason` records `fix-apply-failed (rc=...)`, and
  the loop breaks **before** incrementing — so there is no audit on a failed apply.
- **Only PASS exits 0.** `halted → 10`, `degraded → 11`, `blocked → 2`.
- **An unwritable or stale frontmatter fails closed.** If the atomic, race-safe
  `reflect_post:` write-back cannot complete (the file changed since it was read,
  or the frontmatter is missing), a would-be PASS is downgraded to BLOCKED
  (exit 2). The `wrapper-result.yaml` sidecar is **always** written regardless, so
  the verdict signal survives even when the frontmatter write fails.
- **The `--tmux` sentinel is fail-closed.** A missing or
  garbage `.reflect-exitcode` sentinel is treated as `blocked` (exit 2), never
  success.
- **No-launch paths leave no artifacts.** `--dry-run` and `--print-command`
  print the preview and exit without launching the subprocess, editing the
  task file, creating the output directory, or writing the exit sentinel.

---

## 8) Quick Command Cheat Sheet

```bash
# Audit-only: single reflect pass, no promote
superclaude reflect run <task.md> --no-fix --no-promote

# O1 whole-tasklist gate: deep audit, promote by default
superclaude reflect run <task.md> --depth deep --promote

# O2 per-phase gate: scope to phase-N, do not promote
superclaude reflect run <phase-N.md> --depth deep --no-promote --base <phase-N-start-sha>

# Watch a run live in a detached tmux window
superclaude reflect run <task.md> --tmux

# Preview the route that would run (reviewer brief + conditional scorer) without launching
superclaude reflect run <task.md> --print-command

# Derive + preflight only, no launch, no file edit
superclaude reflect run <task.md> --dry-run

# Skip the launch if the prior verdict is a clean pass on the current HEAD
superclaude reflect run <task.md> --resume

# Allow a single-vendor Tier-2 reviewer set without HALTing
superclaude reflect run <task.md> --allow-single-vendor
```

---

## 9) Notes for Gate-Site Owners

- **Persist the right frontmatter.** O1 needs `start_commit` (whole-task base);
  O2 needs a per-phase `start_commit` surfaced to the gate as `--base <sha>`. Both
  benefit from `executor_model_class` so reviewers differ from the executor.
- **Generators must not clear the marker.** Never unset
  `SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE`; generators should additionally skip gate
  *emission* when it is already `=1` (belt-and-suspenders alongside the wrapper's
  own self-suppress).
- **Budget for one audit.** A deep Tier-2 audit is the dominant cost. The apply loop
  does not run today, so `--fix` adds no further audits.
- **Treat exit 11 and exit 2 as "do not promote, surface for a human."** Only an
  exit-0 PASS is promotable.
