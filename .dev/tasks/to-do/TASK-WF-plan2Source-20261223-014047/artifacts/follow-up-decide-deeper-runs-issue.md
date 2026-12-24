# Title to file with: Decide: fix the deeper runs and the side-by-side trial, which ship switched off (blocks the trial)

<!-- Standard issue template. Everything below the title line is the body. -->

## [HUMAN]

**TL;DR.** The pull request for issue 917 ships Decide (the tool that recommends an answer to a worker's question) with only its single-model run working: the multi-step runs, the short panel runs and the side-by-side trial against the person are switched off. **This issue blocks the trial: fix the faults below, then switch the three parts back on.** Fix the two faults that spoil the trial's data first.

**Priority.** High: the planned trial cannot start, and it was due to end on 2027-01-06.

**Decisions: 2 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | How is the model behind a shared tier name, or behind a seat that reads files, proven (faults F-A and F-D)? | `D1-a`: accept the weaker "label only" proof when the log cannot tell the calls apart, and show it as such. `D1-b`: make the proxy tag each call in its log, so every call is proven. `D1-c`: leave the deeper runs off. | `D1-a`, because it needs no change to another tool (Agent triage) | OPEN. N/A: no dependency |
| D2 | The advocate debate and the sensitivity check have no command (fault F-B): add them or drop the two steps? | `D2-a`: add the two commands. `D2-b`: remove the two steps from the written pipeline. `D2-c`: leave the multi-step runs off. | `D2-a`, because the code exists and only the command is missing (Agent triage) | OPEN. moot if D1 is D1-c |

*Written 2026-12-23 by the worker session on issue 917.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the check, 2026-12-23), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it).

**Goals and non-goals.**

- G1: a results line of the trial holds correct data and reaches the repository.
- G2: `quick-t3`, `standard`, `deep` and `deep-opus` finish a run, then are switched back on, then the trial.
- N1: do not switch live answering on. Do not change the shared model tier lists here (issue 1717).

**Facts.** Paths are under `src/superclaude/`. The first two spoil the trial's data: fix them first.

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `options_hash` in a results line is the hash of an empty list for every relayed question: the record command reads the ledger row's option list, which is empty for a worker's question. It must hash the parsed options that `build` numbers. | VERIFIED | `sed -n 1015,1020p cli/asks/decide_commands.py`; `grep -n options_hash cli/asks/decision_shadow.py` |
| F2 | Nothing tells the worker that a results file appeared in its checkout, so it may never be committed. | VERIFIED | `sed -n 50p skills/sc-coordinator-protocol/refs/watch.md` |
| F-A | `standard` and `deep` stop at the pre-check. The served model of `haiku` (collector and blind reader) is always `unknown`: the skill asks for a `REQUEST` line that the proxy never writes for tier names. | VERIFIED (offline, real log line formats; no live run) | `grep -n 'REQUEST alias' skills/sc-decide-protocol/SKILL.md`; `sed -n 355,385p cli/review/decide/pipeline/models.py`; `sed -n 285,296p cli/review/decide/pipeline/preflight.py` |
| F-B | The debate and sensitivity steps have no command; only tests call `pipeline/debate.py` and `pipeline/sensitivity.py`. | VERIFIED | `sed -n 12,14p skills/sc-decide-protocol/refs/stages.md`; `superclaude review decide --help` |
| F-C | The installed text does not give the file formats or card rules (`evidence.json`, `legend-map.json`, option kinds, `none: <reason>`, banned words), and the collector seat has no Write tool. | INFERRED (from reading; no run reached these steps) | `refs/stages.md`, `templates/card.json`, `cli/review/decide/pipeline/evidence.py`, `cards.py` |
| F-D | A seat that reads a file is recorded `unknown`: its two requests for one model look like two overlapping calls. This is why the quick runs are off too. | VERIFIED (offline) | `sed -n 370,374p cli/review/decide/pipeline/models.py` |
| F-E | Full-pipeline calls record no time or tokens, so the trial's cost columns for `standard` and `deep`, and every full-pipeline eval arm, are empty or invalid. | INFERRED | `sed -n 30,42p skills/sc-decide-protocol/refs/stages.md`; `cli/review/decide/eval/decide_arm.py` (the lines that read seconds and tokens) |
| F-F | The two runs of a trial pair start together, and their test calls to the same model can overlap in the shared proxy log. | UNVERIFIED (not reproduced) | `sed -n 43p skills/sc-coordinator-protocol/refs/watch.md` |

**Smaller faults (notes of the same review).**

- A pick of a newly proposed option is counted as a failed run (`cli/asks/decision_decide.py`, `_pick`; it should be `other`).
- A comment in `cli/review/decide/eval/decide_arm.py` says the decide commands start no child program; the evidence check starts `gh`.
- `deep-opus` is offered but its judge seat file is not shipped; `refs/roles/judge.md` and the card check disagree on two points; the `claims` step needs three commands the stage table does not name; a pre-check is never reused outside the eval.
- An eval arm that runs `standard` or `deep` now starts its session and is refused inside it; the eval does not refuse it beforehand.
- The repository's secret scan blocks an ordinary commit of a results file where the commit hooks are installed (hash values look like secrets). The scanner settings were left unchanged.

**Before any real run: GLM 5.4 is out of all testing.** With today's model lists it is the only seat of `quick-t3`, a seat of `quick-duo` and `quick-trio`, and the judge of `standard`; issue 1717 changes those lists and must be merged first. `direct-t3` is hard-wired to the GLM 5.4 seat (`cli/review/decide/pipeline/resolve.py`, `DIRECT_SEATS`), so issue 1717 does not change it: point it at another seat, or drop it, here. The eval refuses a panel or a judge that uses GLM 5.4.

**A check that never ran.** The launch probe and its holdback check (`lr6_probe.py`, in the task folder of issue 917) made no live call. It refuses to run today because it would call GLM 5.4. Run it once no panel uses GLM 5.4.

## What was tried

- **Tried and wrong.** Shipping the deeper runs as built: four independent reviews of the whole change all failed it on the faults above. VERIFIED.
- **Rejected.** N/A: none.
- **Proposed.** Fix F1 and F2, then F-A to F-F, then switch on. Drawback: the trial starts late. Rollback: set the three switches back. Effort: N/A: not known: no fault has been sized.
- **Steps (a proposal until the owner answers).**
  - Step 1: fix F1 and F2 (`cli/asks/decide_commands.py`, `refs/watch.md`), each with a failing test first.
  - Step 2: fix F-A and F-D (`pipeline/models.py`, `pipeline/preflight.py`, `SKILL.md`), per D1.
  - Step 3: fix F-B, F-C and F-E (`refs/stages.md`, `cli/review/decide/pipeline/`, the collector's agent file), per D2.
  - Step 4: check F-F with two real runs, and order the runs if they overlap.
  - Step 5: only after issue 1717 is merged, and with the three switches of Step 6 turned on in your own checkout first (as shipped these runs are refused, and `lr6_probe.py` is hard-coded to refuse): run the launch probe, then one real `quick-t3`, `standard` and `deep` request (the coordinator starts paid runs).
  - Step 6: switch on: `NOT_READY` in `cli/review/decide/contract.py`, `DEPTHS_READY` in `cli/asks/decision_decide.py`, `SHADOW_ENABLED_DEFAULT` in `cli/asks/decision_shadow.py`; remove the override in `eval/decide_arm.py`; restore in `refs/watch.md` the depth table, the one `deep` rerun on a low-confidence result and the "unverified" rule for `quick`, and and the sentences in `SKILL.md`, `commands/decide.md` and `docs/reference/decision-ledger.md`. The owner chose the trial: tell the owner when it starts.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/cli/review/decide/**`, `src/superclaude/cli/asks/decision_*.py`, `src/superclaude/cli/asks/decide_commands.py`, `src/superclaude/skills/sc-decide-protocol/**`, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, `src/superclaude/agents/decide-*.md`, `src/superclaude/commands/decide.md`, `docs/reference/decision-ledger.md`, and their tests.
- Related issues and pull requests: issue 917 (the pipeline; its pull request must be merged first), issue 1717 (GLM 5.4 out of the panels; merge it before any real run), issue 1718 (publishing trial results of an issue closed without a pull request).

## Done when

- [ ] A results line holds a hash of the real options, and the worker is told about the file: a test fails without the change: `uv run pytest tests/asks/test_decision_shadow.py`.
- [ ] One real `quick-t3`, `standard` and `deep` request each ends READY (`state` in `result.json`) with a served model for every call (`models.jsonl`): `cat <run folder>/result.json <run folder>/models.jsonl`.
- [ ] The three switches are on and their tests updated: `uv run pytest tests/review/decide tests/asks tests/skills`, `make lint`, `make verify-sync`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. The single-model run (`v0`) works; the multi-step runs, the panel runs and the trial are built but switched off. Your first output is a recommendation to the owner on D1 and D2, in plain English. Change no file until the owner answers in chat.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `grep -n 'NOT_READY = ' src/superclaude/cli/review/decide/contract.py`: one line; if missing, someone already switched the runs on.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub, push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Never call GLM 5.4 in a test run. Never switch live answering on.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** F-F (the overlap was not reproduced). F-C and F-E are inferred from reading.

## [/AGENT]

<!-- issue-template: standard -->
