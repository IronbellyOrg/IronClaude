# Round 1 debate: Advocate C (haiku:backend)
## Advocate: Variant C
### Position Summary
Variant C supplies the strongest safe-write and crash-recovery contract: exact action approval, persisted intent, read-after-uncertainty and preservation of the last complete snapshot (C sections 7, 9, 10; diff C-054, C-063, C-069). It is not the strongest complete specification: the merge should take A's dependency-safe wave order and explicit capability fields, B's replay evidence, and C's mutation journal rather than select C wholesale (diff X-001, C-028, C-095).
### Steelman: Variant A
A treats repeated ad-lib work as a data-ownership problem, not merely a missing wrapper: one writer per derived file, a union-built dependency graph, a closed ruling vocabulary and wave-specific hash checks attack the observed reset/append failures directly (A sections 7, 9; diff C-050, C-057, X-018). It is the only variant that creates themes before whole-theme relationship slices, and its explicit card `needs` and `area` fields make capability matching inspectable rather than assumed (A sections 3 to 6; diff C-015, C-028). Its private run root and human-only publication boundary are strong privacy and authority defaults (A sections 1, 10; diff C-004, C-067).
### Steelman: Variant B
B turns historical defects into a concrete check-to-test matrix and an offline full-run replay, including restricted access, departures, carry-over and partial prerequisites (B section 12; diff C-095, U-009, U-010). Its exact approval line, per-write-class controls, table schemas and separation of authored records from prompts and generated handoffs reduce ambiguity at implementation boundaries (B sections 4, 8 to 10; diff C-059, C-062, C-063). B also states what scripts cannot prove, including consistent but wrong judgments and who actually typed an approval, instead of calling a hash an identity check (B section 9 closing paragraph; diff U-014, A-015).
### Key Strengths Claimed
1. Persisting `intent` before each mutation and re-reading uncertain outcomes makes interrupted apply recoverable without guessing whether a timed-out call succeeded (C section 10; diff C-069, U-016).
2. A third observed state is drift, not permission to overwrite someone else's change. Exact assignee removals preserve unrelated assignments (C sections 6, 10; diff X-009, C-069).
3. A failed pull does not replace the current complete snapshot. Atomic derived-file replacement and a live-writer lock protect local consistency (C section 7; diff C-053, C-054, U-019).
4. Canonical repository/issue identity and immutable node ids separate API targeting from display aliases, with bijection and mismatch checks (C sections 2, 4; diff C-012, U-017).
5. Review cap exhaustion cannot become board-write approval while blocking findings remain, and refresh cannot launder the same finding into a new cap (C section 9 gate 4; diff X-002, X-004).
6. Exact generation and action digests bind approval to the proposed writes and publication destination, not only a narrative plan (C section 9 gate 6; diff C-063).
7. Completion, partial-scope and whole-story prerequisites have distinct semantics. A generic relationship cannot unnecessarily serialize execution (C section 5; diff C-040).
8. Hash refusal preserves unexpected human changes until imported into authoritative amendments; regeneration cannot silently demote a changed gate into advisory notes (C section 10; diff C-073).
9. Offline failure-boundary tests explicitly cover timeout-after-success, third-state conflicts, interrupted journals and preservation of unrelated assignees (C section 12; diff C-095).
10. C names an authorized, opt-in live smoke test without allowing routine tests to contact a real team; this complements, but cannot substitute for, documented fixture provenance (C section 12; diff U-018, A-004).
### Weaknesses in Variant A
1. `apply` retries once but lacks persisted per-action intent and third-state conflict handling. Read/compare/write/read alone does not settle timeout-after-success or a crash between mutation and receipt (A section 7 apply; diff C-069).
2. The cap text offers approval naming open blocking findings, while `ruling approve` refuses unless review has ended. The allowed path from failed review to write eligibility is underspecified and risks treating owner acceptance as a passed safety check (A sections 7, 9; diff X-002).
3. Moving an unexpected hand edit into notes preserves bytes but can leave the old normative route or gate in force until a later ruling. Stop-and-import is safer for instruction-changing edits (A section 10 hand edits; diff C-073).
4. Automatic removal of every departing person's open assignment is wider than a selected-story transfer. Approval should name every removal and its authority, not infer that all departures mean the historical blanket instruction (A section 6; diff X-009; seed Constraints).
5. Prefix identity is safer than raw offsets, but A still makes display aliases the primary keys. C's canonical repository/number plus node id checks make a mistaken API target independently detectable (A sections 2, 4; diff C-012).
6. The fixed four-wait inventory names review cap only at wave 9, while link synthesis can hit it at wave 4. A test pinning the literal inventory can reject a necessary wait (A sections 1, 7, 9 G5; diff X-023).
7. The 90-second quiet rule has no stated permitted timing mechanism, even though A removed the timed ladder for lack of monitoring tools. Checker PASS alone is not the same acceptance condition (A sections 1, 7 Workers; diff A-005, X-015).
### Weaknesses in Variant B
1. Whole-bucket relation slices run before buckets exist. B's bucket dependencies are themselves derived from relations, so this is an actual input cycle, not a cosmetic wave-number difference (B sections 3, 7, 8; diff X-001).
2. Fixed offset spacing of at least 1000 does not prove noncollision when issue numbers grow beyond that spacing. C's checked alias map or A's prefixes avoid relying on this bound (B sections 2, 4; diff C-012).
3. Access, ownership and light-load exclusions do not express a normal member's missing host or organization-owner capability. Rejecting numeric scores does not justify omitting categorical requirements (B section 6 Capability; diff C-028).
4. `questions` has one writer yet relations-apply appends; overrides likewise has one writer yet ongoing writes status-note rows. Both contradict the claimed authority model and recreate source-order hazards (B sections 6 to 8; diff X-018, X-019).
5. Mechanical contradiction checks replace independent relationship synthesis even though the review records gate classification as judgment reviewers found. Later QA helps but does not make those judgments mechanical (B sections 3, 9, 13 Q5; diff C-016; procedure-review sections 7.1, 9 M6).
6. `accept-findings` permits progression with blocking findings, and refresh restarts the cap. Neither records a repaired safety boundary merely by changing the plan hash (B section 9 G4/G5; diff X-002, X-004).
7. B has no per-run exclusive writer lock and retries failed writes without C's ambiguity journal. Separate run directories do not prevent two resumptions of one run (B section 7; diff C-053, C-069).
8. Publication exists locally, but delivery verification is handed to the person and the result deliberately never reports delivery. This leaves the end-to-end delivery requirement without a recorded machine acceptance condition (B section 9 G8, section 12 result; diff C-071, C-096; seed Known Context Q5).
### Concessions
1. C has the same impossible whole-bucket relation ordering as B. A wins: create and check themes before slicing them; amend the bucket judgment after relationship synthesis if necessary (C sections 3, 7; diff X-001).
2. C's open questions fail the requested twelve-item research/overview/recommendation structure and omit an explicit seed contradiction question. Shorter prose is not compliance (C section 13; diff S-011; seed Success Criteria).
3. Exactly `America/Chicago` makes C less team-configurable than A or B. Retain Central for this team's config, but validate an owner-chosen zone in the reusable skill (C section 4; diff X-021).
4. C promises a template per output but supplies no bucket template or bucket prompt. Its status template also lacks a producing invocation (C sections 3, 8, 13 Q6; diff X-022, C-020).
5. Required capabilities lack an explicit card field/source, and the no-candidate outcome is not defined. A's `needs` list and eligibility failure are more implementable (C sections 4, 6, 8; diff C-028, C-035, C-045).
6. C's monitoring ladder names timing and messaging behavior without fixing the needed allowed tools or measurement contract. A is more honest about dropping unsupported nudges, though all three retain an unresolved quiet-period assumption (C sections 9, 12; diff X-015, A-005).
7. C's in-checkout raw run root lacks B's explicit ignore registration and A's outside-checkout privacy default. An output override alone is not protection from accidental publication (C sections 7, 13 Q10; diff C-004).
8. Supporting numeric-offset aliases adds migration complexity the seed does not require. Canonical identity should survive, but A's prefix-only display policy is the smaller default (C sections 2, 4; diff C-012).
9. C's optional model policy is only a string, not a specified enforcement rule. A's visible record without a pin is more complete without resting on the ignored historical pin (C sections 4, 13 Q8; diff C-078).
10. C may submit a separately approved publication PR, but its config names no publication PR base role and its minimum tool list does not settle Skill invocation. Use A/B's prepared handoff until those dependencies are explicit (C sections 4, 9, 12; diff C-009, C-067).
11. C's check families lack A/B's enumerated checks and B's full replay. Its strong mutation tests do not prove the entire card-to-handoff pipeline is connected (C sections 9, 12; diff S-007, C-095).
12. C's title-word threshold is a recall preference, not measured evidence. None of the variants proves its threshold best; candidate nomination needs a shared benchmark before claiming that result (C sections 7, 11; diff X-014).
### Shared-assumption responses
A-001: REJECT - Auth and repository push permission do not establish Project mutation authority; add an explicit non-mutating capability assessment, unknown/restricted disposition and approval disclosure (diff A-001; C section 9 gate 1 is insufficient).
A-002: QUALIFY - Field availability and missing values need explicit outcomes: distinguish unreadable data from unset fields, then use a declared stable missing-value order or stop on required unknowns (diff A-002; all variants section 5).
A-003: QUALIFY - The identity contract needs a bootstrap ref and remote-fetch rule before its resolved roles can be used. No variant specifies it; identity schema and source ref remain UNVERIFIED (diff A-003; all variants section 4).
A-004: QUALIFY - Offline tests prove behavior against fixtures, not live API compatibility. Record redacted response provenance/schema checks and add C's separately authorized smoke test (diff A-004; C section 12).
A-005: REJECT - A quiet-period requirement without a permitted measurement/wait mechanism is not checkable. Specify monotonic digest observations and allowed background monitoring, or replace the condition explicitly (diff A-005; all variants worker acceptance).
### Per-point positions
| Point | Winner | Note |
|---|---|---|
| S-001 | A | A's opening bounds scaffolding to observed defects; useful discipline, not a correctness contest over frontmatter. |
| S-002 | B | B's distinct source aliases are easiest to audit; C overloads R. |
| S-003 | A | A's per-requirement sources improve checkability; raw length itself earns nothing. |
| S-004 | NONE | Heading style is not a contest; all retain thirteen required sections. |
| S-005 | A | A section 3 exposes both wave names and executable end conditions clearly. |
| S-006 | A | A section 7 identifies reads, writes, guards and exits per verb. |
| S-007 | B | B section 9 maps each producer check to the defect it prevents. |
| S-008 | A | A section 9 distinguishes gate owner, pass condition and failure action explicitly. |
| S-009 | B | B section 8 connects template class, producer, destination and checker. |
| S-010 | B | B section 12 adds paired negatives and defect-class coverage rather than just test names. |
| S-011 | A | A section 13 preserves every seed question with research, overview and recommendation. |
| S-012 | A | A section 11 gives explicit verdict and location per gap; no tally substitutes for coverage. |
| C-001 | B | B names the eventual design destination explicitly without an unnecessary second naming convention. |
| C-002 | A | A's single command includes useful read-only status; scripts still prevent gate skipping. |
| C-003 | C | C's exact board option id avoids ambiguous or renamed titles; presentation should still show readable dates/title. |
| C-004 | A | A keeps multi-repository raw bodies outside checkouts by default; C's output override does not prevent accidental tracking. |
| C-005 | A | A freezes config and reports changes; C's refresh reconciliation lacks an equally exact config-change contract. |
| C-006 | C | C returns the same bounded diagnostic block even on refusal. |
| C-007 | A | A most clearly bounds person waits, but its wave-4 cap must join the review-cap category. |
| C-008 | C | C explicitly places the decision marker inside the final result block. |
| C-009 | NONE | New idea required: minimum declared tools must support actual dispatch, publication and permitted timing behavior. |
| C-010 | A | A's no-publication-write boundary is complete; C's optional submission lacks resolved base-role/tool details. |
| C-011 | C | C preserves existing issue types and parent chains without inventing new issues. |
| C-012 | C | C separates canonical API identity from display aliases and checks node/repository mismatches; offset support should be optional or dropped. |
| C-013 | C | C requires repository, number, title and link together. |
| C-014 | A | A's more numerous waves expose useful gates and avoid the buckets/relations input cycle. |
| C-015 | A | A creates themes before whole-theme slices; B and C cannot consume future buckets. |
| C-016 | A | A merges redundant overlap work but retains independent synthesis judgment. |
| C-017 | C | C requires a checked empty result without spending a worker on nonexistent pairs. |
| C-018 | A | A explicitly repeats continuation checks at both approval and apply. |
| C-019 | A | A names changed-card rechecks, every referenced PR read and first-stale-wave re-entry. |
| C-020 | A | A supplies a real status invocation and fresh report rather than only a template. |
| C-021 | B | B removes redundant decisions/expansion machinery while retaining in-work questions; relations order still needs repair. |
| C-022 | C | Explicit config avoids silently choosing another team's file. |
| C-023 | C | C checks both owner equality and discovered fork-parent identity. |
| C-024 | A | One active approver is the smallest evidenced authority model; multiple approvers need precedence rules. |
| C-025 | B | B requires a validated configurable zone with no hidden team default; C's fixed zone is not reusable. |
| C-026 | B | B uses the stricter asserted/live access result and discloses disagreement. |
| C-027 | B | B binds the actual writer identity to a configured account, making account switching visible. |
| C-028 | A | A's card needs field supplies the demand side missing from C; B conflates access and capability. |
| C-029 | A | A's relative shares avoid normalized-capacity ceremony and stay confined to theme proposals. |
| C-030 | B | B gives closed risk exclusions and an explicit story ceiling without padding. |
| C-031 | A | A combines evidence-based card area judgment with title words only as a cross-check. |
| C-032 | A | A rebuilds themes per run and explicitly seeks confirmation of proposed theme owners. |
| C-033 | B | B specifies an actual literal/path scan; C's synthetic fixtures alone cannot detect historical literals. |
| C-034 | A | A defines first-match rules and one shared reason vocabulary; no arbitrary numeric score. |
| C-035 | A | A explicitly adds area, capability needs and question inventory to the card contract. |
| C-036 | A | A gives closed gate types and checker rejection of worker answers that cross authority boundaries. |
| C-037 | C | C distinguishes continuing active work from launching a fresh task and never stops/transfers a live session automatically. |
| C-038 | C | C accounts for conflicting carry-over explicitly as blocked rather than silently bypassing eligibility policy. |
| C-039 | A | A expresses eligibility directly; separate A/F expansion waves add no necessary behavior. |
| C-040 | C | C distinguishes launch, completion, conditional and scoped prerequisites without serializing every relationship. |
| C-041 | A | A explicitly feeds live blocked-by links into hard dependency closure. |
| C-042 | C | C respects epic goals and prevents generic relationships from creating unnecessary serialization. |
| C-043 | C | C protects live claims from automatic transfer while exposing ownership conflicts. |
| C-044 | A | A specifies exactly how competing higher-priority owner assignments preserve cross-person coordination. |
| C-045 | B | B gives a deterministic no-writer exclusion and report; C leaves the no-candidate outcome open. |
| C-046 | C | C requires explicit retain-or-transfer authority for continuing departures and exact removal scope. |
| C-047 | A | A's append-only superseding rulings have explicit authority rules by kind. |
| C-048 | C | C's fixed-verb driver enforces dependencies without becoming a new package or workflow framework. |
| C-049 | B | B makes ref/data size boundaries testable and states when shared package extraction becomes justified. |
| C-050 | C | C's per-verb input/output receipts make partial execution and generation invalidation explicit. |
| C-051 | A | A's small shared exit vocabulary separates failure classes without twelve process codes. |
| C-052 | C | C's broad diagnostic codes cover lock, drift, amendment and delivery failures without duplicating every detail. |
| C-053 | C | C requires proof no writer remains before stale-lock recovery; age alone cannot authorize deletion. |
| C-054 | C | C publishes a snapshot pointer only after completeness and keeps the previous good snapshot on failure. |
| C-055 | A | A's remote evidence works across machines and explicitly admits unpushed-work blindness. |
| C-056 | C | C preserves incomplete worker reports and creates a new revision for changed inputs. |
| C-057 | A | A removes the double-writer root cause instead of depending only on command order. |
| C-058 | NONE | New contract needed: neither timed nudges nor 90-second acceptance has a fully specified permitted measurement mechanism. |
| C-059 | B | B separates authored, prompt and generated classes and assigns checkers per class. |
| C-060 | C | C publishes one version-pinned workflow beside stories while embedding each exact case route. |
| C-061 | B | One plan record containing questions and rulings reduces independently drifting narrative artifacts. |
| C-062 | B | B specifies every TSV schema and a single schema-aware reader/writer. |
| C-063 | C | C explicitly binds generation, action digest, removals and publication destination; B's typed-line grammar can strengthen it. |
| C-064 | C | C stops on blocking findings and does not treat owner approval as repaired review evidence. |
| C-065 | C | C requires immediate semantic live checks instead of a guessed thirty-minute safety window. |
| C-066 | NONE | Not a contest: all bind review validity to the unchanged reviewed generation. |
| C-067 | A | A prepares an exact publication handoff; C's submission tool/base-role dependencies remain incomplete. |
| C-068 | C | C's four approved board/assignment operations minimize write surface; proposed blockers and fields remain visible. |
| C-069 | C | Persisted intent, state reconciliation and third-value drift make ambiguous write failures safely resumable. |
| C-070 | C | C specifies operation, refusal, required capability, evidence and proposed authorized recipient. |
| C-071 | A | A independently configures publication target and read role and checks actual presence. |
| C-072 | C | C separates publication manifest and pinned workflow from private raw evidence. |
| C-073 | C | C stops before overwriting unexpected human edits and imports approved decisions into source amendments. |
| C-074 | C | C explicitly puts required answers in the paste-ready message, not only linked documents. |
| C-075 | C | C routes move requests through the same approval, checks, journal and addendum publication flow. |
| C-076 | A | A avoids branch names in config and records identity/default/ruling provenance; bootstrap remains unresolved for everyone. |
| C-077 | C | C separates configurable story base role from publication read role rather than assuming every base is daily. |
| C-078 | A | A records the actual model visibly without adding an undefined optional policy string or enforcing the ignored pin. |
| C-079 | A | A defines every needed judgment prompt and retains synthesis review; C omits bucket prompting. |
| C-080 | C | C explicitly excludes forecasts from this skill; owner intent on the estimator distinction still needs confirmation. |
| C-081 | B | B specifically retains the lost check for an owner answer already present on GitHub. |
| C-082 | C | C labels forecasting a non-goal rather than calling a future optional integration implemented coverage. |
| C-083 | NONE | Not a contest: story supervision belongs to existing coordination; planner analysis-worker monitoring is separate. |
| C-084 | C | C keeps ClickUp in a separate authorized workflow rather than sketching an unrequested future adapter. |
| C-085 | C | C explicitly distinguishes pure umbrella context from evidenced independent work. |
| C-086 | NONE | No measured comparison establishes any nomination threshold best; explicit references must remain covered regardless. |
| C-087 | C | C makes exceptional large work a newly reviewed scope amendment, never minimum-count padding. |
| C-088 | A | A explicitly joins live blockers to selection; writing hard links is a separate scope decision. |
| C-089 | A | A carries the shared authority principle into concrete card/link checker failures. |
| C-090 | A | A computes derived unions with one writer, removing reset/append ordering hazards. |
| C-091 | B | B verifies folder inventories and bidirectional error-code tables from shared data. |
| C-092 | C | C carries source time, check time and generation, not merely a fresh filename. |
| C-093 | C | C explicitly says resume is not mutation authority and binds recorded approval to exact actions. |
| C-094 | C | C preserves all three published layers and existing hierarchy references without creating issues. |
| C-095 | B | B's full-run replay plus defect/check/negative matrix best proves pipeline integration; add C's mutation-boundary tests. |
| C-096 | C | C reports generation, phase, artifacts, errors and next action, while separately tracking delivery. |
| C-097 | B | B names registration destinations, privacy ignore change and verification steps most concretely. |
| X-001 | A | Only A supplies checked themes before consuming whole-theme relationship slices. |
| X-002 | C | Approval cannot substitute for resolving open blocking findings, especially safety defects. |
| X-003 | C | C permits explicitly authorized bounded extra review without declaring the existing defect accepted. |
| X-004 | C | C prohibits using refresh to reset the same unresolved finding's review cap. |
| X-005 | B | B's direct person-input rule is safer than treating a coordinator's quoted message as authorization. |
| X-006 | A | A's prepared human publication handoff avoids C's underspecified PR submission dependencies. |
| X-007 | C | C preserves continuation and owner without re-launching work already running. |
| X-008 | C | C distinguishes no new work from explicitly authorized continuation for someone leaving. |
| X-009 | C | C requires exact authorized removals; generic departure status must not expand mutation scope. |
| X-010 | A | A's direct eligibility rules retain ordinary questions without redundant A/F expansion machinery. |
| X-011 | A | A avoids duplicate branch-name config; live-default fallback still needs identity-contract agreement. |
| X-012 | A | A rebuilds iteration themes and separately approves owner proposals rather than freezing them in team config. |
| X-013 | A | A uses title words as an inconsistency alarm, not the deciding ownership authority. |
| X-014 | NONE | Better threshold remains UNVERIFIED; nominate explicit references and benchmark title heuristics before choosing by claimed accuracy. |
| X-015 | A | A declines nudges its allowed tools cannot support; its retained quiet rule still needs a mechanism. |
| X-016 | A | A's configurable user-state default protects private snapshots; the seed bans literal machine paths, not all home-relative state. |
| X-017 | B | A/B's test-only denylist supports an actual forbidden-literal scan; synthetic positive fixtures can still test arbitrary teams. |
| X-018 | A | A's one-writer union construction fixes B's explicit questions append contradiction. |
| X-019 | A | A records status facts separately and rulings through one authority-aware append path. |
| X-020 | C | C defines the decision marker as the final line within its result block. |
| X-021 | B | B's required configurable time zone satisfies team reuse; C's fixed zone does not. |
| X-022 | A | A supplies both bucket output and prompt templates and their checkers. |
| X-023 | NONE | New correction required: define review-cap waits by target, not an exhaustive wave-9-only list. |
| A-001 | REJECT | Auth and repository permissions do not establish Project write scope; disclose unknown/restricted capability before approval. |
| A-002 | QUALIFY | Unset and unreadable organization fields need distinct handling and a declared deterministic missing-value order. |
| A-003 | QUALIFY | Identity-file bootstrap ref and remote retrieval contract remain UNVERIFIED; no variant specifies them. |
| A-004 | QUALIFY | Offline mocks need recorded response provenance; authorized live smoke checks supplement rather than prove every fixture. |
| A-005 | REJECT | Quiet-period acceptance needs an explicit permitted clock/monitor mechanism; none currently supplies one. |
