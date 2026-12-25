# Task 34 rules (coordinator, q-d8e2af and addition, 2026-12-23)

## To add to the analysis plan after Stage 0 passes, before the final lock

Order, so the first lock can still be checked: first lengthen the lock list and run `verify --kind preliminary`, then edit the analysis plan, then make the final lock.

Text to add:

### Which combinations the real command can run

The command seats three different reviewers, each with a route proof, and none from the writer's model family. A combination that breaks this is **not runnable**: it stays in Stage C and is ranked, but it cannot be adopted. "Not runnable" is reported apart from "tested and failed". If the winning summarizer or writer has no route proof (`gpt-6.1-terra`, `glm-5.4`), no combination is runnable.

| Combination | Reviewers | Stopped whatever the writer | writer gpt | writer muse | writer haiku | writer grok |
|---|---|---|---|---|---|---|
| P02 | haiku, grok-4.7 | 2 reviewers, not 3 | stopped | stopped | writer's family | writer's family |
| P03 | gpt-6-luna, grok-4.7 | 2 reviewers, not 3 | writer's family | stopped | stopped | writer's family |
| P05 | glm-5.4, haiku | 2 reviewers, not 3; no route proof: glm-5.4 | stopped | stopped | writer's family | stopped |
| P07 | muse-wonder-1.0, haiku, grok-4.7 | - | **runs** | writer's family | writer's family | writer's family |
| P08 | muse-wonder-1.0, gpt-6-luna, grok-4.7 | - | writer's family | writer's family | **runs** | writer's family |
| P09 | muse-wonder-1.0, glm-5.4, haiku | no route proof: glm-5.4 | stopped | writer's family | writer's family | stopped |
| P11 | gpt-6.1-terra, muse-wonder-1.0, haiku | no route proof: gpt-6.1-terra | writer's family | writer's family | writer's family | stopped |
| P12 | gpt-6.1-terra, gpt-6-luna, muse-wonder-1.0 | no route proof: gpt-6.1-terra | writer's family | writer's family | stopped | stopped |
| P13 | grok-4.7, muse-ember-1.1, gpt-6-luna | - | writer's family | writer's family | **runs** | writer's family |
| P14 | haiku, muse-ember-1.1, gpt-6-luna | - | writer's family | writer's family | writer's family | **runs** |
| P15 | haiku, muse-ember-1.1, gpt-6.1-terra | no route proof: gpt-6.1-terra | writer's family | writer's family | writer's family | stopped |
| P16 | muse-ember-1.1, gpt-6-luna | 2 reviewers, not 3 | writer's family | writer's family | stopped | stopped |
| P17 | muse-ember-1.1, gpt-6.1-terra | 2 reviewers, not 3; no route proof: gpt-6.1-terra | writer's family | writer's family | stopped | stopped |
| P18 | gpt-6.1-terra, gpt-6-luna, muse-ember-1.1 | no route proof: gpt-6.1-terra | writer's family | writer's family | stopped | stopped |
| P19 | muse-wonder-1.0, gpt-6-luna | 2 reviewers, not 3 | writer's family | writer's family | stopped | stopped |
| X1 | haiku, gpt-6-luna, gpt-6-luna | same model twice | writer's family | stopped | writer's family | stopped |
| X2 | haiku, haiku, grok-4.7 | same model twice | stopped | stopped | writer's family | writer's family |
| X3 | gpt-6-luna, gpt-6-luna, grok-4.7 | same model twice | writer's family | stopped | stopped | writer's family |
| X4 | haiku, gpt-6-luna, gpt-6-luna, grok-4.7 | 4 reviewers, not 3; same model twice | writer's family | stopped | writer's family | writer's family |
| X5 | glm-5.4, haiku, haiku | same model twice; no route proof: glm-5.4 | stopped | stopped | writer's family | stopped |

At most two can be adopted: writer gpt (`gpt-6-luna`, `gpt-6.1-sol`): P07; writer muse (`muse-ember-1.1`, `muse-wonder-1.0`, `muse-spark-1.3`): none; writer haiku: P08 and P13; writer grok: P14.

If no combination is runnable with the winning writer, Stage P runs only control C1, for the time limits, and the seat lists stay as they are.

### Stage P runs

- A runnable combination runs in a throwaway copy of the study checkout in which only the seat lists differ; the changed roles file of each combination is kept with its results. Control C1 runs in the study checkout itself. Scoring runs from the study checkout.
- The Stage P result (`t34-stage-p.md`) states that control C1 uses the shipped summarizer and writer: it is a baseline for the command as shipped, not a like-for-like comparison with the winners.
- Fixing both drawn reviewer seats leaves no spare reviewer. A run in which a reviewer fails is rerun as an infrastructure fault at most twice; if the third also fails, that (case, repeat) is INVALID, is left out of the means and is listed. The failed runs are not passed to `eval run --stage P`; the list is kept by hand.

## Stage C report (Task 33, `t33-stage-abc.md`)

The report code lists combinations by id and never ranks them. The ranked table is made from `scores.json` into the Task 33 result file, with a column saying whether each combination is runnable with the winning writer; no locked code changes. If a combination that is not runnable beats the best runnable one by more than the noise limit (the C0 repeat range), write a follow-up issue draft naming the one rule to change and the numbers; the coordinator files it. With no runnable combination, compare with C1. The rule is not changed in this pull request.

## Commands for Stage P (the coordinator runs them; final at Task 34, when the winners are known)

Not tried with a model call. The copy script was run once offline and it refuses a two-reviewer or a writer's-family combination.

```bash
# one runnable combination: makes the copy and prints its folder
COPY=$(bash /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/stage-p-copy.sh <ARM> <SUMMARIZER> <WRITER>)
# a gateway session in the copy, with the copy's program first on PATH
cd "$COPY" && PATH="$COPY/.venv/bin:$PATH" ccsession
```

First line to send in that session: `! command -v superclaude` must print the copy's `.venv/bin/superclaude`. Then, once per case and repeat (4 M cases x 2):

```text
Use the Skill tool with skill "sc:handoff-protocol" and args "/home/coder/.cache/handoff-eval/handoff-1402-20261224e/cases/<case>/log.jsonl --output /home/coder/.cache/handoff-eval/handoff-1402-20261224e/stage-p/<ARM>/<case>-<repeat>/handoff.md"
```

The skill is called by name because the `/sc:handoff` installed for this user is still the old first version. The run folder appears beside the output, under `.handoff-runs/`.

For C1 use the same two session steps with `/home/coder/workspaces/worktrees/IronClaude/issue-1402` in place of the copy and `<ARM>` = `C1`. Then list the runs in a JSON file, `[{"arm_id", "case_id", "repeat", "run_dir"}]`, and from the study checkout:

```bash
cd /home/coder/workspaces/worktrees/IronClaude/issue-1402
uv run superclaude review handoff eval run --stage P --runs <runs.json> --root /home/coder/.cache/handoff-eval/handoff-1402-20261224e
```
