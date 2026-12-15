---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-followUpOfIssue1-20261213-045342
version: "1"
priority: Medium
created_date: "2026-12-13"
---

# Issue 1078 follow-ups: Table E agrees with the contract, and a governed work agent gets a route for a relayed Ruling

Source: ./source.md
Goal: Table E of the supervised-orchestration reference matches the worker contract's freeze procedure, and a governed work agent (an agent the coordinator started for an issue claim, with a `launch` brief row and no `Command:` line) can record a Ruling from the coordinator's relay of the person's own words, through one defined route that the contract, the launch prompt, the implement skill's refs, the reference doc and a pin test all state the same way.

## Constraints

- Edit only these files: `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `src/superclaude/skills/sc-implement-protocol/refs/qa.md`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`, their two plugin mirrors `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md` and `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` and `tests/skills/test_confirmation_channels.py`. Edit `src/superclaude/` first; never edit a `.claude/` copy and never stage a `.claude/` path.
- The route chosen for a governed work agent is fixed by this plan, so no task reopens it: the relay counts only as the reply to that agent's own `ask` for the halted Ruling, returned on the Run mailbox (the same route strength as the plan approval of WC-17). The coordinator never types a relay into the agent's terminal, never creates a resume Task in that worktree (step H4 of the Handoff duty counts a second agent there as foreign), and never writes or edits the agent's ledger. The agent records the Ruling line itself.
- Keep every existing pin of `tests/skills/test_confirmation_channels.py` true: the three channel clauses, the "What never counts" list, the Relay limit pieces (`only in the brief of a Task of that Run`, `(a Ruling halt is never asked)`, `a peer coordinator (WC-18)`, `no mechanism authenticates the sender` and the rest), the `"Ruling relayed"` state (at least two occurrences in the freeze section), `relay record refused:` (at least two), and the rule that a contract line naming a coordinator's relay or reply carries a negator word (`never`, `not acceptance`, `is not` or `not count`) on the same line.
- WC-3 gains no new line (new text goes inside the existing Scope and Recording bullets, and inside line 23 of the definitions). The launch prompt keeps exactly its 14 blocks (`LAUNCH_BLOCKS` in `tests/skills/test_issue_protocol.py`); the new prompt text goes inside the `common` block. A rendered prompt must still hold none of `issue-pipeline`, `gh issue`, `gh label`, `gh project`, `gh api`, and no `--fix` outside the debug stage; `/sc:pr-submit`, `git push`, `git commit` and `--monitor` stay out of the `common` block; the capitalized word `Stage:` is not used in the `common` block; the Marker rule paragraph stays untouched and unique.
- Installed primitives (`launch-prompt.md`, `qa.md`, `ledger.md`) name the contract as `~/.claude/WORKER-CONTRACT.md` and never contain `src/superclaude`.
- The `:NNN` line anchors in the reference doc tables are already out of date against the contract; do not renumber them.
- Opening the pull request (body `Refs #1078`, base `integration`, through `/sc:pr-submit --monitor 3`) is not a task of this plan: it is the ordered step after `/sc:implement` has finished this plan.
- Out of scope: any change to `WC-17`, to the typed `--commit-tasks` flag, to the Command-brief workers' resume Task procedure, to `worker-brief.txt`, `brief.py` or `orca_worktree.py`, and any live run.

## Phase 1: Worker contract states the governed route

## Task 1: Add the governed route to WC-3 and to the governed work agent definition

Edit `src/superclaude/core/WORKER-CONTRACT.md` in three existing lines, adding no line.

First, the Scope bullet of WC-3 (the line that starts `- **Scope (everywhere the person confirms):**` and holds `**Relay limit:**`). Change the clause `only in the brief of a Task of that Run (a Ruling halt is never asked),` so it reads `only in the brief of a Task of that Run (a Ruling halt is never asked) or by the Governed route below,` and append at the end of that bullet a sentence that starts `**Governed route:**`. That sentence says: a governed work agent (section 1) is not started from a Task brief for a follow-up, so for it a relay counts only as the reply to that agent's own `ask` for the halted Ruling, which comes back on the Run mailbox, and only under the conditions above (the coordinator now bound to the Run, the person's quoted words naming the task and the exact scope, the date, the relaying coordinator's name); a relay typed into its terminal, one that arrives by any other route, or one that answers a marker-line ask that has no `ask` never counts, and such an ask is answered by the person in that session. The agent's ask for a Ruling is a different, intended wait, like the plan approval of WC-17: it does not use up WC-3's one ask per Task. The sentence uses the exact phrases `only as the reply to that agent's own `ask` for the halted Ruling` and `a relay typed into its terminal`.

Second, the Recording bullet of WC-3 (the line that starts `- **Recording:**` after `**Timing:**`): append that a governed work agent records the Ruling line itself, from a reply that meets the Governed route, before it runs `/sc:implement` again on the same plan; it first checks the reply, builds one Ruling line for each halted task the reply names, with the person's quoted words, the exact scope, the date and the relaying coordinator's name in the `<what>` field and the reason and cost-if-wrong copied from the explanation the person confirmed, and appends nothing when a check fails or a task the halt names is missing from the reply; on a refusal it sends `ack <message_id> refused` (WC-12) with a body starting `relay record refused:`, stays halted, and a relay alone is never a reason to ask for a second confirmation. Say that its `/sc:implement` run carries no `--unattended` flag, so the sentence `An `--unattended` run never writes a Ruling line itself.` still holds unchanged for any run that does.

Third, line 23 of the definitions (the `**Governed work agent**` definition): after `It asks only through the preamble's `ask`` add a short parenthesis that a relayed Ruling comes back as the reply to that ask (WC-3, Governed route). Keep the line count and every other word of that definition.

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` has the same number of WC-3 lines as before and still contains every existing pin of `tests/skills/test_confirmation_channels.py` (`uv run pytest tests/skills/test_confirmation_channels.py -q` passes before Task 7 changes it).
- The Scope bullet contains `or by the Governed route below`, `**Governed route:**`, `only as the reply to that agent's own `ask` for the halted Ruling` and `a relay typed into its terminal`, and the line still carries a negator word on the same line.
- The Recording bullet states that a governed work agent records the Ruling line itself, names the `<what>` pieces (quoted words, exact scope, date, coordinator name), the `ack <message_id> refused` refusal with the `relay record refused:` prefix, and keeps the `--unattended` sentence word for word.
- Line 23 names the reply-to-ask route in a parenthesis, and `WC-9`'s citation `line 23 of the definitions` still points at the same definition.

## Task 2: Add the coordinator's side and the freeze state for a governed work agent

Depends on: Task 1

Edit `src/superclaude/core/WORKER-CONTRACT.md`. Before editing, read the freeze section `### After an `/sc:implement` stop` and the issue-pipeline duties of section 4 around the bullets `**Plan approval.**` and `**Route B adds no exception to "never answer a person prompt".**`.

In the freeze section, item 2 (Lifting the freeze): change the sentence `Except for "Ruling relayed" below, the ledger must show the matching state **as well**:` so it names both relayed states (`Except for "Ruling relayed" and "Ruling relayed to a governed work agent" below`), and add one sub-bullet directly after the `"Ruling relayed"` sub-bullet that starts `"Ruling relayed to a governed work agent"`. It says: the hand-back is a relay under WC-3 clause (c) for a plan whose halted `/sc:implement` run is held by a governed work agent that is waiting in its own `ask` for the Ruling; the ledger has no Ruling line yet; no resume Task is designated and none is dispatched into that worktree, so the freeze rule that no Task goes into the halted worktree stays true; the coordinator checks clause (c) and that it is the coordinator now bound to the agent's Run (`run-current`), and conditions (5) and (6) of item 3 (condition (1) is the agent's open ask and condition (7) has no resume brief), quotes the relay word for word with the confirmed explanation in its run notes, and replies to that ask; the agent then records the Ruling line as WC-3's Recording bullet says and runs `/sc:implement` again; the freeze stays until the agent's next ledger line shows the halted task past its `blocked` record. A relayed Ruling never supplies `--commit-tasks`.

In section 4, add one new bullet immediately after the `**Route B adds no exception to "never answer a person prompt".**` bullet. It starts `- **Ruling relayed to a governed work agent.**` and says: when a governed work agent's `ask` reaches the coordinator's inbox with a first body line `DECISION NEEDED:` for a Ruling halt (`E-HALT-QA` or `E-NO-RULING`) naming the plan path, each halted task id and the exact scope, the coordinator relays the question to the person as WC-20 and the delivery limit say and keeps the plan frozen; it replies to that ask with a relay only when the person's answer reached the coordinator's own chat and `run-current` shows it bound to the agent's Run, and the reply carries the person's quoted words naming the task and what is accepted, the exact scope, the date, the coordinator's own name and the explanation the person confirmed; it never types the relay into the agent's terminal, creates no resume Task in that worktree, never writes or edits the ledger, and sends nothing when the ask is only a marker line with no `ask` (that agent has no relay route and the person answers in that session); after the agent's ack and next result it reads the ledger and the result file and checks the Ruling and the continuation against the recorded hand-back, and a `relay record refused:` ack keeps the plan frozen and is reported to the person with the failed check. The bullet contains a negator word on the same line as every mention of a coordinator's relay or reply.

Acceptance criteria:
- The freeze section contains the string `"Ruling relayed to a governed work agent"`, the item-2 intro names both relayed states, and the string `"Ruling relayed"` still occurs at least twice in the freeze section.
- Section 4 has the bullet `**Ruling relayed to a governed work agent.**` with the pieces `replies to that ask`, `never types the relay into the agent's terminal`, `creates no resume Task in that worktree`, `has no relay route` and `relay record refused:`.
- `uv run pytest tests/skills/test_confirmation_channels.py tests/skills/test_worker_contract.py -q` passes, including `test_no_rule_text_lets_a_coordinator_relay_count` (every new line that names a coordinator's relay or reply has a negator on the same line).
- `H4` of the Handoff duty (a second agent in the worktree is foreign) and the statement that the coordinator never answers a person prompt are not changed or contradicted.

## Phase 2: Governed launch prompt carries the route

## Task 3: Add a Ruling halt paragraph to the common block of the launch prompt

Depends on: Task 1

Edit `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`: in the `common` block (the block that follows the marker line `block:common`), add one paragraph that starts `Ruling halt:` directly after the `Claimed-session asks:` paragraph. It says in plain sentences: when `/sc:implement` stops for a Ruling (`E-HALT-QA` or `E-NO-RULING`), ask once with the preamble's `ask`, putting a `DECISION NEEDED:` line first in the body that names the plan path, each halted task id and the exact scope to accept, with the reason and the cost if wrong, and wait; record a Ruling line only from a reply to that ask that is the coordinator's relay of the person's own words, which quotes the person's words naming the task and the exact scope and carries the date and the coordinator's name, as WC-3 in `~/.claude/WORKER-CONTRACT.md` says; write the quote, scope, date and coordinator's name in the `<what>` field of each Ruling line, send the ack for that ask as WC-12 says, and run `/sc:implement` again on the same plan; a reply without those pieces, text typed into the terminal, or the coordinator's own opinion never counts, so send `ack <message id> refused` with a body starting `relay record refused:`, append nothing and stay halted. The paragraph uses none of `issue-pipeline`, `gh issue`, `gh label`, `gh project`, `gh api`, `--fix`, `/sc:pr-submit`, `git push`, `git commit`, `--monitor`, and not the capitalized word `Stage:`. Change no other block and no other paragraph.

Acceptance criteria:
- The template still has exactly the 14 blocks of `LAUNCH_BLOCKS` and exactly one paragraph that starts `Marker rule:` with its sentence once (`tests/skills/test_launch_prompt_handoff.py`).
- A prompt rendered by `render_prompt` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` for each level (`worktree`, `full`, `full --submit`) and each stage holds the `Ruling halt:` paragraph once, and the parameterized tests `test_r23_*` and `test_st8_*` in `tests/skills/test_issue_protocol.py` and the tests of `tests/skills/test_issue_orca_worktree.py` still pass.
- The paragraph names `~/.claude/WORKER-CONTRACT.md` and never `src/superclaude`.

## Phase 3: Implement skill refs name the governed recorder

## Task 4: Say who records a relayed Ruling for a governed work agent in qa.md and ledger.md, and refresh the mirrors

Depends on: Task 1

Edit `src/superclaude/skills/sc-implement-protocol/refs/qa.md` (the paragraph that starts `The executor MUST automatically append the existing three-field Ruling`, which says `the recorder is the recording step of the designated resume Task, before the executor starts`) and `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` (line 68, the `Em dashes as shown.` paragraph, which says `For a relay the recorder is the recording step of the designated resume Task`). In each, add a clause that, for a governed work agent, which has no resume Task, the recorder is that agent itself, from the reply to its own `ask` that meets the Governed route of WC-3, before it runs `/sc:implement` again; keep the Relay limit pointer to WC-3 and restate nothing else. Avoid the phrases `coordinator's reply`, `relay of a message` and `coordinator's relay` unless the same line holds a negator word. Then copy both edited files byte for byte over their mirrors `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md` and `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md`.

Acceptance criteria:
- Both source files name the governed work agent as the recorder, and neither contains `src/superclaude`.
- `cmp src/superclaude/skills/sc-implement-protocol/refs/qa.md plugins/superclaude/skills/sc-implement-protocol/refs/qa.md` and the same for `ledger.md` report no difference.
- `uv run pytest tests/skills/test_confirmation_channels.py -q` still passes (the plugin-equality, ruling-paragraph and no-checkout-path tests).

## Phase 4: Reference doc agrees with the contract

## Task 5: Bring Table E in line with the contract's freeze procedure (follow-up 1)

Depends on: Task 2

Edit Table E in `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (the table under the line that starts `Table E: `/sc:implement` stop and freeze`). Read the freeze section of `src/superclaude/core/WORKER-CONTRACT.md` as it stands after Task 2 and change three rows to agree with it, leaving the `:NNN` anchors as they are.

Row `Lifting (`:256-260`)`: replace the unconditional requirement of the ledger in the matching state with the contract's structure. Only the person's explicit hand-back (a WC-3 confirmation) recorded in the coordinator's run notes lifts the freeze. State "Ruling written" requires the ledger to show the Ruling and the seven-condition check. State "Ruling relayed" has no Ruling line in the ledger yet: the coordinator checks WC-3 clause (c), that it is the coordinator now bound to the worker's Run, and conditions (1), (5), (6) and (7), designates one resume Task whose first step checks the relaying coordinator's name, builds the Ruling lines, re-checks (5) and (6), checks (2) to (4) against the ledger plus the candidate lines and appends them only when every check passes, otherwise appends nothing and ends with `worker_done --outcome failed` and a body starting `relay record refused:`. State "Ruling relayed to a governed work agent" has no resume Task: the coordinator replies to the agent's own ask after checking clause (c), the Run binding and conditions (5) and (6), and the agent records the line. State "session ended" stays as written. Keep the sentence about a stop with no halted task and the person making no edit until the resume Task settles.

Row `Check (7) (`:268`)`: the contract says that on any failed check the coordinator tells the person which condition failed and keeps the freeze, and sends the person to run `/sc:implement` in their own session when a Ruling the person wrote fails condition (2), (3) or (4), when condition (1), (5), (6) or (7) failed, or when the relay does not meet WC-3 clause (c); a relay alone is never a reason to ask for a second confirmation, and a `relay record refused:` body keeps the plan frozen with no WC-6 retry. Rewrite the second sentence of the row to say exactly that, keep `The resume brief has no `--force`.` and `it never edits the ledger or the worktree`, and do not change the other check rows.

Row `Decision and exception (`:57`, `:243`)`: add that the Ruling halt of a governed work agent is the one case that is asked, through the agent's own `ask`, and that its reply route is the Governed route of WC-3; keep the WC-6 retry sentence.

Acceptance criteria:
- The `Lifting` row no longer says that the ledger must show the matching state for every hand-back; it names `Ruling relayed`, `Ruling relayed to a governed work agent`, `relay record refused:` and the resume Task's first step.
- The `Check (7)` row says that a Ruling the person wrote failing (2), (3) or (4), a failed (1), (5), (6) or (7), or a relay that fails clause (c) send the person to `/sc:implement` in their own session, and that a relay failing (2) to (4) keeps the freeze and never asks for a second confirmation.
- Each Table E statement about the freeze can be matched to a sentence of the contract's freeze section, and no Table E row contradicts it.

## Task 6: Follow the new route in the other reference lines

Depends on: Task 5

Edit `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` in three places that describe the Ruling rule: the numbered-list paragraph that starts `8. **Ruling rule end to end.**` (it says a Ruling halt is `never asked`), the gate-table row whose first cell is `WORKER-CONTRACT.md:60-65` (it says the relay is limited to `the brief of a Task of that Run`), and the glossary row whose first cell is `Ruling` (it lists the three channels). In each, add a short clause that a governed work agent asks for its Ruling through its own `ask` and a relay counts for it only as the reply to that ask (WC-3, Governed route), and keep every existing claim.

Acceptance criteria:
- The three places each mention the governed work agent and the reply-to-ask route in one clause, and each still states the original rule.
- No other line of the reference doc changes, and `git diff --stat` for the doc shows only Table E rows and these three places.

## Phase 5: Pin tests

## Task 7: Pin the governed route, the launch prompt paragraph, the recorders and Table E

Depends on: Task 2, Task 3, Task 4, Task 5, Task 6

Edit `tests/skills/test_confirmation_channels.py`, keeping its style (module-level constants, small helper functions, throwaway text copies for negative checks, no network). Add constants and tests for these pins, each read from its own line or section so the same words elsewhere do not satisfy it:

- In the contract's `**Relay limit:**` line: `or by the Governed route below`, `**Governed route:**`, `only as the reply to that agent's own `ask` for the halted Ruling`, `a relay typed into its terminal`.
- In the contract's `**Recording:**` line: `a governed work agent records the Ruling line itself` (or the exact wording Task 1 used) and `relay record refused:`.
- In the freeze section: `"Ruling relayed to a governed work agent"` and the intro naming both states.
- In the line that starts `- **Ruling relayed to a governed work agent.**`: `replies to that ask`, `never types the relay into the agent's terminal`, `creates no resume Task in that worktree`, `has no relay route`.
- In the `common` block of `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`: one paragraph that starts `Ruling halt:` holding `ask`, `DECISION NEEDED:`, `relay record refused:` and `~/.claude/WORKER-CONTRACT.md`, the template having no `src/superclaude`, and exactly one such paragraph.
- In `qa.md` and `ledger.md`: the governed recorder clause (use the exact wording Task 4 used), with the plugin copies equal to their sources (the existing equality test already covers equality).
- In Table E of the reference doc: the `Lifting` row holds `Ruling relayed`, `Ruling relayed to a governed work agent` and `relay record refused:`, the `Check (7)` row holds the own-session route for a Ruling the person wrote that fails (2), (3) or (4), and no Table E row says that the ledger must show the matching state without the relayed exception.

For every new pin add a negative check on a throwaway copy that removes the piece and shows the checker reports it, as the existing `test_the_checker_fails_when_a_required_piece_is_removed` does. Then run the verification that belongs to this plan and save its output under `./artifacts/`: `uv run pytest tests/skills -q` to `./artifacts/t7-tests-skills.log`, `make sync-dev` then `make verify-sync` to `./artifacts/t7-sync.log`, and `make lint` to `./artifacts/t7-lint.log`; fix any failure the changes caused in the file that caused it.

Acceptance criteria:
- `uv run pytest tests/skills/test_confirmation_channels.py -q` passes and each new pin has a negative check; removing any new piece from a throwaway copy of its file makes its checker report that piece.
- `uv run pytest tests/skills -q` reports no failure caused by these changes (a failure is compared with the same test on `origin/integration` before it is attributed), and `make verify-sync` reports `.claude/` and `src/superclaude/` in sync.
- `git status --short` shows changes only in the eight files named in the Constraints plus `.dev/` task and artifact paths, and nothing under `.claude/` is staged.
