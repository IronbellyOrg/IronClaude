# Independent check of the merged requirements

## In plain words

Background: This independently checks the merged requirements for adding reuse discovery and verification to `/sc:brainstorm` (the command that turns a topic into requirements through competing designs and a debate). The merge carries all 24 planned changes and the structure is sound, but two statements in it are wrong in a way that changes a safety claim and an eval result, so it is not yet a safe requirements baseline.
What each answer does: No answer needed.
Risks: The installed issue merger still passes existing-issue quotations to shell-capable readers, contrary to the document's claimed boundary. The extension scorer is also defined so that the old arm can score zero because of format alone. Both need a one-line correction before anyone builds from the document. No evaluation or model experiment was run for this check.

## Post-Merge Validation

### Structural Integrity

- Heading hierarchy: one title, 13 second-level headings and 26 third-level headings, with no skipped level. The opening plain-language section and label legend precede numbered sections 1 to 11.
- Section order: all eleven required parts, (a) to (k), match the layout table in `refactor-plan.md`. The additional label legend is expressly retained by Change 1.
- Front matter: the five required fields are present. They follow the provenance comments rather than starting at byte zero. This is a formatting note, not a missing field or a proven broken consumer.
- Provenance: the three header comments and 35 source comments are present. Six subsections have no local source comment: 5.1, 8.3 and 10.1 to 10.4. Their parent sections identify the broad sources, but the literal rule that every section receives a source tag is not fully met. See Note 1.
- No unfinished placeholder was found in the merged requirements. The document ends by stating that it is a draft, needs owner acceptance and is not approval to build.

### Internal References

Count method: count each printed section number separately, omit source-comment section references and the three external section references to a variant or the specification. For other identifier classes, count printed occurrences, including identifier definitions, so the totals are reproducible rather than implied to be distinct targets.

| Reference class | Total occurrences | Resolved | Broken |
|---|---:|---:|---:|
| Internal numerical section references | 87 | 87 | 0 |
| Planned change numbers in source comments | 53 | 53 | 0 |
| Fault-check and weakness identifiers | 49 | 49 | 0 |
| Ballot identifiers | 10 | 10 | 0 |
| Other difference-ledger identifiers | 3 | 3 | 0 |
| Part letters | 3 | 3 | 0 |
| **Requested reference classes, subtotal** | **205** | **205** | **0** |
| Additional behavioural reference: `Arm C1` | 1 | 0 | 1 |
| **Including the extra broken reference** | **206** | **205** | **1** |

The 24 distinct change numbers all have entries in `refactor-plan.md`. All ten weakness numbers have definitions in section 10.4. All cited fault-check identifiers exist in `invariant-recheck.md`; the six open ones have rows in section 10.2. The eleven priority identifiers and nine scorer identifiers also have local definitions. Part (j) resolves to section 10 and part (k) to section 11.

The single unresolved behavioural reference is the instruction `Arm C1` in section 8.3. The document defines arms A, B and the forced-light arm, not an arm C1. The source calls C1 a case, and the merged case 1 runs five times rather than the three runs in that instruction. See Medium 1. The merge log's narrower count of 85 section references is not the count from this independent scan; no numerical section link was broken.

### Contradiction Re-Scan

Two new decision-changing conflicts and two smaller ones were found. The first is against the installed implementation; the rest are inside the merged requirements.

1. The unchanged installed issue route preserves both quotations, although the requirements claim that only the new description's quotation survives and that existing issue text never reaches shell-capable readers. The repository implementation has the safer behaviour, but the installed implementation does not. See Blocking 1.
2. Section 4.4 says that scorers read the whole document, then restricts the extension scorer (S1) to disposition rows. Arm A's outputs contain no reuse-decision table, so its S1 input is empty by construction. The format converter changes tables to lines but does not create such rows. This can measure the new format rather than better reuse reasoning. See Blocking 2.
3. Sections 4.3 and 4.8 say one word-sequence audit hit voids the whole study; the section 8.1 risk row groups audit and canary hits and reports only the case as not testable. See Medium 2.
4. Section 8.3 names an "Arm C1" that no section defines (the source variant's C1 was a case, run 3 times; merged case 1 runs 5 times). See Medium 1.

Other checked relationships:

- Production inventory agrees across the opening, section 2, the seven-answer table and the closing status: four brainstorm production files, about 250 lines at the top of the ranges, with a fifth issue-fetcher path at the next priority.
- The issue scorer is report-only in the scorer table and the replay rules. The document preserves the separate dissent about whether other historical replays gate at all.
- The topic, not the repeat, is the stated statistics unit. Topic means feed resampling, and topic majority outcomes feed the sign test. The three adoption rules remain expressly unresolved.
- Quick depth is stated as an exception to the earlier full-route list. The trivial-topic and process-topic tests are present. The light path omits issue screening and the post-merge check and honestly reports degraded coverage.
- The 100-line and 150-line size bounds, the uncertain auditor role, the contradictory deep-budget fixtures and the known light-path omissions are explicitly carried as inherited open items. They were not silently repaired. Their presence does not establish that the product requirements are executable or complete.
- The old-arm result of 2 of 5 and the result of 3 of 5 drive different actions: the first prevents an improvement claim, and the second shrinks the proposed change list. That difference alone is not a contradiction.

### Fidelity

The merged text was compared directly with each change's integration text, rather than accepting the merge log as proof. All 24 changes have substantive counterparts. This is fidelity to the plan, not a claim that their requirements are mutually workable.

| Change | Direct evidence in the merged requirements | Result |
|---:|---|---|
| 1 | Opening, label legend and sections 1 to 11 in the required order | Applied |
| 2 | Section 2 inventory, substantial label, owner acceptance and inventory test | Applied |
| 3 | Sections 1, 2 and 3.7 replace topic queries, retain the codebase trigger and limit code suppression to code reads | Applied |
| 4 | Section 3.1 gives the 2-of-4 candidate rule, evidence, ranking, held-out tuning and 1-of-12/10-of-12 tests | Applied |
| 5 | Section 3.3 gives number-only slots, the two-proposal exception, downgrade/retry order, extra passes and tests | Applied |
| 6 | Section 3.4 gives a success criterion per required design, substantive dispositions, dropped-design fields and the planted-drop test | Applied |
| 7 | Section 3.5 moves inherited rejections, retains both disputed definitions, uses the safe default and gives the paired test | Applied |
| 8 | Section 3.7 gives code-only dry run, early budget arithmetic, direct screens, standard/three-proposal replays and exact-zero tests | Applied |
| 9 | Section 4.1 gives the four-part trace, two retrieval tiers, three pilots, attribution chain and broken-chain test | Applied |
| 10 | Section 4.3 gives per-case archives, restrictions, exclusions, canary, provenance, published drops and the unchanged-registration test | Applied |
| 11 | Sections 4.3 and 4.4 make issue scorers report-only, retain the date-list requirement and live-issue dissent | Applied |
| 12 | Section 4.2 gives 12 positive plus 12 negative topics, six calibration cases, independent raters, exclusions and the first three cases | Applied |
| 13 | Sections 4.4 and 4.5 retain heading stripping, conversion, format twins, calibration and arm-guessing checks | Applied, but combined with Change 6 it creates Blocking 2 |
| 14 | Section 4.6 gives topic-level analysis, the tightened replay gate, exact sign-test examples and three disputed adoption lines | Applied |
| 15 | Section 4.4 lists seven new grader types, failing fixtures and the existing 13-assertion regression gate | Applied |
| 16 | Sections 2 and 3.6 give four auditor fixtures, unchanged auditor, deferred use and citation checking | Applied; the already recorded uncertainty about its first-version role remains |
| 17 | Sections 4.9 and 5 give observed usage, pilot margin, cost trigger and separate kinds of return | Applied |
| 18 | Section 5.3 gives protected steps, capped variants, the stricter acceptance line and fresh confirmation | Applied; the plan's incomplete competing bound remains openly recorded |
| 19 | Section 6 gives full/light routing, degraded light coverage and artifact-based routing tests | Applied |
| 20 | Section 3.2 gives the short anchor, pull-request switch, broad failure handling, paging and quotation checks | Applied to the repository version; not true of the named installed route, Blocking 1 |
| 21 | Section 7 gives size, dependents, ownership, compatibility, forbidden boundaries and tests | Applied; the 100/150-line disagreement remains recorded |
| 22 | Section 8 gives baseline restoration, inventory, later revert conditions and the eight evidence/action rows | Applied; the leak row differs from Change 10 on the scope of a hit, Medium 2 |
| 23 | Section 4.7 gives three build-new controls, forced-light arm and citation-based anti-gaming rule | Applied |
| 24 | Sections 9, 10 and 11 give seven answers, five disagreements, six open findings, ten weaknesses and separate protocol defects | Applied |

**Ballots.** All 28 destinations were compared with the three final-round ballots, `convergence-round3.json` and `matrix.md`. The winners are 14 for Variant 2, 11 for Variant 3 and 3 for Variant 1; 25 points are unanimous and 3 are two-to-one. The merged document states those totals accurately. It does not reproduce a 28-row ballot table, and neither the plan nor the required layout asks for one. The percentages are confidence entries in the matrix, not vote shares.

| Ballot group | Winners and matrix confidence, checked |
|---|---|
| Structure | S-001: V3 94%; S-002: V3 95%; S-003: V2 72%; S-004: V1 93% |
| Content | C-001: V3 92%; C-002: V1 91%; C-003: V3 96%; C-004: V3 90%; C-005: V2 92%; C-006: V2 93%; C-007: V3 91%; C-008: V2 63%; C-009: V2 92%; C-010: V2 94% |
| Conflicts | X-001: V2 70%; X-002: V1 95%; X-003: V2 91%; X-004: V3 97%; X-005: V2 94%; X-006: V2 93% |
| Assumptions | A-001: V2 92%; A-002: V3 91%; A-003: V2 95%; A-004: V3 93%; A-005: V3 90%; A-006: V2 94%; A-007: V2 92%; A-008: V3 96% |

The six winner/confidence pairs explicitly printed in the merged body or source comments match the matrix: code suppression, observed benefit, quick routing, unscreened light coverage, boundary-sensitive size, and reversal. No invented ballot result was found. The 150-line bound retained from the base does not match the winning variant's 100-line bound, but this is explicitly disclosed as weakness 2, not misrepresented as a settled ballot result.

**Fault checks and review weaknesses.** The stated 17 addressed and 6 open findings match the recheck. The six open identifiers, their medium severity and the downgraded leakage finding are accurately carried. All five residual disagreements are retained. All ten plan-review weaknesses, findings 2 to 11, are present. Two parts of the earlier review were partly improved, and the text says so: the safe inherited-rejection default is stated, and the first variant's resampling condition and the second variant's historical-replay dissent are restored. The remaining weaknesses are not silently declared resolved.

**Rules, homes and tests.** The main adopted final-round rules retain their homes and failure checks. The stricter candidate form, light-path checks, precise competing statistical bounds and incomplete independent audit remain disclosed weaknesses, as the task required. No new production rule lacking a source in a base variant, later round or the approved plan was found. Naming the undefined `Arm C1` is an erroneous transfer of a case label, not a new supported arm. The three blocking findings arise from combining requirements or using the wrong installed version, even though their component sentences can be traced to the plan.

### Requirements

| Required output | Coverage and limit |
|---|---|
| Prioritised changes, touched files/steps and reused parts | Section 2 supplies all three priorities, concrete edit homes and reused parts. Evaluation sources and tests are separately counted. |
| Placement decision and alternatives | Section 1 chooses two existing checkpoints and rejects a standalone skill, a new wave and immediate sharing. |
| Corpus, arms, scorers, replay and positive return | Sections 4.1 to 4.9 supply them. The known historical-data and adoption-rule disagreements remain open; Blocking 2 additionally prevents a trustworthy format-neutral comparison as written. |
| Cost and simplification | Section 5 gives usage sources, pilot margin, trigger, protected steps and acceptance. Competing acceptance bounds remain explicitly unresolved. |
| Light/full routing | Section 6 supplies the rule, work and tests. Partial light coverage is disclosed, not called complete compliance. |
| Risks and evidence changing the recommendation | Section 8 supplies both. The leak response differs in scope between sections (Medium 2), and the evidence table names an undefined arm (Medium 1). |
| Seven questions | All seven have entries in section 9 and substantive supporting sections. The question about bounds is answered with expressly disputed numbers, not a settled single limit. |

| Requirement | Assessment |
|---|---|
| R1, find siblings by behaviour | Covered by sections 3.1 and 6, including evidence and query logs. |
| R2, issues and previous work | Covered on the full path; deliberately incomplete on the light path. The installed boundary and acceptance claim are wrong, Blocking 1. |
| R3, reuse/extend/build comparison | Covered by candidate, required-design, disposition and bounded-extension rules. |
| R4, re-check rejections | Covered on the full path, with actual prohibitions protected. The light-path omission is explicitly recorded in weakness 6. |
| R5, named alternatives | Covered, including advocacy after downgrade/retry and overflow passes. The withdrawn no-advocate rule has not returned. |
| R6, independent verification and nothing ignored | Specified, but only partly met until the auditor fixtures pass; citation checking alone cannot establish that no neighbour was ignored. This is expressly disclosed in weakness 9. |
| R7, proof through frozen evaluation | The requested design is present, but no proof exists and the design is not executable as one settled adoption rule. Blocking 2 concerns a separate format bias not repaired by listing the known open items. |
| R8, cost, time and simplification | The requested measures and loop are present, with the unresolved competing acceptance bound disclosed. |
| R9, reuse existing parts and spare small topics | Inventory, reuse choices and a light path are present. The change is honestly called substantial rather than slight. |
| R10, compatibility | Additive contract and flag preservation, explicit dry-run behaviour and unattended degradation are present. Deep-depth certification remains explicitly blocked by the current budget contradiction. |

The exact quoted R7 text is a 415-character full-string match to `inputs/topic.md`. The exact quoted R8 text is a 220-character full-string match. Both match, including spelling and punctuation inside the quotation. The added surrounding quotation marks do not alter the text.

The opening, scope legend and closing status plainly say that no pilot, replay, gate trace, evaluation or simplification trial was run. They call the change substantial, require acceptance by the relevant owners and say that this is not approval to build. Those statements meet the honesty requirement. The wider wording "no model was called" is inaccurate if read as referring to the whole debate (the debate itself was run by model agents), rather than to the evaluation; see Note 3.

### Facts

The following are fresh local checks of source text, implementation and counts. They do not rely on the merge log's verification claim. Installed paths use `~/`; repository paths are relative. No network lookup was made.

| Claim checked | Result | Live evidence and true value |
|---|---|---|
| The codebase row is domain-gated, while forced codebase discovery bypasses the domain | VERIFIED | `~/.claude/skills/sc-brainstorm-protocol/SKILL.md:184-185` has exactly those two rows. |
| Enrichment can proceed when all sources fail | VERIFIED | The same installed skill, lines 195-205, records quality tiers and expressly proceeds in degraded mode. |
| Instructions may not contain the raw topic | VERIFIED | The same installed skill, line 229, prohibits it. |
| Two proposals lose custom instructions | VERIFIED | `~/.claude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md:101` expressly omits all custom instructions. |
| The dry-run gate comes after enrichment and agent composition | VERIFIED | Installed brainstorm skill lines 252-257 skip only later waves and print the composed agent specification. |
| The two budget tables disagree by ten times | VERIFIED | Installed brainstorm skill lines 240-243 use 350K/500K/650K; installed builder lines 146 and 152-153 use 35K/250K/350K. Three deep proposals are at least 1,050,000 by the first table. This checks the text and arithmetic, not observed run behaviour. |
| The current discovery queries use topic names, and the remote tier reads the default branch | VERIFIED | `~/.claude/skills/sc-brainstorm-protocol/refs/handoff-routing.md:18-21`. The fallback at lines 28-30 uses entity names and topic keywords. |
| The auditor already accepts proposed components, caps candidates at 12 and needs real source | VERIFIED | `src/superclaude/agents/reuse-auditor.md:39-40,47`; its duplicate threshold requires shape similarity of at least 0.70 at line 78. |
| The auditor's only actual skill invocation is post-stage, despite the table saying both | VERIFIED | `~/.claude/skills/sc-reflect-protocol/SKILL.md:525,645`, plus a search of production skills and commands for actual invocations. Other hits are catalogue/policy mentions, not another call. |
| Statistics names and semantics | VERIFIED | `src/superclaude/cli/review/decide/eval/stats.py:24,40-41,119`: Wilson interval, exact two-sided sign test and seeded resampling. Lines 1-13 show standard-library imports and deterministic intent. The four printed sign-test numbers also follow directly from the integer formula at lines 43-50. |
| Direct freeze reuse is not generic | VERIFIED | `src/superclaude/cli/review/decide/eval/freeze.py:59,63-65,340` fixes arm kinds and scorer modules. Mirroring the shape instead of claiming a direct unchanged import is supported. |
| The issue fetcher skips pull requests and cannot recreate historical issue bodies | VERIFIED | `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py:108,115-124` skips pull requests and stores current title/body/state/labels without creation time. Its installed copy is byte-identical. |
| Fetch failure can still leave output files | VERIFIED | The same fetcher, lines 180-192, writes candidate/index files before returning 1 for a failed read. File existence is not success. A genuine successful zero-issue read is a separate case. |
| Reused issue steps have the named six STOP codes | VERIFIED | `~/.claude/skills/sc-issue-protocol/refs/create.md:13-14,22,24,30,34,45` names all six distinct codes. The broad catch rule is justified. |
| The installed joined issue file retains only the new description's quotation | REFUTED | The named installed route does not. `~/.claude/skills/sc-issue-protocol/refs/create.md:34` says it keeps two quotes; `~/.claude/skills/sc-issue-protocol/scripts/merge_related_issues.py:97-105` actually keeps both cells. The repository version at `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py:19-24` has the safer one-quote contract. This is a real version difference, not an unresolved choice about which source is correct. Blocking 1. |
| The current directory counter cannot prove an exact-zero condition | VERIFIED | `.dev/eval-workspaces/sc-brainstorm/grader.py:215-223` checks only `count >= min_files`. A minimum of zero passes nonempty folders too. |
| Existing specification and case counts | VERIFIED | Brainstorm installed skill has 440 lines; `.dev/eval-workspaces/sc-brainstorm/SPEC.md` has 722 lines and section 17 starts at line 703. Its assertion list at lines 583-595 has 13 entries. `evals/evals.json` has 12 cases; the extra cases appear at specification lines 504-506. |
| The specification mandates kappa of at least 0.6 per label | REFUTED as attribution | `.dev/eval-workspaces/sc-brainstorm/SPEC.md:577` allows either Cohen's kappa or simple agreement and says to recalibrate below 0.6. It does not impose per-label kappa. The merged document is allowed to propose the stricter requirement, but should not call that exact rule an existing fact. Note 2. |
| Corpus and telemetry counts | VERIFIED | Local top-level count: 106 folders, 81 with merged requirements, 77 with a seed brief, 1 with top-level merged output, 71 with a return contract and 26 contracts containing the token-usage key. These support correcting the older evidence counts. |
| Exactly 52 names match the prescribed full timestamp pattern, and all other folders are date-only | REFUTED in part | 52 match the literal eight-digit-date, hyphen, six-digit-time pattern. The remaining 54 are not all date-only: 40 have the date-only hyphen form, 5 have a `T`-separated timestamp, 2 have a compact fourteen-digit timestamp and 7 start with something other than a date. The merged document overstates why the rest do not match. Note 2. |
| The named snapshot predates the session and contains the earlier harness | VERIFIED | Local Git objects exist for `891f61d77` and `10195211f`; ancestry succeeds. The snapshot commit time is 2026-12-22T02:58:41Z, before the recorded first message at 03:09:57Z. Listing its archive shows 20 evaluation Python files. This does not prove it was the last qualifying integration commit. |
| Archive route requires a worktree | REFUTED as a premise, consistently rejected by the merged document | `CLAUDE.md:149,152` restricts project worktrees and names four internal exceptions. A Git archive is an export, not a registered worktree. This check inspected the archive listing only; it did not repeat the earlier extraction or make an owner ruling. |
| Single-quoted versus double-quoted agent instructions | VERIFIED as a textual contradiction | Installed brainstorm skill lines 231-236 and installed builder lines 110-131 use single quotes. `~/.claude/skills/sc-adversarial-protocol/SKILL.md:581-592` requires double quotes. The actual run effect remains unverified, as the merged document says. |
| Past large-token and unenforced-kill examples | VERIFIED as recorded telemetry, not a new measurement | `.dev/brainstorms/20261204-issue-757-sweep-outside-session/return-contract.yaml:32,34` records 3,217,000 and roughly 126K estimated. `.dev/brainstorms/20261126-115614-git-pm-workflows-skills/return-contract.yaml:18,35` says tokens were not measured and the kill rule was not enforced because the orchestrator could not see them. |
| Last qualifying snapshot, rater availability, session-usage availability and historical issue dates | UNVERIFIED | No study run or network check was permitted. The checked sources do not establish these inputs. The merged document correctly leaves them open. |

More than ten load-bearing citations or counts were independently verified. The strongest false fact is the installed quotation boundary, not a line-number drift. The remaining attribution/count issues do not change a currently stated acceptance number and are recorded as notes.

### Public-safety

PASS for the merged document's publication content: no person's name, private repository name, credential, secret or absolute machine path was found. Paths are repository-relative or start with `~/`. Package-directory names in source paths are not private repository names. The quoted requirements contain no identifying detail. Model/persona labels are not people's names.

This content check does not excuse the installed issue-text boundary defect. Blocking 1 is about what following the proposed procedure would expose to a shell-capable agent, not about a secret already printed in the merged document.

## Findings

### Blocking

**Blocking 1. Section 3.2 states a false fact about the installed issue route, and a safety claim and an acceptance check rest on it.**
- Category: Decision (false stated reason, wrong acceptance check) and Safety (text from other people's issues reaching agents that hold a shell).
- Text: section 3.2 says `/sc:issue --create` Waves 1 to 1b "run unchanged" through `~/.claude/skills/sc-issue-protocol/refs/create.md`, that "the merged file ... keeps only the new description's quote" (FACT, `create.md:34`), and that untrusted issue text stays away from shell-capable agents. The repaired acceptance check ("the merged file is checked for the ruling and one quote") rests on it.
- Evidence: the installed skill, which is what a brainstorm run would load, says the opposite. `~/.claude/skills/sc-issue-protocol/refs/create.md:34`: a Duplicate, Overlap, Blocked by or Blocks ruling "keeps its two quotes". `~/.claude/skills/sc-issue-protocol/scripts/merge_related_issues.py:97-105` returns both quote cells for those four kinds, and its module note (lines 29-33) admits a kept existing-issue quote can carry an instruction. Only the repository version (`src/superclaude/skills/sc-issue-protocol/refs/create.md:34` and `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py:19-24`) drops the existing issue's quote. M cites both paths as if they agreed.
- Consequence: against the installed route, the one-quote check fails, and the seed brief index and the Required Design rows that M tells brainstorm agents to read can carry up to 200 characters of other people's issue text per ruling into agents that may hold Bash (the debaters are general agents with the full tool set). M's isolation sentence is therefore not true for the installed route.
- Correction that follows: state that the one-quote behaviour exists only from the repository version (issue 1080 is named in its comment), make the installed version of the issue skill a precondition of the neighbourhood step (or have the adapter read only the issue number and kind), and make the acceptance check version-aware.

**Blocking 2. Section 4.4 makes the key scorer unable to score the old arm, so the case-1 gate and the "A passes at most 1 of 5" line can be met by format alone.**
- Category: Decision (acceptance number rests on it; a named required behaviour changes).
- Text: the section 4.4 opening says scorers "read the whole document" and headings are stripped "because old-arm outputs cannot contain them". The S1 row then says "Reads only disposition rows", and S1 gates every replay through `chain_traced` and the case-1 gate of section 4.6.
- Evidence: the disposition rows are the new `## Reuse decisions` table (sections 1 and 3.4). Arm A is the current protocol and produces no such table. The only source of the "only disposition rows" phrase is the final-round rule for the `required_design_traced` assertion on arm B (`round3-V1.md:31`: "S1 reads only the disposition rows, so a pointer section fails S1"). The merge moved it into the general S1 definition. The converter in section 4.5 changes table syntax to lines; it does not make prose comparisons into rows.
- Consequence: if S1 reads only those rows, arm A's S1 input is empty and fails by construction. The section 4.6 requirement that A passes at most 1 of 5, and the section 8.3 trigger that A passes 3 or more of 5, would then say nothing about reuse reasoning. This also contradicts the document's own format-neutral aim (C-006) and gaming guard. A pointer that fails S1 is wanted only for arm B's attribution, which `chain_traced` and `required_design_traced` already cover.
- Correction that follows: S1 reads the whole converted document for both arms; the "disposition rows only" rule moves to `required_design_traced` and `chain_traced`, which apply to arm B.

### Medium

**Medium 1. Section 8.3 names an undefined arm.** Row 3 reads "Arm C1 drops the required design in 2 or more of 3 runs". No arm C1 exists in M (arms are A, B and the forced-light arm A1L). In the source variant C1 was a case (`variant-1-opus-architect.md:90`, `round3-V1.md:32`), run three times, while merged case 1 runs five times (section 4.3). The trigger, which says a change to the adversarial merge rules is out of scope, cannot be evaluated as worded. No decision rests on it now, because that trigger needs an eval that has not been run.

**Medium 2. The size of a leak hit differs between sections.** Sections 4.3 and 4.8 say one hit of the 6-word audit "voids the study". Section 8.1 groups "audit or canary hits" as "the case is reported not testable", and the canary row in 4.3 voids only that case's runs. An implementer cannot tell whether a single hit on one case stops the whole study. This was in the plan (Change 10 versus Change 22) and the merge did not harmonise it.

The merge's own ten weaknesses (W2 to W11) and six open findings stay open as the document says; this check did not re-grade them and they are not counted here.

### Notes

**Note 1.** Six subsections have no `<!-- Source: -->` comment of their own: 5.1, 8.3, 10.1, 10.2, 10.3 and 10.4. Their parent section carries the tag. The template rule ("every section or significant block") is met at section level only.

**Note 2.** Two attributions are wider than the sources. (a) Section 4.2 and several rules call "kappa 0.6 per label" the specification's own line; `.dev/eval-workspaces/sc-brainstorm/SPEC.md:577` says "Cohen's kappa or simple agreement rate", below 0.6 means recalibrate, and imposes no per-label rule. (b) Section 4.3 and the INV-023 row say folders other than the 52 full-timestamp names "have date-only names"; today 40 do, 5 use a `T` timestamp, 2 use a fourteen-digit compact timestamp and 7 start with a word. The conclusion that the rule is not runnable as written still holds.

**Note 3.** The opening says "no model was called". The debate and merge were run by model agents; the intended meaning is that no evaluation or pilot call was made. Reword to "no evaluation or pilot call was made".

**Note 4.** Light path versus the status field: section 6 says the light path runs "no post-merge check", yet section 3.6 and the routing test require `reuse_check_status` to be `degraded` with a reason on every light run. Which step writes that field on the light path is not named.

### Checked and found clean

No finding was raised on: the order and presence of parts (a) to (k); the 24 planned changes; all 28 ballot winners and the vote counts (14, 11, 3; 25 unanimous, 3 two-to-one); the 17 addressed and 6 open findings; the 5 residual disagreements; the 10 plan-review weaknesses (all stated, none silently resolved); verbatim quotation of the person's requirements 7 and 8 (full-string matches of 415 and 220 characters); the honest "substantial" statement, owner acceptance and not-approval statements; internal numerical references (87 of 87); the production-size figures (4 files, about 250 lines); or public safety. The merged text does not add a rule, scorer, threshold or test that no round or plan change adopted, apart from the mis-transferred label in Medium 1 and the transferred phrase in Blocking 2.

## Summary

- Total changes planned: 24
- Successfully applied: 24 (each located in the merged text). Two blocking findings come from how applied changes combine (the S1 definition, from changes 6 and 13) or from the installed version of the reused route (change 20), not from a missing change.
- Failed: 0
- Skipped: 0
- Findings: 2 blocking, 2 medium, 4 notes
- Facts table: 25 rows. 20 verified, 3 refuted or partly refuted (installed quote rule, per-label kappa, folder-name description), 1 premise (worktree needed for a replay) refuted in agreement with the document, 1 row of inputs left unverified as the document itself says.
- Post-merge validation of the merged text: FAIL (two blocking findings above)

Verdict: FAIL
