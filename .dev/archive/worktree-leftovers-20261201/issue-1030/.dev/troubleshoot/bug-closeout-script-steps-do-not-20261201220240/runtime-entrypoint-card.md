# HC1 runtime-entrypoint card (specification for the remediation; proof not yet produced)

- producer: the pull request state returned by `gh pr view --json mergedAt` (null for open or closed-unmerged, see behaviour-definitions.md row 1)
- transformers: `load_pr` / the `tpr` read / the new per-step read in entry and task, then the jq test `(.mergedAt // "") != ""`
- consumer_or_evaluator: each `settle.sh <step>` invocation as an operator runs it (the production entrypoint is the script itself)
- boundary_crossed: CLI/subprocess (the script calls `gh`, `orca`, `superclaude`) and gate-status-enum (the closed `why` set read by `check`)
- replay_command: `bash src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh <step> <PR> ...` inside the existing scratch harness (fake `gh`, `orca`, `superclaude` on PATH; `tests/skills/test_closeout_protocol.py` `make_world` + `add_pr(state=OPEN|CLOSED)`)
- production_boundary_reach_proof: the test runs the real script through a subprocess (`SETTLE`, test file line 38), not a helper
- forbidden_interpretation: an open or closed-unmerged PR treated as merged (a success-like line, or a write)
- negative_witness: the same matrix run on the unfixed script (today's HEAD 2ebda77ef) must show success-like lines or writes for each step; not yet run, re-run permission unknown (accepted_substitute_rationale: a fix-reverted run of the new tests against HEAD is the literal revert)
- positive_witness: after the fix, every step prints `escalated why=not_merged`, exit 1, no write
- status: PENDING. Neither witness exists yet; they are produced by the remediation (plan route), so HC1 is NOT PROVEN today.
