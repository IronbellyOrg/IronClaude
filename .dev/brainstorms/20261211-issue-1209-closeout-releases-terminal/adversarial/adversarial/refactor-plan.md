# Refactoring Plan: Merge into Base (Variant C)

Step 4 of the adversarial comparison for issue 1209 (closeout releases the finished worker's terminal), written by the debate-orchestrator, which argues for no variant. Inputs: `base-selection.md`, `work/base-selection.json`, `blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`, `debate-transcript.md` (Round 2 and the scoring matrix), `work/scoring-matrix-round2.md`, `invariant-probe.md`, `diff-analysis.md`, the template in `~/.claude/skills/sc-adversarial-protocol/refs/artifact-templates.md` section 4, the method in `~/.claude/skills/sc-adversarial-protocol/SKILL.md` "Refactoring Plan Generation (T05.01)", and the owner's binding decisions in `.dev/issues/1209/issue-summary.md` (block "Decided for this work (iteration 4)", line 57; acceptance criteria REQ-1209001 to REQ-1209005, lines 48-52).

Paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1209` unless absolute. "F/" is this folder. "WC" is `src/superclaude/core/WORKER-CONTRACT.md`. "settle.sh" is `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`. "SKILL.md", "refs/" and "templates/" are under `src/superclaude/skills/sc-closeout-protocol/`.

The merge executor must produce ONE spec. Where a change below says "carry", it means rewrite the text into the merged document in its final form, with the corrections named here. Never paste a variant paragraph that a later change contradicts.

## Overview

- Base: Variant C (haiku:qa). Skeleton for the release rule, the criteria and the edge cases.
- Incorporating strengths from: Variant A (opus:architect) in full where it won (decisions list, stdin input, one ordered gate table, numbered Orca call sequence, status-to-token table, YAML snippet, skill wave step, test plan layout, live checks V-1 and V-2, leaving WC:456 and WC:471 alone, naming the D2 tension); Variant B (sonnet:refactorer) where it won (`failed` status with exit 1, Dispatch-id check at the trust boundary in corrected form, keep-the-pins method for O9, Terminal settlement exact edits, Orca verb allow-list, coordinator duty for uncovered Dispatches raised as an owner question, static lock test).
- Planned changes: 16.
- Risk level: Medium overall. Two changes are High (the ordered gate table and the contract wording), because they carry the safety rule of an irreversible action and the pinned contract text.
- Margin note: the base won by 0.0004 on a tiebreaker. The merged spec is meant to be the same document whichever base is used: A's structure with C's safety rules and B's repairs (the three Round 2 syntheses, `debate-transcript.md` lines 562, 700 and 868).

## Verified facts the merge relies on

Every citation the merged spec carries is listed here with the line number re-read on 2026-12-11 in this checkout (base `b0de334c1`; #1088 merged as PR 1294 at `b4417681b`, #1053 merged as PR 1292 at `ec742fd50`, both seen in `git log`). The merge uses these numbers, not the ones in the variants, and writes them as "current line N, re-check when building", because neighbouring work edits the same files.

| Fact | File and current line | Correction against a variant or input |
|---|---|---|
| Header usage block | settle.sh:14-18 (check line :18) | none |
| Output and exit header | settle.sh:30-38 | none |
| Header contract "no stdin read except in check" | settle.sh:39 | none |
| Header "Writes" line | settle.sh:40-41 | none |
| Flag helpers `once`, `need_value` | settle.sh:72, :79 | A said :72-82; cite the two function lines |
| `check` reads the reference token table | settle.sh:136-137 | none |
| `check` loops over ISSUE and TASK only, first match | settle.sh:138-139 | none |
| A closed issue prints `already_final how=already_closed none` before any marker scan | settle.sh:852-858 (marker scan :862, `DONE_MARK` :843) | none |
| `already_closed` with a note comes only from `do_close` | settle.sh:727-742 (prints at :733, :742) | none |
| Issue read with `state,stateReason` | settle.sh:403-405 | none |
| Section comment "orca is called here and nowhere else" | settle.sh:1133 | must change (INV-031) |
| `task_out` prints and exits; `escalated` exits 1 | settle.sh:1136-1146 (exit at :1144) | none |
| Explicit Dispatch completes the Task whatever the verdict; the title path needs `--issue-done` | settle.sh:1183-1189 | none |
| Merged check | settle.sh:1190-1194 | none |
| Orca and Run check | settle.sh:1197-1201 | none |
| Unpaged `worker-list`, first matching row | settle.sh:1204-1212 (`first` at :1208) | none |
| `DISPATCH_STATE` (the row's `dispatchStatus`) is read before the Task write | read at settle.sh:1210, write at :1244 | new fact, used for INV-010 |
| `already_failed` Task path | settle.sh:1241-1242 | none |
| Main usage string and dispatcher | settle.sh:1256, `task)` at :1263 | none |
| `--issue-done` rule | SKILL.md:65 | none |
| Audit only when `links=closing` | SKILL.md:66 | none |
| Wave 3 passes two lines to `check` | SKILL.md:67 | none |
| Will Not rule to narrow | SKILL.md:118 | issue-summary says line 120 (stale) |
| Orca-scope rule | SKILL.md:124 | none |
| "never a worker" | `commands/closeout.md`:19 | none |
| argument-hint | `commands/closeout.md`:9 | none |
| Usage line | `commands/closeout.md`:28 | none |
| `--dispatch` option row | `commands/closeout.md`:37 | none |
| Will Not rule to narrow | `commands/closeout.md`:75 | issue-summary says line 76 (stale) |
| Orca-scope rule | `commands/closeout.md`:81 | none |
| Command file length | `commands/closeout.md` has 98 lines | X-014: A said 99 |
| Field table; `closeout.task` row | refs/result.md:9-22; task row :20 | none |
| Audit is not an item | refs/result.md:26 | none |
| complete, partial, stopped | refs/result.md:30-34 | none |
| The check | refs/result.md:36-38 | none |
| `--match differs` first in every step | refs/result.md:40; refs/settle.md:35 | none |
| `issue.handback: none` also on unclear outcomes | refs/result.md:46 | none |
| Direct-script route | refs/result.md:55-69 (code block :59-67) | INV-021 |
| Line-shape table; TASK row | refs/settle.md:20-25; :23 | none |
| UNVERIFIED items section | refs/settle.md:108 (section 8) | none |
| Template `task:` group and boundary | templates/result.md:22-26 (escalations :27) | none |
| O9 | WC:326 | issue-summary says :320 (stale) |
| Closeout duty: the coordinator passes the Dispatch id | WC:451 | none |
| Post-merge finish opening (names the release exception) | WC:456 | none |
| Saved number and notice: the person types `/sc:closeout <PR>` themselves | WC:457 | none |
| Merge check: the coordinator starts closeout with the issue number and the Dispatch id | WC:458 | none |
| Not-done result: the hand-back goes to the idle agent in the same worktree | WC:459 | none |
| Terminal settlement | WC:461 | issue-summary says :455 (stale; :455 is Completion) |
| Terminal accounting | WC:462 | none |
| Never entry | WC:471 | none |
| Fake Orca | tests/skills/test_closeout_protocol.py:331-382 (`worker-list` at :368-369) | A said :364-381, B :340-381 |
| Source-scan ban list with `worker-release` | test_closeout_protocol.py:1433-1446 (`worker-release` at :1438) | none |
| 16-token pin on the reference table | test_closeout_protocol.py:3234-3237 | none |
| Task step calls only four verbs | test_closeout_protocol.py:3346 | none |
| Template test | test_closeout_protocol.py:3919 | none |
| `NEVER_IN_A_SCRIPT` (both scripts) | test_closeout_protocol.py:4137-4151, applied at :4154-4165 | none |
| Orca only in settle.sh | test_closeout_protocol.py:4168-4174 | none |
| Full-run write test, ban at :4195-4197 | test_closeout_protocol.py:4177-4200 | none |
| `OPTION_ROWS` | tests/commands/test_closeout_command.py:14 | none |
| argument-hint pin | test_closeout_command.py:57 | none |
| Options table test (named "exactly_the_three_arguments") | test_closeout_command.py:60-61 | needs a rename and a fourth row |
| 100-line cap | test_closeout_command.py:107-108 | base-selection said :106-107 |
| Will lists equal in command and skill | test_closeout_command.py:131-140 | none |
| Plugin byte copy | test_closeout_command.py:151 | none |
| O9 pin tuple | tests/skills/test_worker_contract.py:4585-4596 (limits :4590-4594) | none |
| Case-sensitive limit match | test_worker_contract.py:4619-4620 | none |
| `_PM_PHRASES` | test_worker_contract.py:5406 | none |
| `settlement_scope` pins | test_worker_contract.py:5477-5485 ("without asking ..." at :5479; three-conditions sentence at :5480) | X-012: no pin on "the coordinator releases the terminal of every worker Dispatch" |
| Weakening mutations on the three conditions and the keep rule | test_worker_contract.py:5689-5699 | new constraint (OI-4) |
| `_NEVER_SETTLEMENT` | test_worker_contract.py:5881-5885 | none |
| `_L446_EXCEPTION` (the line-456 exception) | test_worker_contract.py:5930-5933 | none |
| Closed settlement vocabulary: every backticked hyphenated token in the Terminal settlement and Terminal accounting lines must be one of 13 | test_worker_contract.py:5995-6034 (test at :6030) | new constraint (Change 10) |
| Archive rule 5, unknown ignored files | scripts/worktree_cleanup.py:2137-2158 (ignored check :2145-2152) | none; `scheduled_tasks` does not occur in the file |
| Archive rule 6, a process inside is tolerated only while Orca terminals are open | scripts/worktree_cleanup.py:2161-2172 | none |

Orca facts, from the installed help read on 2026-12-11 (quote these; state no other flag):

- `orca orchestration worker-release --dispatch <dispatch_id> [--retry-request <id>] [--json]`. "Post-completion cleanup for a settled (succeeded or failed) worker; closes only the exact coordinator-owned agent terminal of that worker." "A settled Dispatch created by orchestration dispatch has no owned terminal resource and is reported retained without process action." "An inspectable output archive is preserved before the terminal closes." "Never closes setup terminals, configured tabs, reused or pre-existing terminals, user-taken-over terminals, or unproven identities." "Idempotent: repeating the call reports already_released. Only release_unknown exits 1; retained, release_pending, and already_released exit 0." The help names no JSON field of its answer.
- `orca orchestration worker-list [--run <run_id>] [--terminal-state <...>] [--include-remote] [--cursor <cursor>] [--limit <1-100>] [--json]`. "Terminal state is process accounting and is reported separately from Task status; a completed Task can still own a live terminal." "Returns at most 100 local rows, newest first, by default ... Continue with the opaque page.nextCursor value unchanged." "Without --run the list is scoped to the Run bound to the calling terminal, and to every Run when there is no binding; the receipt reports which in scope.source (flag, bound, or all)." The help names no row field and no page total.
- `orca orchestration run-current [--from <handle>] [--json]`: "Show the Run bound to this coordinator." No Run-id field is documented.
- The merged spec passes exactly: `run-current --json`; `worker-list --json` and `worker-list --json --cursor <page.nextCursor>`; `worker-release --dispatch <ID> --json`. Never `--run`, `--terminal-state`, `--include-remote`, `--limit`, `--retry-request`, `--pairing-code`, `--environment`, `--issue`, `--pr`.
- UNVERIFIED (from the contract text, not the help): row fields `dispatchId`, `terminalState`, `projection.nextAction.kind`, `runId`, the `dispatchStatus` values, the terminal handle field name, any page total or change counter. V-1 captures them before shape-dependent code is written.

## Target structure of the merged document

Title: `# Spec: closeout releases the finished worker's terminal`. One line under the title names the base commit and says line numbers are current and must be re-checked when building. H2 headings, in this order, no H3 (the shared skeleton plus two sections):

1. `## Decisions taken as given (owner decided; do not reopen)`: numbered D1 to D9, then a short "Terms" list.
2. `## Functional requirements`: FR-1 to FR-10 (map below).
3. `## Answers to the seed brief's open questions`: items 1 to 6, each ending "Reason: ...".
4. `## Result block and check contract`
5. `## Contract and rule wording`
6. `## Test plan`: per file, then "Live checks" V-1 and V-2.
7. `## Risks and edge cases`: one bullet per risk with likelihood and impact.
8. `## Invariant resolutions`: one row per INV id.
9. `## Open items the design stage must settle`
10. `## Out of scope`

FR map of the merged spec: FR-1 subcommand and interface; FR-2 output line and closed tokens; FR-3 ordered gate table; FR-4 Orca call sequence; FR-5 done proof and receipt rules; FR-6 Orca verb allow-list; FR-7 skill wave step and order; FR-8 direct-script route; FR-9 command option (the attestation); FR-10 live acceptance gates (V-1 and V-2 as gates; their procedure stays in the test plan).

## Planned Changes

### Change 1: Numbered decisions and terms (from Variant A, with B's D7)
- **Source**: Variant A, "Decisions taken as given", D1-D7; Variant B, D7 (lock never whitelisted).
- **Target**: Base, "Decisions taken as given" (restructure: C's three prose paragraphs become a numbered list).
- **Rationale**: S-001 (C has no ids; Structure 4 NOT MET in both passes, `base-selection.md` Structure table). All three variants carry the same owner facts; the list makes them referable.
- **Integration point**: D1 closeout owns the release on the done path, under the owner's standing order of 2026-12-04 (cite `.dev/issues/1209/issue-summary.md:57`). D2 the coordinator releases only a terminal closeout kept, before a hand-back round (binding text; its tension with WC:459 is OI-1, not resolved here). D3 the verb is Orca's `worker-release`; never terminal close, `worker-stop`, `worker-abandon`, send, or the pipeline's `release-worker` verb (`src/superclaude/cli/issue_pipeline/cli.py:201`, cited by A and B; re-check when building). D4 a terminal that is already gone is a reported outcome, never a closeout failure. D5 the release goes before the task settling only if V-1 shows that releasing flips the Task. D6 built on the two-item base of #1088 (`check` reads ISSUE and TASK, settle.sh:138). D7 O9 and Terminal settlement change in the same pull request as the code, with the tests that pin their wording. D8 `.claude/scheduled_tasks.lock` is never whitelisted (#881) and never deleted; REQ-1209005 is a live acceptance check. D9 the terminal is not a third item (C's base text). Then a "Terms" list defining Dispatch, Run, O9, S14 (the terminal ask of WC), REQ-1209001 to 005, V-1, V-2 (Clarity 4, NOT MET in all three).
- **Risk**: Low. Restructuring only; no rule changes.

### Change 2: FR-1, stdin interface and the attestation flag (from Variant A, polarity reversed)
- **Source**: Variant A FR-1; A Round 2 response 4 (polarity reversed); B Round 2 response 10 and C Round 2 response 3 (both accept stdin).
- **Target**: Base FR-1 (replace C's receipt-valued flags `--issue-result`, `--task-result`, `--audit-result`, `--handback`, `--retain-code`).
- **Rationale**: C-001 to A (3/3, 72.3%) and C-002 to A (2/3 and one tie, 61.5%); C-004, X-001 and X-015 to A (3/3). Fixes C's X-015 (clearance required, no transport).
- **Integration point**: Interface `settle.sh terminal <PR> [--dispatch ID] [--handback-clear] [--match M]`, reading the `ISSUE`, `TASK` and `AUDIT` lines on standard input. Header edits: a usage line in settle.sh:14-18; settle.sh:39 becomes "no stdin read except in check and terminal"; settle.sh:40-41 adds "and the Orca terminal release"; the output and exit header (:30-38) gains the TERMINAL line and "1 for failed"; the section comment at :1133 changes so it no longer says orca is called only in the task step (INV-031); the main usage string at :1256 and the dispatcher next to `task)` at :1263 gain `terminal`. Flags are parsed with `once` (:72) and `need_value` (:79). `--dispatch` must match `^[A-Za-z0-9_][A-Za-z0-9_.-]*$` (a leading `-` is refused; Change 6). `--handback-clear` takes no value.
- **Risk**: Medium. It changes the header contract and adds a public flag; both are named and tested.

### Change 3: FR-3, one ordered gate table (A's form, C's predicates, the Round 2 order)
- **Source**: Variant A FR-3 (form) and S-005 table; Variant C FR-2 to FR-6 (gate contents); the Round 2 order (C Round 2 response 5, `debate-transcript.md` line 828).
- **Target**: Base FR-2, FR-3, FR-4 and the ordering sentences of FR-5 and FR-6 (restructure into one table; delete "Other negative gates may return before any worker lookup").
- **Rationale**: S-009 (C has no order; Clarity 1 NOT MET in both passes); C conceded (Round 2 response 5). Gate contents keep C's winners: X-006 and C-008 (3/3, 89.7%), X-018 and C-006 (3/3), X-019 and C-005 (3/3), C-003 (3/3). `--match differs` comes first (X-016, C-032; refs/settle.md:35).
- **Integration point**: The merged FR-3 is this table. First match wins; nothing is read or written past the gate that matched. "stdin" means only the lines piped in.

| # | Gate | Reads | Result |
|---|---|---|---|
| 0 | Missing `<PR>`, unknown or repeated flag, flag without a value, `--dispatch` not matching `^[A-Za-z0-9_][A-Za-z0-9_.-]*$` | none | `SETTLE_FAIL usage`, exit 2 |
| 1 | `--match differs` | none | `kept why=merge_differs` |
| 2 | No `--dispatch` | none | `not_applicable why=no_dispatch` (no receipts required) |
| 3 | Receipts malformed: no `ISSUE` line, an unparsable line, more than one `TASK` or `AUDIT` line, an earlier `ISSUE` line other than `escalated ... why=no_verdict` with the same `n=`, or an `AUDIT` `n=` that differs from the final `ISSUE` `n=` (FR-5) | stdin | `kept why=receipt_invalid` |
| 4 | Final `ISSUE` line: `settled how=left_open` gives `not_done`; any `escalated` line (`unclear`, `no_verdict`, `reopened`, the lookup tokens) gives `unclear`; a line without a done proof (FR-5) gives `done_unproven` | stdin | `kept why=not_done`, `unclear` or `done_unproven` |
| 5 | Audit: `AUDIT flagged` gives `handback_pending`; `AUDIT escalated` gives `audit_escalated`; an `ISSUE` line with `links=closing` and no `AUDIT` line gives `audit_missing` | stdin | `kept why=...` |
| 6 | Task: `TASK` missing, `escalated`, `none_found`, or `already_final how=already_failed` gives `task_open`; a `dispatch=` value on the `TASK` line that is not a settled Dispatch status gives `worker_not_settled` (INV-010; the value set is UNVERIFIED until V-1) | stdin | `kept why=task_open` or `worker_not_settled` |
| 7 | No `--handback-clear` | none | `kept why=handback_unknown` |
| 8 | Fresh GitHub reads: `gh pr view <PR> --repo <R> --json mergedAt` as at settle.sh:1192-1194 (empty gives `not_merged`; failed or malformed gives `lookup_failed`); `gh issue view <N> --repo <R> --json state,stateReason` as at settle.sh:405 (not `CLOSED`, or `stateReason` `NOT_PLANNED`, gives `issue_changed`; failed gives `lookup_failed`) | gh | `kept why=...` |
| 9 | Orca and Run, as at settle.sh:1197-1201 | `run-current` | `kept why=no_orca` or `no_orca_run` |
| 10 | Identity on the paged list (FR-4 step 2): cap reached, a failed page, a cursor cycle, or `scope.source` not `bound` gives `lookup_failed`; zero rows, more than one row, or a missing identity field gives `identity_uncertain` | `worker-list` | `kept why=...` |
| 11 | The one row: `terminalState` `released` gives `already_gone how=already_released` with no release call; `runId` not the bound Run gives `other_run` (only if V-1 shows both fields, INV-008); another row on the same terminal handle that is active or newer gives `shared_handle`; `terminalState` `reclaimable` with `projection.nextAction.kind` `release` goes on; any other row gives `not_releasable` with `state=` | none | as stated |
| 12 | Re-read right before the release (FR-4 step 3) and run gates 10-11 again on the new snapshot; a change is reported by the gate it trips | `worker-list` | as gates 10-11 |
| 13 | Release once and read back (FR-4 steps 4-5) | `worker-release`, `worker-list` | `released`, or `failed` |

  The merged text also states: gates 1-7 make no `gh` and no `orca` call; gates 3-7 never authorize a release, they only keep; the reported reason is the first gate that matches, so paired cases are deterministic (Change 11 tests `--match differs` with no Dispatch, and `left_open` with a failed Task).
- **Risk**: High. This is the safety rule of an irreversible action. Rollback: C's FR-2 to FR-6 text (safe, but unordered).

### Change 4: FR-4, numbered Orca call sequence (from Variant A, amended by C and the repairs)
- **Source**: Variant A FR-4; Variant C FR-6 (re-read before the mutation; readback decides); C-030 and X-017 (no answer parser; C conceded, Round 2 response 8).
- **Target**: Base FR-5 second paragraph and FR-6 (replace).
- **Rationale**: C-007 and X-007 to A (3/3); C-009 to C (2/3 and one tie, 75.5%). A's "exact four-call sequence" stops being four calls once paging and the re-read are in (C Round 2 critique of A, line 858), so the merged text lists steps, not a call count.
- **Integration point**: 1. `orca orchestration run-current --json`. 2. `orca orchestration worker-list --json`, then `orca orchestration worker-list --json --cursor <page.nextCursor>` until no cursor is returned, at most 10 pages; every page must report `scope.source` `bound`; a cursor seen twice is a cycle. Select every row whose `dispatchId` equals `--dispatch`, across all pages. 3. Right before the release, read the list again the same way. 4. `orca orchestration worker-release --dispatch <ID> --json`, once. Exit 1 gives `failed why=release_unknown`; any other non-zero exit gives `failed why=release_failed`; exit 0 goes on. The answer is not parsed. 5. Read the list again the same way. Row `released` gives `released how=released state=released`; a read that fails or is incomplete gives `failed why=readback_failed`; any other state gives `failed why=release_failed state=<that state>`. No retry and no `--retry-request`. Add the flags sentence from "Verified facts": only these flags are passed. Keep C's FR-6 rule "capture real JSON during the acceptance probe", narrowed to the `worker-list` and `run-current` shapes (base strength 11).
- **Risk**: Medium. More Orca reads than any variant; each is bounded.

### Change 5: FR-2, output line, five statuses and the token table (A's table form, B's `failed`, C's handle)
- **Source**: Variant A FR-2 (table, S-005); Variant B FR-5 and FR-6 (`failed`, exit 1); Variant C FR-8 (terminal handle on the line).
- **Target**: Base FR-8 (replace).
- **Rationale**: S-005 to A (3/3); X-004 to B (3/3, 74.3%); C-012 agreed by all three in Round 2 (five outcome words); C-014 to C (3/3). C's `code=` field is dropped and the six-code mapping moves to the coordinator (C-015, C-016; C Round 2 response 4; base-selection item 20). INV-017: the key that holds the Dispatch id is renamed so it does not reuse the `TASK` line's `dispatch=` (which holds the dispatch status, refs/settle.md:23).
- **Integration point**: Line shape `TERMINAL <status> dispatch_id=<ID|none> terminal=<HANDLE|none> how=<token> [state=<terminalState>]`, or `why=<token>` in place of `how=`. No value holds whitespace; `state=` is sanitized as `DISPATCH_STATE` is at settle.sh:1210 and left out when no row was read; the handle field name is UNVERIFIED (V-1). Table:

| Status | Exit | Tokens |
|---|---|---|
| `released` | 0 | how `released` |
| `already_gone` | 0 | how `already_released` |
| `not_applicable` | 0 | why `no_dispatch` |
| `kept` | 0 | why `merge_differs`, `receipt_invalid`, `not_done`, `unclear`, `done_unproven`, `handback_pending`, `audit_escalated`, `audit_missing`, `task_open`, `worker_not_settled`, `handback_unknown`, `not_merged`, `issue_changed`, `lookup_failed`, `no_orca`, `no_orca_run`, `identity_uncertain`, `other_run`, `shared_handle`, `not_releasable`, and `not_reached` (set only by the skill, never printed by the script) |
| `failed` | 1 | why `release_unknown`, `release_failed`, `readback_failed` |

  Bad arguments print `SETTLE_FAIL usage` and exit 2. A `failed` terminal never changes `closeout.status` and never stops the next wave (SKILL.md:62, "A step that escalates does not stop the next one"). C's 23 kept details become 21, because the person and ask tokens move into the attestation (Change 9).
- **Risk**: Medium. The new token names (`receipt_invalid`, `done_unproven`, `audit_escalated`, `audit_missing`, `task_open`, `worker_not_settled`, `issue_changed`) are this plan's names for gates the debate agreed; the design may rename them but keeps one token per gate.

### Change 6: Dispatch-id check and Orca verb allow-list (from Variant B, corrected)
- **Source**: Variant B FR-2 (regex) and FR-7 (allow-list).
- **Target**: Base FR-8 "unsafe or unrepresentable identities are refused" (replace) and new FR-6 (insert).
- **Rationale**: C-031 to B (2/3 and one tie, 72.5%); U-011 (Medium value). B's regex `^[A-Za-z0-9_.-]+$` accepts `--run` (C Round 2 new evidence 1; INV-024), so the corrected grammar refuses a leading `-`.
- **Integration point**: Gate 0 of Change 3. FR-6: `settle.sh` may call exactly `run-current`, `worker-list`, `task-list`, `task-update`, `worker-release`; `worker-release` appears once in the file, inside `cmd_terminal`; `worker-stop`, `worker-abandon`, `worker-start`, `orchestration send`, `terminal close`, `--agent`, and `--issue` or `--pr` on an `orca` line never appear (these bans exist today at test_closeout_protocol.py:4137-4165).
- **Risk**: Low.

### Change 7: FR-5, done proof and receipt rules (Round 2 repair, C's validation, INV-015, INV-016, INV-025)
- **Source**: A Round 2 new evidence 1; B Round 2 response 12; C Round 2 response 16 and new evidence 3; Variant C FR-2 (validation in the script; "A bare closed issue is insufficient").
- **Target**: Base FR-2 (replace its done sentence; its keep rules move into the gate table).
- **Rationale**: A-005 ("no preference" at 89.5%, but all three advocates agreed the repair in text); INV-003 HIGH. Base strength 3 kept.
- **Integration point**: A done proof is one of: (a) `ISSUE settled ... how=closed_now`; (b) `ISSUE already_final ... how=already_closed` with `note=posted` or `note=already_there`; (c) `ISSUE already_final ... how=already_closed` together with `AUDIT clear n=<same N> ... how=done`. In every case the line must not carry `reason=NOT_PLANNED` (INV-025; the line carries `reason=` per refs/settle.md:22), and gate 8 re-reads the issue. Bare closure keeps (`done_unproven`). Receipt rules: the last `ISSUE` line is the final one; one earlier line is allowed only when it is `escalated ... why=no_verdict` with the same `n=` (the normal (a)-then-(b) sequence of SKILL.md:63-64); anything else is `receipt_invalid`. The skill pipes every `ISSUE` line it got, in order, plus the `TASK` line and the `AUDIT` line when step (d) ran. The merged text says that the existing `check` (settle.sh:139, first match) is not a release-safety test and stays unchanged.
- **Risk**: Medium. The done rule is stricter than WC:461's pinned sentence; that difference is owner question OI-3.

### Change 8: FR-7 and FR-8, skill wave step, order and the direct route (A FR-6, C FR-7, INV-021)
- **Source**: Variant A FR-6 (step (e)); Variant C FR-7 (conditional preflight, non-atomicity, order pinned by a test); C Round 2 new evidence 4 (direct route).
- **Target**: Base FR-7 (restructure).
- **Rationale**: C-019 and X-008 to C (3/3); A-013 to C (3/3); A's "gate 5 is skipped" is dropped (A conceded, Round 2 response 9). INV-021.
- **Integration point**: SKILL.md wave 2 gains step (e) Terminal, after (c) Task and (d) Audit and before wave 3: `settle.sh terminal <PR> [--dispatch <id>] [--handback-clear] --match <M>` with the lines of Change 7 on stdin; `--dispatch` and `--handback-clear` are passed exactly when the command received them. Step (e) runs on every run that did not STOP, so the block always says why a terminal was kept. Wave 3 still passes only `ISSUE` and `TASK` to `check` (SKILL.md:67 unchanged). Order rule: the default is issue, audit, task, terminal, check, result. If V-1 shows a Task flip, the production order is issue, audit, task preflight reads, terminal, final task write and readback, check, result; the task's eligibility gate is never skipped; this split is built only if V-1 shows the flip, and `cmd_task` is otherwise unchanged (Change 13). Non-atomicity: a failure after a release is reported as it happened, never rewritten as kept. A regression test pins the observed order. FR-8: refs/result.md:59-67 gains `<S>settle.sh terminal <PR> [--dispatch ID] [--handback-clear] [--match M]   reads the ISSUE, TASK and AUDIT lines on standard input; one line` after the `task` line and before `check`, and the paragraph at :69 gains one sentence on the attestation.
- **Risk**: Medium. Two entry routes must stay equal; tested.

### Change 9: FR-9, the public attestation flag (from Variant A FR-7, reversed to default-off)
- **Source**: Variant A FR-7; A Round 2 response 4; B Round 2 response 6 and new evidence 1; C Round 2 responses 1 and 2.
- **Target**: Base FR-3 (replace its transport; keep its rule) and base "Out of scope" "No new public closeout flags" (delete).
- **Rationale**: C-004, X-001, X-015 to A (3/3); C-003 to C (3/3) for the rule. One flag carries the run-note facts that C needed (`--retain-code`, `person_kept`, `person_declined`, `terminal_ask_open`) and had no supplier for (B Round 2 assessment of C, line 698).
- **Integration point**: `commands/closeout.md` gains one option row, `--handback-clear` (no value): "Attests that the caller read the coordinator's run note and found no open hand-back round (no remaining-sent round with an unread result, no `HANDBACK STOPPED` line waiting), no person's order to keep or not release this terminal or issue, and no open S14 terminal ask. Without it closeout keeps the terminal." The `--dispatch` row (:37) becomes "The worker's Dispatch id; used to find the worker's task and, after a done closeout, to release its terminal". The argument-hint (:9) and the Usage line (:28) gain `[--handback-clear]` in place. Budget: 98 lines, plus the option row, plus the Will bullet of Change 10, is exactly 100 (test at test_closeout_command.py:107-108); nothing else is added to the command file, and longer text goes in SKILL.md. Keep C's warning that `issue.handback: none` alone is never clearance (refs/result.md:46). The three states: clear (flag given and stdin shows nothing pending), pending (stdin shows `left_open` or a flagged audit, gates 4-5), unknown (no flag, gate 7). Who may pass it is OI-11.
- **Risk**: Medium. A public surface change at the line cap.

### Change 10: Contract and rule wording (from Variants A and B, with the repairs)
- **Source**: Variant A "Contract and rule wording" (Will Not, orca scope, Will Do, WC:456 and WC:471 untouched); Variant B (O9 keep-the-pins, Terminal settlement exact edits); Variant C (keep its six codes, identity guards and the no-pending-hand-back definition).
- **Target**: Base "Contract and rule wording" (replace C's wholesale O9, "Reconcile Post-merge finish and Never wording" and "Align Not-done result").
- **Rationale**: C-022 and X-011 to B (3/3); C-024 to B (2/3 and one tie); C-023 and X-013 to A (3/3); C-026 and A-006 to A (3/3); X-012 to B (3/3); the X-010 lowercase repair; INV-013, INV-018, INV-023.
- **Integration point**:
  - SKILL.md:118 and `commands/closeout.md`:75, identical text (equality test at test_closeout_command.py:131-140). A's form, which keeps the stop, abandon and message bans in one sentence: "Stop, abandon or message a worker or its Dispatch, or release a worker's terminal in any way other than `settle.sh terminal`: under the owner's standing order of 2026-12-04 (O9) closeout releases the one Dispatch passed as `--dispatch` with Orca's `worker-release`, only after a done closeout of a merged pull request with no hand-back pending, and never uses the terminal close command." (The final wording choice is OI-11.)
  - SKILL.md:124 and `commands/closeout.md`:81: "Pass an Orca link flag, or call `orca` anywhere but in `settle.sh task` and `settle.sh terminal`."
  - Will Do (SKILL.md) and Will (command), same words, one line: "Release the finished worker's terminal after a done closeout, or keep it and say why, in the `terminal` field."
  - The SKILL.md "Files of this skill" row for settle.sh (:41) names the terminal step.
  - WC:326 O9, written by keeping every pinned phrase of test_worker_contract.py:4585-4596 word for word and in lower case (X-010), with INV-023 repaired by a sentence that holds the pinned limit and stays true: "- 2026-12-04 (O9): after a closeout that settled the issue as done, with a merged pull request and no hand-back pending, `/sc:closeout` itself ends the finished worker's terminal by Orca's release operation (its `settle.sh terminal` step) and reports it in the `terminal` field of its result, and the coordinator tells the owner in one line per pull request, with no separate yes for each terminal; for `/sc:closeout`, any other closeout result leaves the terminal as it is, and the coordinator itself releases only a terminal that closeout kept, before a hand-back round, or on the person's own order; it never uses the terminal close command, and the order is the exception named in the opening sentence of the Post-merge finish duty." The tuple gains the key-phrase pin "`/sc:closeout` itself ends" and the limit "releases only a terminal that closeout kept, before a hand-back round"; no existing pin is removed.
  - WC:461 Terminal settlement, B's method (change the minimum): (1) insert at the start "Closeout owns the release on the done path: `/sc:closeout` runs its `settle.sh terminal` step for the Dispatch it was given and reports `closeout.terminal`; the coordinator reads that field and does not release the same Dispatch again." (2) Rewrite the first sentence's subject to D2 while keeping "the owner's standing order of 2026-12-04" and "without asking, and tells the owner afterwards in one line per pull request" (pins at test_worker_contract.py:5478-5479). (3) Add the INV-018 mapping as sentences (see "Invariant resolutions"). (4) Replace "`/sc:closeout` stays on the never-as-worker list for this duty" with "`/sc:closeout` stays on the never-as-worker list: a worker never runs it, so it never releases its own terminal" (not pinned; checked by grep). (5) Keep the six codes, the identity guards, the person's latest order, the S14 rule, the complete-read rule, the readback rule and the no-pending-hand-back definition. Constraint: the Terminal settlement and Terminal accounting lines add no new backticked hyphenated token (closed set of 13 at test_worker_contract.py:5995-6009, test :6030). Write the verb there as "Orca's release operation", or put `worker-release` outside those two lines, and write `other-run` or `shared-handle` only in a sentence that also holds `waiting-on-person` (:6017-6021). The pinned three-conditions sentence (:5480) and the pinned keep rule (mutations :5689-5699) are OI-4.
  - WC:451 and WC:458: the coordinator passes `--handback-clear` together with `--dispatch` only after reading its run note (INV-013). No test pins the touched phrases today (grep in `tests/` found none); the design runs the full worker-contract test file.
  - WC:456 (Post-merge finish opening) and WC:471 (Never) keep their wording; their pins (`_L446_EXCEPTION` at :5930-5933, `_NEVER_SETTLEMENT` at :5881-5885) still hold.
  - WC:457 (the person-run notice): no edit until OI-2 is answered.
  - WC:459 (Not-done result): no edit. The spec carries only the acceptance requirement "no send targets a released terminal" and names the tension (OI-1).
  - `docs/designs/sc-closeout.md` and `src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md` (both exist): grep for the old rule and change only a sentence that contradicts the new one (U-014).
- **Risk**: High. Many pinned phrases; every pin change is listed in the test plan.

### Change 11: Test plan in Variant A's layout, with C's matrix and the invariant tests
- **Source**: Variant A "Test plan" (per file: fake Orca, new tests, changed tests with lines, live checks); Variant C test list; Variant B static lock test and appears-once test; C Round 2 new evidence 5 (changing snapshots).
- **Target**: Base "Test plan" (restructure).
- **Rationale**: S-007 to A (2/3 and one tie, 75.5%); C-029 to A (3/3); C-028 no preference (C's identity and Task matrix kept); X-011, X-012, X-014 corrections; U-013.
- **Integration point**: Per file:
  - tests/skills/test_closeout_protocol.py. Fake Orca (:331-382): a `worker-release` verb that moves the matching row's `terminalState` from `reclaimable` to `released`, replies `already_released` on a repeat, and honours `rules` for exit codes and a no-op state; `worker-list` honours `--cursor` through a `pages` key, reports `scope.source`, and can return a different snapshot on each read (so a shared handle can turn active between the lookup and the re-read). New tests, at least: released on done (exact line; calls in order run-current, worker-list pages, worker-list pages, `worker-release --dispatch ctx_1 --json`, worker-list pages; Task completed); kept on `left_open` (`not_done`) and on each escalated issue token (`unclear`); `done_unproven` on a bare `already_closed`; release on `already_closed` plus a matching `AUDIT clear how=done`; kept on an audit for another `n=` (`receipt_invalid`), a flagged audit (`handback_pending`), an escalated audit (`audit_escalated`), a missing audit when `links=closing` (`audit_missing`); `task_open` on escalated, `none_found`, `already_failed`; `worker_not_settled`; `handback_unknown` without the flag; `not_merged` and `issue_changed` (open; `NOT_PLANNED`) with no Orca call; `no_orca`, `no_orca_run`; target on page 2 found; cap reached, failed page, cursor cycle, `scope.source` `all` (all `lookup_failed`); zero rows and two rows (`identity_uncertain`); `other_run`, `shared_handle`, `not_releasable` per state; already gone (no release call; a second full run is also `already_gone`); a changed snapshot before the release gives zero releases; `failed` for exit 1, for a no-op readback and for a failed readback (exit 1, block still printed); usage refusals for `--dispatch` values `--run`, `--json`, empty and whitespace; paired gates (`--match differs` with no Dispatch gives `merge_differs`; `left_open` with a failed Task gives `not_done`); both `ISSUE` line orders (INV-015); `check` ignores a `TERMINAL` line; tokens match refs/settle.md; template keys; order pinned after V-1; the never-a-worker sentence pinned; both entry routes give the same result (INV-021); the cleanup script never names `scheduled_tasks.lock` (U-013). Changed tests: `test_settle_script_source_scan` (:1433) drops `worker-release` from its list (:1438) and asserts it occurs once, inside `cmd_terminal`; `NEVER_IN_A_SCRIPT` (:4137) is split so `worker-release` stays banned in `branch-landed.sh` and is allowed only in `settle.sh`; the full-run test (:4177) keeps its task-only ban at :4195, and a new full run with `terminal` has exactly one `task-update` and one `worker-release`; the template test (:3919) gains the new keys; the 16-token pin (:3237) stays, because the terminal table rows use the first cell `terminal`; the four-verb task test (:3346) stays.
  - tests/commands/test_closeout_command.py: `OPTION_ROWS` (:14) and the argument-hint pin (:57) gain `--handback-clear`; the options test (:60-61) is renamed for four arguments; the 100-line cap (:107-108) holds at exactly 100 (98 today); the Will lists stay equal (:131-140); the plugin byte copy (:151) is regenerated with `make build-plugin`, then `make sync-dev` and `make verify-sync`.
  - tests/skills/test_worker_contract.py: the O9 tuple (:4585-4596) gains two pins and loses none; `_PM_PHRASES` `settlement_scope` (:5477-5485) keeps "without asking, and tells the owner afterwards in one line per pull request" and gains pins for the inserted first sentence, the mapping sentences and the never-as-worker clause; the closed vocabulary test (:6030) passes unchanged (Change 10 constraint); `_NEVER_SETTLEMENT` and `_L446_EXCEPTION` are unchanged; new pins for the WC:451 and WC:458 attestation wording; every other pin or mutation change that OI-4 needs is listed by name.
  - Live checks V-1 and V-2 (procedure in "Invariant resolutions" rows INV-001, INV-007, INV-008, INV-010, INV-011, INV-032, and OI-5, OI-6), recorded in the pull request, not in pytest.
- **Risk**: Medium. The fake grows; shape-dependent tests wait for V-1.

### Change 12: Result block, YAML snippet and the check contract (from Variant A, with C's handle)
- **Source**: Variant A "Result block and check contract" (YAML, STOP `null`, `not_reached`); Variant C (handle; "complete means both items settled, not that cleanup is safe"); Variant B (refs/settle.md rows under the first cell `terminal`).
- **Target**: Base "Result block and check contract" (replace the key list and the STOP rule; keep C's check paragraph).
- **Rationale**: S-010 to A (3/3); C-017 to A (3/3; C conceded); C-014 to C; base strength 12; A-011 agreed.
- **Integration point**: The refs/result.md field table (:9-22) gains, after `closeout.task` (:20), `closeout.terminal` with the keys `status`, `detail`, `dispatch_id`, `handle`, `state`. templates/result.md, after the `task:` group (:22-26):

```yaml
  terminal:
    status: <released | already_gone | kept | failed | not_applicable | null>
    detail: <how or why token or null>
    dispatch_id: <dispatch id or null>
    handle: <terminal handle or null>
    state: <terminalState read or null>
```

  A skill STOP prints all five keys `null`. A `SETTLE_FAIL` of step (e) prints `status: kept`, `detail: not_reached`, and refs/settle.md lists `not_reached` as a terminal token set only by the skill. The terminal is not an item: like `closeout.audit` (refs/result.md:26) it adds no `escalations` entry and never turns `complete` into `partial`, also when it is `failed`. `check` still reads only `ISSUE` and `TASK` (settle.sh:138) and ignores a `TERMINAL` line; refs/result.md "The check" (:36-38) says so and adds C's sentence that complete means both items settled, not that cleanup is safe. refs/settle.md section 2 (:20-25) gains a `TERMINAL` row and a paragraph with the status words and tokens; its token table rows use the first cell `terminal`, not `issue|task|both|any`, so the `check` pattern (settle.sh:136) and the 16-token pin (test :3237) are untouched. refs/settle.md section 8 (:108) gains the UNVERIFIED row fields.
- **Risk**: Low.

### Change 13: `cmd_task` unchanged (from Variant A)
- **Source**: Variant A FR-5 (without the optional shared helper).
- **Target**: Base FR-7 "reuse the task lookup and validation before release" (restricted to the flip case).
- **Rationale**: C-020 to A (3/3, 75.7%); `task_out` exits the process (settle.sh:1136-1146), so a shared extraction is not pure (A Round 2 new evidence 7; B conceded, Round 2 response 9).
- **Integration point**: State that `cmd_task` output and tokens do not change; the merged check and the Orca-run check are copied into `cmd_terminal` with a comment that they mirror `cmd_task`.
- **Risk**: Low.

### Change 14: Answers to the open questions, rewritten to the merged FRs (A's "Reason:" form)
- **Source**: Variant A answers 1-6 (form); Variant C answers (content).
- **Target**: Base "Answers to the seed brief's open questions" (replace text, keep numbering).
- **Rationale**: Each answer must cite the merged FR and gate ids (Structure 4).
- **Integration point**: 1 handle: the passed Dispatch id, matched on the full paged list; duplicates keep. 2 evidence: stdin receipts validated in the script, fresh `mergedAt` and issue reads, the attestation for run-note facts; the terminal is not an item. 3 Task flip: UNVERIFIED, V-1 decides (D5, FR-7); cite the help sentence "a completed Task can still own a live terminal". 4 placement: a new `settle.sh terminal` subcommand. 5 reporting: the five statuses and the FR-2 table. 6 caller: the coordinator or a person, never the worker (`commands/closeout.md`:19, WC:456); no self-release guard (INV-022 is a recorded risk).
- **Risk**: Low.

### Change 15: Risks with likelihood and impact (union of A, B and C)
- **Source**: Variant A, B and C risk sections.
- **Target**: Base "Risks and edge cases" (restructure into bullets).
- **Rationale**: Risk 1 NOT MET in all three variants.
- **Integration point**: One bullet per risk, each with likelihood (low, medium, high or unknown), impact and mitigation: the lock outlives the release (medium; REQ-1209005 not met; V-2, follow-up, never whitelist); wrong identity (low; irreversible; full predicate and re-read); stale receipts (low; irreversible; gate 8 re-reads); hand-back race (medium; a live agent cut off; attestation default-off); release flips the Task (unknown; V-1 and the order rule); settled produced by closeout's own Task write (unknown; gate 6, V-1); unknown field names (medium; fail closed; V-1 capture); a Run past 100 rows (low; paging, and the `cmd_task` limit in OI-10); reruns and double calls with the coordinator during rollout (medium, harmless; idempotent `already_released`, the coordinator reads first); several Dispatches per issue (medium; closeout releases only the given one; OI-2); a closeout typed into the worker's own terminal (low; INV-022); released rows age out of the list (low; INV-028); a child process left after the release trips archive rule 6 (low; INV-002); documentation drift and neighbouring pull requests #869 and #881 (medium; rebase before the final push).
- **Risk**: Low.

### Change 16: New sections "Invariant resolutions" and "Open items", and the merged "Out of scope"
- **Source**: `base-selection.md` "Invariant findings carried into the merge"; this plan's resolutions below; A, B and C "Out of scope".
- **Target**: Base, new H2 sections 8 and 9; base "Out of scope" (replace).
- **Rationale**: Debate status `BLOCKED_BY_INVARIANTS` (5 HIGH); the design stage needs each finding resolved, live-checked or put to the owner.
- **Integration point**: Copy the "Invariant resolutions" table and the "Open items" list below into the merged spec in this wording. Out of scope (union, contradictions removed): changes to `scripts/worktree_cleanup.py`, including any lock whitelist (#881); deleting the lock; terminal close, stop, abandon, send, worker launch, the pipeline's `release-worker`; title-based or handle-based lookup; retry loops; any Orca flag beyond those listed; releasing more than the given Dispatch from closeout; `/sc:worktrees` steps; changing `check`, the item set or the meaning of `closeout.status`; Terminal accounting (WC:462); #869's paragraphs; `cmd_task` output; automating the live checks; staging generated `.claude/` copies. C's "No new public closeout flags" is removed (Change 9).
- **Risk**: Low.

## Invariant resolutions

Each HIGH and MEDIUM finding of `invariant-probe.md` gets a spec-level resolution, a live check before design, or an owner question. "UNVERIFIED" marks every fact about Orca that no help text or code line shows.

| ID | Sev. | Resolution | Kind |
|---|---|---|---|
| INV-001 | HIGH | V-2 on a real done closeout: show the archive refusal on `.claude/scheduled_tasks.lock` before the release; after `TERMINAL released`, record whether the agent process and the lock file are gone and whether `/sc:worktrees archive` and `retire --apply` pass. If the lock survives, the pull request reports REQ-1209005 as not met and files a follow-up; the spec forbids whitelisting (#881) and deleting the lock. Whether Orca's release ends the session cleanly is UNVERIFIED (the help says only that it "closes ... the agent terminal"). | Live check V-2; owner question OI-7 if it fails |
| INV-003 | HIGH | FR-5 done proof (Change 7): `closed_now`; or `already_closed` with `note=posted` or `already_there`; or `already_closed` plus `AUDIT clear how=done` with the same `n=`; never `reason=NOT_PLANNED`; bare closure keeps. Tests in Change 11. WC:461's pinned sentence (test :5480) counts any `already_closed`; the stricter closeout rule goes to the owner. | Spec; owner question OI-3 |
| INV-010 | HIGH | Gate 6: the `TASK` line's `dispatch=` value is the row's `dispatchStatus`, read at settle.sh:1210 before closeout's own Task write at :1244 (verified in code). Release requires that value to be a settled status; otherwise `kept why=worker_not_settled`, which the coordinator maps to `terminal-pending` `waiting` and handles with its idle-prompt probe before any release of its own (WC:457 and :459 use that probe). The settled value set is UNVERIFIED: V-1 captures `dispatchStatus` before and after closeout's `task-update` and records whether the worker session was idle. If V-1 shows the Dispatch settles only through closeout's write, every first run keeps and REQ-1209001 is not reached; then the owner decides whether settled-before-closeout is required or an idle-prompt probe may replace it. | Spec plus live check V-1; owner question OI-8 |
| INV-012 | HIGH | The spec writes D2 literally (binding decision). A person-run closeout (WC:457) has no `--dispatch` and prints `not_applicable why=no_dispatch`; a test pins that. Who then releases that terminal is not covered by D2's wording ("only a terminal closeout kept, before a hand-back round"). The owner is asked whether the coordinator's Terminal settlement duty also covers done, merged issues whose terminal is still open after closeout (person-run, other recorded Dispatches, done-proof gaps, `handback_unknown`). WC:457's notice text changes only after that answer. | Owner question OI-2 |
| INV-032 | HIGH | The merged spec lists the gate walk of the coordinator path (Change 3, gates 1-13) and ties each unproven gate to a check: the task lookup reads page 1 only (INV-006, OI-10); the attestation transport (INV-013, Changes 9 and 10); the Run scope (INV-008, `scope.source`); what settles a Dispatch (INV-010, INV-011, V-1); the readback and the lock (INV-001, INV-009, V-2). Acceptance: one end-to-end done closeout on a test Run that prints `TERMINAL released` and then passes archive and retire. Until that run exists, the pull request does not claim REQ-1209001 or REQ-1209005 as met. | Spec plus live checks |
| INV-002 | MED | V-2 records archive rule 6 (worktree_cleanup.py:2161-2172) separately from the lock result; a leftover process is reported as its own refusal with a follow-up and never counted against the lock criterion. | Live check V-2 |
| INV-004 | MED | A rerun that cannot rebuild the done proof keeps with `done_unproven`; a test pins it. Recovery is the coordinator's duty only if OI-2 says so. Using the run's own done marker (`DONE_MARK`, settle.sh:843, scanned at :862 only for open issues) as proof is a possible follow-up, not in this change (OI-12). | Spec; owner question OI-2 |
| INV-005 | MED | Terminal settlement: before writing a retained mark from a closeout `kept` that was decided before any row read (gates 1-9), the coordinator reads the row; a `released` row is recorded `terminal-released` with the note observed released (the contract already says the coordinator "reads first"). The script is not changed for this. | Spec (contract) |
| INV-006 | MED | `TASK none_found` keeps (`task_open`), as in the base (C-005 won 3/3). This plan does not adopt base-selection's suggested exception ("proceed when the paged lookup finds exactly one row"), because closeout would then release a terminal whose Task it did not complete. Consequence: on a Run over 100 rows the unpaged `cmd_task` (settle.sh:1206-1208) makes the terminal keep; the paging of FR-4 still guards uniqueness. `cmd_task` stays unchanged (C-020); paging it is a follow-up (OI-10). | Spec; follow-up |
| INV-007 | MED | FR-4: cap of 10 pages, cursor chain to the end, a repeated cursor is a cycle, `scope.source` `bound` on every page; any breach keeps with `lookup_failed`. V-1 captures real `worker-list` JSON; if a total or change field exists, the spec requires the rows collected to equal it; if none exists, the pull request records the limit and the owner decides whether WC:461's complete-read sentence changes. | Spec plus live check V-1; owner question OI-9 |
| INV-008 | MED | Use `scope.source == bound` on every page (documented in `worker-list --help`). Compare the row's `runId` with the bound Run only if V-1 shows a Run-id field in `run-current` and `runId` on rows; a missing field then keeps (`identity_uncertain`). If V-1 shows no Run-id field, the `other_run` gate is dropped and the pull request says so. | Spec plus live check V-1 |
| INV-011 | MED | V-1 records whether a release flips the Task and what settles a Dispatch. If both "flip" and "settled only by closeout's write" hold, no order ships and the owner decides. The spec states: no order may lose the completed Task and skip the release silently. | Live check V-1; owner question OI-8 |
| INV-013 | MED | WC:451 and WC:458 say the coordinator passes `--handback-clear` with `--dispatch` after reading its run note; pins for that wording; a command-to-skill-to-script transport test and an absent-flag test. | Spec |
| INV-015 | MED | FR-5: the last `ISSUE` line is final; one earlier line is allowed only if it is `escalated ... why=no_verdict` with the same `n=`; anything else is `receipt_invalid`. Tests for both orders. | Spec |
| INV-016 | MED | Gate 3 checks `AUDIT n=` against the final `ISSUE n=`; gate 8 re-reads the issue's `state` and `stateReason` with the read settle.sh already makes (:405), and the pull request's `mergedAt`. Tests: an audit for another issue; a stale closed receipt for an open issue. | Spec |
| INV-018 | MED | The script reports reasons only. Terminal settlement maps them, in sentences that respect the closed vocabulary (test :5995-6034): `released` and `already_gone` give `terminal-released`; any `failed` gives `terminal-retained` with `release-failed`; `not_done` and `handback_pending` give `terminal-retained` with `handback-open`; `other_run` and `shared_handle` give `terminal-pending` `waiting-on-person` with that reason, back to `waiting` when it clears; `lookup_failed`, `no_orca`, `no_orca_run` and `worker_not_settled` give `terminal-pending` `waiting`, read again at later wakes; `identity_uncertain` gives `terminal-retained` with `identity-uncertain`; `handback_unknown` is decided by the coordinator from its own run note (open round or stop line: `handback-open`; the person's order: `person-kept` or `person-declined`; an open S14 ask: `terminal-pending` `waiting`; none of these: `not-releasable` until OI-2 is answered); every other `kept` gives `terminal-retained` with `not-releasable`; `not_applicable` writes no mark and is reported once. A test pins the mapping. | Spec (contract) |
| INV-019 | MED | Owner question OI-1, raised in the pull request and not resolved. Acceptance requirement on that branch: no send targets a released terminal. `not_done` and `handback_pending` keep (gates 4-5). | Owner question |
| INV-020 | MED | Closeout releases only the Dispatch it was given; an old failed Dispatch passed in keeps with `task_open` (TASK `already_failed`); a test pins it. The issue's other recorded Dispatches fall under OI-2. | Spec; owner question OI-2 |
| INV-021 | MED | FR-8: the direct-script route (refs/result.md:59-67) gains the `terminal` line and the attestation; a test shows both routes give the same eligibility, at most one release and the same final field. | Spec |
| INV-023 | MED | O9 keeps the pin "any other closeout result leaves the terminal as it is" inside "for `/sc:closeout`, any other closeout result leaves the terminal as it is, and the coordinator itself releases only a terminal that closeout kept ...", which is true for both actors (Change 10). No tuple limit is removed. | Spec |
| INV-009 | MED (addressed) | Kept: capture field names before shape-dependent code (Change 4). | Spec |
| INV-027 | MED (addressed) | Kept: `failed` with exit 1 plus the non-atomicity rule (Changes 5 and 8). | Spec |
| INV-014 | LOW | The command file reaches exactly 100 lines (Change 9). | Spec |
| INV-017 | LOW | `dispatch_id=` on the TERMINAL line and `closeout.terminal.dispatch_id` (Change 5). | Spec |
| INV-022 | LOW | No self-release guard; recorded risk (Change 15). | Risk |
| INV-024 | LOW | The corrected grammar refuses a leading `-` (Change 6). | Spec |
| INV-025 | LOW | `reason=NOT_PLANNED` never counts as done (Change 7, gate 8). | Spec |
| INV-026, 029, 030 | LOW (addressed) | Kept as merged (STOP `null`; `--match differs` first; split ban list). | Spec |
| INV-028 | LOW | Zero rows keep with `identity_uncertain`; a late rerun after rows age out is a recorded risk; whether released rows stay in the list is UNVERIFIED (V-1 may observe it). | Risk |
| INV-031 | LOW | The settle.sh:1133 comment is updated (Change 2). | Spec |

## Open items the design stage must settle

- **OI-1 (owner question, not resolved here): D2 against the Not-done result duty.** D2 says the coordinator releases a kept terminal before a hand-back round. WC:459 sends the hand-back instruction, through send and the idle-prompt probe, to the idle agent in that same worktree, and "creates no Task and starts no worker". Releasing the terminal first removes the agent the instruction goes to. The pull request names this tension for the owner and does not resolve it; the spec only requires that no send targets a released terminal (C-026 and A-006 to A, 3/3; INV-019).
- **OI-2 (owner question): coordinator scope beyond D2's wording.** Does the coordinator's Terminal settlement duty also release terminals closeout could not reach: person-run closeouts without `--dispatch` (WC:457), the issue's other recorded Dispatches (retries, WC:461), done-proof gaps on reruns, `handback_unknown` when no round, order or ask is open, and `not_applicable`? B's coverage (C-025, 3/3) is the recommended answer; D2's literal wording excludes it (INV-004, INV-012, INV-020).
- **OI-3 (owner question): the done rule.** Closeout requires a done proof (Change 7); WC:461's pinned sentence ("the closeout issue item is `closed_now` or `already_closed`", test :5480) does not. Which rule stands for the coordinator's own release?
- **OI-4 (design): Terminal settlement sentences that no longer fit D2.** The pinned three-conditions sentence (test :5480; weakening mutations :5691-5693) and the pinned keep rule (:5694-5699, "an escalated item or any other result that is not done, the coordinator keeps the terminal") describe a coordinator release on the done path; under D2 the coordinator's release happens on a not-done result before a hand-back round. The design picks wording that keeps each pin true (for example, making the three conditions the condition of closeout's release, which the coordinator records) or lists each pin and mutation edit by name. This depends on OI-1 and OI-2.
- **OI-5 (live check V-1, before shape-dependent code):** capture real `worker-list` and `run-current` JSON (row fields `dispatchId`, `terminalState`, `projection.nextAction.kind`, `runId`, the `dispatchStatus` values, the terminal handle field, `page.nextCursor`, `scope.source`, any total or change field; the Run-id field of `run-current`); one throwaway `worker-release` on a settled test Dispatch, with Task status and Dispatch status before and after; whether closeout's `task-update` is what settles a Dispatch; whether the released row stays in the list.
- **OI-6 (live check V-2, acceptance):** one end-to-end done closeout on a test Run: the archive refusal on the lock before; `TERMINAL released`; the agent process and the lock after; archive and retire results, rule 5 and rule 6 reported separately.
- **OI-7 (owner question, only if V-2 shows the lock survives):** may the session be ended some other way? No variant and no help text gives one.
- **OI-8 (owner question, only if V-1 shows a flip, or that only closeout's write settles a Dispatch):** which order ships, or whether an idle-prompt probe may replace the settled-before-closeout gate.
- **OI-9 (owner question, only if V-1 shows no page total):** does WC:461's complete-read sentence change?
- **OI-10 (follow-up issue, out of scope):** `cmd_task`'s unpaged first-row lookup (settle.sh:1206-1208) makes the terminal keep on Runs over 100 rows.
- **OI-11 (design):** the final name of the attestation flag (`--handback-clear` proposed); whether a person outside a coordinator round may pass it (C Round 2: a person without run-note evidence keeps; A Round 2: a person may pass it); the final Will Not sentence (A's form proposed in Change 10; it must keep the stop, abandon and message bans).
- **OI-12 (optional follow-up):** accept the run's own done marker as done proof on reruns (INV-004).

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for the merged choice |
|------------|-------------------|---------------------------------|
| C-001 | C's receipt-valued flags (`--issue-result LINE` and others) | Replaced by A's stdin (C-001 to A, 3/3; C conceded, Round 2 response 3) |
| C-001, C-002 | B's skill-made booleans `--issue-done`, `--handback-open` | The decision for an irreversible action stays in tested script code (C-002 to A; B conceded, Round 2 response 10) |
| C-003, X-001 | A's opt-out `--keep-terminal` | Fails open when forgotten; reversed to a default-off attestation (A Round 2 response 4; C-003 to C, 3/3) |
| U-003 | A's `still_active` as the backstop for a forgotten flag | Depends on an UNVERIFIED Orca state; the attestation default makes it unnecessary; an `active` row still keeps as `not_releasable` |
| U-017 | C's `--retain-code` and the `person_kept`, `person_declined`, `terminal_ask_open` tokens | No supplier (B Round 2 assessment of C); covered by the attestation (C Round 2 response 2) |
| C-015, C-016, U-022 | C's `code=` field computed in the script | Couples layers and collapses the waiting states (C Round 2 response 4 and new evidence 2; INV-018); the mapping moves to the coordinator |
| U-015 | B's `sentence` key | Won no vote (C-016 no preference); the fixed sentences live in refs/settle.md |
| X-003, C-010 | A's `not_applicable why=not_found` for zero rows | Zero rows keep with `identity_uncertain`; WC:461 says zero rows release nothing and the owner is told (A conceded, Round 2 response 7) |
| X-004, C-013 | A's exit 0 and `kept` for `release_unknown` | An unconfirmed release must not read as kept (X-004 to B, 3/3) |
| X-005 | C's STOP shown as `kept`, detail `stopped` | Invents an observation (C-017 to A; C conceded, Round 2 response 6) |
| X-006, C-008 | A's `reclaimable`-only predicate; B's two-field predicate | C's full predicate matches WC:461 (3/3, 89.7%) |
| X-007 | B's single unpaged `worker-list` | 100-row pages (`worker-list --help`); B conceded |
| X-008 | A's "gate 5 is skipped" in the flipped order | Drops a guard; C's preflight keeps it (3/3; A conceded) |
| X-009 | B's `not_done` to `not-releasable`; A's `unclear` to `handback-open` | C's split matches WC:461 (3/3, 83.3%) |
| X-010 | B's capitalised "It never uses the terminal close command" | Breaks the case-sensitive pin (test :4619-4620) |
| X-011 | A's O9 rewrite that drops two pinned limits | The test would fail; B's keep-the-pins method won (3/3) |
| X-012 | A's claim that `settlement_scope` pins "the coordinator releases the terminal of every worker Dispatch" | No such pin; the real pin is :5479 (3/3 to B) |
| X-013, C-023 | B's edits to WC:456 and WC:471; C's "Reconcile Post-merge finish and Never wording" | Breaks `_NEVER_SETTLEMENT` and risks `_L446_EXCEPTION`; both lines already fit (3/3 to A) |
| X-014 | A's "99 today" | The file has 98 lines |
| X-017, C-030 | C's parser of the release answer | Fields undocumented; the readback decides (C conceded) |
| C-020, U-009 | B's extraction of the shared gates from `cmd_task` | `task_out` exits, so it is not pure (3/3 to A; B conceded) |
| U-008 | A's optional `worker_rows_for_dispatch` seam | Not needed for this change; `cmd_task` stays unchanged |
| C-022 | C's wholesale O9 replacement | B's method keeps the pins (3/3) |
| C-024, U-021 | C's "Remove automatic done-path coordinator retries" | WC:461 already says "never retried in a loop"; nothing to remove |
| C-026 | C's "Align Not-done result so it never sends into the released old terminal" as an edit | No approved mechanism; kept only as an acceptance requirement and owner question OI-1 (3/3 to A; C conceded, Round 2 response 13) |
| C-031, INV-024 | B's regex as written | Accepts `--run`; the corrected grammar is used |
| INV-006 (base-selection suggestion) | Let `TASK none_found` pass when the paged lookup finds one row | Would release a terminal whose Task closeout did not complete; the base rule is kept (C-005, 3/3) |
| S-004 | C's absolute paths in the spec | Unresolved vote; the merged spec uses repository-relative paths with a base-commit line, as A and B do |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Decisions misnumbered; cross-references break | Revert to C's prose decisions |
| 2 | Medium | Header contract or interface disagrees with the skill | Revert to A's FR-1 text without the attestation |
| 3 | High | A wrong gate order releases an ineligible terminal, or never releases | Revert to C's FR-2 to FR-6 (safe, unordered) |
| 4 | Medium | Extra or missing Orca reads; wrong flags | Revert to A's FR-4 plus C's re-read sentence |
| 5 | Medium | Token set disagrees with the gate table | Reconcile against Change 3, one token per gate |
| 6 | Low | Valid ids refused | Loosen the grammar after V-1 shows real ids |
| 7 | Medium | Done rule too strict for the owner (OI-3) | Switch to WC:461's literal rule on the owner's answer |
| 8 | Medium | Direct route and skill differ | Revert FR-8; keep the skill step |
| 9 | Medium | Command file over 100 lines; a forgotten flag keeps every terminal | Move text to SKILL.md; the default is the safe side |
| 10 | High | Pinned phrases break; the vocabulary test fails; the D2 tension mis-stated | Revert each sentence to its pinned form; list every pin edit |
| 11 | Medium | The fake cannot express snapshots; tests pin unverified shapes | Defer shape-dependent tests until after V-1 |
| 12 | Low | Template and reference disagree | Revert to A's four-key snippet plus the handle |
| 13 | Low | None (no change) | n/a |
| 14 | Low | Answers drift from the FRs | Re-derive from the FRs |
| 15 | Low | A missing likelihood | Additive; edit in place |
| 16 | Low | Owner questions lost | Additive; re-copy from this plan |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-11T16:00:00Z
