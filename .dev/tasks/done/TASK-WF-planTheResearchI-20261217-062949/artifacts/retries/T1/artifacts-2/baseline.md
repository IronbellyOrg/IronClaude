# Baseline: the incumbent pull request template (issue 961, Task 1)

Every claim carries a tag: `[SOURCE]` (a file or a GitHub page read in this run, with path and line), `[MEASURED]` (counted or run in this run) or `[NOT KNOWN]`.

## 1. Version used

- Repository commit (`git rev-parse HEAD` in this worktree, 2026-12-17): `acc38359bd2cfb771bddab09a445ef3c9061fb70` `[MEASURED]`. The worktree holds `origin/integration` at that commit with no diff for the template, the PR-submit code, the core docs or the tests named below `[MEASURED]` (`git diff origin/integration HEAD` over those paths printed nothing).
- Template file: `.github/PULL_REQUEST_TEMPLATE.md`, **72 lines** (`wc -l`) `[MEASURED]`. The issue text said 68 and an earlier comment said 70; both are stale `[SOURCE]` (`.dev/issues/961/issue-summary.md` and the 72 lines measured here).
- The `.github/` folder holds one PR template (no `PULL_REQUEST_TEMPLATE/` folder) `[SOURCE]` (`ls .github/`: CODEOWNERS, FUNDING.yml, ISSUE_TEMPLATE, PULL_REQUEST_TEMPLATE.md, branch-roles.conf, issue-watch-approvers, rulesets, workflows).

## 2. Section map (line numbers read from the file)

| Lines | Heading or content | Notes |
|---|---|---|
| 1 | `# Pull Request` | title `[SOURCE]` |
| 3-5 | `## Summary` | comment placeholder only `[SOURCE]` |
| 7-10 | `## Changes` | comment placeholder and an empty bullet `-` `[SOURCE]` |
| 12-15 | `## Related Issues` | line 15 is the pre-filled `Closes #` (a closing keyword by default, no non-closing alternative offered) `[SOURCE]` |
| 17-27 | `## Skill, command or agent changes (not available yet)` | says new team members file an issue instead; line 21 "Not applicable: this PR does not change a skill, command or agent."; lines 23-27 list five requirements that "none of it can be met today" `[SOURCE]` |
| 29 | `## Checklist` | 19 checkbox lines in four groups `[SOURCE]` |
| 31-36 | `### Git Workflow` | 4 checkboxes: line 33 opened with `/sc:pr-submit --monitor 3` (fallback `gh pr create --repo IronbellyOrg/IronClaude`); line 34 topic branch; line 35 "Branch rebased onto `origin/integration` (no conflicts)"; line 36 Conventional Commits `[SOURCE]` |
| 38-48 | `### Code Quality` | 9 checkboxes: line 40 single purpose "guideline: ~200 lines of difference"; 41 conventions; 42 tests; 43 lint/format/typecheck; 44 ledger line; 45 Launch contexts line; 46 real-host line; 47 CI green; 48 one approving review from a second person `[SOURCE]` |
| 50-54 | `### Security` | 3 checkboxes (secrets, `.gitignore`, no breaking changes or `!` and MIGRATION.md) `[SOURCE]` |
| 56-60 | `### Documentation` | 3 checkboxes `[SOURCE]` |
| 62-64 | `## Testing Methods` | comment placeholder "How to verify this PR works" `[SOURCE]` |
| 66-68 | `## Screenshots (if applicable)` | comment placeholder `[SOURCE]` |
| 70-72 | `## Notes` | comment placeholder `[SOURCE]` |

- Checklist line count: **19** (`grep -cE '^- \[ \]'`) `[MEASURED]`: 4 + 9 + 3 + 3.
- Placeholder comment lines (`<!-- ... -->`): 6 (lines 5, 9, 14, 64, 68, 72) `[MEASURED]` by reading the file.
- The template has no field for "what changed in one line", no scope-by-area list and no per-claim evidence column. Changes and Testing Methods are free text under a comment `[SOURCE]` (lines 7-10 and 62-64).

## 3. How people and automation fill the template (no live PR was created)

- Humans: GitHub shows the template on a new pull request `[SOURCE]` (`docs/developer-guide/contributing-code.md:221`). `docs/developer-guide/contributing-code.md:219-221` (section "Pull Request Template") says the template GitHub shows is `.github/PULL_REQUEST_TEMPLATE.md` and that the example below it is "an illustration only" `[SOURCE]`. That example (a different, shorter template with a "Type of Change" list) is not the active template `[SOURCE]` (`docs/developer-guide/contributing-code.md:221` and the list that follows it).
- Automation: the PR-submit parser in `src/superclaude/pr_submit/fsm.py` declares `body: str | None = None` (line 82), adds the argument `--body` (line 119) and passes `body=ns.body` (line 173) unchanged `[SOURCE]` (re-read this run).
- Creation step: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:323` (Wave 0) opens the pull request with `gh pr create --repo "$REPO" --base <base> --head <head> --title "..." --body "..."`, i.e. a plain supplied body `[SOURCE]` (re-read this run). The command contract `src/superclaude/commands/pr-submit.md:26`, `:60` and `:116` lists `--body` as PR context and `--body ...` in the usage hint (line 8) `[SOURCE]`.
- **No template-loading step was found** in `src/superclaude/commands/pr-submit.md`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` or `src/superclaude/pr_submit/fsm.py`: a search for `PULL_REQUEST_TEMPLATE` outside `.dev/` and generated docs finds only two tests, `docs/developer-guide/contributing-code.md`, a post-release report and one fixture `[MEASURED]` (Grep, 5 files). Whether the three issue-956 example PRs were created through this path is `[NOT KNOWN]` (the 2026-12-16 relevancy scan on issue 956 says the same: "Not verified: how #951 to #953 were actually created").
- No live creation experiment, browser default check or form experiment was run `[SOURCE]` (the plan's Constraints: research only, no pull request created).

## 4. Issues 956 and 958 (read with `gh issue view <n> --repo IronbellyOrg/IronClaude --comments`)

| Issue | State on 2026-12-17 | What its record says | Source |
|---|---|---|---|
| 956 (PR bodies made by automation omit the template checklist `[SOURCE]`) | CLOSED 2026-12-17T03:24:25Z, state reason `NOT_PLANNED` `[SOURCE]` | No closing comment exists: the last comments are the 2026-12-03 claim and the 2026-12-16 relevancy scan. That scan says "No fix has landed": `pr-submit.md`, `sc-pr-submit-protocol/SKILL.md` and `pr_submit/fsm.py` "contain no template handling; `--body` is still passed through as given", and "It still pre-fills `Closes #`" `[SOURCE]` | `gh issue view 956 --json state,closedAt,stateReason`, comments |
| 958 (mandatory PR workflow versus the documented `gh pr create` fallback `[SOURCE]`) | CLOSED 2026-12-17T03:24:52Z, state reason `NOT_PLANNED` `[SOURCE]` | No closing comment. The 2026-12-16 scan lists related items (the draft merge guard 1047 is closed as completed) and says "no investigation result has been posted yet" `[SOURCE]` | same |

- Closure is not proof of an implemented formatter `[JUDGMENT]`.
- Both issues were closed with state reason `NOT_PLANNED` `[SOURCE]` (`gh issue view <n> --json state,closedAt,stateReason`).
- The three files read in section 3 contain no formatter or template-loading step `[SOURCE]` (the lines cited in section 3).
- A formatter or template-loading change is therefore not part of the code this run read `[JUDGMENT]`.
- Boundary kept by this research: it writes template wording and describes how an automated author would fill it `[SOURCE]` (the plan's Constraints).
- Any formatter, template-loading step or workflow enforcement is out of scope here and is not implemented `[SOURCE]` (the plan's Constraints).
- Issue 958 is related context only and is not part of this issue's acceptance `[SOURCE]` (`.dev/issues/961/issue-summary.md:26`).

## 5. What must survive any variant (must-survive table)

The tag in the "Where it is checked or stated" cell of a row applies to the whole row `[SOURCE]` (the cited test, workflow and template lines).

| # | Requirement | Where it is checked or stated | Incumbent text it points at |
|---|---|---|---|
| M1 | The phrase "rebased onto" followed by the integration branch in backticks (`rebased onto \`origin/<branch>\``), one match | `tests/core/test_default_branch_agreement.py:17-29`; the regex is on line 20 and the test compares it with `CLAUDE.md` and the reflect default `[SOURCE]` | template line 35 |
| M2 | One line starting `- [ ] Launch contexts:` that contains `LC- row`, `` `works` ``, `` `not run` ``, `issue #N`, `` `not applicable` `` and `evidence` | `tests/core/test_pr_template_launch_contexts.py:13-23` (`(line,) = _lines_with("- [ ] Launch contexts:")` requires exactly one such line) `[SOURCE]` | template line 45 |
| M3 | One line starting `- [ ] Any changed command that reads live Orca or ledger data` that contains `read-only`, `real host`, `output pasted` and `not applicable` | `tests/core/test_pr_template_launch_contexts.py:26-31` `[SOURCE]` | template line 46 |
| M4 | The heading `## Generator-Constraint Considered` is required in the PR body (not in the template) for pull requests that touch `**/gates.py`, `**/structural_checkers.py` or `**/*_validator.py` | `.github/workflows/contract3-generator-constraint-lint.yml:22-29` (paths) and `:38-47` (heading regex on line 43) `[SOURCE]`; the template does not contain this heading and the workflow does not read the template | none |
| M5 | The unavailable-contribution section (what a skill, command or agent change will need) | template lines 17-27 `[SOURCE]` | lines 17-27 |
| M6 | Truthful unrun and not-applicable cases | template lines 21, 45 and 46 (`not applicable`, `not run` with an issue number) `[SOURCE]` | lines 21, 44-46 |
| M7 | A non-closing reference where work remains | template line 15 pre-fills `Closes #` and offers no alternative `[SOURCE]`; PR 951 used `Refs #376` instead (Task 7 re-reads its body) | line 15 |
| M8 | The workflow line (`/sc:pr-submit --monitor 3`, fork-only fallback) and the second-person-review line | template lines 33 and 48 `[SOURCE]` | lines 33, 48 |

## 6. Run of the two template tests on the unmodified repository

`PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py -v -p no:cacheprovider` printed `3 passed in 1.15s` `[MEASURED]`. The three results `[MEASURED]`:

- `tests/core/test_default_branch_agreement.py::test_base_branch_is_the_same_everywhere` PASSED
- `tests/core/test_pr_template_launch_contexts.py::test_launch_contexts_line_names_results_and_evidence` PASSED
- `tests/core/test_pr_template_launch_contexts.py::test_real_host_line_asks_for_a_read_only_run_with_output` PASSED

## 7. Not checked

Live PR creation, the browser form, how the example PRs were created, and any external template. `[NOT KNOWN]`.
