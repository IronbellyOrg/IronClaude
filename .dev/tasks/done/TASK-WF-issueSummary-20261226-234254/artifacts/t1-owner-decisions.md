# Issue 775: answers to the four questions, and who gave each

Carried forward on 2026-12-27 by the worker session for issue 775 from the record of the first replaced package (`.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041024/artifacts/t1-owner-decisions.md`, written 2026-12-25). Against that record, this header, Q1, the list of parts and the closing lines differ (a `Narrowed requirement:` line is new, and `Owner confirmation:` names Q2, Q3 and Q4 where it named all four), because the owner answered Q1 on 2026-12-26; Q2, Q3 and Q4 are carried over word for word. Standing is one of: Owner (the owner's own words, quoted), Decide (an answer from the Decide tool or the coordinator), none (no answer). No answer below is assumed.

## Q1: where the approver is told

- Question: Where should the approver be told that a later comment or edit cancelled the approval of an issue?
- Ask message id: msg_41d5cc650075 (sent 2026-12-25). It does not state the first-batch effect.
- Second ask message id: msg_372694980b8e (sent 2026-12-25). It states the first-batch effect in this sentence: "The effect is this: the first live watcher runs after the change post one notice on every issue whose approval is already cancelled, not only on issues cancelled from then on."
- Answer: "B3 - both"
- Standing: Owner
- Author: the owner
- Date: 2026-12-26 22:03 UTC
- Channel: owner in chat, relayed by the coordinator on 2026-12-26 22:08 UTC under task record task_8d10dc7b0435
- What the question offered, in the coordinator's sentence, quoted word for word from `./source.md`: "The owner answered the notice question of issue 775 (a later comment or edit cancels an approval). Owner, in chat, 2026-12-26 22:03 UTC, verbatim: "B3 - both". My question offered: Issue comment / Coordinator message / Both / No notice yet, and named the effect that the first live runs post one notice on every issue whose approval is already cancelled, in every repository the watcher serves, and that a posted comment cannot be taken back."
- Q1 counts: the answer is the owner's own, and the question it answers named the first-batch effect.

## Q2: approving again in one step, now or later

- Question: Is approving again in one step built as part of issue 775 now, or later in its own issue?
- Ask message id: msg_5f94554fafa9
- Answer: "Decide's answer (not an owner decision, high confidence): Later, with issue 776. In the notice, name the existing steps: clear Approved, wait a few seconds, set it to Yes."
- Standing: Decide (Decide's working answer, owner's confirmation pending)
- Author: the Decide tool, relayed by the coordinator
- Date: 2026-12-25
- Channel: coordinator message msg_47f4152ee1cf to this worker

## Q3: comments from the watcher's own login

- Question: Do comments made by the own login of the watcher stay exempt from cancelling an approval?
- Ask message id: msg_0acc607ed0b4
- Answer: "Decide's answer (not an owner decision, high confidence): Keep exempt. Say in the guide that a comment from the watcher's login does not stop the work, and that clearing the Approved field does."
- Standing: Decide (Decide's working answer, owner's confirmation pending)
- Author: the Decide tool, relayed by the coordinator
- Date: 2026-12-25
- Channel: coordinator message msg_47f4152ee1cf to this worker

## Q4: the plain wording, its order, and which issue forms

- Question: Is the plain wording part of issue 775 taken, in which order, and on which issue forms?
- Ask message id: msg_1c3a6748df52
- Answer: "[coordinator] Decide's working answer (not an owner decision, high confidence) to question 4: go ahead with the wording first, in the guide and on all three issue forms, one short paragraph each. Say what cancels an approval: an edit to the title or text, or a comment from anyone except the watcher's own login. Say how to approve again: clear Approved, wait a few seconds, set it to Yes (review finding M2). In the plan write 'Decide's working answer, owner's confirmation pending', not 'taken by the owner', and leave the first acceptance criterion open. Do not present the wording as a replacement for the notice. I ask the owner to confirm the order (wording, then notice, re-approval later with issue 776) and the exemption in one question."
- Standing: Decide (Decide's working answer, owner's confirmation pending)
- Author: the Decide tool, relayed by the coordinator
- Date: 2026-12-25
- Channel: coordinator message msg_3d73d1a13b37 to this worker

## Parts of the issue: taken or not, and in which order

- Plain wording (per Q4): delivered by pull request 1797 (commits `0683d0e4f` and `f27d78e63`), in the guide and on all three issue forms. Standing: Decide.
- Notice to the approver (per Q1): taken, both places (one fixed notice comment on the issue and one row the coordinator reads and tells the owner), built by this plan (`TASK-WF-issueSummary-20261226-234254`). Standing: Owner.
- One-step re-approval (per Q2): not built here, later with issue 776. Until then the approver clears the `Approved` field, waits a few seconds, and sets it to `Yes`. Standing: Decide.
- Own-login exemption (per Q3): stays. Standing: Decide.
- Only approvers' comments cancel: not built here, waits for issue 722. Until then any comment from a login other than the watcher's own still cancels an approval, and the approver approves again by the same manual steps (clear the `Approved` field, wait a few seconds, set it to `Yes`). Standing: coordinator direction of 2026-12-25 ("Part (d), 'only approvers' comments cancel', waits for issue 722: do not build it here.").
- The follow-up rows for both parts that are not built already exist in `docs/designs/issue-watcher-setup.md`: row FU-13 (approving again in one step, with issue 776) and row FU-14 (only approvers' comments cancel, after issue 722). Neither part is delivered.

Narrowed requirement: the source says a failure of one notice "does not change the command's exit code or printed lines". This plan keeps that for the exit code and for every line on standard output. An exception that escapes the notice step prints exactly one line with the exception's class name on the error stream, as the command already does for a crashed cycle, because with a state directory that cannot be written that line is the only trace of the failure. This narrowing is reported to the coordinator; it is not yet confirmed by the owner.

Owner confirmation: Q2, Q3, Q4. The owner's recording of those three choices (one-step re-approval later, the own-login exemption, the order of the parts) is still open, because the owner himself answered only Q1; the pull request text must say so.
