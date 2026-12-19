# Merge Execution Log

## Metadata
- Base: Variant C (agent spec 3, backend persona), `blind/variant-C.md` (290 lines)
- Donors: Variant A (architect persona), `blind/variant-A.md`; Variant B (analyzer persona), `blind/variant-B.md`
- Plan: `refactor-plan.md` (Changes 1 to 34, auto-approved 2026-12-17T20:30:00Z)
- Rule sources also read: `rounds/round-3-advocate-A.md`, `round-3-advocate-B.md`, `round-3-advocate-C.md`, `invariant-probe.md`, `seed-brief.md`, `diff-analysis.md` (contradiction table X-001 to X-021)
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/brainstorms/20261217-190230-outstanding-decision-ledger/adversarial/merged-output.md` (885 lines, 15 numbered sections, 86 headings)
- Executor: merge-executor agent
- Changes applied: 34 of 34 planned (0 partial, 0 skipped, 0 failed)
- Status: success
- Timestamp: 2026-12-17T21:00:00Z
- Code facts re-read by the executor for citations: `src/superclaude/cli/asks/store.py:60-73` (`payload_hash`), `src/superclaude/cli/sweep/asks.py:30-209` (prefixes, nudges, `_is_human_reply`, marker and selection detectors), `src/superclaude/cli/engine/state.py` (`locked` at line 33, `write_atomic` 65, `private_umask` 109, `root_key` 124, `state_base` 129, `engine_dir` 139), `src/superclaude/output-styles/pragmatic.md:40-45`. Real example hashes and short codes were computed with `uv run python` calling `superclaude.cli.asks.store.payload_hash`.

## Changes Applied
Validation legend: "Structural" = heading level and numbering checked; "References" = every id and section reference in the touched text resolves; "Contradictions" = re-scan found no new conflict, or the conflict named was fixed.

### Change 1: Numbered frame, frontmatter, table of contents and citation style
- **Status**: Applied
- **Source**: Variant B frontmatter (lines 1-7) and citation sentence (line 11); Variant A numbered skeleton
- **Target**: Base, whole document; front matter, ToC, section 1
- **Before**: Unnumbered headings, H1 "backend specification variant", no ToC, no commit pin; base line 289 process note
- **After**: Frontmatter (`issue`, `source`, `checked_at: aa218cd15`, `status: proposed`), H1 "Outstanding-decision ledger: merged specification", 15 numbered sections, ToC of 84 anchor links, B's citation sentence opening section 1; base line 289 deleted; base line 13 kept at the end of 1.4
- **Provenance tag**: `<!-- Source: new (criterion STR-4), merged per Change 1 -->` and section 1 tag
- **Validation**: Structural PASS | References PASS (84 ToC links, 0 broken) | Contradictions PASS

### Change 2: Terms and abbreviations section
- **Status**: Applied
- **Source**: new (criterion CLR-4)
- **Target**: new section 2
- **Before**: Section did not exist; UUID, LF, Run, Dispatch undefined
- **After**: Two-column table of 55 term rows covering every term the plan lists; worktree UUID dropped (no merged field uses it) and "uuid" defined as the transcript record id. Executor addition: one row defining X- debate point ids, because sections 3 and 4.5 cite X-006, X-008, X-019
- **Provenance tag**: `<!-- Source: new (criterion CLR-4), merged per Change 2 -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 3: Root-cause trace
- **Status**: Applied
- **Source**: Variant B "2. Root-cause analysis"
- **Target**: new section 3
- **Before**: Section did not exist
- **After**: B's 12-step table with file:line evidence (re-read lines marked verified); RC-8 ends with the "Confirmed: ... 214 Orca notices ..." sentence; RC-10 keeps "WC-3 says a coordinator's own word never counts"; two limiting facts kept (asks budget marked UNVERIFIED; `sweep-engine.md:9`, X-008); B's sentence "The design does not rely on it either way (section 5 adds a fixed prefix)" dropped together with its UNVERIFIED lead-in, which the confirmed RC-8 supersedes
- **Provenance tag**: `<!-- Source: Variant B, "2. Root-cause analysis" — merged per Change 3 ... -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 4: Decisions D1 to D8 with Choice / Why / Rejected / Falsified by
- **Status**: Applied
- **Source**: Variant B "3. Decisions" (Falsified by); Variant A "2. Decisions" (D-numbers)
- **Target**: Base "Decisions" (lines 15-62) to section 4, subsections 4.1 to 4.8
- **Before**: Seven unnumbered headings, no falsifiers
- **After**: D1 to D8, each with Choice, Why, Rejected and the exact falsifier text from the plan
- **Provenance tag**: `<!-- Source: Base (original, modified) — Variant C "Decisions" restructured per Change 4 ... -->`
- **Validation**: Structural PASS | References PASS (D1-D8 all defined) | Contradictions PASS

### Change 5: Source of truth is the writer's own source file
- **Status**: Applied
- **Source**: Variant A D3; Round 3 INV-001 rule (A, B, C)
- **Target**: D1 (section 4.1); base line 5 second sentence (section 1 intro)
- **Before**: "the worktree event file is authoritative for question content and human answers"
- **After**: D1 Choice verbatim from the plan; base lines 19 and 20 kept, Rejected extended with B's `rollup.jsonl`; section 1 sentence replaced; acceptance check I written in section 14.3 and FR-018 in section 11
- **Provenance tag**: section 4 tag (per Change 5)
- **Validation**: Structural PASS | References PASS | Contradictions PASS (X-005 resolved as planned)

### Change 6: File layout: per-name source files and a Coordinator folder of byte mirrors, with reuse naming
- **Status**: Applied
- **Source**: Variant A "4. Storage ..." bullet "Placement."; Round 3 A INV-014 fix
- **Target**: Base lines 101-104 to section 6.1
- **Before**: `.dev/decisions.jsonl` basename in every worktree, `decision-rollup.jsonl` roll-up
- **After**: Source, Coordinator source, mirror and lock paths; first-line hash binding and `<worktree-name>.<8 hex>.jsonl` reuse naming; base line 102 kept; base line 104 moved to 6.2; concrete absolute paths deleted
- **Provenance tag**: section 6 tag (per Change 6)
- **Validation**: Structural PASS | References PASS | Contradictions PASS (grep: no `decisions.jsonl` basename or `decision-rollup` left)

### Change 7: Replication by tick copy and retire copy, with completeness, retirement and repair rules
- **Status**: Applied
- **Source**: Variant A D3 and "Recovery."; Round 3 A fixes for INV-019, INV-020, INV-013; base lines 104, 115-121
- **Target**: D3 (section 4.3), sections 6.2 and 6.7
- **Before**: Coordinator import of complete event prefixes with sequence acknowledgements; closeout equality check
- **After**: 6.2 lookup with `coordinator_checkout_missing` / `coordinator_checkout_ambiguous`; 6.7 steps 1-6 (tick copy, diverged rename after `repaired`, retire copy and refusal with `scripts/worktree_cleanup.py` internals UNVERIFIED, `source_retired`, completeness rules, discovery from registered worktrees); D3 Choice and Rejected per plan; base lines 115, 117-119 and the "imported sequence" wording deleted
- **Provenance tag**: section 4 and section 6 tags (per Change 7)
- **Validation**: Structural PASS | References PASS | Contradictions: one conflict with Change 26 found and fixed in post-merge validation (mirror fallback versus "source gone means missing evidence", see Contradiction Re-Scan item 1)

### Change 8: Commit and publication of the roll-up
- **Status**: Applied
- **Source**: Variant B 3.3 and O-3
- **Target**: Base line 105 to section 6.9; open item O-6
- **Before**: "never auto-push, publish or commit them"
- **After**: modes and symlink refusal kept; ledger code stages nothing; coordinator commits locally on `Coordinator`; push needs the owner's go; feature branches never stage sources; O-6 added; risk R16 added
- **Provenance tag**: section 6 tag (per Change 8)
- **Validation**: Structural PASS | References PASS | Contradictions PASS (X-010, X-016 resolved as planned)

### Change 9: Flat envelope and readable deterministic `event_id`
- **Status**: Applied
- **Source**: Variant B "4. Record format v1"; base lines 109-112
- **Target**: Sections 5.1 and 5.5
- **Before**: `type`, hashed `event_id`, `seq`, `worktree_id`, `recorded_at`, nested `data` and `evidence`
- **After**: Six-key envelope (`v`, `event`, `event_id`, `ask_id`, `at`, `by`); event_id pattern table; same-id same-body no-op and same-id different-body `event_conflict` rule; base line 112 kept; `payload_hash` and 64-hex rules kept. Executor clarifications needed for consistency: `ask_id` may be null only on `repaired` and on `flagged torn_tail` lines (the source file name then stands in the `event_id`); `by` gains the value `repair` for the operator repair (section 6.8 needed a writer name); a same-id refusal of an `asked` event is recorded as `payload_conflict` (whose `event_id` ends with the refused `payload_hash`) so both plan-listed reasons have one meaning each
- **Provenance tag**: section 5 tag (per Change 9)
- **Validation**: Structural PASS | References PASS | Contradictions PASS (grep: no `seq`, `worktree_id`, `recorded_at` field left; X-013 resolved)

### Change 10: Closed status set with `corrected`, open annotation set, versioning rule
- **Status**: Applied
- **Source**: Variant A "3.2 Events" and "3.5 Versioning rule"
- **Target**: Sections 5.2, 5.3, 5.4, 5.8
- **Before**: `type` list with `presented` and `decide_result`; no closed/open split
- **After**: Closed set `asked`, `answered`, `withdrawn`, `corrected`; open set `flagged`, `classified`, `decided`, `repaired`, `source_retired`; per-event field table per plan; `presented` and `decide_result` deleted; versioning bullets kept. Executor clarifications: `corrected` also carries `channel` (always `chat`) and `match`, because the fold enforces the authority table on the `channel` and `by` pair (section 7.1); a higher-`v` line is "skipped and counted" (Change 10) and also makes the check exit 3 with the new reason token `newer_version` and stops appends (Change 14 and base NFR-007), reconciled in 5.8
- **Provenance tag**: section 5 tag (per Change 10)
- **Validation**: Structural PASS | References PASS | Contradictions PASS (X-015 resolved)

### Change 11: Decide v1 fields and Decide results hidden by default
- **Status**: Applied
- **Source**: Variant B "4." and "8."; Variant A "9."
- **Target**: `decided` row of 5.3; D8 (4.8); section 10.4
- **Before**: Full `decide_result` schema with cost and currency
- **After**: Provisional `decided` fields (`pipeline`, `config`, `attempt`, `answer`, optional `status`, `tokens`, `seconds`, `result_ref`), "missing is null, never zero", hidden unless `--with-decide`, never fingerprinted, scorer never stores scores; base line 191 kept
- **Provenance tag**: section 5 and section 10 tags (per Change 11)
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 12: Complete example records generated with real values and checked by a test
- **Status**: Applied
- **Source**: Variant B example block; Variant A "3.3 One example per event"; Round 3 C S-010 rule
- **Target**: Base lines 90-98 to section 5.6
- **Before**: Fragments with placeholder `H`
- **After**: 22 complete single-line examples: 11 events (two `asked`, `answered` by `tool_result`, by `bound_code`, with `shared_span`, `withdrawn`, `corrected`, `classified`, `decided`, `repaired`, `source_retired`) and all 11 written flag reasons. `payload_hash` values computed with `uv run python` calling `superclaude.cli.asks.store.payload_hash`; short codes computed from SHA-256 of each ask id. A self-check script parsed all 22 lines, recomputed every `payload_hash`, `code` and `event_id`, and found no `...` or `…`. The selection result shape is marked UNVERIFIED and the `selection_not_answered` words marked illustrative, as planned
- **Provenance tag**: section 5 tag (per Change 12)
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 13: Fold order, `double_close`, corrections, possible duplicates and time to answer
- **Status**: Applied
- **Source**: Variant A "3.4" and "Resolving a flag."; Round 3 INV-008 rules; Round 3 B INV-015
- **Target**: Base lines 87-89 and 148 to section 5.7
- **Before**: "First valid answer wins under the local lock"; `competing_answer`
- **After**: Nine fold rules: pure function, order by `evidence_at` / channel rank / file name / byte offset, `no_evidence_time`, `double_close`, `corrected`, `missing_evidence`, `invalid_close`, `possible_duplicate`, time-to-answer reasons, history separation
- **Provenance tag**: section 5 tag (per Change 13)
- **Validation**: Structural PASS | References PASS | Contradictions PASS (grep: no `competing_answer`)

### Change 14: Torn tail written over with a leading LF plus a `torn_tail` flag; reader keeps reading
- **Status**: Applied
- **Source**: Variant A "Append." step 2 and "Reading."; Round 3 A and B on INV-008
- **Target**: Sections 6.3, 6.5, 6.6
- **Before**: Base refused all appends after a torn tail and blocked a whole source on any malformed line
- **After**: Base lines 106-107 kept with "scans the file for the `event_id` and for a missing final LF"; LF-first plus `torn_tail` step; reader returns events plus problems; acknowledged problems; `ledger damaged:` first line and exit 3 `damaged_source`; base line 125 sentence kept without "append a newline to a fragment"
- **Provenance tag**: section 6 tag (per Change 14)
- **Validation**: Structural PASS | References PASS | Contradictions: "appends continue" versus `asks answer` exit 3 on damage (plan merged rule 5) reconciled in 6.5 and 8.1 (Contradiction Re-Scan item 2) (X-003 resolved)

### Change 15: Size caps per source and per mirror, refuse never truncate
- **Status**: Applied
- **Source**: Round 3 A INV-010 fix; base lines 126-128
- **Target**: Section 6.4
- **Before**: 256 MiB roll-up refusal cap
- **After**: 262,144-byte event, 67,108,864-byte source, same cap per mirror, folder total only warns at 75 percent of 268,435,456 bytes; base line 128 kept (CLI exit 2 `oversized`)
- **Provenance tag**: section 6 tag (per Change 15)
- **Validation**: Structural PASS | References PASS | Contradictions PASS (X-004 resolved; grep: no 1 MiB, 8 MiB or 32 MiB figures)

### Change 16: A damaged `asks.json` is renamed, not overwritten
- **Status**: Applied
- **Source**: Variant B FR-003
- **Target**: Base line 114 to section 6.10
- **Before**: "a malformed file must stop that relay attempt"
- **After**: B's FR-003 text, the `read_store` and `duplicate_possible` citations, base line 114 last sentence; FR-029 added
- **Provenance tag**: section 6 tag (per Change 16)
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 17: Ledger-only forward transcript reader with a stored cursor
- **Status**: Applied
- **Source**: Round 3 A INV-012 rule with B's half-line bound and C's byte-0 start
- **Target**: New section 6.11; FR-022; check J
- **Before**: Section did not exist
- **After**: Seven numbered rules (cursor, byte-0 start, capped reads with the 4 MiB value UNVERIFIED, cross-read mapping, same-lock-hold appends before cursor save, reread on inode change, `cursor_behind`, cursor under `engine_dir(root_key(root))` with module folder UNVERIFIED)
- **Provenance tag**: section 6 tag (per Change 17)
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 18: Labelled storage sub-rules
- **Status**: Applied
- **Source**: Variant A "4. Storage ..." bold labels
- **Target**: Base "Storage and write contract" (lines 100-128) to section 6 with 6.1 to 6.11
- **Before**: One flat paragraph block
- **After**: Eleven numbered sub-headings in the plan's order; A's worktree-resolution sentence in 6.1 (the sweep join field marked UNVERIFIED); 6.8 repair keeps base line 123 and appends `repaired`; base line 113 kept in 6.3
- **Provenance tag**: section 6 tag (per Change 18)
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 19: Closing authority table and never-closes list
- **Status**: Applied
- **Source**: Variant B "5." table; Variant A "5.2" and "Never closes"; base lines 131-142
- **Target**: Sections 7.1, 7.2; D5 (4.5)
- **Before**: Chat closure gated on an input-boundary receipt; relay allowed with full ownership evidence
- **After**: Six-column authority table (selection closes; worker_session flags only; chat closes; relay and dashboard deferred with exit 2 tokens); fold-enforced `invalid_close`; base lines 131, 138, 142 kept; 7.2 never-closes list; D5 two-sentence Choice, base line 42 kept, Rejected extended. Base lines 132-137 deleted from v1 requirements; their substance moved to O-1, check F and section 7.6 (base line 136 sentence kept there). Executor clarification found in validation: the chat row now also names the `named_by_cli` path of section 7.5, so the table and 7.5 agree
- **Provenance tag**: section 7 tag (per Change 19)
- **Validation**: Structural PASS | References PASS | Contradictions: chat-row wording fixed (Contradiction Re-Scan item 3) (X-009 resolved)

### Change 20: One shared machine-marker constant
- **Status**: Applied
- **Source**: Round 3 A INV-021 rule plus B's "contains anywhere" addition and C's identity sentence
- **Target**: New section 7.3; risk R13; check K; FR-023
- **Before**: Section did not exist
- **After**: Constant contents (six prefixes plus `[ASK-RELAY]`, `[SWEEP-CHANGE]`, `[COORD-TYPED]`, Orca notice header UNVERIFIED), starts-with and contains rules, question-text and ask-id refusal, `machine_record` outcomes
- **Provenance tag**: section 7 tag (per Change 20)
- **Validation**: Structural PASS | References PASS | Contradictions PASS (X-019 resolved)

### Change 21: A selection answer needs a successful, readable result per question
- **Status**: Applied
- **Source**: Round 3 A INV-005 rule, B's listed-option rule, C's per-question binding
- **Target**: New section 7.4; risk R11; check M; FR-020
- **Before**: Section did not exist
- **After**: Plan text verbatim plus C's "two questions both offering `Yes`" example; shape UNVERIFIED and O-2 named
- **Provenance tag**: section 7 tag (per Change 21)
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 22: Short code `q-` and the binding rule for code answers
- **Status**: Applied
- **Source**: Variant B "5." and "4."; Round 3 A INV-022 rule with B's quoted-line rule; Round 3 A INV-009 fix
- **Target**: Section 7.5; D4 (4.4); check L; FR-024
- **Before**: Explicit identity mapping only; no typable code
- **After**: Code rule with 8-hex lengthening, relay second line (UNVERIFIED detail), `ambiguous_code`, binding, `context_request`, `shared_span`, mention and quote rules, `pointer_mismatch`, `named_by_cli` / `ambiguous`, hash and project checks; D4 Choice per plan with base Rejected kept
- **Provenance tag**: section 7 tag (per Change 22)
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 23: Worker-session free text only flags; the owner confirms in chat
- **Status**: Applied
- **Source**: Variant A "Resolving a flag." and O-1; base lines 136, 144-145
- **Target**: Section 7.6
- **Before**: Single-open-question closure with a direct reply context
- **After**: Plan text verbatim, including A's candidate window, `match: confirmed`, `WORKER_SESSION_CLOSURE_RELEASED` and base line 136; "Matching never crosses sessions" kept. Executor note: because every worker-session candidate gets `unverified_source` in v1, the plan-listed flag `ambiguous_reply` has no v1 writer; 5.4 says so and keeps it for use after release
- **Provenance tag**: section 7 tag (per Change 23)
- **Validation**: Structural PASS | References PASS | Contradictions PASS (X-006, X-007 resolved)

### Change 24: A stale question hash flags and closes nothing
- **Status**: Applied
- **Source**: Variant A row M7
- **Target**: Sections 7.5 and 5.4
- **Before**: Base flag reason `stale_question` with outcome undefined in writes
- **After**: No closing event; `flagged hash_mismatch` with words and evidence; CLI exit 2 `hash_mismatch`; base line 112 kept by reference to 5.5
- **Provenance tag**: section 7 tag (per Change 24)
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 25: Dispatch asks keep the detector's `tu:` identity
- **Status**: Applied
- **Source**: Variant A row M5; Round 2 X-020 rows
- **Target**: New section 7.7; edge case "Duplicate observation"; acceptance check A
- **Before**: A Dispatch copy had to share the marker's identity; acceptance A expected two rows
- **After**: 7.7 per plan (`is_copy` at `sweep/asks.py:352`); edge row rewritten; check A expects three rows
- **Provenance tag**: section 7 and section 14 tags (per Change 25)
- **Validation**: Structural PASS | References PASS | Contradictions PASS (X-020 resolved)

### Change 26: `superclaude asks outstanding --if-changed` with sentinel and exit codes
- **Status**: Applied
- **Source**: Variant B 3.6 and "6."; Round 3 INV-004 rules; Round 3 A INV-007 fix
- **Target**: Sections 8.1, 8.4, 8.5; D6 (4.6); check D; risk R9
- **Before**: Watcher-hosted view with `presented` receipts and `pending_view`
- **After**: Merged rule 5 as 8.1 with named reason tokens (`exception`, `lock_timeout`, `damaged_source`, `newer_version`, `missing_source`, `coordinator_checkout_missing`, `coordinator_checkout_ambiguous`, `state_write_failed`); `asks answer` refusal tokens plus `unmatched` (executor addition carried from base edge case "Unknown question on answer submission: return unmatched", base line 252); `asks decided` codes; 8.4 output format; 8.5 request path; D6 per plan; INV-002 as R9 with the named upgrade in 15.2
- **Provenance tag**: section 8 tag (per Change 26)
- **Validation**: Structural PASS | References PASS | Contradictions: mirror-fallback sentence reconciled with 6.7 step 5 (Contradiction Re-Scan item 1) (X-001, X-002, X-008, X-012, X-017 resolved)

### Change 27: Fingerprint contents and per-root last-shown state
- **Status**: Applied
- **Source**: Variant B "6." bullets; Round 3 A INV-023 fix; base line 157
- **Target**: Sections 8.2 and 8.3
- **Before**: Fingerprint over flags, source labels and classification; state in `coord_watch/state.py`
- **After**: Merged rules 6 and 7; invalid state file rename; damaged source never advances the fingerprint; base lines 163-165 rewritten to sentinel semantics; base line 162 moved to risk R5
- **Provenance tag**: section 8 tag (per Change 27)
- **Validation**: Structural PASS | References PASS | Contradictions PASS (X-018 resolved; grep: one state path only)

### Change 28: Mute decision kinds in `coord_watch` wake output
- **Status**: Applied
- **Source**: Round 3 A INV-018 fix; Round 3 B addition
- **Target**: New section 8.7; check P; FR-027
- **Before**: Section did not exist
- **After**: Plan text; kinds beyond `new_decision` marked UNVERIFIED; seeded-fixture test
- **Provenance tag**: section 8 tag (per Change 28)
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 29: Worker-contract changes
- **Status**: Applied
- **Source**: Variant B FR-011, FR-008, O-1, O-2; base line 108
- **Target**: New section 8.6; FR-028; O-3
- **Before**: Section did not exist
- **After**: Five numbered edits with the exact replacement sentence, the `net-status` moments, `[COORD-TYPED]`, the shared-writer exception (excepted rule UNVERIFIED) and the S14 table; owner's go required; `:175` and `:213` rows left unchanged
- **Provenance tag**: section 8 tag (per Change 29)
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 30: Freshness bound and separate timing stages
- **Status**: Applied
- **Source**: Round 2 rows for A-007
- **Target**: New section 8.8
- **Before**: No stated bound
- **After**: Plan text (300-second cadence, 600-second proposed target to be measured, chat immediate, one further tick for replication, scan time printed)
- **Provenance tag**: section 8 tag (per Change 30)
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 31: Output-style edit
- **Status**: Applied
- **Source**: Variant A "8."; Variant B "7."; Round 3 INV-004 and INV-017
- **Target**: Section 9; D7 (4.7)
- **Before**: Base quoted a standalone exception paragraph and "update every style cross-reference"
- **After**: 9.1 line-41 sentence; 9.2 exact fifth sub-bullet with command names and markers in backticks; 9.3 six qualifier renames (lines re-read and verified); 9.4 test pins in `test_sweep_command.py`; 9.5 live check, relay-wake rule and base lines 172-174 intent with the relay-body code-line exception
- **Provenance tag**: section 9 tag (per Change 31)
- **Validation**: Structural PASS | References PASS | Contradictions PASS (X-014 resolved: "fifth" everywhere; grep found no "sixth")

### Change 32: CLI surface on `superclaude asks` and one versioned shared view `decisions-view/1`
- **Status**: Applied
- **Source**: Variant B "8."; Variant A "9."; base lines 180-188
- **Target**: Section 10
- **Before**: Contract operation names (`observe_question` and others) and `ledger-view/1`
- **After**: Command table with exit codes; `decisions-view/1` field table with `read_from`, `complete` and C's completeness fields; base lines 177-179 and 182-184 kept; `ledger-answer/1` kept as deferred contract. Executor clarification: its input field `worktree_id` became `worktree` (registered worktree name), because the merged envelope has no worktree UUID; "import the committed event" became "the tick mirrors that source"; base line 193's "Coordinator import" became "Coordinator mirror copy"
- **Provenance tag**: section 10 tag (per Changes 11 and 32)
- **Validation**: Structural PASS | References PASS | Contradictions PASS (grep: no `ledger-view`, no `superclaude decisions`)

### Change 33: Requirements table, HIGH invariant rules, invariants and edge cases, numbered risks
- **Status**: Applied
- **Source**: Variant A "10." and "12."; base "Requirements", "Risks", "Edge cases and invariants"
- **Target**: Sections 11, 12, 13
- **Before**: Bullet requirements with inline REQ ids; unnumbered risks; invariants mixed into edge cases
- **After**: 38 requirements (FR-001 to FR-029, NFR-001 to NFR-009) with Ties to and Acceptance columns; 11.2 maps the seven HIGH invariants to FR-018 to FR-024 and checks I, D, M, N, J, K, L, and places all twelve MEDIUM findings; 16 numbered risks with the "design estimates" label (R1-R8 base rows rewritten; R9-R16 added). Executor note: the plan's added row "lost visible output after store-on-print (base line 162)" is carried by base row R5, rewritten for the merged design (the base's presentation-receipt mitigation no longer exists), and R15 records Variant C's chat-closer dissent on INV-021, which the plan's "Changes NOT Being Made" table assigns to section 12. I1-I8 as test assertions; 19-row edge table with A's two rows
- **Provenance tag**: section 11, 12, 13 tags (per Change 33)
- **Validation**: Structural PASS | References PASS (38 of 38 FR/NFR, 16 of 16 R, 8 of 8 I) | Contradictions PASS

### Change 34: Test plan, acceptance checks, three-layer proof, live checks; out of scope, deferred and open items
- **Status**: Applied
- **Source**: Variant A "13." and "14."; Variant B "12."; base lines 258-290
- **Target**: Sections 14 and 15
- **Before**: Base test list with sequence-import and watcher-state targets; checks A-H; narrated open items with a process note
- **After**: 14 test files (`test_decision_rollup.py` retargeted; `tests/coord_watch/test_state.py` and the base's `test_send.py` extension replaced by `tests/coord_watch/test_changes.py`; `test_decision_view.py`, `test_decision_cursor.py`, `test_spec_examples.py` added); three-layer proof; checks A to P each naming the FRs it proves; five live checks; "This specification run executes none of those tests." kept; 15.1 out of scope, 15.2 deferred list (merged rule 9), 15.3 O-1 to O-7 each with "Blocks", 15.4 negative evidence and the rewritten base line 290. Base line 282 ("one local event file, one Coordinator replica and existing watcher state") dropped because it contradicts the merged design (folder of mirrors, no watcher state)
- **Provenance tag**: section 14 and 15 tags (per Change 34)
- **Validation**: Structural PASS | References PASS (16 of 16 checks, 7 of 7 open items) | Contradictions PASS

## Post-Merge Validation
All checks ran on the finished `merged-output.md` with a `uv run python` script (headings outside code fences, GitHub-style anchor slugs, regex extraction of ids) plus Grep for key terms.

### Structural Integrity
- Heading hierarchy: PASS. 86 headings (one H1, 16 H2 including the table of contents, 69 H3); no level gap (no H2 followed directly by an H4).
- Section ordering: PASS. Numbered headings run 1, 1.1-1.4, 2, 3, 4, 4.1-4.8, 5, 5.1-5.8, 6, 6.1-6.11, 7, 7.1-7.9, 8, 8.1-8.8, 9, 9.1-9.5, 10, 10.1-10.4, 11, 11.1-11.2, 12, 13, 13.1-13.2, 14, 14.1-14.4, 15, 15.1-15.4, matching the plan's target outline (sections 1 to 15).
- Table of contents: PASS. 84 anchor links, every one resolves to a heading slug; every numbered heading appears in the table of contents.
- Document flow: PASS. Frontmatter, provenance header comment, H1, table of contents, then sections 1 to 15; each H2 section carries one `<!-- Source: ... -->` tag (16 tags including the table of contents), using the blind labels Variant A, B and C only.

### Internal References
- Total references: 515 (84 table-of-contents anchors, "section N" references, FR-/NFR- ids, R ids, O ids, I ids, check letters A to P, D ids, INV ids resolved against sections 11 and 12)
- Resolved: 515
- Broken: 0 after fixes. Before the final pass, three X- debate point ids (X-006, X-008, X-019) had no definition in the document; a term row in section 2 now defines them. All 19 cited INV ids resolve to a requirement in 11.1 or 11.2 or a risk row in section 12. All six REQ-989001 to REQ-989006 are defined at the top of section 11.
- Example records: 22 JSON lines in section 5.6 parsed; every `payload_hash` recomputed with `store.payload_hash`, every `code` and every `event_id` recomputed from its fields; all matched; no `...` or `…` present.

### Contradiction Re-Scan
- New contradictions introduced by merging: 3 found, 3 fixed in `merged-output.md`.
  1. Mirror fallback (Change 26, section 8.1: "else its mirror; readable in neither form is a failure") versus completeness (Change 7, section 6.7 step 5: "source gone but mirror exists is missing evidence, exit 3"). Fixed: 8.1 now says a source file gone from a still-registered worktree while its mirror exists exits 3 `missing_source`, and the mirror fallback covers an existing but unreadable source, recorded in `read_from`.
  2. Damage handling (Change 14, section 6.5: "appends continue") versus `superclaude asks answer` exit 3 on damage (plan merged rule 5). Fixed: 6.5 and 8.1 now say appends that do not depend on the fold continue, and `asks answer` exits 3 only when damage stops it reading the ask's `asked` line or the open set.
  3. Chat authority row (section 7.1, from merged rule 4: bound code only) versus the `named_by_cli` path (section 7.5, Change 22). Fixed: the row names both paths.
- Plan-level tensions resolved by executor clarifications (logged under Changes 9, 10, 23, 26 and 32): higher-`v` handling ("skipped and counted" plus exit 3 `newer_version`), `payload_conflict` versus `event_conflict`, null `ask_id` on file-level lines, `corrected` carrying `channel`, `ambiguous_reply` having no v1 writer, `unmatched` refusal token, `ledger-answer/1` `worktree` field.
- Key-term consistency (Grep): exit codes for `asks outstanding` are 0 and 3 only, and the only "exit 1" text says it is never produced on purpose; `Coordinator.jsonl` has one path (`<Coordinator root>/.dev/decisions/Coordinator.jsonl`); the last-shown state has one path (`state_base()/superclaude/decisions-view/<root_key>.json`) and the global XDG path appears only as rejected; short codes are `q-` plus 6 hex, 8 on collision, everywhere; sentinel lines are `outstanding: unchanged <8 hex>`, `outstanding: empty <8 hex>` and `outstanding: failed <reason token>` everywhere; the style edit says "fifth" everywhere (no "sixth"); the envelope field list is the same six keys in 1.3, 4.2 and 5.1; the fingerprint contents are stated once (8.2) and referenced, not restated differently; no `seq`, `worktree_id`, `presented`, `pending_view`, `decide_result`, `competing_answer`, `explicit_pointer`, `single_open`, `ledger-view`, `superclaude decisions`, `rollup.jsonl` (except as a rejected alternative) or `decision-rollup` remains.
- Diff-analysis contradictions X-001 to X-021: all 21 resolved as the plan states (X-001 sentinel and request-only empty line; X-002 requests not exempt; X-003 LF first plus `torn_tail`; X-004 refuse, never truncate; X-005 truth per source plus mirrors; X-006 and X-007 worker-session free text only flags; X-008 coordinator command, not `coord_watch`; X-009 relay deferred; X-010 local commit, push needs the owner's go; X-011 issue 1298 is not a taxonomy; X-012 a new ask changes the list; X-013 flat envelope; X-014 "fifth"; X-015 `corrected` event; X-016 ledger code stages nothing; X-017 the fingerprint drives `--if-changed`; X-018 per-root state; X-019 a prefix is not proof; X-020 Dispatch keeps its `tu:` id; X-021 sources discovered from registered worktrees).

## Summary
- Total changes planned: 34
- Successfully applied: 34
- Partial: 0
- Failed: 0
- Skipped: 0
- Executor clarifications beyond the plan's literal text (each needed to keep two planned rules consistent, none a new feature): null `ask_id` on file-level lines and the `repair` writer value (Change 9); `payload_conflict` for refused `asked` events (Change 9); `channel` and `match` on `corrected` and the `newer_version` reason token (Change 10); `ambiguous_reply` kept with no v1 writer (Change 23); `unmatched` refusal token from base line 252 (Change 26); `ledger-answer/1` `worktree` field (Change 32); base risk R5 carrying the "lost visible output" row and R15 for Variant C's chat-closer dissent (Change 33); base line 282 dropped (Change 34); X- id term row (Change 2).
- Post-merge validation: PASS (0 heading gaps, 84 of 84 table-of-contents links, 515 of 515 references resolved, 3 merge-introduced contradictions fixed, X-001 to X-021 resolved, 22 of 22 example lines recompute).
- Not checked: no runtime tests were run; UNVERIFIED code facts carried from the plan (Orca notice header text, successful `AskUserQuestion` result shape, asks module state folder name, the 45-second budget line, the sweep join field, `scripts/worktree_cleanup.py` internals) stay marked UNVERIFIED in the merged text.
