25e2ba0c7dbce738a7bd143fd322d34df787368d
Review one task for spec compliance.

Task brief: ## Task 7: State what the seed can and cannot prove, and paginate the first probe

Depends on: Task 6

In `docs/testing/release/rehearsal.md` block 3 (the seed, line 74) add a short paragraph after the seed description that names exactly which rows the stub seed can prove and which it cannot. From the first rehearsal and the catalogue (`src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`): the stub seed can prove only `C1` (the workflow named `Tests` runs and passes) and `R1` (the promotion pull request review); it cannot prove the rows `G01` to `G18` and their Tier C rows `G01C` to `G17C`, `B1` (no `docs/releases/v0.0.1.md`, no installable product), `U1` to `U3`, `A1` to `A6` and `P1`, because the seed holds no product code, no `tests/` folder, no `plugins/` folder and no `docs/testing/v5.0.0` guides. It says that these rows end `FAIL`, `SKIP` or `MISSING`, that the record verdict is `FAIL` and the decision `NO-GO`, and that the rehearsal proves the promotion path, the filing and the record script, not the product. Also update the sentence at the start of block 3 that calls the seed small on purpose so the two do not contradict each other.

In block 8, change the first probe to count every page: `gh api --paginate repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues --jq '.[].number' | wc -l`, with one sentence that the API returns 30 items per page, so the old `--jq 'length'` form printed 30 for 47 filed rows. Update the "Expected" sentence under it and the "What to record" table line that mentions the number of sub-issues, if it names the probe.

Acceptance criteria:
- The runbook names `C1` and `R1` as the only rows the stub seed can prove and names every other catalogue row (the ranges `G01` to `G18`, `G01C` to `G17C`, `B1`, `U1` to `U3`, `A1` to `A6`, `P1`) as unproven.
- The first probe of block 8 holds `--paginate` and `wc -l`, the sentence names the 30 items per page, and the text `--jq 'length'` no longer appears on a `sub_issues` line.
- The seed paragraph and the sentence "The seed is small on purpose" do not contradict each other.

AC ids (in source order):
T7.AC1: The runbook names `C1` and `R1` as the only rows the stub seed can prove and names every other catalogue row (the ranges `G01` to `G18`, `G01C` to `G17C`, `B1`, `U1` to `U3`, `A1` to `A6`, `P1`) as unproven.
T7.AC2: The first probe of block 8 holds `--paginate` and `wc -l`, the sentence names the 30 items per page, and the text `--jq 'length'` no longer appears on a `sub_issues` line.
T7.AC3: The seed paragraph and the sentence "The seed is small on purpose" do not contradict each other.
Global constraints: ## Constraints

- Allowed files: `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh`, `docs/testing/release/rehearsal.md`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py` and `tests/skills/test_release_testing_step_files.py`. No size limit is placed on the diff. A change that needs another file stops and asks first.
- Keep every refusal token and message of the scripts exactly as it is, including `REFUSE gh_failed: jq failed while matching the rows to their issues`, and keep every JSON shape the scripts build.
- Do not truncate data, shrink the catalogue or raise the argument limit as a substitute for moving the data off the command line.
- New tests read only tracked repository files, use temporary fixtures and the fake `gh` of `tests/skills/release_testing_fakes.py`, and need no live GitHub or Orca call. Delete nothing with `rm`.
- The runbook edits are instructions for a person. Nothing in this plan runs a GitHub or Orca write.
- The runbook keeps its writing rules: no em dash or en dash, times in US Central, no upstream repository name, every `gh` command names its repository, every shell variable is set in the block that uses it.
Start sha: 25e2ba0c7dbce738a7bd143fd322d34df787368d
Diff against the start snapshot: diff --git a/docs/testing/release/rehearsal.md b/docs/testing/release/rehearsal.md
index 3e49e9f0b..664975409 100644
--- a/docs/testing/release/rehearsal.md
+++ b/docs/testing/release/rehearsal.md
@@ -74,7 +74,9 @@ If the account has to accept an invitation, accept it before going on. Link a Pr
 
 ### 3. Scratch repository: the first commit on `integration`
 
-The seed is small on purpose: the version files the promotion check reads (`pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md` with an empty `## [Unreleased]`), the roles file, the step files the rows read, a CODEOWNERS file, and a workflow named `Tests` (the script waits for a check run of that workflow on the pull request).
+The seed is a small stub on purpose, enough for the promotion path and not a product (the next paragraph says what that leaves unproven). It holds the version files the promotion check reads (`pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md` with an empty `## [Unreleased]`), the roles file, the step files the rows read, a CODEOWNERS file, and a workflow named `Tests` (the script waits for a check run of that workflow on the pull request).
+
+Because the seed is a stub, it can prove only two rows of the catalogue (`src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`): `C1` (the workflow named `Tests` runs and passes) and `R1` (the review of the promotion pull request). It cannot prove any other row: the group rows `G01` to `G18` and their Tier C rows `G01C` to `G15C` and `G17C` (`G16` and `G18` have no Tier C step), `B1` (the seed has no docs/releases/v0.0.1.md and no installable product), `U1` to `U3`, `A1` to `A6` and `P1`. The seed holds no product code, no `tests/` folder, no `plugins/` folder and no `docs/testing/v5.0.0` guides, so those rows end `FAIL`, `SKIP` or `MISSING`, the record verdict is `FAIL` and the decision is `NO-GO`. The rehearsal proves the promotion path, the filing of the rows and the record script, not the product.
 
 ```bash
 SEED=$(mktemp -d /tmp/rt-rehearsal.XXXXXX)
@@ -189,12 +191,12 @@ Expected: the first prints `REVIEW_REQUIRED` and base `staging`; the last prints
 Run these in the scratch clone. The first needs the parent number `<P>` and a row issue number `<row>` from the session's output.
 
 ```bash
-gh api repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues --jq 'length'
+gh api --paginate repos/<scratch-owner>/<scratch-repo>/issues/<P>/sub_issues --jq '.[].number' | wc -l
 gh api repos/<scratch-owner>/<scratch-repo>/issues/<row> --jq '.type.name'
 gh api repos/<scratch-owner>/<scratch-repo>/issues/<row> --jq '.parent_issue_url'
 ```
 
-Expected: the first prints the number of rows filed (more than 0), the second prints `Test`, the third prints the URL of the parent `<P>`. This is fact 1: `gh issue create --parent` links the issue.
+The API returns 30 items per page, so the first command counts every page (`--paginate`) and prints one number per sub-issue to `wc -l`; the older form with `--jq 'length'` printed 30 for 47 filed rows. Expected: the first prints the number of rows filed (more than 0, and all of them, also above 30), the second prints `Test`, the third prints the URL of the parent `<P>`. This is fact 1: `gh issue create --parent` links the issue.
 
 For fact 3 (can `/sc:issue --claim` start from staging), type in the session `/sc:issue --claim <row>` for one row issue, then:
 

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
