# Design decisions for issue 1438 (Task 1)

## Meaning of grader and judge

- **Grader.** A blind classifier of review claims under a frozen rubric. It is the role of the `finding-grader` agent (`src/superclaude/agents/finding-grader.md:5` holds `model: sonnet`). The stop-rule script `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` builds its batch prompt with `render_batch` (line 721), reads its reply with `parse_grader_reply` (line 789) and checks the canary answers with `evaluate_reply` (line 819). The grader never sees the spec or the review report, only the numbered claims and the rubric.
- **Judge.** The model that adjudicates between reviewers' outputs. Two uses exist in the repository:
  - the Decide pair judge: `src/superclaude/cli/review/decide/eval/judge.py` (prompt builder, reply parser and verdict combination; its answers are `1`, `2`, `equal` or `insufficient_evidence`, lines 29 to 32);
  - the merge judge of reflect Tier 2: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:33` ("The merge judge is deliberately a different class than every debater") and line 666 ("The protocol does not pin a judge model — sc-adversarial owns that selection").
- **Family.** The family of a model is its entry in the `classes` map of `src/superclaude/cli/review/data/review-tiers.default.json` (opus, sonnet, haiku, fable, gpt, muse, glm, grok, qwen). A model without an entry has no family and the code that needs a family fails closed.
- **Family rule.** A grader and the judge it serves never share a family. The rule is written for any grader and judge pair; the study measures one grading task (the stop-rule claim grader).

## Reuse map

Imported unchanged from the Decide evaluation package (read-only; the study adds new code and never edits these files):

| Symbol | File and line read | Use in this study |
|---|---|---|
| `wilson(k, n)` | `src/superclaude/cli/review/decide/eval/stats.py:24` | 95 percent interval of every rate |
| `bootstrap(cases, fn, seed, n)` | `src/superclaude/cli/review/decide/eval/stats.py:119` | seeded bootstrap difference to Opus |
| `read_calls(models_path)` | `src/superclaude/cli/review/decide/eval/calls.py:170` | reads the `seconds`, `tokens_in`, `tokens_out` fields of call rows |
| `Unit` | `src/superclaude/cli/review/decide/eval/runner_supervisor.py:152` | one model call and its folders (judge layout: `base` is the one folder, completion record `verdict.json`) |
| `Supervisor` | `src/superclaude/cli/review/decide/eval/runner_supervisor.py:200` | runs the units with retries and resume |
| `Deps` | `src/superclaude/cli/review/decide/eval/runner_env.py:128` | everything a test replaces (process class, proxy, evidence capture, clock) |
| `gateway_alias(model, support_dir)` | `src/superclaude/cli/review/decide/eval/evidence.py:81` | launch id of a gateway model |
| served-model capture: `(served_model, proof, status)` | `src/superclaude/cli/review/decide/eval/evidence.py:236` to `252`, `call_evidence_group` at line 255 | `status` is `served`, `substituted`, `unknown` or `unserved`; anything but `served` makes the call INVALID in this study |
| `sha256_json` | `src/superclaude/cli/review/panel.py` (named in Task 6) | root hash of the freeze |

Also reused, outside the decide package: `render_batch`, `parse_grader_reply` and `evaluate_reply` of `stoprule.py` (lines 721, 789, 819) and the panel `resolve`, `hard_exclude` and `strict_distinct` of `src/superclaude/cli/review/panel.py` (Task 14).

## Files that must not change

Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs`, `src/superclaude/cli/review/decide/eval/runner.py:172`). No file below is edited by this work.

Command that produced both lists (run from the repository root; it prints the values of `scorer_closure(PACKAGE_ROOT)` from `src/superclaude/cli/review/decide/eval/freeze.py:509` and then the paths of `LAUNCHERS`, each as a repo-relative path, nine module lines first and six launcher lines after them):

```
uv run python -I -c "from superclaude.cli.review.decide.eval.freeze import scorer_closure, LAUNCHERS, PACKAGE_ROOT; root = PACKAGE_ROOT.parent.parent; [print(p.relative_to(root)) for p in sorted(scorer_closure(PACKAGE_ROOT).values())]; [print((PACKAGE_ROOT / rel).relative_to(root)) for _, rel in LAUNCHERS]"
```

Modules returned by `scorer_closure` (9; the roots are `score`, `judge`, `cases`, `calls`, `stats`, `leak` of `SCORER_ROOTS`, freeze.py:63, plus the decide modules they import):

- `src/superclaude/cli/review/decide/contract.py`
- `src/superclaude/cli/review/decide/eval/_proc.py`
- `src/superclaude/cli/review/decide/eval/calls.py`
- `src/superclaude/cli/review/decide/eval/cases.py`
- `src/superclaude/cli/review/decide/eval/harvest.py`
- `src/superclaude/cli/review/decide/eval/judge.py`
- `src/superclaude/cli/review/decide/eval/leak.py`
- `src/superclaude/cli/review/decide/eval/score.py`
- `src/superclaude/cli/review/decide/eval/stats.py`

The six `LAUNCHERS` entries (freeze.py:69 to 76):

- `src/superclaude/cli/review/decide/eval/runner.py`
- `src/superclaude/cli/review/decide/eval/evidence.py`
- `src/superclaude/cli/pipeline/process.py`
- `src/superclaude/cli/review/decide/eval/runner_env.py`
- `src/superclaude/cli/review/decide/eval/runner_supervisor.py`
- `src/superclaude/cli/review/decide/eval/runner_judge.py`

Also not changed: `src/superclaude/cli/review/data/review-tiers.default.json`, and the output of `superclaude review panel resolve` (the golden tests pin it).

## Allowed files and stop triggers

Allowed to create or edit: `src/superclaude/cli/review/` (new modules `grader.py`, `grader_select.py`, `grader_eval/`, `grader_eval_cmd.py`, `panel_cmd.py` additions, the `__init__.py` module list, new data files) and `tests/review/` (evaluation assets under `tests/review/grader_eval/`). Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed.

Not allowed, listed as follow-ups in the comparison report: the skill text of reflect, workflow and the stop-rule skill, `finding-grader.md`, `pyproject.toml`, and any GitHub write.

Stop triggers:

- Task 8 needs the owner's own words (threshold margin, repeat counts, case and arm counts); without that record nothing downstream runs.
- Task 9 stops before the freeze when Opus cannot be served, when no larger or no smaller model can be served, or when no live call can be made.
- Task 10 stops when the usable-reference rule gives "reference unavailable".
- Task 16 ships nothing when fewer than two allowed larger families have passing shippable arms.
- Between Task 9 and Task 13 no hashed file is edited and no integration branch is merged.
- Paid live calls (Tasks 9 to 12) are run by the coordinator, not by this worker (coordinator instruction of 2026-12-22, message `msg_fd79f8ed49a7`); each call goes through its own proxy with its own proxy log, reusing `src/superclaude/cli/review/decide/eval/proxy.py`, and the Opus reference counts only when the isolated log shows Opus answered every reply.

## Unverified premise

The issue's premise is that Decide's deep judge and a constant grader both run on Sonnet 5.5. The searches found no such setup:

| Searched path | Pattern | Result |
|---|---|---|
| `src/superclaude/skills/sc-decide-protocol/` | `sonnet`, `judge`, `grader`, `deep`, `opus`, `5.5` (case-insensitive) | no match |
| `src/superclaude/commands/decide.md` | `sonnet`, `deep judge`, `constant grader`, `grader`, `judge`, `opus`, `tier`, `deep`, `5.5` | no match |
| `src/superclaude/commands/decide.md` | `model` (case-insensitive, no word boundary) | one match, `decide.md:3`: the file name `models.jsonl` in the description line, not a judge or grader setup |
| `src/superclaude/cli/review/decide/` (all `.py`) | `sonnet` | two matches, neither a judge or grader setup: `eval/harvest.py:214` (a topic regex) and `eval/runner_env.py:45` (the `ANTHROPIC_DEFAULT_SONNET_MODEL` environment variable name) |
| `src/superclaude/cli/review/decide/eval/` | `grader` | no match |
| `src/superclaude/agents/finding-grader.md` | `^model:` | `model: sonnet` (line 5): the one grader that names Sonnet |

Result: the premise is not confirmed. The study therefore targets the stop-rule claim grader (the one grading task with a named grader agent, a frozen rubric and canaries) and the family rule for any grader and judge pair.
