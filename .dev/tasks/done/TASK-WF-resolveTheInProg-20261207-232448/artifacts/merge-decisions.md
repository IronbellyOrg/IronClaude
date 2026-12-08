# Merge decisions: origin/master into ironbelly/issue-1223

Format note: the plan says "the existing task report template" but names no file (review finding M3, Medium, not repaired). This record uses plain sections: inputs, history, conflict decisions, automatic merges, owner question.

## Inputs (three-way)

| Role | Commit | Source of text |
|---|---|---|
| Integration (HEAD, `ours`) | f77a110b6478fbd479e7bb66063a5c23a1664ffe (= origin/integration at start) | index stage 2; byte copies `artifacts/worker-integration.txt`, `qa-integration.txt` in the archived package `.dev/tasks/archive/TASK-WF-resolveTheInProg-20261207-193011/artifacts/` |
| Production (MERGE_HEAD, `theirs`) | e20e8cce6d4ed41657556467783f4ffee71f3171 (= origin/master) | index stage 3; `worker-production.txt`, `qa-production.txt` |
| Merge base | 8d0d73a120ca02327b1fa3a1f1353623c2d04541 | index stage 1; `worker-base.txt`, `qa-base.txt` |

Conflicted paths (three files, four hunks): `src/superclaude/core/WORKER-CONTRACT.md` (2 hunks), `src/superclaude/skills/sc-implement-protocol/refs/qa.md` (1), `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md` (1, byte-identical mirror). There is no plugin mirror of WORKER-CONTRACT.md.

## History evidence

- Integration side since the merge base: 81 commits touch these three files (`git log --oneline 8d0d73a12..HEAD -- <files>`). Relevant provenance: `50e9baa6d` "write the owner's standing orders into the worker contract" (standing order O1, the reviewed-plan instruction exception in WC-17); `303bea45e` (the commit-boundary cost clause in the QA Ruling paragraph); `f6a0f6fc4`, `4262ef690` (terminal settlement duties); `3621637cc`, `836b7cd1c` (publish order, issue 1147); the later coordinator rules in the Issue pipeline duties section.
- Production side since the merge base: 2 commits, `1bc1b217f` "a dashboard response counts as a person's confirmation, chat or dashboard and nothing else" and `2c539dde3` "a dashboard response counts everywhere the person confirms; refresh the architecture reference". They add the single WC-3 definition, the plan-approval source sentences, the grant-row parenthetical and the two-channel QA wording.

## Conflict decisions (no whole-side choice)

1. `WORKER-CONTRACT.md`, WC-17 line (markers :67/:69/:71). Both sides edited the same line. Kept integration's line whole (including its closing sentence that WC-17 governs only a worker's own ask and that the coordinator's own `/sc:implement <plan>` after a passing review is standing order O1, not a WC-17 ask). Inserted production's one added sentence ("The approval the coordinator carries in that reply is the GitHub evidence the issue-pipeline rules accept or, once the dashboard answer path is released, the person's dashboard response as WC-3 defines it; the coordinator's own word is never the approval.") at the position production put it, before "A mismatch is refused". A script check confirmed that production's line, minus that sentence, equals integration's line up to its last shared word, so nothing else of production was dropped. All six own-ask steps are kept. Exactly one line starts with `- **WC-17.`.
2. `WORKER-CONTRACT.md`, Issue pipeline duties (markers :438/:477/:482 in the unmerged file). Kept integration's side whole (about 38 lines of later coordinator rules and the Completion bullet, which production left equal to the merge base: `worker-base.txt:302` equals `worker-production.txt:308`). Added to integration's Plan approval bullet the two sentences production added ("The approval is the GitHub evidence `stage-status` accepts or, once the dashboard answer path is released, the person's dashboard response (WC-3), never the coordinator's own word. Reading a dashboard response in this flow is a code follow-up: `approval_record` accepts only the label, comment and reply channels today."), copied from the production line by script, not retyped. Inserted production's grant-row parenthetical "(a grant row is recorded from the person's confirmation as WC-3 defines it)" inside integration's Never bullet after "post an issue write without that issue's grant row" and before "; start closeout or cleanup", so the bullet still ends with its settlement-limit sentence. Production's Route B bullet equals integration's, so one copy remains.
3. `qa.md` Ruling paragraph (markers :254/:256/:258), source and plugin copies. Took production's two-channel text (WC-3 reference, dashboard release timing, the "never counts" reference) and inserted integration's commit-boundary clause after "reason and cost-if-wrong": "; when the current `run` line is `on`, the cost-if-wrong says that the accepted task will be committed at the next boundary (the Ruling itself still authorizes no commit, `refs/ledger.md`, Ruling section)". The eligibility sentence is identical on both sides and appears once. The paragraph stays one line. Source and plugin copies are byte-identical (`cmp`).

All three edits were made by two small stdlib scripts (`/tmp/ironclaude-resolve-wc.py`, `/tmp/ironclaude-resolve-qa.py`, not kept in the repo) that assert every marker line, extract the production sentences from the file itself and fail on any mismatch.

## Automatic merges inspected (all production-only changes, integration unchanged there; all kept)

- `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`: one line, the dashboard-response wording at the E-HALT-QA step. Pair equal (`cmp`).
- `src/superclaude/skills/sc-implement-protocol/SKILL.md` and plugin mirror: the `E-NO-RULING` row now names both channels. Pair equal.
- `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` and plugin mirror: Ruling line wording and a dashboard-provenance example. Pair equal.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`: three rows refreshed to name the dashboard channel. Not edited by this task. Known Note (review N4): its cite `WORKER-CONTRACT.md:57-62` and `:57-63` no longer matches the definition's lines (it sits at `:60-65` in this file); inherited from production, left unfixed as the plan forbids unrelated edits.
- `tests/skills/test_confirmation_channels.py` (+147 lines, production's new file content), `test_implement_severity_static.py`, `test_task_workspace_lifecycle.py`, `test_worker_contract.py`: production test changes, kept.
- Imported historical `.dev` task and reflect evidence from production is untouched by this task.

## Owner question recorded, not decided (review finding M5)

Production's WC-3 says a person's confirmation counts only as their own chat message in the current conversation or a dashboard response, and never a coordinator's relay (`WORKER-CONTRACT.md:60-65`). Integration's "Owner standing orders" (O1 to O9, `WORKER-CONTRACT.md:314-328`) record the owner's dated advance authorizations to the coordinator, and line 328 says "No order changes WC-3 and WC-13 ... or the grant-row rules of 'Issue pipeline duties'." Read together, the text is consistent: the orders are standing authorizations quoted in the contract, and every new Ruling, grant row, pass record or plan approval still needs WC-3's channels. Separate from this text, the coordinator's own memory notes (not part of the repository) say the owner said on 2026-12-02 that a coordinator relay counts as confirmation; that would conflict with WC-3's "never counts" list. This merge does not change any wording for it. The owner decides whether the two conflict.

Owner answer, relayed (recorded as received, not applied here): COORD-IronClaude relayed on 2026-12-08, quoting the owner's words typed in the coordinator's chat at 00:38 UTC: "Coordinators relaying confirmations from their chat sessions from the user specific to what needs confirmed also counts. Refactor accordingly". This is "relayed by COORD-IronClaude; not typed to this session", and this worker has not verified it with the owner. It states a third confirmation channel (a coordinator's relay that is specific to exactly what is being confirmed), which WC-3 as merged does not have. Resolution of M5 for this merge: the two-channel WC-3 text and the standing orders stay exactly as merged, with no wording change. The refactor to three channels is not part of this sync; the coordinator withdrew it from this job and will run it as a separate job with its own mandate if the owner approves.

## Not run here

No commit, push, tag, release, shared install, or live check. See `local-checks.md`.
