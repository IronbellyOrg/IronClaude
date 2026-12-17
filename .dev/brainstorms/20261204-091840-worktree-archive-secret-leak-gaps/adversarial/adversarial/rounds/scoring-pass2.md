# Step 3 Hybrid Scoring, Pass 2 (evaluation order C, B, A)

Algorithm: /home/coder/.claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md (A.1 to A.3). Variants scored as written (blind/variant-C.md, variant-B.md, variant-A.md), not the merged consensus. Code claims checked against /home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py at 94f406cbd. No tests or git experiments were run.

## 1. Quantitative layer

### 1.1 Requirement Coverage (RC)

Source requirements: the seed brief's Success Criteria, Constraints and Open Questions, the four gaps and items 5 to 12. No formal IDs exist, so topic matching was used (20 items).

| # | Source requirement | C | B | A |
|---|---|---|---|---|
| R01 | Gap 1 code fix (URL password on context/removed patch lines) | Y | Y | N (comment only, section 3) |
| R02 | Gap 1 failing-first test | Y | Y | N ("Both tests pass on the current code") |
| R03 | Gap 2 fix (unstaged binary URL check) | Y | Y | Y |
| R04 | Gap 2 failing-first test | Y | Y | Y |
| R05 | Gap 3 fix (dangling tree-entry names) | Y | Y | Y |
| R06 | Gap 3 failing-first test | Y | Y | Y |
| R07 | Gap 4 fix (index-only path sharing a blob) | Y | Y | Y |
| R08 | Gap 4 failing-first test | Y | Y | Y |
| R09 | Refusal reasons name a path or patch only, never matched text | Y | Y | Y |
| R10 | Items 5 to 12 each have a decision | Y | Y | Y |
| R11 | Fixed items 5-12 carry a test ("fix with test, or accept") | Y (item 12 guide test) | N (item 12 "No test") | N (item 12 "No test") |
| R12 | False-positive policy for gap 1 context/removed lines stated | Y | Y | Y |
| R13 | False-positive policy for gap 3 tree-entry names stated | Y | Y | Y |
| R14 | Every new git read shape listed, added to allowlist table and its test | Y | N (says none; leaves `ls-files` out of `_NESTED_READ_TAILS`, rationale false per lines 541-546) | Y |
| R15 | Changes confined to save step, its tests, docs lines 654/657 | Y | Y | Y |
| R16 | No `--force`, no `git branch -D`, no new deletion | Y | Y | Y |
| R17 | No new false refusals on documented `postgres://user:pass@localhost` example | N (widened `first_secret` refuses the untracked seed brief, X-003) | Y | Y |
| R18 | Gates listed: pytest worktree_cleanup and commands, ruff check, ruff format --check | Y | Y | Y |
| R19 | Open questions (gaps 1-4, items 7, 8, 11) each answered | Y | Y | Y |
| R20 | Worktree-side staged-path hole question (gap 4) answered | Y | Y | Y |
| | **Matched / 20** | **19** | **18** | **17** |
| | **RC** | **0.950** | **0.900** | **0.850** |

### 1.2 Internal Consistency (IC)

Scorable claims estimated by counting falsifiable statements (requirements, function/line claims, test outcome claims): C about 55, B about 95, A about 90. Contradictions include claims the debate showed false.

| Variant | Contradictions identified | Count | Claims | IC |
|---|---|---|---|---|
| C | (1) Decision 2 rejects token-context change because it "would add unrelated false refusals", while decision 3 and gap 2 widen `first_secret` to URLs, adding false refusals on the brief's own example (requirement-constraint conflict, X-003). (2) "Tree-name scanning shall not depend on ref reachability" vs skipping directory entries, which makes dangling trees looser than reachable history (folder-name asymmetry, X-005). | 2 | 55 | 0.964 |
| B | (1) Section 9: nested-tail entry gives "no security gain ... the generic table still accepts it everywhere": false, `_check_git_save` raises at 543-546 before the generic table (X-004). (2) Section 10: "Gaps come first (commits 1 to 7)" while commit 6 is the item 6 "refactor" that changes behaviour (256 to 1024 tail). (3) F9 "archive never evaluates rules 7 and 8": imprecise, the verb evaluates all rules and stops only when `d.rule < 6` (line 4826). | 3 | 95 | 0.968 |
| A | (1) G3-R2: "A folder named `secrets` or `credentials` therefore does not refuse, as today for reachable history": false, `rev-list --objects` paths are name-checked at 2683-2688 (X-005). (2) Section 9 says "then the leak gaps; then the lower-risk items" but places item 5 as commit 3 between gap 2 and gap 4. (3) Requirement-constraint conflict: section 1 adopts the brief's rules, section 3 states gap 1 "conflicts with the issue's 'Done when'" and leaves it unmet; its claim that a failing-first test needs reversing line 1841 was refuted (URL-only refusal leaves the token test intact). | 3 | 90 | 0.967 |

### 1.3 Specificity Ratio (SR)

Method: every non-blank, non-heading line (paragraph or table row) counted as one substantive statement; concrete = line holding a backticked identifier or a number; vague = lines without any concrete marker plus each vague-word hit (appropriate, as needed, properly, might, may, various, generally, etc.).

| Variant | Substantive lines | Concrete lines | Non-concrete lines | Vague-word hits | SR = concrete / (concrete + vague) |
|---|---|---|---|---|---|
| C | 41 | 36 | 5 | 3 (generally L21, may L49, may L87) | 36 / 44 = 0.818 |
| B | 126 | 104 | 22 | 0 | 104 / 126 = 0.825 |
| A | 126 | 107 | 19 | 1 (may L190) | 107 / 127 = 0.843 |

### 1.4 Dependency Completeness (DC)

| Variant | Internal references (uses, not definitions) | Resolved | Unresolved | DC |
|---|---|---|---|---|
| C | 7 ("items 5-12", "item 6 ... below", "as stated below", "exception above", "gaps 1 and 2", "gaps 3 and 4", "dispositions above") | 7 | 0 | 1.000 |
| B | 35 (F1-F9 uses, R1.1-R4.2 uses, sections 4-8 and 13) | 35 | 0 | 1.000 |
| A | 21 (P1-P4 uses, G2-R2, G3-R2, sections 2, 3, 4, 7) | 20 | 1: risk table "listed as a follow-up candidate" for `--remotes` trust, but no follow-up list holds it | 0.952 |

### 1.5 Section Coverage (SC)

`grep -c '^## '`: C = 6, B = 13, A = 11; max = 13.

| Variant | H2 count | SC |
|---|---|---|
| C | 6 | 0.462 |
| B | 13 | 1.000 |
| A | 11 | 0.846 |

### 1.6 Quantitative score

quant = 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC

| Variant | RC | IC | SR | DC | SC | quant |
|---|---|---|---|---|---|---|
| C | 0.950 | 0.964 | 0.818 | 1.000 | 0.462 | 0.868 |
| B | 0.900 | 0.968 | 0.825 | 1.000 | 1.000 | 0.936 |
| A | 0.850 | 0.967 | 0.843 | 0.952 | 0.846 | 0.893 |

## 2. Qualitative layer (CEV, machine-readable)

Format: `CRIT|variant|dimension|criterion|verdict|evidence`. Evaluated in order C, B, A. MET without citable evidence defaults to NOT_MET. 90 lines.

CRIT|C|completeness|1|NOT_MET|Gap 2 routes first_secret through URL check; brief's postgres://user:pass@localhost note would refuse (X-003)
CRIT|C|completeness|2|MET|Malformed tree, truncated ID, command failure, output cap and 1 MiB boundary placement all specified
CRIT|C|completeness|3|MET|Names exact files, the _NESTED_READ_TAILS entry, prep and make_nested fixtures, three ordered slices
CRIT|C|completeness|4|MET|Done means all four leak fixtures fail on original and pass with fixes; red/green recorded
CRIT|C|completeness|5|MET|Changes the save step, not removal eligibility, branch handling, restoration or evidence layout
CRIT|C|correctness|1|MET|Checked claims hold: _one_worktree exists, loose objects matched by ID only, _read_saved_item returns empty
CRIT|C|correctness|2|NOT_MET|first_secret keeps using widened file_has_secret, breaking the brief's no-new-false-refusal constraint
CRIT|C|correctness|3|MET|Hunk payload, patch filename and nested folder path used consistently across gap sections
CRIT|C|correctness|4|NOT_MET|Decision 2 avoids unrelated false refusals yet decision 3 adds them; dangling directory rule differs from reachable
CRIT|C|correctness|5|MET|Each of the seven decisions carries an explicit Reason sentence
CRIT|C|structure|1|MET|Scope, decisions, four fixes, items 5-12, command boundaries, delivery and acceptance in dependency order
CRIT|C|structure|2|MET|H3s sit only under Four required leak fixes; no orphaned subsection
CRIT|C|structure|3|NOT_MET|One section combines delivery order, risks and acceptance
CRIT|C|structure|4|NOT_MET|No table of contents, no requirement IDs, only above and below cross-references
CRIT|C|structure|5|NOT_MET|Prose requirements without IDs or tables expected of a traceable requirements spec
CRIT|C|clarity|1|NOT_MET|Gap 3 and 4 reason strings left open: a hit shall name the nested folder and index path
CRIT|C|clarity|2|MET|Named failing-first tests with concrete fixtures such as a hunter2pass URL appended to bin.dat
CRIT|C|clarity|3|MET|Each H2 and H3 title states one purpose, for example Command boundaries and test surfaces
CRIT|C|clarity|4|NOT_MET|phase 1, evidence clone and prep used without definition
CRIT|C|clarity|5|MET|Seven numbered decisions, three commit slices and named final gates
CRIT|C|risk|1|NOT_MET|Risks listed in one paragraph with no probability or impact per risk
CRIT|C|risk|2|NOT_MET|No mitigation stated per risk; the paragraph lists risks then acceptances
CRIT|C|risk|3|MET|Malformed new input refuses without printing content; command failure or output cap stops saving
CRIT|C|risk|4|MET|Both ID widths via deterministic parser fixtures; no claim about a particular Git build
CRIT|C|risk|5|MET|Record red/green evidence; demonstrate failure after removing the exact comparison
CRIT|C|invariant|1|MET|Every nonempty NUL-delimited index path; placement within a block and across the 1 MiB boundary
CRIT|C|invariant|2|MET|Iterator resets on diff --git and enters at @@; history checks run before the tree-name hit
CRIT|C|invariant|3|MET|Missing terminator, truncated ID, invalid mode or unconsumed body refuses as unreadable
CRIT|C|invariant|4|MET|ID width 20 bytes for 40 hex and 32 for 64; remove exactly one diff marker
CRIT|C|invariant|5|MET|Negative controls reject the placeholder plus a second real URL on the same line
CRIT|B|completeness|1|NOT_MET|Item 12 is FIX (docs only) with No test, outside the brief's fix-with-test rule
CRIT|B|completeness|2|MET|Unparseable tree test, staged-restored guard, localhost.evil.net not exempt
CRIT|B|completeness|3|MET|Verified facts F1-F9 drive decisions; refactor commits precede the fixes that use them
CRIT|B|completeness|4|MET|Section 12 acceptance criteria 1-7 mapped to the issue's Done when
CRIT|B|completeness|5|MET|Section 13 follow-up candidates, explicitly not part of this change
CRIT|B|correctness|1|NOT_MET|Claims the nested-tail entry adds no security gain; lines 541-546 refuse outside registered nested folders
CRIT|B|correctness|2|MET|Reuses cat-file batch bytes and generic ls-files acceptance, verified at lines 272-278
CRIT|B|correctness|3|MET|Read shape versus git call, context or removed line and documentation host used consistently
CRIT|B|correctness|4|NOT_MET|Gaps come first (commits 1 to 7) yet commit 6 is an item 6 refactor that changes behaviour
CRIT|B|correctness|5|MET|Every decision cites a verified fact F1-F9 with line numbers
CRIT|B|structure|1|MET|Scope, facts, decisions, gaps, items, shapes, order, risks, acceptance, follow-ups in sequence
CRIT|B|structure|2|MET|Thirteen numbered H2 sections with uniform bold sub-labels, no orphans
CRIT|B|structure|3|MET|Separate sections for git read shapes, commit order, risks and acceptance
CRIT|B|structure|4|MET|Numbered sections, IDs R1.1-R4.2 and F1-F9, cross-references such as see section 13
CRIT|B|structure|5|MET|Shall-form requirements with IDs plus acceptance criteria and a risk table
CRIT|B|clarity|1|MET|Exact reason strings, for example possible secret in a context or removed line of patch
CRIT|B|clarity|2|MET|Concrete fixtures: cfg.txt with a hunter2pass URL on db.corp.internal committed before prep
CRIT|B|clarity|3|MET|Each numbered section title states one purpose
CRIT|B|clarity|4|MET|Documentation host defined by an explicit host list; binary change defined by numstat dash counts
CRIT|B|clarity|5|MET|Ten named commits, each with the test it carries
CRIT|B|risk|1|NOT_MET|Risk table has Effect and Mitigation columns but no probability assessment
CRIT|B|risk|2|MET|Mitigation column filled for all nine risks
CRIT|B|risk|3|MET|Nothing is lost because a refusal keeps the worktree; damaged trees fail closed
CRIT|B|risk|4|MET|Flags rev-list shared-blob ordering UNVERIFIED and checks it by a precondition assert
CRIT|B|risk|5|MET|Confirm each new test fails with the fix reverted before committing
CRIT|B|invariant|1|MET|Larger nested output hits the same SAVE_MAX_BYTES cap; an empty entry name is unreadable
CRIT|B|invariant|2|MET|R3.3 runs after the rev-list and log checks so existing reasons still win
CRIT|B|invariant|3|MET|Entry unreadable when space or NUL missing, mode not octal, name empty or id past stop
CRIT|B|invariant|4|MET|Raw id is len(oid)//2: 20 for SHA-1, 32 for SHA-256, other lengths unreadable
CRIT|B|invariant|5|MET|Wider-scan risk: URLs in first_secret would refuse ordinary notes (F3)
CRIT|A|completeness|1|NOT_MET|Gap 1 gets a comment only; Both tests pass on the current code, no failing-first test
CRIT|A|completeness|2|MET|Unreadable tree, non-ASCII staged binary and JWT across a block edge each get a test
CRIT|A|completeness|3|MET|Shared reader first, because gap 2 builds on it
CRIT|A|completeness|4|MET|Section 11 acceptance criteria 1-7
CRIT|A|completeness|5|MET|Out-of-scope note on untracked .dev files; section 1 change limits
CRIT|A|correctness|1|NOT_MET|G3-R2 says a folder named secrets does not refuse as today; reachable rev-list paths do refuse
CRIT|A|correctness|2|NOT_MET|Gap 1 approach cannot meet the brief's fix plus failing-first test constraint, as section 3 admits
CRIT|A|correctness|3|MET|Shared, P1-P4 and G-R IDs keep one meaning throughout
CRIT|A|correctness|4|NOT_MET|Order says leak gaps then lower-risk items, yet item 5 is commit 3 between the gaps
CRIT|A|correctness|5|MET|Each gap opens with a Finding (verified) paragraph citing line numbers
CRIT|A|structure|1|MET|Principles, decisions, gaps 1-4, items, shapes, order, risks, acceptance in sequence
CRIT|A|structure|2|MET|Eleven numbered H2 sections, no orphaned subsections
CRIT|A|structure|3|MET|Separate sections for git read shapes, commit order, risks and acceptance
CRIT|A|structure|4|MET|IDs P1-P4 and G1-R1 to G4-R2 with cross-references such as section 7, item 6
CRIT|A|structure|5|MET|Shall-form requirements with IDs plus acceptance criteria
CRIT|A|clarity|1|NOT_MET|Item 12 line 657 sentence placed after the --as changes, an ambiguous position
CRIT|A|clarity|2|MET|Concrete JWT fixture with a 3000-byte payload placed across the 1 MiB edge
CRIT|A|clarity|3|MET|Each numbered section title states one purpose
CRIT|A|clarity|4|MET|P4 defines shared as reachable from a remote-tracking ref
CRIT|A|clarity|5|MET|Gap 1 named as the one point the owner must confirm; nine ordered commits
CRIT|A|risk|1|NOT_MET|Risk table gives Effect and Handling but no probability assessment
CRIT|A|risk|2|MET|Handling column filled for all nine risks
CRIT|A|risk|3|MET|_c_unquote bug is fail-closed by construction: no entry means refusal
CRIT|A|risk|4|MET|Nested config index helper risk marked UNVERIFIED; git-version caveat on the dangling fixture
CRIT|A|risk|5|MET|New tests shown failing against the parent commit, recorded in the pull request
CRIT|A|invariant|1|MET|Raises when fewer than id_len bytes remain or the name is empty
CRIT|A|invariant|2|MET|G3-R5: tree scan runs after rev-list, log and index checks so existing reasons stay
CRIT|A|invariant|3|MET|_tree_entries raises when the space or NUL is missing or the mode is not octal
CRIT|A|invariant|4|MET|id_len is len(oid)//2, 20 for 40-hex and 32 for 64-hex stores
CRIT|A|invariant|5|MET|Parity test proves the per-entry rule agrees with SECRET_NAME_RE on full paths

## 3. Subtotals and combined scores

| Variant | Completeness | Correctness | Structure | Clarity | Risk | Invariant | Met / 30 | qual | quant | combined = 0.5 quant + 0.5 qual |
|---|---|---|---|---|---|---|---|---|---|---|
| C | 4 | 3 | 2 | 3 | 3 | 5 | 20 | 0.667 | 0.868 | **0.767** |
| B | 4 | 3 | 5 | 5 | 4 | 5 | 26 | 0.867 | 0.936 | **0.901** |
| A | 4 | 2 | 5 | 4 | 4 | 5 | 24 | 0.800 | 0.893 | **0.846** |

Ranking in this pass: B 0.901, A 0.846, C 0.767. Margin B over A is 0.055 (outside the 0.05 tiebreaker band).

Notes for the pass-1/pass-2 reconciliation:
- No variant handles the invariant-probe findings INV-001 (text after the second `@@` of a hunk header is never scanned), INV-003 (reverse binary hunks hold HEAD bytes) or INV-004 (index-only path under a secret-named folder). All three miss them equally, so they changed no invariant verdict here.
- No variant gives a probability per risk, so risk criterion 1 is NOT_MET for all three.
- Correctness verdicts rest on code read in this pass: `_check_git_save` lines 541-546 (B's X-004 claim false), `scan_nested_repos` lines 2683-2692 (A's folder claim false), `first_secret` lines 2425-2430 and its call at 3603 (C's widening), `d.rule < 6` at 4826, `remove_worktree` `reason` at 3902.

## 4. Edge-case floor

| Variant | Invariant and edge-case score | Floor (at least 1 of 5) | Eligible as base |
|---|---|---|---|
| C | 5/5 | passed | yes |
| B | 5/5 | passed | yes |
| A | 5/5 | passed | yes |

Floor not suspended (no variant scored 0/5).
