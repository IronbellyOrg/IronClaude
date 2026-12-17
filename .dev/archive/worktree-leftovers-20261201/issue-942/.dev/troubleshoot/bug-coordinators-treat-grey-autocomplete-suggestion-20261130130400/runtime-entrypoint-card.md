# HC0 and HC1: applicability, mechanism and runtime-entrypoint card

Generated 2026-11-30 (parent). Contract and gate rules: ~/.claude/skills/sc-troubleshoot-protocol/refs/pipeline-hardening-closure.md, runtime-entrypoint-verification.md.

## HC0 boundary scan

| boundary_type | producer / transformers / consumer | evidence_source | risk | decision | rationale |
|---|---|---|---|---|---|
| file-stdin-prompt | coordinator model / `orca terminal send --text ... --enter --wait-submit` / the worker's Claude Code input box | src/superclaude/core/WORKER-CONTRACT.md:139, :141, :156, :323-324 | typed text added to a composer that holds a person's unsent draft would mix with it | applicable | the diagnosed rule decides whether text may be delivered to a worker's stdin-like input box; the fix changes that precondition |
| CLI/subprocess | Claude Code composer / `orca terminal read --screen --json` / coordinator model | `orca help terminal read` (tail, draft, source); orca_worktree.py:1611-1620 | what the read returns for a suggestion, a draft and both is unobserved (rows D1-D8) | applicable | the evidence for "empty" crosses a subprocess read whose output fields are only partly defined |
| duplicate-evaluator | six prose gates P1-P6 restate one predicate ("empty prompt") | producers.md P1-P6 | gates drift apart if only one is edited | applicable | the fix defines the predicate once and references it from all six |
| generated-artifact-parser | none | grep of src/superclaude for a prompt classifier: no hit (Branch A and architect lens) | n/a | not_applicable | no code parses the terminal output into a prompt state |
| gate-status-enum | S3, S11, S12 are named states in prose | WORKER-CONTRACT.md:119-133 | n/a | not_applicable | no code enum is added or changed |
| persisted-state | coordinator run notes | WORKER-CONTRACT.md:107, :177 | n/a | not_applicable | the fix adds no persisted field |
| review-selector | none | n/a | n/a | not_applicable | no review or audit consumes an indirect selector |
| sibling-pipeline | sweep CLI, `behind_ccsession`, launch-level guard | Branch A, architect card | n/a | not_applicable | none of them classifies a prompt (sweep is read-only and reads agentWait/terminal_state only; `behind_ccsession` checks for ccsession text; the guard only allow-lists the read verb) |
| prior-escape-unmask | none | n/a | n/a | not_applicable | no earlier escape in this family was fixed |

pipeline_hardening_applicable = true.

Mechanism statement: a written rule that depends on judging a user-interface state from a text rendering lets its consumer substitute "no text found" or "text found" for the real state (nothing unsent versus a person's unsent draft). Proof by string pins on the rule stands in for observing the rendered composer through the real read, so a green test can coexist with a wrong live judgement.

known_escapes_caught (candidate): none earned. No wave below passed with a card that would catch E1-E5.

## HC1 runtime-entrypoint card

- producer: Claude Code composer (suggestion text, draft text) 
- transformers: Orca `terminal read` (default strips escape sequences; `--screen` returns the rendered screen; `draft` is "UI-only composer text excluded from tail"), then the coordinator model's judgement
- consumer_or_evaluator: the coordinator's typed-send decision at S3, A3, S12 and the continuation bullets (WORKER-CONTRACT.md:124, :139, :174, :323-324)
- boundary_crossed: subprocess read of a live terminal, then stdin-like typed delivery
- replay_command: rows D1-D8 of diagnosability-tasklist.md (`orca terminal read --terminal <handle> --screen --json` on a disposable session), NOT RUN
- production_boundary_reach_proof: none. Everything gathered so far is static: contract text, a test file, `orca help`, Claude Code documentation.
- forbidden_interpretation: a visible suggestion treated as a draft (hold-back, the reported bug) AND a real draft treated as a suggestion (typed over), AND an absent `draft` field treated as an empty prompt
- negative_witness_command / result: none. The incident was never captured, and no fix-reverted run exists.
- positive_witness_command / result: none. The fix is not implemented.
- accepted_substitute_rationale: none offered; a captured pre-fix replay would be D2 and D4 on a disposable session.

HC1 status: FAIL. The proof available stops at contract text and string pins while the defect appears only at the terminal boundary (FR-3). It becomes PASS only after D1-D8 are captured through the real read and a negative witness exists.
