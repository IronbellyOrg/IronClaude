e8472978006836e9203f6b6ce310c3479d7d1a62

family trial-note-missing-saving (review r2-1): a trial note gives no prediction.
search: grep -n 'Expected saving' artifacts/trials/*.md
before:
6: - **Expected saving (prediction, unverified):** not measured locally; the trial is what measures it.
coupled: the other trial notes each carry a prediction line
after:
6: - **Expected saving (prediction, unverified):** small, about 10 seconds of worker time at most over all shards together. Basis: locally, one serial run of each swarm lane took 8.3 s (84 ids) and 2.5 s (107 ids), collection included (`S-05-lanes-local.txt`). Hosted runners differ, and the trial is what measures it. The longest shards hold the two hook test files and would not change.
