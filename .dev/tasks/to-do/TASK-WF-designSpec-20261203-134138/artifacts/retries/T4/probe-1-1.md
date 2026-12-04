ca2d47409cfd788b698cb9231ae7e4ef4bc5cfb8
family=case-cell-claim
defect: a case-by-size-cell row says "missing" without measuring the variant's rows and Runs
command: grep -n -F -e missing -- .dev/tasks/to-do/TASK-WF-designSpec-20261203-134138/artifacts/scale-grid-inventory.md
before-output: every case row ends with "| missing |" and the table line 27 says no case is built at any size cell
coupled sites: the sentence "Not measured here" and the closing "What Task 5 adds" section of the same file
after:
13:| 50, 5 | test_matrix_lines_fit_counts_are_k_of_n_and_overflow_names_the_total | missing | missing |
14:| 50, 8 | same test | missing | missing |
15:| 50, 10 | same test | missing | missing |
