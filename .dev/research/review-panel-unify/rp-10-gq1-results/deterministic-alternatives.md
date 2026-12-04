# Prose fixes versus deterministic alternatives (issue 1007, 2026-12-02)

Requested by the owner after the question "did your troubleshoot propose any fixes in the deterministic layer instead of making polite suggestions in prose that may or may not be followed?" Answer at the time: no. This file reviews every prose fix made on this branch for the G-Q1 findings, lists deterministic alternatives, and debates compatibility and effectiveness. The design that follows is in `.dev/research/review-panel-unify/rp-10-gq1-results/deterministic-design.md`.

Test of "deterministic" used here: the failure becomes impossible or is refused with an error by code, a hook or a script, whatever the model decides to do.

## 1. Review of the prose fixes

| # | Prose fix (commit) | What it asks the model to do | Evidence it works | Verdict |
|---|---|---|---|---|
| F1 | Panel block (c): the `--compare` call names one card per reviewer that ran (`74ce3b65d`) | Build the card list from the reviewers that ran | Runs `t01`, `t02`, `u01`, `u02` all passed Wave 4 with 2 cards; the model adapted | Low risk; no live failure was ever seen. Keep. |
| F2 | Brief line: the fence label is exactly "findings-v2", never "json" (`4da8c2802`) | One reviewer must label its code fence right | Not yet re-tested; before it, 1 of 2 reviewers used `json` | Weak: a reviewer is a second model that may ignore it. A bounded re-ask already catches a miss, at about 4 minutes. Keep, add nothing. |
| F3 | Panel rule (g) "Run to the end" (`b7f445e7c`) | Never end a turn while a child agent is working | Panel runs with it: `u01` and `u02` reached `REPORT.md` (2 of 2); old text: 2 of 4 first attempts stopped early; legacy `l03`, `l04` stopped too | Weak and unfair: it asks a model to avoid a harness behaviour, sits on the panel text only (the legacy arm lacks it), and 2 runs prove nothing. Replace. |
| F4 | Panel rule (h) "Record every attempt" (`dd0f8488a`) | Record each reviewer attempt, and check `reviewers_complete` **before `calibrated`** | Not yet re-tested | **Wrong in one place.** `record_attempt` accepts attempts only while the stage is open (`manifest.py:371`: `stage in m["stages"] -> OutOfOrder`), so after `collected` is committed a missed attempt can no longer be recorded. The sentence tells the model to repair something it cannot repair. Fix: the check belongs before `collected`, and belongs in code. |

The F4 error is the clearest argument against prose here: a sentence that is read by a model cannot be run against the manifest rules, and I wrote it without running it. A gate in `advance_stage` is tested by the code's own tests.

## 2. Deterministic alternatives

| Problem | Alternative | Where | Effect |
|---|---|---|---|
| P5: attempts not recorded | **A1. Gate in `advance_stage`:** advancing `collected` in a panel run fails unless every resolved reviewer has a recorded `collected` attempt (any completion; a reviewer that failed is recorded as failed and stays legal). | `src/superclaude/cli/review/manifest.py` | A skip becomes an error at the moment it matters, naming the missing reviewers; the model has to fix it to go on. |
| P5 | A2. A command that records all attempts from `panel/resolution.json` in one call | `manifest_cmd.py` | Removes the many-calls burden, still skippable. Weaker than A1; can be added later on top of A1. |
| P5 | A3. Derive attempts from the cards present on disk | `manifest.py` | Changes what an attempt means (an audit trail written by the orchestrator); rejected. |
| P1: session ends early | **B1. `Stop` hook in the eval sandbox:** a script that refuses to let the session end while `REPORT.md` or `return-contract.yaml` is missing in the run's output folder, with a counter that gives up after N refusals and logs each one. | harness only: sandbox `.claude/settings.json` plus a script | The early stop becomes impossible for both arms; nothing in the shipped skill changes. Documentation check pending (see the design). |
| P1 | B2. Resume loop in the harness (`claude -p --resume`) | harness | Works without a hook, needs session persistence and a second process per stop; more moving parts than B1. Fallback if B1 fails. |
| P1 | B3. A hook in the shipped plugin | repo | A product change for a problem that exists only in headless runs; rejected. |
| P2: wrong fence label | C1. Make the findings parser accept the label `json` | `findings_v2.py` | Touches the findings model that issue 1002 changed and the contract's parser; rejected for this issue. |
| P2 | C2. Put the label hint in the parser's error text | `findings_v2.py` / `cluster_cmd.py` | The hint would arrive at the point of failure, not as advice read in advance. Cheap, but it belongs with the findings model; list for a follow-up. |
| F1 | D1. A command that prints the `--compare` list from `reviewer-cards/` | new command | Removes a hand-built argument; no failure seen; not worth a new command now. |
| P6: tracked file changed | E1. Capture `git status` and the diff in the run folder | harness | Done in the part runners; evidence, not a fix. |

## 3. Debate

**A1 (manifest gate).**
- *For:* it is the exact place where the data is created; the existing code already knows `reviewers_resolved` and the per-reviewer attempts; the manifest tests already pin the neighbouring rules; it needs no new concept.
- *Against:* `manifest.py` is not on the issue's list of allowed files; it would also change shadow runs unless restricted to `t2_engine_effective == "panel"` (it is restricted); a legitimate degraded run (a reviewer that never returned) must still be able to advance.
- *Compatibility:* contract 1.9.0 is untouched (the manifest is not part of the stable contract). Resolution: the gate counts reviewers with **any** recorded `collected` attempt, so a reviewer recorded as failed does not block, and a reviewer never recorded does. Restricted to the panel engine.
- *Effectiveness:* certain for the failure seen (`attempts: []`). It does not prove the attempts are honest (a model could record `complete` for a missing card); the frozen validity check still compares cards on disk.
- *Decision:* implement.

**B1 (Stop hook) against B2 (resume loop).**
- *For B1:* the harness stays one process per run, the early stop is refused at the moment it happens, each refusal is logged, and the rule applies to both arms equally. Removes the reason for rule (g) in the skill text.
- *Against B1:* it is a behaviour change in the harness (a departure from "one fresh process, no help"), so it needs an owner ruling like the resume loop; it depends on hooks running in headless `claude -p` with background agents, which is documented only partly (a documentation check is under way); a hook that blocks can loop, so it needs its own cap.
- *For B2:* no hook dependence. *Against B2:* needs session persistence, a second process, and a decision about the continue message text.
- *Compatibility:* both are harness-only and symmetric across arms. B1's refusal message is a prompt to the model, so it is also a departure; it is fixed text, recorded, and the same for both arms.
- *Effectiveness:* B1 is deterministic if the hook runs; the trial shows it. If the trial shows the hook does not run in this mode, fall back to B2.
- *Decision:* implement B1 in the harness, run a trial; keep B2 as the fallback. Remove rule (g) from the skill once B1 is shown to work, because it asks the model to do what a hook now enforces.

**C-items:** no change now. They sit in the findings model, which issue 1002 owns; they are listed for a follow-up.

## 4. What stays prose, and why

- The skill still explains what each stage is and why attempts are recorded (rule (h) shortened to a pointer at the gate's error).
- Anything about the legacy rotation or the panel selection stays prose: it is the engine's own procedure and the issue is about shipping that prose.
- The gateway items G1 to G3 belong to issue 1086.
