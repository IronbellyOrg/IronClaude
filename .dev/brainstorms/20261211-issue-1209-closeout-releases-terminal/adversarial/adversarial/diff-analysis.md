# Diff Analysis: requirements spec Comparison

## Metadata
- Generated: 2026-12-11T14:54:09Z
- Variants compared: 3 (Variant A, Variant B, Variant C; blind copies only)
- Source: `seed-brief.md` (closeout releases the finished worker's terminal, issue 1209)
- Total differences found: 83 (S, C, X, U) plus 13 shared assumptions (4 UNSTATED promoted, 7 STATED, 2 CONTRADICTED) = 96 diff points
- Categories: structural (10), content (32), contradictions (19), unique (22), shared assumptions (13)
- Taxonomy levels (every row): L1 surface 13, L2 structural 28, L3 state mechanics 55
- Code checked (read only) in `/home/coder/workspaces/worktrees/IronClaude/issue-1209`: `settle.sh`, `SKILL.md`, `commands/closeout.md`, `refs/result.md`, `refs/settle.md`, `templates/result.md`, `WORKER-CONTRACT.md`, `tests/skills/test_closeout_protocol.py`, `tests/skills/test_worker_contract.py`, `tests/commands/test_closeout_command.py`, `scripts/worktree_cleanup.py`, and the installed `orca orchestration worker-list --help` and `worker-release --help`.
- Line citations in all three variants were spot-checked; nearly all are correct (e.g. `settle.sh:136`, `:138`, `:1192-1194`, `:1197-1201`, `:1206-1210`, `:1263`; `SKILL.md:65`, `:118`, `:124`; `closeout.md:19`, `:75`, `:81`; `WORKER-CONTRACT.md:326`, `:451`, `:456`, `:459`, `:461`, `:471`; `worktree_cleanup.py:2137-2158`). The factual errors found are listed as High contradictions (X-007, X-010, X-012, X-014).

## Structural Differences

| # | Area | Variant A | Variant B | Variant C | Severity | Level |
|---|------|-----------|-----------|-----------|----------|-------|
| S-001 | Decisions block | Numbered list D1-D7 | Numbered list D1-D7 plus a "Design stance" paragraph (smallest transformation) | Three prose paragraphs, no ids; cites issue-summary `:46-64` | Medium (debate cannot reference C's decisions by id) | L2 |
| S-002 | FR granularity | 7 FRs (subcommand, line, gates, Orca sequence, helper, wave order, command option) | 9 FRs (refactor first, subcommand, gates, lookup, decide, line, verb allow-list, wave order, live check) | 8 FRs (interface, eligibility, hand-back evidence, read before Orca, identity, release, order, receipt) | Medium | L2 |
| S-003 | Where the live check sits | Test plan subsection "Live checks" V-1, V-2 (not an FR) | Its own FR-9 | Ordering gate inside FR-7 plus a test-plan paragraph | Medium | L2 |
| S-004 | Citation style | Repo-relative paths with line numbers; claims "Every file:line below was read" | Repo-relative with "current lines"; warns to re-check | Absolute paths with line ranges | Low | L1 |
| S-005 | Tables | One status-to-token table in FR-2 | No tables; inline lists | No tables; inline lists | Low | L1 |
| S-006 | Risks and Out of scope format | Bold-led bullets | Bold-led bullets | Prose paragraphs | Low | L1 |
| S-007 | Test plan organisation | Grouped by file: fake-Orca spec, ~20 named new tests, named edits to existing tests with line numbers, live checks | Grouped by file: fake-Orca spec, ~18 named tests, edits with lines, build/sync commands | One bullet list for one file, short paragraphs for the other two; few edits to existing tests named | Medium | L2 |
| S-008 | Length and density | 173 lines | 159 lines | 107 lines, most compressed | Low | L1 |
| S-009 | Gate order presentation | One numbered gate list (8) plus a numbered Orca call sequence (4 steps) | One numbered gate list (6) plus separate lookup and decide FRs | No single ordered gate list; order spread over FR-2 to FR-6 ("Other negative gates may return before any worker lookup") | Medium (C's precedence is ambiguous) | L2 |
| S-010 | Result block spec | Includes the YAML snippet for `templates/result.md` | Keys listed, no snippet | Keys listed, no snippet | Low | L1 |

H2 skeleton is identical in all three (Decisions, Functional requirements, Answers to the open questions, Result block and check contract, Contract and rule wording, Test plan, Risks and edge cases, Out of scope); no H3 in any variant.

## Content Differences

| # | Topic | Variant A Approach | Variant B Approach | Variant C Approach | Severity | Level |
|---|-------|-------------------|-------------------|-------------------|----------|-------|
| C-001 | `settle.sh terminal` interface | `terminal <PR> [--dispatch ID] [--keep] [--match M]`, reads `ISSUE`, `TASK`, optional `AUDIT` on stdin; header contract changes to "no stdin read except in check and terminal" | `terminal <PR> [--dispatch ID] [--issue-done] [--handback-open] [--match M]`, flags only | `terminal <PR> [--dispatch ID] --issue-result LINE --task-result LINE --audit-result LINE --handback <clear\|pending\|unknown> [--retain-code CODE] --match M`, receipts as quoted flag values | High | L2 |
| C-002 | Who decides "issue done" | The script, from the stdin `ISSUE` line, via one helper `issue_line_is_done` (same rule as `SKILL.md:65`) | The skill, passing `--issue-done` exactly as step (c) | The script, validating the supplied receipt (same rule; "A bare closed issue is insufficient") | Medium | L3 |
| C-003 | "No hand-back pending" | In script: `ISSUE how=left_open` or `AUDIT flagged`; plus caller's `--keep` for rounds only the coordinator sees | Skill passes `--handback-open` when `left_open` or audit flagged; nothing from the run note | Caller attests `--handback clear` only after checking its run note; `pending`/`unknown` keep; `issue.handback: none` alone never counts | High | L3 |
| C-004 | Public `/sc:closeout` surface | New flag `--keep-terminal`; `OPTION_ROWS` and argument-hint tests go to four arguments | No new public flag | "Public closeout arguments remain unchanged"; "No new public closeout flags" | High | L2 |
| C-005 | TASK line as a gate | `TASK` missing, `escalated` or `none_found` keeps (`items_open`) | No TASK gate | Escalated or `none_found` keeps, and an already failed Task keeps | Medium | L3 |
| C-006 | Audit as a gate | Only `AUDIT flagged` keeps; no audit is fine | Only flagged audit (via `--handback-open`) | Flagged or escalated audit keeps; a required closing-link audit that did not run keeps | Medium | L3 |
| C-007 | `worker-list` completeness | Paged with `--cursor <page.nextCursor>`, at most 10 pages, cap or page failure keeps `lookup_failed` | One unpaged `worker-list --json` | Complete pagination; incomplete read keeps | High | L3 |
| C-008 | Releasable row predicate | `terminalState` `reclaimable` only | `reclaimable` and `projection.nextAction.kind == release` | Settled Dispatch, `reclaimable`, `nextAction.kind == release`, bound Run, no shared active or newer handle | High | L3 |
| C-009 | Reads around the mutation | read (lookup), release, read | read, release, read | read (lookup), reread right before release, release, read; recheck clearance right before | Medium | L3 |
| C-010 | Zero matching rows | `not_applicable why=not_found` | `kept why=identity_uncertain` | Kept; "An absent row alone does not prove already gone" | Medium | L3 |
| C-011 | No `--dispatch` | Gate 1: `not_applicable why=no_dispatch` (before `--match`) | Gate 4: `kept why=no_dispatch` | `not_applicable` with `no_dispatch` | Medium | L3 |
| C-012 | Status words | `released`, `already_gone`, `kept`, `not_applicable` | `released`, `already_gone`, `kept`, `failed` | `released`, `already_gone`, `kept`, `not_applicable` (failures are `kept` with exit 1) | Medium | L2 |
| C-013 | Exit codes | 0 on every status, 2 only on `SETTLE_FAIL` | 0 released/gone/kept, 1 `failed`, 2 usage | 0 known kept/not applicable/released, 1 unknown or failed release or failed readback, 2 usage | Medium | L3 |
| C-014 | Output line fields | `TERMINAL <s> dispatch=<id\|none> how=\|why=<t> [state=<terminalState>]` | `TERMINAL <s> [dispatch=<ID>] [why=<t>]` | `TERMINAL <s> dispatch=<ID\|none> terminal=<HANDLE\|none> detail=<T> code=<CODE\|none>` | Medium | L2 |
| C-015 | Closed token sets | 15 kept tokens (incl. skill-only `not_reached`), 2 not-applicable | 11 kept, 2 failed | 23 kept details plus a `code` from the six contract codes | Medium | L2 |
| C-016 | `closeout.terminal` keys | `status`, `detail`, `dispatch`, `state` | `status`, `detail`, `dispatch`, `sentence` | `dispatch`, `handle`, `status`, `detail`, `code` | Medium | L2 |
| C-017 | Result on STOP / failed step | STOP: all keys `null`; `SETTLE_FAIL` of the step: `kept` / `not_reached` | STOP: all keys `null` | STOP: `kept`, detail `stopped`, code `not-releasable` | Medium | L3 |
| C-018 | Token to contract mark | `released`/`already_gone` to `terminal-released`; `handback_pending` or `not_done` to `handback-open`; pending/unknown to `release-failed`; `identity_uncertain` to `identity-uncertain`; rest `not-releasable`; `not_applicable` no mark | Same, but only `handback_open` maps to `handback-open`, so `not_done` maps to `not-releasable`; `failed` to `release-failed` | Script computes the code: not-done and pending/unknown hand-back to `handback-open`; `unclear` separate, to `not-releasable` | Medium | L3 |
| C-019 | Order if a release flips the Task | Default after task; if flip, step (e) moves before (c), gate 5 skipped, script unchanged | Default after task; if flip, move (d) and (e) before (c), no script or token change | Mandatory gate: "do not ship an unverified default"; if flip, task preflight reads, then terminal, then final task write; pinned by a regression test | High | L3 |
| C-020 | Changes to `cmd_task` | None; may move to shared `worker_rows_for_dispatch` only if outputs are identical | Pure extraction of the merged and Orca-run gates into helpers | Reuse task lookup as a preflight (only in the flip order) | Medium | L2 |
| C-021 | Narrowed Will Not sentence | "Stop, abandon or message ..., or release a worker's terminal in any way other than `settle.sh terminal`: under ... (O9) closeout releases the one Dispatch ..." | "Release, stop, abandon or message ..., except the one release in `settle.sh terminal`: ... Never `worker-stop`, `worker-abandon`, the terminal close command or a message." | "Never stop, abandon or message ... Release only ... Every other closeout outcome keeps the terminal and reports why. Never use terminal close." | Low | L1 |
| C-022 | O9 rewrite strategy | Rewrite; new key phrase "releases ... by Orca's release operation (`worker-release`)" | Keep every pinned phrase, add two | Wholesale replacement | Medium | L1 |
| C-023 | `WORKER-CONTRACT.md:456` and `:471` | Unchanged; their pins still hold | Both edited (closeout clause added to 456; "through `/sc:closeout`" inserted in 471) | "Reconcile" without text | Medium | L2 |
| C-024 | Terminal settlement edit | New first sentence, mapping sentence, `--keep-terminal` sentence; rest kept | Insert two sentences at start; keep pinned "without asking ..."; replace never-as-worker clause | Replace done-path execution with consuming the receipt; drop automatic coordinator retries; align Not-done result | Medium | L2 |
| C-025 | Coordinator's remaining release role | Only a kept terminal before a hand-back round, or the person's order | Also other recorded Dispatches (retries) and kept rows that later become releasable | Only a kept terminal before a hand-back, after the old worker is final; multiple Dispatches each by explicit id | Medium | L3 |
| C-026 | D2 vs Not-done result duty (`WORKER-CONTRACT.md:459`) | Names the tension; PR must surface it to the owner, not resolve it | Says `not_done`/`handback_open` keep because the hand-back goes to the same agent | Prescribes aligning Not-done result so it never sends into a released terminal | Medium | L3 |
| C-027 | Live check scope | V-1 task status before/after; V-2 archive and retire pass rule 5 | Task status changed, lock gone, archive and retire pass | Lock refusal shown before, pass after, Task and Dispatch state before/after, evidence kept | Low | L2 |
| C-028 | Named tests | Pagination, identity, tokens match `settle.md`, template keys, never-a-worker pin, full-run with release | Not-releasable parametrized, `worker-release` appears once only in `cmd_terminal`, lock not whitelisted | Order preserves completed Task, readback failure never claims success, complete-identity cases | Medium | L2 |
| C-029 | Forbidden-verb lists | Split `NEVER_IN_A_SCRIPT` so `worker-release` stays forbidden in `branch-landed.sh` | Remove `worker-release` from both lists; add appears-once test for `settle.sh` | "Narrow" both sets; keep other bans | Low | L2 |
| C-030 | Parsing the release answer | Not parsed; readback decides | Not parsed; exit code plus readback | Uses `already_released` receipt; capture real JSON "before writing the parser" | Medium | L3 |
| C-031 | Dispatch id at the trust boundary | Not validated (only `state=` sanitized) | Regex `^[A-Za-z0-9_.-]+$` else `SETTLE_FAIL usage` | "unsafe or unrepresentable identities are refused" | Low | L3 |
| C-032 | Precedence of `--match differs` | Second, after `no_dispatch` | First | First, after argument validation | Low | L3 |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact | Level |
|---|-------------------|-------------------|-------------------|-------------------|--------|-------|
| X-001 | New public closeout flag | "`src/superclaude/commands/closeout.md` gets the optional flag `--keep-terminal`" | Adds none (flags are internal to `settle.sh`) | "Public closeout arguments remain unchanged"; "No new public closeout flags" | High | L2 |
| X-002 | Outcome without `--dispatch` | "No `--dispatch`: `not_applicable why=no_dispatch`" | "no `--dispatch` gives `why=no_dispatch`" on a "`TERMINAL kept` line" | "report not applicable with `no_dispatch`" | Medium | L3 |
| X-003 | Zero matching rows | "0 rows: `not_applicable why=not_found`" | "zero or several give `kept why=identity_uncertain`" | "Zero matches ... keep the terminal"; "An absent row alone does not prove already gone" | Medium | L3 |
| X-004 | Failed or unknown release | "Exit 1 gives `kept why=release_unknown`"; "exits 0 on every status" | "`TERMINAL failed dispatch=<ID> why=release_unknown`"; "exit 1 for `failed`" | `release_unknown` is a kept detail; "exit 1 for unknown/failed release or failed readback" | High (status enum and mapping disagree) | L3 |
| X-005 | Terminal field on STOP | "On `stopped`, all four keys print `null`" | "`stopped` prints all four fields as `null`" | "On a skill STOP, use status `kept`, detail `stopped`, ... `not-releasable`" | Medium | L3 |
| X-006 | When a row may be released | "`reclaimable` goes on to step 3" (no `nextAction` check) | "`terminalState` is `reclaimable` and `nextAction.kind` is `release`" | "Require a settled Dispatch, `terminalState=reclaimable`, and `projection.nextAction.kind=release`" plus Run and shared-handle checks | High. Checked against code: `WORKER-CONTRACT.md:461` says a row is releasable only when "its `runId` is the bound Run, ... `terminalState` is `reclaimable`, `projection.nextAction.kind` is `release`, no other row on its terminal handle is active or newer". C matches; B partial; A is missing guards the contract requires | L3 |
| X-007 | One read of `worker-list` | Pages to the last `nextCursor`, cap 10 | "One `orca orchestration worker-list --json`, no `--run` (same call shape as `cmd_task` line 1206)" | "consume later pages ... Read the complete list before selecting" | High. Checked against code: `worker-list --help` says "Returns at most 100 local rows, newest first, by default ... Continue with the opaque page.nextCursor"; contract 461 requires a read "to the last page". B is wrong: on a big Run the target row can be off page 1 and B returns `identity_uncertain` | L3 |
| X-008 | Order if a release flips the Task | "step (e) moves before (c), and only the wave text and `refs/result.md` change. The script stays the same ... gate 5 is skipped" | "the only change is to move (d) and (e) ahead of (c). No script and no token changes." | "issue, audit, task preflight reads, terminal, final task settlement/readback ... defer its completion write"; "do not ship an unverified default" | High | L3 |
| X-009 | Mark for a not-done keep | "`kept why=handback_pending` or `not_done` writes `terminal-retained` with `handback-open`" | "`kept why=handback_open` gives `handback-open`. The remaining `kept` tokens give `not-releasable`" (and gate 2 `not_done` fires before gate 3, so `left_open` ends `not-releasable`) | "Map pending/unknown hand-back and not-done to `handback-open`" with `unclear` separate | Medium. Checked against code: contract 461 gives `handback-open` for "a hand-back instruction, a stop line or `left_open`" and `not-releasable` for "the rest". B sends `left_open` to `not-releasable`; A sends `unclear`/`no_verdict` (folded into `not_done`) to `handback-open`; C matches | L3 |
| X-010 | B keeps every pinned O9 phrase | (n/a) | "Keep every phrase the O9 test pins (`test_worker_contract.py:4585-4595`)", but B's text says "It never uses the terminal close command" | (n/a) | High (factual). Checked: the pin is lowercase "it never uses the terminal close command" and the test matches case-sensitively (`assert limit in bullet`, `test_worker_contract.py:4619-4620`); B's O9 fails it. Easy to fix | L1 |
| X-011 | A's O9 test edit | The new O9 text drops the pinned limits "it never uses the terminal close command" and "any other closeout result leaves the terminal as it is", but the plan only says the tuple "gets the new key phrase ... and the clause ..." | (n/a) | (n/a) | Medium (A contradicts itself: the test would fail unless those limits are also removed) | L2 |
| X-012 | `_PM_PHRASES` pins in A | "`settlement_scope` loses 'the coordinator releases the terminal of every worker Dispatch' wording" | "Keep `without asking, and tells the owner afterwards in one line per pull request` (pinned at line 5479)" | "revise wording pins" | High (factual). Checked: no test pins A's phrase (grep found none); `settlement_scope` at `test_worker_contract.py:5477-5481` pins "without asking, and tells the owner afterwards ...", which sits in the first sentence A replaces, and A does not say so. B is right | L1 |
| X-013 | Editing the contract's `:471` Never entry | "`:456` ... and `:471` (Never) keep their wording ... pinned strings (`:5881-5885`, `:5930-5933`) still hold" | 471 "ends: '... sub-bullet, through `/sc:closeout`, or on the person's own order'" | "Reconcile Post-merge finish and Never wording" | Medium. Checked: `_NEVER_SETTLEMENT` (`test_worker_contract.py:5881-5885`) pins "...sub-bullet, or on the person's own order that the sub-bullet names"; B's insertion breaks that pin and B's plan does not list it. A is right | L2 |
| X-014 | Command file line count | "the file stays at most 100 lines (`:107`, 99 today)" | (n/a) | (n/a) | High by the factual-error rule, small in effect. Checked: `commands/closeout.md` has 98 lines (ends with a newline); A's flag row plus Will bullet still fit | L1 |
| X-015 | Source of hand-back clearance (inside C) | Public `--keep-terminal` carries it | Skill-derived only | "The caller supplies `--handback clear` only after checking its current run note", yet "Public closeout arguments remain unchanged" | Medium (requirement against constraint: a person-run closeout, or a skill fed only the public arguments, has no defined path to the run note) | L3 |
| X-016 | Is `--match differs` checked first? | Gate 1 `no_dispatch`, gate 2 `merge_differs` | "`--match differs` gives `why=merge_differs`" first | "`--match differs` wins without external calls" | Medium. Checked: `refs/settle.md` section 2 and `refs/result.md` say "`--match differs` is checked first in every step, before any read or write". A breaks the convention (no read occurs, but the token differs) | L3 |
| X-017 | Release answer | "The JSON of the release is not parsed for status" | "The script never parses the release answer" | "An `already_released` receipt with released readback reports already gone"; "before writing the parser" | Medium | L3 |
| X-018 | Audit that is escalated or did not run | Only "an `AUDIT flagged` line" keeps | Only "the `audit` is `flagged`" | "a flagged or escalated audit prohibit release. A required closing-link audit that did not run prohibits release" | Medium | L3 |
| X-019 | Task already failed | Gate 5 keeps only on "missing, or ... `escalated` or `none_found`" (so `already_failed` passes) | No TASK gate | "An already failed Task does not prove a successful closeout and prohibits automatic release" | Medium | L3 |

## Unique Contributions

| # | Variant | Contribution | Value Assessment | Level |
|---|---------|-------------|-----------------|-------|
| U-001 | Variant A | Public `--keep-terminal` so the coordinator can report an open hand-back round that closeout cannot see (closes the gap B leaves; conflicts with C, X-001) | High | L2 |
| U-002 | Variant A | Names the D2 vs Not-done-result tension (`WORKER-CONTRACT.md:459` sends the hand-back to the live agent in that terminal) and requires the PR to raise it with the owner, not resolve it | High | L3 |
| U-003 | Variant A | Fallback guard: Orca `active` gives `kept why=still_active` when `--keep-terminal` is forgotten, marked UNVERIFIED | Medium | L3 |
| U-004 | Variant A | Fixed 10-page cap on pagination, fail closed | Low | L3 |
| U-005 | Variant A | `state=` (the `terminalState` read) carried into the line and the result block | Low | L1 |
| U-006 | Variant A | A `SETTLE_FAIL` of the terminal step prints `kept`/`not_reached`, and `refs/settle.md` gains that token | Medium | L3 |
| U-007 | Variant A | Tests that pin the never-a-worker sentence and that `TERMINAL` tokens match `settle.md` | Medium | L2 |
| U-008 | Variant A | Shared `worker_rows_for_dispatch` as a seam for later terminal accounting | Low | L2 |
| U-009 | Variant B | Pure extraction of the merged and Orca-run gates from `cmd_task` into helpers, so both steps share one copy | Medium | L2 |
| U-010 | Variant B | Dispatch id validated against `^[A-Za-z0-9_.-]+$` before it reaches `orca` | Medium | L3 |
| U-011 | Variant B | Allow-list of exactly five Orca verbs in `settle.sh`, with `worker-release` once and only in `cmd_terminal` | Medium | L3 |
| U-012 | Variant B | The coordinator keeps release duty for other recorded Dispatches (retries) and for kept rows that later become releasable | High | L3 |
| U-013 | Variant B | Static test that `worktree_cleanup.py` never whitelists `scheduled_tasks.lock` (true today: grep finds no match) | Medium | L3 |
| U-014 | Variant B | Sweep `docs/designs/sc-closeout.md` and `PROVENANCE.md` for the old rule | Medium | L1 |
| U-015 | Variant B | `sentence` key: the fixed sentence for each kept or failed token | Low | L1 |
| U-016 | Variant C | Three-state hand-back flag (`clear`/`pending`/`unknown`, unknown keeps), with the warning that `issue.handback: none` is also printed on unclear outcomes (checked: `refs/result.md:46`) | High | L3 |
| U-017 | Variant C | The person's keep order, an open S14 terminal ask and `--retain-code` become closeout keep gates | Medium | L3 |
| U-018 | Variant C | Split task preflight/final write for the flip order, plus a non-atomicity rule (a failure after release is reported as such, not as kept) | High | L3 |
| U-019 | Variant C | Live acceptance shows the lock refusal before the release and separates the other archive guards from the lock criterion | Medium | L2 |
| U-020 | Variant C | `other_run` / `shared_handle` keep tokens and a wrong-Run guard, mirroring the contract's waiting reasons | Medium | L3 |
| U-021 | Variant C | Removes automatic coordinator retries on the done path and aligns Not-done result so it never sends into a released terminal | Medium | L3 |
| U-022 | Variant C | The script prints the contract's six-code `code` directly in the receipt | Medium | L2 |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted | Impact | Level |
|---|------------------|-----------|----------------|----------|--------|-------|
| A-001 | All release only for a passed `--dispatch` (C-011) and all narrow the coordinator to kept terminals (C-025) | Every done closeout of a worker's PR is run with that worker's `--dispatch`. Otherwise a done terminal (A/C `not_applicable`, B `kept no_dispatch`) has no owner left to release it | UNSTATED | Yes [SHARED-ASSUMPTION] | High | L3 |
| A-002 | All gate on `run-current` having a bound Run (`no_orca_run` keeps) | The session that runs closeout is bound to the worker's Run; a person running closeout from an unbound terminal always keeps, and nobody picks it up | UNSTATED | Yes [SHARED-ASSUMPTION] | Medium | L3 |
| A-003 | All have the coordinator record marks from `closeout.terminal` | Every closeout result, person-run ones included, reaches the coordinator's run note | UNSTATED | Yes [SHARED-ASSUMPTION] | Medium | L3 |
| A-004 | All release in wave 2 right after the task step on a merged PR | A settled Dispatch plus a merged PR means the worker session has nothing in flight (e.g. its `.dev/issues/<N>/result.md`) that a release would cut off | UNSTATED | Yes [SHARED-ASSUMPTION] | Medium | L3 |
| A-005 | All reuse the `--issue-done` rule of `SKILL.md:65` as "done" (C-002) | That rule catches every done closeout. Checked: an issue closed before closeout prints `ISSUE already_final how=already_closed note=none` (`settle.sh:852-858`), which fails the rule, so all three keep the terminal (A maps it to `handback-open`). Contract 461 counts `closed_now` or `already_closed` as done | CONTRADICTED | Flagged for debate | High | L3 |
| A-006 | All accept D2 (coordinator releases a kept terminal before a hand-back round) | Releasing the old terminal fits the hand-back mechanism. Checked: `WORKER-CONTRACT.md:459` sends the hand-back to the idle agent in that worktree through send and the idle-prompt probe, which needs the live terminal (A raises it, C wants it aligned, B silent) | CONTRADICTED | Flagged for debate | High | L3 |
| A-007 | All: no self-release guard | Closeout never runs in the worker's own terminal (checked: `closeout.md:19`, `WORKER-CONTRACT.md:456`; help: "closes only the exact coordinator-owned agent terminal") | STATED | No | Low | L3 |
| A-008 | All match on `dispatchId` / `terminalState` | The row field names come from the contract and help text, not a captured Run (all mark this UNVERIFIED; only `page.nextCursor` is in the help) | STATED | No | Medium | L2 |
| A-009 | All rely on idempotency | `worker-release` repeats as `already_released`, and only `release_unknown` exits 1 (checked in `worker-release --help`) | STATED | No | Low | L3 |
| A-010 | All treat REQ-1209005 as a live check | Releasing the terminal removes `.claude/scheduled_tasks.lock` (UNVERIFIED in all; never whitelist) | STATED | No | Medium | L3 |
| A-011 | All: terminal is not an item | `check` stays two items (checked: `settle.sh:138` loops `ISSUE TASK` only; the token pattern at `:136` and the 16-token pin at `test_closeout_protocol.py:3237` stay untouched) | STATED | No | Low | L2 |
| A-012 | All release after the task step | `worker-release` needs a settled Dispatch and it is settled when closeout runs (B and C state it; help: "Release the terminal of one settled supervised worker") | STATED | No | Medium | L3 |
| A-013 | All default to after-task order | A release does not flip the Task (all UNVERIFIED; help: "Terminal state ... is reported separately from Task status", which points to no flip) | STATED | No | Medium | L3 |

## Summary
- Total structural differences: 10
- Total content differences: 32
- Total contradictions: 19
- Total unique contributions: 22
- Total shared assumptions surfaced: 13 (UNSTATED: 4, STATED: 7, CONTRADICTED: 2)
- Taxonomy coverage: L1 13, L2 28, L3 55 (every category in the debate gate has rows)
- Highest-severity items: S: none High. C-001, C-003, C-004, C-007, C-008, C-019. X-001, X-004, X-006, X-007, X-008, X-010, X-012, X-014. U (High value): U-001, U-002, U-012, U-016, U-018. A (High): A-001, A-005, A-006.
- Fact-check verdicts against the code: Variant A is wrong on X-012 (a pin that does not exist; misses the 5479 pin) and X-014 (98 lines, not 99), and short of the contract's release guards (X-006); A is right on X-013. Variant B is wrong on X-007 (unpaged list against a 100-row page) and X-010 (case of a pinned phrase), and its 471 edit breaks a pin (X-013). Variant C's code claims checked out (e.g. `issue.handback: none` on unclear outcomes, `refs/result.md:46`), but it has an internal requirement-against-constraint conflict (X-015).
- Similarity check: variants are not substantially identical (well over 10% of comparable items differ); the debate should proceed.
