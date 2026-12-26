# Repairs carried to the second change request of sub-issue 1873

Written together with the plan in the folder above this one (the `.md` file named like that folder). The coordinator ruled (message msg_554cd47d6761) that the diff reader and its tests move to the second change request (diff reader, case checker and its command). The finding numbers below are those of the third review, `.dev/reflect/pre-plan1873ARequest-20261225164800/REPORT.md`. The plan for the second change request must show each item.

This file is carried forward by hand each time the plan is placed in a new package folder, because the placement step copies only the plan and `source.md`. Its text below is unchanged since it was first written.

## The diff reader itself

- The file `ftd/difflines.py`, its rules and its tests, as described in `../source.md`, section "The diff reader".
- The README sentence that `ftd/difflines.py` is a new file and not a rename of the design's `ftd/numbered_diff.py`.

## Review findings about the reader

- M3 (medium): the input is a standard Git diff with `a/` and `b/` prefixes; the key is the new-side path without `b/`; a new-side path in any other form is defined (refused or kept), with a test.
- M4 (medium): text after the closing `@@` of a hunk header is accepted, with a test.
- M10 (medium): a hunk that is cut short is refused, with a test.
- M8, reader part (medium): a test that an added line starting with two plus signs is read as content.
- M12, reader part (medium): diff lines are split at the newline character only.
- M15 (note): the test wording "the diff's only change" means the first file's only change.

## Other items for the second plan

- M14 (note): an empty case-list file, blank lines and a key written twice in one line are not defined; decide them when the second plan is written.
- Everything under "To the SECOND" in `../source.md`, section "Carried to the later change requests".
