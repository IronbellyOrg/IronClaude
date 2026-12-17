# Base Selection Report (issue 816, W8 alert after three bad cycles; blind variants A, B, C)

- Step: 3 of the adversarial pipeline (standard depth, blind, Mode B)
- Scored on: 2026-12-01
- Inputs: `blind/variant-A.md` (260 lines), `blind/variant-B.md` (167 lines), `blind/variant-C.md` (260 lines), `seed-brief.md`, `diff-analysis.md`, `debate-transcript.md` (Scoring Matrix lines 838-932), `convergence.yaml`, `invariant-probe.md`
- Protocol: `scoring-protocol.md` A.1-A.5; template `artifact-templates.md` Section 3
- The scorer stayed blind: no file that maps letters to authors was opened.

## Quantitative Scoring (50% weight)

### Summary table

| Metric | Weight | Variant A | Variant B | Variant C |
|--------|--------|-----------|-----------|-----------|
| requirement_coverage (RC) | 0.30 | 0.889 (16/18) | 1.000 (18/18) | 0.944 (17/18) |
| internal_consistency (IC) | 0.25 | 0.981 (1 - 1/54) | 0.980 (1 - 1/49) | 0.962 (1 - 3/79) |
| specificity_ratio (SR) | 0.15 | 1.000 (166 concrete / 0 vague) | 1.000 (95 / 0) | 0.986 (139 / 2) |
| dependency_completeness (DC) | 0.15 | 0.974 (37/38) | 1.000 (29/29) | 0.967 (29/30) |
| section_coverage (SC) | 0.15 | 1.000 (9/9) | 1.000 (9/9) | 1.000 (9/9) |
| **quant_score** | | **0.958** | **0.995** | **0.967** |

Computation, `quant = 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC`:

- A: 0.30 x 0.8889 + 0.25 x 0.9815 + 0.15 x 1.0000 + 0.15 x 0.9737 + 0.15 x 1.0000 = 0.2667 + 0.2454 + 0.1500 + 0.1461 + 0.1500 = **0.9581**
- B: 0.30 x 1.0000 + 0.25 x 0.9796 + 0.15 x 1.0000 + 0.15 x 1.0000 + 0.15 x 1.0000 = 0.3000 + 0.2449 + 0.1500 + 0.1500 + 0.1500 = **0.9949**
- C: 0.30 x 0.9444 + 0.25 x 0.9620 + 0.15 x 0.9858 + 0.15 x 0.9667 + 0.15 x 1.0000 = 0.2833 + 0.2405 + 0.1479 + 0.1450 + 0.1500 = **0.9667**

### RC: requirement coverage

The seed brief has no formal IDs, so the 18 source requirements were numbered here: the six success criteria (R1-R6), the six constraints (R7-R12) and the six open questions (R13-R18). Each was matched by keyword grep in each variant (3 or more consecutive words, or the named token).

| ID | Source requirement (seed brief) | A | B | C |
|---|---|---|---|---|
| R1 | `status` exits non-zero after three cycles in a row ending 3-7, clean after a later good cycle | AC-1, AC-2 | AC-1, AC-2 | A1, A2 |
| R2 | Rule defined for every exit incl. 0, 1, 2, 75, and for a log cut by rotation | FR-4 table, FR-6 | FR-7 table, FR-9 | FR-2 table, FR-3 |
| R3 | One shared reader serves W6, W8 and W12 | "W6, W8 and W12 all need it" | FR-1 "single reader for W6, W8 and W12" | FR-1 "for W6, W8 and W12" |
| R4 | W6 acceptance check exists, corrected wording (no 24-hour run, "named reason", both audit logs, cron log + `.1`) | FR-10 | D-6 and section 1.2 row (referenced; see Correctness and Completeness: no check is built) | FR-6 |
| R5 | Alert sink decision recorded as owner question with a no-infrastructure default | OQ-1 | Q1 | OQ-1 |
| R6 | Each of W9-W15 marked build now / later with trigger / needs live test | section 1 table | section 1.2 table | section 1 table |
| R7 | Reuse the exit-1 path; no new daemon or scheduler | FR-7, "Out of scope: ... a daemon, a scheduler" | FR-12, "Do NOT build: no daemon, scheduler" | R-4 "Reuse exit 1 only", "no daemon, scheduler" |
| R8 | Reader bounded and tolerant; reads rotated file when needed; never unbounded | FR-1 to FR-3, NFR-3 | FR-3 to FR-5, NFR-3 | NFR-2, NFR-3 |
| R9 | A W11 retry must never create a second session (FR-21) | **no match** (grep `second session` or `FR-21`: 0 hits) | line 29 "a retry must never create a second session (FR-21)" | line 14 "one retry without a second session" |
| R10 | Trigger- or live-test-gated items not fully designed now | section 1 table | "The rows not marked build now are not designed here" | "Deferred rows are not acceptance criteria here" |
| R11 | No outward action; output is requirements and design, not code | **no match** | line 4 "no code is written by this document" | **no match** ("Observable behavior only" does not state the output's nature) |
| R12 | UV for Python work | "`uv run pytest tests/issue_watch/ -v`" | same | "`uv run pytest tests/issue_watch/`" |
| R13 | Open Q: alert sink | OQ-1 | Q1 | OQ-1 |
| R14 | Open Q: exits 1, 2, 75 | OQ-2, OQ-4 | Q2, Q3 | OQ-2, OQ-3 |
| R15 | Open Q: idle cycle | FR-5, OQ-5 | Q4 | OQ-4 |
| R16 | Open Q: rotation window | OQ-6 | Q8 | OQ-5 |
| R17 | Open Q: packaging and W9-W15 split | OQ-7 | Q5, Q7 | OQ-7 |
| R18 | Open Q: W12 in scope | OQ-8 | Q6 | OQ-8 |
| | **Matched** | **16/18** | **18/18** | **17/18** |

### IC: internal consistency

Contradictions are the intra-variant X-NNN rows of `diff-analysis.md`, one per row: A X-014 (W6 "same PR as the reader" vs OQ-7 "a second for W6"); B X-015 ("one pure function" vs an I/O method returning a flag); C X-016 (doc item 7 vs its own cited `setup.md:556`), X-017 (null vs integer streak; decisive good cycle labelled `short`; E16 alternative answers) and X-018 (NFR-4.2 field stability vs the redefined `healthy`). Wrong references to code (X-019 to X-024) are scored under Correctness, not here.

Scorable claims were counted by one fixed rule for all variants: numbered requirement items (FR, NFR including sub-items, AC or A rows, E rows) plus the rows of the exit-classification table and of the scope table. Prose rationale and field tables were excluded for all three.

| Variant | FR | NFR | AC | E rows | Exit-table rows | Scope rows | Claims | Contradictions | IC |
|---|---|---|---|---|---|---|---|---|---|
| A | 10 | 7 | 16 | 0 | 11 | 10 | 54 | 1 | 0.981 |
| B | 14 | 6 | 12 | 0 | 6 | 11 | 49 | 1 | 0.980 |
| C | 7 | 13 | 15 | 26 | 9 | 9 | 79 | 3 | 0.962 |

Sensitivity: counting X-017's three sub-pairs separately gives C 5 contradictions, IC 0.937, quant 0.960; the ranking does not change.

### SR: specificity ratio

Deterministic count over non-heading, non-blank, non-separator lines. Concrete = a line holding a digit or a backticked named entity (constant, path, symbol, threshold). Vague = occurrences of the protocol's vague list plus hedges (`appropriate`, `as needed`, `properly`, `adequate`, `should consider`, `might`, `various`, `etc.`, `best practice(s)`, `industry standard`, `roughly`, `usually`, `likely`, `probably`).

| Variant | Substantive lines | Concrete lines | Vague occurrences | SR = concrete / (concrete + vague) |
|---|---|---|---|---|
| A | 200 | 166 | 0 | 1.000 |
| B | 107 | 95 | 0 | 1.000 |
| C | 178 | 139 | 2 (`roughly` NFR-2.1, `usually` OQ-9) | 0.986 |

Sensitivity: SR as concrete / substantive lines gives A 0.830, B 0.888, C 0.781; quant becomes A 0.933, B 0.978, C 0.936. B stays first on the quantitative layer and the A-B combined margin stays under 0.05, so the outcome below is unchanged.

### DC: dependency completeness

Internal references = every occurrence of an internal ID (FR, NFR, AC or A, E, OQ or Q, R, D, "section N" of the same document) beyond its own definition, plus named document-internal component types. External references (design `FR-021`, `FR-21`, design Q2, design sections 5.3, 10.2, 10.3, runbook sections 7, 8.1, 12) are excluded.

| Variant | References | Resolved | Unresolved | DC |
|---|---|---|---|---|
| A | 37 ID refs (AC 10, FR 17, NFR 4, OQ 4, section 2) + 1 type ref | 37 | `ShadowVerdict` (return type of `shadow_acceptance`, section 4) is never defined | 0.974 |
| B | 29 ID refs (AC 12, D 3, FR 9, NFR 2, Q 3) | 29 | none | 1.000 |
| C | 29 ID refs (A 13, E 7, NFR 2, OQ 3, section 4) + 1 term ref | 29 | the "fixed codes" of `health_reasons` (FR-1, FR-4) are never enumerated | 0.967 |

### SC: section coverage

H2 count: A 9, B 9, C 9; max 9. SC = 1.000 for all three.

## Qualitative Scoring (50% weight): Additive Binary Rubric

Each row is one Claim-Evidence-Verdict line. The claim is "criterion N is met in variant X"; the evidence is a short quote or "No evidence found" with the sections searched; MET only with evidence. Verdicts shown are the final verdicts after the position-bias step (next section); the seven rows that were re-evaluated are marked (re-eval).

### Code spot-check used by Correctness

Six of the X-NNN wrong or unverifiable references were re-checked against the code and docs in this worktree:

| X-NNN | Variant | Claim in the variant | Real text (read this session) | Holds? |
|---|---|---|---|---|
| X-020 | A | `status_report` "calls `audit.read_tail(audit.state_dir, ...)`" | `cycle.py:1562-1564`: `def status_report(store: Store, audit: audit.AuditLog \| None, ...)`; inside the function `audit` is the instance, not the module | No: the call fails as written |
| X-024 | A | AC-11 "existing tests at test_cli.py:1006 and :1031 pass untouched" | `test_cli.py:893` `test_status_json_has_exactly_the_design_fields`; line 901 `assert set(report) == {` 8 keys; line 911 `assert report == {` full dict. Lines 1006 and 1031 are `status_report(..., None, NOW)` calls (correct) | No: any added key fails 901 and 911 |
| X-021 | B | D-5 "Runbook line 548 says `status` reads only the local store" | `issue-watcher-setup.md:548` is the age rule; the text "`status` reads only the local store" is at line 554 | No: wrong line |
| X-019 | C | OQ-1 "Q2 at `issue-watcher.md:873` answered 'default: no new infrastructure'" | `issue-watcher.md:873`: "Q2 accept the full-argv retry form (C20) in place of FR-015's short form." FU-4 row (863): "Alerting after three bad cycles \| sink chosen" | No: Q2 is the retry question and no sink answer exists |
| X-023 | C | `test_status_exit_code_follows_...` "(line 1078)" | `test_cli.py:1079` holds the `def` | No: off by one |
| X-016 | C | Doc item 7: planned stops "do not raise the alert ... consistent with ... line 556" | `issue-watcher-setup.md:556`: "A planned stop raises the alert too." | No: the cited line says the opposite |

References that held on the same check: A `cycle.py:45` (`HEALTH_AGE_S = 900`), `cycle.py:50-52` (`NETWORK_FS_TYPES`), `cycle.py:493` (`resolve_exit`), `cycle.py:1580` ("Only typed scalars are returned"), `cycle.py:1659` (`slo_numbers`), `cli.py:36` (`_EXIT_UNHEALTHY = 1`), `audit.py:112` (`REASONS`), `audit.py:300` (`cycle_line`), `audit.py:389` (`stderr_fallback`); B `audit.py:131` (`class AuditLog`), `cli.py:152` (`_print_status`), `cli.py:197` (exit line), `cycle.py:1579` (docstring "`audit` is accepted for the fixed signature and not read"). Minor drift found: `status_command`'s `def` is at `cli.py:182` (decorators from 179), and the runbook SLO snippet A cites at `setup.md:463` ends at line 468; both are inside the cited regions.

### Completeness (5 criteria)

| # | Criterion | Var | Evidence (quote or search) | Verdict |
|---|---|---|---|---|
| 1 | Covers all explicit requirements from source | A | Six success criteria present (AC-1, FR-4, FR-1, FR-10, OQ-1, section 1 table), but the seed constraint "A launch retry (W11) must never create a second session (FR-21)" has no match; W11 row says only "operation-id key paths are `[PROPOSAL, UNVERIFIED]`" (re-eval) | NOT MET |
| 1 | | B | W6 row: "build now, as a doc change plus a test over the reader"; D-6: "The names of the two audit logs are not in the files read". Success criterion "W6 acceptance check exists" is not met (B conceded, debate R2-B row 3) (re-eval) | NOT MET |
| 1 | | C | FR-6 "The checker takes two audit source paths and one cron-log path ... No 24-hour minimum"; W11 "one retry without a second session"; FR-2 table covers 0, 1, 2, 3-7, 75 | MET |
| 2 | Addresses edge cases and failure scenarios | A | AC-8 "A torn first line, torn last line, non-ASCII bytes, `[]`, `"x"` and a line of NUL bytes are skipped" | MET |
| 2 | | B | AC-6 "A torn final line (no newline, cut JSON) and a garbage line do not raise" | MET |
| 2 | | C | E23 "Unreadable audit file (permission) while the store is fine" | MET |
| 3 | Includes dependencies and prerequisites | A | "Reader (shared) \| Build now, first \| none \| W6, W8 and W12 all need it" | MET |
| 3 | | B | "Order of work, each step leaving the tree green: (1) reader and its tests; (2) rule function" | MET |
| 3 | | C | "W9 / FU-5 \| Build later with trigger \| Conditional reads only after measured live API-call pressure" | MET |
| 4 | Defines success/completion criteria | A | AC-1 "Three `cycle` lines with exits 3, 5, 7 ... make `status` exit 1" | MET |
| 4 | | B | AC-1 "Three consecutive `cycle` lines with exits 3, 5, 7 give `alert` true" | MET |
| 4 | | C | A1 "Three live bad cycles ... make `status` exit 1 with `alert: true`" | MET |
| 5 | Specifies what is out of scope | A | "Out of scope: any alert transport (mail, Slack, GitHub comment), a daemon, a scheduler, a new lock." | MET |
| 5 | | B | "Do NOT build: - no daemon, scheduler, marker file, GitHub comment or chat sink" | MET |
| 5 | | C | "no daemon, scheduler, new delivery service, launch retry or store migration" | MET |
| | **Subtotal** | | A 4/5, B 4/5, C 5/5 | |

### Correctness (5 criteria)

| # | Criterion | Var | Evidence | Verdict |
|---|---|---|---|---|
| 1 | No factual errors or hallucinated claims | A | X-020 (call on the shadowed `audit` instance, verified `cycle.py:1564`); X-024 (AC-11 "pass untouched", verified `test_cli.py:901`, 911) | NOT MET |
| 1 | | B | X-021 (line 548 for text at 554, verified); X-022 section 1.1 "three bad cycles in a row already push the stamp past 900 s" (overclaim; B conceded in part, R2-B row 8) | NOT MET |
| 1 | | C | X-019 (Q2 "answered", verified false at `issue-watcher.md:873`); X-023 (line 1078 vs 1079); X-016 (vs `setup.md:556`) | NOT MET |
| 2 | Technical approaches feasible with stated constraints | A | NFR-3 "the reader seeks to `size - remaining`, never reads the file head"; the X-020 defect is a wrong call target, fixed by moving the reader onto `AuditLog` with the seam unchanged (R2-A row 1) (re-eval) | MET |
| 2 | | B | "add one method `read_lines(rotations, max_bytes)` using `self.path`"; tail read at `max(0, size - max_bytes)` | MET |
| 2 | | C | "`slo_complete` \| Boolean: retained evidence covers the requested seven-day interval" needs a gap-free coverage oracle that does not exist; C conceded ("Oldest timestamp cannot prove continuity", R2-C) (re-eval) | NOT MET |
| 3 | Terminology consistent and accurate | A | `cycle_streak`, `window_complete`, `STREAK_THRESHOLD` used with one meaning in FR-5 to FR-7, section 4 and AC-1 to AC-6 | MET |
| 3 | | B | "run" / `consecutive_bad` / `ALERT_EXITS` used with one meaning in FR-6 to FR-12 | MET |
| 3 | | C | `short` means "fewer than three eligible cycles" (E2) but FR-3 says "A recent good cycle ... is decisive"; E2 labels a decided case `short` (re-eval) | NOT MET |
| 4 | No internal contradictions | A | X-014: section 1 "Build now, same PR as the reader" vs OQ-7 "a second for W6" | NOT MET |
| 4 | | B | X-015: FR-1 "Add one pure function" vs section 4 "add one method `read_lines`" with I/O and a `readable` flag | NOT MET |
| 4 | | C | X-017: FR-4 "Integer 0..3, or null when evidence is incomplete" vs E14 "streak 2" under `short`; X-018: NFR-4.2 "Existing JSON field names and shapes stay" vs FR-4 redefined `healthy` | NOT MET |
| 5 | Claims supported by evidence or rationale | A | Scope table "Reason" column, e.g. "a 7-day window needs a larger byte budget than `status` should spend"; line citations throughout | MET |
| 5 | | B | Section 1.1 reasoning; "The bad set is one constant ... so the owner's answer to Q2 is a one-token change" | MET |
| 5 | | C | OQ-3 rationale "counting it bad would alert on a benign overlap, and resetting on it would hide real bad cycles" | MET |
| | **Subtotal** | | A 3/5, B 3/5, C 1/5 | |

### Structure (5 criteria)

| # | Criterion | Var | Evidence | Verdict |
|---|---|---|---|---|
| 1 | Logical section ordering | A | "## 1. Scope and split" then FR, NFR, interface, docs, AC, tests, risks, "## 9. Open questions" | MET |
| 1 | | B | "## 1. Scope and split" ... "## 9. Open questions for the owner" in the same order | MET |
| 1 | | C | "## 1. Scope and delivery gates" ... "## 9. Owner questions and recommended answers" | MET |
| 2 | Consistent hierarchy depth | A | Flat H2 1-9; FR and NFR as bold numbered items, no orphaned H3 | MET |
| 2 | | B | "### 1.1 Finding", "### 1.2 Split" under section 1; topic H3 ("### Shared reader", "### Three-in-a-row rule") under section 2 | MET |
| 2 | | C | "### FR-1" to "### FR-7" and "### NFR-1" to "### NFR-4" with sub-numbered items | MET |
| 3 | Clear separation of concerns | A | Behaviour in section 2, code sketch isolated in "## 4. Module and interface sketch" | MET |
| 3 | | B | "## 4. Smallest-diff implementation path" separate from the FRs | MET |
| 3 | | C | "## 4. Edge-case matrix" separate from FR/NFR | MET |
| 4 | Navigation aids (cross-references) | A | "(see OQ-2)", "`AuditTail` (section 4)" | MET |
| 4 | | B | "No new verb (see Q5)", "the reader flag of FR-4" | MET |
| 4 | | C | "note the stderr-fallback blind spot in section 8", "(OQ-6)" | MET |
| 5 | Follows artifact-type conventions | A | FR-n, NFR-n, AC-n IDs; risk and open-question registers | MET |
| 5 | | B | FR-n, NFR-n, AC-n, D-n IDs | MET |
| 5 | | C | FR-n, NFR-n.m, A-n, E-n IDs | MET |
| | **Subtotal** | | A 5/5, B 5/5, C 5/5 | |

### Clarity (5 criteria)

| # | Criterion | Var | Evidence | Verdict |
|---|---|---|---|---|
| 1 | Unambiguous language | A | 0 vague occurrences (SR count); each table row has one effect | MET |
| 1 | | B | 0 vague occurrences (SR count) | MET |
| 1 | | C | E16 "alert false (or null with `short`)" gives two allowed answers; NFR-2.1 "roughly 300 bytes" (re-eval) | NOT MET |
| 2 | Concrete rather than abstract | A | "`STATUS_TAIL_BYTES = 256 * 1024`" | MET |
| 2 | | B | "`ALERT_EXITS = frozenset({1, 2, 3, 4, 5, 6, 7})`" | MET |
| 2 | | C | "The default bound is 1 MiB per file" | MET |
| 3 | Each section has a clear purpose | A | "The design goal is one audit-log reading layer with two seams" | MET |
| 3 | | B | "So W8 stays small: one reader, one pure rule, five additive JSON fields, no new exit code." | MET |
| 3 | | C | "Status result means: exit code, plus the `alert` and `audit_evidence` values" | MET |
| 4 | Acronyms and domain terms defined on first use | A | No evidence found: "W12 SLO caller (FU-10)", "FR-021", "S17" used without expansion (searched sections 1-3) | NOT MET |
| 4 | | B | No evidence found: "design FR-021", "SLO", "FU-5" used without expansion (searched sections 1-3) | NOT MET |
| 4 | | C | No evidence found: "W12 / FU-10 ... Add bounded SLO reporting" without expansion (searched sections 1-2) | NOT MET |
| 5 | Actionable next steps or decision points | A | OQ-1 to OQ-9, each "Recommended: ..." | MET |
| 5 | | B | Q1 to Q8, each "Recommended: ..."; four-step order of work | MET |
| 5 | | C | OQ table "Recommended answer" column | MET |
| | **Subtotal** | | A 4/5, B 4/5, C 3/5 | |

### Risk Coverage (5 criteria)

| # | Criterion | Var | Evidence | Verdict |
|---|---|---|---|---|
| 1 | At least 3 risks with probability and impact | A | Risk table columns "Id \| Risk \| Mitigation"; no probability or impact | NOT MET |
| 1 | | B | One "Level" column (e.g. "\| Medium \|"); one rating does not separate probability from impact (re-eval) | NOT MET |
| 1 | | C | "Why it matters" column gives impact only; no probability | NOT MET |
| 2 | Mitigation for each risk | A | R-1 to R-7 each have a Mitigation cell | MET |
| 2 | | B | All nine rows have a Mitigation cell | MET |
| 2 | | C | R-1 to R-10 each have a Mitigation cell | MET |
| 3 | Failure modes and recovery | A | FR-8 "never raises out of `status_report`"; R-1 "age rule still fires after 900 s" | MET |
| 3 | | B | FR-4 "sets a flag in the return value (`readable=False`) instead of raising" | MET |
| 3 | | C | R-3 "Decidability classes ... null alert rather than a guess" | MET |
| 4 | External dependencies and their failure scenarios | A | R-7 "PR #946 moved lines ... more PRs may follow"; R-5 consumers that parse only `healthy` | MET |
| 4 | | B | "The W11 retry creates a second session \| High \| ... blocked until a live test" | MET |
| 4 | | C | FR-5 "A stopped workspace cannot deliver a local check" | MET |
| 5 | Monitoring or validation mechanism | A | `skipped_lines`, `read_error`, AC-13 pin test | MET |
| 5 | | B | "`audit_readable` (bool, the reader flag of FR-4)" | MET |
| 5 | | C | "`audit_evidence` ... `health_reasons`" | MET |
| | **Subtotal** | | A 4/5, B 4/5, C 4/5 | |

### Invariant and Edge Case Coverage (5 criteria)

| # | Criterion | Var | Evidence | Verdict |
|---|---|---|---|---|
| 1 | Collection boundaries (empty, single, max) | A | FR-6 "fresh install, budget spent, `.1` absent"; AC-9 "Against a 10 MiB `audit.jsonl`" | MET |
| 1 | | B | FR-4 "A missing file is skipped"; AC-8 "a log 100 times larger than `max_bytes`" | MET |
| 1 | | C | E1 "Log absent or empty", E2 "One cycle", E21 "Huge line" | MET |
| 2 | State interactions across component boundaries | A | FR-7 "`status` exits 1 ... when `not healthy or cycle_streak.alert`"; AC-10 "succeeds while another process holds the `once` lock" | MET |
| 2 | | B | Section 1.1 stamp vs streak; FR-12 "exits 1 when `healthy` is false or `alert` is true" | MET |
| 2 | | C | E24 "Audit present but store unreadable \| exit 6 unchanged"; E25 | MET |
| 3 | Guard condition gaps | A | FR-4 "Only lines with `kind == "cycle"` and an `int` `exit` are classified"; AC-5 "a `cycle` line with a string `exit` is ignored" | MET |
| 3 | | B | FR-6 "(a `bool` is not an int here)" | MET |
| 3 | | C | E18 "`exit` is a boolean `true`"; E20 "`dry_run: "false"` (string)" | MET |
| 4 | Count divergence (off-by-one, inclusive/exclusive) | A | FR-5 "`alert` is `count >= STREAK_THRESHOLD`"; AC-4 "Bad, bad, `cycle_complete`, bad gives `count == 1`" | MET |
| 4 | | B | FR-8 "Alert when the run length is 3 or more"; AC-7 "with 2 and 0 the run is 2" | MET |
| 4 | | C | A1 "before the third it exits 0"; FR-2 "The reported streak is capped at 3" | MET |
| 5 | Interaction effects when features combine | A | AC-3 "Bad, `lock_held` 75, bad, `disabled` 0, bad gives `count == 3`"; AC-14 reader to `slo_numbers` | MET |
| 5 | | B | AC-3, AC-4 neutral lines between bad lines; AC-12 reader to `slo_numbers` | MET |
| 5 | | C | E9, E13 (rotation boundary), E15 (rotation between opens) | MET |
| | **Subtotal** | | A 5/5, B 5/5, C 5/5 | |

Shared gap, not scored as a difference: none of the three addresses INV-001 (level-triggered alert, intermittent fault missed by a slow poller) or INV-025 (one `state_dir` per repository under zero-setup `run-all`, `status` reads one default config `cli.py:33`). Both are carried into the refactor plan.

### Qualitative Summary

| Dimension | Variant A | Variant B | Variant C |
|-----------|-----------|-----------|-----------|
| Completeness | 4/5 | 4/5 | 5/5 |
| Correctness | 3/5 | 3/5 | 1/5 |
| Structure | 5/5 | 5/5 | 5/5 |
| Clarity | 4/5 | 4/5 | 3/5 |
| Risk Coverage | 4/5 | 4/5 | 4/5 |
| Invariant and Edge Case Coverage | 5/5 | 5/5 | 5/5 |
| **qual_score** | **25/30 = 0.833** | **25/30 = 0.833** | **23/30 = 0.767** |

### Edge-case floor check

| Variant | Invariant and Edge Case score | Floor (>= 1/5) | Eligible as base |
|---|---|---|---|
| A | 5/5 | pass | yes |
| B | 5/5 | pass | yes |
| C | 5/5 | pass | yes |

Result: no variant is excluded; the floor was not suspended.

## Position-Bias Mitigation

Pass 1 scored all 30 criteria in input order (A, B, C); Pass 2 scored them again independently in reverse order (C, B, A). 83 of 90 verdicts agreed. The 7 disagreements were re-evaluated with both passes' evidence side by side; the re-evaluation is final.

| # | Criterion | Variant | Pass 1 (A,B,C) | Pass 2 (C,B,A) | Agreement | Re-evaluation (both passes' evidence) | Final |
|---|---|---|---|---|---|---|---|
| 1 | Completeness 1 (all explicit requirements) | A | MET | NOT MET | DISAGREE | Pass 1 checked the six success criteria only; Pass 2, after reading C's W11 row first, grepped the constraint "never create a second session (FR-21)" and found 0 hits in A. The constraint is an explicit source requirement. | NOT MET |
| 2 | Completeness 1 | B | MET | NOT MET | DISAGREE | Pass 1 took the W6 row "build now" at face value; Pass 2 compared it with C's FR-6 checker. B's own D-6 says the log names are not in the files read, and B conceded it builds no check (R2-B row 3). | NOT MET |
| 3 | Correctness 2 (approach feasible) | A | NOT MET | MET | DISAGREE | Pass 1 read the failing `audit.read_tail(audit.state_dir, ...)` call as infeasibility. The failure is a wrong call target (already scored under Correctness 1); the tail-reader approach is feasible as a method on `AuditLog`, and the debate kept A's seam unchanged (R2-A row 1). | MET |
| 4 | Correctness 2 | C | MET | NOT MET | DISAGREE | Pass 1 saw no infeasible machinery in a behaviour-only spec; Pass 2 noted `slo_complete` claims seven-day coverage with no coverage oracle, which C conceded. | NOT MET |
| 5 | Correctness 3 (terminology) | C | NOT MET | MET | DISAGREE | Pass 2 read `short` as one consistent label; on re-reading, E2 labels a decided good cycle `short` while FR-3 calls a good cycle decisive. The label carries two meanings. | NOT MET |
| 6 | Clarity 1 (unambiguous) | C | NOT MET | MET | DISAGREE | Pass 2 counted only 2 hedge words; on re-reading, E16 states two allowed results ("alert false (or null with `short`)"), which is ambiguous on its face. | NOT MET |
| 7 | Risk 1 (probability and impact) | B | MET | NOT MET | DISAGREE | Pass 1 accepted the Low/Medium/High "Level" column; the criterion asks for probability and impact, and one combined rating gives neither separately. | NOT MET |

Disagreements re-evaluated: 7
Final verdicts changed relative to Pass 1: 5 (rows 1, 2, 3, 4, 7); relative to Pass 2: 2 (rows 5, 6)
No disagreement was systematic for one position: Pass 1 was more lenient on rows 1, 2, 4, 7 and stricter on rows 3, 5, 6.

## Combined Scoring

`variant_score = 0.50 x quant + 0.50 x qual`

| Variant | Quant | Quant (x0.50) | Qual | Qual (x0.50) | **Final Score** | Rank by score | Debate tiebreaker (diff points won) |
|---------|-------|---------------|------|--------------|-----------------|---------------|-------------------|
| A | 0.9581 | 0.4790 | 0.8333 | 0.4167 | **0.896** | 2 | 44/60 = 73.3% (8 sole) |
| B | 0.9949 | 0.4974 | 0.8333 | 0.4167 | **0.914** | 1 | 36/60 = 60.0% (5 sole) |
| C | 0.9667 | 0.4834 | 0.7667 | 0.3833 | **0.867** | 3 | 29/60 = 48.3% (6 sole) |

**Margin**: B 0.914 vs A 0.896 = 0.018 (1.8 points), below the 0.05 threshold.
**Tiebreaker applied**: Yes, step 1 (debate performance).

### Tiebreaker computation (protocol A.4)

Source: the Scoring Matrix of `debate-transcript.md` (lines 850-919). Only S, C and X diff points count; the 12 shared-assumption rows (A-NNN) are dispositions (ACCEPT/QUALIFY/REJECT), not variant wins. Of 68 S/C/X points, 8 were undebated (S-007, S-008, S-011, S-012, C-019, C-024, C-026, C-031), leaving 60.

A variant "wins" a point when the winner is that variant or a hybrid that names it.

| Variant | Sole wins | Sole-win IDs | Wins incl. hybrids | Share of 60 |
|---|---|---|---|---|
| A | 8 | C-003, C-012, C-013, X-008, X-009, X-013, X-014 (repaired A), X-019 | 44 | 73.3% |
| B | 5 | S-006, C-002, C-022, X-015 (repaired B), X-020 | 36 | 60.0% |
| C | 6 | S-004, C-018, C-027, C-028, X-010, X-024 | 29 | 48.3% |

A won more diff points than B on both counts (73.3% vs 60.0% including hybrids, 8 vs 5 sole), a gap of 13.3 points, well outside 5%. Step 1 decides; steps 2 (correctness count, A 3 = B 3) and 3 (input order, A first) are not needed, and step 3 would also select A.

Final ranking after the tiebreaker: 1. A (base), 2. B, 3. C.

Robustness: under both sensitivity variants above (SR as concrete/substantive lines; X-017 counted as three pairs) B still leads A by less than 0.05 (0.023 and 0.018), so the tiebreaker still applies and still selects A.

## Selected Base: Variant A (blind)

### Selection Rationale

1. B leads A by 0.018 on the combined score, inside the 0.05 band, so protocol A.4 hands the decision to debate performance. A won 44 of 60 debated diff points (8 outright) against B's 36 (5 outright).
2. B's lead comes almost entirely from the quantitative layer: RC 18/18 vs 16/18 (A lacks the W11 "no second session" constraint and a statement that the output is not code) and DC (A leaves `ShadowVerdict` undefined). Both are small, additive repairs. The two variants tie on every qualitative dimension (25/30 each).
3. A carries the structure every advocate kept after Round 2. A's advocate: "A stays the right base, but for a narrower reason". B's advocate: "the repaired A is close to B plus four additions ... I accept all four". C's advocate: "A: Best structural base after concessions". The four additions B accepted are A's: the completeness flag (`window_complete`), the pin test over the reason table (AC-13), one total byte budget read current-file-first, and one nested `cycle_streak` key (C-003, C-011, C-013, X-008, X-009 all A, unanimous).
4. B's main gap does not repair cheaply: it builds no W6 acceptance check (seed success criterion 4; B conceded, R2-B row 3), and its reader opens `.1` before the current file, which gives a wrong window under rotation (R2-A N2, conceded R2-B row 1).
5. C, the most complete on paper (5/5 Completeness), scored 1/5 on Correctness: a false claim that design Q2 answered the sink question (X-019, verified), a doc promise opposite to the cited runbook line (X-016, verified), a redefined `healthy` (X-018) and an infeasible `slo_complete`. C's advocate conceded all of these.

A's own defects are known and bounded: the call on the shadowed `audit` parameter (X-020), the false "existing tests pass untouched" (X-024), the W6 packaging contradiction (X-014), the cron log read as JSON (X-010) and several state rules the debate replaced (C-006, C-007, C-008, C-010, C-012, C-027). Each has an agreed repair; the refactor plan lists them.

### Strengths to Preserve from Base (Variant A)

1. One reading seam: a byte-bounded tail reader beside the writer in `audit.py`, pure reducers beside `status_report` and `slo_numbers` in `cycle.py`; "New consumers add a reducer, not a reader" (section 1; S-001, C-001).
2. `window_complete`: a log cut by rotation never invents an alert and never hides one the visible lines prove (FR-6; U-001, C-011).
3. One classification table keyed on the resolved `exit`, with a reason split only for exit 0, and a pin test against `REASON_TABLE` (FR-4, AC-13; U-002, C-009).
4. One total byte budget, `STATUS_TAIL_BYTES` = 256 KiB, current file first (NFR-3; C-003, X-008, unanimous).
5. One nested `cycle_streak` key in the report, following the existing structured `counts`, `stale`, `retry` (FR-7; C-013, X-009, unanimous).
6. `healthy` keeps its age-only meaning; exit 1 is `not healthy or alert`; planned stops are neutral (FR-4, FR-7; C-005, C-014, unanimous).
7. Design Q2 is the retry-argv question, not the sink; record the sink under FU-4 (R-6; U-003, X-019, verified).
8. Read-only and lock-free proofs: AC-10 (mtimes, sizes, no file created, `status` runs while `once` holds the lock) and NFR-1/NFR-2.
9. Property test over random cut points and the counting file wrapper for the byte bound (section 7, AC-9; U-005).
10. Line-cited documentation change list (section 5) and owner questions each with a recommendation (section 9).

### Strengths to Incorporate from Non-Base Variants

From Variant B:

1. Reader as a method on `AuditLog` (`audit.py:131`), avoiding the `audit` parameter that shadows the module at `cycle.py:1564` (section 4; C-002, X-020, U-011).
2. Do-NOT-build list and four-step order of work, each step green (section 4; S-006, U-013).
3. W15 split: the FU-4 runbook part now, the full rewrite after the S17 live tests (section 1.2; C-022, U-015).
4. Premise check: the age rule already fires near the third bad cycle at the 5-minute cadence, so W8 adds the reason and cadence independence; wording softened per R2-B row 8 (section 1.1; S-003, X-022, A-017, U-010).
5. Inventory of cycles that never reach `audit.jsonl`, extended with the killed-cycle case (FR-10; R2-B E9, R2-A N5).
6. The W11 guard "a retry must never create a second session (FR-21)" (section 1.2 row W11; seed R9).
7. Extra stale-doc catches: `issue-watcher.md:127`, section 10.3, the runbook sentence "reads only the local store" (at `setup.md:554`, not 548, X-021), and the `status_report` docstring at `cycle.py:1578-1580` (sections 4 and 5; U-014, S-009).
8. `ALERT_EXITS` as one editable constant so the owner's exit-2 answer is a one-token change (FR-7; U-012, C-006).
9. Exit 6 precedence by call order: audit read after `_read_store_doc` (R2-B E8); `RecursionError`, `UnicodeError`, `OSError` contained so the reader never raises into exit 1 (R2-B E5, INV-005).
10. "No code is written by this document" status line (seed R11).

From Variant C:

1. Edge-case matrix E1-E26, relabelled for the merged rules and with the X-017 repairs (section 4; S-004, U-016).
2. Regression-surface table naming the existing tests to update on purpose, including `test_status_json_has_exactly_the_design_fields` (section 7; X-024, U-017, C-025).
3. Literal default bad set {3, 4, 5, 6, 7} (`setup.md:558`), exits 1 and 2 neutral by default (FR-2; C-006, X-001).
4. Unknown integer exit ignored and diagnosed, never good or bad (FR-2; C-007, X-011).
5. Dry-run cycles excluded in both directions (FR-2; C-008, X-003).
6. Strict eligibility: `type(exit) is int` (bool rejected), `dry_run is False`, huge line skipped unbuffered (FR-2, NFR-2.2, E18, E20; C-004).
7. Count capped at 3 (FR-2; C-027).
8. Untrusted-input rules and the hostile-text test: no eval, no backtracking regex, only closed tokens in output (NFR-3.3, NFR-3.4, A15; C-028, U-020).
9. Neutral exits do not count toward deciding the window (FR-3; C-010).
10. Evidence diagnostic codes (`complete`, `short`, `missing`, `limited`, `error`) as a diagnostic inside `cycle_streak` only; `alert` stays boolean (FR-4; C-011, X-017 repaired).
11. W6 verdict semantics: caller-supplied paths, pass vs inconclusive classes, no merging of two repositories, counts and fixed codes only; cron capture is mixed text (FR-6; C-023, X-010, X-012, U-018).
12. Sink caveats: stopped workspace (`setup.md:557`), deduplication left to the monitor, exit 1 now means "needs attention" (FR-5, R-7; C-018, A-001, A-002, U-021, U-022).
13. Charge the look-behind byte to the budget; integer age boundary tests 899/900/900.9/901; FR-021 test extended to the read path (R2-C N5, N7).
