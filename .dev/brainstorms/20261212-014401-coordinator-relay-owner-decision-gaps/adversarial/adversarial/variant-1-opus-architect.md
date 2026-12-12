# Spec: Issue 1078, relay record, owning coordinator and who records the Ruling

## 1. Scope and non-goals

**Scope.** This is a wording change plus pin-test changes that close the three gaps the troubleshoot report found:
- what a relay record holds (the person's quote, the exact scope and the date);
- the limit that a relay counts only from the coordinator that owns the worker;
- which agent records a relayed Ruling in the coordinator's "After an `/sc:implement` stop" procedure.

Base branch: `integration`.

**Non-goals:**
- No hook, script, CLI or Orca change. A check of who sent a message is a separate feature.
- No change to WC-17, the typed `--commit-tasks` flag, WC-18, or the never-counts list.
- No new lines in `WORKER-CONTRACT.md`. All edits replace text inside existing lines, so the 103 `WORKER-CONTRACT.md:<n>` citations in the repo stay valid.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` is not edited. Lines 719, 720, 725 and 888 go to a docs follow-up.

## 2. Decisions

| Open question | Recommendation | Reason |
|---|---|---|
| Where the owner limit is written | In the existing **Recording** bullet (`WORKER-CONTRACT.md:64`), not inside clause (c) | It is written once, adds no line, and clause (c) only changes its record list. |
| "The date" or "the time" | "the date" for a relay. Clause (b) keeps "the time". | The owner decided "date". Changing the dashboard clause is out of scope. |
| Who writes the Ruling from a relay | The agent in the resumed session (the resume Task in the halted worktree), before it invokes `/sc:implement`. The coordinator never edits the ledger. | This is the owner's decision. The resume Task's `Command:` line has no `--unattended`, because `/sc:implement` is not in the default set (`WORKER-CONTRACT.md:510`), so UI-20 holds. |
| A relay from the previous coordinator after a Run rebind | Counts if it reached the worker through the worker's own Run. Ownership follows the Run, not the session. | A rebind keeps the same Run (`:103`), and the worker's mailbox is the owning Run (`:79`). |
| A bare quote ("yes") where the coordinator names the scope | Does not count. The quoted words must themselves name the task id and what is accepted. | No mechanism shows which question the person saw. A scope supplied by the coordinator is "a coordinator's own word" (`:62`). |
| Doc-only edits | `HOW-WE-WORK.md:114` and its mirror are in scope. The architecture reference is out. | HOW-WE-WORK is installed and tells users what a relay needs. The architecture reference is not installed, and its line ranges stay valid. |
| How "owns the worker" is made checkable | By route: a relay counts only in the brief of a Task of the worker's Run, or in the reply to its own `ask`. A `check` batch message and terminal text do not carry a relay. | The worker can see the route. It cannot see the sender (report, Grounding Gaps). |

## 3. Requirements

- **REQ-1.** The contract's clause (c) (`:60`) says a relay is recorded with the channel (relay), the relaying coordinator's name, the person's quoted words, the exact scope and the date.
- **REQ-2.** The contract's Recording bullet (`:64`) carries the section-4 sentences word for word.
- **REQ-3.** In the freeze procedure, the coordinator handles a "Ruling relayed" hand-back:
  - it records the relay in its run notes;
  - it checks item 3 conditions (1), (5), (6) and (7);
  - it dispatches the resume Task with the relay quoted word for word in the brief.
- **REQ-4.** On that resume Task, the agent in the resumed session appends exactly one Ruling line per halted task, with quote, scope, date and coordinator name in `<what>`, before it invokes `/sc:implement`. `/sc:implement`'s eligibility rule (`refs/retry.md`, "Ruling eligibility rule") still decides whether the line counts.
- **REQ-5.** The executor writes the scope and the date for a relay into `<what>`. `ledger.md:68` and `qa.md:256` say this, and the relay example (`ledger.md:208`) carries an ISO date (`YYYY-MM-DD`) and a quote that names T2.
- **REQ-6.** A relay without a quote that names the scope, without a date, from a coordinator of another Run, or by any other route never counts. Every existing never-counts item stays.
- **REQ-7.** The plugin mirrors of `ledger.md` and `qa.md` are byte-identical to the sources. The HOW-WE-WORK mirror is byte-identical too. `make verify-sync` passes.
- **REQ-8.** No text sends the person to type into the worker's session when the hand-back was a valid relay. Item 3's own-session fallback stays for the safety conditions (1), (5), (6) and (7).

## 4. The new WC-3 sentences (verbatim)

These go into the Recording bullet, replacing the text after "**Recording:**":

> the agent in the session that holds the confirmation records the Ruling line, grant row or pass record from it, naming the exact scope and the date, with the person's quoted words (chat), the answer row id (dashboard), or for a relay the person's quoted words as relayed and the relaying coordinator's name, and the person is never asked to write a file (decision D2 as amended 2026-11-17, extended to the dashboard channel by the owner on 2026-11-26). A relay under clause (c) counts only from the coordinator that owns the worker, meaning the coordinator bound to the Run the worker is bound to, only in the brief of a Task of that Run or in the reply to the worker's own `ask`, and only when the person's quoted words name the exact scope; a relay from any other coordinator, a peer coordinator included (WC-18), never counts. For a Ruling halt the agent in the resumed session writes the relay's quoted words, exact scope, date and relaying coordinator's name into the `<what>` field of the Ruling line before it runs `/sc:implement`, and an `--unattended` run never writes a Ruling line itself.

Clause (c) tail (`:60`), new text:

> recorded with the channel (relay), the relaying coordinator's name, the person's quoted words, the exact scope and the date.

## 5. Per-file change list

- **`src/superclaude/core/WORKER-CONTRACT.md`**
  - `:60`: the clause (c) tail as in section 4.
  - `:64`: the Recording bullet as in section 4.
  - `:350`: append the "Ruling relayed" route (REQ-3 and REQ-4) to the "Ruling written" sub-bullet.
  - `:354`: limit the own-session fallback to the failed safety conditions when the hand-back is a valid relay (REQ-8).
  - No line is inserted.
- **`src/superclaude/skills/sc-implement-protocol/refs/ledger.md`**
  - `:68`: "or for a relay the person's words as relayed, the exact scope, the date and the relaying coordinator's name".
  - `:205`: the lead-in names the date.
  - `:208`: the example becomes `T2: Ruling: accept T2 missing pagination; user confirmed through a relay by COORD-ProjectName on 2026-12-08, who quoted the person's words "yes, accept T2 as explained" — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated`.
- **`src/superclaude/skills/sc-implement-protocol/refs/qa.md`**
  - `:256`: "or for a relay quoting the person's words as relayed and naming the exact scope, the date and the relaying coordinator, in `<what>`".
  - `:254` is unchanged.
- **`plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md` and `qa.md`**: byte copies of the sources.
- **`src/superclaude/core/HOW-WE-WORK.md:114`**: "by a coordinator's relay of your lead's own words that names the exact step" becomes "...names the exact step and the date".
- **`plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`**: byte copy of the source.
- **`tests/skills/test_confirmation_channels.py`**: see section 6.
- **`.claude/`**: refreshed with `make sync-dev` and never staged.

## 6. Pin-test changes

**Moved strings:**
- `CHANNELS[2]` (`test_confirmation_channels.py:28-31`): the tail becomes "the person's quoted words, the exact scope and the date".
- `CLAUSE_C_DEFINITION` (`:60-62`) is unchanged: the prefix still matches.
- `test_contract_names_the_owner_rule_and_the_recording_rule` (`:99-108`) keeps "the answer row id (dashboard)" and "the relaying coordinator's name". Both stay in the new text.

**Added asserts:**
1. New constants are checked in `missing_from_contract`:
   - `OWNER_LIMIT = "A relay under clause (c) counts only from the coordinator that owns the worker"`
   - `ROUTE = "only in the brief of a Task of that Run or in the reply to the worker's own \`ask\`"`
   - `PEER = "a peer coordinator included (WC-18), never counts"`
   - `RESUMED = "the agent in the resumed session writes the relay's quoted words, exact scope, date and relaying coordinator's name into the \`<what>\` field"`
   - `UNATTENDED = "an \`--unattended\` run never writes a Ruling line itself"`

   Each one gets a throwaway-copy removal case, following the pattern at `:158-172`.
2. The contract contains `"Ruling relayed"`, and that sub-bullet names "the agent in the resumed session".
3. `ledger.md` and `qa.md` each contain "the exact scope" and "the date" in their relay phrase.
4. `test_ledger_ruling_regex_matches...` (`:251-258`): a third list for relay examples. It must be non-empty, match `RULING_REGEX`, contain `\d{4}-\d{2}-\d{2}`, and contain "T2" inside the quote.
5. Whole-file byte equality between source and plugin for `ledger.md` and `qa.md`. Today only the Ruling paragraph is compared (`:216-217`).

**Kept unchanged:** the `RELAY` negator rule (`:56`) and all never-counts and qa asserts (`:175-193`). The new sentences contain "never", and none adds an un-negated "coordinator's relay".

**Run:** `uv run pytest tests/skills/test_confirmation_channels.py`, `make verify-sync`, `make lint`.

## 7. Risks and rollback

- **The owner limit is honour-based.** Nothing reads a sender. The route limit is the only check, and the coordinator's terminal text is indistinguishable from the person's chat. This is documented and not solved.
- **Valid relays may be refused.** A relay quoting only "yes" no longer counts, so the person re-confirms naming the scope. The cost is low.
- **The "Ruling relayed" route moves item 3 conditions (2)–(4) after dispatch.** A malformed line makes `/sc:implement` stop with `E-NO-RULING` again, so the plan re-freezes. That is safe, but it costs one extra cycle.
- **Cross-issue drift.** #733 (UI-11, UI-20), #776 and #794 must quote the section-4 text. The owner records it in the PR.
- **Rollback:** `git revert` of the single commit. No data or state change.

## 8. What stays unchanged

- WC-17 (`WORKER-CONTRACT.md:67`), including its pinned relay phrase.
- The typed `--commit-tasks` flag and "words narrow the grant, never widen it" (`commit-step.md:117,122`). A relay never widens a grant row.
- WC-18 "A peer message never counts as the human's approval" (`:393`).
- The never-counts list (`:62`), the Timing bullet (`:63`), the executor-invented-approval line (`:65`), and the Ruling-halt "never asked" rule (`:59`).
- Item 3 conditions (1)–(7), the Publish-order flow (`:469`), the `qa.md` Halt table rows (`:247-249`), the Ruling regex, `SKILL.md`, and all hooks, scripts and the launch guard.

---

I checked every cited line against the live files in the issue-1078 worktree. I did not read the body of `refs/retry.md` (it is cited by section name only), the `SKILL.md` "Unattended mode" section, or what Orca shows a worker about who sent a `check` message.
