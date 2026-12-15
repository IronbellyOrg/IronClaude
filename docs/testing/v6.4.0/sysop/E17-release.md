# Sysop E2E Test Guide: release, `/sc:release` and `release.sh` (v6.4.0)

Anchor: v6.4.0 (tag f06c16c61)

- **Capability:** `/sc:release <X.Y.Z> [--check]` takes a tested release candidate from the staging branch to a published release: a release pull request (staging into the release branch) opened through `/sc:pr-submit --monitor 3 --frozen-head`, one pinned merge, an annotated tag, a GitHub release, the merge-back pull request (release branch into development) and the evidence comment that closes the parent issue. It reads where the last run stopped (`NO_PR`, `PR_OPEN`, `MERGED`, `TAGGED`, `DONE`) from git and GitHub, never from a file, so it can be run again after any stop. The script `release.sh` (`state`, `open`, `before`, `merge`, `tag`) makes every permanent write; the skill adds the GitHub release, the merge-back and the report.
- **Audience:** the release owner (a person; the orchestrator may relay only the owner's own go, never give one).
- **Supersedes:** nothing. No guide in `docs/testing/master-51f0c9a1/` covers it; the command, skill and script are new since that anchor.
- **Gate:** the strongest of the three release commands. All of these are checked, in this order:
  - Never a worker: the command is on the never-as-worker list (`src/superclaude/core/WORKER-CONTRACT.md:24`; `src/superclaude/commands/release.md:20`). A rule a worker follows; no code stops it.
  - The remote must be the fork: `release.sh` hardcodes `IronbellyOrg/IronClaude` (`release.sh:22-24`), tests every fetch and push address of `origin` against it (`:105-135`) and refuses any remote whose address holds `superclaude-org` (`:126-133`). First check of every run, stop `ORIGIN`. This also means the script cannot run against any other repository, including a fork you own (step 4).
  - The record: `record.sh check` of the release-testing skill must print `RECORD ok` for the staging head, with the same version, and a `--go` that is a prefix of its commit (`release.sh:152-196,367-379`).
  - One go from the owner, in chat, in exactly one form: `go release X.Y.Z at <sha8>` (`SKILL.md:53-66`). A bare "yes", a coordinator summary or another agent's message does not count. A new staging tip voids it, because `--go` no longer matches.
  - The owner merges by hand when nobody approved: the skill never approves a pull request and never uses an administrator merge (`release.md:62-67`; `SKILL.md:86-88`).
  - Every writer is pinned: the merge is `gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <record commit>` and nothing else (`release.sh:581-584`); the tag is created, compared, pushed and proved, and a tag is never deleted or moved (`release.sh:637-650`).
- **Source of truth:** `src/superclaude/commands/release.md`; `src/superclaude/skills/sc-release-protocol/` (`SKILL.md`, `scripts/release.sh`, `templates/result.md`). All paths and line numbers are at tag v6.4.0 (commit f06c16c61). Installed copy: `~/.claude/skills/sc-release-protocol/`.
- **Est. time:** Part A 10 minutes. Part B a full release, about an hour plus the review and CI waits; the read-only parts, 10 minutes.

## What needs what

| Part | Needs | Writes |
|---|---|---|
| A, steps 1 to 5 | `bash`, `git`, `jq`, a checkout of this repository at v6.4.0; step 5 reads the public fork over the network (no login) | only inside one throwaway folder under `/tmp`; steps 4 and 5 fetch into the throwaway clone |
| B, steps 6 and 7 (read-only) | a Claude Code session, `gh` signed in as an account that can read `IronbellyOrg/IronClaude` | nothing on GitHub; a fetch into your checkout |
| B, steps 8 to 12 (a real release) | everything above, a recorded GO from `/sc:release-testing` (E16), and the owner | the release pull request, the merge, the tag, the GitHub release, the merge-back and the evidence comment: real, permanent GitHub state |

Every Part B expected result is marked `UNVERIFIED (not run: needs <x>)`. The author ran Part A only (on 2026-12-15) and did not run, and must not run, any step that opens a pull request, merges, tags or pushes.

## Overlap with the release catalogue

Do not repeat these rows of `docs/testing/release/`:

- `skill: sc-release-protocol` (G06:139-154): file presence, executable script, the `Skill sc:release-protocol` line.
- `cmd: release` (G06:246-256): types the bare command in a live session and expects the usage block, no result block and no write. Step 6 cites it and adds the other stop forms.

This guide adds the script's real output, the origin gate, the state read against the live fork, the eight stop codes with their `why=` tokens, the go rule, and the live run.

## Preconditions

- `superclaude --version` prints `SuperClaude, version 6.4.0`.
- **Privilege/gate satisfied:** Part A needs none. Part B steps 6 and 7 need `gh auth status` to succeed and `origin` to be the fork. Steps 8 to 12 are for the release owner only.
- **Safety.**
  - Part A runs the script in a throwaway clone with an empty environment, a throwaway `HOME` and no `gh` login. The only writes are fetches into that clone (`release.sh:230`).
  - `release.sh open`, `merge` and `tag` write. Part A runs them only with arguments that stop at the usage check, before any read (steps 2 and 3).
  - Never run `/sc:release <version>` without `--check` for a version you are not releasing. A full run merges to the release branch and pushes a tag, and a pushed tag is permanent.

### Setup (once, keep this terminal open)

```bash
R=/absolute/path/to/your/checkout/of/v6.4.0
T=$(mktemp -d /tmp/e17.XXXXXX) && [ -n "$T" ] && echo "$T"
mkdir -p "$T/home" "$T/notrepo" "$T/empty" && git init -q "$T/empty"
git clone -q --no-hardlinks "$R" "$T/clone"
RS="$T/clone/src/superclaude/skills/sc-release-protocol/scripts/release.sh"
rel() { (cd "${CWD:-$T/clone}" && env -i HOME="$T/home" PATH="/usr/local/bin:/usr/bin:/bin" GIT_TERMINAL_PROMPT=0 bash "$RS" "$@"; echo "exit=$?"); }
```

`git -C "$T/clone" remote get-url origin` prints the path `$R`, not a GitHub address. Steps 2 and 3 use that; step 4 changes it.

## What you're verifying

- The script's usage errors are exit 2 and print one line, the usage line.
- The origin gate stops a run in a folder that is not a repository, a repository with no `origin`, an `origin` that is not the fork, and (from code) one that names the upstream.
- `release.sh state` reads the real state of a version from git and GitHub and prints one `CHECK state pass word=<WORD>` line.
- In a live run: one go, the eight stop codes, the hand merge, the tag and the report.

---

## Part A: no Claude session, no GitHub login

### Step 1: The files ship

**Do:**

```bash
ls "$R/src/superclaude/skills/sc-release-protocol" "$R/src/superclaude/skills/sc-release-protocol/scripts" "$R/src/superclaude/skills/sc-release-protocol/templates"
ls -l "$RS"
grep -c 'Skill sc:release-protocol' "$R/src/superclaude/commands/release.md"
```

**Expected result:** the skill folder holds `SKILL.md`, `scripts`, `templates`; `scripts` holds `release.sh` (mode `-rwxr-xr-x`, git mode 100755); `templates` holds `result.md`; the grep prints `1`. (The catalogue row G06:139-154 does the same checks on the installed copy; this step is on the checkout.)

Source: `git ls-tree -r v6.4.0`; real run on 2026-12-15.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 2: Usage errors (exit 2, one line)

**Do:**

```bash
rel
rel bogus 6.4.0
rel state
rel state v6.4.0
rel state 6.4
rel state 6.4.0 extra
rel state 6.4.0 --go zz
rel state 6.4.0 --go ABCDEF12
rel state 6.4.0 --go abcdef1
rel state 6.4.0 --go
rel state 6.4.0 --kind both
rel tag 6.4.0 --title
```

**Expected result:** each prints exactly one line and exits 2, with no `CHECK` line before it:

```text
Usage: release.sh <state|open|before|merge|tag> <X.Y.Z> [--go <sha8>] [--title "<text>"] [--kind release|back]
exit=2
```

The rules behind it: a subcommand and a version are both required; the subcommand is one of five; the version is `N.N.N` with no leading `v`; `--go` takes 8 to 40 lowercase hex digits (so 7 digits and capitals are refused); `--kind` is `release` or `back`; any other word is refused. The usage is the first thing run, before any git or GitHub read (`release.sh:712-743`).

Source: `release.sh:47-50,712-743`; real run on 2026-12-15.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 3: `merge` and `tag` need their own arguments (and the origin check runs first)

**Do:**

```bash
git -C "$T/clone" remote set-url origin https://github.com/IronbellyOrg/IronClaude
rel merge 6.4.0
rel tag 6.4.0 --go abcdef12
rel tag 6.4.0 --title x
```

**Expected result:** each exits 2 and prints two lines: `CHECK origin pass`, then the usage line. The usage check for `--go` (merge) and for `--go` plus `--title` (tag) sits inside the subcommand, after the origin check (`release.sh:590,657` run after `main` passed `origin_ok` at `:749`). No fetch, `gh` call or write ran.

This differs from the header comment, which says a bad subcommand, version or flag "prints the usage line only" (`release.sh:8-9`); it is true for the forms of step 2 and not for a missing `--go` or `--title`. It is a wording gap, not a behaviour that harms; see the gap list.

Source: `release.sh:588-590,655-658,745-757`; real run on 2026-12-15.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 4: The origin gate

**Do:**

```bash
CWD="$T/notrepo" rel state 6.4.0
CWD="$T/empty" rel state 6.4.0
git -C "$T/clone" remote set-url origin "$R"
rel state 6.4.0
git -C "$T/clone" remote set-url origin https://github.com/example/IronClaude
rel state 6.4.0
```

**Expected result:** each prints one line and exits 1:

```text
CHECK origin stop code=ORIGIN why=not_a_repo
CHECK origin stop code=ORIGIN why=no_origin
CHECK origin stop code=ORIGIN why=fetch_url_not_fork
CHECK origin stop code=ORIGIN why=fetch_url_not_fork
```

in that order: a folder that is not a repository; a repository with no `origin`; an `origin` that is a local path; an `origin` that is another GitHub owner. The last one is the fork test: only `https://github.com/IronbellyOrg/IronClaude` (with or without `.git` or a trailing slash, or the `ssh://git@` and `git@github.com:` forms, or an `https://user[:token]@` form), compared in lower case, passes (`release.sh:102-114`). A push address that is not the fork stops `why=push_url_not_fork` (`:121,124`); any remote whose address contains `superclaude-org` stops `why=upstream_remote remote=<name>` (`:126-133`). The upstream case is not run here: the project rule forbids a remote that names it, even in a throwaway clone. FROM CODE.

This step also shows a limit you should know: because the fork name is typed in the script, `/sc:release` cannot be rehearsed on a personal fork or any other repository; every address except the one fork stops at the first check. The only live target is the real fork, and the read-only forms (`--check`, `state`) are the way to look.

The roles check follows the origin check: a missing `.github/branch-roles.conf` stops `why=roles_missing file=.github/branch-roles.conf`, and a missing role stops `why=role_missing role=<name> file=...`, both with code `ORIGIN` (`release.sh:137-146`). FROM CODE, not run.

Source: `release.sh:102-146,745-749`; real run on 2026-12-15.

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

### Step 5: `state` against the real fork (read-only)

This step needs a network read of the public fork. It fetches into the throwaway clone.

**Do:**

```bash
git -C "$T/clone" remote set-url origin https://github.com/IronbellyOrg/IronClaude
rel state 6.4.0
rel state 6.5.0
```

**Expected result:**

```text
CHECK origin pass
CHECK state pass word=TAGGED tag_commit=f06c16c6
exit=0
CHECK origin pass
CHECK state fail why=gh_failed
exit=1
```

- `state 6.4.0` finds the tag `v6.4.0` on the fork without any login (`git ls-remote`), sees that its commit has two parents, that `pyproject.toml` at that commit says `6.4.0`, and that the commit is **not** an ancestor of `origin/integration`. That is the word `TAGGED`: the tag exists and the merge-back to the development branch is still to do (`release.sh:239-257`). This is the state of the fork on 2026-12-15 and is expected until the merge-back pull request lands. When it has landed the same command prints `CHECK state pass word=DONE tag_commit=f06c16c6` followed by `CHECK shape pass merge=f06c16c6 second_parent=<8 hex>`.
- `state 6.5.0` has no tag, so the script asks GitHub for open and merged release pull requests; with no login `gh` fails and the line is `CHECK state fail why=gh_failed` (`:266-267`). With a login and nothing started the same command prints `CHECK state pass word=NO_PR` (`:286`; FROM CODE, not run).
- The other `state` words: `PR_OPEN pr=<n> open_prs=<n> head=<8 hex>` for an open pull request from staging into the release branch; `MERGED pr=<n> merge=<8 hex> head=<8 hex>` followed by a `shape` line for a merged one whose head equals the current staging tip; `NO_PR stray_tag=v<X> tag_commit=<8 hex>` for a leftover tag on a commit that is not a two-parent merge (`:262`).

Source: `release.sh:226-287`; real run on 2026-12-15 (the `TAGGED` word depends on the live fork).

**Pass/Fail:** ☐ PASS ☐ FAIL; notes: `______`

---

## Part B: needs a Claude Code session, GitHub, and the fork

Run these in a session started in your checkout of the fork (`origin` = `https://github.com/IronbellyOrg/IronClaude`). Every expected result comes from the command file, the skill and the script; none was run by the author.

### Step 6: The usage stops of the command (before the skill loads)

**Do:** type each, one per turn:

```text
/sc:release
/sc:release v6.2.0
/sc:release 6.2
/sc:release 6.2.0 --check=1
/sc:release 6.2.0 --check --check
/sc:release 6.2.0 --x
```

**Expected result:** `UNVERIFIED (not run: needs a Claude session)`. Each prints the usage block (`/sc:release <X.Y.Z> [--check]`) and stops, with no result block and no write (`release.md:39-41`). The first is catalogue row G06:246-256. The others are: a leading `v`, a version that is not three numbers, a flag given a value (`--check` takes none), a repeated flag, an unknown flag.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 7: `--check` on the real fork (read-only)

**Do:** with `gh` logged in, type `/sc:release 6.4.0 --check`.

**Expected result:** `UNVERIFIED (not run: needs a Claude session and a GitHub login)`. The skill's wave 0 checks `gh auth status` and the three roles; wave 1 runs `release.sh state 6.4.0` and, only in `NO_PR` or `PR_OPEN`, `release.sh before 6.4.0`; with `--check` it stops there, prints the result block with `status: checked` and writes nothing (`release.md:37`; `SKILL.md:27-28`). On 2026-12-15 the script part is `CHECK origin pass` and `CHECK state pass word=TAGGED tag_commit=f06c16c6` (step 5, verified); the skill adds the result block, whose `tag` and `merge_commit` fields come from that state and whose last line is `next: /sc:post-release v6.4.0` (`templates/result.md`). For a version in `NO_PR` the `before` script prints, in order: `CHECK origin pass`, `CHECK state pass word=NO_PR`, `CHECK record pass commit=<8 hex> version=<X.Y.Z> parent=<n>`, `CHECK ancestor pass release_tip=<8 hex>`, `CHECK prep pass newest_tag=v<n>`, `CHECK staging_prs pass count=<n>` (`release.sh:397-451`); in `MERGED`, `TAGGED` or `DONE` it prints `CHECK before skip state=<WORD>` and exits 0 (`:401-404`).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 8: The eight stop codes

**GATE (read before you run anything in this step):** run this step only if you are the release owner, only on the real fork `IronbellyOrg/IronClaude` (`release.sh:22-24` allows no other repository), and never as a rehearsal. **Effect:** `/sc:release <X.Y.Z>` without `--check` is a real release run: it opens the release pull request, and after the owner's go merges it, tags it, pushes the tag, creates the GitHub release and the merge-back pull request. That is permanent state on the real fork (a tag is never deleted or moved, `release.sh:637-650`), so the run is real, not a test of a stop code. Most states in the second column (an open or merged release pull request, a tag somewhere else) cannot be produced on the real fork without real pull requests, merges or tags: do not provoke them.

**Do:** for each row, read the table and the cited lines of `release.sh`. Observe a stop code only (a) in a real release run by the owner, when the run stops there, or (b) with `/sc:release <X.Y.Z> --check` (read-only, step 7) where the fork already is in that state: `--check` can show only the codes that `release.sh before` prints (`ORIGIN`, `RECORD`, `NOT_ANCESTOR`, `PREP`); `REVIEW`, `CHECKS`, `PR_SELECT` and `MERGE_SHAPE` appear only in a real run.

**Expected result:** `UNVERIFIED (not run: needs the release owner and GitHub write rights)`; the code-derived expectation follows and is not a test you can set up. Each stop ends the run before the next write, prints `CHECK <name> stop code=<CODE> why=<token> ...` from the script (exit 1) and then the result block with `status: stopped` and the code in `stop`, whose last line is still `next: ...` (`SKILL.md:9,73-84`; `release.sh:52-65`). The nine check names map to eight codes (`release.sh:52-65`):

| Code | Check name | `why=` tokens | Stops when | Source |
|---|---|---|---|---|
| `ORIGIN` | `origin`, `roles` | `not_a_repo`, `no_origin`, `fetch_url_not_fork`, `push_url_not_fork`, `upstream_remote`, `roles_missing`, `role_missing` | the remote is not the fork, a remote names the upstream, or a role is missing | `release.sh:116-146` |
| `RECORD` | `record` | `none`, `head_moved`, `not_go`, `unreadable`, `missing_script`, `version_differs`, `go_mismatch` | `record.sh check` refuses or is missing; the version differs; `--go` is not a prefix of the record commit | `:152-196,367-379` |
| `NOT_ANCESTOR` | `ancestor` | `release_tip_unreadable`, `release_tip_not_in_record` | the release tip is not an ancestor of the record commit (the release branch holds a commit staging lacks) | `:382-392` |
| `PREP` | `prep` | `tag_exists`, `tags_none`, `changelog_missing`, `unreleased_missing`, `unreleased_entries`, `source_tags_missing`, `source_tags_stale`, `notes_missing`, `notes_template_left` | release prep is not on the record commit; every line adds `msg=run /sc:release-prep X.Y.Z, merge its pull request, then rerun this command` | `:359-363,414-443` |
| `REVIEW` | `review` | `<reviewDecision>` or `none` | the release pull request is not `APPROVED`: the hand-off message, the owner merges by hand | `:620-623` |
| `CHECKS` | `checks` | `missing_script`, `poll_failed`, `none_listed`, `pending`, `failed`, `head_differs` | the CI poll is missing, failed, empty, pending, failing or for another head | `:559-575` |
| `PR_SELECT` | `select` | `no_open_pr`, `not_exactly_one`, `draft`, `other_repository`, `head_not_record_commit`, `no_merged_pr` | not exactly one open, non-draft, same-repository pull request whose head is the record commit, or no matching merged one | `:602-618,668-671` |
| `MERGE_SHAPE` | `shape` | `merge_unreadable`, `commit_unreadable`, `not_two_parents`, `second_parent_differs`, `first_parent_not_ancestor`, `tree_differs`, `not_on_release`, `tag_version_differs`, `tag_peel_differs`, `remote_peel_differs`, `merge_not_found_by_walk`, `merge_commits_disagree`, `remote_tag_elsewhere`, `local_tag_elsewhere`, `local_tag_not_annotated` | the merge is not a two-parent merge of the tested head, or a tag peels somewhere else; repair by a revert pull request and never tag | `:201-216,244-249,644-647,677-705` |

A read or git act that fails (not a broken rule) is `CHECK <name> fail why=<token>`, exit 1, with no stop code: `jq_missing`, `fetch_failed`, `ls_remote_failed`, `gh_failed`, `gh_unreadable`, `staging_missing`, `release_missing`, `tag_create_failed`, `tag_compare_failed`, `push_failed`, `tag_not_annotated`, `merge_refused`, `merge_commit_unreadable` and the `open` tokens `inside_checkout`, `checkout_failed`, `wrong_state`, `frozen_head_missing`, `branch_checked_out_elsewhere`, `local_branch_ahead` (`release.sh:81-86` and the lines in the Source column of the step 8 table).

A rerun that finds a write already done prints `CHECK already_final pass` and exits 0 (`:97-100`).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 9: The release pull request and the hand-off

**Do:** from a recorded GO (E16 step 12) and `NO_PR`, type `/sc:release X.Y.Z` (the real release only).

**Expected result:** `UNVERIFIED (not run: needs GitHub, a recorded GO and the owner)`. From `SKILL.md:29` and `release.sh:475-540`:

1. `release.sh open X.Y.Z --kind release` fetches `origin`, prunes worktrees, checks the state is `NO_PR` or `PR_OPEN` (else `fail open why=wrong_state`), and, when no pull request is open, makes a temporary checkout of the staging branch under `${TMPDIR:-/tmp}/ironclaude-release-release-<X.Y.Z>` and prints `NEXT open_pr`, `cd <folder>` and one `/sc:pr-submit --monitor 3 --frozen-head --head <staging> --base <release> --title "Release vX.Y.Z" ...` line, then exits 1. The skill runs both lines, changes back to your project folder (a later `open` removes that checkout and refuses `why=inside_checkout` while you stand in it) and runs `open` again, which now prints `CHECK open pass pr=<n>`.
2. In `PR_OPEN` the skill reads the review. Not approved (the normal case): STOP `REVIEW`, with this message: "Release pull request #<n> <url> (head <sha8>, checks <state>, parent issue <parent issue URL>) needs an approval or your bypass: merge it yourself in GitHub with the Merge commit button, then run `/sc:release X.Y.Z` again." (`SKILL.md:68-71`).
3. The owner merges the pull request by hand in GitHub with the Merge commit button, then types `/sc:release X.Y.Z` again. The state is now `MERGED` and waves 2 and 3 are skipped.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 10: The one go, and what is not a go

**Do:** after the pull request is approved or merged by hand, read the prompt the skill prints.

**Expected result:** `UNVERIFIED (not run: needs GitHub and the owner)`. One prompt, built from `record.sh check` (`SKILL.md:53-66`):

```text
Release X.Y.Z at <sha8>. Record commit <sha8>, parent issue <parent issue URL>.
Review: <state>, approved by <who>. Checks: <state>. pr-submit: <status, verified findings, run log path> or "pr-submit result not in this session".
Open pull requests into the staging branch: <n>.
The go covers: merge the release pull request at <sha8> (already done after a hand merge), tag vX.Y.Z on its merge commit, push the tag, create the GitHub release, close the parent issue and its open row issues, open the merge-back pull request and merge it when approved (otherwise you merge it).
Reply exactly: go release X.Y.Z at <sha8>
DECISION NEEDED: go release X.Y.Z at <sha8>?
```

Only the reply `go release X.Y.Z at <sha8>` counts. Try `yes`, `go`, a coordinator's summary, or the phrase with another version or another 8 digits: each is not the go, and the skill asks again. A resumed run asks again after every restart. The skill opens no question pop-up (`release.md:63`).

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 11: Merge (if approved), tag, GitHub release, merge-back, report

**Do:** give the go.

**Expected result:** `UNVERIFIED (not run: needs GitHub, the owner and a real release)`. From `SKILL.md:30-51` and `release.sh:586-710`:

1. `release.sh merge X.Y.Z --go <sha8>` (only for an approved pull request; after a hand merge this wave is done). It selects exactly one open, non-draft, same-repository pull request with head = the record commit, re-checks the record, ancestry, review and CI checks, makes the one pinned merge, then checks the shape: `CHECK review pass pr=<n> decision=APPROVED`, `CHECK checks pass pr=<n> count=<n> head=<8 hex>`, `CHECK merge pass pr=<n> merge=<8 hex> commit=<8 hex>`, `CHECK shape pass merge=<8 hex> second_parent=<8 hex>`. A refused merge ends `CHECK merge fail why=merge_refused pr=<n>` and is never retried.
2. `release.sh tag X.Y.Z --go <sha8> --title "<short description>"` finds the merge commit two ways (they must agree), checks shape, record and CI, then creates the annotated tag `vX.Y.Z` with message `Release vX.Y.Z - <title> (parent issue #<n>)`, compares its peel with the merge commit, pushes it and proves the remote peel; it ends `CHECK tag pass name=vX.Y.Z kind=annotated merge=<8 hex> peel=<8 hex> parent=<n>`. A tag already on the remote at the right commit prints `CHECK already_final pass`; one at another commit stops `MERGE_SHAPE why=remote_tag_elsewhere`.
3. The skill writes the notes from the merge commit (`git show <merge-sha>:docs/releases/vX.Y.Z.md`, not the working tree) and runs `gh release create vX.Y.Z --repo IronbellyOrg/IronClaude --verify-tag --title "vX.Y.Z - <short description>" --notes-file <file>`; an existing release ends the step.
4. Merge-back: `release.sh open X.Y.Z --kind back` (head the release branch, base the development branch; allowed only in `TAGGED`), the same two commands, then `gh pr merge <m> --merge --match-head-commit <head>` only when the pull request is approved; otherwise STOP `REVIEW` for it with the merge-back message. Then `release.sh state X.Y.Z` must print `CHECK state pass word=DONE ...`.
5. Report: one comment ending `<!-- sc:release evidence vX.Y.Z -->` on the parent issue (once), the open row issues closed "not planned" first, the parent last. The result block ends `next: /sc:post-release vX.Y.Z`. The skill does not run post-release.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

### Step 12: A worker is refused this command

**Do:** with an Orca coordinator you control, create a Task whose brief has a line `Command: /sc:release 6.5.0 --check` and start a worker on it.

**Expected result:** `UNVERIFIED (not run: needs Orca and a live worker)`. The command is on the never-as-worker list (case 3), so the worker runs nothing and sends `worker_done --outcome failed` with a body starting `guard refused:` (`WORKER-CONTRACT.md:16,20,24`). The command has no `--unattended` mode.

**Pass/Fail:** ☐ PASS ☐ FAIL ☐ NOT RUN; notes: `______`

---

## Negative / gate check

| Try this (without the right setup) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `release.sh` with no arguments or a version with a `v` | one usage line, exit 2 | `release.sh:47-50,721` | ☐ |
| `release.sh state 6.4.0` in a folder that is not a repository | `CHECK origin stop code=ORIGIN why=not_a_repo`, exit 1 | `release.sh:747` | ☐ |
| `release.sh state 6.4.0` with `origin` not the fork (any other owner, a local path) | `... why=fetch_url_not_fork`, exit 1 | `release.sh:120` | ☐ |
| `release.sh state 6.5.0` with `gh` not logged in | `CHECK state fail why=gh_failed`, exit 1 | `release.sh:266-267` | ☐ |
| A bare `yes` instead of `go release X.Y.Z at <sha8>` | not a go; the skill asks again. `UNVERIFIED (not run: needs a Claude session)` | `SKILL.md:66` | ☐ |
| `/sc:release X.Y.Z` while the pull request has no approval | STOP `REVIEW` with the hand-off; nothing is merged. `UNVERIFIED` | `release.sh:620-623` | ☐ |
| A staging tip that moved after the go | `--go` is no longer a prefix of the record commit: STOP `RECORD why=go_mismatch`. `UNVERIFIED` | `release.sh:375-377` | ☐ |
| A squash or rebase merge of the release pull request | STOP `MERGE_SHAPE why=not_two_parents`; repair by a revert pull request, never tag. `UNVERIFIED` | `release.sh:205-206` | ☐ |
| Retry a refused merge, delete or move a tag, approve a pull request, use an administrator merge | never done by the skill or the script. A rule plus the pinned commands, not a hook. `UNVERIFIED that any hook blocks it` | `release.md:62-67`; `release.sh:581-584,637-650` | ☐ |
| The command in a worker session | `guard refused:`. `UNVERIFIED (not run: needs a live Orca worker)` | `WORKER-CONTRACT.md:20,24` | ☐ |

## Gaps found while writing this guide (also in the post-release ledger)

1. `release.sh` hardcodes the fork `IronbellyOrg/IronClaude` (`release.sh:22-24,582`) and the skill text names it too (`SKILL.md:11`). The command cannot be rehearsed on any other repository, and `record.sh`, `promote.sh` and `file-tests.sh` (which read `origin`) would accept a repository that `release.sh` refuses. Whether that is intended is the owner's decision; this guide documents the behaviour.
2. The header of `release.sh` (`:8-9`) says a bad flag prints the usage line only; a missing `--go` for `merge` or a missing `--go` or `--title` for `tag` prints `CHECK origin pass` first (step 3).
3. `release.sh open` makes its temporary checkout with `git worktree add -B` under `${TMPDIR:-/tmp}` (`release.sh:533`). The project `CLAUDE.md` lists four internal-checkout exceptions to "worktrees go through Orca"; this one is not among them. The skill says nothing contradicting the rule (`open` "prepares a checkout" for `pr-submit`), so it is noted, not a finding against the script.
4. The real fork's state on 2026-12-15 is `TAGGED` for 6.4.0: the tag v6.4.0 is on `origin/master` and not in `origin/integration`. Expected until the merge-back lands.

## Cleanup

Everything Part A wrote is under `$T`:

```bash
case "$T" in /tmp/e17.*) rm -rf -- "$T" ;; *) echo "refusing: $T" ;; esac
unset T R RS CWD rel
```

For Part B steps 8 to 11, the pull requests, the merge, the tag and the GitHub release are real, permanent state. A tag is never deleted or moved by this skill; a wrong release is repaired by a revert pull request that a person decides.

## Overall result

☐ **PASS**: Part A passes and every Part B step you could run passes, for build v6.4.0 (tag f06c16c61)
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `superclaude --version` output and commit `______`
