# Coordinator Relay Confirmation Specification

## 1. Scope and non-goals

Complete the existing three-channel confirmation contract for Rulings, grant rows and pass records. Make relay evidence consistent, restrict relays to the worker’s owning coordinator, and identify who records a relayed Ruling before resumption.

This is a rule-text and pin-test change based on `integration`. It adds no API, sender-authentication mechanism, hook, script, CLI behavior, ledger field or delivery route. It does not implement related dashboard work or change other issues’ approval rules.

## 2. Decisions

| Open question | Recommendation and reason |
|---|---|
| Where does the owning-coordinator limit belong? | Add one governing sentence beside clause (c), referenced elsewhere; ownership is separate from delivery, and WC-17 must not become a general relay route. |
| Date or time? | Require the confirmation’s date; this matches the owner’s decision. An existing timestamp may supply that date, but receipt time must not replace it. |
| Who writes before the freeze check? | The agent in the resumed session, outside an unattended invocation, writes only the authorized Ruling after the halted worker settles; the coordinator remains a reader. |
| Does a former coordinator’s relay count after rebind? | Reject a newly received relay from the former coordinator; authority follows the current Run binding, not historical ownership. Previously recorded eligible Rulings remain valid. |
| Does a generic quoted “yes” count when the coordinator supplies scope? | No. A short answer counts only when its quoted question-and-answer context establishes what the person accepted; the coordinator cannot invent that connection. |
| Are the architecture reference and routing guide in scope? | Include narrow consistency edits and the routing-guide mirror; leaving conflicting instructions would preserve the defect. |
| How is ownership checked without sender enforcement? | Require the receiving agent to compare the relay’s named coordinator with existing Run-binding context and refuse unresolved ownership; document this as a procedural check, not authentication. |

## 3. Requirements

- **REQ-1 — Governing contract.** The contract maintainer shall retain exactly three confirmation channels and apply the clarified relay rule to Rulings, grant rows and pass records without expanding any action’s existing authorization requirements.

- **REQ-2 — Relay evidence.** The relaying coordinator shall provide the person’s quoted confirmation, the exact accepted scope, the confirmation date and its own name. The receiving agent shall reject missing evidence, bare “approved”, unrelated answers and coordinator-supplied interpretations.

- **REQ-3 — Ownership.** The receiving agent shall establish the current owning coordinator from existing Run-binding context before recording a new relay. A peer, former coordinator or unverified sender shall not qualify merely by claiming ownership.

- **REQ-4 — Record content.** The recording agent shall put channel, coordinator name, quoted words, exact scope and confirmation date into the Ruling’s existing `<what>` field. Grant and pass records shall retain equivalent provenance in their existing formats. Dashboard evidence shall retain its answer-row identity and release conditions; forwarding it shall not bypass those conditions.

- **REQ-5 — Recording responsibility.** After the halted worker settles, the agent in the resumed session shall record the relayed Ruling outside an unattended invocation. This narrowly authorized recording step shall not dispatch a Task, restart implementation, modify product files or authorize an operator review.

- **REQ-6 — Resume ordering.** The coordinator shall record the explicit hand-back in its run notes, wait for the Ruling to be durable, and then perform all seven existing pre-resume checks. It shall neither edit the ledger nor dispatch a resume Task before those checks pass.

- **REQ-7 — Integrity and repeat delivery.** The recording agent shall read the current ledger before appending. An existing eligible Ruling for the same task generation and unchanged acceptance shall be reused, not duplicated. Conflicting, malformed or ambiguous evidence shall leave the task blocked. Reopened tasks and changed findings or outcomes require new acceptance.

- **REQ-8 — Durable acceptance.** The recording agent shall preserve the three-field grammar, flush the Ruling before dependent completion or continuation, retain the non-compliant verdict, and never rewrite historical acceptance. Existing eligible operator-written records remain valid without retroactive evidence requirements.

- **REQ-9 — Failure handling.** The coordinator shall report the failed condition and keep the freeze when evidence or a pre-resume check fails. Relay delivery alone shall never trigger a demand that the owner repeat valid confirmation in the worker’s chat; genuine review or integrity failures retain their existing recovery paths.

- **REQ-10 — Distribution and verification.** The implementer shall update source text, existing plugin mirrors and applicable installed/development copies consistently, without creating a contract plugin mirror. Acceptance requires passing the confirmation pins, affected contract/guide checks and synchronization checks. These checks verify wording, not live delivery or sender identity.

- **REQ-11 — Handoff wording.** The owner shall include the exact sentences below in the pull request so related work can quote the same contract rather than paraphrase it.

## 4. Exact new WC-3 sentences

> A relay counts only from the coordinator currently owning the Run to which the worker is bound, never from a peer or former coordinator, and must carry the person's quoted words, the exact scope confirmed by the person and the date of that confirmation.

> For a Ruling received by relay, the agent in the resumed session, outside an unattended run, records the channel, the relaying coordinator's name, the person's quoted words, the exact scope and the date in the Ruling line's `<what>` field before the coordinator performs the pre-resume check; an unattended run never writes a Ruling line itself.

Clause (c)’s relay-specific “the time” shall become “the date”. The Recording paragraph shall explicitly require the same relay evidence for grant and pass records. Dashboard timestamp requirements remain unchanged.

## 5. Per-file change list

- `/home/coder/workspaces/worktrees/IronClaude/issue-1078/src/superclaude/core/WORKER-CONTRACT.md` — Add the governing sentences; align relay date and recording text; explain the recording step before the freeze check; remove channel-based forced repetition.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1078/src/superclaude/skills/sc-implement-protocol/refs/ledger.md` — Align provenance, unattended exclusion and repeat-delivery wording; date the relay example.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1078/src/superclaude/skills/sc-implement-protocol/refs/qa.md` — Align recording duties and evidence; reference WC-3’s ownership limit without redefining it.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1078/plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md` — Mirror its source exactly.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1078/plugins/superclaude/skills/sc-implement-protocol/refs/qa.md` — Mirror its source exactly.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1078/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` — Clarify person-authorized versus agent-recorded Rulings, recording order and the absence of authentication; preserve historical attribution.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1078/src/superclaude/core/HOW-WE-WORK.md` — Qualify the relay and recording summary by WC-3 and the unattended restriction.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1078/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` — Copy the updated guide byte-for-byte.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1078/tests/skills/test_confirmation_channels.py` — Add and update the pins below.

Installed rule text shall use installed/project lookup paths, not checkout-source paths.

## 6. Pin-test changes

In the confirmation test file listed above:

- Pin both exact new sentences and required relay provenance in each recording paragraph.
- Add removal mutations for quote, scope, date, ownership and unattended exclusion; each must produce a failed check.
- Pin rejection of peer/former coordinators, unresolved ownership and coordinator-invented scope.
- Pin recording-before-check ordering, coordinator read-only behavior and reuse rather than duplicate append.
- Update `CHANNELS[2]` from relay “time” to “date”. Preserve `CLAUSE_C_DEFINITION`, `RELAY_QUOTES`, `SCOPE`, `TIMING` and `NO_RELAY_GATE` when their text is unchanged.
- Move the QA paragraph assertion with its revised wording. Preserve its eligibility and commit-boundary assertions.
- Keep every `NEVER_COUNTS` mutation. Do not weaken the relay scanner through blanket exemptions.
- Extend example checks to the dated relay example: matching grammar, required evidence and exactly two separators.
- Assert complete source/plugin equality for both refs, not merely QA paragraph equality.
- Preserve the checkout-source-path prohibition.

## 7. Risks and rollback

Ownership remains procedurally checked, not authenticated. Pin tests cannot prove runtime sender identity, delivery or successful resumption; no live relay run was observed in the source investigation.

The main operational risk is accidentally treating recording as permission to restart a frozen plan. The settled-worker requirement, unattended exclusion and unchanged seven checks prevent that interpretation.

Rollback shall revert the wording and associated pins together and regenerate distributed copies. It shall not delete or rewrite recorded Rulings.

## 8. What stays unchanged

WC-17’s text, own-ask reply route and approval checks remain unchanged. The person-typed `--commit-tasks` flag, grant lifetime and revocation rules remain unchanged; a grant row or Ruling cannot supply that flag.

WC-18’s peer-message prohibition, worker lifecycle rules, ledger grammar, eligibility ordering, protected halt reasons, snapshot checks, dashboard release gate and existing review requirements remain unchanged. No dependency-issue edits, runtime enforcement or new delivery mechanism are included.
