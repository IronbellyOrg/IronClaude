23b5bbfee7884ef3fc14f0d027add4f9ec4388b4
# Family probe for review r1-1 (family evidence-log)

defect form: a saved evidence log cut or truncated so that the sentence an AC names is not in it
command: `grep -n -F -e "sha256 differs from the shipped guard" .dev/tasks/to-do/TASK-WF-sourceRequestRev-20261215-171121/artifacts/t5-guardhash.log`
before-output: no line (the log held only the 200-character prefix of the cards.md line)
coupled sites: the other logs of this task (t5-pointers.log, t5-citations.log, t5-test.log) hold whole lines; no other log was cut
after: the log now holds the whole sentence (1 line)
