# Step 3 Hybrid Scoring, Pass 1 (evaluation order A, B, C)

Algorithm: `/home/coder/.claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md` (A.1 to A.3). Variants scored as written: `blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`. Debate transcript used only as evidence of which claims survived. Code claims checked against `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py` (read: lines 536-549 `_check_git_save` nested confinement, 2316-2334 `SECRET_NAME_RE` and token shapes, 2403-2462 `file_has_secret`, `first_secret`, URL pattern, `_scan_stream`, 2678-2693 nested history name checks).

## 1. Quantitative layer

### 1.1 Requirement coverage (RC)

Source requirements: seed brief Success Criteria, Constraints and Open Questions, plus the issue's gaps 1 to 4 and items 5 to 12 (20 items).

| # | Source requirement | A | B | C |
|---|---|---|---|---|
| R01 | Gap 1 fixed so the save refuses | no (comment only, sec 3) | yes | yes |
| R02 | Gap 1 failing-first regression test | no ("Both tests pass on the current code") | yes | yes |
| R03 | Gap 2 fix plus failing-first test | yes | yes | yes |
| R04 | Gap 3 fix plus failing-first test | yes | yes | yes |
| R05 | Gap 4 fix plus failing-first test | yes | yes | yes |
| R06 | Refusal reasons name path or patch only, never matched text | yes | yes | yes |
| R07 | Items 5 to 12 each have a decision | yes | yes | yes |
| R08 | Each item fix has a test or is accepted with one line (item 12 docs fix) | no (item 12 "No test") | no ("No test") | yes |
| R09 | False-positive policy stated for gap 1 context and removed lines | yes | yes | yes |
| R10 | False-positive policy stated for gap 3 tree-entry names | yes | yes | yes |
| R11 | Every new git read shape listed, or none stated | yes | yes (lists the call) | yes |
| R12 | New read shape added to the allowlist table and `test_runner.py` | yes | no (generic table only) | yes |
| R13 | Scope confined; no `--force`, no `git branch -D`, no new deletion | yes | yes | yes |
| R14 | No new false refusals on documented `postgres://user:pass@localhost` | yes | yes | no (widens `first_secret`) |
| R15 | Checks named: pytest, `ruff check`, `ruff format --check` | yes | yes | yes |
| R16 | Open question gap 1 answered | yes | yes | yes |
| R17 | Open question gap 2 answered | yes | yes | yes |
| R18 | Open question gap 3 answered | yes | yes | yes |
| R19 | Open question gap 4 answered, including the worktree-side hole | yes | yes | yes |
| R20 | Open question items 7, 8, 11 decided | yes | yes | yes |
| | **Matched / total** | **17/20 = 0.850** | **18/20 = 0.900** | **19/20 = 0.950** |

### 1.2 Internal consistency (IC)

Scorable claims estimated from specific, falsifiable statements (A dense 210 lines, B dense 201 lines, C 97 lines of long prose).

| Variant | Scorable claims (est.) | Contradictions found | IC |
|---|---|---|---|
| A | 80 | 2: (1) G3-R2 "a folder named `secrets` ... does not refuse, as today for reachable history" is false (code 2683-2688 name-checks `rev-list` tree paths; debate X-005, A conceded); (2) sec 3 requirement-constraint conflict, gap 1 "conflicts with the issue's Done when" | 1 - 2/80 = 0.975 |
| B | 90 | 5: (1) "no security gain" for a `_NESTED_READ_TAILS` entry is false (code 541-546; X-004, B conceded); (2) `_read_saved_edits` cited at 3856, actual 3840; (3) F1 "Gap 1 only ever republishes text that is already on a remote" vs R1.1 refusing that text while R1.4 allows shared tokens (A-001 CONTRADICTED); (4) sec 1 "structural cleanup ... expected outcome unchanged" vs commit 6 `refactor:` that changes the tail length; (5) "no new git read shape" vs the brief's rule that a new read is registered in the allowlist table | 1 - 5/90 = 0.944 |
| C | 55 | 2: (1) "raw file/object scans retain their current strict URL policy" vs "deliberately aligns untracked saved-file URL checking" (also conflicts with brief constraint, X-003, C conceded); (2) "existing reachable-history checks are not loosened" while dangling directory entries are skipped, so dangling trees are looser than reachable history (X-005, C conceded) | 1 - 2/55 = 0.964 |

### 1.3 Specificity ratio (SR)

Sample: the first 30 substantive statements of each variant after its title (headings, metadata and boilerplate excluded). Concrete = names a function, line, constant, byte value, test name, reason string or threshold. Vague = general wording without such an anchor. Supporting counts by grep: line-number references A 69, B 79, C 0; backticked code spans A 338, B 349, C 95.

| Variant | Concrete | Vague | SR |
|---|---|---|---|
| A | 28 | 2 ("possible clean-up", "exact helper is UNVERIFIED") | 0.933 |
| B | 29 | 1 ("A binary file that embeds a password URL is rare") | 0.967 |
| C | 21 | 9 (e.g. "Principal risks are false refusals ...", "potentially user-authored state", "unusually long", "hostile object-store integrity is outside") | 0.700 |

### 1.4 Dependency completeness (DC)

Internal references counted (definitions excluded) and checked to resolve inside the same document.

| Variant | References | Resolved | DC |
|---|---|---|---|
| A | 19 (9 "section N" refs, 8 P1-P4 refs, 2 G-R refs) | 19 | 1.000 |
| B | 34 (18 F1-F9 refs, 9 R-id refs, 7 "section N" refs) | 34 | 1.000 |
| C | 9 ("above"/"below" refs: placeholder exception, item 6 accepted below, items 7, 8, 11 below, dispositions above, the explicit example policy, the four pre-save refusals, listed locations, etc.) | 9 | 1.000 |

### 1.5 Section coverage (SC)

`grep -c '^## '`: A 11, B 13, C 6. Max 13.

| Variant | H2 count | SC |
|---|---|---|
| A | 11 | 0.846 |
| B | 13 | 1.000 |
| C | 6 | 0.462 |

### 1.6 Quantitative score

quant = 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC

| Variant | RC | IC | SR | DC | SC | quant |
|---|---|---|---|---|---|---|
| A | 0.850 | 0.975 | 0.933 | 1.000 | 0.846 | 0.255 + 0.244 + 0.140 + 0.150 + 0.127 = **0.916** |
| B | 0.900 | 0.944 | 0.967 | 1.000 | 1.000 | 0.270 + 0.236 + 0.145 + 0.150 + 0.150 = **0.951** |
| C | 0.950 | 0.964 | 0.700 | 1.000 | 0.462 | 0.285 + 0.241 + 0.105 + 0.150 + 0.069 = **0.850** |

## 2. Qualitative layer (CEV, machine-readable)

Format: `CRIT|variant|dimension|criterion|verdict|evidence`. A MET without citable evidence defaults to NOT_MET.

### Variant A

CRIT|A|completeness|1|NOT_MET|Sec 3: gap 1 tests "pass on the current code", no fix; item 12 "No test (documentation only)"
CRIT|A|completeness|2|MET|G3-R3 unparsable tree refuses (fail closed); G4-R2 non-zero exit and over-cap output refuse
CRIT|A|completeness|3|MET|Sec 9: "the shared reader first, because gap 2 builds on it"; gap 3 kept after gap 4
CRIT|A|completeness|4|MET|Sec 11 lists seven acceptance criteria including tests that fail on 94f406cbd
CRIT|A|completeness|5|MET|Sec 10: "Out of scope, noted for follow-up: ignored and untracked files ... get no URL-password check"
CRIT|A|correctness|1|NOT_MET|G3-R2 "folder named secrets ... does not refuse, as today" is false; code 2683-2688 name-checks tree paths
CRIT|A|correctness|2|MET|Trees parsed from existing cat-file bytes; nested tail confinement verified at code lines 541-546
CRIT|A|correctness|3|MET|Shared defined once in P4 and used consistently; requirement IDs G1-R1 to G4-R2 stable
CRIT|A|correctness|4|NOT_MET|Sec 3 admits gap 1 "conflicts with the issue's Done when", a requirement-constraint conflict
CRIT|A|correctness|5|MET|Each gap opens with "Finding (verified)" citing line numbers, e.g. _scan_tracked line 3019
CRIT|A|structure|1|MET|Principles, decisions, gaps 1-4, items, read shapes, order, risks, acceptance; prerequisites precede dependents
CRIT|A|structure|2|MET|Eleven numbered H2 sections, no H3; every gap uses the same bold sub-labels
CRIT|A|structure|3|MET|Each gap splits Finding, Requirements, Functions changed, False-positive policy, Tests
CRIT|A|structure|4|MET|Cross-references such as "section 7, item 6" and "Reason in section 2"
CRIT|A|structure|5|MET|Numbered shall-requirements G1-R1 to G4-R2 plus acceptance criteria, standard requirements-spec form
CRIT|A|clarity|1|NOT_MET|Item 12 placement "add after the --as changes" is ambiguous; push helper left UNVERIFIED
CRIT|A|clarity|2|MET|Exact fixture bytes and reason strings, e.g. "a secret-named path in its index (secrets.json)"
CRIT|A|clarity|3|MET|Sec 1 states its purpose: "so that the next person ... does not reopen these gaps"
CRIT|A|clarity|4|MET|P4 defines shared as reachable from a remote-tracking ref; _SCAN_OVERLAP defined with its value
CRIT|A|clarity|5|MET|Sec 3 names "the one point the owner must confirm"; sec 9 gives nine ordered commits
CRIT|A|risk|1|NOT_MET|Sec 10 table has Risk, Effect, Handling columns; no probability given for any risk
CRIT|A|risk|2|MET|Every row of the sec 10 risk table has a Handling entry
CRIT|A|risk|3|MET|Dangling objects refuse "until its dangling objects are pruned"; _c_unquote fail-closed by construction
CRIT|A|risk|4|MET|Risk row on nested config running an index helper; git-version dependence of ORIG_HEAD marked UNVERIFIED
CRIT|A|risk|5|MET|Parity unit test "fails when anyone edits SECRET_NAME_RE"; mutation proofs recorded in the PR
CRIT|A|invariant|1|MET|G4-R2 "output over the cap refuses"; _tree_entries raises when the name is empty
CRIT|A|invariant|2|MET|Gap 1 links patch context lines to the _bundle_local_commits scan; G3-R5 orders nested checks
CRIT|A|invariant|3|MET|_tree_entries raises on missing space or NUL, non-octal mode, short id; G3-R3 fail closed
CRIT|A|invariant|4|MET|Item 6 places token after (1 << 20) - 1500 bytes; id_len = len(oid) // 2 gives 20 or 32
CRIT|A|invariant|5|MET|Gap 4 test notes the gap 3 tree check cannot catch it; gap 3 ordered after gap 4

### Variant B

CRIT|B|completeness|1|NOT_MET|Item 12 "No test"; ls-files not registered in _NESTED_READ_TAILS despite the brief's allowlist rule
CRIT|B|completeness|2|MET|R3.2 unparsable tree refuses; R4.2 index read failure refuses as the other nested reads do
CRIT|B|completeness|3|MET|Sec 10: each extraction commit precedes its fix, e.g. _batch_objects before gap 3
CRIT|B|completeness|4|MET|Sec 12 gives seven acceptance criteria matching the issue's Done when
CRIT|B|completeness|5|MET|Sec 13 follow-up candidates: "none is part of this change"
CRIT|B|correctness|1|NOT_MET|"no security gain" claim false per code 541-546; _read_saved_edits cited 3856, actually 3840
CRIT|B|correctness|2|MET|_hunk_text extraction and documentation-host lookahead are feasible with the existing hunk walk and regex
CRIT|B|correctness|3|NOT_MET|Commit 6 labelled refactor though it "changes behaviour only by the longer tail"
CRIT|B|correctness|4|NOT_MET|F1 says gap 1 republishes only shared text; R1.1 refuses it while R1.4 allows shared tokens
CRIT|B|correctness|5|MET|Facts F1-F9 each cite code or test lines and drive the decisions table
CRIT|B|structure|1|MET|Scope, verified facts, decisions, gaps, items, shapes, order, risks, acceptance, follow-ups in dependency order
CRIT|B|structure|2|MET|Thirteen numbered H2 sections, no H3; gaps share Requirements, Functions, policy, tests labels
CRIT|B|structure|3|MET|Verified facts F1-F9 kept in their own section, separate from decisions and requirements
CRIT|B|structure|4|MET|Fact IDs cited inline, e.g. "(F3)", plus "see section 13"
CRIT|B|structure|5|MET|Numbered shall-requirements R1.1 to R4.2 with acceptance criteria
CRIT|B|clarity|1|MET|Exact reason strings and exact insertion sentences for docs lines 654 and 657
CRIT|B|clarity|2|MET|Fixture bytes given, e.g. hunter2pass URL wrapped in NUL bytes appended to bin2.dat
CRIT|B|clarity|3|MET|Sec 2 "Verified facts that drive the decisions"; sec 13 "Recorded for the owner to decide"
CRIT|B|clarity|4|MET|"A documentation host is, case-insensitively, localhost, 127.0.0.1, [::1] ..." defined on first use
CRIT|B|clarity|5|MET|Sec 10 lists ten commits with exact conventional commit messages
CRIT|B|risk|1|NOT_MET|Sec 11 table has Risk, Effect, Mitigation; no probability, only "rare" on one row
CRIT|B|risk|2|MET|Every sec 11 row carries a Mitigation entry
CRIT|B|risk|3|MET|"The remedy is to commit and push the edit, or keep the worktree; nothing is lost"
CRIT|B|risk|4|MET|Risk row "Test fixture depends on git ordering (gap 4)" with a run-time precondition assert
CRIT|B|risk|5|MET|Precondition asserts prove the hidden name is absent from rev-list and log output
CRIT|B|invariant|1|MET|Entry unreadable when "the name is empty or holds /"; output bounded by the SAVE_MAX_BYTES cap
CRIT|B|invariant|2|MET|F1 ties patch context lines to the _bundle_local_commits object scan
CRIT|B|invariant|3|MET|"any other oid length is unreadable"; an id running past stop is unreadable
CRIT|B|invariant|4|MET|Item 9b hook "before the third diff ... --binary call"; item 6 edge at (1 << 20) - 300
CRIT|B|invariant|5|MET|Risk "Wider scan by accident": URLs in first_secret would refuse ordinary notes (F3)

### Variant C

CRIT|C|completeness|1|MET|All four gaps get fixes and failing-first tests; items 5-12 each decided; item 12 gets a test
CRIT|C|completeness|2|MET|Negative controls for localhost.evil and placeholder plus second URL; malformed and truncated batch responses
CRIT|C|completeness|3|MET|Both _git_object_hit callers updated; shape added to _NESTED_READ_TAILS which _check_git_save dispatches
CRIT|C|completeness|4|MET|"Done means all four leak fixtures fail against the original implementation and pass with their respective fixes"
CRIT|C|completeness|5|MET|"It changes the save step, not removal eligibility, branch handling, restoration or evidence layout"
CRIT|C|correctness|1|MET|No code fact found false; _scan_stream checks both families, tails 256 and 1024 confirmed at 2414, 2454
CRIT|C|correctness|2|NOT_MET|first_secret URL widening breaks brief constraint; refuses untracked seed brief holding postgres://user:pass@localhost
CRIT|C|correctness|3|NOT_MET|"It currently passes" means the save succeeds, clashing with its failing-first test wording
CRIT|C|correctness|4|NOT_MET|"raw file/object scans retain their current strict URL policy" vs "deliberately aligns untracked saved-file URL checking"
CRIT|C|correctness|5|MET|Every open-question decision carries a "Reason:" sentence
CRIT|C|structure|1|MET|Scope, decisions, four leak fixes, remaining items, command boundaries, delivery in logical order
CRIT|C|structure|2|NOT_MET|Gaps use H3 headings while items 5-12 are bold paragraphs at another depth
CRIT|C|structure|3|NOT_MET|One H2 "Delivery order, risks and acceptance" mixes three concerns
CRIT|C|structure|4|NOT_MET|No section numbers, requirement IDs or line numbers; only "above" and "below" references
CRIT|C|structure|5|MET|Requirements phrased as shall-statements, e.g. "_scan_tracked shall check every added, context and removed"
CRIT|C|clarity|1|NOT_MET|Gap 3 reason left unspecified: "Report a new name hit using only the nested folder path"
CRIT|C|clarity|2|MET|Exception accepts only literal postgres://user:pass@localhost with a defined host boundary
CRIT|C|clarity|3|MET|Scope section opens "This specification closes the four publication gaps in issue 1168"
CRIT|C|clarity|4|NOT_MET|"phase 1" and "outer staged path union" used without definition
CRIT|C|clarity|5|MET|"Implement and commit in three independently reviewable slices" with numbered contents
CRIT|C|risk|1|NOT_MET|Risks listed in one sentence with no probability or impact per risk
CRIT|C|risk|2|NOT_MET|"Principal risks are false refusals ... SHA-256 width mistakes" listed without per-risk mitigation
CRIT|C|risk|3|NOT_MET|Malformed input refuses, but no recovery procedure for a refused save is stated
CRIT|C|risk|4|MET|"no claim about availability of a particular Git build is required"; both id widths tested deterministically
CRIT|C|risk|5|MET|"Assert positive controls actually contain their intended payload ... so fixture drift cannot make them vacuous"
CRIT|C|invariant|1|MET|"name-check every nonempty NUL-delimited index path"; output-cap refusal stops saving
CRIT|C|invariant|2|MET|"Existing historical-path checks shall run before reporting this extra hit"
CRIT|C|invariant|3|MET|"missing terminator, truncated ID, invalid mode/header or unconsumed body shall refuse"
CRIT|C|invariant|4|MET|Gap 2 placement across the 1 MiB boundary with a URL prefix exceeding 256 bytes
CRIT|C|invariant|5|MET|Placeholder exception "does not extend there"; placeholder plus second real URL negative control

## 3. Dimension subtotals and scores

| Variant | Completeness | Correctness | Structure | Clarity | Risk | Invariant | Met / 30 | qual |
|---|---|---|---|---|---|---|---|---|
| A | 4 | 3 | 5 | 4 | 4 | 5 | 25 | 0.833 |
| B | 4 | 2 | 5 | 5 | 4 | 5 | 25 | 0.833 |
| C | 5 | 2 | 2 | 3 | 2 | 5 | 19 | 0.633 |

combined = 0.50 quant + 0.50 qual

| Variant | quant | qual | combined |
|---|---|---|---|
| A | 0.916 | 0.833 | **0.874** |
| B | 0.951 | 0.833 | **0.892** |
| C | 0.850 | 0.633 | **0.742** |

Margin B over A: 0.018, below 0.05, so the A.4 tiebreaker (debate performance, then correctness count) applies after the two passes are reconciled. Correctness counts in this pass: A 3, B 2, C 2. The debate-points tally is left to the orchestrator; this pass did not count it.

## 4. Edge-case floor

| Variant | Invariant and edge case score | Floor (at least 1 of 5) |
|---|---|---|
| A | 5/5 | ELIGIBLE |
| B | 5/5 | ELIGIBLE |
| C | 5/5 | ELIGIBLE |

No suspension needed.

## 5. Notes on method

- Risk criterion 1 is NOT_MET for all three: none gives a probability for at least three risks.
- C's correctness 1 is MET because neither the code check nor the debate found a false code fact in C; its defects (URL widening, single-literal exemption, skipped directory entries) are design choices scored under correctness 2 and 4.
- Claim counts for IC and the SR sample are estimates from reading, as stated in each table.
