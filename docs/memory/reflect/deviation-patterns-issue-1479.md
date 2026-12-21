# Reflect deviation patterns: issue-1479

## pre-issue1479Release-20261220160450 (UC-1, issue 1479 live-session plan, 2026-12-20)
- Recurring pattern: a plan that removes a person step greps the files it edits but not the sibling refs that say the same thing (`refs/promote.md:71`, `SKILL.md:104`). Grep the whole skill folder for the old phrase before accepting the edit list.
- Recurring pattern: removing a clause leaves a second pin of the same text in another test (`test_release_testing_protocol.py:1032-1035` besides `:1320-1321`); grep the tests for the removed phrase, not only the test the design names.
- Recurring pattern: adding a script to a skill folder breaks exact-list tests (`test_release_testing_e2e_install.py:849-857`) and presence loops in step files (`G01-routing-help.md:68`); a plan that adds a script must list them and run the full suite.
- New pattern: a settings-file `env` cannot set `HOME` for a Claude session (proven on the test workspace, `.dev/issues/1479/proof/home-env.txt`), so a step that starts Claude with its own home needs a shell, not `orca agent launch`.
- New pattern: writing a session's settings into the session folder changes checks that expect the folder empty (`ls -A "$S"`); a plan that writes into a step's folder must list those checks.
- Process note: the Round 2.5 invariant probe found the safety blocker (sessions without the shim folder run the real logged-in `gh` with permission prompts off) that neither reviewer card raised.

## pre-workflowSource2-20261220171904 (UC-1, regenerated plan, second review, 2026-12-20)
- Recurring pattern: a plan copied from its design inherits the design's test facts; the design cited `test_release_testing_build_template.py:1772-1777` but not `:1770` (last two entries fixed), and its pin delete list missed `test_release_testing_protocol.py:1048-1051`. Check each acceptance check against the test file, not the design.
- Recurring pattern: an acceptance grep that must print nothing needs an anchored pattern; `PERSON` matches `PERSONAS.md` (`G01-routing-help.md:28`), and "person's step" also sits on a line the task does not edit (`G06-pr-git-closeout.md:5`). Grep the whole file before writing the check.
- New pattern: telling a new script to reuse a shared helper (`common.sh` `parse_flags`, `refuse`) without checking the helper's closed flag list and output format; a value-less flag and a different refusal line both fail.
- New pattern: `run-test.sh` never runs a step whose Do block is only a `reuse:` line (`NOBLOCK`), and four groups' fixture steps are such lines; a method that says "run the scripted tiers" must also run the reuse entries, with the home the live sessions use.
- Process note: reviewer 1 checked the plan's checks against today's files and found four that fail; reviewer 2 checked the plan against the design and scripts and found three others. Each missed the other's kind; brief both reviewers to run both kinds.
