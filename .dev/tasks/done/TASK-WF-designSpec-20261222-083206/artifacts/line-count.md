# Line count (running total of the git diff --stat of the six named files)
Baseline: HEAD 75529f1ef294fb64da00859bfd715db8fe5691b4 of branch ironbelly/issue-1453 at the start of implementation (merge-base with origin/integration is the same commit; origin/integration is 4 commits ahead and is not the baseline).
Task 1 done:  2 files changed, 66 insertions(+), 3 deletions(-)
Task 2 done:  4 files changed, 106 insertions(+), 12 deletions(-)
Task 3 done:  4 files changed, 182 insertions(+), 14 deletions(-)
Task 4 done:  5 files changed, 225 insertions(+), 16 deletions(-)
Drop 1 applied from Task 4 on (the negative pins are not written, as Constraints allow when the count passes 200; the running total passed 200 at Task 4).
Task 5 done:  6 files changed, 274 insertions(+), 18 deletions(-)
Task 5 review r1-1 flagged the budget record. Drops 2 and 3 are now done: the shell-split check of the quoted root is removed (test_the_four_command_sites_pass_the_root_quoted keeps the quoted-site check) and the two-checkout test is trimmed to its three essential asserts. Waiver recorded: the Task 2 clause of the shell split of the quoted root and the Task 3 clauses for guard.log and the unchanged stale pointer are waived, as Constraints allow.
After the three drops the count is 263 insertions and 18 deletions (281 changed lines) before Task 6. Reason it stays over 200: the text pins and the wrong-root, refusal and precedence tests that Constraints say are never dropped, plus the seven refusal cases, need about 150 changed lines on their own. The count and this reason are recorded as Constraints require, and the work continues.
Task 6 done:  6 files changed, 290 insertions(+), 18 deletions(-)
Final count after Task 6: 290 insertions and 18 deletions (308 changed lines) in the six named files. It stays over 200 after all three drops, for the reason recorded above: the pins and the never-dropped tests alone need about 150 lines, the claim and create text about 60 and the preflight condition 9. The count and the reason are recorded as Constraints require.
Final count after the Task 6 repair:  6 files changed, 293 insertions(+), 18 deletions(-)
