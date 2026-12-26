dd4b09ca1ccba335f7621e6182584f4d1e5a63da
## family readiness-verdict-overclaim (from review r1-1, finding F1.1)

- defect form: a sentence or comment says the readiness script's verdict is the same as that of the `swarm run` command, while the script checks only what `read_env()` checks and the command also refuses a run that asks for more workers than there are usable models.
- search command: `grep -n -E -e "verdict" -e "agree" -- docs/swarm/env-readiness.md docs/swarm/command-reference.md docs/swarm/operator-runbook.md scripts/swarm_env_readiness.sh tests/swarm/test_t2_env_contract.py`
- before-output:

```
docs/swarm/env-readiness.md:156:`read_env()` itself, so its verdict is the command's own. "Ready" covers the
scripts/swarm_env_readiness.sh:16:#                              agree: T2ProxyUrl, T2ProxyKey and at least one
tests/swarm/test_t2_env_contract.py:228:# only when ``read_env()`` agrees (issue 1765). Each test runs the script
tests/swarm/test_t2_env_contract.py:353:    # Same verdict as the command's own check for the same environment.
```

- coupled sites: `scripts/swarm_env_readiness.sh` lines 15 to 16 (header comment of Task 4, "this script and 'swarm run' agree") and `tests/swarm/test_t2_env_contract.py` line 353 (a comment that calls `read_env()` "the command's own check") state the same rule and are reworded with the document sentence. `tests/swarm/test_t2_env_contract.py` line 228 says the script says "ready" only when `read_env()` agrees; that is true and stays.

- after: docs/swarm/env-readiness.md:156:`read_env()` itself, so its verdict on these variables is the command's own.
- after: tests/swarm/test_t2_env_contract.py:228:# only when ``read_env()`` agrees (issue 1765). Each test runs the script
- after: tests/swarm/test_t2_env_contract.py:353:    # Same verdict as read_env() for the same environment.
- after: `scripts/swarm_env_readiness.sh` is no longer a hit; its lines 15 to 16 now read "so this script and 'swarm run' read them alike". The document sentence is followed by a new one that says the script does not compare the number of usable models with the number of workers a run asks for.
