# Findings: issue #796 (C15) Plan request handling in the coordinator

Checked 2026-11-24 against master ancestor f2894fc44. Plan files read from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/` (read-only). Analyze run: `.dev/issuecleanup/a716/5/analyze/analyze-report.md`.

## Relevancy
The underlying need (an issue with no plan gets one) is real, but the mechanism this item builds on is gone.
- Not on master: `/sc:issue --plan` (0 hits for `--plan` in `src/superclaude/commands/issue.md`, `src/superclaude/skills/sc-issue-protocol/`), `plan_body.py`, `plan-check`, `held_incomplete`, `hold:plan`, `hold:backlog`, a plan-request wake item and `plan_stuck` (0 hits in `src/`; no plan-request code in `src/superclaude/cli/issue_watch/`). PR 690 (`/sc:issue --plan` and `--remaining`) was closed unmerged 2026-11-23T01:45:40Z.
- What exists instead: a worker writes the plan and asks for approval; the reply is checked with `check-approval` against the plan hash and issue (`src/superclaude/core/WORKER-CONTRACT.md:59` WC-17; `src/superclaude/cli/issue_pipeline/cli.py:77`). The watcher only starts approved issues.
- #716's own 2026-11-24 backlog review asks to "reconcile C15's plan-request mode (PR #690 is closed, unmerged and documented as not planned)" before commissioning it.
- The item cannot be built as written: its done-when needs `plan-check` (absent), the `/sc:issue --plan` call (absent) and the plan-request wake item from W2 (#810, absent).

## Value
- Gives: plan-less issues would get a plan without a person typing a command.
- Depends on it: nothing on master. W2's wake item would have its consumer here.
- Without it: a plan-less issue is handled by the claim worker's plan step and the person's plan approval (WC-17), or by a person running the plan step by hand. Nothing breaks. The edit-after-approval rule still holds because a body edit voids the approval (`src/superclaude/cli/issue_watch/predicates.py:237-259`, quoted in D01 VERDICT.md item 5).

## Contradictions
- R38 (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64`, owner 2026-11-21): "Clay's ... plan check, `hold:plan` and `hold:backlog` are not adopted", "wake file with acknowledgment ... not adopted", "no element of Clay's orchestrator design ... is adopted". C15 is built on the plan check, the wake file with an acknowledgment and the plan-request mode. It also says R38 "supersedes the 'Clay strengths adopted' rows" of SPEC.md section 7 and section 2 HYBRID rows; D12 VERDICT.md:40 (adopt `--plan` with changes) and D09 VERDICT.md item 5 (plan request is a wake-file item) are those rows.
- `.dev/releases/backlog/issue-watcher-zero-setup/design-comparison-655.md:3`: recommendations that adopt the plan check and wake file "are therefore void".
- DECISIONS.md:567 (A4): "plan request after one hour with titles in the wake: defer", and DECISIONS.md:477: "The unattended path is held by the orchestrator's own plan check", a check R38 did not adopt.
- SPEC.md:107 (OD-11): the plan-body write grant is not one of the four standing entries, so the coordinator needs a per-issue grant row to run the plan call; the item says the coordinator "leaves the issue unclaimed" but does not mention the grant. UNVERIFIED whether the grant is meant to be given in chat per issue.
- Contradicts the sibling W2 only if W2 is dropped: C15 is the consumer of W2 (#810).

## Conflicts with other open issues
- #810 (W2, the poll's one plan request after a quiet hour, `plan_stuck` reason; body read): blocked by and duplicate-in-part. Same wake item and closed reasons table; both rest on the plan check R38 did not adopt. Decide both together.
- #717 (watcher umbrella; body read): parent of W2; its build order puts W2 before C15.
- #716 (umbrella): its review step 1 asks to reconcile C15 first.
- #772 (stage flow through the watcher: Research, Spec, Plan, Debug; title): overlap on what happens when an issue enters Plan.
- #776 (skill for the two human approvals, what workers do at plan approval; body read): overlap on plan approval.
- #775 (a comment on an approved issue should not silently cancel the approval; title): related, same edit-voids-approval rule.
- #789 (C8, hash the issue body, re-read on every pass; title): overlap, both guard against body edits.
- #770 (watcher hands each claim to the coordinator; body read): blocks. The wake path to the coordinator does not exist yet.
- #793 (C12 playbook, unsticking a worker) and #808 (C27 one capped notice after an escalation entry): overlap with the `plan_stuck` and escalation parts.
- #786, #788 (C5 Run binding, C7 worker start; titles): blocked by the coordinator skeleton (#782, #785, #787).

## Recommended priority
P3: the need is real but small, there is a working manual path, and the mechanism it extends was not adopted by the owner.

## Recommended complexity and size
complex; L. A coordinator state machine with a record before the acknowledgment, three kill windows, a 60-minute stop and two failure rules, plus the absent `/sc:issue --plan` and `plan-check` it calls.

## Suggested action
close as no longer relevant: R38 (requirements.md:64) rejects the plan check and the wake file this item is built on, PR 690 was closed unmerged, and the sibling W2 has the same base. If the owner still wants plan-less issues filled automatically, file one new smaller item against the merged claim and plan-approval flow (WC-17), and decide W2 (#810) in the same step.
