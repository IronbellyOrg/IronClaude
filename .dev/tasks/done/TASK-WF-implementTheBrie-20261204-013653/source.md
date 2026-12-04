Implement the brief at /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/pragmatic-open-asks.md (read it in full; all 10 points are required). Add the open-questions rule to src/superclaude/output-styles/pragmatic.md (new section "Open questions at the end of every reply" between "Status and wrap-ups" and "Response templates"; one-line addition to the response-length bullet saying the block does not count; templates intro plus the four response-template examples show the block; chosen form: the block is ALWAYS present, with "None." when nothing waits; file .dev/open-asks.md at the repo root, never committed, kept out of git through the file named by `git rev-parse --git-path info/exclude`; subagents and workers never keep the file and return their questions to their parent). Sweep exception: keep the four sub-bullets of the "EVERY response includes a DONE / NEXT table" rule as exactly one primary bullet plus four sub-bullets and keep every pinned phrase; only append one sentence to the "Sweep chat-summary exception" sub-bullet saying the open questions block is still required at the end of that reply. Mirror the same one sentence in src/superclaude/skills/sc-sweep-protocol/SKILL.md "Final reply" (the skill must not contain the words stop, retry, release, merge or removal, and the style/skill common pins in tests/commands/test_sweep_command.py must keep passing). pragmatic-subagent.js needs no change because it injects the whole style. Tests: add tests/commands/test_pragmatic_open_asks.py (pure file-content pins, same shape as tests/commands/test_pragmatic_plain_english.py) and update tests/commands/test_sweep_command.py only where the new sentence needs a pin; keep the counts it pins ("non-exempt example" x4, "| Status | Result |" x4, "| NEXT | None. |" x2). Add a CHANGELOG.md [Unreleased] entry. Run uv run pytest on tests/commands/test_pragmatic_plain_english.py tests/commands/test_sweep_command.py tests/skills tests/cli/test_install_user_setup.py tests/cli/test_install_keep.py, then make sync-dev and make verify-sync. No em or en dashes in the style text. Branch is clayphi/pragmatic-open-asks, already based on origin/integration. Do not commit, push or open the PR in the plan: the session does that after implementation.

---

## Referenced brief (verbatim copy of /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/pragmatic-open-asks.md)

# Brief: add the open-questions rule to the Pragmatic output style (IronClaude)

Owner: Clay. Written 3 Dec 2026 by his coordinator session. Clay approved this change in chat.

## Goal
Every top-level session (and the coordinator) ends every reply with every question still waiting on the user, in full, and keeps that list on disk so it survives a crash or a context summary. Today this works only in one session, through two private memory notes; it must work for everyone through the shipped style.

## Where
Source: `src/superclaude/output-styles/pragmatic.md` (the installed `~/.claude/output-styles/pragmatic.md` is overwritten from it on install; never edit the installed copy). Also update every test, sync copy or doc that pins the style's text, and `pragmatic-subagent.js` only if needed (see "Subagents").

## The rule, as it must behave (all points required)
1. **Every reply ends with the open questions block,** as its last part, after the DONE / NEXT table. This includes one-line replies, status sweeps, replies about something else, and items the user discussed minutes earlier. The block does not count toward the response-length limits, the same as the table.
2. **Each question is complete on its own:** what the thing is in plain words (never an issue or pull request number alone: the plain name first, the number after it), the background in a line or two, the options, the recommendation, and one line per possible answer saying what that answer does ("Yes: ..." / "No: ...").
3. **Never point elsewhere:** no "see my earlier message", "waiting on you", "your answers to the five questions", and never ask the user to read a terminal, log or file to find what is needed; quote it.
4. **On disk:** keep the list in `.dev/open-asks.md` at the repository root (create it when the first question is asked). Write the entry when the question is first asked; read the file before every reply. Remove an entry only when the user answers it or says it has been handed to someone else (then drop it for good). Decide and state in the style whether the file is committed (recommendation: never committed, it is live working state; say how it is kept out of git).
5. **Only own work:** list only questions about work this session started or was assigned; never another session's items.
6. **Ask in plain chat,** not with a question tool.
7. **Fits the existing rules:** "ask exactly one new question" and "decisions one at a time, never a batched table" still hold for NEW questions; the block re-lists already-asked ones, each as its own numbered item, never as a table.
8. **Sweep exception:** the sweep chat-summary exception today strips all advice from the coordinator's `/sc:sweep` reply. Make the open questions block allowed (required) in that reply too, because that reply is often how the coordinator talks to the user. Keep the rest of that exception unchanged.
9. **Subagents:** the rule binds the session that talks to the user. A subagent or worker never keeps `.dev/open-asks.md`; it returns its questions to its parent.
10. Update the response templates and their examples so they show the block (with a "None" form when nothing is waiting, or state that the block is left out when empty; pick one and say which).

## Why (for the PR description)
The user reads only the current reply and never scrolls up. On 2 Dec 2026 eighteen questions asked once in a long reply were never seen; on 3 Dec he was asked twice about items named only by number. Repeating every open question in full at the end of each reply fixed both, and he asked for it to become standard.

## How to work
- Follow IronClaude's CLAUDE.md routing: if the change exceeds 5 edits or one source file plus its test, run `/sc:workflow` then `/sc:implement`; otherwise edit directly and run the related tests.
- Branch `clayphi/pragmatic-open-asks` from `origin/integration`. Run the tests that pin the style and `make verify-sync`.
- Write the style text in the style's own voice: plain English, no em or en dashes, short rules.
- Commit, push the feature branch, then `/sc:pr-submit --monitor 3` into `integration`. Fix High, P1 and security review findings; answer and resolve the rest. Never merge, never force-push.
- When done, write `.dev/issues/pragmatic-open-asks/result.md` in the worktree (outcome, pull request link, what changed, anything not done) and then tell the coordinator in your terminal that the pull request is open.

---

## Revision 1: findings from the review of the first plan

The first plan for this request (package TASK-WF-implementTheBrie-20261204-002743) was reviewed by two independent reviewers and a debate. The review report is at .dev/reflect/pre-pragmatic-open-asks-20261204003145/REPORT.md and the merged findings at .dev/reflect/pre-pragmatic-open-asks-20261204003145/adversarial/merged-output.md. The new plan must fix every blocking finding below and must not repeat any of the medium ones.

Blocking findings to fix:
- Final status check (old Task 7, last criterion): the check "git status --short lists only these paths" fails on a correct run because the untracked reflect run folder .dev/reflect/ and later .dev/issues/ also appear. Check tracked paths only (git diff --name-only HEAD must list only the six implementation paths) and allow untracked paths only under .dev/.
- CHANGELOG install sentence (old Task 7): "refreshed by a new install" is false. src/superclaude/cli/install_user_setup.py:96-111 and 135-138 keep an existing file unless the install is forced; the entry must say the installed style is refreshed by `superclaude update` or `superclaude install --force`, not by a plain install and not by `make sync-dev`.
- Block-last placement is not pinned (old Task 2 criteria and Task 5 test): checks that compare the block with the first `| NEXT |` still pass if the block sits between the table and the body in the Wrap-up and Multi-point examples. The criteria and the test must pin the block after the last body line of every example.
- Skill lines that still read as a ban (old Task 4 and Task 6): src/superclaude/skills/sc-sweep-protocol/SKILL.md line 26 ("the counts and the path alone") and line 35 ("only the summary counts and the report path are printed") must be reworded to include the block. Line 35 is pinned twice in tests/commands/test_sweep_command.py (the pins "conditions-are-conjunctive" at lines 204-210 and "exempt-reply-is-counts-and-path" at lines 250-255), so the test task must update both pins and must not say "change nothing else in the file".
- User guide line 626 (old Task 4): docs/user-guide/commands.md line 626 says the coordinator's short chat reply "prints the counts and the path alone"; it must be updated together with line 618.
- Pinned sentences that conflict with "block is last": src/superclaude/output-styles/pragmatic.md line 22 ("in any other response it closes the response", pinned at tests/commands/test_sweep_command.py:565-568) and line 25 ("Non-exempt replies keep the ordinary table and its placement", pinned at lines 375-378) must stay as they are, and the new section must say that where another rule says something ends or closes the reply, the block still follows it, and that a block reading "None." is not padding (pragmatic.md line 67 forbids empty fields and filler closers).

Medium findings the new plan must not repeat:
- The block heading must not contain the phrase "waiting on you", which the section itself bans. Rename the heading (the first plan used "Open questions waiting on you:" at five places) and change Tasks, criteria and tests together.
- The skill sentence must carry the same carve-out as the style sentence (the recommendations and answer lines inside the block are not the advice the exception leaves out), because src/superclaude/skills/sc-sweep-protocol/SKILL.md line 61 ("Recommend anything ... to the reply") is pinned at tests/commands/test_sweep_command.py:482-485.
- The new test must pin the removal rule, the create-and-write-when-first-asked rule and the parts of each question (background, options, recommendation, answer lines), not only the heading and the file name.
- The plan must name an owner for .dev/issues/pragmatic-open-asks/result.md and for the message to the coordinator: the session after the pull request exists.
- The final verification must not ask for a comparison with a "clean origin/integration checkout" without a safe method (a raw git worktree add is not allowed in this repository): require each failing test to be reported with its output instead.
- The new section's first bullet and the templates introduction must be scoped to the top-level session, because src/superclaude/hooks/scripts/pragmatic-subagent.js injects the whole style into subagents. The bullet about workers should point to the `DECISION NEEDED:` line of the worker contract (src/superclaude/core/WORKER-CONTRACT.md line 67).
- A missing .dev/open-asks.md must be said to mean that no question is open.
- Counted text: the phrase "Except for the sweep chat-summary exception above," must occur exactly 6 times in the style and never in the primary rule, the primary rule must stay one bullet plus four sub-bullets, "non-exempt example" must occur exactly 4 times (never write "non-exempt examples"), "| Status | Result |" 4 times and "| NEXT | None. |" twice (tests/commands/test_sweep_command.py lines 552-556, 622-624 and 627-632).

Facts to keep: the Wrap-up paragraph's pinned prefix "governed solely by the `#### Status and wrap-ups` section above" stays, but the paragraph must not claim that section governs the open questions block; the exempt sweep reply has no table, so the templates introduction must say the block follows the counts and the report path there.

## Revision 2

- Replaces package: TASK-WF-implementTheBrie-20261204-011124 (archived under .dev/tasks/archive/TASK-WF-implementTheBrie-20261204-011124/)
- Review report: .dev/reflect/pre-pragmatic-open-asks-r2-20261204011339/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
