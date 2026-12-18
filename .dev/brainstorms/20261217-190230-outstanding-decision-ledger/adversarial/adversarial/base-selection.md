# Base Selection

Inputs: three blind variants (A, B, C), `scoring-quant.md`, two independent qualitative passes (`scoring-qual-pass1-*.json`, `scoring-qual-pass2-*.json`), `scoring-reconciliation.json`, `scoring-record.json`, `debate-transcript.md`. Candidate IDs in original input order: A, B, C (`candidate-inputs.json`). Blind mode: no model names were shown to any evaluator.

## Quantitative Scoring (50% weight)

# Quantitative scoring (deterministic)

| Metric (weight) | Variant A | Variant B | Variant C |
|---|---|---|---|
| RC (0.3) | 1.0000 | 1.0000 | 1.0000 |
| IC (0.25) | 0.9184 | 0.9048 | 0.9863 |
| SR (0.15) | 1.0000 | 1.0000 | 1.0000 |
| DC (0.15) | 1.0000 | 1.0000 | 1.0000 |
| SC (0.15) | 1.0000 | 0.9286 | 0.9286 |
| quant_score | 0.9796 | 0.9655 | 0.9859 |

Computation details:
- A: RC 5/5 ids; IC 4 intra-variant contradictions over 49 scorable claim lines; SR 937 concrete vs 0 vague; DC 51/51 references resolved; SC 14 H2 sections (max 14)
- B: RC 5/5 ids; IC 4 intra-variant contradictions over 42 scorable claim lines; SR 738 concrete vs 0 vague; DC 41/41 references resolved; SC 13 H2 sections (max 14)
- C: RC 5/5 ids; IC 1 intra-variant contradictions over 73 scorable claim lines; SR 232 concrete vs 0 vague; DC 25/25 references resolved; SC 13 H2 sections (max 14)

Deterministic quantitative layer (scoring-protocol.md A.1) for the issue 989 adversarial run.

usage: quant.py <adversarial-dir>
Writes scoring-quant.md and scoring-quant.json. Same input, same output.

Limits of this layer, stated plainly: RC, SR and DC are 1.0 for all three variants (every variant names all REQ ids, no vague words from the A.1 list occur, every FR/NFR/section reference resolves), so only IC and SC separate the variants. IC counts the intra-variant contradictions the diff analysis found (A 4, B 4, C 1) against normative claim lines, and SC is the H2 count against the maximum (A 14, B 13, C 13). RC matched 5 REQ ids because the seed brief writes the sixth as a bare number (`REQ-989001, 989002`); this is a proxy, not an exact requirement count. The computation is deterministic (`quant.py`, run twice, identical output).

## Qualitative Scoring (50% weight): Additive Binary Rubric

Both passes used the 30 stable criterion IDs of `scoring-protocol.md` A.2 for every variant, including INV-1 to INV-5. The generated block below is the single authoritative scoring record: all six dimensions, every claim, evidence and final verdict, dimension subtotals, totals, component and combined scores, the Edge Case Floor Check and the selected ID. It is produced by `validate_scoring.py --render-report` and compared by `--report`; do not edit it.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | Covers all explicit requirements from source input is met in Variant A | Section 2 D1-D8 answer every seed open question (source of truth, format, roll-up, matching, closers, change-only view, DONE/NEXT exemption, v1 Decide/dashboard fields); section 10 maps FR-001..FR-017 to REQ-989001..989006; 3.4: 'Time to answer (seconds) = said_at - asked_at of the answered line alone, so it is computable from one record.' | NOT MET | Covers all explicit requirements from source input is not met in Variant B | Seed success criterion requires an automatic check 'without a DONE / NEXT table or an empty-decision notice', but section 6 says '--if-changed ... prints the list (or `No outstanding decisions.` once, when the list became empty)' and section 11 'Empty or missing roll-up: ... prints `No outstanding decisions.` once' | MET | Covers all explicit requirements from source input is met in Variant C | 'Decisions' section answers every seed open question (source of truth, file format, reaching the Coordinator branch, matching, closers, view location, DONE/NEXT exemption, v1 Decide and dashboard fields); 'Requirements' maps FR-001..FR-017 to REQ-989001..989006; 'Change-only presentation': 'Never print an automatic empty-decision notice.' |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failure scenarios is met in Variant A | Section 12 edge-case table: 'Restart mid-append (process killed after write, before fsync)', 'Concurrent writers (asks module and coordinator CLI)', 'Worktree retired without closeout' | MET | Addresses edge cases and failure scenarios is met in Variant B | Section 11 edge cases: 'Torn last line', 'Unreadable line before the last: the reader stops, outstanding exits 3', 'Concurrent writers', 'The same answer in chat and in the worker session' | MET | Addresses edge cases and failure scenarios is met in Variant C | 'Edge cases and invariants': 'Answer after withdrawal', 'Clock skew', 'Cut transcript or changed coverage', 'Roll-up retry'; 'Storage and write contract': 'After local append but before import, a crash leaves a retryable lag' |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites is met in Variant A | Section 1: 'Three existing components gain small hooks: the sweep's ask detector..., the asks engine module..., and coord_watch'; FR-017: 'Section 5.2 and section 6 are written into WORKER-CONTRACT.md under S14 ... before any code lands'; section 14 O-2 'blocks worktree resolution' | MET | Includes dependencies and prerequisites is met in Variant B | Section 2 'Two facts that limit the design' (asks module 45 s tick budget, coord_watch never seeded); 3.3 'UNVERIFIED: that the host cron line passes the Coordinator checkout as --root ... the plan must check the host cron line once' | MET | Includes dependencies and prerequisites is met in Variant C | 'Out of scope and open items': 'Blocking integration evidence: the live human-input boundary must provide verifiable origin receipts before automatic worker-session closure is enabled' and 'Blocking classification dependency'; 'Storage and write contract': 'Require exactly one registered checkout on branch Coordinator' |
| COMP-4 | Defines success/completion criteria | MET | Defines success/completion criteria is met in Variant A | Section 13 'Acceptance checks (run by /sc:implement QA)' items 1-7, e.g. '`superclaude decisions outstanding` on an empty folder prints zero bytes and exits 0 (REQ-989005)' | MET | Defines success/completion criteria is met in Variant B | Section 12 'Verification plan' with named unit tests, the three-layer proof for REQ-989004, and 'Live checks before release'; each decision in section 3 has a 'Falsified by:' line | MET | Defines success/completion criteria is met in Variant C | 'Test plan and acceptance checks': Acceptance A-H, e.g. 'Acceptance D: run successful checks for empty, new, unchanged, answered-last and explicitly requested states; expect silent, one list, silent, silent and an explicit response' |
| COMP-5 | Specifies what is explicitly out of scope | MET | Specifies what is explicitly out of scope is met in Variant A | Section 1 'Not built.' and section 14 'Out of scope. Detecting questions written only into files (issue 917 Track C); ... CSV export; migrating old asks.json rows into ledger files' | MET | Specifies what is explicitly out of scope is met in Variant B | Section 1 'Not built: new ask detection ...; the dashboard answer path ...; a new wake; log rotation.' and section 13 'Out of scope: ... rotation or archiving of the roll-up; committing the roll-up automatically' | MET | Specifies what is explicitly out of scope is met in Variant C | 'Out of scope and open items': 'Not built here: file-only ask detection, Decide scheduling or scoring rules, dashboard authentication and screens, database storage, cross-host replication, automatic pruning, correction/reopen workflows' |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  | 5/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | No factual errors or hallucinated claims is met in Variant A | Claims are tied to cited sources, e.g. D1 'read_store returns an empty ledger on a bad file (src/superclaude/cli/asks/store.py:48-60)', and unverified points are marked: R1 'is UNVERIFIED and is open item O-1'; O-2 'the join ... was not read for this variant' | MET | No factual errors or hallucinated claims is met in Variant B | Opening: 'Every file:line below was read in this worktree at aa218cd15. A claim I could not check is marked UNVERIFIED and no decision rests on it.'; section 2 table cites a source for every step; section 13 'Not checked: plugins/ copies; observe/ code (not read)' | MET | No factual errors or hallucinated claims is met in Variant C | 'Summary and scope' marks verified facts ('Verified safety gap: the reader in .../asks/store.py returns an empty delivery store on unreadable or malformed input') and states 'All new paths, fields and operations below are proposed'; negative evidence recorded: '.dev/issues/1298 was absent when searched with Glob' |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Technical approaches are feasible with stated constraints is met in Variant A | Section 4 'Append': lock via existing 'locked(path, lock_name="decisions.lock")', one os.write on O_APPEND plus fsync, 'O_APPEND alone is not relied on because a line can exceed 4096 bytes'; D6 reuses coord_watch instead of a second notifier as the seed requires | MET | Technical approaches are feasible with stated constraints is met in Variant B | Section 2: 'A new module has no room, so the ledger writer runs inside the asks module'; NFR-002 'finishes within 5 s for 2,000 entries, so the 45 s module budget (asks/module.py:225) is kept'; locking reuses 'locked' and 'write_atomic' | MET | Technical approaches are feasible with stated constraints is met in Variant C | 'Storage and write contract': reuses 'the existing sidecar lock with a ten-second wait', 'No operation holds two file locks at once'; capability not yet present is gated, not assumed: 'If the host cannot supply it, that closure route remains blocked and reports the reason.' |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology used consistently and accurately throughout is met in Variant A | Event names asked/answered/withdrawn/flagged/decided defined in 3.2 and used identically in 5.1, 6 (M1-M7), 10 and 12; channel values session/chat/dashboard consistent between 3.2 and table 5.2 | MET | Terminology used consistently and accurately throughout is met in Variant B | Event names and channel values defined in section 4 ('channel (chat \| worker_session \| relay \| dashboard)', 'match (tool_result \| explicit_pointer \| single_open \| named_by_cli)') are used identically in sections 5, 9 and 11 | MET | Terminology used consistently and accurately throughout is met in Variant C | Event types listed in 'Record schema v1' ('asked, classified, flagged, answered, withdrawn, presented, decide_result') and flag reasons ('ambiguous_answer', 'competing_answer', 'unknown_origin') are used with the same names in the matching, edge-case and test sections |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | NOT MET | No internal contradictions is not met in Variant A | Section 4 'Recovery': 'appends a flagged invalid_close line per affected id' contradicts section 5.1 table: 'invalid_close is computed by the fold at read time and never written' | NOT MET | No internal contradictions is not met in Variant B | 3.7 says 'Choice: one sixth sub-bullet in pragmatic.md', while section 7 says 'A fifth sub-bullet is added after the Scope sub-bullet' and the test 'becomes one bullet with five sub-bullets' | MET | No internal contradictions is met in Variant C | Empty-list handling agrees across sections: 'Change-only presentation' ('When the last question closes, durably accept the empty-list hash without rendering text'), the style text ('If the list is unchanged or empty, emit no owner-facing message'), 'Edge cases' ('Empty ledger ... produces no owner-facing message') and Acceptance D ('silent') |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims supported by evidence or rationale within the document is met in Variant A | Every decision D1-D8 carries a 'Why.' and 'Rejected.' paragraph, e.g. D4 Why: 'The current settle rule lets one human reply settle every earlier marker ask (src/superclaude/cli/sweep/asks.py:118-121, survey gap 4)' | MET | Claims supported by evidence or rationale within the document is met in Variant B | Each decision in section 3 has an 'Evidence:' line, e.g. 3.1 'asks.json lives outside any repo and is shared by every Run (store.py:1-6, :39-45); a damaged file is replaced by an empty one (store.py:48-60, RC-4)' | MET | Claims supported by evidence or rationale within the document is met in Variant C | Each decision under 'Decisions' has 'Why:' and 'Rejected:' lines, e.g. 'Why: the writer's identity is not the answerer's identity. The existing injected-prefix filter is a rejection filter, not proof of a human sender.' |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  | 5/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical section ordering is met in Variant A | Sections run 1 Summary, 2 Decisions, 3 Record format, 4 Storage, 5 Write paths, 6 Matching, 7 Change-only presentation, 8 Output-style change, 9 Interfaces, 10 Requirements, 11 Risks, 12 Edge cases, 13 Test plan, 14 Out of scope: format defined before its writers and consumers | MET | Logical section ordering is met in Variant B | 1 Summary, 2 Root-cause analysis, 3 Decisions, 4 Record format, 5 Closing authority, 6 Change-only presentation, 7 Output-style change, 8 Interfaces, 9 Requirements, 10 Risks, 11 Edge cases, 12 Verification, 13 Out of scope: root causes precede the decisions that cite them (RC-1..RC-10) | MET | Logical section ordering is met in Variant C | Headings in order: Summary and scope, Decisions, Record schema v1, Storage and write contract, Closing authority and matching rules, Change-only presentation, Output-style change, Dashboard and Decide interfaces, Requirements, Risks, Edge cases and invariants, Test plan, Out of scope |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth is met in Variant A | Numbered '## N.' sections with '### D1'..'### D8' under section 2 and '### 3.1'..'### 3.5', '### 5.1', '### 5.2'; no orphaned single subsection | MET | Consistent hierarchy depth is met in Variant B | Numbered '## N.' sections; section 3 has subsections 3.1-3.8; other sections are single-level with no orphaned subsection | MET | Consistent hierarchy depth is met in Variant C | '## Decisions' holds eight '###' subsections; all other '##' sections are single-level with no orphaned subsection |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns between sections is met in Variant A | Separate sections for storage (4), closing authority (5), matching (6), presentation (7), style change (8) and interfaces (9); D4 defers: 'Full rules in section 6' | MET | Clear separation of concerns between sections is met in Variant B | Record format (4), closing authority and matching (5), presentation (6), style wording (7) and interfaces (8) are separate; 3.7 points to 'worded in section 7' | MET | Clear separation of concerns between sections is met in Variant C | Separate sections for schema ('Record schema v1'), durability ('Storage and write contract'), authority ('Closing authority and matching rules'), presentation state ('Change-only presentation and its durable state') and consumers ('Dashboard and Decide interfaces') |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present is met in Variant A | Numbered sections with explicit cross-references: 'Full rules in section 6', 'A closed authority table (section 5.2)', 'Exact wording in section 8', FR-013 'holds exactly the two chat-presentation exceptions of section 8' | MET | Navigation aids present is met in Variant B | Numbered sections and cross-references: 'status is a fold (section 4)', 'worded in section 7', 'needs the owner's go, section 13', FR-004 'applies the matching rules of section 5' | NOT MET | Navigation aids present (table of contents, cross-references, or index) is not met in Variant C | Re-evaluation with both passes' evidence: grep of Variant C finds only generic pointers ('described below' at line 69, 'evidence above' at line 90) and no table of contents, no numbered sections and no reference to a named section. The FR/NFR lines tag REQ-989 ids, but those point to the source brief, outside the document, so they are traceability tags and not navigation inside it. No specific evidence of a navigation aid; NOT MET. |
| STR-5 | Follows conventions of the artifact type | MET | Follows conventions of the artifact type is met in Variant A | Specification with frontmatter, decisions with rejected alternatives, schema tables (3.1, 3.2), FR/NFR requirement table (10), risk table (11), invariants (12), test plan (13), out of scope (14) | MET | Follows conventions of the artifact type is met in Variant B | Specification with frontmatter, decisions with Choice/Evidence/Rejected/Falsified by, schema (4), Functional and Non-functional requirements (9), risk table (10), invariants (11), verification plan (12) | MET | Follows conventions of the artifact type is met in Variant C | Specification with decisions (Choice/Why/Rejected), schema, write contract, FR/NFR requirements, risk table with Probability/Impact/Mitigation/Detection, edge cases, test plan and out-of-scope section |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  | 4/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language is met in Variant A | Rules are stated as definite outcomes, e.g. M4: 'Every candidate gets flagged ambiguous_reply; none closes'; FR-007: '--channel dashboard exits 3 and writes nothing while DASHBOARD_ANSWERS_RELEASED is False'; no 'should consider' or 'as appropriate' found | MET | Unambiguous language is met in Variant B | Rules are definite, e.g. section 5 step 5: '\|C\| &gt; 1 and no pointer: write one flagged event, reason ambiguous_reply, candidates = C; close none.'; FR-009 'exit 0 changed, 1 unchanged, 3 damaged'; no 'should consider' or 'as appropriate' found | MET | Unambiguous language is met in Variant C | 'Requirements': 'Each requirement below is a must, not an implementation suggestion.'; rules are definite, e.g. 'Per event limit is 262,144 bytes including LF ... Equality is allowed; one byte over is refused before append.'; no 'should consider' or 'as appropriate' found |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract is met in Variant A | Section 4 Append steps (1)-(5) with exact byte limits ('One line at most 64 KiB'); section 5.1 exact commands such as 'superclaude decisions answer &lt;id&gt; --channel chat --record &lt;uuid&gt; --words "&lt;verbatim&gt;"' | MET | Concrete rather than abstract is met in Variant B | Section 6 exact output line '&lt;code&gt; \| &lt;worktree&gt; \| &lt;age&gt; \| &lt;question, first 160 characters, sanitized&gt; \| &lt;flag or -&gt;' and state file '{"v":1,"rollup":...,"fingerprint":...}'; section 4 'event_id rules' | MET | Concrete rather than abstract is met in Variant C | 'Storage and write contract': exact file '/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/decisions.jsonl', modes '0600' and '0700', byte caps '67,108,864' and '268,435,456', 'Warn through existing engine health at 75 percent' |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section has a clear purpose statement is met in Variant A | Section titles state the single purpose ('4. Storage, placement, locking, recovery', '6. Matching and ambiguity rules', '8. Output-style change') and each decision opens with a one-line '**Choice.**' | MET | Each section has a clear purpose statement is met in Variant B | Section 2 opens 'The flow today, end to end, with the link that breaks at each step.'; each decision opens with 'Choice:'; section headings name one topic ('6. Change-only presentation') | MET | Each section has a clear purpose statement is met in Variant C | Section headings name one purpose ('Change-only presentation and its durable state', 'Closing authority and matching rules') and sections open with a summary line, e.g. 'This is a proposed contract, not a description of a shipped feature.' and 'Choice:' under each decision |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Acronyms and domain terms defined on first use is not met in Variant A | D5 first uses 'the WC-3 clause it implements' and 3.1 'WC-20 scheme' without defining WC-3 or WC-20; 'S14', 'FR', 'NFR' and 'p95' (NFR-001) are also not defined; only JSONL is expanded ('JSON Lines, one event per line') | NOT MET | Acronyms and domain terms defined on first use is not met in Variant B | 3.5 first uses 'one per WC-3 channel' and FR-011 'The S14 line' without defining WC-3 or S14; FR and NFR are not expanded; only JSON Lines ('one JSON object per line') and RC codes (section 2 table) are defined | NOT MET | Acronyms and domain terms defined on first use is not met in Variant C | Re-evaluation with both passes' evidence: Variant C line 5 defines 'JSONL means one JSON object per physical line' and defines derived row and origin receipt, but 'UUID' (first used in the Record schema v1 field list), 'LF' (Storage and write contract) and the domain terms 'Run' and 'Dispatch' are used without definition. Defined on first use is only partly true; an additive binary criterion with undefined acronyms in the text is NOT MET. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps or decision points clearly identified is met in Variant A | Section 14 open items O-1..O-5, e.g. 'O-1 ... Research step: capture one typed and one orca terminal send prompt in a scratch session and diff the two user records' keys'; 'O-3 (owner decision)' | MET | Actionable next steps or decision points clearly identified is met in Variant B | Section 13 'Open items for the owner: O-1 ... changes only with his go; O-2 ... is a contract change'; section 12 'Live checks before release (each needs the owner's go)' | MET | Actionable next steps or decision points clearly identified is met in Variant C | 'Out of scope and open items': 'Blocking classification dependency: ... Obtain the actual taxonomy contract; until then null is valid'; Acceptance F: 'prove an actual host input-origin capture distinguishes direct human entry from agent terminal injection before enabling live worker-session closure' |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | MET | Identifies at least 3 risks with probability and impact assessment is met in Variant A | Section 11 table R1-R8 with Probability and Impact columns, e.g. 'R1 ... Medium \| High (executor-invented approval)' | MET | Identifies at least 3 risks with probability and impact assessment is met in Variant B | Section 10 table R1-R8 with Probability and Impact columns, e.g. 'R3 ... high \| low: entries stay open and flagged' | MET | Identifies at least 3 risks with probability and impact assessment is met in Variant C | 'Risks' table with eight rows and Probability and Impact columns, e.g. 'Crash tears an append \| Medium \| Future events become unreadable' |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | Provides mitigation strategy for each identified risk is met in Variant A | Section 11 Mitigation column filled for R1-R8, e.g. R6 'Copy only up to the last \\n of the source, under the source's lock' | MET | Provides mitigation strategy for each identified risk is met in Variant B | Section 10 Mitigation column filled for R1-R8, e.g. R5 'FR-013: resolve, require a git worktree of the same repository, open with O_NOFOLLOW' | MET | Provides mitigation strategy for each identified risk is met in Variant C | 'Risks' Mitigation column filled for every row, e.g. 'Two processes answer at once \| ... \| One locked writer; first accepted answer wins; retain conflict evidence' |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Addresses failure modes and recovery procedures is met in Variant A | Section 4 'Recovery. Nothing rewrites or deletes a damaged line automatically. superclaude decisions doctor &lt;path&gt; lists problems ... the documented manual recovery copies the file to &lt;name&gt;.jsonl.invalid-&lt;UTC time&gt;' | MET | Addresses failure modes and recovery procedures is met in Variant B | FR-003: 'a damaged asks.json ... is renamed to asks.json.invalid-&lt;time&gt; and never overwritten'; 3.3 'a crash between the two appends loses only the projection, which the next tick repairs'; section 11 'Torn last line: ... the next append first writes \\n' | MET | Addresses failure modes and recovery procedures is met in Variant C | 'Storage and write contract': 'Recovery is an explicit operator repair: preserve the original as a private evidence copy, validate a replacement containing the valid prefix, atomically replace under the same lock, then replay the original source input' |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | Considers external dependencies and their failure scenarios is met in Variant A | R8: 'Decide's decide-result/1 changes before 917 merges \| High \| Low' with 'record-decide refuses a result whose schema it does not know'; R3: 'asks.json is lost or reset (empty-on-corrupt)' | MET | Considers external dependencies and their failure scenarios is met in Variant B | R1 'The cron --root is not the Coordinator checkout'; R7 'Issue 917 changes decide-result/1 before merge'; R6 'The empty final reply on exit 1 is not allowed or shows as an error in Claude Code' | MET | Considers external dependencies and their failure scenarios is met in Variant C | 'Risks': 'Taxonomy or external Decide format changes \| Medium \| Misclassified rows or unusable comparison data'; 'Dashboard and Decide interfaces': 'Unavailable canonical source returns unavailable and applies nothing' |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Includes monitoring or validation mechanism for risk detection is met in Variant A | Section 11 Detection column, e.g. 'decisions doctor --audit lists every session closure', 'asks module reason ledger_relinked when it re-adds more than 5 ledger keys in one tick' | MET | Includes monitoring or validation mechanism for risk detection is met in Variant B | Section 10 Detection column, e.g. 'engine status reason token', 'evidence_lost flag in the view', 'a test with a symlinked target that must write nothing' | MET | Includes monitoring or validation mechanism for risk detection is met in Variant C | 'Risks' Detection column, e.g. 'Imported/source sequence mismatch and missing registered source', 'Pending view without visible receipt after restart', 'Boundary tests and engine health status' |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  | 5/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | A verdict | A claim | A evidence | B verdict | B claim | B evidence | C verdict | C claim | C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | Addresses boundary conditions for collections is met in Variant A | Section 12: 'Empty ledger (no file, or zero lines)', 'Single ask \| One asked; view shows one item', 'Max size: 21 outstanding asks \| Text view lists 20 and the line and 1 more' | MET | Addresses boundary conditions for collections is met in Variant B | Section 11: 'Empty or missing roll-up: zero entries', 'Single ask: one asked line; one reply in its session closes it with single_open', 'Max size: one line over 1 MiB is refused' | MET | Addresses boundary conditions for collections is met in Variant C | 'Edge cases and invariants': 'Empty ledger: zero events folds to zero rows', 'Single ask: its first valid observation yields one open row', 'Maximum size: an event or file exactly at its byte cap is accepted; an append that would exceed the cap is refused' |
| INV-2 | Handles state variable interactions across component boundaries | MET | Handles state variable interactions across component boundaries is met in Variant A | R3: 'asks.json is lost or reset ... asked dedupe reads the ledger under lock, not asks.json'; section 12: 'Same id, changed payload (asks.json conflict) \| No second asked; one flagged payload_conflict'; 'Answered ask seen open again by a later scan \| Status stays answered' | MET | Handles state variable interactions across component boundaries is met in Variant B | Section 11: 'An ask that reappears after it was answered (store.py:167-169 reopens the asks.json row): the ledger does not reopen'; I-3 'every event in a worktree file also exists in the roll-up' | MET | Handles state variable interactions across component boundaries is met in Variant C | 'Storage and write contract': 'Append the asked event before updating the delivery index; hold no delivery-store lock while holding a decision-file lock'; 'Edge cases': 'Answer before import: a locally answered question is copied as asked then answered' |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard condition gaps is met in Variant A | D5: 'Enforcing in the fold means a future writer (dashboard, Decide) that forgets a check still cannot close an entry'; R1: 'An agent types into a worker terminal ... so is_owner_record passes and a non-owner text closes an ask' | MET | Identifies guard condition gaps is met in Variant B | Section 2 RC-8: 'text the coordinator typed is a user record with no injected prefix, so it can settle a marker ask'; RC-10: 'the coordinator's own word can make an ask reply_observed'; section 5 adds '[COORD-TYPED]' to _INJECTED_PREFIXES | MET | Identifies guard condition gaps is met in Variant C | 'Closing authority and matching rules': 'An ordinary user-role JSON record is insufficient: an automated terminal injection can look identical.'; 'Summary and scope': the store reader 'returns an empty delivery store on unreadable or malformed input; the answer store must not copy that behavior' |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | Covers count divergence scenarios is met in Variant A | Section 12: 'Single ask \| ... count "1" in any header, not "0" or "2"', 'Count after one closes of three \| Outstanding count 2'; I1: 'seq values are 1..N with no gap and no repeat' | MET | Covers count divergence scenarios is met in Variant B | Section 11: 'Off-by-one: candidates are asks whose record index is strictly lower than R's; ... two marker lines in one record (#0, #1) are two candidates'; section 5 'Candidates C = ... ask record comes before R in record order (index, not timestamp)' | MET | Covers count divergence scenarios is met in Variant C | 'Edge cases': 'Off-by-one: source sequence starts at 1, marker index remains the detector's existing zero-based suffix, and selected option indices satisfy 0 &lt;= index &lt; option count'; storage: 'Equality is allowed; one byte over is refused before append' |
| INV-5 | Considers interaction effects when features or components combine | MET | Considers interaction effects when features or components combine is met in Variant A | Section 12: 'Decide result arrives before the human answer \| decided appended; status stays open; view hides it unless --with-decide'; 'Human answer arrives before any tick saw the ask open \| asked (late) and answered written back to back' | MET | Considers interaction effects when features or components combine is met in Variant B | Section 11: 'The same answer in chat and in the worker session: the first applied answered event sets status and time; the second is written and flagged answered_twice'; section 8 'Decide never calls asks answer; decided never changes status' | MET | Considers interaction effects when features or components combine is met in Variant C | 'Edge cases': 'Recommendation after answer: append recommendation data only; human status and human response time remain unchanged'; 'Answer after withdrawal: return a terminal-state conflict' |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| A | 28 | 30 | 0.93333333333333335 | 0.97959183673469397 | 0.9564625850340136 |
| B | 27 | 30 | 0.90000000000000002 | 0.9654761904761906 | 0.93273809523809526 |
| C | 28 | 30 | 0.93333333333333335 | 0.98586105675146762 | 0.95959719504240049 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| A | 5/5 | true |
| B | 5/5 | true |
| C | 5/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

C
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Pass 1 evaluated A, B, C; pass 2 evaluated C, B, A, each from the blind files only (neither pass read the diff analysis or the debate).

| Variant | Pass 1 met | Pass 2 met | Disagreements | Final met |
|---|---|---|---|---|
| A | 28 | 28 | 0 | 28 |
| B | 27 | 27 | 0 | 27 |
| C | 29 | 29 | 2 | 28 |

| Criterion | Variant | Pass 1 | Pass 2 | Re-evaluation (final) |
|---|---|---|---|---|
| STR-4 | C | NOT MET | MET | NOT MET: Variant C has no table of contents, no numbered sections and no cross-reference to a named section; its REQ tags point outside the document (`scoring-reconciliation.json`) |
| CLR-4 | C | MET | NOT MET | NOT MET: `JSONL` is defined but `UUID`, `LF`, `Run` and `Dispatch` are used undefined (verified by grep of variant-C.md) |

Disagreements found: 2 of 90 criterion-variant pairs. Verdicts changed by re-evaluation: 2 (each re-evaluation overturned one pass). Position bias did not move the ranking: A and B were identical in both passes. This reduces position bias; it does not establish factual correctness.

## Combined Scoring

| Variant | quant | qual (met/30) | combined | invariant met (floor >= 1) | eligible | correctness | disagreements | debate points won |
|---|---|---|---|---|---|---|---|---|
| A | 0.9796 | 0.9333 (28/30) | 0.9565 | 5/5 | True | 4/5 | 0 | 20 |
| B | 0.9655 | 0.9000 (27/30) | 0.9327 | 5/5 | True | 4/5 | 0 | 28 |
| C | 0.9859 | 0.9333 (28/30) | 0.9596 | 5/5 | True | 5/5 | 2 | 28 |

- Top two eligible: C (0.9596) and A (0.9565)
- Margin: 0.0031 (0.31 percentage points); tiebreaker needed: yes
- Tiebreaker result: level 1 (debate performance): C won 28 points, A won 20 (of 78)
- Selected base: Variant C
- Floor suspended: False

The margin of 0.0031 is inside the 5 percent band, so the A.4 tiebreaker applied. Level 1 (debate performance) separates C (28 points won of 78) from A (20 points won) by 10.3 percent of all points (8 of 78), which is above the 5 percent bar, so level 2 and level 3 were not needed. Variant B also won 28 points but scored 0.0269 below C and was not in the top two.

## Selected Base: Variant C (agent spec 3: backend persona)

### Selection Rationale

- Highest combined score: C 0.9596, A 0.9565, B 0.9327. C and A tie on the rubric (28 of 30 each); C leads on the quantitative layer (IC 0.9863 against A's 0.9184, one intra-variant contradiction against four).
- Won the A.4 tiebreaker on debate performance (28 against 20 points) and has the best correctness subtotal (5 of 5; A and B 4 of 5).
- All three variants pass the invariant floor (5 of 5 each), so no variant was excluded.
- The debate agreed on 76 of 78 points (97.4 percent) and every HIGH invariant finding was closed by a concrete rule in Round 3; those rules are the merge's main correction to the base.
- Caveat the merge must carry: C won only 28 of 78 points and B won 28 too; the winning approach on many points is not C's. The base gives the skeleton and the strictest data-integrity rules; the refactor plan takes the rest from A and B.

### Strengths to Preserve from Base

- A-001 (L3, 68%): Local disk only, short writes, fsync, bounded lock wait.
- A-002 (L3, 55%): Changed body under one id is a conflict needing new id.
- A-003 (L3, 55%): Only C names any mechanism; merge adds owner-only `corrected` event.
- A-006 (L3, 75%): Null plus reason when time missing or negative.
- A-007 (L3, 68%): CHANGED: lag must be bounded (300 s cadence), scan time shown, chat closer immediate.
- C-001 (L3, 70%): Worktree file truth; recording never depends on Coordinator checkout reachability.
- C-015 (L3, 66%): CHANGED: owner must name question; answer after withdrawal is a flagged conflict.
- C-018 (L3, 70%): New asks change the list; fingerprint excludes age and scan time.
- C-020 (L2, 78%): CHANGED: A and C both silent; C also durably accepts empty state.
- C-025 (L3, 70%): Idempotent response_id and distinct refusal results.
- C-028 (L2, 68%): Separate `classified` event with taxonomy_version; 1298 is not taxonomy.
- C-029 (L3, 65%): Null plus reason, never scan time, no clamping.
- C-030 (L3, 71%): Refuse, never truncate owner words; warn at 75 percent.
- C-033 (L3, 66%): Evidence-preserving repair procedure; A's doctor close second.
- C-035 (L3, 71%): fsync, directory sync, short writes, never two locks held.
- C-036 (L3, 65%): Registered identity, symlinks rejected, 0600/0700.
- S-007 (L1, 65%): CHANGED: honest "estimates" label is substance; numbering is trivial to add.
- X-001 (L3, 80%): CHANGED: A and C silent; C adds durable empty-state acceptance.
- X-004 (L3, 67%): Verbatim owner words are the point; refuse never cut.
- X-005 (L3, 70%): Worktree truth plus replayable roll-up and missing-evidence rule.
- X-006 (L3, 91%): 214 Orca notices recorded `origin.kind: human`, `promptSource: typed`; predicate accepts them.
- X-007 (L3, 70%): CHANGED: unprovable origin means sole-open free text stays open; A's flag route added.
- X-009 (L3, 70%): Clause (c) has no release gate; relays already typed into worker terminals.
- X-011 (L1, 70%): Issue 1298 title is plain-language documents (confirmed by B's advocate).
- X-015 (L3, 55%): C names a mechanism; merge adds a `corrected` event.
- X-018 (L3, 71%): CHANGED: view state must be per root, as engine and watcher state already are.
- X-019 (L3, 75%): Prefix cannot prove origin; typed injection recorded identical to keystrokes.
- X-021 (L3, 70%): Discover sources from registered worktrees, not damageable asks.json keys.

### Strengths to Incorporate from Non-Base Variants

#### From Variant A (won points)

- C-002 (L2, 73%): Closed status set plus open annotations; `corrected` fits its version rule.
- C-005 (L2, 68%): Folder of byte mirrors: replication is copy plus prefix check, no merge.
- C-006 (L3, 68%): Tick copy bounds loss, closeout copy before retire; add C's completeness rule.
- C-011 (L3, 70%): CHANGED: flag with words kept; B's advocate conceded unapplied `answered` traps readers.
- C-013 (L3, 62%): O-1 answered "cannot tell apart"; A's unverified_source flag plus owner-confirm route applies.
- C-014 (L3, 68%): CHANGED: same rule as B plus explicit chat-closer path before Dispatch reply.
- C-016 (L3, 66%): First wins plus owner flag-resolution `match: confirmed`.
- C-021 (L2, 71%): CHANGED: six sweep-only qualifiers (pragmatic.md 123-167) would contradict a second exception.
- C-024 (L2, 66%): One versioned view function; add C's completeness fields.
- C-027 (L2, 71%): Hiding recommendations protects the human-time measurement.
- C-031 (L3, 55%): CHANGED: newline-first safe because retry finds same key and body; add `torn_tail` flag.
- C-032 (L3, 70%): Reader keeps reading, names damage, never returns empty.
- S-002 (L2, 55%): Skeleton with both Storage section and Test plan; B lacks storage.
- S-005 (L2, 55%): Labelled storage sub-rules; C fuller but flat; B has none.
- S-006 (L1, 68%): "Ties to" column maps every requirement to a REQ id.
- S-008 (L2, 68%): Invariants I1-I6 stated as test assertions plus edge table.
- S-009 (L2, 55%): Named files plus runnable acceptance checks per requirement.
- S-011 (L1, 60%): Each open item names exactly what it blocks.
- X-003 (L3, 55%): Retry with deterministic key makes repaired fragment harmless; refusal stops all recording.
- X-020 (L3, 71%): Detector suppresses marker copy, keeps `tu:` id (`sweep/asks.py:344-370`); C conceded.

#### From Variant B (won points)

- A-004 (L3, 62%): CHANGED: change decision in code via exit codes at existing net-status moments.
- A-005 (L2, 76%): Only B flags zero-text reply UNVERIFIED with live check.
- C-003 (L2, 70%): Flat plain-word envelope with readable event_id.
- C-004 (L3, 68%): Readable deterministic event_id; add C's same-key-different-body conflict.
- C-007 (L2, 68%): Commit locally on Coordinator; fork is PUBLIC, so never push without owner go.
- C-008 (L3, 55%): CHANGED: typable `q-` pointer becomes main path once free-text worker replies only flag.
- C-009 (L2, 71%): Short code is quotable by a person; full ids are not.
- C-010 (L3, 57%): Each named code closes its own ask.
- C-012 (L3, 60%): Text read from cited record; add host-field filter rejecting notices.
- C-017 (L2, 81%): `sweep-engine.md:9`: watcher first scan "never complete on this host".
- C-019 (L3, 55%): CHANGED: only store-on-print is producible in v1; transcript-checked view id later.
- C-022 (L3, 65%): Automated turn only; person requests print list with ordinary formatting.
- C-023 (L2, 65%): Extending `superclaude asks` avoids a second command group.
- C-026 (L2, 63%): Provisional nullable fields fit unlanded issue 917.
- C-034 (L3, 70%): Rename damaged file, label possible duplicates, keep relaying.
- C-037 (L2, 73%): CHANGED: `WORKER-CONTRACT.md:157` "re-reported every 15 minutes" contradicts change-only; must be replaced.
- C-038 (L2, 60%): CHANGED: authority proof matters most; predicate fails on real orchestration-notice records.
- S-001 (L1, 70%): Commit pin `checked_at` makes every citation reproducible.
- S-003 (L2, 76%): "Falsified by" gives each decision a concrete overturning test.
- S-004 (L2, 85%): RC trace; RC-8 now confirmed by transcript data showing injected text recorded as typed.
- S-012 (L1, 76%): file:line on nearly every claim, inline UNVERIFIED markers.
- X-002 (L3, 62%): Automated turns exempt; requests print list ordinarily per REQ-989005 "or request".
- X-008 (L2, 81%): Watcher unseeded as standing condition (`sweep-engine.md:9`).
- X-010 (L2, 70%): Owner asked Coordinator-branch roll-up; public fork means local commit, no automatic push.
- X-012 (L3, 65%): REQ-989005: show on change; a new ask changes the list.
- X-013 (L2, 71%): CHANGED: plain-word flat keys meet minimal syntax and read better than A's abbreviations.
- X-016 (L2, 57%): Stages nothing; A contradicts itself on tracked files.
- X-017 (L3, 65%): B's fingerprint drives `--if-changed`; A's has no consumer.

#### Unresolved by vote (settled by the Round 3 positions)

- S-010 (L1, 0%): 
- X-014 (L1, 0%): 
- S-010: B's envelope with A's complete example records and C's test that parses every example and rejects placeholders (all three advocates agree)
- X-014: "fifth" sub-bullet (A's reading; all three agree)

Round 3 rules that apply on top of every winner above (the HIGH invariant closures): `INV-001` one authoritative copy per event, `Coordinator.jsonl` is a registered source; `INV-004` exit 1 never means unchanged (unchanged = exit 0 plus one sentinel line, failures exit 3); `INV-005` a selection answer needs a successful result with a readable option; `INV-008` the fold orders closing events (evidence time, channel rank, source, line) and flags `double_close`; `INV-012` a forward per-file cursor so asks answered between ticks still get an `asked` event; `INV-021` one shared machine-prefix constant refused by detector and closers; `INV-022` a code closes only when bound to its own answer span.
