# Base Selection

## Quantitative Scoring (50% weight)

Inputs: the three blind variants (`blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`), the 12 source requirements (the six REQ-1041001..006 acceptance criteria of `.dev/issues/1041/issue-summary.md` plus the six Success Criteria bullets of `seed-brief.md`), and the contradiction rows X-001..X-010 of `diff-analysis.md`. Text was normalised (backticks and asterisks stripped, whitespace collapsed, lower-cased) before matching. The counting script is `/tmp/adv1041-score/quant.py`; it reads only the three variant files.

| Metric | Weight | Variant A | Variant B | Variant C |
|--------|--------|-----------|-----------|-----------|
| RC Requirement Coverage | 0.30 | 0.916667 (11/12) | 1.000000 (12/12) | 1.000000 (12/12) |
| IC Internal Consistency | 0.25 | 1.000000 (0 contradictions) | 1.000000 (0 contradictions) | 1.000000 (0 contradictions) |
| SR Specificity Ratio | 0.15 | 1.000000 (96 concrete, 0 vague) | 1.000000 (52 concrete, 0 vague) | 1.000000 (63 concrete, 0 vague) |
| DC Dependency Completeness | 0.15 | 1.000000 (17/17) | 1.000000 (12/12) | 1.000000 (5/5) |
| SC Section Coverage | 0.15 | 1.000000 (9/9) | 1.000000 (9/9) | 1.000000 (9/9) |
| quant_score | 1.00 | 0.975000 | 1.000000 | 1.000000 |

Weighted sum for A: 0.30 x 0.916667 + 0.25 + 0.15 + 0.15 + 0.15 = 0.275 + 0.700 = 0.975. B and C: 0.30 + 0.25 + 0.15 + 0.15 + 0.15 = 1.000.

### Computation details

**RC (12 requirements).** A requirement counts as matched when its ID (`REQ-1041nnn`) is found, or when a fixed keyword phrase of 3 or more consecutive words from the requirement text is found (case-insensitive, after normalisation). Phrases per requirement are listed in `quant.py`. Compound success criteria (SC-5 manifest guard: stage tuple plus the 13 manifests; SC-6 the four make/pytest commands) need every part to match.
- Variant A matches 11 of 12. It misses SC-6: the file has 0 hits for `make verify-sync`, 0 for `make lint` and 0 for `tests/cli/reflect`. It matches REQ-1041005 only by ID (section 4: "The REQ-1041005 scope check covers `src/` and `tests/`"), which is the protocol's mechanical rule; the substantive gap is the reason COMP-1 is NOT MET for A.
- Variant B matches all 12 (REQ-1041006 and the four commands in section 7; the 13 manifests in section 6).
- Variant C matches all 12 (REQ-1041001..006 are mapped by ID in section 7; the four commands in section 7).

**IC.** IC = 1 - contradictions / scorable claims. Scorable claims are the substantive non-heading lines (bullets, table rows): A 108, B 55, C 81. The X-001..X-010 rows of `diff-analysis.md` are cross-variant disagreements (for example X-001 first or all failures, X-003 whether the 13 manifests can be identified), not contradictions inside one variant. The two rows that look intra-variant were checked and rejected: X-008 (C says to freeze output "before either production edit" while commit 1 also carries the decide edit) is an order-of-work step plus a slicing choice, not two opposing claims; X-002 (C extends `check_citation_file` whose docstring says "Advisory, never raises") is a code fact C does not contradict in its own text. Real intra-variant contradictions: 0 for A, B and C, so IC = 1 for all.

**SR.** Per `scoring-protocol.md` A.1 detail formula SR = concrete / (concrete + vague). A substantive line is concrete when it carries a number, a backticked identifier or path, a file name or `file:line` anchor, a hash or "exactly"; it is vague when it contains one of the protocol's markers (appropriate, as needed, properly, adequate, should consider, might, various, etc., best practices, industry standard). Vague lines found: 0 in each variant, so SR = 1 for all three. For information only, the table-form ratio concrete / all substantive lines is A 0.8889 (96/108), B 0.9455 (52/55), C 0.7778 (63/81); it is not used in the score.

**DC.** References counted: `section N` cross-references (resolved when a `## N.` heading exists) and test or label IDs referenced outside their defining cell or bullet (A: 5.1a to 5.3e and 6a to 6c; B: T1 to T9, G1 to G3, 1a). External references (issue body "G2" in A, REQ ids, story line numbers, URLs) are excluded. A 17 of 17 resolve, B 12 of 12, C 5 of 5; no dangling reference.

**SC.** H2 headings per variant: A 9 (sections 1 to 8 plus "Out of scope"), B 9, C 9. Max is 9, so each variant scores 9/9 = 1.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-A verdict | variant-A claim | variant-A evidence | variant-B verdict | variant-B claim | variant-B evidence | variant-C verdict | variant-C claim | variant-C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | COMP-1 is not met in Variant A: the REQ-1041005 verification commands are missing | Searched variant-A.md: 0 hits for 'make verify-sync', 0 for 'make lint', 0 for 'tests/cli/reflect'; section 4 names only the REQ-1041005 scope check and section 7 runs 'uv run pytest tests/review -q' per commit, so the seed brief's last success criterion (sync-dev, verify-sync, lint, tests/review plus tests/cli/reflect) is not covered. Section 6 marking the 13-manifest comparison UNVERIFIED is allowed by the seed brief and is not what decides this verdict. Pass 2 is right; pass 1's evidence cites sections 1-7 but none of them lists these checks. | MET | COMP-1 is met in Variant B: covers REQ-1041001..006 and seed requirements | Sections 1-3 lens/hard_fail/no CLI option, 4 allowed files, 5 tests T1-T9, 6 manifest guard with 13 found by exit-script rule, 7 `/sc:pr-submit --monitor 3` and `Refs #1041` | MET | COMP-1 is met in Variant C: covers REQ-1041001..006 | Section 7 maps each REQ: validation tests (001), before/after failures (002), strict/default/report (003), Section 6 manifest compatibility (004), make checks (005), pr-submit URL check (006) |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in Variant A: edge cases and failure scenarios addressed | Section 8: strict quote-not-found on quoting quirk, cache state after strict failure, decide line with deviation_class; Section 2 malformed-citation, no citations returns [] | MET | COMP-2 is met in Variant B: edge cases and failures covered | Section 8: anchor-only finding returns [], symlink outside root, quote whitespace mismatch, non-dict malformed citation, cache filled before raise; G3 skip vs fail rules | MET | COMP-2 is met in Variant C: edge cases and failures covered | Section 8: symlink outside root, controlled read failure for unreadable, empty-file, last-line-exact, last-line-plus-one, cache before strict failure; Section 6 blocked-verification path |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in Variant A: dependencies and prerequisites stated | Section 4: PR 1068 already moved the check to findings.py; Section 7: pins captured on base first; Section 8: parallel Decide work (issue 917) may conflict on findings_v2.py:39 | MET | COMP-3 is met in Variant B: dependencies and prerequisites stated | Section 4: list stale since PR 1068 lifted the check; Section 8: issue 1043 may turn LENSES into a registry; Section 7: order of checks make sync-dev, verify-sync, lint, full run | MET | COMP-3 is met in Variant C: dependencies and prerequisites stated | Section 4: checker already moved so extracting again would duplicate; Section 6: freeze pre-change output before either production edit; Section 7: submission authorization first |
| COMP-4 | Defines success/completion criteria | MET | COMP-4 is met in Variant A: success and completion criteria defined | Section 5 table with Asserts and Before-the-change columns; Section 7: each commit passes `uv run pytest tests/review -q` by itself; REQ-1041005 scope check named in Section 4 | MET | COMP-4 is met in Variant B: success criteria defined | Section 5 table with Asserts and 'Fails before because' columns; Section 7 each commit 'green on the full guard'; section 4 check: git diff --cached --name-only shows exactly those 6 paths | MET | COMP-4 is met in Variant C: success criteria defined | Section 5 Acceptance: new tests must fail on pre-change revision then pass; run four test files, review and reflect tests, lint and both sync checks; preserve observed results |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 is met in Variant A: out of scope is explicit | Out of scope section: no --strict option or verify_cmd.py edit, no PRIMARY_ROLES decide entry, no new checker module, no reflect contract change, no tests reading .dev/reflect | MET | COMP-5 is met in Variant B: out of scope is explicit | Out of scope: --strict option, new shared module, check_citation_file edits, PRIMARY_ROLES entry, manifest.py edits, 1043 registry, issue 1040 lens, reflect contract | MET | COMP-5 is met in Variant C: out of scope is explicit | Out of scope: new Decide features, new citation modules, command options, grouping fingerprints, reflect contract, historical-record repair, invented evidence |
| Subtotal |  | 4/5 |  |  | 5/5 |  |  | 5/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-A verdict | variant-A claim | variant-A evidence | variant-B verdict | variant-B claim | variant-B evidence | variant-C verdict | variant-C claim | variant-C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | CORR-1 is met in Variant A: no factual errors found | Spot-checked findings.py:164-214, findings_v2.py:39/109, cluster.py:67-71/134, verify_cmd.py:115, manifest.py:39-49 and the 31 manifests (14 shadow-named, shadow01 none): all match | MET | CORR-1 is met in Variant B: no factual errors found | Verified findings.py:173/188/190 reasons, verify_cmd.py:94 ValueError only around coverage_context, story lines 23/27, 31 manifests = 13+1+17 with 14 shadow files | MET | CORR-1 is met in Variant C: no factual errors found | Checked findings.py:123-214 (shape rules, 1-8 citation list, flags), verify_cmd.py:96-116, reflect_shadow_exit.py:203-232 selection rule; 13 published shadow manifests shadow03-15 match |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | CORR-2 is met in Variant A: approach feasible within constraints | Section 2: keyword-only hard_fail on check_finding_citations, verify_cmd.py untouched; Section 6 chooses no test reading .dev/reflect, sha256 pins captured on base | MET | CORR-2 is met in Variant B: approach feasible | Section 2 keyword-only hard_fail keeps verify_cmd.py:103 positional call; error text built from tuple gives 'spec, reflect-pre, reflect-post or decide'; G3 guarded by skip when .dev/reflect absent | MET | CORR-2 is met in Variant C: approach feasible | Section 2 keyword-only hard_fail on both helpers, first-failure raise; Section 6 pins 13 exact paths with raw-byte digests; Section 5 notes parsed decide blocks fail before at parsing |
| CORR-3 | Terminology used consistently and accurately throughout | MET | CORR-3 is met in Variant A: terminology consistent | Uses lens/LENSES, flag, row, hard_fail, CitationCheckError, pin consistently across Sections 1-8 and the test table | MET | CORR-3 is met in Variant B: terminology consistent | Uses lens/LENSES, flag, row, hard_fail, CitationCheckError, CHAR consistently; defines CHAR as characterization tests | MET | CORR-3 is met in Variant C: terminology is used consistently | Prose uses 'kind' on every line that names the concept (10 lines in variant-C.md) and 'lens' appears only inside verbatim code text (the refusal message 'lens must be spec, ...' and the test name test_unknown_lens_lists_four_values); section 1 ties them with 'LENSES, the accepted-kind constant'. That is one convention, kept throughout. Variants A and B mix 'lens' and 'kind' in prose and both passes scored A MET, so the same standard gives C MET. Pass 2 is right. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | CORR-4 is met in Variant A: no internal contradictions | Section 4 final diff list matches Section 5/6 test files and Section 3 (verify_cmd.py not edited); Section 7 commit contents match test IDs in Section 5 | MET | CORR-4 is met in Variant B: no internal contradictions | Section 4 six paths match Section 1 'Change set: 2 source files, 4 test files'; Section 3 no CLI change matches Section 4 dropping verify_cmd.py; Section 6 G3 rules match Section 8 | MET | CORR-4 is met in Variant C: no internal contradictions | Section 4 four test paths match Section 5 files; Section 6 'No passing skips' matches Section 5 'never skip missing records'; Section 3 no command option matches Out of scope |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in Variant A: claims backed by rationale | Every choice carries a Reason line, e.g. Section 2 All failures: one pass shows every problem, cache ends in same state; Section 8 cites findings.py:182 errors=replace | MET | CORR-5 is met in Variant B: claims supported by evidence | Each choice has Reason; Section 6 derives 13 from scripts/reflect_shadow_exit.py:209-222 rule and cross-checks '13 of 20 runs' note; INFERRED flagged where unproven | MET | CORR-5 is met in Variant C: claims supported by evidence | Every section has Choice plus Reason and Evidence bullets with full paths and line ranges, e.g. shadow02 manifest.py:125-127 records clustered not published |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  | 5/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-A verdict | variant-A claim | variant-A evidence | variant-B verdict | variant-B claim | variant-B evidence | variant-C verdict | variant-C claim | variant-C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in Variant A: logical section ordering | Order 1 decide lens, 2 strict check, 3 command option, 4 allowed files, 5 tests, 6 manifest guard, 7 slicing/PR, 8 risks, then Out of scope | MET | STR-1 is met in Variant B: logical ordering | Sections 1 lens, 2 checker, 3 option, 4 file list, 5 tests, 6 manifest guard, 7 slicing/PR, 8 risks, Out of scope | MET | STR-1 is met in Variant C: logical ordering | Sections 1 kinds, 2 strict check, 3 command, 4 allowed files, 5 tests, 6 manifest guard, 7 commits and PR, 8 risks, Out of scope |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in Variant A: consistent hierarchy | Numbered ## sections 1-8, each with bullet items bold-labelled Choice/Reason; no orphan subsections | NOT MET | STR-2 is not met in Variant B: hierarchy depth is not consistent | Section 1 has a lone '1a. Unchanged rules' sub-label with no 1b (no other section uses lettered sub-items), and a stray 'T4 label note' line sits under the section 5 table outside it. A single sub-item label is an orphaned subsection, which this criterion names. Pass 2 is right; pass 1 treated the cross-reference 'see 1a' as enough. | MET | STR-2 is met in Variant C: consistent hierarchy | Each numbered section opens with Choice/Reason line then bullets; Section 5 groups tests under per-file lead-in lines; no orphan subsections |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in Variant A: concerns separated | Separate sections for lens (1), strict mode (2), command (3), file scope (4), tests (5), manifest guard (6), slicing (7), risks (8) | MET | STR-3 is met in Variant B: concerns separated | Distinct sections for lens, strict checker, CLI option, allowed files, test plan, manifest guard, PR slicing and risks | MET | STR-3 is met in Variant C: concerns separated | Separate sections for kinds, strict check, command, allowed files, tests, manifest guard, PR slicing, risks |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 is met in Variant A: navigation aids present | Test IDs 5.1a-5.3e cross-referenced in Section 7 (tests 6a to 6c and 5.3e), 'see section 3' references, file:line anchors throughout | MET | STR-4 is met in Variant B: navigation aids present | Test IDs T1-T9 and G1-G3 cross-referenced in Section 7; 'see 1a', 'section 4' cross-references; file:line anchors | MET | STR-4 is met in Variant C: navigation aids present | Section 7 cross-references 'section 6 governs manifest compatibility (REQ-1041004)', Section 4 references 'section 5', Section 5 points to 'section 6'; full-path evidence lines |
| STR-5 | Follows conventions of the artifact type | MET | STR-5 is met in Variant A: follows requirements spec conventions | Header with lens, numbered requirement choices with reasons, test plan table, risks, explicit Out of scope section | MET | STR-5 is met in Variant B: follows spec conventions | Stance header, per-requirement Choice/Reason, test table with asserts and fail-before column, risks section, Out of scope section | MET | STR-5 is met in Variant C: follows spec conventions | Titled 'Requirements specification', uses 'shall' wording, Acceptance paragraph, REQ traceability in Section 7, Out of scope section |
| Subtotal |  | 5/5 |  |  | 4/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-A verdict | variant-A claim | variant-A evidence | variant-B verdict | variant-B claim | variant-B evidence | variant-C verdict | variant-C claim | variant-C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | CLR-1 is met in Variant A: language is unambiguous | The only soft wording is section 7 'aims for under 150 changed lines', a numeric target and not one of the ambiguity words the criterion names; the file has no 'should consider', 'might', 'as appropriate' or 'as needed' (one 'may conflict on findings_v2.py:39' states a labelled risk). Decisions are firm: section 3 'no --strict option; verify_cmd.py is not edited', section 1 exact refusal text, section 2 'All failures, not the first'. Pass 1 is right; pass 2 over-reads one target as an ambiguity. | MET | CLR-1 is met in Variant B: unambiguous language | Firm statements: 'No --strict option in this issue', 'ADD findings.py ... DROP verify_cmd.py', 'FAILS' if fewer than 13; uncertainty is labelled INFERRED rather than hedged | MET | CLR-1 is met in Variant C: unambiguous language | Normative 'shall' statements: 'unknown-kind text shall be exactly ...', 'Strict mode raises on the first failing citation', 'Do not accumulate all failures or add a wrapper module' |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in Variant A: concrete actions | Exact tuple `LENSES = (spec, reflect-pre, reflect-post, decide)`, exact refusal text, named tests with asserts, commit titles in Section 7 | MET | CLR-2 is met in Variant B: concrete actions | Exact signature `check_finding_citations(finding, snapshot, root, cache, *, hard_fail: bool = False)`, exact message format, nine named tests, three commit titles | MET | CLR-2 is met in Variant C: concrete actions | Exact tuple, exact error text '{flag}: {reason}', named tests with parameter lists, 13 exact manifest paths with line ranges |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in Variant A: each section has clear purpose | Section headings state purpose: 'Accepting the decide finding kind', 'Strict (hard-fail) mode...', 'Manifest guard', 'Commit and pull request slicing' | MET | CLR-3 is met in Variant B: sections have clear purpose | Headings: 'Accept decide in findings_v2', 'Strict mode of the shared checker', 'Allowed-file list reconciliation', 'Slicing and pull request' | MET | CLR-3 is met in Variant C: sections have clear purpose | Each section opens with a Background or Choice sentence, e.g. Section 1 Background: 'admits Decide findings and adds caller-selected citation failure' |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | CLR-4 is not met in Variant A: terms used without definition | Section 2 cites 'issue body, G2' and Section 5 uses 'pin'/'advisory' with no definition of G2 or advisory; searched header and Sections 2, 5, 8 | NOT MET | CLR-4 is not met in Variant B: domain terms are used before they are defined | T4 uses 'primary index 0', 'a non-empty `fp`' and '`fp is None`' with no gloss (one line each; 'Decide' is also never described). B defines &lt;pkg&gt; and CHAR, which does not cover these. Variant A's identical 'fp' use and undefined 'G2' were scored NOT MET by both passes, so the same standard gives B NOT MET. Pass 2 is right. | MET | CLR-4 is met in Variant C: terms defined on first use | Section 1 defines 'deviation_class, the change-category field'; Section 2 'check_citation_shape, the format validator'; Section 3 'advisory: true, the marker for a report-only warning' |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | CLR-5 is met in Variant A: next steps and decisions identified | Section 7: four commits and PR via `/sc:pr-submit --monitor 3` after owner go, body says Refs #1041 with owner deciding closure; Section 3 states later --strict contract | MET | CLR-5 is met in Variant B: next steps identified | Section 7: three commits, `/sc:pr-submit --monitor 3 --head &lt;branch&gt; --base integration`, never merge, owner's call on single PR and inferred 13; order of checks before pushing | MET | CLR-5 is met in Variant C: next steps identified | Section 7: one PR with two commits, body `Refs #1041`, run make checks, then `/sc:pr-submit --monitor 3` after authorization and verify URL targets the fork |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  | 5/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-A verdict | variant-A claim | variant-A evidence | variant-B verdict | variant-B claim | variant-B evidence | variant-C verdict | variant-C claim | variant-C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | RISK-1 is not met in Variant A: risks lack probability and impact assessment | No evidence found - searched Section 8 and Sections 2, 6; risks are listed without probability or impact ratings | NOT MET | RISK-1 is not met in Variant B: no probability and impact assessment | No evidence found - searched Section 8 and Section 6; risks are listed without probability or impact ratings | NOT MET | RISK-1 is not met in Variant C: no probability and impact assessment | No evidence found - searched Section 8 and Background in Section 1; risks are stated without probability or impact ratings |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | RISK-2 is met in Variant A: each risk has a mitigation | Section 8: capture pins on base and name commit; quote quirk accepted because default mode stays; cache filled before raise; 917 conflict resolved by keeping both values | MET | RISK-2 is met in Variant B: each risk has mitigation | Section 8: append-only edit plus message from tuple keeps 1043 rebase to one hunk; G3 loud skip/fail; strict quote refusal accepted since strict is opt-in | MET | RISK-2 is met in Variant C: each risk has mitigation | Section 8: controlled read failure for unreadable test, cache reuse only for same root and snapshot, provenance gaps recorded as blockers; Section 1 Background names default-failure risk |
| RISK-3 | Addresses failure modes and recovery procedures | MET | RISK-3 is met in Variant A: failure modes and recovery covered | Section 7: commits 2 and 3 share no file, 'reviewed and reverted alone'; Section 8: reusing the cache after a strict failure gives the same answers | MET | RISK-3 is met in Variant B: failure modes and recovery covered | Section 7: each commit 'revertable alone'; Section 8: archive cleanup turns G3 into loud skip or failure 'and say why'; cache state after failure same as default call | MET | RISK-3 is met in Variant C: failure modes and recovery covered | Section 6: if a record or provenance cannot be recovered, complete only stage/default-output checks and mark historical verification blocked; Section 8: no rollback promised, cache caveat |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 is met in Variant A: external dependencies considered | Section 8: parallel Decide work (issue 917) may conflict on findings_v2.py:39; Section 6: .dev/reflect records are trimmed by commits like 9c9f8ebc6 so no test reads them | MET | RISK-4 is met in Variant B: external dependencies considered | Section 8: issue 1043 registry rewrite of findings_v2.py import block; G3 depends on tracked .dev/reflect content that archive cleanup may move | MET | RISK-4 is met in Variant C: external dependencies considered | Section 6: missing historical fixtures, provenance of the 13 records in .dev; Section 8: privileged users make permission bits unreliable; snapshot and file view must be unchanged |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in Variant A: validation mechanism for risks | Tests 5.3e and 6b sha256 pins, 6a pinned stage tuple, 6c import check; Section 6 records mf.validate pass count over 31 manifests on base and branch tip | MET | RISK-5 is met in Variant B: validation mechanisms present | Section 5: CHAR tests T4, T9, G1-G3 characterization pins; test pins exact error text T2; Section 7 full run `uv run pytest tests/review tests/cli/reflect -q` | MET | RISK-5 is met in Variant C: validation mechanisms present | Section 5: frozen bytes for default command and manifests, pinned digests of 13 manifests, Acceptance requires before/after failure demonstration; Section 7 guards run after each commit |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  | 4/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-A verdict | variant-A claim | variant-A evidence | variant-B verdict | variant-B claim | variant-B evidence | variant-C verdict | variant-C claim | variant-C evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | INV-1 is met in Variant A: collection boundaries addressed | Section 2: 'No citations returns [] in both modes'; Table 5.2: no citations gives primary None and a cluster alone; 5.3b three bad plus one good | MET | INV-1 is met in Variant B: collection boundaries addressed | Section 8: 'Strict on an anchor-only finding (no citations) returns []'; T6 three bad plus one good; T4 two decide findings sharing 1 cluster, anchor-only stay in 2 | MET | INV-1 is met in Variant C: collection boundaries addressed | Section 2: absent/null citations return [], list outside 1-8 raises malformed-citation; Section 8: empty-file, last-line-exact, last-line-plus-one cases; short/long quotes |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 is met in Variant A: state interactions across components | Section 2 and 8: shared cache filled before the raise so reuse gives same answers; line lens vs block lens check at findings_v2.py:104-106 runs first (test 5.1d) | MET | INV-2 is met in Variant B: state interactions across components | Section 2 Order of work and Section 8: shared cache reused across findings, failure cached before the raise, next call sees same state; T6 asserts cache equality | MET | INV-2 is met in Variant C: state interactions across components | Section 5 test_strict_success_and_cached_failures: strict still raises on a cached problem; Section 8: cache contents may change before a strict failure, reuse only for same root |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in Variant A: guard gaps identified | Section 2: malformed citation skipped by default but hard mode must not pass it unchecked, reported as malformed-citation; Section 1: exact match through _one_of so 'Decide' is refused | MET | INV-3 is met in Variant B: guard gaps identified | Section 2: malformed citation skipped by default would let a strict pass hide an unchecked citation; Section 8: malformed rows may carry a non-dict citation, exception must not index into it | MET | INV-3 is met in Variant C: guard gaps identified | Section 2: strict mode reuses check_citation_shape so malformed entries raise instead of being skipped; Section 5 malformed cases: non-objects, wrong-type quotes, boolean/reversed/zero lines |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 is met in Variant A: count divergence covered | Test 5.3c: default call returns rows numbered [2] when citation 1 is malformed; Section 6: 13 recorded vs 31 tracked, 14 shadow-named count reconciled | MET | INV-4 is met in Variant B: count divergence covered | Section 6: 13 shadow-published of 31 manifests, G3 requires len &gt;= 13 so later shadow runs do not break the pin; rows numbered from 1 | MET | INV-4 is met in Variant C: count divergence covered | Section 8 last-line-exact vs last-line-plus-one; Section 2 one-based numbering; Section 5 'malformed-entry skipping with later index 2'; Section 6 13 published vs shadow02 clustered |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in Variant A: feature interactions considered | Section 8: decide line with reflect_category/deviation_class still checked; later PRIMARY_ROLES decide would change stored fingerprints; findings-v1 callers take default path | MET | INV-5 is met in Variant B: feature interactions considered | Section 1a: decide groups via PRIMARY_ROLES.get fallback with no cluster.py edit; Section 8: issue 1043 registry plus decide; ValueError subclass does not collide with verify_cmd.py:94 handler | MET | INV-5 is met in Variant C: feature interactions considered | Section 5: decide plus post-review category rules and mismatch rules retained; parsed decide cluster test; strict plus cached failure; Section 6 manifest bytes after each commit |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  | 5/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-A | 27 | 30 | 0.90000000000000002 | 0.97499999999999998 | 0.9375 |
| variant-B | 27 | 30 | 0.90000000000000002 | 1 | 0.94999999999999996 |
| variant-C | 29 | 30 | 0.96666666666666667 | 1 | 0.98333333333333339 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-A | 5/5 | true |
| variant-B | 5/5 | true |
| variant-C | 5/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-B
<!-- END VALIDATED SCORING -->

## Position-Bias Mitigation

Two independent qualitative passes were run over the same 30 criteria for each variant: pass 1 in input order (A, B, C) and pass 2 in reverse order (C, B, A). Both passes cover all 30 IDs for every variant, including INV-1 to INV-5.

| Variant | Pass 1 MET | Pass 2 MET | Disagreeing IDs | Final MET |
|---------|-----------|-----------|-----------------|-----------|
| variant-A | 28 | 26 | 2 | 27 |
| variant-B | 29 | 27 | 2 | 27 |
| variant-C | 28 | 29 | 1 | 29 |

Disagreements found: 5 (of 90 criterion verdicts). Final verdicts that differ from pass 1: 4 (A COMP-1, B STR-2, B CLR-4, C CORR-3). Final verdicts that differ from pass 2: 1 (A CLR-1). No disagreement touched an invariant criterion, so the floor check is unchanged by reconciliation.

### Disagreement log

| Variant | Criterion | Pass 1 | Pass 2 | Final | Why |
|---------|-----------|--------|--------|-------|-----|
| variant-A | COMP-1 | MET | NOT MET | NOT MET | `variant-A.md` has 0 hits for `make verify-sync`, `make lint` and `tests/cli/reflect`; it never lists the REQ-1041005 checks that the seed brief's last success criterion requires. Pass 1 cited sections 1 to 7 but none contains them. The UNVERIFIED handling of the 13 manifests is allowed by the seed brief and did not decide this. |
| variant-A | CLR-1 | MET | NOT MET | MET | The one soft phrase is section 7 "aims for under 150 changed lines", a numeric target and not an ambiguity word. The file has no "should consider", "might", "as appropriate" or "as needed". Pass 2 over-read it. |
| variant-B | STR-2 | MET | NOT MET | NOT MET | Section 1 has a lone "1a" sub-label with no 1b (no other section uses lettered sub-items), and a stray "T4 label note" line sits under the section 5 table. A one-item sub-label is an orphaned subsection. |
| variant-B | CLR-4 | MET | NOT MET | NOT MET | T4 uses "primary index 0" and `fp` with no gloss. A's identical `fp` use and undefined "G2" were scored NOT MET by both passes, so the same standard applies. B's definitions of `<pkg>` and CHAR do not cover these. |
| variant-C | CORR-3 | NOT MET | MET | MET | C's prose says "kind" throughout (10 lines); "lens" appears only in verbatim code text (the refusal message and a test name), and section 1 ties them with "LENSES, the accepted-kind constant". A and B mix both words in prose and were scored MET, so C gets the same. |

Direction of the bias: pass 1 (A first) gave A and B four MET verdicts that pass 2 (C first) withdrew, and pass 2 gave C one MET that pass 1 withheld. Each pass was more generous to the variants it read earlier, which fits a primacy effect. This is a pattern in five rows, not proof. Reconciliation settled each row against the variant text, not by averaging.

## Combined Scoring

| Variant | quant_score | quant x 0.5 | qual (MET/30) | qual x 0.5 | Final score | Eligible |
|---------|-------------|-------------|---------------|------------|-------------|----------|
| variant-A | 0.975000 | 0.487500 | 27/30 = 0.900000 | 0.450000 | 0.937500 | yes (invariant 5/5) |
| variant-B | 1.000000 | 0.500000 | 27/30 = 0.900000 | 0.450000 | 0.950000 | yes (invariant 5/5) |
| variant-C | 1.000000 | 0.500000 | 29/30 = 0.966667 | 0.483333 | 0.983333 | yes (invariant 5/5) |

### Margin analysis

- Highest score: variant-C at 0.983333. Second: variant-B at 0.950000. Margin 0.033333, which is under 0.05, so the tiebreaker protocol (A.4) applies. Variant-A is third at 0.937500 (0.045833 behind C, 0.012500 behind B) and is not part of the top-two tiebreak.
- The gap between C and B comes entirely from qualitative points: C holds STR-2 and CLR-4, which B lost (2 of 30 = 0.0333 after halving). Quant is equal at 1.0.

### Tiebreaker applied

- Level 1, debate performance: diff points won in the Scoring Matrix of `debate-transcript.md` (40 rows). A variant gets credit for every row whose Winner cell names it, including combined and "A = B" winners; 6 rows (A-001, A-002, A-005, A-006, A-007, A-009) are ACCEPT or QUALIFY rows with no named winner and give no credit. Counts: variant-B 30, variant-A 19, variant-C 18. Between the top two, B leads C by 12 points (30 percent of the 40 points), so debate performance is not tied.
- B's points include the high-severity ones: X-001 (all failures, one raise), X-003 (13 manifests found by the exit-script rule), X-004 (fixed 13 paths plus B's validation, skip only if `.dev/reflect` is absent), C-013, C-007, C-014, X-009, A-003 and A-004.
- Level 2 (Correctness count) and level 3 (input order) were not needed. For the record, all three variants have 5/5 Correctness.
- Result: variant-B is selected over the higher-scoring variant-C. This is a tiebreak result, not a score win; C remains the strongest variant on the written criteria and is the main source for incorporation below.

## Selected Base: Variant B

### Selection rationale

Variant B scores 0.950000 against C's 0.983333, inside the 0.05 band, and wins the debate level of the tiebreak 30 points to 18. It also has the strongest code-verified content on the two disputes the diff analysis ranked highest: B located the 13 recorded manifests by the rule in `scripts/reflect_shadow_exit.py:209-222` (X-003, U-005; confirmed with `jq`: 31 manifests, 13 shadow-published, 1 shadow-clustered, 17 panel), and B's strict-mode design (all failures, one raise, cache filled before the raise; X-001, C-004, INV-001) was accepted by the other two advocates. Its lost criteria (STR-2, CLR-4, RISK-1) are cheap to repair in the merge. A loses COMP-1 and CLR-4 and never located the 13 manifests (X-003). C's strengths are mostly additions that fit on top of B.

### Strengths to preserve from B

1. Append-only `LENSES` and a refusal text built from the tuple, with an exact-text pin test (C-001, X-006; A and C accepted it).
2. `hard_fail` keyword-only on `check_finding_citations` only; `CitationCheckError(ValueError)` with `failures` rows `(n, citation, flag, reason)`; every row computed first, then one raise (C-003, C-004, X-001, X-002).
3. The 13 manifests derived from the exit-script rule, `>= 13` assertion, skip only when `.dev/reflect` is absent, never a silent pass on a partial folder (C-013, X-003, X-004).
4. Three commits with a guards-only first commit that is green on untouched code, no 150-line rule (C-014, X-008).
5. The allowed-file reconciliation: six paths plus `.dev/tasks/`, never `.dev/issues/` (C-007, X-009), recorded in the PR body together with the story's decided block (U-009, A-003).
6. The test table with a "Fails before because" column and CHAR labels (S-001), the six-bullet Out of scope list (S-005), the non-dict citation guard (U-006) and the literal 15-key manifest pin (U-007).

### Strengths to incorporate from the other variants (feeds the refactoring plan)

From variant-C:
1. Byte-level default-output pins for the report and console output of every existing `verify-citations` fixture, with the console path filled from the test's output folder (C-011, U-012, A-007); replaces B's key-set-only T9.
2. A requirement-to-section map for REQ-1041001..006 in section 7 (S-003, U-014); B maps only REQ-1041006.
3. The blocked path: if the provenance of the 13 records cannot be recovered, run only the stage and default-output checks, list searched locations, and never claim full acceptance (U-011); combine with B's rule per X-004 (fixed list of 13 paths, no digests).
4. A container-level strict rule: a present non-list or a list outside 1 to 8 entries fails with the parser's message, tested with `is None` and not truthiness (U-010, X-010; INV-005, INV-006, INV-011 name the open details and the row-0 sentinel).
5. A parsed-block cluster case: parse real decide blocks first, then cluster (C-009, X-005), kept next to B's direct pin T4.
6. Edge cases: empty file, last-line-exact, last-line-plus-one, multi-line whitespace quote (C-010), and the rule to record observed results only (C-015).
7. Owner authorization before edits for the allowed-file reconciliation (A-004; INV-024 is HIGH and still open).

From variant-A:
1. Repo-relative `src/superclaude/...` citations in place of the `<pkg>` placeholder (S-002).
2. Drift test that the refusal text names every `LENSES` member (U-001), written so it also covers the one-entry and registry cases of INV-017.
3. `sha256_json(fresh())` pin and sorted-key list beside B's literal 15 keys (C-012), and the `manifest.py` import-boundary test 6c (U-002).
4. PR body records the `mf.validate` pass count over the 31 tracked manifests on the base and on the branch tip (U-003).
5. Record the future `--strict` contract (write `precheck.json`, then exit 1 when flagged) as deferred, not built (C-006); note that the issue's "no primary citation" drawback is wrong (U-004).
6. A recorded base run of the full gate before constants are captured (A-008, raised by C).

Repairs to B itself:
1. Renumber or remove the lone "1a" label and move the "T4 label note" into the table (STR-2).
2. Define `fp`, "primary index" and Decide on first use (CLR-4).
3. Add probability and impact for each risk in section 8; all three variants fail RISK-1.
4. Add the unaddressed probe items that fit this scope: fresh cache per strict run (INV-002), re-run base pins after rebasing on `origin/integration` (INV-003), a resolved absolute root as a documented precondition (INV-004), and an `import` inside the test for `CitationCheckError` so a base run does not hit a collection error (INV-026).
