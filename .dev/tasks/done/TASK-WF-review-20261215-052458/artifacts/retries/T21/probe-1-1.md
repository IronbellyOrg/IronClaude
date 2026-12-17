f7f19544a1c46593e7b166176f75c2a11d79b525
family: ledger-cite
defect form: a ledger or progress line gives an incomplete list or omits the flip text its rule requires
command: grep -n -w 49 docs/designs/sc-release-testing.md; grep -n 'flipping' .dev/issues/1384/progress.md
before: the R-08 note listed 4 lines; the row-cap decision had no flip text
coupled sites: findings-ledger.md R-08 row, progress.md Answered by the builder
after:
41:- Fix author route for a staging fix (R-02): an Orca worktree from `origin/<staging>` with an agent in it (
42:- "11 files" wording dropped: the owner order forbids file-count caps, so new refs, templates and `scripts/
43:- The unit keeps its own limit of 2 fix cycles (3 passes) although the repo rule is now 3 fix cycles (4 rev
44:- Row cap 49 raised to 100 (GitHub's documented limit of sub-issues per parent): a platform limit, not an i
51:- Result reference (R-11, Task 8): the scripts gave no allowed values for some keys, so the builder chose t
58:- Task 15 review path (process deviation): the first review of Task 15 found two blocking defects in the ne
