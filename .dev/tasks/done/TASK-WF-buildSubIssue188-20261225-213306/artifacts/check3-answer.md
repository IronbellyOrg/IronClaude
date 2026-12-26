# Coordinator answer on acceptance check 3 of part 02

Source: coordinator message msg_31b9b3551f7b, read on 2026-12-25 (plan approval `ap-1670-plan-f6114259382d`, plan hash `f6114259382d4a7a2993f7a49e85b09de89d82b0f0fd8e188f315baecb63a844`). This is a coordinator decision, not an owner Ruling; the owner may overrule it before the freeze of part 07.

The answer, word for word:

"the git comparison may stay"

The coordinator's reason and reading, word for word:

"Reason: the specification (merged requirements, section 5.6) defines the count as the first column of the git numstat comparison, and the part text was derived from it, so the specification governs. I read acceptance check 3 of part 02 as corrected to: "Neither function writes a file. counter.py starts no process. size.py starts only the read-only git comparison of specification section 5.6." My closing note for part 02 will state this correction. One build note: the comparison calls pass --no-ext-diff and --no-textconv, so a person's own git settings cannot change the count; say so in one line of the pull request text. If that conflicts with something in the plan, tell me instead of doing it."

Other decisions of the same message that bind the build of part 02:

- Points 1, 2, 3 and 7 of the approval ask: accepted as written in the plan. The limit of point 7 (an edit with no repair file is not counted) is printed under the table and repeated in the pull request text.
- Point 5: the three additions (`added_between`, `next_fix`, the family argument on `same_place`) are accepted and listed in the pull request text as additions outside the design.
- Point 6: report both counts (code files only, and the whole folder). When the whole-folder count would pass 1,300 lines, stop and tell the coordinator with the numbers.
- Order: build now, but no commit while pull request 1901 is open.
