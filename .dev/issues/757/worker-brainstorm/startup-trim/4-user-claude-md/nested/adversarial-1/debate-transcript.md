# Debate transcript (run inline by one agent in separate written steps; no agent ran; the scoring below is that one agent's, not an independent panel's)

## Step 1: steelman each proposal
- A at its best: one copy per session type is the cleanest design, and the moved blocks are the largest bytes (4,905 + 2,331). It would give about 1.2 percent of the bill.
- B at its best: touches one script, keeps every rule text and every import, defaults to today's behavior on any doubt, and its tests are cheap and mechanical. The duplicate is a pure waste in 89 percent of subagents.
- C at its best: pure de-duplication of text that has a verified home elsewhere, helps every session including main, and shrinks the install growth the owner has not yet accepted.

## Step 2: critique
- A: (1) A SessionStart hook is fail-open with no timeout margin; if it errors or is disabled, main sessions silently lose the policy and the freshness rules. Today the import cannot fail silently. (2) `tests/cli/test_bash_inspection_policy.py::test_global_claude_imports_policy` and `test_claude_md_routing_block.py` pin the import and the routing block; changing them removes the tests that now prove the guard is present. (3) The freshness discipline and workflow-choice rule exist to be seen before the first action; a pointer relies on the model deciding to read. Verdict: violates the owner's rule (silent guard removal without an equal replacement). Rejected as a whole; the idea of one copy per session type survives only in B's form.
- B: (1) Skip-list correctness: if a type is listed but does not really get CLAUDE.md, it loses the policy. Counter: the hook can check the import line itself, and the list holds only types measured at 98 to 100 percent import. (2) `agent_type` in hook input for `general-purpose` is documented but not run here: if absent, the hook falls back to full injection, so the worst case is no saving, not a loss. (3) SDK or `--bare` subagents with user settings excluded would lose the policy: the policy states it is not a security boundary and never overrides permission or safety rules, so the severity is lost batching efficiency only. Verdict: survives.
- C: (1) The level table copy is byte-pinned to HOW-WE-WORK.md; both must change together, and the owner wrote the table. (2) Shortening the codegraph paragraph may drop an operational warning; keep the warning. (3) Smaller gain per risk than B but nonzero risk of wording drift. Verdict: acceptable only for pieces whose full text lives elsewhere; needs owner approval for the table part.

## Step 3: scoring (0 to 10; risk weighs double)
| | Saving | Risk (10 = safest) x2 | Test-provable | Total /40 |
|---|---|---|---|---|
| A | 9 | 2 x2 = 4 | 4 | 17 |
| B | 5 | 9 x2 = 18 | 9 | 32 |
| C | 4 | 7 x2 = 14 | 8 | 26 |
Convergence on B as base: 0.82 (above the 0.75 threshold).

## Step 4: diff and merge
Base: B. Merge from C only the pieces with a verified duplicate elsewhere (codegraph paragraph) and, as a separate owner-gated step, the table cells. From A keep only the idea of a measured per-session-type check (measurement script), not the hook-only delivery.
Rejected on risk: Proposal A whole; moving the Batch contract section (1,323) to an on-demand file, because it is the part that constrains a generated script and the tests pin its numbers.
