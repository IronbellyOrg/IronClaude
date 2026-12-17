949f6305f066ac0fcec8c22b2a8979ac1ddacd56
family unsupported-negative
defect form: a sentence or record that says a test, grep or line does not exist or printed no match, while it exists at the pin or the grep was narrower than stated
command: grep -n -F -e 'no test names' -e '(no match)' -- .dev/issues/761/gap-coverage-761.draft.md .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md
before: .dev/issues/761/gap-coverage-761.draft.md:570:- I-05, I-06, I-07 re-li;.dev/issues/761/gap-coverage-761.draft.md:1199:- I-05, I-06, I-07 re-l;.dev/issues/761/gap-coverage-761.draft.md:1288:- I-05, I-06, I-07 re-l;.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/ch;
coupled sites: S-253 read-time column and note in .dev/issues/761/gap-coverage-761.draft.md (line 280), the T8 line of .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt
family read-time-attribution
defect form: a comment or read is given a read time that its cited register row holds for another read
command: grep -n -F -e '7289453506' -- .dev/issues/761/gap-coverage-761.draft.md
before: 70,580,1210, (draft lines)
coupled sites: row S-43 (line 70) note
after: 70,580,1210, (no test names gone; 1210 now 23:05:10Z)
