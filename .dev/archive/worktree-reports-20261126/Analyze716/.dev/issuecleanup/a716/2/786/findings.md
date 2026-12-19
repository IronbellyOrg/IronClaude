# Findings: issue #786 (C5) Orca Run lifecycle: create once, rebind after a restart

Checked against master `f2894fc44` (worktree HEAD, 2026-11-24). Read-only. Plan files read from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/`.

## Relevancy

The need is real and has been seen live; no coordinator code that does it exists.

- Nothing on master creates, reuses or rebinds a Run for the coordinator. A search of `src/` for `run-use`, `run-create`, `run-current` finds only: `src/superclaude/cli/observe/adapter.py:34-50` (`FORBIDDEN_PREFIXES` includes `run-use` and `run-create`, so the observer never binds), `src/superclaude/cli/observe/commands.py:94` (comment: observer never runs run-use), `src/superclaude/cli/sweep/probes.py:50,304,398` (read-only `run-current`), `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1128` (`run-current --json`, else escalates `no_orca`) and `src/superclaude/hooks/scripts/launch-level-guard.sh:497` (allows `orchestration run-current`). WORKER-CONTRACT.md has no rule on when a Run is created, reused or switched (only "one Run inbox" at line 104 and the WC-16 loop at line 288).
- The defect the item guards against is current: issue #755 (open) records that on 2026-11-23 the standing coordinator got `consumer_fenced` ("worker-start needs the coordinator bound to the Run"), ran `run-create` without first running `run-current`, and ended with split Runs and an unreadable worker inbox.
- Orca's own guide, read this run with `orca skills get orchestration` (`/tmp/a716-orca-orch.md` lines 116-120), says "After a restart, resume your own Run with `run-use --id <run_id>`". `orca orchestration --help` lists `run-create`, `run-use`, `run-current`, `run-list`, `run-show`. So the verbs and the restart rule exist in today's Orca. The item's stale-evidence worry (the 2026-11-04 memory note, 20 days old) is lifted for the rebind rule; whether a restart in a new terminal still yields `consumer_fenced` on `worker-start` is shown by #755 (2026-11-23) but I did not run a restart test: UNVERIFIED.
- The plan keeps it as needed: FR-34 (SPEC.md:236) restarts a dead coordinator with a resume wake, at most 3 times; a resumed coordinator that cannot rebind cannot start or settle anything. SPEC.md:668 lists "U5 mailbox from outside a Run" as UNVERIFIED and still open.
- No PR delivers it (umbrella review of 2026-11-24 found none).

## Value

- Gives: a restart or resume ends with the same Run bound (`run-current` names it) and no `consumer_fenced`, so heartbeats and `worker_done` messages keep arriving after a restart. It also makes closeout work: `sc-closeout-protocol/scripts/settle.sh:1128` needs a bound Run.
- Depends on it: FR-34's restart (S15a), C7 (#788 worker start), C19 (#800 settle each worker), C13 and every wait on a Run inbox.
- Without it: a resumed coordinator is stuck or, as in #755, makes extra Runs and loses the inbox of the first one. That has already happened once on a real issue.
- Caveat: the item says "creates an Orca Run on first start". Whether one Run per project is the right rule is the open question in #755; building C5 before that is answered would bake the choice in.

## Contradictions

- Open decision overlap, not a settled contradiction: C5 assumes one Run per repo ("creates or reuses one Orca Run for its repo"). #755 (open) has "Done when" item 2, a written comparison of one Run per project versus several, and item 3, rules in WORKER-CONTRACT.md that say when a Run is created, reused or switched. The plan has no Run-count rule (SPEC.md and DECISIONS.md grep: no hit for "one Run per" or "run-create"). The owner has not decided; #755 item 5 needs a recorded owner decision.
- Read-only rule: the item's watch-out says observer and sweep must never call `run-use` or `run-create`. That matches the code (`observe/adapter.py:43-44`, techref `OBSERVER-SWEEP-DASHBOARD-TECHNICAL-REFERENCE.md:972` "forbidden (run-use, run-create)"). It also constrains #757 (a model-free scheduled wake task must only read). No contradiction, but the C5 code must stay out of the sweep and observer packages.
- Stage order: FR-34 and the whole restart live in S15 (SPEC.md:499), after S14 (skill) after S13. The umbrella's review lists C5 in Phase 2 and says its check "needs the coordinator's own worker start" (C7). The item's "Done when" (kill-and-restart test ends with the same Run and a `worker-start` not refused) cannot run until C7 or an equivalent worker start exists.
- FR-34 says until Coder 516 the duty holder is `ORCH-IronClaude` and nothing restarts (SPEC.md:236). C5's restart test depends on that gate: UNVERIFIED whether Coder 516 has landed (other repository).
- WORKER-CONTRACT.md:7 and WC-13 (line 63) say workers never create Orca fan-out; C5 is coordinator-only. No clash.
- None otherwise found after reading SPEC.md:236, 497-499, 668, 708, DECISIONS.md (grep "run-use|run-current|run-create" returned no plan decision) and WORKER-CONTRACT.md:104, 288.

## Conflicts with other open issues

- #755 (Coordinator created multiple Orca Runs; set a Run rule): strong overlap. Its items 3-4 (state the Run rule, test `run-use` switching with disposable workers) are the rule and test that C5 needs; C5's "Done when" restart test is one half of #755's item 4. Whichever lands first sets the rule the other must follow.
- #788 (C7, worker start): blocked by / blocks. C5's check uses a worker start; C7 needs a bound Run.
- #800 (C19, settle each worker) and #771 (wire closeout/worktrees into the coordinator's finish): blocked by. Both need a bound Run.
- #785 (C4, load Orca's skill): related. The loaded guide's Run text feeds this rule.
- #757 (coordinator sweep outside the session) and #765 (stop the message watch being killed under low memory) and #767 (coordinator compacts too often): related. Each can force a restart, which is when C5's rebind is needed. #757 must not bind Runs.
- #770 (watcher hands claims to the coordinator): related. Adoption of a claim needs a bound Run first.
- #782 (C1): blocked by (skill must exist).
- #716: parent.

## Recommended priority

P2. The failure is real and was seen on 2026-11-23, but the fix needs the skill and a worker start, and the cheap half (a written Run rule in WORKER-CONTRACT.md) belongs to #755.

## Recommended complexity and size

medium, M. Run create-or-reuse logic, a stored Run id, rebind before any mutation, and a kill-and-restart test against a live Orca with disposable workers (the plan itself lists the transport tests as unverified).

## Suggested action

keep open with changes: (1) sequence it after #755's Run rule and owner decision and cite #755 as its source of the rule (check `run-current` and `run-list` before any `run-create`); (2) change "creates an Orca Run on first start" to "reuses the Run named in its state record, else follows #755's rule"; (3) drop the stale "UNVERIFIED against today's Orca" note for the rebind rule, since Orca's guide lines 116-120 now state it; (4) name C7 (#788) as the blocker for the "worker-start not refused" half of the test.
