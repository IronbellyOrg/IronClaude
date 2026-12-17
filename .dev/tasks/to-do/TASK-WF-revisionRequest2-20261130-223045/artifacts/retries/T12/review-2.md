f142ffd77d0c5341a247283d5de400406dbfc0bc tree=dfde03e2f5d880fbae48dfdf7aa45d0faf389fe6
(AC marks of the reviewer, condensed; citations kept)
F1.1 resolved
T12.AC1 met T12.AC1@.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md:617
T12.AC2 met T12.AC2@.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md:616
T12.AC3 met T12.AC3@.dev/issues/761/gap-coverage-761.draft.md:1650
T12.AC4 met T12.AC4@.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt:13
F2.1 sev=blocking trigger=B2 ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:1687 anchor=src/superclaude/cli/issue_watch/cycle.py:1101 (at pin 02076ed80cec47... git blame 92337992f, PR #944; :1102 "# Issue 891: a claimed issue is read once per cycle.") chk=n,y,n,n family=read-attribution fix=reorder the row to credit four skip reasons and the one Project read per cycle of each claimed entry (cycle.py:1101 to :1108) to PR #944 and the fifth skip reason (audit.py:89) and the Status-events read to PR #946; make the same fix in feed record 596, then rebuild the T12 hash line first=A2 origin=fix-induced: the F1.1 repair placed "and #946 the fifth, implement_mover_unauthorized (audit.py:89)" in front of "and one Project read per cycle of each claimed entry", so the row now reads as crediting that read to PR #946; git blame puts it on 92337992f, PR #944; PR #946 adds only the Status-events read.
F2.2 sev=note trigger=none ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:1687 anchor=none chk=n,n,n,n family=ambiguity first=A2 origin=fix-induced: same sentence, see F2.1.
