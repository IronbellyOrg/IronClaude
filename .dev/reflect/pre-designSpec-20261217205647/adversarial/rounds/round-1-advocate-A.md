# Round 1: Advocate for Variant A (analyzer persona)

Short names: plan = `/home/coder/workspaces/worktrees/IronClaude/issue-989/.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md`; spec = `.../TASK-WF-designSpec-20261217-204916/source.md` (same folder); SKILL = `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md`; QG = `/home/coder/.claude/skills/sc-workflow-protocol/refs/quality-gates.md`. Every line cited below was re-read this round.

## Position summary
- A wins C-002 (the only card that saw it) and X-001 (with C). It ties where B or C raised the same fact at the same grade.
- A is not the best card. C found three code facts only a code read gives (C-005, C-006, C-007). A did not read plan Tasks 1-6 or 24-26 (variant-1-original.md:78).
- New evidence that moves several points down: `/sc:implement` numbers tasks in document order and has no rule that reads `Depends on` (SKILL.md:89, 97; a search for "depend" in that skill finds only impact-count rows). QG:37 allows `Depends on` to name only a lower task. So the missing-dependency findings (C-004, C-012, X-002) are latent, and the forward reference in Task 19 is not (Tasks 20 and 21 come after it in any order).
- My disposition for the merged verdict: Blocking for C-001, C-002, C-003, C-005, C-006, X-001. Medium for C-007 to C-010. Note for the rest.

## Steelman of Variant B
B is the only card that works from the coverage matrix: 38 unmatched rows, 33 shown delivered with a named task, 5 shown as gaps, plus eight dropped spans. Its confidence (0.92) rests on a real read of the Makefile. ACCEPTANCE-01 is correct and checked against Makefile:322-330. INF-065 matches A's F3 (spec:215, plan:211). INF-098 and INF-099 quote real design sentences (spec:268) that no plan line carries. INF-091 quotes a real rule (spec:256) that Task 20 (plan:278) never states. Reading INF-019 as delivered is defensible at the level of text coverage: the sentence "register ... on the existing `asks_group`" is in plan:265.

## Steelman of Variant C
C read the most code (20+ real files) and found what plan text alone cannot show. `scripts/worktree_cleanup.py:32` runs under `uv run --no-project` and its imports (37-56) are standard library only, so Task 16 (plan:224) cannot call `decision_store.retire_copy` as written. `tests/engine/test_callsite_static.py:101-111` pins the git calls to relay.py and target.py. `tests/engine/test_registry_modules.py:56-59` pins the git allowlist to two templates. `asks/policy.py:24-26` says a tick runs in `/`, so the template needs `-C <root>`. C also labels every item Drift, which matches the taxonomy for absent work (SKILL 1078-1086 of sc-reflect-protocol).

## Strengths claimed
- Evidence quality. F1-F4 cite lines that hold: plan:265/276/289 (forward reference), plan:237 and 265 with spec:96, 145 (repair wrapper), spec:215 (budget check), plan:144 (Task 10).
- F2 is unique. Task 17 builds only `repair()` (plan:237), Task 19 defines only `outstanding` (plan:265), Tasks 20 and 21 add `answer` and `decided` (plan:278, 291). Nobody creates the `repair` command that spec:96 and 145 require.
- F1 names a second effect nobody else names: the "updated command-list test" (plan:265, 270) cannot be correct when Task 19 runs. `tests/asks/test_asks.py:747-748` pins the exact set.
- Grades follow the rule: three Blocking findings each change a required item or an acceptance check; F4 was not over-graded to Blocking as B did.

## Weaknesses identified in B and C
- B marks INF-019 and INF-106 delivered. Plan:265 depends only on Task 18 yet registers Task 20 and 21 commands (plan:276, 289 depend on 19). Task 17 builds a function, not a command (plan:237). A coverage read that never checks order misses both.
- B's INF-115 cites spec:281, but that rule is about `asks/module.py` and `asks/commands.py`. Tasks 20 and 21 edit `decision_commands.py`. The plan already chains Task 15 after Task 12 (plan:209), the module.py editors. Blocking is over-graded (X-002), and B's own severity column disagrees with its text (diff-analysis.md:46).
- B's ACCEPTANCE-02 is over-graded. Task 25 names its artifact path itself (plan:341) and spec:241 says the patch is prepared, not applied. Plan:23 is a general guard; a task-level instruction is more specific.
- B's INF-098 and INF-099 are real but not Blocking. Plan:20 already requires each task's own tests and `make lint` (plan:20), and a final gate.
- C missed F2 and F3: its checked list reads spec:110-121 only (variant-3-original.md:77), never spec:96, 145, 215.
- C's R3-3 grade is one notch high. Plan:62 already requires `uv run pytest tests/engine -q` to pass, which forces the pin-test edits. C's R3-6 and R3-7 rest on ordering or reuse worries that do not change a required item.
- C's R3-1 fix ("add Depends on Task 19 to Task 17") has the same flaw as my F2 fix (see Concessions).

## Concessions
- F1 is classed "Necessary deviation" (variant-1-original.md:13). The taxonomy (sc-reflect-protocol SKILL 1062-1076) says Necessary means forced, documented, and not contradicting an acceptance criterion. F1 is none of those. C's Drift is right. S-002 goes to C.
- F2's fix says Task 17 should depend on the task that creates `decision_commands.py` (variant-1-original.md:44). That is Task 19, a higher number, which QG:37 forbids, and Task 17 runs before Task 19. The wrapper belongs in Task 19 or a later task.
- F4 is graded Medium. With document-order execution every missing line is satisfied (Task 8 before 10 and 20, Task 15 before 17 and 21, Task 20 before 21, Task 19 before 23). Note is the right grade.
- A missed C-005, C-006, C-007 and the wording points. A's confidence (0.78) is below B and C.
- A's checked list says plan Tasks 1-6 and 24-26 were not read (variant-1-original.md:78).

## Shared assumptions
- A-001 REJECT as stated. `/sc:implement` does not use `Depends on` lines to order work: it takes tasks in document order (SKILL.md:89) and ignores `depends-on` fields (SKILL.md:97). The only dependency rule I found is the lower-number rule of QG:37. Consequence: F4, R3-5, R3-6 and INF-115 cannot fail at run time and drop to Note; F1/R3-1 still fails (Task 19 precedes 20 and 21).
- A-002 QUALIFY, and accept that the fix goes into the plan. The design groups all four commands in one package (spec:276, WP5 holds `decision_commands.py`), so the forward reference is created by the plan's split into Tasks 17, 19, 20, 21. One design flaw does exist: spec:281 says WP4 (holds `repair`) and WP5 (holds the wrapper) may run in any order, though the wrapper needs `repair()`. The plan's Phase 4 before Phase 5 order already resolves that.

## Stance table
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
