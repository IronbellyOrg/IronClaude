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

## Revision 1 (regenerate route, from the review of the first plan)

The first plan of this source was reviewed by `/sc:reflect --mode pre` with a heterogeneous reviewer pair and an adversarial merge. The merged review is `.dev/reflect/pre-issue963-plan-20261201001649/adversarial/merged-findings.md` (verdict FAIL, 4 blocking, 14 medium, 2 notes). The new plan must fix the blocking findings and must not repeat any of the others.

Blocking findings to fix:

- M1 (safety): a Duplicate "stop", whether chosen or the default when nobody can answer, posts nothing and ends with its own stop code and output line. Only the chosen "comment on the existing issue instead" fills and posts a comment, on the one issue the person named.
- M2 (missing): `tests/skills/test_worker_contract.py` holds `WRITE_VERB_CLASSIFICATION`, keyed on the exact text of every `gh api` line under the skill, command and agent folders. Every rewritten or added `gh api` line needs its row updated there, and a plan task must do it.
- M3 (decision): an acceptance check that no file still names the heading `### Possible duplicates` cannot pass before the task that rewrites `refs/create.md` Wave 1 has run, so it must run in the last task, not in the template task.
- M4 (decision): the existing fallback text from tier 1 to tier 2 (in `refs/create.md` Wave 2, `SKILL.md` and `refs/tiers.md`) names only the flag and body jobs; it never named a judging job, so a plan task must add the judging job and its marker file.

Findings not to repeat (all graded Medium or Note in the review):

- M5: the shared worker paragraph on files written is pinned word for word in `tests/skills/test_issue_worker_agents.py` (`_TOOL_INPUT_PARAGRAPH`, `_WORKER_FILES`); a task must update both together with the three worker files.
- M6: `docs/designs/sc-issue-command.md` states the old duplicate rule in section 8 (line 201) as well as in the defaults table (line 457); both must change.
- M7: "no person to ask" means an unattended run with nobody to answer, not "the question tool is unavailable"; a present person with no question tool is asked the same single question in plain chat.
- M8: `test_st10_claim_return_contract_has_the_ten_fields_and_keeps_the_old_ones` pins the three create return-contract keys and the sentence "Create mode adds these three fields after the claim block"; a task must update it.
- M9: the 702 and 723 fixture must hold the real sanitized bodies (not shortened) plus several real sanitized issues as distractors, and must assert that 702 ranks in the top five for the 723 description.
- M10: the independent deep flag variant (job 3 of the tier 1 worker) may read the related-issues record; it must still not read the user's flags file.
- M11: `SKILL.md` create step 5 still says to ask only for a contradiction; it must name the three triggers.
- M12: the depth budget for bodies read must bound real work: cap the body fetches in Wave 1, state that the judge reads at most the budget, and print every shortlisted candidate that was not judged.
- M13: the related comment is edited, not repeated, on a re-run: read the existing issue's comments, find this user's comment by the marker and the full draft directory name (not a 40-character slug), and edit it with the existing PATCH command.
- M14: the negative test `test_agreement_check_fails_when_the_contradiction_exception_is_removed` in `tests/commands/test_issue_command.py` must be updated when the command text gains the three triggers.
- M15: `docs/user-guide/commands.md` line 357 states the old question rule; it is in scope.
- M16: every Blocks write must be printed with a line saying that it now blocks claiming that issue, so a wrong one can be removed.
- M17: a Related ruling needs its own evidence (one quote naming the shared area); a ruling missing its required quotes drops to Related when it has that quote, else to None.
- M18: new steps are inserted without renumbering existing ones (for example step 0 and step 6a in Wave 5, step 2a in `SKILL.md`), because tests pin the lines that start with "7. Standard or deep", "8. Print the issue URL" and "6. **Wave 5, post.**" and the text "Wave 5 step 7".
- M19: record the documentation check of the dependency endpoint (date, path, the 301 status) and say that live behaviour is unverified.
- M20: the sentence at the end of `refs/create.md` Wave 5 that says only two failures keep their stop codes must be scoped to failures after the issue exists.
- Two further points from the adversarial probe: when every search fails, the final output says the check did not run and why; a candidate that is closed may still be ruled a Duplicate, and the question states that it is closed.

## Revision 2

- Replaces package: TASK-WF-issueSummary-20261201-011941 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261201-011941/)
- Review report: .dev/reflect/pre-issue963-plan-20261201001649/recheck/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
