model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

The finding is supported. Three texts the contract tells the coordinator to type have no prefix, while a new sentence beside them says every typed line has one. All six criteria were marked met in the last review, so the "why" column says what was still open near each one.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T5.AC1 | Met (review-2.md:5). The blocker sits beside it: attempt 2 added the universal sentence (attempt-2.diff:82) but prefixed only the L3 text (attempt-2.diff:91). The S9 text stayed bare as a context line (attempt-2.diff:64), and S0 and S6 have the same gap (review-2.md:11). The ledger's closing paragraph also omits outward actions (attempt-2.diff:39, review-2.md:12). | Reuse the attempt-2 wording of the four files. Add the three missing prefixes. Add "and every outward action" to the ledger's closing list. |
| T5.AC2 | Met, not missed (review-2.md:6). | None. Leave `src/superclaude/skills/sc-decide-protocol/SKILL.md` untouched and run `tests/skills/test_decide_dispatch.py`. |
| T5.AC3 | Met (review-2.md:7), and 1977 tests passed with the gap present (extras-2.log:37). No test reads the quoted texts: the S9 pin stops at the trigger column (tests/skills/test_worker_contract.py:310). | Reuse the attempt-2 pin updates. Add the new test of step 5 to `tests/skills/test_worker_contract_decide.py`. |
| T5.AC4 | Met, not missed (review-2.md:8). The four pins are at attempt-2.diff:217-227. | Reuse those pins and the watch.md bullets unchanged. |
| T5.AC5 | Met, not missed (review-2.md:9). | Run `make sync-dev`, then `make verify-sync`. Stage only `src/`, `docs/`, `tests/` and `.dev/tasks`. |
| T5.AC6 | Met, not missed (review-2.md:10). | Edit lines in place and add none above the Decide paragraph, so it stays at line 166. |

differs-by: Treat the prefix as a property of every quoted typed text, by prefixing all four bare ones and adding a test that extracts them from the contract, instead of stating the rule and fixing one example.

**Search result: which texts are typed**

I read `/home/coder/workspaces/worktrees/IronClaude/issue-1685/src/superclaude/core/WORKER-CONTRACT.md` in full and searched every file of the coordinator skill. Line numbers are from the current tree, before the revert.

| Place | Route | Action |
|---|---|---|
| S0 row (179), S6 row (185), S9 row (188), L3 row (219) | typed, literal text quoted | add `[coordinator] ` |
| Answer copy (209), nudge (230), API-error text (244) | typed | already start with `[coordinator`; do not change |
| Decide paragraph (166) | typed by `type-answer` only | already says the line begins `[coordinator]` |
| Continuation of Implement (500), O1 (336) | slash command | covered by the exception |
| O2 (337), stage continuation (459, 499), hand-back instruction (491), publish-order instruction (501) | no literal text quoted | no edit; the universal sentence or its exception governs them |
| `reply --id`, the reply to a worker's `ask`, `[ASK-RELAY]` and `[SWEEP-CHANGE]` messages, `worker-start --spec` briefs, the resume note (250) | message or brief, not typed | no prefix |
| Peer question (431) | goes to another coordinator, not a worker | no prefix |
| Coordinator skill | `refs/watch.md` is the only file with typed-line rules, and it quotes no other typed text | keep the attempt-2 bullet with the step 3 wording |

**Tests that touch these texts**

- No test pins the S0, S6, S9 or L3 wording, so the prefixes break nothing.
- Keep `The typed copy is one line:` exactly. `tests/skills/test_confirmation_channels.py:456` finds a block by it.
- Keep the API-error text byte for byte (`tests/skills/test_worker_contract.py:559`, `tests/skills/api_error_coordinator_sim.py:62`).
- Keep the L2 row's cap wording (`tests/skills/api_error_coordinator_sim.py:68`).

steps:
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

Not checked: I ran no tests. `/home/coder/workspaces/worktrees/IronClaude/issue-1685/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (lines 882, 888, 891, 904) quotes the four old texts without the prefix. It is outside this task's files and no test pins those quotes, so log it as a follow-up instead of editing it here.
