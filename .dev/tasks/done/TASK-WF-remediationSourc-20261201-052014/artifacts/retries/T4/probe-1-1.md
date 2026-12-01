7777779c6e38e8848c90d355b2268247857f0e89
family: live-session-run-command
defect form: the file names a command that creates or switches a Run (`run-use`, `run-create`) as something the live coordinator does
command: grep -n -E -e 'run-use|run-create' .dev/issues/755/run-policy-open-items.md
before:
11:| Keep one as the project's Run, leave the others unused | The coordinator binds to the kept Run with `run-use`; the other two stay in the ledger and the stray-Run check, once built, treats them as the baseline |
15:## 2. The disposable `run-use` test (needs the owner's grant)
17:Question: does rebinding a terminal with `run-use` lose queued messages? UNVERIFIED.
29:| INV-007 | After a restart `run-use` might lose queued messages | The disposable test in item 2 |
32:| INV-030 | The rule cannot stop whoever runs `run-create`, and detection comes late | The owner accepting the limit, or new blocking code (not planned) |
after:
15:## 2. The disposable `run-use` test (needs the owner's grant)
17:Question: does rebinding a terminal with `run-use` lose queued messages? UNVERIFIED.
29:| INV-007 | After a restart `run-use` might lose queued messages | The disposable test in item 2 |
32:| INV-030 | The rule cannot stop whoever runs `run-create`, and detection comes late | The owner accepting the limit, or new blocking code (not planned) |
coupled sites: line 11 only is an instruction for the live coordinator; lines 15 and 17 are the disposable-project test; lines 29 and 32 describe a risk in the words of the task brief and instruct nothing
