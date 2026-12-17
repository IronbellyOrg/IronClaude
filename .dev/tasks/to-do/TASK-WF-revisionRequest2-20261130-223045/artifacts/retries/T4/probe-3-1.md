d0ee057ddb1fe8b8e5ade0a7fa0184a67452bbe8
family register-read-time
defect form: the read-time window of a register row states a shorter span than the reads that the evidence file attributes to that row
command: grep -n -F -e '00:28:04Z' -e '00:41:36Z' -- .dev/issues/761/gap-coverage-761.draft.md .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/evidence-891.md
before: .dev/issues/761/gap-coverage-761.draft.md:280:| S-253 | git reads at t;.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/ev;.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/ev;.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/ev;
coupled sites: the T4 line of .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt (the register hash depends on the row text) and the T4 change record of .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md that names S-253
after: .dev/issues/761/gap-coverage-761.draft.md:280;.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/evidence-891;.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/evidence-891;.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/evidence-891;
