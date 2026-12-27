review: 1 of 4

# Coordinator's review of TASK-WF-part10C2Request-20261227-174955 (message msg_473f06d39896)

Both findings are the coordinator's, quoted: "my approval is still to come". They were reproduced by the coordinator with made-up replies.

| # | Grade | What is wrong |
|---|---|---|
| F1 | Blocking (Decision) | Today's review loses a claim written on the line after the finding line (`ftd/reply.py:205-214` saves it empty), while the two-step review keeps such lines (`reply.py:279`). Today's review then loses a catch, and empty claims at one place share a label (`ftd/catch.py:44`). |
| F2 | Blocking (Safety) | A two-step finding ending in `safety=y` on a second line is saved as `boom safety=y`. Only the two-step review uses that tag, so the blind reader learns the method; SPEC.md:173 keeps the tag off the label sheet. |

## Reviser brief

F1, F2. Required repairs:

- F1: allow one change to an existing module, `ftd/reply.py`, for this stated reason. Add a plan decision P11 and put the work and its test in Task 1: `parse_review` adds to a finding's text the lines that follow its finding line, in the way `parse_find` does (joined by one space; blank lines and bare code fences are skipped), and stops at the next finding line, at a line that is a mark or starts with a criterion id, and at a line of wrapped finding ids of an unmet mark. Only the text field changes: errors, marks and grades stay as they are, and `tests/test_reply.py` keeps passing. Task 1 criteria: a claim on the line after the finding line is kept; a following mark line is not part of it; the existing reply tests pass. The sentence in the Constraints that no module under `F/ftd/` changes must name this exception.
- F2: add a plan decision P12 and put it in Task 1: `ftd/rows.py` removes every `safety=` tag with its value (`y`, `n`, `yes`, `no`, any letter case, with or without bold or code marks) from the claim text and the fix text of every finding before the claim is hashed and before either is saved to the private file. Task 1 criterion: a two-step finding whose second line ends in `safety=y` gives a claim without it, the same `claim_sha256` as the finding without the tag, and no `safety=` in the private file.
- Task 4 documents P2 to P12.

```findings-v1
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"missing-requirement","anchor":"No module under `F/ftd/` changes","claim":"Today's review saves an empty claim when the claim is on the next line, so it loses a catch and empty claims share a label."}
{"id":"F2","severity":"CRITICAL","blocking":true,"category":"safety","anchor":"`claim_sha256` is the sha256 of the finding's text, a newline and its place","claim":"A safety tag on a second line stays in the claim text the blind reader sees and reveals the method."}
```
