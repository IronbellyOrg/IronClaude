# Sysop E2E Test Guide: org ruleset script, `scripts/apply_org_rulesets.py` (v6.4.0)

Anchor: v6.4.0 (tag f06c16c61, `superclaude --version` prints 6.4.0)

- **Capability:** the script puts GitHub rulesets (rule sets that GitHub enforces on branches and tags) on ONE repository of an organization per run: one for release tags (`v*`), and one for each of the development, staging and release branches that the repository has (`integration`, `staging`, `master` here; the default branch when it is none of them). Without `--apply` it is a dry run that prints what would change. With `--apply --confirm <digest>` it creates the rulesets and reads each one back. It never edits or deletes a ruleset.
- **Audience:** GitHub organization administrator.
- **Supersedes:** `docs/testing/master-51f0c9a1/sysop/E12-org-rulesets-script.md` (anchor 51f0c9a1). That guide stays as a historical record. What changed since it was written, each re-checked against the v6.4.0 source on 15 December 2026:
  - The script now takes its branch names from `.github/branch-roles.conf` (development=`integration`, staging=`staging`, release=`master`) through `from superclaude.cli.branch_roles import roles` (`scripts/apply_org_rulesets.py:27`; `fixed_branches`, `:41-49`) and plans the rulesets for development, staging, release in that order. There is a new rule file `.github/rulesets/protect-staging.json`. The script does not read that file (it renders every branch ruleset from `protect-master.json`, `:37,84`); the staging body it renders equals the file (Step 3).
  - **The old `rs` helper breaks.** It ran the script with `uv run --offline --no-project python -I -B` in an empty environment. Because of the new import, that fails with `ModuleNotFoundError: No module named 'superclaude'` unless the folder you stand in has a `.venv` with the project installed (Setup below and Step 3b explain what was seen). The helper here runs the checkout's own `.venv/bin/python` instead.
  - Step 3 has a third digest (with a staging branch), Step 3b is new (the branch-roles file), Step 6 and Step 8 show the fourth ruleset, and the `scripts/apply_org_rulesets.py` line numbers moved by +11 after line 37.
- **Gate:** operator-only because it writes organization settings on GitHub, and gated four ways:
  - Dry run is the default; `--apply` is refused without `--confirm <digest>` and `--confirm` is refused without `--apply` (`scripts/apply_org_rulesets.py:981-984`).
  - The digest is the sha256 of the ruleset bodies rendered at that moment, so it must be taken from a dry run of the same files (`:116-118`, `:864-865`).
  - GitHub itself needs admin permission on the repo: without it the dry run says `admin: no` and `--apply` refuses with `no admin permission on the repo` (`:477-481`, `:655-661`).
  - The upstream organization `superclaude-org` is refused in any letter case (`:222,250-256`), one repo per run (`:969-974`), and a POST is allowed only to `repos/<org>/<repo>/rulesets` (`:338-375`; the dry-run runner refuses POST before any process starts, `:377-380`).
- **Source of truth:** `scripts/apply_org_rulesets.py`, `.github/branch-roles.conf`, `src/superclaude/cli/branch_roles.py`, `.github/rulesets/protect-master.json`, `protect-integration.json`, `protect-staging.json`, `protect-release-tags.json`, and the page [Branch Protection for Other Repos](../../../developer-guide/branch-protection-multi-repo.md). All paths are at tag v6.4.0 (commit f06c16c61).
- **Est. time:** Part A 15 minutes. Part B 30 minutes plus your reading time.

## What needs what

| Part | Needs | Writes |
|---|---|---|
| A, steps 1 to 5 and 3b | a checkout of this repository with its `.venv` (made by `uv sync` or `make install`); no `uv` and no `gh` on the helper PATH | only inside one throwaway folder under `/tmp` |
| B, steps 6 to 9 | `gh` signed in as an organization admin, a test repository you own in that organization | step 8 creates three or four rulesets on GitHub (four when the test repo has a `staging` branch) |

Part B expected results are marked `UNVERIFIED (not run: needs GitHub org admin)`. Part A was run for real on 15 December 2026 (every output below was seen), and the happy path of this script has not been run by the author at all.

## Preconditions

- You have a checkout of tag v6.4.0 (commit f06c16c61). Set `R` to its top folder. `"$R/.venv/bin/python"` exists and can import `superclaude` and its dependencies: run `uv sync` (or `make install`) in the checkout first if it does not. That step needs the network or a warm uv cache and writes `.venv` inside the checkout (a folder git ignores). `UNVERIFIED (not run: uv sync was not run for this guide; the run used the checkout's existing .venv)`.
- `bash`, `mktemp`, `cp`, `printf` and `ls` are installed (they are on any Linux host).
- **Privilege/gate satisfied:** Part A needs none. Part B needs admin permission on a test repository in an organization you administer. Use a repository created for this test, not one that holds real work: the tag ruleset blocks moving and deleting `v*` tags and the branch rulesets require a pull request. The page above (section "Private repositories", issue 839) says that on GitHub's Free plan a private repository cannot get rulesets or protected branches at all: use a public test repository or an organization on a paid plan. `UNVERIFIED (not run: a GitHub plan limit, not tried)`.
- **Safety.**
  - Part A runs with an empty environment, a throwaway `HOME`, and a PATH that holds an empty folder. `gh` is not on that PATH, so the script cannot reach GitHub at all; every GitHub read fails as "HTTP 0" and nothing can be written.
  - Do not run Part A commands with your normal PATH: even a dry run reads your repository on GitHub with your login.
  - The apply run in Part B is a live write. Never point it at a repository you did not create for this test, and never at the upstream organization (the script refuses that name).

### Setup (once, keep this terminal open)

```bash
R=/absolute/path/to/your/checkout
PY="$R/.venv/bin/python"
[ -x "$PY" ] || { echo "no $PY: run uv sync in $R first"; false; }
T=$(mktemp -d /tmp/e12.XXXXXX) && [ -n "$T" ] && echo "$T"
mkdir "$T/bin"
(PATH="$T/bin"; command -v gh || echo "no gh on this PATH (good)")
rs() { env -i HOME="$T" PATH="$T/bin" "$PY" -I -B "$R/scripts/apply_org_rulesets.py" "$@"; }
cd "$T"
```

The line after `echo "$T"` must print `no gh on this PATH (good)`. If it prints a path, stop: something put `gh` into the empty folder.

Why this helper and not the old one (seen on 15 December 2026, in a throwaway `HOME`, with `env -i` and a PATH holding only links to `uv` and `python3`, as the older guide set up):

- The old command `uv run --offline --no-project python -I -B "$R/scripts/apply_org_rulesets.py" --help`, run from a folder outside the checkout, printed `File ".../scripts/apply_org_rulesets.py", line 27, in <module>`, `from superclaude.cli.branch_roles import roles`, `ModuleNotFoundError: No module named 'superclaude'`, exit 1. uv picked the linked system Python 3.13, which has no `superclaude`.
- Run from inside the checkout (`cd "$R"`) it worked, but only because uv found the checkout's `.venv` there (`sys.executable` printed `<R>/.venv/bin/python3`). In a copy of the tag made with `git archive v6.4.0` that has no `.venv`, the same command failed with the same error.
- A plain Python 3.13 with `PYTHONPATH=<checkout>/src` did not help either: importing `superclaude.cli.branch_roles` first runs `superclaude/cli/__init__.py`, which imports the whole command-line program, and that stopped at `ModuleNotFoundError: No module named 'yaml'` (`src/superclaude/cli/eval/commands.py:42`). With `-I`, `PYTHONPATH` is ignored altogether (`ModuleNotFoundError: No module named 'superclaude'`).
- So the script, which used only the standard library before, now needs the project installed with its dependencies. That is a product matter, not changed here (reported, not fixed).

## What you're verifying

- The script refuses bad command lines before it does anything, exits 64, and says why.
- The rule files render into the expected rulesets (tags, then development, staging, release), and the digest is the same every time.
- The branch names come from `.github/branch-roles.conf`; a missing key, a bad name or a missing file is a clear error, not a silent default.
- With GitHub unreachable the script fails closed: it names the problem, exits 69, writes no file and makes no write call.
- Against a test repository, the dry run reports the state and a digest equal to the local one, and an apply creates exactly the listed rulesets and reads each back.

---

## Part A: no GitHub, no token

### Step 1: The help text

**Do:**

```bash
rs --help; echo "exit=$?"
```

**Expected result:** exit 0 and

```text
usage: apply_org_rulesets [-h] --org ORG --repo REPO [--out OUT] [--apply]
                          [--confirm DIGEST]

Apply the IronClaude rulesets to one repo. Without --apply it is a dry run
that prints what would change and writes nothing.

options:
  -h, --help        show this help message and exit
  --org ORG         the organisation (no default)
  --repo REPO       the one repo to act on (one repo per run)
  --out OUT         folder for <repo>-before.json
  --apply           create the rulesets
  --confirm DIGEST  the digest the dry run printed
```

There is no default `--org`. The help does not read the branch-roles file (no error even if it were missing).

Source: `scripts/apply_org_rulesets.py:949-967`; real run on 15 December 2026.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 2: Usage mistakes exit 64

**Do:**

```bash
rs; echo "exit=$?"
rs --org example-org; echo "exit=$?"
rs --org superclaude-org --repo x; echo "exit=$?"
rs --org SuperClaude-Org --repo x; echo "exit=$?"
rs --org example-org --repo a --repo b; echo "exit=$?"
rs --org example-org --repo ..; echo "exit=$?"
rs --org example-org --repo -x; echo "exit=$?"
rs --org example-org --repo demo --apply; echo "exit=$?"
rs --org example-org --repo demo --confirm abc; echo "exit=$?"
```

**Expected result:** each command prints one line on standard error and exits **64**:

| Command | Line |
|---|---|
| no options | `usage error: the following arguments are required: --org, --repo` |
| only `--org` | `usage error: the following arguments are required: --repo` |
| `--org superclaude-org` and `--org SuperClaude-Org` | `usage error: --org: the upstream organisation is never touched` |
| two `--repo` | `usage error: --repo takes exactly one repo name` |
| `--repo ..` | `usage error: --repo takes exactly one repo name` |
| `--repo -x` | `usage error: argument --repo: expected one argument` |
| `--apply` without `--confirm` | `usage error: --apply needs --confirm DIGEST` |
| `--confirm` without `--apply` | `usage error: --confirm needs --apply` |

Source: `scripts/apply_org_rulesets.py:939-984` (parser and checks), `:250-256` (`check_org`), `:1013-1017`; real run on 15 December 2026.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 3: The rulesets render locally, and the digest is stable

This step imports the script's own functions. It reads only the rule files and the branch-roles file and writes nothing (`-B` keeps Python from writing bytecode into your checkout).

**Do:**

```bash
cd "$R" && env -i HOME="$T" PATH="$T/bin" "$PY" -I -B -c "
import json, sys
sys.path.insert(0, 'scripts')
import apply_org_rulesets as a
print('fixed_branches', a.fixed_branches())
for label, names in (('integration+master', ['integration', 'master']), ('integration+staging+master', ['integration', 'staging', 'master']), ('master only', ['master'])):
    b = a.plan_bodies(names)
    print('--', label)
    for i, x in enumerate(b, 1):
        print(i, x['name'], x['target'], x['enforcement'], x['conditions']['ref_name']['include'])
    print('digest', a.payload_digest(b))
print('files', sorted(p.name for p in a.RULES_DIR.iterdir()))
from superclaude.cli.branch_roles import roles
print('roles', roles(a.ROOT, 'development', 'release'))
print('staging body equals protect-staging.json:', a.render_branch('staging') == json.load(open('.github/rulesets/protect-staging.json')))
"
cd "$T"
```

**Expected result:** (seen on 15 December 2026)

```text
fixed_branches ('integration', 'staging', 'master')
-- integration+master
1 protect-release-tags tag active ['refs/tags/v*']
2 protect-integration branch active ['refs/heads/integration']
3 protect-master branch active ['refs/heads/master']
digest c13da6e5a1eb555ac117deb54d3deaf014259643d7f9fd408066228f14cd3ffb
-- integration+staging+master
1 protect-release-tags tag active ['refs/tags/v*']
2 protect-integration branch active ['refs/heads/integration']
3 protect-staging branch active ['refs/heads/staging']
4 protect-master branch active ['refs/heads/master']
digest 06acb0f1d7cf3664481edc1b5c9e2037a1552e35d1e30e034c2402cb50e69551
-- master only
1 protect-release-tags tag active ['refs/tags/v*']
2 protect-master branch active ['refs/heads/master']
digest df3b7f3735c22b261c2151285e18acd9e51399a04746730ed5df612527273f19
files ['other-repos', 'protect-integration.json', 'protect-master.json', 'protect-release-tags.json', 'protect-staging.json']
roles {'development': 'integration', 'staging': 'staging', 'release': 'master'}
staging body equals protect-staging.json: True
```

The tag ruleset is written first, then the branches in the order of the roles file (`integration`, `staging`, `master`) that the repo has, then any other default branch. A repo with `integration` and `master` but no `staging` branch gets three rulesets and the first digest; a repo that also has `staging` gets four and the second digest (the staging ruleset sits between `integration` and `master`). The three digests are for the rule files at v6.4.0; a different digest means a rule file or the roles file differs. The digest `c13da6e5...` is the same one the anchor guide printed, because the rendering did not change for those two branches (the older guide's digest check, repeated here as a recomputation). Every branch ruleset is built from `protect-master.json` with only the name and the ref changed; `protect-integration.json` and `protect-staging.json` are identical to it apart from those two fields (the last line shows it for staging).

Source: `scripts/apply_org_rulesets.py:34-35,41-49,79-113,116-118`; `src/superclaude/cli/branch_roles.py:32-58` (`roles`); `.github/branch-roles.conf`; `.github/rulesets/protect-master.json` (one approving review, code-owner review, deletion and non-fast-forward blocked, bypass for the repository admin role `actor_id` 5 in `pull_request` mode); real run on 15 December 2026.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 3b: The branch-roles file is read at call time, and a bad one is a clear error

New since the older guide. This works on a copy of the script in `$T/fake`, so the real `.github/branch-roles.conf` is never changed. The copy finds its own roles file because the script takes the repository root from its own location (`ROOT`, `:34`).

**Do:**

```bash
mkdir -p "$T/fake/.github" "$T/fake/scripts" && cp "$R/scripts/apply_org_rulesets.py" "$T/fake/scripts/" && cp -r "$R/.github/rulesets" "$T/fake/.github/"
roles_try() {  # roles_try <conf text>: what fixed_branches() and plan_bodies() say for that branch-roles.conf
  printf "$1" > "$T/fake/.github/branch-roles.conf"
  env -i HOME="$T" PATH="$T/bin" "$PY" -I -B -c "
import sys
sys.path.insert(0, '$T/fake/scripts')
import apply_org_rulesets as a
try:
    print(a.fixed_branches())
    print([x['name'] + ' ' + x['conditions']['ref_name']['include'][0] for x in a.plan_bodies(['develop', 'rc', 'main'])])
except Exception as e:
    print(type(e).__name__, e)
" 2>&1 | tail -n 3
}
roles_try '[roles]\n\tdevelopment = integration\n'
roles_try '[roles]\n\tdevelopment = integration\n\trelease = ma ster\n'
roles_try '[other]\n\tx = y\n'
roles_try '[roles]\n\tdevelopment = develop\n\tstaging = rc\n\trelease = main\n'
rm -f "${T:?}/fake/.github/branch-roles.conf"
env -i HOME="$T" PATH="$T/bin" "$PY" -I -B -c "
import sys
sys.path.insert(0, '$T/fake/scripts')
import apply_org_rulesets as a
try:
    print(a.fixed_branches())
except Exception as e:
    print(type(e).__name__, e)
" 2>&1 | tail -n 3
```

**Expected result:** (seen on 15 December 2026; `roles`, `src/superclaude/cli/branch_roles.py:32-58`)

```text
ValueError .github/branch-roles.conf: roles.release is missing; add the key under [roles]
ValueError .github/branch-roles.conf: roles.release is not a plain branch name
ValueError .github/branch-roles.conf has no [roles] section; add one
('develop', 'rc', 'main')
['protect-release-tags refs/tags/v*', 'protect-develop refs/heads/develop', 'protect-rc refs/heads/rc', 'protect-main refs/heads/main']
ValueError .github/branch-roles.conf cannot be read ([Errno 2] No such file or directory: '<T>/fake/.github/branch-roles.conf'); create it with a [roles] section
```

- `development` and `release` are required; `staging` is optional (`roles(ROOT, "development", "release")`, `:45`; the generator skips an absent `staging`, `:46-48`). A role value must be a plain branch name.
- A renamed set of branches (`develop`, `rc`, `main`) is planned in role order with ruleset names `protect-<branch>`: the script follows the file, not the old fixed names.
- The dry run reads the roles file only after the repo could be read, so with GitHub unreachable (Step 4) a missing or broken file does not show; Step 3 and this step are where it shows. A dry run on a repo that could be read calls `fixed_branches()` in `read_repo` (`:485`). `UNVERIFIED (not run: needs GitHub)` for the error text on that path.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 4: A dry run with GitHub unreachable fails closed

**Do:**

```bash
rs --org example-org --repo demo; echo "exit=$?"
```

**Expected result:** exit **69** and

```text
repo: example-org/demo (default branch: none, archived: no, admin: no)
would refuse --apply: repo cannot be read (HTTP 0)
no plan: the repo could not be planned
```

"HTTP 0" means the call did not run at all (here: no `gh`); a real GitHub error would show its three-digit status. No digest is printed, because nothing could be planned.

Source: `scripts/apply_org_rulesets.py:455-472` (`read_repo`), `:384-402` (`_execute` returns status 127 when `gh` cannot start), `:417-422` (`http_status`), `:737-749` (`dry_run_report`), `:1021-1025` (exit 69 when no `digest:` line); real run on 15 December 2026.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 5: An apply with nothing to confirm refuses and writes nothing

**Do:**

```bash
rs --org example-org --repo demo --apply --confirm abc; echo "exit=$?"
rs --org example-org --repo demo --apply --confirm abc --out "$T/out"; echo "exit=$?"
ls -A "$T/out" 2>&1
```

**Expected result:**

1. `refused: no --out folder given` on standard error; exit **69**.
2. `refused: repo cannot be read (HTTP 0); confirm digest does not match the rulesets rendered now`; exit **69**.
3. `ls` prints `ls: cannot access '<T>/out': No such file or directory`: the refusal made no write call and created no folder or before-state file. (`<repo>-before.json` is written only after every check passed.)

Source: `scripts/apply_org_rulesets.py:860-871` (refusals before any write), `:987-1004` (`refused:` label when no before file exists); real run on 15 December 2026.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

---

## Part B: against GitHub (needs an organization admin; not run by the author)

Use your normal shell and `gh` login here, not `rs`. Set the variables first, as the page [Branch Protection for Other Repos](../../../developer-guide/branch-protection-multi-repo.md) does:

```bash
OWNER=<your test organization>
REPO=<a test repository you created for this>
OUT=$(mktemp -d /tmp/e12out.XXXXXX) && echo "$OUT"
cd "$R"
```

### Step 6: The dry run on a test repository

**Do:**

```bash
uv run python scripts/apply_org_rulesets.py --org "$OWNER" --repo "$REPO"; echo "exit=$?"
```

(This uses the project's own `uv run`, which finds the checkout's environment because you are standing in `$R`; it is why `from superclaude.cli.branch_roles import roles` works here.)

**Expected result:** `UNVERIFIED (not run: needs GitHub org admin)`. From the code, exit 0 when the repo could be planned, and these lines in this order:

```text
repo: <owner>/<name> (default branch: <branch>, archived: no, admin: yes)
push check, last 90 days since <UTC time>: pass | blocked | incomplete
  <branch>: <result> (source activity | commits, direct pushes <n>, examined <n>[, note])
existing rulesets: none | <names>
classic protection: <branch> none | classic | unknown, ...
v* tags: <n>
WARNING: the tag ruleset blocks moving and deleting v* tags; check the release workflows of this repo by hand before applying.
would create, in this order:
  1. protect-release-tags (tag)
  2. protect-integration (branch)    (only if the repo has an integration branch)
  3. protect-staging (branch)        (only if the repo has a staging branch)
  4. protect-master (branch)         (or the repo's default branch)
would refuse --apply: <reason>       (zero or more lines)
digest: <64 hex digits>
apply with: uv run python scripts/apply_org_rulesets.py --org <owner> --repo <name> --out <DIR> --apply --confirm <digest>
```

The numbers shift when a branch is absent. The roles file names which branches count (`integration`, `staging`, `master`), and the script looks each one up on the repo (`read_repo`, `:485-490`); a lookup answered 404 means the repo lacks that branch. When the repo has `integration` and `master` but no `staging`, the digest equals the first digest of Step 3 (`c13da6e5...`); with `integration`, `staging` and `master` it equals the second (`06acb0f1...`); with only `master`, the third (`df3b7f37...`). A dry run that prints `would refuse --apply:` lines still exits 0: read every such line before going on. The refusal texts and what to do about each are in the table of the page linked above. The push check counts only direct pushes in the last 90 days; `incomplete` is never turned into `pass`.

Source: `scripts/apply_org_rulesets.py:737-792` (`dry_run_report`), `:578-599` (`check_push`), `:655-661,664-706` (refusals); `docs/developer-guide/branch-protection-multi-repo.md` ("Order for each repo", "Refusals and failures").

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 7: The digest gate

**Do:**

```bash
uv run python scripts/apply_org_rulesets.py --org "$OWNER" --repo "$REPO" --out "$OUT" --apply --confirm 0000; echo "exit=$?"
ls -A "$OUT"
```

**Expected result:** `UNVERIFIED (not run: needs GitHub org admin)`. From the code: `refused: confirm digest does not match the rulesets rendered now` (joined with any other refusal by `; `) on standard error, exit 69, and `ls` prints nothing: no before-state file, no ruleset.

Source: `scripts/apply_org_rulesets.py:864-871,987-1004`.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 8: Apply with the real digest (a live write)

Only on the test repository, after reading every line of step 6, checking the release workflows by hand, and only if no `would refuse --apply:` line remains.

**Do:**

```bash
uv run python scripts/apply_org_rulesets.py --org "$OWNER" --repo "$REPO" --out "$OUT" --apply --confirm <digest from step 6>; echo "exit=$?"
ls -A "$OUT"
gh api "repos/$OWNER/$REPO/rulesets" --jq '.[] | [.id, .name, .enforcement] | @tsv'
```

**Expected result:** `UNVERIFIED (not run: needs GitHub org admin)`. From the code, exit 0 and lines:

```text
before state saved: <OUT>/<repo>-before.json
created: protect-release-tags (id <n>)
created: protect-integration (id <n>)
created: protect-staging (id <n>)
created: protect-master (id <n>)
comment for issue 838: Applied rulesets to <owner>/<name> on <YYYY-MM-DD>: <name>=<id>, ...
rollback by hand, only if you need to undo this:
  gh api --method DELETE repos/<owner>/<name>/rulesets/<id>
  ...
```

A repo with no `staging` branch gets no `created: protect-staging` line (three rulesets in all); a repo that has it gets four, and the `gh api` listing then shows four rulesets, each `active`. A ruleset of the same name that is identical to the listed one is not created again: it prints `skipped, already present: <name>`. The `rollback by hand` lines are newest first. `<repo>-before.json` holds `org`, `repo`, `saved_at`, `digest`, `rulesets` and `protection` (`"none"` for each branch). The script does not post the issue comment; you do. Each ruleset is read back after its POST; a difference prints `failed: read-back of <name> (id <n>) differs: ...` and the rollback lines for what was created so far.

Source: `scripts/apply_org_rulesets.py:828-934` (`apply_repo`), `:987-1004` (`_print_apply`, `created:` at `:991`); `docs/developer-guide/branch-protection-multi-repo.md` ("Order for each repo" step 5, "Roll back by hand").

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 9: A second run refuses

**Do:** repeat step 8 with the same `--out "$OUT"`.

**Expected result:** `UNVERIFIED (not run: needs GitHub org admin)`. From the code: `refused: before-state file already exists: <OUT>/<repo>-before.json` plus, because the rulesets now exist and equal the listed ones, no new ruleset; exit 69. The script never overwrites a before-state file.

Source: `scripts/apply_org_rulesets.py:867-871`.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

---

## Negative / gate check

| Try this (without the right setup) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `--apply` without `--confirm` | exit 64, `--apply needs --confirm DIGEST` | `:981-984` | ☐ |
| `--org superclaude-org` | exit 64, upstream refused | `:254-255` | ☐ |
| Run as a user without admin on the repo | dry run prints `admin: no` and `would refuse --apply: no admin permission on the repo`. `UNVERIFIED (not run: needs GitHub)` | `:477-481,655-661` | ☐ |
| `--apply --confirm <old digest>` after a rule file or the roles file changed | `refused: confirm digest does not match the rulesets rendered now` | `:864-865` | ☐ |
| Dry run (no `--apply`) tries to POST | impossible: the read-only runner refuses a POST before any process starts | `:377-380` | ☐ |
| The roles file lacks `release` (Step 3b) | a `ValueError` naming the missing key, no silent default | `branch_roles.py:53-57` | ☐ |

## Cleanup

Part A wrote only under `$T`:

```bash
case "$T" in /tmp/e12.*) rm -rf -- "$T" ;; *) echo "refusing: $T" ;; esac
unset -f rs roles_try; unset T R PY
```

Part B: `$OUT` holds the before-state file; keep it until you are sure you do not need to restore from it, then remove that folder with a guarded command like the one above. The rulesets on the test repository are real GitHub state: remove them only with the `rollback by hand` lines the script printed (they delete exactly the rulesets this guide created), or leave them.

## Overall result

☐ **PASS**: Part A passes and every Part B step you could run passes, for tag `v6.4.0`
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `v6.4.0 (tag f06c16c61)`
