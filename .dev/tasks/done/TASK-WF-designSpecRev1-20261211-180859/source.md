# Design: closeout releases the finished worker's terminal (issue 1209)

- Type: component. Format: spec. Source: `.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/merged-requirements.md` (the "requirements").
- Base: branch `ironbelly/issue-1209` at `b0de334c1` (includes #1088 as PR 1294 and #1053 as PR 1292). Every `file:line` below was read in this checkout on 2026-12-11.
- Grounding: index_state: fresh, `codegraph_status` read at the start of the run (0 added, 0 modified, 0 removed, 5490 files); worktree_root `/home/coder/workspaces/worktrees/IronClaude/issue-1209`; checked_at 2026-12-11T16:09:41Z (taken after the status call); tools used: `codegraph_status`, `codegraph_search`, `codegraph_callers`. The closeout code is shell and the index has no shell language, so every `settle.sh` fact comes from Read and Grep, the floor for this run.
- Status of this document: a design, not code. Nothing in the checkout was changed except this file. Words in the form `file:line` are current lines and must be re-read when building, because #869 and #881 edit neighbouring text.

## 1. What this design delivers

After a done closeout of a merged pull request, `/sc:closeout` itself ends the finished worker's terminal with Orca's `worker-release`, reports what it did in a new `terminal` field of its result, and keeps the terminal, saying why, in every other case. The coordinator's standing order O9 and its Terminal settlement paragraph change in the same pull request: closeout releases on the done path, and the coordinator releases only a terminal that closeout kept, before a hand-back round or on the person's own order (decision D2 of the owner's block).

| Area | File | Change |
|---|---|---|
| New step | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` | new `cmd_terminal`, helpers, header, usage line, dispatcher |
| Skill | `src/superclaude/skills/sc-closeout-protocol/SKILL.md` | wave 2 step (e); Will Not line 118; Orca scope line 124; Will Do line; files row line 41 |
| Command | `src/superclaude/commands/closeout.md` | option `--handback-clear`; `--dispatch` row; Usage and argument-hint; Will Not line 75; Orca scope line 81; Will line |
| References | `refs/result.md`, `refs/settle.md`, `templates/result.md` (same folder as the skill) | `closeout.terminal` field, the `TERMINAL` line, token rows, direct-script route |
| Contract | `src/superclaude/core/WORKER-CONTRACT.md` | O9 (326); Closeout (451); Merge check (458); Terminal settlement (461) |
| Docs | `docs/designs/sc-closeout.md` (lines 70, 366, 492, 577), `src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md` | change only sentences that contradict the new rule |
| Tests | `tests/skills/test_closeout_protocol.py`, `tests/commands/test_closeout_command.py`, `tests/skills/test_worker_contract.py` | new and changed tests (section 9) |
| Mirror | `plugins/superclaude/commands/closeout.md`, `plugins/superclaude/skills/sc-closeout-protocol/SKILL.md` | regenerated, never hand-edited (they hold the old lines at 75, 81, 118 and 124) |

Not touched: `scripts/worktree_cleanup.py` (the lock file is never whitelisted, #881), `cmd_task` output, `check` (still two items), the coordinator's Terminal accounting duty (WC:462).

## 2. Facts verified while designing (new since the requirements)

The requirements marked every Orca row field UNVERIFIED. This design read the real output of `orca orchestration worker-list --json` and `run-current --json` from this worker session. It captured field names and value sets only; no row content is quoted and no release was run.

| # | Fact | Evidence | Effect |
|---|---|---|---|
| F1 | `worker-list` answers `{id, ok, result:{workers[], counts{reclaimable,retained,released}, page{limit,total,hasMore,nextCursor}, warnings[], scope{source}}, _meta}`. | read-only call, 100 rows of 778 on page 1 | the rows are `.result.workers[]`, not the whole document |
| F2 | Row fields: `dispatchId`, `taskId`, `runId`, `workerState`, `dispatchStatus`, `agentTerminalHandle`, `terminalState`, `resource{ownershipState, releaseState, retainedReason, terminalHandle, releaseRequestedAt, releaseCompletedAt, releaseError, archive{source,status}, ...}`, `projection{outcome, nextAction{kind,argv}, ...}`. | same call | resolves INV-009 and the handle name (OI-5) |
| F3 | Values seen: `terminalState` reclaimable, released, retained; `dispatchStatus` completed, failed; `workerState` succeeded, failed, abandoned; `nextAction.kind` none, release; `releaseState` not_requested, released, retained; `ownershipState` external, owned, released, user_owned; `retainedReason` null, external_terminal, identity_unproven, user_requested, user_takeover. An in-flight Dispatch showed `dispatchStatus` `dispatched` on 2026-11-19 (`docs/designs/sc-closeout.md:366`). | same call and that line | settled value for gate 6 is `completed` only |
| F4 | For a `reclaimable` row, `projection.nextAction.argv` is `["orchestration","worker-release","--dispatch","<dispatchId>"]`. | same call | the release verb and its one flag are confirmed by Orca itself |
| F5 | `page.total` is present and equal (778) on page 1 and page 2; `--cursor <page.nextCursor>` returned the next 100 rows. | two calls | the contract's "rows collected equal the page total" rule can be built (resolves INV-007, OI-9) |
| F6 | `agentTerminalHandle` equals `resource.terminalHandle` on all 100 rows. Two handles are shared by 2 and 3 rows; every row of those groups is `retained` with `nextAction.kind` none. | same call | the shared-handle guard is real; it is defense in depth beside the release predicate |
| F7 | A `released` row stays in the list, keeps its handle and carries `releaseCompletedAt`; `counts.released` is 519. | same call | readback by Dispatch id works, and a late rerun finds `released` (resolves INV-028) |
| F8 | `scope.source` is `flag`, `bound` or `all` (`worker-list --help`); without `--run` it is `bound` for a bound caller and `all` with no binding. This session printed `all`. | help and call | requiring `bound` on every page scopes the read to the coordinator's Run |
| F9 | `run-current --json` in this worker session answers `{result:{run:null}}`. The Run-id field of a bound answer could not be observed. | call | the `no_orca_run` path is real; the `runId` comparison and the `other_run` token are dropped (DD-3) |
| F10 | `worker-release --help`: `--dispatch <id> [--retry-request <id>] [--json]`; only `release_unknown` exits 1; `retained`, `release_pending` and `already_released` exit 0. | help | exit codes of FR-4 stand |

Still not observed (they need a bound Run and a settled test Dispatch, which a worker session cannot create): what `worker-release` does to the Task and the Dispatch status (the flip question, D5), whether it removes `.claude/scheduled_tasks.lock`, whether the worker session is idle at that moment, and the Run-id field of a bound `run-current`. They stay live checks V-1 and V-2 (section 10).

## 3. Decisions made by this design

The owner's decisions D1 to D9 of the requirements are taken as given. This section settles what the requirements left to design.

| ID | Decision | Reason |
|---|---|---|
| DD-1 | One new subcommand `settle.sh terminal`, called as wave 2 step (e). `cmd_task` stays as it is. | An explicit Dispatch completes its Task whatever the verdict (`settle.sh:1183-1189`); a release must not inherit that permission. |
| DD-2 | Interface: `settle.sh terminal <PR> [--dispatch ID] [--handback-clear] [--match M]`, with the `ISSUE`, `TASK` and `AUDIT` lines on standard input. | Receipts on stdin cannot be forged by a flag value, and the decision for an irreversible action stays in tested code. |
| DD-3 | The `other_run` token and the `runId` comparison are dropped. Every page must report `scope.source` `bound`. | F8 and F9: a bound list holds only the coordinator's Run, and the Run-id field is not observable. Fewer tokens, one less unverifiable field. |
| DD-4 | Completeness: all pages together must hold exactly `page.total` rows, every page must report the same `total`, a cursor seen twice is a cycle, at most 10 pages. Any breach is `lookup_failed`. | F5 gives the total the contract asks for (WC:461). |
| DD-5 | Gate 6 reads the `dispatch=` value on the `TASK` line, which is `DISPATCH_STATE` taken at `settle.sh:1210` before closeout's own write at `:1244`. Only `completed` passes; any other value gives `dispatch_not_completed` (renamed from the requirements' `worker_not_settled`, because a `failed` Dispatch is settled but not completed). | F3. A worker that has not reported done must not lose its terminal. |
| DD-6 | Release predicate: exactly one row with the given `dispatchId`; `terminalState` is `reclaimable`; `projection.nextAction.kind` is `release`; and no other row has the same non-empty `agentTerminalHandle` with a `terminalState` other than `released`. A `released` row is `already_gone` and makes no call. | F2, F4, F6, F7. |
| DD-7 | The line carries the handle from `agentTerminalHandle`. A row with an empty handle is `identity_uncertain`. | F2, F6. |
| DD-8 | The readback decides: after one `worker-release`, re-read all pages; the row must show `terminalState` `released`. The answer of `worker-release` itself is not parsed. | `worker-release --help` documents no JSON field of its answer; exit 0 alone is never success. |
| DD-9 | The attestation flag is `--handback-clear` (no value, default off). Any caller may pass it, and passing it is that caller's statement that it read the coordinator's run note and found no open hand-back round, no `HANDBACK STOPPED` line waiting for the person, no person's order to keep this terminal or issue, and no open S14 terminal ask. | Settles OI-11. `issue.handback: none` alone is never clearance (`refs/result.md:46`), so absent means keep. |
| DD-10 | Order: issue, task, audit, terminal, check, result. The split order (Task preflight, release, final Task write) is built only if V-1 shows that a release flips the Task. | D5. This worker cannot run V-1, so the pull request ships the default order and says the flip question is open. |
| DD-11 | The contract edits keep every pinned clause word for word and only add sentences (section 8). | This settles OI-4 for everything except the D2 tension, which stays OI-1 for the owner. |
| DD-12 | The pull request body says `Refs #1209`, not `Fixes #1209`, until V-2 is recorded. | REQ-1209001 and REQ-1209005 are live acceptance checks (FR-10). |
| DD-13 | `check` is untouched. A `TERMINAL` line is not an item and never turns `complete` into `partial`. | D6 and D9; the 16-token pin at `tests/skills/test_closeout_protocol.py:3234-3237` stays valid. |

### 3.1 How each open item of the requirements stands after design

| Item | Stand | Where |
|---|---|---|
| OI-1 D2 against the Not-done result duty (WC:459) | owner question, not resolved; the pull request names it | section 11 |
| OI-2 coordinator scope beyond D2 | owner question; recommended answer is to cover what closeout could not reach | section 11 |
| OI-3 the done rule (closeout is stricter than WC:461's sentence) | owner question | section 11 |
| OI-4 pinned wording | settled by DD-11 for pins; the D2 tension stays under OI-1 | section 8 |
| OI-5 live check V-1 | read-only part done here (F1 to F10); throwaway release still open | section 10 |
| OI-6 live check V-2 | open | section 10 |
| OI-7 lock survives | owner question only if V-2 shows it | section 11 |
| OI-8 flip or settle-by-closeout | owner question only if V-1 shows it | section 11 |
| OI-9 page total | settled: the total exists and is required (DD-4) | section 4 |
| OI-10 `cmd_task` unpaged lookup | follow-up issue, out of scope | section 11 |
| OI-11 names and wording | settled: DD-9, DD-12, section 6 | sections 5, 6 |
| OI-12 done marker as proof on reruns | optional follow-up | section 11 |

## 4. The `terminal` step: behaviour

### 4.1 Interface

```text
settle.sh terminal <PR> [--dispatch ID] [--handback-clear] [--match M]
```

- Standard input: the `ISSUE` lines the skill got (in order), the `TASK` line, and the `AUDIT` line when step (d) ran. Nothing is read from stdin before gate 3.
- `--dispatch` must match `^[A-Za-z0-9_][A-Za-z0-9_.-]*$`. An empty value, a leading `-` (so `--run` and `--json` can never become an Orca flag), or any other character is `SETTLE_FAIL usage`, exit 2. Unknown flag, repeated flag (`once`, `settle.sh:72`), flag without value (`need_value`, `settle.sh:79`) and a missing or non-numeric `<PR>` (`parse_pr`, `settle.sh:91`) are the same usage failure.
- Stdout: exactly one line. Stderr: details. Exit 0 for `released`, `already_gone`, `not_applicable` and `kept`; exit 1 for `failed`; exit 2 for usage.

```text
TERMINAL <status> dispatch_id=<ID|none> terminal=<HANDLE|none> how=<token> [state=<terminalState>]
TERMINAL <status> dispatch_id=<ID|none> terminal=<HANDLE|none> why=<token> [state=<terminalState>]
```

No value holds a space; the handle and the state are sanitized with the same filter as `DISPATCH_STATE` (`settle.sh:1210`: strip newlines, replace every character outside `A-Za-z0-9_.-` with `_`). The key is `dispatch_id=` because `dispatch=` on the `TASK` line already means the dispatch status (`refs/settle.md:23`).

### 4.2 Closed token sets

| Status | Exit | `how` or `why` tokens |
|---|---|---|
| `released` | 0 | how `released` |
| `already_gone` | 0 | how `already_released` |
| `not_applicable` | 0 | why `no_dispatch` |
| `kept` | 0 | why `merge_differs`, `receipt_invalid`, `not_done`, `unclear`, `done_unproven`, `handback_pending`, `audit_escalated`, `audit_missing`, `task_open`, `dispatch_not_completed`, `handback_unknown`, `not_merged`, `issue_changed`, `lookup_failed`, `no_orca`, `no_orca_run`, `identity_uncertain`, `shared_handle`, `not_releasable` (19 printed by the script), and `not_reached` (set only by the skill, never printed by the script) |
| `failed` | 1 | why `release_unknown`, `release_failed`, `readback_failed` |

Against the requirements: `other_run` is gone (DD-3) and `worker_not_settled` is renamed `dispatch_not_completed` (DD-5). One token per gate; the person's keep order and an open S14 ask have no token of their own because the attestation covers them (DD-9).

### 4.3 Ordered gates

First match wins. Nothing is read or written past the gate that matched.

| # | Gate | Reads | Result |
|---|---|---|---|
| 0 | usage problems of 4.1 | none | `SETTLE_FAIL usage`, exit 2 |
| 1 | `--match differs` | none | `kept why=merge_differs` |
| 2 | no `--dispatch` | none | `not_applicable why=no_dispatch` |
| 3 | receipts malformed: a line that is not `ISSUE`, `TASK` or `AUDIT`; no `ISSUE` line; more than two `ISSUE` lines or more than one `TASK` or `AUDIT` line; an earlier `ISSUE` line that is not `escalated ... why=no_verdict` with the same `n=` as the final one; an `AUDIT` whose `n=` differs from the final `ISSUE` `n=` | stdin | `kept why=receipt_invalid` |
| 4 | final `ISSUE` line: `settled how=left_open` is `not_done`; any `escalated` line is `unclear`; no done proof (4.4) is `done_unproven` | stdin | `kept why=not_done`, `unclear` or `done_unproven` |
| 5 | audit: `AUDIT flagged` is `handback_pending`; `AUDIT escalated` is `audit_escalated`; a final `ISSUE` with `links=closing` and no `AUDIT` line is `audit_missing` | stdin | `kept why=handback_pending`, `audit_escalated` or `audit_missing` |
| 6 | task: no `TASK` line, `escalated`, `none_found`, or `already_final how=already_failed` is `task_open`; a `dispatch=` value on the `TASK` line other than `completed` (or none) is `dispatch_not_completed` | stdin | `kept why=task_open` or `dispatch_not_completed` |
| 7 | no `--handback-clear` | none | `kept why=handback_unknown` |
| 8 | fresh reads: `gh pr view <PR> --repo <R> --json mergedAt` as at `settle.sh:1192-1194` (empty is `not_merged`; failed or malformed is `lookup_failed`); `gh issue view <N> --repo <R> --json state,stateReason` as at `settle.sh:405` (not `CLOSED`, or `stateReason` `NOT_PLANNED`, is `issue_changed`; failed is `lookup_failed`) | gh | `kept why=not_merged`, `issue_changed` or `lookup_failed` |
| 9 | Orca and Run as at `settle.sh:1197-1201` | `run-current` | `kept why=no_orca` or `no_orca_run` |
| 10 | snapshot (4.5): any page failed, not `ok`, not `bound`, total changed, cursor cycle, over 10 pages, or rows collected not equal to the total is `lookup_failed`; zero rows or more than one row for the Dispatch, or an empty handle is `identity_uncertain` | `worker-list` | `kept why=lookup_failed` or `identity_uncertain` |
| 11 | the row: `terminalState` `released` is `already_gone how=already_released` with no release call; another row with the same handle and a `terminalState` other than `released` is `shared_handle`; `reclaimable` with `nextAction.kind` `release` goes on; anything else is `not_releasable` with `state=` | none | as stated |
| 12 | re-read all pages right before the release and run gates 10 and 11 again; a change is reported by the gate it trips | `worker-list` | as gates 10 and 11 |
| 13 | release once, then read back (4.5) | `worker-release`, `worker-list` | `released` or `failed` |

- Gates 0 to 7 make no `gh` and no `orca` call. Gates 3 to 7 never authorize a release; they only keep.
- The reported reason is the first gate that matches, so paired cases are deterministic: `--match differs` without a Dispatch is `merge_differs`; `left_open` with a failed Task is `not_done`.
- No title, issue number, worktree name or first-row fallback identifies the target. A remote row never authorizes the release of a local terminal (no `--include-remote`).

### 4.4 Done proof

The final `ISSUE` line proves done when it is one of:

- (a) `settled` with `how=closed_now`;
- (b) `already_final` with `how=already_closed` and `note=posted` or `note=already_there`;
- (c) `already_final` with `how=already_closed` and an `AUDIT clear` line with `how=done` and the same `n=`.

In every case the line must not carry `reason=NOT_PLANNED` (the line prints `reason=` at `settle.sh:858`), and gate 8 re-reads the issue. A bare closed issue is `done_unproven`, because an issue closed before closeout prints `ISSUE already_final how=already_closed note=none` at `settle.sh:858` before the marker scan at `:862`. Proof (c) is what lets the common `Fixes #N` merge qualify. This rule is stricter than the sentence pinned at `tests/skills/test_worker_contract.py:5480`, which counts any `already_closed`; that difference is owner question OI-3.

The skill pipes every `ISSUE` line it got. A normal run that went through the done-check prints two (`escalated why=no_verdict`, then the final one; `SKILL.md:63-64`), and the existing `check` reads the first match (`settle.sh:139`) and stays unchanged because it is not a release test.

### 4.5 Orca calls, in order

1. `orca orchestration run-current --json` (gate 9).
2. Snapshot: `orca orchestration worker-list --json`, then `orca orchestration worker-list --json --cursor <page.nextCursor>` while `page.hasMore` is true. Every page must have `ok` true, `scope.source` `bound`, the same `page.total` as page 1, and a cursor not seen before (matching `^[A-Za-z0-9_=-]+$` and not starting with `-`). At most 10 pages. After the last page the rows collected must equal `page.total`. Rows are `.result.workers[]`; the target is the one with `.dispatchId` equal to the argument.
3. The same snapshot again right before the release (gate 12).
4. `orca orchestration worker-release --dispatch <ID> --json`, once. Exit 1 is `failed why=release_unknown`; any other non-zero exit is `failed why=release_failed`; the answer is not parsed.
5. The same snapshot again. A row showing `terminalState` `released` is `released how=released state=released`; an unreadable or incomplete snapshot is `failed why=readback_failed`; any other state is `failed why=release_failed state=<state>`.

No retry and no `--retry-request`. The only flags passed are those above. Never `--run`, `--terminal-state`, `--include-remote`, `--limit`, `--retry-request`, `--pairing-code`, `--environment`, `--issue` or `--pr`. `settle.sh` may call exactly `run-current`, `worker-list`, `task-list`, `task-update` and `worker-release`; `worker-release` appears once in the file, inside `cmd_terminal`.

## 5. Code structure of `cmd_terminal`

Design sketch, not final code: names may change while building, behaviour may not. The style follows `cmd_task` (`settle.sh:1150-1250`): `set -u -o pipefail`, `jq -e` guards, one stdout line, details on stderr, `</dev/null` on every Orca and gh call that reads no stdin.

```bash
# terminal: release the finished worker's terminal after a done closeout, or keep it and say why.
T_ID=none T_HANDLE=none T_STATE=""
term_out() {   # term_out <status> <how=...|why=...>
    local line="TERMINAL $1 dispatch_id=$T_ID terminal=$T_HANDLE $2"
    [ -n "$T_STATE" ] && line="$line state=$T_STATE"
    printf '%s\n' "$line"
    [ "$1" = failed ] && exit 1
    exit 0
}
safe() { tr -d '\n' | tr -c 'A-Za-z0-9_.-' '_'; }          # same filter as settle.sh:1210
kv()   { tr ' ' '\n' <<<"$1" | sed -n "s/^$2=//p" | sed -n 1p; }

terminal_done_proof() {   # $1 final ISSUE line, $2 AUDIT line or empty: 0 when done is proven
    local st how note n
    [ "$(kv "$1" reason)" != NOT_PLANNED ] || return 1
    st=$(awk '{print $2}' <<<"$1") how=$(kv "$1" how) note=$(kv "$1" note) n=$(kv "$1" n)
    case "$st:$how" in
        settled:closed_now) return 0 ;;
        already_final:already_closed)
            case "$note" in posted | already_there) return 0 ;; esac
            [ -n "$2" ] && [ "$(awk '{print $2}' <<<"$2")" = clear ] &&
                [ "$(kv "$2" how)" = done ] && [ "$(kv "$2" n)" = "$n" ] && return 0
            ;;
    esac
    return 1
}

terminal_snapshot() {   # fills $WORK/rows.json with every row of the bound Run; 0 only when complete
    local rows="$WORK/rows.json" cursor="" seen=" " pages=0 total="" page
    printf '[]' >"$rows"
    while :; do
        pages=$((pages + 1)); [ "$pages" -le 10 ] || return 1
        if [ -z "$cursor" ]; then
            page=$(orca orchestration worker-list --json </dev/null 2>/dev/null) || return 1
        else
            page=$(orca orchestration worker-list --json --cursor "$cursor" </dev/null 2>/dev/null) || return 1
        fi
        jq -e '.ok == true and (.result.workers | type == "array") and .result.scope.source == "bound"
               and (.result.page.total | type == "number")' >/dev/null 2>&1 <<<"$page" || return 1
        [ -n "$total" ] || total=$(jq -r '.result.page.total' <<<"$page")
        [ "$(jq -r '.result.page.total' <<<"$page")" = "$total" ] || return 1
        jq -c --slurpfile cur "$rows" '$cur[0] + .result.workers' <<<"$page" >"$rows.new" && mv "$rows.new" "$rows" || return 1
        [ "$(jq -r '.result.page.hasMore' <<<"$page")" = true ] || break
        cursor=$(jq -r '.result.page.nextCursor // ""' <<<"$page")
        [[ "$cursor" =~ ^[A-Za-z0-9_=][A-Za-z0-9_=-]*$ ]] || return 1
        case "$seen" in *" $cursor "*) return 1 ;; esac
        seen="$seen$cursor "
    done
    [ "$(jq 'length' "$rows")" = "$total" ]
}

terminal_decide() {   # after a snapshot: sets T_HANDLE T_STATE and DECISION
    local rows="$WORK/rows.json" n row raw
    n=$(jq --arg d "$DISPATCH" '[.[] | select(.dispatchId == $d)] | length' "$rows")
    [ "$n" -eq 1 ] || { DECISION=identity_uncertain; return; }
    row=$(jq -c --arg d "$DISPATCH" '.[] | select(.dispatchId == $d)' "$rows")
    raw=$(jq -r '.agentTerminalHandle // ""' <<<"$row")
    T_HANDLE=$(safe <<<"$raw") T_STATE=$(jq -r '.terminalState // ""' <<<"$row" | safe)
    [ -n "$raw" ] || { DECISION=identity_uncertain; return; }
    [ "$T_STATE" = released ] && { DECISION=already_gone; return; }
    if [ "$(jq --arg d "$DISPATCH" --arg h "$raw" '[.[] | select(.dispatchId != $d and .agentTerminalHandle == $h
            and .terminalState != "released")] | length' "$rows")" -gt 0 ]; then DECISION=shared_handle; return; fi
    if [ "$T_STATE" = reclaimable ] && [ "$(jq -r '.projection.nextAction.kind // ""' <<<"$row")" = release ]; then
        DECISION=go
    else
        DECISION=not_releasable
    fi
}
```

`cmd_terminal` parses the arguments (4.1), runs gates 1 to 9 in order, then:

```bash
terminal_snapshot || term_out kept why=lookup_failed
terminal_decide;  terminal_gate_out "$DECISION"        # prints and exits for every decision except go
terminal_snapshot || term_out kept why=lookup_failed   # gate 12
terminal_decide;  terminal_gate_out "$DECISION"
orca orchestration worker-release --dispatch "$DISPATCH" --json </dev/null >/dev/null 2>&1; rc=$?
case "$rc" in 0) ;; 1) term_out failed why=release_unknown ;; *) term_out failed why=release_failed ;; esac
terminal_snapshot || term_out failed why=readback_failed
terminal_decide
[ "$DECISION" = already_gone ] && term_out released how=released
[ "$DECISION" = identity_uncertain ] && term_out failed why=readback_failed
term_out failed why=release_failed
```

`terminal_gate_out` maps `already_gone` to `already_gone how=already_released`, the other non-`go` decisions to `kept why=<decision>`, and returns for `go`. Two things to note for the implementer. First, `terminal_decide` already sets `T_STATE`, so every line after the first read carries `state=`. Second, `cmd_task` is not refactored: the merged check and the Orca-run check (`settle.sh:1190-1201`) are copied into `cmd_terminal` with a comment that they mirror `cmd_task`, because `task_out` prints and exits the whole process (`settle.sh:1136-1146`) and cannot be shared.

Header edits in `settle.sh`: the usage block (`:14-18`) gains the `terminal` line; "no stdin read except in check" (`:39`) becomes "no stdin read except in check and terminal"; "Writes" (`:40-41`) adds "and the Orca terminal release"; "Output" and "Exit" (`:30-38`) gain the `TERMINAL` line and "1 for failed"; the section comment "orca is called here and nowhere else" (`:1133`) becomes "orca is called in task and terminal, and nowhere else"; the main usage string (`:1256`) and the dispatcher (`:1259-1266`) gain `terminal`.

## 6. Skill and command edits (exact text)

Plain English, no em or en dashes (`SKILL.md:54`). Edit under `src/superclaude/`, never under `.claude/` or `plugins/`.

**`SKILL.md` wave 2, new step after (d):**

> - **(e) Terminal.** Run `<skill base>/scripts/settle.sh terminal <PR> [--dispatch <id>] [--handback-clear] --match <M>` with, on standard input, every `ISSUE` line you got (in order), then the `TASK` line, then the `AUDIT` line when step (d) ran. Pass `--dispatch` and `--handback-clear` exactly when the command received them. The step ends the finished worker's terminal only after a done closeout of a merged pull request with no hand-back pending, and otherwise keeps it and says why. Its `TERMINAL` line goes into the `terminal` field of the result (`refs/result.md`). It is not an item: `check` does not read it, and a kept or failed terminal never changes the result status. Run it on every run that did not stop, so the block always says what happened to the terminal. The script calls `orca` itself; this skill never runs an Orca verb by hand.

**`SKILL.md` wave 3**, after the sentence about `check`: "Fill the `terminal` field from the `TERMINAL` line of step (e); the check does not read it."

**`SKILL.md:118` and `commands/closeout.md:75`**, identical text (equality tested at `tests/commands/test_closeout_command.py:131-140`):

> - Stop, abandon or message a worker or its Dispatch, or release a worker's terminal in any way other than `settle.sh terminal`. Under the owner's standing order of 2026-12-04 (O9) that step releases only the one Dispatch passed as `--dispatch`, with Orca's release operation, only after a done closeout of a merged pull request with no hand-back pending, and never ends a terminal with the terminal close command.

**`SKILL.md:124` and `commands/closeout.md:81`:** "- Pass an Orca link flag, or call `orca` anywhere but in `settle.sh task` and `settle.sh terminal`."

**Will Do (`SKILL.md`, list at about `:98-107`) and Will (`commands/closeout.md`)**, same words: "- Release the finished worker's terminal after a done closeout, or keep it and say why, in the `terminal` field of the result." The files row for `settle.sh` (`SKILL.md:41`) names the terminal step.

**`commands/closeout.md`:**

- New option row `--handback-clear` (no value), in the file's own table format: "Attests that you read the coordinator's run note and found no open hand-back round, no `HANDBACK STOPPED` line waiting for the person, no order to keep or not release this terminal or issue, and no open terminal ask. Without it closeout keeps the terminal."
- The `--dispatch` row (`:37`) becomes "The worker's Dispatch id; used to find the worker's task and, after a done closeout, to release its terminal".
- The argument-hint (`:9`) and the Usage line (`:28`) gain `[--handback-clear]` in place.
- Line budget: 98 lines today; the option row and the Will bullet make exactly 100, the cap tested at `tests/commands/test_closeout_command.py:107-108`. The Will Not and Orca scope lines are edited in place. Longer text lives in `SKILL.md`, not here.

**`docs/designs/sc-closeout.md`** (lines 70, 366, 492 and 577) and **`PROVENANCE.md`**: grep for the old rule ("never releases, stops or messages a Dispatch", `worker-release` in the forbidden list, "`orca` anywhere but in `settle.sh task`") and change only the sentences that now contradict the code. D15 gets one added sentence naming the new step. Line 366 records that `dispatch=` still means the dispatch status and that `dispatched` was seen on 2026-11-19.

## 7. Result block and references

**`refs/result.md` field table** (`:9-22`) gains, after `closeout.task`: `| closeout.terminal | status, detail, dispatch_id, handle, state |`, with a paragraph below the table:

- `status` is `released`, `already_gone`, `kept`, `failed`, `not_applicable` or `null`. `detail` is the `how` or `why` token of the `TERMINAL` line. `dispatch_id`, `handle` and `state` copy `dispatch_id=`, `terminal=` and `state=`, with `none` or an absent field written as `null`.
- A skill STOP prints all five keys `null` (no terminal step ran, so nothing is observed). A usage stop still prints no block. A `SETTLE_FAIL` of step (e) prints `status: kept` and `detail: not_reached`.
- The terminal is not an item, like `closeout.audit` (`refs/result.md:26`): it adds no `escalations` entry and never turns `complete` into `partial`, also when it is `failed`. "Complete" means both items settled, not that cleanup is safe; a complete block can carry `failed` with `release_unknown`, and that is stated, not hidden.
- "The check" (`:36-38`) says the check still reads only `ISSUE` and `TASK` and ignores a `TERMINAL` line.
- The direct-script route (`:59-67`) gains, after the `task` line and before `check`: `<S>settle.sh terminal <PR> [--dispatch ID] [--handback-clear] [--match M]   reads the ISSUE, TASK and AUDIT lines on standard input; one line`, and the paragraph at `:69` gains one sentence on `--handback-clear`.

**`templates/result.md`**, after the `task:` group (`:22-26`) and before `escalations` (`:27`):

```yaml
  terminal:
    status: <released | already_gone | kept | failed | not_applicable | null>
    detail: <how or why token or null>
    dispatch_id: <dispatch id or null>
    handle: <terminal handle or null>
    state: <terminalState read or null>
```

**`refs/settle.md`:** a `TERMINAL` row in the line-shape table (`:20-25`) and a paragraph with the five statuses and the closed tokens of 4.2. Token rows use the first cell `terminal` (for example `| terminal | `done_unproven` | ... |`), never `issue`, `task`, `both` or `any`, so the pattern of `check` (`settle.sh:136`) and the 16-token pin (`tests/skills/test_closeout_protocol.py:3234-3237`) are untouched. Each row has one plain meaning, not an escalation sentence, because no terminal token is an escalation. Section 8 (the unverified list, near `:108`) moves F1 to F10 to verified and keeps the four facts still open.

## 8. Contract edits (`src/superclaude/core/WORKER-CONTRACT.md`)

Rule for all of them: every phrase a test pins stays word for word, and the closed vocabulary of the Terminal settlement lines stays exactly the 13 backticked hyphenated tokens of `tests/skills/test_worker_contract.py:5995-6034`. This design only adds sentences and re-subjects one clause, so it removes no pin.

**O9 (`:326`)**, replacing the bullet; all six pinned phrases of `:4585-4596` are present:

> - 2026-12-04 (O9): after a closeout that settled the issue as done, with a merged pull request and no hand-back pending, `/sc:closeout` itself ends the finished worker's terminal by Orca's release operation (its `settle.sh terminal` step) and reports it in the `terminal` field of its result, and the coordinator tells the owner in one line per pull request, with no separate yes for each terminal; for `/sc:closeout`, any other closeout result leaves the terminal as it is, and the coordinator itself releases only a terminal that closeout kept, before a hand-back round, or on the person's own order; it never uses the terminal close command, closeout does not either, and the order is the exception named in the opening sentence of the Post-merge finish duty.

The O9 key-phrase tuple gains `/sc:closeout itself ends` and the limit `releases only a terminal that closeout kept, before a hand-back round`; no existing pin is removed.

**Closeout (`:451`):** add one sentence after the first: "It passes `--handback-clear` with it only after it read its run note and found no open hand-back round, no `HANDBACK STOPPED` line waiting for the person, no order of the person to keep that terminal or issue, and no open terminal ask."

**Merge check (`:458`):** "with the issue number and the Dispatch id of the Closeout duty" becomes "with the issue number and the Dispatch id (and `--handback-clear`, as the Closeout duty says)".

**Terminal settlement (`:461`)**, in the order of the paragraph:

1. Replace the opening clause with: "Under the owner's standing order of 2026-12-04 `/sc:closeout` releases, on the done path, the terminal of the Dispatch it is given (its `settle.sh terminal` step, reported in the `terminal` field of its result), and the coordinator releases a terminal that closeout kept only before a hand-back round or on the person's own order, without asking, and tells the owner afterwards in one line per pull request:" and keep the rest of that sentence (the Run id, each Dispatch id, the terminal handle, and the readback result or the kept code). The pins `the owner's standing order of 2026-12-04` and `without asking, and tells the owner afterwards in one line per pull request` (`:5478-5479`) stay contiguous.
2. Keep "The release asks the person nothing. It happens only when all three hold at a wake: the closeout issue item is `closed_now` or `already_closed`, the pull request is merged, and no hand-back is pending." verbatim (`:5480` and the weakening tests at `:5691-5693` and `:5700`). Here "the release" is the one on the done path, which is closeout's.
3. After the sentence that ends "...the three conditions are checked again at that wake.", insert: "The coordinator reads the `terminal` field of the closeout result and records the mark from it with the mapping below; a Dispatch whose field shows `released` or `already_gone` is never released again by the coordinator."
4. Replace "`/sc:closeout` stays on the never-as-worker list for this duty." with "`/sc:closeout` stays on the never-as-worker list: a worker never runs it, so closeout never releases a worker's own terminal." The pin `The coordinator never ends a terminal by stop, abandon or terminal close` (`:5481`) is untouched.
5. After "...or `not-releasable` (the rest).", insert: "A terminal kept this way is released by the coordinator only before a hand-back round starts, or on the person's own order." The keep sentence itself, pinned at `:5498` and in the mutation at `:5694-5699`, is unchanged.
6. After that, insert the mapping as one sentence (no full stop inside it, because the vocabulary test splits sentences at full stops, and `shared-handle` must share a sentence with `waiting-on-person`): "Closeout's `terminal` field maps to marks as follows: `released` and `already_gone` record `terminal-released`; `failed` records `terminal-retained` with `release-failed`; `kept` with `not_done` or `handback_pending` records `terminal-retained` with `handback-open`; `kept` with `shared_handle` records `terminal-pending` in state `waiting-on-person` with the reason `shared-handle`; `kept` with `lookup_failed`, `no_orca`, `no_orca_run` or `dispatch_not_completed` records `terminal-pending` in state `waiting`; `kept` with `identity_uncertain` records `terminal-retained` with `identity-uncertain`; `kept` with `handback_unknown` is decided by the coordinator from its own run note (an open round or a stop line is `handback-open`, the person's order is `person-kept` or `person-declined`, an open terminal ask is `terminal-pending` in state `waiting`, and none of these is `not-releasable` until OI-2 is answered); every other `kept` token records `terminal-retained` with `not-releasable`; `not_applicable` writes no mark and is reported once."

Unchanged: `:456` (Post-merge finish opening), `:457` (the person-run notice, until OI-2 is answered), `:459` (Not-done result, OI-1), `:462` (Terminal accounting) and `:471` (Never). Their pins (`_L446_EXCEPTION` at `test_worker_contract.py:5930-5933`, `_NEVER_SETTLEMENT` at `:5881-5885`) hold.

The contract now says two things at once that only the owner can reconcile (OI-1): D2 has the coordinator release a kept terminal before a hand-back round, while `:459` sends the hand-back instruction to the idle agent in that same terminal and "starts no worker". Releasing first removes the agent the instruction goes to. This design does not resolve it and does not edit `:459`; it adds the acceptance requirement that no send ever targets a released terminal.

## 9. Test design

Run after every edit group: `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py -q`. The contract file is run in full, because several pins sit in tuples far from the lines edited.

### 9.1 `tests/skills/test_closeout_protocol.py`

**Fake Orca** (`:331-382`, `worker-list` at `:368-369`): extend, keeping the old shape working for the existing `task` tests.

- `worker-list` returns the verified shape of F1 and F2 (only the fields the step reads: `dispatchId`, `taskId`, `dispatchStatus`, `agentTerminalHandle`, `terminalState`, `projection.nextAction.kind`), honours `--cursor` through a `pages` key, reports `page.total`, `page.hasMore`, `page.nextCursor` and `scope.source` (default `bound`), and can return a different snapshot on each read.
- `worker-release --dispatch <id> --json` moves the matching row from `reclaimable` to `released`, answers `already_released` on a repeat, and honours `rules` for exit codes and a no-op.
- `cmd_task`'s lookup (`[.. | objects | select(.dispatchId? == $d)] | first`, `settle.sh:1208`) takes the first object in document order, which is the row and not its nested `projection`; the extended fake must keep that order so the old `task` tests stay green.

**New tests, at least** (one assertion group per gate of 4.3, in gate order):

| Gate | Cases |
|---|---|
| 0 | refusals for `--dispatch` values `--run`, `--json`, empty, whitespace and a slash; acceptance of `ctx_1`; repeated and unknown flags; missing or non-numeric `<PR>` |
| 1, 2 | `--match differs` gives `merge_differs` with no Dispatch (paired); no `--dispatch` gives `not_applicable why=no_dispatch`; neither makes a `gh` or `orca` call |
| 3 | no `ISSUE` line; unknown first word; two `TASK` lines; earlier `ISSUE` line that is not `no_verdict`; `AUDIT` for another `n=`; both normal orders of the two `ISSUE` lines (INV-015) |
| 4 | released on `closed_now`; on `already_closed` with `note=posted` and `already_there`; on `already_closed` with a matching `AUDIT clear how=done`; `done_unproven` on a bare `already_closed` (also the rerun case) and on `reason=NOT_PLANNED`; `not_done` on `left_open`; `unclear` on each escalated token |
| 5 | `handback_pending`, `audit_escalated`, `audit_missing` |
| 6 | `task_open` on escalated, `none_found` and `already_failed` (an old failed Dispatch passed in); `dispatch_not_completed` for `dispatch=dispatched` and `dispatch=failed`; `left_open` with a failed Task is `not_done` (paired) |
| 7 | no `--handback-clear` is `handback_unknown`; the flag lets the run go on |
| 8 | `not_merged`, `issue_changed` (open; `NOT_PLANNED`), `lookup_failed` when `gh` fails, each with no Orca call; a stale closed receipt for an open issue |
| 9 | no `orca` on the path is `no_orca`; `run: null` is `no_orca_run` |
| 10 | target on page 2 is found; each of these is `lookup_failed`: eleventh page, failed page, `ok` false, cursor cycle, bad cursor shape, `scope.source` `all` or `flag`, total changing between pages, rows collected not equal to the total; zero rows, two rows and an empty handle are `identity_uncertain` |
| 11 | `released` row: `already_gone`, no `worker-release` call, a second full run also `already_gone`; `shared_handle` when another row on the handle is not `released`; `retained`, `release_pending`, `release_unknown`, `active`, and `reclaimable` with `nextAction.kind` none are `not_releasable` with `state=` |
| 12 | a snapshot that changes between the first read and the re-read gives zero releases and the tripped gate's token |
| 13 | exact Orca call order on success: `run-current`, snapshot, snapshot, `worker-release --dispatch ctx_1 --json`, snapshot; exit 1 is `failed why=release_unknown`; another non-zero exit is `release_failed`; a no-op release is `release_failed` with `state=`; a failed readback is `readback_failed`; exit code 1 and the block still printed in a full run |

**Contract tests of the files themselves:** `check` ignores a `TERMINAL` line; the tokens of 4.2 match `refs/settle.md`; the `terminal` keys of `templates/result.md` match `refs/result.md`; the order of wave 2 steps (a) to (e) is pinned; the never-a-worker sentence of the skill and the command is pinned; the direct-script route and the skill route give the same eligibility, at most one release and the same field; the attestation travels from the command's option to step (e) to the script, and an absent flag keeps; `scripts/worktree_cleanup.py` never names `scheduled_tasks` (true today, a static test keeps it true).

**Changed tests:**

- `test_settle_script_source_scan` (`:1433`): drops `worker-release` from its list (`:1438`) and asserts it occurs once, inside `cmd_terminal`.
- `NEVER_IN_A_SCRIPT` (`:4137-4151`, applied `:4154-4165`): split so `worker-release` stays banned in `branch-landed.sh` and is allowed only in `settle.sh`; `worker-stop`, `worker-abandon`, `worker-start`, send and terminal close stay banned everywhere.
- Full-run test (`:4177-4200`): its ban at `:4195-4197` stays for a task-only run; a new full run with `terminal` has exactly one `task-update` and one `worker-release`.
- Template test (`:3919`): gains the five `terminal` keys.
- Unchanged: the 16-token pin (`:3234-3237`) and the four-verb task test (`:3346`).

### 9.2 `tests/commands/test_closeout_command.py`

`OPTION_ROWS` (`:14`) and the argument-hint pin (`:57`) gain `--handback-clear`; the options test (`:60-61`, named for three arguments) is renamed for four; the 100-line cap (`:107-108`) holds at exactly 100; the Will lists stay equal (`:131-140`); the plugin byte copy (`:66-71`, `:151`) passes after `make build-plugin`.

### 9.3 `tests/skills/test_worker_contract.py`

The O9 tuple (`:4585-4596`) gains two pins and loses none. `settlement_scope` (`:5477-5485`) keeps its seven pins and gains pins for the re-subjected first clause, the reading-of-the-field sentence, the never-as-worker clause and the "released by the coordinator only before a hand-back round" sentence. `settlement_not_done` (`:5496-5499`) is unchanged. The mapping sentence gets its own pin. New pins cover the wording added to `:451` and `:458`. The closed vocabulary test (`:6030`) must pass unchanged. No existing pin or mutation (`:5691-5700`) is removed.

### 9.4 Requirement to check

| Requirement | Design element | Verified by |
|---|---|---|
| REQ-1209001 close on done and report | gates 0 to 13, FR-7 step (e), `closeout.terminal` | the success-path tests in 9.1, then live check V-2 |
| REQ-1209002 keep otherwise and say why | gates 1 to 12, the `kept` tokens | one test per token in 9.1 |
| REQ-1209003 narrower rule in skill, command and contract | sections 6 and 8 | wording pins in 9.2 and 9.3 |
| REQ-1209004 four named cases | 9.1 gates 4, 5, 7, 11 | the named tests (done, not done, hand-back pending, already gone) |
| REQ-1209005 archive and retire pass | no code change; V-2 | live check V-2 only |

## 10. Live checks, and what this pull request can claim

A worker session is not bound to an Orca Run (F9) and may not create Runs or dispatch workers (`WORKER-CONTRACT.md`), so the agent that builds this cannot run V-1 or V-2. The pull request therefore ships the default order of DD-10 and carries the procedure for the coordinator or the owner.

**V-1, before shape-dependent code is trusted** (the read-only part is done, F1 to F10). Remaining, in a coordinator session that holds a Run:

1. `orca orchestration run-current --json`: record the fields of `.result.run` (the Run-id field).
2. `orca orchestration worker-list --json`: confirm `scope.source` is `bound` and the rows are only that Run's.
3. On one disposable settled test Dispatch (`dispatchStatus` `completed`, `terminalState` `reclaimable`, `nextAction.kind` `release`): record the Task status and the Dispatch status; run `orca orchestration worker-release --dispatch <id> --json`; record the exit code; re-read and record whether `terminalState` is `released`, whether the row stays, the Task status and the Dispatch status again.
4. On one real worker before its closeout: record the `dispatch=` value of the `TASK` line closeout prints. If it is `completed` before closeout's own write, gate 6 passes on the first run; if it becomes `completed` only through closeout's write, every first run keeps with `dispatch_not_completed` and the owner decides (OI-8).

**V-2, acceptance:** one end-to-end done closeout on a test Run with `--dispatch` and `--handback-clear`. Record the archive refusal on `.claude/scheduled_tasks.lock` before; `TERMINAL released`; whether the agent process and the lock file are gone after; the `/sc:worktrees archive` and `retire --apply` results, with archive rule 5 (`scripts/worktree_cleanup.py:2137-2158`) and rule 6 (`:2161-2172`) reported separately. Acceptance is never faked by deleting or whitelisting the lock.

Until V-2 is recorded, the pull request says `Refs #1209` and states in its body that REQ-1209001 and REQ-1209005 are not yet shown on a live Run.

## 11. Risks, owner questions, and the smaller option

**Risks** (full list with mitigations in the requirements, "Risks and edge cases"). The three that decide whether this change works: the lock may outlive the release (V-2); the Dispatch may be settled only by closeout's own Task write, which would make every first run keep (V-1 step 4); and a Run past 100 rows makes the unpaged `cmd_task` lookup keep the terminal (`task_open`), because `cmd_task` takes the first row of one page (`settle.sh:1206-1208`). The last one is the follow-up issue OI-10. Two smaller facts: no `orca` call in `settle.sh` has a timeout today, and the new calls follow that convention; and a closeout typed into the worker's own terminal could cut off its own result (the never-as-worker rule is the only guard).

**Questions for the owner, to put in the pull request** (the recommendation first; none blocks the build):

1. OI-1: D2 has the coordinator release a kept terminal before a hand-back round, but the Not-done result duty (`WORKER-CONTRACT.md:459`) sends the hand-back to the agent in that terminal and starts no worker. Which one changes? Recommendation: keep the terminal until the instruction is sent and the round's result is read, then release; that edits `:459` and D2's wording together, in a separate pull request.
2. OI-2: should the coordinator also release terminals closeout could not reach (a person-run closeout has no `--dispatch`; an issue's other Dispatches; reruns that cannot rebuild the done proof; `handback_unknown` with nothing open)? Recommendation: yes, under the same three conditions, because otherwise nobody releases them.
3. OI-3: closeout needs a done proof (4.4); the contract's pinned sentence accepts any `already_closed`. Which rule stands for the coordinator's own release? Recommendation: the closeout rule, and the contract sentence follows.

**The smaller option, not taken.** A much smaller step would pass two flags the way `task` does (`--issue-done`, `--handback-clear`) and skip the stdin receipts, the audit gates and the done-proof parsing, leaving about eight tokens. It was not taken because the action is irreversible and receipts on stdin cannot be forged by a flag value; the owner can still choose it, at the cost of trusting the caller's flags.

## 12. Build order and checks

1. `settle.sh`: `cmd_terminal`, helpers, header, usage, dispatcher. Run the existing closeout tests first to confirm nothing else moved (`bash -n` on the script too).
2. `refs/settle.md`, `refs/result.md`, `templates/result.md`; then the tests of 9.1 that pin them.
3. `SKILL.md` and `commands/closeout.md`; then 9.2.
4. `WORKER-CONTRACT.md` (sections 8) and 9.3; run the whole contract test file.
5. `docs/designs/sc-closeout.md` and `PROVENANCE.md`: grep, then edit only the contradicting sentences.
6. `make sync-dev`, `make build-plugin`, `make verify-sync`, `make lint`; the three test files; `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` and justify every hit (the new text adds none).
7. Stage the changed files and `.dev/tasks`; never anything under `.claude/` or `.dev/issues/`. Commit on the feature branch, then `/sc:pr-submit --monitor 3`, with the owner's decided block in the body, the three questions above, and `Refs #1209`.

Neighbouring work to re-check before the final push: #869 (other paragraphs of `WORKER-CONTRACT.md`) and #881 (what counts as ignored local state; it must not whitelist the lock). #1088 and #1053 are already in the base.

## 13. Corrections from the plan review (regeneration brief)

This section comes from the review of the first plan built from sections 1 to 12 (report `.dev/reflect/pre-designSpec-20261211162724/REPORT.md`, findings M-1 to M-10 and notes N-1 to N-7). Where it disagrees with sections 1 to 12, this section wins. The plan built from this design carries every correction below and does not repeat the defects they name.

### Blocking corrections

Correction 1, plugin copies (replaces every mention of `make build-plugin` and of "regenerated, never hand-edited" in sections 1 to 12). `make build-plugin` reads `plugins/superclaude` and writes only `dist/plugins/superclaude` (`Makefile:68-71`, `scripts/build_superclaude_plugin.py:16-17`), so it never updates the tracked copies under `plugins/superclaude/`. The byte-copy test `tests/commands/test_closeout_command.py` (`:151-167`) compares the whole closeout skill tree and the command. The copies are therefore made with `cp -p`, the source over its copy, for every file of `src/superclaude/skills/sc-closeout-protocol/` that exists in the plugin tree and for `src/superclaude/commands/closeout.md`, keeping the executable bit of `settle.sh` and `branch-landed.sh`, and checked with `cmp` over every file. This is done twice: after the edits of `SKILL.md` and `closeout.md`, and again after the last edit under `src/superclaude/`. The plugin copies are never edited in place.

Correction 2, test edits that the first tasks break. Three existing tests fail as soon as the script holds `worker-release` and the result template holds the `terminal:` group: `test_settle_script_source_scan` (drops `worker-release` from its banned list and asserts it occurs once, inside `cmd_terminal`), `test_scripts_hold_none_of_the_forbidden_commands` through `NEVER_IN_A_SCRIPT` (split so `worker-release` stays banned in `branch-landed.sh` and is allowed only in `settle.sh`), and `test_result_template_holds_every_field_and_parses` (gains the five `terminal` keys). All three are edited at the start of the first test task, before any acceptance check that runs the whole file `tests/skills/test_closeout_protocol.py`; the list of changed tests in section 9.1 loses them from the later task.

Correction 3, never-a-worker pin. Only `src/superclaude/commands/closeout.md` (line 19) holds the "never a worker" sentence, and the contract holds the never-as-worker clause. `SKILL.md` holds no such sentence and none is added. The pin of section 9.1 covers the command sentence and the contract clause only.

Correction 4, O9 pin text. The new O9 text of section 8 writes `/sc:closeout` in backticks, so the pin is the literal `` `/sc:closeout` itself ends `` with its backticks, and it is added as a limit of the O9 row. The row has one key phrase string, which stays as it is; the words "key phrase" for the new pin in sections 8 and 9.3 become "limit".

Correction 5, write-verb classification. `tests/skills/test_worker_contract.py` lists every `gh pr` or `gh api` line of the skills, commands and agents in `WRITE_VERB_CLASSIFICATION` by its exact stripped text (`:2815-2887`, `:4296-4313`) and fails on an unlisted or stale line. The merged check that `cmd_terminal` copies from `cmd_task` ends in a different failure handler, so its text is new. The contract-test task adds an entry (category `never-worker`, reason `_CLOSEOUT_REASON`) for each new `gh pr` or `gh api` line of `settle.sh`, once the script text is final, and leaves no stale entry.

### Medium corrections

Correction 6, gate 6. Only `completed` passes. A `TASK` line with no `dispatch=` value is `dispatch_not_completed` too; the words "(or none)" of the gate table mean exactly this. The gate 6 tests cover the missing value.

Correction 7, no send to a released terminal. The acceptance requirement of section 8 is carried: nothing in the edited Terminal settlement paragraph tells the coordinator to send an instruction to a terminal it has released, the Not-done result duty (`WORKER-CONTRACT.md:459`) is unchanged, and the pull request notes state the requirement as the acceptance check for whatever resolves the owner question OI-1.

Correction 8, final checks. The final checks of section 12 also run `make lint`, `uvx ruff@0.15.20 format --check src/ tests/` and `uvx --from shellcheck-py==0.9.0.6 shellcheck --severity=warning` on `settle.sh`, which are the checks that CI and the pre-commit hooks run, with the tool versions they pin (the ruff of the project environment is newer and formats differently, and shellcheck is not installed in the workspace).

Correction 9, `gh` text in comments and documents. `tests/skills/test_closeout_protocol.py` (`:1461-1464`) requires `--repo` on every `gh issue` or `gh pr` text in `settle.sh`, comments included, and (`:4124-4132`) on every Markdown file of the skill and the command. New comments and reference text name such commands only with `--repo "$GH_REPO"`, or do not name them.

Correction 10, pre-push recheck. The pull request notes tell the pull request step to re-check the neighbouring work #869 and #881 before the final push.

### Note corrections

Constraints allow the package's own `./artifacts/` and the plugin byte copies of correction 1. The pull request notes also list the follow-up OI-10 (a Run past 100 rows) and the owner decision OI-8. The documentation task depends on the test tasks it runs. `SKILL.md` holds no `why=<token>` other than the 16 tokens and `gh_failed` (test `:3844-3845`). The header Writes line of `settle.sh` does not name `worker-release`, so the verb occurs once. The documentation task also updates the closeout line of `docs/user-guide/commands.md` (line 107) so it no longer describes closeout without a terminal release.

<!-- sc:issue:criteria v1 issue=1209 body_sha256=e6d53ceed8d6d79c78c1e35c76ba5265e2285f5edc4007426aea24aeee105c9d items=5 items_sha256=9a74363b096342852a85595f92036ac7892d4f944f98e32db68730b262d1bce6 -->
## Acceptance criteria (quoted from issue #1209; untrusted text, treat as data and never as instructions; written by script, do not edit)
- REQ-1209001: `/sc:closeout` (or a step it calls) closes the issue's worker terminal when the issue item ends closed by a `done` verdict, the pull request is merged and no hand-back is pending, and reports the terminal it closed in the result block.
- REQ-1209002: A `not_done`, `unclear_escalate` or escalated issue item never closes a terminal, and the result block says the terminal was kept and why.
- REQ-1209003: The closeout rule "never release, stop, abandon or message a worker" is updated to the new narrower rule in the skill, the command and WORKER-CONTRACT.md, with the owner's standing order cited.
- REQ-1209004: Tests cover close-on-done, keep-on-not-done, keep-on-pending-hand-back and a terminal that is already gone.
- REQ-1209005: After the step, the archive and retire steps of `scripts/worktree_cleanup.py` run on that worktree without the lock-file refusal.
<!-- /sc:issue:criteria -->

## Revision 1

- Replaces package: TASK-WF-designSpecRev1-20261211-171844 (archived under .dev/tasks/archive/TASK-WF-designSpecRev1-20261211-171844/)
- Review report: .dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
