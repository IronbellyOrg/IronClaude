d968187913afd0f254eb6e41b53d8329604751ea 1c6b14b90a110be35403f25f101a3d2692f289f9
T11.AC1 met: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/g2-summary.txt:1, :4, :10-12, :925-999, :1000, :1028, :1268-1278
T11.AC2 met: .dev/issues/761/gap-coverage-761.draft.md:5-6; .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/draft-hashes.txt:26
T11.AC3 unmet: .dev/issues/761/gap-coverage-761.draft.md:2644, :2739; finding F4.1, F4.2 (and met otherwise, as far as files can show)
F1.1 resolved
F2.1 resolved
F3.1 resolved
F3.2 resolved
F4.1 sev=blocking trigger=B2 ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:2739 anchor=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:381 chk=n,y,n,n family=log-what-field fix=for the 15 rebuilt lines L343, L353, L381, L388, L409, L436, L446, L593, L665, L675, L693, L695, L696, L845 and L1193 copy the quoted words as one unbroken stretch of the feed record's after-text, then re-run a substring test of each quote against its feed record first=A2 origin=fix-induced: the fix pass rebuilt these lines with quotes that are not in the record
F4.2 sev=blocking trigger=B2 ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:2644 anchor=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/change-feed.md:433 chk=n,y,n,n family=log-what-field fix=rebuild L433 (draft line 2778) so its what field quotes the first changed words, then restate the scan at line 2644 with its pattern, kind, count and total and the real count after the rebuild first=A2 origin=fix-induced: the block says a scan flagged 0 of 849 lines but L433 still carries no changed word, and the scan sentence names no command or pattern
