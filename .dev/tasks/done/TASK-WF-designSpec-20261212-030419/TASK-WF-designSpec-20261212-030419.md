---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261212-030419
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

## Task 1: Edit WC-3 in the worker contract (clause (c), the Scope bullet, the Recording bullet)

Covers: REQ-1078001

Files: `src/superclaude/core/WORKER-CONTRACT.md` (three edits, each inside an existing line; no line is added or removed) and `tests/skills/test_confirmation_channels.py` (a fourth edit).

First edit, line 60 (the bullet that starts `**A person's confirmation (the single governing definition;`): at the end of clause (c), replace the tail `the relaying coordinator's name, the person's quoted words and the time.` with `the relaying coordinator's name, the person's quoted words and the date.` Clause (b), the dashboard clause, keeps `and the time`. Nothing else on the line changes, so the pinned prefix `(c) relay, a coordinator's relay of the person's own confirmation` survives.

Second edit, line 61 (the bullet that starts `**Scope (everywhere the person confirms):**`): keep the whole bullet and append, after its last sentence (`...stays as it is and is not replaced.`), a space and this text:

> **Relay limit:** for a Ruling, a relay counts only when it comes from the coordinator now bound to the Run the worker is bound to, only in the brief of a Task of that Run (a Ruling halt is never asked), and only when the person's quoted words name the task and the exact scope and the relay carries the date; a relay from a peer coordinator (WC-18), from a coordinator that no longer holds that Run, by any other route, or whose ownership cannot be resolved never counts, and a Ruling recorded earlier that was eligible stays valid. A WC-17 plan approval keeps its reply route. A coordinator creates a relay Task only when `run-current` shows it bound and the person's words reached its own chat; the worker's route check cannot tell two coordinators on one Run apart, and no mechanism authenticates the sender.

Third edit, line 64 (the bullet that starts `**Recording:**`): replace the fragment `naming the exact scope, the person's quoted words (chat), or for a relay the person's quoted words as relayed and the relaying coordinator's name, or the answer row id (dashboard) and the date,` with:

> naming the exact scope and the person's quoted words (chat); for a relay the person's quoted words as relayed, which name the task and what is accepted, the exact scope, the date and the relaying coordinator's name, all written into the `<what>` field of the Ruling line (a grant row or pass record keeps its existing format and carries the same relay evidence, and relay provenance applies only when an agent other than the coordinator records the row); or the answer row id (dashboard) and the date,

and append at the very end of that line, after `(decision D2 as amended 2026-11-17, extended to the dashboard channel by the owner on 2026-11-26).`, a space and this sentence:

> An `--unattended` run never writes a Ruling line itself.

Fourth edit, in `tests/skills/test_confirmation_channels.py` (M1, moved here from Task 7 so the pin agrees with the clause (c) edit before Tasks 3 and 4 run it): in `CHANNELS[2]` change only its final words from `the person's quoted words and the time` to `the person's quoted words and the date`; `CLAUSE_C_DEFINITION`, a prefix, stays.

Acceptance criteria:
- In `src/superclaude/core/WORKER-CONTRACT.md`, line 60 ends clause (c) with `the person's quoted words and the date.` while clause (b) still says `the time`, and `git diff -U0` for the file shows lines 55 to 67 changed in place with no line added or removed in that range.
- Line 61 carries the Relay limit text above, and a grep for `never counts` finds it; a relay from a peer coordinator, from a coordinator that no longer holds the Run, by any other route, or with unresolved ownership is stated as never counting, which keeps the worker from asking the owner to type into its own session only for a valid relay.
- Line 64 states that a relay record holds the person's quoted words, the exact scope, the date and the relaying coordinator's name in the `<what>` field of the Ruling line, says a grant row or pass record keeps its format, and ends with the unattended sentence word for word.
- The "What never counts" bullet (line 62), the Timing bullet (line 63), the "executor-invented approval" bullet (line 65) and WC-17 (line 67) are byte-identical to before.
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_confirmation_channels.py -q` still passes.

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

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` contains the strings `"Ruling relayed"`, `first step of the resume Task`, `relay record refused:` and `never supplies it`, and the item 2 introduction no longer says that the ledger must always show the matching state.
- The coordinator never writes the Ruling line and never edits the implement ledger of the frozen plan in the new text; the designated resume Task records the line as its first step, builds it from the person's quoted words, exact scope, date and the relaying coordinator's name in the `<what>` field, and appends nothing and sends `worker_done --outcome failed` when any check fails, so a worker that is halted for a Ruling no longer needs the owner to type into its own session when the relay is valid.
- The item 3 failure sentence keeps the freeze and sends the person to their own session only for conditions (1), (5), (6) or (7) or a relay that does not meet clause (c).
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, so the four pinned freeze strings are intact, and the numbered items 1 and 4 (*Freeze.* and *Placement.*) of the section keep their existing text.

## Phase 2: Skill references and routing guide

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
