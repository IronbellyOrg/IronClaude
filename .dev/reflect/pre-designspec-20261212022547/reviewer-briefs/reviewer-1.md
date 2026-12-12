# Reviewer brief 1 (analyzer lens, UC-1 pre-execution review)

## T1 card excerpt

Structural and risk slice of the Tier 1 reflection card (verbatim from reflection-card.yaml lines 29-47):

```yaml
    tag: grounded
  - id: F3
    claim: "INF-028 (source.md:160, the owner records the exact new sentences in the pull request and the PR states that governed issue-pipeline agents are out of the relay route and that no live run was observed) has no task. It is a pull-request step, not an edit, so no task in this plan can own it; the plan names the scope limit only in its Constraints (plan line 24)."
    citation: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md:160
    tag: grounded
  - id: F4
    claim: "Task 2's fourth edit leaves the placement of the settlement paragraph open ('If that paragraph reads badly ... place it at the end of item 4'), so two executors can place it differently; the words are fixed, the position is not."
    citation: .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md:77
    tag: inferred
  - id: F5
    claim: "The pin test's SCOPE constant is the text of WC-3 line 60 ('A confirmation of a Ruling ... naming the exact scope'), not the Scope bullet at line 61, so appending the Relay limit to line 61 cannot break it; line 61 already contains 'never-counts', so the relay-line negator test still passes after the append."
    citation: tests/skills/test_confirmation_channels.py:33
    tag: grounded

risks:
  - "Task 7 pins strings that only exist if Tasks 1 to 4 reproduce the design's wording exactly; a paraphrase in any of them fails a pin."
  - "Blast radius: WORKER-CONTRACT.md is read by tests/skills/test_confirmation_channels.py and tests/skills/test_worker_contract.py (pins at 549 to 552); the plan names both."
  - "The relay limit is a text rule; no mechanism authenticates the sender (stated in the plan's Task 1 text and in the design)."

```

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-12T02:22:07Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1078 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1078

### .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md:1-27

````markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261212-022207
version: "1"
priority: Medium
created_date: "2026-12-12"
---

# Close the remaining gaps of the owner's relay decision for a Ruling

Source: ./source.md
Goal: A worker that is halted for a Ruling records the Ruling line from the coordinator's relay of the person's own confirmation (the person's quoted words, the exact scope, the date and the coordinator's name in the `<what>` field), only from the coordinator that owns the worker, through one designated resume Task, and the pin test fails on any text that lets a file, silence, a generic go-ahead or another agent's own opinion count.

## Constraints

- Wording and test edits only. No hook, script, CLI or launch-guard change; WC-17 (the plan-approval line of the contract), the typed `--commit-tasks` flag and the "What never counts" bullet of WC-3 stay word for word.
- Edit only files under `src/superclaude/`, `docs/`, `tests/` and the three plugin mirror files named in the tasks; never edit or stage anything under `.claude/` (it is gitignored sync output) and never use `git add -f` there. After the edits `make sync-dev` and `make verify-sync` must pass.
- WC-3 in `src/superclaude/core/WORKER-CONTRACT.md` (lines 55 to 67) gets no new line: every WC-3 edit is made inside an existing line, so the more than thirty line citations of WC-3 in the architecture reference stay correct.
- The installed-path rule applies: no text added to `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` or `src/superclaude/skills/sc-implement-protocol/refs/qa.md` may name a `src/superclaude/` path; use `~/.claude/...` paths.
- No new text may contain the exact phrase "coordinator's relay" unless the same line also carries one of the words "never", "not acceptance", "is not" or "not count" (the existing test `test_no_rule_text_lets_a_coordinator_relay_count` scans for this).
- Scope: governed issue-pipeline work agents (no `Command:` brief) get no relay route; that is a follow-up, not part of this plan. No live run was observed.

## Phase 1: Contract wording

````

### .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md:28-86

````markdown
## Task 1: Edit WC-3 in the worker contract (clause (c), the Scope bullet, the Recording bullet)

Covers: REQ-1078001

File: `src/superclaude/core/WORKER-CONTRACT.md`. Three edits, each inside an existing line; no line is added or removed.

First edit, line 60 (the bullet that starts `**A person's confirmation (the single governing definition;`): at the end of clause (c), replace the tail `the relaying coordinator's name, the person's quoted words and the time.` with `the relaying coordinator's name, the person's quoted words and the date.` Clause (b), the dashboard clause, keeps `and the time`. Nothing else on the line changes, so the pinned prefix `(c) relay, a coordinator's relay of the person's own confirmation` survives.

Second edit, line 61 (the bullet that starts `**Scope (everywhere the person confirms):**`): keep the whole bullet and append, after its last sentence (`...stays as it is and is not replaced.`), a space and this text:

> **Relay limit:** for a Ruling, a relay counts only when it comes from the coordinator now bound to the Run the worker is bound to, only in the brief of a Task of that Run (a Ruling halt is never asked), and only when the person's quoted words name the task and the exact scope and the relay carries the date; a relay from a peer coordinator (WC-18), from a coordinator that no longer holds that Run, by any other route, or whose ownership cannot be resolved never counts, and a Ruling recorded earlier that was eligible stays valid. A WC-17 plan approval keeps its reply route. A coordinator creates a relay Task only when `run-current` shows it bound and the person's words reached its own chat; the worker's route check cannot tell two coordinators on one Run apart, and no mechanism authenticates the sender.

Third edit, line 64 (the bullet that starts `**Recording:**`): replace the fragment `naming the exact scope, the person's quoted words (chat), or for a relay the person's quoted words as relayed and the relaying coordinator's name, or the answer row id (dashboard) and the date,` with:

> naming the exact scope and the person's quoted words (chat); for a relay the person's quoted words as relayed, which name the task and what is accepted, the exact scope, the date and the relaying coordinator's name, all written into the `<what>` field of the Ruling line (a grant row or pass record keeps its existing format and carries the same relay evidence, and relay provenance applies only when an agent other than the coordinator records the row); or the answer row id (dashboard) and the date,

and append at the very end of that line, after `(decision D2 as amended 2026-11-17, extended to the dashboard channel by the owner on 2026-11-26).`, a space and this sentence:

> An `--unattended` run never writes a Ruling line itself.

Acceptance criteria:
- In `src/superclaude/core/WORKER-CONTRACT.md`, line 60 ends clause (c) with `the person's quoted words and the date.` while clause (b) still says `the time`, and `git diff -U0` for the file shows lines 55 to 67 changed in place with no line added or removed in that range.
- Line 61 carries the Relay limit text above, and a grep for `never counts` finds it; a relay from a peer coordinator, from a coordinator that no longer holds the Run, by any other route, or with unresolved ownership is stated as never counting, which keeps the worker from asking the owner to type into its own session only for a valid relay.
- Line 64 states that a relay record holds the person's quoted words, the exact scope, the date and the relaying coordinator's name in the `<what>` field of the Ruling line, says a grant row or pass record keeps its format, and ends with the unattended sentence word for word.
- The "What never counts" bullet (line 62), the Timing bullet (line 63), the "executor-invented approval" bullet (line 65) and WC-17 (line 67) are byte-identical to before.
- `uv run pytest tests/skills/test_worker_contract.py -q` still passes.

## Task 2: Edit the freeze procedure so a relayed Ruling is recorded by the designated resume Task

Covers: REQ-1078001

File: `src/superclaude/core/WORKER-CONTRACT.md`, section "After an `/sc:implement` stop (decision D2)" (starts near line 341). Four edits; the four strings pinned by `tests/skills/test_worker_contract.py` (`*Freeze.* A plan is frozen when`, `*Lifting the freeze.* The freeze lifts only when`, `dispatches only if all of the following hold`, `*Placement.* The resume Task starts in the halted worktree by selector`) must stay present. Item 1 (the freeze) is not edited.

First edit, the introduction of item 2 (line 349): replace `is recorded in the coordinator's run notes **and** the ledger shows the matching state:` with:

> is recorded in the coordinator's run notes. Except for "Ruling relayed" below, the ledger must show the matching state **as well**:

Second edit: insert a new sub-bullet between the sub-bullet `"Ruling written" requires the check in item 3 to pass.` and the sub-bullet `"session ended" ...`, with the same three-space indent as its neighbours:

> - "Ruling relayed" (a hand-back that is a relay under WC-3 clause (c); the ledger has no Ruling line yet). The coordinator first checks clause (c), that it is the coordinator now bound to the worker's Run, and conditions (1), (5), (6) and (7) of item 3. It quotes the relay word for word, with the explanation the person confirmed, in its run notes and in the resume brief, and designates exactly one resume Task, whose `Command:` line stays `/sc:implement` with no `--unattended` (`commands/implement.md` has no unattended section, so the two-copy preflight adds none); while that Task is unsettled no second recording or resume Task is dispatched. After the brief guard passes, the first step of the resume Task, before it runs its Command line, is to read the ledger and to check that the relaying coordinator's name is the coordinator that dispatched it, then to build one Ruling line for each halted task the contract names, with the person's quoted words, the exact scope, the date and the relaying coordinator's name in the `<what>` field and the reason and cost-if-wrong copied from the confirmed explanation; it then re-checks conditions (5) and (6), checks conditions (2) to (4) against the ledger plus those candidate lines, and appends the lines only when every check passes. An eligible Ruling already after the latest `halt` or `blocked` record for the same accepted scope is reused, not duplicated; a conflicting, malformed or ambiguous record, or a relay that does not name every halted task the contract names, appends nothing and leaves the task blocked. If any check fails, or ownership is unresolved, it appends nothing, runs no Command line and sends `worker_done --outcome failed` with a body starting `relay record refused:`. When every halted task the relay names is already `complete`, the recording step is skipped and the Command line runs. The resume Command line carries `--commit-tasks` only when the person's own typed go for it is recorded; a relayed Ruling never supplies it.

Third edit, the failure sentence of item 3 (line 354): replace `On any failure it tells the person which condition failed and sends them to run `/sc:implement` in their own session.` (the backticks around `/sc:implement` stay as in the file) with:

> On any failure it tells the person which condition failed and keeps the freeze; it sends them to run `/sc:implement` in their own session only when condition (1), (5), (6) or (7) failed or the relay does not meet WC-3 clause (c), and a relay alone is never a reason to ask for a second confirmation.

Fourth edit: after the line of condition (7) (`The resume brief has no --force.`), add a blank line and then a paragraph indented three spaces, the same way the paragraph after item 2's list is written:

> A `relay record refused:` body is not a brief-guard refusal: no WC-6 retry, the plan stays frozen, and the coordinator tells the person which check failed. After the designated Task settles, the coordinator reads the contract and the ledger and verifies the Ruling and the resulting continuation against the recorded hand-back; on a mismatch it admits no dependent result. The coordinator never edits the implement ledger of the frozen plan; the Ruling line it records under the Publish-order duty is unchanged.

If that paragraph reads badly directly under the condition list, place it at the end of item 4 (Placement) instead; the words stay.

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` contains the strings `"Ruling relayed"`, `first step of the resume Task`, `relay record refused:` and `never supplies it`, and the item 2 introduction no longer says that the ledger must always show the matching state.
- The coordinator never writes the Ruling line and never edits the implement ledger of the frozen plan in the new text; the designated resume Task records the line as its first step, builds it from the person's quoted words, exact scope, date and the relaying coordinator's name in the `<what>` field, and appends nothing and sends `worker_done --outcome failed` when any check fails, so a worker that is halted for a Ruling no longer needs the owner to type into its own session when the relay is valid.
- The item 3 failure sentence keeps the freeze and sends the person to their own session only for conditions (1), (5), (6) or (7) or a relay that does not meet clause (c).
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, so the four pinned freeze strings are intact, and `git diff` shows no change to items 1 and 4 of the section.

## Phase 2: Skill references and routing guide

````

### .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md:87-143

````markdown
## Task 3: Edit the implement skill's ledger reference and refresh its plugin copy

Covers: REQ-1078001

File: `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`, then copy it to `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md`.

First edit, line 68 (the paragraph after the Ruling line template): replace the sentence `The `<what>` field carries the provenance: the user's quoted chat words, the dashboard answer row id, or for a relay the person's words as relayed and the relaying coordinator's name.` with:

> The `<what>` field carries the provenance: the user's quoted chat words, the dashboard answer row id, or for a relay the person's words as relayed (naming the task and what is accepted), the exact scope, the date and the relaying coordinator's name. Which relay counts, and by which route, is the Relay limit of WC-3 and is not restated here. For a relay the recorder is the recording step of the designated resume Task (`~/.claude/WORKER-CONTRACT.md`, After an `/sc:implement` stop), before the executor starts.

Keep the rest of the line (the sentence that says a coordinator's own word, or a relay that does not quote the person's words and name the exact scope, is never the provenance) unchanged.

Second edit, the example block near line 205 to 209: change the introduction `(the person's words as relayed and the relaying coordinator are the provenance)` to `(the person's words as relayed, the date and the relaying coordinator are the provenance)`, and replace the example line (the one that starts `T2: Ruling: accept T2 missing pagination; user confirmed through a relay by COORD-ProjectName,`) with this single line, em dashes as shown:

```
T2: Ruling: accept T2 missing pagination; user confirmed through a relay by COORD-ProjectName on 2026-12-08, who quoted the person's words "yes, accept T2 as explained" — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated
```

Third step: copy the edited file over `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md` with `cp` so the two files are byte-identical (the plugin copy is generated, never hand edited).

Acceptance criteria:
- `ledger.md` line 68 says a relay record holds the person's words as relayed, the exact scope, the date and the relaying coordinator's name in `<what>`, points to the Relay limit of WC-3 without restating it, and names the recorder as the recording step of the designated resume Task; the worker records the Ruling from a relay through that step.
- The relay example carries the date `2026-12-08` and the task id `T2` inside the quoted words and matches the Ruling regex `^T([0-9A-Za-z.-]+): Ruling: .+ — .+ — .+$` (three non-empty fields, two ` — ` separators).
- `cmp src/superclaude/skills/sc-implement-protocol/refs/ledger.md plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md` prints nothing, and `grep -n 'src/superclaude' src/superclaude/skills/sc-implement-protocol/refs/ledger.md` prints nothing.
- `uv run pytest tests/skills/test_implement_severity_static.py tests/skills/test_implement_commit_rules.py tests/skills/test_confirmation_channels.py -q` passes.

## Task 4: Edit the implement skill's QA reference and refresh its plugin copy

Covers: REQ-1078001

File: `src/superclaude/skills/sc-implement-protocol/refs/qa.md`, then copy it to `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md`. Only the recording paragraph (line 256, the paragraph that starts `The executor MUST automatically append the existing three-field Ruling`) changes; the paragraph above it (line 254, which starts `A Ruling counts only when it is eligible`) is byte-pinned to the plugin copy by a test and is not touched.

In line 256, replace the fragment `or for a relay quoting the person's words as relayed and naming the relaying coordinator, in `<what>`` with:

> or for a relay quoting the person's words as relayed (naming the task and what is accepted) and giving the exact scope, the date and the relaying coordinator's name, in `<what>`

and add, directly after the sentence ending `using the reason and cost already explained.`, this sentence:

> For a relay, the Relay limit of WC-3 applies and the recorder is the recording step of the designated resume Task, before the executor starts.

Then copy the edited file over `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md` with `cp`.

Acceptance criteria:
- `qa.md` line 256 says a relay record holds the person's words as relayed, the exact scope, the date and the relaying coordinator's name in `<what>`, and names the recorder as the recording step of the designated resume Task, so the worker records the Ruling from a relay.
- Line 254 is byte-identical to before, and the three existing never-counts statements of that paragraph (silence, a generic request to continue, another agent's message) are still present.
- `cmp src/superclaude/skills/sc-implement-protocol/refs/qa.md plugins/superclaude/skills/sc-implement-protocol/refs/qa.md` prints nothing, and `grep -n 'src/superclaude' src/superclaude/skills/sc-implement-protocol/refs/qa.md` prints nothing.
- `uv run pytest tests/skills/test_implement_severity_static.py tests/skills/test_confirmation_channels.py -q` passes.

## Task 5: Add the date to the routing guide line and refresh its plugin copy

File: `src/superclaude/core/HOW-WE-WORK.md`, line 114 (the bullet that starts `**If a step still fails its check after the automatic retries`). Replace `by a coordinator's relay of your lead's own words that names the exact step,` with `by a coordinator's relay of your lead's own words that names the exact step and the date,`. Nothing else on the line changes. Then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` with `cp` (the project rule: the routing guide and that plugin copy stay identical; the level table that is copied into `src/superclaude/core/CLAUDE.md` is not touched by this edit).

Acceptance criteria:
- Line 114 of `src/superclaude/core/HOW-WE-WORK.md` reads `names the exact step and the date,` and the rest of the bullet is unchanged.
- `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` prints nothing.
- `uv run pytest tests/core/test_how_we_work_routing_table.py tests/commands/test_routing_plugin_parity.py tests/cli/test_how_we_work_install.py tests/skills/test_sc_recommend_routing_contract.py -q` passes.

````

### .dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md:144-183

````markdown
## Phase 3: Architecture reference

## Task 6: Update three lines of the architecture reference

File: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`. Three edits, each inside an existing line; no line is added or removed, so every citation of this document's line numbers stays valid.

- Line 719 (item 7, "Human rulings"): replace `D2 (only the person gives a Ruling)` with `D2 (only the person gives a Ruling, through one of the three channels of WC-3)`.
- Line 725 (the table row for `WORKER-CONTRACT.md:60-65`): after `(no release gate)` insert `, limited to the coordinator now bound to the worker's Run, in the brief of a Task of that Run, with the person's quoted words, the exact scope and the date`.
- Line 888 (the table row "Decision and exception"): replace `Only the person gives a Ruling (D2);` with `Only the person gives a Ruling (D2), through one of the three channels of WC-3 (chat, dashboard, relay);`.

Line 720 (`Nothing checks who wrote the line`) stays true and is not edited.

Acceptance criteria:
- The three lines carry the new wording, and `git diff --stat` shows only changed lines (no added or removed line count difference) for this file.
- Line 720 and every other line of the file are unchanged.

## Phase 4: Pin test

## Task 7: Extend the pin test to cover the date, the Relay limit, the freeze states and the mirrors

Covers: REQ-1078001

Depends on: Task 1, Task 2, Task 3, Task 4

File: `tests/skills/test_confirmation_channels.py` (read it fully before editing; constants and helpers: `CHANNELS` (line 22), `SCOPE`, `RELAY_QUOTES`, `NO_RELAY_GATE`, `NEVER_COUNTS`, `TIMING`, `RULING_REGEX`, `RELAY`, `NEGATORS`, `CLAUSE_C_DEFINITION`, `missing_from_contract(text)`, `_contract()`, `_ruling_paragraph(path)`; tests `test_the_checker_fails_when_a_required_piece_is_removed`, `test_no_rule_text_lets_a_coordinator_relay_count`, `test_ledger_ruling_regex_matches_the_chat_and_the_dashboard_example`). Make these changes, keeping every existing assertion and every existing negative case (a file, silence, a generic go-ahead and another agent's own opinion still fail the check):

- `CHANNELS[2]`: change only its final words from `the person's quoted words and the time` to `the person's quoted words and the date`; `CLAUSE_C_DEFINITION` (a prefix) stays.
- Add a tuple `RELAY_LIMIT` with these pieces: `the coordinator now bound to the Run the worker is bound to`, `only in the brief of a Task of that Run`, `a peer coordinator (WC-18)`, `never counts`, `A WC-17 plan approval keeps its reply route.`, `no mechanism authenticates the sender`. Add a tuple `FREEZE_RELAY` with: `"Ruling relayed"`, `first step of the resume Task`, `relay record refused:`, `never supplies it`, ``An `--unattended` run never writes a Ruling line itself.``. Make `missing_from_contract` report any piece of either tuple that the contract text lacks, and extend `test_the_checker_fails_when_a_required_piece_is_removed` with a removal case for each new piece (a throwaway copy of the contract text without the piece is reported as missing it).
- Add a constant `RELAY_RECORD = "the exact scope, the date and the relaying coordinator's name"` and a test that the contract (the Recording bullet), `ledger.md` and `qa.md` each contain it, with a removal case showing a copy without `the date` is reported.
- Add a test that the relay example in `ledger.md` (the line that starts `T2: Ruling:` and contains the word `relay`) matches `RULING_REGEX`, contains an ISO date matching `\d{4}-\d{2}-\d{2}`, and has `T2` inside the quoted words.
- Add a test that `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md` and `.../qa.md` equal their sources under `src/superclaude/skills/sc-implement-protocol/refs/` in full (today only the Ruling paragraph of `qa.md` is compared).
- Keep the ban on the text `src/superclaude` in `qa.md` and add the same ban for `ledger.md`.
- Update the module docstring to mention the Relay limit and the date.

Acceptance criteria:
- `uv run pytest tests/skills/test_confirmation_channels.py -q` passes against the edited contract, `ledger.md` and `qa.md`, and the new pieces are all pinned.
- A throwaway copy of the contract text without any single new piece (for example without `relay record refused:`, or without `a peer coordinator (WC-18)`) is reported by `missing_from_contract`, so the test fails if the Relay limit, the date, the "Ruling relayed" state, the first-step recorder sentence, the refusal prefix or the unattended sentence is dropped.
- The test still fails on text that counts a file, silence, a generic go-ahead or another agent's own opinion as the person's confirmation (the existing negative cases are kept and still pass).
- `uv run pytest tests/skills/test_confirmation_channels.py tests/skills/test_worker_contract.py tests/skills/test_implement_severity_static.py -q` passes, and `make sync-dev` followed by `make verify-sync` passes with no change staged under `.claude/`.

````

### src/superclaude/core/WORKER-CONTRACT.md:55-67

````markdown
- **WC-3. Questions go to the coordinator, not to a local prompt.** The brief fixes the policy for a blocked gate; under `ask the coordinator` the worker applies the eligibility test below and makes no other choice.
  - With the brief line `On a blocked gate: report blocked` (the default when the brief says nothing), the worker lets the command write its blocked contract and sends `worker_done --outcome failed`.
  - With `On a blocked gate: ask the coordinator`, at a gate that fires before the command has written any output except its blocked contract and whose answer fits an existing argument or flag (any other gate is reported blocked as under the default), the worker session asks with the preamble's `ask` command, waits, then re-invokes the command in the same session with the answer as the command's argument or flag and the same report directory; the second run's contract replaces the blocked one whole.
  - The worker asks at most once per Task: if the re-invoked run blocks again, at the same gate or another, it does not ask again, keeps that second blocked contract and sends `worker_done --outcome failed`, and the coordinator continues with a new Task (WC-6).
  - A Ruling halt is never asked: an `/sc:implement` halt for a Ruling (`E-HALT-QA`, `E-NO-RULING`) is reported blocked whatever the policy line says, because a coordinator's own reply is "another agent's message", which is not acceptance, while the coordinator's relay of the person's confirmation under clause (c) of the definition below is (`~/.claude/skills/sc-implement-protocol/refs/qa.md`, Halt table). The person gives the Ruling in chat, in their own session or in the coordinator's session (the coordinator then relays it, as clause (c) says, to the agent that records it), or through the dashboard (see the definition below), and the agent in that session records the Ruling line from that confirmation (decision D2, amended 2026-11-17 by the owner: the person is never required to write a Ruling line into a file).
    - **A person's confirmation (the single governing definition; the owner's words are "a chat message OR dashboard response counts and nothing else", extended by the owner on 2026-12-08 with the words "Coordinators relaying confirmations from their chat sessions from the user specific to what needs confirmed also counts").** A confirmation of a Ruling, a grant row or a pass record counts only when it is one of these three channels, naming the exact scope: (a) chat, the person's own chat message in the current conversation; (b) dashboard, a dashboard response, meaning an answer row created through the dashboard under that person's authenticated login, for the question id whose text names the exact scope, recorded with the channel (dashboard), the person id, the question id and the time; (c) relay, a coordinator's relay of the person's own confirmation from the coordinator's own chat session, which quotes the person's words and names the exact scope, recorded with the channel (relay), the relaying coordinator's name, the person's quoted words and the time.
    - **Scope (everywhere the person confirms):** wherever this contract, a command or a skill asks for the person's go, approval, hand-back or confirmation (a Ruling, a grant row, a pass record, an issue plan approval, a push, a hand-back), a dashboard response counts as much as a chat message, and so does a coordinator's relay that meets clause (c), under the same exact-scope and never-counts rules and the same timing. An existing evidence path that is not a chat message (the GitHub approval evidence of an issue plan, WC-17) stays as it is and is not replaced.
    - **What never counts:** another agent's message; a coordinator's own word, inference or summary; a relay that does not quote the person's words or is not specific to the exact scope; any file; silence; a generic go-ahead; an answer to a different question or a different scope; a row written by an agent's login; a row that the person's own login did not create.
    - **Timing:** clause (b) alone takes effect only when the dashboard answer path is released (the release 1.8 gates pass); until then clauses (a) and (c) count, and clause (c) has no release gate.
    - **Recording:** the agent in the session that holds the confirmation records the Ruling line, grant row or pass record from it, naming the exact scope, the person's quoted words (chat), or for a relay the person's quoted words as relayed and the relaying coordinator's name, or the answer row id (dashboard) and the date, and the person is never asked to write a file (decision D2 as amended 2026-11-17, extended to the dashboard channel by the owner on 2026-11-26).
    - A Ruling line, grant row or pass record that the coordinator or a worker records without one of these three channels for that exact scope is "executor-invented approval".
  - On an `ask` timeout the worker resumes the same message ID and never creates a duplicate. No heartbeat is sent while blocked in `ask`. An answer that arrives after the worker has settled is carried by a new Task (WC-6). When `ask` returns, the worker sends one heartbeat at once. When the answer arrives, the worker sends the WC-12 ack for that message ID at the first legal opportunity, before re-invoking the command.
- **WC-17. Plan approval is the reply to the worker's own ask.** A brief that carries the `Plan approval:` line makes this a different, intended wait from a WC-3 gate ask: it does not use up WC-3's one ask per Task. After writing the plan, the worker, in this order: (1) runs `superclaude issue-pipeline plan-hash <report-dir> <plan file names>`; (2) asks once with the plan path, the file list and the plan hash; (3) waits, resuming the same message ID on a timeout as WC-3 says; (4) runs `superclaude issue-pipeline check-approval <report-dir> <plan file names> --issue <N> --line <the reply text>` on the reply (`<N>` is the issue number in the brief's `Report directory` line; `--issue` makes an approval for another issue with the same plan hash refuse); (5) sends `ack <message_id> applied` or `ack <message_id> refused` (WC-12); (6) continues only on `applied`. The worker's `ask` and `send` commands carry no `--to`: Orca's default is the owning Run mailbox, the worker's own coordinator, and the launch-level guard blocks any `--to` from a bound worker. The worker never treats a bare `approved`, or any text that is not the reply to its own ask, as approval. The approval the coordinator carries in that reply is the GitHub evidence the issue-pipeline rules accept or, once the dashboard answer path is released, the person's dashboard response, or the coordinator's relay of the person's approval, each as WC-3 defines it; the coordinator's own word is never the approval. A mismatch is refused and reported, not retried silently: the worker sends the refused ack, does not continue, and states the refusal word in its `worker_done` body. WC-17 governs only a worker's own ask and its `check-approval` reply; the coordinator's own /sc:implement <plan> instruction after a plan passed review on disk (standing order O1) is a different step that needs no ask, no `check-approval` and no reply, and a failed or missing review stays with the person.
````

### src/superclaude/core/WORKER-CONTRACT.md:341-362

````markdown
### After an `/sc:implement` stop (decision D2)

1. *Freeze.* A plan is frozen when its latest implement contract is `blocked`, or `failed` with any STOP code other than `E-RESUME-NEEDED`. It is also frozen when the ledger's first non-complete task has `halt` or `blocked` as its last record with no eligible Ruling after it. While a plan is frozen:
   - The coordinator shows the person the contract and the full halt text, and dispatches no Task for that plan.
   - No Task that writes outside its own report directory is dispatched into the halted worktree.
   - No one runs a git command there that changes HEAD, the index or the working tree. The halted worktree is not merged or removed.

   `E-RESUME-NEEDED` alone may be re-run by the coordinator without the person, as the same command in the same worktree, and only when the ledger shows no freeze.
2. *Lifting the freeze.* The freeze lifts only when the person's explicit hand-back (a confirmation as WC-3 defines it) is recorded in the coordinator's run notes **and** the ledger shows the matching state:
   - "Ruling written" requires the check in item 3 to pass.
   - "session ended" (after the person ran `/sc:implement` in their own session) requires the halted task to be `complete` and the ledger's last line to parse. The drift baseline is then re-recorded.

   After a stop with no halted task (for example `E-ARCHIVE-BLOCKED`), only the person's recorded instruction lifts it. After the hand-back the person makes no further edit in that worktree until the resume Task settles.
3. *Check before a resume Task after "Ruling written".* The coordinator reads the ledger and the worktree, never edits either, and dispatches only if all of the following hold. On any failure it tells the person which condition failed and sends them to run `/sc:implement` in their own session.
   - (1) The worker has settled (WC-6).
   - (2) After the later of the halted task's latest `halt` and latest `blocked` record, the only new lines are one Ruling line per halted task named in the contract. Each line has that task's id, ends in `\n` with no `\r`, and matches the Ruling line regex in `~/.claude/skills/sc-implement-protocol/refs/ledger.md`.
   - (3) No field is blank, whitespace-only, punctuation-only or an angle-bracket placeholder, and the line has exactly two ` — ` separators.
   - (4) The line is eligible under either clause of the Ruling eligibility rule in `~/.claude/skills/sc-implement-protocol/refs/retry.md`.
   - (5) No `halt` after the task's latest `start` has `reason=dispute`; and the latest `halt` reason is not `no-evidence`, `no-snapshot` or `head-moved`.
   - (6) `HEAD` equals `<retries>/T<id>/q0-head`, and the paths in the `files=` field of the latest `blocked` line are unchanged against the tree its review graded. A missing `q0-head` or graded tree fails this condition.
   - (7) The resume brief has no `--force`.
4. *Placement.* The resume Task starts in the halted worktree by selector (`worker-start --worktree path:<absolute worktree path>`), never in a new or child worktree. When the person runs `/sc:implement` themselves, they run it from that same worktree with the same absolute plan path.
````

### src/superclaude/skills/sc-implement-protocol/refs/ledger.md:64-71

````markdown
```
T<id>: Ruling: <what> — <why> — <cost-if-wrong>
```

Em dashes as shown. Three non-empty fields. On a clear confirmation by the user through a chat message, a dashboard response or a coordinator's specific relay (the three channels `~/.claude/WORKER-CONTRACT.md` defines in WC-3; the dashboard channel applies only once the dashboard answer path is released, and the relay has no release gate) the executor MUST automatically append this line; the confirmation gate is the Halt table in `refs/qa.md`. The `<what>` field carries the provenance: the user's quoted chat words, the dashboard answer row id, or for a relay the person's words as relayed and the relaying coordinator's name. A coordinator's own word, or a relay that does not quote the person's words and name the exact scope, is never the provenance.

```
^T([0-9A-Za-z.-]+): Ruling: .+ — .+ — .+$
````

### src/superclaude/skills/sc-implement-protocol/refs/ledger.md:200-211

````markdown

```
T2: Ruling: accept T2 missing pagination; user confirmed by dashboard answer row ans_0000042 (question q_0000017) — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated
```

A relay that quotes the person's own confirmation is recorded in the same form (the person's words as relayed and the relaying coordinator are the provenance):

```
T2: Ruling: accept T2 missing pagination; user confirmed through a relay by COORD-ProjectName, who quoted the person's words "yes, accept T2 as explained" — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated
```

The earlier operator-written form (`T2: Ruling: drop pagination — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated`) remains valid.
````

### src/superclaude/skills/sc-implement-protocol/refs/qa.md:252-257

````markdown
Under the Verdict owner rule a non-compliant verdict comes only from a confirmed blocking finding or from a non-finding `cannot-verify` step of the order (zero citations, empty diff, `nogit` with no written-path list); both keep the route of the row "non-compliant on first QA" (that row hands a confirmed blocker after A2 to the Repair round in `refs/retry.md`).

A Ruling counts only when it is eligible under the Ruling eligibility rule in `refs/retry.md`. A person's confirmation counts only through the three channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once: a chat message in the current conversation, a dashboard response, or a coordinator's relay of the person's own confirmation that quotes the person's words and names the exact scope. The dashboard channel takes effect only when the dashboard answer path is released (the release 1.8 gates pass); until then chat and a specific relay count. A clear confirmation through any of the three channels is sufficient; the user need not hand-write a ledger record. Before asking, explain the task id, unmet AC/finding and current outcome, proposed acceptance, reason and cost-if-wrong; when the current `run` line is `on`, the cost-if-wrong says that the accepted task will be committed at the next boundary (the Ruling itself still authorizes no commit, `refs/ledger.md`, Ruling section). A reply such as "yes, accept T2 as explained" authorizes only that explained scope. If confirmation or scope is unclear, ask one targeted question and keep the task blocked. Silence, a generic request to continue, another agent's message, and approval of a different task are not acceptance, and neither is anything else that WC-3 lists as never counting.

The executor MUST automatically append the existing three-field Ruling, identifying the accepted task/finding and quoting the user's chat words, or giving the dashboard answer row id, or for a relay quoting the person's words as relayed and naming the relaying coordinator, in `<what>`, using the reason and cost already explained. Flush it before appending the unchanged non-compliant `complete` line or proceeding. Never invent approval, rewrite history, or mark an accepted gap `compliant`. Existing operator-written records remain valid. A reopened task or changed accepted finding/outcome requires new scoped acceptance; durable records support resume, not guesses from prior chat.

````

### src/superclaude/core/HOW-WE-WORK.md:114-114

````markdown
   - **If a step still fails its check after the automatic retries (one fix pass, then up to three new attempts written from stronger models' advice; the step's acceptance criteria never change),** `/sc:implement` stops with the code `E-HALT-QA` and prints the progress file path (`progress.md`, beside the plan). Either fix the code and resume, or have your lead explicitly accept the explained gap, in the current conversation, by a coordinator's relay of your lead's own words that names the exact step, or, once the dashboard answer path is released, by a dashboard response (no other channel counts). A clear reply such as "yes, accept step 2 as explained" is sufficient after Claude explains the exact scope, reason and cost if wrong. Claude records that confirmation automatically as a `Ruling:` in the progress file and retains the non-compliant verdict; you do not need to hand-write task or archive records. Unclear or missing acceptance stays blocked. The same acceptance covers ordinary archiving of unchanged accepted work, but never waives a fresh independent final review or authorizes commit, PR, merge or release. Existing manually written records remain valid. If it stops with `E-RESUME-NEEDED`, something outside the step failed (for example the reviewer crashed): run the same command again, and do not add a ruling. (The installed rule: `~/.claude/skills/sc-implement-protocol/refs/ledger.md`.) Do not edit the plan after the first step starts; the tool stops with `E-PLAN-CHANGED`.
````

### tests/skills/test_confirmation_channels.py:22-93

````python
CHANNELS = (
    "(a) chat, the person's own chat message in the current conversation",
    "(b) dashboard, a dashboard response, meaning an answer row created through the "
    "dashboard under that person's authenticated login, for the question id whose "
    "text names the exact scope, recorded with the channel (dashboard), the person "
    "id, the question id and the time",
    "(c) relay, a coordinator's relay of the person's own confirmation from the "
    "coordinator's own chat session, which quotes the person's words and names the "
    "exact scope, recorded with the channel (relay), the relaying coordinator's name, "
    "the person's quoted words and the time",
)
SCOPE = (
    "A confirmation of a Ruling, a grant row or a pass record counts only when it "
    "is one of these three channels, naming the exact scope"
)
RELAY_QUOTES = "which quotes the person's words and names the exact scope"
NO_RELAY_GATE = "clause (c) has no release gate"
NEVER_COUNTS = (
    "another agent's message",
    "a coordinator's own word, inference or summary",
    "a relay that does not quote the person's words or is not specific to the exact scope",
    "any file",
    "silence",
    "a generic go-ahead",
    "an answer to a different question or a different scope",
    "a row written by an agent's login",
    "a row that the person's own login did not create",
)
TIMING = (
    "clause (b) alone takes effect only when the dashboard answer path is released "
    "(the release 1.8 gates pass); until then clauses (a) and (c) count"
)
RULING_REGEX = re.compile(r"^T([0-9A-Za-z.-]+): Ruling: .+ — .+ — .+$")
# a line that names a relay or a coordinator's reply must say it does not count
RELAY = re.compile(r"coordinator's reply|relay of a message|coordinator's relay")
NEGATORS = ("never", "not acceptance", "is not", "not count")
# the one line that defines clause (c) is exempt from the negator rule: it is the
# definition of the relay that does count
CLAUSE_C_DEFINITION = (
    "(c) relay, a coordinator's relay of the person's own confirmation"
)


def _never_counts_line(text: str) -> str:
    """The one line of the definition that lists what never counts."""
    for line in text.splitlines():
        if "**What never counts:**" in line:
            return line
    return ""


def missing_from_contract(text: str) -> list:
    """Return what the contract text lacks of the single definition."""
    gaps = [c for c in CHANNELS if c not in text]
    if SCOPE not in text:  # a chat confirmation must name the exact scope
        gaps.append(SCOPE)
    never_line = _never_counts_line(text)
    gaps += [n for n in NEVER_COUNTS if n not in never_line]
    if TIMING not in text:
        gaps.append(TIMING)
    for phrase in (RELAY_QUOTES, NO_RELAY_GATE):
        if phrase not in text:
            gaps.append(phrase)
    for phrase in ('"executor-invented approval"', "another agent's message"):
        if phrase not in text:
            gaps.append(phrase)
    return gaps


def _contract() -> str:
    return _CONTRACT.read_text(encoding="utf-8")

````

### tests/skills/test_confirmation_channels.py:158-174

````python
def test_the_checker_fails_when_a_required_piece_is_removed():
    # throwaway copies of the text; the repository file is never touched
    text = _contract()
    assert TIMING in text
    assert missing_from_contract(text.replace(TIMING, "")) == [TIMING]
    assert SCOPE in text
    unscoped = text.replace(", naming the exact scope: (a) chat", ": (a) chat")
    assert unscoped != text
    assert SCOPE in missing_from_contract(unscoped)
    line = _never_counts_line(text)
    assert line
    for item in NEVER_COUNTS:
        # remove the item from the list line only; the same words elsewhere stay
        gaps = missing_from_contract(text.replace(line, line.replace(item, "x")))
        assert item in gaps, item


````

### tests/skills/test_confirmation_channels.py:240-258

````python
def test_no_rule_text_lets_a_coordinator_relay_count():
    for path in (_CONTRACT, _QA, _LEDGER):
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if CLAUSE_C_DEFINITION in line:
                continue  # the one line that defines the relay that does count
            if RELAY.search(line):
                assert any(neg in line for neg in NEGATORS), (
                    f"{path.name}:{n}: {line[:120]}"
                )


def test_ledger_ruling_regex_matches_the_chat_and_the_dashboard_example():
    ledger = _LEDGER.read_text(encoding="utf-8")
    assert "^T([0-9A-Za-z.-]+): Ruling: .+ — .+ — .+$" in ledger
    examples = [x for x in ledger.splitlines() if x.startswith("T2: Ruling:")]
    chat = [x for x in examples if "user confirmed in current conversation" in x]
    dash = [x for x in examples if "dashboard answer row" in x]
    assert chat and dash
    assert all(RULING_REGEX.match(x) for x in chat + dash)

````

### tests/skills/test_worker_contract.py:546-554

````python
    "implement-stop": (
        None,
        [
            "*Freeze.* A plan is frozen when",
            "*Lifting the freeze.* The freeze lifts only when",
            "dispatches only if all of the following hold",
            "*Placement.* The resume Task starts in the halted worktree by selector",
        ],
    ),
````


## Coverage slice

| Requirement / Task | Source | Spec line | Matched tasks | Method |
|---|---|---|---|---|
| REQ-1  | parsed | source.md:14 | [] | none |
| REQ-14  | parsed | source.md:14 | [] | none |
| REQ-1078001  | parsed | source.md:164 | [1, 2, 3, 4, 7] | exact |
| INF-001 E1 | inferred | source.md:31 | [1] | containment |
| INF-002 E2 | inferred | source.md:35 | [1] | containment |
| INF-003 E3 | inferred | source.md:39 | [1] | containment |
| INF-004 E4 | inferred | source.md:47 | [2] | containment |
| INF-005 E5 | inferred | source.md:55 | [2] | containment |
| INF-006 E6 | inferred | source.md:57 | [2] | containment |
| INF-007 E7 | inferred | source.md:63 | [2] | containment |
| INF-008 L1 | inferred | source.md:69 | [3] | containment |
| INF-009 L2 | inferred | source.md:75 | [3] | containment |
| INF-010 Q1 | inferred | source.md:85 | [4] | containment |
| INF-011 mirrors | inferred | source.md:97 | [] | none |
| INF-012 H1 | inferred | source.md:101 | [5] | containment |
| INF-013 A1 | inferred | source.md:105 | [6] | containment |
| INF-014 A2 | inferred | source.md:106 | [6] | containment |
| INF-015 A3 | inferred | source.md:107 | [6] | containment |
| INF-023 keep-worker-contract-pins | inferred | source.md:122 | [2] | containment |
| INF-025 verify2 | inferred | source.md:154 | [] | none |
| INF-028 pr-notes | inferred | source.md:160 | [] | none |
