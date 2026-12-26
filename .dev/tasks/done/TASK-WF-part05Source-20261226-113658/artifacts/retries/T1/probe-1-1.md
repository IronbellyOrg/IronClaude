b08226fb8750ebcb7cd5ad15f20531e9d8264920
family: outside-write
defect form: the record says nothing was written outside the scratch folder and the package while naming files that were written elsewhere
command: grep -n -e 'worker-spec' -e '/tmp/sc-proof-run' -e 'Nothing was written' .dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof.md
before:
55: ... Nothing was written outside the scratch folder and this package.
59: Scripts: `.dev/issues/1766/worker-spec/part05-proof.sh` and `.dev/issues/1766/worker-spec/part05-proof2.sh`. Logs on this machine: `/tmp/sc-proof-run.log` and `/tmp/sc-proof-run2.log` (not kept in the repository).
coupled sites: none other (lines 55 and 59 are the only two that state or depend on where files were written)
note: the copies into ./artifacts/ were made a moment before this entry was written; the record text was not yet changed.

family: run-time
defect form: a stated time span of the run that starts later than the run did
command: grep -n -e '11:55' -e '12:03' .dev/tasks/to-do/TASK-WF-part05Source-20261226-113658/artifacts/t1-proof.md
before:
5: Run on 2026-12-26 between 11:55 and 12:03 UTC by the executor, ...
coupled sites: none
after (outside-write):
55:After step 7 and again after step 9, the files `/home/coder/.claude.json` and `/home/coder/.claude/settings.json` were searched for `proof-a`, `proof-b` and 
after (run-time):
(no hit means the old text is gone)
