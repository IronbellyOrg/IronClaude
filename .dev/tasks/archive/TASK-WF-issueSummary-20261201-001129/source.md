# Summary: #963 [FEATURE] /sc:issue --create checks existing issues for duplicates, overlaps and dependencies before posting

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/963
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 28 hours
- spec-route: brainstorm - Complex, and seven open design questions (candidate search, who judges the kind, when to ask the person, comment format, dependency write and token scope, depth budgets, claim reuse) must be settled before any plan; hands off to `/sc:design`

## What the issue asks for

`/sc:issue --create` today runs one keyword search (10 hits, titles only), puts the hits in the related-issues section and files the issue anyway. The issue asks for a real check before anything is posted: several searches, a read of each candidate's body, and a ruling that sorts each candidate into Duplicate, Overlap, Related, Blocked by or Blocks. A duplicate is never posted (the person is told which issue and offered a comment on it); an overlap is posted with the overlap stated and linked or sent as a comment, with a recommendation the person can overrule; related issues are linked; blocking relationships are recorded through GitHub where it supports them and named in the body. The check runs at all three depths, the pair #702 and #723 must be caught by a test fixture, and existing create tests must keep passing. `--claim`, the issue templates beyond what this needs, and assignment are out of scope. The accuracy check found the issue current: the weak search, the non-blocking D11 rule and every named file and test are as described.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/sc-issue-protocol/refs/create.md` | Wave 1 (single `--limit 10` search, D11), Wave 4 (draft), Wave 5 (post, the only write point) and the contradiction question rule; the main place to change |
| `src/superclaude/skills/sc-issue-protocol/templates/scout-report.md` | Create section `### Possible duplicates` has only Issue, Title, State, URL; needs evidence and kind columns or a new record |
| `src/superclaude/skills/sc-issue-protocol/SKILL.md` | Create wave summary (line 99), the "only user prompt" rule (line 76), permitted writes, error codes and return outcomes |
| `src/superclaude/commands/issue.md` | Command source (not `commands/sc/issue.md`); states the one-question exception at line 19; `make sync-dev` generates the `.claude/` copy, never hand-edit or stage it |
| `src/superclaude/agents/issue-worker-t3.md` | Create lookup job repeats the single search and "duplicates never stop the run" |
| `src/superclaude/agents/issue-worker-t2.md`, `src/superclaude/agents/issue-worker-t1.md` | Standard and deep body jobs and flag jobs must receive the classified findings; every worker stays read-only on GitHub |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md:44` | Precedent: the claim blocker check reads `dependencies/blocked_by`; no code writes a dependency yet |
| `src/superclaude/skills/sc-issue-protocol/scripts/` | `origin_repo.py`, `clickup_claim.py`, `orca_worktree.py` hold no create classification; add a script only if the design shows executable logic is needed |
| `tests/skills/test_issue_protocol.py` | Create contracts: scout template, question rule, additions, secrets |
| `tests/skills/test_issue_create_question_scenarios.py` | Question-count scenarios and note parsing; extend with the five kinds |
| `tests/commands/test_issue_command.py`, `tests/skills/test_issue_worker_agents.py` | Command and skill agreement; worker write boundaries and `--repo` rules |
| `tests/skills/fixtures/` | Holds no 702/723 fixture yet; the pair #702 and #723 would be added here |
| GitHub issue dependencies REST API | Needs verification: write support, token scope and refusal behaviour for blocked-by and blocks (open design question 5) |

Spans the skill protocol, the command, three worker agents, a template, tests and a GitHub write path, so it is more than one subsystem. Related: #899, #721, #771, #881 (separate), #848 (claim blocker check), #438 (create metadata), #834 (contradiction-only question rule that the new duplicate and overlap decisions must be reconciled with).

## Analysis

None: the accuracy check found the issue current, so no analysis ran. See `.dev/issues/963/accuracy-check.md` for the claim-by-claim evidence.
