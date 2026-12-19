# Findings: issue #800 (C19) Settle each worker at the end: release or retain its terminal

Checked 2026-11-24 against master (HEAD f2894fc44, worktree ironbelly/Analyze716). Plan files read from /home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/ (read only). Static command run: `/sc:analyze src/superclaude/cli --focus architecture --depth quick --unattended --report-dir .dev/issuecleanup/a716/7/analyze` (report: /home/coder/workspaces/worktrees/IronClaude/Analyze716/.dev/issuecleanup/a716/7/analyze/analyze-report.md).

## Relevancy

The need is real and nothing on master meets it.
- Orca ships the verbs the item names. `orca orchestration worker-release --dispatch <id>` ("Release the terminal of one settled supervised worker"), `worker-retain --dispatch <id>` ("Keep one supervised worker terminal live for debugging") and `worker-list --run <id> --terminal-state <active|reclaimable|retained|release_pending|release_unknown|released>` all answered `--help` here (read live, Orca CLI shim at /home/coder/.config/orca/linux-orca-cli-shim/orca).
- Master's only rule is one sentence: "After `worker_done`, the coordinator opens the contract, then releases or reuses the worker." (src/superclaude/core/WORKER-CONTRACT.md:94). It names no verb, no check and no recorded reason. The installed copy ~/.claude/WORKER-CONTRACT.md is byte-identical (diff, same commit 784254002).
- WORKER-CONTRACT.md:183-191 forbids releasing on silence, a passed deadline or screen text alone. That is consistent with the item (release only after `worker_done` is handled).
- Read-only code only: src/superclaude/cli/sweep/classify.py:491 reads `terminal_state == "reclaimable"` with `next_action == "release"` and reports "could not determine" for the terminal; src/superclaude/cli/observe/view.py:133 counts the four source states. Neither calls `worker-release`. A search of src/ for `worker-release`, `worker-retain` and `--terminal-state` found no caller.
- There is no coordinator skill or verb group on master (no `sc-coordinator-protocol` in src/superclaude/skills, no `coordinator` or `orchestrator` command group in src/superclaude/cli). The plan lists the coordinator command and verbs as "NOT BUILT anywhere" (SPEC.md:62). So the item has nowhere to land until the skeleton (#782 C1, #787 C6) exists, or until the duty is written into the contract.
- PRs and commits: no PR implements this. PR #707 (watcher baseline, 2ea524514) and PR #729 (policy, 56574824) do not touch terminal release. Open issue #771 (post-merge finish) asks for a related duty (see conflicts).
- Change needed in the item: its done-when watches only `reclaimable`. Orca has two more not-yet-settled states, `release_pending` and `release_unknown`. A run that ends with a row in either state is not settled.

## Value

- Gives: every finished fixture run ends with no terminal left idle in Orca, or a written reason for each kept one. This stops leaked terminals that Orca still counts, and gives the sweep and dashboard a clean "settled" signal (sweep.safe_to_close currently can only say "could not determine" for a reclaimable terminal, classify.py:491-493).
- Depends on it: the sweep's closing check, the return contract in C3 (#784, "reports what C19 settles", per the #716 build order), and the end of the coordinator's loop (WORKER-CONTRACT.md:290 "keeps watching its Run until every Task ... is settled").
- Without it: terminals stay open after work ends. The cost is small per terminal (memory, clutter, sweep noise) but it grows with the number of workers, and the contract's wording "releases or reuses" stays untestable.
- Risk if built wrong: Orca closes the terminal and the Task goes back to `ready` (owner memory note orca-coordinator-rebind-after-resume.md), so release must come only after the Task is completed and the result admitted. UNVERIFIED on this host (not run; no live worker was available).

## Contradictions

none found with a decision. Three points to keep straight:
- Name clash, not a conflict: Orca's `worker-release` (terminal accounting) versus the plan's `release-worker` (guard approval file, issue #698). SPEC.md:762 is the Appendix B bullet on issue 698 and is not a rule about terminals, so the item's evidence line cites the wrong thing; it only supports the name warning. The launch-level guard matches `*release-worker*` and `*release_worker*` as tampering (src/superclaude/hooks/scripts/launch-level-guard.sh:455); `worker-release` does not match those patterns, but whether the guard ever sees coordinator commands is UNVERIFIED.
- "Never `worker-stop` or `worker-abandon`" is consistent with WORKER-CONTRACT.md:183-191 and FR-40 (SPEC.md:242, never interrupt a worker).
- Reuse: WORKER-CONTRACT.md:94 allows reusing a worker, and the hand-back item C18 (#799) reuses a worktree. #799 says the round-n worker starts "only after the old worker is final and its terminal released", so a hand-back round is a reason to release first, not to retain. `worker-retain` is for debugging and needs a written reason. No decision file forbids either.

## Conflicts with other open issues

- #771 (wire /sc:closeout and /sc:worktrees into the coordinator's finish): overlap. Both are "end of a worker's life" duties in "Issue pipeline duties". Closeout settles the issue, report entry and the worker's Orca Task after a merge; C19 settles the terminal after `worker_done`. Different moments (before merge vs after merge), same file (WORKER-CONTRACT.md), so write them as one ordered finish list to avoid two edits fighting.
- #782 C1, #787 C6, #785 C4: blocked by (the skill and verb list must exist, and the verbs C19 uses must be on C6's per-step list).
- #786 C5 (Run lifecycle) and #792 C11 (valid worker_done): blocked by in the sense of the #716 build order (Run binding and the `worker_done` check come first; both are named as related items).
- #799 C18 (hand-back rounds): blocked by #800. Its "What to build" starts the round-n worker only after the old worker is final and its terminal released, which is C19's step.
- #784 C3 (return contract): blocks nothing but reports C19's result.
- #755 (coordinator created multiple Runs): the check `worker-list --run <id>` needs one known Run id; the #755 Run rule decides which.
- #766 (read workers show as Could not Determine) and #590 (sweep first live run): related read-side problems with the same terminal states; no conflict.
- #698: name clash only (see Contradictions). Open issue list checked with `gh issue list --state open` (200 rows).

## Recommended priority

P2: a real gap in the Phase 2 cluster, small, but it cannot start until the coordinator skeleton exists and the owner has not asked for it first.

## Recommended complexity and size

simple, S: one wave step plus one check (`worker-release` then `worker-list --terminal-state`), with a fixture test that needs Orca's real or faked JSON; the fixtures in src/superclaude/cli/observe/fixtures already show the row shape.

## Suggested action

keep open with changes: (1) the done-when must also fail on `release_pending` and `release_unknown`, not only `reclaimable`; (2) replace the evidence line SPEC.md:762 with WORKER-CONTRACT.md:94 and keep the name-clash warning; (3) state that release comes after the Task is completed and before any hand-back round (#799 needs the old terminal released first); use `worker-retain` only for debugging, with a written reason; (4) write the duty in the same ordered finish list as #771.
