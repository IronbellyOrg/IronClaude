c094711b7d32ff4ffee2745e0d8897b38fea07d2

## pr-handoff (F1.1, F1.2)
Defect: the handoff to pr-submit misses something pr-submit needs (a published branch, the worktree folder).
Command: grep -n -E next=/sc:pr-submit|--monitor 3 src/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh src/superclaude/skills/sc-closeout-protocol/refs/shadow-results.md src/superclaude/skills/sc-closeout-protocol/SKILL.md src/superclaude/commands/closeout.md
Before:
src/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh:69:echo "SHADOW ready n=${N} branch=${branch} files=${#files[@]} next=/sc:pr-submit --monitor 3 --head ${branch}"
src/superclaude/skills/sc-closeout-protocol/refs/shadow-results.md:16:   branch. Hand the push and the pull request to `/sc:pr-submit --monitor 3 --head <branch>` by the
src/superclaude/skills/sc-closeout-protocol/SKILL.md:61:With `--no-pr --issue <N>` the waves below do not run: load `refs/shadow-results.md` and follow it, and nothing else. It commits only the result
src/superclaude/commands/closeout.md:35:| `<PR>` | yes, unless `--no-pr` | A pull request number (`661` or `#661`) or its URL on the origin repo; a URL for another repo is refused. `--no-pr --issue <N
Coupled: tests/skills/test_closeout_shadow_results.py pins the ready line; plugins/superclaude copies of the four files.

## shadow-rule (F1.3, F1.4)
Defect: the results rule reads before the fetch that drops deleted branches; no test shows a worktree kept.
Command: grep -n -E read_shadow_state|_count_local_commits\(|_rule9 scripts/worktree_cleanup.py tests/worktree_cleanup/test_shadow_rule.py tests/worktree_cleanup/test_pipeline.py
Before:
scripts/worktree_cleanup.py:2527:def _rule9(i: RuleInputs) -> str | None:
scripts/worktree_cleanup.py:2531:def read_shadow_state(runner: Runner, worktree: str) -> str:
scripts/worktree_cleanup.py:2568:        (_rule1, _rule2, _rule3, _rule4, _rule5, _rule6, _rule7, _rule8, _rule9), 1
scripts/worktree_cleanup.py:5394:def _count_local_commits(
scripts/worktree_cleanup.py:5448:        inp = dataclasses.replace(inp, shadow=read_shadow_state(runner, wt.path))
scripts/worktree_cleanup.py:5475:            count, count_failure = _count_local_commits(runner, wt.path, fetch)
tests/worktree_cleanup/test_shadow_rule.py:29:    return wc.read_shadow_state(runner_cls(), str(path))
tests/worktree_cleanup/test_shadow_rule.py:59:    assert wc.read_shadow_state(runner, str(topic)) == wc.SHADOW_UNREAD
tests/worktree_cleanup/test_shadow_rule.py:67:    assert wc._rule9(inp) is None
tests/worktree_cleanup/test_shadow_rule.py:70:        assert wc._rule9(kept) == reason
Coupled: scripts/worktree_cleanup.py assess and decide.

## closeout-text (F1.5)
Defect: text written for the pull request path is read as true for --no-pr too.
Command: grep -n -E result block|nothing else on disk src/superclaude/commands/closeout.md src/superclaude/skills/sc-closeout-protocol/SKILL.md
Before:
src/superclaude/commands/closeout.md:54:One YAML result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It holds the verdic
src/superclaude/commands/closeout.md:67:- Print the result block last, also after a stop.
src/superclaude/skills/sc-closeout-protocol/SKILL.md:37:| `refs/result.md` | wave 3: the result block, the check, the hand-back copy rules, how the orchestrator calls the scripts |
src/superclaude/skills/sc-closeout-protocol/SKILL.md:42:| `templates/result.md` | wave 3: the fixed shape of the printed result block |
src/superclaude/skills/sc-closeout-protocol/SKILL.md:68:2. **Wave 1, truth check.** Run `<skill base>/scripts/branch-landed.sh <PR>` and keep its one line. Only `MERGED` goes on. Any other verdict (`O
src/superclaude/skills/sc-closeout-protocol/SKILL.md:76:4. **Wave 3, check and return.** Load `refs/result.md` and `templates/result.md`. Run `<skill base>/scripts/settle.sh check`, giving it the two 
src/superclaude/skills/sc-closeout-protocol/SKILL.md:80:Print the result block last, also after a stop. It is printed from wave 0 on: a STOP in wave 0 or wave 1 prints the block with `status: stopped`
src/superclaude/skills/sc-closeout-protocol/SKILL.md:121:- Print the result block last, also after a stop.
Coupled: the Will bullets of command and skill must stay equal (tests/commands/test_closeout_command.py).
after: (pr-handoff, shadow-rule, closeout-text)
after: src/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh:120:echo "SHADOW ready n=${N} branch=${branch} pushed=${head} files=$(IFS=,; echo "${files[*]}") worktree=${wt} next=/sc:pr-submit
after: src/superclaude/skills/sc-closeout-protocol/refs/shadow-results.md:23:   pull request to `/sc:pr-submit --monitor 3 --base integration --head <branch> --worktree <path>`
after: src/superclaude/skills/sc-closeout-protocol/SKILL.md:61:With `--no-pr --issue <N>` the waves below do not run: load `refs/shadow-results.md` and follow it, and nothing else. It commits only the result
after: src/superclaude/commands/closeout.md:35:| `<PR>` | yes, unless `--no-pr` | A pull request number (`661` or `#661`) or its URL on the origin repo; a URL for another repo is refused. `--no-pr --issue <N
after: 2531:def read_shadow_state(runner: Runner, worktree: str) -> str:
after: 5394:def _count_local_commits(
after: 5474:            count, count_failure = _count_local_commits(runner, wt.path, fetch)
after: 5484:        inp = dataclasses.replace(inp, shadow=read_shadow_state(runner, wt.path))
after: src/superclaude/commands/closeout.md:54:One YAML result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage stop prints only the usage). It holds the verdic
after: src/superclaude/commands/closeout.md:67:- Print the result block last, also after a stop (not on the `--no-pr` path, which prints its own line and the URL).
after: src/superclaude/skills/sc-closeout-protocol/SKILL.md:37:| `refs/result.md` | wave 3: the result block, the check, the hand-back copy rules, how the orchestrator calls the scripts |
after: src/superclaude/skills/sc-closeout-protocol/SKILL.md:42:| `templates/result.md` | wave 3: the fixed shape of the printed result block |
after: src/superclaude/skills/sc-closeout-protocol/SKILL.md:68:2. **Wave 1, truth check.** Run `<skill base>/scripts/branch-landed.sh <PR>` and keep its one line. Only `MERGED` goes on. Any other verdict (`O
after: src/superclaude/skills/sc-closeout-protocol/SKILL.md:76:4. **Wave 3, check and return.** Load `refs/result.md` and `templates/result.md`. Run `<skill base>/scripts/settle.sh check`, giving it the two 
after: src/superclaude/skills/sc-closeout-protocol/SKILL.md:80:Print the result block last, also after a stop. It is printed from wave 0 on: a STOP in wave 0 or wave 1 prints the block with `status: stopped`
after: src/superclaude/skills/sc-closeout-protocol/SKILL.md:121:- Print the result block last, also after a stop (not on the `--no-pr` path, which prints its own line and the URL).
