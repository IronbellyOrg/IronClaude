# Open item O10: does a session transcript hold one `subagent_type` per Agent call (Task 11, 2026-12-23)

Source of the check: the session transcript of this run itself (a `.jsonl` file, one JSON record per line), which holds 70 Agent calls. Each call is one `tool_use` block in an `assistant` record, with `name` `Agent` and an `input` object of the keys `description`, `model`, `name`, `prompt` and `subagent_type`.

Finding:

- **O10 holds on this real transcript.** Every one of the 70 Agent calls carries exactly one `subagent_type` string (types seen: `general-purpose` 29, `reflect-reviewer` 26, `confidence-calibrator` 7, `workflow-reviser` 3, `merge-executor` 3, `evidence-validator` 2, and others) and a `description`.
- The fixture `tests/skills/fixtures/precedent/session_cut.jsonl` is cut from that transcript: 10 Agent calls (5 `general-purpose`, 2 `reflect-reviewer`, 1 `workflow-reviser`, and the two calls with the real repeated description "Round 2.5 invariant probe"), with the prompt, model and name dropped and every other record removed. `spawns` counts it as 10 calls: 9 attempts and 1 retry.
- What this does **not** show: it is not a `/sc:issue --create` run. The agent types of the create route (`issue-judge-t2`, `issue-worker-t1`, `issue-worker-t2`, `issue-worker-t3`) are not in this transcript, so their roles are tested on a synthetic transcript, and both tests state that they prove the counting rule only. A retry is counted as a later call with the same `description` as an earlier call; whether the tier fallback of a create run repeats the description of the failed call is UNVERIFIED until the real create pair of Task 14 is run.
