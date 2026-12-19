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

## Revision 1

- Replaces package: TASK-WF-designPlanFixes-20261218-125911 (archived under .dev/tasks/archive/TASK-WF-designPlanFixes-20261218-125911/)
- Review report: .dev/reflect/pre-designPlanFixes-20261218130337/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-designPlanFixes-20261218-135627 (archived under .dev/tasks/archive/TASK-WF-designPlanFixes-20261218-135627/)
- Review report: .dev/reflect/pre-designPlanFixes-20261218-review3/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
