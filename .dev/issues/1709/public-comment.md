## In plain words

Background: can a change that only swaps model names reach users faster than a normal release, in IronClaude and in Coder? (Issue #1709, part of #1455.)
What each answer does: **IronClaude: No**, keep the normal release. **Coder: Conditional**, use its existing route for model defaults only under agreed conditions; build no new one. Accepting this changes nothing by itself.
Risks: the two repositories can be merged in the right order and still reach users at different times.

## Recommendation

| Route | IronClaude | Coder |
|---|---|---|
| Normal release | Yes | Yes |
| Narrow model-only promotion | No | Not available today; to be reassessed if a staged release flow is adopted |
| Separately versioned data | No | Conditional |
| **Fast path overall** | **No** | **Conditional** |

The answer for IronClaude is the same after Coder adopts a staged release flow.

## Why not a shortcut in IronClaude

- The release tooling promotes a whole `integration` commit, not a chosen set of files ([check](https://github.com/IronbellyOrg/IronClaude/blob/4179f4d9027a18746f593cda1732ee8f2725a87b/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh#L178-L192)). A change placed straight on `master` stops the next release until it is merged back and promoted ([check](https://github.com/IronbellyOrg/IronClaude/blob/4179f4d9027a18746f593cda1732ee8f2725a87b/src/superclaude/skills/sc-release-protocol/scripts/release.sh#L467)).
- The model picker file is downloaded from `master` at launch, so it looks like a data channel. But getting that file alone onto `master` is the same hand-made promotion, and tests there hard-code the current model names ([example](https://github.com/IronbellyOrg/IronClaude/blob/cac7829277219766864fd123634a88aef2ce982c/tests/unit/test_ccsession_tag.py#L176)).
- Model changes are often mixed. [#1654](https://github.com/IronbellyOrg/IronClaude/pull/1654) changed data, fallback names in code, documentation and tests. It is merged into `integration` and, when checked on 2026-12-23, was not yet on `staging`, `master` or release v6.5.0.
- Review model files ship only with an install.
- By contrast, the paired Coder change ([Coder #758](https://github.com/IronbellyOrg/Coder/pull/758)) changed only model defaults and their version record.

## Conditions for Coder

Coder's existing route for model defaults is already short. These are **proposals**, except where marked as required by #1455:

- **Scope:** only model names in existing settings, with their version and change record. No other setting. A change that needs a new setting slot is covered below.
- **Approval:** the normal review and approval before merge.
- **Validation:** a real answered request for each new model (required by #1455), and the existing checks pass.
- **Sequence:** as under "Merge order and release order" below.
- **Compatibility:** replacing a name in an existing setting should work with an older installed IronClaude (read from code, not tested). Parts that ship with IronClaude, such as its review model files, keep the old names until it is upgraded.
- **Rollback:** publish the previous values under a new version.
- **Traceability:** link both pull requests and record the new version, who approved it and whether it arrived.
- **Refuse the shortcut when:** the model has not answered, anything other than model names in existing settings would change (a new slot goes through the normal route, staged as below), a check fails, or approval is missing.

The normal release route in each repository keeps its own existing rules.

## Merge order and release order

Required by #1455: open the IronClaude pull request, then the Coder one; a person merges IronClaude first. Opening the Coder pull request does not wait for the IronClaude merge.

**New slots.** A new slot does not change that order: the IronClaude pull request still opens first and merges first. The slot must also be present before any client requires it, including clients installed from `integration`, which receive a change once it is merged, not only at release. Proposal: stage it in a backwards-compatible way. The first IronClaude change does not yet require the slot; Coder then adds it and confirms it has reached every client that can receive the next step; only then does a later IronClaude change start requiring it. If that cannot be done compatibly, hold the work and ask the owner. Never reverse the order silently.

**Open decision (not an existing rule):** should the Coder merge also wait until IronClaude has *released* the matching change? Merged is not released, and released is not installed. Recommendation: yes.

## For #1706

Report **merged**, **released** and **adopted** separately. Never merge. A refused shortcut means the normal route or a question to the owner.

## Limits of this study

Read from code, branch state and pull request records on 2026-12-23 (IronClaude `integration` 4179f4d9, `master` cac78292). No tests or releases were run and no installed client was inspected. Supporting evidence for Coder is kept privately.
