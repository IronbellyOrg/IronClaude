pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 5: Bring the coordinator rules in line
Acceptance criteria:
T5.AC1: The four files no longer say that live answering waits for the owner's words or that a screen question is never answered without naming the proven-worker exception.
T5.AC2: The skill's reading rule names `origin.worktree`, and a request without it reads only the own checkout: `src/superclaude/skills/sc-decide-protocol/SKILL.md` step 5 is unchanged and `tests/skills/test_decide_dispatch.py` passes.
T5.AC3: `tests/skills/test_coordinator_decide_step.py`, `tests/skills/test_coordinator_decide_depth.py`, `tests/skills/test_worker_contract_decide.py`, `tests/skills/test_worker_contract.py`, `tests/skills/test_coordinator_protocol.py` and `tests/asks/test_decision_decide_docs.py` pass, with pinned sentences updated to the new text where this task changes them.
T5.AC4: `tests/skills/test_coordinator_decide_step.py` pins in `watch.md`: probe first; type only on an idle, empty prompt; when refused, type nothing and ask the person; never retype after `send_failed` or `not_read_back` (A1).
T5.AC5: `make sync-dev` then `make verify-sync` passes, and no file under `.claude/` is staged.
T5.AC6: Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:166
Steps:
1. Apply the text and test changes of attempt-2.diff again as the base. Its wording passed review apart from the points below.
2. In `WORKER-CONTRACT.md`, change only the quoted openings, each inside its one-line table row:
   - S0: `L2 "[coordinator] begin your brief"`
   - S6: `Interrupt with "[coordinator] write your handoff file now, then end your turn"`
   - S9: `L2 "[coordinator] send `worker_done` per WC-5 with `--report-path <path>`"`
   - L3: `Typed: "[coordinator] Reply with `status`: current step, what you are waiting for"`
3. Narrow the end of the slash-command exception in both `WORKER-CONTRACT.md` and `watch.md`. Attempt 2 says a slash command "counts as the person's". That is true for Decide's person-typed check (`src/superclaude/cli/asks/decide_worker.py:42-43`), but the ask scan does not count it as a person's reply (`src/superclaude/cli/sweep/asks.py:46`). Write: "Decide's check for a person's typing counts it as the person's." In the contract, write "for example Continuation of Implement", because stage commands and O1 are slash commands too.
4. In the ledger's closing paragraph, write: "Every other screen question, a Ruling, a grant row, a plan approval, a permission prompt and every outward action are never answered by Decide." Keep the sentence before it, which a test pins.
5. Add one test to `tests/skills/test_worker_contract_decide.py`:
   - Collect the quoted texts with `(?:L2|Interrupt with|Typed:) "([^"]+)"`. Assert there are exactly four and each starts with `[coordinator] `.
   - Take the first line of the fenced block after `The typed copy is one line:` and after `The nudge, typed with`. Assert each starts with `[coordinator`.
   - Remove the prefix from each quoted text in turn and assert the check fails.
6. Before review, repeat the search for `L2 "`, `Interrupt with "`, `Typed: "` and `terminal send` in the contract and the coordinator skill. Confirm no literal typed text lacks the prefix, slash commands excepted.
7. Run the six test files of the task, plus `tests/skills/test_decide_dispatch.py`, `tests/skills/test_confirmation_channels.py`, `tests/skills/test_api_error_detection_run.py` and `tests/skills/test_api_error_recovery_run.py`, with `uv run pytest`. Then run the two make targets.
differs-by: Treat the prefix as a property of every quoted typed text, by prefixing all four bare ones and adding a test that extracts them from the contract, instead of stating the rule and fixing one example.
