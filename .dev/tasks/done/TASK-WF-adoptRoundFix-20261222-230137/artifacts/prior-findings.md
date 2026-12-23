review: 3 of 4

## Evidence block

The supplied diff is /tmp/adv1626c/diff-w2.txt (copy kept in this folder as `diff-w2.txt`). The candidate is `/home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-225708/TASK-WF-adoptRoundFix-20261222-225708.md`. The baseline is `/home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/tasks/archive/TASK-WF-adoptRoundFix-20261222-220946/TASK-WF-adoptRoundFix-20261222-220946.md`. The diff has three hunks.

Hunk at line 6 (slug):
```
< slug: TASK-WF-adoptRoundFix-20261222-220946
> slug: TASK-WF-adoptRoundFix-20261222-225708
```

Hunk at line 181 (Task 12 body, middle elided with `[...]`):
```
< Edit `src/superclaude/core/WORKER-CONTRACT.md` after re-reading lines 449 to 495. H4 (line 460): "or an adoption row for it exists" becomes "or a not-yet-`settled` adoption row for it exists"; the H4 sentence that restates the settlement ("that is `handoff-mark --to settled` when `complete` ran or the worktree is gone") becomes "`adopt-mark --state settled`, then `handoff-mark --to settled`" (or is dropped in favour of the pointer to H10); H4 gets no `adopt-create` text [...] settle the row (H10 command) and retry `adopt-create` once; and say what the coordinator does when H4 diverts that retry: an old worker terminal still open in the worktree is a foreign agent under H4, so the retry is reported as blocked to a person and nothing is started or force-closed; state the precondition sentence (`adopt-create` runs only for a claim `pending-list` lists as `unadopted` with `ready` true in this wake, or for a handoff that is not `settled`). H9 (line 465): [...]
---
> Edit `src/superclaude/core/WORKER-CONTRACT.md` after re-reading lines 449 to 495. H4 (line 460): "or an adoption row for it exists" becomes "or a not-yet-`settled` adoption row for it exists"; the H4 sentence that restates the settlement ("that is `handoff-mark --to settled` when `complete` ran or the worktree is gone") becomes "`adopt-mark --state settled`, then `handoff-mark --to settled`", kept under the conditions of H10 (V1-1); H4 gets no `adopt-create` text [...] settle the row (H10 command) and retry `adopt-create` once; and say what the coordinator does when H4 diverts that retry, in two cases (V1-1). Case 1: the earlier round's row is still `started` and its old worker terminal is still open with `worker-list` showing the row's Dispatch; H4 sends the new handoff to H9, which has no start intent to compare with and binds nothing (a handoff cannot skip from `handed-off` to `coordinator-agent-started`), so a person decides and is told once, nothing is started and no terminal is closed, and the settle-and-retry-once runs only at a later wake, after Terminal settlement has released that terminal. Case 2: the earlier round's row is already `settled` and the old terminal is still open; H4 counts that terminal as foreign and the handoff ends `blocked:foreign-agent`, reported to a person, with nothing started or force-closed and `adopt-create` not reached; state the precondition sentence (`adopt-create` runs only for a claim `pending-list` lists as `unadopted` with `ready` true in this wake, or for a handoff that is not `settled`). H9 (line 465): [...]
```

Hunk at lines 184-185 (acceptance bullets):
```
< - ... contains the round rule, `round-unsettled`, `bad-round`, the retry-once sentence and the H4 diversion sentence; H4 and H9 read as described and the H4 restatement names `adopt-mark` first.
< - New text pins ... check each of those sentences (including the H4 diversion sentence and the precondition sentence); the existing pins at ... stay green.
---
> - ... contains the round rule, `round-unsettled`, `bad-round`, the retry-once sentence and the H4 diversion sentence in both cases (V1-1); H4 and H9 read as described and the H4 restatement names `adopt-mark` first.
> - New text pins ... check each of those sentences (including the precondition sentence and, for the H4 diversion, the phrases "sends the new handoff to H9" and "ends `blocked:foreign-agent`" (V1-1), plus an absence pin that "is a foreign agent under H4, so the retry is reported as blocked" is not in H6 (V1-1), with `full-submit` still out of H6 as the pin at `tests/skills/test_issue_handoff_agreement.py` line 108 requires); the existing pins at ... stay green.
```

## Prior blocking findings

**V1-1: resolved.**

The prior blocker was Task 12's sentence that an old worker terminal still open is "a foreign agent under H4, so the retry is reported as blocked". I compared the new text with the real contract, tests and code.

- **Case 1.** The earlier row is still `started` and its Dispatch is listed with the old terminal open.
  - `/home/coder/workspaces/worktrees/IronClaude/issue-1626/src/superclaude/core/WORKER-CONTRACT.md:460` says an agent that is the Dispatch the adoption row names is not foreign. H4 then skips H5 to H8 and goes to the H9 reconciliation.
  - Line 465 says H9 needs "exactly one Dispatch ... newer than the start intent" and that zero or several matches means a person decides. A new `handed-off` handoff has no start intent.
  - `/home/coder/workspaces/worktrees/IronClaude/issue-1626/src/superclaude/cli/issue_pipeline/handoff.py:483-488` refuses a skip from `handed-off` to `coordinator-agent-started` (`skipped-state`, `_FORWARD` at lines 449-454). So "binds nothing" is true.
  - Terminal settlement at contract line 484 releases the terminal at a later wake, after which H4 no longer diverts and H6 can settle and retry. The case text matches all of this, including "a person decides and is told once" and "no terminal is closed".
- **Case 2.** The earlier row is already `settled` and the old terminal is still open.
  - The candidate H4 edit ("not-yet-`settled` adoption row") removes the recovery exception for a settled row. The terminal then counts as foreign and the handoff ends `blocked:foreign-agent`, reported to a person.
  - H4 runs before H6, so `adopt-create` is not reached. This is correct against line 460.
- **No contradiction with the pinned H4 sentence.** "`blocked:foreign-agent` applies only to other agents" (`/home/coder/workspaces/worktrees/IronClaude/issue-1626/tests/skills/test_issue_handoff_agreement.py:115`) stays true. A terminal of a settled row is an "other" agent, and the row's own live Dispatch is exempt in Case 1.
- **The H4 restatement.** It is now a single form, `adopt-mark --state settled`, then `handoff-mark --to settled`, "kept under the conditions of H10". The baseline's "(or is dropped ...)" alternative is gone.
- **The acceptance bullets.**
  - The new phrases "sends the new handoff to H9" and "ends `blocked:foreign-agent`" appear in the stated Case 1 and Case 2 text, so a correct build passes.
  - A build that keeps the old sentence fails the absence pin.
  - A grep of `tests/` found no existing test that bans `foreign-agent` or `H9` wording in H6, and the only `full-submit` ban in H6 is `test_issue_handoff_agreement.py:108`. So adding the two cases to H6 does not trip an existing pin.
  - The step splitter at lines 44-56 depends only on bold `**Hn Label.**` markers, which the new text does not add.

## Findings

No blocking findings. One note, for the record.

- **N3-1: Note, origin=changed.**
  - Evidence: candidate line 181 says the H4 restatement is "kept under the conditions of H10 (V1-1)" without naming those conditions. The conditions come from Task 13 (candidate line 194): `complete` ran or the worktree is gone, and a `worker-list` read shows the Dispatch finished.
  - Consequence: this is wording only. Task 13 supplies the conditions, and the H4 text is a cleaned-up-only restatement. No acceptance check depends on it.

## Follow-up candidates

- N3-1 (above, Note).
- The 6 Medium and 12 Note findings of the prior report (V1-2, V2-1, V2-2, M2-1, P2-1, P2-2 and the notes) are deliberately not repaired in this pass and are not re-reported.

## Coverage

- I covered the three diff hunks: the slug line, the Task 12 paragraph at candidate line 181, and the acceptance bullets at lines 184-185.
- I covered the prior blocker V1-1 and its "Consequence" repair instructions in the prior report at lines 77-83.
- I read the contract at lines 440-495 (H4 at 460, H6 at 462, H9 at 465, H10 at 466, Terminal settlement at 484).
- I read the tests at `test_issue_handoff_agreement.py` lines 30-125 (H4 pin at 115, `full-submit` out of H6 at 108, step splitter at 44-56), and `handoff.py` lines 420-499 (`_check_move` and `_FORWARD`).
- I read candidate Tasks 12 and 13 (lines 177-197) for contradictions with the edit.
- Self-check results:
  - Grep finds the AFTER phrases in the candidate: "Case 1: the earlier round's row is still `started`" and "kept under the conditions of H10 (V1-1)" are present, and "plus an absence pin that" is present on line 185.
  - Grep finds the BEFORE phrase "an old worker terminal still open in the worktree is a foreign agent under H4" in the baseline (count 1).
  - The same phrase survives in the candidate only inside the absence pin on line 185, where it is the text to forbid.
- I did not run any tests or code. I did not re-grade the 6 Medium and 12 Note findings.

Scoped PASS: changed hunks and prior blocker V1-1 reviewed, no blocking finding open; 0 critical or major finding(s) deferred, demoted or withdrawn

## Verdict

PASS

## Findings block

```findings-v1
{"id": "N3-1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "kept under the conditions of H10 (V1-1)", "claim": "The H4 restatement points to H10's conditions without naming them; Task 13 supplies them, so this is wording only."}
{"prior": "V1-1", "status": "resolved"}
```
