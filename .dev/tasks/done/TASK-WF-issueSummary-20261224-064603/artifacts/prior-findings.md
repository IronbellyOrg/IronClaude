```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.83
citations_total: 24
citations_revalidated: 24
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this checks the plan for issue 1694 (four faults in two scripts and three leftovers) before any code is written. Two reviewers, then a merge of their cards, found the plan right about which code to change but incomplete in three places.
What each answer does: No answer needed. The plan step repairs the three blocking points next.
Risks: the third point (a password reaching a saved reply file) is not proven: nobody confirmed that the model command copies the gateway error text into its output. The reviewer labelled "haiku" was answered by a different model (gpt-6.1-sol).

## Verdict: the plan FAILS until three blocking points are fixed

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-062055/TASK-WF-issueSummary-20261224-062055.md` (called "plan" below). Spec: `source.md` beside it.

| ID | Grade | Finding | Evidence | Correction |
|---|---|---|---|---|
| F1 | Blocking (Missing) | Task 6 never tells the claim to wait for the list builder or the 20 minute timer before adding the list, so the list can be dropped with no warning. | plan:86; plan:89; plan:21; `src/superclaude/skills/sc-issue-protocol/refs/claim.md:105` | State the wait (also for the second start), pass the timer a Bash timeout above 1200 seconds, always use a reply that already arrived, and on an early timer cut start a second timer for the time left; if that is cut too, go on without the list and say so. Cover the wait in the static test. |
| F2 | Blocking (Missing) | No acceptance check requires a practice row that lacks the `isolated` field, although Task 3 says it must be refused. | plan:52; plan:55 | Require the absent-field case beside `isolated: false` at the gold build, the scoring and the skip. |
| F3 | Blocking (Safety, unverified) | The proxy's "gateway unreachable" text holds the full address, and the study script saves the model's reply and output, so a password can be saved. | `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:75`; `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:1247`; `eval_allowed_files.py:1165` | Keep the user name and password out of everything the study script saves, including `--shared-log` runs, and test it with made-up credentials. Two places can do it: the proxy's error text (the advocates' preference) or a mask on the call's captured output inside the study script (see below). |
| F4 | Note | The real-proxy test can stop the proxy before the address is printed. | `local-gateway-alias-proxy.py:1157`; plan:33 | Wait for the printed start line. |
| F5 | Note | An empty password or user part is not skipped, so a replacement could rewrite every `@`. | plan:29 | Mask a part only when it is not empty. |
| F6 | Note | The reviewers' coverage table left out two safety rules of the spec; the plan itself bans test runs. | source.md:17 | Record only. |

**Where F3 should be fixed (orchestrator's note, not a debated point).** The coordinator's direction of 2026-12-24, in this worker's brief (not a repository file), for this issue says "Change the scripts only; run no eval." and "Touch only what this issue needs". A mask inside the study script that replaces the user part of any `http://` or `https://` address needs no knowledge of the gateway, so it also covers `--shared-log` runs, which was the advocates' reason for choosing the proxy. It is therefore the recommended repair.

## Invariant probe

Four unaddressed points, none HIGH: shared-log replies (folded into F3), an early-cut timer and a late-arriving reply (folded into F1), an empty user part (folded into F5).

## Inferred requirements (Pass 2)

The spec holds no labelled requirement IDs: 11 inferred, 7 matched by the word-overlap rule (coverage 0.6364). All 11 quotes are from the spec lines shown.

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | "Hide the user name and password in every gateway address before it stays in a saved log, including addresses on this machine." | source.md:41 | Task 1 |
| INF-002 | "Escape the vertical bar in file names when the table is written." | source.md:41 | Task 4 |
| INF-003 | "Give an answer that the claim check refuses no points while still counting it as answered" | source.md:41 | Task 2 |
| INF-004 | "refuse practice-run rows when the correct-answer list is built, when rows are scored and when a call is skipped as done." | source.md:41 | Task 3 |
| INF-005 | "Each fix needs a test." | source.md:41 | none by the rule; Tasks 1 to 5 name tests |
| INF-006 | "old wording in shared templates" | source.md:41 | none by the rule; Task 7 |
| INF-007 | "a file permission side effect" | source.md:41 | none by the rule; Task 5 |
| INF-008 | "a missing time limit." | source.md:41 | Task 6 |
| INF-009 | "The saved test files must not be edited, re-locked or re-scored" | source.md:17 | Task 3 |
| INF-010 | "Run after editing anything under `src/superclaude/`." | source.md:55 | Task 3 |
| INF-011 | "confirm the old evaluation lock fails as expected without changing historical results; exclude a new evaluation run." | source.md:32 | none by the rule; Task 3 |

## How this was reviewed

- Tier 2 because the spec has no labelled IDs. Panel `@wonsol`, two reviewers: analyzer (claude-sonnet-5-6) and testing (asked for claude-haiku-5-5, served by gpt-6.1-sol). Third slot had no model.
- Merge: `sc-adversarial-protocol`, two rounds plus a short forced round on layout; agreement 0.889; base card 1.
- Degraded: code index unusable (`graph:parse_failed`); executor model class not resolved, so the writer's model class may also have reviewed; reviewer identity mismatch as above; the merge judge's identity is unknown; both scoring passes were made by one agent.
- One timer check was run: a background `sleep 150` outlived the 2 minute default. 20 minutes was not tested.
