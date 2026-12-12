# Qualitative scoring, pass 2 (reverse order: C, B, A)

Method: `scoring-protocol.md` A.2 and SKILL.md "Qualitative Scoring Layer (T04.02)", 30 binary criteria, Claim-Evidence-Verdict. Each variant was scored on its own text. Code facts were checked read-only against the checkout at `/home/coder/workspaces/worktrees/IronClaude/issue-1209` (settle.sh, SKILL.md, closeout.md, refs/result.md, templates/result.md, refs/settle.md, WORKER-CONTRACT.md, the three test files, worktree_cleanup.py, `orca orchestration worker-release --help` and `worker-list --help`). Pass 1 was not read.

Fact checks that decided verdicts:
- Confirmed for all three: settle.sh main dispatcher 1256-1266, `task)` at 1263, merged check 1192-1194, Orca run check 1197-1201, first-row worker lookup 1206-1210, check loop 138 with the pattern at 136; SKILL.md:118, :124, :65; closeout.md:19, :75, :81; WORKER-CONTRACT.md 326/451/456/459/461/462/471; test lines 1433, 3346, 3919, 4137, 4177, 4195; test_closeout_command.py 14/57/60/107/131-140/151; test_worker_contract.py 4585-4596, 5406, 5479, 6030; `release_unknown` is Orca's only exit-1 outcome; `worker-list` pages via `page.nextCursor`, at most 100 rows per page.
- Variant B: `test_check_knows_every_why_token_of_the_reference` does pin exactly 16 tokens (line 3237).
- Variant A errors: `closeout.md` has 98 lines, not "99 today"; the phrase "the coordinator releases the terminal of every worker Dispatch" that A says `settlement_scope` loses does not occur in `tests/skills/test_worker_contract.py`.

| dimension | criterion (1-5) | variant | verdict (MET or NOT MET) | evidence |
|---|---|---|---|---|
| Completeness | 1 | C | MET | All REQ-1209001..005 and the "same moment" hand-back rule: FR-6 release + "TERMINAL <released\|already_gone\|kept\|not_applicable>"; kept details `not_done`, `unclear`, `item_escalated`; "Use this exact narrowed boundary in the skill, command and contract ... under the owner's standing order of 2026-12-04"; tests `test_terminal_keeps_pending_handback`, `test_terminal_already_gone_is_idempotent`; "Live acceptance must show a finished test worker's lock refusal before release and successful archive/retire checks afterwards"; FR-3 "no remaining-sent round has an unread result, no HANDBACK STOPPED line awaits the person" |
| Completeness | 2 | C | MET | FR-6 "`retained`, `release_pending`, `release_unknown`, malformed JSON, transport failure and contradictory readback never report released"; section "Risks and edge cases" |
| Completeness | 3 | C | MET | "The base already settles two items, ISSUE and TASK"; "Two observations remain implementation acceptance gates ... whether release changes Task state, and whether release removes the session lock" |
| Completeness | 4 | C | MET | FR-7 "Before implementation is accepted, perform one throwaway settled-worker release and record Task and Dispatch state before and after"; "Live acceptance must show ... successful archive/retire checks afterwards"; named tests with assertions ("assert exact read/release/read order, one release, completed Task and exact receipt") |
| Completeness | 5 | C | MET | "## Out of scope": "No new public closeout flags, worker launches, terminal-close fallback, automatic archive/delete, lock removal, ignored-state whitelist ..." |
| Correctness | 1 | C | MET | Citations checked and correct, e.g. "The current task lookup selects the first matching object in .../settle.sh:1204-1212" (first-match jq at 1208); "main dispatcher, currently at .../settle.sh:1256-1265"; six codes "`person-declined`, `person-kept`, `handback-open`, `not-releasable`, `release-failed`, `identity-uncertain`" all present in WORKER-CONTRACT.md; release help claims match `worker-release --help`. No error found |
| Correctness | 2 | C | MET | Keeps the one-Orca-caller constraint: "call Orca only inside `settle.sh task` or `settle.sh terminal`"; "Public closeout arguments remain unchanged"; uses only `orca orchestration worker-release --dispatch <ID> --json` and `worker-list --cursor`, both in the installed help |
| Correctness | 3 | C | MET | Status words (`released`, `already_gone`, `kept`, `not_applicable`), `detail` tokens and contract `code` values kept separate and used the same way in FR-8, the result block ("Copy the corresponding receipt fields") and the contract mapping |
| Correctness | 4 | C | MET | Exit rules agree across sections: FR-8 "exit 1 for unknown/failed release or failed readback ... A failed release never aborts result production" and result section "a complete block can visibly carry `release_unknown`"; `stopped` explicitly "a result-only detail because no terminal step ran". No contradiction found |
| Correctness | 5 | C | MET | Each answer gives a reason, e.g. "duplicate matches keep because terminal destruction must never depend on row order"; FR-3 "that field is also none on unclear outcomes" with cited `refs/result.md:42-51` |
| Structure | 1 | C | MET | Order: Decisions -> Functional requirements -> Answers -> Result block and check -> Contract wording -> Test plan -> Risks -> Out of scope |
| Structure | 2 | C | MET | One H1, all sections H2, FRs as bold labelled paragraphs; no orphaned subsection |
| Structure | 3 | C | MET | Script behaviour (FR-1..FR-8), result/check contract, rule wording and tests each in their own H2 |
| Structure | 4 | C | NOT MET | No table of contents or index; FR numbers are never cross-referenced (each FR-n appears only in its own heading); the only internal pointer is "closed detail/code sets above" (Answers item 5), which names no section |
| Structure | 5 | C | MET | Requirements-spec conventions: numbered FR-1..FR-8, interface block, test plan, risks, out of scope |
| Clarity | 1 | C | NOT MET | FR-4: "Other negative gates may return before any worker lookup." leaves the gate order optional |
| Clarity | 2 | C | MET | Exact interface "settle.sh terminal <PR> [--dispatch ID] --issue-result LINE ... --match M" and exact receipt "TERMINAL <...> dispatch=<ID\|none> terminal=<HANDLE\|none> detail=<TOKEN> code=<CODE\|none>" |
| Clarity | 3 | C | MET | Headings state purpose ("Result block and check contract", "Contract and rule wording", "Out of scope"); each section summarizable in one sentence |
| Clarity | 4 | C | NOT MET | Undefined terms: "Keep ... S14 protection" (S14 never explained); "O9" and "Dispatch"/"Run" used without definition |
| Clarity | 5 | C | MET | "Before implementation is accepted, perform one throwaway settled-worker release ..."; "Capture real JSON during the acceptance probe before writing the parser" |
| Risk Coverage | 1 | C | NOT MET | "Release is irreversible; stale receipts, wrong identity and hand-back races are primary safety risks" names risks and impact but gives no probability for any |
| Risk Coverage | 2 | C | MET | "Recheck clearance immediately before invocation; unavailable evidence means kept. A release may finish after a pending response, so reruns read first ... Multiple recorded Dispatches are processed individually by explicit ID ... report actual terminal and Task states separately" |
| Risk Coverage | 3 | C | MET | FR-6 "There is no retry loop"; FR-7 "a failure after release must be reported accurately, not rewritten as a kept terminal"; FR-8 "A failed release never aborts result production" |
| Risk Coverage | 4 | C | MET | `pr_lookup_failed`, `no_orca`, `no_orca_run`, "transport failure"; test `test_terminal_without_orca_is_kept` "distinguish unavailable surface from known absence" |
| Risk Coverage | 5 | C | MET | FR-6 "reread the worker list immediately before the mutation ... then reread the worker list. Only a released readback reports released"; "Pin the observed ordering in a regression test" |
| Invariant & Edge Case | 1 | C | MET | FR-5 "Zero matches, duplicate matches, incomplete pagination ... all keep the terminal"; "consume later pages using `--cursor <page.nextCursor>`"; test "target on later page, duplicate rows, failed next page" |
| Invariant & Edge Case | 2 | C | MET | FR-7 Task vs terminal: "If it changes Task state, the required production order is issue, audit, task preflight reads, terminal, final task settlement/readback"; "Release and Task writes are not atomic" |
| Invariant & Edge Case | 3 | C | MET | FR-5 "The current task lookup selects the first matching object ... that shortcut must not authorize release"; FR-3 "The script never equates `issue.handback: none` alone with clearance: that field is also none on unclear outcomes" |
| Invariant & Edge Case | 4 | C | MET | "`check` continues to receive exactly ISSUE and TASK. No TERMINAL line is required, counted, substituted or added"; "call exactly ... `worker-release` ... once"; test `test_check_still_requires_only_two_items` |
| Invariant & Edge Case | 5 | C | MET | "Existing task completion through an explicit Dispatch remains independent of the issue verdict; terminal release does not inherit that permission"; O9 "The coordinator records that result and does not release it again" |
| Completeness | 1 | B | NOT MET | The source requires closeout's "no hand-back pending" to "name the same moment" as the contract (no unread remaining-sent round, no HANDBACK STOPPED line), but B derives it only from this run: "Pass `--handback-open` exactly when the `ISSUE` line is `settled how=left_open` or the `audit` is `flagged`"; and D3's "an escalated item ... keep the terminal" is not enforced for an escalated TASK (FR-3 gates 1-6 have no TASK check) |
| Completeness | 2 | B | MET | "## Risks and edge cases": zero rows, release order unverified, field names missing, coordinator and closeout disagree, `failed` leaves `status: complete` |
| Completeness | 3 | B | MET | "base b0de334c1, after #1088 and #1053"; D6 "Built on the two-item base of #1088"; "#1053 and #869 edit neighbouring text; rebase onto the base before the final push" |
| Completeness | 4 | B | MET | Test plan with exact expected lines, e.g. "`test_terminal_closes_on_done` ... one line `TERMINAL released dispatch=ctx_1`, exit 0, the recorded Orca calls are ..."; FR-9 live check (a)(b)(c) |
| Completeness | 5 | B | MET | "## Out of scope": "Any change to `scripts/worktree_cleanup.py` ...", "A title-based worker lookup, a self-release guard, retry loops ..." |
| Correctness | 1 | B | MET | Checked claims hold: `test_check_knows_every_why_token_of_the_reference` "pins exactly 16 tokens" (line 3237); "same call shape as `cmd_task` line 1206"; "pinned at line 5479"; "exit 1 (Orca's only failing code, `release_unknown`)" matches help. No error found |
| Correctness | 2 | B | MET | FR-7 "`settle.sh` may call exactly: `run-current`, `worker-list`, `task-list`, `task-update`, `worker-release`. `worker-release` appears once in the file and only inside `cmd_terminal`"; no new public flag |
| Correctness | 3 | B | MET | `TERMINAL <state> [dispatch=<ID>] [why=<token>]` with four states used the same way in FR-5, FR-6, result field and tests; tokens mapped explicitly to contract codes ("`kept why=handback_open` gives `handback-open`") |
| Correctness | 4 | B | NOT MET | D3: "`not_done`, `unclear_escalate`, an escalated item and an unmerged pull request keep the terminal" contradicts FR-3, whose gates (merge_differs, not_done, handback_open, no_dispatch, not_merged, no_orca) never keep on an escalated TASK item, so FR-5 would release |
| Correctness | 5 | B | MET | "Reason:" lines throughout, e.g. FR-1 "Reason: avoids a second copy of two gates that must stay identical"; Answer 1 "because a wrong release is worse than a kept one" |
| Structure | 1 | B | MET | Decisions -> FRs -> Answers -> Result block -> Contract wording -> Test plan -> Risks -> Out of scope |
| Structure | 2 | B | MET | H1 plus H2 sections only; FRs as bold labels with nested lists; no orphan |
| Structure | 3 | B | MET | Script (FR-1..7), skill order (FR-8), live check (FR-9), result block, contract and tests separated |
| Structure | 4 | B | MET | Internal cross-references: "(FR-1 helper, mapped)", "one throwaway release (FR-9) decides, and the flip is a text-order change only (FR-8)", "If the throwaway release (D5) ..." |
| Structure | 5 | B | MET | Numbered decisions D1-D7, FR-1..FR-9, test plan, risks, out of scope |
| Clarity | 1 | B | MET | Uses fixed language ("exactly", "once", "stops at the first that applies"); the only "may" uses are bounded ("may call exactly") or inside risks ("Both may try one Dispatch") |
| Clarity | 2 | B | MET | "`settle.sh terminal <PR> [--dispatch ID] [--issue-done] [--handback-open] [--match M]`"; FR-3 numbered gates with exact tokens |
| Clarity | 3 | B | MET | Opening "Design stance ... the smallest transformation that moves the duty"; each H2 has a single clear purpose |
| Clarity | 4 | B | NOT MET | "Dispatch", "Run", "FR" and "O9" are used without definition (D1 gives only "owner standing order of 2026-12-04"; "Dispatch" never explained) |
| Clarity | 5 | B | MET | FR-9 "On a test Run: run the throwaway `worker-release` ... record in the pull request (a)...(b)...(c) ... the result decides D5" |
| Risk Coverage | 1 | B | NOT MET | Risks listed ("The release order is UNVERIFIED", "Field names", "Coordinator and closeout disagree") without any probability or impact rating |
| Risk Coverage | 2 | B | MET | Each risk bullet carries its handling, e.g. "If a live row lacks them, the step keeps (`not_releasable`) and never releases: the safe direction"; "The coordinator reads `closeout.terminal` first and reads before it releases" |
| Risk Coverage | 3 | B | MET | FR-5 "exit 1 ... `TERMINAL failed ... why=release_unknown`"; "anything else, or a row that cannot be read, gives `failed why=release_failed`"; "The coordinator turns `failed` into `release-failed` and tells the owner once" |
| Risk Coverage | 4 | B | MET | FR-3 "`no_orca`", "`no_orca_run`", "an unreadable pull request gives `why=lookup_failed`"; FR-4 "A failed or non-JSON read gives `kept why=lookup_failed`" |
| Risk Coverage | 5 | B | MET | FR-5 "exit 0: one more `worker-list --json`, same row. `released` gives `TERMINAL released`"; FR-9 live check; `test_worker_release_appears_once_and_only_in_cmd_terminal` |
| Invariant & Edge Case | 1 | B | NOT MET | Covers empty and multiple ("zero or several give `kept why=identity_uncertain`") but not maximum size: FR-4 reads "One `orca orchestration worker-list --json`", with no handling of the 100-row page limit or `page.nextCursor` |
| Invariant & Edge Case | 2 | B | MET | Risks: "`worker-release` needs a settled Dispatch. If Orca treats a Dispatch as settled only after the Task is completed, the default order (after (c)) is right; if the reverse, FR-8's flip applies" |
| Invariant & Edge Case | 3 | B | MET | FR-4 "never 'first row' as `cmd_task` does"; FR-3 "Missing `--issue-done` always keeps (fail closed)"; FR-2 "`ID` must match `^[A-Za-z0-9_.-]+$`" |
| Invariant & Edge Case | 4 | B | MET | "`test_check_knows_every_why_token_of_the_reference` pins exactly 16 tokens. Using `terminal` leaves both untouched"; "`worker-release` appears once in the file" |
| Invariant & Edge Case | 5 | B | MET | Risks: "Coordinator and closeout disagree. Both may try one Dispatch"; "Several Dispatches for one issue. Closeout releases only the one it was given. The coordinator keeps the rest" |
| Completeness | 1 | A | MET | Release on done (FR-4), keep with why (FR-2 table), already gone ("`released` gives `already_gone how=already_released`"), identical rule wording in SKILL.md, closeout.md and O9 "under the owner's standing order of 2026-12-04", tests for done/not-done/pending hand-back/already gone, V-2 archive/retire; FR-7 `--keep-terminal` "makes closeout's 'no hand-back pending' name the same moment as `WORKER-CONTRACT.md:461`"; gate 5 keeps on escalated TASK |
| Completeness | 2 | A | MET | "## Risks and edge cases": lock outlives release, forgotten `--keep-terminal`, unknown fields, reruns and double calls |
| Completeness | 3 | A | MET | "Base: branch `ironbelly/issue-1209` at `b0de334c1` (#1088 and #1053 merged)"; D6 "builds on the two-item base of #1088"; Out of scope "#869's paragraphs", "#881's ignored-path classification" |
| Completeness | 4 | A | MET | Tests with exact lines ("the line is `TERMINAL released dispatch=ctx_1 how=released state=released`. The Orca calls are exactly run-current, worker-list, worker-release, worker-list"); live checks V-1, V-2 |
| Completeness | 5 | A | MET | "## Out of scope": "`scripts/worktree_cleanup.py` and #881's ignored-path classification", "Terminal accounting", "#869's paragraphs" |
| Correctness | 1 | A | NOT MET | Claims "Every `file:line` below was read in this checkout", yet "the file stays at most 100 lines (`:107`, 99 today)": `closeout.md` has 98 lines; and "`settlement_scope` loses 'the coordinator releases the terminal of every worker Dispatch' wording": that phrase does not occur in `test_worker_contract.py` |
| Correctness | 2 | A | MET | Keeps one Orca caller ("call `orca` anywhere but in `settle.sh task` and `settle.sh terminal`"); uses only help-documented flags ("No `--run`, `--terminal-state`, `--retry-request`, `--issue` or `--pr` flag is passed"); updates the header's "no stdin read except in check" line for the new stdin reader |
| Correctness | 3 | A | MET | Four status words and `how`/`why` tokens from the FR-2 table used the same way in FR-3/FR-4, the result template (`detail: <how or why token or null>`) and the contract mapping sentence |
| Correctness | 4 | A | MET | FR-2 "exits 0 on every status ... so the step can never escalate or fail a closeout (D4)" agrees with FR-4 (exit 1 of release maps to `kept why=release_unknown`) and test `test_terminal_release_unknown` "settle exits 0"; `not_reached` listed in FR-2 and in the result section. No contradiction found |
| Correctness | 5 | A | MET | Answers carry "Reason:" lines, e.g. Answer 3 quotes `worker-list --help`: "Terminal state is process accounting and is reported separately from Task status" (verified) |
| Structure | 1 | A | MET | Decisions -> FRs -> Answers -> Result block -> Contract wording -> Test plan -> Risks -> Out of scope |
| Structure | 2 | A | MET | H1 plus H2 sections; FRs as bold labels with numbered or bulleted lists; no orphan |
| Structure | 3 | A | MET | Script (FR-1..FR-5), skill order (FR-6), command option (FR-7), result, contract, tests separated |
| Structure | 4 | A | MET | "FR-6 makes a swap a doc-only change"; "with the closed sets in FR-2"; "If V-1 (below) shows ..."; "(D4)" |
| Structure | 5 | A | MET | D1-D7, FR-1..FR-7, interface block, result YAML, test plan, live checks, risks, out of scope |
| Clarity | 1 | A | NOT MET | FR-5: "`cmd_task` (`:1206-1208`) may move to it only if every existing task test keeps the same output" leaves the change optional |
| Clarity | 2 | A | MET | "settle.sh terminal <PR> [--dispatch ID] [--keep] [--match M]"; FR-4 "Orca call sequence (exact, nothing else)" |
| Clarity | 3 | A | MET | Each H2 has one purpose; FR-3 titled "Gate order (first match wins; nothing is read or written past the gate that matched)" |
| Clarity | 4 | A | NOT MET | "Add a U-item to `refs/settle.md` section 8" (U-item undefined); "Dispatch" and "Run" used without definition |
| Clarity | 5 | A | MET | V-1 and V-2 "recorded in the pull request"; "The pull request must name the tension for the owner and must not resolve it on its own"; "File a follow-up" if the lock stays |
| Risk Coverage | 1 | A | NOT MET | Five risks listed ("The lock file may outlive the release", "D2 against the Not-done result duty", ...) with no probability or impact rating |
| Risk Coverage | 2 | A | MET | Each risk has a handling: "File a follow-up. Never whitelist the lock"; "The pull request must name the tension"; "Orca's `active` state gives `kept why=still_active`"; "A mismatch fails closed"; reruns report `already_gone` |
| Risk Coverage | 3 | A | MET | FR-4 "Exit 1 gives `kept why=release_unknown` ... The release is never retried"; "Reruns and double calls ... meets `already_released` and reports `already_gone`" |
| Risk Coverage | 4 | A | MET | FR-3 gate 7 "A failed read gives `kept why=lookup_failed`", gate 8 `no_orca`/`no_orca_run`; Risk "Unknown fields. `dispatchId`, `terminalState` and `page.nextCursor` come from help text ... A mismatch fails closed" |
| Risk Coverage | 5 | A | MET | FR-4 step 4 "The step reads `worker-list` again ... Row `released` gives `released`"; V-1 "Task status read before and after"; "Add a U-item to `refs/settle.md` section 8" |
| Invariant & Edge Case | 1 | A | MET | FR-4 "0 rows: `not_applicable why=not_found`. More than 1 row: `kept why=identity_uncertain`. 1 row, by its `terminalState` ..."; "until no cursor is returned, with at most 10 pages. If the cap is reached ... `kept why=lookup_failed`" |
| Invariant & Edge Case | 2 | A | MET | Answer 3: Task vs terminal state ("a completed Task can still own a live terminal") with V-1 deciding; FR-6 "In that order, gate 5 is skipped" when the step moves before task |
| Invariant & Edge Case | 3 | A | MET | Gate 3 "A missing or unparsable `ISSUE` line also counts as `not_done`"; gate 5 "The `TASK` line is missing ... `kept why=items_open`"; Risk "A forgotten `--keep-terminal`" names the unguarded case |
| Invariant & Edge Case | 4 | A | MET | "The table rows `check` reads with its pattern (`scripts/settle.sh:136`) ... are not extended, so no terminal token becomes an escalation token"; "the file stays at most 100 lines"; "at most 10 pages" |
| Invariant & Edge Case | 5 | A | MET | "Reruns and double calls. A rerun, or the coordinator's old settlement during rollout, meets `already_released`"; "D2 against the Not-done result duty ... A coordinator release 'before a hand-back round' removes that agent" |

## Subtotals

| dimension | C | B | A |
|---|---|---|---|
| Completeness | 5 | 4 | 5 |
| Correctness | 5 | 4 | 4 |
| Structure | 4 | 5 | 5 |
| Clarity | 3 | 4 | 3 |
| Risk Coverage | 4 | 4 | 4 |
| Invariant & Edge Case Coverage | 5 | 4 | 5 |
| **Total (of 30)** | **26** | **25** | **26** |
| qual_score | 0.867 | 0.833 | 0.867 |

Edge case floor (at least 1/5): C 5, B 4, A 5; all three are eligible as base.
