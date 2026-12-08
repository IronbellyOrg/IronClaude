8f678b7c9d86b0bc20f9e375ceedec385c2535ae
family built-citation
defect form: a sentence says the #698 answers are given and built without PR 938's merge SHA and merge date in the same sentence
command: grep -n -F -e 'answers are given and built' -e 'answers it also waited for are given and built' -e 'with its answers built' -- .dev/issues/761/gap-coverage-761.draft.md
before: 397,403,438,954,990,992,996,1876, (draft lines before the fix; 954, 990, 992 and 996 are in gap 7, 403 and 438 in gap 1 whose entry carries the SHA at line 397)
coupled sites: the T13 feed records for those draft lines and the T13 line of .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt
family feed-accuracy
defect form: a feed record lists which fields of a gap say a fact, while another field also says it
command: grep -n -F -e 'only `remaining`, `cover items`' -- .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md
before:  (feed line)
coupled sites: feed record for draft line 422 (gap 1 simplification)
after: 397,992,996,; feed: 
