# Code grounding of the part 04 plan (issue 1670)

## Run state

- index_state: stale (the status call of 2026-12-26T09:59Z lists 29 files under "Pending sync", indexing in progress)
- checked_at: 2026-12-26T09:59:45Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1670
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1670
- access: mcp (status tool answered); cli version 1.6.2
- token: graph:stale. No graph lookup was used. Every row below comes from Grep and Read.

## Resolved symbols

| Name | Where (read on 2026-12-26) | What the plan uses it for |
|---|---|---|
| `atomic_write(path, data)` | `src/superclaude/cli/review/decide/eval/runner_env.py:159` | result lines, held records, codes table |
| `run_order(freeze_root, repeat, case_ids, arm_ids)` | same file, line 193 | order of the runs of one repeat; the two sides of a case are adjacent |
| `redact(text, secrets=())` | same file, line 210 | transcripts before they are saved |
| `secret_values(*envs)` | same file, line 221 | the values `redact` removes |
| `settings_file(environ)`, `resolve_upstream(explicit, environ, settings)`, `gateway_credentials(environ, settings)` | same file, lines 232, 248, 319 | the gateway address and the credential variables of a call, in memory only |
| `build_call_env(scratch, proxy_url, model, gateway=None, *, bare=False)` | same file, line 329 | private home folder of a call; writes the address into `home/.claude/settings.json`, no credential value |
| `ISOLATION_ARGS = ("--setting-sources", "user")` | same file, line 66 | keeps the files of parent folders out of a call |
| `InputGuard` (`track`, `read`, `check`) | same file, line 369 | prompt and passage files may not change during a run |
| `ClaudeProcess(prompt=, output_file=, error_file=, max_turns=, model=, timeout_seconds=, output_format=, extra_args=, env_vars=, reviewer_profile=, cwd=)` | `src/superclaude/cli/pipeline/process.py:72` | the one subprocess of a call; `wait()` returns 124 on timeout (line 292); `reviewer_profile=True` drops the permission bypass and `--tools default` (lines 150 to 154) |
| token rule: sum of `message.usage` over the assistant events, one per `message.id` | `src/superclaude/cli/review/decide/pipeline/quick.py:381-398` | the same rule in `call_model` |
| `cases.load(archive, dest)`, `cases.export(archive, tree_id, dest)`, `cases.inputs(case, root)`, `cases.git(repo, *args)` | `.dev/eval-workspaces/exp-subtract-first/cases.py:111, 163, 185, 30` | exports and case inputs |
| `size.added_lines(start, final, exclude)` | `.dev/eval-workspaces/exp-subtract-first/size.py:79` | the `added` field |
| `counter.LINE`, `counter.fields(rest)` | `.dev/eval-workspaces/exp-subtract-first/counter.py:13, 33` | finding lines with `sev=blocking` in a review file |
| `score.plan_values(path)`, `score.planned_cases(cases, pilot)`, `score.checked(line, planned)`, `score.KINDS` | `.dev/eval-workspaces/exp-subtract-first/score.py:32, 57, 82, 18` | plan values (extra keys pass through), planned cases, the field check of a result line |
| `run.main`, `run.scored`, `run.loaded`, `run.PAST`, `run.HERE`, `run.SEED` | `.dev/eval-workspaces/exp-subtract-first/run.py:244, 172, 184, 29, 24, 25` | the command line the new commands join |
| adviser answer, parent check, pick, brief layout | `src/superclaude/skills/sc-implement-protocol/refs/retry.md:91-95, 97, 121-123, 131-137` | the passages copied to `frozen/passages/` |

## Dependents

- Nothing under `src/` is edited, so no existing caller changes.
- `run.py` is changed: `main` gets two commands. Its callers are the tests `tests/test_cases.py`, `tests/test_counter.py` and `tests/test_score.py`, which call `run.prepare`, `run.save`, `run.counts`, `run.verdict`, `run.write_report`, `run.chances`, `run.loaded` and `run.main`; none of these signatures changes.
- `PLAN.md` is changed: read by `score.plan_values` (extra keys are not refused: `score.py:41-54`) and by two tests at `tests/test_score.py:743` and `751`.
- `private/` is ignored by `.gitignore:171`.

## Pre-check

Done with Grep and Read on 2026-12-26 (index stale, no graph lookup).

- Files the tasks change exist: `PLAN.md`, `run.py` (main at line 244). Files the tasks create do not exist yet: `sides.py`, `tests/test_sides.py`, `prompts/`, `frozen/passages/`.
- Every reused name of the table above was found at the cited line.
- `retry.md` lines 92 to 95, 97, 121 to 123 and 131 to 137 hold the passages Task 2 copies (read today).
- `score.checked` (score.py:82-99) reads only the fields it names, so the added fields `calls` and `served` are not refused.
- Dependents no task names: none found. `run.main` is called by tests only.
- Not checked by a run: the shape of a real transcript of the program the call starts (event types `assistant` and `result`, `message.model`, `message.usage`). The rule is taken from `quick.py:381-398`; the real trial calls are what prove it.

Count: 6 tasks checked, 0 missing files, 0 unresolved names, 1 item not checked by a run.
