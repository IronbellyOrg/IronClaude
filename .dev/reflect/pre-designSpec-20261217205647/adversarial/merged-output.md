<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant C (reviewer-3 card) -->
<!-- Merge date: 2026-12-17T21:42:18Z -->

# Merged review of the issue 989 workflow plan (reflect pre-review, Tier 2)

## Summary

- Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md` (cited below as `plan:<line>`)
- Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md` (cited as `source.md:<line>`); requirements: `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (cited as `req:<line>`)
- Reviewers: 3 (A = reviewer-1 analyzer, B = reviewer-2 qa, C = reviewer-3 refactorer); merge method: adversarial
- Convergence: 1.000 on disposition (22 of 22 diff points agreed after Round 2)
- Counts: blocking 8 / label_high 0 / medium 3 / note 6

## Merged findings

### M-1 Task 19 registration

- Grade: Blocking (Decision)
- Task: 19 (with Tasks 17, 20, 21)
- Classification: Drift
- Claim: Task 19 depends only on Task 18 but registers the commands of Tasks 17, 20 and 21, which do not exist when it runs (Tasks 20 and 21 depend on Task 19); Task 17 (`repair`) is not in its dependency chain either (19 -> 18 -> 7). Its acceptance check also pins an "updated command-list test" that cannot be written correctly at that point.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:265`
- Evidence: plan:265 'register it, plus the commands of Tasks 17, 20 and 21, on the existing asks_group'; plan:276 'Depends on: Task 19, Task 6, Task 7'; plan:289 'Depends on: Task 19'; tests/asks/test_asks.py:748 asserts the group holds exactly relay, retire-net, net-status. A second pin, tests/asks/test_asks.py:751-760 (`test_superclaude_asks_help_lists_exactly_the_commands_the_user_guide_names`), asserts the `asks --help` list is exactly three names; the acceptance commands of Task 20 (plan:283) and Task 21 (plan:296) do not run `tests/asks/test_asks.py`, so the break would first show at the final `make test`; the `superclaude asks` table in docs/user-guide/cli-groups.md:133-137 lists only the old commands and no task edits it (probe INV-001). The retire fix of M-5 adds a further subcommand, which needs both pins changed again (probe INV-002). Round 2: BLOCKING by all three advocates; Variant B had marked the same sentence as delivered work (diff point X-001), Variants A and C as a defect. Round 3: all three advocates folded INV-001 and INV-002 into this finding.
- Fix: Task 19 creates `decision_commands.py` and registers only `outstanding`, `repair` (M-2) and `retire-copy` (M-5); Task 20 registers `answer`; Task 21 registers `decided`. Each of these tasks edits both pins in `tests/asks/test_asks.py` (lines 747 to 748 and 751 to 760) and the `superclaude asks` table in `docs/user-guide/cli-groups.md` (the table at lines 133 to 137), and adds `tests/asks/test_asks.py` to its acceptance command. The final list holds eight names: relay, retire-net, net-status, outstanding, repair, retire-copy, answer, decided.
- Sources: C:R3-1, A:F1, probe INV-001, probe INV-002, debate points C-001, X-001
<!-- Source: Base (original, modified): R3-1 fix replaced by the merged registration rule per Change #2, with Variant A F1 and probe INV-001, INV-002 folded in -->

### M-2 `asks repair` command has no owner task

- Grade: Blocking (Missing)
- Task: 17 / 19
- Classification: Drift
- Claim: No task creates the Click `asks repair` command. Task 17 builds only the `repair()` function and defers the wrapper to Task 19; Task 19 defines only `outstanding` and "registers" Task 17's command. Design section 3 names `repair` as one of four subcommands in `decision_commands.py`.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:96`
- Evidence: source.md:96 "Click subcommands `outstanding`, `answer`, `decided`, `repair`"; source.md:145 "`superclaude asks repair`: ... takes the source path and a directory for the evidence copy"; plan:237 "The command wrapper `asks repair` is registered in Task 19"; plan:265 defines only `outstanding [--if-changed] [--json] [--all] [--with-decide]`. Task 17's checks test `repair()`, none runs the CLI command. The base card (C:R3-1) only says Task 17 lies outside Task 19's chain. Round 2: BLOCKING by all three advocates, winner A.
- Fix: Task 19 creates `repair` as a Click command over Task 17's `repair()` (source path plus evidence-copy directory, decision D-1), registers it, and gains an acceptance check that `superclaude asks repair <source> <dir>` exits 0, 2 or 3.
- Sources: A:F2, debate point C-002
<!-- Source: Variant A, F2, merged per Change #1 -->

### M-3 Task 15 has no time check and no `mirror_pending`

- Grade: Blocking (Missing)
- Task: 15 (with Task 12)
- Classification: Drift
- Claim: Task 15 calls `copy_mirror` from `AsksRelayModule.output` with no remaining-time check and never names `mirror_pending`. Design section 12 requires the mirror copy to stop with `mirror_pending` instead of exceeding the 45-second module budget. Task 12's time check covers only the forward reader.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:215`
- Evidence: source.md:215 "The forward reader and the mirror copy check the remaining time before each transcript and each source and stop with `cursor_behind` or a `mirror_pending` reason rather than exceed it". Plan Task 12 mentions the time check only for the forward reader; Task 15 acceptance lists no budget check; `mirror_pending` appears only in source.md. Task 11 covers reader exhaustion; Task 15 has neither. Probe INV-006: `ModuleOutput` has one `reason` slot, filled by a fixed order (no Run, send failed, coverage, deferred), and the plan gives no order for the new tokens (src/superclaude/cli/asks/module.py:60-67, 128-146; plan:172, 178, 211; source.md:215, 223), so a `mirror_pending` added to Task 15 alone can be hidden forever. Probe INV-015: a time check before each source bounds how many sources start, not one copy; one source near `MAX_SOURCE_BYTES` (64 MiB) is read whole after the check passes (plan:29, 211). Round 2: BLOCKING by all three advocates. Round 3: all three advocates folded INV-006 and INV-015 into this finding.
- Fix: Task 15 checks the remaining module time before each source and copies a source only when at least a fixed reserve is left (value stated in the task; the NFR-006 figure of 5 seconds is the floor); otherwise it records `mirror_pending`. Task 12 states one reason order: the four relay reasons keep their order and win; then `ledger_unwritten`, `lock_timeout`, `coordinator_checkout_missing`, `coordinator_checkout_ambiguous`, `mirror_diverged`, `mirror_pending` and the stopped-forward-read token; every ledger token also goes in a `ledger_reasons` list in the module payload. Tests: a controlled clock that expires before a source and one that expires during a near-cap source.
- Sources: A:F3, B:INF-065, probe INV-006, probe INV-015, debate point C-003
<!-- Source: Variant A, F3, and Variant B, INF-065, merged per Change #3, with probe INV-006 and INV-015 folded in -->

### M-4 Task 22 and every gate: `make sync-dev` before `make verify-sync`

- Grade: Blocking (Missing)
- Task: 22 (and every plan or package gate that runs `make verify-sync`)
- Classification: Drift
- Claim: Task 22 edits src/superclaude/output-styles/pragmatic.md and runs only `make verify-sync`, which fails until `make sync-dev` runs; plan line 23 forbids editing .claude. The same failure is already present in a fresh worktree, so the fix cannot stop at Task 22.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:306`
- Evidence: plan:306 'Run make verify-sync'; plan:23 'never edit or stage anything under .claude/'; Makefile:328 diff -q of the style against .claude/output-styles; source.md:277 WP6 names make sync-dev (and source.md:242 'make sync-dev, then make verify-sync'); Makefile:322-330 compares source with the generated copies (B:ACCEPTANCE-01). Probe INV-008: `make verify-sync` run in this worktree exits 1 at Makefile:178 because `.claude/output-styles` is absent (Makefile:110, 176-178, 322-330; plan:20, 306, 313, 330), so a per-package gate (M-10) that runs it would fail at the first package unless every gate runs `make sync-dev` first. Probe INV-009 (ADDRESSED): `make sync-dev` itself passes after Task 22's edits, which lie outside every `helper:begin/end` block of pragmatic.md (Makefile:159-162; src/superclaude/output-styles/pragmatic.md:32-48, 105-109, 123, 182-193). Round 2: BLOCKING by all three advocates. Round 3: all three advocates folded INV-008 into this finding.
- Fix: wherever the plan or a gate runs `make verify-sync` (plan lines 20, 306, 313 and 330, and every package gate of M-10) it reads `make sync-dev` then `make verify-sync`; plan line 23 reads "never hand-edit or stage anything under `.claude/`; `make sync-dev` regenerates the gitignored copies".
- Sources: C:R3-4, B:ACCEPTANCE-01, probe INV-008, probe INV-009, debate point C-005
<!-- Source: Base (original, modified): R3-4 fix extended to every synchronization gate per Change #4, with Variant B ACCEPTANCE-01 and probe INV-008 -->

### M-5 Task 16 retire hook

- Grade: Blocking (Decision)
- Task: 16
- Classification: Drift
- Claim: Task 16 has scripts/worktree_cleanup.py call `retire_copy` from decision_store.py. That script is standard-library only and runs under `uv run --no-project`, where the superclaude package cannot be imported; the tests load it inside the project environment and would not notice.
- Citation: `scripts/worktree_cleanup.py:32`
- Evidence: worktree_cleanup.py:32 'uv run --no-project python scripts/worktree_cleanup.py <verb> [--apply] [--out DIR]'; imports at 37-56 are standard library; src/superclaude/commands/worktrees.md:53 runs the same command; tests/worktree_cleanup/test_automation_definition.py:60; tests/worktree_cleanup/conftest.py:27 loads it with spec_from_file_location; plan:224. Probe INV-003: a CLI-command fix calls whatever `superclaude` is installed, not the checkout's code, so an older installed CLI would refuse every retire, while copying the `flock` lock and hash-suffix mirror naming into the script would break the design's one-writer rule (src/superclaude/cli/engine/state.py:33-62; plan:211, 224; source.md:79). Round 3, advocate C run: from /tmp with `VIRTUAL_ENV` unset the installed `superclaude` is 6.1.0 and `uv run --no-project python` cannot import the package, while `env -u VIRTUAL_ENV uv run --project <checkout> --no-sync superclaude --version` prints 6.4.1. Probe INV-002: the new subcommand needs an entry in the script's own command allowlist (`check_allowed` at scripts/worktree_cleanup.py:427-455; the citation scripts/worktree_cleanup.py:134 was dropped by the evidence validator) and both pins of M-1. Probe INV-004: `prune --apply` removes worktrees through the same `_apply_removal` and `remove_worktree` path as `retire` (scripts/worktree_cleanup.py:4843-4870, 4943-4964; src/superclaude/commands/worktrees.md:39; req:190-193, 414-415), so a fix on `retire` alone leaves pruned worktrees without the last copy or refusal. Round 2: BLOCKING by all three advocates, winner C. Round 3: all three advocates folded INV-002, INV-003 and INV-004 in; advocate C holds MEDIUM for the `prune` part alone (the requirements accept one tick of loss for a removal without retire; the citation req:192 was dropped by the evidence validator), while A and B fold it into this finding.
- Fix: Task 16 adds the subcommand `asks retire-copy <worktree> [--annotate]` (registered by Task 19, M-1) and one entry in the script's `check_allowed`; the script runs it as `uv run --project <the script's own checkout> --no-sync superclaude asks retire-copy ...`, refuses the removal on any nonzero exit, and keeps the lock and mirror-naming rules in the one package writer. The hook goes once into `_apply_removal`, before `remove_worktree`, so `retire` and `prune --apply` both get the copy and the refusal; `--annotate` (source_retired) runs only after a confirmed removal. Task 16 must run after the task that creates `decision_commands.py` (move it behind Task 19 or let it create the module). Acceptance adds a test that launches the script by absolute path under `--no-project` from an empty directory outside the checkout, a `prune --apply` test, and a failed-removal test. A design note amends source.md:96 from four new subcommands (`outstanding`, `answer`, `decided`, `repair`) to five (adding `retire-copy`), which makes eight `asks` command names in total.
- Sources: C:R3-2, probe INV-002, probe INV-003, probe INV-004, debate point C-006
<!-- Source: Base (original, modified): R3-2 fix replaced by the Round 3 retire fix per Change #5, with probe INV-002, INV-003 and INV-004 folded in -->

### M-6 Task 20 answer under unrelated ledger damage

- Grade: Blocking (Missing)
- Task: 20
- Classification: Drift
- Claim: Task 20 does not say when unrelated ledger damage must still allow an owner answer.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:256`
- Evidence: source.md:256 'asks answer exits 3 only when the damage hides the ask's asked line'. Task 20 says only '3 failure' and has no damage-case test. Probe INV-017 (ADDRESSED): the no-code fallback ("the only open entry in the whole fold") cannot be proven when damage hides lines, so the fallback must refuse; advocate B narrowed the fix to require the full open set for that fallback only (source.md:256; plan:278; req:455). Round 2: BLOCKING by all three advocates after the point was put to A and C.
- Fix: Task 20 acceptance adds: an answer succeeds when the damage is elsewhere in the ledger; it exits 3 and appends nothing when the `asked` line or the open set cannot be read; the no-code fallback ("only open entry in the whole fold") refuses when damage could hide an open entry.
- Sources: B:INF-091, probe INV-017, debate point C-008
<!-- Source: Variant B, INF-091, merged per Change #6, with probe INV-017 guard folded in -->

### M-7 Test-isolation rule absent

- Grade: Blocking (Missing)
- Task: none (plan-wide constraint); Task 12 fixture
- Classification: Drift
- Claim: The test-isolation rule is absent from the plan.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:268`
- Evidence: source.md:268 'Tests use temporary worktrees and private state directories and never real owner approvals.' No plan constraint or acceptance line carries it. Probe INV-007: the existing module tests build the context with `root=env.tmp`, a folder that is not a git checkout, and assert the exact `reason` (for example `(False, "success", None)`); after Tasks 12 and 15, `output` runs the git worktree lookup, which fails in that folder, so a ledger or coordinator token replaces the expected reason (tests/asks/test_module_relay.py:71-76, 150-239; plan:172, 177, 211). Round 2: BLOCKING by two of three advocates (a safety boundary: tests must never touch real owner approvals); advocate A held MEDIUM and that dissent stands, recorded here. Round 3: all three advocates folded INV-007 into this finding.
- Fix: add a shared constraint: tests use temporary worktree roots, temporary private state directories and synthetic approval records, and fixtures assert every writable root is temporary. Task 12 extends the existing module fixture (`tests/asks/test_module_relay.py`) with a fake git answer and a healthy temporary Coordinator source so the old reason assertions stay as written.
- Sources: B:INF-099, probe INV-007, debate point C-010
<!-- Source: Variant B, INF-099, merged per Change #7, with probe INV-007 folded in -->

### M-8 `asks answer` does not check the transcript is the coordinator's own

- Grade: Blocking (Missing)
- Task: 20
- Classification: Necessary deviation
- Claim: The requirements limit the `chat` closer to the owner's record in the coordinator's own transcript. Task 20 takes `--transcript <path>` and never checks that the path is the coordinator's own transcript, so a worker-session transcript passed with `--channel chat` would close an ask from worker-session words, which v1 must refuse.
- Citation: `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md:454-455`
- Evidence: req:454-455 limits the chat closer to "the owner's record in the coordinator's own transcript"; plan:278 takes `--transcript <path>`; Task 20's acceptance asserts the refusal (plan:284) but neither the task nor its tests carry the check; source.md:143, 169. Not raised in any of the three cards or in Rounds 1 and 2 (probe INV-005, HIGH). A live transcript record carries `"cwd"` and `"sessionId"` (Round 3, advocate C run). Round 3: all three advocates closed it as BLOCKING and as a separate finding, not part of M-6 (that one is about damage, this one about authority). Advocate C notes the new refusal token is not listed in requirements section 8.1 (req:522), so the fix pass needs a one-line requirements note as well as a plan edit.
- Fix: before reading the record, Task 20 resolves `coordinator_checkout()` and exits 2 `not_coordinator_transcript` unless the command runs in that checkout, the transcript is a regular non-symlink `.jsonl` whose record `cwd` resolves to that checkout, and the record's `sessionId` equals the transcript file name. Acceptance adds a paired fixture: identical valid answer text, bound code and question hash in a coordinator transcript (applied) and a worker transcript (exit 2, nothing written). A one-line note is added to requirements section 8.1 for the new token.
- Sources: probe INV-005 (Round 2.5, HIGH), Round 3 closures of advocates A, B and C
<!-- Source: Round 2.5 probe INV-005, merged per Change #8; the Round 3 closures of advocates A, B and C set the grade -->

### M-9 Task 3 pin tests

- Grade: Medium
- Task: 3
- Classification: Drift
- Claim: A new `git worktree list` call in asks/*.py and a new template in ASK_GIT break three engine pin tests Task 3 does not name; one pins the asks package to exactly two git calls. The tick runs in `/`, so the template needs the `-C <root>` form.
- Citation: `tests/engine/test_callsite_static.py:101`
- Evidence: test_callsite_static.py:29 and :108-111 assert the git calls are exactly relay.py and target.py; test_callsite_inventory.py:38 reads ask_module.ASK_READ_GIT; test_registry_modules.py:56-59 asserts spec.allowlist.git equals ASK_READ_GIT.templates plus ASK_ROOT_GIT.templates; policy.py:24-26 'a tick runs in /, so the checkout is named with -C'; plan:55 names only test_allowlist_asks.py and test_allowlist_isolation.py. Probe INV-010 (ADDRESSED): the static check fits git literals in `asks/*.py` only against `ASK_READ_GIT` (the plain form), so the plain `worktree list` form turns the tests green while failing at tick time (tests/engine/test_callsite_static.py:29, 61-62, 101-111; src/superclaude/cli/asks/policy.py:23-30). Round 2 settled MEDIUM by all three advocates: Task 3's own acceptance line (`uv run pytest tests/engine -q` passes) already forces the executor to fix the pins, so the named tests are a naming gap.
- Fix: Task 3 names `tests/engine/test_callsite_static.py` (lines 101 to 111), `tests/engine/test_callsite_inventory.py` (line 38) and `tests/engine/test_registry_modules.py` (lines 56 to 59) and states the template form `("-C", "<root>", "worktree", "list", "--porcelain")` in a new Policy, leaving `ASK_ROOT_GIT` alone.
- Sources: C:R3-3, probe INV-010, debate point C-007
<!-- Source: Base (original, modified): R3-3 grade changed from Blocking (Missing) to Medium and fix text set per Change #9 -->

### M-10 Per-package regression gate

- Grade: Medium
- Task: none
- Classification: Drift
- Claim: The design runs the three regression checks after every package; the plan states them only for the whole change.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:268`
- Evidence: source.md:268 'Regression gate for every package and the last one'; plan line 20 says 'for the whole change' and requires only task-specific tests and make lint per task. Round 2 settled MEDIUM (advocates A and C: MEDIUM, advocate B: BLOCKING); a per-package gate changes timing only. The gate must include `make sync-dev` first (M-4, probe INV-008).
- Fix: the plan names the design's package boundaries and runs `make test`, `make lint` and `make sync-dev` then `make verify-sync` after each package and at the end.
- Sources: B:INF-098, debate point C-009
<!-- Source: Variant B, INF-098, merged per Change #9 (grade Medium) -->

### M-11 Task 25 artifact versus plan scope line

- Grade: Medium
- Task: 25
- Classification: Drift
- Claim: Plan line 23 allows edits only under src/superclaude, tests, docs and scripts, but Task 25 writes ./artifacts/worker-contract-patch.md in the package.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:346`
- Evidence: plan:23 'Edit only src/superclaude/, tests/, docs/ and scripts/'; plan:341-346 requires the artifact in the package. Round 2 settled MEDIUM (advocates A and C: MEDIUM, advocate B: BLOCKING): the artifact is allowed by plan line 22 and only clashes with the wording of line 23.
- Fix: plan line 23 gains one clause allowing the package artifact `./artifacts/worker-contract-patch.md`; the worker contract itself stays unchanged.
- Sources: B:ACCEPTANCE-02, debate point C-011
<!-- Source: Variant B, ACCEPTANCE-02, merged per Change #9 (grade Medium) -->

### N-1 Missing Depends-on lines

- Grade: Note
- Task: 8, 10, 11, 14, 15, 17, 20, 21
- Classification: Drift
- Claim: Several tasks edit the same file or rely on another task's output without a Depends-on line.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:244`
- Evidence: Task 17 (Depends on Task 3) cites the mirror rules of Task 15 and both edit decision_store.py; Task 20 adds a site to Task 8's list without depending on 8 or 10; Task 21 tests byte-identical mirrors (Task 15) and shares decision_commands.py with Task 20; Task 14 edits decision_ingest.py that Tasks 10 and 11 also edit. Variant A (F4) cites plan:144 for the same pattern. The executor numbers tasks in document order, ignores Depends-on lines and runs in sequence unless a set is marked `independent` (`~/.claude/skills/sc-implement-protocol/SKILL.md:89, 97, 115`, read by all three advocates), so every missing line points backwards in document order and is latent (probe INV-013 and INV-018, ADDRESSED; plan:114, 142, 155, 192, 207, 233, 261, 274, 287, 315). Round 2: NOTE by all three advocates; Variant B's BLOCKING grade (INF-115, a shared-file edit order, source.md:281) was not adopted.
- Fix: add the Depends-on lines (Task 8 to Tasks 10 and 20, Task 15 to Task 17, Task 11 to Task 14, Tasks 15 and 20 to Task 21) for readers.
- Sources: C:R3-5, A:F4, B:INF-115, probe INV-013, probe INV-018, debate points C-004, X-002, A-002
<!-- Source: Base (original, modified): R3-5 grade changed from Medium to Note and fix text set per Change #10, with Variant A F4 -->

### N-2 Task 23 depends on Task 19

- Grade: Note
- Task: 23
- Classification: Drift
- Claim: Task 23 mutes the watcher's decision changes and has no Depends-on line; the design orders it after the outstanding command.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:277`
- Evidence: source.md:277 WP6 row lists WP5 as its dependency; Task 23 has no 'Depends on'. Task 19 (plan:261) comes before Task 23 (plan:315) in document order, so the missing line is latent (probe INV-013). Round 2: NOTE by all three advocates.
- Fix: Task 23 depends on Task 19: add 'Depends on: Task 19' to Task 23.
- Sources: C:R3-6, debate point C-012
<!-- Source: Base (original, modified): R3-6 grade changed from Medium to Note per Change #10 -->

### N-3 Task 26 read-first list

- Grade: Note
- Task: 26
- Classification: Drift
- Claim: Task 26's read-first list omits observe/questions.py and observe/adapter.py; decision_adapter.py risks becoming a second question-row model beside QuestionRecord.
- Citation: `src/superclaude/cli/observe/questions.py:1`
- Evidence: questions.py:1-4 'Question retention for the R2 coordinator-questions panel ... no closure source exists, so nothing is ever closed'; plan:356 names only parse.py, commands.py, collector.py. Round 2: NOTE by all three advocates (a judgment call).
- Fix: Task 26 reads `observe/questions.py` and `observe/adapter.py` first.
- Sources: C:R3-7, debate point C-013
<!-- Source: Base (original, modified): R3-7 grade changed from Medium to Note and fix text set per Change #10 -->

### N-4 Policy objects line range in Task 3

- Grade: Note
- Task: 3
- Classification: Drift
- Claim: The line range given for the Policy objects in policy.py is too short.
- Citation: `src/superclaude/cli/asks/policy.py:51`
- Evidence: plan:55 'Policy objects at lines 22 to 36'; ASK_CONTROL runs 36-42 and ASK_SEND 51-70. Round 2: NOTE by all three advocates, winner C.
- Fix: change the policy.py range to lines 22 to 70.
- Sources: C:R3-8, debate point C-014
<!-- Source: Base (original): R3-8 Note unchanged; fix text restated per Change #10 -->

### N-5 Task 22 style-test heading map

- Grade: Note
- Task: 22
- Classification: Drift
- Claim: Task 22's "the four-sub-bullet helper (line 73) becomes five" pins the fifth sub-bullet, but line 73 is only a docstring. The split comes from `_STYLE_LEADS` (four keys), and the last part runs to the end of the rule, so without a fifth key the decision-view text is silently read as part of `Scope`.
- Citation: `tests/commands/test_sweep_command.py:42-47`
- Evidence: `set(_style_parts()) == set(_STYLE_LEADS)` still passes, and the new assertions can pass without separating the sub-bullet (tests/commands/test_sweep_command.py:42-47, 72-85, 552-556; plan:306). Round 3: advocates A and C closed it as NOTE; advocate B graded it MEDIUM, a real correction to the style parser rather than a docstring change. The merged grade is Note.
- Fix: Task 22 adds a fifth key to `_STYLE_LEADS` in `tests/commands/test_sweep_command.py` (lines 42 to 47) and changes the count assertions.
- Sources: probe INV-011
<!-- Source: Round 2.5 probe INV-011, merged per Change #10; Round 3 closures of advocates A and C set the grade -->

### N-6 Task 2 private folder order

- Grade: Note
- Task: 2
- Classification: Drift
- Claim: The engine lock helper creates the lock's parent folder under the process umask, so if `append` takes the lock before entering `private_umask`, a new `.dev/decisions/` folder is created 0755, not 0700. Task 2's acceptance test catches it, but the plan text gives no order.
- Citation: `src/superclaude/cli/engine/state.py:45-46`
- Evidence: `locked()` makes the lock file's parent with `mkdir(parents=True)` under the process umask (src/superclaude/cli/engine/state.py:45-46; plan:42, 48). Round 3: all three advocates closed it as NOTE; Task 2's own mode test already catches the wrong order.
- Fix: Task 2 enters `private_umask` before `locked(...)`.
- Sources: probe INV-014
<!-- Source: Round 2.5 probe INV-014, merged per Change #10 -->

## Rejected

- X-003: rejected by all three advocates in Round 2; the cause (Variant B's severity column against its own text) was not in the saved card.
- X-004: rejected by all three advocates in Round 2; the wrong `source.md:117` citation in Variant C was fixed before the debate.
- A-001: Round 2 result REJECT; the premise is false, because the executor runs tasks in document order and ignores Depends-on lines (`~/.claude/skills/sc-implement-protocol/SKILL.md:89, 97, 115`).
- INV-012: rejected by advocates A and B in Round 3; U-007 is Variant B's own statement that its eight dropped spans are all delivered by the plan, so no defect is claimed.
- S-001: form only; Variant B's split into `gaps` and `acceptance_issues` is not adopted, because the merged document needs one list of findings with one grade each; B's per-row statuses survive only as a count (33 delivered rows, 5 gaps, 2 acceptance issues).
- S-002: form only; the merged document uses one classification vocabulary (Authorized expansion, Necessary deviation, Drift) with the merged grade, not Variant B's `gap` or `delivered` status.

## Counts

| finding_counts | Value |
|---|---|
| blocking | 8 |
| label_high | 0 |
| medium | 3 |
| note | 6 |
