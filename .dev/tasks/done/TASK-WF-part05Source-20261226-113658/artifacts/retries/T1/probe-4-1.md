b08226fb8750ebcb7cd5ad15f20531e9d8264920
family: result-source
defect form: the record says every result comes from the new run's log, or that no result comes from the earlier run, while it holds a statement that only the earlier run showed
command: grep -n -e 'taken from that log' -e 'comes from it' -e 'Without it' .dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof.md
before:
5: ... Every result below is taken from that log.
26: 5. Trust field set by hand ... Without it the server list starts no server.
58: An earlier run of the proof on the same day ... No result in this record comes from it.
coupled sites: line 53 (the by-hand `git status` at 12:36:56Z, stated there as run by hand after the script) and line 54 (the executor's look at `/tmp/cmp1666.py` after the run, stated there as done after the run) are also not taken from the log, so the sentence in line 5 must leave room for them; line 58 "gave the same results" is a statement about the earlier run and stays.
after:
after: 5:This record describes one run of the proof: the script `./artifacts/t1-proof-run.sh`, run once by the executor on 2026-12-26 from 12:34:21 to 12:34:23 UTC (start and end lines of its log, `./artifac
after: 58:An earlier run of the proof on the same day (11:54 to 12:02 UTC, scratch folder `/tmp/sc-proof.3g7dHCyJ`) gave the same results. It was replaced by this run because its two scripts were first writt
