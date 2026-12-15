# Diff Analysis: spec Comparison

Variants are anonymized (`blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`). The mapping to the generating agents is kept in `blind-map.md` and is not opened by the debate steps.

## Metadata

- Generated: 2026-12-12T01:50:00Z
- Variants compared: 3 (A 1756 words, B 2047 words, C 1374 words)
- Total differences found: 29
- Categories: structural (4), content (9), contradictions (4), unique (7), shared assumptions (5)
- Method note: the analysis was made by the orchestrator from the three blind copies and from live checks of `src/superclaude/core/WORKER-CONTRACT.md:278-290,341-362,510` and `src/superclaude/commands/implement.md` (no `## Unattended mode` section) made in this run.

## Structural Differences

| # | Area | Variant A | Variant B | Variant C | Severity |
|---|---|---|---|---|---|
| S-001 | Decisions section layout | table: question, recommendation, reason | numbered list, one bold decision each | table: question, recommendation and reason in one cell | Low |
| S-002 | Granularity of the verbatim new wording (section 4) | one merged Recording bullet plus a clause (c) tail | four separate edits (a) to (d): clause tail, a new bullet, Recording, freeze item | two stand-alone sentences plus prose, with no placement line | Medium |
| S-003 | Per-file change list | bullets with line numbers and the literal new example line | table with change per file, line numbers, `make sync-dev` note | bullets with no line numbers or placement | Medium |
| S-004 | Pin-test section | exact constant names and exact strings to pin | itemized asserts with a throwaway-copy method | mutation style, no constants or strings | Medium |

## Content Differences

| # | Topic | Variant A approach | Variant B approach | Variant C approach | Severity |
|---|---|---|---|---|---|
| C-001 | Where the owner limit is written | inside the existing Recording bullet (`:64`), no new line | a new separate "Relay limit" bullet between lines 63 and 64 | one governing sentence "beside clause (c)", referenced elsewhere | Medium |
| C-002 | Date or time | clause (c) tail gets "the exact scope and the date"; clause (b) keeps "the time" | clause (c) tail "the time" becomes "the date" | clause (c) relay "the time" becomes "the date"; dashboard timestamp unchanged | Low |
| C-003 | Who records the relayed Ruling and when | the agent in the resumed session, after the coordinator dispatches the resume Task, before it runs `/sc:implement`; item 3 conditions (2) to (4) move after dispatch | an agent in an attended session in the halted worktree, before the item 3 check; the Task is dispatched only after the line exists | the agent in the resumed session, after the worker settled and before the coordinator's pre-resume check; coordinator stays a reader | High |
| C-004 | Relay from the previous coordinator after a Run rebind | counts if it reached the worker through its own Run | does not count; only the coordinator now owning the Run | newly received relay from a former coordinator rejected; earlier recorded Rulings stay valid | Medium |
| C-005 | A short quote such as "yes" where the coordinator names the scope | does not count; the quote must itself name the task and what is accepted | does not count; the quoted words must name the scope | does not count unless the quoted question and answer establish what was accepted | Low |
| C-006 | Doc-only edits in scope | `HOW-WE-WORK.md:114` and its mirror in; architecture reference out | architecture reference lines 719, 725, 888 in; `HOW-WE-WORK.md` out | architecture reference and `HOW-WE-WORK.md` with its mirror all in | Medium |
| C-007 | How "the coordinator that owns the worker" is made checkable | by route: only the brief of a Task of that Run or the reply to its own `ask`; `check` batch and terminal text do not carry a relay | by text: the worker compares the relaying coordinator's name with the coordinator that dispatched its Task | by procedure: compare the named coordinator with Run-binding context, refuse unresolved ownership | High |
| C-008 | The unattended sentence | WC-3 states "an `--unattended` run never writes a Ruling line itself" and shows the resume Task carries no `--unattended` | not restated in the contract (it is #733's UI-20), but the freeze item says "never by an unattended run" | stated in WC-3 as a closing clause of the second sentence | Medium |
| C-009 | Failure handling in the freeze procedure | the own-session fallback stays only for failed safety conditions (1), (5), (6), (7) | the failure sentence names the relay-then-record route as well as the person's own session | the coordinator reports the failed condition and keeps the freeze; relay delivery alone never triggers a demand to repeat | Medium |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact |
|---|---|---|---|---|---|
| X-001 | Order of recording against the coordinator's pre-resume check | the resume Task is dispatched before the Ruling line exists; conditions (2) to (4) are checked after the resumed agent writes it | the line is written first, then the check, then dispatch | the resumed session writes before the coordinator's pre-resume check, although the resumed session exists only after dispatch | High |
| X-002 | Whether the previous coordinator's relay counts after a rebind | counts (ownership follows the Run) | does not count | does not count | Medium |
| X-003 | Which session records | "the agent in the resumed session" | "an attended session in the halted worktree" (a different actor) | "the agent in the resumed session" | High |
| X-004 | Route list against the "Ruling halt is never asked" rule (`WORKER-CONTRACT.md:59`) | a relay counts in "the reply to the worker's own `ask`" although a Ruling halt is never asked | relies on "the owning Run mailbox" (`:67`) without listing routes | no route list | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | A | the literal dated relay example line and an ISO-date regex assert on it | Medium |
| U-002 | A | edit only inside existing lines so the repository's `WORKER-CONTRACT.md:<n>` citations stay valid | Medium |
| U-003 | A | checkability by delivery route, because the worker can see the route and cannot see the sender | High |
| U-004 | B | names the launch guard that blocks `--to` (`launch-level-guard.sh:666`) as the only routing mechanism and states it as the limit of enforcement | Medium |
| U-005 | C | idempotency: read the ledger before appending, reuse an existing eligible Ruling, leave conflicting or malformed evidence blocked | High |
| U-006 | C | the same relay provenance for grant rows and pass records, not only the Ruling line | Medium |
| U-007 | C | rollback never deletes or rewrites recorded Rulings | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | A resume Task may append the Ruling line to the ledger while the plan is frozen, although `WORKER-CONTRACT.md:345` says no Task that writes outside its own report directory is dispatched into the halted worktree while frozen and the freeze lifts only when the ledger already shows the matching state (`:349-350`). | all three put the writing agent in a resumed or attended session | High: the recording step may be forbidden by the very rule it must pass | UNSTATED, promoted (state/guard condition) |
| A-002 | The worker can know which coordinator owns it (the Run's coordinator name) and compare it with the relaying coordinator's name. | all three rely on a name comparison or a route | High: no source in the contract shows the worker is given that name | UNSTATED, promoted (guard condition) |
| A-003 | The relay's date is the date of the person's confirmation and cannot be checked by the worker. | all three require a date in the record | Medium: a date adds provenance but no authentication | UNSTATED, promoted (boundary) |
| A-004 | Text rules read by a model, with a pin test on the text, are an adequate control; no mechanism reads a sender (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:720`). | all three state it as a residual risk | Medium | STATED |
| A-005 | The resume Task is an attended `/sc:implement` run: its `Command:` line carries no `--unattended` because `commands/implement.md` has no `## Unattended mode` section (`WORKER-CONTRACT.md:288`, checked by the orchestrator in this run). | A states it; B and C assume the opposite or leave it open | Medium | STATED (A); the quality-engineer card of the troubleshoot run assumed the opposite and was wrong |

## Summary

- Total structural differences: 4
- Total content differences: 9
- Total contradictions: 4
- Total unique contributions: 7
- Total shared assumptions surfaced: 5 (UNSTATED: 3, STATED: 2, CONTRADICTED: 0)
- Highest-severity items: C-003, C-007, X-001, X-003, A-001, A-002, U-003, U-005
