# Round 3 final arguments: advocate for variant C (qa persona)

Provenance note (written by the orchestrator, not by the advocate): the advocate agent did not create this file; it returned its statement inline in its final message, and the message was truncated by the transport inside the snippet-verification table. The text below is the returned text, copied unchanged except for the added heading and this note. Not received: the end of the snippet table (the last row is cut after "actual apply integration remains unbuilt"), the item 4 rounding-test row if any, `## Acceptance matrix` and `## Resolution statement`. The advocate's verdict line and its numbered positions on all 18 findings were received in full. The acceptance-matrix content is carried by the probe's list "Acceptance checks the consensus lacks" (`invariant-probe.md`) and by the amendments of A and B, and is assembled into the merged document by the merge step.

## Final positions on the invariant findings

**Verdict: PASS for the amended design, not for implementation or launch behavior.** Accept A’s rulings as replaced by B’s amendments, with the test corrections below.

| Finding | Final position |
|---|---|
| INV-025, HIGH | Agree with B1. Compare the newly built header with the claim-side constants reader; retain the separate changed-constants fixture test. |
| INV-040, HIGH | Agree. Rename the decimal test and expect `4.28 hours`. |
| INV-009, MEDIUM | Agree. Keep the narrow template grammar; explicitly retain unmatched-but-readable lines as a residual. |
| INV-017, MEDIUM | Agree with B2. Its wording correctly includes omitted-pipeline and unreadable-hours behavior. |
| INV-026, MEDIUM | Agree. Compare against the branch merge base, not its committed `HEAD`. |
| INV-029, MEDIUM | Agree with B3. Keep the evidence dated, disclose changed output, and correct the claim that the headline function stays untouched. |
| INV-032, MEDIUM | Agree with B4’s narrowed guarantee. Fixing the route input does not mechanically enforce the first command. |
| INV-033, MEDIUM | Agree with B4. No-stage features rely on the existing route floor; complex bugs do not gain that protection. |
| INV-034, MEDIUM | Agree with B6. This is a format test, not coverage of the real reader. Correct its imports and escaping below. |
| INV-001, LOW | Agree with B5. The summary is a temporary mark, not a durable raise record. |
| INV-005, LOW | Agree. Retain the pre-existing re-claim readiness window as a residual. |
| INV-006, LOW | Agree. The amended regex removes the embedded carriage return; correct the test’s function qualification below. |
| INV-013, LOW | Agree. Retain unusual Unicode line boundaries as a residual. |
| INV-016, LOW | Agree. Combine zero and threshold-rounding limits in one residual; neither occurs with current shipped figures. |
| INV-021, LOW | Agree. Name the missing-complexity-line limitation explicitly. |
| INV-023, LOW | Agree. State deliberately different build-time and claim-time missing-key behavior. |
| INV-036, LOW | Agree. Preserve the fixed raised prefix; acknowledge that copied text can contain another route phrase. |
| INV-037, LOW | Agree. Retain the pre-existing stale destination-copy limitation. |

## Snippet verification

Read-only execution used `uv run --no-sync python -I -B -c`. No pytest, fixture-writing helper, regeneration, or synchronization command ran.

| Proposed test | Result |
|---|---|
| B1, replacing A1 | **RUNS.** The header test module defines `SKILL`, `DEFINITIONS`, `json`, and `re`. B1 correctly adds missing `importlib.util`. Loading the real script succeeded; `load_constants` returned a pair whose second member contains `900`, `"merge"`, and `["p25","p75"]`. |
| A2, renamed decimal test | **RUNS.** Its helpers resolve. An in-memory replacement of the class-p50 formatter produced the specified `4.28` headline. The actual changed test was not executed. |
| A7 with B6, hostile reason | **NEEDS FIX.** In `/home/coder/workspaces/worktrees/IronClaude/issue-1183/tests/skills/test_issue_estimate_apply.py`, add `from superclaude.cli.issue_pipeline import brief`; `brief` is currently absent. Use a raw string for the hostile reason so `\\1` remains literal. The actual builder accepts `brief.build(1183, "spec", route="brainstorm")`; its default level is `"none"`. |
| A10, CRLF | **NEEDS FIX.** At the same test location call `el._raise_route`, not unbound `_raise_route`. The proposed function does not exist yet. Its reconstructed in-memory body passed the exact CRLF assertions. |
| Phase-3 raise idempotence | **UNVERIFIED integration.** Required helpers exist: `_write_env(tmp_path, owners=None, hours=(4, 3), word="complex", hint=None, **kw)`, `_apply(env, phase=None, repo=...)`, `_line(text, label)`. Explicitly call `_apply(env, 3)` twice. The reconstructed headline-plus-raise sequence was stable, including already-complex input; actual apply integration remains unbuilt |

[Returned message truncated here by the transport; the rest was not received.]
