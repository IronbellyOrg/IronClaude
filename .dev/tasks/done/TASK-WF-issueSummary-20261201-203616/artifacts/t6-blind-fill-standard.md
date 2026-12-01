<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: not known: <what was searched>" for a part you could not find out, and "N/A: <reason>" for a part with nothing to say; never guess and never delete a part. Priority, the plan and Done when are never N/A. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (the factors and the tier table are in ~/.claude/ISSUE-TIERS.md). Never write the literal markers sc:issue:claim or sc:issue:accuracy-check in a comment. -->

## [HUMAN]

**TL;DR.** The `/sc:issue` skill uses two different phrases for "this value is unknown": "Not known yet" in its four issue templates and "N/A: <reason>" in the new core issue templates, so a reader or a checker meets two rules for the same thing. **You are asked to answer two questions: whether to unify the two phrases now, and if so which one wins.** Nothing is changed yet; unifying would touch about ten files and one pinned test constant, so the agent suggests keeping both for now.

**Priority.** Low: the difference is wording only, nothing fails today and no other work is blocked.
- Urgent: data loss, a security exposure, or a broken release or gate with no workaround.
- High: a documented command or gate fails, or other work is blocked.
- Medium: degraded behaviour with a workaround, or a planned feature.
- Low: cosmetic, wording or docs only.

**Decisions: 2 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do. Write "N/A: no open decision" instead of the table when there is none.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Do we unify the two "unknown value" phrases now, or keep both? | `D1-a`: unify now (about ten files and one pinned constant change). `D1-b`: keep both and write down in the design doc why there are two. `D1-c`: leave it as it is. | `D1-b`, because the two phrases live in different template families and the change is wide for a wording gain (Agent triage) | OPEN. N/A: no dependency |
| D2 | If D1 is D1-a, which phrase wins? | `D2-a`: "Not known yet" wins; the three core templates change. `D2-b`: "N/A: <reason>" wins; the four skill templates, the three worker agents, the skill docs and the pinned constant change. `D2-c`: leave it as it is. | `D2-a`, because it changes the fewest files (3 core templates against about 25 files that mention "Not known yet"), but it loses the "what was searched" detail (Inference) | OPEN. Moot unless D1 is D1-a |

*Written 2026-12-01 by an agent filling a sample case. Owner: clayphi (INFERRED from the branch name).*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-01 UTC), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Get the owner's answer on D1 and, only if D1 is D1-a, on D2.
- G2: After the answer, make the issue templates say one consistent thing about unknown values, or record why two phrases exist.
- N1: Do not change any template, agent file, test or the pinned constant before the owner answers.
- N2: Do not touch the rule that the three plan sections (Priority, Fix approach, Test plan) may never say "Not known yet"; it stays whichever phrase wins.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The four skill issue templates use "Not known yet" many times (22, 15, 19 and 9 lines in bug-complex, bug-simple, feature-complex, feature-simple). | VERIFIED | `grep -c "Not known yet" src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md` |
| F2 | The three core issue templates use "N/A: <reason>" and "N/A: not known: <what was searched>" and do not use "Not known yet". | VERIFIED (volatile: the three files are modified and uncommitted) | `grep -c "N/A: " src/superclaude/core/ISSUE-BACKLOG.md src/superclaude/core/ISSUE-HANDOFF.md src/superclaude/core/ISSUE-STANDARD.md` |
| F3 | About 25 files outside `.dev/` contain "Not known yet", counting templates, three worker agents, skill docs, design docs, tests and fixtures. | VERIFIED | `grep -rlF "Not known yet" src tests docs` |
| F4 | One pinned constant, `PLAN_SECTIONS_RULE`, spells the rule with "Not known yet" and is checked against `refs/create.md`. | VERIFIED | `grep -n "PLAN_SECTIONS_RULE" tests/skills/test_issue_worker_agents.py tests/skills/test_issue_protocol.py` |
| F5 | `test_issue_protocol.py` rejects a draft whose section says "Not known yet" (checker at lines 770 to 833). | VERIFIED | `grep -n "Not known yet" tests/skills/test_issue_protocol.py` |
| F6 | `test_issue_body_templates.py` pins the text "N/A: not known: <what was searched>" in the core templates. | VERIFIED | `grep -n "N/A: not known" tests/cli/test_issue_body_templates.py` |
| F7 | The "about ten files" count in the sample case (4 skill templates, 3 worker agents, `refs/create.md`, the design doc, the tests) is the owner's estimate; the exact list was not built. | INFERRED | `grep -rlF "Not known yet" src/superclaude docs/designs tests/skills tests/cli` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. Only a read-only count of both phrases was run (F1 to F3).
- **Rejected.** N/A: none.
- **Proposed.** Keep both phrases (D1-b) and add a short note in `docs/designs/sc-issue-command.md` saying which template family uses which phrase and why; about 3 changed lines in 1 file. Drawback: a reader still meets two phrases. Rollback: revert the note, `git revert <commit>` after it is committed. Effort: 0.5 hours (INFERRED).
- **Steps (a proposal until the owner answers).**
  - Step 1: Owner answers D1, and D2 if D1 is D1-a. Touches no file.
  - Step 2 (if D1-b): Add the note to `docs/designs/sc-issue-command.md`. Touches that one file.
  - Step 3 (if D1-a and D2-a): Replace "N/A: <reason>" with "Not known yet" in `src/superclaude/core/ISSUE-BACKLOG.md`, `ISSUE-HANDOFF.md` and `ISSUE-STANDARD.md`, and update `tests/cli/test_issue_body_templates.py` (F6).
  - Step 4 (if D1-a and D2-b): Replace "Not known yet" in the four skill templates, the three worker agents, `refs/create.md` and `SKILL.md`; update `PLAN_SECTIONS_RULE` in `tests/skills/test_issue_worker_agents.py` and the checker in `tests/skills/test_issue_protocol.py`. Touches about ten files.
  - Step 5 (if D1-a): Run the tests and `make verify-sync`, then open the pull request.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `docs/designs/sc-issue-command.md` (the D1-b path only; a D1-a path needs a new file list agreed with the owner after D2 is answered); keep the diff under 30 changed lines.
- `tests/skills/test_issue_worker_agents.py`: holds the pinned constant `PLAN_SECTIONS_RULE` (line 34); do not edit unless D1-a with D2-b is answered.
- `src/superclaude/core/ISSUE-STANDARD.md`: the new core template, uncommitted; do not edit unless D1-a with D2-a is answered.
- Related issues and pull requests: #651 is named in a test comment as the origin of the plan-sections rule; its state was not read (UNVERIFIED). N/A: no other related item found.

## Done when

- [ ] The note exists and names both phrases and the template family of each: `grep -n "Not known yet" docs/designs/sc-issue-command.md | grep -n "N/A"` prints at least one line.
- [ ] N/A: no automated test fits a docs-only note, and the manual check is: run `git diff docs/designs/sc-issue-command.md` and confirm the added lines say why two phrases exist and which family uses which.
- [ ] Tests, lint and sync pass: `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_issue_worker_agents.py tests/cli/test_issue_body_templates.py -q && make lint && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: both phrases exist side by side and no file has been changed for this question. Your first output is a recommendation to the owner (clayphi) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `grep -rlF "Not known yet" src tests docs | wc -l`: expect about 25; a very different number means the files changed and F3 and F7 need a re-count.
2. `grep -n "PLAN_SECTIONS_RULE" tests/skills/test_issue_worker_agents.py`: expect the definition near line 34; a missing line means the constant moved.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Never pass `--issue` or `--pr` Orca link flags for this repo, and never touch `SuperClaude-Org/SuperClaude_Framework`; never stage anything under `.claude/` except `.claude/settings.json`.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** The exact list of "about ten files" (F7); the state and wording of issue #651; whether the worker agent files carry the plan-sections sentence verbatim (INFERRED from the test comment, not read line by line); the effort estimate of 0.5 hours.

## [/AGENT]

<!-- issue-template: standard -->
