# The record rules: evidence form, which result counts, waivers, the verdict, ESCALATE

Loaded in wave 4 of `SKILL.md` with `refs/result.md`. The script `record.sh` holds the code; this file is the one place its rules are written in words, and the script headers point here. The first line of the evidence file is the form of `refs/run.md`.

## What a valid result is

- The `result` step of `record.sh` copies the evidence file first, checks the copy, and posts it as one comment on the issue of the row only after every check passed. Line 1 names the row of `--row` and a commit that starts with the one of `--commit`. Free text follows (who ran it, where, each command with its exit code and a path), then zero or more finding lines.
- A finding line is `FINDING <grade> <basis> <step ref>: <text>`. The grade is Blocking, Medium or Note. The basis is Decision, Missing, Safety or `-`; a Blocking finding never has `-`. The step ref holds no colon.
- Grade to verdict: a PASS carries no Blocking finding, a FAIL carries at least one, and a SKIP is no result.

## The refusals of `result`, in the order they are checked

Each refusal stops the post; nothing is posted. The reaction to each is in `refs/run.md`.

| Token | When |
|---|---|
| `bad_form` | Line 1 is not a valid first line; the id or the commit differs from `--row` or `--commit`; a PASS with a Blocking finding; a FAIL with no Blocking finding; a finding line with no valid grade, a Blocking one with no basis, or one of another shape. The refusal names a line number, never the text of the file |
| `safety_floor` | A FAIL of a safety row (the safety column of `templates/catalogue.md` is yes) that holds a finding graded below Blocking |
| `secret_found` | The scan of the issue skill finds secret-like text, or the script's own test finds an environment dump: three or more `NAME=value` lines of usual variable names (also indented, quoted, bulleted, in a table row, in backticks, or after `export`, `declare -x`, `typeset -x` or `env`), or an ANTHROPIC_API_KEY or GH_TOKEN followed by `=` or `:`. Only the kind is shown, never the text |
| `stale_head` | The commit is not the live head of the staging branch |
| `pass_cap` | The commit would be a fourth head: three other heads already hold a PASS or FAIL result of the candidate. A pass is one staging head with at least one valid result, counted over the row issues of the parent, from the comments of the parent's author only; a SKIP is no result |

Other tokens: `no_parent` (no open candidate parent of the running login), `candidate_open` (there are two), `no_row` (the row has no issue under the parent), `scan_failed` (the scan cannot run), `no_staging`. The tokens `git_old`, `gh_failed`, `no_origin` and `upstream_origin` are generic.

## Which result counts for a row

- Only comments of the parent's author count; sub-issues and comments of anyone else are ignored. A row is matched to its sub-issue by its row marker.
- The rows are the rows of the `rows` step of `file-tests.sh`, plus owner extras: a sub-issue of the parent written by the same login whose body holds a row marker with an id the catalogue does not expand to. Its `Safety:` line says whether it is a safety row (missing means yes), and its paths count as `**`.
- For each row, the evidence is the newest valid PASS or FAIL result for the live head, else the newest valid PASS or FAIL result of any commit. A row with no issue, no result or only a SKIP is `MISSING`.
- Evidence for the live head keeps its status, PASS or FAIL.

## The rerun rule

Older evidence is kept (`CURRENT`) or the row runs again (`RERUN`). A row keeps its PASS only when its evidence commit is an ancestor of the new head and no file changed since matches its `paths`; a failed row, and a row whose `paths` is `**`, runs again. A row with no `paths` keeps its result for good. A row that runs again is `MISSING` until its new result is posted, and `ROW <id> MISSING RERUN` names it.

## Waivers

A non-safety row named in the first line of a `WAIVE` comment of the parent's author on the parent is `WAIVED` when the row is not PASS and its evidence holds no finding graded Blocking with the basis Safety. A safety row named in a waiver is never waived, and `never_waived <id>:` is shown. On a non-safety row, a Blocking finding with the basis Safety is never waived either, and `not_waived <id>:` is shown. A waiver for another head, without quoted words, or without a reason is ignored. How the owner gives one is in `refs/run.md`.

## The verdict and ESCALATE

- The verdict is PASS only when no row is FAIL and no row is `MISSING`; otherwise it is FAIL. `passes` is the number of heads with a valid PASS or FAIL result.
- ESCALATE comes instead of a plain FAIL when the verdict is FAIL, passes is 3 or more, and either the live head holds no result (a result on it would be a fourth head) or no row waits for a rerun and a row is FAIL.
- Go is posted only over a PASS verdict; no-go is always allowed. A posted record is the newest record comment of the parent's author, and `check` uses only that one.
