d0ee057ddb1fe8b8e5ade0a7fa0184a67452bbe8
family feed-891-entry-coverage
defect form: a gap entry that cites a source the task read (here #891 / S-43) has no T4 queue record in the change feed, so the feed does not name every entry the source changes
command: grep -n -F -e '#891' -e 'S-43' -- .dev/issues/761/gap-coverage-761.draft.md
before: (output of the command restricted to gap sections, each line cut at 100 characters; gaps naming #891: gap-1 (381,382,384,394,413), gap-3, gap-5 (736), gap-7 (914,978), gap-9, gap-10, gap-15; T4 queue records named gap-3, gap-9, gap-10, gap-15, gap-17, gap-18 and K-3 only)
coupled sites: the feed records 'queue | T4' in .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md (one per entry group) and the T2 queue record for S-43 at the feed line starting 'queue | T2 | ./artifacts/register-recompare.tsv | S-43 changed'
after: gap-1 394 413 queued; gap-5 736 queued; gap-7 914 978 queued (T4 queue records now name gap-1, gap-3, gap-5, gap-7, gap-9, gap-10, gap-15, gap-17, gap-18 and K-3)
