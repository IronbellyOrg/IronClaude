```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.82   # mean of the two blind reviewer-card calibrations (0.80, 0.84)
citations_total: 83
citations_revalidated: 83
citations_dropped: 0          # zero-drop-flag: true (a zero-drop pass is an audit flag, not proof)
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
finding_counts: {blocking: 2, label_high: 0, medium: 7, note: 3}
```

## In plain words

Background: This reviews the regenerated plan for fixing the ledger command that refuses the owner's plain chat answers. Two independent readers checked it against its specification, and a separate pass read the first plan's four blocking defects against the new text. All four are repaired in the plan text.
What each answer does: No answer needed. The plan still fails this review (2 blocking findings); the workflow repairs the blocking findings on a copy of the plan, then the Medium findings once, then reviews again.
Risks: Implementing the plan as written would run a replay that cannot pass its own owner-record check (and, if rooted the obvious way, would write to the live ledger before the fix is merged), and would leave other lines of the requirements file and the reference page contradicting the new rule.

## Coverage matrix

Plan: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-203531/TASK-WF-remediationSourc-20261222-203531.md` (PLAN). Source: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-203531/source.md` (SRC). Parsed matching is exact requirement-id equality.

| Requirement | Source line | Tasks with exact id | Method |
|---|---|---|---|
| REQ-1628001 | SRC:25 | Task 3 | exact |
| REQ-1628002 | SRC:26 | Task 3 | exact |
| REQ-1628003 | SRC:27 | Task 3 | exact |
| REQ-1628004 | SRC:28 | Tasks 1, 3 | exact |
| REQ-1628005 | SRC:29 | Tasks 3, 5 | exact |
| REQ-1628006 | SRC:30 | Task 4 | exact |
| REQ-1628007 | SRC:31 | Task 5 | exact |
| REQ-1628008 | SRC:32 | Constraints (deferral bullet) | exact |

Parsed coverage: 8/8 = 1.0. Union coverage: 31/41 = 0.7561 (23 of 33 inferred rows match one task or the Constraints block; the single-item test under-reports feedback bullets whose fix is carried by several tasks). Unmapped union 10 of 41, so S_dev_density = 0.244. Thirty-three inferred rows exceed eight parsed rows, so the sparse-label guard forced independent review.

## Inferred requirements (Pass 2)

Quotes are verbatim substrings of the pinned source lines (the independent validator confirmed all 33); matching was computed against each whole line (`t1-card.md`); threshold 0.6 content-word containment in one task or the Constraints block.

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | "pure rule `relay_target`, the fit test" | SRC:11 | Task 1, 0.895 |
| INF-002 | "a separate forward-pass reader `_relays_before` called after `_owner_record`" | SRC:12 | Task 3, 0.732 |
| INF-003 | "failing-first tests (the matrix and additional tests of the merged proposal" | SRC:13 | none, 0.562 |
| INF-004 | "bullet after the S14" | SRC:14 | Task 5, 0.929 |
| INF-005 | "one pointer line (scaffold; 25-line cap;" | SRC:15 | Task 5, 0.867 |
| INF-006 | "a `RULE_PHRASES` entry pinning the bullet" | SRC:16 | Task 5, 1.000 |
| INF-007 | "rewritten to the new rule." | SRC:17 | Task 6, 0.882 |
| INF-008 | "Files that MUST NOT change:" | SRC:19 | Constraints, 0.900 |
| INF-009 | "Regression gate for the implementation (from the Makefile and CLAUDE.md):" | SRC:34 | Task 6, 0.769 |
| INF-010 | "replay both real exchanges (record uuids above) through the real `superclaude asks answer` entrypoint against a COPY" | SRC:50 | Task 3, 0.690 |
| INF-011 | "a producer / transformer / consumer list for the relay window" | SRC:51 | Task 2, 0.840 |
| INF-012 | "run the classifier over a full real transcript slice (both windows)" | SRC:52 | Task 4, 0.857 |
| INF-013 | "independent reviewer: `/sc:reflect --mode post` and the pull request review monitor" | SRC:53 | Constraints, 0.706 |
| INF-014 | "Constraints: single closing-event builder; chat is the only written channel;" | SRC:57 | none, 0.452 (covered in the plan's Constraints) |
| INF-015 | "Out of scope (name them as follow-ups, do not implement):" | SRC:59 | Constraints, 0.647 |
| INF-016 | "F1 (Missing, HC1): the plan has no replay of both real exchanges" | SRC:67 | Task 3, 0.660 |
| INF-017 | "F2 (Missing, regression gate and HC5): the first plan never ran `make lint`" | SRC:68 | none, 0.492 |
| INF-018 | "F20 (Safety, Gate 0 wiring): the first plan placed the summary-record and sidechain-record refusals inside the reader" | SRC:69 | none, 0.536 |
| INF-019 | "F21 (Safety; the debate agreed medium, the invariant probe did not, so it is carried as blocking)" | SRC:70 | none, 0.579 |
| INF-020 | "F3: the candidate fields of the refusal omit the relay record uuid" | SRC:74 | none, 0.455 |
| INF-021 | "F4: the first plan described only the flattened-question label parser." | SRC:75 | Task 1, 0.600 |
| INF-022 | "F7: REQ-1628001 and REQ-1628008 had no id token in the plan" | SRC:76 | none, 0.500 |
| INF-023 | "F8: the first plan cited test rows" | SRC:77 | none, 0.556 |
| INF-024 | "F9: both window bounds refuse with `window_overflow`" | SRC:78 | Task 2, 0.667 |
| INF-025 | "F13: \"the module still imports no file, clock or Orca code\" named no check" | SRC:79 | none, 0.487 |
| INF-026 | "F22: the reader's compact-JSON byte filter does not parse owner records" | SRC:80 | none, 0.390 |
| INF-027 | "F6: the HC3 classifier log also lists" | SRC:84 | Task 4, 0.750 |
| INF-028 | "F11: failing-first evidence is recorded in `./artifacts/failing-first.log`" | SRC:85 | Task 3, 0.733 |
| INF-029 | "F14: say \"keep every existing assertion and add a `candidates` check\"" | SRC:86 | Task 3, 0.692 |
| INF-030 | "F16: `format_body` is at src/superclaude/cli/asks/relay.py:424" | SRC:87 | Task 2, 0.842 |
| INF-031 | "F17: Task 6 checks only the rule text changed with `git diff -U0`" | SRC:88 | Task 6, 0.722 |
| INF-032 | "F19: name the live Coordinator transcript and ledger sources" | SRC:89 | Task 3, 0.741 |
| INF-033 | "F23: pin a notice-delivered relay (SPEC:137) as not counted" | SRC:90 | Task 3, 0.630 |

The ten unmatched rows were each read against the plan text by the reviewers; the reviewers found the feedback items delivered, except where a finding below says otherwise.

## Findings

Merged from two independent reviewer cards (analyzer on the haiku-slot model, QA on the opus-slot model; the plan author's own class, sonnet, excluded) through the adversarial debate (13 of 13 points agreed; convergence formally blocked by one high-severity probe item, INV-001, which is carried into F1). Full wording is in `.dev/reflect/pre-remediationSourc-20261222203841/adversarial/merged-card.yaml`. SPEC = `.dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/adversarial/merged-output.md`.

Counts: 2 blocking, 7 medium, 3 note (label HIGH: 0).

### Blocking

Blocking (Decision) F1. The Task 3 replay on copies (PLAN:72) cannot pass as written. `_owner_record` refuses unless the record's `cwd` resolves to the checkout root and `sessionId` equals the transcript's file name (src/superclaude/cli/asks/decision_commands.py:470-477); the copied live records keep the live Coordinator `cwd`. A fake git runner or scratch repository rooted at a copy therefore fails the check, and rooting it at the live path makes `dest = checkout.source_path` the live ledger (src/superclaude/cli/asks/decision_commands.py:594-611), so the replay would append two closing lines to the live ledger before the fix is merged. The reverted-gate replay also needs a fresh copy, because a rerun on the already-closed copy takes the retry skip and returns exit 0 `duplicate` (src/superclaude/cli/asks/decision_commands.py:635-640). The whole-file sha256 clause also fails on its own: the live transcript and ledger are still being written. Fix, in Task 3: copy the transcript under its own file name with the ledger and every source the fold reads; rewrite only the `"cwd"` key to the temporary Coordinator root; keep the real owner-record check on; root the fake git runner or scratch repository at the temporary folder and assert `checkout.source_path` is under it; check at least 2 outstanding entries in the copy; run the forward pass on one copy and the reverted-gate pass on a second fresh copy made before it; and replace the live sha256 clause by a byte-prefix hash (record each live file's byte size at copy time).

Blocking (Decision) F3. The requirements file states the old whole-ledger rule in four more places besides line 484: `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` lines 204, 455, 503 and 672; Task 6's third bullet allows hunks only inside the 7.5 rule, the exit-2 row and the refusal-key rows (PLAN:109-111), so the two acceptance checks conflict and the Goal ("the documented rule ... matches the new behaviour", PLAN:15) cannot be met. The damage rule of docs/reference/decision-ledger.md:129 (and the `damaged_source` row at :122) also states the old whole-source behaviour for a no-code record, while the relay path exits 3 only when a relayed id does not resolve (SPEC:53). Fix: list the four requirements lines, decision-ledger.md:122 and :129, and the new exit-2 row for the owner-record refusal token (F9) as rows to rewrite, extend the allowed-hunk list, and rewrite :129 to separate the sole-open path from the relay path.

### Medium

- F2. Task 6's sweep-file check compares against `HEAD` (PLAN:112) while source.md:68 asks for the base commit; with per-task commits `HEAD` moves and an earlier edit of the sweep prefix tuple passes, and tests/sweep/test_asks.py:2489-2501 does not fail when `<task-notification>` is added to the sweep tuple. The harm is conditional on `--commit-tasks`. Fix: diff against the base commit recorded before Task 1, and write the expected base outcome of the sweep detector for `<task-notification>` records into the Task 4 classifier log.
- F4. A relayed ask whose ledger row has no code must still count as a competitor (SPEC:40; src/superclaude/cli/asks/decision_commands.py:620 filters by code); no acceptance criterion or mutant checks it, and the specification contradicts itself (SPEC:33 against SPEC:40). Fix: a Task 3 guard row ("refused `several_fit`"), the mutant "competitors filtered by code" in Task 4, and a statement in Task 2 that SPEC:40 wins.
- F5. No implementation task tells the reader to skip relay records whose `sessionId` differs from the owner's, yet Task 4 tests it (SPEC:147; PLAN:46, PLAN:80). Fix: add the rule and a check to Task 2, or narrow the Task 4 test.
- F6. Mutant and failing-first claims of Tasks 1 to 3 have no evidence artifact (PLAN:34, PLAN:38, PLAN:49, PLAN:55, PLAN:67, PLAN:83). Fix: make `t4-mutants.md` the single mutant log and append the base-code runs of the Task 1 and Task 2 tests to `failing-first.log`.
- F7. The plan puts the live transcript under the Coordinator checkout's `.claude/projects` folder (PLAN:63); it is under the home folder (.dev/troubleshoot/bug-asks-answer-refuses-plain-20261222182908/tier1-observation.md:26; src/superclaude/cli/asks/decision_commands.py:429-434), and it is still growing, so the fixed "88 MB" is wrong. Fix: name the full path, check it exists and holds both owner records, drop the fixed size.
- F9. The new owner-record refusal (summary record, sidechain record) has no named exit code and reason token (PLAN:63, PLAN:68; src/superclaude/cli/asks/decision_commands.py:757-762). Fix: name the token in Task 3 and add its row to the Task 6 docs.
- F15. The Goal (PLAN:15) and source REQ-1628002 (SRC:26) say a reply that is itself a question is refused with a candidate list, but the plan keeps `context_request` without candidates (PLAN:67; src/superclaude/cli/asks/decision_commands.py:672-674; SPEC:44). Fix: reword the Goal and record in Constraints that SPEC:44 wins, unless the owner wants candidates for question replies.

### Note

- F8. Task 1's import base set omits `from __future__ import annotations` (src/superclaude/cli/asks/decision_match.py:17-25; PLAN:38); say the set is computed from the base commit.
- F10. Task 3 holds four deliverables and Task 2's fourth bullet does not say what the reader test observes (PLAN:59-74, PLAN:52); optionally split the replay into its own task and reword the bullet.
- F12. The Task 4 classifier run has no byte-prefix hash line, and the guard row for relay-looking text not at line start has no named check (PLAN:80-86; SPEC:148, SPEC:156).

Not carried as findings (listed in `adversarial/adversarial/refactor-plan.md`): probe items INV-004, INV-010 and INV-013 (medium) and several lower items.

## Review method and limits

- Tier 2 was forced by the sparse-label guard (33 inferred rows against 8 parsed), and independently by three rubric rows (3 domains, unmapped density 0.244, first calibrated confidence 0.74). Tier decision: `artifacts/tier_decision.yaml`.
- Reviewers: two, on the haiku-slot and opus-slot models; the plan author's class (sonnet) was removed from the pool and no other class alias exists. Calibrators ran on the sonnet slot, disjoint from the reviewers; the plan-card calibrator used the opus slot. The executor and the reviewer-card calibrators share a class, so the three-way partition is degraded.
- The panel engine (the default) fell back to the legacy rotation (`ExclusionExhausted` for the anchor slot with the executor class excluded, the same cell as the first run, not re-run; rule D4). Briefs are the legacy briefs.
- Reviewer identity is the requested alias only. Reviewer 1's card self-reports a different provider than its alias; independence is not claimed as verified.
- Adversarial merge: Steps 1-4 by the debate orchestrator (two advocates, two rounds, invariant probe, dual-pass scoring with the validator exit 0, refactor plan reviewed by an independent agent), Step 5 by a separate merge-executor. Round 2 advocates were fresh instances because messaging the round-1 agents was refused by the launch-level guard (`fallback_mode: true`). `merge_method` is `adversarial`; `adversarial/merged-verdict.yaml` holds the verdict.
- Open conflicts for the parent are listed in `adversarial/adversarial/refactor-plan.md` (F1 fix wording, F2 grade, probe items INV-004, INV-010, INV-013).
- Not checked: nothing was run (no tests, replays or mutants); the live ledger and transcript were read only for one record line each by the debate review. The code search service was unavailable, so grounding used Grep and Read (`degraded_components: auggie`); codegraph was fresh at the readiness check (own worktree, 1.6.2) and fed no count or severity.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 83` = 0.00 (the 33 inferred requirement rows are quote-pinned citations, not `[INFERRED]` report claims).

## Recommendations

### Recommendation R-001: Repair the two blocking findings in a revised copy of the plan

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-203531/TASK-WF-remediationSourc-20261222-203531.md (a revised copy, never in place)
- **Change:** Task 3 gets the working replay recipe (F1); Task 6 gets the complete list of documentation lines to rewrite and the matching allowed-hunk list (F3).
- **Verifier:** `uv run --no-project ~/.claude/skills/sc-workflow-protocol/scripts/remediate.py gate --root .` passes and a re-review shows F1 and F3 resolved.
- **Linked deviation(s):** F1, F3
- **Priority:** P0

### Recommendation R-002: Repair the seven Medium findings in the one Medium pass

- **File:** the same plan copy
- **Change:** the sweep-file base diff (F2), the code-less competitor guard and mutant (F4), the other-session reader rule (F5), one mutant and failing-first log (F6), the transcript path (F7), the refusal token (F9), the `?`-reply Goal wording (F15).
- **Verifier:** a final review reports none of these ids open.
- **Linked deviation(s):** F2, F4, F5, F6, F7, F9, F15
- **Priority:** P1

### Recommendation R-003: Leave the three notes as they are

- **File:** n/a
- **Change:** none; notes are never repaired (F8, F10, F12).
- **Verifier:** none
- **Linked deviation(s):** none
- **Priority:** P2
