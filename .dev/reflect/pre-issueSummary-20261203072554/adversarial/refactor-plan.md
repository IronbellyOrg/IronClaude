# Refactor Plan

## Overview
- Base variant: Variant 3 (variant-3-original.md, opus:refactorer)
- Incorporated variants: Variant 1 (analyzer), Variant 2 (qa)
- Planned changes: 14
- Overall risk: Low. Every change is an additive merge or a regrade backed by debate evidence. No finding is dropped.
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/reflect/pre-issueSummary-20261203072554/merged-review-card.md`

## Target shape of the merged card (caller's contract)

1. Provenance header, written as HTML comments.
2. `# Merged plan-review card`, followed by a short header: plan path, spec path, the reviewers with their calibrated confidences, and the grading rule.
3. `## Findings`: one unified list. Each entry uses the card shape and fields `id | grade | where | spec | claim | consequence | evidence | raised by | final grade + one-line reason`. The `evidence` field keeps every original card's file:line citations VERBATIM. Each card's quote is prefixed with its card id, for example "R1-F2:". Citations the debate added follow under "debate:". The final-grade reason names which Blocking reason applies: (a) "changes a named decision / recommendation / required behaviour / acceptance check / quoted number", (b) "a required item is missing", or (c) "following the plan would lose or expose data or act outside scope".
4. `## Checked and found sound`
5. `## Rejected findings`: rejected findings and rejected sub-claims, with the refuting evidence.
6. `## Unresolved disagreements`: empty ("None").
7. `## Debate grade changes`: a short list.
8. `## Fault-finder observations not promoted`

Ids: M1 to M12, ordered Blocking, then Medium, then Note.

## Planned Changes

### Change 1 — M1: Task 3 measures a read time (Blocking)
- Source: all three cards. R1-F1, R2-F1 and R3-F1 are merged. Debate Round 2 (Advocates 1 and 2), INV-005, INV-011.
- where: plan:58,63. spec: source.md:11.
- claim: Task 3 asserts that `timing.mailbox_arrival` lies inside the sleep window. That value is the time of the coordinator's tool result that held the message, which is when the coordinator READ it. A coordinator blocked in `sleep 240` cannot run `orchestration check` until the sleep returns. So the assert fails every correct busy run, and a relay queued during the sleep but read afterwards is wrongly failed.
- consequence (merged fix): replace the assert with two conditions.
  - (i) `ledger(suite)[ask_id]["delivered_at"]` is at or after the sleep's tool-use time, and `delivered_at` plus a margin is before the sleep's tool-result time. `delivered_at` is the relay PASS START, a lower bound on arrival, rounded to the second. The margin covers the sweep (up to 110 s) and the send, about 120 s.
  - (ii) `mailbox_arrival` is at or after the sleep's tool-result time.
  - Pair the tool use and the result by id.
  - Rewrite the four unit tests: both conditions hold; `delivered_at` too early; the margin does not fit; arrival before the result. The "result not arrived" case cannot occur at assert time. Give the window fixture timestamps (test_harness.py:381-394 has none).
  - Any "indeterminate" outcome must be mapped to FAIL with a reason, or given an explicit Task 8 row. As written it has no place in plan:117 or source.md:11.
  - Do not use the worker ask time; it precedes the relay.
- evidence (verbatim):
  - R1-F1: tests/paid/timing.py:185-202 "Time of the first coordinator tool result that holds the relay message"; tests/paid/test_terminal_asks_real.py:366 blocking `sleep 240`.
  - R2-F1: tests/paid/timing.py:185-201 "Time of the first coordinator tool result"; tests/paid/test_terminal_asks_real.py:366-367 "wait for it: sleep 240. Then continue your loop as before."
  - R3-F1: tests/paid/timing.py:185-188,197; src/superclaude/cli/asks/store.py:197 `row["delivered_at"] = iso_utc(now)`.
  - debate: src/superclaude/cli/asks/commands.py:52 `now = _now()`; src/superclaude/cli/asks/relay.py:233, :241 (same `now` passed to begin_relay and finish_relay); relay.py:27-28 `SWEEP_TIMEOUT_S` 110; commands.py:18-19 (second resolution); tests/paid/test_terminal_asks_real.py:100-101 (`ledger()`).
- raised by: R1 (Blocking), R2 (Blocking), R3 (Blocking).
- final: Blocking. Reason (a): it changes the acceptance check and C5's pass rule.
- Integration: replace V3 F1. Risk: Low.

### Change 2 — M2: the 240 s sleep cannot reliably contain a `*/5` relay (Blocking)
- Source: R3-F2 (base), INV-001, INV-002, INV-006, and the Advocate 3 Round 2 computation.
- where: plan:58. spec: source.md:11.
- claim: even with M1's comparison, C5 mostly fails on a working system, for three reasons.
  - The sleep starts before the worker. Worker lag d is about 15-90 s typically, up to about 231 s (6 s launch, first-run loop up to 45 s, marker wait up to 180 s).
  - The automation fires on a wall-clock `*/5` tick whose phase has nothing to do with the sleep. `delivered_at` also trails the tick, because the precheck sweep and agent start come first.
  - Under the two-condition check about 35 s of every 300 s is usable, so about 10-15 % of working runs pass. Without the margin it is at most about 50 %.
  - The prompt sets no Bash timeout. The brief's 600000 ms instruction covers only the `orchestration check --wait` command. If the Bash tool's default limit applies, the sleep is cut short and the window is about 120 s. That default is not verified from this repo.
- consequence: Task 3 must change the busy step.
  - Either start the sleep after the marker ask appears,
  - or size it longer than 300 s plus d plus the margin (about 540 s) with an explicit Bash timeout of at most 600000 ms in the prompt.
  - Then update Task 2's needle and check the delivery against DELIVERY_LIMIT_S 600 (about 515 s fits) and the 720 s `wait_relay`.
  - Otherwise C5 records a FAIL that comes from the test design, and that FAIL also uses one of the two failures allowed before the suite halts (see M6).
- evidence (verbatim):
  - R3-F2: src/superclaude/cli/asks/net.py:18 `TRIGGER = "*/5 * * * *"`; tests/paid/test_terminal_asks_real.py:366,137; tests/paid/harness.py:68-69.
  - debate: tests/paid/harness.py:328 (6 s), :340-358 (first-run loop, 45 s cap); tests/paid/harness.py:67-70 (600000 ms tied to the check command); tests/paid/harness.py:173-184 (no timeout setting); src/superclaude/cli/asks/relay.py:27-28; commands.py:52; tests/paid/harness.py:50 (`DELIVERY_LIMIT_S` 600), :520 (wait 720 s); tests/paid/budget.py:165.
- raised by: R3 only (Blocking). Round 1: all three advocates, R3 included, said Medium. Round 2: R3 said Blocking. Fault-finder: Blocking.
- final: Blocking. Reason (a): it changes Task 3's required behaviour and design, the busy step, which plan:52 ("C5 proves the coordinator was busy when the relay arrived") rests on.
- Integration: replace V3 F2, adding the computation. Risk: Low.

### Change 3 — M3: whole-question equality reintroduces the duplicate for multi-line markers (Blocking)
- Source: R1-F2 and R3-F3; INV-003.
- where: plan:30,36 (Task 1). spec: source.md:11.
- claim: a marker ask's `question` is the whole body, the marker line plus the following option lines. The Bash `--question` is one line. Whole-question equality therefore turns a real marker-with-options copy of a Bash ask into a second `rec:` ask, the duplicate PR 1117 fixed. The current substring test is what prevents it today. The existing copy tests use one-line markers only, so the plan's acceptance stays green while the regression ships.
- consequence:
  - Compare the marker's first line (the text after `DECISION NEEDED:`) with the Bash question's first line.
  - Cut to the first line BEFORE the whitespace collapse, because the collapse turns the body's newlines into spaces. A quoted `--question` can also span lines.
  - Keep `_strip_marker` and the same-exchange rule.
  - Add a test with a marker that has option lines.
  - State that a decorated copy such as "Use A or B? (reply A/B)" now counts as a separate ask.
- evidence (verbatim):
  - R1-F2: src/superclaude/cli/sweep/asks.py:136 `body = "\n".join([rest, *lines[j + 1 : end]]).strip()`; :133 `question=body`; tests/paid/test_terminal_asks_real.py:41-44 "Line two: A: short. Line three: B: long."
  - R3-F3: src/superclaude/cli/sweep/asks.py:136,142,346; tests/sweep/test_asks.py:210,418-419,91.
  - debate: asks.py:107 (`rest` has the prefix removed); asks.py:213 (`_QUESTION_ARG` accepts a quoted multi-line value); tests/sweep/test_asks.py:91 `"Done with the plan.\n\nDECISION NEEDED: Merge PR 12?\n- A: yes\n- B: no"`. Correction: R1's `:133 question=body` is at asks.py:142.
- raised by: R1 (Blocking), R3 (Blocking). R2 recorded Task 1 as sound; that was refuted, and Advocate 2 conceded.
- final: Blocking. Reason (a): it changes Task 1's replacement rule and its "still one ask" acceptance check.
- Integration: replace V3 F3. Risk: Low.

### Change 4 — M4: Task 7 leaves the admission ceilings fixed (Blocking; R1 regraded from Medium)
- Source: R1-F3, R2-F2, R3-F4; INV-004; A-002.
- where: plan:107,111 (Task 7). spec: source.md:11 (the owner lifted the budget).
- claim: only `CAP_USD` and `CAP_CALLS` become overridable. `admit()` runs at every case start and still refuses past `ADMIT_USD` 22 or `ADMIT_CALLS` 540. The lifted budget therefore never takes effect for admission.
- consequence:
  - Make `ADMIT_USD` and `ADMIT_CALLS` overridable too, or derive them from the raised caps.
  - Test admission above the old ceilings, with unchanged defaults when the variables are unset.
  - Qualification (A-002): `EXPECTED_USD` totals about 10 USD and the estimate table is deliberately high. Whether one run reaches 22 USD is not proven. The defect stands by construction, because Task 7 exists only to make the lift effective.
- evidence (verbatim):
  - R1-F3: tests/paid/budget.py:32,34,153.
  - R2-F2: tests/paid/budget.py:31-34 "ADMIT_USD = 22.0", "ADMIT_CALLS = 540"; budget.py:153-160 admission uses those constants, not CAP_USD or CAP_CALLS.
  - R3-F4: tests/paid/budget.py:32,34,153; tests/paid/harness.py:547-548 `self.budget.admit(EXPECTED_USD[case])`; budget.py:62-67.
  - debate: tests/paid/budget.py:146,148 (`record()` uses the CAPs); tests/paid/harness.py:56-64 (`EXPECTED_USD`).
- raised by: R1 (Medium), R2 (Blocking), R3 (Blocking).
- final: Blocking. Reason (b): a required item is missing. Task 7 cannot deliver the lifted budget it exists for. Reason (a) also applies: Task 7's acceptance ("override of each cap") checks the wrong constants.
- Integration: replace V3 F4, keeping R2's "Missing" framing. Risk: Low.

### Change 5 — M5: Task 8's cleanup check can never find the automation (Blocking; R1 regraded from Medium)
- Source: R1-F7, R2-F3, R3-F5; INV-009.
- where: plan:117,122 (Task 8).
- claim:
  - The throwaway automation is named `ironclaude-ask-net-c5-<hex>`, so a search for `install-net-c5-*` can never match and the acceptance check passes while a job remains.
  - "in the scratch worktree" is also wrong. `automations list` is global, and teardown removes the scratch worktree.
  - The lead that `automations list` does not exist is wrong (all three cards).
- consequence: check by the recorded automation id, which `remove_net()` already does, or rely on `notes["automation_removed"]`. Otherwise search the global list for `ironclaude-ask-net-c5-*`.
- evidence (verbatim):
  - R1-F7: tests/paid/harness.py:489-491; src/superclaude/cli/asks/net.py:60 `runner(["automations", "list", "--json"])`; tests/paid/test_terminal_asks_real.py:396-397.
  - R2-F3: src/superclaude/cli/asks/net.py:17 `NET_NAME = "ironclaude-ask-net"`; tests/paid/harness.py:441 `name = f"{net.NET_NAME}-c5-{uuid.uuid4().hex[:6]}"`.
  - R3-F5: src/superclaude/cli/asks/net.py:17,60; tests/paid/harness.py:441,489-491,576-579.
  - debate: tests/paid/test_harness.py:275 (asserts the name starts with `ironclaude-ask-net-c5-`).
- raised by: R1 (Medium, location only), R2 (Blocking, name), R3 (Blocking, both).
- final: Blocking. Reason (a): the named acceptance check at plan:122 is vacuous. The suite's own assert at test_terminal_asks_real.py:397 does not repair the plan's check.
- Integration: replace V3 F5. Risk: Low.

### Change 6 — M6: Task 8 accepts OPEN BLOCKER, and two failures halt the suite (Blocking, weakest)
- Source: R3-F6; INV-004; X-006; U-002.
- where: plan:107,117,120. spec: source.md:11.
- claim:
  - The spec and the plan's Goal require a recorded PASS or FAIL for the paid cases. Task 8's acceptance admits "OPEN BLOCKER" rows.
  - Task 7 leaves `MAX_FAILED_CASES` at 2, so two failed cases halt the suite and every later case is skipped as OPEN BLOCKER.
  - C1 is already a known failure, and M2 makes a false C5 failure likely, so C6 would be skipped.
- consequence:
  - Require PASS or FAIL for C1 to C6.
  - Add a rule for a follow-up run of halted cases, or raise the failed-case limit for this issue.
  - Keep OPEN BLOCKER only for harness errors and the stop rules (Opus id, unknown cost), and record them as such.
- evidence (verbatim):
  - R3-F6: tests/paid/budget.py:35,165-166; tests/paid/test_terminal_asks_real.py:74-75.
  - debate: tests/paid/test_terminal_asks_real.py:84-89 (an AssertionError counts toward the limit); plan:15 (Goal).
- raised by: R3 only (Blocking). Advocates 1 and 2 confirmed it. Advocate 2 holds it as the weakest Blocking, because OPEN BLOCKER is the suite's own skip word and a deliberate plan choice.
- final: Blocking. Reason (a): the acceptance check and the required outcome differ from the spec's "PASS or FAIL".
- Integration: replace V3 F6. Risk: Low.

### Change 7 — M7: Task 2's exact match gives false "not busy" failures (Medium; R3 regraded from Note)
- Source: R1-F4 and R3-F10; INV-010.
- where: plan:44,49-50 (Task 2).
- claim: whole-command equality rejects `sleep 240 && echo done`, `timeout ...` or `cd ... && sleep 240`. The C5 prompt does not fix the exact text, so `outstanding_bash` returns None and C5 fails with "the coordinator did not start its long Bash step". That false FAIL also counts toward the failure limit.
- consequence: match `sleep 240` followed by end of command, whitespace, `&&` or `;`, which still rejects `echo sleep 240` and `sleep 2400`. If M2 changes the sleep, change the needle with it.
- evidence (verbatim):
  - R1-F4: tests/paid/test_terminal_asks_real.py:366; tests/paid/timing.py:223.
  - R3-F10: analysis/analyze-paid.md:12; tests/paid/test_terminal_asks_real.py:378.
  - debate: tests/paid/budget.py:165.
- raised by: R1 (Medium), R3 (Note). R2 recorded Task 2 as sound (withdrawn in Round 2).
- final: Medium. A real defect that changes a check's outcome, so it is not form only. Nothing named rests on the loose match (Task 2's acceptance at plan:49-50 is met either way).
- Integration: insert from V1. Risk: Low.

### Change 8 — M8: the `[ASK-RELAY]` decision is pre-set without a gate, and option a is only half applied (Medium)
- Source: R1-F5 and R3-F7.
- where: plan:22,83. spec: source.md:7.
- claim:
  - The spec says how the line is printed must be decided before any paid rerun. The plan pre-sets options a plus c, with no owner gate before Task 5 or Task 8.
  - The analysis defines option a as also putting the exact first line into the push body. Task 5 edits only the brief, which already contains the "very next reply text MUST start with" rule that failed in C1.
- consequence: either state that plan approval is the decision, or add an owner-confirmation dependency before Task 8. Task 5 should also change the relay body as option a defines it, or record why not.
- evidence (verbatim):
  - R1-F5: source.md:7; plan:22; Task 8 `Depends on` lists Tasks 1, 3, 4, 6, 7.
  - R3-F7: .dev/issues/1118/analysis/analyze-paid.md:15; tests/paid/harness.py:71-72.
- raised by: R1 (Medium), R3 (Medium).
- final: Medium. A real gap, but the plan does record a decision (plan:22), and the spec does not require an owner to take it.
- Integration: insert, merging the two framings. Risk: Low.

### Change 9 — M9: "rerun only what the suite's own rules allow" points at no mechanism (Medium; R1 regraded from Note)
- Source: R3-F8 and R1-F9; INV-007.
- where: plan:117.
- claim: `take_retry` is called only from its own unit test, and a halted suite needs a new pytest process. A rerun starts the totals at zero unless `IRONCLAUDE_PAID_SPENT_USD` and `IRONCLAUDE_PAID_SPENT_CALLS` are set. The results row's "cost and call totals" are then undefined: per attempt or cumulative.
- consequence: name the rerun procedure (a new process for the halted cases), the carry-over variables, and whether the reported totals are per attempt or cumulative.
- evidence (verbatim):
  - R3-F8: tests/paid/budget.py:168; tests/paid/test_budget.py:70; tests/paid/harness.py:526-530.
  - R1-F9: tests/paid/budget.py:35-36; tests/paid/test_terminal_asks_real.py:74-75.
- raised by: R1 (Note), R3 (Medium).
- final: Medium. A real procedural gap that affects the recorded totals, though no quoted number rests on it.
- Integration: replace V3 F8. Risk: Low.

### Change 10 — M10: Task 7's invalid-value behaviour contradicts itself (Medium)
- Source: R1-F6.
- where: plan:107 (Task 7, the invalid-value test).
- claim: "falls back with an error naming the variable, not a silent default" can be read two ways: fall back to the default with a message, or raise. A silent fall back to 25 USD would defeat the lifted budget.
- consequence: state one behaviour (raise a ValueError naming the variable).
- evidence (verbatim): R1-F6: plan:107.
- raised by: R1 (Medium). Advocates 2 and 3 confirmed it.
- final: Medium.
- Integration: insert from V1. Risk: Low.

### Change 11 — M11: the evidence path `./artifacts/paid-run/` resolves to the never-staged root `artifacts/` (Medium)
- Source: R1-F8.
- where: plan:117,120 (Task 8).
- claim: pytest runs from the repo root and `IRONCLAUDE_PAID_EVIDENCE` is used verbatim, so `./artifacts/paid-run/` lands in the project-root `artifacts/`, which is never staged. It does not land in the package's `artifacts/`.
- consequence: name the package path explicitly, as an absolute path or one relative to the repo root under `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-072255/artifacts/paid-run/`.
- evidence (verbatim): R1-F8: tests/paid/test_terminal_asks_real.py:58-61 (`IRONCLAUDE_PAID_EVIDENCE` used verbatim).
- raised by: R1 (Medium). Advocates 2 and 3 confirmed it.
- final: Medium. The evidence is not lost, only misplaced and unstaged.
- Integration: insert from V1. Risk: Low.

### Change 12 — M12: Task 6 is titled "Fail fast" but the wait is unchanged (Note)
- Source: R3-F9; INV-012.
- where: plan:91,95.
- claim/consequence: `wait_relay` still waits 720 s; only the failure message is richer. Rename the task or say so.
- evidence (verbatim): R3-F9: tests/paid/harness.py:517-521,50-53.
- raised by: R3 (Note).
- final: Note. Form only.
- Integration: keep from base. Risk: Low.

### Change 13 — Checked and found sound (union, refuted items removed)
Keep:
- The Task 4 direction (harness.py:448, :454, :470). Add INV-008: a 30 s margin cannot bill foreign sessions.
- The Task 2 callers (test_terminal_asks_real.py:372, test_harness.py:403-410).
- `detect_asks` has one production caller (probes.py:898, verified).
- The named test files and test names exist.
- The Task 5 brief is at harness.py:66-79.
- Task 6's `delivered_within_limit` is at test_terminal_asks_real.py:108-121.
- `outstanding_bash` has two callers.
- Task 4's unit test is feasible (test_harness.py:374 monkeypatches `Path.home`).
- The task order has no cycle.
- No task exceeds scope.
- Plan line references hold (asks.py:341, :234; timing.py:205; harness.py:454, :470, :66-79; test_terminal_asks_real.py:108-131, :347-397; budget.py:31-33).
- Task 1 has the "Use A" versus "Use A or B?" counterexample and the same-exchange limit. Qualify this: the rule itself is wrong for multi-line markers; see M3.
- Task 4 has the create-timing counterexample and excludes older transcripts.
- Task 6 requires a mailbox-only transcript to fail with the tail.
- `automations list` exists (net.py:60).

Remove, and move to Rejected:
- R1's "spec coverage complete except the F5 gate";
- R2's "no additional requirement-bearing span missing".

### Change 14 — Rejected findings and sub-claims
No card finding is rejected outright. Rejected sub-claims:
1. R1-F1's fix, "compare the worker ask time `when`". The ask precedes the relay (test_terminal_asks_real.py:379). All advocates agreed.
2. R3-F1's description of `delivered_at` as "the actual send time". It is the pass-start `now` (commands.py:52; relay.py:233, :241).
3. R2's checked-sound claim that Task 1 is sound. Refuted by asks.py:136,142; Advocate 2 conceded.
4. R2's checked-sound claim that Task 2 has exact positive and negative cases, offered as proof that Task 2 is sound. Qualified by M7; Advocate 2 moved to Medium.
5. R1's "spec coverage complete except the F5 gate" and R2's "no additional requirement-bearing span missing". Refuted by M6 (source.md:11 against plan:117,120).
6. The lead, raised in the run's Tier 1 pass, that `automations list` does not exist. Rejected by all three cards (net.py:60; harness.py:489-491).
7. R1-F2's line citation `:133 question=body`. The code is at asks.py:142. The finding stands.

R1-F4's regex `^sleep 240\b(?!\d)` is NOT rejected. It rejects `echo sleep 240` and `sleep 2400` and accepts a suffix, so it is an acceptable form of Change 7's fix. Cite it in M7 as an alternative.

### Content of the two closing sections of the merged card
- `## Debate grade changes` (each against the grade the raising card gave):
  - M4: R1-F3 Medium to Blocking.
  - M5: R1-F7 Medium to Blocking.
  - M7: R3-F10 Note to Medium.
  - M9: R1-F9 Note to Medium.
  - Also record that M2 (R3-F2) went from Blocking to a Round 1 majority of Medium (all three advocates, R3 included), then back to Blocking on the fault-finder's computation. Its final grade equals the card's.
- `## Fault-finder observations not promoted`:
  - NEW-1 ("indeterminate" C5 outcome): folded into M1.
  - NEW-2 (explicit timeout; about 60 s `delivered_at` lag): folded into M2.
  - NEW-3: if Task 7 reads the cap variables at import time and they stay exported, the default-cap tests in tests/paid/test_budget.py:19-30,55-62 change meaning. This depends on implementation choices, so it is not a plan defect. It is noted for M10.
  - INV-008 (Task 4 margin safe) goes under "Checked and found sound".

## Changes NOT Being Made
- C-004 Note grade (R3-F10 original): rejected. The debate settled Medium unanimously (Round 2).
- Variant 2's Blocking-only card scope: not adopted. Advocate 2 conceded it hid U-002 and C-007.
- Promotion of fault-finder NEW-1 (the "indeterminate" row) as its own finding: not made. It constrains M1's fix and is folded into M1.
- Promotion of NEW-3 (environment-dependent free tests): not made. It depends on how Task 7 is implemented, and no plan line requires import-time reading. Listed under "Fault-finder observations not promoted".

## Risk Summary
| Change | Risk | Impact | Rollback |
|---|---|---|---|
| 1-12 | Low | Finding text and grades only | Base card in variant-3-original.md |
| 13-14 | Low | Lists | Same |

## Review Status
Auto-approved (non-interactive), 2026-12-03.
