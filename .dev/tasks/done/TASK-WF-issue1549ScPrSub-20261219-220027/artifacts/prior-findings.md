review: 2 of 4

(Persisted by the coordinator from the reviewer's reply. The evidence block is abbreviated: the verbatim BEFORE and AFTER lines are the lines starting `<` and `>` in `.dev/reflect/pre-issue1549-20261219212000/re-review-1/diff-w.txt`, three hunks: line 6 the slug, line 52 Task 3, line 83 Task 6. Everything else is the reviewer's text.)

## Evidence block

BEFORE (baseline): lines 6, 52, 83 of the baseline plan, as in diff-w.txt.
AFTER (candidate): lines 6, 52, 83 of the candidate plan, as in diff-w.txt.

## Decisions on the prior blocking findings

- **F1 (the wait after the pull request is marked ready can turn it back into a draft): open.** Two of its three parts are fixed: a clean window now keeps the run's status, and a window finding outside the changed lines no longer gives `findings_capped`. The third part is not. The new rule drops "a stream the final decision named as missing", but the decision never names a stream (Task 1's notes are `review_unanswered`, `rereview_pending` and `security_review_<value>`). So a silent Augment can still end the window `pending` and re-draft the pull request. Details are in N1.
- **F2 (how the session decides a finding is outside the changed lines): resolved.** Task 6 now names the test (compare the thread's path, its line and the code its body points at with the diff's added or changed lines, with context lines excluded). It drops `in_diff`, and it says how a finding the router lowered is counted. That matches `severity_router.py` lines 178 to 189. N2 is a new gap in the wording of that test.
- **F6 (an unfixed finding on the pull request's own lines still holds at the round cap, and "answered" is undefined): resolved.** Task 6 takes the option the prior report allowed: the cap or a missing review releases "only when every finding left is Low, unverified or out of lines". Task 3's first test now sets `threads_blocking=0` to match. Step 1 has no reply for an unfixed own-line finding, so the spec's "every finding replied to" condition (source.md line 33) is never met while one is left. Holding is therefore consistent with the spec.

## New findings

### N1: Blocking (Decision). Origin: changed. Repeats F1.

- **Why it blocks:** the repair of F1 depends on this rule. It is how issue item 1 ("also ... when a reviewer never answered") survives the wait after the ready call. The affected action is the in-scope list of step 2 of the post-ready window. Fixing it means changing either Task 1's notes and their acceptance tuple `("review_unanswered", "rereview_pending", "security_review_unobservable")`, or the source of the window rule.
- **Claim:** the final decision never names a stream. `FinalEvidence.reviews_unanswered` is a single number (`merge_guard.py` line 559). Task 1 builds one `review_unanswered` note, and `rereview_pending` carries no stream either. The only stream the notes identify is the Codex security review, and that stream is never in the window's scope (`ready_starts_review` is `no`, merge-guard.md line 395).
- **Wrong outcome:** a run where Augment is re-triggered and does not answer while Codex does gives `reviewer_incomplete`, not absent (SKILL.md lines 178 to 181), so Augment counts 1 in `reviews_unanswered` and the run releases with `review_unanswered`. In the window, Augment is still in scope, because its `unknown` cell counts as yes (merge-guard.md lines 242 and 424). Nothing named Augment, so nothing is dropped. Augment stays silent, the window ends `pending` at the deadline, and the pull request is re-drafted (`terminal_timeout`, Draft): the F1 outcome.
- **Quote:** "a stream the final decision named as missing is dropped from the in-scope list of step 2, so it cannot end the window `pending` and re-draft"

### N2: Blocking (Decision). Origin: changed.

- **Why it blocks:** correcting the text changes a required behaviour. A finding about code the pull request removed must keep holding the draft (issue item 4 and acceptance line 36, which Task 6 keeps). The affected action is Step 1's decision between "outside the changed lines" (release) and "own lines" (hold).
- **Claim:** the test lists only "added or changed lines" and says context lines are not changed. It never says that lines the pull request deleted count as its own lines.
- **Wrong outcome:** a pull request deletes a None check, and a verified Medium finding sits on the context line next to it, or on the deleted line itself (old-file side, whose line number matches no added line). Under the narrow reading the finding is judged outside the changed lines, gets a reply, an issue and a resolve, and the pull request is marked ready with an unfixed verified finding about its own change. The spec forbids exactly that (source.md lines 25 and 36).
- **Quote:** "with the added or changed lines of the PR diff; unchanged context lines inside a hunk are not changed lines"

### N3: Medium. Origin: changed, depending on unchanged Task 7.

- **Claim:** the new rule makes a window that ends clean after the round cap or no review response keep its status instead of sending `clean`. Task 7 still leaves "a clean outcome sends `transition(clean)`" (SKILL.md line 344) in place, so SKILL.md and the ref disagree, and `fsm.transition` has no clean edge out of a halted state. The change also does not say which status a re-draft at the cap reports (the table says `terminal_timeout`; SKILL.md lines 298 and 341 say keep the cap status).
- **Why not blocking:** the pull request is left Ready either way, and no acceptance check rests on the status label.
- **Quote:** "the post-ready window then keeps that status instead of sending `clean`"

## Verdict

FAIL. Two blocking findings are open: N1 (which keeps F1 open) and N2.

## Coverage

Covered: the three changed hunks and the three prior blocking findings; read the candidate, the baseline plan, the spec, the prior report, the diff, `refs/merge-guard.md` in full, `merge_guard.py` 530 to 769, `severity_router.py` 160 to 199, SKILL.md 25 to 84, 170 to 189 and 295 to 345, the helpers in `test_merge_guard.py`, the start of `fsm.transition`. Skipped: the sha256 values (no commands), `refs/finding-verify.md`, re-grading F3, F4, F5, F7, F8, F9. Risk: N2 depends on a narrow reading of "changed" as excluding deleted lines.

## Findings block

```findings-v1
{"id": "N1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "a stream the final decision named as missing is dropped from the in-scope list of step 2", "claim": "The final decision never names a stream (Task 1 notes are review_unanswered, rereview_pending, security_review_<value>), so a silent in-scope Augment is never dropped and the post-ready window still ends pending and re-drafts the pull request.", "repeat_of": "1:F1"}
{"id": "N2", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "with the added or changed lines of the PR diff; unchanged context lines inside a hunk are not changed lines", "claim": "The changed-lines test omits lines the pull request deleted, so a verified Medium-or-higher finding about the PR's own deletion can be judged out of lines, answered with an issue and released, against spec item 4."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "the post-ready window then keeps that status instead of sending `clean`", "claim": "Task 7 leaves SKILL.md Wave 8b saying a clean window outcome sends transition(clean), which contradicts the new keep-status rule for cap and no-response runs and leaves the re-draft status at the cap undefined."}
{"prior": "F1", "status": "open"}
{"prior": "F2", "status": "resolved"}
{"prior": "F6", "status": "resolved"}
```
