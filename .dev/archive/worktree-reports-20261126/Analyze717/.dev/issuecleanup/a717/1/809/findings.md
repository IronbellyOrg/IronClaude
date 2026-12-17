# Findings for issue 809 (W1: Switch-on baseline and hand-over command)

Checked on master f2894fc44f6e68a7dd6a78c75f59683cb0b5acb9, 2026-11-24. Issue state: OPEN. Parent: umbrella #717.

## Relevancy

The first half of the need is already met on master by a different mechanism; the second half is real but has nothing to attach to yet.

- Half 1, "an already assigned and approved issue is never started at switch-on": `src/superclaude/cli/issue_watch/predicates.py:268-269` refuses any approval created at or before the store's creation time with the reason `approval_before_init`. The reason is a closed skip reason (`src/superclaude/cli/issue_watch/audit.py:68`) and is tested (`tests/issue_watch/test_predicates.py:253-263`). The guard first appears in commit 4c93b6c73 (the original poller, PR #447, 2026-11-08) and is carried by PR #707 (merged 2026-11-20T22:09:24Z). Edge: it compares the approval with the store's creation time, not the enable time, so an approval given between a failed first run and its retry (PR #759) is not baselined. Note: #717's own text calls the baseline part independent and says no row was found already covered; this finding contradicts that for the baseline half. What does not exist: a `seen` record, the reason `would_baseline`, and a dry-run line with that word (grep over `src`, `docs`, `tests` finds `would_baseline` nowhere).
- Half 2, `/sc:coordinator --take <owner/repo#N>`: there is no `/sc:coordinator` command on master (no file under `src/superclaude/commands` with that name; grep for `sc:coordinator` in `src` and `docs` finds nothing). The coordinator today is the standing session driven by `src/superclaude/core/WORKER-CONTRACT.md` and the Coder launch prompt. The issue says "once the coordinator command exists (plan stage S14)"; S14 is not built.
- The item's own warning (the baseline is "code in PR 686 that the plan adapts") is out of date: PR #686 is CLOSED unmerged (closing note: PR #707 is the design, uncovered features stay in #716 to #718) and PR #729 (merged 2026-11-23T01:51:59Z) recorded that the merged watcher is the design.
- UNVERIFIED: whether a `reset` or a recreated store moves `created_at` forward and so moves the baseline date (not read: `record.py` store creation path).

## Value

- Baseline half: protects the first enabled poll from launching old approved work. Master already gives that protection, so the remaining value of building a separate `seen` record is small (one more skip reason name, and one dry-run word).
- `--take` half: gives a person a way to hand an old approved issue to the coordinator. Without it, such an issue is skipped by the watcher (until a person removes and re-adds the approval, because `approval_of` takes the latest approval event) and otherwise the person must start it by hand (`/sc:issue --claim`). That is an inconvenience, not a break. Nothing else depends on it; #717's own order lists the `--take` check as waiting for the coordinator command.

## Contradictions

- `DECISIONS.md:162` (`/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/DECISIONS.md`): "Issues assigned before switch-on are marked 'seen' in PR 686 and never woken; an approved one needs `--take`." The only code that did this lived in PR 686, which was closed; the premise (PR 686 adapted) no longer holds, and the same word `--take` is written into the coordinator flag list at `spec/SPEC.md:84` (D08) and `spec/SPEC.md:226` (FR-24) with the `--wake` door. #716's 2026-11-24T14:23 review says the old wake, flag and build-order assumptions need reconciling before anything is built, so building `--take` now would contradict that instruction.
- `spec/SPEC.md:226-227` (FR-24, FR-25): grants have "one door (`--wake` or `--take`)". `--wake` rests on the wake transport that PR 686 carried (closed), so a lone `--take` is a half of a design that was not adopted. UNVERIFIED whether the owner wants `--take` kept without `--wake`.
- No conflict with `src/superclaude/core/WORKER-CONTRACT.md` was found in lines 292-303 (issue pipeline duties): the coordinator adopts only claims that exist in `dispatch.json`; a `--take` of an unclaimed issue is not described there.

## Conflicts with other open issues

- #716 (coordinator features): overlap and blocked by. `--take` is a coordinator command flag; the baseline half has no coordinator part. W1's hand-over check cannot be tested until #716 builds the command.
- #770 (watcher hands each claim to the coordinator): related, not a duplicate. A `--take` hand-over is the manual twin of the automatic hand-over #770 asks for; their interface should be settled together.
- #761 (potential gaps in watcher and coordinator): possible overlap on the "approval before init" and hand-over questions (UNVERIFIED: only its first sections were read).
- #813 (W5) and #822 (W14): none for the baseline half; W5 restarts rely on `created_at` staying the same, which is the same date the baseline uses.

## Recommended priority

P3: the dangerous case (starting old approved issues at switch-on) is already blocked by `approval_before_init`; what is left is a convenience flag with no command to live in.

## Recommended complexity and size

simple, XS for the part that can be built now (a `would_baseline` name in the dry run, if wanted); the `--take` part is medium and sized with #716, so overall simple, S.

## Suggested action

merge into #716: the part of W1 that is still unmet is the `--take` flag of `/sc:coordinator`; note in #716 that the baseline half is covered by `approval_before_init` (`predicates.py:268`) and that W1's dry-run acceptance (`would_baseline`) is dropped unless the owner wants the word. The owner decides.
