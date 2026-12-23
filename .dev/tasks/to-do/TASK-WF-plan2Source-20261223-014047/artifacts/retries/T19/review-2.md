f5f936b3c3246aa627f8ce1bfb36cbbc1fa0d55b tree=a27944c5465ba95b422786e808c8de1eb0f450b4
T19.AC1 met: `src/superclaude/cli/review/decide/pipeline/run.py:105`, `src/superclaude/cli/review/decide/pipeline/run.py:136`, `tests/review/decide/test_run.py:137`, `tests/review/decide/test_run.py:152`, `tests/review/decide/test_run.py:165`
T19.AC2 met: `src/superclaude/cli/review/decide/pipeline/collision.py:50`, `src/superclaude/cli/review/decide/pipeline/collision.py:67`, `tests/review/decide/test_run.py:207`, `tests/review/decide/test_run.py:221`, `tests/review/decide/test_run.py:237`
T19.AC3 met: `src/superclaude/cli/review/decide/pipeline/record.py:111`, `src/superclaude/cli/review/decide/pipeline/record.py:162`, `tests/review/decide/test_run.py:290`, `tests/review/decide/test_run.py:319`, `tests/review/decide/test_run.py:349`
T19.AC4 met: `tests/review/decide/test_run.py:381`
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 resolved
F1.6 resolved
F1.7 resolved
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/stages.md:40 anchor=src/superclaude/cli/review/decide/contract.py:504 chk=n,y,n,n family=owner-reentry fix=once a new owner answer is recorded, set aside any earlier result, after the all-cards-finished check, and test it with a blocked card first=A2 origin=late: the instructions say to rework the card after an answer and finish, but finish fails with 'result file already exists' unless the old result was waiting; a PARTIAL run with a blocked card can never be rewritten.
F2.2 sev=minor trigger=none ac=scope at=src/superclaude/cli/review/decide/pipeline/run.py:239 chk=n,n,n,n first=A2 origin=late: finish renames the waiting result before it knows the reworked cards are done; a 'not finished' stop leaves no result file.
F2.3 sev=minor trigger=none ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/stages.md:42 chk=n,n,n,n first=A2 origin=late: the rework order is hard to follow, omits the record legend refresh, and no step saves the owner's answer as an evidence entry.
F2.4 sev=minor trigger=none ac=scope at=src/superclaude/cli/review/decide/pipeline/run.py:310 chk=n,n,n,n first=A2 origin=late: a card that renames an offered option counts as an option the pipeline added.
F2.5 sev=minor trigger=none ac=scope at=src/superclaude/cli/review/decide/pipeline/run.py:42 chk=n,n,n,n first=A2 origin=late: the minimum CLI version 6.5.0 is an existing release without the decide command.

operator review r2-2 tree=4c615756a73b584f35f4045d59bf222578497c6b
The reviewer numbered these F3.1 to F3.3; they are F2.6 to F2.8 (attempt 2).
T19.AC1 met: `src/superclaude/cli/review/decide/pipeline/run.py:124`, `src/superclaude/cli/review/decide/pipeline/run.py:145`, `tests/review/decide/test_run.py:137`, `tests/review/decide/test_run.py:152`, `tests/review/decide/test_run.py:165`
T19.AC2 met: `src/superclaude/cli/review/decide/pipeline/collision.py:50`, `src/superclaude/cli/review/decide/pipeline/collision.py:68`, `tests/review/decide/test_run.py:207`, `tests/review/decide/test_run.py:221`, `tests/review/decide/test_run.py:237`
T19.AC3 met: `src/superclaude/cli/review/decide/pipeline/record.py:74`, `src/superclaude/cli/review/decide/pipeline/record.py:162`, `tests/review/decide/test_run.py:290`, `tests/review/decide/test_run.py:319`, `tests/review/decide/test_run.py:349`
T19.AC4 met: `tests/review/decide/test_run.py:381`
F2.1 resolved
F2.6 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/stages.md:11 anchor=src/superclaude/cli/review/decide/pipeline/preflight.py:44 chk=n,y,n,n family=missing-preflight fix=tell the full pipeline to run preflight and its test calls before the first model call, and test the line first=A2 origin=late: the stage instructions use the panel's seats but never run the command that picks them.
F2.7 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/pipeline/run.py:305 anchor="an unknown option is refused unless the pipeline added that option itself" chk=n,n,n,y family=option-id fix=finish refuses an open card that lacks an option id the request gave, test with a renamed option first=A2 origin=late: every card option not in the request counts as added, so a renamed request option is reported ok under an id the caller never sent (noted as minor F2.4 before).
F2.8 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md anchor=src/superclaude/cli/review/decide/pipeline/run.py:224 chk=n,y,n,n family=stale-record fix=correct the sentence: an added option is reported by its id on an ok row first=A2 origin=late: the record of choices says such a pick gives a failed row; the code writes an ok row.

operator review r2-3 tree=ccb285086aec12a492cd764c4069806acdf19f11
The reviewer numbered these F3.1 and F3.2; they are F2.9 and F2.10 (attempt 2).
F2.6 resolved
F2.7 resolved
F2.8 resolved
F2.9 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/stages.md:35 anchor=src/superclaude/cli/review/decide/pipeline/models.py:17 chk=n,y,n,n family=missing-ledger-finish fix=tell the session to close every reserved call, test the line first=A2 origin=late: a run that follows the notes leaves models.jsonl empty.
F2.10 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/stages.md:15 anchor=src/superclaude/skills/sc-decide-protocol/refs/stages.md:15 chk=n,y,n,n family=writer-inputs fix=list the request and evidence files as inputs of the card writer, test the line first=A2 origin=late: a writer given only the listed inputs cannot keep the caller's option ids.

operator review r2-4 tree=98d598de02a4956a1b5f1c419636e4de2b740db1
F2.9 resolved
F2.10 resolved
F2.11 to F2.14: all four answers no, so minor; recorded in notes.md. T19.AC1 to T19.AC4 met.
