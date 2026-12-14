---
type: merged-requirements
issue: 1078
status: draft
adversarial_status: partial
adversarial_status_reason: convergence blocked by invariant findings; see invariant-probe.md
base: B
incorporated: [A, C]
---

<!-- Merge base: Variant B (blind/variant-B.md). Merge date: 2026-12-12. Merged per refactor-plan.md, changes #1 to #17. -->

# Spec: close the remaining gaps of the owner's relay decision (issue 1078)

<!-- Source: Base (original) -->
Every line cited below was read in the live worktree at HEAD 8ba750f63, before any edit of this spec; the new Relay limit bullet moves later contract lines by one after it lands. Base branch: the owner ports the master text to `integration` first if `integration` lacks it (issue summary, "Decided for this work (iteration 4)").

## 1. Scope and non-goals

<!-- Source: Base (original, modified) - scope extended per Change #16 and unattended rule reworded per Change #8 -->
In scope:
- Rule text in `WORKER-CONTRACT.md` (WC-3 at lines 59-65, the freeze procedure at 341-362).
- `refs/ledger.md` and `refs/qa.md` of the implement skill, plus their plugin mirrors.
- The pin test `tests/skills/test_confirmation_channels.py`.
- Three doc-only lines in the architecture reference, and the routing-guide line `HOW-WE-WORK.md:114` with its plugin byte copy.

Non-goals:
- No hook, script or CLI change. No worker-side sender check exists, and adding one would be a new feature. The launch guard only blocks `--to`, `--run`, `--environment` and `--pairing-code` on a bound worker's `send` and `ask` (`launch-level-guard.sh:666`).
- The rule that an unattended run never writes a Ruling line is #733's (UI-20). This spec creates no new rule here: it only quotes that rule once in WC-3 (section 4(e)).
- No change to WC-17, WC-18, `--commit-tasks`, or the never-counts list.
- No new Task type and no commandless Task.
- No new grant-row or pass-record schema.

<!-- Source: Base (original, modified) - Terms list added per Change #14 -->
**Terms**
- **Ruling**: the ledger line `T<id>: Ruling: <what> — <why> — <cost-if-wrong>` that accepts a halted task's gap.
- **Freeze**: the state in which a plan accepts no new Task and no change in its halted worktree (freeze procedure, item 1).
- **Item 3**: item 3 of "After an `/sc:implement` stop", the check made before a resume Task.
- **Relay**: a coordinator's forwarding of the person's own confirmation from the coordinator's chat session, WC-3 clause (c).
- **Run**: the Orca Run a worker is bound to; its mailbox is the worker's own coordinator.
- **Resume Task**: the one Task, started in the halted worktree, that continues `/sc:implement` after the person's hand-back.
- **UI-20**: the rule of issue 733 that an unattended run never writes a Ruling line.
- **Two-copy preflight**: the coordinator's test (`WORKER-CONTRACT.md:282-288`) that decides whether a `Command:` line carries `--unattended`.

## 2. Decisions

1. **Where the owner limit lives.** <!-- Source: Base (original, modified) - route, current-owner split and qualification merged per Change #6 --> Write it as a separate bullet, "Relay limit", right after the Timing bullet and before the Recording bullet. The limit is written once there, and `ledger.md` and `qa.md` point to it. This leaves clause (c)'s pinned prefix alone. WC-17 lists only the reply to the worker's own `ask` (line 67), so the limit cannot lean on WC-17; the bullet states that a WC-17 plan approval keeps its reply route. Open fork (debate point C-001, not resolved): if the owner wants no inserted line, the same text becomes a second sentence at the end of the Scope bullet at line 61 (section 9, item b).
2. **Date or time.** <!-- Source: Base (original, modified) - clause (b) note added per Change #5 --> Use the date, as the owner decided. Change the tail of clause (c) from "the time" to "the date". Clause (b), the dashboard clause, keeps "the time". Line 64 already says "the date" for the dashboard branch. Only the tail of clause (c) changes, so the `CLAUSE_C_DEFINITION` prefix survives. `CHANNELS[2]` moves with the edit.
3. **Who records the Ruling in the freeze procedure.** <!-- Source: Base (original, modified) - recorder replaced per Changes #1, #2 and #8, resume Task from the Round 2 convergence --> The recorder is the designated resume Task of the halted worktree. It keeps its `Command: /sc:implement` line and, by the two-copy preflight (`WORKER-CONTRACT.md:282-288`), carries no `--unattended`. The coordinator never edits the ledger of the frozen plan and never writes the line. The resume Task records the line only for the new state "Ruling relayed" (section 4(d)); for the "Ruling written" state nothing changes. Before it dispatches that Task the coordinator verifies clause (c), current ownership and conditions (1), (5), (6) and (7) of item 3. After the brief guard passes, the first step of the resume Task, before it runs its `Command:` line, is to build the Ruling line, check conditions (2) to (6) against the ledger plus those candidate lines, and append only when every check passes. A record-only Task before the resume Task was not adopted: it needs exceptions to WC-5 (line 68), line 336 and the brief guard, and it costs a second Task. The cost of the chosen order is stated in section 7: part of the independent check moves from the coordinator to the recorder. The parent sentence of item 2 (line 349) is amended so that the "Ruling relayed" state does not contradict it (section 4(d)).
4. **Relay from a previous coordinator after a Run rebind.** <!-- Source: Variant C, current-owner split - merged per Change #6 --> A newly received relay counts only from the coordinator now bound to the Run the worker is bound to. A relay from a coordinator that no longer holds the Run does not count. A resumed coordinator that holds the Run again counts. A Ruling recorded earlier that was eligible stays valid. Otherwise the new owner makes a fresh relay (WC-18, issues 725 and 1091).
5. **A generic quote such as "yes" where the coordinator names the scope.** <!-- Source: Variant A, Section 2 - merged per Change #7 --> It does not count. The person's quoted words must themselves name the task and what is accepted: "yes, accept T2 as explained" counts (`ledger.md:208`), a bare "yes" does not. This is already the rule: "a generic go-ahead" and "a relay that ... is not specific to the exact scope" never count (line 62).
6. **Doc-only edits.** <!-- Source: Base (original, modified) - HOW-WE-WORK edit added per Change #11 --> In scope: architecture reference lines 719, 725 and 888 (edited inside the existing lines), and `HOW-WE-WORK.md:114` ("names the exact step and the date") with its byte copy at `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. The plugin mirrors of `ledger.md` and `qa.md` are byte copies of the sources. There is no mirror of the contract.
7. **Making "the coordinator that owns the worker" checkable.** <!-- Source: Variant A, Section 2, route check - merged per Change #6; fail-closed from Variant C --> Make it checkable by route, then by name. The route is the observable signal: a Ruling relay counts only in the brief of a Task of the Run the worker is bound to (the worker's mailbox is the owning Run, line 79). The worker also compares the relaying coordinator's name with the coordinator that dispatched its Task. When ownership cannot be resolved, the relay does not count. A coordinator creates a relay Task only when `run-current` shows it bound and the person's words reached its own chat. The worker's route check cannot tell two coordinators on one Run apart, and no mechanism authenticates the sender, so the risk section states the residual gap. We do not claim enforcement.
8. **Route of a relay for a Ruling.** <!-- Source: Base (original, modified) - route limited to the Task brief per Change #6 --> A Ruling halt is never asked (line 59), so the "reply to the worker's own `ask`" route cannot carry a Ruling relay. For a Ruling the only route is the brief of a Task of the bound Run. The reply route stays for WC-17 plan approval only.
9. **The resume Task is an attended run.** <!-- Source: Variant A, Section 2 - merged per Change #8 --> `commands/implement.md` has no `## Unattended mode` section, so by the two-copy preflight its `Command:` line carries no flag. The absence of the flag does not by itself prove a person is present; the contract's own sentence is the control: an `--unattended` run never writes a Ruling line itself.

## 3. Requirements

<!-- Source: Base (original, modified) - REQ-1 reworded per Change #6 -->
- **REQ-1.** The WC-3 contract text states, in one "Relay limit" bullet, that a Ruling relay counts only from the coordinator now bound to the Run the worker is bound to, only in the brief of a Task of that Run, and only when the person's quoted words name the task and the exact scope and the relay carries the date. The bullet states that a peer coordinator (WC-18), a coordinator that no longer holds the Run, any other route, and a relay whose ownership cannot be resolved never count; that a Ruling recorded earlier that was eligible stays valid; and that a WC-17 plan approval keeps its reply route.

<!-- Source: Base (original, modified) - record content and provenance per Change #7 -->
- **REQ-2.** Every place that says what a relay record holds says the same: the person's quoted words as relayed, the exact scope, the date, and the relaying coordinator's name. This covers WC-3 clause (c), WC-3 Recording (line 64), `ledger.md:68`, and `qa.md:256`. The recording agent writes the quote, scope and date into the `<what>` field of the Ruling line. A grant row or pass record keeps its existing format and carries the same relay evidence. Relay provenance applies only when an agent other than the coordinator records the row; the coordinator records grant rows from its own chat (line 471).

<!-- Source: Base (original, modified) - dated example per Change #10 -->
- **REQ-3.** The `ledger.md` relay example carries a date and the task id inside the quote, and still matches the Ruling regex (three fields, two ` — ` separators). Its text is the example in section 5.

<!-- Source: Base (original, modified) - pointer and recorder named per Change #10 -->
- **REQ-4.** `ledger.md:68` and `qa.md:256` do not restate the limit. Each points to "the Relay limit of WC-3", carries the same relay record as REQ-2, and says that for a relay the recorder is "the recording step of the designated resume Task (WORKER-CONTRACT.md, After an /sc:implement stop), before the executor starts".

<!-- Source: Base (original, modified) - freeze procedure reworked per Changes #1, #2 and #4 -->
- **REQ-5.** The freeze procedure ("After an `/sc:implement` stop") makes the "Ruling relayed" state lift the freeze: item 2's introduction is amended (section 4(d)), the "Ruling written" sub-bullet gains the "Ruling relayed" sentence, and the designated resume Task records the Ruling as its first step, before its `Command:` line, with the checks and refusals of section 4(d). The coordinator never writes the line and never edits the ledger of the frozen plan. An unattended run never writes the line (REQ-13).

<!-- Source: Base (original) -->
- **REQ-6.** The quote-with-scope rule is unchanged: a bare "approved", a file, silence, a generic go-ahead, another agent's message and a coordinator's own word still never count. No existing never-counts entry is removed.

<!-- Source: Base (original, modified) - commit flag sentence added per Change #9 -->
- **REQ-7.** The edits do not touch WC-17 (line 67) or the typed `--commit-tasks` rule (`commit-step.md:117,122`). A relay never grants or revokes the flag. The resume Command line carries `--commit-tasks` only when the person's own typed go for it is recorded; a relayed Ruling never supplies it.

<!-- Source: Base (original, modified) - HOW-WE-WORK mirror added per Change #11 -->
- **REQ-8.** The plugin mirrors of `ledger.md` and `qa.md` equal their sources, and the plugin copy of `HOW-WE-WORK.md` equals its source. The contract has no mirror. Neither `qa.md` nor `ledger.md` names a `src/superclaude/` path.

<!-- Source: Base (original, modified) - pins extended per Change #12 -->
- **REQ-9.** The pin test fails on a text that drops the Relay limit, the date, the "Ruling relayed" state, the first-step recorder sentence, the refusal prefix, the unattended sentence, or any never-counts entry (section 6).

<!-- Source: Base (original) -->
- **REQ-10.** The owner quotes the new sentences (section 4) in the pull request and states there that WC-17 and `--commit-tasks` are unchanged.

<!-- Source: Variant C, REQ-6 - merged per Change #3 -->
- **REQ-11.** A `relay record refused:` body is not a brief-guard refusal: no WC-6 retry, the plan stays frozen, and the coordinator tells the person which check failed. After the designated Task settles, the coordinator reads the contract and the ledger and verifies the Ruling and the resulting continuation against the recorded hand-back; on a mismatch it admits no dependent result. The coordinator never edits the implement ledger of the frozen plan; the Ruling line it records under the Publish-order duty (line 469) is unchanged.

<!-- Source: Variant C, REQ-7 - merged per Change #13 -->
- **REQ-12.** An existing eligible Ruling for unchanged acceptance after the latest `halt` or `blocked` record is reused, not duplicated. Conflicting, malformed or ambiguous evidence appends nothing and leaves the task blocked. A reopened task or changed finding needs new acceptance. A relay must name every halted task named in the contract. A stop with no halted task is lifted only as line 353 says.

<!-- Source: Variant A and Variant C, unattended sentence - merged per Change #8 -->
- **REQ-13.** WC-3 states, word for word, "An `--unattended` run never writes a Ruling line itself." The resume Task is an attended `/sc:implement` run because its `Command:` line carries no flag by the two-copy preflight; the absence of the flag does not by itself prove a person is present.

<!-- Source: Variant A and Variant C, failure sentence - merged per Change #4 -->
- **REQ-14.** The failure sentence of item 3 keeps the freeze and sends the person to their own session only for conditions (1), (5), (6) or (7), or a relay that does not meet clause (c). A relay alone is never a reason to ask for a second confirmation.

## 4. The exact new WC-3 and freeze wording (verbatim)

**(a) Clause (c) tail.** <!-- Source: Base (original, modified) - clause (b) note added per Change #5 --> Replace "the person's quoted words and the time." at the end of clause (c) with:

> the person's quoted words and the date.

Clause (b), the dashboard clause, keeps "the time".

**(b) New bullet**, inserted after "**Timing:**" and before "**Recording:**": <!-- Source: Base (original, modified) - bullet replaced per Change #6 -->

> **Relay limit:** for a Ruling, a relay counts only when it comes from the coordinator now bound to the Run the worker is bound to, only in the brief of a Task of that Run (a Ruling halt is never asked), and only when the person's quoted words name the task and the exact scope and the relay carries the date; a relay from a peer coordinator (WC-18), from a coordinator that no longer holds that Run, by any other route, or whose ownership cannot be resolved never counts, and a Ruling recorded earlier that was eligible stays valid. A WC-17 plan approval keeps its reply route. A coordinator creates a relay Task only when `run-current` shows it bound and the person's words reached its own chat; the worker's route check cannot tell two coordinators on one Run apart, and no mechanism authenticates the sender.

Fallback, if the owner wants no inserted line: the same text becomes a second sentence at the end of the Scope bullet at `:61` (open fork C-001 of the debate, not resolved; section 9, item b).

**(c) Recording bullet.** <!-- Source: Base (original, modified) - quote-names-the-task rule and grant-row provenance per Change #7; Variant A, Section 2 and Variant C, Section 3 --> Replace the middle of line 64 with:

> naming the exact scope and the person's quoted words (chat); for a relay the person's quoted words as relayed, which name the task and what is accepted, the exact scope, the date and the relaying coordinator's name, all written into the `<what>` field of the Ruling line (a grant row or pass record keeps its existing format and carries the same relay evidence, and relay provenance applies only when an agent other than the coordinator records the row); or the answer row id (dashboard) and the date

**(d) Freeze procedure ("After an `/sc:implement` stop").** <!-- Source: Base (original, modified) - item 3 first sentence replaced by the two-part edit of Changes #1 and #2; resume Task from the Round 2 convergence; failure sentence per Change #4 -->

(d1) At the introduction of item 2 (`WORKER-CONTRACT.md:349`), the text becomes:

> The person's explicit hand-back must be recorded in the coordinator's run notes. Except for "Ruling relayed" below, the ledger must show the matching state.

(d2) Append to the "Ruling written" sub-bullet (`WORKER-CONTRACT.md:350`):

> For a hand-back that is a relay under WC-3 clause (c) the matching state is "Ruling relayed": the coordinator verifies clause (c), that it is the coordinator now bound to the worker's Run, and conditions (1), (5), (6) and (7) of item 3, quotes the relay word for word, with the explanation the person confirmed, in its run notes and in the resume brief, and designates exactly one resume Task; no second recording or resume Task is dispatched while that Task is unsettled. The ledger has no Ruling line yet. After the brief guard passes, the first step of the resume Task, before it runs its Command line, is to read the ledger and to build the Ruling line for each halted task named in the contract, with the relay's quoted words, the exact scope, the date and the relaying coordinator's name in the `<what>` field and the reason and cost-if-wrong copied from the confirmed explanation; it then re-checks conditions (5) and (6) and checks conditions (2) to (4) of item 3 against the ledger plus those candidate lines, and appends the lines only when every check passes. If any check fails, or ownership is unresolved, or the evidence conflicts, it appends nothing, runs no Command line and sends `worker_done --outcome failed` with a body starting `relay record refused:`. When every halted task named in the relay is already `complete` the recording step is skipped and the Command line runs.

(d3) The failure sentence of item 3 becomes:

> On any failure it tells the person which condition failed and keeps the freeze; it sends them to run `/sc:implement` in their own session only when condition (1), (5), (6) or (7) failed or the relay does not meet WC-3 clause (c), and a relay alone is never a reason to ask for a second confirmation.

(d4) After the designated Task settles (REQ-11): <!-- Source: Variant C, REQ-6 - merged per Change #3 -->

> A `relay record refused:` body is not a brief-guard refusal: no WC-6 retry, the plan stays frozen, and the coordinator tells the person which check failed. After the designated Task settles, the coordinator reads the contract and the ledger and verifies the Ruling and the resulting continuation against the recorded hand-back; on a mismatch it admits no dependent result. The coordinator never edits the implement ledger of the frozen plan; the Ruling line it records under the Publish-order duty (`:469`) is unchanged.

The "Check before a resume Task after 'Ruling written'" check of item 3 (conditions (1) to (7)) is otherwise unchanged and still governs the "Ruling written" path.

**(e) Unattended sentence.** <!-- Source: Variant A, Section 4 and Variant C, Section 4 - merged per Change #8 --> Added to the Recording bullet of WC-3 (as its last sentence), word for word:

> An `--unattended` run never writes a Ruling line itself.

The resume Task is an attended `/sc:implement` run because `commands/implement.md` has no `## Unattended mode` section, so its `Command:` line carries no flag by the two-copy preflight (`:282-288`). The absence of the flag does not by itself prove a person is present.

**(f) Commit flag.** <!-- Source: invariant-probe.md INV-008 - merged per Change #9 --> The resume Command line carries `--commit-tasks` only when the person's own typed go for it is recorded; a relayed Ruling never supplies it.

**(g) Idempotency and conflicts.** <!-- Source: Variant C, REQ-7 - merged per Change #13 --> The contract text carries the content of REQ-12: an existing eligible Ruling for unchanged acceptance after the latest `halt` or `blocked` record is reused, not duplicated; conflicting, malformed or ambiguous evidence appends nothing and leaves the task blocked; a reopened task or changed finding needs new acceptance; a relay must name every halted task named in the contract; a stop with no halted task is lifted only as `:353` says. The exact sentence is left to the design step (section 9).

## 5. Per-file change list

<!-- Source: Base (original, modified) - rows reworked per Changes #2, #8, #10 and #11 -->
Line numbers are those of HEAD 8ba750f63 before the edit.

| Path | Change |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/issue-1078/src/superclaude/core/WORKER-CONTRACT.md` | Clause (c) tail (line 60). New Relay limit bullet (between lines 63 and 64). Recording sentence (line 64), with the unattended sentence. Item 2 introduction (line 349) and the "Ruling written" sub-bullet (line 350), section 4(d1) and (d2). Item 3 failure text (line 354), section 4(d3). The settlement and refusal sentences (section 4(d4)). The idempotency content (section 4(g)). |
| `/home/coder/workspaces/worktrees/IronClaude/issue-1078/src/superclaude/skills/sc-implement-protocol/refs/ledger.md` | Line 68: `<what>` for a relay holds the person's words as relayed, the exact scope, the date and the coordinator's name; it points to "the Relay limit of WC-3" without restating it, and names the recorder as "the recording step of the designated resume Task (WORKER-CONTRACT.md, After an /sc:implement stop), before the executor starts". Line 208 becomes: `T2: Ruling: accept T2 missing pagination; user confirmed through a relay by COORD-ProjectName on 2026-12-08, who quoted the person's words "yes, accept T2 as explained" — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated` |
| `/home/coder/workspaces/worktrees/IronClaude/issue-1078/src/superclaude/skills/sc-implement-protocol/refs/qa.md` | Line 256 only (the recording sentence, not the pinned paragraph at 254): same content and recorder wording as the ledger line, with a pointer to the Relay limit. |
| `/home/coder/workspaces/worktrees/IronClaude/issue-1078/plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md` and `.../qa.md` | Byte copies of the two sources (both are identical to their sources today, checked with `cmp`). |
| `/home/coder/workspaces/worktrees/IronClaude/issue-1078/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` | Line 719: D2 now reads "the person, through one of the three channels". Line 725: add the owner limit and the date. Line 888: replace "Only the person gives a Ruling (D2)" with the three-channel wording. All three edits stay inside the existing lines. Line 720 ("Nothing checks who wrote the line") stays true and unchanged. |
| `/home/coder/workspaces/worktrees/IronClaude/issue-1078/src/superclaude/core/HOW-WE-WORK.md` | Line 114: "names the exact step" becomes "names the exact step and the date". |
| `/home/coder/workspaces/worktrees/IronClaude/issue-1078/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | Byte copy of the source above. |
| `/home/coder/workspaces/worktrees/IronClaude/issue-1078/tests/skills/test_confirmation_channels.py` | See section 6. |

After editing, run `make sync-dev` and `make verify-sync`. Never stage `.claude/`. The byte-copy obligations of the project CLAUDE.md apply to `HOW-WE-WORK.md`.

## 6. Pin-test changes

<!-- Source: Base (original, modified) - pin list merged per Change #12; constants from Variant A, removal cases from Variant C -->
**Existing pins that move with the wording**
- `CHANNELS[2]`: the tail becomes "the person's quoted words and the date".
- `missing_from_contract` gains the new constants below, so `test_the_checker_fails_when_a_required_piece_is_removed` covers them.
- The module docstring mentions the relay limit and the date.

**Pins that stay as they are**
- `CLAUSE_C_DEFINITION` (it is a prefix).
- `RELAY_QUOTES`, `NO_RELAY_GATE`, `TIMING`, `SCOPE` and `NEVER_COUNTS`.
- The qa paragraph pin (`test_the_ruling_paragraph_keeps_the_three_channels_and_the_commit_boundary`) and the "the answer row id (dashboard)" and "the relaying coordinator's name" asserts.
- Every existing negative case: a file, silence, a generic go-ahead and another agent's message still fail the check.

**Asserts added**
1. `RELAY_LIMIT` constant: the contract contains the Relay limit sentence. It must name "the coordinator now bound to the Run", "a peer coordinator (WC-18)" and "never counts". A throwaway copy without it is reported missing.
2. Freeze constants: the contract contains "Ruling relayed", "first step of the resume Task", "relay record refused:" and "never writes a Ruling line itself". Each gets a removal case following the pattern of the existing checker test (`test_the_checker_fails_when_a_required_piece_is_removed`).
3. Date test: the Recording line, `ledger.md` and `qa.md` each contain the relay record parts (quote, exact scope, date, coordinator's name). A throwaway copy without "the date" in each is reported.
4. Example test: the relay example in `ledger.md` (the line starting `T2: Ruling:` that contains "relay") contains an ISO date (`\d{4}-\d{2}-\d{2}`), contains the task id "T2" inside the quote, and matches `RULING_REGEX`. The existing chat/dashboard example test cannot see it, because that test filters on other words.
5. Mirror test: the plugin `ledger.md` and `qa.md` equal their sources in full (today only the qa Ruling paragraph is compared).
6. The `src/superclaude` ban stays, and also applies to `ledger.md`.
7. Each new line avoids the exact phrase "coordinator's relay" or carries a negator such as "never" (`test_no_rule_text_lets_a_coordinator_relay_count` is unchanged). The new Relay limit line carries "never counts".

## 7. Risks and rollback

<!-- Source: Base (original, modified) - each risk with probability, impact and mitigation per Change #14 -->
| Risk | Probability | Impact | Mitigation |
|---|---|---|---|
| **Relay not authenticated.** Nothing checks who sent an inbound message or who wrote a Ruling line (`SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:720`). The limit, the quote, the scope and the date are text rules read by a model. | medium | high | Route check (Task brief of the bound Run), current-owner rule, quote-scope-date, fail closed on unresolved ownership. The residual gap is stated; this spec does not close it. |
| **Recording moves part of the independent check to the recorder.** Conditions (2) to (4) are checked by the resume Task, not by the coordinator before dispatch (Change #2, risk High). | medium | medium | Candidate lines are built first and checked together with the ledger; conditions (5) and (6) are re-checked at the moment of appending; the coordinator re-reads contract and ledger after settlement (REQ-11); the coordinator still never edits. |
| **Over-tightening after a rebind.** A valid relay after a Run rebind needs a fresh relay from the new owner. | medium | low | A fresh relay from the current owner; one more message. |
| **Duplicate dispatch.** The resume Task could be dispatched twice. | low | medium | Exactly one designated Task; no second recording or resume Task while it is unsettled; skip rule when every halted task is already `complete`. |
| **Test drift.** Pins fail if a mirror is copied late. | medium | low | Run `uv run pytest tests/skills/test_confirmation_channels.py` and `make verify-sync` before commit. |
| **Unobserved live behaviour.** No live run that records a Ruling from a relay was observed (the report's status is partial, confidence 0.58). | high | medium | One live check of a relay recorded by a resume Task. This spec does not claim it. |

- **Rollback.** Wording and test edits only, so `git revert` of the one commit restores today's text and regenerates the mirrors. It never deletes or rewrites a recorded Ruling.

## 8. What stays unchanged

<!-- Source: Base (original, modified) - list extended per Change #17; HOW-WE-WORK.md:114 removed (now edited, Change #11) -->
- **WC-17** (`WORKER-CONTRACT.md:67`) is word for word. It still takes the relay "as WC-3 defines it" and lists only the reply to the worker's own `ask`.
- **The typed `--commit-tasks` flag** (`commit-step.md:117` and `:122`) is untouched. The relay does not widen "grant row". The executor never types the flag.
- **WC-18** (the peer-message rule, `:393`, which the Relay limit cites) and WC-3 line 59 (a Ruling halt is never asked).
- The never-counts list at line 62, word for word, and the "Timing" line.
- The Scope bullet (line 61, unless the owner picks the fallback in section 9, item b) and the "executor-invented approval" line (65).
- The Ruling regex and the eligibility rule in `refs/retry.md`.
- `launch-level-guard.sh`, the launch guard, and every other hook, script and CLI command.
- `SKILL.md` of the implement skill and its mirror, which already agree.
- `core/CLAUDE.md`, and the architecture reference lines 720 and 2207.
- #733's UI-11 and UI-20.

## 9. Open items for the design step

<!-- Source: Base (original, modified) - new section per Change #15 (invariant-probe.md INV-015; debate points C-001 and S-001) -->
a. **INV-015, issue-pipeline work agents.** Governed issue-pipeline work agents have no `Command:` brief (`WORKER-CONTRACT.md:23`) and continue Implement by a terminal send (`:468`). For them the consensus does not make the relay work. The design step must either scope the claim to workers resumed by a Task with a `Command: /sc:implement` line, or add a relay route at `:468`. This needs the owner's decision.

b. **C-001, where the owner limit is written.** A separate Relay limit bullet (this spec) or a sentence at the end of the Scope bullet at `:61`. Not resolved by the debate.

c. **Recorder self-check.** Whether to keep the resume Task's own check of conditions (2) to (4), or to move them back to a coordinator pre-check by adding a record-only Task. The debate left this open.

d. **No live observation.** A live run that records a Ruling from a relay is not observed.
