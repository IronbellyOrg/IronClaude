<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 2 (sonnet:refactorer) -->
<!-- Merge date: 2026-12-10 -->

# Requirements: the `/sc:release` skill (brief 3 of 4: STAGING to RELEASE, tag, merge-back)

<!-- Source: Base (original, modified) - reading guide added per Change #38 -->
**How to read this.** The nine items of brief section 2 are answered in order by sections 1 to 9 (item 1 in section 1, item 2 in section 2, and so on). Section 10 is the file layout, section 11 the open questions and the handoffs to the other briefs, section 12 what was left out. Role words only: DAILY (the branch daily work lands on), STAGING (holds one release candidate), RELEASE (the branch that gets tagged). No real branch names are typed, except where a line is quoted from the current page or its test (marked "current page"). Every requirement `R-n.n` ends with a `Check:` naming a command, a test or a file. Anything not opened by a source author is marked UNVERIFIED. This is a requirements document, not code. Section 0 holds the one-screen idea, the shared terms and the nine answers.

## 0. The idea in one screen

<!-- Source: Base (original, modified) - one script with two writers replaces "no write script" per Change #1; three PRs per Change #37 -->
The written procedure (`docs/developer-guide/release-procedure.md`, 220 lines, called "the page") and its pinning test (`tests/docs/test_release_procedure.py`, 210 lines) already do most of the job. STAGING makes most of the nine gates redundant, because the exact commit is tested before it reaches RELEASE. So the smallest change is:

1. **Cut, do not port.** G1, G3, G4 stay as cheap read-only checks. G2 moves before the merge and shrinks to one existing check. G5, G7 and G8 are covered by release-testing and CI (their result lines are shown at the go, not judged). G6 is dropped. G9 becomes an information line (section 2.3).
2. **One script, two writers.** `release.sh` (the file `scripts/release.sh` under the skill folder) has the read-only subcommands `state`, `before`, `merged`, `tagged`, `back` and exactly two writers, `merge` and `tag`. A writer takes only `<version>` and `--record <issue>`: no sha, no PR number, no option. The two acts nobody can undo (the merge commit on RELEASE, the tag under the permanent `v*` rule) are where a typed sha is the real exposure, so they are the only two things the script writes. Everything else that writes is a typed, fenced line on the page, pinned by the existing page test. Plainly: the script does not stop a raw banned command typed in a session; only the repository settings and the shape check (R-2.7) do (section 3).
3. **Keep the page's nine H2 headings and 8 contents anchors.** The structure test stays untouched; only the text after "Step N" changes, because the test matches with `startswith`.
4. **Land it in three PRs, each green alone.** PR A is the page plus its test (docs only, usable by hand, rehearsable). PR B is the skill, command, script and registration. PR C is owner settings (squash, rebase and auto-merge off, an optional `fetch-tags` try, the Coder text); it lands before the first real run (R-9.8).

Facts checked in files by the base author (the rest cite the enrichment files or say UNVERIFIED):

- The structure test matches headings with `startswith` and counts 8 anchors and 9 H2s (`tests/docs/test_release_procedure.py:189-210`).
- CI's `Tests` workflow already runs everything G5 lists: pytest (`.github/workflows/test.yml:47`), ruff (`:102`), `make verify-deps` (`:123`), `make verify-sync` (`:131`), `make lint-architecture` (`:135`). The `doctor-check` job runs `superclaude install` then `doctor` (`:185-189`). The aggregate job `Test Summary` needs the other four jobs and runs `if: always()` (`:191-200`). Triggers are `push` and `pull_request` on the two current long-lived branches only (`:4-7`).
- `superclaude --version` prints `__version__` (`src/superclaude/cli/main.py:19`), so the third version place is the same value as the second.
- `protect-master.json` has no `allowed_merge_methods` key and one bypass actor, Repository admin, mode `pull_request` (`.github/rulesets/protect-master.json:8,10-20`). Production repository settings on 10 Dec: squash and rebase ON, auto-merge off (a GET by advocate 3; not rechecked by the merge).
- `WRITE_VERB_RE` flags any skill, command or agent line naming `git add|commit|push|merge|...` or `gh pr|api` (`tests/skills/test_worker_contract.py:2822-2825`); the classification check is at `:4316`. The never-as-worker tuple is at `:978` and the list text at `src/superclaude/core/WORKER-CONTRACT.md:24`.
- Closeout: SKILL.md 127 lines, command 99 lines, command test caps at 100 (`tests/commands/test_closeout_command.py:91`), `settle.sh` 1338 lines.
- State today: `origin/integration` `8ba750f63`, `origin/master` `51f0c9a1`, no STAGING branch (`git ls-remote --heads origin` printed no staging line). Both names are current-page facts.

### Shared terms (defined once, in the requirement named; used with these exact words everywhere)

| Term | Meaning | Defined in |
|---|---|---|
| `release.sh` | The one script. Five read-only subcommands, two writers (`merge`, `tag`). | R-2.9, R-2.10, R-10.2 |
| record | One comment on the record issue, marker line `RELEASE-CANDIDATE-RECORD`, five keys: `version`, `commit`, `decision`, `fixes`, `results`. Written by brief 2, never by this skill. | R-1.2, R-1.3 |
| `find_pr` | How the writers find the release PR themselves (no PR number is ever typed into a writer). | R-1.8 |
| SHAPE | A stateless check of a candidate merge commit against the record commit. | R-2.7 |
| GO line | One comment on the record issue, written after the owner's chat go. | R-4.7 |
| 14 stop codes | `RECORD`, `NO_GO`, `TIP_MOVED`, `NOT_ANCESTOR`, `TAG_EXISTS`, `PREP`, `SETTINGS`, `REVIEW`, `CHECKS`, `PR_SELECT`, `MERGE_SHAPE`, `TAG_PEEL`, `MB_FILES`, `ORIGIN`. | R-4.1 |
| 7 `state` words | `NO_PR`, `PR_OPEN`, `MERGED`, `TAGGED`, `RELEASED`, `BACK_OPEN`, `DONE`. | R-4.6 |

Model labels such as `sonnet:refactorer` in the provenance tags are labels only; no agent had a model set.

### The nine answers in one screen

<!-- Source: Base (original, modified) - answers-first table added per Change #38 -->
| # | Brief item | The answer in one sentence | Section |
|---|---|---|---|
| 1 | Refuse to start | `release.sh before` stops unless the newest record says `go` for a commit equal to the STAGING tip, and the writers also need a GO line for that same commit. | 1 |
| 2 | Steps and G1 to G9 | Release-prep is an ordinary PR into DAILY before promotion; G1, G3, G4 stay, G2 moves before the merge, G5, G7, G8 are release-testing's, G6 is dropped, G9 is an information line. | 2 |
| 3 | Never-do list and enforcement | The list is unchanged; enforcement is, strongest first, repository settings, the two writers, SHAPE and the tag peel, two text scans, and no hook for now. | 3 |
| 4 | Stops and who decides | 14 named stop codes; the owner gives one go after the approval is read; a second person approves the PRs; asks end `DECISION NEEDED:`. | 4 |
| 5 | Evidence | One fixed block of `CHECK name pass key=value` lines, printed to chat first, then posted as one comment on the record issue. | 5 |
| 6 | Abort and rollback | Before the merge: stop. After the merge, before the tag: fix forward by default. After the tag: ship a new patch version. | 6 |
| 7 | Coder | Report only, one fixed line; the four-part bump rule is dropped; the owner edits the Coder monitor text. | 7 |
| 8 | Rehearsal and dry-run | `--check` runs the real read half and writes nothing; no write dry run; rehearse on a name-swapped copy of the scratch repository. | 8 |
| 9 | Docs and tests | The page keeps nine H2 headings and changes only the text after "Step N"; PR A lists the test rows that change; section 9.2 lists what must be registered. | 9 |

Check: section 0 holds no requirement of its own. `grep -c '^## ' merged-output.md` prints 13, and each of sections 1 to 9 has at least one `Check:` line.

## 1. Refusal rule and the exact-commit check

<!-- Source: Base (original, modified) - record cut to five keys, GO line and find_pr added per Changes #2, #7, #8, #37 -->
The record is brief 2's output; its full format is theirs. This brief only fixes what `release` reads from it, so the designs can be compared field by field.

- **R-1.1 Refuse without a go for this exact commit.** The skill makes no write (no PR, merge, tag, push, comment) unless the newest record says `decision: go` and its `commit` equals the current STAGING tip. Check: `release.sh before` prints `CHECK record pass` and `CHECK tip_moved pass`; a stub test feeds a record with `no-go`, a short sha and a different sha, and expects the stop and exit 1 each time.
- **R-1.2 The record is one comment on the record issue, never a tracked file.** Its first line is the marker `RELEASE-CANDIDATE-RECORD`; the newest comment with the marker, by `createdAt`, wins, so a late `no-go` after a `go` refuses. It is passed as `--record <issue>`, which must be an issue (not a PR) in this repository that carries the marker; otherwise stop `RECORD`. It must NOT be a tracked file on STAGING: committing it would create a new commit and void the very sha it names. Brief 2 writes it; this skill never writes or edits it. Check: the command file and SKILL.md name no repo path for the record; `release.sh` reads it with `gh issue view <n> --repo IronbellyOrg/IronClaude --json comments`; stub tests: a `go` then a `no-go` comment stops `RECORD`, and a PR number stops `RECORD`.
- **R-1.3 Five keys only.** `release.sh` reads exactly these keys and ignores the rest (per-test results and the sub-issue list stay brief 2's). A key stays only if a check or the go prompt reads it. Who wrote the record and when come from GitHub (the comment's author and creation time), and the go prompt prints them; they are not keys.

  ```text
  RELEASE-CANDIDATE-RECORD
  version: X.Y.Z
  commit: <40 hex characters>
  decision: go
  fixes: none            (or full 40-hex shas of commits added to STAGING after promotion, one per line)
  results: G5 pass; G7 pass   (free text, one line each for G5 and G7: pass, fail, or waived with the owner's reason; shown, never judged)
  ```

  Flag for the cross-brief compare: the key count was not settled in the debate (the base had six, the QA variant four); brief 2 owns the format and this is only what release needs. Check: `release.sh` stops `RECORD` if a key is missing, `commit` or a `fixes` entry is not 40 hex, there is no marker, or `version` differs from the command's `<version>`.
- **R-1.4 "Exact commit" means three equal values.** (a) The record's `commit`; (b) the fresh tip of STAGING from `git ls-remote origin <STAGING>`; (c) the release PR's `headRefOid` found by `find_pr` (R-1.8). They must be full 40-hex strings, equal as strings, and the PR head must equal the record commit BEFORE the merge, inside `merge` (R-2.9), not only after it. `before` compares (a) and (b) when no PR exists yet (`TIP_MOVED`). The same sha is pinned at the merge with `--match-head-commit <record commit>`, so GitHub itself refuses if STAGING moved in between. Check: a unit test moves a fake STAGING tip and a fake `headRefOid` and expects `TIP_MOVED` each time, with no merge call in the stub log.
- **R-1.5 RELEASE must already be an ancestor of the record commit.** This is today's Step 2 precondition (`release-procedure.md:44-51`, current page) with the roles swapped: `git merge-base --is-ancestor origin/<RELEASE> <record commit>` exits 0. Exit 1 means the previous release was never merged back into DAILY and promoted: stop `NOT_ANCESTOR`. It is run again inside `merge` against a fresh RELEASE tip immediately before the merge, and it runs only in the states the table of R-4.6 names (after the merge the RELEASE tip is the merge commit, which is not an ancestor of the record commit, so a resume would otherwise be refused by its own work). Ask brief 2 to run it ALSO at promotion, or a whole test cycle is wasted before this check fires. Check: the exit code of that command in `release.sh before`; a stub test with an extra RELEASE commit expects `NOT_ANCESTOR`, and a test with `state` `MERGED` expects the check skipped.
- **R-1.6 No change after the go.** The skill commits nothing and edits no file. Its only pushes are the tag push inside the `tag` writer; its only other writes are the typed page lines of section 2.4 and the comments of R-4.7 and R-5.2. Any change to STAGING after the go is a new commit and needs a new record. Check: SKILL.md "Will Not Do" lists commit, branch push and file edit; the skill test (R-3.7) scans SKILL.md and the command and finds no write verb, and finds the push and merge commands in `release.sh` only inside the two writer functions.
- **R-1.7 The record is evidence; the owner's go in chat is the authority.** Anyone who can edit an issue can post a comment. The skill prints the record's author and creation time into the go prompt and the evidence (R-4.3, R-5.1) so a mismatch is visible. An author allowlist for records is not added: which accounts post records is UNVERIFIED. The GO line (R-4.7) is a persisted consistency check, not an authority. Check: the go prompt text in SKILL.md quotes the record's author and time.
- **R-1.8 The writers find the PR themselves (`find_pr`).** `merge` and `tag` take no PR number. `find_pr` runs `gh pr list --repo IronbellyOrg/IronClaude --base <RELEASE> --head <STAGING> --json number,state,isDraft,isCrossRepository,headRefOid,mergeCommit`. `merge` needs exactly one open, non-draft, same-repository PR whose `headRefOid` equals the record commit (`--state open`). `tag` and `state` use `--state merged` and take the one PR whose `headRefOid` equals the record commit and whose `mergeCommit.oid` is set. Anything else, including two PRs for the same pair, stops `PR_SELECT` (the skill stops rather than choosing). The base and head are query filters, so a PR with base DAILY cannot match. Check: stub tests for zero, two, a draft, a cross-repository PR and a base-DAILY PR, each expecting `PR_SELECT`; `gh pr list --help` shows the fields (checked by advocate 2). <!-- Source: Debate round 2.5 / probe INV-006 - merged per Change #2 -->

## 2. Steps in order, verdict on G1 to G9, and where release-prep lands

### 2.1 Where release-prep lands (the question that decides the rest)

<!-- Source: Base (original, modified) - changelog exception added per Change #16 (probe INV-015) -->
- **R-2.1 Release-prep happens BEFORE promotion, as today's ordinary prep PR into DAILY.** Version in two places, changelog cut, release notes, retire data: page Step 2, items 2 to 6 (`release-procedure.md:52-73`, current page), unchanged apart from the cut below. The candidate promoted into STAGING is the prep PR's merge commit, not a later DAILY tip (a later tip carries other PRs whose changelog lines sit under `## [Unreleased]`, and `PREP` fails). Why: the tested commit must already carry the final version, changelog, notes and retire list, because the upgrade test prints the version and installs the retire list. Done after the go, any of them changes the tree and voids R-1.1. Check: `release.sh before` reads all four from `git show <commit>:<path>` (R-2.4) and stops `PREP` if one is missing.
- **R-2.2 If a prep change is needed after promotion, it is an ordinary fix PR into STAGING.** It makes a new commit, so a new test round and a new record. The skill never edits a file to "finish the prep". A fix made on STAGING puts its changelog line under `## [X.Y.Z]`, not under `[Unreleased]` (one sentence on the page; brief 2 owns the fix instructions; `src/superclaude/rules/core/changelog_maintenance.md:59` says to always add to Unreleased, so the exception is written down); `PREP` already passes that shape. A `CHANGELOG.md` conflict in the merge-back PR is then an expected owner step, not a stop. Check: R-1.6; `grep -n '\[X.Y.Z\]' docs/developer-guide/release-procedure.md` finds the page sentence in PR A.
- **R-2.3 Why not "a PR into STAGING before the go" as the normal route.** It adds a second PR path and a second approval for edits that DAILY already reviews well, and it leaves STAGING with a commit DAILY lacks until the merge-back. It is kept only as the repair route of R-2.2. UNVERIFIED: how brief 2 promotes an older DAILY commit while DAILY keeps moving. That is their design; this brief only needs the tree to pass R-2.4. Check: open question Q8 (section 11) records the owner's and brief 2's answer.

### 2.2 The steps, in order

<!-- Source: Base (original) -->
Page steps 1 to 6 keep their numbers. The skill's waves are in the right-hand column.

| Page step | What | Who | Skill wave |
|---|---|---|---|
| 1 Choose the version | Pick `X.Y.Z` by the semver table. The owner decides; the skill only checks it is above the newest `v*` tag and not yet a tag (`PREP`, `TAG_EXISTS`). | owner, before promotion | 1 (check only) |
| 2 Prepare in DAILY | Prep PR (version, changelog, notes, retire data). Its merge command is written down (`--merge --match-head-commit <prep-head-sha>`), which closes finding 3 of issue 826 (`release-procedure.md:73`, current page). | agent with `/sc:pr-submit --monitor 3`, person approves | none, before the skill |
| (release-testing) | Promote, test, record, go. | brief 2 | none |
| 3 Check the candidate | `release.sh state`, then `release.sh before`: the checks of R-2.4. With `--check` the run ends here. | agent | 0 and 1 |
| 4 Merge, tag, publish | Open the release PR STAGING into RELEASE, wait for CI, read the review state, ask for the go, post the GO line, `release.sh merge`, `release.sh tag`, `release.sh tagged`, create the GitHub release, post the evidence. | agent; owner gives the go | 2, 3, 4 |
| 5 Merge RELEASE back into DAILY | Merge-back PR, same pinning. Carries any STAGING fixes to DAILY. | agent; second reviewer approves | 5 |
| 6 Post-release | Print the handoff `/sc:post-release vX.Y.Z`. The skill does not run it. | owner | 6 |

- **R-2.4 `release.sh before` checks, all read-only, all against the record commit, none needing a checkout.** One call prints one line per check, `CHECK <name> pass|fail|stop key=value`, where the name is the stop code in lower case:
  - `origin` (G1): `origin` names `IronbellyOrg/IronClaude` and no remote names `SuperClaude-Org` (same rule as `origin_ok`, `src/superclaude/pr_submit/fsm.py:559`). Stop `ORIGIN`.
  - `record`, `tip_moved`, `not_ancestor`: section 1. Stops `RECORD`, `TIP_MOVED`, `NOT_ANCESTOR`.
  - `tag_exists`: the exact remote ref `refs/tags/vX.Y.Z` is absent (`git ls-remote --refs --tags origin refs/tags/vX.Y.Z` prints nothing); the remote only, never the local list, so a local tag left by a crash cannot block a resume. Runs only in the states the table of R-4.6 names. Stop `TAG_EXISTS`. `v1.4.10` present must not fire for `1.4.1`.
  - `prep` (G3, G4 and the retire data), at the record commit, by `git show <commit>:<path>`: the argument matches `X.Y.Z` and is above the newest `v*` tag (found with `git ls-remote --refs --tags origin 'v*'`, `--refs` drops the `^{}` lines, version sort `sort -V`, last line; an empty list is a stop, never a match-all); `pyproject.toml` has `version = "<version>"` and `src/superclaude/__init__.py` has `__version__ = "<version>"` (two places; `--version` prints `__version__`); in `CHANGELOG.md`, `## [Unreleased]` has no entries and `## [<version>]` exists; `docs/releases/v<version>.md` exists; and `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` names the newest `v*` tag. The failure names which leg failed. The two newest-tag legs run only while no tag `vX.Y.Z` exists (table in R-4.6). Stop `PREP`. No generator run and no `uv run` here: a read-only step must not run candidate code.
  - `settings` (allowlist): `gh api repos/IronbellyOrg/IronClaude --jq '{merge: .allow_merge_commit, squash: .allow_squash_merge, rebase: .allow_rebase_merge, auto: .allow_auto_merge}'`; `squash`, `rebase` and `auto` must each equal `false` and `merge` must equal `true`. Anything else, including null or empty (a read without push access gives null), stops with the value printed. Stop `SETTINGS`.
  - information line, not a stop: the number of open PRs whose base is STAGING (what G9 becomes).
  Say on the page that the retire-data equality test (`tests/cli/test_install_retired_files.py:127-132`) is skipped where tags are absent (`:49-53`; inferred for CI from a bare checkout in `test.yml:17`, no CI log read), and that the prep PR is where hashes are regenerated and checked. Check: a stub-`gh` test and a temporary git repository per check, pass and fail each; a test with `v1.4.10` present and argument `1.4.1` expects `tag_exists` pass. <!-- Source: Debate round 2.5 / probe INV-007, INV-011, INV-021, INV-024 - merged per Changes #9, #17 -->

### 2.3 Verdict on G1 to G9 (history from the enrichment, `history-and-coder-facts.md` section 2)

<!-- Source: Variant 1 (opus:architect), Section 2.4 - verdict table with evidence, merged per Change #15 -->
| Gate | Verdict | Why, and how it ever helped |
|---|---|---|
| G1 fork target | **Stays, as `ORIGIN` in `before`** | Never caught anything, but the failure it prevents (a PR on the upstream, PR 558) is the worst one, and it is one string comparison. The page test already pins `--repo` on every `gh` line. |
| G2 CI on the exact commit | **Moves before the merge; one existing check** | Never failed on a real release; cost 9 to 15 minutes after the merge each time (6.0.0 retro; PRs 1229 and 1248), while the bad merge was already on RELEASE. New form: `CHECKS` (R-2.9) on the exact PR head, before the go and again inside `merge`, plus SHAPE tree equality after the merge (R-2.7). The release PR's base is RELEASE, which `test.yml:6-7` lists today, so it needs no new workflow trigger. A failure now stops before RELEASE changes. |
| G3 version | **Stays, in `PREP`** | Never caught anything, but it is two `git show` greps and nothing else ties the tag to the code. The third place is cut: `superclaude --version` prints `__version__` (`main.py:19`). |
| G4 changelog | **Stays, in `PREP`** | One of only three gates with a catch on record (G4, G5, G7), and the only one that caught it at the cut (v5.0.0, PR 350 put its entry under `[Unreleased]`). STAGING closes the late-PR route, but a fix on STAGING can reopen it, so keep the check. |
| G5 full suite and lint | **Covered by release-testing and CI; one result line shown at the go** | The `Tests` workflow runs pytest, ruff, `make verify-deps`, `make verify-sync`, `make lint-architecture` (`test.yml:47,102,123,131,135`). Local `make test` took about 24 minutes at 6.0.0 for the same commands. It caught one real defect once (6.0.0); the owner accepted it and shipped (enrichment ENR-H:59), so it is not made non-waivable here. The record's `results` line is shown, never judged. |
| G6 build | **Dropped** | Never caught anything. Users install from git and Coder from a sha (`release-procedure.md:22`, current page); nobody consumes a wheel. |
| G7 upgrade path | **Covered by release-testing; one result line shown** | Caught real behaviour at 6.0.0 (with G8 d). It is exactly the throwaway-HOME test brief 2 owns. |
| G8 release-specific | **Covered by release-testing** | Owner-named checks become sub-issues in release-testing; `release` sees only the go. |
| G9 no open PR | **Becomes an information line** | Never caught anything on record. An open PR into STAGING is a pending fix, so the go prompt shows the count (R-4.3) and nothing stops on it. |

- **R-2.5 The skill never re-runs G5, G6, G7 or G8 and never re-judges test results.** Check: SKILL.md and `release.sh` contain none of `make test`, `uv build`, `update.sh`, `doctor` (the source scan of R-3.7).

### 2.4 The exact command lines (page Steps 4 and 5, adapted to the staging model)

<!-- Source: Base (original, modified) - two writers and typed lines per Changes #1, #2, #4, #5, #6, #18 -->
These go on the page (PR A), one per fenced line. The agent types the typed lines from the page and runs the two writers through `release.sh`. Placeholders: `<n>` release PR, `<m>` merge-back PR, `<record-issue>`, `<merge-sha>`, `<head-sha>`.

```bash
# Step 4, open the release PR and wait for CI (typed from the page)
git fetch origin <STAGING> <RELEASE> <DAILY> --tags
gh pr create --repo IronbellyOrg/IronClaude --base <RELEASE> --head <STAGING> --title "chore(release): X.Y.Z" --body-file <body-file>
gh pr checks <n> --repo IronbellyOrg/IronClaude --watch
# Step 4, read the review state, ask the owner for the go, then record the go on the record issue
gh pr view <n> --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateStatus --jq '{reviewDecision, mergeStateStatus}'
gh issue comment <record-issue> --repo IronbellyOrg/IronClaude --body "GO <40-hex record commit> merge,tag,release,merge-back"
# Step 4, the two writers (the only places the merge and the tag are typed by the skill)
scripts/release.sh merge X.Y.Z --record <record-issue>
scripts/release.sh tag X.Y.Z --record <record-issue>
scripts/release.sh tagged X.Y.Z --record <record-issue>
# Step 4, publish the release from the notes at the merge commit
git show <merge-sha>:docs/releases/vX.Y.Z.md > <notes-file>
gh release create vX.Y.Z --verify-tag --repo IronbellyOrg/IronClaude --title "vX.Y.Z - <short description>" --notes-file <notes-file>
# Step 5, merge RELEASE back into DAILY (carries any STAGING fixes)
git fetch origin <RELEASE> <DAILY> --tags
gh pr create --repo IronbellyOrg/IronClaude --base <DAILY> --head <RELEASE> --title "chore(release): merge RELEASE into DAILY after X.Y.Z" --body-file <body-file>
gh pr view <m> --repo IronbellyOrg/IronClaude --json headRefOid --jq .headRefOid
scripts/release.sh back X.Y.Z --record <record-issue>
gh pr checks <m> --repo IronbellyOrg/IronClaude --watch
gh pr view <m> --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateStatus --jq '{reviewDecision, mergeStateStatus}'
gh pr merge <m> --repo IronbellyOrg/IronClaude --merge --match-head-commit <head-sha>
# Step 4 and 5, post the evidence block
gh issue comment <record-issue> --repo IronbellyOrg/IronClaude --body-file <evidence-file>
```

Differences from today's page, each on purpose: base and head are roles; `gh run list` (the post-merge G2 wait) is gone; the merge and the tag are two script calls that take no sha; the notes file is read from `<merge-sha>` because the agent's checkout need not be on the candidate (the old page assumed it was); `git switch --detach` and `make sync-dev` are gone with G5 and G7.

- **R-2.6 Merge-back rule for changed files.** The merge-back PR is RELEASE into DAILY as a merge commit pinned to its head. Its changed files, computed locally with `git diff --name-only origin/<DAILY>...origin/<RELEASE>` after a fetch, must be a subset of the union of the files of the record's `fixes` commits, each read with `git diff --name-only --no-renames <sha>^1 <sha>`; zero files when `fixes` is `none`; an unknown sha errors and stops. The old rule was "0 files, anything else goes to the owner" (`release-procedure.md:184`, current page); with STAGING fixes the diff is no longer always empty, and a fix that already reached DAILY makes the PR smaller, never larger, so "equal to the fixes list" would stop falsely. Why this form: the PR file list is capped at 100 (PR 1248: `changedFiles` 137, 100 listed; the local three-dot diff gave 137, equal to the paginated list); `git show --name-only` on merge commit `8ba750f63` lists 3 files where the first-parent diff lists 214, and with squash and rebase off a fix PR lands as a merge commit. The merge-back is done only if RELEASE is not already an ancestor of DAILY (`DONE`). A conflict on `CHANGELOG.md` is the owner's (R-2.2). Stop `MB_FILES`. Check: `release.sh back` prints `CHECK mb_files pass|fail`; unit tests cover none, equal, subset, extra file, a merge-commit fix, and more than 100 files. <!-- Source: Variant 3 (haiku:qa), R-2.5, with probe INV-009, INV-012 - merged per Change #22 -->
- **R-2.7 SHAPE: the one check of a merge commit, defined once.** SHAPE is a stateless check of a candidate merge commit `M` against the record commit `C`: `M` has exactly two parents (no third); `M^2` equals `C`; `M^1` is an ancestor of `C` (`git merge-base --is-ancestor M^1 C`); the tree of `M` equals the tree of `C`; and `M` is reachable from the RELEASE tip. It needs no stored value: `M^1` is an ancestor of `C` exactly when RELEASE held nothing STAGING lacked, and then the trees are equal (advocate 3 ran it on the real merge `51f0c9a13`: two parents, `M^1` an ancestor of `M^2`, equal trees). A squash or rebase has no `^2`. SHAPE runs in four places: in `merge` after the merge (and again when `merge` finds the act already done, before it prints `already_final`); in `merged`; in `tag` before `git tag`, on every call including a resume; and in `state`. Stop `MERGE_SHAPE`. The RELEASE tip before the merge is printed into the evidence for a person to read (`last_good_pin`, R-7.1), but no check depends on it. Check: stub tests for a one-parent squash, a third parent, `^2` not the record commit, `^1` not an ancestor and unequal trees, each expecting `MERGE_SHAPE`; the capture test of the page keeps its `git rev-parse <merge-sha>^1 <merge-sha>^2` line (`test_release_procedure.py:46`, current page). <!-- Source: Debate round 2.5 / probe INV-001, INV-003, INV-018 - merged per Change #3 -->
- **R-2.8 The tag proof (`tagged`).** `release.sh tagged` passes only if `git ls-remote origin 'refs/tags/vX.Y.Z^{}'` and `git rev-parse vX.Y.Z^{commit}` both print `<merge-sha>` and `git cat-file -t vX.Y.Z` prints `tag`. The `gh release create` line runs only after it (`release-procedure.md:154`, current page). Check: a stub test with a lightweight tag expects the stop `TAG_PEEL`.
- **R-2.9 The `merge` writer, in order.** It takes only `<version>` and `--record <issue>`. (1) Read the record and the newest GO line; stop `RECORD` or `NO_GO` (R-4.7). (2) `git fetch origin`, a fresh `git ls-remote` of the STAGING tip, then `find_pr` (R-1.8, `PR_SELECT`); the STAGING tip, the PR `headRefOid` and the record `commit` must be equal 40-hex strings (`TIP_MOVED`). (3) A fresh RELEASE tip must be an ancestor of the record commit (`NOT_ANCESTOR`), checked immediately before the merge, so the window is seconds. Say plainly that it is not zero, because the pinned merge command pins the head only and has no base pin; SHAPE after the merge detects the rest and the answer is fix forward (R-6.2). (4) Allowlist reads: `settings` as in R-2.4 (`SETTINGS`); `reviewDecision` must equal `APPROVED` and `mergeStateStatus` must equal `CLEAN` (`REVIEW`); `CHECKS` passes only if the aggregate check (today the job named `Test Summary`, `.github/workflows/test.yml:191-200`, which needs the other four jobs and runs `if: always()`) is listed for the exact head with bucket `pass`, where `skipping`, `cancelled`, `fail` and `pending` are not a pass. Anything else, including null or empty, stops with the value printed. The name is one constant in the script and a one-line test asserts `name: Test Summary` exists in `test.yml`, so a rename fails a test and not a release. (5) `gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <record commit>`, with `<n>` from `find_pr`. (6) SHAPE on the merge commit (R-2.7). If the act is already done, print `already_final` after running SHAPE. It posts nothing and never retries a refused merge. Check: stub tests for each stop code named above and for `already_final`; the stub log shows no merge call on any stop. <!-- Source: Variant 3 (haiku:qa), R-1.2 and R-1.3, with probe INV-019, INV-005, INV-007 - merged per Changes #5, #9, #10 -->
- **R-2.10 The `tag` writer, in order.** It takes only `<version>` and `--record <issue>`. (1) Read the newest GO line; its scope must include `tag` (`NO_GO`). (2) Read the remote tag ref only (`git ls-remote --tags origin refs/tags/vX.Y.Z refs/tags/vX.Y.Z^{}`; the exact ref, so `v1.4.10` is not `v1.4.1`); a remote tag is judged in step 5. (3) Find the merge commit two ways: by a first-parent walk of RELEASE (`git rev-list --first-parent --parents`, capped at 200 commits; shortcut: a RELEASE with more than 200 newer commits needs the cap raised) for the commit whose second parent is the record commit, where none or several is `MERGE_SHAPE`; and by `mergeCommit.oid` from `find_pr` (`--state merged`). The two must be equal, else `TAG_PEEL`. (4) Run SHAPE on it (R-2.7), never skipped on a resume. (5) If the remote tag exists and peels to the merge sha, print `already_final`; if it peels elsewhere, stop `TAG_PEEL`. If a local tag `vX.Y.Z` exists with the right peel, push it (step 8); if it peels elsewhere, stop `TAG_PEEL` and tell the owner, who may remove an unpushed local tag by hand (the skill never deletes or moves a tag). (6) Create the annotated tag on the merge sha: `git tag -a vX.Y.Z <merge-sha> -m "Release vX.Y.Z - <short description> (record issue #<n>)"`. (7) Compare `git rev-parse vX.Y.Z^{commit}` with the merge sha. (8) Only then `git push origin vX.Y.Z`. The order is create, compare, push, and the two sources (git and GitHub) must agree before any permanent act. Check: stub tests: a one-parent squash merged by hand then `tag` (the stub log shows no `git tag` call), git sha and GitHub oid differ (no push), a local tag at the wrong commit (stop, no push), a rerun after a crash between create and push (the tag is pushed once). <!-- Source: Variant 3 (haiku:qa), R-6.3, with probe INV-018, INV-021, INV-003 - merged per Change #6 -->
- **R-2.11 What stays typed from the page, and why the release PR is not opened with `/sc:pr-submit`.** Typed and pinned by the existing page test: the release PR open, `gh pr checks --watch`, the review-state read, the GO line comment, the notes and `gh release create --verify-tag`, the merge-back PR open and its pinned merge, the evidence comment. The page also keeps the by-hand form of each writer, so it stays usable without the skill and the owner has a way out of `REVIEW` (R-4.5): the pinned line `gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <reviewed-head-sha>`, and the tag lines in the order create, compare, push. The release PR is opened by a typed `gh pr create`, not by `/sc:pr-submit`, because pr-submit's fix loop pushes to the PR head branch, and that branch is now STAGING, a protected long-lived branch (`release-procedure.md:85`, current page). Check: `test_every_gh_line_names_the_fork` and the extended command tuple (R-9.2) pass; the skill test finds no `/sc:pr-submit` invocation in SKILL.md.
- **R-2.12 Release notes come from the merge commit, in two fenced lines.** `git show <merge-sha>:docs/releases/vX.Y.Z.md > <notes-file>` then the fenced `gh release create vX.Y.Z --verify-tag --repo IronbellyOrg/IronClaude ... --notes-file <notes-file>`, so `test_verify_tag_on_the_release_line` (`tests/docs/test_release_procedure.py:140-147`) still finds a fenced line that starts with `gh release create`. Check: that test passes unchanged.

## 3. Never-do list and its enforcement

<!-- Source: Base (original, modified) - enforcement stack rewritten per Change #20; worker contract kept per Change #21; tests per Change #28 -->
Today nothing blocks these for a person's ordinary session: there is no permission deny list, and `launch-level-guard.sh` governs only sessions a claim script launched and names none of the banned flags (enrichment `codebase-context.md` section 3; not rechecked by the merge). The server still allows squash and rebase in production, and PR 658 was squash-merged by habit and repaired by PR 662. So the answer is layers, strongest first, each named with what it cannot catch. Plainly: the script does not stop a raw banned command typed in a session; only the repository settings and the capture do.

- **R-3.1 The never-do list (unchanged).** The skill, its script and its page never: (1) squash-merge, (2) rebase-merge, (3) use `--admin`, (4) use `--auto`, (5) force-push anything, (6) move a tag, (7) delete a tag, (8) push, fetch from or open anything on the upstream parent, (9) run a `gh` command without `--repo IronbellyOrg/IronClaude` (or `gh api repos/IronbellyOrg/IronClaude`), (10) use `--delete-branch` (STAGING and RELEASE are long-lived), (11) tag any commit but the PR's merge commit, (12) tag before SHAPE has passed. Check: each item is a line in SKILL.md "Will Not Do" and has a row in the table below.
- **R-3.2 The skill files hold no write command; `release.sh` holds two.** SKILL.md and the command name the page's Steps 4 and 5 and say "run the fenced lines one at a time"; the merge and the tag are typed only inside the two writers of `release.sh` (R-2.9, R-2.10). The push and merge commands appear in `release.sh` only inside those two functions. Check: the source scan of R-3.6 and R-3.7.

| Never | Mechanism | What it cannot catch |
|---|---|---|
| 1, 2 squash, rebase | **M-SETTINGS** repository settings `squash` and `rebase` off, read as allowlists (R-3.3). **M-SHAPE** (R-2.7) finds a one-parent merge before the tag. **M-PIN** the page test. | M-SETTINGS: whether an admin bypass skips a settings restriction is UNVERIFIED until the scratch attempt of R-3.3. M-SHAPE detects, it cannot stop the merge; the repair is a revert PR (R-6.2). M-PIN sees text only. |
| 3 `--admin` | **M-PIN** (the skill test bans the word outside a "never" line). The skill has no code path for it. | A person who types it by hand. The owner's bypass role exists on purpose (`protect-master.json:8`); whether the page keeps its owner-only line is open question Q2. |
| 4 `--auto` | **M-SETTINGS**: `auto` must equal `false`. **M-PIN**. | Nothing else. Live value was `false` on 10 Dec. |
| 5 force push | **M-SERVER** `non_fast_forward` on the existing RELEASE and DAILY rulesets (the new STAGING ruleset must carry it, brief 1). **M-SCAN**. | A branch with no ruleset (STAGING until brief 1 lands). |
| 6, 7 tag move or delete | **M-SERVER** `protect-release-tags`: `deletion`, `non_fast_forward`, `update`, no bypass actor (`branch-protection.md:18`). The `tag` writer never deletes or moves. **M-SCAN**. | Creating a WRONG new tag: there is deliberately no creation rule. SHAPE and the two-source peel run before the push; the cure after a bad push is a new patch version (R-6.3). |
| 8 upstream | **M-ORIGIN** (`ORIGIN` in `before`, the same test as `origin_ok`, `fsm.py:559`). **M-PIN**. **M-WORKER** keeps it out of workers. | A hand-typed push to a URL. Only the CLAUDE.md rule and the absence of a second remote stop that. |
| 9 `--repo` | **M-PIN** `test_every_gh_line_names_the_fork` (`test_release_procedure.py:150-153`, current page test), extended to the skill folder and to every `gh` line of `release.sh`. | A `gh` call typed outside the files. |
| 10 `--delete-branch` | **M-PIN** (`_BANNED_MERGE_OPTIONS`, `:52`) and **M-SCAN**. | Typing. The records-branch deletion at PR 634 was exactly a typed flag. STAGING needs a `deletion` rule (brief 1). |
| 11, 12 tag target and order | **M-WRITER**: `tag` takes no sha, runs SHAPE, then create, compare, push (R-2.10); `tagged` (R-2.8). | A hand-typed tag (the v5.0.0 case, a tag two commits after the release PR). |

- **R-3.3 The strongest layer: repository settings, read by the skill, switched off by the owner.** The skill only reads `allow_squash_merge`, `allow_rebase_merge` and `allow_auto_merge` (R-2.4 `settings`, again in `merge`) and never writes a setting. The owner switches them off in PR C. Reason: production has squash and rebase ON today (a GET on 10 Dec), while `origin/integration` has 194 merge commits and 0 single-parent commits since 2026-11-27, so switching them off costs DAILY nothing in practice (ran by advocates 2 and 3). A repository setting has no bypass actor to reason about, the page already reads it (`release-procedure.md:97`, current page), and the scratch repository already has both off with an admin account, so one admin squash-merge attempt there tests that the setting binds an admin (R-8.3). Fallback only if that attempt succeeds: a `["merge"]`-only key in its own ruleset with no bypass actor, plus the hook trigger of R-3.5. Corrections to the earlier proposal: a ruleset key cannot be rehearsed on the scratch repository (rulesets answer HTTP 403 there), and `scripts/apply_org_rulesets.py:123-130` lists `allowed_merge_methods` as a GitHub default and does not write it, so a `["merge"]` value would show as drift if that tool is pointed at this repository (UNVERIFIED whether it is). Check: PR C diff shows the three settings off; `release.sh before` prints `CHECK settings pass`; the admin attempt result is recorded in the rehearsal log (R-8.3).
- **R-3.4 Worker contract.** `/sc:release` joins the never-as-worker list and gets no `--unattended` (WC-9, `WORKER-CONTRACT.md:42`; enrichment section 5). Check: the `test_worker_contract.py` tuple at `:978` and the list text at `:89` are updated and the test passes.
- **R-3.5 A named hook is NOT built now.** A PreToolUse Bash hook that denies the banned flags, `git tag -d|-f` and `git push --force|--delete` would catch typing, but `launch-level-guard.sh` is 977 lines and governs only claimed sessions, so a new hook is new machinery with its own test suite. Trigger to build one: the admin attempt of R-3.3 succeeds, or a typed banned flag is ever seen. Check: section 12 holds this trigger.
- **R-3.6 Two text scans.** (a) The page's fenced-line scan stays (`tests/docs/test_release_procedure.py:55-65`, `:156-174`, current page test). It reads only lines inside backtick fences, so on a `.sh` file it sees zero lines. (b) A second test reads every non-comment line of `release.sh` with the banned tuple extended by `--force`, `--delete`, `tag -d`, `tag -f`, and asserts that only the two writer functions contain a push or a merge command. It is a tripwire only: an option built in a variable escapes it, and what actually holds the tag rules is the server (`protect-release-tags.json`). State that limit in the test's docstring. Check: both tests pass; a planted `--force` in a fixture copy of the script fails (b).
- **R-3.7 The skill's own test file.** `tests/skills/test_release_protocol.py` holds: the raw-line scan of R-3.6(b); a substring check that the merge and push lines in `release.sh` equal the page's fenced lines (about 10 lines); `Test Summary` exists in `test.yml`; every one of the 14 stop codes appears in the script and in a stub test case; the GO stub test (a `go`, then a record for another commit, must refuse); SKILL.md and the command name no write verb (the merge, tag, push, release and PR-create commands), no `make test`, `uv build`, `update.sh` and no `src/superclaude/` path (project rule); SKILL.md at most 127 lines and the command at most 100 lines (as the closeout command test pins, `tests/commands/test_closeout_command.py:91`). Reuses the source-scan idea of `tests/skills/test_closeout_protocol.py` (line UNVERIFIED; the enrichment cites `:1440`). Check: `uv run pytest tests/skills/test_release_protocol.py -v` passes.

## 4. Stops, who decides, how the agent asks

<!-- Source: Base (original, modified) - 14 stop codes per Change #11; go prompt per #13; approval stop per #14; state per #12; GO line per #8; waits per #19 -->
- **R-4.1 Every failed check is a stop, and the agent decides nothing.** The 14 stop codes are `RECORD`, `NO_GO`, `TIP_MOVED`, `NOT_ANCESTOR`, `TAG_EXISTS`, `PREP`, `SETTINGS`, `REVIEW`, `CHECKS`, `PR_SELECT`, `MERGE_SHAPE`, `TAG_PEEL`, `MB_FILES`, `ORIGIN`. A stop ends the run before the next write; the result block is still printed with `status: stopped` (R-5.3). Each code has one failing case that a stub `gh` and a temporary git repository can produce:

| Code | Stops when | The one failing case |
|---|---|---|
| `RECORD` | the newest record is missing, malformed, not `go`, has another `version`, or `--record` is not an issue in this repository | a `go` record followed by a `no-go` record |
| `NO_GO` | the newest GO line is missing, names another commit than the record, or its scope lacks the act | the record changed to commit Y after a GO line for X |
| `TIP_MOVED` | the fresh STAGING tip or the PR's `headRefOid` differs from the record commit | a push to STAGING after the go |
| `NOT_ANCESTOR` | the fresh RELEASE tip is not an ancestor of the record commit; checked in `before` and again just before the merge; runs only in the states the table of R-4.6 names | RELEASE gains a commit while the review is pending |
| `TAG_EXISTS` | the exact remote ref `refs/tags/vX.Y.Z` exists in a state where the table of R-4.6 runs this leg (`NO_PR`, `PR_OPEN`) | a tag left from a rehearsal; and `v1.4.10` present must NOT fire for `1.4.1` |
| `PREP` | a version differs from the argument, `[Unreleased]` is not empty, the notes are missing, the newest `v*` tag is missing from `SOURCE_TAGS`, the argument is not `X.Y.Z` or not above the newest tag, or no tags are listed | `pyproject.toml` says 6.2.0, `__init__.py` says 6.1.0 |
| `SETTINGS` | `squash`, `rebase` or `auto` is not literally `false`, or `merge` is not literally `true` | the live repository today; and a stub returning null |
| `REVIEW` | `reviewDecision` is not `APPROVED` or `mergeStateStatus` is not `CLEAN` | the author cannot approve (PRs 1229 and 1248 merged with no approving review, seed brief fact 10) |
| `CHECKS` | `Test Summary` is not listed for the exact head with bucket `pass` | `no checks reported` seconds after the PR opens; and a listing with only `lint` |
| `PR_SELECT` | not exactly one open, non-draft, same-repository PR from STAGING into RELEASE whose `headRefOid` equals the record commit | two open PRs for the pair, or a draft |
| `MERGE_SHAPE` | SHAPE fails in `merge`, `merged` or `tag`, or no merge commit of the record commit is found on RELEASE first-parent | a one-parent squash merged by hand, then `tag` run: the stub log shows no `git tag` call |
| `TAG_PEEL` | the walked merge sha differs from GitHub's `mergeCommit.oid`, or any existing tag (local or remote) peels elsewhere; no push happens | a stub where the git sha and the GitHub oid differ; a local tag at the wrong commit |
| `MB_FILES` | the merge-back's changed files are not a subset of the files of the `fixes` commits (R-2.6) | a content-carrying merge-back (the PR 1223 pattern) |
| `ORIGIN` | `origin` is not `IronbellyOrg/IronClaude`, or any remote names `SuperClaude-Org` | a second remote pointing at the upstream |

  Check: a unit test per code asserts the result block shows it and that no later command ran (the stub `gh` logs its calls); `test_every_stop_code_has_a_seeded_case` compares this list with the codes used in the script and the stub tests. The first real run is expected to stop at `SETTINGS` and then at `REVIEW` until the owner acts (R-4.5).
- **R-4.2 Who decides: two people, two things.** (a) The owner gives the go for THIS run (R-4.3). (b) A second person, not the PR author, approves the release PR and the merge-back PR in GitHub (the ruleset requires one approving review; the author cannot approve, `release-procedure.md:25`, current page). Nobody else decides anything; a no-go after any stop goes back to the owner, as the page says (`:108`, current page). Check: SKILL.md has a "Who decides" table with exactly these two rows.
- **R-4.3 One go, named scope, asked once, after the approval is read.** Once CI has passed (`gh pr checks --watch`) and the review state has been read, the agent asks in plain chat, ending with a line that starts `DECISION NEEDED:`. The prompt shows: the record commit (`<sha8>`) and the record issue URL; the record's author and creation time; `fixes`; the G5 and G7 `results` lines; the review state; the number of open PRs into STAGING as an information line; and what the go covers. The asked sentence: "Record `<n>` says go for `<sha8>` (by `<login>` at `<time>`); fixes `<list or none>`; results `<G5 line>`, `<G7 line>`; CI passed; `<login>` approved; `<k>` open PRs into STAGING. To proceed reply: go release X.Y.Z, merge the release PR at `<sha8>`, tag vX.Y.Z on its merge commit, push the tag, create the GitHub release, open and merge the merge-back PR." A bare "yes" or "go" does not count, and neither does a message from another agent or the coordinator's own summary (`WORKER-CONTRACT.md:60-62`); a coordinator relay counts only when it quotes the person's words and names this scope. A change of the STAGING tip voids the go. After the go, the agent posts the GO line (R-4.7). There is one go; a second go before the tag would lengthen the untagged window and change nothing, since after the merge only the deterministic SHAPE can change the outcome. Check: SKILL.md pins the sentence; the command test pins "a bare yes does not count".
- **R-4.4 How the agent asks.** `/sc:release` is never-as-worker (R-3.4), so there is no Dispatch and no `ask` command. The only form is the person-started-session one: a plain English message whose last line starts `DECISION NEEDED:` (`WORKER-CONTRACT.md` WC-20). A coordinator that watches relays it as `[ASK-RELAY] <ask id>` within 10 minutes. Never the pop-up question tool (memory: `feedback_no_askuserquestion_tool.md`). Check: the command file says so in one line; the command test greps `DECISION NEEDED:`.
- **R-4.5 A missing approval is a stop, not a loop, and the owner has a way out.** If `reviewDecision` is not `APPROVED` the run ends `REVIEW` with the PR number, the head sha and "needs an approval from someone other than `<author>`". It does NOT poll for hours and never uses `--admin`. The 6.0.0 run waited about 10 hours for one approval (retro, history section 2); a session held open that long is the cost the stop avoids. With no second approver, the owner decides outside the skill: get an approval, or merge by hand with the pinned line (R-2.11) and comment who, when and why, as `branch-protection.md` asks, then run `/sc:release` again; `state` accepts a hand merge only if SHAPE passes (R-2.7). Whether the page keeps its owner-only `--admin` line is an owner question (Q2). Check: the stub-`gh` test returns `REVIEW_REQUIRED` and expects `REVIEW` and no merge call; a test with a hand merge that has one parent expects `MERGE_SHAPE` and no tag.
- **R-4.6 `state` is the first call of every run; re-running resumes and never duplicates.** `release.sh state <version> --record <issue>` prints one of seven words, each read from git or GitHub, never from a file: `NO_PR` (no release PR and no merge commit of the record commit); `PR_OPEN` (an open PR from STAGING into RELEASE whose head equals the record commit); `MERGED` (a merge commit that passes SHAPE, no remote tag); `TAGGED` (the remote tag peels to it, no GitHub release); `RELEASED` (`gh release view` succeeds, no merge-back PR); `BACK_OPEN` (an open PR from RELEASE into DAILY); `DONE` (RELEASE is an ancestor of DAILY). SKILL.md runs the typed line that belongs to the state and no other; it does not rely on a second `gh pr create` or `gh release create` refusing (never run: UNVERIFIED). Without this, an approval wait always kills the run and the rerun would open a second PR or stop on "tag exists". Wave 1 runs `state` then `before` on every run, and a resumed run must not stop on a leg that its own earlier work made false (after `tag` pushes `vX.Y.Z`, "the argument is above the newest tag" is false by construction; after the merge the PR is merged, not open). So the legs of `before` run per state as follows, and this table is the only rule for it:

  | Leg (stop code) | `NO_PR` | `PR_OPEN` | `MERGED` | `TAGGED` | `RELEASED` | `BACK_OPEN` | `DONE` |
  |---|---|---|---|---|---|---|---|
  | `ORIGIN` | run | run | run | run | run | run | run |
  | `RECORD` | run | run | run | run | run | run | run |
  | `NO_GO` (read and show the GO line; a missing line means ask, and the stop is raised by the writer that needs the verb) | skip | run | run | run | run | run | skip |
  | `TIP_MOVED` (again inside `merge`) | run | run | skip | skip | skip | skip | skip |
  | `NOT_ANCESTOR` (again inside `merge`) | run | run | skip | skip | skip | skip | skip |
  | `TAG_EXISTS` | run | run | skip | skip | skip | skip | skip |
  | `PREP` file legs (version in two places, `[Unreleased]` empty, notes file; they read the record commit, which does not change) | run | run | run | run | run | run | run |
  | `PREP` newest-tag legs (argument above the newest tag, `SOURCE_TAGS` names it; only while no tag `vX.Y.Z` exists) | run | run | run | skip | skip | skip | skip |
  | `SETTINGS` | run | run | skip | skip | skip | skip | skip |
  | `PR_SELECT` (exactly one open PR) | skip | run | skip | skip | skip | skip | skip |
  | `REVIEW` | skip | run | skip | skip | skip | skip | skip |
  | `CHECKS` | skip | run | skip | skip | skip | skip | skip |

  After the merge, `tag` and `state` find the merged PR with `find_pr --state merged` (R-1.8), and a merged PR is not read for `mergeStateStatus` or check buckets. STAGING may legitimately move after the merge (a fix for the next release), so `TIP_MOVED` stops being a check then. `SETTINGS` runs in `NO_PR` as well as `PR_OPEN` so that `--check` shows it before any PR exists (R-9.8). Check: seven stub tests, one per word, assert the first command run; for each of the seven words a stub test runs wave 1 (`state` then `before`) and expects no stop; a hand-merge test as in R-4.5. <!-- Source: Debate round 2.5 / probe INV-004 - merged per Change #12; table added in fix cycle 1 for review finding B-1 -->
- **R-4.7 The GO line makes the go durable.** After the owner's go in chat, the agent posts one comment on the record issue, typed from the page: `GO <40-hex commit> merge,tag,release,merge-back` (narrower if the owner narrowed the go), by the signed-in account (read with `gh api user --jq .login`, the one `gh` call that names no repository because it reads the account; the extended fork-flag scan of R-3.1 item 9 must allow that one call by name, an exception the debate did not discuss). `merge` needs the newest GO line (newest `createdAt`) to name the record commit and its scope to include `merge`; `tag` needs `tag`; else stop `NO_GO`. A resumed session whose `state` finds a GO line for the record commit does not ask again; no line, or a different commit, means ask again. It is evidence and a consistency check, not the authority: the owner's chat go is the authority, and an agent that fabricates the line is outside any guard here. It stops accidents (a record that moved after the go, a crash, a stale session). A writer whose act is already done prints `already_final` before any GO is demanded. Not adopted: a `--go <sha>` argument (not durable across a new session, and it breaks the "no sha argument" rule) and an author allowlist for records (which accounts post records is UNVERIFIED; the go prompt prints author and time). Check: the GO stub test of R-3.7; the typed `gh issue comment` line is on the page and invisible to the write-verb audit (R-9.6). <!-- Source: Debate round 2.5 / probe INV-002, INV-005 - merged per Change #8 -->
- **R-4.8 Long waits.** The CI wait is the typed read-only `gh pr checks --watch` line, run in the background and repeated after a cut-off. `merge` reads the checks itself before it merges (`CHECKS`), so a cut-off wait cannot lead to a merge on a half-read result. A long wait for the second reviewer ends the run at `REVIEW`, and the owner starts the same command again; `state` says `PR_OPEN` and the run continues. No poll loop, no timer, no resume file. The merge-back's own `gh pr checks` accepts "no checks reported" on purpose (`release-procedure.md:184`, current page). Check: SKILL.md has one sentence on the background wait and the command test pins "no poll loop".

### 4.1 Edge cases and what covers them

<!-- Source: Variant 3 (haiku:qa), edge-case table, via round 2 advocate 3 section 6 - merged per Change #33 -->
| # | Edge case | Covered by | Not covered |
|---|---|---|---|
| 1 | Wrong-head merge | `merge` pins the record commit and refuses unless the fresh STAGING tip and `headRefOid` equal it (R-1.4) | none |
| 2 | RELEASE moves between PR open and merge | `NOT_ANCESTOR` inside `merge` just before the merge, then SHAPE after (R-2.9) | a window of seconds remains; detected after the merge, before the tag; fix forward |
| 3 | A STAGING fix not yet in DAILY | `MB_FILES` subset rule (R-2.6) | none |
| 4 | Merge-back conflicts on `CHANGELOG.md` | nothing in code | the owner decides (R-2.2); one rehearsal case; no stop code |
| 5 | Tag exists | `TAG_EXISTS` in `before`; `state` reports `TAGGED` only if the peel matches | none |
| 6 | `v1.4.1` against `v1.4.10` | exact `refs/tags/` compare in `before`, `tag` and `state` | post-release's substring fallback is brief 4 (section 11.1) |
| 7 | A prep typo fixed after the go | `TIP_MOVED` | none |
| 8 | No CI on STAGING | the release PR has base RELEASE, so `Tests` runs (`test.yml:3-8`); `CHECKS` stops an empty list | a STAGING trigger is brief 1's (section 11.1) |
| 9 | `no checks reported` | `CHECKS` in `merge` | none |
| 10 | Tag created and pushed in one line | the `tag` writer: create, compare two sources, push (R-2.10) | none |
| 11 | `--delete-branch` with STAGING as head | the writers never pass it; the page scan bans it | STAGING needs a `deletion` rule from brief 1 |
| 12 | Approval voided by a push | `REVIEW` read inside `merge` | none |
| 13 | Go given, then the tip moves | `TIP_MOVED` inside `merge`; the go prompt names the sha | none |
| 14 | `Closes #N` in the release PR | not this skill (closeout settles issues) | not applicable |
| 15 | Two sessions at once | the writers read before they write and end `already_final`; `find_pr` stops on two PRs for the pair (`PR_SELECT`) | no lock (left out, section 12) |

Three honest gaps remain: RELEASE moving is detect-only after the merge (row 2); a merge-back conflict on `CHANGELOG.md` is the owner's (row 4); and every typed line (PR open, `gh release create`, the merge-back merge, the comments) is covered by the page test and not by code. None is permanent: the first two happen before the tag, and the typed lines are recoverable or server-pinned (`--match-head-commit`, `--verify-tag`, `release-procedure.md:156`, current page). Check: each row with a code has a stub test (R-4.1); the three gaps are named in SKILL.md's "What this does not catch".

## 5. Evidence record

<!-- Source: Base (original, modified) - evidence moved to the record issue per Change #23 (S-004 unanimous, V3 and V1) -->
- **R-5.1 One fixed block, filled only from script output.** `templates/result.md` is a stub the agent copies and fills; every key stays and none is added (closeout's rule, `sc-closeout-protocol/templates/result.md`). It is built from the `CHECK <name> pass key=value` lines `release.sh` prints, pasted under one template; there is no facts file. Each value is copied from a `release.sh` line or a typed line's output, never typed from memory:

  ```yaml
  release_result:
    status: complete | partial | stopped | checked   # checked = the --check run
    stop: null                     # or one of the 14 codes of R-4.1
    version: X.Y.Z
    record: {issue: N, commit: <40 hex>, author: <login>, created_at: <time>}
    go_line: {commit: <40 hex>, scope: "merge,tag,release,merge-back", at: <time>}
    staging_tip: <40 hex>
    checks: {origin: pass, record: pass, tip_moved: pass, not_ancestor: pass, tag_exists: pass, prep: pass, settings: pass, review: pass, checks: pass}
    release_pr: {number: N, head: <40 hex>}
    last_good_pin: <40 hex>        # the RELEASE tip before the merge, printed for a person
    merge_commit: <40 hex>
    parents: [<40 hex>, <40 hex>]  # a third parent prints nothing
    shape: pass
    tag: {name: vX.Y.Z, kind: tag, peel: <40 hex>}
    release_url: https://github.com/IronbellyOrg/IronClaude/releases/tag/vX.Y.Z
    merge_back: {pr: M, files: k, allowed: j, state: merged | already | open | stopped}
    coder: "<one fixed sentence, R-7.1>"
    next: "/sc:post-release vX.Y.Z"
  ```

  Check: a test parses the template and asserts the key set equals the list above, and that SKILL.md's wave text names no key the template lacks.
- **R-5.2 Printed to chat first; posted as one comment on the record issue, best effort.** Not a repository file (a file would need a commit and a PR after the tag, and `.dev/` is not where a reviewer looks), and not a comment on the release PR (a stop before a PR exists has nowhere to write). The chat print comes first, also after a stop, so a stop caused by an unreadable record issue (permission, 404, a mistyped number) loses nothing; the comment is `gh issue comment <record-issue> --repo IronbellyOrg/IronClaude --body-file <evidence-file>`. The annotated tag message ends with `(record issue #<n>)`, so a person can go from `git show vX.Y.Z` to the evidence. A stop after the merge also posts the block (status `stopped`). Check: the stub-`gh` test asserts the comment call after `tagged` passes and after a `MERGE_SHAPE` stop, and none after a `RECORD` stop whose issue cannot be read.
- **R-5.3 The block is printed last, also after a stop.** Same rule as closeout (`sc-closeout-protocol/SKILL.md:72`): it is the only final output, with `status: stopped` and `stop:` filled. Check: the command test greps "printed last".
- **R-5.4 How a person reads it.** `gh issue view <record-issue> --repo IronbellyOrg/IronClaude --comments`, or open the issue page. The first line is `release_result:` and `status:`; every later step has its sha, so each of "reviewed head" (`release_pr.head`), "release branch tip" (`last_good_pin`), "merge parents" and "tree equality" (`shape`) is one line to compare with `git log --graph` (the four things brief 3 section 2 item 5 asks for). Check: the page's Step 4 ends with that command.

## 6. Abort and rollback

<!-- Source: Base (original, modified) - R-6.2 rewritten to fix forward by default per Change #24 (V3 P1 to P4, V1 R-6.3); R-6.1, R-6.3 to R-6.5 base -->
One fact makes this section short: an untagged merge commit on RELEASE is a normal state today. Six promotions since `v6.1.0` have no tag (PRs 854, 856, 876, 911, 1229, 1248; history section 2). So after the merge the cure for almost every problem is "do not tag, fix forward", not "undo". The answer to open question Q1 may end that habit (section 11).

- **R-6.1 Before the merge: abort is a stop, nothing to undo.** RELEASE, DAILY and STAGING are unchanged. The release PR may stay open or be closed with `gh pr close <n> --repo IronbellyOrg/IronClaude --comment "<reason>"` (never `--delete-branch`). The fix is an ordinary PR into STAGING; that makes a new head, which dismisses earlier approvals (`dismiss_stale_reviews_on_push`, `protect-master.json:16`), needs a new record and a rerun. The same open PR is reused: its head is STAGING, so it follows the new tip. Check: the `PR_OPEN` state test (R-4.6).
- **R-6.2 After the merge, before the tag: fix forward by default.** Two cases, both decided by a person.
  - **Wrong shape** (`MERGE_SHAPE`: no second parent, a third parent, `^1` not an ancestor of the record commit, trees differ): do not tag. Fix forward: no tag, a fix PR into STAGING, a new record, a new release PR. The new run starts only after the merge-back has carried the bad merge to DAILY and a promotion has put it into STAGING; otherwise `NOT_ANCESTOR` refuses it. State that sequence in the page. A revert (`git revert -m 1 <merge-sha>` as a PR into RELEASE) is the owner's separate decision, never automatic, with two warnings: merging RELEASE back into DAILY then applies the revert to DAILY, and a reverted merge blocks the next merge of the same commits until the revert is itself reverted. One exception needs a revert: a one-parent squash that got through (PR 658, repaired by PR 662). The skill prepares none of this: it prints the evidence block, names the bad `<merge-sha>` and stops.
  - **Right shape, but no tag wanted** (a late finding, or the owner decides not to ship): do nothing to RELEASE. The commit stays untagged, like the six above. Do the merge-back anyway: if DAILY lacks the merge commit, the next release stops at `NOT_ANCESTOR`. The owner says "no tag, merge-back only" in chat; the agent runs page Step 5 and the result is `partial`. The person does not merge the Coder bump PR that pins it (section 7).
  Check: both rows are on the page in the "If something goes wrong" table (R-9.3); the test pins the words "revert" and "untagged" (R-9.2 f), and the fix-forward sequence is a page sentence checked in the PR A review.
- **R-6.3 After the tag: ship a new patch version.** Tags cannot be moved or deleted by anyone (`protect-release-tags`: `deletion`, `non_fast_forward`, `update`, no bypass actor; `branch-protection.md:18`). A defect found later is a new fix PR into STAGING, a new test round, a new record, `vX.Y.(Z+1)`. A wrong release body is fixed by the owner by hand with `gh release edit vX.Y.Z --repo IronbellyOrg/IronClaude --notes-file <file>`; that edits text, not the tag, and is not part of the skill. A tag on the wrong commit stays; the next patch supersedes it and the owner tells `/sc:post-release` which tag to use. The ruleset break-glass route is out of scope. Check: the page row "after the tag" names `new patch version` and "never move or delete".
- **R-6.4 Rollback of the merge-back.** The merge-back PR is a merge commit pinned to its head; if it was merged with the wrong content, a revert PR into DAILY is an ordinary person-led PR, never forced. The next release's `NOT_ANCESTOR` check (R-1.5) shows whether DAILY holds RELEASE. Check: the ancestry line in Step 3.
- **R-6.5 Coder bump PR for a bad commit.** `release` does nothing in the Coder repo (section 7). The person who owns Coder closes the open bump PR for the bad commit unmerged; the monitor never closes older bump PRs and opens a new one for the next RELEASE commit (history section 3). If the bump already merged, the next bump PR (to the fixed or reverted commit) is the rollback. The page row says so in one sentence. Check: the page contains "bump PR"; the result block's `coder` key carries the fixed sentence.

## 7. Coder

<!-- Source: Base (original, modified) - one fixed line with two values and last_good_pin per Change #25 (R2-A3 C-012 sentence; V1 U-007) -->
- **R-7.1 Decision: `release` only reports, and makes no call to the Coder repo.** The `coder` key of the result block holds one fixed line with two values: `Coder: the bump for this release pins <merge-sha> (tag vX.Y.Z); this skill reports it and does not touch or judge the Coder bump PR.` The block also prints the RELEASE tip before the merge (`last_good_pin`, R-5.1), so a person who must pin back knows the sha. Reasons, smallest first: (1) every `gh` line names `--repo IronbellyOrg/IronClaude` (R-3.1 item 9); one Coder read would need an exception in the rule, the test and the script. (2) The monitor, the PR and the merge belong to the Coder repo, which takes no rulesets on its plan (HTTP 403, history section 3), so nothing the skill does there can be enforced. (3) The bump PR does not exist yet when the skill finishes: the monitor is a 06:00 UTC cron (a manual run opened PR 601 32 minutes after the IronClaude merge, history section 3). Check: a test asserts the template holds the sentence, and that nothing under the skill folder contains `IronbellyOrg/Coder`.
- **R-7.2 The earlier four-part bump rule is dropped; one line and one owner handoff replace it.** The rule (G2 green on the merge commit, tested tree equals bumped tree, the record says PASS, a person re-ran the bump PR's CI and it passed) was a recommendation of the 8 Dec brainstorm and was never written into any IronClaude document (history section 3). Under STAGING its first three parts are already true by construction (CI is green on the PR head before the merge, `shape: pass` records tree equality, and R-1.1 refuses to merge without the record), and the fourth is not enforceable: replayed on Coder PR 601 it would have said hold (contract check red after two person re-runs), and the PR was merged 81 minutes later with the cause UNVERIFIED. A rule nobody can enforce does not need four parts. **The one Coder-repo item for the owner, never done by this skill:** in the Coder monitor's PR text (`.github/workflows/ironclaude-upstream-monitor.yml`, about line 335, read by the history gatherer, not by the merge) change "reviewers should require the AIDev02 contract build to pass before merging" to "do not merge while the AIDev02 contract build is red or has not been re-run by a person". Also keep the dependency note: a bot-opened PR's first CI attempt is `action_required` with zero jobs until a person re-runs it, and the Coder follows untagged promotions by design. Check: no file under the skill folder holds a four-part rule (`grep -rn 'tested tree' src/superclaude/skills/sc-release-protocol` prints nothing); the monitor-text edit is listed as open question Q5 and is the owner's.
- **R-7.3 Dependency, not work.** The Coder monitor (Coder repo, `.github/workflows/ironclaude-upstream-monitor.yml:41`, read by the history gatherer, not by the merge) types the RELEASE branch name into a `gh api` call; a rename needs a Coder workflow edit (brief 1's inventory). Check: none here; listed in R-9.9.

## 8. Rehearsal and dry-run

<!-- Source: Base (original, modified) - cycles replaced per Change #26 (V3 seeded failures, debate C-013) -->
- **R-8.1 Dry-run: yes, but only as `--check`, which is free.** `/sc:release <version> --record <n> --check` runs the real read half (`release.sh state` and `release.sh before`), writes nothing, and prints the result block with `status: checked`. Cost: one `if` in SKILL.md and one flag in the command file. It is useful three ways: the owner can run it a day early on the real repository (everything up to the merge, safely), the rehearsal uses it, and it answers "would a go be accepted now". There is no write dry run: a `--dry-run` that prints "would merge" is a second code path and proves nothing about the merge, and a placeholder sha proves nothing either. Check: a stub test runs `--check` and asserts zero write calls (no PR-create, merge, comment, tag or push call in the stub log).
- **R-8.2 Rehearse on a name-swapped copy of the scratch repository that already exists.** `clayphi/ironclaude-release-rehearsal-826` (private; branches `integration`, `master` and probes; merge commit only; workflow `Tests` on `master` only; no rulesets, HTTP 403; history section 1, read on 10 Dec, not rechecked by the merge). Add what the staging model needs and nothing else: (a) a third long-lived branch for STAGING and a stub identity file naming the three; (b) the `Tests` triggers widened to all three, then one push to register the workflow (finding 2 of issue 826: a new repository may start no first runs); (c) a stub record issue with a record comment and a GO line; (d) a seeded fix on STAGING that must flow back; (e) the same helper 826 used, which swaps the fork name for the scratch name in a COPY of the page lines and of `release.sh`, and refuses any command naming the real repository. There is no repository switch inside the production script. Use a non-`v` tag name or a scratch with no tag ruleset, because real `v*` tags are permanent. Known findings from issue 826 to reuse: `gh pr checks` seconds after opening can print `no checks reported`; the release-prep PR merge line is still not written down (`release-procedure.md:73`, current page; PR A closes it). Check: the rehearsal log lists, for each cycle, the command run, the output line and PASS or FAIL.
- **R-8.3 Two layers, then seven live cycles.** Layer 1: stub-`gh` and temporary-git-repository tests for every read-only stop code (runs in `make test`, no GitHub; real git for parents, trees and ancestry). Layer 2: live cycles for the two writers, the merge-back and one admin squash-merge attempt, each with one new fact:

  | # | Run | Proves |
  |---|---|---|
  | 1 | Happy path, with one fix made on STAGING after the candidate arrived | Steps 3 to 5 in the new order; the merge-back carries only `fixes` files (R-2.6); the fix reaches DAILY |
  | 2 | No run is no-go: remove the workflow trigger, then restore it | `CHECKS`; no merge |
  | 3 | Refusal: a wrong record (`no-go`, short sha); then a push to STAGING after the go | `RECORD`, `TIP_MOVED`; no write |
  | 4 | RELEASE moves after the go (a direct commit on the scratch RELEASE) | `NOT_ANCESTOR` or, inside the window, `MERGE_SHAPE`; no tag |
  | 5 | A one-parent squash made by hand (squash enabled in the scratch settings for this cycle only), then `tag` | `MERGE_SHAPE`; no tag made (the PR 658 case) |
  | 6 | A content-carrying merge-back | `MB_FILES` |
  | 7 | Resume from each of the seven `state` words (kill the session after each act, rerun); wave 1 (`state` then `before`) must pass in each (R-4.6 check) | no second PR, no second tag, no second release, no false stop |

  The admin squash-merge attempt (settings already off, account is admin there) tests that R-3.3 binds an admin. Check: each cycle's evidence block is saved under `.dev/` in the worktree and compared by hand with the expected `stop:` value; cycle 5 is the reason the rehearsal is worth running.
- **R-8.4 What a private scratch repository cannot prove, and the way to prove it.** Rulesets (the one-review rule, the tag lock) answer 403 on a private free repository, and a ruleset key cannot be rehearsed there at all. The 403 message says making the repository public enables them; UNVERIFIED that it works. The scratch repository holds no IronClaude code (issue 826), so going public exposes stub text only; recommendation in Q9. If it stays private, those rules are proved only by the first real release, which the owner watches after a `--check` run the day before. Check: SKILL.md "What this does not catch" names the one-review rule and the tag lock as unrehearsed.

## 9. Docs, test, registration and sizes

### 9.1 The page: same nine H2 headings, new text after "Step N"

<!-- Source: Base (original, modified) - test rows, notes lines and role words per Changes #27 and #18 (probe INV-022) -->
- **R-9.1 New structure of `docs/developer-guide/release-procedure.md`.** Keep exactly 9 H2 headings and 8 contents anchors. Only the title text after the step number changes, because the test matches with `startswith` (`test_release_procedure.py:197-210`, current page test). The anchors are what `_slug` makes of the headings (lowercase, punctuation dropped, spaces to hyphens). Role words are used until brief 1 names the branches, and the page says STAGING does not exist yet. The page ends near 200 lines (today 220).

  | # | H2 heading | Anchor in Contents | Content |
  |---|---|---|---|
  | 0 | Contents | | 8 links |
  | 1 | What a release is here | `what-a-release-is-here` | three long-lived branches by role; one approving review; merge commit only; fork flag on every `gh` line; who decides (R-4.2) |
  | 2 | Step 1: Choose the version | `step-1-choose-the-version` | unchanged table, plus "done before promotion" |
  | 3 | Step 2: Prepare the release in DAILY | `step-2-prepare-the-release-in-daily` | old items 2 to 6 (version in two places, changelog cut, notes, retire data, prep PR) and, new, the prep PR's merge command and review read; the candidate is its merge commit; the changelog sentence of R-2.2 |
  | 4 | Step 3: Check the candidate | `step-3-check-the-candidate` | the record (R-1.3), the ancestry command, the checks of R-2.4 with a "was" column naming the old G number |
  | 5 | Step 4: Merge, tag and publish | `step-4-merge-tag-and-publish` | the lines of 2.4 for Step 4, the by-hand forms of the writers (R-2.11), the "If something goes wrong" table (R-9.3) |
  | 6 | Step 5: Merge RELEASE back into DAILY | `step-5-merge-release-back-into-daily` | the lines of 2.4 for Step 5, with R-2.6 |
  | 7 | Step 6: Post-release follow-through | `step-6-post-release-follow-through` | unchanged apart from role names |
  | 8 | Sources | `sources` | the G1-G9 row now says "history of the checks" |

  Removed from the page: the detached-checkout item, `make sync-dev`, the G5 to G8 rows, the G7 notes, the post-merge G2 wait text. Check: the unchanged `test_contents_links_resolve` passes.
- **R-9.2 Edits to `tests/docs/test_release_procedure.py`, listed in full (PR A lists them in its description).** (a) `_REQUIRED_COMMANDS` (`:19-50`): role placeholders in the rows that name `integration` or `master` (the `--base`, `--head`, `--branch`, `origin/master` and `origin/integration` tuples at `:20,21,22,30-31,35,40,41,44,129`); delete the rows `git switch --detach <reviewed-head-sha>` and the two-line `gh run list ... --commit <merge-sha>` row; add `gh pr merge <p> --repo IronbellyOrg/IronClaude --merge --match-head-commit <prep-head-sha>`, `git show <merge-sha>:docs/releases/vX.Y.Z.md > <notes-file>`, the GO line `gh issue comment <record-issue> --repo IronbellyOrg/IronClaude --body "GO ..."` and `gh issue comment <record-issue> --repo IronbellyOrg/IronClaude --body-file <evidence-file>`. (b) `test_merge_steps_read_the_review_state_before_the_merge` (`:108-120`): parameters become `("Step 2","<p>")`, `("Step 4","<n>")`, `("Step 5","<m>")`. (c) `test_step2_has_its_own_commands` (`:123-129`) becomes `test_step3_has_its_own_commands`: Step 3's fenced lines hold the ancestry line `git merge-base --is-ancestor origin/<RELEASE> origin/<STAGING>`, and no fenced line on the page is `make sync-dev`. (d) `test_step2_warns_that_checks_may_not_be_registered_yet` (`:132-137`) reads `_section("Step 4")`; both asserted strings stay. (e) `test_removed_text_is_gone` (`:177-186`) gains `git switch --detach`, `./update.sh`, `uv build`, `--workflow Tests --event push`. (f) One new test, `test_page_has_the_go_wrong_table`, asserts Step 4 contains "untagged", "revert", "new patch version" and "bump PR". Untouched: `test_verify_tag_on_the_release_line` (it still finds the fenced `gh release create` line, R-2.12), `test_every_gh_line_names_the_fork`, `test_banned_merge_options`, `test_contents_links_resolve` and the heading list. The page keeps its owner-only `--admin` prose line (it contains "release owner", `:169-170`), so that test needs no change; the skill's own test bans the word (R-3.7). Check: `uv run pytest tests/docs/test_release_procedure.py -v` passes in PR A.
- **R-9.3 "If something goes wrong" table on the page, 5 rows.** Before the merge; after the merge, wrong shape; after the merge, no tag wanted ("untagged is a normal state"); after the tag ("new patch version, never move or delete"); the Coder bump PR (R-6.5). Check: the new test of R-9.2 (f).
- **R-9.4 Other docs.** Edit only the two that describe the model: `CLAUDE.md:135` (today "a person merges integration to master by PR (merge commit), tags it, merges master back by PR"; new: DAILY to STAGING to RELEASE, an agent runs the steps and a person decides) and `CONTRIBUTING.md:74`. Re-read, no edit unless they restate the model: `docs/developer-guide/documentation-index.md:32,48,104,170`, `docs/developer-guide/README.md:58`, `git-standards-protocols.md:595`, `branch-protection.md` (brief 1 owns the staging ruleset text). Brief 4 owns `post-release.md:3,15` and `sc-post-release-protocol/SKILL.md:41` ("the release gate tags the version", opened by the merge). Check: `grep -rn 'release-procedure' docs CLAUDE.md CONTRIBUTING.md` before and after; no link breaks.

### 9.2 What must be registered for a new command and a new skill

<!-- Source: Base (original, modified) - registration list kept, write-verb audit cost corrected per Changes #29 and #30 -->
- **R-9.5 The list** (enrichment `codebase-context.md` section 2; items marked "checked" were opened by the base author or confirmed by the merge):
  1. `src/superclaude/commands/release.md` (new, about 95 lines; the command test caps at 100, as closeout's does, `tests/commands/test_closeout_command.py:91`, checked).
  2. `src/superclaude/skills/sc-release-protocol/` (section 10).
  3. `src/superclaude/core/HOW-WE-WORK.md`: one row in the "Other commands" table (closeout's is line 297, checked) and one in the lifecycle table beside post-release (`:352-353`, checked); the row must say it is not `/sc:release-split` (`:71,236,352`, checked; that command already exists and is a different job). Then the byte copy to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
  4. `src/superclaude/core/WORKER-CONTRACT.md:24` (never-as-worker list, checked), the same list in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:982` (checked, the developer-guide mirror), `tests/skills/test_worker_contract.py` list text `:89` and tuple `:978-989` (checked).
  5. `tests/core/test_how_we_work_routing_table.py:28` `_OTHER_COMMANDS` add `sc:release` (path confirmed by the merge); `tests/recommend/test_routing_refresh.py:37` `_POST_REFRESH_ADDITIONS` add `release` (path confirmed by the merge).
  6. New tests: `tests/commands/test_release_command.py`, `tests/skills/test_release_protocol.py`.
  7. `docs/user-guide/commands.md`, `CHANGELOG.md` under `## [Unreleased]` (UNVERIFIED line numbers).
  8. `make sync-dev`, then `make verify-sync`. The plugin mirror is optional and not built: sweep, post-release, issue and pr-submit have none (enrichment section 2), and a mirror adds a byte-parity test for no user.
  Check: `make verify-sync` and `uv run pytest tests/core tests/recommend tests/skills/test_worker_contract.py tests/commands/test_release_command.py tests/skills/test_release_protocol.py tests/docs -q` pass.
- **R-9.6 Write-verb audit: the real cost.** `test_every_write_verb_hit_is_classified` (`test_worker_contract.py:4316`) keys one row of `WRITE_VERB_CLASSIFICATION` per distinct matching line in every file under skills, commands and agents, prose included (`:2814-2825`, `:2879-2886`), and a stale row fails (`:4320-4325`). Closeout's two scripts carry 15 rows (`:4236-4312`). The earlier "about two rows" was the difference against the no-script option, not the cost. Expect 10 to 25 rows for PR B (UNVERIFIED until the script exists); PR B lists them, each classified `read-only` or `never-worker` with the reason "release is never-as-worker; read only". `git tag`, `gh release` and `gh issue comment` lines are invisible to the audit (`:2822-2825`), so the typed comments cost no row. Check: the audit test and the stale-entry test pass in PR B.

### 9.3 Sizes and the order of work

<!-- Source: Base (original, modified) - sizes and PR C contents per Change #31 -->
- **R-9.7 Size ceilings.** SKILL.md at most 120 lines (ceiling 127). The command file at most 100 (target 95). `scripts/release.sh`: one file, about 300 to 380 lines (estimates of the advocates, UNVERIFIED until it is written), against closeout's scripts at 1575 lines in all (`settle.sh` is 1338 of them). Two templates (`go-prompt.md`, `result.md`), about 30 lines each. Tests: about 200 lines for the skill, about 60 for the command. Check: `wc -l` in the skill test.
- **R-9.8 Lowest-risk order: three small PRs, each green alone.** The base's earlier two-PR plan is replaced: it is three.
  - **PR A, page and test (docs only).** Rewrite the page by R-9.1 and the test by R-9.2; the description lists the test rows that change. Nothing installs; a person or agent can follow the page by hand at once, and the rehearsal (R-8.3) can run against the page before any skill exists. Rollback: revert one commit. Needs from brief 1 only the role words.
  - **PR B, the skill.** Command, SKILL.md, `release.sh`, templates, tests, registration (R-9.5), and one page sentence: "An agent runs these steps with `/sc:release`". Rollback: delete the skill; the page still works. Needs the record shape from brief 2 (R-1.3) and the identity-file reader from brief 1; until it lands `release.sh` reads three environment variables, removed when it does (UNVERIFIED how brief 1 delivers names to scripts).
  - **PR C, owner settings (admin).** Turn `allow_squash_merge`, `allow_rebase_merge` and `allow_auto_merge` off (R-3.3); try `fetch-tags: true` on the `test` job checkout (one ordinary PR first; only `tests/cli/test_install_retired_files.py` uses `requires_tag`, so it switches on one file's tag tests); the Coder monitor text of R-7.2 (in the Coder repository, the owner's). PR C lands before the first real run, because `SETTINGS` stops until it does; `--check` shows that stop and nobody is surprised.
  Each repository PR is a normal PR into DAILY by `/sc:pr-submit --monitor 3`. Check: each PR's description names its rollback.
- **R-9.9 Dependencies the skill cannot fix.** (1) `test.yml` and the two path-filtered workflows list only the two current long-lived branches (`:4-7`); the release PR's base is RELEASE, which is listed, so this design needs no trigger change, but brief 2's STAGING PRs run no CI until brief 1 adds STAGING. (2) The Coder monitor types the RELEASE name (R-7.3). (3) `/sc:post-release` assumes "the release gate tags the version" (`post-release.md:3,15`; brief 4). Check: each is a row in section 11.1.

## 10. File layout, command, flags, modelled skills

<!-- Source: Base (original, modified) - file list replaced per Change #32 (R2-A1 and R2-A2 file lists) -->
- **R-10.1 Command and flags.** `/sc:release <version> --record <issue> [--check]`.
  - `<version>`: `X.Y.Z`, no `v` (the tag is `v` plus this). A bad value prints usage only, before the skill starts, and no result block (closeout's rule).
  - `--record <issue>`: the number or URL of the release-testing record issue on the fork. Required, because without a record there is nothing to start from (R-1.1).
  - `--check`: waves 0 and 1 only (R-8.1).
  - No `--unattended` (R-3.4), no `--repo` (the fork is fixed), no `--no-tag`, no `--dry-run`, no `--yes`. The name is `release` and no `/sc:release` exists today; `/sc:release-split` is a different command, so the HOW-WE-WORK row says "not the release-split assessment". Check: the command test pins the argument hint and that the usage block has exactly these three tokens.
- **R-10.2 File layout.** Command `src/superclaude/commands/release.md`; skill directory `src/superclaude/skills/sc-release-protocol/`:

  | File | Lines | What it does |
  |---|---|---|
  | `SKILL.md` | at most 120 | Waves 0 to 6, who decides, the go sentence, the 14 stop codes, Will Do and Will Not Do, "What this does not catch". Frontmatter `allowed-tools: Read, Write, Bash`. Names `<skill base>` once with both the installed path (`~/.claude/skills/sc-release-protocol/`) and the project path on one line (the dual-surface rule). |
  | `scripts/release.sh` | about 300 to 380 | The read-only `state`, `before`, `merged`, `tagged`, `back` and the two writers `merge` and `tag`. Each prints `CHECK <name> pass\|fail\|stop key=value` lines and exits 1 on any `fail`. Roles come from the identity file (brief 1). The push and merge commands appear only inside the two writers. |
  | `templates/go-prompt.md` | about 20 | The go sentence of R-4.3. |
  | `templates/result.md` | about 30 | The fixed block of R-5.1, copied then filled. |
  | command `commands/release.md` | about 95 | Frontmatter, usage, argument validation, "Activation: invoke skill `sc:release-protocol` first" (blocking), boundaries, result block. |

  Four files in the skill folder against closeout's 13, one script against its two. No `refs/` folder, no second script, no facts file, no banned-options file: the wave text fits in SKILL.md because the typed commands live on the page. The PR bodies are short texts the page describes (version, record issue link, commit). Check: a `find` count in the skill test (at most 4 files).
- **R-10.3 The waves, as SKILL.md will state them.** 0 intake (arguments, `gh auth status`, `jq`, `origin`); 1 `state`, then `before` (stop here at `--check`); 2 open the release PR (page lines), wait for CI, read the review state, ask for the go (R-4.3), post the GO line (R-4.7); 3 `merge`; 4 `tag`, `tagged`, then `gh release create` (page line), then the evidence comment; 5 the merge-back (page lines) with `back` before its merge; 6 print the result block and the handoff `/sc:post-release vX.Y.Z`. The skill writes at most two local files, in a private temp directory outside the checkout: the filled result block and the PR body. Check: the skill test greps the seven wave headings in order.
- **R-10.4 Models, and what is NOT copied.**
  - **`sc-closeout-protocol`** (127 lines): the truth-check script before any write, the fixed result block printed last also after a stop, the STOP-code table, the "Will Not Do" list, the command capped at 100 lines, and scripts that read before they write, here for the two permanent acts only. NOT copied: scripts for every write (the others are typed lines pinned by the page test) and closeout's extras (13 files, `settle.sh` at 1338 lines).
  - **`sc-post-release-protocol`** (354 lines, no scripts): the next link in the chain. It takes the tag in `vX.Y.Z` form and re-derives everything from it (`post-release.md:13-30` for the input section; enrichment section 5 for the rest, not rechecked), so the handoff is one token. Its Wave 0 STOP and WARN idiom is the shape for ours.
  - **`sc-pr-submit-protocol`**, for ONE idea: resolve the target from `origin` and refuse a mismatch (`origin_ok`, `pr_target_ok`, `src/superclaude/pr_submit/fsm.py:543-559`), and its rule that nothing pushes to a protected head (R-2.11). NOT copied: its 377 lines, 8 scripts and round counter.
  - Not modelled: `sc-issue-protocol` (242 lines, 38 files, 12 Python scripts) is the ceiling, not a model; `sc-sweep-protocol` (66 lines) is the leanness target, not a structure.
  Check: SKILL.md names these models in one line each in its header comment.

## 11. Open questions

<!-- Source: Base (original, modified) - list rewritten per Change #35 (V2 section 11, V1 section 11, V3 open questions, debate) -->
Each question has a recommendation (Rec) and one line per answer saying what that answer does. The coordinator asks the owner; this document does not. Q1, Q2, Q3, Q4, Q5, Q7, Q8, Q9, Q10 and Q11 need the owner; Q6 is brief 2's.

**Q1. Is every promotion into RELEASE a tagged release?** Rec: yes, no `--no-tag` mode, and the page says so. Six promotions since `v6.1.0` are untagged (PRs 854, 856, 876, 911, 1229, 1248).
- Yes: matches the shared context ("the tag goes on that merge commit"); costs two version edits and a changelog cut per promotion, and removes brief 4's untagged case.
- No (`--no-tag`, skipping the `PREP` legs and the tag lines): keeps the untagged habit and post-release's "needs a tag" problem; one more flag and one more path to test.

**Q2. Which account can give the second approval, and does the page keep its owner-only `--admin` line?** Rec: a named second approver; the skill never types `--admin`. No second approver account is known (UNVERIFIED).
- Named second approver: a release can finish with no bypass; the first real run stops at `REVIEW` until that account exists.
- Keep the owner-only line on the page, used by hand outside the skill: the owner can still unblock; the ban lives in text, tests and the `REVIEW` stop.
- Remove the bypass actor from the RELEASE ruleset: the ban becomes mechanical, but with one approver account a release can never merge.
- Let the skill use `--admin` after a named go: contradicts brief 3 section 2 item 3. Rejected.

**Q3. Switch off squash, rebase and auto-merge on the repository?** Rec: yes, as PR C. DAILY has used merge commits only since 2026-11-27 (194 merge commits, 0 single-parent).
- Yes: the server refuses a squash or rebase for everyone the setting binds (whether it binds an admin is UNVERIFIED until the scratch attempt of R-8.3); the PR 658 mistake cannot repeat by habit; `SETTINGS` passes.
- No: `SETTINGS` stops every run until that check is dropped; text, tests and SHAPE then catch a squash only after it is on RELEASE, and the repair is a revert PR.

**Q4. Try `fetch-tags: true` on the `test` job?** Rec: yes, on one ordinary PR first (PR C).
- Yes: the retire-data equality test runs in CI instead of skipping (inferred, no CI log read); only that file's tag tests switch on; the added run time is UNVERIFIED.
- No: stale retire hashes can pass every gate; the prep PR must regenerate and check them by hand.

**Q5. Edit the Coder monitor's PR text from "should require" to "do not merge while red or not re-run by a person"?** Rec: yes, the owner's edit in the Coder repo.
- Yes: the last live part of the old bump rule sits where the bump PR is read.
- No: it stays advice, and a repeat of PR 601 (merged while red) stays possible.

**Q6. Where does a STAGING fix's changelog line go?** Rec: under `[X.Y.Z]` (brief 2 owns the fix instructions).
- Under `[X.Y.Z]`: `PREP` passes; the merge-back may conflict on `CHANGELOG.md`, an owner step.
- Under `[Unreleased]` (the rule in `changelog_maintenance.md:59`): `PREP` stops, and a new prep and a new test round are needed.

**Q7. Should the Coder monitor follow the tag instead of the RELEASE branch?** Rec: yes, as a Coder-repo change outside this skill.
- Yes: the window between the merge and the tag closes, and the Coder warning of R-6.2 becomes unnecessary.
- No: the warning stays as the guard.

**Q8. Is the candidate the prep PR's merge commit?** Rec: yes (R-2.3); needs brief 2 to agree.
- Yes: the tested tree passes `PREP` by construction and nothing later rides along.
- Any later DAILY tip: later PRs leave entries under `[Unreleased]`, `PREP` fails, and prep must be redone.

**Q9. Make the scratch repository public for the rehearsal?** Rec: yes, for the rehearsal only.
- Yes: rulesets become possible, so the one-review rule and the tag lock can be rehearsed; the repository holds stub text only (issue 826). UNVERIFIED that a public free repository accepts rulesets.
- No: those rules stay unproven until the first real release, which the owner watches after a `--check` run.

**Q10. Keep the retire-data leg of `PREP` (the newest `v*` tag must be in `SOURCE_TAGS`)?** Rec: yes. UNVERIFIED that every release must retire from its previous tag.
- Yes: a forgotten `gen_retired_install_data.py` run is caught before the merge; one `git show` read.
- No: drop that leg and keep today's by-hand step.

**Q11. Land the page and test (PR A) before the skill (PR B)?** Rec: yes.
- Yes: the new model is usable by hand and rehearsable at once; a skill bug cannot block the page.
- One PR: one review, but any problem blocks both.

### 11.1 Handoffs to the other briefs

<!-- Source: Variant 3 (haiku:qa), Section "Open questions" handoffs H1 to H5 - merged per Change #34 -->
| To | What passes | Used in |
|---|---|---|
| Brief 1 (identity file) | The role names and how a script reads them (three environment variables until the reader lands, UNVERIFIED how it delivers names to scripts). STAGING needs the workflow triggers (`test.yml:3-8` lists two branches, and the two path-filtered workflows), `non_fast_forward` and a `deletion` rule. A ruleset inventory note: a `["merge"]` key would show as drift in `apply_org_rulesets.py` (only if the fallback of R-3.3 is used). | R-3.3, R-9.8, R-9.9, edge cases 8 and 11 |
| Brief 2 (release-testing) | The record format: marker line, five keys, newest wins (R-1.3). Promote the prep PR's merge commit (R-2.3, Q8). Run the "RELEASE is an ancestor of STAGING" check at promotion (R-1.5). A STAGING fix's changelog line goes under `[X.Y.Z]` (R-2.2, Q6). The G5 and G7 result lines in `results`. Record whether its clone has tags and how many tests were skipped (Q4). | R-1.3, R-1.5, R-2.2 |
| Brief 4 (post-release) | Gets the tag, the merge commit and the version (the handoff is the tag `vX.Y.Z`). Match the tag exactly: its `git tag --list` substring fallback may match `v1.4.1` against `v1.4.10` (UNVERIFIED). `post-release.md:3,15` and SKILL line 41 assume "the release gate tags the version". | R-9.4, edge case 6 |
| DAILY | STAGING fixes flow back through the merge-back PR, bounded by `fixes` (R-2.6). | R-2.6 |
| Owner, Coder repository | The monitor text edit (Q5); the monitor following the tag (Q7). Never done by this skill. | R-7.2 |

Check: each row's requirement exists in this document; the list is carried into each brief's compare step.

## 12. Deliberately left out

<!-- Source: Base (original, modified) - merged with Variant 1 and Variant 3 lists and the debate's cuts per Change #36 (plan "Changes NOT being made", short form) -->
Considered and cut. Each line says why and, where one exists, what would bring it back.

- **A script that does every write** (closeout's `settle.sh` style, 1338 lines). Only the two permanent acts, the merge and the tag, are written by `release.sh`; every other write is a typed line pinned by the page test. Back if a typed mistake on another write slips past the page test.
- **A PreToolUse hook for banned flags** (R-3.5). `launch-level-guard.sh` governs only claimed sessions (977 lines, own tests). Back if the admin squash-merge attempt on the scratch repository succeeds, or one typed banned flag is ever seen.
- **A `--dry-run` that prints the writes, and a `--scratch` flag.** A second code path, and placeholder shas prove nothing; `--check` runs the real read half (R-8.1).
- **A `prep <X.Y.Z>` mode that edits files, a `type` field and extension points for a future release type.** The skill checks and never edits (prep is an ordinary PR through `/sc:pr-submit`); a release type traces to nothing in the brief. Back if the owner asks for a second release type.
- **A `ghr` wrapper and a shared `banned-options.txt`.** The writers take no pass-through argument, so there is nothing to refuse.
- **A `facts.env` file that renders the evidence, a 45-key evidence block and about 50 tests.** Pasted `CHECK` lines under one template are enough (R-5.1); the rest is over the size rule.
- **Twelve H2 headings, a derived anchor count, three scripts and 11 files.** Nine headings keep the structure test untouched (R-9.1); one script and five files are enough (R-10.2).
- **Two owner goes.** A second go lengthens the untagged window and changes nothing (R-4.3).
- **Refusing on a `scorecard` or `open_blockers`, and record keys beyond five** (a `promoted_from` bound, a `type`, who decided and when). Refusing re-judges the owner's go (v6.0.0: the owner accepted a failed G5, ENR-H:59); results are shown, not judged. GitHub already gives the comment's author and time. The PR file list is already a merge-base diff, so a `promoted_from` bound never fires (checked on PR 1248).
- **A stored "recorded RELEASE tip" as a capture check.** Nothing persists it across processes; SHAPE (R-2.7) replaces it and the tip is only printed as `last_good_pin`.
- **A generator run (`gen_retired_install_data.py --check`) and `uv run` in the preflight.** It needs a checkout and runs candidate code in a read-only step; the prep PR checks hashes. Back if the `fetch-tags` try fails and stale hashes ship.
- **A repository switch inside the production script** (a scratch-repo variable). It would sit next to the writes; use a name-swapped copy (R-8.2).
- **A `git revert -m 1` as the default repair, "changed files equal the fixes list", and the evidence as a comment on the release PR.** Fix forward by default (R-6.2); the subset rule survives fixes already in DAILY (R-2.6); a stop before a PR exists has nowhere to write (R-5.2).
- **A `["merge"]` ruleset key as the primary control.** It may not bind the admin (`protect-master.json:8`) and cannot be rehearsed on the scratch repository (HTTP 403); kept as the fallback of R-3.3.
- **A `--go <sha>` argument on `merge`, and an author allowlist for the record.** Not durable across a new session and breaks the "no sha argument" rule; which accounts post records is UNVERIFIED (R-4.7).
- **A lock for two concurrent sessions.** The writers read before they write and end `already_final`; a lock is a second source of truth. Back if two sessions ever collide.
- **The post-merge CI wait (old G2) and re-running G5, G6, G7 and G8** (the 24-minute local suite, `uv build`, `update.sh`, the detached checkout, `make sync-dev`). CI or release-testing owns them (section 2.3).
- **The third version place and the stale version files.** `superclaude --version` prints `__version__` (`main.py:19`); root `VERSION`, `package.json` and `.claude-plugin/plugin.json` are stale and whether anything reads them is UNVERIFIED. Back if brief 4 finds a user harm.
- **A pytest test that `pyproject.toml` and `__init__.py` agree.** It would make the version check permanent in CI and is cheap, but no brief asks for it. A candidate follow-up issue.
- **A changelog-to-PR cross-check.** Nothing compares merged PRs with the changelog (v6.0.0 retro); a real gap, but a different tool.
- **Any Coder call, a Coder bump helper or a written four-part bump rule** (section 7).
- **`--unattended`, `--no-tag`, `--repo`, `--yes`, a polling loop for approval, and an evidence file in the repository.**
- **A revert, auto-revert or rollback helper, and an automatic patch release.** Rollback is rare (one squash across the three tagged releases, v5.0.0 to v6.1.0) and person-led (section 6).
- **A result-block validator script** (closeout's `settle.sh check`). A test of the template's key set does the job.
- **A plugin mirror, a second template for the PR bodies, a `refs/` folder.** No test needs them (sweep and post-release have no mirror).
- **A hotfix path straight into RELEASE.** Not in the brief, and the ruleset blocks direct pushes. Fixes go through STAGING.
- **Release calendar, approvals workflow, notifications, old-release maintenance, per-release branches, candidate tags, a freeze of DAILY** (brief 3 section 3 and the shared context).
- **Brief 1's reader design, brief 2's test catalogue and scorecard, brief 4's post-release edits.** Only the interfaces are fixed here (section 11.1).

Check: every line above that says "back if" names a trigger a person can observe; the section holds at least 20 bullets.

<!-- END -->
