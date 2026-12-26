609cd49bf4bf605d0b34b79539ba7011197c0afa

## family: still-on-line-condition

defect form: the changelog bullet says the "still on" line is printed whenever the old copy is on, while the code prints it only when the old and the pinned copy are both on.

command: grep -n -E -e "unpinned copy|beside the pinned|while both are on" -- CHANGELOG.md docs/getting-started/installation.md

before:
CHANGELOG.md:11:- If the old, unpinned copy is on, it stays on beside the pinned one, and every run that finds the `claude` program prints a line that names `claude plugin marketplace remove understand-anything`. The installer never removes the old copy itself.
docs/getting-started/installation.md:474:whether it or you added it, and, while both are on, prints a line on every run

after:
CHANGELOG.md:11:- If the old, unpinned copy is on, the pinned one is added beside it, and while both are on, every run that finds the `claude` program prints a line that names `claude plugin marketplace remove understand-anything`. The installer never removes the old copy itself.
docs/getting-started/installation.md:474:whether it or you added it, and, while both are on, prints a line on every run

coupled sites:
- CHANGELOG.md:11 (the bullet being fixed).
- docs/getting-started/installation.md:474 already says "while both are on"; Task 7's file, not edited.
