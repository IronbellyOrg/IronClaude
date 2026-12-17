# [FEATURE] /sc:workflow plan repair: make the script enforce the stop when the same blocker comes back (follow-up to #1350)

## Issue body

## [HUMAN]

**TL;DR.** In the `/sc:workflow` plan review, the rule "stop the automatic fix cycles when the same blocking finding comes back" is only written in the instructions today: the repair script `remediate.py` cannot check it, so it depends on the agent noticing the repeat. **An agent is asked to make the stop mechanical: give each blocker an identity that survives from one review to the next, and make the script's route answer `escalate` when the same blocker is still open in two reviews in a row.** The cap itself (3 fix cycles, 4 reviews) and the written rule stay as merged in pull requests 1378 and 1412.

**Priority.** Medium: a planned improvement with a workaround (the re-reviewer applies the written rule today); without it a repeated blocker can use up all 3 fix cycles before the cap stops the loop.

**Decisions: 0 open (all answered).** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D0 | Is a written-only stop enough? | `D0-a`: yes, keep it written only. `D0-b`: no, build the mechanical stop. | `D0-b` | ANSWERED (2026-12-16, the owner in chat to the coordinator COORD-IronClaude, answering "Is a written-only "stop when the same blocker comes back twice" rule enough?": "No, file a new issue"). N/A: no dependency |
| D1 | How does the script know two blockers in two reviews are the same one? | `D1-a`: the re-reviewer writes, for each open or regressed blocker, the id of the blocker it repeats from the review before (a `repeat_of` field in its findings block); the script counts those links and refuses a link to an id that does not exist. `D1-b`: the script compares the blockers itself by plan citation and defect wording; no reviewer judgment, but a repair moves lines and rewords text, so real repeats can be missed. `D1-c`: carry the plan review's blockers in the existing typed finding ledger (`src/superclaude/cli/review/ledger.py`, format review-ledger/1), which already keeps one row per finding across rounds with the statuses `open` and `regressed`. `D1-d`: leave it as it is. | `D1-a`, because it reuses the judgment the re-reviewer already makes under the written rule and adds one checked field and one route input; `D1-c` is the bigger reuse but the ledger was built for the spec-panel review and is not shown to read the workflow review cards (Agent triage) | ANSWERED (2026-12-16, the owner in chat to the coordinator COORD-IronClaude: "1414 - Both recommendations approved"): `D1-a`. Moot if D0 were `D0-a` |
| D2 | What counts as "comes back"? | `D2-a`: the same blocker is open or regressed in two reviews in a row, the reading written in `refs/remediation.md` section 2 today. `D2-b`: the same blocker is open or regressed in any two reviews of the loop, even with a clean review in between. | `D2-a`, because it matches the merged written rule and its quote of the owner (Agent triage) | ANSWERED (2026-12-16, the owner in chat to the coordinator COORD-IronClaude: "1414 - Both recommendations approved"): `D2-a`. N/A: no dependency |

*Written 2026-12-16 by the coordinator session COORD-IronClaude, on the owner's answer above.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-16 14:20 UTC, against `origin/integration`), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: `remediate.py route` answers `escalate` when the same blocker is open or regressed in consecutive reviews (per D2), and the protocol passes it what it needs to decide that.
- N1: Do not change the cap (3 fix cycles, 4 reviews), the Medium pass, the regenerate rules (rows R2, R5, R8) or the other review loops (`/sc:pr-submit`, `/sc:release-testing`, `/sc:implement`).

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `route()` decides from counts and state only (blocking, label_high, medium, first_review, fix_cycles, medium_pass_used, forced, owner_order); row R1 escalates only when blockers are open after 3 fix cycles. Nothing in it sees which blocker is which. | VERIFIED | `git show origin/integration:src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py \| sed -n 82,148p` |
| F2 | `refs/remediation.md` section 2 ("Fix cycles") states the stop: a blocker still open or regressed in a re-review that is the same blocker (same plan citation and same defect) as one open or regressed in the re-review before it stops the loop as on `escalate`, quoting the owner (2026-12-14): "keep the stop in place if it runs into the same block or twice"; it says the re-reviewer card records this and the script cannot match it. | VERIFIED | `git show origin/integration:src/superclaude/skills/sc-workflow-protocol/refs/remediation.md \| sed -n 66p` |
| F3 | Pull request 1412 lists this as remaining conflict 1: blocker ids are numbered per review and are not stable across reviews, so matching needs new machinery. | VERIFIED | `gh pr view 1412 --repo IronbellyOrg/IronClaude --json body -q .body` |
| F4 | `src/superclaude/cli/review/ledger.py` (review-ledger/1) keeps finding rows across rounds with statuses `open`, `resolved_check`, `resolved`, `regressed`, `deferred`, merged per round by `merge_round`. | VERIFIED | `git show origin/integration:src/superclaude/cli/review/ledger.py \| sed -n 23,26p` |
| F5 | `remediate.py` uses the standard library only and is mirrored at `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`. | VERIFIED | `git show origin/integration:src/superclaude/skills/sc-workflow-protocol/refs/remediation.md \| sed -n 5p` |

## What was tried

- **Tried and wrong.** Pull request 1412 (merged 2026-12-16) wrote the stop as a rule the re-reviewer applies, because the per-review blocker numbering gives the script nothing stable to compare (VERIFIED: its section "Remaining conflicts", item 1).
- **Rejected.** N/A: none.
[masked line]
- **Steps (a proposal until the owner answers).**
  - Step 1: Find where the re-review card's findings block is defined and parsed for Wave 4R (the reflect review card read by `refs/remediation.md` section 1 and by `REM medium-ids`).
  - Step 2: Add the identity field per D1 and its validation (unknown id, link to a non-blocker, link that skips a review).
  - Step 3: Add the route input and row in `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, keeping the R1 to R9 order otherwise.
  - Step 4: Update `refs/remediation.md` section 2, `SKILL.md` and `refs/return-contract.md` where they say the script cannot match blockers.
  - Step 5: Tests in `tests/skills/test_workflow_remediation.py`; `make sync-dev` and the plugin twin.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/skills/sc-workflow-protocol/**`, its twins under `plugins/superclaude/skills/sc-workflow-protocol/**`, the reflect review-card definition the plan review reads (path to be found in Step 1), `tests/skills/test_workflow_remediation.py`, and `.dev/tasks/`; the work needs a plan first (`/sc:workflow`, then `/sc:implement`), because it changes more than one source file.
- `src/superclaude/cli/review/ledger.py`: prior art for cross-round finding identity (option `D1-c`); do not edit it unless D1 is `D1-c`.
- Related issues and pull requests: #1350 (closes with this issue as its follow-up for remaining conflict 1), #1412 (merged; lists the conflict), #1378 (merged; standing order O1 and the owner's quote), #1413 (open; the wording follow-up from the same pull request, no shared files).

## Done when

- [ ] `remediate.py route` answers `escalate` for a review whose blocker repeats one from the review before (per D1 and D2), and answers as today when none repeats: `uv run pytest tests/skills/test_workflow_remediation.py -q -k "repeat or same_blocker"`.
- [ ] A new test fails on today's `route` (no repeat input, so no escalate before the cap) and passes after the change: `uv run pytest tests/skills/test_workflow_remediation.py -q`.
- [ ] No protocol file still says the script cannot match the same blocker: `git grep -n "script cannot ma" -- src/superclaude/skills/sc-workflow-protocol` prints nothing.
- [ ] Tests, lint and sync pass: `make lint && make verify-sync && uv run pytest tests/skills -q`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. The stop exists only as written text; the script has no blocker identity. The owner answered D1 (`D1-a`) and D2 (`D2-a`) on 2026-12-16; build to those picks, starting with a written plan (`/sc:workflow`). Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git show origin/integration:src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py | sed -n 82,93p`: `route` still takes no blocker identity input.
2. `git show origin/integration:src/superclaude/skills/sc-workflow-protocol/refs/remediation.md | grep -c "script cannot ma"`: prints 1.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not stage anything under `.claude/` (it is generated by `make sync-dev`).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** That the review-ledger module can read the workflow review cards; the effort estimate; the exact file that defines the re-review card's findings block.

## [/AGENT]

<!-- issue-template: standard -->

## Comments

(none)

## Merged pull requests

(none)

## Commits

(none)
