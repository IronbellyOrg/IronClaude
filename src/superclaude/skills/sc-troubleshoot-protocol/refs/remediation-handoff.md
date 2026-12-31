# Tier 3 Remediation Handoff (Wave 6)

Loaded only when `--fix` is set, Wave 5 produced a `success` (not `partial`) diagnosis with an established cause, the result status is not `blocked`, and Proposed Fix holds no new control unless `Approval: granted` (`refs/fix-layer.md`). `--fix` never counts as approval of a new control, and no route builds a conditional option. Drives the offer + remediation chain (the plan route; the MDTM route for `--depth deep` was removed in 6.1.0). This `success AND --fix` load precondition is reconciled with the Pipeline Hardening Closure verdict below: within this load path, a `blocked`/`advisory` hardening verdict prevents a plain-`success` handoff (see **Pipeline hardening verdict gating**).

## Route selection

There is one route, at every depth (an auto-escalation to Tier 2 does not change it either). `--depth quick` with `--fix` is a Wave 0 STOP.

| Flags | Route | Builder | User-run executor |
|-------|-------|---------|-------------------|
| `--fix` | **Plan route** | `sc:workflow-protocol` → managed package `.dev/tasks/to-do/<id>/<id>.md` (its Wave 4 runs `/sc:reflect --mode pre` itself) | `/sc:implement <pkg>/<id>.md` |

Without `--fix`, no route runs.

## Pipeline hardening verdict gating

When the Pipeline Hardening Closure mode ran (`pipeline_hardening_applicable=true`), this handoff carries its verdict and reconciles success-gating with the §5.4 downstream no-override rule (governed by `refs/hardening-output-contract.md`):

- **Load precondition unchanged.** The handoff still loads only when `--fix` is set AND Wave 5 produced a `success` (not `partial`) report AND the result status is not `blocked`. The hardening verdict does not relax that precondition; it constrains how a loaded handoff renders.
- **`blocked`/`advisory` prevents a plain-`success` handoff.** Within the `success AND --fix` load path, a `pipeline_hardening_verdict` of `blocked` or `advisory` renders the downstream result as `success_with_hardening_blocker` or `success_with_hardening_advisory` respectively — never plain `success`.
- **One-way latch carried downstream.** `waiver_status=latched` forces `pipeline_hardening_verdict ∈ {blocked, advisory}` and is carried into the `## Pipeline Hardening` block of the workflow source (Phase A). A downstream `sc:workflow` / `sc:implement` / `sc:reflect` / `sc:adversarial` / report-rendering stage may append findings but may **not** convert `blocked`/`advisory` into `pass`/`success` (spec §5.4 L411). The four-token verdict (`pass | blocked | advisory | not_applicable`) is preserved end-to-end; `advisory` is never dropped.

## The user offer

After Wave 5, before invoking the builder, the skill surfaces this prompt verbatim (substituting bracketed fields). The user answers yes/no.

```text
Tier 3 remediation chain is available for this fix.

The chain will:
  1. Build a phased tasklist package from the report via /sc:workflow (no code edits yet);
     /sc:workflow runs its own advisory `/sc:reflect --mode pre` on it
  2. Show you the pre-review result (reflect_status + report path) and ask refactor vs proceed
  3. Stop and surface the literal `/sc:implement <pkg>/<id>.md` command for you to run
  4. After you run /sc:implement and report back, run `/sc:reflect --mode post`
     as the final gate before you commit

Fix to be applied:
  <one-paragraph summary from REPORT.md "Proposed Fix" section>

Files that will change:
  <bullet list of files from REPORT.md>

Pipeline hardening verdict: <pass | blocked | advisory | not_applicable>   (waiver_status: <none | latched>)
  When blocked/advisory: closure is NOT clean — this hands off as success_with_hardening_<blocker|advisory>;
  a downstream stage may append findings but may NOT upgrade it to success.

Proceed with sc:workflow?  [yes / no]
```

Under `--unattended` this offer is never shown: it resolves as blocked, with this question in `blocked_question`.

## Decision matrix

| User response | Action |
|---------------|--------|
| `yes` (or affirmative variant: "y", "go", "proceed") | Invoke the builder (Plan route Phase A) |
| `no` (or any non-affirmative) | Record `remediation_accepted=false`; the report is the final deliverable; emit "Tier 3 declined — report at <path>" |
| Anything ambiguous | Treat as "no" — do not infer consent |

---

## Plan route (`--fix`) — Phases A–D

### Phase A — Build the plan

1. Write `<output-dir>/remediation-source.md` (the `sc:workflow` source), built from the report:

   ```text
   # Remediation: <REPORT.md title>

   Goal: Apply the fix described in <abs-path-to-REPORT.md>

   ## Summary
   <copy the REPORT.md "Summary" section, flattened — see the flatten rule below>

   ## Fix Layer
   - Fix layer pick: <value from the report's Fix Layer section>
   - Fix layer reason: <value>
   - Defective existing control: <value>
   - Approval: <value>
   - Fallback without approval: <value>

   ## Files
   <list of files from REPORT.md "Proposed Fix" section, as plain `- ` bullets>

   ## Acceptance
   - <test to verify from REPORT.md, restated as a plain bullet — no checkboxes, no numbered lines>
   - <only when the pick is enforced> The fix is made in the named control; an instruction-only change does not satisfy it
   - The change is limited to the files listed under Files
   - No new lint or type errors introduced

   ## Review Feedback
   <contents of <output-dir>/remediation-review-notes.md, flattened; omit this whole section on the first pass>

   ## References
   - REPORT.md: <abs-path>
   - Audit log: <abs-path>
   - Hypothesis card (chosen): <abs-path>

   ## Pipeline Hardening
   pipeline_hardening_verdict: <pass | blocked | advisory | not_applicable>
   waiver_status: <none | latched>
   (Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)
   ```

   In row S07 of `refs/fix-layer.md` (the person declined the only enforced option), Files and Acceptance describe the fallback.

   **Flatten rule.** Anything copied from REPORT.md (the Summary, file lists, test names) must first be flattened: rewrite every numbered line (`1.`, `1)`) and every checkbox line (`- [ ]`, `- [x]`, `* [ ]`) as a plain `- ` bullet or a prose sentence, keeping its full text (never delete a line). A single leftover list line makes the `sc:workflow` gate fail with `E-GATE` (or makes `sc:implement` enumerate it as a task).

2. Invoke `Skill sc:workflow-protocol` with `<output-dir>/remediation-source.md --depth standard --handoff none`. **Never** pass `--handoff implement` — that auto-invokes `sc:implement`, which edits product code, and the execution gate (Phase C) is always user-initiated. Never pass `--output` — it is retired (`E-LEGACY`); `sc:workflow` always writes a new managed package `.dev/tasks/to-do/<id>/` (`<id>.md` tasklist, `source.md` byte-exact snapshot of `remediation-source.md`, `return-contract.yaml`).
3. Read `.dev/tasks/to-do/<id>/return-contract.yaml` (the `<id>` is printed by `sc:workflow`). `status: success` → resolve the absolute tasklist path (package dir + `plan_path`, which is package-relative, e.g. `./<id>.md`), record it in the audit log as `plan_path`, and keep `reflect_status` / `reflect_report_path` for Phase B. Any other status → surface it, record `plan_path=null`, do not retry automatically.
4. The `## Pipeline Hardening` lines travel in `<pkg>/source.md` (byte-exact snapshot of the source). Also verify the tasklist `<id>.md` carries the `pipeline_hardening_verdict` / `waiver_status` lines; if either is missing, append the `## Pipeline Hardening` block to the tasklist verbatim, free of checkbox and numbered-list lines. (`sc:workflow` has no hardening field of its own, so troubleshoot owns this carry.)
5. **Check after planning (fix layer).** If the tasklist `<id>.md` does not carry the pick, append the `## Fix Layer` block of the source to it, free of checkbox and numbered-list lines. Then compare the new controls of the task list with the approved proposal (the terms of `refs/fix-layer.md`; this comparison is judged). When one is outside the proposal, take the row of S12 to S17 in the approval table of `refs/fix-layer.md` that holds the case, and do what that row and the notes under the table say. This step never copies, edits or appends an acceptance-criteria block: a skill step that carries one puts it in the source, and where there is no such carry there is no block to keep.

### Phase B — Pre-execution review (consume the workflow's built-in review)

`sc:workflow` Wave 4 already ran `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md` (advisory, read-only) and recorded the result in its return contract. **Do not call `/sc:reflect --mode pre` again.** This phase only consumes that result:

- Surface `reflect_status` and `reflect_report_path`.
- `success` with no blocking findings → proceed to Phase C.
- Findings → ask "refactor the plan before running, or proceed as-is? [refactor / proceed]". On `refactor`, append the recommendation to `<output-dir>/remediation-review-notes.md` (append-only; Phase A step 1 rewrites `remediation-source.md` from scratch each pass and re-includes these notes as `## Review Feedback`, so they are never lost) and re-run Phase A — this creates a **new** package (workflow never reuses or edits an existing one; the old package stays untouched). The tasklist is never edited from findings.
- Blocker in the report → STOP, surface it, and do not advance to Phase C until the user resolves it.
- `reflect_status: skipped | failed` → say so and fall back to a native review dispatched with `subagent_type=troubleshoot-analyst`, `lens_name=self-review` (analytical lens only, not a runtime agent type or capability grant; never the generic unrestricted `self-review` agent) on the tasklist. The worker returns its findings as data; the parent owns `output_path`, persists the review, and only then reads or acts on it. If `troubleshoot-analyst` is unavailable (project `.claude/agents/` then `~/.claude/agents/`), report the review as not performed; do not substitute an unrestricted agent.

### Phase C — Execution gate (always user-initiated)

The skill **never** auto-executes the plan. Record `baseline_ref = git rev-parse HEAD` in the audit log, then surface the path and the literal command:

```text
Plan ready: <pkg>/<id>.md          (pkg = .dev/tasks/to-do/<id>)

To execute, run:
  /sc:implement <pkg>/<id>.md

The skill stops here. After /sc:implement completes, run the post-execution gate. /sc:implement archives
the package to .dev/tasks/done/<id>/ after its final review, so use whichever of to-do/ or done/ exists:
  /sc:reflect --mode post --spec <REPORT.md> --tasklist <pkg-now>/<id>.md --task-log <pkg-now>/progress.md --diff <baseline_ref>
```

This is non-negotiable. `/sc:implement` edits product code; running it on the user's behalf bypasses their final review of what is about to change. A `TASK-WF-*` package is an `/sc:implement` package.

### Phase D — Post-execution validation (optional, user-triggered)

Only fires if the user comes back and explicitly invokes the validation step. The skill itself does not poll and does not auto-resume after `/sc:implement`.

```text
/sc:reflect --mode post --spec <REPORT.md> --tasklist <pkg-now>/<id>.md --task-log <pkg-now>/progress.md --diff <baseline_ref>
```

`<pkg-now>` is `.dev/tasks/to-do/<id>` or, after `/sc:implement` archived it, `.dev/tasks/done/<id>` (resolve by id; if both exist, report the conflict instead of guessing).

`OK` → emit "Validation passed — safe to commit." Issues → surface them; do not auto-fix. The user decides whether to revert, patch, or accept.

---

## Why this is the only safe handoff

- **No silent application of code changes.** Every step has a user-visible gate.
- **The plan is reviewable as a diff target before any code moves.** That is the entire point of the intermediate artifact.
- **`/sc:reflect` pre-mode catches "this plan is wrong" before execution.** Post-mode catches "this ran but did the wrong thing" before commit.
- **The user runs `/sc:implement`**, not the skill. This preserves the contract that all destructive operations are user-initiated.

## Failure modes

| Failure | Behaviour |
|---------|-----------|
| `sc:workflow-protocol` returns non-`success` or STOPs (plan route) | Surface the code (e.g. `E-GATE`); record `remediation_accepted=true`, `plan_path=null`; do not retry automatically |
| `sc:workflow-protocol` unavailable (plan route) | Surface the fix proposal path; recommend manual planning; don't fail the whole skill |
| Builder returns a file but `/sc:reflect` pre-mode flags a blocker | Stop at Phase B; surface blocker; offer to re-build with the blocker addressed |
| User responds `yes` then `no` on the Phase B "refactor or proceed" prompt | Treat as decline of the refactor path → proceed to Phase C as-is |
| User does not respond within a reasonable time | Treat as decline; emit a soft note that Tier 3 can be re-invoked later by re-running `/sc:troubleshoot --fix` |
