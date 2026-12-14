# Merge Execution Log

## Metadata

- Base: Variant 3 (opus:qa), `adversarial/variant-3-opus-qa.md`
- Plan: `adversarial/refactor-plan.md` (11 changes, auto-approved 2026-12-14)
- Executor: merge-executor agent
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-733/.dev/brainstorms/20261214-issue-733-decision4/merged-position.md`
- Changes applied: 11 of 11 planned
- Status: success
- Timestamp: 2026-12-14
- Inputs read in full: the base, the plan, `variant-1-opus-architect.md`, `variant-2-sonnet-analyzer.md`, `variant-4-sonnet-architect.md`, `base-selection.md`, `invariant-probe.md`, `diff-analysis.md`, `rounds/scoring-matrix.md`, `rounds/r2-variant-1.md` to `r2-variant-4.md`, and `~/.claude/skills/sc-adversarial-protocol/refs/artifact-templates.md` (Sections 5 and 6). No repository file was read or edited for content; no git command was run.

## Changes Applied

### Change 1: Replace the base's "Recommended answer" with the converged exact rule
- **Status**: Applied
- **Source**: `rounds/r2-variant-1.md` to `r2-variant-4.md`, section "Final rule"; `rounds/scoring-matrix.md` "Open design choices"
- **Target**: Base, section "Recommended answer" (replace)
- **Before**: "A narrower YES" with four numbered items (trigger, null values, fixed `--force` question, tests).
- **After**: First sentence exactly as the plan fixes it ("A narrower YES: write the record when exactly one usable report directory is known, with the limits below; plain NO is not recommended."), the base's opening paragraph kept with all its anchors, then rules R1 to R8 as one rule set, each with a requirement-level provenance tag. Position summary now states the answer first and keeps the base NO summary as "the NO case in its strongest form". Evidence intro and "Answered by R<n>" pointers on E1 to E6 make the base's NO findings read as defects the rule closes.
- **Provenance tag**: `<!-- Source: Base (original, modified) - section replaced per Change #1 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 2: Trigger guard (rule R1)
- **Status**: Applied
- **Source**: Variant 2 (sonnet:analyzer), "Recommended answer" limit 1 (U-006); r2-variant-2 "Final rule"
- **Target**: Base, Recommended answer item 1 (replaced by R1)
- **Before**: "Once `parse` and `check-dir` have accepted exactly one usable `--report-dir` ..." with chat-only for a missing, duplicate or unusable directory.
- **After**: R1 with conditions (a) to (d) copied from the plan (real `--unattended` token in a place source.md:29 allows; one `--report-dir` counted among accepted option tokens, scanning on after a refusal, with the `<existing file> --unattended --report-dir <dir>` example; `check-dir` accepts; scanner finished the line), the chat-only list (directory cases, the three flags without `--unattended`, a tokenizer failure), WC-5 still sends `failed`, and the containment-rule limit (E5). Base anchors WORKER-CONTRACT.md:39 and source.md:33 kept.
- **Provenance tag**: `<!-- Requirement R1: source = Variant 2 (sonnet:analyzer) ... Change #2 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 3: Which refusals write a record, and with what status (rule R2)
- **Status**: Applied
- **Source**: Base Recommended answer item 1; invariant probe INV-004; diff-analysis X-004, X-009, A-009
- **Target**: Base, Recommended answer (new rule R2)
- **Before**: The base listed the four codes inside item 1 with no status per trigger and no unreadable-source case.
- **After**: R2 gives each code's triggers and status (`failed` for `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY`; `blocked` for `--force`), states that `E-NO-RULING` in an unattended record can only be the parse-time `--force` and that SKILL.md:42 is a mid-run row (X-004 handled correctly), and adds the recommended `E-NO-TASKS` case for an unreadable source (called WITH `--plan`, null hash, `tasks_total` 0, `failed`, NOT exempt, no guard exception; a readable binary is hashed as usual).
- **Provenance tag**: `<!-- Requirement R2: source = Base, "Recommended answer" item 1, extended with invariant-probe INV-004 ... Change #3 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 4: Values the run cannot know, and the seven keys (rule R3)
- **Status**: Applied
- **Source**: Base Recommended answer item 2; Variant 2 r2 "Final rule"; invariant probe INV-011
- **Target**: Base, Recommended answer item 2 (replaced by R3)
- **Before**: Nulls for five `implement:` fields and zero counts; UI-07 gains a null form on `plan_path`; meaning sentence for `tasks_total: 0`.
- **After**: R3 lists the seven WC-4 top-level keys with `blocked_question: null` when not blocked (models.py:27-35, classify.py:152-154), `report_path: null`, `artifacts: []`, bare code in `reason`, and the `implement:` mapping copied exactly from the plan (all fifteen entries, `mode: null` through `staging: deferred`). Null form for `plan_path` and `mode`; meaning sentence; `null` for `tasks_total` as the stated alternative. Base anchor plan line 100 kept.
- **Provenance tag**: `<!-- Requirement R3: ... Change #4 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ (wording reconciled with Change 5, see Deviation D4)

### Change 5: Freeze rule, reaction sentence and sweep disclosure (rules R5 and R6; E3 and C7 rewritten)
- **Status**: Applied
- **Source**: Variants 1, 2 and 4 Round 2 final rules; invariant probe INV-001, INV-002, INV-009, INV-014, INV-016, INV-021; diff-analysis X-001, A-013
- **Target**: Base Evidence E3 and Concession C7 (rewrite); Recommended answer (new R5 and R6)
- **Before**: E3 cited only the contract text; C7 said the freeze on a brief typo "may be the intended design"; the base rule left the freeze unchanged.
- **After**: E3 shows the freeze fires in the contract text and in the sweep code (classify.py:184-190, :533-539, tests/sweep/test_classify.py:453-455) and keeps WORKER-CONTRACT.md:343, :337, :336. C7 says the freeze is real and is narrowed for three codes only. R5: three-code exemption beside `E-RESUME-NEEDED` and `E-PLAN-NOT-REVIEWED` in the Task 9 edit; unreadable-source `E-NO-TASKS` not exempt; source.md not edited, departures go to the plan line 28 list; an exempt record never replaces an earlier freezing record (INV-002); `--force` record frozen, its plan is the one its `command` line names (INV-001); reaction bullet beside WORKER-CONTRACT.md:337 and named at :373, NEW Task with NEW report directory (INV-014), at most 2 fixes, then the person; shared fix count stated as this rule's own choice (INV-009); WORKER-CONTRACT.md:89 still applies. R6: the sweep still labels the rows frozen; the label only prints; one disclosure sentence in the freeze text; option (a) Task 9b with the owner's go or option (b) follow-up issue before merge, named in the PR body; default (b), 3 of 4; same gap as `E-PLAN-NOT-REVIEWED` (plan line 170); one package to the owner (INV-021).
- **Provenance tag**: `<!-- Requirement R5: ... Change #5 ... -->`, `<!-- Requirement R6: ... Change #5 ... -->`, `<!-- Source: Base (original, modified) - E3 rewritten per Change #5 ... -->`, `<!-- Source: Base (original, modified) - C7 rewritten per Change #5 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 6: The `--force` record (rule R4)
- **Status**: Applied
- **Source**: Base Recommended answer item 3 (U-007); r2 variants 2, 3, 4 (`blocked`, 3 of 4); r2 variant 1 (`failed`, 1 of 4); INV-012, INV-015
- **Target**: Base, Recommended answer item 3 (replaced by R4)
- **Before**: `blocked` with a fixed sentence described in prose, ending `Next: fix`, no `ruling`.
- **After**: R4 with the exact question text from the plan ("The brief passed --force. /sc:implement never continues past a non-compliant verdict because of a flag, so the run did not start. Remove --force from the Command: line. Next: fix"), no `E-` word, no `ruling`, no instruction to start a new Task (variant 4's sentence not used anywhere in the paper), three written sources for `blocked`, the UI-10 departure on the owner list, and `failed` stated as the second choice with the reason it changes labels, not safety. The 3 to 1 split at 62% is stated in C8. Safety verdict in the Weighing section changed so it no longer says the narrower YES avoids the `--force` freeze.
- **Provenance tag**: `<!-- Requirement R4: ... Change #6 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 7: The write-once guard and the tests (rules R7 and R8; helper-cost paragraph rewritten)
- **Status**: Applied
- **Source**: Variant 4 E3 (U-010) and Round 2 guard wording; base Recommended answer item 4; Variant 2 (U-005); INV-011
- **Target**: Recommended answer (R7, R8); the base's helper-cost section (see Deviation D2)
- **Before**: Base item 4 listed three tests; the Weighing "Cost and risk" paragraph called the cost roughly even.
- **After**: R7 guard copied exactly (call without `--plan` only when `--stop` is one of `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY`, `E-NO-RULING` and no `--ledger`; otherwise refuse; unreadable-source call carries `--plan`), with a note that the guard set (four codes) is not the exempt set (three). R8 lists the plan's tests plus the base's "never writes outside a directory `check-dir` accepted" test, and the U-005 sentence. The Weighing cost paragraph now names the mis-call risk (closed by R7) and that NO also needs a branch.
- **Provenance tag**: `<!-- Requirement R7: ... Change #7 ... -->`, `<!-- Requirement R8: ... Change #7 ... -->`, `<!-- Source: Base (original, modified) - "Cost and risk" paragraph rewritten per Change #7 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 8: Preflight, dead-after-write case, sibling evidence (E9, E10; steelman points 3 and 4)
- **Status**: Applied
- **Source**: Variant 1 E2 and Weighing (U-001, U-002, U-003, X-006); Variant 2 Evidence D (U-004); diff-analysis X-008
- **Target**: Base steelman points 3 and 4; Evidence (new E9 and E10); E8
- **Before**: No preflight argument, no S9 case; E8 offered as a precedent for NO (already conceded in C3).
- **After**: E9 (UI-36 and UI-37, source.md:164, :166); E10 (classify.py:304-311 with a record; classify.py:91, :470-473 without; U-003 "latest implement contract"; U-002 scoped to the wrong-directory case; S9 at WORKER-CONTRACT.md:171). Steelman point 3 gains the package-versus-worker record distinction (refs/return-contract.md:51-53, :59); point 4 gains the S9 case. E8 kept for its anchor and marked withdrawn; workflow evidence counts only on the YES side. Silent-worker weighing and C5 qualified: a record gives a coded "waiting on a person" row, not a "finished" row.
- **Provenance tag**: `<!-- Source: Variant 1 (opus:architect), Evidence E2 ... merged per Change #8 -->`, `<!-- Source: Variant 2 (sonnet:analyzer), Evidence D ... merged per Change #8 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 9: Open design choices and honest limits (C8 to C11; Conditions rewritten)
- **Status**: Applied
- **Source**: `rounds/scoring-matrix.md` open choices; invariant probe INV-008, INV-020
- **Target**: Base Concessions (extend); "Conditions under which my answer would change" (rewrite)
- **Before**: C1 to C7; five conditions, two to plain NO.
- **After**: C8 (`--force` status 3 to 1 at 62%), C9 (sweep edit versus follow-up issue is the owner's choice, default follow-up), C10 (count of `--report-dir` defined by the intake scan, source.md:29; sweep counts over the whole brief, INV-008; both safe), C11 (INV-020: chat-only stops still read "unknown, no contract read", classify.py:91, no route beyond WORKER-CONTRACT.md:39). Conditions: plain NO only under (a) WC-4 and UI-06 narrowed for every command, or (b) freeze exemption declined plus UI-37 dropped plus a body prefix with a sweep rule; `tasks_total` null if a consumer sums it; `--force` `failed` if the owner rules it a refused flag; the base's tokenizer condition marked as adopted into R1 (d). Base anchors WORKER-CONTRACT.md:38, classify.py:403-407, WORKER-CONTRACT.md:337 kept.
- **Provenance tag**: `<!-- Source: rounds/scoring-matrix.md "Open design choices" ... merged per Change #9 -->`, `<!-- Source: Base (original, modified) - conditions rewritten per Change #9 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 10: Remove claims shown false (X-001, X-003, X-004, X-010)
- **Status**: Applied
- **Source**: `diff-analysis.md` Contradictions
- **Target**: Whole merged paper
- **Before**: The base made none of the four false claims; the risk was carrying them in from variants 1 and 4.
- **After**: Checked by search and reading: the paper never says the freeze is empty (E3, C7 and R5 say it fires); it never says `check-dir` enforces every UI-03 condition (E5 and R1 say the containment rule has no input before a source exists, plus INV-005); SKILL.md:42 is named only as a mid-run row (R2); the paper never cites plan line 73 for a `tasks_total` of 0 on a header-only ledger. Variant 4's "create a new Task" sentence appears nowhere in the paper.
- **Provenance tag**: `<!-- Source: Base (original, modified) - E5 kept; INV-005 limit added and the X-003 wording made exact per Change #10 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 11: Provenance and housekeeping
- **Status**: Applied
- **Source**: `refs/artifact-templates.md` Section 6
- **Target**: Whole merged paper
- **Before**: No provenance; the base opened with advocate metadata and an assigned NO position.
- **After**: Three header comments (Provenance, Base, Merge date 2026-12-14); 28 `<!-- Source: ... -->` tags (one per section or significant block) and 8 requirement-level tags (R1 to R8: source variant, source anchor, change number, disposition). New first section "The question and the verdict" states the question in plain words and ends with a copyable Verdict paragraph. Terms extended with plain-English definitions (worker, coordinator, Task, brief, stop code, freeze, Ruling, WC-4, WC-5, UI-NN, helper subcommands, MF-1, file paths, debate IDs). No em or en dashes (checked by search: 0).
- **Provenance tag**: `<!-- Source: Base (original, modified) - base header block ... Verdict per Change #11 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: ✅ One H1 title, nine H2 sections, no H3 or deeper heading. Items inside sections are bold-labelled paragraphs or list items (E1 to E10, C1 to C11, R1 to R8), as in the base. No orphan subsection.
- Section ordering: ✅ The question and the verdict; Terms used; Position summary; The case for YES (steelman); Evidence; Weighing; Concessions and stated limits; Recommended answer; Conditions. This is the base order (Terms, Position summary, Steelman, Evidence, Weighing, Concessions, Recommended answer, Conditions) with the new opening section required by Change 11 placed first.
- Document flow: ✅ The answer is stated in the Verdict and the Position summary, argued through E1 to E10 and the Weighing, limited in C1 to C11, and stated exactly in R1 to R8. Three headings were renamed to fit a paper whose own side is YES: "Steelman of the opposing position (YES)" to "The case for YES (steelman)", "Evidence for my position" to "Evidence", "Concessions" to "Concessions and stated limits", "Conditions under which my answer would change" to "... the answer would change".

### Internal References
- Total references checked: 112 label references outside provenance comments (E1 to E10: 38; C1 to C11: 24; R1 to R8: 48; "steelman point 3" and "steelman point 5": 2), plus the section-name references ("Recommended answer", "Concessions C4") and every debate ID (`X-NNN`, `U-NNN`, `INV-NNN`), whose source files are named in Terms.
- Resolved: all. Every E, C and R label used is defined (E1 to E10, C1 to C11, R1 to R8 each appear once as a bold label); steelman points 3 and 5 exist; "R1 (d)" points to condition (d) of R1.
- Broken: 0.

### Contradiction Re-Scan
- New contradictions introduced: 0 remaining. Six were found during the merge and resolved before writing the final text:
  1. Base Safety verdict "a narrower YES can avoid them too" would contradict R4 and R5, which keep the `--force` freeze on purpose. Rewritten: the narrower YES removes the invented question and keeps the `--force` freeze by choice.
  2. Change 4 "the UI-07 block gains ..." against Change 5 "source.md is ... not edited". R3 now says "wherever the plan writes out the UI-07 field list" and routes the departure to the plan line 28 list (Deviation D4).
  3. Freeze exemption against the `--force` record: R5 exempts exactly three codes and states the `--force` record "is not exempt and does freeze"; R4's question gives no instruction to start a new Task, so it agrees with WORKER-CONTRACT.md:344; E1 and C6 say the same. No statement exempts `E-NO-RULING`.
  4. Three exempt codes against the unreadable-source `E-NO-TASKS` case: R2 and R5 both say it is NOT exempt; R3's null `plan_path` is scoped to "the four codes of R2", so it does not clash with R2's `--plan <path as passed>`; R7 says the call carries `--plan` and needs no guard exception, and separates the four-code guard set from the three-code exempt set. The Verdict was reworded from "a missing or unusable source" to the three named codes so it cannot be read as covering an unreadable file.
  5. Steelman point 4 and C5 implied a record makes the row "finished"; E10 shows it reads "waiting on a person" while the sweep treats the code as a freeze. C5 and the silent-worker weighing now say so; steelman point 4 states only a necessary condition and was left as written.
  6. U-002 "YES degrades to NO at worst" against E1 (a correct `--force` record freezes, which NO cannot do): E10 scopes the sentence to a record written to the wrong directory.
- Honesty limits present as required: the 3 to 1 split at 62% on the `--force` status (C8, R4); the owner's choice between the sweep edit and a follow-up issue (C9, R6, Verdict); the chat-only residual cases of INV-020 (C11).

### Anchor Audit
- Method: every `file:line` token of the base was extracted and compared with the merged paper by search (automated check: 0 base anchors missing), then the compound forms (for example "WORKER-CONTRACT.md:14, 38, 39", "source.md:41, 71, 77", "classify.py:91, 410-422") and the "plan line N" forms were checked by reading (0 missing).
- Base anchors dropped: none. Change 10 removed no base anchor, because the base made none of the four false claims.
- Base anchors kept but moved or paraphrased (with reason):
  - Recommended answer item 1 (WORKER-CONTRACT.md:39; source.md:33): moved into R1 verbatim (Change 2).
  - Recommended answer item 2 (plan line 100): moved into R3 (Change 4).
  - Recommended answer item 3 (classify.py:159-160): moved into R4 (Change 6).
  - Recommended answer opening paragraph (WORKER-CONTRACT.md:14, 38; source.md:41, 71, 77; workflow.md:91; task.md:171; classify.py:91, 410-422): kept in the new opening paragraph after the fixed first sentence (Change 1).
  - E3 (WORKER-CONTRACT.md:343, :337, :336): kept in the rewritten E3 (Change 5).
  - C7 (WORKER-CONTRACT.md:343-348): kept in the rewritten C7 (Change 5).
  - Conditions (WORKER-CONTRACT.md:38; classify.py:403-407; WORKER-CONTRACT.md:337): kept in the rewritten conditions (Change 9).
  - E8 (refs/return-contract.md:53): anchor kept; inside the quoted source text the em dash was replaced by an ellipsis, with a note, to meet the no-em-dash rule (Change 11; Deviation D7).
  - Plan line 100 also appears in R8 (base item 4 test list).
- Anchors added (all in the plan's "Verified anchors" list): WORKER-CONTRACT.md:59, :89, :171, :344 (the last also in E1 of the base), :354 (base), :373 (base); source.md:29, :31, :35, :37, :43-62, :79, :164, :166; plan line 28, plan line 170; SKILL.md:35, :36, :37, :39, :42, :54, :60-61; classify.py:152-154, :184-190, :304-311, :470-473, :533-539, :1105-1113; models.py:27-35; refs/return-contract.md:51-53, :59 (base); tests/sweep/test_classify.py:453-455. Four were normalised to the exact range the list gives (Deviation D3).
- Anchors deliberately not used because they are not in the list (cited by debate ID or left out instead): SKILL.md:67-69 (INV-005, cited by ID); classify.py:137-181 (`contract_problems` is named, with the listed classify.py:152-154); refs/qa.md:249, :282, :285; classify.py:239-255, :594-605; report.py:75; models.py:50-53; source.md:47, :49, :52-53, :64, :73; plan lines 26 and 175; commands/sweep.md:16.

## Deviations logged

None of these changes the plan's decisions; each is a wording or mapping choice the plan left open, reported here instead of decided silently.

- **D1. Rule count.** Change 1 says "the rule R1 to R9 written in Changes 2 to 8", but Changes 2 to 8 define only R1 to R8 (R1 Change 2, R2 Change 3, R3 Change 4, R4 Change 6, R5 and R6 Change 5, R7 and R8 Change 7), and the task brief asks for R1 to R8. The paper has R1 to R8; no R9 was invented.
- **D2. Target of Change 7.** Change 7 targets "Evidence E-section on helper cost (rewrite)". The base has no Evidence item on helper cost; its helper cost is argued in steelman point 6 and in the Weighing paragraph "Cost and risk of a special case in the helper". The rewrite was applied to that Weighing paragraph; steelman point 6 was left as the base wrote it.
- **D3. Anchor ranges normalised to the Verified anchors list.** The plan's change text uses sub-ranges that the list does not give literally: `classify.py:189-190` (list: `:184-190`), `classify.py:533-535` and `:536-539` (list: `:533-539`), `source.md:47-62` (list: `:43-62`), and "the case at line 453" (list: `tests/sweep/test_classify.py:453-455`). The paper cites the listed ranges. `SKILL.md:60-61` is written as one range for the listed ":60 and :61". No line number outside the list was added.
- **D4. Where the UI-07 null form lives.** Change 4 says "The UI-07 block gains 'or null before a plan is read' on `plan_path` and on `mode`"; Change 5 says source.md (which holds the UI-07 block) is not edited and that this departure goes on the plan line 28 list. R3 reconciles them as "Wherever the plan writes out the UI-07 field list, `plan_path` and `mode` gain ...; source.md itself is not edited, and this departure goes on the owner's list (R5)".
- **D5. "Ten fields" of the `implement:` mapping.** The task brief speaks of ten fields; the plan's Change 4 lists fifteen entries (`mode` through `staging`). R3 copies all fifteen exactly as the plan writes them, so the ten null, zero and code fields are included unchanged.
- **D6. Follow-up issue content in R6 option (b).** The plan names the `blocked` implement branch and the other commands' `failed` records; R6 also lists "the three codes", as all three Round 2 rules that describe the follow-up do (variants 2, 3 and 4), because under option (b) nothing else changes the sweep for them.
- **D7. Base text kept beyond the plan's lists.** R8 keeps the base's test "a refused argument line never writes a record outside a directory `check-dir` accepted", which the plan's R8 list does not name (preserving base content). In E8 the em dash inside the quoted source line was replaced by an ellipsis, with a note, to meet the no-em-dash rule; the anchor is unchanged.
- **D8. Coherence edits not itemised in the plan.** "Answered by R<n>" pointers at the end of E1 to E6, the "Limit" sentence on E7, the qualifier in C5 and the silent-worker weighing, the new Safety verdict sentence, and three heading renames. Each removes a contradiction or a dangling argument found in the re-scan; none adds a claim or an anchor outside the plan.

## Summary

- Total changes planned: 11
- Successfully applied: 11
- Failed: 0
- Skipped: 0
- Deviations logged: 8 (D1 to D8; wording and mapping choices, none changes a decision of the plan)
- Post-merge validation: PASS (structural integrity PASS; internal references PASS, 0 broken; contradiction re-scan PASS, 0 remaining after 6 resolved during the merge; anchor audit PASS, 0 base anchors dropped, every added anchor in the Verified anchors list)
