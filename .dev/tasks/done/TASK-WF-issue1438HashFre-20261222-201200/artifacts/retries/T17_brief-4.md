pick: advice-4-a.md; runner-up: advice-4-b.md; reason: tie, -a
## Task 17: Cover the reflect, workflow and Decide consumers of the review engine

Acceptance criteria:
T17.AC1: The new tests in `tests/review/test_review_cross_caller.py` and `tests/review/test_review_panel_reflect_profile.py` cover the document review loop, reflect default Tier 2, workflow plan review (through the reflect call) and the Decide templates, and each fails if its consumer's resolution changes or a same-family grader is returned.
T17.AC2: `uv run pytest tests/review -v` passes with no pinned fixture edited, and `git diff --stat` shows no change under `src/superclaude/cli/review/decide/`.

Steps:
1. **Restore the good parts of attempt 3** in `/home/coder/workspaces/worktrees/IronClaude/issue-1438/tests/review/test_review_cross_caller.py`:
   - the docstring fix, and the assert that replaces `pytest.skip` in `_reflect_panel_engine`
   - the pinned command texts, `_rows`, `_grader`, `_check_grader` and `_one_seat`
   - the anthropic-only stand-in test
   - the workflow reader's checks (the reflect call is present, `--t2-engine` is absent) and the check that reflect's default engine is `panel`

   Leave `_resolve_args` alone, because older tests use it.

2. **Make the readers return the raw command text.** Use `_RESOLVE.findall` and require exactly one match, equal to the pinned text. Search the whole prompt file for the loop. For reflect, search from `**Panel-mode steps` to `### 4.5 `, and assert that both markers exist.

3. **Add one fill helper** that the consumer tests use instead of `_resolve_args`:
   ```python
   def _fill(command: str, values: dict) -> list[str]:
       """Every placeholder filled; None drops its option (reflect's unknown-executor rule)."""
       assert set(re.findall(r"<[^>]+>", command)) == set(values)
       for name, value in values.items():
           if value is None:
               command, n = re.subn(rf"--\S+ {re.escape(name)} ?", "", command)
               assert n == 1
           else:
               command = command.replace(name, value)
       return command.split()
   ```

4. **Document review loop: run every combination** of kind (`first`, `re-review`), four run ids including `RUN_ID`, and three shells: clean, `T3Model01` set, and `SUPERCLAUDE_REVIEW_ENV=gateway`. The command has no `--env`, so the shell chooses the environment. Never add `--env` here. Expected `(model, stand_in, launch)` rows:

   | Kind | Clean shell (anthropic-only) | Either gateway shell |
   |---|---|---|
   | first | Sonnet False `sonnet`; Haiku True `haiku`; Haiku True `haiku` | muse-wonder-1.0, gpt-6.1-sol, muse-ember-1.1, each False None |
   | re-review | Sonnet False `sonnet` only | muse-wonder-1.0 False None only |

   Also assert that `review_kind` and `environment` in the output match the case.

5. **Reflect and workflow plan review: run every combination** of the four run ids and the executor class, which is `None` or one of the nine classes. Assert that the listed classes equal `set(load_tiers()["classes"].values())`, so a new class fails until it is pinned.
   - Run the command exactly as written first, in all three shells. It must stay anthropic-only each time.
   - Only then replace its `--env` value with `gateway`.

   | Executor class | anthropic-only | gateway |
   |---|---|---|
   | omitted, opus, fable, glm, grok, qwen | Sonnet False `sonnet`; Haiku True `haiku` | the three gateway rows |
   | sonnet | exit 1, `ExclusionExhausted: no model available for tier5a after exclusion` | the three gateway rows |
   | haiku | Sonnet only | the three gateway rows |
   | gpt | as omitted | muse-wonder-1.0, muse-ember-1.1 |
   | muse | as omitted | Sonnet False None; gpt-6.1-sol False None |

   Add one case for a class the tier file does not know (`kimi`): it must exit non-zero with `unknown class`.

6. **Check graders for every model that appears in any row of steps 4 and 5**, through `_check_grader` only. In gateway, a Muse judge gets the named refusal and every other judge gets exactly `["muse-wonder-1.0"]`. In anthropic-only, the packaged graders are always refused.

7. **Decide: cover its real options and run ids.** The recorded studies use these options (`/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/decide-eval/studies/owner30-s1/arms.json:4-14`). Pin them in the test and do not read that file from it. Run each case in gateway with `RUN_ID` plus 20 fixed run ids, and require the set of model orders seen to equal the allowed set:

   | Template and options | Allowed orders |
   |---|---|
   | solo-t1b | Sonnet |
   | solo-t3 | glm-5.4 |
   | small2, with and without `--strict-distinct` | glm-5.4, qwen4-max |
   | small3 | gpt-6-luna, then glm-5.4 and qwen4-max in either order (both must occur) |
   | small3 with `--strict-distinct --hard-exclude-class gpt --hard-exclude-class muse` | claude-haiku-5-5, then the same two in either order (both must occur) |

   For `RUN_ID`, also pin the exact small3 order: qwen4-max before glm-5.4. Every row is `stand_in` False and `launch` None. Every model as judge gets exactly `["muse-wonder-1.0"]`.

8. **Reflect profile test.** In `/home/coder/workspaces/worktrees/IronClaude/issue-1438/tests/review/test_review_panel_reflect_profile.py`, restore attempt 3's test, including its clean-shell setup. Read the command through the shared reader and run the step 5 table. Assert `_REFLECT_MAX_REVIEWERS == 3` and at most 3 rows in every case. Do not import the `_isolated` fixture.

9. **Break things on purpose in a scratch copy outside the repository**, after confirming that the tests import the package from that copy. Each break must give failures and no skips:
   - add `re-review` to `apply_to` in the `wonsol` template
   - make the re-review branch pick a non-anchor slot
   - ignore `hard_exclude`, then ignore `strict_distinct`
   - add a second model to tier5b
   - stop the run id from seeding random seats
   - add a new placeholder to each command
   - repeat all ten breaks recorded in extras-3.log

10. **Final checks.** Run and record in `/home/coder/workspaces/worktrees/IronClaude/issue-1438/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t17-test.log`:
    - `uv run pytest tests/review -v` and `uv run pytest tests/review/decide -q`
    - the two files with `-rs`, requiring zero skips
    - lint and format checks, and the grader study's freeze verify
    - `git diff --stat`, showing only the two test files changed outside `.dev/tasks`
    - the step 9 results

Not checked: I had read-only tools and ran nothing. The new expected rows come from reading the resolver and data files, so if one differs on the first run, find out why before changing the pin.
Left out: a project's own panel or tier override files, and reflect's `--reviewers` cut, which happens after the resolve command. Tier 4 still gets no stand-in refusal for a Sonnet judge, because Haiku is a regular Tier 4 model; review 3 accepted that.

differs-by: the tests run every allowed value of every placeholder in each consumer's command, from a table that must match the command's placeholders exactly; every earlier attempt filled in one fixed value per placeholder.
