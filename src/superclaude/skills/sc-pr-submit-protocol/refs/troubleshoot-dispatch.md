# Troubleshoot Dispatch (C3b) — seed verified findings to /sc:troubleshoot

This ref documents the seeding contract for dispatching **VERIFIED findings only** (those that passed
the C3a verify-before-remediate wave) to `/sc:troubleshoot`. It treats `/sc:troubleshoot` as a
**black box**: C3b constructs the invocation string + scope/issue seed; it does NOT reach inside
troubleshoot's waves or reimplement its escalation rubric. The real troubleshoot flag surface is
reused by reference (`~/.claude/skills/sc-troubleshoot-protocol/SKILL.md`, section "Wave 0: Parse + Validate Input").

## The seeding contract (per verified finding)

For each verified finding, construct:

- **issue description** ← the review finding `body` (Augment or Codex, named in the seed) +
  recommendation + evidence excerpt, so troubleshoot does not re-derive the symptom (FR-3.3).
- **`--scope <file:line>`** ← the finding's grounded `file:line` (T-320 asserts the dispatched
  `scope` contains the finding's file:line).
- **`--type <category>`** ← the rubric category (security / performance / tests / …), so troubleshoot
  skips its own auto-detect (`~/.claude/skills/sc-troubleshoot-protocol/SKILL.md`, section "Wave 0: Parse + Validate Input").
- **route** ← from `severity-routing.md`'s tier→route map (FR-3.2):
  - Medium → `--fix` (which **defaults to `--depth standard`** — the safe form).
  - High / Critical → `--depth deep --fix` (`--depth deep` forces troubleshoot's own Tier-2
    escalation; `~/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md`, section
    "Escalation decision (Wave 2)").
  - Low / Nit → **report-only**: troubleshoot is NOT called; the finding is recorded in the
    report-only list.

## Dedup groups (Augment and Codex on the same line)

A dedup group (`dedup_groups`: same path and line, `original_line` when `line` is null) is seeded
**once**: the issue description holds **every verified member's body, each labelled with its
reviewer** (for example "augment:" and "codex:"), so two different claims on one line are both fixed,
never silently merged. The group's route is its members' highest remapped tier; `--scope` is the
shared `file:line`. The group gets one diagnosis and one set of edits (no double fix), and
`fix_applied` is recorded for each member's `fix_key`. Unverified members are not in the seed.

## STOP — never emit `--depth quick --fix`

`--depth quick` with `--fix` is an explicit troubleshoot conflict
(`~/.claude/skills/sc-troubleshoot-protocol/SKILL.md`, section "Wave 0: Parse + Validate Input"). C3b emits ONLY `--fix` (Medium) or `--depth deep --fix`
(High/Critical) — **never `--depth quick --fix`**. Do not "optimize" the Medium route to
`--depth quick`; `--fix` alone already resolves to `--depth standard`.

## Batching + run-log ordering (FR-3.4)

- **Batch findings by file/area** so multiple findings in the same file become a single troubleshoot
  dispatch (T-330: 3 findings, same file → one batch).
- **Never exceed the round budget.** If the verified findings exceed the remaining round budget,
  **truncate and HALT with a summary** (T-331) rather than opening more cycles than `max_rounds`.
  Two exceptions when everything left is Medium: with more than one round left nothing is cut (one
  reviewed round takes every file); with one round left the final Medium fix (`SKILL.md` Wave 7),
  when allowed, replaces the cut round and is never truncated. A High or Critical keeps the cut.
- **Append the `route_decision` run-log event BEFORE invoking** troubleshoot (the write-ahead
  audit ordering, §11.3).

## The edit-application seam (load-bearing)

`/sc:troubleshoot --fix` **does NOT auto-apply edits** — `--fix` authorizes troubleshoot's Tier-3,
which deliberately stops at a `sc:workflow` plan (`/sc:implement` is always user-initiated;
`~/.claude/skills/sc-troubleshoot-protocol/SKILL.md`, section "Wave 6: Tier 3 — Remediation Chain";
`~/.claude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md`, section
"Phase C — Execution gate (always user-initiated)"). Therefore
`sc:pr-submit` uses troubleshoot for **diagnosis** and **OWNS the edit application itself** in its own
FSM `S3_FIXING` state (spec §5.1, `state-machine.md`). The dispatch here drives diagnosis; the
working-tree edit is applied by `sc:pr-submit`, not by troubleshoot. C3b also inherits troubleshoot's
**user-gated, never-auto-execute** discipline, which dovetails with the autonomy ceiling and the
`needs_human_decision` override (FR-4.4).

**Fix-layer check before an edit.** Apply nothing unless the published report's `**Status**:` header
is `success`: a report published as `blocked` (for example one that could not be sealed) can still
hold an `offer` row. Before applying any edit, also apply the pr-submit check of
`~/.claude/skills/sc-troubleshoot-protocol/refs/fix-layer.md` (in a checkout without an install, the
project `.claude/skills/sc-troubleshoot-protocol/refs/fix-layer.md`), in the words under its approval
table, to the published report. Whenever the header or those words halt pr-submit, the finding becomes
`needs_human_decision`, which halts without changes. This file states no other condition of its own.

## Impact warning before a fix (Wave 4)

Before `S3_FIXING` applies the cycle's first edit, invoke

> Skill sc:impact-protocol

with `<symbols the fix edits> --depth 2 --output-dir <output-dir>/impact/round-<n> --caller sc-pr-submit-protocol`
and read only `status`, `degraded`, `symbols[].prod.total`, `symbols[].transitive.count` and `report_path`
from its `return-contract.yaml`. Print one warning line per symbol (production dependents and
transitive count, with `report_path`) and copy `degraded` into the run-log. This is a warning only: it
changes no severity, no route, no gate and no edit, and `status: blocked|failed` counts as `graph:absent`
(continue natively).
