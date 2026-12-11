# Merge Execution Log

## Metadata
- Base: Variant C
- Executor: merge-executor agent
- Plan: `refactor-plan.md` (16 planned changes, auto-approved 2026-12-11T16:00:00Z)
- Merged output: `/home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/merged-output.md`
- Binding owner decisions checked against: `.dev/issues/1209/issue-summary.md`, block "Decided for this work (iteration 4)" (line 57) and REQ-1209001 to REQ-1209005 (lines 48-52)
- Changes applied: 16 of 16
- Status: success
- Timestamp: 2026-12-11T15:59:46Z

## Changes Applied

### Change 1: Numbered decisions and terms
- **Status**: Applied
- **Source**: Variant A, "Decisions taken as given" D1-D7; Variant B, D7
- **Target**: Base, "Decisions taken as given"
- **Before**: Three prose paragraphs with no ids and absolute paths.
- **After**: D1 to D9 as the plan defines them, plus a "Terms" list (paths and abbreviations, Dispatch, Run, O9, S14, REQ-1209001 to 005, V-1, V-2, and a "Proposed names" entry that marks `--handback-clear` and the new reason tokens as proposals). D3's `cli.py:201` is marked "not re-read for this spec", because it is not in the plan's verified-facts table.
- **Provenance tag**: `<!-- Source: Base (original, modified) — prose decisions restructured into a numbered list per Change #1; Variant A, "Decisions taken as given" D1-D7; Variant B, D7 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 2: FR-1, stdin interface and the attestation flag
- **Status**: Applied
- **Source**: Variant A, FR-1 (polarity reversed to default-off)
- **Target**: Base FR-1
- **Before**: Receipt-valued flags `--issue-result`, `--task-result`, `--audit-result`, `--handback`, `--retain-code`.
- **After**: `settle.sh terminal <PR> [--dispatch ID] [--handback-clear] [--match M]` reading ISSUE, TASK and AUDIT on stdin; every header edit (settle.sh:14-18, :30-38, :39, :40-41, :1133, :1256, :1263) and the helpers `once` (:72) and `need_value` (:79) as listed.
- **Provenance tag**: `<!-- Source: Variant A, FR-1 ... — merged per Change #2; ... Variant B, FR-2, corrected — merged per Change #6 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 3: FR-3, one ordered gate table
- **Status**: Applied
- **Source**: Variant A FR-3 (form); Base FR-2 to FR-6 (contents); Round 2 order
- **Target**: Base FR-2 to FR-6 ordering sentences
- **Before**: Unordered gates; "Other negative gates may return before any worker lookup".
- **After**: Gates 0 to 13 exactly as the plan's table, with the three follow-up statements (no `gh`/`orca` before gate 8, gates 3-7 only keep, first match decides paired cases). The deleted base sentence is gone. Two clarifications: "gates 1-7 make no call" is written "gates 0-7" (gate 0 also reads nothing), and the result cells of gates 5, 8 and 10 list their tokens instead of `why=...`. The base's first-row warning (settle.sh:1204-1212) and the full release predicate are kept as bullets under the table.
- **Provenance tag**: `<!-- Source: Variant A, FR-3 (one ordered table); Base (original, modified) FR-2 to FR-6 (gate contents); order agreed in debate Round 2 — merged per Change #3 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 4: FR-4, numbered Orca call sequence
- **Status**: Applied
- **Source**: Variant A FR-4; Base FR-6
- **Target**: Base FR-5 second paragraph and FR-6
- **Before**: Re-read, release, re-read in prose; parser of the release answer; unbounded "complete list".
- **After**: Five numbered steps (run-current; paged list with 10-page cap, `scope.source` `bound`, cursor cycle; re-read; one release with exit-code mapping, answer not parsed; readback). The flags sentence and the never-passed flag list are taken from "Verified facts". The "capture real JSON" rule is kept, narrowed to `worker-list` and `run-current`.
- **Provenance tag**: `<!-- Source: Variant A, FR-4 (numbered call sequence); Base (original, modified) FR-6 ... — merged per Change #4 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 5: FR-2, output line, five statuses and the token table
- **Status**: Applied
- **Source**: Variant A FR-2 (table); Variant B FR-5, FR-6 (`failed`, exit 1); Base FR-8 (handle)
- **Target**: Base FR-8
- **Before**: Four statuses, `dispatch=` key, `code=` field, 23 kept details, unknown or failed releases under exit 1 but without a `failed` status.
- **After**: `TERMINAL <status> dispatch_id=... terminal=... how=|why=... [state=...]`; table of five statuses with exits 0/0/0/0/1; 21 kept tokens (20 printed by gates plus `not_reached`); `SETTLE_FAIL usage` exit 2; `failed` never changes `closeout.status` (SKILL.md:62). `code=` dropped; the mapping moves to Terminal settlement (INV-018).
- **Provenance tag**: `<!-- Source: Variant A, FR-2 ...; Variant B, FR-5 and FR-6 ...; Base (original, modified) FR-8 ... — merged per Change #5 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ (the token set was checked against every gate of FR-3: 20 unique kept tokens, 3 failed tokens, one each for the other statuses)

### Change 6: Dispatch-id check and Orca verb allow-list
- **Status**: Applied
- **Source**: Variant B FR-2 (regex, corrected) and FR-7 (allow-list)
- **Target**: Base FR-8 "unsafe or unrepresentable identities are refused"; new FR-6
- **Before**: Unspecified refusal of unsafe identities; no verb allow-list.
- **After**: The grammar `^[A-Za-z0-9_][A-Za-z0-9_.-]*$` sits in FR-1 and FR-3 gate 0; FR-6 lists the five allowed verbs, the once-only `worker-release` and the bans (test_closeout_protocol.py:4137-4165).
- **Provenance tag**: `<!-- Source: Variant B, FR-7 (allowed Orca verbs) — merged per Change #6 -->` (and in the FR-1 tag)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 7: FR-5, done proof and receipt rules
- **Status**: Applied
- **Source**: Base FR-2; done-proof repair agreed in Round 2
- **Target**: Base FR-2 done sentence
- **Before**: `closed_now` or `already_closed` with a done note; bare closure insufficient.
- **After**: Done proofs (a), (b), (c); `reason=NOT_PLANNED` never counts; receipt rules for several `ISSUE` lines; stdin contents; `check` unchanged; the stricter rule is tied to OI-3.
- **Provenance tag**: `<!-- Source: Base (original, modified) FR-2 ...; done-proof repair agreed in debate Round 2 — merged per Change #7 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 8: FR-7 and FR-8, skill wave step, order and the direct route
- **Status**: Applied (with one in-place consistency fix, see Post-Merge Validation)
- **Source**: Variant A FR-6; Base FR-7; INV-021 repair
- **Target**: Base FR-7
- **Before**: Order sentences and conditional preflight with "reuse the task lookup and validation".
- **After**: Step (e) with its call line; runs on every run that did not STOP; wave 3 unchanged; default and flipped orders; non-atomicity; order regression test. FR-8 adds the direct-script line to refs/result.md:59-67 and the attestation sentence at :69. The "gate 5 is skipped" wording is not carried.
- **Provenance tag**: `<!-- Source: Variant A, FR-6 (step (e)); Base (original, modified) FR-7 ...; Variant A, FR-5 (cmd_task unchanged) — merged per Change #8 and Change #13 -->`; `<!-- Source: direct-script route repair ... — merged per Change #8 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ after the fix

### Change 9: FR-9, the public attestation flag
- **Status**: Applied
- **Source**: Variant A FR-7, reversed to default-off
- **Target**: Base FR-3 (transport) and base "Out of scope" ("No new public closeout flags")
- **Before**: `--handback clear|pending|unknown` script flag and `--retain-code`; public closeout arguments unchanged.
- **After**: One command option row `--handback-clear` with the attestation text; the `--dispatch` row, argument-hint and Usage line edits; the 98 + 2 = 100-line budget; the `issue.handback: none` warning (refs/result.md:46); the three hand-back states mapped to gates 4, 5 and 7; OI-11 for who may pass it. "No new public closeout flags" is removed from Out of scope.
- **Provenance tag**: `<!-- Source: Variant A, FR-7 (command option), reversed to a default-off attestation; Base (original, modified) FR-3 ... — merged per Change #9 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 10: Contract and rule wording
- **Status**: Applied
- **Source**: Variant A (Will Not, Orca scope, Will Do, WC:456 and WC:471 untouched); Variant B (O9 keep-the-pins, Terminal settlement exact edits); Base (keep list)
- **Target**: Base "Contract and rule wording"
- **Before**: Wholesale O9 replacement; "Reconcile Post-merge finish and Never wording"; "Align Not-done result"; "Remove automatic done-path coordinator retries".
- **After**: Will Not text (SKILL.md:118, closeout.md:75), Orca scope (SKILL.md:124, closeout.md:81), Will Do/Will, the "Files of this skill" row; O9 text in lower case with the two added pins; Terminal settlement edits 1 to 5 with the closed-vocabulary constraint; WC:451 and WC:458 attestation; WC:456, WC:457, WC:459 and WC:471 left alone as stated; the two docs grep rule. Step 2 of the Terminal settlement edits is written as a requirement (keep the named pins, change the subject to D2) without inventing exact sentence text, because the plan gives a method, not wording, and OI-4 owns the final wording.
- **Provenance tag**: four tags, each "— merged per Change #10"
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 11: Test plan
- **Status**: Applied
- **Source**: Variant A "Test plan" layout; Base test list; Variant B appears-once and lock tests; Round 2 changing-snapshot fake
- **Target**: Base "Test plan"
- **Before**: Named tests without line numbers; "narrow both the static forbidden-command set".
- **After**: Per file (closeout protocol: fake Orca, new tests, changed tests with lines; closeout command; worker contract), then "Live checks" V-1 and V-2. Four test bullets were filled in from the plan's own INV rows so that every "a test pins it" in the Invariant resolutions has a test-plan entry: `no_dispatch` on a person-run closeout (INV-012), an old failed Dispatch (INV-020), a rerun without done proof (INV-004), a stale closed receipt (INV-016), and the attestation transport and absent-flag tests (INV-013).
- **Provenance tag**: `<!-- Source: Variant A, "Test plan" ...; Base (original, modified) ...; Variant B ...; changing-snapshot fake from debate Round 2 — merged per Change #11 -->` and the live-checks tag
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 12: Result block, YAML snippet and the check contract
- **Status**: Applied
- **Source**: Variant A result block; Base (handle, "complete means both items settled"); Variant B (first cell `terminal`)
- **Target**: Base "Result block and check contract"
- **Before**: Five keys `dispatch`, `handle`, `status`, `detail`, `code`; STOP as `kept`/`stopped`.
- **After**: Keys `status`, `detail`, `dispatch_id`, `handle`, `state`; the YAML snippet with five statuses plus `null`; STOP prints all `null`; `SETTLE_FAIL` gives `kept`/`not_reached`; not an item; `check` unchanged with the cleanup sentence; refs/settle.md section 2 and section 8 additions.
- **Provenance tag**: `<!-- Source: Variant A, "Result block and check contract" ...; Base (original, modified) ...; Variant B ... — merged per Change #12 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 13: `cmd_task` unchanged
- **Status**: Applied
- **Source**: Variant A FR-5 (without the optional shared helper)
- **Target**: Base FR-7 "reuse the task lookup and validation before release"
- **Before**: Reuse of the task lookup before the release.
- **After**: Last bullet of FR-7: `cmd_task` output and tokens unchanged; the merged check and the Orca-run check are copied into `cmd_terminal` with a mirror comment, not extracted, because `task_out` exits (settle.sh:1136-1146).
- **Provenance tag**: in the FR-7 tag, "merged per Change #8 and Change #13"
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 14: Answers to the open questions
- **Status**: Applied
- **Source**: Variant A answers (form); Base answers (content)
- **Target**: Base "Answers to the seed brief's open questions"
- **Before**: Six short answers without FR or gate ids.
- **After**: Six answers, each ending "Reason: ...", citing FR-1 to FR-9 and gate numbers, the help sentence for question 3 and INV-022 for question 6.
- **Provenance tag**: `<!-- Source: Base (original, modified) answers 1-6 ... — merged per Change #14 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 15: Risks with likelihood and impact
- **Status**: Applied
- **Source**: Variant A, B and C risk sections
- **Target**: Base "Risks and edge cases"
- **Before**: Two prose paragraphs without likelihood.
- **After**: Fourteen bullets, one per risk the plan lists, each with likelihood, impact and mitigation.
- **Provenance tag**: `<!-- Source: Base (original, modified) risks restructured ... — merged per Change #15 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 16: "Invariant resolutions", "Open items" and the merged "Out of scope"
- **Status**: Applied
- **Source**: The plan's "Invariant resolutions" and "Open items" sections; A, B and C "Out of scope"
- **Target**: Base, new H2 sections 8 and 9; base "Out of scope"
- **Before**: Neither section existed; Out of scope held "No new public closeout flags".
- **After**: The full INV table (all 32 ids, in rows or the grouped 026/029/030 row) and OI-1 to OI-12 in the plan's wording, with two edits so they read inside one spec: the plan's "Change N" references are rewritten to the merged location (for example "Change 7" to "FR-5", "Change 11" to "Test plan", "Change 10" to "Contract and rule wording", "Change 15" to "Risks and edge cases"), and debate attributions are made neutral (debate ids such as C-005 and C-025, "this plan", "C Round 2" and "A Round 2" removed; OI-11 now says "one position ... the other ..."). Out of scope is the plan's union list.
- **Provenance tag**: three tags, each "— merged per Change #16"
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: ✅ One H1, then ten H2 headings in the plan's order (Decisions, Functional requirements, Answers, Result block and check contract, Contract and rule wording, Test plan, Risks and edge cases, Invariant resolutions, Open items, Out of scope). No H3 and no level gaps.
- Section ordering: ✅ Matches "Target structure of the merged document" exactly; the base-commit line sits under the title.
- Document flow: ✅ The body names no variant: a grep of every non-comment line for "Variant", model names, "this plan", "Change N" and debate ids (C-/X-/S-/U-nnn) finds none. Variant labels and change numbers appear only in the 25 `<!-- Source: ... -->` comments and the header.

### Internal References
- Total distinct reference ids: 63 (FR-1 to FR-10: 10; D1 to D9: 9; OI-1 to OI-12: 12; INV ids written out in full: 30, that is INV-001 to INV-028, INV-031 and INV-032, with INV-029 and INV-030 named only inside the grouped row; V-1, V-2: 2) plus named-section references ("Test plan", "Live checks", "Invariant resolutions", "Contract and rule wording", "Risks and edge cases", "Result block and check contract", "Terminal settlement").
- Resolved: all. Every FR id has its FR paragraph; every OI id has its bullet; every INV id cited in the body has a row in "Invariant resolutions" (INV-029 and INV-030 resolve to the grouped "INV-026, 029, 030" row); D1 to D9 and V-1/V-2 are defined in the Decisions and Terms list; every quoted section name exists as an H2 heading or as a bold block (the "Live checks" block in "Test plan"; "Terminal settlement" is the WC paragraph name and has its own block in "Contract and rule wording").
- Broken: 0.
- File:line citations: every citation the plan marked as verified is carried with the plan's corrected number (for example SKILL.md:118, closeout.md:75, WC:326, WC:461, test_closeout_command.py:107-108, 98-line command file, fake Orca at test_closeout_protocol.py:331-382). SKILL.md:62-67 was re-read during the merge to check the wave order. Two citations come from the plan's change text rather than its verified table and are kept as the plan wrote them: SKILL.md:41 ("Files of this skill" row) and test_worker_contract.py:5478-5479 / :6017-6021 / :5691-5699. `cli.py:201` is marked "not re-read".

### Contradiction Re-Scan
- New contradictions introduced: 0 remaining. Two were found and fixed in place:
  1. **Wave order.** The plan's "default order: issue, audit, task, terminal" contradicted FR-7's own "after (c) Task and (d) Audit" and the existing wave 2 labels (SKILL.md:65-66: (c) Task, then (d) Audit). Fixed: the default order now reads "issue, task, audit, terminal, check, result (the existing wave 2 steps (a) to (d), then (e))", with one sentence that the task step (or its preflight reads) and the audit may run in either order as long as both finish before the terminal step. The flipped order keeps the plan's sequence, which that sentence makes consistent.
  2. **Token count wording.** "21, one per keeping gate" was wrong (several gates print more than one token). Fixed: "21: the 20 that the gates of FR-3 print, plus `not_reached`".
- Checked and consistent everywhere they appear: the gate order (FR-3 table, FR-4 steps, INV-005 "gates 1-9", INV-032 "gates 0-13", Test plan paired-gate tests); the five status words (FR-2 table, YAML snippet, Answer 5, INV-018 mapping); the exit codes (`kept`, `released`, `already_gone`, `not_applicable` 0; `failed` 1; `SETTLE_FAIL usage` 2, in FR-1, FR-2, FR-3 gate 0, FR-4 step 4, Test plan, INV-027); the token set (20 printed kept tokens across gates 1-11 match the FR-2 table; the failed tokens match FR-4 steps 4-5); the key name `dispatch_id` (FR-2, result block, INV-017); `--handback-clear` (FR-1, FR-7, FR-8, FR-9, WC:451/458 lines, Test plan, OI-11).
- Not a contradiction, carried on purpose and marked as owner questions: FR-5's done rule versus WC:461's pinned sentence (OI-3); D2 versus WC:459 (OI-1); D2's wording versus the coordinator's wider scope (OI-2).

## Summary
- Total changes planned: 16
- Successfully applied: 16
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS (two in-place consistency fixes listed above; no unresolved structural, reference or contradiction failures)
