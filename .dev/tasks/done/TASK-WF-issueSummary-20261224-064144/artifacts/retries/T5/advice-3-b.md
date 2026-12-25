model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path
outcome: ready

The acceptance criteria were met in the last review. The block came from the general typed-line rule (ac=scope), so most rows below mean "redo, then add this".

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T5.AC1 | Not missed: met at review-2.md:5. The block is review-2.md:11: the new general sentence (attempt-2.diff:82) was written as a fact, but only the L3 quote got the prefix (attempt-2.diff:91). The S9 quote stayed bare (attempt-2.diff:64), as did S0 and S6 (review-2.md:11). | Redo the live-answer and proven-worker text in the four files. Word the typed-line rule as a duty, and put the prefix in all four bare quotes. |
| T5.AC2 | Not missed: met at review-2.md:6. The reading rule is in src/superclaude/skills/sc-decide-protocol/SKILL.md:32. | Leave that file alone and run `tests/skills/test_decide_dispatch.py`. |
| T5.AC3 | Not missed: 1977 tests passed (extras-2.log:37). They could not catch the block: the only pin on this rule checks the sentence in `watch.md` (attempt-2.diff:228-229), and none checks the contract's quoted texts. | Redo the pin updates. Add one test on the quoted texts to `tests/skills/test_worker_contract_decide.py`. |
| T5.AC4 | Not missed: met at review-2.md:8. The pins are at attempt-2.diff:217-227. | Redo those four pins with the same meaning. |
| T5.AC5 | Reported met (review-2.md:9), but extras-2.log:1-38 holds only ruff and pytest output, so no sync run is on record there. | Run `make sync-dev`, then `make verify-sync`, and save both outputs. Stage nothing under `.claude/`. |
| T5.AC6 | Not missed: met at review-2.md:10. | Launch path stays unchanged. Edit only the text of the Decide paragraph. |

differs-by: The typed-line rule is a duty ("must start with") that every quoted typed text in the contract already obeys word for word, and a test checks those quotes. Attempt 1 stated a universal fact. Attempt 2 added an exception to it. Both left quotes that broke it.

Which form is right: use the duty and prefix the quotes. A duty alone still leaves the contract telling the coordinator to type a bare line. Prefixes alone do not cover instructions that have no fixed wording.

Which texts are typed into a terminal:

- **Typed, prefix missing at the start state:** the S0 text, the S6 text sent with the interrupt, the S9 text and the L3 text.
- **Typed, already opening with `[coordinator`:** the answer copy, the liveness nudge and the API-error recovery message. Leave all three unchanged. `tests/skills/test_worker_contract.py:559` and `tests/skills/api_error_coordinator_sim.py:62` pin the recovery text.
- **Typed, but must start with a slash command:** the Continuation of Implement, pinned by `tests/skills/test_worker_contract.py:6309`. This is the exception.
- **Not typed:** the resume note (it goes in a new Task's brief), `orchestration reply` texts, `[ASK-RELAY]` messages and the brief template.

I searched `tests/` and found no test that pins the S0, S6, S9 or L3 quoted words. `tests/skills/test_worker_contract.py:310-311` pins only the trigger cells of S9 and S6, so do not touch those cells.

steps:
1. Redo the content of attempt-2.diff in the four documents and three test files, except its lines 82, 140 and 228-229, which steps 2, 4 and 5 replace. Keep the attempt 2 fix that limits `--kind owner` to Dispatch questions (attempt-2.diff:147).
2. In `src/superclaude/core/WORKER-CONTRACT.md`, put this directly before "The typed copy is one line:":
   "Every line the coordinator types into a worker must start with `[coordinator`, normally `[coordinator] `, so it is never taken for the person's words (issue 1685). The texts quoted in this section are typed with that opening as written. The one exception is an instruction whose first line must be a slash command, such as the Continuation of Implement: it carries no label, and `superclaude asks decide` counts it as typed by a person."
   - Keep "The typed copy is one line:" exactly, because `tests/skills/test_confirmation_channels.py:456` searches for it.
   - Do not write "it counts as the person's" without naming `asks decide`. `src/superclaude/cli/asks/decide_worker.py:43` counts a slash command as a person's, but `src/superclaude/cli/sweep/asks.py:46` treats the `<command-` record as machine text.
3. In the same file, change only the quoted words in these four rows:
   - S0: "[coordinator] begin your brief"
   - S6: "[coordinator] write your handoff file now, then end your turn"
   - S9: "[coordinator] send `worker_done` per WC-5 with `--report-path <path>`"
   - L3: "[coordinator] Reply with `status`: current step, what you are waiting for"
4. In `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, write the bullet as:
   "Every line you type into a worker must start with `[coordinator]`, so it is never taken for the person's words; type the worker contract's quoted texts exactly as written there, including those that open `[coordinator ` with more words before the bracket. The one exception is an instruction whose first line must be a slash command."
   - Keep the file at 60 lines or fewer.
   - Do not name `orca terminal send` in this skill, because `tests/skills/test_coordinator_protocol.py` refuses it.
5. In `tests/skills/test_coordinator_decide_step.py`, set the "typed lines are labelled" pin to "Every line you type into a worker must start with `[coordinator]`".
6. In `tests/skills/test_worker_contract_decide.py`, add one test that:
   - finds the rows starting `| S0 starting |`, `| S6 context exhausted |`, `| S9 finished but unreported |` and `| L3 ask |`, and asserts each holds its full quoted text from step 3;
   - asserts the "must start with" sentence and its slash-command exception are present;
   - asserts the answer copy, the liveness nudge and the API-error text blocks each open with `[coordinator`.

   Parametrize it so that removing the prefix from any one row fails.
7. In the closing paragraph of the routing section of `docs/reference/decision-ledger.md`, end the list with "a plan approval, a permission prompt and every outward action are never answered by Decide". This closes the open note at review-2.md:12. Keep "that of a worker `route` proved is this coordinator's own", which the updated docs test pins.
8. Before review, search the contract for `L2 "`, `Typed:`, `Interrupt with` and `terminal send`. Confirm that every fixed text found opens with `[coordinator` or falls under the slash-command exception.
9. Run the six test files the task names, plus `tests/skills/test_decide_dispatch.py`, `tests/skills/test_confirmation_channels.py` and the tests that use `tests/skills/api_error_coordinator_sim.py`. Then run the two sync commands and save all output.
10. Leave `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:904` alone and report it as a follow-up. It quotes the old L3 text without the prefix, and it is outside this task's four files. I ran no tests, because this session is read-only.
