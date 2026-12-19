856e383fde841a390fbf011d3b9d1a88a0989e0b
family: disposition-claim-overstated (failing review r2-1, finding F2.1)
defect form: a row of the index that says a note was closed or marked everywhere ("each", "all", "where named") when the ledger holds a case that is not done.
search command: grep -n -i -E 'marked|labelled|all 71|every moved|each is|every named' .dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/artifacts/dispositions.md
before-output: line 24 (R-09 label: the snapshot has the words "Historical account" at lines 22 and 38, one per row named, true); line 35 (the site: the "local-only" marker is at ledger lines 3, 41 and 42, while the bare progress.md at lines 24 and 28 has none); line 36 ("all 71 named test citations": the snapshot has 71 mentions, 70 distinct, true); line 63 ("every moved citation ... re-read", checked by t9-citations.log, true).
coupled sites: none beyond line 35.
