2d676398973d18d8cee820e625efe9b348b5e5ff
family negative-search-claim
defect form: a sentence says a search of a body or file matches only some lines while the search as worded (not whole-word) matches more
command: grep -n -F -e 'case-insensitive search' -e 'case-insensitive whole-word search' -- .dev/issues/761/gap-coverage-761.draft.md
before:  (draft lines before the fix; 278 and 1129 concern #957)
coupled sites: the T10 hash line of .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt and the T10 feed records for S-251 and for the gap-9 #957 row
after: 278,1129,
