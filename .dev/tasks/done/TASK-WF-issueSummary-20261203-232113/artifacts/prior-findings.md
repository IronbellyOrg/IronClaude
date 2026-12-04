review: 2 of 3

# Re-review of the plan repair (saved by the coordinator from the re-reviewer's reply; Step 1 evidence block omitted, the supplied diff is in `diff-w.txt` beside this file)

CANDIDATE: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-231305/TASK-WF-issueSummary-20261203-231305.md` (sha256 ce8a8c0f137f6cb44c8d518aefcbd7b241955a16785c5984da91e8db7e9e139b)
BASELINE: `.dev/tasks/archive/TASK-WF-issueSummary-20261203-222101/TASK-WF-issueSummary-20261203-222101.md` (sha256 4982ef99d02b83cc98490699ee261dbd2733f51343f7250dc9cc909926354dde)
PRIOR: `.dev/reflect/pre-issuesummary-20261203223840/REPORT.md` (review 1 of 3)

**Verdict: FAIL.** All three earlier blocking findings are fixed. The repair adds one new blocking gap: under Form B, nothing in the plan creates the new ruleset on GitHub.

## The three earlier blocking findings

- MF-1: resolved. The apply-script route is gone; Task 11 names the manual PUT route; `docs/developer-guide/branch-protection.md:204` gives `gh api --method PUT .../rulesets/<id> --input <file>`; the script line numbers check out (Note only: the refusal logic for a same-name ruleset is at `scripts/apply_org_rulesets.py:715-720`, lines 699-701 are the docstring); a ruleset JSON file is a valid PUT body.
- MF-2: resolved. Candidate line 145 adds `/.github/CODEOWNERS @ironbelly`; GitHub reads CODEOWNERS from the base branch, so a pull request that edits it needs the owner's review under Form A; Form B's restricted paths include `.github/CODEOWNERS` (line 156); Task 1 tests a CODEOWNERS-only pull request (lines 34, 39).
- MF-3: resolved. The acceptance check runs `tests/docs/test_branch_protection_rulesets.py` (line 159); pins at lines 98 and 140-152 are as the plan says; `protect-aidev02.json` is optional and absent; the mirror test builds from protect-main without the `pull_request` rule.

## Deviations (new findings)

| # | Category | Location | What diverged | Evidence | Grade |
|---|---|---|---|---|---|
| N1 | Drift (introduced by the repair) | candidate lines 156, 161, 162, 171 | **Blocking (Missing).** Affected: Task 11's owner commands under Form B and the Task 12 runbook step. Form B adds a new ruleset, `protect-approvers-path.json`, that does not exist on GitHub. The only route the plan names is `PUT .../rulesets/<id>` with "the ids come from `gh api repos/IronbellyOrg/IronClaude/rulesets`"; that list has no id for a ruleset never created, and a PUT cannot create one. No step names the create route (`gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input <file>`, from `docs/developer-guide/branch-protection.md:36-38`). The acceptance bullet at line 161 requires a PUT command for each changed file. Under Form B nothing makes the list-path protection live, and the runbook's later check that a list-change pull request is refused fails. | candidate:156, :161, :162, :171; `docs/developer-guide/branch-protection.md:36-38`, `:204` | Blocking (Missing) |
| N2 | Drift | candidate:156 ("whose `rules` and `enforcement` must match the body file") | **Medium.** GitHub adds default parameters to the `pull_request` rule on a returned ruleset; a literal match of the read-back against the body file reports a difference even when the PUT worked. No acceptance check depends on it. | `scripts/apply_org_rulesets.py:118-130` | Medium |
| N3 | Drift | candidate:156, :161 ("for each ruleset file this task changes") | **Medium.** Under Form A Task 11 also changes `other-repos/protect-main.json`; read literally, line 161 then requires an IronClaude PUT command for that template, but the task says the templates are never applied and IronClaude has no `protect-main` ruleset. | candidate:156, :160, :161 | Medium |

## Findings block

```findings-v1
{"id": "N1", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "holds, for each changed ruleset file, the owner-run `gh api --method PUT` command", "refs": ["docs/developer-guide/branch-protection.md:36-38", "docs/developer-guide/branch-protection.md:204"], "claim": "Under Form B the new protect-approvers-path ruleset has no id on GitHub and the plan names only PUT to an existing id (no POST create step), so the list-path protection is never put live and the Task 12 refusal check fails."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "unpassable-check", "anchor": "whose `rules` and `enforcement` must match the body file", "refs": ["scripts/apply_org_rulesets.py:118-130"], "claim": "GitHub adds default pull_request parameters to a returned ruleset, so a literal read-back match reports a difference even after a successful PUT."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "for each ruleset file this task changes", "refs": [".github/rulesets/other-repos/protect-main.json"], "claim": "Under Form A the changed other-repos template falls under the per-file IronClaude PUT requirement, yet the plan says the templates are never applied and IronClaude has no protect-main ruleset id."}
{"prior": "MF-1", "status": "resolved"}
{"prior": "MF-2", "status": "resolved"}
{"prior": "MF-3", "status": "resolved"}
```

Verdict: FAIL. N1 is a new blocking finding. The reviewer did not check Tasks 2 to 9 and 13 (unchanged text) or the live ruleset ids on GitHub.
