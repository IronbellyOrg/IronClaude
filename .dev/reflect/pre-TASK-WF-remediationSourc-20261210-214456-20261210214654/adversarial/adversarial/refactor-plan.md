# Refactoring Plan: Merge into Base (Variant 1)

<!-- Step 4 of sc:adversarial Mode A, written by the debate orchestrator 2026-12-10T22:21Z. Base chosen in base-selection.md. Debate status: convergence 25/26 (96.2%), BLOCKED_BY_INVARIANTS on INV-001 and INV-009; both are carried into the merged card as findings (acknowledged, not resolved). -->

## Overview

- Base: Variant 1 (analyzer, Sonnet self-reported), final score 0.795.
- Incorporating strengths from: Variant 2 (qa), final score 0.639, and the Round 2.5 invariant probe (INV-001, INV-003, INV-006, INV-009).
- Planned changes: 10.
- Overall risk: Medium. Change 3 rewrites the blocking finding's remedy; the rest are wording corrections or appended findings.

### Rules for the merged findings block (apply to every finding, old and new)

- 1 to 8 citations per finding; role `plan` or `spec` only.
- Repo-relative paths. Plan: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md`. Spec: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/source.md`, and code under `src/...` as the base does.
- Code line numbers are those of origin/integration f4aa02101 (the plan's own convention, plan:19). Where the checkout differs, the citation range below covers both (probes.py `assigneeHandle` is :581 at integration and :579 in this checkout). Do not cite `src/superclaude/cli/asks/relay.py:51` or `src/superclaude/cli/asks/commands.py:50-52` in the block: they differ in this checkout (relay.py's child-sweep call is :44 here, and asks/commands.py here has no Run-discovery branch). Name them in body text only, marked "at integration".
- `claim` at most 300 characters. The claims written below were counted: F1 279, F9 191, F10 285, F11 230, F12 249.
- Every finding keeps its `lens` `reflect-pre`.
- The base's F2-F7 block entries are carried over verbatim; F8 is carried over verbatim; F1 is replaced (Changes 1-3).

## Planned Changes

### Change 1: Replace the F1 cause with the `assigneeHandle` mechanism (from Variant 2)

- **Source**: Variant 2, "F1 — Why the acceptance test does not establish the intended boundary", steps 2 and 3 (V2:24-25).
- **Target**: Base, Findings, F1 body (V1:25), first three sentences; and the F1 block entry (V1:50). Approach: **replace**.
- **Content**: Delete "In production `JOIN_PATH = "B"` (classify.py `:42`)". Write instead: "Orca records a worker's terminal handle, `assigneeHandle`, as its join key (probes.py:581 at integration), not a Claude session id, so the session-id join (classify.py:816-825) does not match Orca workers in practice and they go through the handle join. There a transcript whose tail is cut is never joined: it goes to `j.left[idx]` and returns (classify.py:768-777, :826-831)." Keep the rest of the base's mechanism text (probes.py:949; the unjoined loop :1068; Task 3's `and not stale`; the planned test passes only for a path-A tail or a complete tail with the flag forced on). Add one sentence from the debate (A-001, EQUAL 70%): nothing makes a handle equal to a session id impossible, so the path-B test stays required under either option.
- **Rationale**: Round 1 C-001, V2 95%; V1 conceded in round1-variant-1.md concession 1 and round2-variant-1.md point 1 (`JOIN_PATH` is read only at classify.py:894).
- **Risk**: Low. Same conclusion, correct evidence.

### Change 2: Reframe F1 as a scope decision in the source, keep it blocking and CRITICAL (from Variant 2, severity from Variant 1)

- **Source**: Variant 2, F1 rationale closing paragraph (V2:27); Variant 1 block grade (V1:50).
- **Target**: Base, F1 title and opening (V1:25) and the F1 block entry. Approach: **replace**.
- **Content**: Retitle F1 "F1 (Blocking, Decision, CRITICAL): the source's scope and its 'Orca-joined rows stay strict' rule do not describe the same set of sessions." Replace "is false in production" with: "source.md:3 states the outcome for long-idle sessions 'that Orca does not track'; source.md:11 and source.md:19 keep strict only 'Orca-joined rows (:1056-1059)', in the join-code sense. Read that way the plan's Constraint (plan:21) and Task 3 (plan:54) are literally true, but they do not deliver the source.md:3 outcome: Orca workers whose cut tail is not joined are excluded too." `"severity":"CRITICAL","blocking":true`; category stays `contradiction`.
- **Rationale**: C-013 V2 90% and A-002 V2 85% (V1 conceded the "false" wording, round2-variant-1.md point 3). X-001 V1 80%: refs/reviewer-spec.md:82 maps panel CRITICAL to `label_high`, and plan:81 does not reopen an ask that stays outside the tail (round2-variant-2.md point 4, V2 conceded).
- **Risk**: Low.

### Change 3: Fold INV-001 into F1 and make the remedy an owner choice between two options, with the live result (from the invariant probe)

- **Source**: invariant-probe.md INV-001 (HIGH, UNADDRESSED); orchestrator spot-check in its header; base F1 remedy (V1:25).
- **Target**: Base, F1 body, remedy sentences ("The owner must choose before Task 3 ..." through "... in `joins.left`."). Approach: **replace**.
- **Content**: Replace the base's "Before choosing, check from the recheck run ..." with the result of that check and the following:
  - Live data: in the recheck sweep output (`/tmp/recheck/out/sweep-stdout.json`, 21:42 snapshot) no Orca worker is joined at all. None of the 16 `orca:` rows has a join note, and all 387 transcript rows carry "could not join Orca workers to transcripts (tab map empty or stale)" (classify.py:917-918), so live `joins.left` and `joins.joined` are empty.
  - Option (a), exclude only when `stale and idx not in joins.left` (with a path-B test): keeps Orca workers strict whenever the handle join works, but on the live data it changes nothing, because nothing is in `joins.left`. It is vacuous live.
  - Option (b), accept the reach: drop the "Orca-joined rows are never excluded as stale" claim (plan:21) and widen the Task 1 sentence (plan:29) to say Orca workers idle past the window are left out too. Only (b) describes what the fix does on live data.
  - A guard by tab-map entry instead of by join does not help: `13857fc3` has a tab-map entry (its row carries "Orca pane session, not in scoped Runs", classify.py:923-924) and would stay unknown, so the live fix would not reach exit 1. `300123bf` has none. No join-based or tab-map-based guard keeps both the live fix and Orca workers strict.
  - State to the owner (A-003, EQUAL 70%): the design accepted the narrow risk because an S14 ask ends the last turn and is normally inside the tail (merged-output.md:63); that argument applies to Orca workers too, but an excluded worker loses its only coverage signal (classify.py:1057-1059) and a supervisor may be waiting on its Dispatch.
  - "The owner must choose (a) or (b) before Task 3 runs."
- **Block entry** (replaces V1:50):
  - `claim`: "Scope decision: source.md:3 limits the fix to sessions Orca does not track; :11 and :19 keep only join-code Orca-joined rows strict. Orca joins on assigneeHandle, so cut-tail worker transcripts stay unjoined and Task 3 excludes them; live, no worker is joined. Owner must choose."
  - `refs`: INF-001, INF-012, INF-022, INF-039.
  - `citations` (8): plan 21-21; plan 54-57; plan 29-29; spec source.md 3-3; spec source.md 11-11; spec source.md 19-19; spec `src/superclaude/cli/sweep/probes.py` 579-581 (quote `session_join=_text(_get(show, "dispatch", "assigneeHandle")),`); spec `src/superclaude/cli/sweep/classify.py` 758-777 (keep the base quote `j.left[idx] = NOTE_TAIL_ONLY if observable else NOTE_WINDOW_NOT_OBSERVABLE`).
- **Rationale**: debate-transcript.md Round 2.5 and Convergence Assessment (invariant gate BLOCKED on INV-001); C-002 V1 85% "but see INV-001"; C-012 V1 85% (both briefs asked for the live-id check; round2-variant-1.md new evidence, t1-card.md:112). Orchestrator re-read the two live rows in sweep-stdout.json at 22:20Z: `13857fc3` notes = could-not-join + "Orca pane session, not in scoped Runs"; `300123bf` notes = could-not-join + "earlier pane session not joinable"; 387 could-not-join strings.
- **Risk**: Medium. It turns the base's recommended guard into one of two options and names (b) as the only one that matches live data; the merged card must not present (a) as sufficient.

### Change 4: Correct "never relayed again" (from the debate)

- **Source**: diff-analysis.md shared-assumption row 6 (plan:81 reopens a `coverage_excluded` row seen again); round2-variant-2.md "Updated assessment of Variant 1".
- **Target**: Base, F1 body (V1:25 "and is never relayed again") and "Risks the plan does not fix", item 2 (V1:44). Approach: **replace**.
- **Content**: In both places write "is not relayed again while the ask stays outside the tail (plan:81 reopens the row only when the ask is seen again)".
- **Rationale**: C-011 V1 75% "corrected by plan:81"; V1 conceded (round1-variant-1.md concession 3; round2-variant-1.md point 2).
- **Risk**: Low.

### Change 5: Add the rollout limit as F9, MINOR (from Variant 2)

- **Source**: Variant 2, F2 (V2:19, V2:44).
- **Target**: Base, Findings, after F8; and the block. Approach: **append**.
- **Content**: Body "F9 (MINOR): source.md:13 says the fix reaches the automation only after a release and a Coder template update; the plan Goal (plan:15) repeats the other outcome limits but not this one. Add it to the Goal as an outcome limit, not as a release task."
- **Block entry**: id F9, MINOR, blocking false, category `missing-requirement`. `claim`: "The plan Goal omits the source's rollout limit: the fix reaches the automation only after a release and a Coder template update. Add it to the Goal as an outcome limit, not as a release task." `refs`: []. `citations` (2): spec source.md 13-13; plan 15-15.
- **Rationale**: C-010 V2 95%; V1 conceded (round1-variant-1.md concession 5). V2's third citation (coverage.yaml) is dropped: it is neither the plan nor the source.
- **Risk**: Low.

### Change 6: Add INV-009 as F10, MAJOR, non-blocking (from the invariant probe)

- **Source**: invariant-probe.md INV-009 (HIGH, UNADDRESSED).
- **Target**: Base, Findings, after F9; and the block. Approach: **append**.
- **Content**: Body "F10 (MAJOR, non-blocking): the Goal (plan:15) says the check can exit 1 when the excluded rows are the only thing holding coverage open. On live data that also needs gates the plan does not show: (G0) the fixed code installed for both the check and the child sweep it starts (`superclaude sweep run`, relay.py:51 at integration), which is the rollout limit of F9; (G1) Run resolution in the automation's own terminal (asks/commands.py:50-52 and :94-96 at integration); and (falsifier) live sessions over 4 MiB with no owner message in their last 4 MiB, such as `5aea13b8` (13.4 MB) and `9615084a` (23.5 MB), become coverage-unknown again and hold exit 0 for up to the sweep window after going idle. Name these in the Goal, or add a post-release live check that runs the precheck in the automation's terminal."
- **Block entry**: id F10, MAJOR, blocking false, category `missing-requirement`. `claim`: "The Goal says the check can exit 1, but that depends on gates the plan does not show: fixed code installed for the check and its child sweep, Run resolution in the automation's terminal, and live sessions over 4 MiB that can reopen the gate. Name them or add a post-release live check." `refs`: INF-001, INF-014. `citations` (3): plan 15-15; spec source.md 3-3; spec source.md 13-13.
- **Rationale**: debate-transcript.md Convergence Assessment (invariant gate BLOCKED on INV-009); graded MAJOR, not blocking, because the plan's Goal already says other gates hold exit 1 by design (plan:15), so the defect is an unstated dependency, not a wrong design.
- **Risk**: Low. Additive.

### Change 7: Add INV-003 as F11, MAJOR, non-blocking (from the invariant probe)

- **Source**: invariant-probe.md INV-003 (MEDIUM, UNADDRESSED).
- **Target**: Base, Findings, after F10; and the block. Approach: **append**. Also extend the base's Risks item 3 ("A shorter `--window` widens the exclusion", V1:45) with a pointer to F11.
- **Content**: Body "F11 (MAJOR, non-blocking): 'long-idle' in the title and Goal means older than the sweep window, `stale = last < ctx.window_start` (plan:54), and the window defaults to 6 h (`DEFAULT_WINDOW = "6h"`, sweep/commands.py:39); the relay starts the sweep with no `--window` (relay.py:51 at integration). So a session idle 6 hours, not 7 or 14 days like the live rows, is excluded. The Goal and the Task 1 sentence (plan:29) never say 6 h, and no test pins the default. State 6 h in the Task 1 sentence the owner approves and pin the default in a test."
- **Block entry**: id F11, MAJOR, blocking false, category `missing-requirement`. `claim`: "'Long-idle' means older than the sweep window, 6 h by default, and the relay passes no --window, so a session idle 6 h, not days, is excluded. The Goal and the Task 1 sentence never say 6 h; state it and pin the default in a test." `refs`: INF-001, INF-003, INF-015. `citations` (5): plan 15-15; plan 29-29; plan 54-54; spec source.md 3-3; spec `src/superclaude/cli/sweep/commands.py` 39-39 (quote `DEFAULT_WINDOW = "6h"`).
- **Rationale**: the owner approves the Task 1 sentence (plan:29) and should know the real threshold; MAJOR because it changes what the owner is approving, non-blocking because the formula itself is the source's (source.md:19).
- **Risk**: Low. Additive.

### Change 8: Add INV-006 as F12, MAJOR, non-blocking (from the invariant probe)

- **Source**: invariant-probe.md INV-006 (MEDIUM, UNADDRESSED).
- **Target**: Base, Findings, after F11; and the block. Approach: **append**.
- **Content**: Body "F12 (MAJOR, non-blocking): today no scan is complete, so the existing complete-scan rule (store.py:135-145: an unseen, in-scope, pending row closes as `reply_observed`) never runs live. Once the fix makes scans complete, the first complete scans will close every such ask as `reply_observed`, including asks that may only have scrolled out of the 4 MiB tail rather than been answered (the recheck simulation closed `85860f2c`, no transcript, and undelivered `5aea13b8` this way). Task 5 (plan:78) changes only excluded rows. Tell the owner before rollout; whether to change the rule is the owner's call."
- **Block entry**: id F12, MAJOR, blocking false, category `other`. `claim`: "The first complete scans let the existing rule close every unseen, in-scope pending ask as reply_observed, including asks that may only have scrolled out of the tail rather than been answered. The plan does not say so; tell the owner before rollout." `refs`: INF-005, INF-047. `citations` (4): plan 78-78; plan 81-81; spec source.md 21-21; spec `src/superclaude/cli/asks/store.py` 135-145 (quote `row["resolution"] = "reply_observed"`, line 143 in both trees).
- **Rationale**: INV-006 shows this closing is what lets the live check exit 1 (result.json pending_after), so it is part of the outcome the owner is approving.
- **Risk**: Low. Additive.

### Change 9: Keep the base's F2-F8 unchanged (base)

- **Source**: Base, Findings F2-F8 (V1:27-39) and block entries (V1:51-57).
- **Target**: Same places. Approach: none (carried over verbatim).
- **Content**: F2 MAJOR non-blocking; F3, F4, F5, F6, F7, F8 MINOR. F3 stays MINOR although the debate rated it a minor ambiguity only (C-004 V1 70%; diff-analysis "Held as ambiguity only").
- **Rationale**: C-003/X-002 V1 95%; C-005 V1 90%; C-006 V1 85%; C-007 and C-008 V1 80%; C-009/X-003 V1 90-95%; V2 conceded all of them (round1-variant-2.md concessions 1, 2, 5).
- **Risk**: Low.

### Change 10: Update the base's header lines (base)

- **Source**: Base, header (V1:10) and "Risks the plan does not fix" (V1:41-45).
- **Target**: Same places. Approach: **replace** (header) and **append** (risks).
- **Content**: Verdict line: "Verdict: FAIL, one blocking finding (F1, an owner scope decision). F2 and F10-F12 are MAJOR and non-blocking; F3-F9 are MINOR." Add a note under the verdict: "Unaddressed invariants from the merge debate: INV-001 (folded into F1) and INV-009 (F10)." In Risks, after item 3, add "See F11: the default window is 6 h."
- **Rationale**: keeps the card's summary consistent with the merged findings (IC of the merged card).
- **Risk**: Low.

## Changes NOT Being Made

| Diff point | Non-base approach | Rationale for keeping the base |
|---|---|---|
| S-004, X-001 | V2's HIGH/LOW table and its MAJOR grade for F1 | One scale; X-001 V1 80% (CRITICAL = `label_high`, refs/reviewer-spec.md:82); V2 conceded in round2-variant-2.md point 4 |
| S-005 | V2's Deviations table with the 4-category taxonomy | Unresolved (50%); only the findings-v2 block is parsed; adding the table would add a second severity scale to the merged card |
| S-002, X-002, X-003 | V2's adherence summary ("63 of 66 adherent", "Tasks 1-6 each cover their acceptance items") | Wrong for Task 1 and the Task 1 sentence (X-002, X-003 V1 95%; V2 conceded); the base's checked-and-correct list replaces it |
| S-007 | V2's code evidence as `/tmp/integ-src` paths in a table | Not repo-relative; S-007 V1 85% (V2 conceded) |
| C-002 | Base's option (a) as the recommended fix | Not kept as a recommendation: INV-001 shows it is vacuous on live data; it stays as one of two owner options (Change 3) |
| INV-002 | `joins.left` membership needs a worker-show handle, a current tab-map entry and the single scoped Run | Not a separate finding: it explains why option (a) reaches fewer workers, and INV-001 already shows the stronger live result (none are joined); one sentence would duplicate F1 |
| INV-004, INV-005, INV-008, INV-010 | Freshness without `age_ok`; excluded rows only in JSON; duplicate sids; simulation only at relay level | LOW in the probe. INV-005 is already stated in base F8 ("Excluded rows appear only in JSON"). The others do not change what the owner decides and the brief did not ask for them |
| INV-007 | Tasks 5 and 6 not needed for exit 1 | ADDRESSED in the probe |
| C-012 | V2's "the live ids were not checked" note | Superseded: the live result now sits in F1 (Change 3) |

## Risk Summary

| Change # | Risk | Impact if failed | Rollback |
|---|---|---|---|
| 1 | Low | F1 keeps a wrong cause | Restore the V1:25 sentence |
| 2 | Low | F1 read as a false plan sentence, not a scope decision | Restore V1's title |
| 3 | Medium | The merged card presents option (a) as enough and the owner approves a guard that does nothing live, or the 8-citation limit is exceeded | Restore V1:25 remedy text; keep the live-data paragraph |
| 4 | Low | Overstated ask loss | Restore V1 wording |
| 5 | Low | Additive | Remove F9 |
| 6 | Low | Additive; a citation would fail if relay.py or asks/commands.py lines were put in the block (they differ in this checkout) | Remove F10 |
| 7 | Low | Additive | Remove F11 |
| 8 | Low | Additive | Remove F12 |
| 9 | Low | None (verbatim carry-over) | n/a |
| 10 | Low | Header disagrees with findings | Restore V1:10 |

Validation for the merge executor: every block line parses as JSON; each finding has 1 to 8 citations with role `plan` or `spec` and a repo-relative path; every `claim` is at most 300 characters; exactly one finding is `blocking: true` (F1).

## Review Status

- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-10T22:21:00Z
