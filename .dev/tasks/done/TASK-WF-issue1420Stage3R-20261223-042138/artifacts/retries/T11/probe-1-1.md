811d4f387650b5bd8ba9c5dc11981380cab66449

family faulty-check-coverage (review r1-1): a merged assertion with no faulty input that reaches it.
search: grep -n -e 'Faulty' -e 'Each merged assertion' artifacts/trials/S-07-run.txt artifacts/trials/S-07.md
before:
S-07-run.txt:4: Faulty inputs, change applied, each run of the merged test (exit 1 means it failed as it should):
S-07.md:19: ## Faulty-input checks
S-07.md:21: Each merged assertion was run against a deliberately wrong input and failed (`S-07-run.txt`): the correct type `Task` as the first input, then as the second; the script printing to standard output on an unknown subcommand; the script exiting 2 without the usage text. The script was restored after each.
coupled: the note and the saved run say which assertions were shown to fail
after:
S-07-run.txt:4: Faulty inputs, change applied, each run of the merged test (exit 1 means it failed as it should):
S-07-run.txt:9: Faulty inputs that keep exit code 1, run of the merged parent-type test, with the line of the test that failed:
S-07.md:19: ## Faulty-input checks
