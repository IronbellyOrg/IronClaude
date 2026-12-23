# Final check: record-commit rejects a commit that carries an unrelated file

Two tests were added to `tests/skills/test_skill_creator_script.py`, after
`test_rerun_after_the_commit_adopts_it_and_never_commits_twice`:

- `test_record_commit_refuses_an_unrelated_file_in_the_commit`
- `test_adopt_refuses_an_unrelated_file_in_the_commit`

In both, the session's commit line carries one extra staged file, `notes.txt`, and the
run's `Skill-creator-run:` trailer. `creator.sh` refused both cases, so it was not changed.
`outside_approved_set` is raised only by `record-commit --adopt`; it is reached here by a
direct call and by a rerun whose `stage-plan` answers `adopt`.

## Selected tests

```text
$ PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/skills/test_skill_creator_script.py -q -p no:cacheprovider -k "record_commit or adopt or unrelated or publication"
================ 14 passed, 180 deselected, 1 warning in 22.20s ================
$ scripts/ruff.sh check tests/skills/test_skill_creator_script.py
All checks passed!
$ scripts/ruff.sh format --check tests/skills/test_skill_creator_script.py
1 file already formatted
```

## Observed lines and no-publication observations

Output of a scratch script (outside the checkout) that drove the test harness through both
cases and printed each verb's result.

```text
== file-list
  files in HEAD: ['.dev/tasks/done/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md', '.dev/tasks/done/TASK-WF-sample-20261201-000000/progress.md', '.dev/tasks/done/TASK-WF-sample-20261201-000000/return-contract.yaml', '.dev/tasks/done/TASK-WF-sample-20261201-000000/source.md', 'notes.txt', 'src/foo.py', 'src/superclaude/commands/sample.md', 'src/superclaude/skills/sc-sample-protocol/SKILL.md', 'src/superclaude/skills/sc-sample-protocol/refs/work.md']
  stage list:    ['.dev/tasks/done/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md', '.dev/tasks/done/TASK-WF-sample-20261201-000000/progress.md', '.dev/tasks/done/TASK-WF-sample-20261201-000000/return-contract.yaml', '.dev/tasks/done/TASK-WF-sample-20261201-000000/source.md', 'src/foo.py', 'src/superclaude/commands/sample.md', 'src/superclaude/skills/sc-sample-protocol/SKILL.md', 'src/superclaude/skills/sc-sample-protocol/refs/work.md']
$ record-commit 
  exit=1 stdout='record-commit: refused E-SKC-COMMIT file_list_differs notes.txt\n' stderr=''
$ push-check
  exit=2 stdout='' stderr='creator.sh push-check: .dev/skill-creator/fa6359ce6a05/commit.md is missing: run record-commit first\n'
$ wave-check --wave 6
  exit=1 stdout='wave-check: refused 6 E-SKC-COMMIT no_commit_record .dev/skill-creator/fa6359ce6a05/commit.md\n' stderr=''
  commit.md exists: False
  origin heads before: {'integration': 'a7c215a7f56c3becc2b80a2bff7ca6440c8619dc', 'master': 'a7c215a7f56c3becc2b80a2bff7ca6440c8619dc', 'staging': 'a7c215a7f56c3becc2b80a2bff7ca6440c8619dc'}
  origin heads after:  {'integration': 'a7c215a7f56c3becc2b80a2bff7ca6440c8619dc', 'master': 'a7c215a7f56c3becc2b80a2bff7ca6440c8619dc', 'staging': 'a7c215a7f56c3becc2b80a2bff7ca6440c8619dc'}
  git push calls: []; gh calls: []
== adopt
  files in HEAD: ['.dev/tasks/done/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md', '.dev/tasks/done/TASK-WF-sample-20261201-000000/progress.md', '.dev/tasks/done/TASK-WF-sample-20261201-000000/return-contract.yaml', '.dev/tasks/done/TASK-WF-sample-20261201-000000/source.md', 'notes.txt', 'src/foo.py', 'src/superclaude/commands/sample.md', 'src/superclaude/skills/sc-sample-protocol/SKILL.md', 'src/superclaude/skills/sc-sample-protocol/refs/work.md']
  stage list:    ['.dev/tasks/done/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md', '.dev/tasks/done/TASK-WF-sample-20261201-000000/progress.md', '.dev/tasks/done/TASK-WF-sample-20261201-000000/return-contract.yaml', '.dev/tasks/done/TASK-WF-sample-20261201-000000/source.md', 'src/foo.py', 'src/superclaude/commands/sample.md', 'src/superclaude/skills/sc-sample-protocol/SKILL.md', 'src/superclaude/skills/sc-sample-protocol/refs/work.md']
$ record-commit --adopt
  exit=1 stdout='record-commit: refused E-SKC-COMMIT outside_approved_set notes.txt\n' stderr=''
$ push-check
  exit=2 stdout='' stderr='creator.sh push-check: .dev/skill-creator/fa6359ce6a05/commit.md is missing: run record-commit first\n'
$ wave-check --wave 6
  exit=1 stdout='wave-check: refused 6 E-SKC-COMMIT no_commit_record .dev/skill-creator/fa6359ce6a05/commit.md\n' stderr=''
  rerun: next=Next(wave=6, folder='-'); stage-plan: adopt 6c578a61fecaf9ef4f39f582ed9df3e7986b5dee
$ record-commit --adopt (as the rerun reached it)
  exit=1 stdout='record-commit: refused E-SKC-COMMIT outside_approved_set notes.txt\n' stderr=''
$ push-check
  exit=2 stdout='' stderr='creator.sh push-check: .dev/skill-creator/fa6359ce6a05/commit.md is missing: run record-commit first\n'
  commit.md exists: False
  origin heads before: {'integration': 'a7c215a7f56c3becc2b80a2bff7ca6440c8619dc', 'master': 'a7c215a7f56c3becc2b80a2bff7ca6440c8619dc', 'staging': 'a7c215a7f56c3becc2b80a2bff7ca6440c8619dc'}
  origin heads after:  {'integration': 'a7c215a7f56c3becc2b80a2bff7ca6440c8619dc', 'master': 'a7c215a7f56c3becc2b80a2bff7ca6440c8619dc', 'staging': 'a7c215a7f56c3becc2b80a2bff7ca6440c8619dc'}
  git push calls: []; gh calls: []
```

`commit.md` was never written, `push-check` stopped for lack of it (exit 2), origin's
branches are the same before and after (the run's feature branch is not on origin), and
there were no `git push` calls and no `gh` calls.

## Mutation results

Copies of `creator.sh` under `/tmp`, run through `SKC_CREATOR_SCRIPT` with
`-k refuses_an_unrelated_file`.

```text
=== mutant filelist
2032c2032
<         if [ "$files" != "$stage" ]; then
---
>         if false; then
E   AssertionError: 
E   assert (0, 'record-c...975e688487\n') == (1, 'record-c... notes.txt\n')
E     
E     At index 0 diff: 0 != 1
E     Use -v to get more diff
FAILED tests/skills/test_skill_creator_script.py::test_record_commit_refuses_an_unrelated_file_in_the_commit
============ 1 failed, 1 passed, 192 deselected, 1 warning in 9.85s ============
=== mutant approved
2027c2027
<             approved_path "$p" || refuse E-SKC-COMMIT outside_approved_set "$p"
---
>             :
E   AssertionError: 
E   assert (0, 'record-c...7784dcda55\n') == (1, 'record-c... notes.txt\n')
E     
E     At index 0 diff: 0 != 1
E     Use -v to get more diff
FAILED tests/skills/test_skill_creator_script.py::test_adopt_refuses_an_unrelated_file_in_the_commit
============ 1 failed, 1 passed, 192 deselected, 1 warning in 5.73s ============
```
