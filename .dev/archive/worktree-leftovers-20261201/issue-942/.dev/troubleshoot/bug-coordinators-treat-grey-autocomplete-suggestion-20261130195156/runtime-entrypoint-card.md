# HC0 and HC1: applicability, mechanism and runtime-entrypoint card (run 2)

Contract and gate rules: ~/.claude/skills/sc-troubleshoot-protocol/refs/pipeline-hardening-closure.md and runtime-entrypoint-verification.md. The HC0 boundary scan from run 1 is unchanged (source files unchanged at HEAD aa48fb18e) and is reused: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/runtime-entrypoint-card.md, section "HC0 boundary scan". Result: pipeline_hardening_applicable = true (prompt delivery to a worker input box; a subprocess read; one predicate duplicated at six gates). The other six boundary types are not applicable for the reasons recorded there.

Mechanism statement (unchanged): a written rule that depends on judging a user-interface state from a text rendering lets its consumer substitute "no text found" or "text found" for the real state (nothing unsent versus a person's unsent draft). Proof by string pins on the rule stands in for observing the rendered composer through the real read.

known_escapes_caught: none claimed.

## HC1 runtime-entrypoint card

- producer: Claude Code composer (suggestion text, typed draft text, placeholder)
- transformers: Orca `terminal read --screen --json` (`source: screen`; `draft` documented as "UI-only composer text excluded from tail"), then the coordinator model's judgement
- consumer_or_evaluator: the coordinator's typed-send decision at the six gates (WORKER-CONTRACT.md:124, :139, :141, :174, :323-324)
- boundary_crossed: subprocess read of a live terminal, then stdin-like typed delivery
- replay_command (the real read, executed by the coordinator, saved as raw JSON): `orca terminal read --terminal <handle> --screen --json` for rows D1, D2, D2real-766, D2real-891, D4, D7, D8 in /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/ (run_194a4f5c4a71, Claude Code 2.1.332, Orca 1.4.245-aidev02.5fa1a6608658)
- production_boundary_reach_proof (producer and transformer legs): PROVEN for this version pair. The reads come from the production command against live sessions, not a helper or mock. Observed: no `draft` key in 7 of 7 reads, including the one with typed unsent text; a suggestion (`❯ Refresh result.md now`, `❯ Close issue 891`) and a draft (`❯ MARKER-942-DRAFT`) both appear only as text after `❯` in `tail`; an empty `❯` appears while busy (D7).
- production_boundary_reach_proof (consumer leg): NOT PROVEN. The consumer is the coordinator model applying prose; no replay of a coordinator's judgement over these reads exists, and the incident was never captured.
- forbidden_interpretation: (a) a visible suggestion treated as a draft (the reported hold-back); (b) a real draft treated as a suggestion (typed over); (c) an absent `draft` field treated as an empty prompt
- negative_witness_result: partial. For (c), capture D4 is a real witness at the production boundary: it holds unsent typed text and has no `draft` key, so "absent `draft` means empty" would misclassify a real draft. For (a) and (b), the reads of D2real and D4 are indistinguishable in every returned field, which shows a text-based classifier would be a guess, but no fix-reverted run of a coordinator exists, and no run shows a coordinator misjudging.
- positive_witness_result: none. The fix is not implemented.
- accepted_substitute_rationale: none offered. The plan, when built, should include fixture tests that load the captured raw reads (D1, D2, D2real-766, D2real-891, D4, D7, D8) and assert the written definition classifies each as not empty or busy by rule; that would be the pinning witness for the consumer leg. UNVERIFIED: it is a proposal only.

HC1 status: FAIL. The producer and transformer legs now reach the production boundary, but the consumer leg and the negative witnesses for (a) and (b) are absent, and a replay needs the fix implemented.
