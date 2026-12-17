# Round 1 advocate statement: Variant B (refactorer)

Paths below are under /home/coder/workspaces/worktrees/IronClaude/issue-1209. "WC" is `src/superclaude/core/WORKER-CONTRACT.md`; "settle.sh" is `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`.

## Position summary

Variant B is the smallest transformation that moves the release into closeout: one new subcommand with flag-only inputs, no new public closeout flag, `check` and `cmd_task` behaviour left as they are, and the smallest closed token set. It has real defects (an unpaged `worker-list`, a missing TASK gate, a case slip in its O9 text, a 471 edit that breaks a pin); each is a local fix inside B's own shape, whereas the alternatives' extra machinery (A's new public flag, C's receipt-as-flag interface and split task write) adds surface that this change does not need.

## Steelman

### Variant A

The strongest version of A: it puts every decision where the code already is. The script reads the `ISSUE`, `TASK` and `AUDIT` lines on stdin and decides "done" through one helper, so the rule cannot drift from the skill's prose (A FR-1, FR-3). It gives an exact Orca call sequence (run-current, paged worker-list with a 10-page cap, release once, read back) so nothing is left to the implementer (A FR-4). It leaves `cmd_task` untouched, which is the lowest-risk path for a tested function (A FR-5). It has the only closed-token table (A FR-2) and the only YAML snippet for `templates/result.md`. It is the only variant that names the D2 versus Not-done result tension (`WORKER-CONTRACT.md:459` sends the hand-back to the live agent in that terminal) and tells the pull request to hand it to the owner, not settle it silently (A Risks). And `--keep-terminal` is the only mechanism that lets the coordinator tell closeout about an open round that lives only in its run note.

What it gets right that B does not: paging, the TASK gate (seed Success criteria: "an escalated item ... no terminal is released"), the `--keep-terminal` signal, the D2 tension, `cmd_task` untouched, and the 471 / 456 call (X-013).

### Variant C

The strongest version of C: it is the most safety-complete. It treats release as irreversible and attests every precondition: a three-state hand-back flag (`clear`/`pending`/`unknown`, unknown keeps) with the correct warning that `issue.handback: none` is also printed on unclear outcomes (`refs/result.md:46`); a releasable-row predicate that carries the full contract test (bound Run, settled, `reclaimable`, `nextAction.kind=release`, no shared active or newer handle, matching WC:461); complete pagination; a reread before the mutation (WC:461 says "reads the list again, runs the release ... and reads the list again"); the terminal handle in the receipt (WC:461 makes the owner's one-line note name "the terminal handle"); codes taken from the contract's six; token-to-code mapping that matches WC:461 on `left_open` and `unclear`; and a non-atomicity rule (a failure after release is reported as such, not as kept). Its refusal to "ship an unverified default" for the Task order is a principled reading of D5.

What it gets right that B does not: the row predicate, the code mapping (X-009), the handle in the line, the three-state hand-back, the audit-not-run keep (X-018), and the already-failed Task keep.

## Strengths claimed

1. **Smallest public and test surface.** B adds no `/sc:closeout` argument (B Answers, FR-8), so `OPTION_ROWS`, the argument-hint test and the "at most 100 lines" file test at `tests/commands/test_closeout_command.py` stay as they are. A needs four-argument edits in three places plus a coordinator duty to pass `--keep-terminal` (A FR-7); C also rejects a new public flag ("No new public closeout flags"). B also keeps the header contract line `settle.sh:39` ("no stdin read except in check") true, because B reads no stdin; A must rewrite it.
2. **Flags-only inputs follow the existing precedent.** `cmd_task` already takes `--issue-done` from the skill (`SKILL.md:65`, `settle.sh:1186`); B's `--issue-done` and `--handback-open` use the same shape and the same `once`/`need_value` helpers (`settle.sh:72-82`). C's `--issue-result LINE --task-result LINE --audit-result LINE` puts whole script lines inside shell arguments and then needs "reject multiline receipts" parsing that the stdin idiom of `check` already avoids.
3. **`--match differs` is checked first**, as `refs/settle.md` section 2 and `refs/result.md` say for every step (X-016); A puts `no_dispatch` ahead of it.
4. **Zero rows or several rows keep with `identity_uncertain`** (B FR-4). WC:461 says "zero rows, or more than one for a Dispatch, release nothing and the owner is told once" and maps an uncertain identity to the `identity-uncertain` mark. A's `not_applicable why=not_found` writes no mark (A FR-2, "`not_applicable` writes no mark"), so a possibly live terminal leaves no trace.
5. **A distinct `failed` status with exit 1** (B FR-5, FR-6). `release_unknown` means Orca could not prove the terminal is still open or closed; printing it as `kept` with exit 0 (A) hides a possible half-release. The exit-1 shape is the one `task_out` already uses for an escalated line (`settle.sh:1144`) and the skill already says "A step that escalates does not stop the next one" (`SKILL.md:65`), so no flow changes. B keeps `closeout.status` untouched (B Result block).
6. **Smallest closed token set (11 kept, 2 failed) and no collision with `check`.** B puts its sentence-table rows under a `terminal` first cell, so `cmd_check`'s known-`why` set built from `issue|task|both|any` (`settle.sh:136-137`) and the 16-token pin stay untouched (B Result block). C's 23 detail tokens each need a fixed sentence, a pin and a code mapping.
7. **Fail-closed gate order with no call before the last gate.** Steps 1-4 make no `gh` and no `orca` call (B FR-3); a missing `--issue-done` always keeps. The Dispatch id is checked against `^[A-Za-z0-9_.-]+$` before it reaches `orca` (B FR-2), which stops an id such as `--run` from becoming a flag of `worker-release`; neither A nor C specifies that check.
8. **O9 edited by the "keep the pinned phrases" method** (B Contract wording). The pinned O9 tuple is at `tests/skills/test_worker_contract.py:4585-4596` and matched with `limit in bullet` (`:4619-4620`); keeping its phrases means the test edit is two added phrases, not a rewrite. B is also right on the `_PM_PHRASES` pin: `settlement_scope` pins "without asking, and tells the owner afterwards in one line per pull request" (`:5477-5481`), which B keeps and A's replaced first sentence drops (X-012).
9. **The coordinator keeps a role for the other recorded Dispatches** (B Terminal settlement edits). WC:461 says "one issue can have several recorded Dispatches (a retry that Orca starts as a new Task is one)", and closeout takes one `--dispatch`. B is the only variant that says who handles the rest.
10. **Acceptance protections that cost one line each:** a static test that `worktree_cleanup.py` never mentions `scheduled_tasks.lock`, a test that `worker-release` appears once and only inside `cmd_terminal`, and a docs sweep of `docs/designs/sc-closeout.md` and `PROVENANCE.md` (B Test plan, Risks).
11. **The Task-order swap stays a text-only change** (B FR-8): B's gate list does not read the `TASK` line, so moving step (e) before (c) loses no gate. A's gate 5 reads `TASK` and A must say "gate 5 is skipped" in the flipped order; C splits the task write.

## Weaknesses identified in other variants

1. **A: `worker-list` guards short of the contract.** A releases on `terminalState == reclaimable` alone (A FR-4 step 2). WC:461 requires "`terminalState` is `reclaimable`, `projection.nextAction.kind` is `release`, no other row on its terminal handle is active or newer" and a row of the bound Run. B has the `nextAction` check; C has all of them (X-006).
2. **A: wrong claims about the tests.** A says `settlement_scope` "loses 'the coordinator releases the terminal of every worker Dispatch' wording" as a pin (A Test plan); no test pins that text, and the real pin at `test_worker_contract.py:5479` sits in the sentence A replaces and is not mentioned (X-012, confirmed by reading `:5470-5485`). A's O9 text drops two pinned limits ("it never uses the terminal close command", "any other closeout result leaves the terminal as it is") while its plan only adds phrases (X-011). A's "99 lines today" for `closeout.md` is wrong: `wc -l` gives 98 (X-014, harmless).
3. **A: `--match differs` is gate 2, not first** (X-016), against the convention in `refs/settle.md`.
4. **A: `--keep-terminal` is a safety control that depends on the coordinator remembering it.** A admits the backstop (Orca reporting `active`) is UNVERIFIED (A Risks). A new public flag therefore buys a control whose failure mode is a released terminal in use. It also forces the "at most 100 lines" and `OPTION_ROWS` churn.
5. **A: exit 0 for every status including `release_unknown`** (A FR-2), and gate 3 folds `unclear` and `no_verdict` into `not_done`, which A then maps to `handback-open` (A Contract wording). WC:461 maps `unclear` and `no_verdict` to `not-releasable` (X-009).
6. **C: a requirement against its own constraint.** C says "Public closeout arguments remain unchanged" and also that "the caller supplies `--handback clear` only after checking its current run note". A person-run closeout or a skill fed only the public arguments has no way to see the run note (X-015). The three-state flag is good design with no defined supplier.
7. **C: heavy interface and token surface.** Five required flags carrying whole script lines, 23 detail tokens, a six-code `code` field computed inside the script (the contract's coordinator codes, a layering the script does not need), and a reread before release that duplicates the lookup read made a moment before. Most of it is correct; none of it is small, and B's lighter shape reaches the same keep decisions for the cases the seed brief lists.
8. **C: it turns an unverified fact into an implementation blocker.** "Do not ship an unverified default" (C FR-7) plus a split task preflight and final write changes `cmd_task` structurally for a Task flip that Orca's own help argues against ("Terminal state is process accounting and is reported separately from Task status", `worker-list --help`). D5 as given says: default after, move only if the throwaway release shows the flip. C also says to capture the release JSON "before writing the parser" while the spec's other text says exit zero is not success; B and A avoid the parser.
9. **C: no single ordered gate list** (S-009: "Other negative gates may return before any worker lookup"), so two implementers could order `person_kept`, `audit_pending` and `not_merged` differently.
10. **A and C on `cmd_task`.** A leaves it alone (the lowest-risk way; see Concessions). C reuses its lookup in a flipped order.

## Concessions

These are B's genuine weaknesses; the diff analysis lists the factual ones and I agree with each.

1. **X-007: B reads `worker-list` once with no paging.** `worker-list --help` returns "at most 100 local rows, newest first, by default" and says to continue with `page.nextCursor`; WC:461 says to read "to the last page". On a large Run the target row can be off page 1 and B returns `identity_uncertain`. The change is to loop on `page.nextCursor` with a cap, as A does; it is safe (fails closed) but wrong as written.
2. **X-010: B's O9 text fails its own pin.** The pin is lower case, "it never uses the terminal close command"; B writes "It never uses ..." as a new sentence, and `limit in bullet` is case-sensitive (`test_worker_contract.py:4619-4620`). B claimed to keep every pinned phrase. A one-word fix.
3. **X-013: B's 471 insertion breaks `_NEVER_SETTLEMENT`** (`test_worker_contract.py:5881-5885`: "...sub-bullet, or on the person's own order that the sub-bullet names"). A's choice to leave 456 and 471 alone is right; B should drop that edit.
4. **No TASK gate (C-005, X-019).** The seed brief says an escalated item keeps the terminal; B's D3 says it, but FR-3 has no check on the `TASK` line. A's gate 5 and C's are right. B can take the skill-passed `--task-done` flag or read stdin.
5. **Row predicate (X-006).** B has `nextAction` but not the bound-Run and "no other row on the handle is active or newer" test that WC:461 requires. C's predicate is the right one.
6. **Mapping (X-009).** B's gate 2 (`not_done`) fires before gate 3 (`handback_open`), so a `left_open` result maps to `not-releasable`, where WC:461 says `handback-open`. C's mapping matches the contract.
7. **No run-note path for an open hand-back round (C-003, X-015).** B reads only the `ISSUE` and audit lines, so a round that exists only in the coordinator's run note is invisible. A's `--keep-terminal` addresses it; I weigh the added public surface against it but concede B has a gap, narrowed by D2 (the coordinator passes `--dispatch` only after the person's yes).
8. **FR-1 is not a "pure extraction".** `task_out` exits the process (`settle.sh:1136-1146`), so the merged and Orca-run gates cannot be lifted into helpers that both steps call without return-code wrappers in `cmd_task`. A's choice, leave `cmd_task` alone and keep the gates inline in `cmd_terminal`, has lower risk. B should either do the extraction with return codes and prove the existing task tests unchanged, or drop FR-1.
9. **No terminal handle in the line (C-014).** WC:461 has the coordinator tell the owner the handle; B's line carries only the Dispatch id.
10. **Removing `worker-release` from `NEVER_IN_A_SCRIPT` entirely** (C-029) loosens `branch-landed.sh` too; A's split is right.
11. **A `no_dispatch` outcome as `kept`** is a close call with A and C's `not_applicable`; I treat it as a tie.
12. **The `left_open` plus `already_closed note=none` hole** (A-005) is shared, not B-specific.

## Shared assumptions

- **A-001: QUALIFY.** The Closeout duty passes the Dispatch id (WC:451, as A cites), so the coordinator-run path always has one. A person-run closeout without `--dispatch` ends `no_dispatch`, and then only the person's own order releases it. The spec should say so and the coordinator should report it once.
- **A-002: QUALIFY.** The gate mirrors `cmd_task` (`run-current`, `settle.sh:1197-1201`), and the worker-list is scoped to the bound Run by default (`worker-list --help`: "scoped to the Run bound to the calling terminal"). A closeout from an unbound terminal ends `kept no_orca_run`, which is fail-closed. Safe, but the spec must name who picks it up.
- **A-003: QUALIFY.** Coordinator-run closeouts reach the run note. Person-run ones reach only the person; the terminal stays kept and the person's order (WC:461, last sentences) is the way out. The coordinator mapping should not depend on seeing every result.
- **A-004: ACCEPT.** `worker-release` acts only on a settled Dispatch and "an inspectable output archive is preserved before the terminal closes, so worker-read still returns output afterwards" (`worker-release --help`); it closes the agent terminal, not the worktree or its files, so `.dev/issues/<N>/result.md` stays on disk.
- **A-005: REJECT.** The rule at `SKILL.md:65` does not catch every done closeout: an issue closed before closeout prints `ISSUE already_final how=already_closed note=none` (`settle.sh:845-856`, `issue_out already_final how=already_closed none "$extra"`), which fails the rule, while WC:461 counts `already_closed` as done. All three variants keep in that case, which is fail-closed and tolerable; whether a person-closed issue is "done" is an owner question, not a script decision. The claim "this rule is complete" is false and should be recorded as a known keep.
- **A-006: REJECT.** D2 (the coordinator releases a kept terminal "before a hand-back round") collides with the Not-done result duty (WC:459), which sends the hand-back instruction through `send` and the idle-prompt probe to the agent in that same terminal. B stated only the keep side (B Risks) and wrote D2 as given; A's choice to name the tension and hand it to the owner is the right handling, and B should adopt it.
- **A-007: ACCEPT.** `commands/closeout.md:19` says it is for a person or the orchestrator, never a worker; WC:456 keeps it on the never-as-worker list; the help says the release closes "only the exact coordinator-owned agent terminal".
- **A-008: QUALIFY.** Only `page.nextCursor` and the filter names appear in the help; `dispatchId`, `terminalState` and `projection.nextAction.kind` come from WC:461. A wrong name fails closed (`identity_uncertain`, `not_releasable`), never to a release, and the live check must confirm them.
- **A-009: ACCEPT.** `worker-release --help`: "Idempotent: repeating the call reports already_released. Only release_unknown exits 1; retained, release_pending, and already_released exit 0."
- **A-010: QUALIFY.** That releasing removes `.claude/scheduled_tasks.lock` is unverified in all three; it stays a live check (REQ-1209005) and a surviving lock is a follow-up, never a whitelist (#881).
- **A-011: ACCEPT.** `settle.sh:138` loops over `ISSUE TASK` only, and the 16-token pin stays untouched if terminal sentences sit under their own first cell.
- **A-012: ACCEPT.** The help says "settled (succeeded or failed) worker"; closeout runs after the worker is done. Note a failed Dispatch is also settled, which is why C's already-failed Task keep is worth adding.
- **A-013: QUALIFY.** The help ("reported separately from Task status; a completed Task can still own a live terminal") points to no flip, but D5 requires the throwaway check, and the default order (after the task step) is correct only until that check runs.

## Position table

| id | superior | confidence | evidence |
|---|---|---|---|
| S-001 | tie | 55 | A and B both give ids; B adds a design stance |
| S-002 | tie | 55 | granularity differs, none changes behavior |
| S-003 | B | 60 | live check is REQ-1209005, deserves its own FR |
| S-004 | tie | 55 | all cite lines; B warns to re-check |
| S-005 | A | 65 | A's one status-token table is clearest |
| S-006 | tie | 60 | format only |
| S-007 | tie | 60 | A and B both group by file and name edits |
| S-008 | tie | 55 | C shortest but ambiguous (S-009) |
| S-009 | A | 60 | one numbered gate list plus Orca sequence; C has none |
| S-010 | A | 65 | A gives the YAML snippet for the template |
| C-001 | B | 60 | flag-only follows `--issue-done` precedent, keeps `settle.sh:39` true |
| C-002 | tie | 55 | script-held (A, C) versus flag precedent (B), both fail closed |
| C-003 | C | 60 | three-state attestation; `refs/result.md:46` warns none is ambiguous |
| C-004 | B | 55 | no new flag; A's `--keep-terminal` adds tests and a coordinator duty |
| C-005 | A | 60 | seed brief: escalated item keeps; B has no gate |
| C-006 | C | 55 | audit escalated or not run keeps; fail closed |
| C-007 | A | 65 | `worker-list --help` caps 100 rows; A pages with 10-page cap |
| C-008 | C | 70 | WC:461 lists all row conditions; C carries them |
| C-009 | C | 55 | WC:461 reads, reads again, releases, reads again |
| C-010 | B | 65 | WC:461 zero rows release nothing and mark; A writes no mark |
| C-011 | tie | 55 | not_applicable versus kept; both leave it to the person |
| C-012 | B | 55 | `failed` separates unknown release from kept |
| C-013 | B | 60 | exit 1 mirrors `task_out` escalated at `settle.sh:1144` |
| C-014 | C | 60 | WC:461 owner note names terminal handle |
| C-015 | B | 60 | 13 tokens versus 17 or 23; fewer sentences and pins |
| C-016 | tie | 50 | key sets differ; no behavior change |
| C-017 | A | 60 | handles `SETTLE_FAIL` as `not_reached`, like items |
| C-018 | C | 65 | WC:461 maps `left_open` to `handback-open`, rest `not-releasable` |
| C-019 | B | 60 | D5: default after, swap only on observed flip; text-only |
| C-020 | A | 55 | `cmd_task` untouched; `task_out` exits so B's extraction is not pure |
| C-021 | tie | 55 | wording differs, same rule |
| C-022 | B | 60 | keeping pinned phrases shrinks test edits (case slip aside) |
| C-023 | A | 70 | `_NEVER_SETTLEMENT` pin at test_worker_contract.py:5881 breaks under B |
| C-024 | A | 55 | A's narrowed first sentence and mapping is cleaner than insert |
| C-025 | B | 55 | WC:461: several Dispatches per issue; edge of D1 wording |
| C-026 | A | 65 | surfaces D2 versus WC:459 tension to the owner |
| C-027 | C | 55 | lock refusal shown before; separates other archive guards |
| C-028 | tie | 55 | each adds tests the others lack |
| C-029 | A | 60 | split keeps `worker-release` forbidden in `branch-landed.sh` |
| C-030 | tie | 65 | A and B skip parsing; help lacks field names |
| C-031 | B | 65 | id regex stops flag-like ids reaching `orca` |
| C-032 | tie | 65 | B and C check it first; A breaks the convention |
| X-001 | B | 55 | no new public flag; accepts run-note gap |
| X-002 | tie | 55 | not_applicable versus kept; both no release |
| X-003 | B | 65 | WC:461 zero rows release nothing and owner told |
| X-004 | B | 55 | unknown release must not read as kept |
| X-005 | B | 60 | stopped means no step ran; null matches item fields |
| X-006 | C | 70 | WC:461 row conditions; A lacks nextAction and handle test |
| X-007 | A | 65 | help: 100 rows per page; B's single read is wrong |
| X-008 | B | 55 | D5 default after; swap needs no script change |
| X-009 | C | 65 | WC:461 mapping; B and A each misroute a case |
| X-010 | B | 55 | one-case slip; A's O9 drops two pins |
| X-011 | B | 60 | A's O9 loses pinned limits, plan adds only phrases |
| X-012 | B | 80 | test_worker_contract.py:5477-5481 pins "without asking" phrase |
| X-013 | A | 80 | test_worker_contract.py:5881-5885 pin; A leaves 471 alone |
| X-014 | tie | 80 | `wc -l` closeout.md is 98; no effect |
| X-015 | A | 55 | `--keep-terminal` gives a supplier; C has none |
| X-016 | B | 70 | `refs/settle.md`: match differs first; A breaks it |
| X-017 | tie | 65 | A and B skip parsing the release answer |
| X-018 | C | 60 | audit escalated or not run keeps; fail closed |
| X-019 | C | 55 | help: failed is settled; failed Task is no done proof |
| A-001 | none | 60 | closeout duty passes dispatch; person-run has no owner |
| A-002 | none | 60 | unbound terminal ends kept; fail closed |
| A-003 | none | 55 | person-run results do not reach the run note |
| A-004 | none | 70 | help: archive preserved, files stay on disk |
| A-005 | none | 75 | settle.sh:845-856 prints `already_closed note=none` |
| A-006 | none | 75 | WC:459 sends hand-back to the live agent |
| A-007 | none | 80 | closeout.md:19 and WC:456 say never a worker |
| A-008 | none | 65 | field names from WC:461; fail closed |
| A-009 | none | 85 | help states idempotent, only release_unknown exits 1 |
| A-010 | none | 55 | lock removal unverified; live check only |
| A-011 | none | 80 | settle.sh:138 loops ISSUE TASK only |
| A-012 | none | 70 | help: settled succeeded or failed worker |
| A-013 | none | 60 | help says separate from Task; D5 check required |
