# Design: `/sc:iteration-plan` command and `sc-iteration-plan-protocol` skill

**Status:** Built. The code is the source of truth; this page only says where things are. Issue 1359 stripped the skill to its flow and finished it.

**What it does.** It plans the next iteration of a team from its GitHub issues. A driver script reads the team file and live GitHub and does every count and check. Fixed-prompt `iterplan-worker` agents only judge: one card per issue, the themes, the links, and one review. The person approves one brief with an exact line. Only then does `apply --approved` write the board rows and read each back. It never writes over a value a person set.

**Flow.** Waves 0 to 11 and 13, each a few driver verbs: intake, snapshot, cards (reused when the issue did not change), themes, links, selection, assignment, work map, owner/feature/story handoff files, one plan review with one re-check, live check and approval, apply, close. `--refresh` reads GitHub again and reruns from the cards. There is no publish wave. After the board write the session calls `/sc:iteration-clickup --plan-run <run dir> --iteration <id>` and relays its result; this skill writes nothing to ClickUp.

**Files.** A run folder under the team file's `run_root` holds `record.md` (a plain log), `state.json` (the waves ended and the approval), `facts.json`, `config.lock.json`, `keys.tsv`, `approvals.tsv`, the card, theme and link files, `plan/map.json`, `apply-plan.tsv`, `apply-log.tsv`, `handoff/`, `approval-brief.md` and `result.md`. The plan code is the first 12 hex characters of the sha256 of `apply-plan.tsv` plus `plan/map.json`, so a changed plan cannot reuse an old approval. The ClickUp skill reads the run files named in `refs/return-contract.md`.

**Where the code lives.**
- Command: `src/superclaude/commands/iteration-plan.md` (flags `--config`, `--iteration`, `--resume`, `--refresh`, `--status`).
- Skill: `src/superclaude/skills/sc-iteration-plan-protocol/` (`SKILL.md`, one short ref per wave in `refs/`, the driver `scripts/iterplan.py` and `scripts/lib/`, `data/`, `templates/`).
- Worker agent: `src/superclaude/agents/iterplan-worker.md` (Read, Grep, Glob, Edit; it fills one stub file).
- Tests: `tests/skills/iteration_plan/`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/commands/test_iteration_plan_command.py`. The offline replay of a recorded Iteration 4 shape is `tests/skills/iteration_plan/test_replay_fixture.py`.
