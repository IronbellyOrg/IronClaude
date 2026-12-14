# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2, plus Round 2.5 (invariant probe)
- Convergence achieved: 100% (7 of 7 diff points); finding level 10 of 11 card findings fully agreed, 1 (R2-F6) agreed on grade ceiling, split on real/not real, settled by orchestrator ruling
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2
  - Variant 1 advocate: model haiku, persona analyzer (Task sub-agent)
  - Variant 2 advocate: model sonnet, persona qa (Task sub-agent)
  - Fault-finder (Round 2.5): model sonnet, independent (Task sub-agent)
- Orchestrator: this session (opus-class), neutral; re-read every line cited below.
- Process note: Round 2 was run as fresh advocate sub-agents carrying a faithful summary of Round 1, because messaging the Round 1 agents was refused by the session's launch-level guard. Sub-agents were used throughout; this is not the self-debate fallback.
- Grading rule applied to every finding: Blocking only when correcting the text would change a named decision, required behaviour, acceptance check or quoted number that the plan rests on, or a required deliverable is absent in substance, or following the plan would lose or expose data or act outside scope; Medium = a real defect nothing named rests on; Note = wording or form only.

## Round 1: Advocate Statements

### Variant 1 Advocate (haiku:analyzer)
**Position**: Variant 1 names two Blocking problems: the tests can change real state, and an unreadable binding can be taken as permission to pick another Run. Its validation finding (R1-F3) is over-graded. Variant 2 adds useful coverage but also turns optional evidence into defects.

**Steelman of Variant 2**: It strengthens the ledger finding by extending isolation to Task 4 and by naming the harm (a mocked scan can make a real safety-net lapse look resolved). It correctly sees that the restart lookup must be reconciled with the existing "stop on several Runs" rule.

**Key strengths claimed**:
1. R1-F1: the command picks the Run ledger independently of `--ledger` (`commands.py:50-57`); a complete scan updates an existing ledger (`ledger.py:538-549`). Isolation must cover the before-fix run too.
2. R1-F2: absence and read failure raise the same exception (`probes.py:472-482`); a failed binding read followed by a good project lookup bypasses the bound-Run precedence, which changes delivery behaviour.

**Weaknesses identified in Variant 2**:
1. R2-F5 overlooks plan:30's explicit assertion that the recorded sweep call received the matching id.
2. R2-F6 invents an artifact requirement; plan:92 only asks to perform and restore the mutation.
3. R2-F3 deserves Blocking (later withdrawn).

**Concessions**: missed the restart-rule conflict and the `orca_runner` constraint contradiction; R1-F3 treats estimated validation work as a mandatory gate.

**Per-finding positions**: R1-F1 Blocking; R1-F2 Blocking; R1-F3 Medium; R2-F1 Blocking; R2-F2 Medium; R2-F3 Blocking; R2-F4 binding half Blocking, constraint half Medium; R2-F5 not real; R2-F6 not real; R2-F7 Note; R2-F8 Note.

**A-001**: QUALIFY. The p5 line sits under "Effort breakdown (worker estimate, not measured)" (`source.md:10`); its omission warrants reconciliation, not Blocking.

### Variant 2 Advocate (sonnet:qa)
**Position**: Variant 2 names the same two core defects and adds evidenced Medium and Note findings. It graded R2-F4's binding half too low and R2-F5 is not real.

**Steelman of Variant 1**: Its three findings are tightly pinned; R1-F2 is the one finding that changes required behaviour. Plan:64 admits both `BindingError` cases and plan:65 treats "nothing bound" as permission to run discovery, while the goal (plan:15) and Task 3 (plan:66) say an unreadable Run sends nothing.

**Key strengths claimed**:
1. R2-F1 verified end to end: `commands.py:51` ignores `--ledger` for the Run ledger; `ledger.py:402-408` resolves the path; `relay.py:233-234` and `ledger.py:544-549` write `last_scan_at`; `net_status_command` reads it (`commands.py:82-83`); `tests/asks/` has no conftest while `tests/sweep/conftest.py:49,188` isolates.
2. R2-F3: `WORKER-CONTRACT.md:102` says several Runs with none bound means stop and report; plan:102 never reconciles it.
3. R2-F4 constraint half: plan:20 "only through `orca_runner`" against plan:64 `probes.bind_run`.
4. R2-F7, R2-F8 real at Note.

**Weaknesses identified in Variant 1**: omits the net-status consequence and Task 4; misses the contract conflict and the constraint contradiction; no grade gradation; `source.md:12-14` does not mention binding failure.

**Concessions**: R2-F5 not real; R2-F4 binding half should be Blocking; R2-F6 is a Note, not Medium.

**Per-finding positions**: R1-F1 Blocking; R1-F2 Blocking; R1-F3 Medium; R2-F1 Blocking; R2-F2 Medium; R2-F3 Medium; R2-F4 binding half = R1-F2 Blocking, constraint half Medium; R2-F5 not real; R2-F6 real, Note; R2-F7 Note; R2-F8 Note.

**A-001**: QUALIFY. A worker's description of validation effort, not a stated requirement; real gap, Medium.

## Round 2: Rebuttals

### Variant 1 Rebuttal (haiku:analyzer)
- Concedes R1-F1 omitted the net-status consequence and Task 4 isolation; keeps Blocking (safety ground unchanged).
- Concedes R1-F2 missed the contract conflict and the constraint contradiction; keeps the binding-failure half Blocking because plan:21 fixes bound-Run precedence and plan:64-66 leave unreadable-binding handling open.
- Concedes over-grading R1-F3 (now Medium) and that `source.md:12-14` is a weak citation (plan:21, 64-66 are the basis).
- Withdraws Blocking on R2-F3, accepts Medium: the lookup can identify a candidate without overriding the stop rule; plan:102 says the relay never binds; no named acceptance check changes.
- Holds R2-F6 not a real defect: plan:92 names no retained output while plan:33 does elsewhere; retention is at most an optional Note.

### Variant 2 Rebuttal (sonnet:qa)
- Concedes R2-F5 (plan:30 asserts the recorded sweep argument; plan:33 makes it the red failure).
- R2-F6: real in a narrow sense, Note: plan:33 saves `t1-red.log`, plan:92 saves nothing and restores the code, so QA must trust the implementer or rerun the mutation; does not claim the plan requires an artifact.
- Agrees R2-F3 Medium.
- Withdraws its Round 1 claim that a test faking only `orca_runner` would reach a live Orca: plan:30 patches "the terminal binding" as a separate stand-in, plan:33-34 and plan:82 require fakes only. The constraint contradiction (plan:20 vs plan:64) stands at Medium.

## Round 2.5: Invariant Probe
See `invariant-probe.md`. Two HIGH items (INV-001, INV-004) were UNADDRESSED by the debate consensus. The orchestrator verified both against source and resolved them by incorporation (INV-001 into merged finding B1's fix; INV-004 as merged finding M4). Convergence was BLOCKED_BY_INVARIANTS after Round 2.5 and is CONVERGED after that incorporation (no HIGH item left unaddressed).

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|-----------------|
| S-001 | L1 | Variant 2 | 90% | Graded spread matches the rule; V1 advocate conceded over-grading R1-F3 |
| S-002 | L1 | Variant 1 | 70% | Full repo-relative paths resolve without guessing; uncontested by V2 |
| C-001 | L3 | Variant 2 | 92% | Adds net-status harm (`commands.py:82-83`) and Task 4 scope; V1 conceded; V1's "before-fix run" clause kept |
| C-002 | L3 | Variant 1 | 95% | V2 conceded its Medium for the binding half; `probes.py:477-482`, plan:21, 64-66 |
| C-003 | L2 | Variant 2 | 75% | Both Medium after A-001; V2 places the check in Task 5 with saved output; V1's "record skips and unrelated failures" clause kept |
| X-001 | L3 | Variant 1 | 95% | Resolved Blocking; V2 conceded in Round 1 |
| A-001 | L2 | Agreed (QUALIFY) | 95% | Both advocates QUALIFY: p5 is inside the estimate block (`source.md:10`) |

### Finding-level ledger

| Finding | V1 advocate final | V2 advocate final | Agreed? | Orchestrator ruling |
|---|---|---|---|---|
| R1-F1 | Blocking | Blocking | Yes | Blocking (merged B1) |
| R1-F2 | Blocking | Blocking | Yes | Blocking (merged B2) |
| R1-F3 | Medium | Medium | Yes | Medium (merged M1) |
| R2-F1 | Blocking | Blocking | Yes | Blocking (merged B1) |
| R2-F2 | Medium | Medium | Yes | Medium (merged M1) |
| R2-F3 | Medium | Medium | Yes | Medium (merged M2) |
| R2-F4 | binding half Blocking; constraint half Medium | same | Yes | split: binding half into B2, constraint half M3 |
| R2-F5 | not real | not real | Yes | dropped |
| R2-F6 | not real (optional Note) | real, Note | Grade ceiling agreed | real, Note (N1): plan:92 is an acceptance criterion whose only proof is undone by the same step |
| R2-F7 | Note | Note | Yes | Note (N2) |
| R2-F8 | Note | Note | Yes | Note (N3) |

## Convergence Assessment
- Points resolved: 7 of 7 diff points
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 (S-001, S-002), L2 (C-003, A-001), L3 (C-001, C-002, X-001): all covered
- Invariant gate: blocked after Round 2.5 by INV-001 and INV-004 (HIGH, UNADDRESSED); cleared by orchestrator incorporation into the refactor plan
- Status: CONVERGED
- Unresolved points: none (R2-F6 real/not-real split settled by orchestrator ruling; grade ceiling Note agreed by both)
