# Round 2: Rebuttal by Variant A advocate

Short names: plan = `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md`; spec = `.../source.md` (same folder); SKILL = `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md`; QG = `/home/coder/.claude/skills/sc-workflow-protocol/refs/quality-gates.md`. Every line cited here was re-read this round.

## Response to criticisms

- C: "A did not read code, so it missed C-006 and C-007." Conceded for C-006 (it holds: `scripts/worktree_cleanup.py:32` runs under `uv run --no-project`, imports at 37-56 are standard library, the script has its own command allowlist at :134). For C-007 I only partly concede (see Updated assessment).
- C: "A's F1 fix names commands that do not exist." Conceded. `tests/asks/test_asks.py:748` pins `{"relay", "retire-net", "net-status"}`; my "relay, retire, status" was wrong. The diagnosis of F1 stands.
- C: "F1 is not a Necessary deviation." Conceded again (S-002 to C). The forward reference breaks the Task 19 acceptance check (plan:270).
- C: "A's F2 fix makes Task 17 depend on Task 19." Conceded in Round 1 and restated: QG:37 allows `Depends on` only to a lower task. The correct fix is that Task 19 (which creates `decision_commands.py`, plan:265) also adds the `repair` Click command calling Task 17's `repair()`, which exists by then. C's own R3-1 fix ("Task 17 depends on Task 19") breaks the same rule.
- B: "The conflicting severity column is not in saved B." Upheld. `reviewer-cards/reviewer-2-card.yaml:14-69` has one grade per finding and no severity column anywhere. X-003 has no support on disk (see Updated assessment).
- B: "Missing Depends-on lines are documentary, not races." Upheld, with the SKILL lines read below. B's own INF-115 Blocking is the over-grade; my F4 Medium was also one notch high.
- B: "Registering later commands breaks the earlier check; use final registration." I agree with the diagnosis; my fix alternative was fine, the command names were not.
- C: "A over-graded nothing, but C-003 and C-002 were missed by C." Agreed; neither is contested by anyone.
- My R1 rows pushed back by B (C-008, C-011): B is right on C-008 and partly right on C-011; both are raised below.

## Updated assessment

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

## New evidence

- A-001 premise is false. SKILL:89 numbers tasks in document order. SKILL:97 reads "Ignore MDTM fields (`depends-on`, ...) except `independent`". SKILL:115 reads "Default sequential in source order ... Unmarked = sequential. If overlap is obvious (`same file`), stay sequential". The R1 citations near 100 and 118 were off; the right lines are 97 and 115, and the claim holds. QG:37 checks `Depends on` only at plan validation (lower K only).
- Effect: every missing edge points backward in file order (17 needs 15, 10 and 20 need 8, 21 needs 20, 14 needs 11, 23 needs 19), so none can fail at run time. C-004, C-012, X-002 are NOTE. The Depends-on lines do not order the run; they stay as documentation and for any other reader. F4 in my card drops from Medium to Note.
- The same read leaves C-001 and C-002 untouched: they fail in file order too. A-001 does not touch X-001 or C-002.
- The only literal `independent` in the plan is prose at plan:291 ("independent human time to answer"), not a set marker. Risk is low; even a mistaken batch would stay sequential on "same file" (SKILL:115).
- The `-C` template rationale lives at `policy.py:24-30`; plan:62 names `test_registry_modules.py`. The script keeps its own `RefusedCommand` allowlist (`worktree_cleanup.py:134`), so C's option (a) (a CLI call) needs an allowlist entry too.
- Checked and dropped: Task 22 edits pragmatic.md lines 41-45 and 123-150, outside the `helper:begin/end` blocks (`pragmatic.md:36, 48`), so `pragmatic_helper.py --check` (Makefile:318) is not a new defect.

## Stance table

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
