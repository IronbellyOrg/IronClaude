# Recommended template: chosen variant, diff check, consumer checks and rollout edits (issue 961, Task 10)

## 1 The chosen variant and why

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 1.1 | The chosen variant is variant C, the reviewer-first reordered template, exactly as its template text stands in the variant file, with no addition taken from variant A or variant B | [JUDGMENT] | `./artifacts/variants/variant-c-reviewer-first.md` and `./artifacts/measurements.md` row 6.12 |
| 1.2 | The first reason is that scope, changed areas and verification come before the checklist, which is the order in which a reviewer asks those questions | [JUDGMENT] | `./artifacts/measurements.md` row 6.7 |
| 1.3 | The second reason is that variant C already carries the non-closing reference line that variant A adds, so choosing variant C gives up none of the gain of variant A | [JUDGMENT] | `./artifacts/measurements.md` row 6.12 and `./artifacts/variants/variant-c-reviewer-first.md` row 1.14 |
| 1.4 | Variant B is not chosen because its size rule is a proposal with an unvalidated threshold, it can send a risky small change to the short path, and an author must delete its expanded section by hand | [JUDGMENT] | `./artifacts/variants/variant-b-size-aware.md` rows 2.1, 2.6 and 4.5 and `./artifacts/measurements.md` rows 6.5 and 6.6 |
| 1.5 | Variant A alone is not chosen because it leaves the three reviewer questions at the places where the incumbent has them | [JUDGMENT] | `./artifacts/measurements.md` row 6.1 |
| 1.6 | The lookup steps of variant C are 18, 15 and 11 on the first, small and large samples, against 18, 18 and 18 for the incumbent | [MEASURED] | `./artifacts/measurements.md` rows 3.4, 3.8, 3.12, 3.1, 3.5 and 3.9 |
| 1.7 | The author effort of variant C is 14, 13 and 14 on the three samples, against 9, 8 and 9 for the incumbent | [MEASURED] | `./artifacts/measurements.md` rows 3.4, 3.8, 3.12, 3.1, 3.5 and 3.9 |
| 1.8 | The unnecessary lines of variant C are 45, 46 and 46 on the three samples, against 38, 39 and 39 for the incumbent | [MEASURED] | `./artifacts/measurements.md` rows 3.4, 3.8, 3.12, 3.1, 3.5 and 3.9 |
| 1.9 | The rule for the verification answer line takes the last line that carries a verification fact mark, so the lookup count of variant B includes its repeated Testing Methods text | [SOURCE] | `./artifacts/measurements.md:19` |
| 1.10 | The extra author effort and the extra unnecessary lines of variant C are accepted in return for the shorter reading path, and the choice does not rest on the size of the gap with variant B | [JUDGMENT] | rows 1.2, 1.6 to 1.9 |
| 1.11 | Whether reviewers find answers faster or more reliably in variant C than in the incumbent is not known | [NOT KNOWN] | no human reviewer was timed, see `./artifacts/measurements.md` row 5.2 |

## 2 The diff and its dry-run check

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 2.1 | The saved diff `./artifacts/recommended-template.diff` names one file, `.github/PULL_REQUEST_TEMPLATE.md`, holds two hunks, adds 25 lines and deletes 10 | [MEASURED] | `./artifacts/template-checks-tools/build-facts.txt` lines numstat, hunks and files |
| 2.2 | The copy built from the template text of variant C has 87 lines, and the incumbent has 72 | [MEASURED] | `./artifacts/template-checks-tools/build-facts.txt` line starting lines incumbent |
| 2.3 | The copy has the same file mode and the same last byte, a newline, as the incumbent | [MEASURED] | `./artifacts/template-checks-tools/build-facts.txt` lines starting mode and last byte |
| 2.4 | The copy holds no marker line and so no change note of the variant file | [MEASURED] | `./artifacts/template-checks-tools/build-facts.txt` line starting marker lines |
| 2.5 | The saved diff holds no path of the temporary directory after its two path lines were rewritten | [MEASURED] | `./artifacts/template-checks-tools/build-facts.txt` line starting temp path |
| 2.6 | The dry-run check, run from the repository root with `-p0 -v` on the full path of the saved diff in the package folder, printed `Checking patch .github/PULL_REQUEST_TEMPLATE.md...` and exit status 0 | [MEASURED] | `./artifacts/apply-check-output.txt` lines 1 and 2 and the script `./artifacts/template-checks-tools/t10check.sh` |
| 2.7 | The output of the dry-run check holds no line with the words Skipped patch | [MEASURED] | `./artifacts/apply-check-output.txt`, which holds two lines and neither has those words |
| 2.8 | Applying the saved diff with `-p0` to a scratch copy of the incumbent outside the repository gives a file identical byte for byte to the recommended copy | [MEASURED] | `./artifacts/template-checks-tools/verify-output.txt` line SCRATCH APPLY |
| 2.9 | The repository template file is unchanged and `git status --short` shows no change outside `.dev/` | [MEASURED] | `./artifacts/template-checks-tools/build-facts.txt` lines starting repository template changed and changes outside |

## 3 The three consumers on the recommended text

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 3.1 | The base-branch test reads the repository file `.github/PULL_REQUEST_TEMPLATE.md` and matches the pattern ``rebased onto `origin/([^`]+)` `` | [SOURCE] | `tests/core/test_default_branch_agreement.py:19-21` |
| 3.2 | The two checklist-line tests read the repository file once when the module loads | [SOURCE] | `tests/core/test_pr_template_launch_contexts.py:6` |
| 3.3 | The tests read the repository file, which this research does not change, so the template-side assertions were re-stated in a script and run on the recommended copy, and the tests themselves were not run on the copy | [SOURCE] | `./artifacts/template-checks-tools/consumer_assertions.py` |
| 3.4 | On the recommended copy the base-branch phrase is found once and its value is integration | [MEASURED] | `./artifacts/template-checks-tools/consumer-assertions-output.txt` lines 2 to 4 |
| 3.5 | On the recommended copy exactly one launch-contexts line exists and it holds all six required words | [MEASURED] | `./artifacts/template-checks-tools/consumer-assertions-output.txt` lines 5 to 11 |
| 3.6 | On the recommended copy exactly one real-host line exists and it holds all four required words | [MEASURED] | `./artifacts/template-checks-tools/consumer-assertions-output.txt` lines 12 to 16 |
| 3.7 | The same script run on the incumbent also passes every assertion, as the tests did at the baseline | [MEASURED] | `./artifacts/template-checks-tools/consumer-assertions-output.txt` lines 19 to 36 and `./artifacts/baseline.md:78` |
| 3.8 | Whether the full base-branch test passes with the recommended text applied is not known, because only its template half was re-stated and its CLAUDE.md and hook halves were not run | [NOT KNOWN] | `./artifacts/template-checks-tools/consumer_assertions.py` |
| 3.9 | The Generator-Constraint Considered workflow reads the pull request body from the event and matches the heading in that body | [SOURCE] | `.github/workflows/contract3-generator-constraint-lint.yml:40` and `.github/workflows/contract3-generator-constraint-lint.yml:43` |
| 3.10 | Neither the incumbent nor the recommended copy holds a Generator-Constraint Considered heading line | [MEASURED] | the two INFO lines of `./artifacts/template-checks-tools/consumer-assertions-output.txt` |
| 3.11 | The workflow is not affected by the recommended text, because it reads the pull request body and the incumbent never carried the heading either, so a pull request that touches a gate adds the heading by hand as before | [JUDGMENT] | rows 3.9 and 3.10 |

## 4 Deliberate differences from the incumbent

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 4.1 | The Summary heading and its comment are replaced by a Scope in one line heading and a one-line comment | [MEASURED] | `./artifacts/recommended-template.diff:8-12` |
| 4.2 | The reason is that a reviewer gets one line of scope to read first, and a pull request author is asked to state scope in plain words | [JUDGMENT] | `./artifacts/issue-template-conventions.md:20` |
| 4.3 | A Look at first section with one comment is added | [MEASURED] | `./artifacts/recommended-template.diff:15` and `./artifacts/recommended-template.diff:19` |
| 4.4 | The reason is that what the reviewer is asked to do comes near the top | [JUDGMENT] | `./artifacts/issue-template-conventions.md:65` |
| 4.5 | A Changed areas section with one comment and a three-column table is added | [MEASURED] | `./artifacts/recommended-template.diff:21-26` |
| 4.6 | The reason is a map of the reach of the change by area before the reviewer reads the diff | [JUDGMENT] | `./artifacts/issue-template-conventions.md:20` |
| 4.7 | A Verification section with one comment and a four-column table is added | [MEASURED] | `./artifacts/recommended-template.diff:28-33` |
| 4.8 | The reason is that a reviewer sees what was not run and what is not known, labels apply only to verification claims, and a not applicable result keeps a stated reason | [JUDGMENT] | `./artifacts/issue-template-conventions.md:29`, `./artifacts/issue-template-conventions.md:37` and `./artifacts/issue-template-conventions.md:47` |
| 4.9 | The Testing Methods heading and its comment are deleted | [MEASURED] | `./artifacts/recommended-template.diff:53-56` |
| 4.10 | The reason is that the verification claims then sit in one block instead of two | [JUDGMENT] | row 4.8 |
| 4.11 | The Related Issues comment is reworded to say when Closes and Refs apply, and a line `Refs #` is added after the line `Closes #` | [MEASURED] | `./artifacts/recommended-template.diff:37-40` |
| 4.12 | The reason is that the incumbent pre-fills only the closing word, so a pull request that did not finish its issue had no non-closing line to keep | [JUDGMENT] | `./artifacts/baseline.md:72` |
| 4.13 | The Changes section moves from after the scope to after Related Issues, with its comment and bullet unchanged | [MEASURED] | `./artifacts/recommended-template.diff:14-18` and `./artifacts/recommended-template.diff:42-45` |
| 4.14 | The reason is that the reviewer-facing sections then come first | [JUDGMENT] | row 1.2 |
| 4.15 | Every other incumbent line is unchanged, because the diff has only two hunks, and the copy keeps all 19 checkbox lines and all four checklist group headings | [MEASURED] | `./artifacts/recommended-template.diff` and `./artifacts/template-checks-tools/build-facts.txt` lines starting checkbox lines and checklist group |

## 5 Deliberate differences from the issue templates

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 5.1 | The Full issue template tells the author to tag every claim VERIFIED, INFERRED or UNVERIFIED | [SOURCE] | `src/superclaude/core/ISSUE-FULL.md:7` |
| 5.2 | The recommended text asks for the evidence labels only on the rows of the Verification table, because a label on every sentence costs the author more than the reviewer gains | [JUDGMENT] | `./artifacts/issue-template-conventions.md:37` |
| 5.3 | The issue template writes N/A, not known and what was searched for a part that could not be found out | [SOURCE] | `src/superclaude/core/ISSUE-FULL.md:6` |
| 5.4 | The recommended text writes `not known: <what was checked>` and keeps `not applicable` as a result word with a reason, and it does not use the letters N/A, because the incumbent checklist lines and the tests use the words not applicable | [JUDGMENT] | `./artifacts/issue-template-conventions.md:45` and `tests/core/test_pr_template_launch_contexts.py:20` |
| 5.5 | The factor score and the tier of the issue templates are not adopted, because a pull request author has no scored decisions to add up | [JUDGMENT] | `./artifacts/issue-template-conventions.md:20` |
| 5.6 | The character limit on the first part of the issue template is not adopted, because it belongs to the issue closeout step | [JUDGMENT] | `./artifacts/issue-template-conventions.md:65` |
| 5.7 | The short path for small work is not adopted, because no pull request size selector exists and the threshold of variant B is not validated | [JUDGMENT] | `./artifacts/issue-template-conventions.md:77` and `./artifacts/variants/variant-b-size-aware.md` row 2.6 |

## 6 Follow-on edits a rollout would need, none of them made

| # | Claim | Tag | Evidence |
|---|---|---|---|
| 6.1 | A rollout would apply the saved diff to `.github/PULL_REQUEST_TEMPLATE.md` after review, and this research did not | [JUDGMENT] | rows 2.8 and 2.9 |
| 6.2 | A rollout needs no change to the two test files, because every assertion they hold passes on the recommended text, and a new test that pins the new headings would be an optional addition | [JUDGMENT] | rows 3.4 to 3.6 |
| 6.3 | The contributing guide calls the example below its link to the template an illustration only | [SOURCE] | `docs/developer-guide/contributing-code.md:221` |
| 6.4 | The guide example holds the headings Description, Type of Change, Testing and Checklist and has no Summary heading | [MEASURED] | `docs/developer-guide/contributing-code.md:223-243` |
| 6.5 | The change therefore does not make the example newly stale, and updating it to show the new sections would be optional | [JUDGMENT] | rows 6.3 and 6.4 |
| 6.6 | The command contract of the pull request command lists the body as supplied pull request context and has no template-loading step | [SOURCE] | `src/superclaude/commands/pr-submit.md:26` and `./artifacts/baseline.md:42` |
| 6.7 | A rollout of the template text needs no change to the command contract, and any change that fills a body from the template belongs to issue 956 | [JUDGMENT] | `./artifacts/baseline.md:59` and row 6.6 |
| 6.8 | None of these follow-on edits was made, and no repository file changed during this task | [MEASURED] | `./artifacts/template-checks-tools/build-facts.txt` lines starting repository template changed and changes outside |
