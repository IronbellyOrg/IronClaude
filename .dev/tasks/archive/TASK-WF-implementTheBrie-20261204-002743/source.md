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
