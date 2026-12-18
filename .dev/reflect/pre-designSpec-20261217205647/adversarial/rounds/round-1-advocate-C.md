# Round 1: Advocate for Variant C (refactorer persona)

## Position summary

Variant C is the only card that read the real code the plan edits (variant-3-original.md:76-81; A says "Not read: ... real source files", variant-1-original.md:78). That is why it alone found the three defects that only show up against the code: Task 16 makes a standard-library-only script import package code (C-006), Task 3 adds a git call that breaks three engine pin tests and lacks the `-C <root>` form a tick needs (C-007), and the policy line range is wrong (C-014). Every one was re-checked for this round. C is also right on the two points where the cards contradict each other (X-001 with A, against B). C missed three valid findings (C-002, C-003, and B's acceptance and isolation gaps) and over-graded the Depends-on items, because the executor runs tasks in file order and ignores Depends-on lines (see A-001).

## Steelman of Variant A

A gives the clearest account of the registration defect (variant-1-original.md:15-27): Task 19 "Depends on: Task 18" yet registers the commands of Tasks 17, 20 and 21 (plan:263, 265), and Tasks 20 and 21 depend on Task 19 (plan:276, 289). A also gives the only fallback fix (one final registration step). A alone saw that no task creates the `asks repair` Click command at all: plan:237 defers the wrapper to Task 19, and Task 19 defines only `outstanding` (plan:265), while the design requires four subcommands (source.md:96) and the repair command's shape (source.md:145). A is right on the mirror time budget (source.md:215 against plan:211), and it graded the Depends-on gaps Medium, not Blocking.

## Steelman of Variant B

B is the only card that worked from a coverage matrix row by row, so it alone caught requirements that are simply missing: the per-package regression gate (source.md:268 against plan:20), the test-isolation rule (source.md:268), the answer-under-damage rule (source.md:256 against plan:278 "3 failure"), and the clash between the edit scope (plan:23) and Task 25's package artifact (plan:341, 346). B's Task 22 finding matches C's and cites the same Makefile block (Makefile:322-330). B also separates real gaps from extraction noise (variant-2-original.md:68-74), which keeps the merged verdict from listing false gaps.

## Strengths claimed

1. C-006, the retire script cannot import package code (R3-2). The script's documented run form is `uv run --no-project python scripts/worktree_cleanup.py` (scripts/worktree_cleanup.py:32), the command file runs exactly that (src/superclaude/commands/worktrees.md:53), and the scheduled job does too (tests/worktree_cleanup/test_automation_definition.py:60). Its imports are standard library only (scripts/worktree_cleanup.py:37-56). Under `--no-project` the `superclaude` package is not installed in the interpreter, so `from superclaude.cli.asks.decision_store import retire_copy` fails on every real retire. The tests load the script with `spec_from_file_location` inside the project environment (tests/worktree_cleanup/conftest.py:26-31), so the plan's acceptance tests (plan:229) pass while production breaks. Following plan:224 as written breaks `/sc:worktrees retire`, a named command. Blocking.
2. C-007, the git template (R3-3). The plan names only two allowlist tests (plan:55), yet three more pin the current git surface: tests/engine/test_callsite_static.py:101-111 asserts the only git argv literals in asks/*.py are those of relay.py and target.py; tests/engine/test_registry_modules.py:56-59 asserts the module's git allowlist equals ASK_READ_GIT plus ASK_ROOT_GIT; tests/engine/test_callsite_inventory.py:38 reads ASK_READ_GIT. Plan:62 says `tests/engine` "still passes", including test_registry_modules.py, which cannot hold once ASK_GIT grows (src/superclaude/cli/asks/module.py:216-218). Worse, a tick runs in `/` and the asks policy says so (src/superclaude/cli/asks/policy.py:24-26). A bare `git worktree list` template fails in the tick, so the Coordinator lookup that Task 15 relies on (plan:211) would fail on every tick. No test in the plan catches that.
3. C-001 and X-001, with the right test and command names. C cites the pin that must change (tests/asks/test_asks.py:747-748, set `{"relay", "retire-net", "net-status"}`). A's fix names "relay, retire, status and outstanding" (variant-1-original.md:25), which are not the real command names.
4. C-005 is tied with B and grounded in the Makefile: verify-sync runs `diff -q` against `.claude/output-styles` (Makefile:328), and only sync-dev writes those copies (Makefile:163-165).
5. C-014: the plan says the Policy objects are at lines 22 to 36 (plan:55); ASK_CONTROL runs 36-42 and ASK_SEND 51-70 (policy.py:36-42, 51-70).

## Weaknesses identified in A and B

- A did not read the code (variant-1-original.md:78), so it missed C-006 and C-007, the two defects that break a running system, not just a test. Its F1 fix names commands that do not exist (variant-1-original.md:25 against tests/asks/test_asks.py:748). A also labels F1 "Necessary deviation" (variant-1-original.md:14), but a forward reference to unbuilt commands is not a justified departure.
- B marked INF-019 delivered (diff-analysis.md:44), quoting the very sentence that is defective (plan:265). That is a false pass on a Blocking defect, and it also hid C-002.
- B's grades contradict each other: the card text says Blocking where its own severity column says MEDIUM (diff-analysis.md:46). B grades INF-115 Blocking because Tasks 20 and 21 might run in parallel (variant-2-original.md:47-50), but the executor never runs unmarked tasks in parallel (src/superclaude/skills/sc-implement-protocol/SKILL.md:118), and the plan marks none.
- B grades INF-098 Blocking (Decision). The final gate stays (plan:20), and every task runs its own tests and `make lint`, so no named check or number depends on running the gate per package. That is Medium.
- Neither A nor B read `scripts/worktree_cleanup.py` or the engine pin tests, although the plan itself flags the script as unread (plan:224).

## Concessions

- C-002: A is right and C missed it. R3-1's fix says "Task 17 registers `repair`" (variant-3-original.md:19) but never says that someone must write the Click command. Plan:237 plus plan:265 leave it with no owner.
- C-003: A and B are right. Task 15 has no per-source time check and no `mirror_pending` token (plan:211, source.md:215); C did not raise it.
- C-008, C-010, C-011: B found real gaps C did not. C-011 is stronger than B argued. The executor treats `## Constraints` as global and a quoted breach as `quoted-constraint-breach` (SKILL.md:114). So Task 25 writing `./artifacts/` against plan:23 can halt the run.
- Over-grading: R3-5 and R3-6 are Medium in C, but the executor ignores `depends-on` (SKILL.md:100) and runs in source order (SKILL.md:118). Every missing edge points backwards in file order (17 needs 15, 20 needs 8 and 10, 21 needs 15 and 20, 14 needs 11, 23 needs 19), so none can fail at run time. These are Notes. R3-5 also misses A's Task 10 needs Task 8 (variant-1-original.md:75).
- R3-7 (C-013) is a judgment call about structure: no named check rests on it.
- X-004: C cited source.md:117 where the fact is at source.md:277. The calibrator caught it.
- S-002: C labels Missing items as Drift, which mislabels the kind of gap.

## Shared assumptions

- A-001 (the executor honours Depends-on lines): REJECT. `/sc:implement` ignores MDTM `depends-on` (src/superclaude/skills/sc-implement-protocol/SKILL.md:100) and runs tasks one after another in file order unless a set is marked `independent` (SKILL.md:118). The plan marks none. So the missing Depends-on lines (C-004, C-012, X-002) are latent, and C-001 stays Blocking: in file order Task 19 still runs before Tasks 20 and 21.
- A-002 (fix the plan only): QUALIFY. The plan is what gets executed, so the plan must change. But the design shares two of the defects. It registers all four commands in one work package (source.md:96, 224, 276), while `repair` sits in WP4 and WP5 does not depend on WP4 (source.md:275-276, 281). It also names the "retire script" as a user of `decision_store` (source.md:91, 183), which is the root of C-006. Add a note in the design so the next plan does not inherit them.

## Stance table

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
