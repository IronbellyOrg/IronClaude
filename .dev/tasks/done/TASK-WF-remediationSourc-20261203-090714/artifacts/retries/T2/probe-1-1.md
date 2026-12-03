3bbd6b498801315eb0eb8b276dcd56cbe22631bb
family: colliding-subject-time-pin
defect form: the pull request commits of the colliding-subject test take the real clock time, only the squash commit has a pinned author time.
command: grep -n -F -e "author_date" -e "GIT_AUTHOR_DATE" tests/skills/test_closeout_protocol.py
before:
650:        author_date: str | None = None,
654:        ``message`` and ``author_date`` apply to the squash commit only.
669:            env_extra={"GIT_AUTHOR_DATE": author_date} if author_date else None,
1023:        author_date="2001-02-03T04:05:06Z",
coupled sites: pr_branch and commit_files (lines 609-640, they make the pull request commits); _lost_file_setup (lines 871-880, the setup the test calls); the colliding-subject test (lines 1013-1028).
after:
614:        author_date: str | None = None,
618:        ``author_date`` pins the author time of this one commit.
637:            env_extra={"GIT_AUTHOR_DATE": author_date} if author_date else None,
648:        author_dates: list[str] | None = None,
652:        ``author_dates`` pins the author time of each commit, one per commit.
663:                author_dates[index] if author_dates else None,
676:        author_date: str | None = None,
680:        ``message`` and ``author_date`` apply to the squash commit only.
695:            env_extra={"GIT_AUTHOR_DATE": author_date} if author_date else None,
1058:        author_date="2001-02-03T04:05:06Z",
