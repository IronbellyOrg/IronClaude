# Sysop E2E Test Guide: org ruleset script, `scripts/apply_org_rulesets.py` (master anchor 51f0c9a1)

Anchor: 51f0c9a1 (untagged, version metadata 6.1.0)

- **Capability:** the script puts three GitHub rulesets (rule sets that GitHub enforces on branches and tags) on ONE repository of an organization per run: one for release tags (`v*`), one for the `integration` branch and one for `master` (or the repo's default branch). Without `--apply` it is a dry run that prints what would change. With `--apply --confirm <digest>` it creates the rulesets and reads each one back. It never edits or deletes a ruleset.
- **Audience:** GitHub organization administrator.
- **Supersedes:** nothing. No v5.0.0 guide covers it, and the script did not exist at `v6.0.0` (`git show v6.0.0:scripts/apply_org_rulesets.py` fails). It came with issue 838 (five commits between `v6.0.0` and the anchor).
- **Gate:** operator-only because it writes organization settings on GitHub, and gated four ways:
  - Dry run is the default; `--apply` is refused without `--confirm <digest>` and `--confirm` is refused without `--apply` (`scripts/apply_org_rulesets.py:969-972`).
  - The digest is the sha256 of the ruleset bodies rendered at that moment, so it must be taken from a dry run of the same files (`:105-107`, `:853-854`).
  - GitHub itself needs admin permission on the repo: without it the dry run says `admin: no` and `--apply` refuses with `no admin permission on the repo` (`:466-470`, `:644-650`).
  - The upstream organization `superclaude-org` is refused in any letter case (`:211,239-245`), one repo per run (`:958-963`), and a POST is allowed only to `repos/<org>/<repo>/rulesets` (`:327-364`; the dry-run runner refuses POST before any process starts, `:366-369`).
- **Source of truth:** `scripts/apply_org_rulesets.py`, `.github/rulesets/protect-master.json`, `protect-integration.json`, `protect-release-tags.json`, and the page [Branch Protection for Other Repos](../../../developer-guide/branch-protection-multi-repo.md). All paths are at commit 51f0c9a1.
- **Est. time:** Part A 10 minutes. Part B 30 minutes plus your reading time.

## What needs what

| Part | Needs | Writes |
|---|---|---|
| A, steps 1 to 5 | `uv`, `python3`, a checkout of this repository | only inside one throwaway folder under `/tmp` |
| B, steps 6 to 9 | `gh` signed in as an organization admin, a test repository you own in that organization | step 8 creates three rulesets on GitHub |

Part B expected results are marked `UNVERIFIED (not run: needs GitHub org admin)`. The author of this guide ran Part A only, and the happy path of this script has not been run by the author at all.

## Preconditions

- You have a checkout of commit 51f0c9a1. Set `R` to its top folder.
- `uv` and `python3` are installed.
- **Privilege/gate satisfied:** Part A needs none. Part B needs admin permission on a test repository in an organization you administer. Use a repository created for this test, not one that holds real work: the tag ruleset blocks moving and deleting `v*` tags and the branch rulesets require a pull request.
- **Safety.**
  - Part A runs with an empty environment, a throwaway `HOME`, and a PATH that holds only links to `uv` and `python3`. `gh` is not on that PATH, so the script cannot reach GitHub at all; every GitHub read fails as "HTTP 0" and nothing can be written.
  - Do not run Part A commands with your normal PATH: even a dry run reads your repository on GitHub with your login.
  - The apply run in Part B is a live write. Never point it at a repository you did not create for this test, and never at the upstream organization (the script refuses that name).

### Setup (once, keep this terminal open)

```bash
R=/absolute/path/to/your/checkout
T=$(mktemp -d /tmp/e12.XXXXXX) && [ -n "$T" ] && echo "$T"
mkdir "$T/bin" && ln -s "$(command -v uv)" "$T/bin/uv" && ln -s "$(command -v python3)" "$T/bin/python3"
(PATH="$T/bin"; command -v gh || echo "no gh on this PATH (good)")
rs() { env -i HOME="$T" PATH="$T/bin" uv run --offline --no-project python -I -B "$R/scripts/apply_org_rulesets.py" "$@"; }
```

The line after `echo "$T"` must print `no gh on this PATH (good)`. If it prints a path, stop: something put `gh` next to `uv`.

## What you're verifying

- The script refuses bad command lines before it does anything, exits 64, and says why.
- The rule files render into the three expected rulesets, and the digest is the same every time.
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

There is no default `--org`.

Source: `scripts/apply_org_rulesets.py:938-956`; real run at the anchor.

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

Source: `scripts/apply_org_rulesets.py:928-973` (parser and checks), `:239-245` (`check_org`), `:1002-1006`; real run at the anchor.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 3: The rulesets render locally, and the digest is stable

This step imports the script's own functions. It reads only the three rule files and writes nothing (`-B` keeps Python from writing bytecode into your checkout).

**Do:**

```bash
cd "$R" && env -i HOME="$T" PATH="$T/bin" uv run --offline --no-project python -I -B -c "
import sys
sys.path.insert(0, 'scripts')
import apply_org_rulesets as a
b = a.plan_bodies(['integration', 'master'])
for i, x in enumerate(b, 1):
    print(i, x['name'], x['target'], x['enforcement'], x['conditions']['ref_name']['include'])
print('digest', a.payload_digest(b))
print('digest master only', a.payload_digest(a.plan_bodies(['master'])))
print('files', sorted(p.name for p in a.RULES_DIR.iterdir()))
"
cd "$T"
```

**Expected result:**

```text
1 protect-release-tags tag active ['refs/tags/v*']
2 protect-integration branch active ['refs/heads/integration']
3 protect-master branch active ['refs/heads/master']
digest c13da6e5a1eb555ac117deb54d3deaf014259643d7f9fd408066228f14cd3ffb
digest master only df3b7f3735c22b261c2151285e18acd9e51399a04746730ed5df612527273f19
files ['other-repos', 'protect-integration.json', 'protect-master.json', 'protect-release-tags.json']
```

The tag ruleset is written first, then `integration`, then `master`. The two digests are for the files at commit 51f0c9a1; a different digest means a rule file differs from the anchor. Note that every branch ruleset is built from `protect-master.json` with only the name and the ref changed (`protect-integration.json` is identical to it apart from those two fields).

Source: `scripts/apply_org_rulesets.py:33-35,69-102,105-107`; `.github/rulesets/protect-master.json` (one approving review, code-owner review, deletion and non-fast-forward blocked, bypass for the repository admin role `actor_id` 5 in `pull_request` mode); real run at the anchor.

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

Source: `scripts/apply_org_rulesets.py:444-461` (`read_repo`), `:366-391` (`_execute` returns status 127 when `gh` cannot start), `:406-411` (`http_status`), `:726-738` (`dry_run_report`), `:1010-1014` (exit 69 when no `digest:` line); real run at the anchor.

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

Source: `scripts/apply_org_rulesets.py:849-860` (refusals before any write), `:976-993` (`refused:` label when no before file exists); real run at the anchor.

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
  3. protect-master (branch)         (or the repo's default branch)
would refuse --apply: <reason>       (zero or more lines)
digest: <64 hex digits>
apply with: uv run python scripts/apply_org_rulesets.py --org <owner> --repo <name> --out <DIR> --apply --confirm <digest>
```

When the repo has both `integration` and `master`, the digest equals the first digest of step 3 (`c13da6e5...`); with only `master` it equals the second. A dry run that prints `would refuse --apply:` lines still exits 0: read every such line before going on. The refusal texts and what to do about each are in the table of the page linked above. The push check counts only direct pushes in the last 90 days; `incomplete` is never turned into `pass`.

Source: `scripts/apply_org_rulesets.py:726-781` (`dry_run_report`), `:567-588` (`check_push`), `:644-650,653-695` (refusals); `docs/developer-guide/branch-protection-multi-repo.md` ("Order for each repo", "Refusals and failures").

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 7: The digest gate

**Do:**

```bash
uv run python scripts/apply_org_rulesets.py --org "$OWNER" --repo "$REPO" --out "$OUT" --apply --confirm 0000; echo "exit=$?"
ls -A "$OUT"
```

**Expected result:** `UNVERIFIED (not run: needs GitHub org admin)`. From the code: `refused: confirm digest does not match the rulesets rendered now` (joined with any other refusal by `; `) on standard error, exit 69, and `ls` prints nothing: no before-state file, no ruleset.

Source: `scripts/apply_org_rulesets.py:853-860,976-993`.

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
created: protect-master (id <n>)
comment for issue 838: Applied rulesets to <owner>/<name> on <YYYY-MM-DD>: <name>=<id>, ...
rollback by hand, only if you need to undo this:
  gh api --method DELETE repos/<owner>/<name>/rulesets/<id>
  ...
```

A ruleset of the same name that is identical to the listed one is not created again: it prints `skipped, already present: <name>`. The `rollback by hand` lines are newest first. `<repo>-before.json` holds `org`, `repo`, `saved_at`, `digest`, `rulesets` and `protection` (`"none"` for each branch). The script does not post the issue comment; you do. The `gh api` listing shows the three rulesets, each `active`. Each ruleset is read back after its POST; a difference prints `failed: read-back of <name> (id <n>) differs: ...` and the rollback lines for what was created so far.

Source: `scripts/apply_org_rulesets.py:817-923` (`apply_repo`), `:976-993` (`_print_apply`); `docs/developer-guide/branch-protection-multi-repo.md` ("Order for each repo" step 5, "Roll back by hand").

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 9: A second run refuses

**Do:** repeat step 8 with the same `--out "$OUT"`.

**Expected result:** `UNVERIFIED (not run: needs GitHub org admin)`. From the code: `refused: before-state file already exists: <OUT>/<repo>-before.json` plus, because the three rulesets now exist and equal the listed ones, no new ruleset; exit 69. The script never overwrites a before-state file.

Source: `scripts/apply_org_rulesets.py:856-860`.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

---

## Negative / gate check

| Try this (without the right setup) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `--apply` without `--confirm` | exit 64, `--apply needs --confirm DIGEST` | `:971-972` | ☐ |
| `--org superclaude-org` | exit 64, upstream refused | `:243-244` | ☐ |
| Run as a user without admin on the repo | dry run prints `admin: no` and `would refuse --apply: no admin permission on the repo`. `UNVERIFIED (not run: needs GitHub)` | `:466-470,644-650` | ☐ |
| `--apply --confirm <old digest>` after a rule file changed | `refused: confirm digest does not match the rulesets rendered now` | `:853-854` | ☐ |
| Dry run (no `--apply`) tries to POST | impossible: the read-only runner refuses a POST before any process starts | `:366-369` | ☐ |

## Cleanup

Part A wrote only under `$T`:

```bash
case "$T" in /tmp/e12.*) rm -rf -- "$T" ;; *) echo "refusing: $T" ;; esac
unset -f rs; unset T R
```

Part B: `$OUT` holds the before-state file; keep it until you are sure you do not need to restore from it, then remove that folder with a guarded command like the one above. The three rulesets on the test repository are real GitHub state: remove them only with the `rollback by hand` lines the script printed (they delete exactly the rulesets this guide created), or leave them.

## Overall result

☐ **PASS**: Part A passes and every Part B step you could run passes, for build `51f0c9a1`
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `commit ______`
