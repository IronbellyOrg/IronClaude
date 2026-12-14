## Responses to criticisms

Persona: qa. Final position: C supplies the strongest release safeguards and acceptance criteria, but A supplies the better implementation structure. I support merging A's receipt-reading structure with C's fail-closed rules, B's distinct failure reporting and a corrected input-validation rule. C must not ship unchanged. The comparisons below judge the submitted variants, while identifying improvements proposed during rebuttal separately.

Evidence labels identify these fully read files; citations using a label refer to its numbered lines or named section.

- A: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/blind/variant-A.md
- B: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/blind/variant-B.md
- C: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/blind/variant-C.md
- D: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/diff-analysis.md
- R1A: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/work/round1-A.md
- R1B: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/work/round1-B.md
- R1C: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/work/round1-C.md
- R2A: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/work/round2-A.md
- R2B: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/work/round2-B.md

1. **X-015: clearance has no defined supplier while new public flags are forbidden. Concede fully.** R1A weaknesses 6, R1B weakness 6, R2A assessment and R2B assessment all identify the same contradiction. C:19 says “Public closeout arguments remain unchanged”; C:23 requires the caller to check its current run note. These cannot establish clearance for an ordinary person-run invocation. R1C already conceded this. I accept R2A response 4's positive, default-off public attestation rather than A's original opt-out keep flag. Missing attestation means unknown and keeps. A coordinator supplies it only after checking current state; a person-run caller without that evidence keeps. An assertion that a person is “outside any coordinator round” is not by itself evidence that no recorded round exists. Acceptance needs command-to-skill-to-script transport tests and an absent-attestation test, not just a script unit test.

2. **The same missing supplier affects keep orders, declined release and S14 asks. Concede the new R2B criticism.** C:23 introduces `--retain-code`; C:43 lists `person_kept`, `person_declined` and `terminal_ask_open`, but C defines no public transport for these facts either. R2B:34 correctly extends X-015 beyond hand-back. One attestation may cover no pending round, no current keep order and no open ask; it must not erase their distinct reporting or invent a person's order. If a caller cannot inspect those facts, it supplies no clearance. The contract requires the latest person's order to win, not the absence of a freshly supplied keep flag. See /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461, “the latest of the person's own orders about that terminal decides.”

3. **Whole receipts in flag values add quoting and validation surface. Concede the interface comparison, not script-side validation.** R1A strength 1, R1B strength 2 and weakness 7, and both Round 2 assessments are right. C:16/19 requires receipt-valued flags and multiline checks. A:22 uses standard input, which the existing checker already uses. Script-owned judgment is still preferable to prose-produced booleans for an irreversible operation; R2B response 10 now agrees. Adopt A's input shape, but explicitly reject duplicate or contradictory final ISSUE/TASK/AUDIT receipts rather than copying the checker's first-line shortcut. A complete initial find-pass line and a later final issue line must not accidentally compete as two final receipts.

4. **Twenty-three details and six codes are too much surface. Partly concede.** R1A weakness 7 and R1B weakness 7 correctly identify maintenance cost. C:43/45 makes the script compute coordinator accounting codes, coupling two layers. The handle is justified because the owner-facing notice must name it; the six-code calculation need not live in the script. Keep observable reasons in the terminal receipt, then map them in coordinator instructions with one tested decision table. Do not shrink the set by dropping audit, failed-Task, wrong-Run or shared-handle gates: R2A:37 and R2B:34 both accept those guards. New evidence below shows that C's code mapping is not merely costly; it also collapses existing waiting states incorrectly.

5. **Gate precedence is undefined; required flags also conflict with early no-Dispatch handling. Concede.** R1A weakness 8, R1B weakness 9 and R2A:37 are correct. C:25 says “Other negative gates may return before any worker lookup,” which is not a complete decision order. Adopt one ordered table: argument validation; match mismatch; no Dispatch; final receipt validation; person/round/ask clearance; item/audit eligibility; merged-PR check; Run/list identity; releasability; mutation/readback. The table must explicitly choose the reported reason when multiple keep gates apply. No-Dispatch must not require invented receipts; a syntactically supplied bad argument remains a usage error. Test paired conflicts, particularly match mismatch plus no Dispatch, and left_open plus failed Task, so reason-to-mark behavior is deterministic.

6. **STOP shown as kept invents an observation. Concede.** R1A weakness 9, R1B's position table and R2A/R2B assessments are right. C:58 deliberately distinguishes result-only `stopped`, but that does not justify a status implying the terminal step inspected or retained anything. Use null terminal fields on a skill STOP, as A/B do; retain the existing top-level stop code. Distinguish failure before the step ran from uncertain outcome after a release attempt. A's `not_reached` idea is useful for the former, but must never mask the latter.

7. **Kept misdescribes a potentially successful but unconfirmed release. Concede.** R1B strength 5, R2A response 5 and R2B response 11 establish the better reporting. C:43 exits 1 for operation uncertainty while calling it kept. Adopt B's `failed` status alongside `not_applicable`; that produces five outcome classes rather than defending either incomplete four-word set. Failed means “release outcome not confirmed,” not proof that the terminal stayed open. Require final result production after exit 1; terminal failure remains separate from the two item outcomes.

8. **The release-answer parser is unnecessary and binds to unverified fields. Concede.** R1A strength 6, R1B weakness 8, R2A and R2B rightly prefer readback. C:31's distinction based on an `already_released` answer is not essential to safe cleanup. A prior released row gives already gone; an attempted release followed by a confirmed released row gives released, without interpreting an undocumented response body. Capture real worker-list receipts for shape-dependent identity/completeness checks; do not require a parser of the release answer merely to justify a more precise race label.

9. **C has unbounded pagination and no consistent-snapshot rule. Concede.** R1A strength 5, R2A response 11 and R2B response 1 are correct about the bound. C:27's “complete list” is insufficient as an executable specification. Adopt a bounded pager, reject cursor cycles, missing required metadata and inconsistent totals/scope, and keep on incomplete evidence. R2B says the total check “belongs in the live check, not in the spec text as a requirement.” I reject that conclusion: /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461 already requires “rows collected equal the page total and nothing changed while reading.” Unknown field names prevent an implementation claim, not a safety requirement. Capture the actual schema; if the existing API cannot establish the requirement, report that limitation and keep, rather than silently weakening it.

10. **The second pre-release read is redundant because only local work occurs between reads. Reject the blanket claim; qualify the implementation.** R1B weakness 7 and R2B new evidence 5 overlook external changes. Other sessions and Orca can change rows while this script runs, including while it scans pages. The current contract explicitly says “reads the list again, runs the release operation once per Dispatch and reads the list again” at /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461. C:31 carries that safeguard. A fresh validation can detect a newly active shared handle or changed Run scope; it does not make the mutation atomic. Test a changed second snapshot and assert zero releases. If a future verified atomic API eliminates the need, simplify then; none of the submitted variants demonstrates that guarantee.

11. **C restructures task settlement before the need exists. Partly concede; correct the characterization.** R1A weakness 10 and R1B weakness 8 criticize speculative work, while C:35 actually makes the preflight/final-write sequence conditional: “If it changes Task state.” Leave the current task function unchanged if the probe shows no flip. R2A response 9 and R2B's final table now accept the preflight approach if a flip is observed. The acceptance criterion remains: never skip task eligibility simply to reorder release, and never relabel an already released terminal as kept after a later Task failure. A failed attempt to release an unsettled Dispatch in the alternate order also needs a recorded outcome, as R2B new evidence 4 notes.

12. **Making the observation a shipping gate blocks implementation unnecessarily. Reject for acceptance, concede that it need not block preparatory coding.** R1B weakness 8 cites D5's default-after rule; C:35 says “Before implementation is accepted,” not that no code may be written. The seed explicitly calls the throwaway comparison unverified until run and ties production order to its result. Keeping that live check as an acceptance gate is not new scope. It may establish that the simpler default is correct. No one may mark Task integrity or lock removal proven from fake tests alone.

13. **Aligning Not-done result invents a transition or reopens D2. Concede the scope defect.** R1A strength 10, R1B A-006, R2A and R2B are right that C:76 instructs a change without an executable, approved replacement. The real contract at /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:459 sends to the existing idle agent and explicitly “creates no Task and starts no worker.” Keep D2's ownership decision, surface the same-agent conflict for a ruling, and do not add a worker launch or silently change hand-back. Acceptance for that branch must eventually demonstrate that no send targets a released terminal. C's “never sends into the released old terminal” remains a valid safety requirement, not authority to invent the mechanism.

14. **C lacks exact existing-test edits and proposes broad contract rewrites. Concede.** R1A's test inventory and R1B's keep-pinned-phrases strategy are better than C:95's generic “revise wording pins.” A/B made factual mistakes, which both now concede, but that does not make C's unspecified reconciliation adequate. Keep already-compatible Post-merge/Never sentences, retain unrelated consent and never-as-worker limits, and inventory every intentional phrase-pin change. Use A's split prohibition lists so unrelated scripts remain unable to release. Prefer B's limited O9 amendment method, correcting the lowercase mismatch, over C's wholesale replacement.

15. **C's narrowing can strand other recorded Dispatches and later-releasable rows. Concede incomplete coverage; do not treat expansion as authorized.** R1A concession 10, R1B strength 9, R2A assessment and R2B:27 correctly identify a case C:76 does not fully assign. The contract at /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461 records multiple Dispatches per issue. B is superior at naming this coverage gap. However, B's proposed independent coordinator release on later reads is not automatically compatible with D2's “only a kept terminal before a hand-back round.” Explicitly account for uncovered/retried Dispatches and name the unresolved ownership boundary; do not silently reinstate the entire old coordinator habit. Person-run results also have no guaranteed delivery to the coordinator.

16. **All variants miss already-closed done cases. Concede, and accept the narrowed repair.** R2A new evidence 1 and R2B response 12 are confirmed by /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:852-858: already closed returns before marker scanning and prints note none. Accept already_closed plus a valid matching `AUDIT clear how=done` as independent done evidence; keep bare closure without such evidence. This changes terminal eligibility, not the existing title-matched task rule. Test automatic merge closure, manual closure without proof, flagged audit, missing required audit and rerun. The original C rule is not complete merely because it fails closed.

## Updated assessment of other variants

### Variant A

Steelman: A has the best implementation skeleton: receipt input in tested code, an ordered gate table, a bounded pager, a concrete result template, a selective prohibition-list change and no mandatory change to the existing task function. Its Round 2 response is materially stronger than its original proposal: it accepts C's full row predicate, audit/failed-Task gates, reason mapping and conditional task preflight; it also reverses its public flag to default-off clearance and adopts distinct operation failure. These are substantive corrections, not cosmetic concessions.

Critique: those repairs must become one coherent specification; they cannot be inferred from mutually incompatible original and rebuttal paragraphs. The “exact four-call sequence” is not exact once pagination and C's fresh pre-release validation are accepted. Its original opt-out transport is unsafe; the positive attestation must include keep orders and open asks as well as rounds, with current evidence and a defined person-run unknown case. A's suggested already-closed audit repair must validate receipt identity, not just search for two words. Its helper seam is useful only if the new release path does not inherit the old first-object task lookup. I now prefer A's structure, but not A's original release predicate or original status policy.

### Variant B

Steelman: B's Round 2 is the strongest simplification argument: abandon the supposedly pure task extraction after recognizing that the output helper exits; accept stdin instead of prose booleans; keep a separate terminal step and untouched checker; preserve unrelated pins and bans; distinguish unknown release; name other Dispatches. Its concessions remove most differences of principle. B also correctly insists that undocumented page-total fields must not be invented.

Critique: unknown field names do not justify dropping an already binding completeness rule. The read-before-release is not made redundant by the absence of intervening local writes, because other actors remain independent. Its remaining-role extension still needs reconciliation with D2. Most importantly, its claimed Dispatch regex does not actually exclude option-shaped values; see New evidence. Thus even B's strongest input-validation claim needs a correction and negative tests. Minimal test surface is valuable only after all required safeguards are represented.

### Final synthesis for this round

Use A's structure, C's safety predicates and live acceptance, and B's distinct failure status and minimal contract-edit method. Leave task settlement unchanged unless the observed flip requires a conditional preflight/final-write split. Keep unknown caller state closed by default. Carry terminal identity, but do not embed an inaccurate coordinator state machine in the script. Resolve the hand-back transition explicitly rather than adding launches. No submitted variant is ready to implement verbatim.

## New evidence

1. **B's regex accepts the very flag-like value its defense says it stops.** B:25 specifies `^[A-Za-z0-9_.-]+$`; R1B:31 says this stops an id such as `--run`. Every character in `--run` belongs to that class, so the claim is false. This finding follows directly from the quoted pattern, not a claim about undocumented Orca parsing. Require either a verified Dispatch-ID grammar that excludes a leading option marker or an explicit rejection of option-shaped values. Add cases for `--run`, `--json`, empty IDs, whitespace and a valid recorded ID. C's vague refusal of unsafe identities is also inadequate, so C-031 now has no fully correct winner as written.

2. **C's coordinator-code output loses the existing waiting lifecycle.** /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461 says waiting-on-person carries `other-run` or `shared-handle`, which “are reasons and never codes of a retained mark,” and an open S14 ask keeps the mark waiting. C:43/45 exposes other_run/shared_handle/terminal_ask_open but funnels keep outcomes into six retained codes. A/B also lack a complete mapping here. A wrong-Run or shared-handle gate must not become permanent identity-uncertain/not-releasable retention merely because the script has no waiting outcome. Keep the script's reason separate from the coordinator's mark and test transition back to waiting when the condition clears. My earlier claim that C's entire mark mapping matched the contract was too broad: its left_open-versus-unclear split is right; the complete lifecycle is not.

3. **The existing checker is intentionally too weak to validate mutation authority.** /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:139 takes the first matching item line; :144-157 checks the status and, only for escalation, the why token. It does not establish unique final receipts, an issue number matching the audited issue, or a Task ID matching the selected Dispatch. Therefore “check still passes” is not a release safety test. Add terminal tests for two contradictory ISSUE lines, a done audit for another issue and a successful TASK receipt naming another Task. Fail closed without changing the existing two-item checker. This also constrains A's otherwise preferable stdin approach.

4. **There is a supported direct-script route that can bypass the new step unless explicitly updated.** /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/refs/result.md:55-69 defines the fallback sequence for an orchestrator unable to nest skills. It lists issue/evidence/audit/issue/task/check, with no terminal step or clearance transport. The variants focus on the main skill wave and field table, but none explicitly inventories this invocation-list change. Acceptance must cover equivalent eligibility, one release maximum and final terminal reporting through both supported entry routes. Do not claim command integration complete from script-only tests.

5. **The current fake cannot demonstrate the race protections under debate.** /home/coder/workspaces/worktrees/IronClaude/issue-1209/tests/skills/test_closeout_protocol.py:355-360 returns immediately on a matching static rule; :368-369 returns one stored workers array. Pagination alone does not add a sequence of changing successful snapshots. Extend the fake with deterministic per-read snapshots or equivalent state transitions to test a shared handle becoming active, scope changing and a conflicting row appearing on a later page. Assert no release on the changed pre-mutation snapshot. This is new fixture work beyond adding a worker-release handler and a page cursor.

No source code was changed and no tests or live releases ran. The new evidence is from file inspection and the literal regex, not a runtime claim. Task-state effects, actual response schemas and lock disappearance remain unobserved.

## Shared assumptions (A-001..A-006)

- **A-001 — unchanged: QUALIFY.** The coordinator adoption path passes Dispatch; person-run calls need not. Test no-Dispatch reporting, never fill identity by title, and explicitly account for uncovered Dispatches without expanding D2 silently.
- **A-002 — unchanged: QUALIFY, with stronger acceptance.** An unbound caller must keep. Accept R2A/R2B's additional list-scope validation and comparison with the bound Run; an earlier successful run-current does not establish that a later list stayed scoped. Do not bind a different Run to force success.
- **A-003 — unchanged: REJECT.** Nothing guarantees ingestion of a person-run result into a coordinator run note. Test caller reporting separately from coordinator consumption; do not promise automatic marks for an unseen result.
- **A-004 — unchanged: REJECT as a sufficiency claim.** Settled Dispatch plus merged PR alone does not prove all local writes are finished. R2B's observation that closeout itself may complete the Task strengthens this rejection, but remains an unverified Orca relationship. The normal Completion/result-read sequence helps; archive preservation does not prove an interrupted result write completed. Record the residual risk and verify the finished-worker scenario rather than inventing an unverified API gate.
- **A-005 — unchanged: REJECT, with a concrete repair.** The already-closed early return has note none. Accept matching clear/done audit evidence for terminal eligibility without loosening the title-search Task rule. Bare closure remains insufficient. Test all three: established done, missing proof and contradictory/flagged audit.
- **A-006 — unchanged: QUALIFY.** D2 ownership stands; compatibility with same-agent hand-back is unresolved. A is right to surface the conflict rather than silently implement C's alignment instruction. Before accepting that branch, obtain a precise transition and prove no send targets a released terminal. This is not a request to reopen done-path ownership.

## Position table

Confidence describes the comparative judgment, not implementation readiness. `tie` includes equally good alternatives; `none` identifies an unresolved or defective point in all submitted texts. Evidence labels refer to the absolute paths above. Rebuttal repairs inform the assessment but do not retroactively make an original requirement correct.

| id | superior (A, B, C, none or tie) | confidence 50-100 | evidence in at most 15 words |
|---|---|---|---|
| S-001 | B | 90 | Numbered decisions plus explicit regression-containment stance make tradeoffs traceable. |
| S-002 | tie | 90 | FR granularity alone establishes no behavioral advantage. |
| S-003 | C | 95 | C FR-7 makes observed Task behavior a condition of implementation acceptance. |
| S-004 | C | 95 | Absolute evidence paths satisfy this review's explicit citation convention. |
| S-005 | A | 94 | A FR-2 presents the closed outcome combinations in one table. |
| S-006 | tie | 90 | Risk formatting changes neither safeguards nor acceptance. |
| S-007 | A | 91 | Most concrete existing-test inventory, despite acknowledged pin errors. |
| S-008 | tie | 94 | Length does not measure completeness or regression risk. |
| S-009 | B | 94 | Ordered gates correctly put match mismatch first; C remains ambiguous. |
| S-010 | A | 95 | Exact YAML example reduces template interpretation. |
| C-001 | A | 94 | Stdin receipts avoid boolean judgment drift and receipt-valued argument complexity. |
| C-002 | tie | 92 | A/C put receipt validation in tested code; both need already-closed repair. |
| C-003 | C | 98 | Clear/pending/unknown rejects absent evidence instead of assuming clearance. |
| C-004 | A | 94 | Defines public transport; Round 2 correctly reverses unsafe opt-out polarity. |
| C-005 | C | 98 | Explicitly rejects already-failed Task as well as escalated or missing settlement. |
| C-006 | C | 98 | Escalated and missing-required audits prohibit release. |
| C-007 | A | 92 | Bounded pagination is concrete; all lack fully specified consistent-snapshot verification. |
| C-008 | C | 99 | Preserves bound Run, settled Dispatch, release action and shared-handle safeguards. |
| C-009 | C | 96 | Fresh pre-release read matches contract and can detect externally changed rows. |
| C-010 | tie | 97 | B/C keep uncertain zero-row identity rather than infer harmless absence. |
| C-011 | tie | 95 | A/C correctly call missing target input not applicable. |
| C-012 | none | 94 | Need B's failed plus A/C's not_applicable; no original enum covers both. |
| C-013 | tie | 96 | B/C signal operation uncertainty while preserving final result production. |
| C-014 | C | 95 | Terminal handle meets existing owner-notice identity requirement. |
| C-015 | none | 92 | Tokens need complete guards, deterministic precedence and correct waiting-state separation. |
| C-016 | C | 85 | Handle is valuable; coordinator code should move out of script output. |
| C-017 | A | 96 | Null STOP plus explicit unreached-step handling distinguishes absence of execution. |
| C-018 | C | 92 | Correct left_open/unclear split; waiting lifecycle still needs separate repair. |
| C-019 | C | 98 | Conditional preflight preserves eligibility and reports non-atomic failures honestly. |
| C-020 | A | 97 | Existing task output helper exits; unchanged function avoids premature shared-gate refactoring. |
| C-021 | tie | 92 | All narrow release authority while preserving stop/message prohibitions. |
| C-022 | B | 90 | Preserve-pinned-phrases method minimizes churn; literal lowercase error must be fixed. |
| C-023 | A | 98 | Existing Post-merge/Never exceptions already fit and retain consent pins. |
| C-024 | none | 91 | None correctly reconciles all retained, waiting and receipt-consumption transitions. |
| C-025 | B | 90 | Explicitly accounts for other Dispatches; proposed authority still needs D2 reconciliation. |
| C-026 | A | 98 | Names same-agent hand-back conflict without inventing a replacement transition. |
| C-027 | C | 98 | Requires original lock refusal, release, then normal authorized cleanup checks. |
| C-028 | C | 94 | Strong identity, uncertainty and Task-integrity matrix; needs changing-snapshot fixture support. |
| C-029 | A | 98 | Selective split keeps worker-release forbidden in unrelated branch-check script. |
| C-030 | tie | 96 | A/B rely on readback, avoiding unnecessary undocumented release-answer parsing. |
| C-031 | none | 98 | B's regex accepts --run; C's unsafe-identity rule lacks concrete validation. |
| C-032 | tie | 99 | B/C correctly place match mismatch before other runtime gates. |
| X-001 | A | 94 | Explicit public transport exists; clearance must default to unknown. |
| X-002 | tie | 96 | A/C no_dispatch means not applicable, not observed terminal retention. |
| X-003 | tie | 98 | B/C treat absent rows as identity uncertainty. |
| X-004 | B | 98 | Failed status does not falsely assert terminal was kept. |
| X-005 | tie | 98 | A/B null STOP fields avoid pretending terminal inspection occurred. |
| X-006 | C | 99 | Full row predicate preserves existing contract safeguards. |
| X-007 | A | 94 | Bounded multi-page lookup beats one page or unbounded pagination. |
| X-008 | C | 98 | Conditional preflight keeps eligibility when release must precede final Task write. |
| X-009 | C | 95 | Separates left_open hand-back from unclear retention; full lifecycle remains incomplete. |
| X-010 | none | 97 | B's lowercase pin claim is factually false as submitted. |
| X-011 | B | 90 | Keeps intended O9 limits; A drops pins without matching test edits. |
| X-012 | B | 98 | Correctly identifies real settlement_scope phrase, unlike A's nonexistent pin. |
| X-013 | A | 99 | Leaves compatible Never sentence intact; B insertion breaks literal pin. |
| X-014 | none | 98 | A's line count is wrong; rival silence is not a superior solution. |
| X-015 | A | 99 | C requires inaccessible caller facts while prohibiting their public transport. |
| X-016 | tie | 99 | B/C honor existing match-mismatch-first convention. |
| X-017 | tie | 97 | A/B need no release-answer parser; C's extra distinction is unnecessary. |
| X-018 | C | 99 | Missing-required and escalated audits leave done eligibility unproven. |
| X-019 | C | 99 | Already-failed Task must not authorize automatic terminal release. |
| A-001 | none | 96 | None fully assigns uncovered Dispatch ownership while reconciling D2's narrowed role. |
| A-002 | none | 98 | Submitted variants lack later list-scope validation; Round 2 identifies the repair. |
| A-003 | none | 99 | No defined ingestion routes every person-run result into coordinator notes. |
| A-004 | none | 95 | Settled state and preserved archive do not prove worker writes finished. |
| A-005 | none | 99 | Every original done-note rule excludes ordinary already_closed note=none. |
| A-006 | A | 99 | Explicitly surfaces same-agent hand-back contradiction without unauthorized transition changes. |
| A-007 | tie | 98 | Supported closeout caller boundary excludes workers and self-release. |
| A-008 | C | 94 | Requires captured evidence before shape-dependent parsing; release-answer parser can be dropped. |
| A-009 | tie | 97 | Documented idempotency helps reruns but never substitutes for readback. |
| A-010 | C | 99 | Before/after lock check isolates actual acceptance from unrelated cleanup guards. |
| A-011 | tie | 99 | All preserve ISSUE/TASK checker and separate terminal side-effect reporting. |
| A-012 | C | 97 | Explicit settled-Dispatch requirement avoids assuming Task completion proves release eligibility. |
| A-013 | C | 99 | Observed state comparison and regression pin determine accepted production ordering. |
