# Refactoring Plan: merge into Variant B

## Overview

- **Base variant:** B (file `blind/variant-B.md`, spec `sonnet:analyzer`; see `base-selection.md`)
- **Incorporated variants:** A and C, plus the Round 2 convergence and the invariant-probe wording (`invariant-probe.md`)
- **Total planned changes:** 17
- **Overall risk:** Medium (the freeze-procedure change is a rule-text change to a safety procedure; every change is wording, none touches code)
- **Output of this plan:** the merged requirements specification (`merged-output.md`), written for the next step of the route (`/sc:design`), keeping the eight-section layout of the base.

All wording below that is marked "verbatim" must be copied word for word into section 4 of the merged document. Line numbers refer to files of the issue-1078 checkout at HEAD 8ba750f63 as read in this run.

## Planned Changes

### Change #1: freeze procedure, parent sentence (invariant INV-003; debate A-001/X-001)
- **Source:** Round 2 of Variant C (adopted by all three advocates) and `invariant-probe.md` INV-003
- **Target:** Base section 4(d) (freeze item 3) and section 2 decision 3
- **Integration approach:** replace
- **Change:** replace the base's first sentence of item 3 with a two-part edit. (1) At the introduction of item 2 (`WORKER-CONTRACT.md:349`), verbatim: "The person's explicit hand-back must be recorded in the coordinator's run notes. Except for "Ruling relayed" below, the ledger must show the matching state." (2) Append to the "Ruling written" sub-bullet (`:350`) the "Ruling relayed" sentence of change #2.
- **Rationale:** `:349` says the freeze lifts only when the ledger already shows the matching state, so a sub-bullet alone contradicts its parent; all three advocates and the fault-finder agreed.
- **Risk:** Medium (loosens the freeze for one named case)

### Change #2: "Ruling relayed" state and the resume Task as recorder (debate C-003, X-001, X-003, A-001)
- **Source:** Round 2 of Variants B and C (the resume Task records as its first step); Variant A accepted the order but proposed a record-only Task, which was not adopted because it needs exceptions to WC-5 (`:68`), `:336` and the brief guard
- **Target:** base section 2 decision 3, REQ-5, section 4(d), section 5 row for `WORKER-CONTRACT.md`
- **Integration approach:** replace
- **Change:** the recorder is the designated resume Task of the halted worktree, which keeps its `Command: /sc:implement` line and, by the two-copy preflight (`:282-288`), carries no `--unattended`. Verbatim text for the "Ruling written" sub-bullet: "For a hand-back that is a relay under WC-3 clause (c) the matching state is "Ruling relayed": the coordinator verifies clause (c), that it is the coordinator now bound to the worker's Run, and conditions (1), (5), (6) and (7) of item 3, quotes the relay word for word, with the explanation the person confirmed, in its run notes and in the resume brief, and designates exactly one resume Task; no second recording or resume Task is dispatched while that Task is unsettled. The ledger has no Ruling line yet. After the brief guard passes, the first step of the resume Task, before it runs its Command line, is to read the ledger and to build the Ruling line for each halted task named in the contract, with the relay's quoted words, the exact scope, the date and the relaying coordinator's name in the `<what>` field and the reason and cost-if-wrong copied from the confirmed explanation; it then re-checks conditions (5) and (6) and checks conditions (2) to (4) of item 3 against the ledger plus those candidate lines, and appends the lines only when every check passes. If any check fails, or ownership is unresolved, or the evidence conflicts, it appends nothing, runs no Command line and sends `worker_done --outcome failed` with a body starting `relay record refused:`. When every halted task named in the relay is already `complete` the recording step is skipped and the Command line runs."
- **Rationale:** the only actor that exists after the freeze is lifted, matches the owner's "agent in the resumed session", needs no new Task type; candidate-lines-first closes INV-001 and the re-check closes INV-002; the explanation copy closes INV-007; the skip rule closes INV-005; the one-Task rule addresses duplicate dispatch.
- **Risk:** High (recording moves part of the independent check from the coordinator to the recorder; stated in the risk table)

### Change #3: coordinator reads after settlement, and what a refusal means (INV-004, INV-010)
- **Source:** Variant C REQ-6 and invariant probe INV-004 and INV-010
- **Target:** base section 3 (new REQ) and section 4(d)
- **Integration approach:** insert
- **Change:** add verbatim: "A `relay record refused:` body is not a brief-guard refusal: no WC-6 retry, the plan stays frozen, and the coordinator tells the person which check failed. After the designated Task settles, the coordinator reads the contract and the ledger and verifies the Ruling and the resulting continuation against the recorded hand-back; on a mismatch it admits no dependent result. The coordinator never edits the implement ledger of the frozen plan; the Ruling line it records under the Publish-order duty (`:469`) is unchanged."
- **Risk:** Low

### Change #4: failure sentence of item 3 (debate C-009)
- **Source:** Variants A and C, adopted by B
- **Target:** base section 4(d), second paragraph
- **Integration approach:** replace
- **Change:** verbatim: "On any failure it tells the person which condition failed and keeps the freeze; it sends them to run `/sc:implement` in their own session only when condition (1), (5), (6) or (7) failed or the relay does not meet WC-3 clause (c), and a relay alone is never a reason to ask for a second confirmation."
- **Risk:** Low

### Change #5: clause (c) tail (debate C-002)
- **Source:** Variants A, B, C (all agree)
- **Target:** base section 4(a)
- **Integration approach:** keep the base text; add that clause (b), the dashboard clause, keeps "the time"
- **Risk:** Low (moves the pinned `CHANNELS[2]` string)

### Change #6: Relay limit bullet with route and qualification (debate C-001, C-004, C-007, X-004; INV-009, INV-012)
- **Source:** Base B bullet, A's route check, C's current-owner split, probe wording for INV-009 and INV-012
- **Target:** base section 4(b)
- **Integration approach:** replace the base bullet
- **Change:** verbatim: "**Relay limit:** for a Ruling, a relay counts only when it comes from the coordinator now bound to the Run the worker is bound to, only in the brief of a Task of that Run (a Ruling halt is never asked), and only when the person's quoted words name the task and the exact scope and the relay carries the date; a relay from a peer coordinator (WC-18), from a coordinator that no longer holds that Run, by any other route, or whose ownership cannot be resolved never counts, and a Ruling recorded earlier that was eligible stays valid. A WC-17 plan approval keeps its reply route. A coordinator creates a relay Task only when `run-current` shows it bound and the person's words reached its own chat; the worker's route check cannot tell two coordinators on one Run apart, and no mechanism authenticates the sender." State in the same change the fallback: if the owner wants no inserted line, the same text becomes a second sentence at the end of the Scope bullet at `:61` (open fork C-001 of the debate, not resolved).
- **Risk:** Medium (pinned prefix untouched; the `RELAY` scan needs the line to carry "never", which this text does)

### Change #7: recording bullet (debate S-002, C-005)
- **Source:** Base B plus Variant A's quote-names-the-task rule and Variant C's provenance for the other records
- **Target:** base section 4(c)
- **Integration approach:** replace
- **Change:** a relay record carries the person's quoted words as relayed, the exact scope, the date and the relaying coordinator's name, written into the `<what>` field of the Ruling line; the quoted words name the task and what is accepted ("yes, accept T2 as explained" counts, a bare "yes" does not); a grant row or pass record keeps its existing format and carries the same relay evidence, and relay provenance applies only when an agent other than the coordinator records the row (the coordinator records grant rows from its own chat, `:471`).
- **Risk:** Low

### Change #8: unattended sentence (debate C-008, A-005)
- **Source:** Variants A and C; B conceded
- **Target:** base section 1, section 4, REQ list
- **Integration approach:** insert
- **Change:** verbatim in WC-3: "An `--unattended` run never writes a Ruling line itself." Add the note that the resume Task is an attended `/sc:implement` run because `commands/implement.md` has no `## Unattended mode` section, so its `Command:` line carries no flag by the two-copy preflight (`:282-288`); absence of the flag does not by itself prove a person is present.
- **Risk:** Low

### Change #9: commit flag (INV-008)
- **Source:** invariant probe INV-008
- **Target:** base REQ-7 and section 8
- **Integration approach:** insert
- **Change:** "The resume Command line carries `--commit-tasks` only when the person's own typed go for it is recorded; a relayed Ruling never supplies it."
- **Risk:** Low

### Change #10: ledger.md and qa.md text and the pointer (INV-006, debate S-003)
- **Source:** Variant A (dated example, pointer), base B, probe INV-006
- **Target:** base section 5 rows for `refs/ledger.md` and `refs/qa.md`
- **Integration approach:** replace
- **Change:** `ledger.md:68` and `qa.md:256` carry the same relay record (words as relayed, exact scope, date, coordinator's name), point to "the Relay limit of WC-3" without restating it, and say that for a relay the recorder is "the recording step of the designated resume Task (WORKER-CONTRACT.md, After an /sc:implement stop), before the executor starts"; `ledger.md:208` becomes `T2: Ruling: accept T2 missing pagination; user confirmed through a relay by COORD-ProjectName on 2026-12-08, who quoted the person's words "yes, accept T2 as explained" — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated`; neither file names a `src/superclaude/` path.
- **Risk:** Low

### Change #11: doc-only edits and mirrors (debate C-006)
- **Source:** all three variants converge
- **Target:** base section 2 decision 6 and section 5
- **Integration approach:** replace
- **Change:** in scope: architecture reference lines 719, 725 and 888 (edited inside the existing lines), and `HOW-WE-WORK.md:114` ("names the exact step and the date") with its byte copy at `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`; the plugin mirrors of `ledger.md` and `qa.md` are byte copies of the sources; there is no mirror of the contract.
- **Risk:** Low

### Change #12: pin tests (debate S-004)
- **Source:** Variant A constants, base B asserts, Variant C removal cases, probe INV-016
- **Target:** base section 6
- **Integration approach:** merge
- **Change:** the pin list names the moved `CHANNELS[2]`; new constants for the Relay limit sentence, the "Ruling relayed" state, "first step of the resume Task", "relay record refused:", "never writes a Ruling line itself" and the dated relay example (ISO date, task id inside the quote, matches the Ruling regex); removal cases following the pattern of the existing checker test; whole-file source-to-plugin equality for `ledger.md` and `qa.md`; the new lines each avoid the phrase "coordinator's relay" or carry "never"; every existing negative case stays.
- **Risk:** Low

### Change #13: idempotency and conflicts (debate U-005)
- **Source:** Variant C
- **Target:** base section 3 (new REQ) and section 4
- **Integration approach:** insert
- **Change:** an existing eligible Ruling for unchanged acceptance after the latest `halt` or `blocked` record is reused, not duplicated; conflicting, malformed or ambiguous evidence appends nothing and leaves the task blocked; a reopened task or changed finding needs new acceptance; a relay must name every halted task named in the contract, and a stop with no halted task is lifted only as `:353` says.
- **Risk:** Low

### Change #14: risks with probability, impact and mitigation, and a short glossary (rubric R1, R2, L4)
- **Source:** the base's section 7, completed
- **Target:** base section 7 and a new short "Terms" list at the end of section 1
- **Integration approach:** restructure
- **Change:** each risk gets a probability (low, medium, high), an impact and a mitigation. Risks to carry: relay not authenticated (probability medium, impact high, mitigation: route check, current-owner rule, quote-scope-date, fail closed, residual gap stated); recording moves part of the check to the recorder (medium, medium, candidate-lines-first, re-check of (5) and (6), coordinator re-read after settlement); over-tightening after a rebind (medium, low, a fresh relay from the current owner); duplicate dispatch (low, medium, exactly one designated Task, skip rule); test drift (medium, low, run the pins and `make verify-sync`); unobserved live behaviour (high, medium, one live check of a relay recorded by a resume Task). Terms: Ruling, freeze, item 3, relay, Run, resume Task, UI-20 (the rule of issue 733 that an unattended run never writes a Ruling line), two-copy preflight.
- **Risk:** Low

### Change #15: open items left for the design step
- **Source:** invariant probe INV-015, debate C-001 and S-001
- **Target:** new section "9. Open items for the design step" appended after section 8
- **Integration approach:** append
- **Change:** list (a) INV-015: governed issue-pipeline work agents have no `Command:` brief (`WORKER-CONTRACT.md:23`) and continue Implement by a terminal send (`:468`), so for them the consensus does not make the relay work; the design step must either scope the claim to workers resumed by a Task with a `Command: /sc:implement` line, or add a relay route at `:468`; this needs the owner's decision; (b) C-001: where the owner limit is written (separate bullet or a sentence at the end of `:61`); (c) whether to keep the recorder's self-check or move conditions (2) to (4) back to a coordinator pre-check by adding a record-only Task (the debate left this open); (d) a live run that records a Ruling from a relay is not observed.
- **Risk:** Medium

### Change #16: scope and non-goals
- **Source:** base B plus Variant C
- **Target:** base section 1
- **Integration approach:** keep and extend
- **Change:** keep the base's non-goals (no hook, script or CLI change; no sender check; WC-17 and the typed flag unchanged; the unattended rule is #733's UI-20 and is only quoted here). Add: no new Task type and no commandless Task; no new grant or pass-record schema.
- **Risk:** Low

### Change #17: what stays unchanged
- **Source:** base section 8 plus Variant A
- **Target:** base section 8
- **Integration approach:** extend
- **Change:** keep the base list; add `launch-level-guard.sh`, the Ruling regex, the eligibility rule in `refs/retry.md`, `commit-step.md:117,122`, `WORKER-CONTRACT.md:67` (WC-17), `:59` and `:393`, and the never-counts list at `:62` word for word.
- **Risk:** Low

## Changes NOT Being Made

| Diff point | Non-base approach | Why the base or the converged text is kept |
|---|---|---|
| S-001 | Variant A's or C's table for the decisions section | cosmetic; the base's numbered list stays |
| C-001 | Variant A: write the limit inside the Recording bullet | would make one sentence carry the record list, the limit, the route and the recorder; left as an open fork with the `:61` fallback |
| C-003 | Variant A: a "record-only Task" before the resume Task | needs exceptions to WC-5 (`:68`), `:336` and the brief guard, and costs a second Task (Round 2 of B; accepted by A and C) |
| C-004 | Variant A's first reading: a former coordinator's relay counts if it came through the Run | replaced by the current-owner split that all three accepted |
| C-005 | Variant C: a short quote counts when its quoted question-and-answer context establishes the scope | replaced by the task-naming quote rule that all three accepted |
| X-004 | Variant A: relay in "the reply to the worker's own `ask`" for a Ruling | a Ruling halt is never asked (`:59`); that route stays for WC-17 only |
| U-002 | Variant A: edit only inside existing lines | not adopted for the Relay limit bullet; the fallback keeps the option |

## Risk Summary

| Change | Risk | Impact | Rollback |
|---|---|---|---|
| #2 | High | the recorder carries part of the independent check | revert the one commit; wording only |
| #1, #6, #15 | Medium | freeze loosened for one named case; pinned prefix; owner decision pending | revert |
| the rest | Low | wording and tests | revert |

## Review Status

- Approval: auto-approved (non-interactive run)
- Timestamp: 2026-12-12T02:10:00Z
