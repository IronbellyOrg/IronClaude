---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-canaryProbeOfCan-20261226-234156
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Canary probe of candidate grader models for the job suite's plan review

Source: ./source.md
Goal: A result note that shows, for four candidate grader models with 5 replies each, whether the stop-rule review script accepts each reply to its own canary claims, and that ends with one proposal for the grader seat of the headless issue job suite.

## Constraints

- New files only, all under `.dev/eval-workspaces/exp-autonomy-suite/`: `probe_grader.py`, `tests/test_probe_grader.py` and the folder `probe-grader/`. No line changes in `run.py`, `sandbox.py`, any existing test, or anything under `src/` or `plugins/`.
- The grader seat is not changed by this plan and no job run (`run.py job`) is started by it.
- The frozen candidate list is exactly, in this order: `claude-haiku-5-5` (the baseline), `claude-sonnet-5-6`, `gpt-6-luna`, `muse-ember-1.1`. The count is 5 replies per candidate, 20 calls in all. No GLM 5.4 model is called; the script refuses any candidate id that contains `glm`.
- Freeze before the first call: the prompt text (by sha256), the candidate list, the count, the scoring rule and the proposal rule are written to `probe-grader/freeze.json` before any model call, and the run refuses to start when a frozen value no longer matches. A scorer or prompt change after the first call means a new run in a new folder, never a rescore.
- Smallest test first (owner, chat, 2026-12-24, recorded in the memory note "Smallest test, then extrapolate"): reply 1 of each candidate (4 calls) runs first and counts as one of the 5; the other 16 calls run only when the cost of the 4 calls, multiplied by 5, is under 10 USD.
- Scoring is done by the review script's own function `evaluate_reply`, loaded from `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` and not copied or changed.
- Secrets: the gateway token is never printed, logged or written to a file; the script passes it only through the call environment, as `sandbox.py` does.
- What the skill text and the script say when the grader and the reviewer are the same model class (the job's review session runs on `claude-sonnet-5-6`), stated here because it decides whether sonnet may hold the seat. `stoprule.py`, in `cmd_finalize`: "The script cannot know which model graded: it records one only when the caller passes it." and `model = args.grader_model + (",same-class" if args.reviewer_model and args.grader_model in args.reviewer_model else "")`. `SKILL.md`, step S9: "`--grader-model` is passed only when the session read the served model id from each grader call's own result or transcript and every grader call of the review shows the same served model id; a requested model, an alias or a setting is never passed; otherwise the option is left out and the record says `unknown`." So the same class is allowed: no step refuses it, no verdict changes, and the only effect is the text `,same-class` added to `grader_model` in the verdict record, and only when both options are passed. `SKILL.md` holds no sentence about the same class. The job run J1-B-1-20261226T230730Z-cf85 recorded `grader_model: unknown`, so the marker would not even appear there. A separate rule may still apply and is for the coordinator to read: the owner said in chat on 2026-12-24 "never double up large models in tests, only smaller Flash models or Ember Luna or haiku" (memory note "Never double large models in tests"); sonnet as reviewer and as grader would be one large model in two seats of one review.
- Known limit of the probe, to be repeated in the result note: in a job the grader is a helper agent started inside a session (the agent file is its system prompt); the probe sends the agent file's body and the batch as one prompt of one headless call. The probe measures the model on the same words, not the helper-agent wrapper.

## Phase 1: Build the probe and freeze it

## Task 1: Add the probe script and its test

Add `.dev/eval-workspaces/exp-autonomy-suite/probe_grader.py` and `.dev/eval-workspaces/exp-autonomy-suite/tests/test_probe_grader.py`.

The script loads `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` by file path and uses its `load_canaries`, `render_batch` and `evaluate_reply`. It builds one batch `B1` that holds all 8 claims of `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json` as `C1` to `C8` (items of the form `{"canary": index, "answer": bool}`, order fixed by `random.Random(1667)`), rendered by `render_batch` with the records list `[{"k": "begin", "ratchet": "off"}]` and the rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`. The prompt of every call is the body of `src/superclaude/agents/finding-grader.md` (the text after its frontmatter), one empty line, then the batch text.

Subcommands:

- `freeze`: writes `probe-grader/freeze.json` (the prompt's sha256, the sha256 of `stoprule.py`, `canaries.json`, `rubric.md` and `finding-grader.md`, the candidate list, the count 5, the scoring rule and the proposal rule of Task 2) and `probe-grader/prompt.txt`. It refuses when `freeze.json` exists.
- `run --smoke` and `run`: refuse without `freeze.json` or when any frozen sha256 differs from the file on disk. Calls run one at a time through one proxy started as `run.py` does (`proxy.start` with `resolve_upstream`, stopped at the end), each as one `ClaudeProcess` with `model=<candidate id>`, `reviewer_profile=True` (L1), the `ISOLATION_ARGS`, `--tools` followed by an empty value (no tools, F3) and an environment from `build_call_env`. `--smoke` makes reply 1 of each candidate; `run` makes the replies still missing up to 5 and never repeats a reply whose file exists. A call that returns no text is recorded as `call-failed` and is not retried.
- For every reply the script appends one line to `probe-grader/results.jsonl`: candidate, reply number, `accepted` or `rejected` with the reason text from `evaluate_reply`, the claims answered wrong (by canary index), the words of each `why`, the served model ids read from the proxy log lines written during that call, the model ids of the call's own result record, and `total_cost_usd` of the result record. It saves the raw reply as `probe-grader/replies/<candidate>-<n>.txt`.
- `report`: prints the table of Task 2 from `results.jsonl`.

Acceptance criteria:
- `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_probe_grader.py -q` passes and starts no model and no proxy (the call function is replaced in the test); its summary is saved as `./artifacts/t1-test.md`.
- The test shows: the batch holds 8 claims, 4 with answer true and 4 with answer false; the prompt's sha256 is the same on two builds; a reply with all 8 right answers is `accepted`; a reply with one wrong answer is `rejected` with a reason that starts `wrong canary answer on`; a reason of more than 25 words does not reject a reply; `run` refuses without `freeze.json` and when a frozen file changed; a candidate id that contains `glm` is refused; an existing reply file is not requested again; the built command of a call holds exactly one `--tools`, with an empty value, and no `--dangerously-skip-permissions` (L1).
- `git status --short` lists no changed file other than the two new files and this package.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-autonomy-suite/probe_grader.py:1

## Phase 2: Run the probe and report

## Task 2: Freeze, run the 20 calls and write the result note

Depends on: Task 1

Run, from the repository root, `uv run python .dev/eval-workspaces/exp-autonomy-suite/probe_grader.py freeze`, then `run --smoke`, then, when the smoke cost times 5 is under 10 USD, `run`, then `report`. Write `.dev/eval-workspaces/exp-autonomy-suite/probe-grader/RESULT.md`.

Scoring rule (frozen): a reply is `accepted` when `evaluate_reply` returns grades, else `rejected` with its reason; `call-failed` counts as not accepted. Proposal rule (frozen): a candidate is fit when 5 of 5 replies are accepted and every call of it was served by the requested model; among fit candidates the proposal is the first of this order: a model other than the reviewer's (`claude-sonnet-5-6`), then the lowest summed cost. When no candidate is fit, the note says so and proposes none.

`RESULT.md` holds: the freeze values; one table row per reply (candidate, reply number, accepted or rejected and why, claims answered wrong, words per reason, served model, cost); one summary row per candidate (accepted of 5, served model ids seen, summed cost); next to that table, the sentence that the review sends a batch once more after a first rejected reply and leaves its claims unconfirmed only after a second reject, so 5 of 5 accepted is stricter than the review itself (F2); the same-class statement of the Constraints, word for word; the known limit of the Constraints; and one proposal for the grader seat under the proposal rule, with the sentence that the seat change itself waits for the coordinator's approval.

Acceptance criteria:
- `probe-grader/freeze.json` is older than every file under `probe-grader/replies/`, and its sha256 values equal those of the files on disk after the run.
- `probe-grader/results.jsonl` holds exactly 20 lines, 5 per candidate of the frozen list, or the note states which calls are missing and why; no line names a GLM model.
- Every served model id in `RESULT.md` is copied from the proxy log lines or the result record of that call, never from the requested id alone; a call served by a different model than requested is shown as such.
- `RESULT.md` holds the per-reply table, the per-candidate summary, the same-class statement, the known limit and exactly one proposal (or the sentence that no candidate is fit).
- `git diff --stat HEAD -- .dev/eval-workspaces/exp-autonomy-suite/run.py .dev/eval-workspaces/exp-autonomy-suite/sandbox.py src plugins` prints nothing; the output of the `report` subcommand is saved as `./artifacts/t2-report.md`.
- Start state: none, launch path unchanged: .dev/eval-workspaces/exp-autonomy-suite/run.py:519
