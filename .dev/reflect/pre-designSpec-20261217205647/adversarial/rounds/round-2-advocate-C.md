# Round 2: Rebuttal by Variant C advocate

Short names: plan = `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md`; spec = `source.md` in the same folder; SKILL = `~/.claude/skills/sc-implement-protocol/SKILL.md`; qa = `~/.claude/skills/sc-implement-protocol/refs/qa.md`. Every line cited below was re-read this round.

## Response to criticisms

- C-007, "plan:62 already forces the pin edits" (A and B). Conceded for the pins. Task 3's acceptance says `uv run pytest tests/engine -q` "still passes, including `tests/engine/test_registry_modules.py`" (plan:62), and plan:23 allows edits under `tests/`. Any new git list literal in `asks/*.py` breaks `test_the_git_call_is_seen_here_and_is_the_only_one`, which pins exactly the relay.py and target.py calls (tests/engine/test_callsite_static.py:101-111). Adding a template to `ASK_GIT` breaks the equality at tests/engine/test_registry_modules.py:56-59. Both are inside `tests/engine`, so the executor cannot finish Task 3 without fixing them, and the QA reviewer checks that line. The missing file names are a Medium, not a missing required change. The `-C <root>` part is not forced by any gate, and the gates actually reward the wrong form (see New evidence). It is still a template choice the plan leaves open, not a wrong instruction, and the file the plan orders read first explains it (asks/policy.py:24-26). Final: MEDIUM, down from my Blocking.
- C-001 fix, "C's R3-1 fix gives Task 17 a forward Depends-on" (A). Conceded. R3-1 says "Task 17 registers `repair` (add Depends on Task 19)" (variant-3-original.md:19). Task 17 runs before Task 19 and `decision_commands.py` only exists from Task 19 (plan:265), so that fix fails. The right owner is A's Round 2 fix: Task 19 writes and registers `outstanding` and the `repair` wrapper (which calls Task 17's `repair()`), and Tasks 20 and 21 each register their own command and extend the pin at tests/asks/test_asks.py:747. The diagnosis stands; the winner on C-001 becomes TIE.
- C-006, "a launch outside the project proves an integration gap, not a failure everywhere" (B). Partly conceded: nothing was run. The grade stays. The script's own documented launch is `uv run --no-project python scripts/worktree_cleanup.py` (scripts/worktree_cleanup.py:32), its imports are standard library only (37-56), and the tests load it with `spec_from_file_location` inside the project environment (tests/worktree_cleanup/conftest.py:26-31). Plan:224 adds a package import and names no launch boundary and no check outside the project. A required command (`/sc:worktrees retire`) has no defined way to work in its documented form.
- C-011, my Round 1 Blocking (A). Conceded to MEDIUM. The same Constraints block that says "Edit only src/superclaude/, tests/, docs/ and scripts/" (plan:23) also says "only a patch artifact is prepared" (plan:22), and Task 25 names its path and its check (plan:341, 346). A reviewer can quote plan:23 under trigger B4 (qa:52), but it must ignore plan:22 to do so. A real wording conflict that can cost a QA round; no acceptance check or behaviour changes.
- C-013, "advisory read list" (A and B). Conceded to NOTE. plan:361 already requires shared rows to equal the view items; no named check rests on reading `observe/questions.py`.
- C-009 (A at Medium, B at Blocking). I hold MEDIUM against B. The final gate stays (plan:20); every regression a per-package gate would catch is still caught before the run ends. Correcting it changes when a failure is seen, not what must pass.
- C-010, "existing tests already use temporary state" (A). Not conceded. The only global isolation fixture redirects reflexion writes, nothing else (tests/conftest.py:106-114), and there is no `tests/asks/conftest.py`. The plan carries no isolation sentence (no "temporary worktree", "private state" or "real owner" text; the only "temporary" words are the temp-file swap at plan:211, 217). Task 15 calls `copy_mirror` from `AsksRelayModule.output` and looks up the real Coordinator checkout through `git worktree list` (plan:211), and Task 16 touches the retire script (plan:224). The design rule that keeps tests off real ledgers and owner approvals (spec:268) is absent in substance. BLOCKING.
- X-003, "the saved card has no severity column" (A and B). Conceded. variant-2-original.md:10-67 holds one grade per finding; the raw rows diff-analysis.md:46 mentions are not on disk. REJECT.
- A-001 citations (A). Conceded: my Round 1 lines 100 and 118 were wrong; the rules are at SKILL:97 and SKILL:115.

## Updated assessment

- Blocking set after this round: C-001 and X-001 (forward registration, plan:265, 276, 289), C-002 (no `repair` command, plan:237, 265; spec:96, 145), C-003 (no budget check or `mirror_pending`, spec:215; plan:211), C-005 (verify-sync without sync-dev, plan:23, 306, 313), C-006 (retire script launch boundary), C-008 (answer under unrelated damage: spec:256 says `asks answer` exits 3 "only when the damage hides the ask's `asked` line", plan:278 says only "3 failure" and its checks at plan:283-285 hold no damage case), C-010 (test isolation).
- Medium: C-007 (pins forced, `-C` form unforced), C-009 (per-package gate), C-011 (edit-scope wording).
- Note: C-004, C-012, X-002 (ordering is latent), C-013, C-014, S-001, S-002, A-002. Reject: X-003, X-004, A-001's premise.
- Winner rule I apply: when only one card raised a real defect, that card wins even if it over-graded, because silence denies the defect (C-007 to C, C-009 and C-011 to B). When the correct grade is Note and the rest stayed silent, TIE (C-013).

## New evidence

- C-007, the tests push toward the wrong template. The static check accepts a git literal in `asks/*.py` only if it fits `GIT` (tests/engine/test_callsite_static.py:61-62), and `GIT` is bound to `ask_module.ASK_READ_GIT` alone (tests/engine/test_callsite_inventory.py:38), the bare template `("remote", "get-url", "origin")` (asks/policy.py:23). So the path that turns `tests/engine` green with the fewest edits is a bare `("worktree", "list", "--porcelain")` added to `ASK_READ_GIT`, plus one edit to the two-call pin at test_callsite_static.py:108-111. The correct `-C <root>` form also needs `GIT` at test_callsite_inventory.py:38 widened. The tick runs in `/` (asks/policy.py:24-26), and the tick-side git read already uses the `-C` form (`ASK_ROOT_GIT`, asks/policy.py:27-30; composed at asks/module.py:216-218). A bare lookup in the tick would fail, and Task 15 then "copy[s] nothing and record[s] the reason token" (plan:211): it fails safe, so no data is lost, but the roll-up never runs in production while every plan test passes. That is why the fix must name the `-C <root>` form and the test_callsite_inventory.py:38 edit, and why I keep this a strong Medium rather than a Note.
- SKILL check (question 3). The claim holds for this plan, with B's qualification. SKILL:89 numbers tasks in document order ("Mix in document order → T1..TN"). SKILL:97: "Ignore MDTM fields (`depends-on`, ...) except `independent`." SKILL:115: "Default sequential in source order. Parallel only when the source marks a set independent ... and set size ≤ 3. Unmarked = sequential. If overlap is obvious (`same file`), stay sequential." The plan marks no set; the word at plan:291 ("independent human time to answer") is prose inside Task 21, not a set marker, and Tasks 20 and 21 share `decision_commands.py`, so even a misread batch stays sequential. Every `## Task N` heading ascends in the file (plan:261, 274, 287, 302, 315, 326, 337, 352 checked).
- What that means. C-004 and X-002: every missing edge points backwards in file order (17 needs 15, 10 and 20 need 8, 21 needs 15 and 20, 14 needs 11), so no task can run before its input: NOTE. C-012: Task 23 has no Depends-on line (plan:315-317) but sits after Task 19 (plan:261): NOTE. A-001: the premise that Depends-on lines drive the run is false: REJECT. It does not soften C-001 or C-002: Task 19 still runs before Tasks 20 and 21 in file order and its check at plan:270 needs their commands.
- A-002. Fix the plan. Add a design note too, because the design groups all four commands in WP5 (spec:96, 276) and puts the retire copy in package code, `decision_store.py` (spec:91), without saying how the standard-library retire script reaches it, the root of C-006.

## Stance table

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
