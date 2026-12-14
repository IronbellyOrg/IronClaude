# Refactoring Plan: Merge into Base (Variant 3, opus:qa)

## Overview

- Base: Variant 3 (`variant-3-opus-qa`, agent spec opus:qa), selected in `base-selection.md` (margin 6.56 points, no tiebreaker).
- Incorporating strengths from: variant 1 (opus:architect), variant 2 (sonnet:analyzer), variant 4 (sonnet:architect), the Round 2 final rules, and the Round 2.5 invariant probe (`invariant-probe.md`, 8 MEDIUM findings).
- Planned changes: 11 (C1 to C11 below).
- Risk level: Low overall. The merge edits one position paper; it changes no repository file. Every repository fact the merge adds was re-Read by the orchestrator (see "Verified anchors").
- Output: `merged-position.md` (next to `adversarial/`), with provenance comments; per-change log in `adversarial/merge-log.md`.

## Rules for the merge executor

- The merged paper must read as ONE paper that gives one recommended answer and one exact rule. Keep the base's structure (Terms, Position summary, Steelman, Evidence, Weighing, Concessions, Recommended answer, Conditions) and its file:line anchors. Do not replace a concrete anchor with a general sentence (concrete-over-generic rule).
- The paper must not claim anything the "Verified anchors" list below does not support. Where the plan below says UNVERIFIED, keep the label.
- Plain English, no em dashes, define terms on first use.

## Verified anchors (re-Read by the orchestrator on 2026-12-14; repo root `/home/coder/workspaces/worktrees/IronClaude/issue-733`)

- `src/superclaude/core/WORKER-CONTRACT.md:14` (a stop before any work writes a `failed` contract with the reason, or prints in chat only when no report directory is known), `:34` (`blocked_question` when blocked; `reason` when failed), `:38` (the contract is written on every outcome, "including stops before any other output exists"), `:39` (no report directory, or two: no work, nothing written, chat only; WC-5 gives `failed`), `:337` (brief-guard refusal: no contract, fix the brief in a new Task, at most 2 brief fixes, a third escalates), `:343` (freeze: latest implement contract `blocked`, or `failed` with any code other than `E-RESUME-NEEDED`), `:344` (frozen: no Task dispatched for that plan), `:354` (a stop with no halted task is lifted only by the person), `:373` (the coordinator escalates "a frozen plan" and runs `/sc:sweep` before it acts).
- `.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-130614/source.md:41` (UI-06: contract written on every outcome once a usable report directory is known), `:71` (`E-NO-RULING` via `--force` maps to `blocked`), `:77` (`E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` map to `failed`), `:79` (freeze exempts only `E-RESUME-NEEDED` and every `E-PLAN-NOT-REVIEWED`), `:164` and `:166` (UI-36 and UI-37: a `--plan-only` preflight returns "the status and reason the real run would give" for every refusal).
- Plan `.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-130614/TASK-WF-implUnattendedR1-20261214-130614.md`: line 28 (null plan hash, null plan path, `tasks_total` 0 depart from UI-07, listed for the owner), line 73 (Task 3: `write` without `--plan` before any source exists; refuses to overwrite), line 100 (MF-1 fixtures; missing and duplicate `--report-dir` write no contract), line 142 (Task 7 intake: `check-dir` then one `write` without `--plan`), line 170 (Task 9 makes `E-PLAN-NOT-REVIEWED` exempt from the freeze in text only; the plan never mentions the sweep).
- `src/superclaude/skills/sc-implement-protocol/SKILL.md:35` (`E-NO-SOURCE`: empty invocation, two paths, path under `.claude/skills|agents|commands`), `:36` (`E-SOURCE-MISSING`), `:37` (`E-NO-TASKS`: file exists but empty), `:39` (`E-LEGACY`), `:42` (`E-NO-RULING` row describes a mid-run stop), `:54` (unreadable or binary file gives `E-NO-TASKS`; a directory gives `E-SOURCE-MISSING`), `:60` and `:61` (`--force` stops at option parsing with `E-NO-RULING`; walk is left to right).
- `src/superclaude/cli/sweep/classify.py:91` (note "no contract read for this row; finished needs a parsed contract"), `:152-154` (a record missing any of the seven WC-4 keys gets a problem note), `:159-160` (blocked with an empty `blocked_question` is a problem), `:184-190` (every `E-` word in `reason` and `blocked_question` is a freeze code except `E-RESUME-NEEDED`), `:533-539` (policy `frozen` for any `failed` record with such a code, and for any `blocked` record whose command contains `sc:implement`), `:1105-1113` (a worktree that hosts a frozen row is a frozen plan: reported only); `src/superclaude/cli/sweep/models.py:27-35` (the seven keys include `blocked_question`); `tests/sweep/test_classify.py:453-455` (pins the frozen policy); grep of `src/superclaude` for the policy value finds only report and view code, no code that acts on it.
- `src/superclaude/commands/workflow.md:91` (workflow writes the worker record on every outcome including each pre-creation STOP, `E-NO-SOURCE` and `E-LEGACY` among them), `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md:51-53` (the "no yaml" rule is the package record), `:59` and `:71` (worker record written on every outcome; a pre-creation STOP maps to `failed`, `report_path: null`), `tests/skills/test_worker_contract.py:2341` (pins `pre-creation STOP → failed`).
- Also re-read and holding: `WORKER-CONTRACT.md:59` (a Ruling halt for `E-NO-RULING` is reported blocked whatever the policy line says), `:68` (WC-5: no contract gives `--outcome failed`), `:89` (no re-creation of an unchanged command line after three failed starts), `:171` (S9: contract present, no `worker_done` within one sweep); `source.md:29` (`--unattended` only in the option prefix or after a single existing file path), `:31` (the three new flags without `--unattended`: chat only), `:33` (UI-03: exactly one `--report-dir`, usable-directory rules, "contains neither the source nor the ledger"), `:35` (`--force` stays `E-NO-RULING`), `:37` (an `E-NO-SOURCE` for an inline prompt), `:43-62` (UI-07 fields); plan line 39 (`check-dir`, `--source` optional), line 91 (Task 4 mapping lists `E-NO-RULING` under blocked); `classify.py:304-311` (a `failed` record with a stop code is class waiting, "frozen plan" evidence), `:403-422` (a settled worker is finished only with a parsed record or a `guard refused:` body), `:470-473` (no record: class unknown, note at `:91`).

## Planned Changes

### Change 1: Replace the base's "Recommended answer" with the converged exact rule (from Round 2 final rules of variants 1 to 4)
- **Source**: `rounds/r2-variant-1.md` to `r2-variant-4.md`, section "Final rule"; `scoring-matrix.md` "Open design choices".
- **Target**: Base, section "Recommended answer" (replace).
- **Rationale**: C-001 agreed 4 of 4 (96%); the four final rules differ only in the open choices of Change 9.
- **Integration point**: Replace the four numbered items with the rule R1 to R9 written in Changes 2 to 8, stated as one exact rule set. The first sentence of the section must say: "A narrower YES: write the record when exactly one usable report directory is known, with the limits below; plain NO is not recommended."
- **Risk**: Medium (modifies the main conclusion), controlled by the listed anchors.

### Change 2: Trigger guard (from variant 2, U-006, C-007)
- **Source**: variant 2, "Recommended answer" limit 1; `source.md:29`, `:31`, `:33`.
- **Target**: Base, Recommended answer item 1 (replace).
- **Rationale**: C-007 agreed 4 of 4 (96%); variants 1 and 3 admitted their own trigger lacked the switch rule.
- **Integration point**: Rule R1. The record is written only when all hold: (a) `--unattended` is a real standalone unquoted token in a place `source.md:29` allows (the option prefix, or after a single existing file path); (b) exactly one `--report-dir` was counted among the option tokens the same scan accepts, scanning on to the first non-option token even after a refusal was found (a brief of the form `<existing file> --unattended --report-dir <dir>` therefore still counts); (c) `check-dir` accepts it; (d) the scanner finished the line. Chat-only (exact WC-4 text, `WORKER-CONTRACT.md:39`) for: a missing, duplicate or unusable report directory; `--report-dir`, `--plan-review` or `--plan-only` without `--unattended` (`source.md:31`); a tokenizer failure such as an unbalanced quote (variant 3, U-008). In all chat-only cases WC-5 still sends `worker_done --outcome failed` (`WORKER-CONTRACT.md:68`).
- **Risk**: Low.

### Change 3: Which refusals write a record, and with what status (from variant 3 base, variant 4 INV-004, diff-analysis X-004, X-009)
- **Source**: base Recommended answer item 1; `SKILL.md:35`, `:36`, `:39`, `:54`, `:60-61`; invariant probe INV-004.
- **Target**: Base, Recommended answer (new item, rule R2).
- **Rationale**: A-009 accepted 4 of 4 in substance: in an unattended record `E-NO-RULING` can only be the parse-time `--force`.
- **Integration point**: Rule R2: `E-NO-SOURCE` (empty invocation, two paths, a path under `.claude/skills|agents|commands`, an inline prompt under `--unattended`), `E-SOURCE-MISSING` (path not found, or a directory) and `E-LEGACY` write `failed` with the bare code in `reason`; `--force` (`E-NO-RULING`, raised while walking the options, `SKILL.md:60-61`) writes `blocked` (see Change 6). Also state, as a recommended addition outside the closed set of four codes (probe INV-004, unaddressed by all four papers), that a source file that exists but cannot be read maps to `E-NO-TASKS` (`SKILL.md:54`): the path is real, so the helper is called WITH `--plan <path as passed>`, `plan_sha256` is null because the bytes cannot be hashed (UI-07 already allows a null hash, `source.md:48-50`), `tasks_total` is 0, the status is `failed`, and it is NOT exempt from the freeze (it names a real plan). It needs no exception in the write guard of Change 7. A binary file that can be read is hashed as usual.
- **Risk**: Low.

### Change 4: Values the run cannot know, and the seven keys (from base, variant 2, invariant probe INV-011)
- **Source**: base Recommended answer item 2; `source.md:43-62`; `classify.py:152-154`; `models.py:27-35`.
- **Target**: Base, Recommended answer item 2 (replace and extend), rule R3.
- **Rationale**: C-004 (93%), C-005 (93%); INV-011 shows a `failed` record that omits `blocked_question` gets the note "invalid contract: missing keys".
- **Integration point**: Rule R3: the record carries all seven WC-4 top-level keys, `blocked_question: null` when not blocked; `report_path: null`; `artifacts: []`; `reason` is the bare STOP code. In the `implement:` mapping: `mode: null`, `ledger_path: null`, `plan_path: null`, `plan_sha256: null`, `plan_review: null`, `tasks_total: 0`, `tasks_complete: 0`, `halted_task: null`, `halt_reason: null`, `stop_code: <the code>`, `final_review: n/a`, `archive: n/a`, `followups: {notes_files: [], minor_count: 0, safety_scan: not-run}`, `unresolved: []`, `staging: deferred` (field shapes as `source.md:47-62`). The UI-07 block gains "or null before a plan is read" on `plan_path` and on `mode`. One sentence in the reference: `tasks_total: 0` beside a pre-plan code and `plan_path: null` means "no plan was read"; an empty file is `E-NO-TASKS` with a real path and hash (`SKILL.md:37`). `null` for `tasks_total` is the stated alternative if a consumer ever sums it.
- **Risk**: Low.

### Change 5: The freeze rule, the reaction sentence, and the sweep disclosure (from variants 1, 2, 4, U-012, X-001, A-013; probe INV-001, INV-002, INV-009, INV-014, INV-016, INV-021)
- **Source**: variants 1, 2 and 4 Round 2 final rules; `WORKER-CONTRACT.md:337`, `:343`, `:344`, `:373`; `source.md:79`; plan line 170; `classify.py:184-190`, `:533-539`, `:1105-1113`; `tests/sweep/test_classify.py:453-455`.
- **Target**: Base, Evidence E3 and Concession C7 (rewrite), and Recommended answer (new items, rules R5 and R6).
- **Rationale**: C-003 agreed 4 of 4 (91%); X-001 shows the freeze does fire on a pre-plan `failed` record in both the text and the sweep code; A-013 shows a text-only change is not complete.
- **Integration point**: Rule R5: the freeze definition in `WORKER-CONTRACT.md:343` (edited through plan Task 9, plan line 170) also exempts `E-NO-SOURCE`, `E-SOURCE-MISSING` and `E-LEGACY` from the freeze, beside `E-RESUME-NEEDED` and `E-PLAN-NOT-REVIEWED`; the unreadable-source `E-NO-TASKS` record of Change 3 is NOT exempt. `source.md` is the owner's snapshot and is not edited: the new departures (the freeze exemption for these three codes, `plan_path` and `mode` allowing null, the fixed `--force` question that departs from the UI-10 format) are added to the owner-confirmation list at plan line 28 instead. An EXEMPT record (one of the three codes) never replaces an earlier freezing record as a plan's "latest implement contract" (INV-002), so it cannot lift an earlier freeze; the `--force` record is not exempt and does freeze. The coordinator's reaction is one new bullet placed beside the guard-refusal bullet at `WORKER-CONTRACT.md:337` (and named in the escalation list at `:373`): fix the brief in a NEW Task with a NEW report directory (INV-014; a reused directory is refused by `check-dir`, so the old record would be misread as the new result), at most 2 brief fixes for the same work, then the person. Counting these fixes together with brief-guard refusals is this plan's own choice (probe INV-009 was unaddressed; the owner may count them separately); the three-failed-starts rule at `:89` still applies to an unchanged command line. `E-NO-RULING` stays frozen and goes to the person; the plan it covers is the plan the record's `command` line names (INV-001). Rule R6 (sweep): `classify.py:189-190` and `:533-539` still label these rows frozen, so the sweep shows "waiting on a person, frozen plan" and the coordinator rule at `WORKER-CONTRACT.md:373` would escalate a brief typo. The label only prints (grep of `src/superclaude` finds only report and view code; `classify.py:1105-1113`), so this is a cost in a person round trip, not an unsafe action. The freeze text at `WORKER-CONTRACT.md:343` must carry one disclosure sentence: the contract text governs dispatch, and the sweep label is a report only that still reads these rows as frozen. Then either (a) the owner adds a sweep edit as a new short Task 9b (a code-keyed exemption in `classify.py`, with NEW cases added to `tests/sweep/test_classify.py`; the case at line 453 uses `E-QA-FAIL`, keeps passing and stays as the control), or (b) a follow-up issue is filed before the pull request merges and named in the pull request body; that issue covers the `blocked` implement branch (`classify.py:536-539`) and the other commands' `failed` records with a stop code (workflow's pre-creation records already read as frozen, `classify.py:533-535`). Debate result: (b) is the default (3 of 4), (a) needs the owner's go. This is the same gap the plan already leaves for `E-PLAN-NOT-REVIEWED` (plan line 170 is text only; the plan never mentions the sweep). The package (write, freeze exemption, reaction sentence, sweep disclosure) must be presented to the owner as ONE package (INV-021).
- **Risk**: Medium (touches a shared coordinator rule).

### Change 6: The `--force` record (from variant 3 base, U-007; X-009; INV-012, INV-015)
- **Source**: base Recommended answer item 3; r2 variants 2, 3, 4 ("blocked with a fixed question", 3 of 4); r2 variant 1 ("failed", 1 of 4).
- **Target**: Base, Recommended answer item 3 (replace), rule R4.
- **Rationale**: C-002 agreed 3 of 4 at 62% (the one choice argument did not settle); three written sources name `blocked` for this code (`WORKER-CONTRACT.md:59`, `source.md:71`, and the mapping in plan Task 4, plan line 91). `source.md:35` says only that `--force` stays `E-NO-RULING`.
- **Integration point**: Rule R4: `E-NO-RULING` from `--force` writes `worker_status: blocked`, `reason: E-NO-RULING`, and a fixed `blocked_question` that is never built from ledger data: "The brief passed --force. /sc:implement never continues past a non-compliant verdict because of a flag, so the run did not start. Remove --force from the Command: line. Next: fix". The text holds no `E-` word (INV-012: the sweep reads every `E-` word as a stop code), no `ruling` option, and does NOT say "create a new Task" (INV-015: a frozen plan gets no Task until the person hands it back; variant 4's sentence is rejected). The record is valid for the sweep (`classify.py:159-160`). State plainly: if the owner prefers `failed` for this code (variant 1 reads `WORKER-CONTRACT.md:14`, a refused flag writes `failed`, as reaching `--force`; the counter is that line 14 lists person-mode flags only and `source.md:35` says implement has none), the record is still frozen and still goes to the person, so the choice changes labels, not safety; `failed` is the second choice.
- **Risk**: Medium (the one live choice).

### Change 7: The write-once guard and the tests (from variant 4, U-010; variant 3 test list; INV-011)
- **Source**: variant 4 E3 and Round 2 guard wording; base Recommended answer item 4; plan lines 73 and 100.
- **Target**: Base, Recommended answer (item rule R7) and Evidence E-section on helper cost (rewrite).
- **Rationale**: C-009 agreed 4 of 4 (93%); without the guard a forgotten `--plan` on a later exit writes a permanent null-plan record (the helper refuses to overwrite, plan line 73).
- **Integration point**: Rule R7: `write` accepts a call without `--plan` only when `--stop` is one of `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY`, `E-NO-RULING` and no `--ledger` is given; otherwise it refuses (an unreadable-source `E-NO-TASKS` call carries `--plan`, so it needs no exception). Rule R8, tests added to the plan's MF-1 set (plan line 100): the `--force` refusal gives `blocked`, a non-empty fixed question, `reason: E-NO-RULING`, no `ruling` word, no `E-` word in the question; an `E-LEGACY` refusal gives `failed`; every pre-plan `failed` record has the key `blocked_question` present and null and passes the sweep's `contract_problems` check (INV-011); a tokenizer failure writes nothing; a reused report directory is refused; `write` without `--plan` and with `--ledger` is refused; `--plan-only` with a refusal writes the same record. Also record that NO is not branch-free either (variant 2, U-005): the intake would still need a branch that skips `write`, so YES is the single uniform exit.
- **Risk**: Low.

### Change 8: Preflight, the dead-after-write case, and sibling evidence (from variants 1 and 2; U-001, U-002, U-004, X-006, X-008)
- **Source**: variant 1 E1 to E5 and U-001; variant 2 section D; `source.md:164`, `:166`; `WORKER-CONTRACT.md:171`; `classify.py:91`, `:403-422`; `workflow.md:91`; `return-contract.md:59`, `:71`; `tests/skills/test_worker_contract.py:2341`.
- **Target**: Base, "Steelman of the opposing position" point 3 and 4, and "Evidence" (new E9 and E10).
- **Rationale**: U-001 is the one argument that NO makes the issue contradict itself (High); X-006 is real only when the worker dies between the write and `worker_done`; X-008 is agreed 4 of 4.
- **Integration point**: Add E9: UI-36 and UI-37 promise that a `--plan-only` preflight returns "the status and reason the real run would give" for every refusal and "Only the contract" is written (`source.md:164`, `:166`), so under NO the preflight's most basic refusals would return no record. Add E10: with a record, the sweep shows the row as waiting on a person with the stop code in its evidence (`classify.py:304-311`); without one the row falls to class unknown with the note "no contract read for this row" (`classify.py:91`, `:470-473`); under NO the freeze rule's "latest implement contract" would silently become the previous Task's record, which describes a different run (U-003); and a record written to the wrong directory leaves the coordinator with no record at its expected path, which is the NO outcome, so YES degrades to NO at worst (U-002); state S9 lets the coordinator read a record written before a death (`WORKER-CONTRACT.md:171`, narrow edge case). Withdraw the base's E8 as a precedent for NO (already conceded in base C3) and keep the workflow evidence only on the YES side.
- **Risk**: Low.

### Change 9: Open design choices and honest limits (from scoring-matrix "Open design choices", INV-001 to INV-020)
- **Source**: `rounds/scoring-matrix.md` open choices 1 to 10; invariant probe UNADDRESSED rows.
- **Target**: Base, Concessions (extend) and "Conditions under which my answer would change" (rewrite).
- **Rationale**: Honest disclosure of what the debate did not settle.
- **Integration point**: Add to Concessions: (1) the `--force` status is a 3 to 1 split at 62% confidence; (2) the sweep edit versus follow-up issue default is the owner's; (3) how "exactly one `--report-dir`" is counted is defined here as the count among the option tokens the intake scan accepts (`source.md:29`: the option prefix, or after a single existing file path), but the sweep counts a pattern over the whole brief text (INV-008), both results are safe; (4) INV-020: the stops that stay chat-only (missing, duplicate or unusable report directory, a tokenizer failure, the three flags without `--unattended`, a reused directory, a helper that fails to run) still show as "unknown, no contract read" (`classify.py:91`) and have no coordinator route beyond `WORKER-CONTRACT.md:39`; the record removes the silent worker only for the refusals that write one. Conditions to change: plain NO wins only if (a) the owner narrows WC-4 (`WORKER-CONTRACT.md:38`) and UI-06 so that every worker command reports pre-work refusals in chat only, or (b) the owner declines the freeze exemption, drops the `--plan-only` promise of UI-37, and adds a fixed `worker_done` body prefix with a sweep rule; `tasks_total` becomes `null` if a consumer sums it; `--force` becomes `failed` if the owner rules it a refused flag.
- **Risk**: Low.

### Change 10: Remove claims shown false (diff-analysis X-001, X-003, X-004, X-010)
- **Source**: `diff-analysis.md` Contradictions.
- **Target**: Whole merged paper.
- **Rationale**: Verified false claims must not survive the merge.
- **Integration point**: Make sure the merged paper does not say: "the freeze is empty" for a pre-plan record (X-001); "`check-dir` enforces every UI-03 condition" before a source exists (X-003; say the containment rule "contains neither the source nor the ledger", `source.md:33`, has no input when no source exists, and INV-005 notes it can also be skipped when a path does exist); that `SKILL.md:42` is a pre-plan row (X-004); that `PLAN:73` gives `tasks_total` of 0 for a header-only ledger (X-010: that sentence is about `tasks_complete`).
- **Risk**: Low.

### Change 11: Provenance and housekeeping
- **Source**: `refs/artifact-templates.md` Section 6.
- **Target**: Whole merged paper.
- **Integration point**: Header comments (Provenance, Base, Merge date) and one `<!-- Source: ... -->` tag per section or significant block, naming the variant and the change number. Keep all file:line anchors. The paper's first section states the question in plain words and ends with a one-paragraph "Verdict" that a reader can copy.
- **Risk**: Low.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-001 | Variant 4's plain NO (chat only) | Conceded by variant 4 in writing; contradicts `WORKER-CONTRACT.md:14`, `:38`; `source.md:41`; `workflow.md:91`; `test_worker_contract.py:2341`. |
| C-002 | Variant 1's `failed` for `--force` | Second choice only; 3 of 4 advocates keep `blocked` (62%). Recorded in Change 6 as the alternative. |
| C-003 | Variant 4's exemption of four codes including `E-NO-RULING` | Variant 4 dropped it in Round 2 (`r2-variant-4.md`); the `--force` record stays frozen and goes to the person. |
| C-003 | Variant 2's sweep edit as a mandatory Task 9b | Needs the owner's go; kept as option (a) in Change 5. |
| C-004 | `tasks_total: null` (variants 1 and 4) | Four of four keep `0` with a meaning sentence; `null` is the stated alternative. |
| X-001 | Variant 1's "the freeze is empty" | Verified false (`WORKER-CONTRACT.md:343`, `classify.py:533-535`). |
| X-003 | Variant 1's "`check-dir` enforces every UI-03 condition" | Verified overstated (`source.md:33`, plan line 39). |
| INV-015 | Variant 4's `--force` sentence "and create a new Task" | Contradicts the freeze it keeps (`WORKER-CONTRACT.md:344`). |
| S-003, S-004, S-005 | Other papers' form choices | Form only; no effect on the decision. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | Wrong conclusion in the merged paper | Restore the base "Recommended answer" |
| 5 | Medium | A freeze rule edit proposed without the sweep gap disclosed | Remove the R5/R6 items; they are separable |
| 6 | Medium | A status choice stated as settled | State both options with the 62% split |
| 2, 3, 4, 7, 8, 9, 10, 11 | Low | A missing sentence | Re-run Step 5 for that change |

## Review Status
- [x] Auto-approved (default; `--interactive` not set)
- Approved by: auto
- Approval timestamp: 2026-12-14
