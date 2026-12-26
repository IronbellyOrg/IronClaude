3575d8d70118fb05deb22e3b606fc1c7dfc3c5ef
family: unsourced-claim
defect form: a time or a count in the evaluation record that no file of Task 1, Task 2 or Task 3 holds.
command: grep -n -F -e "19:52:03" -e "one status read" .dev/tasks/to-do/TASK-WF-deliverable2OfIs-20261225-194420/artifacts/codegraph-evaluation.md
before:
29:- One earlier hash exists. The frozen file was first hashed at 19:52:03Z. An independent check of that file, made before any copy, index or query existed, found that one line gave the number 245 beside text that is on line 244 of the real file. That one line was corrected and the file was hashed again at 19:58:20Z. Nothing had been measured at that time.
108:- What a skip would save is small. On the fault case the call made one status read, one outline read, three symbol lookups, one callers query, one impact query and a few searches. This evaluation measured no cost that would justify a second path and a changed test.
coupled sites: the second copy of the record at .dev/issues/1793/codegraph-evaluation.md (must stay byte-identical). The other times in the record were checked by hand against their sources: 19:58:20Z (t1-frozen-cases.sha256 line 2), 20:00:06Z, 20:00:19Z, 20:00:34Z and 20:02:17Z (t2-callers-comparison.md sections 1 and 2), 20:05:32Z (t3-outline-comparison.md section 1); each is in its source file.
after:
(no line printed)
