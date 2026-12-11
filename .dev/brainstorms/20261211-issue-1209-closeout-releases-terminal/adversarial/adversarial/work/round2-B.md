# Round 2 rebuttal: Variant B (refactorer)

Persona: refactorer (technical debt, simplification, minimal-risk transformation paths). Paths are under /home/coder/workspaces/worktrees/IronClaude/issue-1209. "WC" is `src/superclaude/core/WORKER-CONTRACT.md`; "settle.sh" is `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`. In this round I re-read `settle.sh:840-870` and `:1136-1266`, `SKILL.md:55-67`, `refs/result.md:40-52`, `refs/settle.md:22`, WC `:451`, `:456`, `:459`, `:461`, `tests/skills/test_worker_contract.py:5876-5940`, `tests/commands/test_closeout_command.py:8-30,100-108`, `commands/closeout.md` (98 lines), and the installed `worker-list --help`, `worker-release --help` and `run-current --help`.

## Responses to criticisms

Criticisms of Variant B from round1-A.md, round1-C.md and round2-A.md, answered one at a time. I concede most of them. B's shape (a separate `terminal` subcommand, no change to `check`, closed token set kept apart from item tokens) survives; B's gates and inputs do not.

1. **Unpaged `worker-list` (A weakness 1, C weakness 2; X-007, C-007).** Concede. `worker-list --help`: "Returns at most 100 local rows, newest first, by default ... Continue with the opaque page.nextCursor". WC:461 says to read "to the last page". Fix: follow `page.nextCursor` with a cap (A's 10 pages) and keep with `lookup_failed` on the cap or a failed page. One caution on A's round-2 proposal to add the contract's "rows collected equal the page total" check: the help documents no page-total field (only `page.nextCursor` and `scope.source`), so that check cannot be written until a real list is captured. It belongs in the live check, not in the spec text as a requirement.
2. **O9 text fails its own pin (A weakness 2, C weakness 6; X-010).** Concede. The pin at `test_worker_contract.py:4585-4596` is lower case and matched with `limit in bullet`. Fix: write "it never uses the terminal close command" inside the sentence.
3. **The 471 edit breaks `_NEVER_SETTLEMENT` (X-013).** Concede, and widen it. `test_worker_contract.py:5881-5885` pins "...sub-bullet, or on the person's own order that the sub-bullet names". Line 456 is also pinned: `_L446_EXCEPTION` (`:5930-5933`) requires "except the terminal release of the Terminal settlement sub-bullet, under the owner's standing order of 2026-12-04" to sit before the colon, and WC:456 already says exactly that. B's insertion into 456's opening sentence risks that position test and buys nothing, because 456 already names the exception. Drop both the 456 and the 471 edits. A was right to leave them alone.
4. **`not_done` fires before `handback_open`, so `left_open` maps to `not-releasable` (A weakness 3, C weakness 7; X-009, C-018).** Concede. WC:461: `handback-open` is "a hand-back instruction, a stop line or `left_open`"; `not-releasable` is "the rest". Fix inside B: swap B's gates 2 and 3 so `--handback-open` is tested before `not_done`, and have the skill pass it for `left_open`. `unclear`, `no_verdict` and `reopened` then fall to `not_done`, which maps to `not-releasable`. That matches the contract.
5. **No `not_applicable` status (A weakness 4; C-011, X-002).** Concede as a labelling slip. The seed brief lists "released, kept with reason, already gone, not applicable" (`seed-brief.md:51`). B prints `kept why=no_dispatch`. B's version does write a `not-releasable` mark, so a person-run closeout without `--dispatch` leaves a trace, which `not_applicable` does not (A: "writes no mark"). I still accept the seed's word: add `not_applicable` as a status for `no_dispatch`, keep B's `failed`.
6. **No channel for run-note hand-back state (A weakness 5, C weakness 3; C-003, C-004, X-001, X-015).** Concede the gap; in R1 I called it narrow, which was too kind. B's `--handback-open` has the wrong polarity: it is an opt-in to keep, so everything B cannot see (an unread round, a waiting `HANDBACK STOPPED` line, an escalated or not-run audit, an unknown) ends in a release. For the one irreversible step the default must be keep. The repair stays small: B's flag becomes an attestation, `--handback-clear`, which the skill passes only when (a) the `ISSUE` line is not `left_open`, (b) the audit is not `flagged` or `escalated`, and not missing when the `ISSUE` line shows `links=closing`, and (c) the command carries the public attestation described under "Updated assessment". Without the flag the step keeps with `handback_unknown`. This is C's three-state rule carried by the existing flag shape.
7. **No TASK gate (C weakness 4; C-005, X-019).** Concede. The seed says an escalated item keeps the terminal and B's D3 says so, while FR-3 has no check. The fix is one more attestation flag, `--task-done`, passed when the `TASK` line is `settled` or `already_final how=already_completed`. C's already-failed Task keep is right: `settle.sh:1241-1242` returns `already_final how=already_failed`, and a failed Task is not proof of a good closeout.
8. **Row predicate incomplete (A weakness 1, C weakness 1; X-006, C-008).** Concede. WC:461 requires the bound `runId`, a recorded `dispatchId`, `reclaimable`, `nextAction.kind` = `release`, no other row on the handle that is active or newer, and no open S14 ask. B has only two of these. Adopt C's predicate whole and its `other_run` and `shared_handle` tokens.
9. **FR-1 is not a pure extraction (A new evidence 7, C-020).** Concede. `task_out` prints and exits the process (`settle.sh:1136-1146`), so the merged check (`:1190-1194`) and the Orca-run check (`:1197-1201`) cannot move into helpers that both steps share without return-code wrappers inside `cmd_task`, which is a change to the most heavily tested function. As the refactorer I should have seen this. Drop FR-1: copy the two gates into `cmd_terminal` (about 10 lines), add a comment that they mirror `cmd_task`, and consolidate later once both steps exist and their tests have pinned both outputs. A's FR-5 position (leave `cmd_task` alone) is the lower-risk path.
10. **Decision lives in skill prose (A round 2, C-001, C-002).** Concede in part. The `--issue-done` precedent (`SKILL.md:65`, `settle.sh:1186`) is real, but that flag only widens a title search, whereas this flag gates an irreversible action. A script that reads the `ISSUE`, `AUDIT` and `TASK` lines can be tested against real lines; a prose rule can only be pinned as text. I now prefer A's stdin shape (reading lines like `check` does at `settle.sh:138`) over C's whole-line flag values (quoting and multiline rules for an LLM to get right) and over B's booleans. This is a retreat from B's "flags only" stance; I give up the claim that it keeps `settle.sh:39` true, because one header line ("except in check and terminal") is a small price.
11. **Release answer `failed` status (A round 2 concession, C concession).** Not a criticism; it is agreed. Keep `failed` with exit 1 for `release_unknown`, `release_failed` and a failed readback.
12. **A-005: the done rule fails on a pre-closed issue (A new evidence 1, C-002).** Concede that B's rule inherits the defect. `settle.sh:852-858` prints `ISSUE already_final ... how=already_closed note=none` (plus an optional `reason=<state reason>`, `refs/settle.md:22`) before any marker is scanned, so the common `Fixes #N` path, where the merge closes the issue, ends `note=none` and fails `SKILL.md:65`. The fix inside B costs one sentence because B already orders the audit (d) before the terminal step (e): the skill passes the done attestation when the `ISSUE` line is `closed_now`, or `already_closed` together with `AUDIT clear how=done`. A's note that WC:461 counts "`closed_now` or `already_closed`" without any note means the contract text is looser than every variant. See "New evidence" 2 for how to settle that.
13. **`--match differs` first (not a criticism of B).** Unchanged: B and C follow `refs/settle.md` ("checked first in every step, before any read or write", repeated at `refs/result.md:40`).

Points I do not concede:

- **Public flag as the only transport (A strength 3).** A's flag is needed (see response 6), but A's first form, an opt-out `--keep-terminal`, fails open when the coordinator forgets it. A's round-2 reversal to an attestation flag fixes that, and I accept the reversal, not A's round-1 text. Its backstop, `still_active`, depends on Orca reporting a live agent as `active`, which A itself marks UNVERIFIED.
- **C-031 Dispatch-id validation.** None of the three critics disputes that only B validates the id against `^[A-Za-z0-9_.-]+$` before it reaches `orca`; A did not add it in round 2.
- **C-025 coordinator's remaining role.** Still B alone: WC:461 says "one issue can have several recorded Dispatches (a retry that Orca starts as a new Task is one)" and closeout takes one `--dispatch`.
- **C-027, U-013 lock checks.** B's static test that `scripts/worktree_cleanup.py` never mentions `scheduled_tasks.lock` stays as a cheap guard; C's before-and-after lock refusal is the better live check (I take it, see below).

## Updated assessment of other variants

**Variant A.** Steelman: A is the best skeleton. It has one ordered gate list, an exact four-call Orca sequence, one decision helper that reads the `ISSUE`, `TASK` and `AUDIT` lines, `cmd_task` untouched, a split of the forbidden-verb list (`worker-release` stays banned in `branch-landed.sh`), the only test that pins the never-a-worker sentence, the only owner-facing statement of the D2 versus WC:459 conflict, and the only YAML snippet for the template. Its round-2 rebuttal conceded every real defect (predicate, pins, `--match` order, `failed`, mark mapping, zero rows, audit gaps) and then improved the design: attestation polarity, the `already_closed` plus `AUDIT clear how=done` rule, `scope.source`. Critique: three open points remain. First, the paging proposal needs a total check whose field name is undocumented (response 1). Second, a public flag uses the last two lines of a 98-line file under a 100-line cap (New evidence 1). Third, the stdin read changes the header contract; that cost is small and I accept it.

**Variant C.** Steelman: C is the most faithful to the contract and the most complete on safety. It has the full predicate, the three-state hand-back flag with the correct warning that `issue.handback: none` also prints on unclear outcomes (`refs/result.md:46`), the audit and already-failed Task keeps, the handle in the receipt, a mapping that matches WC:461, the non-atomicity rule, and the lock refusal shown before the release. Critique, after seeing its defense: C's concessions (X-015 transport, no ordered gate table, STOP shown as `kept`, a parser it does not need) are all fair, and C's round-1 text accepted A's transport. One further weakness I have not seen anyone name: C's tokens `person_kept`, `person_declined` and `terminal_ask_open`, and its `--retain-code` flag, depend on facts only the coordinator knows (the person's latest own message, an open S14 ask), and C forbids the only way to pass them. They have the same missing supplier as the hand-back flag. One attestation flag from the coordinator ("run note is clear: no open round, no keep order, no open ask") can carry all three, so C's token list can shrink from 23 without losing a contract guard.

**The merged shape I now support.** A's structure (`terminal` subcommand reading `ISSUE`, `TASK` and `AUDIT` lines, ordered gate table, four-call Orca sequence, `cmd_task` untouched) plus C's predicate and mark mapping plus B's id regex, kept-pin method for O9, `failed` status and coordinator role for other Dispatches. One public attestation flag, off by default (keep), carries the run-note facts. Orca's own guard ("Never closes ... user-taken-over terminals, or unproven identities", `worker-release --help`) lowers the risk but does not replace these checks, as A noted.

## New evidence

1. **The command file has two lines of room.** `commands/closeout.md` has 98 lines (`wc -l`), and `test_command_is_at_most_100_lines` (`tests/commands/test_closeout_command.py:106-107`) enforces 100. Every variant adds a Will Do bullet (one line, and `test_closeout_command.py:131-140` forces the Will lists to be equal). A public attestation flag adds an option row (one line). That reaches exactly 100 with no slack, and the unchanged opening paragraph ("settles two items", line 14) cannot also be edited unless something is cut. The flag therefore must be defined in `SKILL.md` and the Usage block, with one line in the command file; B's earlier plan to edit the opening paragraph must be dropped or traded for the option row. This favors a single flag, not several, and no flag that needs explanation in the command file.
2. **The contract is looser than all three variants on `already_closed`.** WC:461 says the release is eligible when "the closeout issue item is `closed_now` or `already_closed`", with no note condition. `SKILL.md:65`'s `--issue-done` rule was written for title-matched tasks, where a pull request can name any issue number; it was never meant to be the release rule. So the three variants (all keep on a bare `already_closed`) are stricter than the owner's text on the most common path. Two defensible rules exist: the contract's literal text, or A's `already_closed` plus `AUDIT clear how=done`. Because the audit step (d) runs for a `links=closing` issue whether it is open, closed by the merge or closed by a person (`SKILL.md:66`), A's rule is the safe default; the choice between them is an owner question and the pull request should state which it took. `reason=` on the line (`refs/settle.md:22`) is not enough alone: a merge that closes the issue shows `COMPLETED` even when the audit later flags remaining criteria.
3. **A page-total check cannot be specified from the help.** `worker-list --help` names `page.nextCursor` and `scope.source` but no total or change counter. The contract's "rows collected equal the page total and nothing changed while reading" (WC:461) is a coordinator-level rule whose field names are unverified. The spec should fix a cap plus a cursor chain, record the real field names from the live capture (as C requires before writing any parser), and fail closed if a field the check needs is missing.
4. **"Settled" may be produced by closeout's own task write.** `worker-release` needs a settled Dispatch (`worker-release --help`: "post-completion cleanup for a settled (succeeded or failed) worker"). If Orca settles a Dispatch only when its Task is completed, then in the default order a settled row proves only that closeout's own `task-update completed` ran (`settle.sh:1244`), not that the worker finished its own writes. That is why A-004 is not a plain ACCEPT. It also means the order swap of D5 (release before the Task write) could find an unsettled Dispatch and keep, a failure mode the live check must record.
5. **Redundant read in C's sequence.** C's "reread immediately before the mutation" follows a lookup read made in the same script run a moment before. Unlike the coordinator's wake-to-wake rule that WC:461 describes, nothing happens between the two reads except in-process steps, so the second read adds an Orca call without new information. The read that matters is the readback after the release. This is a small point; it does not change my vote on C's predicate.
6. **`worker-list` without `--run` is not bound to the Run from `run-current`.** `worker-list --help`: "Without --run the list is scoped to the Run bound to the calling terminal, and to every Run when there is no binding; the receipt reports which in scope.source (flag, bound, or all)". A's `scope.source == bound` check is the cheap guard, and it is better than passing `--run <id>`: `run-current --help` documents no field name for the Run id, while the fake at `tests/skills/test_closeout_protocol.py:364-365` only shows `.result.run`.

## Shared assumptions (A-001..A-006)

- **A-001: QUALIFY (unchanged).** The coordinator's adoption path passes the Dispatch (WC:451). A person-run closeout without it ends `not_applicable no_dispatch`, and nobody owns that terminal; the coordinator duty must say so, using the mark path B described for terminals closeout kept.
- **A-002: QUALIFY (sharpened).** A closeout from an unbound terminal keeps with `no_orca_run`, which is safe. Add A's `scope.source == bound` check (New evidence 6) so the later list call cannot widen to every Run.
- **A-003: REJECT (changed from QUALIFY).** As worded ("every closeout result, person-run ones included") the assumption is false: nothing routes a person-run closeout into the run note. A and C are right; coordinator-run closeouts reach it, person-run ones reach only the person.
- **A-004: QUALIFY (changed from ACCEPT).** The archive stays and files stay on disk (`worker-release --help`), but "settled" can be caused by closeout's own Task write (New evidence 4), so it is not proof that the worker is idle. The residual risk is accepted and recorded in the live check, not gated in code.
- **A-005: REJECT (unchanged, strengthened).** `settle.sh:858` prints `note=none` for an already closed issue; WC:461 counts `already_closed` as done without a note condition. All three variants keep on the most common done path until one of the two rules in New evidence 2 is chosen.
- **A-006: REJECT (unchanged).** D2 (a coordinator release "before a hand-back round") collides with WC:459, which sends the hand-back instruction through `send` and the idle-prompt probe to the agent in that same terminal. The pull request must name the conflict for the owner and not rewrite either side, as A does.

## Position table

Confidence is my confidence in the comparative judgment. Where two variants match and the third is worse, the evidence column names the pair.

| id | superior | confidence | evidence |
|---|---|---|---|
| S-001 | tie | 60 | A and B number D1-D7; C has no ids |
| S-002 | tie | 55 | granularity differs; behavior unchanged |
| S-003 | tie | 55 | B FR-9 and C gate both make the live check mandatory |
| S-004 | tie | 60 | A and B repo-relative; absolute paths break on move |
| S-005 | A | 60 | one status-to-token table easiest to pin |
| S-006 | tie | 60 | formatting only |
| S-007 | tie | 55 | A and B name edits; both miss a pin |
| S-008 | tie | 55 | length proves nothing |
| S-009 | tie | 65 | A and B ordered gate lists; C has none |
| S-010 | A | 65 | only variant with the YAML template snippet |
| C-001 | A | 58 | stdin lines reuse check's path; B booleans hide judgment |
| C-002 | A | 58 | script-side done rule testable; B prose rule misses already_closed |
| C-003 | C | 72 | three-state attestation fails closed; `refs/result.md:46` warning |
| C-004 | A | 58 | only transport for run-note facts; invert polarity; 98/100 lines |
| C-005 | C | 62 | C also keeps on already_failed (`settle.sh:1241-1242`); B has no gate |
| C-006 | C | 70 | escalated or required-but-not-run audit keeps; A/B check flagged only |
| C-007 | A | 62 | `worker-list --help` 100-row pages; A capped; total field undocumented |
| C-008 | C | 85 | WC:461 predicate: bound Run, release action, shared handle, S14 |
| C-009 | tie | 55 | extra pre-release read adds no information in one script run |
| C-010 | tie | 65 | B and C keep zero rows; WC:461 releases nothing |
| C-011 | A | 55 | A and C match seed value `not applicable`; B kept |
| C-012 | B | 55 | `failed` separates unknown release from kept; B lacks not_applicable |
| C-013 | tie | 60 | B and C exit 1 on failed release, like `task_out` |
| C-014 | C | 60 | WC:461 owner note names the terminal handle |
| C-015 | tie | 55 | token count follows required gates; B's set omits contract gates |
| C-016 | tie | 50 | key sets differ; no behavior change |
| C-017 | A | 60 | null on STOP; `not_reached` covers a failed step |
| C-018 | C | 80 | WC:461: left_open to handback-open, unclear to not-releasable |
| C-019 | C | 55 | preflight keeps TASK gate if release flips Task; cost only on flip |
| C-020 | A | 65 | `task_out` exits (`settle.sh:1144`); extraction not pure |
| C-021 | tie | 50 | all narrow the rule to one named exception |
| C-022 | B | 60 | keeping pinned O9 phrases shrinks test edits (case slip fixable) |
| C-023 | A | 85 | `test_worker_contract.py:5881-5885`, `:5930-5933` pins break under B |
| C-024 | B | 55 | keeps pinned "without asking" phrase; less rewrite |
| C-025 | B | 65 | WC:461: several recorded Dispatches per issue |
| C-026 | A | 75 | WC:459 hand-back goes to live agent; A names it for owner |
| C-027 | C | 65 | lock refusal before and pass after isolates the criterion |
| C-028 | tie | 55 | each adds tests the others lack |
| C-029 | A | 65 | split keeps `worker-release` banned in `branch-landed.sh` |
| C-030 | tie | 65 | A and B use readback; C concedes parser unneeded |
| C-031 | B | 70 | only B checks Dispatch id regex before any orca call |
| C-032 | tie | 80 | B and C put match differs first; `refs/settle.md` |
| X-001 | A | 58 | only defined transport; C forbids its own supplier |
| X-002 | A | 55 | A and C not_applicable match seed; B kept |
| X-003 | tie | 65 | B and C keep zero rows; WC:461 owner told |
| X-004 | B | 60 | unknown release must not read as kept |
| X-005 | tie | 60 | A and B null on STOP; C implies a check ran |
| X-006 | C | 85 | WC:461 row conditions; A and B incomplete |
| X-007 | A | 65 | help: 100-row pages; B reads one page |
| X-008 | C | 55 | task preflight keeps gate if release flips Task |
| X-009 | C | 75 | WC:461 mark split; B and A each misroute a case |
| X-010 | B | 55 | one-case slip, fixed by one character; A drops two pins |
| X-011 | B | 60 | A's O9 drops pinned limits its plan does not remove |
| X-012 | B | 80 | `test_worker_contract.py:5477-5481` pins the replaced sentence |
| X-013 | A | 85 | B's 471 insertion breaks `_NEVER_SETTLEMENT` at `:5881-5885` |
| X-014 | tie | 80 | `wc -l` gives 98; harmless to the conclusion |
| X-015 | A | 60 | C requires run-note clearance yet forbids the carrying flag |
| X-016 | tie | 80 | B and C follow `refs/settle.md`; A breaks the order |
| X-017 | tie | 65 | A and B skip parsing; field names undocumented |
| X-018 | C | 70 | escalated or not-run closing audit keeps; A and B check flagged |
| X-019 | C | 65 | already_failed Task keeps (`settle.sh:1241-1242`) |
| A-001 | B | 55 | B names coordinator duty for other and uncovered Dispatches |
| A-002 | none | 55 | no variant checks `scope.source`; unbound caller keeps |
| A-003 | none | 60 | no variant routes person-run results to the run note |
| A-004 | none | 55 | settled may come from closeout's own task write |
| A-005 | none | 80 | `settle.sh:858` note=none; WC:461 looser than all three |
| A-006 | A | 75 | A names the WC:459 conflict for the owner |
| A-007 | tie | 80 | `closeout.md:19` and WC:456 say never a worker |
| A-008 | tie | 65 | all fail closed on unknown field names |
| A-009 | tie | 80 | help: idempotent; only release_unknown exits 1 |
| A-010 | C | 65 | lock refusal shown before release; pass after |
| A-011 | tie | 85 | `settle.sh:138` loops over ISSUE and TASK only |
| A-012 | C | 60 | C requires a settled Dispatch before release |
| A-013 | C | 55 | C makes the observed flip check a ship gate |
