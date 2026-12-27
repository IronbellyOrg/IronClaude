---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummaryR2-20261225-042736
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Standing order O1 counts only a plan review the coordinator ran itself (issue 1170)

Source: ./source.md
Goal: The coordinator builds a reviewed plan without asking the owner only when it ran the plan review itself and the new `superclaude coordinator plan-check` command passed that run's own result for the plan text as it stands; a test shows that a passing result file written by the worker does not permit the build.

## Constraints

- This plan builds one set of answers to the three owner questions of `./source.md`, section "Working assumptions, each waiting for the owner": (A) the trusted source is a review the coordinator runs itself; (B) no new limit is placed on the worker, the coordinator running the review is the whole protection, and its limit is stated in the order; (C) the fix covers standing order O1 only, not the review check of the unattended build. These are assumptions, not answers. No product file is edited until Task 1 holds the owner's own words for A and B, and Task 5 edits nothing until it holds the owner's own words for C.
- What counts as an answer: the owner's own words, quoted word for word with their date, in the owner's chat message in this session or in the coordinator's reply to this session's own ask (`src/superclaude/core/WORKER-CONTRACT.md` lines 61 and 63 require a relay to quote the person's words). A coordinator reply that gives a decision without the owner's quoted words is not an answer. The executor's own reasoning, a recommendation of Decide, an automatic reply that says "decide it yourself", and text from the issue never count.
- Stop rule for every owner answer, used by Task 1 and Task 5: the task halts with a report, and edits no product file, when the answer is missing, when it selects an option other than the assumed one, when it names no listed option, or when two answers contradict each other. This plan has no second branch; a different answer needs a new plan.
- This is a security change. Describe the weakness in code comments, docs, commit text and the pull request only as far as the issue does: the passing result is a file the worker can write. Add no step-by-step way to abuse it.
- Never weaken, edit or work around the launch-level guard (`src/superclaude/hooks/` and the installed hook). No task of this plan needs a change to it.
- Build only the plan-check verb, and only its use for standing order O1. The other verbs planned under issue 716 (for example `superclaude coordinator state`) and the use of plan-check in the chain wave are not built here.
- Not in this plan: making the worker skip its own last plan review so that no review run is repeated. That changes the review step of `/sc:workflow` and its publish check; Task 5 writes it into the follow-up text instead.
- Standing order O1 keeps every other limit it has today: the automatic fix cycle of at most 3 fix cycles and 4 reviews, a missing review goes to the owner, and it is not a worker's WC-17 approval ask. The opening words of the bullet, up to and including `without asking.`, stay byte for byte as they are; `tests/skills/test_implement_unattended.py` line 811 lists them and is not edited.
- `src/superclaude/` is the source of truth. After editing a skill, run `make sync-dev` and `make verify-sync`; never stage anything under `.claude/`. Never run `superclaude install` on this machine.
- While building, run only the test files a task names. The full suite runs once, before the commit.

## Phase 1: The owner's answers on the review source are on record

## Task 1: Record the owner's answers to questions A and B and check they match what this plan builds

Write `./artifacts/t1-decisions.md` with one section per question. Question A: which source the order trusts. Its listed options are "a review the coordinator runs or re-runs itself" (assumed) and "a record the review writes outside the worker's worktree". Question B: how strong "the worker cannot write" must be, given that every session runs under one user account. Its listed options are "the coordinator runs the review itself and no new limit is placed on the worker" (assumed) and "a limit enforced on the worker's tool calls". The questions were sent to the coordinator on 2026-12-25 as messages `msg_006073b01a17` (A) and `msg_f5df02d6e548` (B); the background is in `.dev/issues/1170/accuracy-check.md`, section "Questions only a person can answer".

Each section holds the question, the owner's words quoted word for word, the date, how they arrived (chat, or the coordinator's reply with its message id and the coordinator's name), and one line `selects: <listed option>` that follows from the quoted words alone. A question with no owner answer gets the line `answer: none`.

Apply the stop rule of the Constraints. In particular: A "outside record", B "a limit on the worker's tool calls", A and B that select options which do not fit together (a coordinator-run review together with a worker limit, or an outside record together with no limit), or words from which the `selects:` line cannot be written without guessing, each halt the task with a report that quotes the words and says this plan builds only the assumed answers. On a halt the file is still written, so the report has its evidence.

Acceptance criteria:
- `./artifacts/t1-decisions.md` exists with sections A and B; every answer in it is the owner's own quoted words with date and route, and none is the executor's choice, a Decide recommendation, an automatic reply or issue text.
- The task is complete only when both `selects:` lines name the assumed options; in every other case it ends halted with the report described above and `git status --short src tests docs` shows no change.

## Phase 2: A command that passes only the coordinator's own review run

## Task 2: Add `superclaude coordinator plan-check` and its tests

Depends on: Task 1

Covers: REQ-1170001

Create `src/superclaude/cli/coordinator.py` with a Click group `coordinator` holding one command, `plan-check`, and register it in `src/superclaude/cli/main.py` after the `coordinator-standing` registration at lines 608 to 610, in the same deferred-import form. Add `coordinator` to `EXPECTED_TOP_LEVEL_COMMANDS` in `tests/cli/test_cli_registration.py` (the set that starts near line 33; its comment gives the count, which rises by one). Add the new command to the release test catalogue too, or `tests/skills/test_release_testing_coverage.py` fails (M2): in row G08 of `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` (line 12) add `cli:coordinator` to the covers cell and `src/*/cli/coordinator.py` to the paths cell; in `docs/testing/release/G08-coordination.md` add one heading `#### cli: coordinator` just before `#### cli: coordinator-standing` (line 96), with an entry in that entry's form whose Do block only runs `superclaude coordinator plan-check --help`.

The command answers one question: may the build of this plan start under standing order O1. Call form: `superclaude coordinator plan-check --plan <plan file> --review <result file> --plan-sha256 <hex>`. It prints exactly one closed word and exits 0 only for `pass`; every other word exits 1. It prints no text from either file. `<hex>` is the plan's sha256 as the coordinator recorded it itself before that review run (M1).

The result file is defined, not invented: it is the `return-contract.yaml` that `/sc:reflect --mode pre` writes into its `--output` folder (fields in `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, section 9.1). The review that produces it is the coordinator's own run of `/sc:reflect --mode pre --spec <package>/source.md --tasklist <plan file> --output <new folder inside the coordinator's own checkout>`; Task 4 writes that step into the coordinator's procedure. Read the file with `yaml.safe_load` (pyyaml is already a dependency, `pyproject.toml` line 38). The function `gate` in `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` (line 358) checks a different report, the one of the unattended build, and lives in an installed skill script that package code must not import; it is not reused and not changed.

Checks, in this order, with the word each prints. "Own tree" is the git top level of the directory the command runs in (the coordinator's checkout). "Plan tree" is the git top level of the plan file's folder. Find a top level the way `src/superclaude/cli/evidence/cli.py` line 71 does (`git rev-parse --show-toplevel`). Resolve symbolic links in every path before comparing, and compare by path components, never by string prefix. Assumed layout (R2:M9): the coordinator's checkout and the worktree holding the plan are different git trees; a plan in the coordinator's own tree is refused and goes to the owner. The coordinator's review runs in its own checkout, so take it that the plan's file and line citations are checked against the coordinator's branch, not the worker's (not verified).
- The plan file is missing, unreadable or in no git tree: `plan-unreadable`.
- `--plan-sha256` is missing or is not 64 hexadecimal characters: `plan-hash-invalid` (M1).
- No own tree, or the own tree is the plan tree (a session can never pass a plan that lies in its own checkout): `review-not-own-run`.
- The result file lies inside the plan tree, whatever it says: `review-in-plan-worktree`.
- The result file is missing: `review-missing`.
- The result file lies outside the own tree: `review-not-own-run`.
- The result file cannot be read or parsed, or is not a mapping: `review-unreadable`.
- The result's `report_path`, or an `audit_log_path` that is present and not null, does not lie in the same folder as the result file (a result copied from another run's folder): `review-not-own-run`. An absent or null `audit_log_path` prints nothing and the checks go on, so a result with blocking findings still reaches `review-not-pass` (R2:M12).
- `mode` is not `pre`, or `status` is not `success` or `partial`, or `evidence_validator_ran` is not true, or `finding_counts.blocking` is not an integer of 0 or more: `review-broken` (R2:M4).
- `finding_counts.blocking` is 1 or more: `review-not-pass`.
- The plan file's bytes as they are now do not have the `--plan-sha256` value, or `input_sha256.tasklist` is a 64-character hexadecimal value that differs from it: `plan-changed`. Any other or absent `input_sha256.tasklist` is ignored (M1).
- One of `needs_human_decision`, `user_decision_required`, `cannot_validate_without_user_input`, `input_drift_detected` or `blocked_by_low_confidence` is not the boolean false (true, absent and any other type all count, because unknown is not no), or `status` is `partial` and `citations_dropped` is not the integer 0: `review-needs-person` (M3). Many genuine passing reviews are expected to print this word, because real results often omit a flag or drop a citation; they go to the owner (R1:R1).
- Otherwise: `pass`.

The command never looks for a result file by itself, in the plan's package folder or anywhere else. It compares no fingerprint of the source file: the coordinator names `--spec` itself in the same turn, and `input_sha256.spec` is never read (R2:M10). Its `--help` text states the limit in one sentence: all sessions run under one user account, so the command makes a forged pass harder, not impossible.

Create `tests/cli/test_coordinator_plan_check.py`. Each case builds, in pytest's temporary directory, two separate git trees (`git init`): one standing for the coordinator's checkout and one for the worker's worktree holding a plan file, and runs the command with the current directory set as the case needs. Every case passes the plan's present sha256 as `--plan-sha256` unless it says otherwise (M1). Every result holds the five flags of the checks as boolean false and `citations_dropped: 0` unless the case says otherwise (M3). Cases:
- a passing result written inside the worker's worktree is refused with `review-in-plan-worktree`;
- a passing result written outside both trees is refused with `review-not-own-run` (the worker-written file outside its worktree);
- a passing result placed in the coordinator's tree whose `report_path` names a folder in the worker's worktree is refused with `review-not-own-run`;
- the command run from inside the worker's worktree is refused with `review-not-own-run`, also for a result that would pass;
- a result in the coordinator's tree, with its own `report_path` and `audit_log_path` beside it, zero blocking findings, prints `pass` and exits 0, once with `input_sha256.tasklist` null and once with it equal to the plan's sha256 (M1);
- the same result after one byte of the plan changes, still given the earlier `--plan-sha256`, prints `plan-changed`, and so does a 64-character `input_sha256.tasklist` that differs from the unchanged plan (M1);
- a missing and a shortened `--plan-sha256` each print `plan-hash-invalid` (M1);
- one blocking finding prints `review-not-pass`, also with `audit_log_path: null` (R2:M12), while `status: failed` and `evidence_validator_ran: false` each print `review-broken` (R2:M4);
- a missing result prints `review-missing`, and a file that is not YAML prints `review-unreadable`;
- each of the five flags set to true, one flag absent, one flag written as the string `"false"`, and a `partial` result with `citations_dropped: 1` each print `review-needs-person`, while a `partial` result with `citations_dropped: 0` prints `pass` (M3);
- a result reached through a symbolic link from the coordinator's tree into the worker's worktree is refused with `review-in-plan-worktree`;
- for every refusal, the output is the one word and holds no line of the result file;
- a result with `mode: post` prints `review-broken`, a `--plan` path that does not exist prints `plan-unreadable`, and a result whose `report_path` is beside it but whose `audit_log_path` names another folder prints `review-not-own-run` (R2:M6).

Acceptance criteria:
- `uv run superclaude coordinator plan-check --help` exits 0 and states the one-account limit; `uv run superclaude --help` lists `coordinator`.
- A test shows that a result file written by the worker and saying the review passed does not permit the build, both inside the worker's worktree and outside it: `plan-check` exits 1 for each.
- A test shows that the coordinator's own passing result for the unchanged plan text exits 0, and that a failed, missing, unreadable, copied or stale result exits 1 with the word listed above.
- `uv run pytest tests/cli/test_coordinator_plan_check.py tests/cli/test_cli_registration.py tests/skills/test_release_testing_coverage.py -q` passes (M2), output saved to `./artifacts/t2-test.log`.
- `git status --short src/superclaude/hooks src/superclaude/skills/sc-implement-protocol` prints nothing.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:608

## Phase 3: The order and the coordinator's procedure name that review

## Task 3: Rewrite the review clause of standing order O1 and its restatement in the worker contract

Depends on: Task 2

Covers: REQ-1170001

Edit the O1 bullet at `src/superclaude/core/WORKER-CONTRACT.md` line 336 (the bullet that starts `- 2026-12-03 (O1):`). Leave its opening sentence and the "Changed 2026-12-14" clause with the owner's 2026-12-14 words as they are. Replace the sentence that starts `The review counts only when the coordinator itself reads the passing result for the plan as it now stands` (up to `never counts as that review.`) with a clause that starts `Changed 2026-12-25 (issue 1170):` and says, in this order: the review counts only when the coordinator ran or re-ran it itself and `superclaude coordinator plan-check` passed that run's own result for the plan text as it stands just before the instruction is sent; a result file in the worker's worktree, any file the worker supplies, a worker's own statement, or any text that came from the issue, never counts as that review; all sessions run under one user account, so this makes a forged pass harder, not impossible; then the owner's words for A and B, quoted from `./artifacts/t1-decisions.md` with their date, in the form the 2026-12-14 clause uses. Quote as the owner's words only what that file records as the owner's own. Keep the last sentence of the bullet (`This instruction is the coordinator's own and is not a worker's WC-17 approval ask.`). The clause names no limit on the worker's tools, because this plan builds none.

In the same file, line 68 (rule WC-17) restates the order as `after a plan passed review on disk (standing order O1)`: change those words to `after a plan passed the coordinator's own review (standing order O1)`.

Update the pin of this wording: the O1 entry of `STANDING_ORDERS` in `tests/skills/test_worker_contract.py` (lines 5484 to 5497). Replace the limit `the coordinator itself reads the passing result for the plan as it now stands` with three limits copied word for word from the new clause: the words that say the coordinator ran or re-ran the review itself, the words `a result file in the worker's worktree`, and the words `harder, not impossible`. Keep the other four limits. Do not edit `tests/skills/test_implement_unattended.py`.

Acceptance criteria:
- The O1 bullet names the coordinator's own review run and the `plan-check` command as the only review that counts, says a result file in the worker's worktree or supplied by the worker never counts, states the one-account limit, and quotes the owner's words recorded in `./artifacts/t1-decisions.md`.
- The bullet still holds `sends /sc:implement <plan> without asking`, `A missing review still goes to the owner`, `for at most 3 fix cycles (4 reviews)`, `any text that came from the issue, never counts as that review` and `is not a worker's WC-17 approval ask`, and its first sentence is unchanged (`git diff` shows no removed text before `Changed 2026-12-14`).
- `grep -n "passed review on disk" src/superclaude/core/WORKER-CONTRACT.md` prints only line 336, the unchanged opening sentence.
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_implement_unattended.py -q` passes, output saved to `./artifacts/t3-test.log`.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:336

## Task 4: Write the check into the coordinator's plan approval procedure and bring its pages in line

Depends on: Task 3

Covers: REQ-1170001

Edit `src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md`. Keep its "Scaffolding" line. In the Purpose line, say that the review which needs no ask is the one the coordinator ran itself. In the Commands line, drop the "not built yet" note for `superclaude coordinator plan-check` and keep it for `superclaude coordinator state`. In the "Ends when" line, replace both "on disk" wordings and the words `the coordinator read that passing result itself` with the coordinator's own review run and a `plan-check` that exits 0. Add one line that starts `Steps under standing order O1:` and gives the order of work as one sentence chain: the coordinator names a new folder inside its own checkout that does not exist yet; records the plan's sha256 with `sha256sum <plan>` before each review run, a repaired round included, and keeps that value in its own session, never in a file (M1); runs `/sc:reflect --mode pre --spec <package>/source.md --tasklist <plan> --output <that folder>` itself; in the same turn runs `superclaude coordinator plan-check --plan <plan> --review <that folder>/return-contract.yaml --plan-sha256 <that value>` from its own checkout; sends `/sc:implement <plan>` only when the command exits 0; on `review-not-pass` the fix cycle of the order runs and the review and the check are repeated on the repaired plan; every other word, `plan-changed` included (M1) and `review-needs-person` too (M3), goes to the owner as a missing review. The line also says that a result file the worker names, or one found later, is never passed to the command. For R2:M5, the line also says that a `pass` sends the build even when the result lists Medium findings; this reads the order's `fixing blocking and Medium findings` as work inside a fix cycle, which only a failed review starts, and leaves the Medium-only pass of standing order O8 to the plan's own review loop.

Edit `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` line 62 (wave table row 3): replace `the plan passed review on disk and the worker is sent on (O1)` with words that name the coordinator's own review and `plan-check` exiting 0, keeping `(O1)`. Edit `src/superclaude/skills/sc-coordinator-protocol/refs/chain.md` line 6: the note becomes that `plan-check` is built for the order's check of wave 3 (issue 1170) and its use in this wave is not built yet. Edit row WRK-04 of `docs/designs/issue-watcher-chain-map.md` (line 141): replace `passed review on disk` and the sentence `The review counts only when the coordinator itself reads the passing result for the plan as it now stands.` with the same source words Task 3 wrote into the order.

Update the pins in `tests/skills/test_coordinator_protocol.py`: line 531 asserts `read that passing result itself` in the plan approval page, and lines 556 to 559 assert `passed review on disk` in row 3. Set each to the new words, and add three assertions on the plan approval page: it holds `superclaude coordinator plan-check` together with `only when the command exits 0` (use the exact words written), it does not hold `verbs not built yet`, and it holds `sha256sum` together with `before each review run` (R1:R2).

Acceptance criteria:
- The plan approval page holds the "Steps under standing order O1" line with the review command, the `plan-check` call and the rule that the build is sent only on exit 0, and no page edited here says the passing result is read "on disk".
- `SKILL.md` row 3, the plan approval page and row WRK-04 name the same review source as the O1 bullet; `refs/plan-approval.md` no longer calls `plan-check` unbuilt and still calls `state` unbuilt; `refs/chain.md` says which use is built.
- `uv run pytest tests/skills/test_coordinator_protocol.py -q` passes, output saved to `./artifacts/t4-test.log`.
- `make sync-dev` then `make verify-sync` exit 0, and `git status --short .claude` shows nothing staged.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:62

## Phase 4: The review check of the unattended build

## Task 5: Record the owner's answer to question C, state the rule for the coordinator, and draft the follow-up

Depends on: Task 3

Write `./artifacts/t5-decision.md` in the form of Task 1. Question C: whether the same fix also covers the review check of the unattended build (`/sc:implement --unattended`). Its listed options are "standing order O1 only" (assumed) and "both". It was sent on 2026-12-25 as message `msg_a8ad09292170`. Apply the stop rule of the Constraints: a missing answer, "both", or words that select neither option halt this task with a report and change no product file. Tasks 1 to 4 do not wait for this answer.

With the assumed answer on record: in `src/superclaude/core/WORKER-CONTRACT.md` line 545, after the words `passes the report of a PASS as \`--plan-review\``, add that this is only the report of a review the coordinator ran itself, never a report file the worker supplies. Add those words, word for word, as one `slot` entry of `IMPLEMENT_PINS` in `tests/skills/test_worker_contract.py` (the list that starts at line 8013) (R2:M8). Change nothing under `src/superclaude/skills/sc-implement-protocol/`.

Write `./artifacts/t5-followup.md`, the text of a follow-up issue for the coordinator to file (this session files nothing). It quotes the owner's answer and names: the function `gate` at `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` line 358, which accepts a review report from whatever path the run is given; the rule at `src/superclaude/skills/sc-implement-protocol/refs/unattended.md` line 44; what a plan that changes that check must also touch, as `./source.md` lists under B4, B5 and B6 (the byte-identical copies under `plugins/superclaude/skills/sc-implement-protocol/`, the closed list `GATE_REASONS` with the reason table and `tests/skills/test_implement_unattended_report.py`, and a refusal with a test for a matching report from a place other than the chosen source); and the separate proposal that the worker skip its own last plan review so no review run is repeated. It gives no step-by-step way to abuse the check.

Acceptance criteria:
- `./artifacts/t5-decision.md` holds the owner's own quoted words for C with date and route, or `answer: none`; the task is complete only when its `selects:` line reads "standing order O1 only", and otherwise ends halted with `git diff --stat` unchanged by this task.
- Line 545 of `src/superclaude/core/WORKER-CONTRACT.md` says the coordinator passes only the report of its own review run, `IMPLEMENT_PINS` holds the added words (R2:M8), and `git status --short src/superclaude/skills/sc-implement-protocol plugins` prints nothing.
- `./artifacts/t5-followup.md` exists, quotes the owner's answer and names every item listed above.
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_implement_unattended.py -q` passes, output saved to `./artifacts/t5-test.log`.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:545
