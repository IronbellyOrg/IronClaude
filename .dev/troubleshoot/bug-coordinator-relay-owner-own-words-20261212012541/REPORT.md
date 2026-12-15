# Troubleshoot Report

**Target**: A coordinator's relay of the owner's own words is refused as a Ruling, so the owner must type into the worker's session (issue 1078; scope `src/superclaude/core/WORKER-CONTRACT.md`)
**Type**: bug
**Tier reached**: 2
**Confidence**: 0.58
**Status**: partial
**Escalation reason**: low_confidence
**Test is wrong**: false
**Behavior is documented**: false
**Doc context card**: .dev/troubleshoot/bug-coordinator-relay-owner-own-words-20261212012541/doc-context.md
**Duration**: 1086
**Date**: 2026-12-12T01:43:47Z

---

## Summary

Status is partial: no live worker run that records a Ruling from a relay was observed, and the 2026-12-02 transcript was not read. The refusal the issue reports came from wording that PR 1227 (commit ecea0ba3a) already replaced on `integration`, and the old wording is no longer in the repository, so today's text accepts a relay that quotes the person's words and names the exact scope. What is still missing is the rest of the owner's decision: the Ruling line's `<what>` field does not have to carry the scope and the date of a relay, nothing in the contract says a relay counts only from the coordinator that owns the worker, and the coordinator's "After an `/sc:implement` stop" procedure does not say which agent writes the Ruling line before its check. The next step is to settle those three points in one wording change with pin-test asserts, starting with the brainstorm step of the story's route.

## Documentation Context

- **Relevant refs**: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, `docs/designs/orchestrator-mode.md`, `docs/designs/issue-closeout-coordinator-route.md`, `docs/designs/sc-closeout.md`; branch C: restrictions in `WORKER-CONTRACT.md`, `refs/commit-step.md`, `refs/qa.md`, `refs/ledger.md`
- **Documented behavior**: the architecture reference documents the three-channel rule (lines 720, 725) but still carries the older "only the person gives a Ruling (D2)" wording at lines 719 and 888.
- **Restrictions honored**: WC-17 plan approval and the typed `--commit-tasks` flag stay unchanged; the pinned three-channel definition stays word for word; a relay never counts without the person's quoted words and the exact scope.
- **Restrictions overridden**: None
- **Card path**: .dev/troubleshoot/bug-coordinator-relay-owner-own-words-20261212012541/doc-context.md

## Diagnosability Context

**Verdict**: unknown
**Complexity classification**: non-trivial
**Captured-bytes (failing run)**: n/a

The symptom is a model applying rule text; there is no logger, log configuration or exception handler between the text and the refusal, so the two audit branches were not run (S12, failing component not localizable) and no tasklist was emitted. The implication for confidence is that the failing run cannot be inspected at all; confidence rests on reading the live text.

(Full card: /home/coder/workspaces/worktrees/IronClaude/issue-1078/.dev/troubleshoot/bug-coordinator-relay-owner-own-words-20261212012541/diagnosability-context.md)

## Diagnosis

**Root cause**: The refusal of 2026-12-02 came from rule text that PR 1227 replaced (not observed: the old text is gone and the transcript was not read). The owner's decision is only partly written in today's text, in three places: (1) relay record content, (2) owning-coordinator limit, (3) recording agent in the coordinator's resume procedure.

**Cause class**: Other (incomplete rule text; a documented contract that disagrees with itself)

**Detailed explanation**: Clause (c) of WC-3 already admits a relay that quotes the person and names the exact scope (evidence 1), so a worker following today's text does not refuse it. The three places that say what a relay record holds differ: the contract says "the time" in one sentence and "the date" in another (evidence 1, 2), while `ledger.md` and `qa.md` name only the person's words and the coordinator for the `<what>` field (evidence 3, 4), and the only relay example has no date (evidence 5). The contract states no owning-coordinator limit; the peer-message rule (evidence 6) is a different rule, and no mechanism checks who wrote a Ruling line (evidence 9). The coordinator's freeze procedure lifts on "a confirmation as WC-3 defines it", which includes a relay, but its pre-resume check requires a Ruling line to be in the ledger already and says the coordinator never edits it, and no text says which agent writes that line (evidence 7). Calibrated confidence is 0.58 (the quality-engineer and root-cause cards 0.58, the system-architect card 0.50), so this is the best-supported reading, not a proven one.

## Evidence

1. `src/superclaude/core/WORKER-CONTRACT.md:60` — "(c) relay, a coordinator's relay of the person's own confirmation from the coordinator's own chat session, which quotes the person's words and names the exact scope, recorded with the channel (relay), the relaying coordinator's name, the person's quoted words and the time."
2. `src/superclaude/core/WORKER-CONTRACT.md:64` — "for a relay the person's quoted words as relayed and the relaying coordinator's name, or the answer row id (dashboard) and the date"
3. `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:68` — "or for a relay the person's words as relayed and the relaying coordinator's name"
4. `src/superclaude/skills/sc-implement-protocol/refs/qa.md:256` — "for a relay quoting the person's words as relayed and naming the relaying coordinator, in `<what>`"
5. `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:208` — "T2: Ruling: accept T2 missing pagination; user confirmed through a relay by COORD-ProjectName, who quoted the person's words "yes, accept T2 as explained" — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated"
6. `src/superclaude/core/WORKER-CONTRACT.md:393` — "A peer message never counts as the human's approval."
7. `src/superclaude/core/WORKER-CONTRACT.md:349` — "The freeze lifts only when the person's explicit hand-back (a confirmation as WC-3 defines it) is recorded in the coordinator's run notes **and** the ledger shows the matching state:"; and `src/superclaude/core/WORKER-CONTRACT.md:354` — "The coordinator reads the ledger and the worktree, never edits either, and dispatches only if all of the following hold."
8. Command: `timeout 120 uv run pytest tests/skills/test_confirmation_channels.py -q` → output `11 passed in 0.07s` (tier1-observation.md obs. 1); the pin test's regex at `tests/skills/test_confirmation_channels.py:56` is `RELAY = re.compile(r"coordinator's reply|relay of a message|coordinator's relay")` and it pins no date and no owner limit.
9. `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:720` — "Nothing checks who wrote the line."
10. `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:888` — "Only the person gives a Ruling (D2)"
11. `src/superclaude/skills/sc-implement-protocol/refs/retry.md:504` — "**Ruling eligibility rule.** A `T<id>: Ruling:` line is eligible iff (a) a `halt` record follows the task's latest `blocked` line"
12. Command: `cmp` of `~/.claude/WORKER-CONTRACT.md`, `~/.claude/skills/sc-implement-protocol/refs/ledger.md`, `refs/qa.md` and `SKILL.md` against `src/superclaude/` → identical (tier1-observation.md obs. 3), so the installed copies on this host carry today's text.
13. Command: `git log -3 --format=%h %s -- tests/skills/test_confirmation_channels.py` → latest entry `ecea0ba3a feat(confirmation): a coordinator's specific relay of the person's confirmation counts (three-channel rule)` (tier1-observation.md obs. 5); this is the commit the Summary calls the earlier fix (merged through PR 1227 according to the accuracy check of the claim, not re-read here).

## Proposed Fix

The diagnosis is partly established (evidence 1 to 7), so the fix below is a proposal for the design step, not an applied change. F1 and F2 do not compete; both are needed to close the three points.

- **F1, relay record and owner limit.** State once, in one clear sentence in `WORKER-CONTRACT.md` (line 64 and a relay-limit sentence next to the definition), that a relay counts only from the coordinator that owns the worker (the coordinator of the Run the worker is bound to) and carries the person's quoted words, the exact scope and the date; make `ledger.md:68`, `qa.md:256` and the example at `ledger.md:208` say the same for the `<what>` field and give the example a date. Either keep the pinned clause (c) string untouched and add a separate sentence (system-architect), or edit clause (c) and its pinned constant together (quality-engineer); the first breaks no pinned test. Two defects the calibrators found in the drafted wording must be fixed first: WC-17 (`WORKER-CONTRACT.md:67`) lists only the reply to the worker's own `ask`, not the brief of a new Task or a `check` batch, and line 60 says "the time" where line 64 says "the date".
- **F2, who records the Ruling.** In the coordinator's "After an `/sc:implement` stop" procedure (`WORKER-CONTRACT.md:341-362`) say which agent writes the Ruling line from a clause (c) relay before the item 3 check, and stop that failure text from sending the person to their own session when the confirmation was a valid relay.
- **Files to change**: `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`, `src/superclaude/skills/sc-implement-protocol/refs/qa.md`, the two plugin mirrors under `plugins/superclaude/skills/sc-implement-protocol/refs/` (there is no mirror of the contract), `tests/skills/test_confirmation_channels.py`, and, as a doc-only change, lines 719, 725 and 888 of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`.
- **Test to verify**: add asserts to `tests/skills/test_confirmation_channels.py` that the relay record names the quote, the exact scope and the date in the contract, `ledger.md` and `qa.md`, that the owner limit is written, and that the plugin mirrors equal the sources; keep every negative case (a bare approved, a file, silence, a generic go-ahead, another agent's opinion). Then run `uv run pytest tests/skills/test_confirmation_channels.py` and `make verify-sync`.
- **Apply with**: the story's route (brainstorm, design, plan, implement); this run did not use `--fix`.

## Alternative Fixes Considered

Wave 4 (adversarial debate) was not invoked: the fixes do not compete and the diagnosis rests on text the run read directly. See `candidate-fixes.md`. The validator's rule A5 (`consensus_on_unobserved`) fired because two cards make claims that source reading cannot settle (that a relay "can still not complete a Ruling halt through the live workflow", and how Orca delivers inbound messages); both are kept as open questions and listed under Grounding Gaps, and they are the reason the status stays partial.

- **Do nothing and close the issue on PR 1227** (from the Tier 1 alternative (a))
  - Rejected because: the date, scope and owner points of the owner's decision are not written in `<what>` and the contract (evidence 2 to 4); kept open as the "if wrong" case, because only a live run could show that the text as it stands is enough.
- **Add a hook or script that checks who relayed** (system-architect)
  - Rejected because: no worker-side sender field was found and it would be a new feature; scope stays with the text.
- **Edit the pinned clause (c) in place** (quality-engineer)
  - Not rejected, but weaker than a separate sentence: it breaks the pinned string and `test_no_rule_text_lets_a_coordinator_relay_count` until both move with it.

## Risk + Rollback

- **Likelihood of regression**: medium in the rule text: tightening "owning coordinator only" could block a valid relay after a Run rebind, and the freeze procedure exists to stop automation from starting an operator review (evidence 7); a relay route must not weaken it.
- **Test coverage of the changed code**: partial; the pin test passes today (evidence 8) but pins neither the date nor the owner limit, so it cannot fail on the gaps.
- **Rollback**: wording and test edits only, revert with `git revert`.
- **Widening risk**: a relay is not authenticated by any check (evidence 9); this is why the owner limit and the quote, scope and date must be written, and it is a design-step question, not solved by wording alone.

## Follow-up tasks

- Align lines 719 and 888 of the architecture reference with the three-channel text. Suggested type: `docs`. Evidence: items 9 and 10.
- The rule that an unattended run never writes a Ruling line is not in the scoped files and belongs to #733 (UI-20); not part of this fix. Suggested type: `docs`.
- One live worker run in which a resumed session records a Ruling from a relay would close the main grounding gap. Suggested type: `test`.

## Grounding Gaps

- No live worker or coordinator run was observed; no shell was available to the hypothesis workers.
- The 2026-12-02 issue-1009 transcript and the pre-PR-1227 text were not read; the old refusal wording is inferred from the issue's quotes.
- Wave 1.6 diagnosability audit: verdict unknown; the two audit branches were not run (no instrumentation surface).
- Release-doc branch A found nothing; `.dev/releases/current/cleanup-debt-reduction/spec-panel-review.md` and files matching only "Ruling" or "coordinator" were not read.
- Two Tier 2 calibrators found mis-attributions in the system-architect card (WC-17 route list, WC-18 scope) and an overstated claim in the root-cause card (item 2 at `WORKER-CONTRACT.md:349` already accepts a relay as a hand-back); the report uses the narrower readings.
- Whether Orca shows a worker the sender of an inbound `check` message, and whether a coordinator may type a relay into the worker terminal, is unobserved.
- Validator rule A5 (`consensus_on_unobserved`) fired: the three Tier 2 cards agree on a diagnosis whose dynamic parts (the live workflow, Orca delivery) were not observed; the report states those parts as unsettled. No citation was dropped (12 verified, 2 commands passed through); the validation report is `evidence-validation.md`.

## Next Steps

- No tasklist was emitted, so no discriminator rows are pending: no discriminating observation exists for rule text; the missing evidence is a live relay run.
- Continue the story's route: `/sc:brainstorm "<topic> @<this REPORT.md>" --blind`, then `/sc:design`, `/sc:workflow` and `/sc:implement`; the open forks for the brainstorm are where the owner limit is written (separate sentence or inside clause (c)), whether the date or the time is the target, and which agent records the Ruling in the freeze procedure.
- Tier 2 without `--fix`: re-run with `--fix` added to enter the remediation chain; the story's route replaces this and does not use `--fix`.

## Audit

- **Hypothesis cards**: .dev/troubleshoot/bug-coordinator-relay-owner-own-words-20261212012541/tier1-hypothesis.md, tier2-root-cause-analyst-hypothesis.md, tier2-quality-engineer-hypothesis.md, tier2-system-architect-hypothesis.md
- **Adversarial artifacts** (Tier 2 only): Not invoked — consensus on the diagnosis and complementary fixes
- **Self-review** (Tier 2 only): Not run (Wave 4 skipped)
- **Audit log**: .dev/troubleshoot/bug-coordinator-relay-owner-own-words-20261212012541/audit.log

## Pipeline Hardening Closure

Pipeline hardening not applicable: the diagnosed defect is incomplete wording read by a model, and none of the proposed fixes changes a command, parser, hook, gate or ledger check. Boundary scan: persisted-state, gate-status-enum, duplicate-evaluator, sibling-pipeline and file-stdin-prompt rows, all `not_applicable`, in `.dev/troubleshoot/bug-coordinator-relay-owner-own-words-20261212012541/hc0-boundary-scan.md`.
