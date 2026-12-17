46b7289e2018b20a93d29315198630f46a249e07
family: log-not-the-named-command-output
defect form: a saved test log that holds only the tail of a smaller run, not the named command
search: grep -n "passed" ./artifacts/t1-test.log
before (over the touched files plus the AC-named files):
./artifacts/t1-test.log:3:============================= 140 passed in 7.78s ==============================
coupled sites: none (only t1-test.log is named by the AC)
after:
./artifacts/t1-test.log:65:================= 1112 passed, 2 skipped in 253.22s (0:04:13) ==================
