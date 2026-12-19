# Adversarial Debate Transcript

## Metadata
- Depth: standard (Round 1, Round 2, Round 2.5 invariant probe) plus one forced Round 3 to close the HIGH invariant findings
- Rounds completed: 4 (Round 1 statements in parallel, Round 2 rebuttals in sequence A, B, C, Round 2.5 probe, Round 3 final positions run in parallel)
- Convergence achieved: 1.000 on disposition after Round 2 (0.955 after Round 1)
- Convergence threshold: 0.80 (default); the reflect caller routes on 0.75 for PASS
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3 (Variant A = reviewer-1 card, B = reviewer-2 card, C = reviewer-3 card; not blind)
- Agreement rule used: a diff point is agreed when at least 2 of 3 advocates give the same disposition word (BLOCKING, MEDIUM, NOTE, REJECT). Reason: these variants are findings lists, so on a point that only one card raised the other two advocates correctly vote TIE on the winner and a winner-only count cannot reach agreement. The winner-vote figure is kept for comparison: 13 of 22 = 0.591
- Taxonomy coverage (AD-5): L1 4 points, L2 14 points, L3 4 points; all levels covered after Round 1
- Invariant gate (AD-1): 2 HIGH UNADDRESSED after Round 2.5 (INV-003, INV-005); closed in Round 3 (see invariant-probe.md and the Round 3 section)
- Process notes: advocates ran as general-purpose agents on sonnet (A), haiku (B) and opus (C); the Round 3 forced round ran its three advocates in parallel, not in sequence; reviewer 2 self-reported an OpenAI model on a haiku launch, reviewer 1 reported claude-gw-tier1b and reviewer 3 claude-gw-tier1a (identity_source requested-pinned)

## Round 1: Advocate Statements

### Variant A Advocate

## Round 1: Advocate for Variant A (analyzer persona)

Short names: plan = `/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md`; spec = `.../TASK-WF-designSpec-20261217-204916/source.md` (same folder); SKILL = `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md`; QG = `/home/coder/.claude/skills/sc-workflow-protocol/refs/quality-gates.md`. Every line cited below was re-read this round.

### Position summary
- A wins C-002 (the only card that saw it) and X-001 (with C). It ties where B or C raised the same fact at the same grade.
- A is not the best card. C found three code facts only a code read gives (C-005, C-006, C-007). A did not read plan Tasks 1-6 or 24-26 (variant-1-original.md:78).
- New evidence that moves several points down: `/sc:implement` numbers tasks in document order and has no rule that reads `Depends on` (SKILL.md:89, 97; a search for "depend" in that skill finds only impact-count rows). QG:37 allows `Depends on` to name only a lower task. So the missing-dependency findings (C-004, C-012, X-002) are latent, and the forward reference in Task 19 is not (Tasks 20 and 21 come after it in any order).
- My disposition for the merged verdict: Blocking for C-001, C-002, C-003, C-005, C-006, X-001. Medium for C-007 to C-010. Note for the rest.

### Steelman of Variant B
B is the only card that works from the coverage matrix: 38 unmatched rows, 33 shown delivered with a named task, 5 shown as gaps, plus eight dropped spans. Its confidence (0.92) rests on a real read of the Makefile. ACCEPTANCE-01 is correct and checked against Makefile:322-330. INF-065 matches A's F3 (spec:215, plan:211). INF-098 and INF-099 quote real design sentences (spec:268) that no plan line carries. INF-091 quotes a real rule (spec:256) that Task 20 (plan:278) never states. Reading INF-019 as delivered is defensible at the level of text coverage: the sentence "register ... on the existing `asks_group`" is in plan:265.

### Steelman of Variant C
C read the most code (20+ real files) and found what plan text alone cannot show. `scripts/worktree_cleanup.py:32` runs under `uv run --no-project` and its imports (37-56) are standard library only, so Task 16 (plan:224) cannot call `decision_store.retire_copy` as written. `tests/engine/test_callsite_static.py:101-111` pins the git calls to relay.py and target.py. `tests/engine/test_registry_modules.py:56-59` pins the git allowlist to two templates. `asks/policy.py:24-26` says a tick runs in `/`, so the template needs `-C <root>`. C also labels every item Drift, which matches the taxonomy for absent work (SKILL 1078-1086 of sc-reflect-protocol).

### Strengths claimed
- Evidence quality. F1-F4 cite lines that hold: plan:265/276/289 (forward reference), plan:237 and 265 with spec:96, 145 (repair wrapper), spec:215 (budget check), plan:144 (Task 10).
- F2 is unique. Task 17 builds only `repair()` (plan:237), Task 19 defines only `outstanding` (plan:265), Tasks 20 and 21 add `answer` and `decided` (plan:278, 291). Nobody creates the `repair` command that spec:96 and 145 require.
- F1 names a second effect nobody else names: the "updated command-list test" (plan:265, 270) cannot be correct when Task 19 runs. `tests/asks/test_asks.py:747-748` pins the exact set.
- Grades follow the rule: three Blocking findings each change a required item or an acceptance check; F4 was not over-graded to Blocking as B did.

### Weaknesses identified in B and C
- B marks INF-019 and INF-106 delivered. Plan:265 depends only on Task 18 yet registers Task 20 and 21 commands (plan:276, 289 depend on 19). Task 17 builds a function, not a command (plan:237). A coverage read that never checks order misses both.
- B's INF-115 cites spec:281, but that rule is about `asks/module.py` and `asks/commands.py`. Tasks 20 and 21 edit `decision_commands.py`. The plan already chains Task 15 after Task 12 (plan:209), the module.py editors. Blocking is over-graded (X-002), and B's own severity column disagrees with its text (diff-analysis.md:46).
- B's ACCEPTANCE-02 is over-graded. Task 25 names its artifact path itself (plan:341) and spec:241 says the patch is prepared, not applied. Plan:23 is a general guard; a task-level instruction is more specific.
- B's INF-098 and INF-099 are real but not Blocking. Plan:20 already requires each task's own tests and `make lint` (plan:20), and a final gate.
- C missed F2 and F3: its checked list reads spec:110-121 only (variant-3-original.md:77), never spec:96, 145, 215.
- C's R3-3 grade is one notch high. Plan:62 already requires `uv run pytest tests/engine -q` to pass, which forces the pin-test edits. C's R3-6 and R3-7 rest on ordering or reuse worries that do not change a required item.
- C's R3-1 fix ("add Depends on Task 19 to Task 17") has the same flaw as my F2 fix (see Concessions).

### Concessions
- F1 is classed "Necessary deviation" (variant-1-original.md:13). The taxonomy (sc-reflect-protocol SKILL 1062-1076) says Necessary means forced, documented, and not contradicting an acceptance criterion. F1 is none of those. C's Drift is right. S-002 goes to C.
- F2's fix says Task 17 should depend on the task that creates `decision_commands.py` (variant-1-original.md:44). That is Task 19, a higher number, which QG:37 forbids, and Task 17 runs before Task 19. The wrapper belongs in Task 19 or a later task.
- F4 is graded Medium. With document-order execution every missing line is satisfied (Task 8 before 10 and 20, Task 15 before 17 and 21, Task 20 before 21, Task 19 before 23). Note is the right grade.
- A missed C-005, C-006, C-007 and the wording points. A's confidence (0.78) is below B and C.
- A's checked list says plan Tasks 1-6 and 24-26 were not read (variant-1-original.md:78).

### Shared assumptions
- A-001 REJECT as stated. `/sc:implement` does not use `Depends on` lines to order work: it takes tasks in document order (SKILL.md:89) and ignores `depends-on` fields (SKILL.md:97). The only dependency rule I found is the lower-number rule of QG:37. Consequence: F4, R3-5, R3-6 and INF-115 cannot fail at run time and drop to Note; F1/R3-1 still fails (Task 19 precedes 20 and 21).
- A-002 QUALIFY, and accept that the fix goes into the plan. The design groups all four commands in one package (spec:276, WP5 holds `decision_commands.py`), so the forward reference is created by the plan's split into Tasks 17, 19, 20, 21. One design flaw does exist: spec:281 says WP4 (holds `repair`) and WP5 (holds the wrapper) may run in any order, though the wrapper needs `repair()`. The plan's Phase 4 before Phase 5 order already resolves that.

### Stance table
| ID | Winner | Confidence | Disposition and evidence |
|----|--------|-----------|---------------------------|
| S-001 | TIE | 55 | NOTE: form only, A and C list defects and B lists gap rows (variant-2-original.md:10-67) |
| S-002 | C | 65 | NOTE: Drift fits absent items and F1 breaks an acceptance check (sc-reflect-protocol SKILL.md:1078-1086; plan:270) |
| C-001 | TIE | 60 | BLOCKING: Task 19 registers commands of Tasks 20 and 21 that depend on it (plan:265, 276, 289) |
| C-002 | A | 75 | BLOCKING: no task creates the `asks repair` command (spec:96, 145; plan:237, 265) |
| C-003 | TIE | 70 | BLOCKING: no time check or `mirror_pending` in Task 15 (spec:215; plan:211) |
| C-004 | TIE | 55 | NOTE: document order already satisfies every missing line (SKILL.md:89; plan:144, 244, 278, 291) |
| C-005 | C | 55 | BLOCKING: `make verify-sync` without `make sync-dev` fails on the .claude copy (Makefile:322-328; plan:306, 313) |
| C-006 | C | 75 | BLOCKING: `--no-project` script is standard library only, cannot import `decision_store` (scripts/worktree_cleanup.py:32, 37-56; plan:224) |
| C-007 | TIE | 60 | MEDIUM: pin tests need edits but `tests/engine -q` already gates it (tests/engine/test_callsite_static.py:101-111; plan:62) |
| C-008 | TIE | 55 | MEDIUM: damage rule for `answer` is absent from Task 20 (spec:256; plan:278) |
| C-009 | TIE | 55 | MEDIUM: gate after each package is missing, the end gate exists (spec:268; plan:20) |
| C-010 | TIE | 55 | MEDIUM: isolation sentence is not carried by the plan (spec:268; plan:17-23) |
| C-011 | TIE | 60 | NOTE: Task 25 names its own artifact path (plan:23, 341; spec:241) |
| C-012 | TIE | 55 | NOTE: Task 23 follows Task 19 in document order (plan:315; spec:277) |
| C-013 | TIE | 55 | NOTE: advisory read list, no required behaviour changes (plan:356; observe/questions.py:28) |
| C-014 | C | 60 | NOTE: range 22-36 cuts `ASK_CONTROL`, which runs 36-42 (asks/policy.py:36-42; plan:55) |
| X-001 | A | 70 | BLOCKING: a defect, not delivered work; C agrees, B is wrong (plan:265, 276, 289) |
| X-002 | TIE | 60 | NOTE: A and C Medium are closer than B Blocking, all latent in document order (spec:281; SKILL.md:89) |
| X-003 | TIE | 60 | NOTE: B's severity column disagrees with its own text (diff-analysis.md:46) |
| X-004 | TIE | 60 | NOTE: wrong line cited in C, already fixed in the card (diff-analysis.md:47) |
| A-001 | TIE | 65 | NOTE: premise false, the executor ignores Depends-on lines (SKILL.md:97; QG:37) |
| A-002 | A | 60 | NOTE: the plan's task split makes the fault, design WP5 groups the commands (spec:276, 281) |

### Variant B Advocate

## Round 1: Advocate for Variant B (qa persona)
### Position summary
Variant B, the failure-case reviewer, is strongest on exhausted copy budgets, answers during unrelated damage, test safety and conflicting acceptance instructions. These are required behavior or checks, not cosmetic completeness: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:215,256,268. B does not win every point; its parallel-write claim must be checked against the executor, not inferred from missing dependency lines.
### Steelman of Variant A
Variant A, the sequence reviewer, correctly distinguishes a low-level repair operation from a usable command. Its strongest argument is that an earlier task cannot pass its command-list check by registering implementations assigned to later tasks. Register each command when its implementation exists, or defer registration and its check together: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-1-original.md:15-45. The plan really does require later commands at the earlier checkpoint: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:265-278.
### Steelman of Variant C
Variant C, the integration reviewer, correctly asks whether retirement works in its real launch environment, rather than only inside project tests. Its strongest fix adds an explicit boundary and an isolated launch check: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-3-original.md:20-27. The plan directly calls new package code from the retirement script, without specifying how it becomes available: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:224. C also correctly catches the missing regeneration step before checking generated copies: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:242.
### Strengths claimed
- B turns missing behavior into negative tests: start no further copy after budget exhaustion; accept an explicitly matched answer despite unrelated damage; use synthetic approvals and temporary state. Its proposed fixes name observable outcomes: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-2-original.md:11-42. Limit the unreadable-open-set refusal to answers that need the single-open-question fallback, rather than refusing every explicitly bound answer.
- B catches two literal conflicts with acceptance checks: checking generated copies without allowing regeneration, and requiring a package artifact outside the allowed edit roots. Its fixes keep generated files unstaged and the worker contract untouched: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-2-original.md:52-67.
- B separates extraction mistakes from implementation gaps instead of counting eight already-covered spans as missing work: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-2-original.md:68-74. That is useful restraint, not proof that the remaining delivery summary is complete.
### Weaknesses identified in A and C
- After granting their dependency concerns, the missing links are only documentation here: the executor specifies source-order execution and refuses obvious same-file parallel work. Adding dependency lines does not repair an actual execution failure in this plan: /home/coder/.claude/skills/sc-implement-protocol/SKILL.md:97,115. B's stronger parallel-write grade is worse, not better.
- After granting C's concern about test pins, the plan already requires the entire engine test directory and explicitly names the registry check. Missing individual filenames cannot be called a missing acceptance gate: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:62. The explicit checkout-root template is useful clarification, not evidence that the plan ordered an incorrect template.
- After granting C's retirement concern, a launch outside project setup and standard-library imports prove an integration gap, not that imports fail in every installed environment: /home/coder/workspaces/worktrees/IronClaude/issue-989/scripts/worktree_cleanup.py:32-56. Preserve C's isolated-launch check; do not promise that an added subprocess alone solves package availability.
### Concessions
- B misses the command creation and registration ownership problems. A's final-registration alternative is safer than moving repair after command registration without also naming who creates the repair wrapper: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-1-original.md:24-45.
- B's missing-classification field is a card-format weakness, and its shared-file blocker is unsupported by the executor's source-order rule: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-2-original.md:43-50 and /home/coder/.claude/skills/sc-implement-protocol/SKILL.md:115.
- The claimed conflicting severity column is not present in either saved B card. Read-back plus a search across the review folder found the allegation only in the comparison, not a second set of grades: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-2-original.md:10-67. Historical raw output was not available to verify; do not invent it.
- No commands, tests, live approvals or launch experiments were run. Retirement launch compatibility remains a source-grounded risk, not an observed runtime failure.
### Shared assumptions
- REJECT the assumption that dependency declarations alone control execution (A-001). The installed executor enumerates document order, ignores dependency metadata and defaults to sequential execution, including same-file work: /home/coder/.claude/skills/sc-implement-protocol/SKILL.md:89,97,115. The managed-workspace reference changes bookkeeping and completion, not this ordering. Thus missing earlier-task links do not cause the claimed races; registration of later implementations still fails its earlier checkpoint.
- QUALIFY the assumption that an inherited defect needs only a plan fix (A-002). A genuinely shared unsafe rule needs both sources corrected, but grouping four commands in one design component is not an instruction to register unfinished commands. The design specifies all four implementations and groups their delivery; only the plan splits creation across incompatible checkpoints: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:96,145,276 and /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:237,265,278,291. Fix the plan ownership and checkpoint sequence without changing the required commands.
### Stance table
| ID | Winner | Confidence | Disposition and evidence |
|---|---|---|---|
| S-001 | B | 92 | NOTE Separate coverage and acceptance sections improve review form: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-2-original.md:10,51. |
| S-002 | A | 92 | NOTE B omits deviation classification; add it without changing behavior: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-2-original.md:11-18. |
| C-001 | A | 98 | BLOCKING Registering later commands breaks the earlier required command-list check; use final registration: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:265-270. |
| C-002 | A | 96 | BLOCKING Repair has a store operation but no assigned wrapper creation or command test: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:237-244. |
| C-003 | B | 98 | BLOCKING Add the required stop-before-next-source budget check and pending-copy reason: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:215. |
| C-004 | TIE | 98 | NOTE Missing earlier-task links are documentary under source-order execution, not races: /home/coder/.claude/skills/sc-implement-protocol/SKILL.md:115. |
| C-005 | TIE | 98 | BLOCKING B and C correctly restore regeneration before the named synchronization check: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:242. |
| C-006 | C | 88 | BLOCKING Required retirement now depends on package code without a defined standalone launch boundary: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:224,229. |
| C-007 | TIE | 88 | NOTE A and B's silence beats C's missing-test blocker; the full engine gate already exists: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:62. |
| C-008 | B | 96 | BLOCKING Add explicit tests that unrelated damage does not reject a safely matched answer: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:256. |
| C-009 | B | 97 | BLOCKING Per-package regression checks are required, not just a final gate: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:268. |
| C-010 | B | 98 | BLOCKING Carry the temporary-state and never-real-approval safety rule into all test tasks: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:268. |
| C-011 | B | 96 | BLOCKING Required package artifact contradicts allowed edit roots; add its narrow exception: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:23,341,346. |
| C-012 | TIE | 98 | NOTE A and B's silence beats a runtime dependency finding; watcher mute already follows command creation: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:261,315. |
| C-013 | TIE | 88 | NOTE A and B's silence beats speculative duplication; shared-view mapping is already required: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:356,361. |
| C-014 | C | 98 | NOTE Expand the policy-object reading range; C correctly limits this to citation repair: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-3-original.md:68-75. |
| X-001 | A | 98 | BLOCKING Delivery cannot be credited before later command implementations exist; move registration and checks together: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:265,278,291. |
| X-002 | TIE | 98 | NOTE All cards overgrade missing links once sequential same-file execution is verified: /home/coder/.claude/skills/sc-implement-protocol/SKILL.md:115. |
| X-003 | B | 98 | REJECT Saved B has one grade per finding and no conflicting severity column: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-2-original.md:10-67. |
| X-004 | C | 99 | REJECT Current C already cites the corrected design location; no remaining defect: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-3-original.md:57-58. |
| A-001 | TIE | 99 | NOTE Reject the unchecked scheduling premise; the executor explicitly specifies source order: /home/coder/.claude/skills/sc-implement-protocol/SKILL.md:89,115. |
| A-002 | TIE | 96 | NOTE Qualify inheritance; grouping complete commands does not require early registration of unfinished ones: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:96,276. |

### Variant C Advocate

## Round 1: Advocate for Variant C (refactorer persona)

### Position summary

Variant C is the only card that read the real code the plan edits (variant-3-original.md:76-81; A says "Not read: ... real source files", variant-1-original.md:78). That is why it alone found the three defects that only show up against the code: Task 16 makes a standard-library-only script import package code (C-006), Task 3 adds a git call that breaks three engine pin tests and lacks the `-C <root>` form a tick needs (C-007), and the policy line range is wrong (C-014). Every one was re-checked for this round. C is also right on the two points where the cards contradict each other (X-001 with A, against B). C missed three valid findings (C-002, C-003, and B's acceptance and isolation gaps) and over-graded the Depends-on items, because the executor runs tasks in file order and ignores Depends-on lines (see A-001).

### Steelman of Variant A

A gives the clearest account of the registration defect (variant-1-original.md:15-27): Task 19 "Depends on: Task 18" yet registers the commands of Tasks 17, 20 and 21 (plan:263, 265), and Tasks 20 and 21 depend on Task 19 (plan:276, 289). A also gives the only fallback fix (one final registration step). A alone saw that no task creates the `asks repair` Click command at all: plan:237 defers the wrapper to Task 19, and Task 19 defines only `outstanding` (plan:265), while the design requires four subcommands (source.md:96) and the repair command's shape (source.md:145). A is right on the mirror time budget (source.md:215 against plan:211), and it graded the Depends-on gaps Medium, not Blocking.

### Steelman of Variant B

B is the only card that worked from a coverage matrix row by row, so it alone caught requirements that are simply missing: the per-package regression gate (source.md:268 against plan:20), the test-isolation rule (source.md:268), the answer-under-damage rule (source.md:256 against plan:278 "3 failure"), and the clash between the edit scope (plan:23) and Task 25's package artifact (plan:341, 346). B's Task 22 finding matches C's and cites the same Makefile block (Makefile:322-330). B also separates real gaps from extraction noise (variant-2-original.md:68-74), which keeps the merged verdict from listing false gaps.

### Strengths claimed

1. C-006, the retire script cannot import package code (R3-2). The script's documented run form is `uv run --no-project python scripts/worktree_cleanup.py` (scripts/worktree_cleanup.py:32), the command file runs exactly that (src/superclaude/commands/worktrees.md:53), and the scheduled job does too (tests/worktree_cleanup/test_automation_definition.py:60). Its imports are standard library only (scripts/worktree_cleanup.py:37-56). Under `--no-project` the `superclaude` package is not installed in the interpreter, so `from superclaude.cli.asks.decision_store import retire_copy` fails on every real retire. The tests load the script with `spec_from_file_location` inside the project environment (tests/worktree_cleanup/conftest.py:26-31), so the plan's acceptance tests (plan:229) pass while production breaks. Following plan:224 as written breaks `/sc:worktrees retire`, a named command. Blocking.
2. C-007, the git template (R3-3). The plan names only two allowlist tests (plan:55), yet three more pin the current git surface: tests/engine/test_callsite_static.py:101-111 asserts the only git argv literals in asks/*.py are those of relay.py and target.py; tests/engine/test_registry_modules.py:56-59 asserts the module's git allowlist equals ASK_READ_GIT plus ASK_ROOT_GIT; tests/engine/test_callsite_inventory.py:38 reads ASK_READ_GIT. Plan:62 says `tests/engine` "still passes", including test_registry_modules.py, which cannot hold once ASK_GIT grows (src/superclaude/cli/asks/module.py:216-218). Worse, a tick runs in `/` and the asks policy says so (src/superclaude/cli/asks/policy.py:24-26). A bare `git worktree list` template fails in the tick, so the Coordinator lookup that Task 15 relies on (plan:211) would fail on every tick. No test in the plan catches that.
3. C-001 and X-001, with the right test and command names. C cites the pin that must change (tests/asks/test_asks.py:747-748, set `{"relay", "retire-net", "net-status"}`). A's fix names "relay, retire, status and outstanding" (variant-1-original.md:25), which are not the real command names.
4. C-005 is tied with B and grounded in the Makefile: verify-sync runs `diff -q` against `.claude/output-styles` (Makefile:328), and only sync-dev writes those copies (Makefile:163-165).
5. C-014: the plan says the Policy objects are at lines 22 to 36 (plan:55); ASK_CONTROL runs 36-42 and ASK_SEND 51-70 (policy.py:36-42, 51-70).

### Weaknesses identified in A and B

- A did not read the code (variant-1-original.md:78), so it missed C-006 and C-007, the two defects that break a running system, not just a test. Its F1 fix names commands that do not exist (variant-1-original.md:25 against tests/asks/test_asks.py:748). A also labels F1 "Necessary deviation" (variant-1-original.md:14), but a forward reference to unbuilt commands is not a justified departure.
- B marked INF-019 delivered (diff-analysis.md:44), quoting the very sentence that is defective (plan:265). That is a false pass on a Blocking defect, and it also hid C-002.
- B's grades contradict each other: the card text says Blocking where its own severity column says MEDIUM (diff-analysis.md:46). B grades INF-115 Blocking because Tasks 20 and 21 might run in parallel (variant-2-original.md:47-50), but the executor never runs unmarked tasks in parallel (src/superclaude/skills/sc-implement-protocol/SKILL.md:118), and the plan marks none.
- B grades INF-098 Blocking (Decision). The final gate stays (plan:20), and every task runs its own tests and `make lint`, so no named check or number depends on running the gate per package. That is Medium.
- Neither A nor B read `scripts/worktree_cleanup.py` or the engine pin tests, although the plan itself flags the script as unread (plan:224).

### Concessions

- C-002: A is right and C missed it. R3-1's fix says "Task 17 registers `repair`" (variant-3-original.md:19) but never says that someone must write the Click command. Plan:237 plus plan:265 leave it with no owner.
- C-003: A and B are right. Task 15 has no per-source time check and no `mirror_pending` token (plan:211, source.md:215); C did not raise it.
- C-008, C-010, C-011: B found real gaps C did not. C-011 is stronger than B argued. The executor treats `## Constraints` as global and a quoted breach as `quoted-constraint-breach` (SKILL.md:114). So Task 25 writing `./artifacts/` against plan:23 can halt the run.
- Over-grading: R3-5 and R3-6 are Medium in C, but the executor ignores `depends-on` (SKILL.md:100) and runs in source order (SKILL.md:118). Every missing edge points backwards in file order (17 needs 15, 20 needs 8 and 10, 21 needs 15 and 20, 14 needs 11, 23 needs 19), so none can fail at run time. These are Notes. R3-5 also misses A's Task 10 needs Task 8 (variant-1-original.md:75).
- R3-7 (C-013) is a judgment call about structure: no named check rests on it.
- X-004: C cited source.md:117 where the fact is at source.md:277. The calibrator caught it.
- S-002: C labels Missing items as Drift, which mislabels the kind of gap.

### Shared assumptions

- A-001 (the executor honours Depends-on lines): REJECT. `/sc:implement` ignores MDTM `depends-on` (src/superclaude/skills/sc-implement-protocol/SKILL.md:100) and runs tasks one after another in file order unless a set is marked `independent` (SKILL.md:118). The plan marks none. So the missing Depends-on lines (C-004, C-012, X-002) are latent, and C-001 stays Blocking: in file order Task 19 still runs before Tasks 20 and 21.
- A-002 (fix the plan only): QUALIFY. The plan is what gets executed, so the plan must change. But the design shares two of the defects. It registers all four commands in one work package (source.md:96, 224, 276), while `repair` sits in WP4 and WP5 does not depend on WP4 (source.md:275-276, 281). It also names the "retire script" as a user of `decision_store` (source.md:91, 183), which is the root of C-006. Add a note in the design so the next plan does not inherit them.

### Stance table

| ID | Winner | Confidence | Disposition and evidence |
|---|---|---|---|
| S-001 | TIE | 60 | NOTE: card layout is form only; A and C deviation lists and B's gap rows both carry citations, variant-2-original.md:10-50 |
| S-002 | TIE | 60 | NOTE: A's "Necessary deviation" for F1 and C's all-Drift are both loose labels, variant-1-original.md:14 |
| C-001 | C | 85 | BLOCKING: Task 19 registers commands of later tasks, which run after it in file order, plan:265, 276, 289; pin at tests/asks/test_asks.py:748 |
| C-002 | A | 80 | BLOCKING: no task writes the `asks repair` Click command required by source.md:96, 145; plan:237 defers it, plan:265 never defines it |
| C-003 | TIE | 70 | BLOCKING: per-source time check and `mirror_pending` absent from Task 15 (A and B equal), source.md:215 vs plan:211 |
| C-004 | TIE | 65 | NOTE: executor ignores depends-on and runs in file order, so every missing edge is latent, SKILL.md:100, 118 |
| C-005 | TIE | 85 | BLOCKING: verify-sync diffs against .claude copies that only sync-dev writes, while plan:23 forbids touching .claude, Makefile:328, plan:306 |
| C-006 | C | 80 | BLOCKING: script runs under `uv run --no-project` with stdlib-only imports, so `retire_copy` import fails, scripts/worktree_cleanup.py:32, 37-56 |
| C-007 | C | 75 | BLOCKING: tick runs in `/` so the template needs `-C <root>`, and unnamed pins break, policy.py:24-26, tests/engine/test_callsite_static.py:108-111 |
| C-008 | B | 60 | BLOCKING: answer must still work despite unrelated damage; plan says only "3 failure", source.md:256 vs plan:278 |
| C-009 | TIE | 60 | MEDIUM: final gate plus per-task tests and lint remain; per-package cadence changes no named check, plan:20 vs source.md:268 |
| C-010 | B | 55 | BLOCKING: no rule keeps tests off real worktrees, state folders and owner approvals (safety boundary), source.md:268 |
| C-011 | B | 70 | BLOCKING: Task 25 artifact breaches the global edit-scope constraint the executor enforces, plan:23, 346; SKILL.md:114 |
| C-012 | TIE | 65 | NOTE: Task 23 already runs after Task 19 in file order; missing line is latent, SKILL.md:118 |
| C-013 | C | 55 | MEDIUM: decision_adapter may duplicate the QuestionRecord question model; no named check rests on it, src/superclaude/cli/observe/questions.py:1-4 |
| C-014 | C | 90 | NOTE: Policy objects run to line 70, not 36, src/superclaude/cli/asks/policy.py:51-70 vs plan:55 |
| X-001 | C | 85 | BLOCKING: registration is a defect, not delivered; B's INF-019 quotes the defective sentence, plan:265 |
| X-002 | TIE | 65 | NOTE: A and C Medium beat B's Blocking, but sequential file-order runs make it latent, SKILL.md:118 |
| X-003 | TIE | 70 | NOTE: B's text says Blocking while its severity column says MEDIUM; A and C are consistent, diff-analysis.md:46 |
| X-004 | TIE | 75 | NOTE: C's wrong line source.md:117 (fact at source.md:277), already fixed in the card, variant-3-original.md:57 |
| A-001 | C | 60 | REJECT: executor ignores depends-on, runs in file order; only C marked ordering as unchecked, SKILL.md:100, variant-3-original.md:81 |
| A-002 | TIE | 60 | NOTE: fix the plan, plus a design note; the design shares the registration and retire-script roots, source.md:91, 96, 276 |

## Round 2: Rebuttals

### Variant A Advocate

## Round 2: Rebuttal by Variant A advocate

Short names: plan = `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md`; spec = `.../source.md` (same folder); SKILL = `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md`; QG = `/home/coder/.claude/skills/sc-workflow-protocol/refs/quality-gates.md`. Every line cited here was re-read this round.

### Response to criticisms

- C: "A did not read code, so it missed C-006 and C-007." Conceded for C-006 (it holds: `scripts/worktree_cleanup.py:32` runs under `uv run --no-project`, imports at 37-56 are standard library, the script has its own command allowlist at :134). For C-007 I only partly concede (see Updated assessment).
- C: "A's F1 fix names commands that do not exist." Conceded. `tests/asks/test_asks.py:748` pins `{"relay", "retire-net", "net-status"}`; my "relay, retire, status" was wrong. The diagnosis of F1 stands.
- C: "F1 is not a Necessary deviation." Conceded again (S-002 to C). The forward reference breaks the Task 19 acceptance check (plan:270).
- C: "A's F2 fix makes Task 17 depend on Task 19." Conceded in Round 1 and restated: QG:37 allows `Depends on` only to a lower task. The correct fix is that Task 19 (which creates `decision_commands.py`, plan:265) also adds the `repair` Click command calling Task 17's `repair()`, which exists by then. C's own R3-1 fix ("Task 17 depends on Task 19") breaks the same rule.
- B: "The conflicting severity column is not in saved B." Upheld. `reviewer-cards/reviewer-2-card.yaml:14-69` has one grade per finding and no severity column anywhere. X-003 has no support on disk (see Updated assessment).
- B: "Missing Depends-on lines are documentary, not races." Upheld, with the SKILL lines read below. B's own INF-115 Blocking is the over-grade; my F4 Medium was also one notch high.
- B: "Registering later commands breaks the earlier check; use final registration." I agree with the diagnosis; my fix alternative was fine, the command names were not.
- C: "A over-graded nothing, but C-003 and C-002 were missed by C." Agreed; neither is contested by anyone.
- My R1 rows pushed back by B (C-008, C-011): B is right on C-008 and partly right on C-011; both are raised below.

### Updated assessment

- C-001, X-001: BLOCKING. Task 19 "Depends on: Task 18" registers commands of Tasks 17, 20, 21 (plan:263-265); 20 and 21 depend on 19 (plan:276, 289). File order is also number order (every `## Task N` heading ascends, plan:27-354), so the defect shows under any order. Correct fix: Task 19 registers `outstanding` plus the `repair` wrapper; Tasks 20 and 21 each register their own command and extend the pin at `tests/asks/test_asks.py:747`.
- C-002: BLOCKING, A only. plan:237 defers the wrapper to Task 19; plan:265 defines only `outstanding`; spec:96, 145 require `repair` as a command.
- C-003: BLOCKING. `mirror_pending` occurs only in spec:215; the plan's time-budget words are all in Task 11 (plan:159-166), not Task 15 (plan:211). My R1 card said "Task 12"; the right task is 11. The fact stands.
- C-005: BLOCKING (up from my 55). Task 22's acceptance says `make verify-sync` passes (plan:313). That target diffs the style against `.claude/output-styles` (Makefile:322-328) and only `sync-dev` writes those copies (Makefile:163-165). plan:23 forbids touching `.claude/`. As written the check cannot pass.
- C-006: BLOCKING. Stays. B's "not proven to fail everywhere" is true, but the script's documented run form is `--no-project`, so the plan's step fails in the named launch path while the tests (inside the project) pass.
- C-007: MEDIUM (my R1 view, now with better grounds). plan:62 already requires `tests/engine -q` to pass and names `test_registry_modules.py`, so the pins at `test_registry_modules.py:56-59` and `test_callsite_static.py:101-111` force themselves. The `-C <root>` form is a real runtime point (`policy.py:24-30`: a tick runs in `/`), but Task 3 orders `policy.py` read first and `ASK_ROOT_GIT` sits there. No named check changes. Not Blocking.
- C-008: BLOCKING (moved from Medium). spec:256 sets a required rule: `asks answer` exits 3 only when damage hides the ask's `asked` line. Task 20 says only "3 failure" (plan:278), cites requirements sections 7.x and 10.1 but not 6.5, and its acceptance (plan:283-285) has no damage case. A required behaviour is absent in substance.
- C-009: MEDIUM. spec:268 says every package plus last. plan:20 keeps per-task tests and `make lint`, plus the whole-change gate. Partly present; nothing named rests on cadence.
- C-010: MEDIUM. The isolation sentence is at spec:268 and requirements:790, absent from the plan (no `tmp_path` or private-state text beyond plan:211, 217). Existing tests under `tests/asks` already use temporary state; no safety boundary is shown to break.
- C-011: MEDIUM (up from Note). plan:22 allows "a patch artifact", plan:23 says "Edit only src/superclaude/, tests/, docs/ and scripts/", plan:341-346 writes `./artifacts/...`. A reviewer can quote plan:23 (`refs/qa.md:52`, quoted-constraint-breach), but plan:22 and the package artifacts convention (SKILL:84) soften it. A real wording conflict, not a lost acceptance check.
- C-012: NOTE. Task 23 follows Task 19 in file order (plan:261, 315); spec:277 order is kept.
- C-013: NOTE. The read list at plan:356 is advisory; no check rests on `observe/questions.py`.
- C-014: NOTE. Policy objects run to `policy.py:70`; plan:55 says 22 to 36. Citation only.
- X-003: REJECT. Saved card B has no severity column; I cannot see the raw rows diff-analysis.md:46 mentions, and nothing on disk holds them. X-004: REJECT, since the card now cites source.md:277 (variant-3-original.md:57).

### New evidence

- A-001 premise is false. SKILL:89 numbers tasks in document order. SKILL:97 reads "Ignore MDTM fields (`depends-on`, ...) except `independent`". SKILL:115 reads "Default sequential in source order ... Unmarked = sequential. If overlap is obvious (`same file`), stay sequential". The R1 citations near 100 and 118 were off; the right lines are 97 and 115, and the claim holds. QG:37 checks `Depends on` only at plan validation (lower K only).
- Effect: every missing edge points backward in file order (17 needs 15, 10 and 20 need 8, 21 needs 20, 14 needs 11, 23 needs 19), so none can fail at run time. C-004, C-012, X-002 are NOTE. The Depends-on lines do not order the run; they stay as documentation and for any other reader. F4 in my card drops from Medium to Note.
- The same read leaves C-001 and C-002 untouched: they fail in file order too. A-001 does not touch X-001 or C-002.
- The only literal `independent` in the plan is prose at plan:291 ("independent human time to answer"), not a set marker. Risk is low; even a mistaken batch would stay sequential on "same file" (SKILL:115).
- The `-C` template rationale lives at `policy.py:24-30`; plan:62 names `test_registry_modules.py`. The script keeps its own `RefusedCommand` allowlist (`worktree_cleanup.py:134`), so C's option (a) (a CLI call) needs an allowlist entry too.
- Checked and dropped: Task 22 edits pragmatic.md lines 41-45 and 123-150, outside the `helper:begin/end` blocks (`pragmatic.md:36, 48`), so `pragmatic_helper.py --check` (Makefile:318) is not a new defect.

### Stance table

| ID | Winner | Confidence | Disposition and evidence |
|----|--------|-----------|---------------------------|
| S-001 | TIE | 55 | NOTE: layout is form only (variant-2-original.md:10-67) |
| S-002 | C | 60 | NOTE: Drift fits absent work, A's Necessary label fails plan:270 (sc-reflect taxonomy) |
| C-001 | TIE | 65 | BLOCKING: Task 19 registers commands of Tasks 20 and 21 that depend on it (plan:265, 276, 289; test_asks.py:748) |
| C-002 | A | 80 | BLOCKING: no task writes the `asks repair` command (spec:96, 145; plan:237, 265) |
| C-003 | TIE | 75 | BLOCKING: no budget check or `mirror_pending` in Task 15 (spec:215; plan:211) |
| C-004 | TIE | 75 | NOTE: executor runs file order and ignores depends-on (SKILL.md:89, 97, 115) |
| C-005 | C | 70 | BLOCKING: acceptance `make verify-sync` passes cannot hold without sync-dev (Makefile:322-328; plan:23, 313) |
| C-006 | C | 78 | BLOCKING: `--no-project` stdlib-only script cannot import `decision_store` (scripts/worktree_cleanup.py:32, 37-56; plan:224) |
| C-007 | C | 60 | MEDIUM: engine pins force themselves via plan:62, `-C <root>` form is the only unforced part (policy.py:24-30) |
| C-008 | B | 58 | BLOCKING: rule that damage must not block an answer is absent from Task 20 (spec:256; plan:278, 283-285) |
| C-009 | B | 55 | MEDIUM: per-package gate partly carried by per-task tests and lint (spec:268; plan:20) |
| C-010 | B | 60 | MEDIUM: isolation rule is in the design and requirements but not in the plan (spec:268; requirements:790) |
| C-011 | B | 55 | MEDIUM: plan:23 edit roots conflict with the package artifact, softened by plan:22 (plan:341, 346) |
| C-012 | TIE | 60 | NOTE: Task 23 follows Task 19 in file order (plan:261, 315; spec:277) |
| C-013 | TIE | 55 | NOTE: advisory read list, no check rests on it (plan:356) |
| C-014 | C | 80 | NOTE: Policy objects run to line 70, plan says 36 (asks/policy.py:51-70; plan:55) |
| X-001 | A | 80 | BLOCKING: a defect, not delivered work; C agrees, B wrong (plan:265, 276, 289) |
| X-002 | TIE | 65 | NOTE: A and C Medium beat B Blocking, all latent in file order (SKILL.md:115; spec:281) |
| X-003 | B | 65 | REJECT: saved card B has one grade per finding (reviewer-cards/reviewer-2-card.yaml:14-69) |
| X-004 | C | 85 | REJECT: card already cites source.md:277 (variant-3-original.md:57) |
| A-001 | C | 75 | NOTE: premise false, executor ignores depends-on and uses file order (SKILL.md:89, 97, 115) |
| A-002 | A | 60 | NOTE: fix the plan; spec lets WP5 run before WP4, plan phase order settles it (spec:275, 276, 281) |

### Variant B Advocate

## Round 2: Rebuttal by Variant B advocate

### Response to criticisms
- A and C are right about B's false delivery credit: a sentence promising registration does not supply implementations. Repair has only a store operation; the earlier registration checkpoint also demands the later answer and recommendation commands. I concede both blockers and withdraw those delivery credits (C-001, C-002, X-001). Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:237,265,270,278.
- A and C are right that B overgraded missing dependency declarations. They are also right that B cited a rule about two existing files to complain about a different, new command file. The executor already prevents obvious same-file parallel work; my proposed dependency line adds no runtime protection (C-004, X-002). Evidence: /home/coder/.claude/skills/sc-implement-protocol/SKILL.md:97,115.
- A and C's contradictory-grade allegation is unsupported by the saved card. It contains one `grade` per finding, all seven substantive findings say Blocking, and there is no severity column. The comparison alleges historical raw rows, but those rows are not supplied by the named card. My Round 1 correction stands; A now accepts it. This rejects the alleged inconsistency, not the need to correct B's actual grades (X-003). Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-2-original.md:10-67.
- I concede B's missing deviation-classification field and its incomplete code grounding; its coverage-first layout is useful form, not proof of delivery. C's retirement-launch check belongs in the merged repair. I do not repeat C's stronger claim that imports fail in every installed environment; no launch experiment established that. The remaining disputed grades are decided below, rather than defended by B's original confidence.

### Updated assessment
- Git lookup and test pins: MEDIUM, changed from my Round 1 Note. C's omitted-test blocker is wrong because the entire engine suite, including the registry test, is already required. But the new lookup's checkout-root form deserves an explicit instruction: the tick runs outside the checkout. This closes a real ambiguity, not a proven instruction to use a broken bare command, and changes no named gate (C-007). Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:55,62 and /home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/asks/policy.py:24-29.
- Answers during unrelated damage: BLOCKING. A now agrees. The design requires safely matched answers to continue; a generic failure exit does not carry that behavior. My original fix was too broad if it required the complete open set for every answer: require that set only for the no-code, single-open-question fallback (C-008). Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:256.
- Regression checks after each package: BLOCKING, retained. A and C correctly observe that a final full gate and per-task tests remain. They do not replace the required intermediate full gates. The omitted item is the full-suite and synchronization checkpoint after each design package, not the spelling of a command. Restoring it changes the required acceptance schedule; map package completions to task checkpoints, without pretending every task is a package (C-009). Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:268-278 versus /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:20.
- Test isolation: BLOCKING, retained. C agrees; A's point that existing tests use temporary data does not supply the missing instruction for new tests. The design expressly requires temporary worktrees, private state and no real approvals. This required safety item is absent in substance, even though no actual production write has been observed. I rely on the rubric's missing-required-item branch, not an invented incident (C-010). Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:268.
- Held patch versus edit scope: BLOCKING, retained. A's task-specific exception reading is understandable, and the general package-artifact convention explains intent, but neither is an explicit exception to the quoted global restriction. Producing the required artifact satisfies one acceptance check while breaching the stated scope. The executor's reviewer checklist can flag that exact breach; add the narrow output exception, not permission to edit the held contract (C-011). Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:22-23,341,346 and /home/coder/.claude/skills/sc-implement-protocol/refs/qa.md:49-52.
- Dashboard read list: NOTE, retained. C concedes no named check rests on it. The plan already requires mapping the shared view, proven identity joins, equal shared rows and unchanged observer behavior. Reading two more files is useful preparation, not evidence that the plan creates a second store or an incompatible row model (C-013). Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:356,361,363.

### New evidence
- The executor claim holds for this plan, with one qualification: source order is the default, not an unconditional rule for every input. It enumerates document order, ignores dependency metadata, and allows small explicitly independent batches only when files do not obviously overlap. It does not use dependency lines as a scheduling graph. Evidence: /home/coder/.claude/skills/sc-implement-protocol/SKILL.md:89,97,115.
- Missing earlier-task links therefore remain NOTE for dependency documentation, watcher ordering and shared-file ordering; the premise that dependency lines drive execution is REJECT (C-004, C-012, X-002, A-001). The recommendation task's phrase about independent human answer time is not a declaration of an independent task set. Registration still precedes the later implementations and still fails its own checkpoint. Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:265,270,291,315.
- Fix-target qualification: grouping four complete commands in one design component does not order early registration of unfinished commands. Fix their ownership and checkpoints in the plan. C is also right that the design names the retirement script as a store consumer and permits the repair and command packages in either order; clarify that launch boundary and package dependency in the design too, without changing the required commands (A-002). Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:91,96,275-281.
- No tests, launch experiments or real approvals were run. Historical raw severity rows were not supplied; the saved card is the verified evidence, and standalone retirement compatibility remains a source-grounded integration gap, not an observed universal import failure.

### Stance table
| ID | Winner | Confidence | Disposition and evidence |
|---|---|---|---|
| S-001 | TIE | 98 | NOTE Review layout alone changes no behavior: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-2-original.md:10,51. |
| S-002 | TIE | 94 | NOTE B lacks the requested deviation classification: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-2-original.md:11-18. |
| C-001 | A | 98 | BLOCKING Earlier registration check requires later command implementations: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:265,270,278,291. |
| C-002 | A | 97 | BLOCKING Repair wrapper creation has no owner or command check: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:237,242,265. |
| C-003 | B | 98 | BLOCKING Required per-source budget check and pending-copy reason are missing: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:215. |
| C-004 | TIE | 99 | NOTE Missing backward dependency links do not change source-order execution: /home/coder/.claude/skills/sc-implement-protocol/SKILL.md:115. |
| C-005 | TIE | 98 | BLOCKING Named generated-copy check lacks its regeneration step: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:306,313. |
| C-006 | C | 90 | BLOCKING Retirement adds package dependence without defining standalone launch support: /home/coder/workspaces/worktrees/IronClaude/issue-989/scripts/worktree_cleanup.py:32-56. |
| C-007 | A | 90 | MEDIUM Root-qualified lookup is underspecified, but the full engine gate already covers pins: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:55,62. |
| C-008 | B | 96 | BLOCKING Required permission to answer despite unrelated damage is missing: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:256. |
| C-009 | B | 94 | BLOCKING Full regression gates at package completion are required, not just at the end: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:268. |
| C-010 | B | 96 | BLOCKING Required temporary-state and synthetic-approval safety instruction is absent: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:268. |
| C-011 | B | 96 | BLOCKING Required package artifact conflicts with global allowed edit roots: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:23,341,346. |
| C-012 | TIE | 99 | NOTE Watcher task already follows command creation in file order: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:261,315. |
| C-013 | TIE | 94 | NOTE Extra reading is advisory; shared-row mapping and existing behavior are already checked: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:356,361,363. |
| C-014 | C | 99 | NOTE Policy reading range must reach the send policy's end: /home/coder/workspaces/worktrees/IronClaude/issue-989/src/superclaude/cli/asks/policy.py:51-70. |
| X-001 | A | 98 | BLOCKING Registration promise is not delivered work at its earlier checkpoint: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:265,270. |
| X-002 | TIE | 99 | NOTE All original grades overstate ordering risk under sequential same-file execution: /home/coder/.claude/skills/sc-implement-protocol/SKILL.md:115. |
| X-003 | B | 100 | REJECT Saved card has one grade per finding and no conflicting severity column: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-2-original.md:10-67. |
| X-004 | C | 99 | REJECT Saved card already contains the corrected design citation: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/reflect/pre-designSpec-20261217205647/adversarial/variant-3-original.md:57-58. |
| A-001 | TIE | 100 | REJECT Dependency-driven scheduling premise contradicts the executor: /home/coder/.claude/skills/sc-implement-protocol/SKILL.md:89,97,115. |
| A-002 | C | 92 | NOTE Fix plan checkpoints and clarify the design's repair-package ordering: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:275-281. |

### Variant C Advocate

## Round 2: Rebuttal by Variant C advocate

Short names: plan = `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md`; spec = `source.md` in the same folder; SKILL = `~/.claude/skills/sc-implement-protocol/SKILL.md`; qa = `~/.claude/skills/sc-implement-protocol/refs/qa.md`. Every line cited below was re-read this round.

### Response to criticisms

- C-007, "plan:62 already forces the pin edits" (A and B). Conceded for the pins. Task 3's acceptance says `uv run pytest tests/engine -q` "still passes, including `tests/engine/test_registry_modules.py`" (plan:62), and plan:23 allows edits under `tests/`. Any new git list literal in `asks/*.py` breaks `test_the_git_call_is_seen_here_and_is_the_only_one`, which pins exactly the relay.py and target.py calls (tests/engine/test_callsite_static.py:101-111). Adding a template to `ASK_GIT` breaks the equality at tests/engine/test_registry_modules.py:56-59. Both are inside `tests/engine`, so the executor cannot finish Task 3 without fixing them, and the QA reviewer checks that line. The missing file names are a Medium, not a missing required change. The `-C <root>` part is not forced by any gate, and the gates actually reward the wrong form (see New evidence). It is still a template choice the plan leaves open, not a wrong instruction, and the file the plan orders read first explains it (asks/policy.py:24-26). Final: MEDIUM, down from my Blocking.
- C-001 fix, "C's R3-1 fix gives Task 17 a forward Depends-on" (A). Conceded. R3-1 says "Task 17 registers `repair` (add Depends on Task 19)" (variant-3-original.md:19). Task 17 runs before Task 19 and `decision_commands.py` only exists from Task 19 (plan:265), so that fix fails. The right owner is A's Round 2 fix: Task 19 writes and registers `outstanding` and the `repair` wrapper (which calls Task 17's `repair()`), and Tasks 20 and 21 each register their own command and extend the pin at tests/asks/test_asks.py:747. The diagnosis stands; the winner on C-001 becomes TIE.
- C-006, "a launch outside the project proves an integration gap, not a failure everywhere" (B). Partly conceded: nothing was run. The grade stays. The script's own documented launch is `uv run --no-project python scripts/worktree_cleanup.py` (scripts/worktree_cleanup.py:32), its imports are standard library only (37-56), and the tests load it with `spec_from_file_location` inside the project environment (tests/worktree_cleanup/conftest.py:26-31). Plan:224 adds a package import and names no launch boundary and no check outside the project. A required command (`/sc:worktrees retire`) has no defined way to work in its documented form.
- C-011, my Round 1 Blocking (A). Conceded to MEDIUM. The same Constraints block that says "Edit only src/superclaude/, tests/, docs/ and scripts/" (plan:23) also says "only a patch artifact is prepared" (plan:22), and Task 25 names its path and its check (plan:341, 346). A reviewer can quote plan:23 under trigger B4 (qa:52), but it must ignore plan:22 to do so. A real wording conflict that can cost a QA round; no acceptance check or behaviour changes.
- C-013, "advisory read list" (A and B). Conceded to NOTE. plan:361 already requires shared rows to equal the view items; no named check rests on reading `observe/questions.py`.
- C-009 (A at Medium, B at Blocking). I hold MEDIUM against B. The final gate stays (plan:20); every regression a per-package gate would catch is still caught before the run ends. Correcting it changes when a failure is seen, not what must pass.
- C-010, "existing tests already use temporary state" (A). Not conceded. The only global isolation fixture redirects reflexion writes, nothing else (tests/conftest.py:106-114), and there is no `tests/asks/conftest.py`. The plan carries no isolation sentence (no "temporary worktree", "private state" or "real owner" text; the only "temporary" words are the temp-file swap at plan:211, 217). Task 15 calls `copy_mirror` from `AsksRelayModule.output` and looks up the real Coordinator checkout through `git worktree list` (plan:211), and Task 16 touches the retire script (plan:224). The design rule that keeps tests off real ledgers and owner approvals (spec:268) is absent in substance. BLOCKING.
- X-003, "the saved card has no severity column" (A and B). Conceded. variant-2-original.md:10-67 holds one grade per finding; the raw rows diff-analysis.md:46 mentions are not on disk. REJECT.
- A-001 citations (A). Conceded: my Round 1 lines 100 and 118 were wrong; the rules are at SKILL:97 and SKILL:115.

### Updated assessment

- Blocking set after this round: C-001 and X-001 (forward registration, plan:265, 276, 289), C-002 (no `repair` command, plan:237, 265; spec:96, 145), C-003 (no budget check or `mirror_pending`, spec:215; plan:211), C-005 (verify-sync without sync-dev, plan:23, 306, 313), C-006 (retire script launch boundary), C-008 (answer under unrelated damage: spec:256 says `asks answer` exits 3 "only when the damage hides the ask's `asked` line", plan:278 says only "3 failure" and its checks at plan:283-285 hold no damage case), C-010 (test isolation).
- Medium: C-007 (pins forced, `-C` form unforced), C-009 (per-package gate), C-011 (edit-scope wording).
- Note: C-004, C-012, X-002 (ordering is latent), C-013, C-014, S-001, S-002, A-002. Reject: X-003, X-004, A-001's premise.
- Winner rule I apply: when only one card raised a real defect, that card wins even if it over-graded, because silence denies the defect (C-007 to C, C-009 and C-011 to B). When the correct grade is Note and the rest stayed silent, TIE (C-013).

### New evidence

- C-007, the tests push toward the wrong template. The static check accepts a git literal in `asks/*.py` only if it fits `GIT` (tests/engine/test_callsite_static.py:61-62), and `GIT` is bound to `ask_module.ASK_READ_GIT` alone (tests/engine/test_callsite_inventory.py:38), the bare template `("remote", "get-url", "origin")` (asks/policy.py:23). So the path that turns `tests/engine` green with the fewest edits is a bare `("worktree", "list", "--porcelain")` added to `ASK_READ_GIT`, plus one edit to the two-call pin at test_callsite_static.py:108-111. The correct `-C <root>` form also needs `GIT` at test_callsite_inventory.py:38 widened. The tick runs in `/` (asks/policy.py:24-26), and the tick-side git read already uses the `-C` form (`ASK_ROOT_GIT`, asks/policy.py:27-30; composed at asks/module.py:216-218). A bare lookup in the tick would fail, and Task 15 then "copy[s] nothing and record[s] the reason token" (plan:211): it fails safe, so no data is lost, but the roll-up never runs in production while every plan test passes. That is why the fix must name the `-C <root>` form and the test_callsite_inventory.py:38 edit, and why I keep this a strong Medium rather than a Note.
- SKILL check (question 3). The claim holds for this plan, with B's qualification. SKILL:89 numbers tasks in document order ("Mix in document order → T1..TN"). SKILL:97: "Ignore MDTM fields (`depends-on`, ...) except `independent`." SKILL:115: "Default sequential in source order. Parallel only when the source marks a set independent ... and set size ≤ 3. Unmarked = sequential. If overlap is obvious (`same file`), stay sequential." The plan marks no set; the word at plan:291 ("independent human time to answer") is prose inside Task 21, not a set marker, and Tasks 20 and 21 share `decision_commands.py`, so even a misread batch stays sequential. Every `## Task N` heading ascends in the file (plan:261, 274, 287, 302, 315, 326, 337, 352 checked).
- What that means. C-004 and X-002: every missing edge points backwards in file order (17 needs 15, 10 and 20 need 8, 21 needs 15 and 20, 14 needs 11), so no task can run before its input: NOTE. C-012: Task 23 has no Depends-on line (plan:315-317) but sits after Task 19 (plan:261): NOTE. A-001: the premise that Depends-on lines drive the run is false: REJECT. It does not soften C-001 or C-002: Task 19 still runs before Tasks 20 and 21 in file order and its check at plan:270 needs their commands.
- A-002. Fix the plan. Add a design note too, because the design groups all four commands in WP5 (spec:96, 276) and puts the retire copy in package code, `decision_store.py` (spec:91), without saying how the standard-library retire script reaches it, the root of C-006.

### Stance table

| ID | Winner | Confidence | Disposition and evidence |
|---|---|---|---|
| S-001 | TIE | 60 | NOTE: card layout is form only, variant-2-original.md:10-67 |
| S-002 | C | 60 | NOTE: Drift fits absent work; A's Necessary label fails the check at plan:270 |
| C-001 | TIE | 75 | BLOCKING: Task 19 registers commands of Tasks 20 and 21 that come after it, plan:265, 270, 276, 289 |
| C-002 | A | 85 | BLOCKING: no task writes the `asks repair` command, spec:96, 145 vs plan:237, 265 |
| C-003 | TIE | 80 | BLOCKING: no per-source time check or `mirror_pending` in Task 15, spec:215 vs plan:211 |
| C-004 | TIE | 80 | NOTE: every missing edge points backwards in file order and the executor ignores depends-on, SKILL.md:97, 115 |
| C-005 | TIE | 85 | BLOCKING: `make verify-sync` must pass without a `make sync-dev` step, plan:23, 306, 313 |
| C-006 | C | 80 | BLOCKING: documented `--no-project` launch with stdlib-only imports, scripts/worktree_cleanup.py:32, 37-56 vs plan:224 |
| C-007 | C | 70 | MEDIUM: pins forced by plan:62; `-C <root>` unforced and tests reward bare form, tests/engine/test_callsite_inventory.py:38 |
| C-008 | B | 80 | BLOCKING: answer-under-damage rule absent from Task 20 and its checks, spec:256 vs plan:278, 283-285 |
| C-009 | B | 60 | MEDIUM: final gate still catches every regression, only timing changes, plan:20 vs spec:268 |
| C-010 | B | 65 | BLOCKING: isolation rule absent and no global asks-state fixture, spec:268; tests/conftest.py:106-114 |
| C-011 | B | 60 | MEDIUM: plan:23 edit roots clash with the artifact plan:22 itself allows, plan:22-23, 341, 346 |
| C-012 | TIE | 75 | NOTE: Task 23 lacks Depends-on but follows Task 19 in file order, plan:261, 315 |
| C-013 | TIE | 60 | NOTE: advisory read list; shared-row equality already checked, plan:356, 361 |
| C-014 | C | 90 | NOTE: Policy objects run to line 70, not 36, src/superclaude/cli/asks/policy.py:51-70 vs plan:55 |
| X-001 | TIE | 80 | BLOCKING: a defect, not delivered work; A and C right, B wrong, plan:265, 270 |
| X-002 | TIE | 75 | NOTE: all three grades overstate a latent ordering gap, SKILL.md:115 |
| X-003 | B | 70 | REJECT: saved card B has one grade per finding, variant-2-original.md:10-67 |
| X-004 | C | 85 | REJECT: card already cites the right line, variant-3-original.md:57 |
| A-001 | C | 75 | REJECT: executor ignores depends-on and runs in file order; only C marked it unchecked, SKILL.md:97, 115; variant-3-original.md:81 |
| A-002 | TIE | 65 | NOTE: fix the plan, add a design note on WP5 grouping and the retire copy, spec:91, 96, 276 |

## Round 2.5: Invariant Probe

See `invariant-probe.md` (18 findings: 6 ADDRESSED, 12 UNADDRESSED of which 2 HIGH).

## Round 3: Final Arguments

### Variant A Final Position

## Round 3: Final position of Variant A advocate

Short names: plan = `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md`; script = `scripts/worktree_cleanup.py`. I re-read the plan, the spec, the requirements (lines 190-193, 410-416, 454-455, 522) and the cited code before each row. The probe's evidence held for all 12 rows; one extra fact I found is in INV-003 (the script is also launched by cron `prune`).

### Closures

| INV | CLOSES | Disposition | Rule or fix |
|---|---|---|---|
| INV-001 | YES | FOLD C-001 | Confirmed: `tests/asks/test_asks.py:751-760` pins the real `asks --help` list at three names, apart from the pin at :747-748. Every task that registers a command (19: outstanding, repair, retire-copy; 20: answer; 21: decided) edits both pins and the table in `docs/user-guide/cli-groups.md:129-136` in the same task, and Tasks 20 and 21 add `tests/asks/test_asks.py` to their acceptance command so the break shows there and not at the final `make test`. |
| INV-002 | YES | FOLD C-006 | True once the INV-003 pick adds `asks retire-copy`. Task 19 (it creates `decision_commands.py`, so Task 16 cannot) registers it and says in its text that it is a Necessary addition to the four commands of design section 3; the final pin list is eight names (relay, retire-net, net-status, outstanding, answer, decided, repair, retire-copy). |
| INV-003 | YES | FOLD C-006 | Pick (a), fail closed. The installed CLI is already the only ledger writer (tick, answer), so (a) keeps the one-writer rule; (b) would copy the flock and the hash-name rule into a second place. Task 16: one new branch in `Runner.check_allowed` (script:427-454) allowing only `superclaude asks retire-copy <absolute worktree path> [--annotate]`. Before a removal the script checks with the standard library whether `<worktree>/.dev/decisions/` holds any `.jsonl`; if none it calls nothing (unchanged path). Otherwise it runs the command (found with `shutil.which`) and refuses the removal unless exit 0 plus the stdout line `retire-copy: ok`; a missing binary, an unknown command (click also exits 2) or any other output refuses with reason `ledger_cli_unavailable`, so an old CLI blocks a retire but loses nothing. Check outside the project: a test in `tests/worktree_cleanup` runs `sys.executable -I -S scripts/worktree_cleanup.py --help` with cwd in `tmp_path` and no PYTHONPATH (no site-packages, so a package import fails), then a small driver in the same flags loads the script and runs the hook against a fake `superclaude` on PATH for five cases: ok, mirror differs, unknown command, missing binary, no ledger folder (no call made). |
| INV-004 | YES | FOLD C-006 | Confirmed: `_apply_removal` (script:4843) is called by `prune --apply` (:4962) and by `retire` (:5094). Put the hook once, inside `_apply_removal`, after the repo lock and before `remove_worktree` (:4862): the pre-removal `retire-copy` check refuses with status failed; `retire-copy --annotate` (appends `source_retired`, reading the open asks from the equal mirror) runs only after a successful removal, so a kept worktree never has its open asks hidden. Tests: one for `retire --apply` and one for `prune --apply`, each with an unequal mirror, both keep the worktree. |
| INV-005 | YES | BLOCKING | Confirmed: requirements line 455 limits the chat closer to the owner's record in the coordinator's own transcript, and Task 20 (plan:278) takes `--transcript <path>` with no such check, so a worker transcript would close an ask. Task 20 must, before reading the record: (1) resolve `coordinator_checkout` and exit 2 unless it is the checkout the command runs in; (2) require the transcript to be a regular, non-symlink `.jsonl` file whose resolved parent folder name is in `coord_standing.evidence.project_folder_names(<that checkout path>)` under `default_projects_dir()` (no production option to change that folder; tests patch the function); else exit 2 `not_coordinator_transcript` and write nothing. Acceptance adds three cases: worker-worktree transcript with `--channel chat` exits 2 and writes nothing; a symlink into the Coordinator folder is refused; a Coordinator-folder transcript with a valid record answers. The token goes in Task 20's list and in `docs/reference/decision-ledger.md`; requirements 8.1 needs the same one-word addition. |
| INV-006 | YES | FOLD C-003 | One reason slot needs one order. Task 12 fixes it in `module.py`: the four relay tokens keep their order and win (`run_mismatch`, `send_failed`, `coverage_unknown`, `send_deferred`), then `ledger_unwritten`, `mirror_diverged`, `coordinator_checkout_missing`, `coordinator_checkout_ambiguous`, the stopped-forward-read token, `mirror_pending`; and `payload["ledger_reasons"]` lists every ledger token present so none is hidden. Tasks 12 and 15 each add a test with a relay and a ledger token set together that asserts the order and the list. |
| INV-007 | YES | FOLD C-010 | Confirmed: `tests/asks/test_module_relay.py:100, 124, 137, 168` assert `(True, None)` with `root=env.tmp`, which is not a git checkout. Task 12 extends the existing `env` fixture (:31) with a monkeypatch that makes `coordinator_checkout` and `registered_sources` return a healthy Coordinator checkout under `tmp_path`, so every existing reason assertion stays as written; the ledger-failure tests override it. No rule about tokens never overriding relay results is needed (INV-006 covers order). |
| INV-008 | YES | FOLD C-005 | Confirmed: `make verify-sync` reports MISSING for `.claude/output-styles` copies (Makefile:322-328), and only `sync-dev` writes them (:163-166), so any fresh worktree fails it. Everywhere the plan or a gate says `make verify-sync` (plan:20, 306, 313, 330 and every per-package gate of C-009) it reads `make sync-dev && make verify-sync`; `.claude/` stays unedited by hand and unstaged (plan:23). |
| INV-011 | YES | NOTE | Confirmed: the split is by `_STYLE_LEADS` (`tests/commands/test_sweep_command.py:40-47`); "line 73" is only a helper docstring. Task 22 names the real edits: a fifth key for `"  - Decision-view exception. "`, the line count in `test_style_rule_is_one_bullet_with_four_sub_bullets` from 5 to 6, and one more `"  - "` in its prefix list. The acceptance check already fails if the sub-bullet is reverted, so this is wording. |
| INV-012 | YES | REJECT | Not a plan defect: U-007 is Variant B's statement that its eight dropped spans are all delivered by the plan (variant-2-original.md:9-12), so it claims no gap. The verdict lists it as "no defect claimed; not re-checked by the debate". |
| INV-014 | YES | NOTE | Confirmed: `locked()` makes the lock's parent folder under the process umask (`engine/state.py:45-46`). Task 2 says: create the leaf folder first with `mkdir(mode=0o700)` (or enter `private_umask` before `locked`), then lock. Its own mode test (new folders 0700) already catches the wrong order. |
| INV-015 | YES | FOLD C-003 | Real but bounded: one copy reads a whole source (up to 64 MiB), then writes a temporary file and `os.replace`; a kill leaves the old mirror. Task 15 requires at least 5 seconds (the NFR-006 figure) of remaining time before starting any source and otherwise skips it with `mirror_pending`; a skip loses nothing. |

### Remaining disagreements

- INV-003 rests on `superclaude` being on the PATH of the cron login shell (`bash -lc`, automation test line 60); I could not run that. The fail-closed refusal covers a miss, but B or C may prefer option (b) for a script that never needs the CLI.
- INV-005: I grade it a separate BLOCKING item, not part of C-008, because C-008 is about damage and this is about authority; folding would hide it from the verdict list.
- INV-004: I fold it into C-006 rather than grade it new, because requirements D3 (line 191) already accepts losing one tick of events on a removal without retire; the shared `_apply_removal` makes the fix free.
- INV-012: the eight U-007 spans were never listed on disk, so "REJECT" rests on Variant B's own statement, not on a re-check.

### Variant B Final Position

## Round 3: Final position of Variant B advocate

### Closures

| INV | CLOSES | Disposition | Rule or fix |
|---|---|---|---|
| INV-001 | YES | FOLD C-001 (registration) | At each registration step, update both exact command-list assertions and the user-guide command table, and run the whole asks test suite, not only the new command's tests. Task 19 owns outstanding plus the repair wrapper; Tasks 20 and 21 register their own commands without requiring future commands early. |
| INV-002 | YES | FOLD C-006 (retirement boundary) | With the command-based fix below, explicitly add the proposed retire-copy helper as the fifth new asks subcommand, giving eight total after completion; Task 16 owns its early registration, both list assertions and the guide entry. Add its exact invocation to the cleanup script's allowed commands; this does not enlarge Task 3's separate allowance of exactly one new git template. |
| INV-003 | YES | FOLD C-006 (retirement boundary) | Choose the command-based fix: Task 16 supplies the proposed retire-copy subcommand through the script's exact command allowlist and requires a matching installed CLI before ledger-aware removal, keeping locking, mirror naming and all annotations in the single package writer rather than copying them into the script. Add an acceptance test launching the actual script by absolute path with uv's no-project mode from an empty directory outside the checkout, with checkout import paths and its virtual environment excluded and an isolated matching CLI installed; exercise equal and unequal mirrors plus absent or older CLI builds, which must keep the worktree with a clear failure rather than report success. |
| INV-004 | YES | FOLD C-006 (retirement boundary) | Put the final copy and equality refusal in the shared removal path used by both retire and prune, including retire with a stated reason, and append retirement annotations only after confirmed removal through the shared writer. Test both applying verbs, failed removal, divergence, no ledger, and dry runs that write no ledger events. |
| INV-005 | YES | BLOCKING | Task 20 must independently resolve the invoking coordinator's project, checkout, session and canonical transcript from local session evidence, then require both the supplied transcript's resolved path and the cited record's session identity to match that conversation; a user-role record, supplied path or correct question code alone is insufficient. Add a paired test with identical valid answer text, bound code and question hash in coordinator and worker transcripts: coordinator evidence succeeds, worker or foreign-session evidence exits 2 without any append for answer, withdrawal and correction, and missing or ambiguous independent identity evidence exits 3 without writing. |
| INV-006 | YES | FOLD C-003 (budget and status reporting) | Keep hard-failure returns; otherwise choose the primary reason in this order: unwritten ledger, existing relay reasons in their current order, diverged mirror, missing or ambiguous Coordinator checkout, ledger lock timeout, pending mirror, reader behind. Retain every simultaneous reason as bounded tokens in the output payload, including lock timeout beneath unwritten ledger, and test mixed failures so the required unwritten-ledger reason is primary and pending copies cannot vanish from reporting. |
| INV-007 | YES | FOLD C-010 (test isolation) | Extend the existing module fixture, not only new tests: provide temporary registered checkout roots, a healthy temporary Coordinator source and a fake root-qualified git lookup, with every writable directory private and temporary. Keep the old relay assertions on that healthy baseline, then add explicit missing-checkout and simultaneous ledger/relay failure cases under the priority rule above rather than hiding ledger faults to preserve old expectations. |
| INV-008 | YES | FOLD C-005 (generated-copy checks) | Make source-to-development-copy regeneration a prerequisite of every synchronization gate, including the initial baseline, each restored package checkpoint and Task 22, not a late style-only step. Permit regeneration but not hand edits or staging of generated copies, and record the observed baseline absence separately from changes introduced by the plan. |
| INV-011 | YES | MEDIUM | Task 22 must add a fifth entry to the style test's heading map, assert exactly five separately extracted sub-bullets, and check the decision exception only in its own extracted part. Changing the helper's descriptive string at the cited line cannot do that; test that removing or renaming the fifth heading fails. |
| INV-012 | YES | REJECT | Rechecking all eight spans finds their substance in the plan: precedence in Constraints, five design constraints in Constraints plus Tasks 1 and 2, reader problem fields in Tasks 1 and 3, and missing-time reasons in Task 7. Mark them delivered extraction corrections; unique contributions are supplemental to the 22 convergence points, so 30 listed differences do not require 30 separate votes or eight new implementation findings. |
| INV-014 | YES | NOTE | Task 2 already requires and tests private folder and file modes, so state explicitly that the private-creation scope begins before acquiring the sidecar lock, whose helper can create its parent directory. Exercise that existing mode check from an absent directory under caller umask 0022; this clarifies the order without changing the required privacy behavior or its acceptance result. |
| INV-015 | YES | FOLD C-003 (bounded mirror work) | Task 15 must pass the remaining deadline into copying, limit lock waits to the remaining time, and check time between bounded read, comparison and write chunks and before replacing the mirror; exhaustion keeps the old mirror and reports pending work for retry. Add a near-cap source and a controlled-clock test that expires during one copy, not just between sources, and verify no partial mirror becomes visible. |

### Remaining disagreements

CLOSES means the stated rule or plan edit closes the gap, not that implementation or verification has already happened. The transcript-authority check is one new blocker; retirement integration and bounded-copy reporting strengthen existing blockers rather than create duplicate findings.

The opposing advocates were right that promising registration does not implement a command and that in-project imports do not prove standalone execution. I now choose the command-based retirement boundary, with a tested matching installation, rather than leave two alternatives unresolved.

The probe overstates the convergence-count problem: the eight supplemental contributions are not eight extra convergence votes, and their extracted constraints are present. The folder-creation order is a clarification of an existing mode requirement and check, while the style parser needs a real Medium correction, not a docstring change.

No code, plan, specification or requirements were changed, and no tests or standalone launch trials were run. The outside-project check and the 5-second performance check remain implementation acceptance work; checking between chunks does not prove a hard time limit against an operating-system disk call that stalls.

### Variant C Final Position

## Round 3: Final position of Variant C advocate

Short names as in the probe: plan, spec (`source.md`), req (`merged-requirements.md`), script = `scripts/worktree_cleanup.py`. Re-read this round: plan Tasks 2, 3, 12, 15, 16, 19 to 22; spec:79, 91, 96, 143, 169, 215, 256, 268; req:190-193, 414-416, 455, 522; script:32, 37-56, 125-135, 427-455, 4843-4870, 4943-4968, 5094; tests/asks/test_asks.py:747-760; tests/asks/test_module_relay.py:71-76; src/superclaude/cli/asks/module.py:60-67, 128-146; src/superclaude/cli/engine/state.py:33-46; Makefile:110, 159-166, 322-330; tests/commands/test_sweep_command.py:38-47, 72-85; docs/user-guide/cli-groups.md:129-136.

Commands run (read-only): in this session `VIRTUAL_ENV` is the checkout's `.venv`, so `uv run --no-project python` imports the checkout's `superclaude` (6.4.1). From `/tmp` with `VIRTUAL_ENV` unset, `uv run --no-project python` cannot import `superclaude` and `which superclaude` is `/usr/local/bin/superclaude`, version 6.1.0. `env -u VIRTUAL_ENV uv run --project <checkout> --no-sync superclaude --version` from `/tmp` prints 6.4.1. Importing `superclaude.cli.engine.state` with `src/` on `sys.path` fails on `click` (`cli/__init__.py:13` imports `main`). A live transcript record carries `"cwd"` and `"sessionId"`. `.claude/output-styles` is absent in this worktree.

### Closures

| INV | CLOSES | Disposition | Rule or fix |
|---|---|---|---|
| INV-001 | YES | FOLD (C-001) | The C-001 fix names both pins, `tests/asks/test_asks.py:747-748` (group set) and `:751-760` (help list), adds `tests/asks/test_asks.py` to the acceptance commands of Tasks 17/19, 20 and 21 at the step that registers each command, and edits the `superclaude asks` table in `docs/user-guide/cli-groups.md:131-136` to list the new commands. |
| INV-002 | YES | FOLD (C-006) | The C-006 fix names the fifth subcommand `asks retire-copy <worktree>` (registered by Task 16, not Task 19), adds it to both pins of INV-001 and the user-guide table, adds one `uv` entry to the script's `check_allowed` (script:427-455), and records a design note that amends spec:96 from four to five subcommands. |
| INV-003 | YES | FOLD (C-006) | Third option: the script calls `uv run --project <Path(__file__).resolve().parents[1]> --no-sync superclaude asks retire-copy <worktree>` through its allowlist (the same self-location `default_landed_paths` already uses), so the CLI is always the script's own checkout, never the 6.1.0 on PATH; any nonzero exit, including "No such command", refuses the retire and removes nothing. Option (b) is rejected because spec:79 rule 1 names retire as a caller of `decision_store.append`; an in-script `sys.path` import is rejected because it fails on `click`. Check: a subprocess test that runs `uv run --no-project python <abs>/scripts/worktree_cleanup.py` from `tmp_path` with `VIRTUAL_ENV` unset and `.venv/bin` off `PATH`, plus a fake-runner test that a nonzero `retire-copy` exit leaves the worktree in place. |
| INV-004 | YES | MEDIUM | Confirmed: `prune --apply` (script:4962) and `retire` (script:5094) both go through `_apply_removal` -> `remove_worktree`. Task 16 puts the `retire-copy` call and the refusal inside `_apply_removal` before `remove_worktree`, so both verbs get them, and adds a `prune --apply` test. Medium, not Blocking: req:192 already accepts "a worktree removed without retire loses at most the events of one tick". |
| INV-005 | YES | BLOCKING | Task 20 checks that the transcript is the coordinator's own: the named record's `cwd` must resolve to the checkout returned by `coordinator_checkout()` (Task 3), the command must run in that checkout, and the record's `sessionId` must equal the transcript file name; otherwise exit 2 `not_coordinator_transcript` and write nothing. Acceptance adds a worker-session fixture (`cwd` = a worker worktree, a bound code, owner-looking text) passed with `--channel chat` that exits 2 and leaves every source byte-identical. Blocking: req:455 makes this the evidence rule of the only chat closer, and without it worker words close an ask. The new token needs a line in req 8.1 (req:522). |
| INV-006 | YES | FOLD (C-003) | Task 12 states one order: `reason` keeps today's relay order (module.py:134-141) and takes the first ledger token only when no relay reason is set, in the order `ledger_unwritten`, `lock_timeout`, `coordinator_checkout_missing`/`_ambiguous`, `mirror_diverged`, `mirror_pending`, the stopped-forward-read token; every ledger token also goes in a `ledger_reasons` list in the module payload so none is hidden. |
| INV-007 | YES | FOLD (C-010) | The C-010 fix covers existing tests: `tests/asks/test_module_relay.py` gets a fake git answer for the `worktree list` template (no Coordinator checkout), and the INV-006 order keeps the existing `(ok, reason)` assertions unchanged; Task 12's acceptance adds `tests/asks/test_module_relay.py` unchanged-pass as a named check. |
| INV-008 | YES | FOLD (C-005) | The C-005 fix applies to every gate: each step that runs `make verify-sync` (plan:20, 306, 313, 330, and any C-009 per-package gate) runs `make sync-dev` first. The pre-existing failure is local gitignored state (`.claude/output-styles` missing, Makefile:322-327), which `sync-dev` creates (Makefile:163-165). |
| INV-011 | YES | NOTE | Task 22 names the real helper: add a fifth key `"decision": "  - Decision-view exception. "` to `_STYLE_LEADS` (test_sweep_command.py:42-47) and assert the `scope` part does not contain `Decision-view`; line 73 is only a docstring. |
| INV-012 | YES | NOTE | Card B claims all eight spans are delivered (variant-2-original.md:9) and claims no defect; the merged verdict records U-007 as not voted and its eight spans as unchecked, for the fix pass to re-read. |
| INV-014 | YES | NOTE | Task 2 states the order: enter `private_umask` before `locked(...)`, because `locked` creates the lock folder with `mkdir(parents=True)` under the process umask (engine/state.py:45-46). The existing mode test already catches the wrong order. |
| INV-015 | YES | FOLD (C-003) | The C-003 fix copies a source only when the remaining module time is at least a fixed reserve (stated in Task 15, for example 10 s of the 45 s budget); otherwise it records `mirror_pending` and leaves the source for the next tick, so one source near `MAX_SOURCE_BYTES` cannot start late. |

### Remaining disagreements

- INV-003 evidence. The probe says the installed `superclaude` differs from the checkout under `uv run --no-project`. That holds only when no virtual environment is active: in this session `VIRTUAL_ENV` points at the checkout's `.venv` and the checkout's code is used. In a clean shell the package does not import and PATH gives 6.1.0. The skew is real but depends on the shell, which is why the fix pins the checkout instead of trusting PATH.
- INV-004 grade. I hold MEDIUM against any Blocking grade: req:192 accepts one tick of loss for removal without retire, and `remove_worktree` saves untracked `.dev/` files to the evidence repo first. The shared path is still the right place for the hook.
- INV-005 scope. The fix adds a refusal token that req 8.1 does not list. The requirements file wins on behavior, so the fix pass needs a one-line requirements note, not only a plan edit.
- INV-002 against the probe's MEDIUM. Folding it into C-006 is enough, because the C-006 fix already defines the subcommand; a separate finding would count one defect twice.

## Scoring Matrix

Disposition = the word at least 2 of 3 advocates gave in Round 2; confidence = mean of those advocates' confidence; evidence = the first agreeing advocate's evidence.

| Diff Point | Level | Disposition | Confidence | Evidence Summary |
|---|---|---|---|---|
| A-001 | L2 | REJECT | 87% | REJECT Dependency-driven scheduling premise contradicts the executor: /home/coder/.claude/skills/sc-implement-protocol/SKILL.md:89,97,115. |
| A-002 | L2 | NOTE | 72% | NOTE: fix the plan; spec lets WP5 run before WP4, plan phase order settles it (spec:275, 276, 281) |
| C-001 | L2 | BLOCKING | 79% | BLOCKING: Task 19 registers commands of Tasks 20 and 21 that depend on it (plan:265, 276, 289; test_asks.py:748) |
| C-002 | L2 | BLOCKING | 87% | BLOCKING: no task writes the `asks repair` command (spec:96, 145; plan:237, 265) |
| C-003 | L3 | BLOCKING | 84% | BLOCKING: no budget check or `mirror_pending` in Task 15 (spec:215; plan:211) |
| C-004 | L2 | NOTE | 84% | NOTE: executor runs file order and ignores depends-on (SKILL.md:89, 97, 115) |
| C-005 | L2 | BLOCKING | 84% | BLOCKING: acceptance `make verify-sync` passes cannot hold without sync-dev (Makefile:322-328; plan:23, 313) |
| C-006 | L2 | BLOCKING | 82% | BLOCKING: `--no-project` stdlib-only script cannot import `decision_store` (scripts/worktree_cleanup.py:32, 37-56; plan:224) |
| C-007 | L3 | MEDIUM | 73% | MEDIUM: engine pins force themselves via plan:62, `-C <root>` form is the only unforced part (policy.py:24-30) |
| C-008 | L3 | BLOCKING | 78% | BLOCKING: rule that damage must not block an answer is absent from Task 20 (spec:256; plan:278, 283-285) |
| C-009 | L2 | MEDIUM | 57% | MEDIUM: per-package gate partly carried by per-task tests and lint (spec:268; plan:20) |
| C-010 | L3 | BLOCKING | 80% | BLOCKING Required temporary-state and synthetic-approval safety instruction is absent: /home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:268. |
| C-011 | L2 | MEDIUM | 57% | MEDIUM: plan:23 edit roots conflict with the package artifact, softened by plan:22 (plan:341, 346) |
| C-012 | L2 | NOTE | 78% | NOTE: Task 23 follows Task 19 in file order (plan:261, 315; spec:277) |
| C-013 | L2 | NOTE | 69% | NOTE: advisory read list, no check rests on it (plan:356) |
| C-014 | L1 | NOTE | 89% | NOTE: Policy objects run to line 70, plan says 36 (asks/policy.py:51-70; plan:55) |
| S-001 | L2 | NOTE | 71% | NOTE: layout is form only (variant-2-original.md:10-67) |
| S-002 | L1 | NOTE | 71% | NOTE: Drift fits absent work, A's Necessary label fails plan:270 (sc-reflect taxonomy) |
| X-001 | L2 | BLOCKING | 86% | BLOCKING: a defect, not delivered work; C agrees, B wrong (plan:265, 276, 289) |
| X-002 | L2 | NOTE | 79% | NOTE: A and C Medium beat B Blocking, all latent in file order (SKILL.md:115; spec:281) |
| X-003 | L1 | REJECT | 78% | REJECT: saved card B has one grade per finding (reviewer-cards/reviewer-2-card.yaml:14-69) |
| X-004 | L1 | REJECT | 89% | REJECT: card already cites source.md:277 (variant-3-original.md:57) |

## Convergence Assessment

- Points resolved: 22 of 22
- Alignment: 1.000
- Threshold: 0.80
- Status: CONVERGED on diff points; the invariant gate was released after Round 3
- Round 1 convergence 0.955, Round 2 convergence 1.000
- Unresolved points: none

