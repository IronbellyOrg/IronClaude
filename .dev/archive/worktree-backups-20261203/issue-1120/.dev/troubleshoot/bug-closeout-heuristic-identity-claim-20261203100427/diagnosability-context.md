# Diagnosability Context Card

**Wave**: 1.6 (orchestrator synthesis only; the two audit branches A and B were not spawned, see the deviation below)
**failing_component**: src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh (function rebase_pairs, lines 168-178) and the two statements about it

## Deviation recorded (Grounding Gap)

The diagnosability audit exists to decide whether logging and instrumentation around a failing runtime component are good enough to form a hypothesis. This finding is a wording claim about static text: nothing fails at runtime, there is no log to inspect, and the whole observation (the two sentences and the 11 lines of rebase_pairs) is directly readable from source. The audit branches A (log calls) and B (log configuration) were therefore not spawned, and the 3-W's below were scored by the orchestrator from the source. This is a departure from the protocol's fixed fan-out, chosen for cost and recorded here; it changes no outcome because the verdict is `sufficient` either way.

## 3-W's coverage

- when: yes (the claim text and the check are both in the file, no timing involved)
- where: yes (branch-landed.sh:34, :168-178; docs/designs/sc-closeout.md:282; plugin copy line 34)
- why: yes (the check is `%at %s`, whole-second author time plus subject line, readable at lines 171-173)

diagnosability_verdict: sufficient
issue_complexity: trivial
discriminator-required: no (producers.md has no surviving producer rows; the datum is present in the source)
diagnosability_hard_stop: false
round: 0/3 (no tasklist emitted, counter not touched)
