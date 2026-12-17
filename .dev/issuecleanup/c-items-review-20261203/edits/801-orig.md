> **Updated 2026-12-03 after a relevance review.** None of the five rules is built on integration, but the text assumed a coordinator `refuse(argv)` list and coordinator verbs that do not exist: today the coordinator is the rule text in `src/superclaude/core/WORKER-CONTRACT.md` plus the launch prompt, and the skill that would own such verbs is issue 782 (now approved to go ahead). This update re-anchors the item on those, removes pointers to plan files that were never pushed, names the related issues and rules, and lists the questions the owner must answer. The original text is in the issue history.

## What was tried
This is item C20 of the coordinator issue #716 (next release: the features of issue 655 that the current plan does not cover), split out so it can be built and tracked on its own. Issue 655 was split into its 14 sections and one analyst per section classified every design feature against the unification spec and its decision record; this item is one of the features that were found missing. Nothing in this item is built yet. #716 stays the umbrella issue: its closing review holds the build order, the phases and the open owner decisions.

## Relevant files and links
- Parent issue: #716 (this item is a sub-issue of it). Sister issues of the split: watcher #717, TUI dashboard #718. Source design: #655.
- Where the rules live today: the coordinator rules are text in `src/superclaude/core/WORKER-CONTRACT.md` (section 4, Coordinator rules). No `refuse(argv)` function and no coordinator verbs exist on integration (the only `refuse` helpers are in `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` and are unrelated). A verb-level refuse list can only be built after the coordinator skill, issue #782, ships.
- Plan files: the plan this item was copied from (`SPEC.md`, `DECISIONS.md`, the debate verdicts, `FOLLOW-UPS.md` under `.dev/brainstorms/20261120-pr686-unify/`) and the per-section analysis (`.dev/implement/reference-our-research-a-3463b8ef/sections/`) were local files and were never pushed; they are not in the repository. The row ids and quotes below (S09-F10 and so on, `SPEC:241`, `V(D16):71`) cite them and cannot be checked from a clone. Read the review at the end of #716 and its owner comments instead, or ask the owner.
- Pull request 697 (closed unmerged revert of PR 682, replaced after PR 700 by PR 701) and the follow-up issues 698 and 699 come from the same review work.

## Related issues
- #716 (umbrella) and #782 (coordinator skill that would host the refuse-list verbs): the code half of this item waits for 782; coordinate the file layout and the verb names with it.
- #322 (design review: enforce a fixed worktree write boundary across tools and agents): overlaps the delete-inside-the-work-area rule (S09-F10, S10-F47); coordinate so the two do not define different boundaries.
- Already merged contract rules to extend, not duplicate: WC-18 (peer-first read-only question rule, PR 1065) is the nearest thing to the S09-F16 question procedure, but it covers questions to a peer coordinator only; the S09-F16 text here adds the order for a worker's question (issue text, code, docs, web search) and must name WC-18 so the two read as one. WC-19 (project scope of every listing, PR 1100) limits reads, not deletes or transcript size. The post-merge finish rule and worktree route (PR 1012) touch worktree removal (S09-F10, S10-F47 worktree part). The bounded API-error continuation message (PR 933) is the only existing bounded coordinator send rule and has no transcript cap.
- Related item: C12.

## Build order
Two parts that can ship separately; no requirement of the item is dropped:
- Part A, contract text, can be built now: the S09-F14 row 5 escalation, the S09-F16 question order and row 8 rule, and the S09-F27 200-message cap.
- Part B, refuse-list code and its tests: S09-F10, S09-F34 and S10-F47. It waits for #782.

## Done when
The item below is built, tested and checked against its own lines, or the owner records in chat that it is dropped. The text is copied from #716 with the wording of where the rules live corrected as described at the top.

### C20. Limits and escalation rules: file deletion, skill and agent deletion, scope questions, transcript cap, credentials (655 section 9, 10; rows S09-F10, S09-F14, S09-F16, S09-F27, S09-F34, S10-F47)
  - What to build: The refuse(argv) list (a coordinator check, built with the coordinator skill, #782) states which delete commands the coordinator's own verbs may run on ordinary files inside its own work area, and refuses all others.
  - Also in this item:
    - S09-F14: The coordinator escalates, naming the row, before it lets a worker's change delete a skill or agent file that the issue text does not name.
    - S09-F16: The coordinator has a written, ordered procedure that a worker's question must fail (issue text, code, docs, then web search) before it is escalated as row 8, and a rule that a scope change escalates only when it adds peripheral features.
    - S09-F27: The coordinator's session-read call never asks for more than 200 transcript messages and refuses a larger request.
    - S09-F34: The coordinator's refuse list refuses commands that change credentials or secrets, or control the machine (`coder`, `systemctl`, `orca automations create|edit|remove|run`), each with its own test.
    - S10-F47: The coordinator's `refuse(argv)` allows deleting ordinary files inside the worktree of its own work, refuses deleting a skill or an agent file unless the issue names it, and refuses any deletion of a shared branch, another person's data, or a worktree or ...
  - Done when: a test passes an `rm` of an ordinary file inside the declared work area and is allowed, and `rm` of a path outside it, of a worktree or of a shared branch is refused.
    - also: a fixture PR that deletes `src/superclaude/skills/x/` with an issue that does not name it produces a held entry naming row 5; the same PR with the issue naming it does not.
    - also: a test fixture with a question the issue answers produces no escalation; a fixture the issue, code, docs and a search leave open produces an entry naming row 8.
  - Related items (read together; the order is in the review at the end): C12
  - Research and debate results from our documents (these cite the unpushed plan files above):
    - S09-F10: SPEC:241 "(never `-D`, `--force`, `rm`, `prune`, remote delete)"; WC:237 "It never removes a worktree or branch that holds unmerged commits ... without the user's instruction".
    - S09-F14: V(D16):71 "Reversing or deleting someone else's merged work needs their written yes and a merger other than the author" (the nearest existing rule, a human-process rule).
    - S09-F34: V(QG3):61 "`refuse(argv)` sees only commands the verbs run (D:769), so a tag run in the coordinator's own shell stays unseen"; FOLLOW-UPS.md:22 "Rotating the exposed Orca token has no stage and is not a precondition of S17".
  - Watch out:
    - S09-F10: "ordinary files" is not defined in 655 or the plan; `rm` is exactly what FR-39 forbids for cleanup. Ruling 25 is Clay's ruling, not shown to be an owner ruling (V(QG2):63 says rulings 15, 27, 28 and 39 are Clay's; ruling 25 is "one of Clay's rulings 23 to 35" per V(QG4):14).
    - S09-F14: PR 682 deleted recent work with a single contract edit and passed because no gated path rule saw a pure deletion (V(D16):99 point 3); a path-based CODEOWNERS gate does not catch skill deletions outside the named paths.

## Open decisions for the owner
1. What does "ordinary files" mean for the delete rule (S09-F10, S10-F47)? Options: (a) "files tracked inside the worker's own worktree" (a plain definition, drop the word "ordinary"); (b) another definition the owner writes; (c) drop the delete rule from this item.
2. Is ruling 25 an owner ruling, or only one of Clay's rulings that the owner has not confirmed? Options: (a) confirmed by the owner, so the rule stands; (b) not confirmed, so the owner decides the rule afresh with the question above.
3. Do the "row 5" and "row 8" labels still match a table in the contract? No row of that number exists in `src/superclaude/core/WORKER-CONTRACT.md` or the skills on integration; the labels come from the unpushed plan. Options: (a) keep the labels and add the table to the contract as part of Part A; (b) replace them with the current WC rule numbers.

## Pick-up note
- Read the review at the end of #716 first: it holds the build order, the three phases and the owner decisions that gate this item. The related-item ids above (C numbers) refer to the sibling sub-issues of #716.
- The plan files named above are local files, not pushed and not in the repository; ask the owner for them if the quoted rows must be checked.

