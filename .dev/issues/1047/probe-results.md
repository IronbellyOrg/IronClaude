# Probe results for issue 1047: gates G4 and G5

- Run: 2026-12-14, 13:04 to 14:05 UTC, by the issue 1047 worker session, following `/home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/issues/1047/probe-procedure.md` steps S0 to S10, including D9.
- Owner's go: "1047 - yes run test" (2026-12-14), relayed in the brief of this session.
- Throwaway pull request: https://github.com/IronbellyOrg/IronClaude/pull/1349 (`[DO NOT MERGE] throwaway probe for a draft and ready test`), branch `probe/issue-1047-g4g5-20261214`, base `integration` at `dd1ba3ebb07e2c561e4fc4fb84c1e2c0d2286067`.
- Final state, verified: pull request CLOSED, `mergedAt` null, `autoMergeRequest` null; branch lookup answers 404; `git ls-remote --heads origin 'probe/*'` prints nothing. Never merged.
- Head commit `H1` = `6d8411702fcf0269c79a3ecaec1360fef3853fc0` (one file, `probe-1047/gates.py`, with a swapped-argument bug). The head never changed during the run.
- Evidence: every snapshot (the raw reviews, comments, timeline, check runs and reactions) is in `/home/coder/workspaces/worktrees/IronClaude/issue-1047/.dev/issues/1047/probe-evidence/` (untracked, not part of any pull request). Window logs: `w1.log`, `d2d4a.log`, `d4b.log`, `d5.log`, `d9a.log`, `d9b.log` in that folder. Every snapshot was taken with zero `*.FAILED` files, except where noted none failed.
- Times (UTC): T0 creation 13:04:59; TA and TC (the two draft triggers) 13:15:40; TS (security trigger) 13:26:45; TR (first ready) 13:37:55; TU (back to draft) 13:49:00; TR2 (second ready) 13:53:25.

## 1. Row results

| Row | What was asked | Observed | Verdict |
|---|---|---|---|
| D1 | Does Augment's automatic review start on a draft? | 0 Augment reviews or comments in the 10 minutes after creation (13:04:59 to 13:15:23). | INCONCLUSIVE. Silence alone does not prove that drafts are skipped: by the procedure's rule Augment was also silent after its trigger, so the zero cannot be told from a slow or idle bot. The later cross-check on pull request 1354 (section 4a) gives no reading of this row either. |
| D2 | Does `auggie review` posted on a draft start an Augment review? | Pull request 1349: 0 Augment reviews or comments in the 10 minutes after TA (to 13:26); the first Augment activity came 2 minutes after the ready call (D5). Pull request 1354 (section 4a), still a draft: `auggie review` at 14:16:55, Augment review at 14:20:04 on the draft head (3 min 9 s). | INCONCLUSIVE: two draft pull requests, opposite readings. The first reading (REFUTED) is withdrawn; the second shows the trigger can work on a draft. |
| D3 | Does Codex's automatic review start on a draft? | 0 Codex reviews or comments in the 10 minutes after creation. | CONSISTENT with "does not start". |
| D4 code | Does `@codex review` on a draft start a Codex review? | Yes. Summary comment 7700146684 at 13:15:56 (16 s after the trigger), formal review 6331285241 at 13:17:21 on `H1` with one inline P2 finding (4913555829), state marker `code_review.status` `completed` on `H1` at 13:18:57. | CONSISTENT: the trigger works on a draft. |
| D4 security | Does `@codex security review` on a draft start a Codex security review? | Yes. New receipt comment 7700529431 at 13:29:50 (3 min 5 s after TS): "Codex Security Review ... Reviewed commit `6d8411702f`"; the state marker comment's `updated_at` moved to 13:29:52. | CONSISTENT. |
| D5 Augment | Does marking ready start a new Augment review? | Review 6331665146 and inline comment 4913854316 on `H1` at 13:40:11 and 13:40:12 (2 min 16 s after TR, 24 min 31 s after the `auggie review` trigger of 13:15:40). Augment had no completed review on `H1` before this. | INCONCLUSIVE under the procedure's late-answer rule (step S8): an answer after the ready call to a trigger posted before it is not counted as ready-started when it is the only new activity. The earlier "CONSISTENT" is withdrawn. Pull request 1354 shows Augment answering a draft trigger in about 3 minutes, so a very late answer to the 13:15:40 trigger cannot be excluded. |
| D5 Codex | Does marking ready start a new Codex review? | No. 0 new Codex comments, reviews or inline comments after TR in 10 minutes. The state marker's `updated_at` moved to 13:40:54 with unchanged content (an edit, not a new answer). | REFUTED for a head Codex already reviewed: `ready_starts_review` is `no`. |
| D6 first half | Do CI workflows run on the draft head? | Yes. 6 check runs started at 13:05:06 to 13:05:07, 5 completed `success` (the swarm acceptance lanes, tests, lint and sync, doctor) and `Generator-Constraint Considered (Contract #3)` completed `failure`. A seventh run, `Test Summary`, appeared by 13:17. | CONSISTENT: CI runs on a draft. |
| D6 second half | Does the ready call start extra CI work? | No. `comm` of the check run ids before and after TR is empty. | CONSISTENT: ready starts no CI work. D6 as a whole is supported. |
| D7 | What does a Codex security review leave on the pull request? | Three things, all tied to `H1`: (a) a comment with the first line `<!-- codex-review-receipt:v1 -->` and the heading "Codex Security Review" (marked "Automatically triggered" when a code review started it, no such mark when `@codex security review` started it), saying "Reviewed commit `<short sha>`" and, when clean, "No security issues were found"; (b) in the summary comment, a marker `<!-- codex-security-review:v1 {"headSha":"<sha>","status":"completed","pullRequestNumber":N,...} -->`; (c) in the `codex-review-state:v1` marker, the object `security_review` with `commit_sha` and `status`. Findings flags in (c) were `null` in every observation. | CONSISTENT: a signature exists. Important detail: an `@codex review` on a draft ALSO starts a security review by itself (receipt at 13:18:55 and marker `security_review.status` `completed` on `H1` before any security trigger). So the marker field alone does not tell a trigger from an automatic run; the receipt comment after the trigger time, with the head sha, does. |
| D9a | Does going back to draft start or cancel anything? | No new bot activity and no change in the check runs in the 3 minutes after TU. | Nothing happens. |
| D9b | Does a second ready on a head already reviewed after the first ready start a new round? | No. 0 new Augment or Codex activity and 0 new check runs in the 10 minutes after TR2. | A second ready starts nothing on an unchanged head. |
| G4-READ | Does GitHub report a draft as not mergeable? | `isDraft` was `true` while draft and `false` while ready, correct in every snapshot. But `mergeStateStatus` was `BLOCKED` and REST `mergeable_state` was `blocked` in BOTH states (13:15, 13:37, 13:49, 14:04). `mergeable` read `MERGEABLE` in both. `autoMergeRequest` was null throughout. | FAILS as written in the procedure (it expected `DRAFT` and `draft`). On this repository the ruleset `protect-integration` needs an approving review, so the merge state reads `BLOCKED` whether or not the pull request is a draft. Only `isDraft` tells the two apart. |
| `gh pr ready --undo` | Gate G1 live part: can a pull request be converted to draft on this plan? | Yes, exit 0, `convert_to_draft` event at 13:49:00. | Gate G1 live part is answered: it works. |

## 2. Gate verdicts

### G5 (Augment, Codex, security review and the workflows on draft and ready transitions): PARTLY VERIFIED, the Augment rows stay OPEN

The Codex, security review, CI and return-to-draft rows (D3, D4, D6, D7, D9) have verdicts. The Augment rows (D1, D2, D5 Augment) are INCONCLUSIVE: two draft pull requests gave opposite readings on whether a comment trigger works on a draft (section 4a), and the one ready-transition reading cannot be told from a late answer to the draft trigger. What it means, from the design's table:

| Result | Consequence |
|---|---|
| Augment `draft_trigger` and `ready_starts_review` are `unknown` | The rules for `unknown` apply and are already conservative: the initial `auggie review` is posted once (a harmless comment), and the post-ready window waits for Augment as if the ready call started a review. Nothing is lost if Augment ignores the trigger on a draft: it is marked absent at its silence deadline while Codex carries the round. Closing this needs more draft pull requests with Augment; one more disposable run would not settle two contradicting readings. |
| Codex code review `draft_trigger` is `yes` | The initial `@codex review` while draft works as designed. It also starts a security review by itself. |
| Codex `ready_starts_review` is `no` | The ready call starts no new Codex round for a head Codex already reviewed. The window need not wait for Codex. It still waits while the value is `unknown` for other repositories, which the table does not cover. |
| CI runs on a draft, and ready starts no CI | The final CI wait on the draft head is valid here. |
| D7 signature exists | The evidence value `security_review` can be defined from the receipt comment and the `codex-security-review:v1` marker, tied to the head. The shipped `unobservable` (which holds every release when Codex is configured) can change only by a code and design change. It is NOT changed in the documentation pull request of this session. |
| D9b: a second ready on an unchanged head starts nothing | The bound `ready_calls <= 1 + push_count` (design section 5.4 step 5) is a safety net and not the only thing keeping a draft and ready loop finite. |

### G4 (a draft blocks merge): PARTLY VERIFIED, still partly OPEN

- Verified: the draft state is visible and reliable through `isDraft`, `gh pr ready --undo` works, and converting to draft or marking ready changes nothing else (no new bot round, no new CI work).
- Not verified: that a draft blocks merging through the web button, the API, auto-merge or a merge queue. The probe never attempts a merge (by design). The read-only rule in the procedure failed: `mergeStateStatus` does not say `DRAFT` on this repository, because the review requirement already blocks the merge. A repository without that requirement might report `DRAFT`; this was not tested.
- Not run: D8 (converting to draft disarms an armed auto-merge). The repository has auto-merge switched off (`allow_auto_merge` false). The design's rule needs no D8 result: an armed auto-merge holds the final release.
- Consequence for the coordinator merge gate (design section 9, issue 716 item C16): read `isDraft`, never `mergeStateStatus`, to tell a draft from a ready pull request. The existing live read of the guard already uses `isDraft`.

## 3. Values for the probe table in `refs/merge-guard.md` section 8

| Stream | `draft_trigger` | `ready_starts_review` | Answer signal |
|---|---|---|---|
| Augment | `unknown` | `unknown` | existing classifier |
| Codex code review | `yes` | `no` | existing classifier |
| Codex security review | `yes` | `no` | `unobservable` stays in the code until a design change; the observed signature is the receipt comment plus the `codex-security-review:v1` marker (D7) |
| CI on this repository | `yes` (runs on a draft) | `no` (ready starts no run) | `ci_vacuous` / `ci_green_sha` |

Scope of these values: one disposable pull request, one head, one run, on `IronbellyOrg/IronClaude`, 2026-12-14. Vendor behaviour can change; the table's own sentence says a cell is data.

## 4. Left open and not done

- D8 (auto-merge after converting to draft): not run, auto-merge is off on the fork.
- Merge attempts through the web button, the API and a merge queue: not made.
- `boundary-guard.yml`: not exercised (the probe did not edit its five trigger files).
- The fourth-round test of issue 1102 (four repairable findings): not part of this brief, not run.
- Whether Augment's answer at 13:40:11 on pull request 1349 was a very late answer to the 13:15:40 draft trigger (24 minutes) or was started by the ready call: not separable. Pull request 1354 (section 4a) shows a draft answer in about 3 minutes, so the earlier "the ready call is the likely cause" is withdrawn. UNVERIFIED.
- The Codex answer to `@codex review` came without the Codex review having been requested a second time; the 13:40:54 edit of the marker comment after TR is unexplained (content unchanged).
- Bot comments, reviews and the failed `Contract #3` check stay on the closed pull request 1349 permanently.
- One probe run only; the second observation (section 4a) is a by-product of the documentation pull request and contradicts the first for Augment.

## 4a. Cross-check on pull request 1354 (the documentation pull request, a draft throughout the first review)

Pull request 1354 (https://github.com/IronbellyOrg/IronClaude/pull/1354) was opened as a draft by `/sc:pr-submit --monitor 3` and stayed a draft until its final decision. At creation (14:16:27) the run posted `auggie review` at 14:16:55 and `@codex review` at 14:16:56 as comments. Observed, `isDraft` true throughout, head `4450f3aa299480e307cf902db2a0bf7c2a0ca6a2`:

- Codex: summary comment at 14:17:14 (18 s after its trigger), review receipt at 14:19:21, no findings.
- Augment: review 6332368259 at 14:20:04 on the draft head with two findings (3 min 9 s after its trigger).

So on this fork, on a draft, `@codex review` worked on both pull requests, and `auggie review` worked on 1354 and not (within 10 minutes) on 1349. The two pull requests differ in content (a one-file Python probe against Markdown and test changes), so a content effect on whether or when Augment answers is possible; this was not tested.

## 5. Outward actions taken (the list of section 3 of the procedure, all done, none beyond it)

O1 branch created; O2 one commit created through the contents API; O3 draft pull request 1349 opened; O4 `auggie review` posted; O5 `@codex review` posted; O6 `@codex security review` posted; O7 `gh pr ready`; O8 `gh pr ready --undo`; O9 `gh pr ready` again; O10 pull request closed without merge, no comment, no `--delete-branch`; O11 branch deleted through the API. No title or body edit, no other comment, no issue touched, no auto-merge, no setting changed, nothing on the upstream repository.
