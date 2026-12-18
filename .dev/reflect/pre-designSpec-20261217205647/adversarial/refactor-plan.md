# Refactoring Plan

## Overview
- Base variant: Variant C (reviewer-3 card, refactorer persona; file `variant-3-original.md`), selected in `base-selection.md` (combined score 0.8606, A.4 level 1 tiebreaker on debate points against A).
- Incorporated variants: A (reviewer-1 card, `variant-1-original.md`) and B (reviewer-2 card, `variant-2-original.md`), plus the Round 2.5 and Round 3 results (`invariant-probe.md`, `rounds/round-3-advocate-*.md`).
- Changes planned: 12 (7 additions of findings the base lacks, 3 grade or fix-text corrections to base findings, 2 removals or demotions).
- Overall risk: Low. The merged document is a findings list with fixes; it changes no code. The one risk is a fix text that the debate settled differently from the cards; each such text below cites the round that settled it.
- Output contract: the merged output is one YAML card `merged_card:` with a `deviations:` list (id, task, classification, grade, claim, citation, evidence, fix, sources), a `rejected:` list and `finding_counts`. Grades follow the merged dispositions of `rounds/convergence-round-2.md` and Round 3. Counts: blocking 8, label_high 0, medium 3, note 6.

## Planned Changes

### Change #1: Add finding M-2, no task creates the `asks repair` command
- Source: Variant A, F2 (diff point C-002; Round 2 BLOCKING by all three advocates)
- Target in base: new item after R3-1
- Rationale: Round 1 stance tables and Round 2 convergence give BLOCKING with winner A on all three advocates' votes (`rounds/convergence-round-2.md`, C-002). The base only says Task 17 lies outside Task 19's chain.
- Integration approach: insert
- Fix text: Task 19 creates `repair` as a Click command over Task 17's `repair()` (source path plus evidence-copy directory, decision D-1), registers it, and gains an acceptance check that `superclaude asks repair <source> <dir>` exits 0, 2 or 3.
- Risk: Low

### Change #2: Replace R3-1 fix with the merged registration rule
- Source: Variant C R3-1 and Variant A F1, with the probe items INV-001 and INV-002 folded in (Round 3, all three advocates: YES)
- Target in base: R3-1 `fix`
- Rationale: C-001 and X-001 are BLOCKING in every round. The probe found two more pins and a docs table the original fix never named.
- Integration approach: replace
- Fix text: Task 19 creates `decision_commands.py` and registers only `outstanding`, `repair` (change #1) and `retire-copy` (change #6); Task 20 registers `answer`; Task 21 registers `decided`. Each of these tasks edits both pins in `tests/asks/test_asks.py` (lines 747 to 748 and 751 to 760) and the `superclaude asks` table in `docs/user-guide/cli-groups.md` (lines 129 to 136), and adds `tests/asks/test_asks.py` to its acceptance command. The final list holds eight names: relay, retire-net, net-status, outstanding, repair, retire-copy, answer, decided.
- Risk: Low

### Change #3: Add finding M-3, Task 15 has no time check and no `mirror_pending`
- Source: Variant A F3 and Variant B INF-065 (diff point C-003, BLOCKING by all three), plus probe INV-006 and INV-015
- Target in base: new item
- Rationale: source.md:215 requires the check; the fold-ins fix the single `reason` slot order and the near-cap source case.
- Integration approach: insert
- Fix text: Task 15 checks the remaining module time before each source and copies a source only when at least a fixed reserve is left (value stated in the task; the NFR-006 figure of 5 seconds is the floor); otherwise it records `mirror_pending`. Task 12 states one reason order: the four relay reasons keep their order and win; then `ledger_unwritten`, `lock_timeout`, `coordinator_checkout_missing`, `coordinator_checkout_ambiguous`, `mirror_diverged`, `mirror_pending` and the stopped-forward-read token; every ledger token also goes in a `ledger_reasons` list in the module payload. Tests: a controlled clock that expires before a source and one that expires during a near-cap source.
- Risk: Low

### Change #4: Keep R3-4 and extend it to every synchronization gate
- Source: Variant C R3-4 and Variant B ACCEPTANCE-01 (diff point C-005, BLOCKING), probe INV-008
- Target in base: R3-4 `fix`
- Rationale: `make verify-sync` already fails in a fresh worktree (probe, Makefile:322-328); the fix cannot stop at Task 22.
- Integration approach: replace
- Fix text: wherever the plan or a gate runs `make verify-sync` (plan lines 20, 306, 313 and 330, and every package gate of change #10) it reads `make sync-dev` then `make verify-sync`; plan line 23 reads "never hand-edit or stage anything under `.claude/`; `make sync-dev` regenerates the gitignored copies".
- Risk: Low

### Change #5: Replace R3-2 fix with the Round 3 retire fix and fold in INV-002, INV-003, INV-004
- Source: Variant C R3-2 (diff point C-006, BLOCKING by all three) with the Round 3 closures of A, B and C
- Target in base: R3-2 `fix`
- Rationale: the base left options (a) and (b) open; Round 3 chose the command route and corrected its weakness (the installed `superclaude` can be older than the checkout).
- Integration approach: replace
- Fix text: Task 16 adds the subcommand `asks retire-copy <worktree> [--annotate]` (registered by Task 19, change #2) and one entry in the script's `check_allowed`; the script runs it as `uv run --project <the script's own checkout> --no-sync superclaude asks retire-copy ...`, refuses the removal on any nonzero exit, and keeps the lock and mirror-naming rules in the one package writer. The hook goes once into `_apply_removal`, before `remove_worktree`, so `retire` and `prune --apply` both get the copy and the refusal; `--annotate` (source_retired) runs only after a confirmed removal. Task 16 must run after the task that creates `decision_commands.py` (move it behind Task 19 or let it create the module). Acceptance adds a test that launches the script by absolute path under `--no-project` from an empty directory outside the checkout, a `prune --apply` test, and a failed-removal test. A design note amends source.md:96 from four new subcommands to five (adding `retire-copy`), which makes eight `asks` command names in total.
- Risk: Medium (the order choice for Task 16 is left to the fix pass)

### Change #6: Add finding M-6, Task 20 answer under unrelated ledger damage
- Source: Variant B INF-091 (diff point C-008, BLOCKING by all three after Round 2)
- Target in base: new item
- Rationale: source.md:256 states `asks answer` exits 3 only when the damage hides the ask. Probe INV-017 (ADDRESSED) adds the guard for the no-code fallback.
- Integration approach: insert
- Fix text: Task 20 acceptance adds: an answer succeeds when the damage is elsewhere in the ledger; it exits 3 and appends nothing when the `asked` line or the open set cannot be read; the no-code fallback ("only open entry in the whole fold") refuses when damage could hide an open entry.
- Risk: Low

### Change #7: Add finding M-7, test-isolation rule absent (with the existing module tests)
- Source: Variant B INF-099 (diff point C-010, BLOCKING by 2 of 3; A held MEDIUM), probe INV-007
- Target in base: new item
- Rationale: source.md:268 states the rule; the plan carries none. The probe showed the existing module tests would break under Tasks 12 and 15 if the fixture is not extended.
- Integration approach: insert
- Fix text: add a shared constraint: tests use temporary worktree roots, temporary private state directories and synthetic approval records, and fixtures assert every writable root is temporary. Task 12 extends the existing module fixture (`tests/asks/test_module_relay.py`) with a fake git answer and a healthy temporary Coordinator source so the old reason assertions stay as written.
- Risk: Low

### Change #8: Add finding M-8, `asks answer` does not check the transcript is the coordinator's own
- Source: Round 2.5 probe INV-005 (HIGH), closed in Round 3 by all three advocates as BLOCKING
- Target in base: new item
- Rationale: requirements line 455 limits the chat closer to the owner's record in the coordinator's own transcript; Task 20 takes `--transcript <path>` and checks nothing. No card raised it.
- Integration approach: insert
- Fix text: before reading the record, Task 20 resolves `coordinator_checkout()` and exits 2 `not_coordinator_transcript` unless the command runs in that checkout, the transcript is a regular non-symlink `.jsonl` whose record `cwd` resolves to that checkout, and the record's `sessionId` equals the transcript file name. Acceptance adds a paired fixture: identical valid answer text, bound code and question hash in a coordinator transcript (applied) and a worker transcript (exit 2, nothing written). A one-line note is added to requirements section 8.1 for the new token.
- Risk: Medium (adds a refusal token the requirements do not list)

### Change #9: Add MEDIUM findings M-9 (Task 3 pin tests), M-10 (per-package gate), M-11 (Task 25 scope)
- Source: Variant C R3-3 (C-007, MEDIUM by all three after Round 2), Variant B INF-098 (C-009, MEDIUM) and ACCEPTANCE-02 (C-011, MEDIUM)
- Target in base: R3-3 changes grade from Blocking to Medium; M-10 and M-11 are inserted
- Rationale: Round 2 settled all three as MEDIUM: Task 3's own acceptance line (`uv run pytest tests/engine -q` passes) already forces the executor to fix the pins, so the named tests are a naming gap; a per-package gate changes timing only; Task 25's artifact is allowed by plan line 22 and only clashes with the wording of line 23.
- Integration approach: modify and insert
- Fix text: M-9 Task 3 names `tests/engine/test_callsite_static.py` (lines 101 to 111), `tests/engine/test_callsite_inventory.py` (line 38) and `tests/engine/test_registry_modules.py` (lines 56 to 59) and states the template form `("-C", "<root>", "worktree", "list", "--porcelain")` in a new Policy, leaving `ASK_ROOT_GIT` alone. M-10 the plan names the design's package boundaries and runs `make test`, `make lint` and `make sync-dev` then `make verify-sync` after each package and at the end. M-11 plan line 23 gains one clause allowing the package artifact `./artifacts/worker-contract-patch.md`.
- Risk: Low

### Change #10: Record the NOTE findings
- Source: Variant A F4 (C-004), Variant C R3-5, R3-6, R3-7, R3-8, probe INV-011 and INV-014
- Target in base: R3-5 to R3-8 change grade; two inserted
- Rationale: Round 2 and Round 3 graded all NOTE. The executor runs tasks in document order and ignores Depends-on lines (`~/.claude/skills/sc-implement-protocol/SKILL.md:89, 97, 115`, read by all three advocates), so every missing Depends-on line points backwards in document order and is latent. INV-011 and INV-014 are test-form and order notes.
- Integration approach: modify and insert
- Fix text: N-1 add the Depends-on lines (Task 8 to Tasks 10 and 20, Task 15 to Task 17, Task 11 to Task 14, Tasks 15 and 20 to Task 21) for readers; N-2 Task 23 depends on Task 19; N-3 Task 26 reads `observe/questions.py` and `observe/adapter.py` first; N-4 policy.py range 22 to 70; N-5 Task 22 adds a fifth key to `_STYLE_LEADS` in `tests/commands/test_sweep_command.py` (lines 42 to 47) and changes the count assertions; N-6 Task 2 enters `private_umask` before `locked(...)`.
- Risk: Low

### Change #11: Remove from the findings list and record as rejected
- Source: diff points X-003, X-004, A-001 and probe INV-012
- Target in base: R3 has none of these; Variant B and the T1 card carry them
- Rationale: all three advocates voted REJECT in Round 2 on X-003 and X-004, B and C voted REJECT on A-001 (A voted NOTE), and A and B voted REJECT in Round 3 on INV-012. X-003's cause was not in the saved card; X-004 was fixed before the debate; A-001's premise is false (executor order).
- Integration approach: restructure (a `rejected:` list)
- Risk: Low

### Change #12: Record form-only points S-001 and S-002
- Source: diff points S-001, S-002 (NOTE by all three)
- Target: the merged card's header note only; no finding is created
- Rationale: card layout and classification vocabulary are form; the merged card uses one classification vocabulary (Authorized expansion, Necessary deviation, Drift) with the merged grade.
- Integration approach: append
- Risk: Low

## Changes NOT Being Made

| Diff point | Non-base approach | Why the base approach stays |
|---|---|---|
| S-001 | B's split into `gaps` and `acceptance_issues` | The merged card needs one list of findings with one grade each; B's per-row `delivered` statuses are kept only as a count in the notes (33 delivered rows, 5 gaps, 2 acceptance issues). |
| C-004 grade | B's INF-115 BLOCKING (shared-file edit order) | Round 2: all three advocates graded NOTE once the executor's file-order rule was read (SKILL.md:89, 97, 115). |
| C-010 grade | A's MEDIUM | Two of three advocates graded BLOCKING in both Round 2 and Round 3 (a safety boundary: tests must never touch real owner approvals); A's dissent is recorded in the finding. |
| INV-004 grade | C's MEDIUM (Round 3) | A and B folded it into M-5's fix; C agrees the hook belongs in the shared path and holds only that a separate finding would count one defect twice. |

## Risk Summary

| Change | Risk | Impact | Rollback |
|---|---|---|---|
| #5 | Medium | Task 16's order choice is open for the fix pass | Edit the finding text; no code touched |
| #8 | Medium | New refusal token not in requirements section 8.1 | Drop the sentence about the token |
| others | Low | Text of a findings list | Revert the file |

## Review Status
- Approval: auto-approved (non-interactive run)
- Timestamp: 2026-12-17T21:40:14Z
