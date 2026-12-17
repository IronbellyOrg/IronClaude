# Calibration Report: tier2-system-architect-hypothesis.md

Persisted by the orchestrator from the confidence-calibrator agent's returned result. Notes condensed; scores, trace and verdict as returned.

**Card tier**: 2   **Timestamp**: 2026-12-03T15:06:30Z

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 0.5 | Almost every `file:line` citation verifies. Two items are not supported: the card says `WORKER-CONTRACT.md:300` lets the coordinator run `/sc:pr-submit`, but line 301 says "A worker or the coordinator never types the run line"; and the incident facts (E7) are second-hand from the parent brief. |
| Runtime check | 0.0 | `mixed` with `source_static`: min of static (inherits EG) and runtime (0.0); no executed reproducer. Card self-scored 0.5. |
| Symptom coverage | 0.5 | The Wave 0 gate covers the three pull requests; the bare branch push is covered only by text layers (the card concedes this). |
| Reproducibility fit | 0.5 | Missing gate is deterministic but no reproducer; obedience to a text gate is a runtime fact; SAME-ENV unknown. |
| Fix directness | 0.5 | Right area but six files, a new coordinator verb, a guard pattern and a guard version bump; `fsm.py` call site unread, so Wave 0 enforcement may be only prose. |
| Domain coherence | 0.5 | Python logic, skill and prompt text, the WORKER-CONTRACT grant and a shell guard pattern. Card self-scored 1.0. |

Stage-2: mean 0.42; M1 0.80; M2 0.30 (binds); gated_min 0.30; verdict_cap none. **Calibrated 0.30** (self-reported 0.60, delta -0.30). structural_flags: none (C1-C7 not fired; C8 skipped).

Escalation: ESCALATE, reason `low_confidence` (rule 3). `multi_domain` also matches. Execution restriction: none.

## Notes

Verified as cited (read at the cited ranges): `launch-level-guard.sh:811-816` (line 813 allows SUBMIT, COMMIT, PUSH, SKILL at FS), `:739` (canonical push regex), `:186-209` (single `jq` parse; no cwd, no Skill args), `:422-434`, `:462` (TAMPER list, valid place for a new pattern), `:784` (the `.claude/skills` path of the gate command matches no tamper token); `launch-level-pre-push.sh:17`, `:188`, `:197-199`, `:10`; `WORKER-CONTRACT.md:23, 42, 301` (no review-verdict condition; the go ends when the branch head moves); `launch-prompt.md:46-53`; `sc-pr-submit-protocol/SKILL.md:282`; design doc section 19.3 LIM-1, LIM-2, LIM-17.

Mismatches and overstatements:
1. `WORKER-CONTRACT.md:300` (substantive): the card says the coordinator runs `/sc:pr-submit` "as line 300 allows"; line 300 says only "ordinary top-level session ... never as a worker", and line 301 says "A worker or the coordinator never types the run line". The owner-exception path therefore needs its own contract amendment, which the card does not list.
2. `launch-level-guard.sh:797-798`: the `text only` comment belongs to the dot-segment TAMPER check, not to all checks (the wider text-only design is in the design doc, section 1).
3. `launch-level-pre-push.sh:9-11`: `-p` makes bash ignore BASH_ENV, ENV, SHELLOPTS and imported functions; the environment clearing (`env -i`) belongs to the selector (LIM-10).
4. `launch-level-pre-push.sh` also exits 2 on a malformed record stream (lines 192-195); "refuses only the three protected refs" is incomplete.
5. `sc-pr-submit-protocol/SKILL.md:282` shows the repo target and "pre-PR checks"; the word "head" is not on that line.
6. LIM-17 cost: the design doc says the refusal path is switched off (`IR7_REFUSE = False`, section 19.8), so a template byte change currently only warns; impact is Medium, not High.
7. The `(no ref; ...)` marker at line 282 supports the card's own risk that Wave 0 is prose-executed and so skippable; `fsm.py` was not read.

Other: the card's E3 says L2 "cannot read plan state under its own invariants", yet R2 proposes an L2 check "using bash file reads and no git"; the card reconciles this only in prose. Its grounding gaps (`fsm.py`, coordinator duties, raw transcripts) match the Evidence grounding and Runtime check scores.
