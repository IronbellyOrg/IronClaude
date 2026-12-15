# Sysop E2E Test Guide: `scripts/staging_parity.py` (`v6.4.0`)

Anchor: v6.4.0 (tag `f06c16c61`)

- **Capability:** `scripts/staging_parity.py` checks, one item at a time, that the `staging` branch of the GitHub repository `IronbellyOrg/IronClaude` matches the development branch (`integration`) and the release branch (`master`): branch protection rules, repository settings, workflow files, CODEOWNERS, installed apps, secrets, the installed launch-level hooks and more. It has 21 items. It only reads GitHub. It prints one line per item and a last line that says whether the whole run passed.
- **Audience:** system operator / repository administrator (the owner who sets up or audits the staging branch).
- **Supersedes:** nothing. This is a new guide (the script is new since the 6.1.0 baseline). The operator run sheet that uses the script is `docs/developer-guide/branch-protection.md`, steps R5 and R6 (lines 95-96) and the paragraph at line 118; the release catalogue has no row for it. This guide does not repeat that run sheet; it tests the script itself.
- **Gate:** GitHub reads. Some items need repository-administrator visibility: a read that GitHub refuses (401 or 403), or that shows `null` where an administrator would see data, prints `NEEDS-ADMIN` (`scripts/staging_parity.py:139-141,226,251,275,475,504,516,544`). Every GitHub read goes through `gh_read`, which accepts only a plain `repos/...` or `orgs/...` path and runs `gh api --include <path>` (`:65-76`); the one GraphQL read is a fixed query (`:92-108`). The three branch names are read from `.github/branch-roles.conf` and the script types none of them (`:6,691`).
- **Source of truth:** `scripts/staging_parity.py:1-720`; `.github/branch-roles.conf:5-8`; real output of the script at the tag.
- **Est. time:** 15 minutes plain-host (steps 1 to 7); the live parity run (steps 8 to 10) about 10 minutes more.

## Which steps need what

Steps 1 to 7 are plain-host: no GitHub, no Claude, no model. They run the script with no `gh` command on the `PATH`. That is a real test of a part of the script: 19 of the 21 items need GitHub, and without it each prints `FAIL` with a `FileNotFoundError` (an item that cannot run is never a pass, `:704-705`). The two items that read local data (`issue-watcher` and `installed-hooks`) can be checked fully. Steps 8 to 10 need `gh` logged in; step 9 needs repository-administrator rights; they are marked `UNVERIFIED (not run: needs GitHub ...)`.

## Preconditions

- `superclaude --version` prints `SuperClaude, version 6.4.0`; you are in a checkout of the repository at the tag (the script is run from there); `uv`, `git`, `grep`.
- **Privilege/gate satisfied:** none for steps 1 to 7. Steps 8 to 10: `gh auth status` shows a login with read access to `IronbellyOrg/IronClaude`; step 9 needs an administrator login.
- **Safety.** Steps 1 to 7 run with `env -i`, a throwaway `HOME` and a `PATH` that holds only `uv` and `git`, so no GitHub call is possible. Steps 8 to 10 only read (GET and one read-only GraphQL query); they change nothing on GitHub.

## What you're verifying

- The script reads its three branch names from the roles file and prints a help text with its three options.
- With no GitHub, it still runs to the end, prints exactly 21 lines plus a last line, and exits 1: never a silent pass.
- The two local items tell a good hooks folder from a stale or incomplete one.
- With GitHub (step 8 and 9), every item is `PASS` (`PARITY_OK items=21`, exit 0), and a login without administrator rights gets `NEEDS-ADMIN` lines and `PARITY_FAIL` (the gate).

---

## Steps

### Step 1: set up and read the roles file

**Do:** from the repository checkout:

```bash
W=$(mktemp -d /tmp/e18.XXXXXX) && echo "W=$W"
case "$W" in /tmp/e18.*) ;; *) echo "W not under /tmp"; false ;; esac
mkdir -p "$W/home" "$W/bin"
ln -s "$(command -v uv)" "$W/bin/uv"; ln -s "$(command -v git)" "$W/bin/git"
for r in development staging release; do echo "$r=$(git config -f .github/branch-roles.conf --get roles.$r)"; done
```

**Expected result:** `W=/tmp/e18.<random>`, then `development=integration`, `staging=staging`, `release=master` (real run; `.github/branch-roles.conf:5-8`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 2: the help text

**Do:**

```bash
sp() { env -i HOME="$W/home" PATH="$W/bin" uv run --frozen --offline python scripts/staging_parity.py "$@"; }
sp --help; echo "exit=$?"
```

**Expected result:** (real run; `:683-690`) `exit=0` and

```text
usage: staging_parity.py [-h] [--cut-from CUT_FROM] [--pr PR]
                         [--hooks-dir HOOKS_DIR]

Compare the staging branch with the development and release branches, one item
at a time.

options:
  -h, --help            show this help message and exit
  --cut-from CUT_FROM   the development tip sha that R1 printed
  --pr PR               the proof pull request number
  --hooks-dir HOOKS_DIR
                        the installed hooks folder
```

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 3: bad arguments

**Do:**

```bash
sp --pr abc 2>&1 | tail -1; echo "exit=${PIPESTATUS[0]}"
```

**Expected result:** `staging_parity.py: error: argument --pr: invalid int value: 'abc'` and `exit=2` (real run; the usage text before it is omitted by `tail`).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 4: a full run with no `gh` and no installed hooks

**Do:**

```bash
sp > "$W/run4.txt"; echo "exit=$?"
wc -l < "$W/run4.txt"
cut -c1-110 "$W/run4.txt"
```

**Expected result:** (real run at the tag; the item list is `:658-680`, the loop `:700-716`) `exit=1`, then `22` lines: 21 item lines and the last line. In this order: `FAIL branch-exists`, `default-branch`, `ruleset-rules`, `ruleset-file`, `ruleset-bypass`, `classic-protection`, `required-checks`, `repo-wide-settings`, `actions-settings`, `workflows`, `codeowners`, then `PASS issue-watcher: APPROVERS_BRANCH 'integration', development 'integration'`, then `FAIL hooks-and-keys`, `installed-apps`, `secrets-and-environments`, `dependency-bots`, `project-automations`, `coder-monitor`, `installed-hooks`, then `NEEDS-PR review-bots: give --pr N, the proof pull request` and `NEEDS-PR ci-checks: give --pr N, the proof pull request`. Every `FAIL` line of a GitHub item reads `FAIL <item>: FileNotFoundError: [Errno 2] No such file or directory: 'gh'`. The `installed-hooks` line reads `FAIL installed-hooks: <W>/home/.claude/hooks/launch-level-guard.sh: stamp None, source '# launch-level-guard-version: 6'` (the hooks folder defaults to `~/.claude/hooks`, which is empty in the throwaway home; the source stamp is 6). The last line is `PARITY_FAIL fail=18 needs_admin=0 needs_pr=2`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 5: the local items against the source hooks

**Do:**

```bash
sp --hooks-dir src/superclaude/hooks/scripts | grep -E 'issue-watcher|installed-hooks|PARITY'; echo "exit=${PIPESTATUS[0]}"
```

**Expected result:** (real run; `:401-405,417-433`)

```text
PASS issue-watcher: APPROVERS_BRANCH 'integration', development 'integration'
PASS installed-hooks: both installed hooks carry the source stamp and staging on every floor line
PARITY_FAIL fail=17 needs_admin=0 needs_pr=2
exit=1
```

The source scripts folder holds files with the same names as the installed hooks, so it passes: the stamps are equal (`# launch-level-guard-version: 6`, `# launch-level-pre-push-version: 4`) and every line tagged `identity-floor` names `staging` (`launch-level-guard.sh:873`, `launch-level-pre-push.sh:19`). The count falls from 18 to 17 failures: only the 17 GitHub items are left failing.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 6: a stale hook and a floor line without `staging`

**Do:**

```bash
mkdir -p "$W/hooks"
cp src/superclaude/hooks/scripts/launch-level-guard.sh src/superclaude/hooks/scripts/launch-level-pre-push.sh "$W/hooks/"
sed -i 's/^# launch-level-guard-version: 6/# launch-level-guard-version: 5/' "$W/hooks/launch-level-guard.sh"
sp --hooks-dir "$W/hooks" | grep installed-hooks
cp src/superclaude/hooks/scripts/launch-level-guard.sh "$W/hooks/"
sed -i '/identity-floor/ s/staging/stagingX/g' "$W/hooks/launch-level-pre-push.sh"
sp --hooks-dir "$W/hooks" | grep installed-hooks
```

**Expected result:** (real run; `:417-429`) first: `FAIL installed-hooks: <W>/hooks/launch-level-guard.sh: stamp '# launch-level-guard-version: 5', source '# launch-level-guard-version: 6'`. Second: `FAIL installed-hooks: <W>/hooks/launch-level-pre-push.sh: an identity-floor line lacks staging`. A hook that is older than the source, or that does not protect `staging`, is caught. (The `sed` edits are on copies in `$W`, never on the repository.)

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 7: `--pr` turns the two `NEEDS-PR` items into real items

**Do:**

```bash
sp --pr 5 --cut-from abc --hooks-dir src/superclaude/hooks/scripts | grep -E 'review-bots|ci-checks|PARITY'
git status --short scripts src/superclaude/hooks | head -3
```

**Expected result:** (real run) `FAIL review-bots: FileNotFoundError: ... 'gh'`, `FAIL ci-checks: FileNotFoundError: ... 'gh'`, and `PARITY_FAIL fail=19 needs_admin=0 needs_pr=0`: with `--pr` the two `NEEDS-PR` lines become real items (they need GitHub, so they fail here). `git status` prints nothing: the script wrote nothing in the repository.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 8: the live run (read access)

**Do:** with `gh auth status` showing a login that can read `IronbellyOrg/IronClaude`, and the `staging` branch cut from the development tip:

```bash
uv run python scripts/staging_parity.py --cut-from <sha of the development tip when staging was cut> --pr <proof pull request number> --hooks-dir ~/.claude/hooks
```

**Expected result:** UNVERIFIED (not run: needs GitHub; the writer was told to run plain-host steps only, and the `staging` branch does not exist on `origin` at this tag, so `branch-exists` can only print a failure today: `docs/developer-guide/release-pipeline.md:16`, the row "The `staging` branch itself" of section "Status at the tag"; that page is new in this pull request and absent at the tag). Per code (`:11-14,709-716`): 21 lines, each `PASS`, `FAIL`, `NEEDS-ADMIN` or `NEEDS-PR`; the last line `PARITY_OK items=21` and exit 0 only when every line is `PASS`, else `PARITY_FAIL fail=<a> needs_admin=<b> needs_pr=<c>` and exit 1. `docs/developer-guide/branch-protection.md:95-96` gives the run sheet: before the proof pull request every item except `review-bots` and `ci-checks` must be `PASS`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 9: the administrator reads

**Do:** the same command as step 8, once with an administrator login and once with a login that is not an administrator.

**Expected result:** UNVERIFIED (not run: needs GitHub with administrator rights, and a second, non-administrator login). Per code: the items `ruleset-file` and `ruleset-bypass` print `NEEDS-ADMIN: the login is not a repository admin` for a non-administrator (`:214-215,237-238`); `classic-protection` prints `NEEDS-ADMIN` on a 401 or 403 (`:274-275`); `hooks-and-keys` on 401, 403 or 404 (`:503-504`); `installed-apps` and the organization-secrets part of `secrets-and-environments` on 403 or 404 (`:515-516,543-544`); `dependency-bots` when `security_and_analysis` is `null` (`:474-475`). The final line is then `PARITY_FAIL ... needs_admin=<b>` with `<b>` above 0 and exit 1: a `NEEDS-ADMIN` is never a pass.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 10: the read-only property

**Do:** read `scripts/staging_parity.py:65-76` and `:95-108`.

**Expected result:** by code, no write path exists: `gh_read` raises `ValueError` for any argument that is not a plain `repos/...` or `orgs/...` path, or that contains `graphql`; `gh_graphql` raises `ValueError` for any query other than `PROJECT_QUERY`. No test runs the refusal by hand in this guide (UNVERIFIED (not run: the two functions are not reachable from the command line; the unit tests in `tests/identity/test_staging_parity.py` are the check; the writer did not read them)).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

---

## Negative / gate check

| Try this (without the privilege) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| run with no `gh` on the `PATH` (step 4) | every GitHub item `FAIL` with `FileNotFoundError`, last line `PARITY_FAIL fail=18 needs_admin=0 needs_pr=2`, exit 1; never `PARITY_OK` | `:700-716` | ☐ |
| run with no `--pr` | `review-bots` and `ci-checks` print `NEEDS-PR`, so the run cannot be `PARITY_OK` (step 4) | `:585-586,603-604` | ☐ |
| run with a hooks folder that is stale or lacks `staging` (step 6) | `FAIL installed-hooks` | `:417-429` | ☐ |
| run as a non-administrator login | `NEEDS-ADMIN` lines and `PARITY_FAIL` (step 9) | `:139-141,214-215` | ☐ |

## Cleanup

```bash
case "$W" in /tmp/e18.*) rm -rf -- "$W" ;; *) echo "skip $W" ;; esac
```

## Overall result

☐ **PASS**: the script runs, refuses and reports as above for `v6.4.0` (steps 8 and 9 stay UNVERIFIED until run with GitHub)
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `v6.4.0 (f06c16c61)`
