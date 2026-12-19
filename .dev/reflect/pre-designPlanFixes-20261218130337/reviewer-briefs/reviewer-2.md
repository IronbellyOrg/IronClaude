## T1 card excerpt

You are reviewer 2 (persona: qa). You audit whether every requirement-bearing part of the spec .dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/source.md is delivered by a task of .dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/TASK-WF-designPlanFixes-20261218-125911.md with an acceptance criterion that an independent reader could check and that can fail. Read the repository files you need. Grade each finding by what changes if the flawed text is corrected. Blocking only when: Decision (correcting it would change a named decision, behavior, required output, acceptance check or quoted number the plan or design rests on, or its stated reason is false), Missing (a required deliverable, task, behavior or step named by the spec is absent in substance), or Safety (following the plan would lose or expose data or a secret, break a safety boundary, or act outside scope). Medium: a real weakness that blocks nothing above. Note: form only (wording, a wrong line number on a true statement). Unknown is not no: when unsure whether a finding is Blocking or Medium, say why and grade it Blocking only if one of the three bases holds. A zero-finding result is valid; then state what you checked. Never invent a finding. You may only Read, Grep and Glob; do not run commands or edit files; do not write any file: return the card as your final answer.

## Coverage / acceptance section (qa slice)

Pass 1 (parsed ids by `ID_REGEX`): 0 rows. Pass 2 (inference): 58 quote-pinned rows INF-001 to INF-058 (the 42 of the first review plus 16 for section 10), each a verbatim quote of the line it cites (checked by script, 0 invalid). Containment matching against the new plan (threshold 0.6, stopwords removed): 55 of 58 matched; INF-007 (best ratio 0.571, Task 3), INF-008 (0.545, Task 1) and INF-031 (0.571, Task 7) are unmapped by arithmetic and covered in different words (resume in Task 4, parse_flags in Task 1, STOP rules in Task 7). `coverage_pct` null; `coverage_pct_union` 0.9483; `S_dev_density` 0.0517. `inferred_count (58) > parsed_count (0)`: `coverage_degraded: parsed-sparse`; Tier 1 may not stop.

Acceptance check: every task states a failing-test-first evidence file under `./artifacts/` (Tasks 1 to 10) and names the test files and the tests it needs; Task 11 holds the regression gate with its base comparison.

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-18T12:59:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build

### .dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/source.md:1-236

```markdown
# Design: release testing starts the Coder test template build itself

Issue: IronbellyOrg/IronClaude#1432. Base: `origin/integration` b675d633f (contains PR 1439, merged 17 Dec 8:47 PM Central). Plain English overview: `overview.md` next to this file.
Type: component design (a new shell script, edits to one skill, one command, tests and release docs). Format: spec.
Grounding: `index_state: fresh` (codegraph_status, checked_at 2026-12-18T11:34:01Z, worktree root the folder of this checkout); the files changed are shell and markdown, which codegraph does not index, so every fact below comes from Read/Grep on the files named. Facts about the Coder workflow come from reading `IronbellyOrg/Coder` `.github/workflows/coder-staging-template.yml` on `main` (read only, 18 Dec) and the finished run 49969847578 (read only). No workflow was dispatched.

## 1. Verified facts this design rests on

| # | Fact | Source |
|---|---|---|
| F1 | The workflow `coder-staging-template.yml` runs on `schedule` (`7,22,37,52 * * * *`) and `workflow_dispatch`. The dispatch input `sha` is "40 lowercase hex", optional by the form but required by step D-00 for a dispatch. Input `allow_unreleased_tree` (boolean, default false) is optional. | workflow lines 11 to 24, step D-00 |
| F2 | The job runs only from `refs/heads/main` (`if: github.ref == 'refs/heads/main'`, and D-01 refuses any other ref). | workflow `jobs.stage.if`, D-01 |
| F3 | One run at a time: `concurrency: group coder-staging-template, cancel-in-progress: false`. A queued run waits; a newer queued run can replace an older one that is still waiting. The job has `timeout-minutes: 30`. | workflow `concurrency`, `jobs.stage` |
| F4 | A dispatch refuses (red) when the commit is not the head or an ancestor of the IronClaude staging, release or daily ref (D-02), or when the main template tree has no kept proof (D-04, unless `allow_unreleased_tree`). | workflow D-02, D-04 |
| F5 | The version is named `stg-<first 12 hex of sha>-<GITHUB_RUN_ID>-<GITHUB_RUN_ATTEMPT>` (D-06), pushed inactive. Step D-07 prints one log line `STAGING_VERSION=<name>`. In the log of a finished run it appears as `stage<TAB>D-07 Check the result<TAB><timestamp> STAGING_VERSION=<name>`; the same words with `$VERSION_NAME` appear twice in the echoed script text and are not the answer. | workflow D-06, D-07; log of run 49969847578 lines 608, 609, 653: `STAGING_VERSION=stg-35c13f457b94-49969847578-1` |
| F6 | `gh workflow run` takes `-f key=value` and `--ref`, "The created workflow run URL will be returned if available". `gh run list` has `--workflow`, `--event`, `--limit`, `--json databaseId,status,conclusion,event,url,attempt,createdAt,headBranch`. `gh run view <id>` has `--json`, `--log`. | `gh` 2.103.0 `--help` |
| F7 | A run's JSON carries no IronClaude commit (`headSha` is the Coder commit). So a run can be tied to an IronClaude commit only by its dispatch (the run the dispatch created) or by the version line of its log. | `gh run view ... --json` output of run 49969847578 |
| F8 | In `origin/integration` the skill goes from `PROMOTED` straight to Wave 2 (`SKILL.md:100` row `PROMOTED`, Wave 1 row ends at `SKILL.md:64`). `refs/run.md:31` shows the owner a `gh workflow run ... -f sha=<M2>` line and `coder update <workspace>` and says to run neither. That row keys on `MERGED pr=<n> commit=<M2> head=<sha>` and `already_final merge pr=<n> commit=<M2>`, which `promote.sh` prints from the shared `wait_and_merge` (`promote.sh:411`, `:422`) in `merge` and in `run`. | Read of these files |
| F9 | The skill never writes to the Coder repo: `SKILL.md:44` (origin-only rule), `SKILL.md:48`, `SKILL.md:173`, and the command repeats it at `release-testing.md:74`. The command and the skill must carry equal `Will` and `Will Not` bullets (`tests/commands/test_release_testing_command.py:173`). | Read |
| F10 | The skill names a tool-level setting through its "Shared skill parameters" table (`SKILL.md:51-55`, parameter `DOCS_DRIFT`). | Read |

## 2. Decisions

D1. A new script `scripts/build-template.sh` with one subcommand `run` does the dispatch, the identification of the run, the wait and the version read. The skill (the session) runs it; no text tells a person to run anything.
D2. `promote.sh` is not changed. The build is not run from inside it.
D3. The three settings live once, in the "Shared skill parameters" table of `SKILL.md`: `CODER_REPO` = `IronbellyOrg/Coder`, `CODER_WORKFLOW` = `coder-staging-template.yml`, `CODER_REF` = `main`. The script has no default for them: the skill passes all three on every call, so there is no second copy of a default. A script run with one missing is a usage error (exit 2) before any `gh` call.
D4. The command gets two options: `--coder-repo <owner/repo>` and `--coder-workflow <file>`, which replace `CODER_REPO` and `CODER_WORKFLOW` for the run. `CODER_REF` has no option (the workflow itself refuses any ref but `main`, F2). The command file, the refs and the scripts name no branch; `main` is typed in one place only, the `CODER_REF` row of the parameter table in `SKILL.md`. The existing test `test_no_file_of_the_skill_types_a_branch_name` (`tests/skills/test_release_testing_protocol.py:623-627`) forbids `integration`, `master` and `main` in every file of the skill folder, so it is changed to cut exactly that one table row out of `SKILL.md` before it scans (and a new check proves that the row is the only place and that the cut row holds nothing but the parameter). The Will Not Do bullet "Type a branch name, or use the identity file anywhere but Wave 0." (`SKILL.md:168`, `release-testing.md:69`) is reworded in both files, in the same words, to "Type a branch name of the origin repository, or use the identity file anywhere but Wave 0." so the skill does not breach its own rule; the parity test (`test_release_testing_command.py:173`) holds.
D5. The dispatch passes only `sha`. It never passes `allow_unreleased_tree`: a build that the workflow refuses for the missing tree proof is reported with its conclusion, and the owner decides (no silent override).
D6. A failed, cancelled, timed out or unprovable build never stops release testing. The script exits 1 with a `TEMPLATE_BUILD` line; the session says it in one plain line and goes on.
D7. The build is started in the background right after `PROMOTED`, and once per fix cycle for the last merge commit of the cycle and read before the first `live` row. Rows that need no template are not held back.
D8. A build that already exists for the commit is found and reported, not repeated ("resume"). An earlier dispatch that may be for this commit but cannot be proven is reported as uncertain, not repeated.
D9. The line word is `TEMPLATE_BUILD`, not `BUILD`, because `record.sh build` already prints a `BUILD` line that the skill keys on (`SKILL.md:55`, `:81`).

## 3. The script: `scripts/build-template.sh`

### 3.1 Shape

Same layout as `promote.sh` (`promote.sh:52-75`, `:586-600`): `set -u -o pipefail`; `SELF_DIR` from `BASH_SOURCE`; `. "$SELF_DIR/common.sh"`; `USAGE_LINES=( ... )`; one `cmd_run`; a `dispatch()` that accepts `run` and refuses any other subcommand with `usage_error`. Mode 755, `#!/bin/bash`. A header documents usage, output, tokens, contract and the test-only settings, in the style of `promote.sh:1-50`.

```
usage: build-template.sh run --commit <40 lowercase hex> --coder-repo <owner/repo> --coder-workflow <file> --coder-ref <name>
```

The script takes no role flags: it reads no branch of `origin` and makes no `git` call. Every line it prints is a quoted literal that starts with the words `TEMPLATE_BUILD <state>` (one `printf` or `echo` per state, not one `printf 'TEMPLATE_BUILD %s'`), so the existing line-word and key-word tests read it (section 7).

### 3.2 `common.sh` change (shared parsing only)

`parse_flags` (`common.sh:84-153`) learns three flags, validated where the others are, so no later `gh` call sees an odd value:

| Flag | Variable | Rule (usage error 2 otherwise) |
|---|---|---|
| `--coder-repo` | `CODER_REPO_ARG` | `^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$`, and not equal (any letter case) to `$UPSTREAM` (`common.sh:52`), so the upstream project is never dispatched to or read |
| `--coder-workflow` | `CODER_WORKFLOW_ARG` | `^[A-Za-z0-9][A-Za-z0-9._-]*\.ya?ml$` (a file name, no slash, no leading dash) |
| `--coder-ref` | `CODER_REF_ARG` | the branch-name rule the role flags use (`common.sh:102`: `^[A-Za-z0-9._/-]+$`, no leading dash, no `..`) |

The existing closed list of known flags (`common.sh:89`) gains the three names. `need_set` (`common.sh:156`) gains the three names. The other existing behavior of `parse_flags` is unchanged (the repeat guard of 3.3 is off unless a script turns it on). `common.sh` lines after `parse_flags` move down, so the three line numbers of `docs/testing/release/a6-baseline.md:27-29` (`common.sh:239`, `:243`, `:249`) are updated to the new lines (the baseline test fails until they are).

### 3.3 Argument rules checked before any `gh` call

`cmd_run` sets `NO_REPEAT=1`, calls `parse_flags "commit coder-repo coder-workflow coder-ref" "$@"`, then `need_set commit coder-repo coder-workflow coder-ref`, then checks that `--commit` matches `^[0-9a-f]{40}$` (the shared rule accepts 7 to 40 hex in any case; the workflow wants 40 lowercase, F1). Missing, option-shaped or malformed values, an unknown flag, a flag with no value and a flag given twice are all `usage_error` (exit 2, usage text on stderr, nothing on stdout, no `gh` call). Today `parse_flags` takes the last value of a repeated flag silently; so it gains one guard: a variable `NO_REPEAT` (default empty, in the State block of `common.sh`) and a string of the flag names already seen; when `NO_REPEAT` is `1` and a name comes a second time, `usage_error "$1 is given twice"`. Only `build-template.sh` sets `NO_REPEAT`, so the three existing scripts keep their behavior exactly. The script does not check for `jq`: Wave 0 of the skill already stops with `E-NO-JQ` when it is missing, and a `REFUSE` line from this script would be read by the generic `REFUSE <token>` row as a stop of release testing.

### 3.4 Output lines and exit codes

All on stdout, one per line, no color, free text clipped with `clip` (`common.sh:189`) so a message can never forge a line.

| Line | Exit | Meaning |
|---|---|---|
| `TEMPLATE_BUILD resumed run=<id> version=<name> commit=<40 hex> url=<url>` | 0 | A finished successful run for this commit already exists; nothing was dispatched |
| `TEMPLATE_BUILD dispatched run=<id> url=<url> commit=<40 hex>` | (progress line) | The run this dispatch created was identified; the wait follows |
| `TEMPLATE_BUILD done run=<id> version=<name> commit=<40 hex> url=<url>` | 0 | The run finished with conclusion `success` and its log proves the version |
| `TEMPLATE_BUILD failed run=<id> conclusion=<value> url=<url> commit=<40 hex>` | 1 | The run finished with any other conclusion (`failure`, `cancelled`, `timed_out`, ...) |
| `TEMPLATE_BUILD timeout run=<id> url=<url> commit=<40 hex> waited=<seconds>` | 1 | The run had not finished when the wait bound passed; nothing was cancelled |
| `TEMPLATE_BUILD not_started why=dispatch_refused: <text>` | 1 | `gh workflow run` failed; no dispatch was confirmed (a call that timed out may still have been accepted, so the in-flight check of step 2 is what stops a repeat) |
| `TEMPLATE_BUILD uncertain why=<token> [run=<id>] [url=<url>]: <text>` | 1 | Cannot prove the state; nothing guessed |

`why=` tokens of `uncertain`: `dispatch_in_flight` (an earlier dispatch run is still running or queued, so a start now might duplicate it, and its commit cannot be read until it ends), `run_not_found` (the dispatch was accepted but no new run showed within the find bound), `run_ambiguous` (more than one new run showed), `run_unreadable` (a `gh` read failed, timed out or printed no JSON, or a run's URL is not under the configured repo), `version_missing` (conclusion `success` but the log has no `STAGING_VERSION=` line from step D-07), `version_mismatch` (the line exists but its name is not `stg-<first 12 hex of the commit>-<run id>-<attempt>`).

`version=` is printed only by `resumed` and `done`, and only after the check of 3.6. No other line contains the word `version=`.

Exit 2 is usage only. The script prints no `REFUSE` line and adds no refusal token. The `not_started` and `uncertain` words are states of `TEMPLATE_BUILD`; the text spells them out in plain words in the reactions and error tables and backticks them only inside the full line form (for example `TEMPLATE_BUILD not_started`), because the existing test at `tests/skills/test_release_testing_protocol.py:917-920` rejects a lone backticked snake_case span that is not a refusal token, a result key, a pr-submit status or `not_run`.

### 3.5 Steps of `cmd_run` (all `gh` calls carry `--repo "$CODER_REPO_ARG"`; no `gh api`)

1. Validate (3.3). `$C` is the commit.
2. **Look first (read only).** Two reads, both with `--repo <coder> --workflow <file> --limit 20`: (a) all events, `--json databaseId,status,conclusion,event,url,attempt,createdAt`; (b) `--event workflow_dispatch`, `--json databaseId,status,url`. A failure, a timeout or a non-array answer of either: `uncertain why=run_unreadable`, exit 1, no dispatch. From (a), newest first, for each run whose `status` is `completed` and `conclusion` is `success`, read its log (`gh run view <id> --repo <coder> --log`) and look for a version line (3.6) for the commit `$C` and that run's id and attempt. At the first proof print `resumed`, exit 0. A log that cannot be read ends the call with `uncertain why=run_unreadable run=<id>`, exit 1, no dispatch (it cannot be told whether that run is for `$C`; this keeps D8). One narrow exception: a run whose event is not `workflow_dispatch` and whose read failed with an answer that holds `log not found` (what `gh run view` prints when the log download returns 404, read in its source) or `HTTP 410` (GitHub says the log is gone) is skipped with one `note:` line on stderr; a timeout or any other failed read is never skipped, and a dispatch run is never skipped. UNVERIFIED: the exact answer for an expired log (the `HTTP 410` text); the test fixes the two texts above (`log not found`, `HTTP 410`) as the only skip signal, its fixture uses them, and a different answer fails safe (`uncertain`). (shortcut: no proof from an expired log, so an old build may be repeated once; upgrade by keeping a per-commit record only if that becomes a problem). The scan as a whole stops at the scan bound (below): then `uncertain why=run_unreadable`. From (b): if any run has a status other than `completed`: `uncertain why=dispatch_in_flight run=<id> url=<url>`, exit 1 (its commit cannot be read until it ends). The ids of list (b) are the **baseline**, taken with the very query that step 4 repeats.
3. **Dispatch (the one write).** `gh workflow run <file> --repo <coder> --ref <ref> -f sha=<C>`; stdout and stderr captured; on a non-zero exit or a timeout: `not_started why=dispatch_refused: <clipped stderr>`, exit 1. No other input is passed.
4. **Identify the run.** If the dispatch stdout holds a line equal to `https://github.com/<coder>/actions/runs/<digits>` (the repo compared in any letter case), that id is the run. Otherwise poll list (b) every interval until exactly one id is outside the baseline: that is the run; two or more: `uncertain why=run_ambiguous`; none after the find bound: `uncertain why=run_not_found`. A `gh` failure here: `run_unreadable`. Print `dispatched`.
5. **Wait.** Poll `gh run view <id> --repo <coder> --json status,conclusion,attempt,url,event,databaseId` every interval. The answer must name the same id, event `workflow_dispatch`, and a `url` equal, in any letter case, to `https://github.com/<coder>/actions/runs/<id>`; otherwise `run_unreadable`. Anything but `status: completed` keeps waiting until the wait bound: then `timeout`.
6. **Judge.** Any conclusion but `success`: `failed conclusion=<value>`. A `cancelled` dispatch (GitHub cancels a waiting run when a newer one queues behind the same group, F3; the newer one, a scheduled tick, may build the same commit) is reported as failed like any other: the tick has not finished at that moment, so a scan then would prove nothing. A rerun after the tick ended looks again in step 2 and reports `resumed` when the tick built the commit. Conclusion `success`: read the log and apply 3.6; print `done` or the `uncertain` line. A rerun after a `failed` or `cancelled` run therefore dispatches a new build (nothing proves a version); that is the intended retry.

Every `gh` call runs under `timeout <GH_TIMEOUT> gh ...` when `command -v timeout` finds it (the pattern of `src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh:51`); without `timeout` (a machine that lacks GNU coreutils) the call runs unbounded and only the loop bounds below apply. A timeout counts as a failed read. Bounds (constants of the script header; the text states none of them, a test reads them from the script): poll interval 30 seconds; wait bound 3600 seconds (two workflow job limits of 30 minutes, F3: one queued behind one running; a chosen default, not a GitHub limit); find bound 120 seconds; one `gh` call 120 seconds (`GH_TIMEOUT`); the scan of step 2 as a whole 600 seconds (`SCAN_BOUND`); list size 20. Test-only environment settings shorten them: `RELEASE_TESTING_BUILD_BOUND`, `RELEASE_TESTING_BUILD_INTERVAL`, `RELEASE_TESTING_BUILD_FIND_BOUND`, `RELEASE_TESTING_BUILD_GH_TIMEOUT`, `RELEASE_TESTING_BUILD_SCAN_BOUND` (numbers of seconds; a non-number is a usage error), as `promote.sh:43-45` does for its wait. The script always ends within the sum of these bounds, so the Wave 2 wait for its last line is bounded too.

### 3.6 The version proof

From the log text, keep lines whose second tab field is exactly `D-07 Check the result` and whose third field, after its leading timestamp and one space, is exactly `STAGING_VERSION=<name>` with `<name>` matching `^stg-[0-9a-f]{12}-[0-9]+-[0-9]+$`. Exactly one such line must exist. Its name must equal `stg-<first 12 hex of $C>-<run id>-<attempt of that run>`. Zero lines: `version_missing`. One line that differs, or more than one line: `version_mismatch`. The echoed script text (`echo "STAGING_VERSION=$VERSION_NAME"`) never matches because its name part is not hex-shaped (F5). Terminal escape bytes are stripped before matching. The value printed is the matched name, never one built by the script.

### 3.7 Safety contract (script header and tests)

- Uses only the session's own `gh` login. Reads no token, no credential file, no environment value; prints none. Writes no file: it keeps nothing on disk (pipes and shell variables only), so no temporary folder is made and no cleanup is needed.
- `gh` subcommands used: `workflow run`, `run list`, `run view`. Never `workflow enable|disable`, `api`, `run rerun|cancel|delete`, and never the input `allow_unreleased_tree`. The schedule is not touched.
- Every `gh` call names the configured repo with `--repo`; it never names `origin`'s repo and never the upstream project (refused in 3.2).
- No `git` call at all.
- A resumed or repeated run is safe: it reads first and writes at most one dispatch.

## 4. Skill and command text

### 4.1 `SKILL.md`

- **Files table** (`SKILL.md:21-40`): add row `scripts/build-template.sh` | wave 1 and wave 3: `run`.
- **Call rules** (`SKILL.md:44`): after "Nothing is pushed to, fetched from or opened against any repo other than `origin`, and the upstream is never touched." add: "The one exception is `scripts/build-template.sh`: it starts one run of one workflow in the repository named by `CODER_REPO` and reads that run back, with `--repo <coder-repo>` on every call." (`SKILL.md:48`): "Never write to the Coder repo except through that one dispatch, run a `human` row, or show or post a secret."
- **Shared skill parameters** (`SKILL.md:51-55`): three rows, `CODER_REPO`, `CODER_WORKFLOW`, `CODER_REF`, with the defaults and meanings of section 2 D3/D4. One source of the defaults.
- **Waves table, Wave 1** (`SKILL.md:64`): Commands column adds `build-template.sh run`; Ends when: "the `PROMOTED` line is shown ... and the parent `<P>` is open, and the Coder build of step (e) is launched in the background" (launched, not finished: a later `TEMPLATE_BUILD not_started` line cannot keep Wave 1 open).
- **Wave 1 step (e)** after (d) (`SKILL.md:78`): "(e) Only on the `PROMOTED` line: run `scripts/build-template.sh run --commit <M> --coder-repo <CODER_REPO> --coder-workflow <CODER_WORKFLOW> --coder-ref <CODER_REF>` in the background, `<M>` being the `commit=` value of that line (never `source=`), and `CODER_REPO` and `CODER_WORKFLOW` being the command's `--coder-repo` and `--coder-workflow` when the owner typed them. Do not wait for it: Wave 1 is over once it is launched, whatever it later prints. No other line starts it: not `REFUSE`, not `WAITING needs_approval`, not `NEXT open_pr`. It never changes the promotion and is never run by hand by a person."
- **Wave 2 step** (`SKILL.md:79`): add: "Before the first `live` row, read the line that ends the script (the line `TEMPLATE_BUILD` followed by `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain`; the progress line `dispatched` is not the end; the script always ends within its own bounds) and say it to the owner in one plain line as the reactions table says; rows of the other runners do not wait for it."
- **Wave 3 step** (`SKILL.md:80`): add: "Start the build once per fix cycle, for the `commit=` of the last `MERGED` or `already_final merge` line of `scripts/promote.sh merge` before the rows rerun (several fix pull requests merged before one rerun are one cycle), as step (e) does. If a build this session started earlier is still running, read its ending line first, then start the next one. The `live` rows that rerun on the new head read its ending line first."
- **Reactions table** (`SKILL.md:91-107`): one row `TEMPLATE_BUILD`: "`done` or `resumed`: say in one plain line that the Coder test template version `<version>` was built from `<commit>` (run link `<url>`), that it is inactive, and that a person with template admin rights makes it the active version and updates the test workspace; this session does neither and prints no command for it. `TEMPLATE_BUILD dispatched`: say nothing yet. `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` and `TEMPLATE_BUILD uncertain`: say in one plain line which of them it is and its reason (for `uncertain`, the `why=` in plain words; for `failed`, the conclusion), that no version is claimed, and that release testing goes on; the live rows wait for that ending line for as long as the script's own bounds allow (its header lists them; the text states no number), then run on the stand-in as `refs/helpers.md` says, or stay `MISSING` for the owner's waiver. Never start a second run in the same message. To check again later, run the same script command once more: it reports a finished build it can prove, and reports `uncertain` while an earlier start is still running; after a `failed` or `cancelled` build it starts a new build."
- **Error table** (`SKILL.md:117-154`): one row: "`TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain`" | "Say it in one plain line; the tests go on; no version is claimed" | "No".
- **Will Do / Will Not Do** (`SKILL.md:156-175`, equal in `release-testing.md`): Will Do adds "Start the Coder test template build for the promoted commit, read it back and report its version; a build that fails or cannot be proven is reported and the tests go on." Will Not changes "Start a fourth pass on one candidate, or write to the Coder repo." to "Start a fourth pass on one candidate, or write to the Coder repo other than the one dispatch of `scripts/build-template.sh`." and "Type a branch name, or use the identity file anywhere but Wave 0." to "Type a branch name of the origin repository, or use the identity file anywhere but Wave 0." Existing "Run a docs update, or print a command for a person to run one." stays.

### 4.2 `refs/run.md`

Replace the row at `run.md:31`. New row: on `MERGED pr=<n> commit=<M2> head=<sha>` and `already_final merge pr=<n> commit=<M2>` printed by `promote.sh merge` (a fix pull request): note `<M2>` and start the build once, for the last `commit=` of the fix cycle, as Wave 3 of `SKILL.md` says (a text test checks that both files carry the same rule: one build per cycle, started after an earlier session-started build has ended); the same lines printed by `promote.sh run` start nothing (its `PROMOTED` line does). The `gh workflow run` line and `coder update <workspace>` are removed; no path of this skill changes the Coder repo except that one dispatch; a person's step of making the version active and updating the workspace is said in words only. Add one sentence to "Who runs a row": a `live` row waits for the build line of the head it runs on.

### 4.3 `refs/promote.md`

One short section "The Coder test template build": what step (e) does, the line forms (names only, no numbers), that the build is read-only for the promotion and never delays it, and that a person (not this session) makes the new version active.

### 4.4 `refs/helpers.md` (one sentence, line 37)

When a `TEMPLATE_BUILD done` or `resumed` line exists for the head under test, the evidence line may add `template=<version>`; whether the live session runs it stays the driver's to state with `where=`.

### 4.5 `commands/release-testing.md`

- `argument-hint` and Usage: `[--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]`.
- Options table: two rows (`--coder-repo`, `--coder-workflow`), each "no", with the default named as `CODER_REPO` and `CODER_WORKFLOW` of the skill (no value typed in the command file).
- STOP rules (these fire before activation, so before any promotion): add "a `--coder-repo` that is not `owner/repo`", "a `--coder-repo` that names the public upstream project (`superclaude-org/superclaude_framework`, in any letter case)" and "a `--coder-workflow` that is not a file name ending `.yml` or `.yaml`".
- Opening list: new bullet **Builds the Coder test template.** after Promotes.
- Boundaries `Will` / `Will Not` equal to the skill (4.1). Outputs paragraph: one clause that the result block is unchanged (no new key) and the build is said in plain words where it happens.
- No branch name in the file (the test at `tests/commands/test_release_testing_command.py:165`).

### 4.6 Not changed

`templates/result.md` and `refs/result.md` (the result block keeps its keys; `next` is unchanged), `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh`, every template.

## 5. Release docs

- `docs/testing/release/G01-routing-help.md:68`: add `scripts/build-template.sh` to the presence loop. Expected result stays the same.
- `docs/testing/release/README.md`: one line under the offline tier: the build helper is tested only with fake GitHub answers; a live dispatch is not part of any release test row.
- `docs/testing/release/a6-baseline.md:27-29`: the three `common.sh` line numbers move (3.2). No new line is added, because every `gh run ...` and `gh workflow ...` string of the new script, including words inside `printf` and note messages, carries `--repo` or is not written as a `gh` command (the A6 scan reads every such string in a `.sh` file: `tests/skills/test_release_testing_baselines.py:187`, `tests/pr_submit/test_static_grep.py:31`); a test of the new file runs the A6 scan on the script alone.
- `docs/user-guide/commands.md:827-835` (usage line and options table of the command): the two new options; and `:853`, which says the command will not "write to the Coder repo" and "does not build ... the Coder test template: those are separate items": both statements become false and are reworded (one dispatch, one run read back).
- `src/superclaude/core/HOW-WE-WORK.md:239` lists `[--commit <sha>] [--team <path>]` on the base, so it is edited to carry the two new options (decision made now); then, as `CLAUDE.md` says, the byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` is copied again and the level-table copy into `src/superclaude/core/CLAUDE.md` is rerun (the tests check both). The plan re-reads `:308` and edits it only if it holds the same list.
- `CHANGELOG.md` under `[Unreleased]`: one `### Changed` entry (the pattern of the 1439 entry).

## 6. Failure behavior (summary)

| Case | Line | What the session does | Release testing |
|---|---|---|---|
| Dispatch refused (no permission, workflow missing, wrong repo) | `not_started why=dispatch_refused` | says it; no version | goes on |
| Dispatch accepted, run not seen / two new runs / a read fails | `uncertain run_not_found / run_ambiguous / run_unreadable` | says it; no version; no second dispatch | goes on |
| Earlier dispatch still running | `uncertain dispatch_in_flight` | says it; no dispatch | goes on |
| Build fails (for example the workflow refuses the tree proof, F4), is cancelled by a newer queued run (F3), or times out in Coder | `failed conclusion=...` | says the conclusion | goes on |
| Wait bound passes | `timeout` | says it; nothing cancelled | goes on |
| Success but no valid version line | `uncertain version_missing / version_mismatch` | says it; no version | goes on |
| Same promotion entered again | `resumed` (a proven finished build) or `uncertain dispatch_in_flight` | reports it | goes on |
| Same promotion entered again after a red or cancelled build | a new `dispatched` and its ending line (nothing proves a version, so a retry is intended) | reports it | goes on |
| Dispatch cancelled by a newer queued run | `failed conclusion=cancelled`; a rerun after that newer run ended finds its build (`resumed`) when it was for the commit | reports it | goes on |
| Two fix pull requests merge in one cycle | one build, for the last `commit=`, started after an earlier session-started build has ended | reports it | goes on |
| One `gh` call hangs | timeout of that call; the scan as a whole is bounded; the script ends within its bounds | reports `uncertain run_unreadable` or `timeout` | goes on |
| The log of an old non-dispatch run is gone (`log not found` or `HTTP 410`) | skipped with a note on stderr; the build may be repeated for that commit (one more inactive version at worst) | reports the new build | goes on |
| Any other failed or timed out log read, or any failed read of a dispatch run's log | `uncertain run_unreadable`, no dispatch (a repeat of a build that may exist is never made blind) | reports it | goes on |
| Bad parameter at the command | the STOP rule prints the usage block before any promotion (including the upstream project as `--coder-repo`) | nothing started | not started |
| Bad parameter reaching the script | usage error (exit 2) | stops this call only; nothing started | goes on without a build |

## 7. Tests (each behavior has a test that fails first; every new test reads only tracked files and fake `gh` answers; no live dispatch)

New file `tests/skills/test_release_testing_build_template.py`, using `FakeGh`/`ScratchRepo` of `tests/skills/release_testing_fakes.py` (`on`, `on_seq`, `fail`, `calls`); `FakeGh` needs no change. Cases:

1. **Arguments, before any gh call** (gh call log empty): missing each flag; short sha; uppercase sha; sha with a non-hex char; a repeated flag; option-shaped value for each of the four; `--coder-repo` malformed; `--coder-repo` equal to the upstream project in any letter case; `--coder-workflow` with a slash, without `.yml`, with a leading dash; `--coder-ref` with `..`; unknown flag; unknown subcommand; no arguments (usage text, exit 2).
2. **Dispatch uses the full promoted commit**: scratch repo with `m = make_merge()` distinct from `x`; run with `--commit m`; the recorded call is exactly `workflow run <wf> --repo <repo> --ref <ref> -f sha=<m>`; no call contains `x`; no `allow_unreleased_tree`; `sha=` appears once.
3. **Defaults come from the skill table, in one place**: read `CODER_REPO`, `CODER_WORKFLOW`, `CODER_REF` defaults from the parameter table of `SKILL.md`; assert they are `IronbellyOrg/Coder`, `coder-staging-template.yml`, `main`; run the script with those values and assert every `gh` call names them; assert the script text holds none of the three default strings.
4. **Override changes both dispatch and readback**: run with other values; every recorded call (`run list`, `workflow run`, `run view`, log read) names the override; none names the default repo or workflow.
5. **Correlation**: the fixture list holds an older scheduled run (success, with a log of another commit), another earlier dispatch run (success, log of another commit) and the new run; the report names the new run's id and its own version; a log of another run holding a valid-looking version of another commit is never reported. Both identification paths: URL printed by `gh workflow run`, and no URL (baseline difference); plus `run_ambiguous` (two new ids), `run_not_found` (none), a printed URL of a different repo (`run_unreadable`); a fixture of 25 runs in which an old dispatch run lies outside the newest 20 of all events but inside the newest 20 dispatches (the baseline must hold it, so the fallback finds exactly one new run); the repo typed in lower case while GitHub's URL has other letter case.
6. **Success report**: a run view sequence `queued`, `in_progress`, `completed success`; the log text is a real-form fixture (tab fields, timestamp, the echoed `$VERSION_NAME` decoys) with the D-07 line; stdout is `dispatched` then `done` with the exact version, url and commit; exit 0. Version shape check: name equals `stg-<first 12>-<id>-<attempt>`; a decoy-only log gives `version_missing`; a wrong-commit line gives `version_mismatch`; two lines give `version_mismatch`; escape bytes in the line do not break the match.
7. **Never a success claim or a guessed version**: dispatch refused; run view failing; non-JSON; conclusion `failure`, `cancelled`, `timed_out`; wait bound passes (`RELEASE_TESTING_BUILD_BOUND` small); log read failing. In each, stdout holds no `version=` and no `done`, exit is 1.
8. **Resume and no blind repeat**: a finished success run whose log proves the commit gives `resumed` with no `workflow run` call; runs whose logs prove another commit give a normal dispatch; an in-flight `workflow_dispatch` run gives `dispatch_in_flight` with no dispatch; a list read failure and a log read failure give `run_unreadable` with no dispatch; a second call after a first `done` (same fake state) resumes; a list of a red earlier run only dispatches a new build; the log of an old scheduled run answering `log not found` (and one answering `HTTP 410`) is skipped with a note and the scan goes on (dispatch follows), while a log read that fails once with another answer, or a timeout, for a fresh dispatch run of this commit gives `run_unreadable` and no `workflow run` call; a `cancelled` conclusion is `failed conclusion=cancelled`, and a later call, with the newer run finished and its log proving the commit, gives `resumed`; two `merge` cases in a row with the first run still `in_progress` give `dispatch_in_flight` for the second call (the session's rule to wait is a text test).
8b. **Hangs**: a fake `gh` that sleeps past `RELEASE_TESTING_BUILD_GH_TIMEOUT` makes that call a failed read; the scan stops at `RELEASE_TESTING_BUILD_SCAN_BOUND`; the whole script ends within the bounds (small test values); with `timeout` hidden from `PATH` the script still gives its normal lines.
8c. **From a real promotion line**: a scratch `promote.sh run` that ends `PROMOTED commit=<m> source=<x> pr=<n>` (the existing promote fixtures, `tests/skills/test_release_testing_promote.py:906-940`) has its `commit=` value parsed by the test and passed to the helper; the dispatch carries `m`, never `x`.
9. **Session authentication only and no leak**: `GH_TOKEN` canary of `ScratchRepo.env()` is in no stdout, stderr or recorded body; the script writes no file (the scratch checkout tree and temp folder are unchanged); the set of `gh` subcommands called is a subset of `workflow run`, `run list`, `run view`; no `api`, `enable`, `disable`, `rerun`, `cancel` call; the script text has none of those words in a `gh` line.
10. **Header and bounds**: the bounds named in the header exist as constants; the text of the skill states none of those numbers (it is read back from the script, the existing rule at `tests/skills/test_release_testing_protocol.py:1190`).

Changes to existing tests (deliberate, kept narrow):

- `tests/skills/test_release_testing_protocol.py`: `SCRIPTS` (`:56`) and `COMMAND` (`:119`) include `build-template`; the generic checks (dispatcher arms, usage run through the real script, refusal tokens, line words and keys, the Files table, installed paths) cover the new script; the `gh workflow run` exemption in `test_every_gh_command_names_the_origin_repo_or_is_exempt` (`:1225`) is replaced by a test that no text file holds a `gh workflow run` span or `coder update`; new text tests: step (e) fires only on `PROMOTED`, takes `commit=` and never `source=` (reads the words of the Wave 1 step), the reactions row names every `TEMPLATE_BUILD` state the script prints and states "no version is claimed" for the non-success ones, the error-table row says "No", the Will/Will Not wording, the parameter table rows and defaults, the `run.md` row keys on `promote.sh merge` and starts nothing for `promote.sh run`, and the first-`live`-row rule. `READ_ONLY` (`:72`) is not extended: the new script is not read-only and the text makes no read-only claim for it. Further existing tests of this file that the new script and the new step (e) line touch, each changed on purpose: `PLACEHOLDERS` (`:106-118`) gains `<M>`, `<CODER_REPO>`, `<CODER_WORKFLOW>`, `<CODER_REF>` (asserted at `:832` and `:843`); `placeholder_values` and `concrete` (`:805-835`) give them values so the command line of step (e) runs through the real script and exits as a usage error or a normal line, not as a wrong form (`:866-868`); `command_forms` (`:797`) and `commands_of_text` (`:248`) match `build-template` too; the assertion that every command line carries `ROLES` (`:848`) excepts `build-template.sh`; `len(arms) == 10` (`:899`) becomes 11; the test that every backticked snake_case span is a refusal token or a known word (`:917-920`) is satisfied by writing `TEMPLATE_BUILD not_started` as one span (the design's text never backticks `not_started` alone); the line-word and key-word tests (`:1012-1019`, `:1298-1302`) read the quoted literals of the script (3.1); `test_no_file_of_the_skill_types_a_branch_name` (`:623-627`) cuts the `CODER_REF` row (2, D4) and a new check proves `main` occurs nowhere else in the skill folder. `tests/commands/test_release_testing_command.py:91` pins the opening sentence of `SKILL.md:15` ("`--commit <sha>` and `--team <path>`"): the sentence is extended, not replaced, to name the two new options after those two, so the pin holds; the pin and the extension are both asserted.
- `tests/commands/test_release_testing_command.py`: `OPTION_ROWS` (`:15`) gains the two options; `argument-hint` (`:68`) and usage (`:95`) expectations; the STOP rule strings (`:104-109`); `--repo` stays forbidden as an option; the `Will`/`Will Not` parity test (`:173`) stays; the no-branch-name test (`:165`) stays and guards `CODER_REF`'s value `main`.
- `tests/skills/test_release_testing_e2e_install.py:817-848`: the installed script list and the usage run include `build-template.sh` (exit 2, `usage: build-template.sh`).
- `tests/skills/test_release_testing_baselines.py` needs no edit; its data file `docs/testing/release/a6-baseline.md` moves three numbers.

Regression gate (run from the repo root after `make sync-dev`): `uv run pytest tests/skills/test_release_testing_*.py tests/commands/test_release_testing_command.py -q`, then `uv run pytest`, `make lint`, `make verify-sync`. Full-suite failures are compared with a clean checkout of `origin/integration`.

## 8. Files changed (allowed set)

`src/superclaude/skills/sc-release-testing-protocol/{SKILL.md, refs/run.md, refs/promote.md, refs/helpers.md, scripts/common.sh, scripts/build-template.sh (new)}`; `src/superclaude/commands/release-testing.md`; `tests/skills/{test_release_testing_build_template.py (new), test_release_testing_protocol.py, test_release_testing_e2e_install.py}`; `tests/commands/test_release_testing_command.py`; `docs/testing/release/{README.md, G01-routing-help.md, a6-baseline.md}`; `docs/user-guide/commands.md`; `CHANGELOG.md`; `src/superclaude/core/HOW-WE-WORK.md` with its two copies as 5 says; the plan package under `.dev/tasks/`; this design folder. Not touched: `promote.sh`, `file-tests.sh`, `record.sh`, the templates, any file outside this list, the Coder repository, `.claude/` (regenerated by `make sync-dev`, never staged). The issue's 600-line figure was an estimate, not a gate; the tests alone are expected to pass it.

## 9. Differences from the issue text, and why

- Added files the issue's list left out: `docs/testing/release/a6-baseline.md` (line numbers of `common.sh` move), `refs/helpers.md` (one sentence), `CHANGELOG.md`, the new test file. The issue's allowed list had `test_release_testing_promote.py`; its cases live in the new file because `promote.sh` is untouched.
- The issue says PR 1374 must merge first: it merged as PR 1439 on 17 Dec, so the condition is met.
- The manual handoff at `refs/run.md:31` also fired on a promotion (F8); the new row keys on `promote.sh merge` and `PROMOTED` removes the double trigger.
- The version source is no longer "Not known yet": the workflow prints it in step D-07 and builds its name from the run id and attempt (F5), so no change to the Coder repository is needed.

## 10. Findings of the first plan review that the next plan must fix (regeneration brief)

A first plan built from sections 1 to 9 was reviewed and failed (report: `.dev/reflect/pre-design-20261218120109/REPORT.md`, 8 blocking findings, 5 medium). The next plan keeps the design of sections 1 to 9 unchanged and fixes every item below. Every task of the plan must have acceptance criteria that can pass when that task and the tasks before it are done, and no earlier than that.

### Must fix (blocking)

- Regression gate. The last task's acceptance runs `uv run pytest` (the full suite), `make lint` and `make verify-sync`, and compares the full-suite failures with a clean checkout of `origin/integration`: a failure that also fails there is listed in a file under `./artifacts/` and is not blamed on this change (section 7, regression gate).
- Tests that need a `gh` call are written in the task where the script first makes a `gh` call, not in the task that only creates the script, its argument validation and its interim body. The interim body is declared as interim in its task and replaced by the next task.
- The scan of step 2 treats a log that is not proof for the commit (no version line, a line for another commit, more than one line) as "skip to the next run". The outcomes `version_missing` and `version_mismatch` belong to the judge of step 6 and its task. After the scan finds no proof and no in-flight run, the script goes on to the dispatch of step 3.
- Order of the settings and their tests. The three rows `CODER_REPO`, `CODER_WORKFLOW` and `CODER_REF` of the parameter table of `SKILL.md`, and the tests that read them (design test 3, the branch-name test cut of the `CODER_REF` row, and the `NOT_OUTPUT` change below) come in a task before the tasks that need them. The Files-table row of `SKILL.md` is added in the same task that creates `scripts/build-template.sh`, because the existing test requires every file on disk to be listed there.
- The words `CODER_REPO`, `CODER_WORKFLOW` and `CODER_REF` are added to `NOT_OUTPUT` (`tests/skills/test_release_testing_protocol.py:81-93`) in the same task that adds the table rows, because the line-word tests (`:991-1019`) treat every backticked all-capital word that is not in that set as a word a script prints.
- The assertion that every code file holds at least one refusal token (`tests/skills/test_release_testing_protocol.py:936-937`) excepts `build-template.sh`, which prints no REFUSE line (section 3.4); this is changed in the task that adds `build-template` to `SCRIPTS`.
- The edit of `refs/run.md:31` (which removes the `gh workflow run` and `coder update` text) is made in the same task as the new test that no text file holds those spans, because `text_files()` includes `refs/run.md`.
- The Will Do and Will Not Do bullets of `SKILL.md` and of the command file are changed in one task, because `tests/skills/test_release_testing_protocol.py:1709-1716` and `tests/commands/test_release_testing_command.py:173` both require them equal.
- Task 5 style claims: an acceptance bullet may not require a test that a later task writes; it names the test file and the tests it requires.

### Must fix (medium)

- The row `PROMOTED | Go to Wave 2` of `SKILL.md` (line 100) says to run step (e) of Wave 1 and then go to Wave 2.
- No task lets the executor edit `src/superclaude/cli/install_skill.py` (it is outside the allowed set of section 8). If the installed skill folder lacks the script, the install-test task stops and reports.
- The sentences of `SKILL.md` (lines 17 and 71) and the Will Do bullet "pass the three role values to every script" gain "except `scripts/build-template.sh`", and the same bullet of the command file is changed to match.
- The test that the script text holds none of the three default strings (design test 3) checks whole words, and design test 10 (the skill text states none of the bound numbers) is named in a task's own test list.
- `parse_flags` resets its list of seen flag names at the start of every call; a test calls it twice in one shell. `common.sh` gains no `jq` check (it already uses `jq`).
- `docs/developer-guide/release-pipeline.md:107` ("Three scripts ... All three take the three role values") becomes stale but is outside the allowed set: the plan does not edit it, and the pull request body names it as a follow-up.
- `src/superclaude/core/HOW-WE-WORK.md` line 239 holds the bracket option list and line 308 names the options in prose; the task edits both to name the two new options, then rechecks the two copies.
- The test that hides `timeout` builds its own `PATH` folder of links to the tools the script needs, without `timeout`, because the fake `gh` environment always puts `/usr/bin` and `/bin` on `PATH`.
```

### .dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/TASK-WF-designPlanFixes-20261218-125911.md:1-187

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designPlanFixes-20261218-125911
version: "1"
priority: Medium
created_date: "2026-12-18"
---

# Release testing starts the Coder test template build itself

Source: ./source.md
Goal: After `/sc:release-testing` promotes a commit to staging, the skill itself starts the Coder staging template build for the promoted merge commit through the new `scripts/build-template.sh`, reads that one run back and reports the proven template version; the Coder repository, workflow file and branch are defaulted settings kept in one place; a failed or unprovable build is reported while the tests go on; and every task can pass its own acceptance criteria with only the tasks before it done.

## Constraints

- Section numbers below ("section 3.5", "section 7") mean the headings of `./source.md`. Section 10 of the source is the list of findings of the first plan review; every item in it is carried out in the task named for it below.
- Tests come first: for every behavior, write the test, run it, save the failing run output to the `./artifacts/` file the task names, then make it pass. An acceptance bullet names the test file and the tests it needs; it never requires a test that a later task writes.
- Python is run with `uv run` only. No task dispatches a live workflow: every test uses the fake `gh` of `tests/skills/release_testing_fakes.py` (`FakeGh`, `ScratchRepo`) and reads only tracked files.
- `src/superclaude/` is the source of truth. After the edits run `make sync-dev` so the ignored development copies match; the generated development copies under the ignored `.claude/` folder are never staged or committed.
- Plain English in every text file this plan edits, with no em dash and no en dash (the skill tests check this). The skill and the command never print a command for a person to run.
- `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh`, `templates/` and `refs/result.md` of the release-testing skill, `src/superclaude/cli/install_skill.py` and `docs/developer-guide/release-pipeline.md` are not edited. No file of the Coder repository is touched. `.dev/issues/` is never committed.
- Skill folder in this plan: `src/superclaude/skills/sc-release-testing-protocol/` (written "skill folder"; script paths are `scripts/...` inside it). The protocol test is `tests/skills/test_release_testing_protocol.py`; the command test is `tests/commands/test_release_testing_command.py`; the new test file is `tests/skills/test_release_testing_build_template.py`.

## Phase 1: Shared flag parsing for the build helper

## Task 1: Add the three Coder flags and the repeat guard to `parse_flags`

Edit `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh` (sections 3.2 and 3.3). In `parse_flags` (line 84) add the flags `--coder-repo`, `--coder-workflow` and `--coder-ref` to the closed list of known flags (line 89), each checked through `usage_error`: `--coder-repo` must match `^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$` and must not equal `$UPSTREAM` (line 52) in any letter case; `--coder-workflow` must match `^[A-Za-z0-9][A-Za-z0-9._-]*\.ya?ml$`; `--coder-ref` follows the branch-name rule of line 102 (`^[A-Za-z0-9._/-]+$`, no leading dash, no `..`). Store the values in new variables `CODER_REPO_ARG`, `CODER_WORKFLOW_ARG` and `CODER_REF_ARG` declared in the State block, and teach `need_set` (line 156) the names `coder-repo`, `coder-workflow` and `coder-ref`. Add a variable `NO_REPEAT` (default empty) and a string of the flag names already seen that `parse_flags` resets at the start of every call; when `NO_REPEAT` is `1` and a name comes a second time, call `usage_error "<flag> is given twice"`. With `NO_REPEAT` empty the behavior stays as today (last value wins). `common.sh` gains no `jq` check (it already uses `jq`).

Create `tests/skills/test_release_testing_build_template.py` with its first cases. They source `common.sh` in a bash subprocess and call `parse_flags` and `need_set` directly: each new flag accepts a good value and stores it; each refuses a malformed value (a repo without a slash, a workflow with a slash or without `.yml` or `.yaml`, a ref with `..`, a value that starts with a dash); `--coder-repo superclaude-org/superclaude_framework` is refused in lower, upper and mixed case; a repeated flag is refused when `NO_REPEAT=1` and the last value is kept when it is not set; one shell calls `parse_flags` twice in a row with `NO_REPEAT=1` and the same flag in each call and neither call is refused (the seen list is reset); a call whose allowed-names string does not list the new names refuses them as unknown, as the existing scripts' calls do.

Moving lines in `common.sh` moves the three line numbers `common.sh:239`, `:243`, `:249` that `docs/testing/release/a6-baseline.md` lists on lines 27 to 29. Run `uv run pytest tests/skills/test_release_testing_baselines.py -q`, let it name the new numbers, and edit those three lines of `docs/testing/release/a6-baseline.md`.

Acceptance criteria:
- The new tests in `tests/skills/test_release_testing_build_template.py` fail before the `common.sh` edit (output saved to `./artifacts/t1-red.log`) and pass after it.
- `uv run pytest tests/skills/test_release_testing_promote.py tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_record.py tests/skills/test_release_testing_baselines.py -q` passes: the existing callers `promote.sh` (lines 230, 534, 573), `file-tests.sh` (lines 372, 659, 824) and `record.sh` (lines 445, 830, 878, 966) pass their own allowed-names lists, so the new names are not options of any of their subcommands.
- `docs/testing/release/a6-baseline.md` lists the new `common.sh` line numbers; `test_a6_baseline_lists_only_existing_files_and_lines` passes.
- `common.sh` has no new line that checks for `jq` and no new `REFUSE` line.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:84

## Phase 2: Settings and the build helper script

## Task 2: Add the three settings rows to the skill parameter table with the test changes they force

Depends on: Task 1

Edit `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` (section 4.1, "Shared skill parameters", lines 51 to 55): add three rows after `DOCS_DRIFT`: `CODER_REPO` (default `IronbellyOrg/Coder`, the Coder repository that holds the staging template workflow; the command option `--coder-repo` replaces it), `CODER_WORKFLOW` (default `coder-staging-template.yml`; replaced by `--coder-workflow`) and `CODER_REF` (default `main`, the branch of `CODER_REPO` the workflow runs from; no option). This is the one place that holds the defaults.

Make the test changes these rows force, in this task, in `tests/skills/test_release_testing_protocol.py`: add `CODER_REPO`, `CODER_WORKFLOW` and `CODER_REF` to `NOT_OUTPUT` (lines 81 to 93) with a comment that they are parameter names like `DOCS_DRIFT`, because the line-word tests (lines 991 to 1019) treat every backticked all-capital word outside that set as a word a script prints; change `test_no_file_of_the_skill_types_a_branch_name` (lines 623 to 627) to cut exactly the `CODER_REF` table row out of `SKILL.md` before it scans, and add a check that the row is the only place the word `main` occurs in the skill folder and that the cut row holds nothing but the parameter. Add to `tests/skills/test_release_testing_build_template.py` the test of design test 3 that needs no script: read the three defaults from the parameter table of `SKILL.md` and assert that they are `IronbellyOrg/Coder`, `coder-staging-template.yml` and `main`, and that each default appears in the skill folder as a table cell only, nowhere else.

Acceptance criteria:
- The new and changed tests fail before the `SKILL.md` edit (output in `./artifacts/t2-red.log`) and `uv run pytest tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_build_template.py -q` passes after it, in full.
- `grep -nw main` over the skill folder finds exactly one place, the `CODER_REF` row of `SKILL.md`.
- The parameter-table tests near protocol-test line 1531 (the `DOCS_DRIFT` row and the Wave 4 order) still pass with three more rows.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:55

## Task 3: Create `scripts/build-template.sh` with its header, argument rules, gh runner and Files-table row

Depends on: Task 1, Task 2

Create `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` (sections 3.1, 3.3, 3.4 and 3.7), mode 755, `#!/bin/bash`, laid out like `scripts/promote.sh` (lines 52 to 75 and 586 to 600): `set -u -o pipefail`, `SELF_DIR` from `BASH_SOURCE`, `. "$SELF_DIR/common.sh"`, `USAGE_LINES=( ... )` with the one usage line of section 3.1, a `cmd_run` and a `dispatch()` that accepts only `run`. A header comment in the style of `promote.sh` lines 1 to 50 documents usage, the output lines of section 3.4 (one quoted literal per state: `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD dispatched`, `TEMPLATE_BUILD done`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started`, `TEMPLATE_BUILD uncertain`), the exit codes, the contract of section 3.7 (session login only, no file written, no `git` call, only `gh workflow run`, `gh run list` and `gh run view`) and the constants and test-only settings of section 3.5: poll interval 30, wait bound 3600, find bound 120, one `gh` call 120 (`GH_TIMEOUT`), scan bound 600 (`SCAN_BOUND`), list size 20, with the environment names `RELEASE_TESTING_BUILD_BOUND`, `RELEASE_TESTING_BUILD_INTERVAL`, `RELEASE_TESTING_BUILD_FIND_BOUND`, `RELEASE_TESTING_BUILD_GH_TIMEOUT` and `RELEASE_TESTING_BUILD_SCAN_BOUND` (a non-number is a usage error). The script holds no default for the repo, the workflow or the ref: it never writes `IronbellyOrg/Coder`, `coder-staging-template.yml` or the word `main`.

`cmd_run` sets `NO_REPEAT=1`, calls `parse_flags "commit coder-repo coder-workflow coder-ref" "$@"` and `need_set commit coder-repo coder-workflow coder-ref`, then requires `--commit` to match `^[0-9a-f]{40}$` (usage error otherwise). Add a function that runs every `gh` call under `timeout "$GH_TIMEOUT"` when `command -v timeout` finds it (the pattern of `src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh` line 51) and without it otherwise, and counts a timeout as a failed read; every printed free-text part goes through `clip` (`common.sh` line 189). After validation `cmd_run` has an interim body, declared here as interim and replaced by Task 4: it prints `TEMPLATE_BUILD uncertain why=run_unreadable: the build steps are not installed yet` and exits 1, so the script is never silent and never claims a build.

Add a row for `scripts/build-template.sh` to the Files table of `SKILL.md` (lines 21 to 40: `wave 1 and wave 3: run`), because the existing test `test_files_table_names_every_file_and_every_named_path_exists` requires every file of the skill folder to be listed. Do not add the script to `SCRIPTS` in the protocol test yet (Task 8 does).

Add to `tests/skills/test_release_testing_build_template.py` (design test 1 and the whole-word part of design test 3): with the fake `gh` recording calls, each of these exits 2 with usage text on stderr, nothing on stdout and an empty `gh` call log: each flag missing in turn; a short commit; an uppercase commit; a commit with a non-hex character; a repeated flag; an option-shaped value for each of the four flags; a malformed `--coder-repo`; the upstream project as `--coder-repo` in any letter case; a `--coder-workflow` with a slash, without `.yml` or `.yaml`, and with a leading dash; a `--coder-ref` containing `..`; an unknown flag; an unknown subcommand; no arguments. Add a test that the script text holds none of the three default strings as whole words (a `\b` word check, so `main` inside another word does not count).

Acceptance criteria:
- `scripts/build-template.sh` exists with mode 755, passes `bash -n`, and running it with no arguments exits 2 and prints a line starting `usage: build-template.sh` on stderr.
- The argument and whole-word tests fail before the script exists (output saved to `./artifacts/t3-red.log`) and pass after; each argument case shows an empty `gh` call log.
- `uv run pytest tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_build_template.py tests/skills/test_release_testing_baselines.py -q` passes in full: the Files table lists the new file and the script is not yet in `SCRIPTS`.
- The script text has no `gh api`, `enable`, `disable`, `rerun`, `cancel` or `allow_unreleased_tree` on a `gh` line and no `git` call; `promote.sh`, `file-tests.sh` and `record.sh` are unchanged (`git diff --stat` for them is empty).
- Start state: none, reads no runtime id at start: .dev/designs/20261218-release-testing-starts-coder-build/design.md:38

## Task 4: Implement the look-first scan with the version proof and the gh-call tests

Depends on: Task 3

In `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` implement step 2 of section 3.5 and the version proof of section 3.6. Two reads, both `gh run list --repo <coder> --workflow <file> --limit 20`: list (a) over all events with `--json databaseId,status,conclusion,event,url,attempt,createdAt`; list (b) with `--event workflow_dispatch` and `--json databaseId,status,url`. A failure, a timeout or a non-array answer of either prints `TEMPLATE_BUILD uncertain why=run_unreadable: ...` and exits 1 with no dispatch. From list (a), newest first, for each `completed` run with conclusion `success`, read its log with `gh run view <id> --repo <coder> --log` and apply the version proof: keep only lines whose second tab-separated field is exactly `D-07 Check the result` and whose third field, after its timestamp and one space, is exactly `STAGING_VERSION=<name>` with `<name>` matching `^stg-[0-9a-f]{12}-[0-9]+-[0-9]+$`, after stripping terminal escape bytes. A log is a proof for the commit only when exactly one such line exists and its name equals `stg-<first 12 hex of the commit>-<run id>-<that run's attempt>`. At the first proof print `TEMPLATE_BUILD resumed run=<id> version=<name> commit=<40 hex> url=<url>` and exit 0. A log that is not a proof (no line, a line for another commit, more than one line) means skip to the next run; the outcomes `version_missing` and `version_mismatch` belong to the judge of Task 5 and are not printed here. A log that cannot be read ends the call with `uncertain why=run_unreadable run=<id>` and no dispatch, except that a run whose event is not `workflow_dispatch` and whose read failed with an answer holding `log not found` or `HTTP 410` is skipped with one `note:` line on stderr (a timeout, any other failed read, and any dispatch run are never skipped). The scan as a whole stops at the scan bound with `uncertain why=run_unreadable`. From list (b), any run whose status is not `completed` prints `uncertain why=dispatch_in_flight run=<id> url=<url>` and exits 1. Keep the ids of list (b) as the baseline for Task 5. When the scan ends with no proof and no in-flight run, `cmd_run` goes on to the dispatch step; until Task 5 that step is the interim line of Task 3 (replaced there). `version=` is printed only by `resumed` and `done`.

Add to `tests/skills/test_release_testing_build_template.py` (design tests 8 and 8b, and the gh-call halves of test 1 that Task 3 could not hold): a log fixture in the real form (fields separated by tabs, a timestamp, the two echoed `$VERSION_NAME` decoy lines of run 49969847578, then the D-07 line `STAGING_VERSION=stg-35c13f457b94-49969847578-1`); a finished success run whose log proves the commit gives `resumed` and no `workflow run` call; a log with no line, a line for another commit, or two lines is skipped and the scan goes to the next run and then reaches the dispatch step (the interim line, and no `workflow run` call yet); an in-flight dispatch run gives `dispatch_in_flight` with no dispatch; a list read failure, a non-JSON list and a log read failure for a dispatch run give `run_unreadable` with no dispatch; an old scheduled run whose log answers `log not found`, and one answering `HTTP 410`, are skipped with a note while a timeout or another failure for a scheduled run is not skipped; the scan stops at `RELEASE_TESTING_BUILD_SCAN_BOUND`; a fake `gh` that sleeps past `RELEASE_TESTING_BUILD_GH_TIMEOUT` (use the `run` list of `FakeGh.on` to run `sleep`, which needs no harness change) makes that call a failed read; and with `timeout` hidden the script still gives its normal lines, where the test builds its own `PATH` folder of links to the tools the script needs (`bash`, `jq`, `sed`, `awk`, `tr`, `date`, `sleep`) without `timeout`, because `ScratchRepo.env()` always puts `/usr/bin` and `/bin` on `PATH`.

Acceptance criteria:
- The new tests fail before the implementation (output in `./artifacts/t4-red.log`) and `uv run pytest tests/skills/test_release_testing_build_template.py -q` passes after it, in full.
- No path of step 2 calls `gh workflow run`: the recorded `gh` calls of the resume and in-flight cases contain only `run list` and `run view` calls, each with `--repo` and the configured repo.
- Stdout of every case that is not `resumed` holds no `version=` text.
- The log fixture is a copy of the line shape of fact F5 of the source with no secret in it.

## Task 5: Implement the dispatch, run identification, wait and judgment

Depends on: Task 4

In `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` implement steps 3 to 6 of section 3.5 and replace the interim line. Dispatch with exactly `gh workflow run <file> --repo <coder> --ref <ref> -f sha=<commit>` (no other input, never `allow_unreleased_tree`), capturing stdout and stderr; a non-zero exit or a timeout prints `TEMPLATE_BUILD not_started why=dispatch_refused: <clipped stderr>` and exits 1. Identify the run: when the dispatch stdout holds a line equal, in any letter case for the repo part, to `https://github.com/<coder>/actions/runs/<digits>`, that id is the run; otherwise poll list (b) every interval until exactly one id is outside the baseline of Task 4 (two or more: `uncertain why=run_ambiguous`; none within the find bound: `uncertain why=run_not_found`; a `gh` failure: `run_unreadable`). Print `TEMPLATE_BUILD dispatched run=<id> url=<url> commit=<40 hex>`. Wait by polling `gh run view <id> --repo <coder> --json status,conclusion,attempt,url,event,databaseId` every interval; the answer must name the same id, the event `workflow_dispatch` and a url equal, in any letter case, to `https://github.com/<coder>/actions/runs/<id>` (else `run_unreadable`); a run still not `completed` at the wait bound prints `TEMPLATE_BUILD timeout run=<id> url=<url> commit=<40 hex> waited=<seconds>` and exits 1 without cancelling anything. Judge: a conclusion other than `success` prints `TEMPLATE_BUILD failed run=<id> conclusion=<value> url=<url> commit=<40 hex>` and exits 1 (a `cancelled` conclusion is reported the same way); conclusion `success` reads the log and applies the version proof of Task 4 as the judge: exactly one valid line for the commit prints `TEMPLATE_BUILD done run=<id> version=<name> commit=<40 hex> url=<url>` and exits 0, no line prints `TEMPLATE_BUILD uncertain why=version_missing ...` and a line for another commit or more than one line prints `why=version_mismatch`, both exit 1.

Add to `tests/skills/test_release_testing_build_template.py` (design tests 2, 3 run half, 4, 5, 6, 7 and the rest of 8): a scratch repo whose merge commit `m` differs from the candidate `x` (`ScratchRepo.make_merge`), run with `--commit m`: the recorded dispatch is exactly `workflow run <file> --repo <coder> --ref <ref> -f sha=<m>`, no call mentions `x`, `sha=` appears once; the defaults are read from the parameter table of `SKILL.md` (Task 2) and the script is run with them, and every recorded `gh` call names them; an override of the repo and the workflow changes every recorded call (`run list`, `workflow run`, `run view`, the log read) and none names the default; correlation with an older scheduled run and an earlier dispatch run in the list, by the printed URL and by the baseline difference, with `run_ambiguous`, `run_not_found`, a printed URL of another repo and a lower-case repo against a differently cased URL; a 25-run fixture in which an old dispatch run lies outside the newest 20 of all events but inside the newest 20 dispatches; a run view sequence `queued`, `in_progress`, `completed success` giving `dispatched` then `done`; dispatch refused, a failing or non-JSON run view, conclusions `failure`, `cancelled`, `timed_out`, a wait bound that passes (small `RELEASE_TESTING_BUILD_BOUND`) and an unreadable log each giving exit 1 with no `version=` and no `done`; a decoy-only log gives `version_missing`, a wrong-commit line and two lines give `version_mismatch`, and escape bytes around the line do not break the match; a second call after a `done` resumes; a `cancelled` conclusion is `failed conclusion=cancelled` and a later call, with the newer run finished and its log proving the commit, gives `resumed`; a red earlier run does not block a new dispatch; two calls in a row with the first run still `in_progress` give `dispatch_in_flight` for the second.

Acceptance criteria:
- The new tests fail before the implementation (output in `./artifacts/t5-red.log`) and `uv run pytest tests/skills/test_release_testing_build_template.py -q` passes after it, in full.
- The recorded `gh` calls of every case use only `workflow run`, `run list` and `run view`, all with `--repo`; exactly one `workflow run` call is recorded in a successful case and none in a resume or in-flight case.
- The dispatch carries the full 40-hex `--commit` value as `sha=`; no `source=`-style value ever reaches `gh`.
- The script ends within the sum of its bounds in every hang case run with the small test values, and the interim line of Task 3 is gone from the script.

## Task 6: Add the whole-script guard tests

Depends on: Task 5

Add the last cases to `tests/skills/test_release_testing_build_template.py` (design tests 8c, 9 and 10 and the A6 check of section 5): with the `GH_TOKEN` canary of `ScratchRepo.env()` set, the canary is in no stdout, stderr or recorded body; the script writes no file (the scratch checkout and the temp folder hold the same tree before and after); the set of `gh` subcommands called is a subset of `workflow run`, `run list`, `run view`, and the script text has no `api`, `enable`, `disable`, `rerun` or `cancel` word on a `gh` line; run the A6 scan of `tests/skills/test_release_testing_baselines.py` (its helper `unscoped_gh_lines`, defined at line 207; read it for its exact input) over `build-template.sh` alone and require no unscoped line, which means every `gh run ...` and `gh workflow ...` string of the script, including those inside `printf` or note messages, carries `--repo` or is not written as a `gh` command; a scratch `promote.sh run` that ends `PROMOTED commit=<m> source=<x> pr=<n>` (reuse the fixtures of `tests/skills/test_release_testing_promote.py` lines 906 to 940) has its `commit=` value parsed by the test and passed to the helper, and the dispatch carries `m`, never `x`; the constants named in the script header (poll interval, wait bound, find bound, `GH_TIMEOUT`, `SCAN_BOUND`, list size) exist as assignments in the script; and the skill text (`SKILL.md` and the refs) states none of those numbers as a bound (design test 10, the rule read back from the script that `tests/skills/test_release_testing_protocol.py` line 1190 already follows). If the A6 scan reports a line, change the message text of the script so it no longer reads as an unscoped `gh` command; do not add the script's lines to `docs/testing/release/a6-baseline.md`.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_build_template.py tests/skills/test_release_testing_baselines.py -q` passes with every case of section 7 present in the new file (tests 1 to 10, 8b and 8c; test 3 is split between Tasks 2, 3 and 5 as those tasks say).
- The guard tests are proven live: each one fails against a copy of the script that has the forbidden thing added (a leaked canary, a `gh api` call, an unscoped message), and the three failing runs are saved to `./artifacts/t6-mutations.log`.
- The run of `promote.sh run` in the real-promotion test is the existing script, unchanged, and its `PROMOTED` line is parsed, not typed.
- `docs/testing/release/a6-baseline.md` has no new entry.

## Phase 3: Skill and command text with their pinned tests

## Task 7: Change the Will Do and Will Not Do bullets, the role-values sentences and the command file together

Depends on: Task 6

Edit `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` and `src/superclaude/commands/release-testing.md` in one task (section 4.1, section 4.5), because `tests/skills/test_release_testing_protocol.py` lines 1709 to 1716 and `tests/commands/test_release_testing_command.py` line 173 both require the two files' bullets equal. In both files make the Will Do and Will Not Do bullets word for word equal: Will Do gains "Start the Coder test template build for the promoted commit, read it back and report its version; a build that fails or cannot be proven is reported and the tests go on." and "Resolve `<R>` from `origin` only, and pass the three role values to every script." becomes "... to every script except `scripts/build-template.sh`."; Will Not changes "Start a fourth pass on one candidate, or write to the Coder repo." to "Start a fourth pass on one candidate, or write to the Coder repo other than the one dispatch of `scripts/build-template.sh`." and "Type a branch name, or use the identity file anywhere but Wave 0." to "Type a branch name of the origin repository, or use the identity file anywhere but Wave 0." In `SKILL.md` also extend (do not replace) the opening sentence of line 15 so it still holds "`--commit <sha>` and `--team <path>`" and then names `--coder-repo <owner/repo>` and `--coder-workflow <file>`, and reword line 17 (the `ROLES` shorthand) and line 71 ("every script command below takes the three values as `ROLES`") to say every script command except `scripts/build-template.sh` takes them.

In the command file: `argument-hint` (line 9) and the Usage block (line 31) become `[--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]`; the Options table gains two rows, `--coder-repo` and `--coder-workflow`, each "no", naming the skill settings `CODER_REPO` and `CODER_WORKFLOW` as their defaults and typing no value; the STOP rules (line 43) add "a `--coder-repo` that is not `owner/repo`", "a `--coder-repo` that names the public upstream project (`superclaude-org/superclaude_framework`, in any letter case)" and "a `--coder-workflow` that is not a file name ending `.yml` or `.yaml`"; the opening list gains the bullet "**Builds the Coder test template.**" after the Promotes bullet; the Outputs paragraph gains one clause that the result block is unchanged and the build is said in plain words where it happens.

Change the tests first. In `tests/commands/test_release_testing_command.py`: `OPTION_ROWS` (line 15) gains the two options; the `argument-hint` check (line 68) and the usage check (line 95) expect the new text; the STOP-rule strings (lines 104 to 109) gain the three new rules; `--repo` stays forbidden as an option and `assert "--repo" not in _text()` still holds (`--coder-repo` does not contain it); add a check that the extended `SKILL.md` sentence keeps the pin of line 91 and names both new options; the no-branch-name test (line 165) and the Will and Will Not parity test (line 173) stay. In the protocol test add a check that the bullets that name `scripts/build-template.sh` are equal in the two files and that no sentence of `SKILL.md` says every script takes the role values without the exception.

Acceptance criteria:
- The changed tests fail before the edits (output in `./artifacts/t7-red.log`) and `uv run pytest tests/commands/test_release_testing_command.py tests/skills/test_release_testing_protocol.py -q` passes after, in full: the parity tests of both files see equal bullets.
- The command file holds no branch name (the regex of command-test line 165 finds nothing), no em dash or en dash and no `src/superclaude` path.
- `SKILL.md` and the command file are consistent: the exception for `scripts/build-template.sh` appears in the Will Do bullet of both and in `SKILL.md` lines 17 and 71.
- Start state: none, reads no runtime id at start: src/superclaude/commands/release-testing.md:31

## Task 8: Edit the Wave steps, reactions and error tables of `SKILL.md` and the generic protocol tests

Depends on: Task 7

Edit `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` (section 4.1) and the matching generic tests in `tests/skills/test_release_testing_protocol.py`, tests first. In `SKILL.md`: at the origin-only rule (line 44) add the one exception sentence for `scripts/build-template.sh`, and change line 48 to "Never write to the Coder repo except through that one dispatch, run a `human` row, or show or post a secret."; in the Wave 1 row (line 64) add `build-template.sh run` to Commands and change Ends when to say the build of step (e) is launched in the background; add Wave 1 step (e) after step (d) (line 78) with the exact text of section 4.1; add the Wave 2 sentence (line 79) and the Wave 3 sentence (line 80) of section 4.1 (one build per fix cycle for the last `commit=`, started after an earlier session-started build has ended); change the reaction row `PROMOTED | Go to Wave 2` (line 100) to say: run step (e) of Wave 1, then go to Wave 2; add the one `TEMPLATE_BUILD` row to the "Reactions to a script line" table and the one error-table row with the Stops? cell `No`, both written with the full forms `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` and `TEMPLATE_BUILD uncertain` and never a lone backticked `not_started`. The text states no bound number and prints no command for a person; it says in words that a person with template admin rights makes the version active and updates the test workspace.

Generic test changes, each made here because this task causes the failure: `SCRIPTS` (line 56) and `COMMAND` (line 119) include `build-template`; `PLACEHOLDERS` (lines 106 to 118) gains `<M>`, `<CODER_REPO>`, `<CODER_WORKFLOW>` and `<CODER_REF>`; `placeholder_values` (line 805) and `concrete` (line 823) give them values so the step (e) command line runs through the real script; `command_forms` (line 791) and `commands_of_text` (line 233, whose two patterns at lines 244 to 254 name the script list) match `build-template`; the assertion that every command line carries `ROLES` (line 848) excepts `build-template.sh`; `len(arms) == 10` (line 899) becomes 11; the refusal-token assertion `for name, own in refusal_tokens().items(): assert own, name` (lines 936 to 937) excepts `build-template.sh`, which prints no REFUSE line by design (section 3.4); the line-word and key-word tests (lines 1012 to 1019 and 1298 to 1302) are checked against the quoted literals of the script. Add the new text tests: step (e) fires only on `PROMOTED`, takes `commit=` and never `source=`; the `PROMOTED` row sends the session to step (e) then Wave 2; the reaction row names every `TEMPLATE_BUILD` state the script prints and says no version is claimed for the non-success states; the error-table row says `No`; the first-`live`-row rule of Wave 2 and the once-per-cycle rule of Wave 3.

Acceptance criteria:
- The new and changed tests fail before the `SKILL.md` edit (output in `./artifacts/t8-red.log`) and `uv run pytest tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_build_template.py tests/commands/test_release_testing_command.py -q` passes after it, in full (the exemption for `gh workflow run` in `refs/run.md` is still in place until Task 9).
- The existing tests that read the skill text still pass: the Files table lists every file on disk, every path named in running text is a file of the skill, the snake_case-span test (lines 917 to 920) sees no lone `not_started` span, the parameter-table tests hold with the three rows of Task 2.
- `SKILL.md` carries the `PROMOTED` row text that runs step (e) first, and no text of `SKILL.md` prints a `gh workflow run` command or a `coder update` command.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/SKILL.md:15

## Task 9: Edit the three refs and replace the workflow-run exemption with the ban test

Depends on: Task 8

Edit `src/superclaude/skills/sc-release-testing-protocol/refs/run.md`, `refs/promote.md` and `refs/helpers.md` (sections 4.2 to 4.4), tests first, in `tests/skills/test_release_testing_protocol.py`. In `refs/run.md` replace the row at line 31 (the `gh workflow run ... -f sha=<M2>` and `coder update <workspace>` handoff): on `MERGED pr=<n> commit=<M2> head=<sha>` and `already_final merge pr=<n> commit=<M2>` printed by `promote.sh merge`, note `<M2>` and start the build once, for the last `commit=` of the fix cycle, as Wave 3 of `SKILL.md` says; the same lines printed by `promote.sh run` start nothing because its `PROMOTED` line does; no path of the skill changes the Coder repo except that one dispatch; making the version active and updating the workspace is a person's step, said in words only. Add one sentence to the "Who runs a row" section: a `live` row waits for the ending line of the build of the head it runs on. In `refs/promote.md` add a short section "The Coder test template build": what step (e) of `SKILL.md` does, the line forms by name without numbers, that the build never delays or changes the promotion, and that a person makes the new version active. In `refs/helpers.md` add to the bullet at line 37: when a `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed` line exists for the head under test, the evidence line may add `template=<version>`, while whether the live session runs it stays with the driver's `where=` statement.

In the same task replace the `gh workflow run` exemption in `test_every_gh_command_names_the_origin_repo_or_is_exempt` (line 1215; the exemption is at lines 1223 to 1227) with a test that no text file of the skill (`text_files()` includes `refs/run.md`) holds a `gh workflow run` span or a `coder update` span. Add tests: the new `run.md` row keys on `promote.sh merge` and starts nothing for `promote.sh run`; `SKILL.md` and `refs/run.md` carry the same once-per-cycle rule; the new `refs/promote.md` section states no number or bound; `refs/helpers.md` names `template=` only with a `TEMPLATE_BUILD` full form.

Acceptance criteria:
- The new tests fail before the three ref edits (output in `./artifacts/t9-red.log`) and `uv run pytest tests/skills/test_release_testing_protocol.py -q` passes after, in full, with the ban test in place and `refs/run.md:31` rewritten in this same task.
- The key-word test (protocol-test lines 1285 to 1313) still finds `MERGED` and `already_final merge` as keys of the script lines (`promote.sh` lines 411 and 422, not edited).
- None of the three refs holds an em dash, an en dash, a command for a person to run, or the word `main` as a branch name.

## Phase 4: Install check, docs and the regression gate

## Task 10: Cover the new script in the install test and the release-test docs

Depends on: Task 9

Edit `tests/skills/test_release_testing_e2e_install.py` (function `test_the_installed_skill_folder_holds_common_sh_next_to_the_three_scripts`, lines 811 to 848): the installed `scripts/` folder must list `build-template.sh`, `common.sh`, `file-tests.sh`, `promote.sh`, `record.sh`; `bash -n` runs for `build-template.sh` too; the usage run (exit 2 and `usage: build-template.sh` on stderr) covers it. Edit `docs/testing/release/G01-routing-help.md` (the presence loop at line 68) to add `scripts/build-template.sh` after `scripts/record.sh`, leaving the Expected result as it is. Edit `docs/testing/release/README.md` (the offline tier near lines 20 to 30) with one sentence that the build helper is tested only with fake GitHub answers and that no release test row dispatches a live build. Change the test first and see it fail. `src/superclaude/cli/install_skill.py` copies the whole skill folder (`shutil.copytree`, line 52) and is not edited in this plan: if the installed folder lacks the script after the test change, stop the task and report that in the task's evidence file `./artifacts/t10-install-gap.md`, without editing the installer.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_e2e_install.py -q` fails before the test edit (output in `./artifacts/t10-red.log`) and passes after it; the installed folder lists the five scripts.
- `docs/testing/release/G01-routing-help.md` line 68 lists the file and the guide's Expected result text is unchanged.
- `uv run pytest tests/skills/test_release_testing_*.py -q` passes, and `git diff --stat` shows no change to `src/superclaude/cli/install_skill.py`.

## Task 11: Update the user guide, the routing guide with its copies, the changelog and run the regression gate

Depends on: Task 10

Edit `docs/user-guide/commands.md`: the usage line at line 827 and the options table that follows (lines 827 to 835) carry the two new options, and the sentence at line 853 (which says the command will not write to the Coder repo and does not build the Coder test template) is reworded to say the skill makes one dispatch of the staging template workflow, reads that one run back and reports its version. Edit `src/superclaude/core/HOW-WE-WORK.md`: line 239 holds the bracket option list and line 308 names the options in prose; change both so they name the two new options. Then copy that file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and rerun the level-table copy into `src/superclaude/core/CLAUDE.md`, as the project `CLAUDE.md` section "Key Documentation Files" says, and run the tests that check both copies (`uv run pytest tests/ -q -k "how_we_work or HOW_WE_WORK"` finds them by name; run the files they live in). Add one `### Changed` entry under `## [Unreleased]` of `CHANGELOG.md` in the style of the entry of issue 1374 already there: `/sc:release-testing` now starts the Coder test template build for the promoted commit through `scripts/build-template.sh`, reads the run back and reports the version; the settings `CODER_REPO`, `CODER_WORKFLOW` and `CODER_REF` and the two options; a failed build is reported and the tests go on; the schedule stays as a backstop. Do not edit `docs/developer-guide/release-pipeline.md` (line 107 says "Three scripts ... All three take the three role values" and becomes stale; it is outside the allowed set): write that follow-up in `./artifacts/t11-follow-ups.md` for the pull request body. Then run `make sync-dev`; the generated copies stay unstaged.

Acceptance criteria:
- `docs/user-guide/commands.md` no longer says the command never writes to the Coder repo or does not build the Coder test template, and shows the two new options in its usage line and options table.
- `src/superclaude/core/HOW-WE-WORK.md` lines 239 and 308 name the two new options; `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` is byte-identical to it (`cmp` exits 0); the tests that check the two copies and the `CLAUDE.md` level table pass.
- The regression gate of section 7 passes in full: `uv run pytest tests/skills/test_release_testing_*.py tests/commands/test_release_testing_command.py -q`, then the full suite `uv run pytest` (output in `./artifacts/t11-full-suite.log`), `make lint` and `make verify-sync` all pass, or every full-suite failure is also present on a clean checkout of `origin/integration` (made with `git worktree add` under a `mktemp -d` path, the suite run there with output in `./artifacts/t11-base-suite.log`, and the failing test names compared in `./artifacts/t11-compare.md`), so no failure is blamed on this change that the base also has.
- `CHANGELOG.md` holds the new entry under `## [Unreleased]`; `git status --short` shows no path under the ignored `.claude/` folder staged.
```

## Coverage slice

All 42 inferred rows (parsed rows: none). Match method: containment, threshold 0.6.

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001 | task 5 | covered (ratio 0.929) | source.md:24 |
| INF-002 | task 5 | covered (ratio 0.75) | source.md:26 |
| INF-003 | task 7 | covered (ratio 0.923) | source.md:27 |
| INF-004 | task 5 | covered (ratio 1.0) | source.md:28 |
| INF-005 | task 3 | covered (ratio 0.6) | source.md:29 |
| INF-006 | task 8 | covered (ratio 0.833) | source.md:30 |
| INF-007 | task 3 | unmapped (ratio 0.571) | source.md:31 |
| INF-008 | task 1 | unmapped (ratio 0.545) | source.md:48 |
| INF-009 | task 1 | covered (ratio 0.667) | source.md:60 |
| INF-010 | task 4 | covered (ratio 1.0) | source.md:78 |
| INF-011 | task 4 | covered (ratio 1.0) | source.md:85 |
| INF-012 | task 5 | covered (ratio 0.846) | source.md:86 |
| INF-013 | task 5 | covered (ratio 1.0) | source.md:87 |
| INF-014 | task 5 | covered (ratio 1.0) | source.md:88 |
| INF-015 | task 5 | covered (ratio 1.0) | source.md:89 |
| INF-016 | task 3 | covered (ratio 1.0) | source.md:91 |
| INF-017 | task 4 | covered (ratio 0.786) | source.md:95 |
| INF-018 | task 3 | covered (ratio 0.667) | source.md:99 |
| INF-019 | task 3 | covered (ratio 1.0) | source.md:109 |
| INF-020 | task 2 | covered (ratio 0.692) | source.md:111 |
| INF-021 | task 8 | covered (ratio 1.0) | source.md:113 |
| INF-022 | task 8 | covered (ratio 1.0) | source.md:114 |
| INF-023 | task 9 | covered (ratio 0.824) | source.md:115 |
| INF-024 | task 8 | covered (ratio 0.778) | source.md:116 |
| INF-025 | task 3 | covered (ratio 0.75) | source.md:117 |
| INF-026 | task 7 | covered (ratio 0.917) | source.md:118 |
| INF-027 | task 9 | covered (ratio 1.0) | source.md:122 |
| INF-028 | task 3 | covered (ratio 1.0) | source.md:126 |
| INF-029 | task 9 | covered (ratio 1.0) | source.md:130 |
| INF-030 | task 7 | covered (ratio 1.0) | source.md:134 |
| INF-031 | task 7 | unmapped (ratio 0.571) | source.md:136 |
| INF-032 | task 10 | covered (ratio 1.0) | source.md:147 |
| INF-033 | task 10 | covered (ratio 1.0) | source.md:148 |
| INF-034 | task 1 | covered (ratio 0.875) | source.md:149 |
| INF-035 | task 11 | covered (ratio 1.0) | source.md:150 |
| INF-036 | task 11 | covered (ratio 0.789) | source.md:151 |
| INF-037 | task 11 | covered (ratio 1.0) | source.md:152 |
| INF-038 | task 4 | covered (ratio 0.889) | source.md:176 |
| INF-039 | task 4 | covered (ratio 0.9) | source.md:186 |
| INF-040 | task 6 | covered (ratio 1.0) | source.md:187 |
| INF-041 | task 7 | covered (ratio 1.0) | source.md:194 |
| INF-042 | task 10 | covered (ratio 0.867) | source.md:195 |
| INF-043 | task 11 | covered (ratio 0.812) | source.md:217 |
| INF-044 | task 4 | covered (ratio 0.8) | source.md:218 |
| INF-045 | task 4 | covered (ratio 0.857) | source.md:219 |
| INF-046 | task 3 | covered (ratio 0.769) | source.md:220 |
| INF-047 | task 2 | covered (ratio 0.769) | source.md:221 |
| INF-048 | task 8 | covered (ratio 1.0) | source.md:222 |
| INF-049 | task 9 | covered (ratio 0.875) | source.md:223 |
| INF-050 | task 7 | covered (ratio 1.0) | source.md:224 |
| INF-051 | task 8 | covered (ratio 1.0) | source.md:229 |
| INF-052 | task 10 | covered (ratio 0.778) | source.md:230 |
| INF-053 | task 7 | covered (ratio 1.0) | source.md:231 |
| INF-054 | task 3 | covered (ratio 0.667) | source.md:232 |
| INF-055 | task 1 | covered (ratio 1.0) | source.md:233 |
| INF-056 | task 11 | covered (ratio 0.857) | source.md:234 |
| INF-057 | task 7 | covered (ratio 1.0) | source.md:235 |
| INF-058 | task 4 | covered (ratio 0.909) | source.md:236 |
