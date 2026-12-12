```yaml
contract_version: 1.9.0
status: success   # UC-1; zero citations dropped. The verdict on the plan is FAIL (2 blocking findings), which is a different thing from the run status
mode: pre
tier_reached: 2
confidence_calibrated: 0.81   # mean of the two reviewer-card calibrations (0.73 and 0.88); the Tier 1 card scored 0.76
citations_total: 106
citations_revalidated: 106
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report: pre-execution review of plan TASK-WF-designSpec-20261212-022207

Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md`
Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md` (snapshot of the issue 1078 design)
Run directory: `.dev/reflect/pre-designspec-20261212022547/` (called by `/sc:workflow` Wave 4, advisory)

## Verdict

**FAIL: the plan has 2 blocking findings and 5 medium findings; fix the 2 blocking ones before `/sc:implement` runs.** Finding counts: blocking 2, medium 5, note 3. Both blocking findings are cheap edits to the plan itself (move one test-pin edit from Task 7 into Task 1; delete one fallback sentence in Task 2). Everything else in the plan checked out: each "replace this fragment" instruction was matched against the live file text, and the plan covers 26 of 31 requirement rows (the five misses are explained below).

| Id | Grade | One line |
|---|---|---|
| M1 | blocking | Tasks 3 and 4 run `tests/skills/test_confirmation_channels.py` before Task 7 updates the pin that Task 1 makes stale. |
| M2 | blocking | Task 2 allows the settlement paragraph at the end of item 4, while its own criterion says items 1 and 4 are unchanged. |
| M3 | medium | Architecture reference lines 892 and 899 go stale after Task 2; Task 6 says every other line is unchanged. |
| M4 | medium | The wider `tests/skills` run is in no criterion, and needs a baseline clause. |
| M5 | medium | PR notes (`Refs #1078` not `Fixes`, the exact new sentences) are owned by nothing in the plan. |
| M6 | medium | Task 7's pins are weak: `never counts` is vacuous, the Relay limit's exclusions and E6's sentence are unpinned. |
| M7 | medium | E6 leaves a person-typed Ruling that fails conditions (2) to (4) with no route out (a spec design question). |
| M8 | note | REQ-1 and REQ-14 are references to an upstream document, not requirements of this spec. |
| M9 | note | New pin tests can pass when the guarded text is damaged (repeated pieces; empty example list). |
| M10 | note | Two latent constraints the plan never states. |

## Coverage (UC-1)

- Parsed requirement ids (regex pass): 3. `REQ-1` and `REQ-14` (`.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:14`) are references to the upstream requirements document; `REQ-1078001` (`.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:164`) is the issue criterion and is covered by Tasks 1, 2, 3, 4 and 7 (`Covers:` lines at plan lines 30, 57, 89, 115, 164).
- `coverage_pct` (parsed only): 0.3333. `coverage_pct_union` (parsed plus inferred): 0.8387 (26 of 31 rows).
- `unmapped_requirements`: REQ-1, REQ-14. `unmapped_requirements_union`: REQ-1, REQ-14, INF-011, INF-025, INF-028.
- INF-011 and INF-025 are delivered (the `cp`/`cmp` and `make` steps are in Tasks 3 to 5 and Task 7's last criterion, plan line 182); the string-containment rule missed them because they are split across tasks. INF-028 is the PR-notes row (finding M5).
- `S_dev_density` (union): 0.1613. `S_scope` 7 tasks. `S_domains` 3 (source contract text, docs, tests).
- `coverage_degraded: parsed-sparse`: 28 inferred rows against 3 parsed rows, so a Tier 1 stop was forbidden (Step 1B.2b) and the run went to Tier 2.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 (E1) | **E1. Clause (c), line 60.** Replace the tail `recorded with the channel (relay), the relaying coordinator's name, the person's quoted words and the time.` with `recorded with the channel (relay), the relaying coordinator's name, the person's quoted words and the date.` Clause (b) keeps "the time". | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:31 | Task 1 (containment 0.95) |
| INF-002 (E2) | **Relay limit:** for a Ruling, a relay counts only when it comes from the coordinator now bound to the Run the worker is bound to, only in the brief of a Task of that Run (a Ruling halt is never asked), and only when the person's quoted words name the task and the exact scope and the relay carries the date; a relay from a peer coordinator (WC-18), from a coordinator that no longer holds that Run, by any other route, or whose ownership cannot be resolved never counts, and a Ruling recorded earlier that was eligible stays valid. A WC-17 plan approval keeps its reply route. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:35 | Task 1 (containment 1.0) |
| INF-003 (E3) | **E3. Recording bullet, line 64.** Replace `naming the exact scope, the person's quoted words (chat), or for a relay the person's quoted words as relayed and the relaying coordinator's name, or the answer row id (dashboard) and the date,` with: | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:39 | Task 1 (containment 0.957) |
| INF-004 (E4) | **E4. Freeze procedure, item 2 introduction, line 349.** Replace `The freeze lifts only when the person's explicit hand-back (a confirmation as WC-3 defines it) is recorded in the coordinator's run notes **and** the ledger shows the matching state:` with: | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:47 | Task 2 (containment 0.875) |
| INF-005 (E5) | - "Ruling relayed" (a hand-back that is a relay under WC-3 clause (c); the ledger has no Ruling line yet). The coordinator first checks clause (c), that it is the coordinator now bound to the worker's Run, and conditions (1), (5), (6) and (7) of item 3. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:55 | Task 2 (containment 1.0) |
| INF-006 (E6) | **E6. Item 3 failure sentence, line 354.** Replace `On any failure it tells the person which condition failed and sends them to run /sc:implement in their own session.` (keep the backticks around `/sc:implement` as in the file) with: | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:57 | Task 2 (containment 0.905) |
| INF-007 (E7) | A `relay record refused:` body is not a brief-guard refusal: no WC-6 retry, the plan stays frozen, and the coordinator tells the person which check failed. After the designated Task settles, the coordinator reads the contract and the ledger and verifies the Ruling and the resulting continuation against the recorded hand-back; on a mismatch it admits no dependent result. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:63 | Task 2 (containment 1.0) |
| INF-008 (L1) | **L1. Line 68.** Replace the sentence `The \`<what>\` field carries the provenance: the user's quoted chat words, the dashboard answer row id, or for a relay the person's words as relayed and the relaying coordinator's name.` with: | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:69 | Task 3 (containment 0.957) |
| INF-009 (L2) | **L2. Line 208 (relay example).** Replace with: | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:75 | Task 3 (containment 0.667) |
| INF-010 (Q1) | **Q1. Line 256 only.** Replace `or for a relay quoting the person's words as relayed and naming the relaying coordinator, in \`<what>\`` with: | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:85 | Task 4 (containment 0.923) |
| INF-011 (mirrors) | `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md` and `.../qa.md` get the new bytes of L1, L2 and Q1. `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` gets the new bytes of H1. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:97 | none (containment 0.5) |
| INF-012 (H1) | **H1. Line 114.** Replace `by a coordinator's relay of your lead's own words that names the exact step,` with `by a coordinator's relay of your lead's own words that names the exact step and the date,`. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:101 | Task 5 (containment 0.917) |
| INF-013 (A1) | **A1, line 719.** `D2 (only the person gives a Ruling)` becomes `D2 (only the person gives a Ruling, through one of the three channels of WC-3)`. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:105 | Task 6 (containment 0.833) |
| INF-014 (A2) | **A2, line 725.** In the table row, after `(no release gate)` add `, limited to the coordinator now bound to the worker's Run, in the brief of a Task of that Run, with the person's quoted words, the exact scope and the date`. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:106 | Task 6 (containment 0.909) |
| INF-015 (A3) | **A3, line 888.** `Only the person gives a Ruling (D2);` becomes `Only the person gives a Ruling (D2), through one of the three channels of WC-3 (chat, dashboard, relay);`. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:107 | Task 6 (containment 0.867) |
| INF-016 (pin1) | `CHANNELS[2]` (clause (c) tail) changes from "the person's quoted words and the time" to "...and the date". `CLAUSE_C_DEFINITION` is a prefix and stays. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:114 | Task 7 (containment 0.929) |
| INF-017 (pin2) | New constants, added to the list the checker uses (`missing_from_contract`): `RELAY_LIMIT` pieces ("the coordinator now bound to the Run the worker is bound to", "a peer coordinator (WC-18)", "a Ruling halt is never asked", "never counts"), `"Ruling relayed"`, `"first step of the resume Task"`, `"relay record refused:"`, `"An `--unattended` run never writes a Ruling line itself."`, `"never supplies it"`. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:115 | Task 7 (containment 0.857) |
| INF-018 (pin3) | Date test: the contract Recording line, `ledger.md` and `qa.md` each carry the four relay record parts (quote, exact scope, date, coordinator's name), found by the word "the date" next to "the relaying coordinator's name"; a throwaway copy without "the date" is reported. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:116 | Task 7 (containment 0.769) |
| INF-019 (pin4) | Example test: the relay example in `ledger.md` (the line that starts `T2: Ruling:` and contains "relay") has an ISO date (`\d{4}-\d{2}-\d{2}`), has "T2" inside the quote, and matches `RULING_REGEX`. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:117 | Task 7 (containment 0.947) |
| INF-020 (pin5) | Mirror test: the plugin `ledger.md` and `qa.md` equal their sources in full. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:118 | Task 7 (containment 0.778) |
| INF-021 (pin6) | `src/superclaude` must still not appear in `qa.md`; the same ban is added for `ledger.md`. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:119 | Task 7 (containment 0.778) |
| INF-022 (pin7) | No new line may carry the exact phrase "coordinator's relay" without a negator. The existing `test_no_rule_text_lets_a_coordinator_relay_count` stays unchanged and passes because the new text says "a relay from a peer coordinator ... never counts" and "which relay counts". | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:120 | Task 7 (containment 0.75) |
| INF-023 (keep-worker-contract-pins) | `tests/skills/test_worker_contract.py:549-552` pins `*Freeze.* A plan is frozen when`, `*Lifting the freeze.* The freeze lifts only when`, `dispatches only if all of the following hold` and `*Placement.* The resume Task starts in the halted worktree by selector`. E4 to E7 keep all four strings. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:122 | Task 2 (containment 0.821) |
| INF-024 (verify1) | `uv run pytest tests/skills/test_confirmation_channels.py tests/skills/test_worker_contract.py -q`, then the wider `tests/skills/` run. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:153 | Task 7 (containment 0.923) |
| INF-025 (verify2) | `make sync-dev` then `make verify-sync`; `cmp` of the three plugin copies against their sources. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:154 | none (containment 0.556) |
| INF-026 (verify3) | `grep -rn 'src/superclaude' src/superclaude/skills/sc-implement-protocol/refs/qa.md src/superclaude/skills/sc-implement-protocol/refs/ledger.md` prints nothing. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:155 | Task 3 (containment 0.846) |
| INF-027 (verify4) | `git diff` shows no line added in WC-3 (lines 55 to 67 keep their numbers). | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:156 | Task 1 (containment 0.909) |
| INF-028 (pr-notes) | The exact new sentences are E2 (Relay limit), the E3 unattended sentence and the "Ruling relayed" sub-bullet of E5. The PR also states that WC-17, `--commit-tasks` and the never-counts list are unchanged, that governed issue-pipeline agents are out of the relay route, and that no live run was observed. | .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:160 | none (containment 0.429) |

Rows dropped by the evidence validator: none (0 of 28); each quote is a verbatim substring of its cited spec line.

## Findings

Each finding is graded by what changes if its text is corrected. Full text with quotes: `adversarial/merged-output.md`.

### M1 (blocking): Tasks 3 and 4 cannot pass their last criterion

- **Where:** plan lines 34, 53, 111, 133, 170; `tests/skills/test_confirmation_channels.py:28-31` and `:95-96`.
- **What:** Task 1 changes clause (c) to end "and the date", but the pin `CHANNELS[2]` in the test still ends "and the time" until Task 7 changes it. Tasks 3 and 4 each end with a criterion that runs that test file, so both fail at their position in the plan.
- **Basis for blocking:** a check the plan itself states cannot pass (broken plan check); `/sc:implement` stops on a failed criterion.
- **Fix:** move the `CHANNELS[2]` edit (plan line 170) into Task 1; Task 1 then has four edits in two files (its "File:" line and "Three edits" at plan line 32 change); add `tests/skills/test_confirmation_channels.py` to Task 1's criterion (plan line 53); drop the bullet from Task 7. Verified safe by the fault-finder: every test in that file passes after Task 1 with the edit moved, and `tests/skills/test_worker_contract.py` has no pin on "the time".

### M2 (blocking): Task 2's fallback contradicts its own check

- **Where:** plan lines 77 and 83.
- **What:** line 77 lets the executor place the settlement paragraph "at the end of item 4 (Placement) instead"; line 83 requires that `git diff` shows no change to items 1 and 4.
- **Fix:** delete the fallback sentence at line 77; reword line 83 to "the numbered items 1 and 4 (*Freeze.* and *Placement.*) keep their existing text" (the plain words "items 1 and 4" collide with the contract's condition labels (1) to (4)). `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:65` repeats the fallback; the executor follows the plan.

### M3 (medium): architecture reference goes stale

- **Where:** `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:892` and `:899`; plan lines 63 and 158.
- **What:** after Task 2 the freeze lifts on the run notes alone for "Ruling relayed" and a failed check no longer always sends the person to their own session; those two reference lines still say the opposite, and Task 6 forbids touching them.
- **Fix:** Task 6 becomes five in-line edits (719, 725, 888, 892, 899); change its count statements at plan lines 146, 148, 157 and 158 from three to five. Suggested wording for 892: `and, except for "Ruling relayed", the ledger in the matching state.` (the wording for 899 depends on M7).

### M4 (medium): the wider test run

- **Where:** `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:153`; plan line 182.
- **What:** the spec asks for "the wider `tests/skills/` run"; Task 7's last criterion runs three files. Medium because the workflow template makes final verification executor-owned and no test outside the three named files pins the edited sentences.
- **Fix:** add `uv run pytest tests/skills -q` to Task 7's last criterion with the clause "no failure that was not already red before Task 1" (nothing shows `tests/skills` is green at HEAD or after the required rebase).

### M5 (medium): PR notes have no owner

- **Where:** `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:23` and `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:160`; plan line 24.
- **What:** plan lines 19 and 24 carry the unchanged-text and governed-agent/no-live-run statements as edit constraints; nothing carries the `Refs #1078` (not `Fixes`) rule or the list of exact new sentences.
- **Fix:** a closing note in Task 7 or a Constraints line: "The PR body says `Refs #1078`, not `Fixes`, and lists the exact new sentences (E2, the E3 unattended sentence, the E5 sub-bullet)."

### M6 (medium): Task 7's pins are weaker than the plan says

- **Where:** `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:115`; plan lines 50, 171; `src/superclaude/core/WORKER-CONTRACT.md:62`; `tests/skills/test_confirmation_channels.py:65-70`.
- **What:** `never counts` already occurs at contract lines 62, 318, 393, 410 and 422, so that pin (and Task 1's grep criterion at plan line 50) can never fail. The Relay limit's exclusions, E6's new sentence and `a Ruling halt is never asked` are unpinned, so they can be deleted with every test green. The `RELAY_RECORD` pin is also satisfied by the E5 sub-bullet, so it does not guard the Recording bullet.
- **Fix:** pin `from a coordinator that no longer holds that Run, by any other route, or whose ownership cannot be resolved never counts`, `a relay alone is never a reason to ask for a second confirmation` and `a Ruling halt is never asked` (the first two are absent from the live contract today; the third only in this lowercase form, because contract line 59 reads "A Ruling halt is never asked"); use the long phrase in Task 1's criterion; pin `RELAY_RECORD` on the single `**Recording:**` line; removal cases must target one line because `text.replace(piece, "")` removes every occurrence.

### M7 (medium): E6 removes a route out for conditions (2) to (4)

- **Where:** `src/superclaude/core/WORKER-CONTRACT.md:354`; plan lines 71 and 82; `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:899`.
- **What:** E6 rewrites the item-3 failure sentence for every failure. A Ruling line the person wrote or recorded in chat that fails condition (2), (3) or (4) on the "Ruling written" path now gets "tell the person, keep the freeze" with no route out.
- **Fix (a suggestion, not a decision; the spec author or owner decides):** narrow E6 to the "Ruling relayed" path, or add conditions (2) to (4) to the own-session list for "Ruling written". The wording suggested in M3 for line 899 changes with it.

### M8, M9, M10 (notes)

- **M8:** `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:14` names REQ-1 to REQ-14 as the upstream requirements document; the parsed-only coverage of 0.33 is misleading and needs no plan change.
- **M9:** `tests/skills/test_confirmation_channels.py:257` uses `assert chat and dash`; the new relay-example test needs the same non-empty assert and a check on the quoted span; `Ruling relayed` and `relay record refused:` each occur twice after the edits, so a removal case needs to delete one copy at a time.
- **M10:** `tests/skills/test_implement_severity_static.py:296` and `:439-453` require every line with `halt`, `E-HALT-QA` or `Ruling` to match one allow-list prefix (keep those words out of new ledger line 68); `src/superclaude/commands/implement.md` has no `## Unattended mode` section at HEAD, so E5's "no `--unattended`" would become a brief-guard refusal if the rebase brings one in.

## Tier 2 run

- **Why Tier 2:** `coverage_degraded: parsed-sparse` (pre-filter) and `S_domains` 3 (rule 4); calibrated Tier 1 confidence 0.76. Engine: `legacy` (requested `panel`; gateway model ids, rule D4).
- **Reviewers (heterogeneous):** reviewer 1, analyzer lens, haiku class (3 blocking findings); reviewer 2, qa lens, opus class (2 blocking, 3 medium, 1 note). The sonnet class was removed from the reviewer pool because the executor (this session, which wrote the plan) is sonnet class; N=2 is the floor. Calibrated by the sonnet class (disjoint from the reviewers; equal to the executor class, so the three-way partition is degraded).
- **Calibration (blind):** reviewer 1 C 0.73; reviewer 2 C 0.88.
- **Debate (sc:adversarial Mode A, standard depth):** base Variant B (score 0.841 against 0.781, margin 6.0%); convergence 0.917 (11 of 12 points; one grade ruled by the judge); invariant probe: 15 findings, none HIGH, 4 MEDIUM folded into M4, M6 and M7. Artifacts: `adversarial/`.
- **`t2_model_class_diversity`:** full (three alias classes). **`t2_vendor_diversity`:** single (all Anthropic; warn-only). **`calibrator_diversity`:** full against the reviewers.
- **`degraded_components`:** `env-aliases` is not set (three aliases resolved); the engine fell back to legacy (gateway ids). `graph:empty` for every markdown lookup (codegraph does not index markdown).

## Inferred-claim audit

- `citations_inferred: 0`; no claim in this report is tagged `[INFERRED]`. Suggested directions (M7) are labelled as suggestions.

## Recommendations

### Recommendation R-001: Move the CHANNELS[2] edit into Task 1

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md`
- **Change:** drop the `CHANNELS[2]` bullet from Task 7 (line 170); add it to Task 1 as a fourth edit with `tests/skills/test_confirmation_channels.py` as a second target; add that test file to Task 1's criterion (line 53) and update Task 1's "Three edits" count (line 32).
- **Verifier:** `uv run pytest tests/skills/test_confirmation_channels.py tests/skills/test_worker_contract.py -q` passes right after Task 1.
- **Linked finding(s):** M1
- **Priority:** P0

### Recommendation R-002: Remove Task 2's fallback

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md`
- **Change:** delete the sentence at line 77; reword the criterion at line 83 to the numbered items 1 and 4 (*Freeze.* and *Placement.*) keep their existing text.
- **Verifier:** a grep for "end of item 4" in the plan finds nothing; `git diff` after Task 2 shows no change to items 1 and 4 of the section.
- **Linked finding(s):** M2
- **Priority:** P0

### Recommendation R-003: Extend Task 6 to five lines

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md`
- **Change:** add the edits for architecture reference lines 892 and 899; change the count statements at lines 146, 148, 157 and 158 from three to five (899's wording waits on M7).
- **Verifier:** after Task 6, a grep for `matching state` in the architecture reference shows the "Ruling relayed" exception at line 892.
- **Linked finding(s):** M3, M7
- **Priority:** P1

### Recommendation R-004: Add the wider test run with a baseline clause

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md`
- **Change:** add `uv run pytest tests/skills -q` with "no failure that was not already red before Task 1" to Task 7's last criterion (line 182).
- **Verifier:** the criterion names the command and the baseline clause.
- **Linked finding(s):** M4
- **Priority:** P1

### Recommendation R-005: Give the PR notes an owner

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md`
- **Change:** one Constraints line or a Task 7 closing note carrying `Refs #1078` (not `Fixes`) and the list of exact new sentences.
- **Verifier:** a grep for `Refs #1078` in the plan finds it.
- **Linked finding(s):** M5
- **Priority:** P1

### Recommendation R-006: Strengthen Task 7's pins

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md` (Task 7 and Task 1's criterion at line 50)
- **Change:** replace the bare `never counts` pin with the long exclusion phrase; add the E6 sentence and `a Ruling halt is never asked`; pin `RELAY_RECORD` on the `**Recording:**` line; require non-empty asserts and one-copy removal cases.
- **Verifier:** with each new phrase deleted from a copy of the contract, `missing_from_contract` reports it.
- **Linked finding(s):** M6, M9
- **Priority:** P1

### Recommendation R-007: Decide E6's scope

- **File:** `src/superclaude/core/WORKER-CONTRACT.md` (item 3 failure sentence) and the spec `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md` (E6)
- **Change:** the spec author or owner chooses: narrow the sentence to "Ruling relayed", or add conditions (2) to (4) to the own-session list.
- **Verifier:** a reader can find a route out for a malformed person-typed Ruling line in the contract text.
- **Linked finding(s):** M7
- **Priority:** P1

### Recommendation R-008: State the two latent constraints in the plan

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md`
- **Change:** a Constraints line: keep `halt`, `E-HALT-QA` and `Ruling` out of new ledger line 68; recheck E5's "no `--unattended`" wording after the rebase.
- **Verifier:** the Constraints section names both.
- **Linked finding(s):** M10
- **Priority:** P2

## Evidence validation

The evidence validator re-read all 106 citations (about 52 `path:line` references in this report, 26 citation objects of the merged card, 28 table rows) and dropped none (`zero-drop-flag: true` in `audit.log`: a zero-drop pass on a report this size is recorded as a flag, not as a clean signal; the validator was told to look for unfounded items and reported only wording-level notes, listed in `audit.log`). Numeric checks of the coverage section and of the `never counts` line list were correct.

## Not checked

No tests were run by the reviewers or the fault-finder; the wider `tests/skills` run and the Makefile drift checks were not read in full; no live relay run was observed (the design itself does not claim one).
