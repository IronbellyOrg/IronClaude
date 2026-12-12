# Spec: close the remaining gaps of the owner's relay decision (issue 1078)

Every line cited below was read in the live worktree. Base branch: the owner ports the master text to `integration` first if `integration` lacks it (issue summary, "Decided for this work (iteration 4)").

## 1. Scope and non-goals

In scope:
- Rule text in `WORKER-CONTRACT.md` (WC-3 at lines 59-65, the freeze procedure at 341-362).
- `refs/ledger.md` and `refs/qa.md` of the implement skill, plus their plugin mirrors.
- The pin test `tests/skills/test_confirmation_channels.py`.
- Three doc-only lines in the architecture reference.

Non-goals:
- No hook, script or CLI change. No worker-side sender check exists, and adding one would be a new feature. The launch guard only blocks `--to`, `--run`, `--environment` and `--pairing-code` on a bound worker's `send` and `ask` (`launch-level-guard.sh:666`).
- The "unattended run never writes a Ruling line" rule is #733's (UI-20). This spec does not restate it as a contract rule.
- No change to WC-17, WC-18, `--commit-tasks`, or the never-counts list.

## 2. Decisions

1. **Where the owner limit lives.** Write it as a separate bullet, "Relay limit", right after the definition. The limit is written once there, and `ledger.md` and `qa.md` point to it. This leaves clause (c)'s pinned prefix alone. WC-17 lists only the reply to the worker's own `ask` (line 67), so the limit cannot lean on WC-17. It leans on "the owning Run mailbox" (line 67) and on the guard that forbids `--to`.
2. **Date or time.** Use the date, as the owner decided. Change the tail of clause (c) from "the time" to "the date". Line 64 already says "the date" for the dashboard branch. Only the tail changes, so the `CLAUSE_C_DEFINITION` prefix survives. `CHANNELS[2]` moves with the edit.
3. **Who records the Ruling in the freeze procedure.** The agent in an attended session in the halted worktree writes the line, before the item 3 check. The coordinator never edits the ledger and never writes the line. An unattended run (`--unattended`, line 12) never writes it. The resume Task is dispatched only after the line exists. This keeps #733 UI-20 true and matches the owner's "agent in the resumed session". The item 3 failure text no longer sends the person only to their own session. It names the relay-then-record route as well.
4. **Relay from a previous coordinator after a Run rebind.** It does not count. Only the coordinator that currently owns the Run the worker is bound to counts. A resumed coordinator that holds the Run again counts. Otherwise the new owner makes a fresh relay. This is the conservative reading of "limited to the owning coordinator" (WC-18, issues 725 and 1091).
5. **A generic quote such as "yes" where the coordinator names the scope.** It does not count. The quoted words must themselves name the scope, as in the existing example "yes, accept T2 as explained" (`ledger.md:208`). This is already the rule: "a generic go-ahead" and "a relay that ... is not specific to the exact scope" never count (line 62).
6. **Doc-only edits.** In scope for architecture reference lines 719, 725 and 888. Not in scope: `HOW-WE-WORK.md:114`. It is an owner-facing summary that already states a relay "that names the exact step", and editing it would trigger the byte-copy obligations in the project CLAUDE.md. Leave it, and note it as a follow-up if the owner wants the date there.
7. **Making "the coordinator that owns the worker" checkable.** Make it checkable by text. The worker compares the relaying coordinator's name with the coordinator that dispatched its Task (its own Run mailbox owner). No mechanism reads that name, so the risk section states the residual gap. We do not claim enforcement.

## 3. Requirements

- **REQ-1.** The WC-3 contract text states that a relay counts only from the coordinator that owns the worker, in one "Relay limit" bullet. The bullet states that a peer coordinator (WC-18), a coordinator that no longer owns the Run, and any other session never count.
- **REQ-2.** Every place that says what a relay record holds says the same: the person's quoted words, the exact scope, the date, and the relaying coordinator's name. This covers WC-3 clause (c), WC-3 Recording (line 64), `ledger.md:68`, and `qa.md:256`. The worker (the recording agent) writes the quote, scope and date into the `<what>` field of the Ruling line.
- **REQ-3.** The `ledger.md` relay example carries a date and still matches the Ruling regex (three fields, two ` — ` separators).
- **REQ-4.** `ledger.md:68` and `qa.md:256` do not restate the limit. Each points to the WC-3 Relay limit.
- **REQ-5.** The coordinator's "After an `/sc:implement` stop" item 3 names the recording agent: an attended session in the halted worktree. The text says the coordinator never writes the line and an unattended run never writes it. The item 3 failure text offers that route as well as running `/sc:implement` in the person's own session.
- **REQ-6.** The quote-with-scope rule is unchanged: a bare "approved", a file, silence, a generic go-ahead, another agent's message and a coordinator's own word still never count. No existing never-counts entry is removed.
- **REQ-7.** The edits do not touch WC-17 (line 67) or the typed `--commit-tasks` rule (`commit-step.md:117,122`). A relay never grants or revokes the flag.
- **REQ-8.** The plugin mirrors of `ledger.md` and `qa.md` equal their sources. The contract has no mirror. Neither `qa.md` nor `ledger.md` names a `src/superclaude/` path.
- **REQ-9.** The pin test fails on a text that drops the Relay limit, the date, the recorder sentence, or any never-counts entry (section 6).
- **REQ-10.** The owner quotes the new sentence (section 4) in the pull request and states there that WC-17 and `--commit-tasks` are unchanged.

## 4. The new WC-3 wording (verbatim)

**(a) Clause (c) tail.** Replace "the person's quoted words and the time." at the end of clause (c) with:

> the person's quoted words and the date.

**(b) New bullet**, inserted after "**Timing:**" and before "**Recording:**":

> **Relay limit:** a relay counts only when it comes from the coordinator that owns the worker (the coordinator that holds the Orca Run the worker is bound to and that dispatched its Task) and carries the person's quoted words, the exact scope and the date; a relay from a peer coordinator (WC-18), from a coordinator that no longer owns that Run, or from any other session never counts, and the person's quoted words must themselves name the exact scope.

**(c) Recording bullet.** Replace the middle of line 64 with:

> naming the exact scope and the person's quoted words (chat); for a relay the person's quoted words as relayed, the exact scope, the date and the relaying coordinator's name, all written into the `<what>` field of the Ruling line; or the answer row id (dashboard) and the date

**(d) Freeze procedure, item 3**, added as its first sentence:

> A Ruling from a relay that meets clause (c) and the Relay limit is written before this check by the agent in an attended session in the halted worktree, never by the coordinator and never by an unattended run.

In the same item, the failure sentence becomes: "On any failure it tells the person which condition failed and that an attended session in that worktree records the Ruling from a relay, or that they can run `/sc:implement` in their own session."

## 5. Per-file change list

| Path | Change |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/issue-1078/src/superclaude/core/WORKER-CONTRACT.md` | Clause (c) tail (line 60). New Relay limit bullet (between lines 63 and 64). Recording sentence (line 64). Freeze item 3 sentence and failure text (line 354). |
| `/home/coder/workspaces/worktrees/IronClaude/issue-1078/src/superclaude/skills/sc-implement-protocol/refs/ledger.md` | Line 68: `<what>` for a relay holds the person's words as relayed, the exact scope, the date and the coordinator's name, "relay limit as WC-3 defines it". Line 208: add the date to the example. |
| `/home/coder/workspaces/worktrees/IronClaude/issue-1078/src/superclaude/skills/sc-implement-protocol/refs/qa.md` | Line 256 only (the recording sentence, not the pinned paragraph at 254): same content as the ledger line, with a pointer to the Relay limit. |
| `/home/coder/workspaces/worktrees/IronClaude/issue-1078/plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md` and `.../qa.md` | Byte copies of the two sources (both are identical to their sources today, checked with `cmp`). |
| `/home/coder/workspaces/worktrees/IronClaude/issue-1078/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` | Line 719: D2 now reads "the person, through one of the three channels". Line 725: add the owner limit and the date. Line 888: replace "Only the person gives a Ruling (D2)" with the three-channel wording. Line 720 ("Nothing checks who wrote the line") stays true and unchanged. |
| `/home/coder/workspaces/worktrees/IronClaude/issue-1078/tests/skills/test_confirmation_channels.py` | See section 6. |

After editing, run `make sync-dev` and `make verify-sync`. Never stage `.claude/`.

## 6. Pin-test changes

**Existing pins that move with the wording**
- `CHANNELS[2]`: the tail becomes "the person's quoted words and the date".
- `missing_from_contract` gains the new constants below, so `test_the_checker_fails_when_a_required_piece_is_removed` covers them.
- The module docstring mentions the relay limit and the date.

**Pins that stay as they are**
- `CLAUSE_C_DEFINITION` (it is a prefix).
- `RELAY_QUOTES`, `NO_RELAY_GATE`, `TIMING`, `SCOPE` and `NEVER_COUNTS`.
- The qa paragraph pin (`test_the_ruling_paragraph_keeps_the_three_channels_and_the_commit_boundary`) and the "the answer row id (dashboard)" and "the relaying coordinator's name" asserts.

**Asserts added**
1. `RELAY_LIMIT` constant: the contract contains the Relay limit sentence. It must name "the coordinator that owns the worker", "a peer coordinator (WC-18)" and "never counts". A throwaway copy without it is reported missing.
2. Date test: the Recording line, `ledger.md` and `qa.md` each contain the relay record parts (quote, exact scope, date, coordinator's name). A throwaway copy without "the date" in each is reported.
3. Example test: `ledger.md`'s relay example (the line starting `T2: Ruling:` that contains "relay") contains an ISO date (`\d{4}-\d{2}-\d{2}`) and matches `RULING_REGEX`. The existing chat/dashboard example test cannot see it, because that test filters on other words.
4. Freeze test: the contract contains the recorder sentence ("an attended session in the halted worktree", "never by the coordinator", "never by an unattended run") and the new failure text.
5. Mirror test: the plugin `ledger.md` and `qa.md` equal their sources in full (today only the qa Ruling paragraph is compared).
6. The `src/superclaude` ban stays, and also applies to `ledger.md`.
7. The rule that a line naming a coordinator's relay carries a negator (`test_no_rule_text_lets_a_coordinator_relay_count`) is unchanged. The new Relay limit line carries "never counts", and the new freeze sentence carries "never". Any other new line must avoid the exact phrase "coordinator's relay" or carry a negator.

All negative cases stay: a file, silence, a generic go-ahead and another agent's message still fail the check.

## 7. Risks and rollback

- **No authentication of the relay.** Nothing checks who sent an inbound message or who wrote a Ruling line (`SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:720`). The limit, the quote, the scope and the date are text rules read by a model. This spec does not close that gap.
- **Over-tightening.** A valid relay after a Run rebind needs a fresh relay from the new owner. The cost is one more message.
- **Freeze weakening.** Naming a recorder must not let automation start an operator review. The recorder is an attended session, the coordinator still never edits, and the item 3 check is unchanged.
- **Unobserved.** No live run that records a Ruling from a relay was observed (the report's status is partial, confidence 0.58). A live check would settle it. This spec does not claim it.
- **Test drift.** Pins fail if a mirror is copied late. Run `uv run pytest tests/skills/test_confirmation_channels.py` and `make verify-sync` before commit.
- **Rollback.** Wording and test edits only, so `git revert` of the one commit restores today's text.

## 8. What stays unchanged

- **WC-17** (`WORKER-CONTRACT.md:67`) is word for word. It still takes the relay "as WC-3 defines it" and lists only the reply to the worker's own `ask`.
- **The typed `--commit-tasks` flag** (`commit-step.md:117` and `:122`) is untouched. The relay does not widen "grant row". The executor never types the flag.
- **WC-18** (the peer-message rule, which the Relay limit cites) and WC-3 line 59 (a Ruling halt is never asked).
- The "What never counts" and "Timing" lines.
- The Scope bullet and the "executor-invented approval" line (65).
- The Ruling regex and the eligibility rule in `retry.md`.
- The launch guard and every hook, script and CLI command.
- `SKILL.md` of the implement skill and its mirror, which already agree.
- `HOW-WE-WORK.md:114`, `core/CLAUDE.md`, and the architecture reference lines 720 and 2207.
- #733's UI-11 and UI-20.
