<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant C -->
<!-- Merge date: 2026-12-11T15:59:46Z -->
<!-- Plan: adversarial/refactor-plan.md, 16 planned changes, applied in plan order -->

# Spec: closeout releases the finished worker's terminal

<!-- Source: Variant A, preamble; Variant B, preamble — merged per refactor plan "Target structure" -->
Base: branch `ironbelly/issue-1209` at `b0de334c1` (#1088 merged as PR 1294, #1053 merged as PR 1292); every `file:line` below is the current line in this checkout and must be re-checked when building, because neighbouring work edits the same files.

## Decisions taken as given (owner decided; do not reopen)

<!-- Source: Base (original, modified) — prose decisions restructured into a numbered list per Change #1; Variant A, "Decisions taken as given" D1-D7; Variant B, D7 (lock never whitelisted) -->
The owner's binding decisions are in `.dev/issues/1209/issue-summary.md`, block "Decided for this work (iteration 4)" (line 57), with acceptance criteria REQ-1209001 to REQ-1209005 (lines 48-52).

- D1. Closeout owns the release on the `done` path, under the owner's standing order of 2026-12-04 (O9), which is the cited authority (`.dev/issues/1209/issue-summary.md:57`).
- D2. The coordinator releases only a terminal that closeout kept, before a hand-back round. This is the binding text; its tension with the Not-done result duty (WC:459) is owner question OI-1 and is not resolved here.
- D3. The verb is Orca's `worker-release`. Never terminal close, `worker-stop`, `worker-abandon` or send, and never the pipeline's `release-worker` verb (`src/superclaude/cli/issue_pipeline/cli.py:201`; not re-read for this spec, re-check when building).
- D4. A terminal that is already gone is a reported outcome, never a closeout failure.
- D5. The release goes before the task settling only if V-1 shows that releasing flips the Task.
- D6. The work builds on the two-item base of #1088: `check` reads `ISSUE` and `TASK` (settle.sh:138).
- D7. O9 and Terminal settlement change in the same pull request as the code, together with the tests that pin their wording.
- D8. `.claude/scheduled_tasks.lock` is never whitelisted (#881) and never deleted; REQ-1209005 is a live acceptance check (V-2), not a code change to `scripts/worktree_cleanup.py`.
- D9. The terminal is not a third item. Existing Task completion through an explicit Dispatch stays independent of the issue verdict (settle.sh:1183-1189); the terminal release does not inherit that permission.

<!-- Source: Variant A, Variant B and Variant C (union of path conventions) — merged per Change #1 (Terms list) -->
Terms:

- **Paths.** Relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1209` unless absolute. "settle.sh" is `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`; "SKILL.md", "refs/" and "templates/" are under `src/superclaude/skills/sc-closeout-protocol/`; "WC" is `src/superclaude/core/WORKER-CONTRACT.md`.
- **Dispatch.** One Orca orchestration dispatch of a worker; its id is what the coordinator passes to closeout as `--dispatch` (WC:451) and the only argument `worker-release` takes.
- **Run.** The Orca orchestration run bound to the calling coordinator terminal (`orca orchestration run-current`); `worker-list` without `--run` is scoped to it and reports that in `scope.source`.
- **O9.** The owner's standing order of 2026-12-04 in WC (current line 326).
- **S14.** The terminal ask of WC: an open question to the person about a worker's terminal, which blocks a release while it is open.
- **REQ-1209001 to REQ-1209005.** The five acceptance criteria of issue 1209 (`.dev/issues/1209/issue-summary.md:48-52`).
- **V-1.** The live check before shape-dependent code is written: real `worker-list` and `run-current` JSON, and one throwaway `worker-release` on a settled test Dispatch with Task and Dispatch status before and after (procedure in "Test plan", "Live checks"; open item OI-5).
- **V-2.** The live acceptance check: one end-to-end done closeout on a test Run, then archive and retire on that worktree (procedure in "Test plan", "Live checks"; open item OI-6).
- **Proposed names.** The flag `--handback-clear` and the reason tokens `receipt_invalid`, `done_unproven`, `audit_escalated`, `audit_missing`, `task_open`, `worker_not_settled` and `issue_changed` are proposals; the design stage may rename them, but keeps one flag and one token per gate (OI-11).

## Functional requirements

<!-- Source: Variant A, FR-1 (stdin interface, header edits); attestation flag default-off — merged per Change #2; Dispatch-id grammar from Variant B, FR-2, corrected — merged per Change #6 -->
**FR-1. New subcommand and interface.** `settle.sh` gets a new step, `cmd_terminal`, called as:

```text
settle.sh terminal <PR> [--dispatch ID] [--handback-clear] [--match M]   (reads the ISSUE, TASK and AUDIT lines on standard input)
```

- Header edits: the usage block (settle.sh:14-18) gains this line; the contract line "no stdin read except in check" (settle.sh:39) becomes "no stdin read except in check and terminal"; the "Writes" line (settle.sh:40-41) adds "and the Orca terminal release"; the output and exit header (settle.sh:30-38) gains the `TERMINAL` line and "1 for failed"; the section comment at settle.sh:1133 ("orca is called here and nowhere else") changes so it no longer says Orca is called only in the task step (INV-031).
- The main usage string (settle.sh:1256) and the dispatcher next to `task)` (settle.sh:1263) gain `terminal`.
- Flags are parsed with the existing helpers `once` (settle.sh:72) and `need_value` (settle.sh:79).
- `--dispatch` must match `^[A-Za-z0-9_][A-Za-z0-9_.-]*$`; a leading `-` is refused, so a value such as `--run` can never become an Orca flag (INV-024). Any other value prints `SETTLE_FAIL usage` and exits 2 (FR-3 gate 0).
- `--handback-clear` takes no value. It is the attestation of FR-9; without it the terminal is kept (FR-3 gate 7). The name is a proposal (OI-11).
- The receipts arrive on standard input, never as flag values; FR-5 defines which lines the script accepts.

<!-- Source: Variant A, FR-2 (status-to-token table); Variant B, FR-5 and FR-6 (`failed`, exit 1); Base (original, modified) FR-8 (terminal handle on the line; `code=` field dropped, key renamed to `dispatch_id=`) — merged per Change #5 -->
**FR-2. Output line and closed tokens.** Every reached terminal step prints exactly one stdout line:

```text
TERMINAL <status> dispatch_id=<ID|none> terminal=<HANDLE|none> how=<token> [state=<terminalState>]
TERMINAL <status> dispatch_id=<ID|none> terminal=<HANDLE|none> why=<token> [state=<terminalState>]
```

No value holds whitespace. `state=` is the `terminalState` Orca gave, sanitized as `DISPATCH_STATE` is at settle.sh:1210, and is left out when no row was read. The key is `dispatch_id=`, not `dispatch=`, because the `TASK` line's `dispatch=` already holds the dispatch status (refs/settle.md:23; INV-017). The name of the handle field in Orca's row is UNVERIFIED until V-1. The script prints observable reasons only; the mapping of reasons to the contract's retained codes lives in Terminal settlement (INV-018), not in the script.

| Status | Exit | Tokens |
|---|---|---|
| `released` | 0 | how `released` |
| `already_gone` | 0 | how `already_released` |
| `not_applicable` | 0 | why `no_dispatch` |
| `kept` | 0 | why `merge_differs`, `receipt_invalid`, `not_done`, `unclear`, `done_unproven`, `handback_pending`, `audit_escalated`, `audit_missing`, `task_open`, `worker_not_settled`, `handback_unknown`, `not_merged`, `issue_changed`, `lookup_failed`, `no_orca`, `no_orca_run`, `identity_uncertain`, `other_run`, `shared_handle`, `not_releasable`, and `not_reached` (set only by the skill, never printed by the script) |
| `failed` | 1 | why `release_unknown`, `release_failed`, `readback_failed` |

Bad arguments print `SETTLE_FAIL usage` and exit 2. A `failed` terminal never changes `closeout.status` and never stops the next wave (SKILL.md:62, "A step that escalates does not stop the next one"). The `kept` tokens are 21: the 20 that the gates of FR-3 print, plus `not_reached`; the person's keep order and the open terminal ask are not separate tokens, because they are covered by the attestation (FR-9). The new token names are proposals the design may rename, keeping one token per gate.

<!-- Source: Variant A, FR-3 (one ordered table); Base (original, modified) FR-2 to FR-6 (gate contents); order agreed in debate Round 2 — merged per Change #3 -->
**FR-3. Ordered gate table.** First match wins; nothing is read or written past the gate that matched. "stdin" means only the lines piped in.

| # | Gate | Reads | Result |
|---|---|---|---|
| 0 | Missing `<PR>`, unknown or repeated flag, flag without a value, `--dispatch` not matching `^[A-Za-z0-9_][A-Za-z0-9_.-]*$` | none | `SETTLE_FAIL usage`, exit 2 |
| 1 | `--match differs` | none | `kept why=merge_differs` |
| 2 | No `--dispatch` | none | `not_applicable why=no_dispatch` (no receipts required) |
| 3 | Receipts malformed: no `ISSUE` line, an unparsable line, more than one `TASK` or `AUDIT` line, an earlier `ISSUE` line other than `escalated ... why=no_verdict` with the same `n=`, or an `AUDIT` `n=` that differs from the final `ISSUE` `n=` (FR-5) | stdin | `kept why=receipt_invalid` |
| 4 | Final `ISSUE` line: `settled how=left_open` gives `not_done`; any `escalated` line (`unclear`, `no_verdict`, `reopened`, the lookup tokens) gives `unclear`; a line without a done proof (FR-5) gives `done_unproven` | stdin | `kept why=not_done`, `unclear` or `done_unproven` |
| 5 | Audit: `AUDIT flagged` gives `handback_pending`; `AUDIT escalated` gives `audit_escalated`; an `ISSUE` line with `links=closing` and no `AUDIT` line gives `audit_missing` | stdin | `kept why=handback_pending`, `audit_escalated` or `audit_missing` |
| 6 | Task: `TASK` missing, `escalated`, `none_found`, or `already_final how=already_failed` gives `task_open`; a `dispatch=` value on the `TASK` line that is not a settled Dispatch status gives `worker_not_settled` (INV-010; the value set is UNVERIFIED until V-1) | stdin | `kept why=task_open` or `worker_not_settled` |
| 7 | No `--handback-clear` | none | `kept why=handback_unknown` |
| 8 | Fresh GitHub reads: `gh pr view <PR> --repo <R> --json mergedAt` as at settle.sh:1192-1194 (empty gives `not_merged`; failed or malformed gives `lookup_failed`); `gh issue view <N> --repo <R> --json state,stateReason` as at settle.sh:405 (not `CLOSED`, or `stateReason` `NOT_PLANNED`, gives `issue_changed`; failed gives `lookup_failed`) | gh | `kept why=not_merged`, `issue_changed` or `lookup_failed` |
| 9 | Orca and Run, as at settle.sh:1197-1201 | `run-current` | `kept why=no_orca` or `no_orca_run` |
| 10 | Identity on the paged list (FR-4 step 2): cap reached, a failed page, a cursor cycle, or `scope.source` not `bound` gives `lookup_failed`; zero rows, more than one row, or a missing identity field gives `identity_uncertain` | `worker-list` | `kept why=lookup_failed` or `identity_uncertain` |
| 11 | The one row: `terminalState` `released` gives `already_gone how=already_released` with no release call; `runId` not the bound Run gives `other_run` (only if V-1 shows both fields, INV-008); another row on the same terminal handle that is active or newer gives `shared_handle`; `terminalState` `reclaimable` with `projection.nextAction.kind` `release` goes on; any other row gives `not_releasable` with `state=` | none | as stated |
| 12 | Re-read right before the release (FR-4 step 3) and run gates 10-11 again on the new snapshot; a change is reported by the gate it trips | `worker-list` | as gates 10-11 |
| 13 | Release once and read back (FR-4 steps 4-5) | `worker-release`, `worker-list` | `released`, or `failed` |

- Gates 0-7 make no `gh` and no `orca` call.
- Gates 3-7 never authorize a release; they only keep.
- The reported reason is the first gate that matches, so paired cases are deterministic: `--match differs` with no Dispatch gives `merge_differs`, and `left_open` with a failed Task gives `not_done` (both tested, see "Test plan").
- The current task lookup selects the first matching object (settle.sh:1204-1212, `first` at :1208); that shortcut never authorizes a release. The release predicate is the whole of gates 10-12: a settled Dispatch (gate 6), the bound Run, exactly one row, `terminalState` `reclaimable`, `projection.nextAction.kind` `release`, and no active or newer row on the same handle.
- No title, issue-number, worktree-name or first-row fallback identifies the target, and remote observations never authorize a release of a local terminal.

<!-- Source: Variant A, FR-4 (numbered call sequence); Base (original, modified) FR-6 (re-read before the mutation; readback decides; capture real JSON) — merged per Change #4 -->
**FR-4. Orca call sequence.** The step makes these calls, in this order, and no others:

1. `orca orchestration run-current --json`.
2. `orca orchestration worker-list --json`, then `orca orchestration worker-list --json --cursor <page.nextCursor>` until no cursor is returned, at most 10 pages. Every page must report `scope.source` `bound`; a cursor seen twice is a cycle. Select every row whose `dispatchId` equals `--dispatch`, across all pages (gates 10-11).
3. Right before the release, read the list again the same way (gate 12).
4. `orca orchestration worker-release --dispatch <ID> --json`, once. Exit 1 gives `failed why=release_unknown`; any other non-zero exit gives `failed why=release_failed`; exit 0 goes on. The answer is not parsed, because `worker-release --help` names no JSON field of its answer.
5. Read the list again the same way. Row `released` gives `released how=released state=released`; a read that fails or is incomplete gives `failed why=readback_failed`; any other state gives `failed why=release_failed state=<that state>`.

There is no retry and no `--retry-request`. Only these flags are passed: `run-current --json`; `worker-list --json` and `worker-list --json --cursor <page.nextCursor>`; `worker-release --dispatch <ID> --json`. Never `--run`, `--terminal-state`, `--include-remote`, `--limit`, `--retry-request`, `--pairing-code`, `--environment`, `--issue` or `--pr`. Orca's help documents that `worker-release` is idempotent ("repeating the call reports already_released"), that only `release_unknown` exits 1, that `retained`, `release_pending` and `already_released` exit 0, and that `worker-list` returns "at most 100 local rows, newest first" per page; exit 0 alone is never success, so the readback decides. Real `worker-list` and `run-current` JSON is captured during V-1 before any code that depends on their shape is written (INV-009).

<!-- Source: Base (original, modified) FR-2 (validation in the script; "A bare closed issue is insufficient"); done-proof repair agreed in debate Round 2 — merged per Change #7 -->
**FR-5. Done proof and receipt rules.** A done proof is one of:

- (a) `ISSUE settled ... how=closed_now`;
- (b) `ISSUE already_final ... how=already_closed` with `note=posted` or `note=already_there`;
- (c) `ISSUE already_final ... how=already_closed` together with `AUDIT clear n=<same N> ... how=done`.

In every case the line must not carry `reason=NOT_PLANNED` (the line carries `reason=` per refs/settle.md:22; INV-025), and gate 8 re-reads the issue. A bare closed issue is insufficient and keeps with `done_unproven`.

Receipt rules: the last `ISSUE` line is the final one. One earlier `ISSUE` line is allowed only when it is `escalated ... why=no_verdict` with the same `n=`, which is the normal (a)-then-(b) sequence of SKILL.md:63-64; anything else is `receipt_invalid` (INV-015). The skill pipes every `ISSUE` line it got, in order, plus the `TASK` line and the `AUDIT` line when step (d) ran. The existing `check` (settle.sh:139, first match) is not a release-safety test and stays unchanged. This done rule is stricter than WC:461's pinned sentence, which counts any `already_closed`; that difference is owner question OI-3.

<!-- Source: Variant B, FR-7 (allowed Orca verbs) — merged per Change #6 -->
**FR-6. Orca verb allow-list.** `settle.sh` may call exactly `run-current`, `worker-list`, `task-list`, `task-update` and `worker-release`. `worker-release` appears once in the file, inside `cmd_terminal`. `worker-stop`, `worker-abandon`, `worker-start`, `orchestration send`, `terminal close`, `--agent`, and `--issue` or `--pr` on an `orca` line never appear (these bans exist today at tests/skills/test_closeout_protocol.py:4137-4165).

<!-- Source: Variant A, FR-6 (step (e)); Base (original, modified) FR-7 (conditional preflight, non-atomicity, order pinned by a test); Variant A, FR-5 (`cmd_task` unchanged) — merged per Change #8 and Change #13 -->
**FR-7. Skill wave step and order.** SKILL.md wave 2 gains step **(e) Terminal**, after (c) Task and (d) Audit and before wave 3:

```text
settle.sh terminal <PR> [--dispatch <id>] [--handback-clear] --match <M>
```

with the lines of FR-5 on standard input. `--dispatch` and `--handback-clear` are passed exactly when the command received them. Step (e) runs on every run that did not STOP, so the block always says why a terminal was kept. Wave 3 still passes only `ISSUE` and `TASK` to `check` (SKILL.md:67 unchanged).

- Default order: issue, task, audit, terminal, check, result (the existing wave 2 steps (a) to (d), then (e)). The relative order of the task step (or, in the split below, its preflight reads) and the audit does not matter; both finish before the terminal step.
- If V-1 shows that a release flips the Task, the production order is: issue, audit, task preflight reads, terminal, final task write and readback, check, result. The task's eligibility gate is never skipped. This split is built only if V-1 shows the flip; no order may lose the completed Task and skip the release silently (INV-011).
- Non-atomicity: release and Task writes are not atomic. A failure after a release is reported as it happened, never rewritten as kept.
- A regression test pins the observed order.
- `cmd_task` output and tokens do not change. The merged check (settle.sh:1190-1194) and the Orca-run check (settle.sh:1197-1201) are copied into `cmd_terminal` with a comment that they mirror `cmd_task`; they are not extracted into shared helpers, because `task_out` prints and exits the process (settle.sh:1136-1146).

<!-- Source: direct-script route repair agreed in debate Round 2 (INV-021) — merged per Change #8 -->
**FR-8. Direct-script route.** The code block of refs/result.md:59-67 gains, after the `task` line and before `check`:

```text
<S>settle.sh terminal <PR> [--dispatch ID] [--handback-clear] [--match M]   reads the ISSUE, TASK and AUDIT lines on standard input; one line
```

and the paragraph at refs/result.md:69 gains one sentence on the attestation (FR-9). Both entry routes (the skill and the direct script) give the same eligibility, at most one release and the same final field (INV-021).

<!-- Source: Variant A, FR-7 (command option), reversed to a default-off attestation; Base (original, modified) FR-3 (three-state hand-back rule kept, transport replaced) — merged per Change #9 -->
**FR-9. Command option (the attestation).** `src/superclaude/commands/closeout.md` gains one option row:

- `--handback-clear` (no value): "Attests that the caller read the coordinator's run note and found no open hand-back round (no remaining-sent round with an unread result, no `HANDBACK STOPPED` line waiting), no person's order to keep or not release this terminal or issue, and no open S14 terminal ask. Without it closeout keeps the terminal."
- The `--dispatch` row (`commands/closeout.md`:37) becomes "The worker's Dispatch id; used to find the worker's task and, after a done closeout, to release its terminal".
- The argument-hint (`commands/closeout.md`:9) and the Usage line (`commands/closeout.md`:28) gain `[--handback-clear]` in place.
- Budget: the command file has 98 lines; plus the option row, plus the Will bullet of "Contract and rule wording", is exactly 100 (cap tested at tests/commands/test_closeout_command.py:107-108). Nothing else is added to the command file; longer text goes in SKILL.md.

`issue.handback: none` alone is never clearance, because that field is also `none` on unclear outcomes (refs/result.md:46). The hand-back state has three values: clear (flag given and stdin shows nothing pending), pending (stdin shows `left_open` or a flagged audit; FR-3 gates 4-5), unknown (no flag; FR-3 gate 7). Missing clearance keeps, never guesses. The flag name, and whether a person outside a coordinator round may pass it, are OI-11.

<!-- Source: Base (original, modified) live acceptance gates (C test plan, risks); Variant A and Variant B, live checks V-1 and V-2 — merged per refactor plan FR map (FR-10) -->
**FR-10. Live acceptance gates.** V-1 and V-2 are gates, not assumed facts; no live release was performed while writing this spec.

- V-1 runs before any code that depends on Orca's row or answer shape is written. Its result decides D5 and the order of FR-7, the settled value set of gate 6, and whether gate 11's `other_run` check exists.
- V-2 is the acceptance check for REQ-1209001 and REQ-1209005. Until a done closeout on a test Run prints `TERMINAL released` and then passes archive and retire, the pull request does not claim REQ-1209001 or REQ-1209005 as met (INV-032).
- Both are recorded in the pull request, not in pytest; their procedure is in "Test plan", "Live checks". Acceptance is never faked by deleting the lock.

## Answers to the seed brief's open questions

<!-- Source: Base (original, modified) answers 1-6 (content), rewritten in the "Reason:" form of Variant A and tied to the merged FRs — merged per Change #14 -->
1. **Handle for "the finished worker's terminal".** The Dispatch id the caller passes as `--dispatch`, matched on `dispatchId` across the full paged `worker-list` (FR-4 step 2; FR-3 gates 10-12). Zero or several rows keep with `identity_uncertain`. Reason: `worker-release` takes only `--dispatch`, the coordinator already passes that id to closeout (WC:451), and destroying a terminal must never depend on row order.
2. **How closeout learns "no hand-back pending" and "merged".** The `ISSUE`, `TASK` and `AUDIT` receipts arrive on stdin and are validated in the script (FR-5; gates 3-6); the pull request's `mergedAt` and the issue's `state` and `stateReason` are read fresh (gate 8); the run-note facts only the coordinator can see come from the attestation `--handback-clear` (FR-9; gate 7). The terminal is not an item: `check` still reads only `ISSUE` and `TASK`. Reason: hand-back state cannot be inferred from issue closure alone, and the decision for an irreversible action stays in tested script code.
3. **Does a release flip the Task?** UNVERIFIED; V-1 decides (D5, FR-7). `worker-list --help` says "Terminal state is process accounting and is reported separately from Task status; a completed Task can still own a live terminal", which points to no flip. Reason: the order is settled by observation, not by inventing Orca behaviour, and the flipped order keeps the task's eligibility gate.
4. **Where the step lives.** A new `settle.sh terminal` subcommand (FR-1) that the skill calls as wave 2 step (e) (FR-7). Reason: separate terminal policy keeps an explicit Dispatch's unconditional Task completion (settle.sh:1183-1189) from authorizing a release, and leaves `cmd_task`'s tested behaviour unchanged.
5. **Terminal line and allowed values.** The five statuses `released`, `already_gone`, `not_applicable`, `kept`, `failed` and the closed token sets of the FR-2 table. Reason: an unconfirmed or pending release must not look like a closed terminal or like a deliberate keep, so `failed` exits 1 and is shown in the block.
6. **Coordinator-run versus worker-run closeout.** The caller is the coordinator or a person, never the worker: "`/sc:closeout` is for a person or the orchestrator, never a worker" (`commands/closeout.md`:19), and it stays on the never-as-worker list (WC:456). No self-release guard is added; a closeout typed into the worker's own terminal is a recorded risk (INV-022). Reason: the guard would need an unverified own-handle value, and Orca closes "only the exact coordinator-owned agent terminal of that worker".

## Result block and check contract

<!-- Source: Variant A, "Result block and check contract" (YAML snippet, STOP `null`, `not_reached`); Base (original, modified) (handle key; "complete means both items settled, not that cleanup is safe"); Variant B (reference rows under the first cell `terminal`) — merged per Change #12 -->
The refs/result.md field table (refs/result.md:9-22) gains, after `closeout.task` (refs/result.md:20), a row `closeout.terminal` with the keys `status`, `detail`, `dispatch_id`, `handle` and `state`. templates/result.md gains, after the `task:` group (templates/result.md:22-26, before `escalations` at :27):

```yaml
  terminal:
    status: <released | already_gone | kept | failed | not_applicable | null>
    detail: <how or why token or null>
    dispatch_id: <dispatch id or null>
    handle: <terminal handle or null>
    state: <terminalState read or null>
```

- `detail` holds the `how` or `why` token of the `TERMINAL` line; `dispatch_id`, `handle` and `state` copy its `dispatch_id=`, `terminal=` and `state=` values, with `none` or an absent field written as `null`.
- A skill STOP prints all five keys `null`; no terminal step ran, so nothing is observed. A usage stop still prints no block.
- A `SETTLE_FAIL` of step (e) prints `status: kept`, `detail: not_reached`; refs/settle.md lists `not_reached` as a terminal token set only by the skill.
- **Not an item.** Like `closeout.audit` (refs/result.md:26), the terminal adds no `escalations` entry and never turns `complete` into `partial`, also when it is `failed`. One YAML block, no second summary.
- `check` still reads only `ISSUE` and `TASK` (settle.sh:138) and ignores a `TERMINAL` line; no `TERMINAL` line is required, counted, substituted or added to its escalation table. refs/result.md "The check" (refs/result.md:36-38) says so and adds: complete means both items settled, not that cleanup is safe; a complete block can visibly carry `failed why=release_unknown`.
- refs/settle.md section 2 (refs/settle.md:20-25) gains a `TERMINAL` row and a paragraph with the status words and tokens of FR-2. Its token table rows use the first cell `terminal`, not `issue|task|both|any`, so the `check` pattern (settle.sh:136) and the 16-token pin (tests/skills/test_closeout_protocol.py:3234-3237) are untouched.
- refs/settle.md section 8 (refs/settle.md:108) gains the UNVERIFIED row fields: `dispatchId`, `terminalState`, `projection.nextAction.kind`, `runId`, the `dispatchStatus` values, the terminal handle field name, and any page total or change counter.

## Contract and rule wording

<!-- Source: Variant A, "Contract and rule wording" (Will Not, Orca scope, Will Do, WC:456 and WC:471 untouched); Variant B (O9 keep-the-pins method, Terminal settlement exact edits); Base (original, modified) (six codes, identity guards, no-pending-hand-back definition kept) — merged per Change #10 -->
**Will Not, SKILL.md:118 and `commands/closeout.md`:75**, identical text (equality test at tests/commands/test_closeout_command.py:131-140). The form keeps the stop, abandon and message bans in one sentence; the final wording is OI-11:

> Stop, abandon or message a worker or its Dispatch, or release a worker's terminal in any way other than `settle.sh terminal`: under the owner's standing order of 2026-12-04 (O9) closeout releases the one Dispatch passed as `--dispatch` with Orca's `worker-release`, only after a done closeout of a merged pull request with no hand-back pending, and never uses the terminal close command.

**Orca scope, SKILL.md:124 and `commands/closeout.md`:81:** "Pass an Orca link flag, or call `orca` anywhere but in `settle.sh task` and `settle.sh terminal`."

**Will Do (SKILL.md) and Will (command)**, same words, one line: "Release the finished worker's terminal after a done closeout, or keep it and say why, in the `terminal` field." The SKILL.md "Files of this skill" row for settle.sh (SKILL.md:41) names the terminal step.

<!-- Source: Variant B, O9 keep-the-pins method; lowercase repair and INV-023 repair — merged per Change #10 -->
**O9, WC:326.** Every pinned phrase of tests/skills/test_worker_contract.py:4585-4596 is kept word for word and in lower case (the limit match is case-sensitive, test_worker_contract.py:4619-4620). New text:

> - 2026-12-04 (O9): after a closeout that settled the issue as done, with a merged pull request and no hand-back pending, `/sc:closeout` itself ends the finished worker's terminal by Orca's release operation (its `settle.sh terminal` step) and reports it in the `terminal` field of its result, and the coordinator tells the owner in one line per pull request, with no separate yes for each terminal; for `/sc:closeout`, any other closeout result leaves the terminal as it is, and the coordinator itself releases only a terminal that closeout kept, before a hand-back round, or on the person's own order; it never uses the terminal close command, and the order is the exception named in the opening sentence of the Post-merge finish duty.

The O9 pin tuple gains the key phrase "`/sc:closeout` itself ends" and the limit "releases only a terminal that closeout kept, before a hand-back round"; no existing pin is removed (INV-023).

<!-- Source: Variant B, "Terminal settlement (line 461), exact edits"; Base (original, modified) (keep list); INV-018 mapping — merged per Change #10 -->
**Terminal settlement, WC:461** (change the minimum):

1. Insert at the start: "Closeout owns the release on the done path: `/sc:closeout` runs its `settle.sh terminal` step for the Dispatch it was given and reports `closeout.terminal`; the coordinator reads that field and does not release the same Dispatch again."
2. Rewrite the first sentence's subject to D2 while keeping "the owner's standing order of 2026-12-04" and "without asking, and tells the owner afterwards in one line per pull request" (pins at test_worker_contract.py:5478-5479).
3. Add the reason-to-mark mapping of INV-018 as sentences (see "Invariant resolutions").
4. Replace "`/sc:closeout` stays on the never-as-worker list for this duty" with "`/sc:closeout` stays on the never-as-worker list: a worker never runs it, so it never releases its own terminal" (not pinned; checked by grep).
5. Keep the six codes (`person-declined`, `person-kept`, `handback-open`, `not-releasable`, `release-failed`, `identity-uncertain`), the identity guards, the person's latest order, the S14 rule, the complete-read rule, the readback rule, and exactly the definition of no pending hand-back: no remaining-sent round has an unread result and no `HANDBACK STOPPED` line awaits the person.

Constraint: the Terminal settlement and Terminal accounting lines add no new backticked hyphenated token; every such token must be one of the closed set of 13 (test_worker_contract.py:5995-6034, test at :6030). The verb is written there as "Orca's release operation", or `worker-release` is placed outside those two lines, and `other-run` or `shared-handle` is written only in a sentence that also holds `waiting-on-person` (test_worker_contract.py:6017-6021). The pinned three-conditions sentence (test_worker_contract.py:5480) and the pinned keep rule (weakening mutations at test_worker_contract.py:5689-5699) are OI-4.

<!-- Source: INV-013 resolution; Variant A, last paragraph (WC:456 and WC:471 untouched); D2 tension named, not resolved — merged per Change #10 -->
**Other contract lines:**

- **WC:451 (closeout duty) and WC:458 (merge check):** the coordinator passes `--handback-clear` together with `--dispatch` only after reading its run note (INV-013). No test pins the touched phrases today; the design runs the full worker-contract test file.
- **WC:456 (Post-merge finish opening) and WC:471 (Never)** keep their wording; their pins (`_L446_EXCEPTION` at test_worker_contract.py:5930-5933, `_NEVER_SETTLEMENT` at test_worker_contract.py:5881-5885) still hold.
- **WC:457 (the person-run notice):** no edit until OI-2 is answered.
- **WC:459 (Not-done result):** no edit. The spec carries only the acceptance requirement "no send targets a released terminal" and names the tension with D2 (OI-1).
- **`docs/designs/sc-closeout.md` and `src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md`** (both exist): grep for the old rule and change only a sentence that contradicts the new one.

## Test plan

<!-- Source: Variant A, "Test plan" (per-file layout, changed tests with lines, live checks); Base (original, modified) (identity and Task matrix); Variant B (static appears-once test, lock test); changing-snapshot fake from debate Round 2 — merged per Change #11 -->
**tests/skills/test_closeout_protocol.py.**

Fake Orca (test_closeout_protocol.py:331-382, `worker-list` at :368-369):

- a `worker-release` verb that moves the matching row's `terminalState` from `reclaimable` to `released`, replies `already_released` on a repeat, and honours `rules` for exit codes and a no-op state;
- `worker-list` honours `--cursor` through a `pages` key, reports `scope.source`, and can return a different snapshot on each read (so a shared handle can turn active between the lookup and the re-read).

New tests, at least:

- Released on done: the exact `TERMINAL released` line; Orca calls in order `run-current`, worker-list pages, worker-list pages, `worker-release --dispatch ctx_1 --json`, worker-list pages; Task completed.
- Kept on `left_open` (`not_done`) and on each escalated issue token (`unclear`).
- `done_unproven` on a bare `already_closed`; and on a rerun that cannot rebuild the done proof (INV-004).
- Release on `already_closed` plus a matching `AUDIT clear how=done`.
- Kept on an audit for another `n=` (`receipt_invalid`), a flagged audit (`handback_pending`), an escalated audit (`audit_escalated`), a missing audit when `links=closing` (`audit_missing`).
- `task_open` on escalated, `none_found`, `already_failed` (including an old failed Dispatch passed in, INV-020); `worker_not_settled`.
- No `--dispatch` gives `not_applicable why=no_dispatch`, as on a person-run closeout (INV-012).
- `handback_unknown` without the flag.
- `not_merged` and `issue_changed` (open; `NOT_PLANNED`) with no Orca call; a stale closed receipt for an open issue (INV-016).
- `no_orca`, `no_orca_run`.
- Target on page 2 found; cap reached, failed page, cursor cycle, `scope.source` `all` (all `lookup_failed`).
- Zero rows and two rows (`identity_uncertain`); `other_run`, `shared_handle`, `not_releasable` per state.
- Already gone: no release call; a second full run is also `already_gone`.
- A changed snapshot before the release gives zero releases.
- `failed` for exit 1, for a no-op readback and for a failed readback (exit 1, block still printed).
- Usage refusals for `--dispatch` values `--run`, `--json`, empty and whitespace, and acceptance of a valid id.
- Paired gates: `--match differs` with no Dispatch gives `merge_differs`; `left_open` with a failed Task gives `not_done`.
- Both `ISSUE` line orders (INV-015).
- `check` ignores a `TERMINAL` line; tokens match refs/settle.md; template keys; order pinned after V-1; the never-a-worker sentence pinned.
- Both entry routes give the same result (INV-021); the attestation travels from command to skill to script, and an absent flag keeps (INV-013).
- The cleanup script never names `scheduled_tasks.lock`.

Changed tests:

- `test_settle_script_source_scan` (test_closeout_protocol.py:1433) drops `worker-release` from its list (:1438) and asserts it occurs once, inside `cmd_terminal`.
- `NEVER_IN_A_SCRIPT` (test_closeout_protocol.py:4137-4151, applied at :4154-4165) is split so `worker-release` stays banned in `branch-landed.sh` and is allowed only in `settle.sh`; `worker-stop`, `worker-abandon`, `worker-start`, send and terminal-close bans stay.
- The full-run test (test_closeout_protocol.py:4177-4200) keeps its task-only ban at :4195-4197, and a new full run with `terminal` has exactly one `task-update` and one `worker-release`.
- The template test (test_closeout_protocol.py:3919) gains the new keys.
- The 16-token pin (test_closeout_protocol.py:3234-3237) stays, because the terminal table rows use the first cell `terminal`.
- The four-verb task test (test_closeout_protocol.py:3346) stays.

**tests/commands/test_closeout_command.py.**

- `OPTION_ROWS` (:14) and the argument-hint pin (:57) gain `--handback-clear`.
- The options test (:60-61, named "exactly_the_three_arguments") is renamed for four arguments.
- The 100-line cap (:107-108) holds at exactly 100 (98 today).
- The Will lists stay equal (:131-140).
- The plugin byte copy (:151) is regenerated with `make build-plugin`, then `make sync-dev` and `make verify-sync`; generated `.claude/` copies are never staged.

**tests/skills/test_worker_contract.py.**

- The O9 tuple (:4585-4596) gains two pins and loses none.
- `_PM_PHRASES` (:5406) `settlement_scope` (:5477-5485) keeps "without asking, and tells the owner afterwards in one line per pull request" and gains pins for the inserted first sentence, the mapping sentences (INV-018) and the never-as-worker clause. It has no pin on "the coordinator releases the terminal of every worker Dispatch".
- The closed vocabulary test (:6030) passes unchanged.
- `_NEVER_SETTLEMENT` (:5881-5885) and `_L446_EXCEPTION` (:5930-5933) are unchanged.
- New pins for the WC:451 and WC:458 attestation wording.
- Every other pin or mutation change that OI-4 needs is listed by name.

<!-- Source: Variant A and Variant B, live checks V-1 and V-2; Base (original, modified) live acceptance (lock refusal before, rule 5 and rule 6 separated, Task and Dispatch evidence) — merged per Change #11 -->
**Live checks** (recorded in the pull request, not in pytest; gates per FR-10):

- **V-1** (OI-5): capture real `worker-list` and `run-current` JSON: row fields `dispatchId`, `terminalState`, `projection.nextAction.kind`, `runId`, the `dispatchStatus` values, the terminal handle field, `page.nextCursor`, `scope.source`, any total or change field, and the Run-id field of `run-current`. Run one throwaway `worker-release` on a settled test Dispatch and record Task status and Dispatch status before and after; record whether closeout's `task-update` is what settles a Dispatch, whether the worker session was idle, and whether the released row stays in the list (INV-007, INV-008, INV-010, INV-011, INV-028).
- **V-2** (OI-6): one end-to-end done closeout on a test Run. Record the archive refusal on `.claude/scheduled_tasks.lock` before; `TERMINAL released`; whether the agent process and the lock file are gone after; and the `/sc:worktrees archive` and `retire --apply` results, with archive rule 5 (scripts/worktree_cleanup.py:2137-2158) and rule 6 (scripts/worktree_cleanup.py:2161-2172) reported separately (INV-001, INV-002, INV-032).

## Risks and edge cases

<!-- Source: Base (original, modified) risks restructured into bullets with likelihood and impact; union with Variant A and Variant B risk sections — merged per Change #15 -->
- **The lock outlives the release.** Likelihood medium. Impact: REQ-1209005 is not met by this step. Mitigation: V-2 records it; if the lock survives, the pull request reports REQ-1209005 as not met and files a follow-up (OI-7); the lock is never whitelisted (#881) and never deleted.
- **Wrong identity.** Likelihood low. Impact: irreversible loss of another worker's terminal. Mitigation: the full predicate of FR-3 gates 10-12 and the re-read right before the release.
- **Stale receipts.** Likelihood low. Impact: irreversible release on an outcome that changed. Mitigation: gate 8 re-reads `mergedAt` and the issue's `state` and `stateReason`; gate 3 checks `n=` (INV-016).
- **Hand-back race.** Likelihood medium. Impact: a live agent is cut off while a hand-back may still be sent. Mitigation: the attestation is default-off (FR-9); a forgotten flag keeps.
- **A release flips the Task.** Likelihood unknown. Impact: a completed Task goes back to ready. Mitigation: V-1 and the order rule of FR-7 (INV-011, OI-8).
- **The Dispatch is settled only by closeout's own Task write.** Likelihood unknown. Impact: every first run keeps with `worker_not_settled` and REQ-1209001 is not reached. Mitigation: gate 6 and V-1 (INV-010, OI-8).
- **Unknown field names.** Likelihood medium. Impact: the step cannot read rows. Mitigation: fail closed (`lookup_failed` or `identity_uncertain`, never a release); V-1 capture before shape-dependent code.
- **A Run past 100 rows.** Likelihood low. Impact: the target is on a later page. Mitigation: paging in FR-4; `cmd_task`'s unpaged lookup still makes the terminal keep (`task_open`), which is follow-up OI-10.
- **Reruns and double calls with the coordinator during rollout.** Likelihood medium; impact harmless. Mitigation: `worker-release` is idempotent (`already_released`), a prior `released` row gives `already_gone`, and the coordinator reads first and never releases a row twice.
- **Several Dispatches per issue.** Likelihood medium. Impact: other recorded Dispatches keep their terminals. Mitigation: closeout releases only the given one, never by sweeping an issue title; the rest fall under OI-2.
- **A closeout typed into the worker's own terminal.** Likelihood low. Impact: the release cuts off the closeout's own result printing. Mitigation: none in code (INV-022); the never-as-worker rule.
- **Released rows age out of the list.** Likelihood low. Impact: a late rerun finds zero rows and keeps with `identity_uncertain`. Mitigation: recorded; V-1 may observe whether released rows stay (INV-028).
- **A child process left after the release trips archive rule 6.** Likelihood low. Impact: archive refuses for a reason other than the lock. Mitigation: V-2 reports rule 6 separately from the lock criterion (INV-002).
- **Documentation drift and neighbouring pull requests #869 and #881.** Likelihood medium. Impact: conflicting text in the same files. Mitigation: grep `docs/designs/sc-closeout.md` and `PROVENANCE.md` for the old rule; rebase before the final push.

## Invariant resolutions

<!-- Source: refactor plan, "Invariant resolutions" (from invariant-probe.md and base-selection.md "Invariant findings carried into the merge"); plan change references rewritten to merged section ids — merged per Change #16 -->
Each HIGH and MEDIUM finding of the invariant probe gets a spec-level resolution, a live check before design, or an owner question. "UNVERIFIED" marks every fact about Orca that no help text or code line shows.

| ID | Sev. | Resolution | Kind |
|---|---|---|---|
| INV-001 | HIGH | V-2 on a real done closeout: show the archive refusal on `.claude/scheduled_tasks.lock` before the release; after `TERMINAL released`, record whether the agent process and the lock file are gone and whether `/sc:worktrees archive` and `retire --apply` pass. If the lock survives, the pull request reports REQ-1209005 as not met and files a follow-up; the spec forbids whitelisting (#881) and deleting the lock. Whether Orca's release ends the session cleanly is UNVERIFIED (the help says only that it "closes ... the agent terminal"). | Live check V-2; owner question OI-7 if it fails |
| INV-003 | HIGH | FR-5 done proof: `closed_now`; or `already_closed` with `note=posted` or `already_there`; or `already_closed` plus `AUDIT clear how=done` with the same `n=`; never `reason=NOT_PLANNED`; bare closure keeps. Tests in "Test plan". WC:461's pinned sentence (test_worker_contract.py:5480) counts any `already_closed`; the stricter closeout rule goes to the owner. | Spec; owner question OI-3 |
| INV-010 | HIGH | Gate 6: the `TASK` line's `dispatch=` value is the row's `dispatchStatus`, read at settle.sh:1210 before closeout's own Task write at :1244 (verified in code). Release requires that value to be a settled status; otherwise `kept why=worker_not_settled`, which the coordinator maps to `terminal-pending` `waiting` and handles with its idle-prompt probe before any release of its own (WC:457 and :459 use that probe). The settled value set is UNVERIFIED: V-1 captures `dispatchStatus` before and after closeout's `task-update` and records whether the worker session was idle. If V-1 shows the Dispatch settles only through closeout's write, every first run keeps and REQ-1209001 is not reached; then the owner decides whether settled-before-closeout is required or an idle-prompt probe may replace it. | Spec plus live check V-1; owner question OI-8 |
| INV-012 | HIGH | The spec writes D2 literally (binding decision). A person-run closeout (WC:457) has no `--dispatch` and prints `not_applicable why=no_dispatch`; a test pins that. Who then releases that terminal is not covered by D2's wording ("only a terminal closeout kept, before a hand-back round"). The owner is asked whether the coordinator's Terminal settlement duty also covers done, merged issues whose terminal is still open after closeout (person-run, other recorded Dispatches, done-proof gaps, `handback_unknown`). WC:457's notice text changes only after that answer. | Owner question OI-2 |
| INV-032 | HIGH | The spec lists the gate walk of the coordinator path (FR-3, gates 0-13) and ties each unproven gate to a check: the task lookup reads page 1 only (INV-006, OI-10); the attestation transport (INV-013, FR-9 and "Contract and rule wording"); the Run scope (INV-008, `scope.source`); what settles a Dispatch (INV-010, INV-011, V-1); the readback and the lock (INV-001, INV-009, V-2). Acceptance: one end-to-end done closeout on a test Run that prints `TERMINAL released` and then passes archive and retire. Until that run exists, the pull request does not claim REQ-1209001 or REQ-1209005 as met. | Spec plus live checks |
| INV-002 | MED | V-2 records archive rule 6 (scripts/worktree_cleanup.py:2161-2172) separately from the lock result; a leftover process is reported as its own refusal with a follow-up and never counted against the lock criterion. | Live check V-2 |
| INV-004 | MED | A rerun that cannot rebuild the done proof keeps with `done_unproven`; a test pins it. Recovery is the coordinator's duty only if OI-2 says so. Using the run's own done marker (`DONE_MARK`, settle.sh:843, scanned at :862 only for open issues) as proof is a possible follow-up, not in this change (OI-12). | Spec; owner question OI-2 |
| INV-005 | MED | Terminal settlement: before writing a retained mark from a closeout `kept` that was decided before any row read (gates 1-9), the coordinator reads the row; a `released` row is recorded `terminal-released` with the note observed released (the contract already says the coordinator "reads first"). The script is not changed for this. | Spec (contract) |
| INV-006 | MED | `TASK none_found` keeps (`task_open`), as in the base rule. The suggested exception ("proceed when the paged lookup finds exactly one row") is not adopted, because closeout would then release a terminal whose Task it did not complete. Consequence: on a Run over 100 rows the unpaged `cmd_task` (settle.sh:1206-1208) makes the terminal keep; the paging of FR-4 still guards uniqueness. `cmd_task` stays unchanged (FR-7); paging it is a follow-up (OI-10). | Spec; follow-up |
| INV-007 | MED | FR-4: cap of 10 pages, cursor chain to the end, a repeated cursor is a cycle, `scope.source` `bound` on every page; any breach keeps with `lookup_failed`. V-1 captures real `worker-list` JSON; if a total or change field exists, the spec requires the rows collected to equal it; if none exists, the pull request records the limit and the owner decides whether WC:461's complete-read sentence changes. | Spec plus live check V-1; owner question OI-9 |
| INV-008 | MED | Use `scope.source == bound` on every page (documented in `worker-list --help`). Compare the row's `runId` with the bound Run only if V-1 shows a Run-id field in `run-current` and `runId` on rows; once that comparison exists, a row missing the field keeps (`identity_uncertain`). If V-1 shows no Run-id field, the `other_run` gate is dropped and the pull request says so. | Spec plus live check V-1 |
| INV-011 | MED | V-1 records whether a release flips the Task and what settles a Dispatch. If both "flip" and "settled only by closeout's write" hold, no order ships and the owner decides. The spec states: no order may lose the completed Task and skip the release silently. | Live check V-1; owner question OI-8 |
| INV-013 | MED | WC:451 and WC:458 say the coordinator passes `--handback-clear` with `--dispatch` after reading its run note; pins for that wording; a command-to-skill-to-script transport test and an absent-flag test. | Spec |
| INV-015 | MED | FR-5: the last `ISSUE` line is final; one earlier line is allowed only if it is `escalated ... why=no_verdict` with the same `n=`; anything else is `receipt_invalid`. Tests for both orders. | Spec |
| INV-016 | MED | Gate 3 checks `AUDIT n=` against the final `ISSUE n=`; gate 8 re-reads the issue's `state` and `stateReason` with the read settle.sh already makes (:405), and the pull request's `mergedAt`. Tests: an audit for another issue; a stale closed receipt for an open issue. | Spec |
| INV-018 | MED | The script reports reasons only. Terminal settlement maps them, in sentences that respect the closed vocabulary (test_worker_contract.py:5995-6034): `released` and `already_gone` give `terminal-released`; any `failed` gives `terminal-retained` with `release-failed`; `not_done` and `handback_pending` give `terminal-retained` with `handback-open`; `other_run` and `shared_handle` give `terminal-pending` `waiting-on-person` with that reason, back to `waiting` when it clears; `lookup_failed`, `no_orca`, `no_orca_run` and `worker_not_settled` give `terminal-pending` `waiting`, read again at later wakes; `identity_uncertain` gives `terminal-retained` with `identity-uncertain`; `handback_unknown` is decided by the coordinator from its own run note (open round or stop line: `handback-open`; the person's order: `person-kept` or `person-declined`; an open S14 ask: `terminal-pending` `waiting`; none of these: `not-releasable` until OI-2 is answered); every other `kept` gives `terminal-retained` with `not-releasable`; `not_applicable` writes no mark and is reported once. A test pins the mapping. | Spec (contract) |
| INV-019 | MED | Owner question OI-1, raised in the pull request and not resolved. Acceptance requirement on that branch: no send targets a released terminal. `not_done` and `handback_pending` keep (gates 4-5). | Owner question |
| INV-020 | MED | Closeout releases only the Dispatch it was given; an old failed Dispatch passed in keeps with `task_open` (TASK `already_failed`); a test pins it. The issue's other recorded Dispatches fall under OI-2. | Spec; owner question OI-2 |
| INV-021 | MED | FR-8: the direct-script route (refs/result.md:59-67) gains the `terminal` line and the attestation; a test shows both routes give the same eligibility, at most one release and the same final field. | Spec |
| INV-023 | MED | O9 keeps the pin "any other closeout result leaves the terminal as it is" inside "for `/sc:closeout`, any other closeout result leaves the terminal as it is, and the coordinator itself releases only a terminal that closeout kept ...", which is true for both actors ("Contract and rule wording"). No tuple limit is removed. | Spec |
| INV-009 | MED (addressed) | Kept: capture field names before shape-dependent code (FR-4, FR-10). | Spec |
| INV-027 | MED (addressed) | Kept: `failed` with exit 1 plus the non-atomicity rule (FR-2 and FR-7). | Spec |
| INV-014 | LOW | The command file reaches exactly 100 lines (FR-9). | Spec |
| INV-017 | LOW | `dispatch_id=` on the `TERMINAL` line and `closeout.terminal.dispatch_id` (FR-2, "Result block and check contract"). | Spec |
| INV-022 | LOW | No self-release guard; recorded risk ("Risks and edge cases"). | Risk |
| INV-024 | LOW | The corrected grammar refuses a leading `-` (FR-1, FR-3 gate 0). | Spec |
| INV-025 | LOW | `reason=NOT_PLANNED` never counts as done (FR-5, gate 8). | Spec |
| INV-026, 029, 030 | LOW (addressed) | Kept as merged (STOP `null`; `--match differs` first; split ban list). | Spec |
| INV-028 | LOW | Zero rows keep with `identity_uncertain`; a late rerun after rows age out is a recorded risk; whether released rows stay in the list is UNVERIFIED (V-1 may observe it). | Risk |
| INV-031 | LOW | The settle.sh:1133 comment is updated (FR-1). | Spec |

## Open items the design stage must settle

<!-- Source: refactor plan, "Open items the design stage must settle"; attribution to debate positions made neutral — merged per Change #16 -->
- **OI-1 (owner question, not resolved here): D2 against the Not-done result duty.** D2 says the coordinator releases a kept terminal before a hand-back round. WC:459 sends the hand-back instruction, through send and the idle-prompt probe, to the idle agent in that same worktree, and "creates no Task and starts no worker". Releasing the terminal first removes the agent the instruction goes to. The pull request names this tension for the owner and does not resolve it; the spec only requires that no send targets a released terminal (INV-019).
- **OI-2 (owner question): coordinator scope beyond D2's wording.** Does the coordinator's Terminal settlement duty also release terminals closeout could not reach: person-run closeouts without `--dispatch` (WC:457), the issue's other recorded Dispatches (retries, WC:461), done-proof gaps on reruns, `handback_unknown` when no round, order or ask is open, and `not_applicable`? Covering them is the recommended answer; D2's literal wording excludes it (INV-004, INV-012, INV-020).
- **OI-3 (owner question): the done rule.** Closeout requires a done proof (FR-5); WC:461's pinned sentence ("the closeout issue item is `closed_now` or `already_closed`", test_worker_contract.py:5480) does not. Which rule stands for the coordinator's own release?
- **OI-4 (design): Terminal settlement sentences that no longer fit D2.** The pinned three-conditions sentence (test_worker_contract.py:5480; weakening mutations :5691-5693) and the pinned keep rule (:5694-5699, "an escalated item or any other result that is not done, the coordinator keeps the terminal") describe a coordinator release on the done path; under D2 the coordinator's release happens on a not-done result before a hand-back round. The design picks wording that keeps each pin true (for example, making the three conditions the condition of closeout's release, which the coordinator records) or lists each pin and mutation edit by name. This depends on OI-1 and OI-2.
- **OI-5 (live check V-1, before shape-dependent code):** capture real `worker-list` and `run-current` JSON (row fields `dispatchId`, `terminalState`, `projection.nextAction.kind`, `runId`, the `dispatchStatus` values, the terminal handle field, `page.nextCursor`, `scope.source`, any total or change field; the Run-id field of `run-current`); one throwaway `worker-release` on a settled test Dispatch, with Task status and Dispatch status before and after; whether closeout's `task-update` is what settles a Dispatch; whether the released row stays in the list.
- **OI-6 (live check V-2, acceptance):** one end-to-end done closeout on a test Run: the archive refusal on the lock before; `TERMINAL released`; the agent process and the lock after; archive and retire results, rule 5 and rule 6 reported separately.
- **OI-7 (owner question, only if V-2 shows the lock survives):** may the session be ended some other way? No help text gives one.
- **OI-8 (owner question, only if V-1 shows a flip, or that only closeout's write settles a Dispatch):** which order ships, or whether an idle-prompt probe may replace the settled-before-closeout gate.
- **OI-9 (owner question, only if V-1 shows no page total):** does WC:461's complete-read sentence change?
- **OI-10 (follow-up issue, out of scope):** `cmd_task`'s unpaged first-row lookup (settle.sh:1206-1208) makes the terminal keep on Runs over 100 rows.
- **OI-11 (design):** the final name of the attestation flag (`--handback-clear` proposed) and of the proposed reason tokens; whether a person outside a coordinator round may pass the flag (one position: a person without run-note evidence keeps; the other: a person may pass it); the final Will Not sentence (the form in "Contract and rule wording" is proposed; it must keep the stop, abandon and message bans).
- **OI-12 (optional follow-up):** accept the run's own done marker as done proof on reruns (INV-004).

## Out of scope

<!-- Source: Base (original, modified) — union of Variant A, Variant B and Variant C "Out of scope", contradictions removed ("No new public closeout flags" dropped per FR-9) — merged per Change #16 -->
- Changes to `scripts/worktree_cleanup.py`, including any lock whitelist (#881); deleting the lock.
- Terminal close, stop, abandon, send, worker launch, and the pipeline's `release-worker`.
- Title-based or handle-based lookup; retry loops; any Orca flag beyond those listed in FR-4.
- Releasing more than the given Dispatch from closeout; `/sc:worktrees` steps.
- Changing `check`, the item set or the meaning of `closeout.status`.
- Terminal accounting (WC:462); #869's paragraphs of WC; `cmd_task` output.
- Automating the live checks V-1 and V-2.
- Staging generated `.claude/` copies.
