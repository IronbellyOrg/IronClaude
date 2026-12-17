# Merge Log

## Metadata

- Base variant: B (`blind/variant-B.md`)
- Incorporated variants: A, C (plus the Round 2 convergence and `invariant-probe.md` wording)
- Plan: `refactor-plan.md`, 17 planned changes
- Changes applied: 17 of 17 (applied 17, partial 0, skipped 0)
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-1078/.dev/brainstorms/20261212-014401-coordinator-relay-owner-decision-gaps/adversarial/merged-output.md`
- Status: merged, draft (adversarial_status: partial, convergence blocked by invariant findings)
- Timestamp: 2026-12-12

## Change entries

### #1 Freeze procedure, parent sentence: applied
- Before: base 4(d) put a recorder sentence as the first sentence of item 3; item 2's introduction (line 349) was untouched.
- After: section 4(d1) replaces the introduction of item 2 with the verbatim "The person's explicit hand-back must be recorded in the coordinator's run notes. Except for "Ruling relayed" below, the ledger must show the matching state." Section 4(d2) appends the "Ruling relayed" sentence to the "Ruling written" sub-bullet. Base item 3 first sentence removed. REQ-5 and decision 3 updated.
- Provenance: `<!-- Source: Base (original, modified) - item 3 first sentence replaced by the two-part edit of Changes #1 and #2 ... -->`

### #2 "Ruling relayed" state, resume Task as recorder: applied
- Before: recorder was "an attended session in the halted worktree", writing before the item 3 check; coordinator-side decision 3 and REQ-5.
- After: decision 3, REQ-5, section 4(d2) (verbatim text copied word for word), section 5 row for `WORKER-CONTRACT.md`. The record-only Task of Variant A is explained as not adopted (WC-5 line 68, line 336, brief guard).
- Provenance: `<!-- Source: Base (original, modified) - recorder replaced per Changes #1, #2 and #8 ... -->`

### #3 Coordinator reads after settlement, meaning of a refusal: applied
- Before: nothing on a recorder refusal or post-settlement read.
- After: REQ-11 and section 4(d4), verbatim sentence.
- Provenance: `<!-- Source: Variant C, REQ-6 - merged per Change #3 -->`

### #4 Failure sentence of item 3: applied
- Before: "On any failure it tells the person which condition failed and that an attended session ... records the Ruling from a relay, or that they can run `/sc:implement` in their own session."
- After: section 4(d3) verbatim failure sentence; REQ-14.
- Provenance: `<!-- Source: Variant A and Variant C, failure sentence - merged per Change #4 -->`

### #5 Clause (c) tail: applied
- Before: "the time" to "the date" in clause (c).
- After: kept; added that clause (b) keeps "the time" (section 4(a), decision 2).
- Provenance: `<!-- Source: Base (original, modified) - clause (b) note added per Change #5 -->`

### #6 Relay limit bullet: applied
- Before: base bullet ("a relay counts only when it comes from the coordinator that owns the worker ... carries the person's quoted words, the exact scope and the date").
- After: section 4(b) holds the verbatim plan bullet (for a Ruling, current-owner, Task brief only, quote names the task and scope, date, never-counts list, earlier Ruling stays valid, WC-17 reply route kept, `run-current`, no authentication). The `:61` fallback is stated as an open fork. Decisions 1, 4, 7, 8 and REQ-1 updated.
- Provenance: `<!-- Source: Base (original, modified) - bullet replaced per Change #6 -->`

### #7 Recording bullet: applied
- Before: relay record = quoted words, exact scope, date, coordinator's name in `<what>`.
- After: section 4(c) adds that the quoted words name the task and what is accepted, and that grant rows and pass records keep their format with the same evidence, with relay provenance only when an agent other than the coordinator records the row (line 471). Decision 5 and REQ-2 updated.
- Provenance: `<!-- Source: Base (original, modified) - quote-names-the-task rule and grant-row provenance per Change #7 ... -->`

### #8 Unattended sentence: applied
- Before: the unattended rule was a non-goal, not restated.
- After: section 4(e) gives the verbatim sentence "An `--unattended` run never writes a Ruling line itself." with the note on the missing `## Unattended mode` section and the absence of the flag; REQ-13; decision 9; section 1 non-goal reworded (the rule stays #733's UI-20, quoted once). Placement (last sentence of the Recording bullet) is the merge's choice, since the plan says only "in WC-3".
- Provenance: `<!-- Source: Variant A and Variant C, unattended sentence - merged per Change #8 -->`

### #9 Commit flag: applied
- Before: REQ-7 said a relay never grants or revokes the flag.
- After: REQ-7 adds the verbatim sentence; section 4(f).
- Provenance: `<!-- Source: invariant-probe.md INV-008 - merged per Change #9 -->`

### #10 ledger.md and qa.md text and the pointer: applied
- Before: lines 68 and 256 carried the record without a recorder; example had no date.
- After: section 5 rows carry the pointer "the Relay limit of WC-3", the recorder wording, and the verbatim dated example; REQ-3 and REQ-4. `ledger.md:205` (Variant A's lead-in change) is not in the plan and was not added.
- Provenance: `<!-- Source: Base (original, modified) - rows reworked per Changes #2, #8, #10 and #11 -->`

### #11 Doc-only edits and mirrors: applied
- Before: `HOW-WE-WORK.md:114` out of scope.
- After: decision 6, section 1 scope, section 5 rows (architecture 719, 725, 888 inside existing lines; `HOW-WE-WORK.md:114` "names the exact step and the date" with plugin byte copy; ledger and qa mirrors), REQ-8; `HOW-WE-WORK.md:114` removed from section 8.
- Provenance: `<!-- Source: Base (original, modified) - HOW-WE-WORK edit added per Change #11 -->`

### #12 Pin tests: applied
- Before: base asserts 1 to 7 with the attended-session freeze test.
- After: section 6 names moved `CHANNELS[2]`; new constants for the Relay limit, "Ruling relayed", "first step of the resume Task", "relay record refused:", "never writes a Ruling line itself", each with a removal case; dated example test (ISO date, "T2" in the quote, matches `RULING_REGEX`); whole-file mirror equality; the `RELAY` phrase rule; every negative case stays. REQ-9 updated.
- Provenance: `<!-- Source: Base (original, modified) - pin list merged per Change #12 ... -->`

### #13 Idempotency and conflicts: applied
- Before: absent.
- After: REQ-12 and section 4(g). The contract sentence's exact wording is left to the design step (listed in section 4(g)); the plan gave content, not verbatim text.
- Provenance: `<!-- Source: Variant C, REQ-7 - merged per Change #13 -->`

### #14 Risks with probability, impact, mitigation, and Terms: applied
- Before: bullet risks without ratings; no glossary.
- After: section 7 is a table with six risks (relay not authenticated medium/high; recording moves the check medium/medium; over-tightening medium/low; duplicate dispatch low/medium; test drift medium/low; unobserved live behaviour high/medium) plus rollback; the Terms list closes section 1 (Ruling, freeze, item 3, relay, Run, resume Task, UI-20, two-copy preflight). The base's "freeze weakening ... attended session" risk was replaced by the second row.
- Provenance: `<!-- Source: Base (original, modified) - each risk with probability, impact and mitigation per Change #14 -->`

### #15 Open items for the design step: applied
- After: new section 9 with items a (INV-015), b (C-001), c (recorder self-check or record-only Task), d (no live observation).
- Provenance: `<!-- Source: Base (original, modified) - new section per Change #15 ... -->`

### #16 Scope and non-goals: applied
- After: base non-goals kept; added no new Task type and no commandless Task, and no new grant-row or pass-record schema; unattended rule only quoted.
- Provenance: `<!-- Source: Base (original, modified) - scope extended per Change #16 ... -->`

### #17 What stays unchanged: applied
- After: base list kept; added `launch-level-guard.sh`, the Ruling regex, the eligibility rule in `refs/retry.md`, `commit-step.md:117,122`, WC-17 (`:67`), `:59`, `:393`, and the never-counts list at line 62 word for word.
- Provenance: `<!-- Source: Base (original, modified) - list extended per Change #17 ... -->`

## Post-merge validation

**(a) Structural integrity.** Frontmatter first, one H1, sections 1 to 9 present as H2 in order. No heading level gaps and no subsection headings (labels are bold text), so no orphaned subsections. Result: pass.

**(b) Internal references.** Internal "REQ-n" and "section N" references counted outside provenance comments (comments that cite a variant's own "Section N" or "REQ-n" are source tags, not references): total 23 (5 REQ references, 18 section references), resolved 23, broken 0.

**(c) Contradictions.**
- Leftovers from the base searched for: "attended session", "before this check", "before the item 3 check", the base item 3 first sentence. None remain.
- One introduced contradiction found and fixed: decision 3 said the resume Task "is dispatched only for the new state Ruling relayed", which would have excluded the "Ruling written" path; reworded to "records the line only for the new state ... for the 'Ruling written' state nothing changes".
- "Unattended" statements checked (section 1 non-goal, decision 3, decision 9, REQ-5, REQ-13, section 4(e), Terms): consistent. The resume Task carries no flag by the two-copy preflight; an `--unattended` run never writes the line; absence of the flag is not proof of a person.
- Recording order: the resume Task records as its first step and self-checks; the coordinator never writes the line and never edits the ledger of the frozen plan; no text says an attended session or the coordinator writes it before the check. Result: pass after the one fix.

## Summary

- Planned changes: 17. Applied: 17. Partial: 0. Skipped: 0.
- References: 23 total, 23 resolved, 0 broken.
- Contradictions found: 1, removed.
- Open items carried to section 9: 4.
