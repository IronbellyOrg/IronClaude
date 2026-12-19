# Findings: issue #801 (C20) Limits and escalation rules: file deletion, skill and agent deletion, scope questions, transcript cap, credentials

Checked 2026-11-24 against master (HEAD f2894fc44). Plan files read read-only from /home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/ and the per-row analysis /home/coder/workspaces/IronClaude/.dev/implement/reference-our-research-a-3463b8ef/sections/section-09.md and section-10.md. Static command run: `/sc:analyze src/superclaude/cli --focus architecture --depth quick --unattended --report-dir .dev/issuecleanup/a716/7/analyze` (report: /home/coder/workspaces/worktrees/IronClaude/Analyze716/.dev/issuecleanup/a716/7/analyze/analyze-report.md).

## Relevancy

The rules are still wanted, but nothing exists to attach them to.
- `refuse(argv)` is not built. A search of src/ for `refuse(`, `refuse_argv` and a coordinator verb group found only unrelated hits (src/superclaude/cli/issue_watch/record.py:451 `_refuse` for state transitions, src/superclaude/cli/issue_pipeline/cli.py:201 `release-worker`). SPEC.md:62 lists `refuse(argv)`, `escalate`, `merge-gate`, `answer-check` and `report-entry` as "NOT BUILT anywhere".
- The plan does hold a place for it: FR-26 (SPEC.md:228) "a closed `refuse(argv)` list with a failing test per pattern", stage S13 (SPEC.md:497) with `tests/coordinator/test_refuse_argv.py`, decision D8 "closed 'may do' list, `refuse(argv)`: ADOPT+CHANGE" (SPEC.md:459). The plan does not give the list's contents (section-10.md:369), which is the gap C20 fills.
- The nearest controls on master are different mechanisms: the launch-level guard hook (src/superclaude/hooks/scripts/launch-level-guard.sh) blocks classes of launched-session commands, and WORKER-CONTRACT.md:238 bars removing a worktree or branch with unmerged work, open PR or uncommitted changes "without the user's instruction". No code caps a session read at 200 messages (src/superclaude/cli/sweep/probes.py reads a 256 KiB transcript tail, probes.py:865, a size cap and not a message cap). No code refuses `coder`, `systemctl` or `orca automations ...`.
- Per row: S10-F47 and S09-F10 overlap (both are the `rm` rule); S10-F47 adds refusals of `rm` of a skill or agent file the issue does not name, `rm -r` of a worktree, branch deletion, and another person's data or a worktree or session the coordinator did not start (section-10.md:371-372). S09-F14, F16 and F27 are not covered; S09-F34 is not covered.
- Escalation rows 5 and 8 refer to the nine-row "what reaches the person" list. The plan adopted that list only as an inventory and for the notice step (DECISIONS.md:302, SPEC.md:258 FR-47). The row numbers match the per-row analysis (section-09.md:118 row 5 for skill or agent deletion, :137 row 8 for scope); Clay's own design text was not read.
- No PR implements any part. No later PR (#707, #729) touches these rules.

## Value

- Gives: a closed, testable limit set so a coordinator cannot be driven into deleting someone's files, a skill or agent, a shared branch, or changing credentials or the machine through a verb. The PR 682 incident (a contract edit that deleted recent work and passed because no path rule saw a pure deletion, VERDICT D16:99 point 3) is the reason S09-F14 matters.
- Depends on it: S13's test file, the merge gate (C16/C17) for the "held entry naming row 5", and the playbook C12 for the question order.
- Without it: the coordinator's only limits are prose in WORKER-CONTRACT.md and the owner's chat. Honest limit of the feature itself: `refuse(argv)` sees only commands the verbs run; a command typed in the coordinator's own shell stays unseen (VERDICT QG3:61, DECISIONS.md:847). So even when built it narrows, it does not close.

## Contradictions

Partial, on four rows:
- S09-F10/S10-F47 (allow `rm` of ordinary files): FR-39 (SPEC.md:241) says the cleanup script never uses `rm`, `--force`, `-D`, `prune`; DECISIONS.md:504 says "Nobody removes by judgment. A removal is decided only by the nine rules of issue 687"; WORKER-CONTRACT.md:238 bars removal of worktrees holding unmerged work. The item's own watch-out admits "ordinary files" is undefined and that ruling 25 is Clay's, not shown to be an owner ruling (VERDICT QG4:14). An allow side is not itself a contradiction: D8 is a closed "may do" list plus `refuse(argv)` (SPEC.md:459; section-10.md:370 "closed 'may do' and 'may never do' lists in `limits.py`"). The open point is an owner question: which files count as "ordinary files" of the coordinator's own work. Recommend: ask the owner to define it before the allow side is built; until then the refusals (all other `rm` forms) can be built alone.
- S09-F34 (refuse `orca automations create|edit|remove|run`): consistent with the zero-setup decision (cron plus one dispatcher, memory note zero-setup-watcher-decisions.md; DECISIONS.md:198 on automations being a toss-up) and no contradiction was found, but the owner or a person may need to run these verbs by hand: the refusal must apply to the coordinator's verbs only.
- S09-F27 (200-message cap): the number 200 is Clay's with no measurement (section-09.md:237, UNVERIFIED), and the item names a "session-read call" that does not exist in master or in the plan (the plan reads transcripts through the sweep, FR-45, SPEC.md:256). Not a contradiction, but an undefined target.
- S09-F14 (hold when a PR deletes a skill/agent the issue does not name) agrees with VERDICT D16:99 point 3, which says the written rule, the hold and the tripwire are the only cover, so it is wanted; but it depends on the merge gate (C16, #797).
Other checked, none found: CLAUDE.md rules, WORKER-CONTRACT.md:183-191 (never act on silence).

## Conflicts with other open issues

- #787 C6 (verbs per step checked against the refusal list): blocked by / overlap. C6's test needs C20's list; C20's list needs C6's per-step verb set. Same S13 stage.
- #785 C4 and #791 C10: related, they also rely on the same `refuse(argv)` list (#785: the list must not widen when Orca's skill text changes; #791: refuse typing into a busy terminal).
- #793 C12 (playbook and answering questions): overlap. S09-F16 (the order a worker's question must fail: issue, code, docs, web, then row 8) is the question-answering rule; the item says "read together with C12". Move S09-F16 into #793 or keep and cross-link.
- #797 C16 and #798 C17 (merge gate, safety files list): S09-F14's held entry needs them; blocked by.
- #808 C27 and #802 C21: both mention secrets; C20 S09-F34 refuses credential changes, C21 masks secrets in text. Compatible.
- #698 (release-worker and plan-approval checks rest on text matching): related risk. Same weakness (text-pattern guard, best effort); C20's rules inherit it.
- #702 and #723 (protect master): related, not in conflict; they close the shared-branch risk that S10-F47's "never delete a shared branch" only narrows.
- #771 (post-merge finish, worktrees): S09-F10 deletion rules must match `/sc:worktrees` safety rules (src/superclaude/commands/worktrees.md); related.
- #322 (fixed worktree write boundary across tools and agents): overlap in intent with the "inside its own work area" test of `rm`.

## Recommended priority

P2: safety controls that ride on the S13 refuse list, so they should be settled before the coordinator is enabled, but nothing can be built before S13 exists.

## Recommended complexity and size

medium, M: five separate rules with different homes (argv list, merge-gate hold, question procedure, read cap, credential refusals), each needing its own test, and two need an owner definition first.

## Suggested action

keep open with changes: (1) merge S10-F47 into S09-F10 as one `rm` rule and keep S10-F47's extra refusals; ask the owner to define "ordinary files" before the allow side is built, and build the refusals first; (2) name the call that reads sessions for S09-F27, or move the cap to the sweep reader; (3) move S09-F16 to #793 (C12) or cross-link it.
