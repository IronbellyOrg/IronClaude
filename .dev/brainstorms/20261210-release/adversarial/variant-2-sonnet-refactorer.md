---
variant: 2
persona: refactorer (label sonnet:refactorer; no model was set on any agent)
lens: technical debt, simplification, minimal-risk transformation
topic: /sc:release, brief 3 of 4 (STAGING to RELEASE, tag, merge-back)
written: 2026-12-10
---

# Variant 2 (refactorer): the `/sc:release` skill, smallest change that works

## 0. The idea in one screen

The written procedure (`docs/developer-guide/release-procedure.md`, 220 lines) and its pinning test (`tests/docs/test_release_procedure.py`, 210 lines) already do most of the job. STAGING makes most of the nine gates redundant, because the exact commit is now tested before it ever reaches RELEASE. So the smallest change is:

1. **Cut, do not port.** G1 folds into the start check. G5, G6, G7 and G8 go (CI or release-testing already runs them). G2 moves before the merge and shrinks to one existing command. G3, G4 and G9 stay as cheap read-only checks.
2. **The page stays the only place the write commands live.** The skill does not copy merge, tag or push lines. It tells the agent to run the fenced lines of the page one at a time, and it adds ONE read-only script for the facts a model must not eyeball (same sha, parents, trees, tag target).
3. **Keep the page's nine H2 headings and 8 contents anchors.** The structure test then stays byte-identical. Only the text after "Step N" changes, because the test matches with `startswith`.
4. **Land it in two PRs.** PR A is the page plus test (docs only, usable by hand, rehearsable). PR B is the skill, command, script and registration.

Facts I checked in files this session (the rest cite the enrichment files or say UNVERIFIED):

- The structure test matches headings with `startswith` and counts 8 anchors and 9 H2s (`tests/docs/test_release_procedure.py:189-210`).
- CI's `Tests` workflow already runs everything G5 lists: pytest (`.github/workflows/test.yml:47`), ruff (`:102`), `make verify-deps` (`:123`), `make verify-sync` (`:131`), `make lint-architecture` (`:135`). The `doctor-check` job runs `superclaude install` then `doctor` (`:185-189`). Triggers are `push` and `pull_request` on the two current long-lived branches only (`:4-7`).
- `superclaude --version` prints `__version__` (`src/superclaude/cli/main.py:19`), so G3's third place is the same value as its second.
- `protect-master.json` has no `allowed_merge_methods` key and one bypass actor, Repository admin, mode `pull_request` (`.github/rulesets/protect-master.json:8,10-20`). The live rulesets list merge, squash and rebase as allowed (enrichment `history-and-coder-facts.md` section 4; I did not recheck).
- `WRITE_VERB_RE` flags any skill, command or agent line naming `git add|commit|push|merge|...` or `gh pr|api` (`tests/skills/test_worker_contract.py:2822-2825`); the check is at `:4316`. The never-as-worker tuple is at `:978` and the list text at `src/superclaude/core/WORKER-CONTRACT.md:24`.
- Closeout: SKILL.md 127 lines, command 99 lines, command test caps at 100 (`tests/commands/test_closeout_command.py:91`).
- State today: `origin/integration` `8ba750f63`, `origin/master` `51f0c9a1`, no staging branch (`git ls-remote --heads origin` printed no staging line).

Role words: DAILY, STAGING, RELEASE. In command lines I write `<DAILY>`, `<STAGING>`, `<RELEASE>` for the names the identity file (brief 1) supplies, and `origin` for the remote (brief 1 may name it too).

## 1. Refusal rule and the exact-commit check

The record is brief 2's output; its full form is theirs. This brief only fixes what `release` reads from it, so the two designs can be compared field by field.

- **R-1.1 Refuse without a go for this exact commit.** The skill makes no write (no PR, merge, tag, push, comment) unless a Release Candidate Record says `decision: go` and its `commit` equals the current STAGING tip. Check: `scripts/verify.sh before` prints `CHECK record pass` and `CHECK commit pass`; a test feeds it a record with `no-go`, a short sha, and a different sha, and expects `fail` and exit 1 each time.
- **R-1.2 The record lives outside the tested tree.** It is a fenced block in the body of release-testing's parent issue, passed as `--record <issue number>`. It must NOT be a tracked file on STAGING: committing it would create a new commit and void the very sha it names. Check: the command file and SKILL.md name no repo path for the record; `verify.sh` reads it with `gh issue view <n> --repo IronbellyOrg/IronClaude --json body --jq .body`.
- **R-1.3 Six fields only.** The skill reads exactly these keys and ignores the rest (scorecard, per-test results, sub-issue list stay brief 2's):

  ```text
  RELEASE-CANDIDATE-RECORD
  version: X.Y.Z
  commit: <40 hex characters>
  decision: go
  decided_by: <a person's name>
  decided_at: <UTC time>
  fixes: none            (or one repo path per line: the files changed by fixes made on STAGING)
  ```

  Check: `verify.sh` fails with `E-RECORD` if a key is missing, the commit is not 40 hex, there are two blocks in the body (ambiguous), or `version` differs from the command's `<version>`.
- **R-1.4 "Exact commit" means three equal values, checked at three moments.** (a) The record's `commit`; (b) `git rev-parse origin/<STAGING>` after `git fetch origin <STAGING>`; (c) the release PR's `headRefOid`. They must be the full sha, equal as strings. The same sha is then pinned at merge with `--match-head-commit`, so GitHub itself refuses if STAGING moved in between. Check: `CHECK commit` compares (a) and (b) before the PR exists; `verify.sh merged` compares (c) with the capture; a unit test moves a fake STAGING tip and expects `fail`.
- **R-1.5 RELEASE must already be an ancestor of STAGING.** This is today's Step 2 precondition (`release-procedure.md:44-51`) with the roles swapped: `git merge-base --is-ancestor origin/<RELEASE> origin/<STAGING>` exits 0. Exit 1 means the previous release was never merged back into DAILY and promoted: stop `E-ANCESTRY`. This is cheap to repeat here, but it should ALSO run at promotion (ask to brief 2), or a whole test cycle is wasted before this check fires. Check: exit code of that command in `verify.sh before`.
- **R-1.6 No change after go.** The skill commits nothing and edits no file. Its only pushes are the tag (Step 4) and nothing else. Any change to STAGING after the go is a new commit and needs a new record. Check: SKILL.md "Will Not Do" lists commit, branch push and file edit; `tests/skills/test_release_protocol.py` scans SKILL.md, command and `verify.sh` for `git commit`, `git add` and `git push` other than the tag push form and finds none.
- **R-1.7 The record is an input, not an authority.** Anyone who can edit the issue can edit the block. The authority is the person's own go in chat at Wave 2 (R-4.2). The skill prints `decided_by` and `decided_at` into the evidence (R-5.1) so a mismatch is visible. Check: the go prompt text in SKILL.md quotes the record's `decided_by`.

## 2. Steps in order, verdict on G1 to G9, and where release-prep lands

### 2.1 Where release-prep lands (the question that decides the rest)

- **R-2.1 Release-prep happens BEFORE promotion, as today's ordinary prep PR into DAILY.** Version in two places, changelog cut, release notes, retire data: page Step 2, items 2 to 6 (`release-procedure.md:52-73`), unchanged apart from the cut below. The candidate promoted into STAGING is the prep PR's merge commit on DAILY. Why: the tested commit must already carry the final version, changelog, notes and retire list, because the upgrade test prints the version and installs the retire list. Done after the go, any of them changes the tree and voids R-1.1. Check: `verify.sh before` reads all four from `git show <commit>:<path>` (R-2.4) and fails if one is missing.
- **R-2.2 If a prep change is needed after promotion, it is an ordinary fix PR into STAGING.** It makes a new commit, so a new test round and a new record. The skill never edits a file to "finish the prep". Check: R-1.6.
- **R-2.3 Why not "a PR into STAGING before go" as the normal route.** It adds a second PR path and a second approval for edits that DAILY already reviews well, and it leaves STAGING with a commit DAILY lacks until merge-back. It is kept only as the repair route of R-2.2. DAILY is not frozen, so promote the prep PR's merge commit, not a later DAILY tip: a later tip carries other PRs whose changelog lines sit under `## [Unreleased]`, and G4 fails. UNVERIFIED: how brief 2 promotes an older DAILY commit while the PR head is the moving DAILY branch. That is their design; I only need the tree to pass R-2.4.

### 2.2 The steps, in order

Page steps 1 to 6 keep their numbers. The skill's waves are in the right-hand column.

| Page step | What | Who | Skill wave |
|---|---|---|---|
| 1 Choose the version | Pick `X.Y.Z` by the semver table. The owner decides; the skill only checks it is higher than the newest `v*` tag and not yet a tag (C5). | owner, before promotion | 1 (check only) |
| 2 Prepare in DAILY | Prep PR (version, changelog, notes, retire data). Merge command is now written down (`--merge --match-head-commit <prep-head-sha>`), which closes finding 3 of issue 826 (`release-procedure.md:73`). | agent with `/sc:pr-submit --monitor 3`, person approves | none, before the skill |
| (release-testing) | Promote, test, record, go. | brief 2 | none |
| 3 Check the candidate | `scripts/verify.sh before`: checks C1 to C9 (R-2.4). With `--check` the run ends here. | agent | 0 and 1 |
| 4 Merge, tag, publish | Open release PR STAGING into RELEASE, wait for CI, wait for the second reviewer, ask for the go, merge as a merge commit pinned to the head, capture, tag, push the tag, create the GitHub release. | agent; owner gives the go | 2, 3, 4 |
| 5 Merge RELEASE back into DAILY | Merge-back PR, same pinning. Carries any STAGING fixes to DAILY. | agent; second reviewer approves | 5 |
| 6 Post-release | Print the handoff `/sc:post-release vX.Y.Z`. The skill does not run it. | owner | 6 |

- **R-2.4 Checks C1 to C9, all read-only, all against the recorded commit, none needing a checkout.** One `verify.sh before` call prints one line per check, `CHECK <name> pass|fail|stop key=value`:
  - C1 `origin`: `origin` names `IronbellyOrg/IronClaude` (same rule as `origin_ok`, `src/superclaude/pr_submit/fsm.py:559`). Folded G1.
  - C2 `record`, C3 `commit`, C4 `ancestry`: section 1.
  - C5 `tag`: `git tag --list v<version>` and `git ls-remote --tags origin v<version>` both print nothing, and `<version>` is higher (`sort -V`) than the newest existing `v*` tag.
  - C6 `version` (G3): `git show <commit>:pyproject.toml` has `version = "<version>"` and `git show <commit>:src/superclaude/__init__.py` has `__version__ = "<version>"`.
  - C7 `changelog` (G4): in `git show <commit>:CHANGELOG.md`, `## [Unreleased]` has no entries and `## [<version>]` exists. Also `docs/releases/v<version>.md` exists at `<commit>`, and `SOURCE_TAGS` in `git show <commit>:src/superclaude/cli/install_retired_data.py` names the newest existing tag (today `v6.1.0`, line 11). Fail names which of the three.
  - C8 `open_prs` (G9 reshaped): no open PR whose base is STAGING.
  - C9 `settings`: `gh api repos/IronbellyOrg/IronClaude --jq '{merge: .allow_merge_commit, auto: .allow_auto_merge}'` gives `merge` true and `auto` false. Squash and rebase values are printed, not judged (section 3).
  Check: a unit test per check with a fake repo (a `git init` fixture plus a stub `gh` on PATH), pass and fail each.

### 2.3 Verdict on G1 to G9 (history from the enrichment, `history-and-coder-facts.md` section 2)

| Gate | Verdict | Why, and how it ever helped |
|---|---|---|
| G1 fork target | **Dropped as a gate; folded into C1** | Never caught anything. It is one string comparison, and the test that pins `--repo` on every `gh` line already guards the rest. |
| G2 CI on exact commit | **Moves before the merge; one existing command** | Never failed on a real release; cost 9 to 15 minutes after the merge each time (6.0.0 retro; PRs 1229 and 1248). New form: `gh pr checks <n> --repo IronbellyOrg/IronClaude --watch` on the release PR, exit 0, before the go is asked. The page already has this command and its "no checks reported, repeat" text (`release-procedure.md:82,85`). It needs no new workflow trigger, because the PR base is RELEASE, which `test.yml:6-7` lists today. The merge commit's tree equals the checked head's tree (R-2.7), so no post-merge CI wait. A failure now stops before RELEASE changes. |
| G3 version | **Stays, as C6** | Never caught anything, but it is two `git show` greps and nothing else ties the tag to the code. Third place cut: `superclaude --version` prints `__version__` (`main.py:19`). |
| G4 changelog | **Stays, as C7** | One of only three gates with a catch on record (G4, G5, G7), and the only one that caught it at the cut (v5.0.0, PR 350 put its entry under `[Unreleased]`). STAGING closes the late-PR route, but a fix on STAGING can reopen it, so keep the check. |
| G5 full suite and lint | **Dropped; CI covers it** | The `Tests` workflow runs pytest, ruff, `make verify-deps`, `make verify-sync`, `make lint-architecture` (`test.yml:47,102,123,131,135`). Local `make test` took about 24 minutes at 6.0.0 for the same commands. It caught one real defect once (6.0.0), accepted and shipped; that is a go/no-go policy for brief 2's scorecard, not a reason to run it twice. |
| G6 build | **Dropped** | Never caught anything. Users install from git and Coder from a sha (`release-procedure.md:22`); nobody consumes a wheel. |
| G7 upgrade path | **Now covered by release-testing** | Caught real behaviour at 6.0.0 (with G8 d). It is exactly the throwaway-HOME test brief 2 owns. |
| G8 release-specific | **Dropped here** | Owner-named checks become sub-issues in release-testing; `release` sees only the go. |
| G9 no open PR | **Stays, reshaped as C8** | Old meaning (a PR meant for this release still open) is decided when the candidate is chosen. The useful form now: an open PR into STAGING is a pending fix, so the "tested commit" is not final. One `gh pr list` line. |

- **R-2.5 The skill never re-runs G5, G6, G7 or G8 and never re-judges test results.** Check: SKILL.md and `verify.sh` contain none of `make test`, `uv build`, `update.sh`, `doctor` (the source scan of R-3.6).

### 2.4 The exact command lines (page Steps 4 and 5, adapted to the staging model)

These go on the page (PR A), one per fenced line, and the agent types them from the page (R-3.2). Placeholders: `<n>` release PR, `<m>` merge-back PR, `<reviewed-head-sha>`, `<release-tip>` (RELEASE before the merge), `<merge-sha>`, `<head-sha>`.

```bash
# Step 4, open the release PR and record two values
git fetch origin <STAGING> <RELEASE> <DAILY> --tags
gh pr create --repo IronbellyOrg/IronClaude --base <RELEASE> --head <STAGING> --title "chore(release): X.Y.Z" --body-file <body-file>
gh pr view <n> --repo IronbellyOrg/IronClaude --json headRefOid --jq .headRefOid
git rev-parse origin/<RELEASE>
gh pr checks <n> --repo IronbellyOrg/IronClaude --watch
# Step 4, after the owner's go: read the review state, then merge as a merge commit pinned to the head
gh pr view <n> --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateStatus --jq '{reviewDecision, mergeStateStatus}'
gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <reviewed-head-sha>
# Step 4, capture what was merged (R-2.7)
gh pr view <n> --repo IronbellyOrg/IronClaude --json state,baseRefName,headRefName,headRefOid,mergeCommit
git fetch origin <RELEASE> <STAGING> --tags
git rev-parse --verify -q <merge-sha>^2
git rev-parse --verify -q <merge-sha>^3
git rev-parse <merge-sha>^1 <merge-sha>^2
git rev-parse <merge-sha>^{tree} <reviewed-head-sha>^{tree}
# Step 4, tag the merge commit, push the tag, publish the release from the notes at that commit
git tag --list vX.Y.Z
git ls-remote --tags origin vX.Y.Z
git tag -a vX.Y.Z <merge-sha> -m "Release vX.Y.Z - <short description>" && git push origin vX.Y.Z
git ls-remote origin 'refs/tags/vX.Y.Z^{}'
git rev-parse vX.Y.Z^{commit}
git show <merge-sha>:docs/releases/vX.Y.Z.md > <notes-file>
gh release create vX.Y.Z --verify-tag --repo IronbellyOrg/IronClaude --title "vX.Y.Z - <short description>" --notes-file <notes-file>
# Step 5, merge RELEASE back into DAILY (carries any STAGING fixes)
git fetch origin <RELEASE> <DAILY> --tags
git merge-base --is-ancestor <merge-sha> origin/<DAILY>
gh pr create --repo IronbellyOrg/IronClaude --base <DAILY> --head <RELEASE> --title "chore(release): merge RELEASE into DAILY after X.Y.Z" --body-file <body-file>
gh pr view <m> --repo IronbellyOrg/IronClaude --json headRefOid --jq .headRefOid
gh pr view <m> --repo IronbellyOrg/IronClaude --json files --jq '.files | length'
gh pr checks <m> --repo IronbellyOrg/IronClaude --watch
gh pr view <m> --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateStatus --jq '{reviewDecision, mergeStateStatus}'
gh pr merge <m> --repo IronbellyOrg/IronClaude --merge --match-head-commit <head-sha>
```

Differences from today's page, each on purpose: base and head are roles; `gh run list` (post-merge G2) is gone; the notes file is read from `<merge-sha>` because the agent's checkout need not be on the candidate (the old page assumed it was); `git switch --detach` and `make sync-dev` are gone with G5 and G7.

- **R-2.6 Merge-back rule for file count.** The merge-back PR changes exactly the files named in the record's `fixes` (zero when `fixes: none`). The old rule was "0 files, anything else goes to the owner" (`release-procedure.md:184`); with staging fixes the diff is no longer always empty. `gh pr view <m> ... --json files` is compared with `fixes`; an extra file, a conflict or a failed check is stop `E-BACKMERGE`. Check: `verify.sh back` prints `CHECK files pass|fail`; unit tests cover none, equal, extra.
- **R-2.7 Capture must pass before any tag.** `verify.sh merged` passes only if: `state` is `MERGED`, `baseRefName` is RELEASE, `headRefName` is STAGING, `mergeCommit.oid` is set, the `^2` line prints a hash and the `^3` line prints nothing, `^1` equals `<release-tip>`, `^2` equals `<reviewed-head-sha>` and the two trees are equal (the page's Step 3 capture block, `release-procedure.md:110-121`, unchanged in logic). A squash or rebase has no `^2`; RELEASE moving after the PR was opened breaks `^1`. Either is stop `E-SHAPE`, no tag.
- **R-2.8 The tag proof.** `verify.sh tagged` passes only if `git ls-remote origin 'refs/tags/vX.Y.Z^{}'` and `git rev-parse vX.Y.Z^{commit}` both print `<merge-sha>` and `git cat-file -t vX.Y.Z` prints `tag`. The `gh release create` line runs only after that (`release-procedure.md:154`). Check: unit test with a lightweight tag expects `fail`.

## 3. Never-do list and its enforcement

Today nothing blocks these for a person's ordinary session: no permission deny list, and `launch-level-guard.sh` governs only sessions a claim script launched and names none of `--squash`, `--rebase`, `--admin`, `--auto` or tags (enrichment `codebase-context.md` section 3, header lines 4-6 of the hook; not rechecked by me). The server still allows squash and rebase (history section 4), and PR 658 was squash-merged by habit and reverted by PR 662. So the answer is layers, cheapest first, each named with what it cannot catch.

- **R-3.1 The never-do list.** The skill, its script and its page never: (1) squash-merge, (2) rebase-merge, (3) use `--admin`, (4) use `--auto`, (5) force-push anything, (6) move a tag, (7) delete a tag, (8) push, fetch from or open anything on the upstream parent, (9) run a `gh` command without `--repo IronbellyOrg/IronClaude` (or `gh api repos/IronbellyOrg/IronClaude`), (10) use `--delete-branch` (STAGING and RELEASE are long-lived), (11) tag any commit but the PR's merge commit, (12) tag before `verify.sh merged` passed. Check: each item is a line in SKILL.md "Will Not Do" and has a row below.
- **R-3.2 The skill file holds no write command.** SKILL.md and the command name the page's Step 4 and Step 5 and say "run the fenced lines one at a time". The merge, tag and push text exists in ONE file, the page, which the existing test already pins. This also keeps the `WRITE_VERB_RE` audit short (R-9.6). Check: the source scan finds no `gh pr merge`, `git tag -a`, `git push`, `gh release` in SKILL.md or the command.

| Never | Mechanism (name) | What it catches | What it cannot catch |
|---|---|---|---|
| 1, 2 squash, rebase | **M-SERVER** `allowed_merge_methods: ["merge"]` on the RELEASE and STAGING rulesets (R-3.3). **M-CHECK** `verify.sh merged` (no `^2`). **M-PIN** page test. | Server refuses a squash or rebase merge by anyone the rule binds. M-CHECK catches one that happened, before the tag (the PR 658 case). | M-SERVER: whether the admin bypass also skips the merge-method list is UNVERIFIED. M-CHECK cannot stop the merge, only the tag; repair is a revert PR. M-PIN sees text only. |
| 3 `--admin` | **M-PIN** (new skill test bans the word outside a "never" line). Skill has no code path for it. | Text drift into the skill. | A person who types it by hand. The owner's bypass role exists on purpose (`protect-master.json:8`); removing it is open question Q2. |
| 4 `--auto` | **M-CHECK** C9 reads `allow_auto_merge` and fails if true. **M-PIN**. | A repo setting flipped on. | Nothing else. Live value was `false` on 10 Dec (history section 4). |
| 5 force push | **M-SERVER** `non_fast_forward` (on master and integration today; the new STAGING ruleset must carry it, brief 1). **M-PIN**. | The server refuses it for everyone. | A branch with no ruleset (STAGING until brief 1 lands). |
| 6, 7 tag move or delete | **M-SERVER** `protect-release-tags`: `deletion`, `non_fast_forward`, `update`, no bypass actor (`branch-protection.md:18`). **M-CHECK** C5 (tag free) and `verify.sh tagged`. | Server refuses for every person, admin included. | Creating a WRONG new tag: there is deliberately no creation rule. `verify.sh tagged` catches a wrong target only after the push; the cure is a new patch version (R-6.3). |
| 8 upstream | **M-ORIGIN** C1 (`origin` must be the fork, same test as `origin_ok`, `fsm.py:559`). **M-PIN**. **M-WORKER** keeps it out of workers. | Wrong origin; text naming another repo. | A hand-typed push to a URL. Only CLAUDE.md's rule and the absence of a second remote stop that. |
| 9 `--repo` | **M-PIN** `test_every_gh_line_names_the_fork` (`test_release_procedure.py:150-153`) extended to the skill folder. | Any fenced or script `gh` line without the fork. | A `gh` call typed outside the files. |
| 10 `--delete-branch` | **M-PIN** (`_BANNED_MERGE_OPTIONS`, `:52`). | Text. | Typing. The records-branch deletion at PR 634 was exactly a typed flag. |
| 11, 12 tag target and order | **M-CHECK** `tagged` (target equals `<merge-sha>`) and the wave order in SKILL.md (tag wave starts only on `merged` pass). | A tag on a later commit (the v5.0.0 case, tag two commits after the release PR). | Skipping the script. |

- **R-3.3 Server change, one key (proposal; belongs to brief 1's staging ruleset slice).** Add `"allowed_merge_methods": ["merge"]` to the `pull_request` parameters of `protect-master.json` and of the new staging ruleset; leave DAILY alone (its squash use by feature PRs is UNVERIFIED). Then update `docs/developer-guide/branch-protection.md` and add one assert to `tests/docs/test_branch_protection_rulesets.py`, which checks keys one by one (`:100-103`, `:177-179`), so an added key breaks nothing. Applying it is an admin `gh api --method PUT` (`branch-protection.md:209`). Check before relying on it: on a repo that accepts rulesets, try a squash and read the refusal. UNVERIFIED that the field exists in the REST schema the way I remember; the live read in the enrichment showing "allowed merge methods" suggests it does.
- **R-3.4 Worker contract.** `/sc:release` joins the never-as-worker list and gets no `--unattended` (WC-9, `WORKER-CONTRACT.md:42`; enrichment section 5). Check: `test_worker_contract.py` tuple at `:978` and list text updated; the test passes.
- **R-3.5 A named hook is NOT proposed now.** A PreToolUse Bash hook that denies `--squash|--rebase|--admin|--auto`, `git tag -d|-f`, `git push --force|--delete` would catch typing, but `launch-level-guard.sh` is 977 lines and governs only claimed sessions, so a new hook is new machinery with its own test suite. Add it only if M-SERVER cannot be applied or an incident shows typing slips past it (trigger written in section 12).
- **R-3.6 The pinning test for the skill.** `tests/skills/test_release_protocol.py` scans SKILL.md, the command file, `templates/` and `scripts/verify.sh`: no banned option except on a line that contains "never"; every `gh` line names the fork; no `git commit`, `git add`, `git push`, `git tag -a|-d|-f` (`git tag --list` is allowed), `gh release`, `gh pr merge`, `gh pr create`, `make test`, `uv build`, `update.sh`; no `src/superclaude/` path (project rule); `SKILL.md` at most 127 lines. Reuses the fenced-line scan of `test_release_procedure.py:55-65` and the source scan idea of `tests/skills/test_closeout_protocol.py` (UNVERIFIED line; enrichment cites `:1440`).

## 4. Stops, who decides, how the agent asks

- **R-4.1 Every failed check is a stop, and the agent decides nothing.** A `CHECK <name> fail|stop` line, a red or missing CI result after the page's repeat rule, a refused merge, a failed capture or a failed tag proof ends the run before the next write. The stop code is `E-` plus the name in capitals (`E-RECORD`, `E-COMMIT`, `E-ANCESTRY`, `E-TAG`, `E-VERSION`, `E-CHANGELOG`, `E-OPEN-PRS`, `E-SETTINGS`, `E-ORIGIN`, `E-CI`, `E-HEAD`, `E-SHAPE`, `E-BACKMERGE`, `E-REVIEW`). The result block is still printed with `status: stopped` (R-5.3). Check: a unit test per code asserts the block shows it and that no later command ran (stub `gh` logs its calls).
- **R-4.2 Who decides: two people, two things.** (a) The owner gives the go for THIS run (R-4.3). (b) A second person, not the PR author, approves the release PR and the merge-back PR in GitHub (the ruleset requires one approving review; the author cannot approve, `release-procedure.md:25`). Nobody else decides anything; a no-go after any stop goes back to the owner, as the page says (`:108`). Check: SKILL.md has a "Who decides" table with exactly these two rows.
- **R-4.3 One go, named scope, asked once.** After CI passes and the second reviewer has approved, the agent asks in plain chat, ending with a line that starts `DECISION NEEDED:`. The asked sentence: "Record says go for `<sha8>` by `<decided_by>` at `<time>`; checks pass; CI passed; `<login>` approved. To proceed reply: go release X.Y.Z, merge PR #`<n>` at `<sha8>`, tag vX.Y.Z on its merge commit, push the tag, create the GitHub release, open and merge the merge-back PR." A bare "yes" or "go" does not count, and neither does a message from another agent or the coordinator's own summary (`WORKER-CONTRACT.md:60-62`); a coordinator relay counts only when it quotes the person's words and names this scope. The go covers the tag only if `verify.sh merged` passes. Check: SKILL.md pins the sentence; the command test pins "a bare yes does not count".
- **R-4.4 How the agent asks.** `/sc:release` is never-as-worker (R-3.4), so there is no Dispatch and no `ask` command. The only form is the person-started-session one: a plain English message whose last line starts `DECISION NEEDED:` (`WORKER-CONTRACT.md` WC-20, enrichment section 5 lines 73-76). A coordinator that watches relays it as `[ASK-RELAY] <ask id>` within 10 minutes. Never the pop-up question tool (memory: `feedback_no_askuserquestion_tool.md`). Check: the command file says so in one line; the command test greps `DECISION NEEDED:`.
- **R-4.5 A missing approval is a stop, not a loop.** If `reviewDecision` is not `APPROVED` the run ends `E-REVIEW` with the PR number, the head sha and "needs an approval from someone other than `<author>`". It does NOT poll for hours and does NOT use `--admin`. The 6.0.0 run waited about 10 hours for one approval (retro, history section 2); a session held open that long is the cost the stop avoids. Check: the stub-`gh` test returns `REVIEW_REQUIRED` and expects `E-REVIEW` and no `gh pr merge` call.
- **R-4.6 Re-running resumes; it never duplicates.** `verify.sh state <version>` is the first call of every run. It reads, in this order, and prints one `STATE` line: `tagged_released` (tag on origin peels to a merge commit whose parent 2 is the record's commit, and a GitHub release exists), `tagged` (tag, no release), `merged` (release PR merged, no tag), `pr_open` (an open PR from STAGING to RELEASE with head equal to the record's commit), `none`. The run then continues at that wave; C5 (tag free) runs only in `none` and `pr_open`. Without this, an approval wait always kills the run and the rerun would open a second PR or stop on "tag exists". Check: five stub tests, one per state, assert the first command run.

## 5. Evidence record

- **R-5.1 One fixed block, filled only from script output.** `templates/result.md` is a stub the agent copies and fills; every key stays and none is added (closeout's rule, `sc-closeout-protocol/templates/result.md`). Each value is copied from a `verify.sh` line or a page command's output, never typed from memory:

  ```yaml
  release_result:
    status: complete | partial | stopped | checked   # checked = the --check dry run
    stop: null                     # or E-<NAME> from R-4.1
    version: X.Y.Z
    record: {issue: N, commit: <40 hex>, decision: go, decided_by: <name>, decided_at: <time>}
    checks: {origin: pass, record: pass, commit: pass, ancestry: pass, tag: pass, version: pass, changelog: pass, open_prs: pass, settings: pass}
    ci: {pr_checks_exit: 0, at: <time>}
    approval: {by: <login>, state: APPROVED}
    go: {by: <person>, at: <time>, words: "<their reply, quoted>"}
    release_pr: N
    reviewed_head: <40 hex>
    release_tip_before: <40 hex>
    merge_commit: <40 hex>
    parents: [<40 hex>, <40 hex>]  # parent 3 prints nothing
    trees_equal: yes
    merge_settings: {merge: true, squash: <bool>, rebase: <bool>, auto: false}
    tag: {name: vX.Y.Z, kind: tag, target: <40 hex>}
    release_url: https://github.com/IronbellyOrg/IronClaude/releases/tag/vX.Y.Z
    merge_back: {pr: M, files: k, expected: k, state: merged | already | open | stopped}
    coder: "<one fixed sentence, section 7>"
    next: "/sc:post-release vX.Y.Z"
  ```

  Check: a test parses the template and asserts the key set equals the list above, and that SKILL.md's wave text names no key the template lacks.
- **R-5.2 Stored as one comment on the release PR, posted last.** Not a repo file: a file would need a commit and a PR after the tag, and `.dev/` is not the place a reviewer looks. The page's last Step 4 line is `gh pr comment <n> --repo IronbellyOrg/IronClaude --body-file <evidence-file>`. The annotated tag message ends with `(release PR #<n>)`, so a person can go from `git show vX.Y.Z` to the evidence. A stop after the merge also posts the block (status `stopped`); a stop before the PR exists prints it only. Check: the stub-`gh` test asserts the comment call after `tagged` pass and after an `E-SHAPE` stop, and none after `E-RECORD`.
- **R-5.3 The block is printed last, also after a stop.** Same rule as closeout (`sc-closeout-protocol/SKILL.md:72`): it is the only final output, with `status: stopped` and `stop:` filled. Check: the command test greps "printed last".
- **R-5.4 How a person reads it.** `gh pr view <n> --repo IronbellyOrg/IronClaude --comments`, or open the PR page. The first line is `release_result:` and `status:`; every later step has its sha, so each of "reviewed head", "release branch tip", "merge parents" and "tree equality" is one line to compare with `git log --graph` (the four things brief 3 section 2 item 5 asks for). Check: the page's Step 4 ends with that command.

## 6. Abort and rollback

One fact makes this section short: an untagged merge commit on RELEASE is a normal state. Six promotions since `v6.1.0` have no tag (PRs 854, 856, 876, 911, 1229, 1248; history section 2). So after the merge the cure for almost every problem is "do not tag, fix forward", not "undo".

- **R-6.1 Before the merge: abort is a stop, nothing to undo.** RELEASE, DAILY and STAGING are unchanged. The release PR may stay open or be closed with `gh pr close <n> --repo IronbellyOrg/IronClaude --comment "<reason>"` (never `--delete-branch`). The fix is an ordinary PR into STAGING; that makes a new head, which dismisses earlier approvals (`dismiss_stale_reviews_on_push`, `protect-master.json:16`), needs a new record and a rerun. The same open PR is reused: its head is STAGING, so it follows the new tip. Check: state `pr_open` test (R-4.6).
- **R-6.2 After the merge, before the tag.** Two cases, both decided by a person.
  - **Wrong shape** (`E-SHAPE`: no second parent, a third parent, `^1` not the recorded tip, trees differ, or a squash): do not tag. The repair is a revert PR into RELEASE, as PR 662 did for the squash in PR 658 (history section 2). For a true merge commit the revert is `git revert -m 1 <merge-sha>` on a branch cut from `origin/<RELEASE>`; for a squash it is `git revert <squash-sha>`. The revert PR needs its own review and a merge commit. The skill prepares none of this: it prints the evidence block and stops.
  - **Right shape, but no tag wanted** (a late finding, or the owner decides not to ship): do nothing to RELEASE. The commit stays untagged, like the six above. Do the merge-back anyway: if DAILY lacks `<merge-sha>`, the next release stops at R-1.5. The owner says "no tag, merge-back only" in chat; the agent runs page Step 5 and the result is `partial`. Hold the Coder bump PR (section 7).
  Check: both rows are on the page in a short "If something goes wrong" table (R-9.3); the test pins the words "revert" and "untagged".
- **R-6.3 After the tag: ship a new patch version.** Tags cannot be moved or deleted by anyone (`protect-release-tags`: `deletion`, `non_fast_forward`, `update`, no bypass actor; `branch-protection.md:18`). A defect found later is a new fix PR into STAGING, new test round, new record, `vX.Y.(Z+1)`. A wrong release body is fixed by the owner by hand with `gh release edit vX.Y.Z --repo IronbellyOrg/IronClaude --notes-file <file>`; that edits text, not the tag, and is not part of the skill. A tag on the wrong commit stays; the next patch supersedes it and the owner tells `/sc:post-release` which tag to use. The ruleset break-glass route is out of scope. Check: page row "after the tag" names `new patch version` and "never move or delete".
- **R-6.4 Rollback of the merge-back.** The merge-back PR is a merge commit pinned to its head; if it was merged with the wrong content, a revert PR into DAILY is an ordinary person-led PR. It is never forced. The next release's R-1.5 check shows whether DAILY holds RELEASE. Check: the ancestry line in Step 3.
- **R-6.5 Coder bump PR for a bad commit.** `release` does nothing in the Coder repo (section 7). The person who owns Coder closes the open bump PR for the bad commit unmerged; the monitor never closes older bump PRs and opens a new one for the next RELEASE commit (history section 3). If the bump already merged, the next bump PR (to the fixed or reverted commit) is the rollback. The page row says so in one sentence. Check: the page contains "bump PR"; the result block's `coder` key carries the fixed sentence.

## 7. Coder

- **R-7.1 Decision: `release` only reports, and makes no call to the Coder repo.** The `coder` key of the result block holds one fixed sentence: "The Coder repo's daily monitor opens a bump PR for RELEASE commit `<merge-sha 7 hex>`; a person merges it, and holds it if its contract check is red on a run a person started." Reasons, smallest first: (1) never-do item 9 says every `gh` line names `--repo IronbellyOrg/IronClaude`; one Coder read would need an exception in the rule, the test and the script. (2) The monitor, the PR and the merge belong to the Coder repo, which takes no rulesets on its plan (403, history section 3), so nothing the skill does there can be enforced. (3) The bump PR does not exist yet when the skill finishes: the monitor is a 06:00 UTC cron (a manual run opened PR 601 32 minutes after the IronClaude merge, history section 3). Check: a test asserts the template holds the sentence and that nothing under the skill folder contains `IronbellyOrg/Coder`.
- **R-7.2 Verdict on the earlier four-part bump rule: drop it, keep one sentence.** The rule was a recommendation of the 8 Dec brainstorm and was never written in any IronClaude doc (history section 3). It assumed the tested commit was tested before the merge to RELEASE, and that is now true by construction:

  | Part of the old rule | Under staging |
  |---|---|
  | (1) G2 green on the merge commit | Redundant. CI is green on the PR head before the merge (section 2.3, G2) and the trees are equal (R-2.7). |
  | (2) Tested tree equals bumped tree | Redundant. `trees_equal: yes` is on the PR as evidence. |
  | (3) The record says PASS for the commit | Redundant. R-1.1 refuses to merge without it. Holds as long as RELEASE moves only through this skill; a direct push is blocked by the ruleset (PR plus one review). |
  | (4) A person re-ran the bump PR's CI and it passed | The only part not guaranteed. It checks the Coder side, which brief 2's STAGING-pinned Coder test template now exercises on the same IronClaude tree before release. |

  Replayed on Coder PR 601, part (4) said "hold" (contract check red after two person re-runs) and the PR was merged 81 minutes later, with the cause unverified (history section 3). No skill can stop that; a rule that nobody can enforce does not need four parts. The one sentence in R-7.1 is the whole rule here. The monitor's own PR text already says "reviewers should require the AIDev02 contract build ... to pass" (`ironclaude-upstream-monitor.yml:335`, history section 3). **The one Coder-repo item for the owner:** change that sentence from "should require" to "hold while red". It is the owner's edit in the Coder repo; nothing in this work touches it.
- **R-7.3 Dependency, not work.** The Coder monitor (Coder repo, `.github/workflows/ironclaude-upstream-monitor.yml:41`, read by the history gatherer, not by me) types the RELEASE branch name into a `gh api` call; a rename needs a Coder workflow edit (brief 1's inventory). Check: none here; listed in R-9.9.

## 8. Rehearsal and dry-run

- **R-8.1 Dry-run: yes, but only as `--check`, which is free.** Waves 0 and 1 write nothing, so `/sc:release <version> --record <n> --check` stops after `verify.sh state` and `verify.sh before` and prints the result block with `status: checked`. Cost: one `if` in SKILL.md and one flag in the command file. It is useful three ways: the owner can run it a day early on the real repo (everything up to the merge, safely), the rehearsal uses it, and it answers "would a go be accepted now". A `--dry-run` that prints the write commands is NOT worth it: it is a second code path to test, and the write lines are plain page lines already proven on real GitHub in issue 826 (history section 1: `--match-head-commit`, `^2` and `^3`, `--verify-tag`, idempotent merge-back). Check: a stub test runs `--check` and asserts zero write calls.
- **R-8.2 Rehearse on the scratch repo that already exists.** `clayphi/ironclaude-release-rehearsal-826` (private; branches `integration`, `master`, `ci-probe`, `release-prep`..`release-prep-4`; merge commit only; workflow `Tests` on `master` only; no rulesets, HTTP 403; history section 1, read on 10 Dec, not rechecked by me). Add what the staging model needs and nothing else: (a) a third long-lived branch for STAGING and a stub identity file naming the three; (b) the `Tests` triggers widened to all three, then one push to register the workflow (finding 2 of issue 826: a new repo may start no first runs); (c) a stub record as an issue body; (d) the same helper 826 used, which swaps the fork name for the scratch name in a COPY of the page lines and of `verify.sh`, and refuses any command naming the real repo. No code change for rehearsal: the script holds the fork name once (the C1 comparison), and the helper substitutes it in the copy, never in the installed file. Use a non-`v` tag name or a scratch with no tag ruleset, because real `v*` tags are permanent.
- **R-8.3 Six cycles, one new fact each.**

  | # | Run | Proves |
  |---|---|---|
  | 1 | Happy path, with one fix made on STAGING after the candidate arrived | Steps 3 to 5 in the new order; merge-back carries exactly the `fixes` files (R-2.6); the fix reaches DAILY |
  | 2 | Record says `no-go`; then a push to STAGING after a go | `E-RECORD`, `E-COMMIT`; no write |
  | 3 | Squash the release PR on purpose (enable squash in the scratch settings for this cycle only) | `E-SHAPE` from the capture; no tag; the PR 658 case |
  | 4 | Stop at `E-REVIEW`, approve, rerun; kill the session after the merge, rerun | `pr_open` and `merged` resume without a second PR or tag error |
  | 5 | Create the tag first, then run | `E-TAG` (tag exists, not at a merge of this record) |
  | 6 | Skip the merge-back, then start the next release | `E-ANCESTRY` |

  Check: each cycle's evidence block is saved under `.dev/` in the worktree and compared by hand with the expected `stop:` value; cycle 3 is the reason the rehearsal is worth running.
- **R-8.4 What a private scratch repo cannot prove, and the way to prove it.** Rulesets (`allowed_merge_methods` of R-3.3, the one-review rule, the tag lock) answer 403 on a private free repo. The 403 message says making the repo public enables them; UNVERIFIED that it works. The scratch repo holds no IronClaude code (issue 826), so going public exposes stub text only. Recommendation in Q3. If it stays private, those three are proved only by the first real release, which the owner watches, after a `--check` run the day before.

## 9. Docs, test, registration and sizes

### 9.1 The page: same nine H2 headings, new text after "Step N"

- **R-9.1 New structure of `docs/developer-guide/release-procedure.md`.** Keep exactly 9 H2 headings and 8 contents anchors. Only the title text after the step number changes, because the test matches with `startswith` (`test_release_procedure.py:197-210`). The anchors are what `_slug` makes of the headings (lowercase, punctuation dropped, spaces to hyphens):

  | # | H2 heading | Anchor in Contents | Content |
  |---|---|---|---|
  | 0 | Contents | | 8 links |
  | 1 | What a release is here | `what-a-release-is-here` | three long-lived branches by role; one approving review; merge commit only; fork flag on every `gh` line; who decides (R-4.2) |
  | 2 | Step 1: Choose the version | `step-1-choose-the-version` | unchanged table, plus "done before promotion" |
  | 3 | Step 2: Prepare the release in DAILY | `step-2-prepare-the-release-in-daily` | old items 2 to 6 (version in two places, changelog cut, notes, retire data, prep PR) and, new, the prep PR's merge command and review read; the candidate is its merge commit |
  | 4 | Step 3: Check the candidate | `step-3-check-the-candidate` | the record (R-1.3), the ancestry command, the C1 to C9 table with a "was" column naming the old G number |
  | 5 | Step 4: Merge, tag and publish | `step-4-merge-tag-and-publish` | the lines of 2.4 for Step 4, the "If something goes wrong" table (R-9.3) |
  | 6 | Step 5: Merge RELEASE back into DAILY | `step-5-merge-release-back-into-daily` | the lines of 2.4 for Step 5, with R-2.6 |
  | 7 | Step 6: Post-release follow-through | `step-6-post-release-follow-through` | unchanged apart from role names |
  | 8 | Sources | `sources` | G1-G9 row now says "history of the checks" |

  Removed from the page: the detached-checkout item, `make sync-dev`, the G5 to G8 rows, the G7 notes, the post-merge G2 wait text. The page should end near 200 lines (today 220). Check: the unchanged `test_contents_links_resolve` passes.
- **R-9.2 Edits to `tests/docs/test_release_procedure.py`, listed in full.** (a) `_REQUIRED_COMMANDS` (`:19-50`): role placeholders in the 7 rows that name `integration` or `master` (`:20,21,22,35,40,41,44`); delete the rows `git switch --detach <reviewed-head-sha>` and the two-line `gh run list ... --commit <merge-sha>` row; add `gh pr merge <p> --repo IronbellyOrg/IronClaude --merge --match-head-commit <prep-head-sha>`, `git show <merge-sha>:docs/releases/vX.Y.Z.md > <notes-file>`, `gh pr comment <n> --repo IronbellyOrg/IronClaude --body-file <evidence-file>`. (b) `test_merge_steps_read_the_review_state_before_the_merge` (`:108-120`): parameters become `("Step 2","<p>")`, `("Step 4","<n>")`, `("Step 5","<m>")`. (c) `test_step2_has_its_own_commands` (`:123-129`) becomes `test_step3_has_its_own_commands`: Step 3's fenced lines hold the ancestry line `git merge-base --is-ancestor origin/<RELEASE> origin/<STAGING>`, and no fenced line on the page is `make sync-dev`. (d) `test_step2_warns_that_checks_may_not_be_registered_yet` (`:132-137`) reads `_section("Step 4")`; both asserted strings stay. (e) `test_removed_text_is_gone` (`:177-186`) gains `git switch --detach`, `./update.sh`, `uv build`, `--workflow Tests --event push`. (f) One new test, `test_page_has_the_go_wrong_table`, asserts Step 4 contains "untagged", "revert", "new patch version" and "bump PR". Untouched: `test_verify_tag_on_the_release_line`, `test_every_gh_line_names_the_fork`, `test_banned_merge_options`, `test_contents_links_resolve` and the heading list. The page keeps its owner-only `--admin` prose line (it contains "release owner", `:169-170`), so that test needs no change; the skill's own test bans the word (R-3.6).
- **R-9.3 "If something goes wrong" table on the page, 5 rows.** Before the merge; after the merge, wrong shape; after the merge, no tag wanted ("untagged is a normal state"); after the tag ("new patch version, never move or delete"); the Coder bump PR (R-6.5). Check: the new test of R-9.2 (f).
- **R-9.4 Other docs.** Edit only the two that describe the model: `CLAUDE.md:135` (today "a person merges integration to master by PR (merge commit), tags it, merges master back by PR"; new: DAILY to STAGING to RELEASE, an agent runs the steps and a person decides) and `CONTRIBUTING.md:74`. Re-read, no edit unless they restate the model: `docs/developer-guide/documentation-index.md:32,48,104,170`, `docs/developer-guide/README.md:58`, `git-standards-protocols.md:595`, `branch-protection.md` (brief 1 owns the staging ruleset text). Brief 4 owns `post-release.md:3,15` and `sc-post-release-protocol/SKILL.md:41` ("the release gate tags the version", checked). Check: `grep -rn 'release-procedure' docs CLAUDE.md CONTRIBUTING.md` before and after; no link breaks.

### 9.2 What must be registered for a new command and a new skill

- **R-9.5 The list** (enrichment `codebase-context.md` section 2; items marked "checked" I opened myself):
  1. `src/superclaude/commands/release.md` (new, about 95 lines; the command test caps at 100, as closeout's does, `test_closeout_command.py:91` checked).
  2. `src/superclaude/skills/sc-release-protocol/` (section 10).
  3. `src/superclaude/core/HOW-WE-WORK.md`: one row in the "Other commands" table (closeout's is line 297, checked) and one in the lifecycle table beside post-release (`:352-353`, checked); the row must say it is not `/sc:release-split` (`:71,236,352`, checked). Then the byte copy to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
  4. `src/superclaude/core/WORKER-CONTRACT.md:24` (never-as-worker list, checked), the same list in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:982` (checked), `tests/skills/test_worker_contract.py` list text `:89` and tuple `:978-989` (checked).
  5. `tests/core/test_how_we_work_routing_table.py:28` `_OTHER_COMMANDS` add `sc:release` (checked); `tests/recommend/test_routing_refresh.py:37` `_POST_REFRESH_ADDITIONS` add `release` (checked).
  6. New tests: `tests/commands/test_release_command.py`, `tests/skills/test_release_protocol.py`.
  7. `docs/user-guide/commands.md`, `CHANGELOG.md` under `## [Unreleased]` (UNVERIFIED line numbers).
  8. `make sync-dev`, then `make verify-sync`. No plugin mirror: sweep, post-release, issue and pr-submit have none (enrichment section 2), and the mirror adds a byte-parity test for no user.
  Check: `make verify-sync` and `uv run pytest tests/core tests/recommend tests/skills/test_worker_contract.py tests/commands/test_release_command.py tests/skills/test_release_protocol.py tests/docs -q` pass.
- **R-9.6 Write-verb audit, kept short on purpose.** `test_every_write_verb_hit_is_classified` (`test_worker_contract.py:4316`) needs an entry in `WRITE_VERB_CLASSIFICATION` for each line in a skill, command or agent file naming `git add|commit|push|merge...` or `gh pr|api`. SKILL.md and the command name none (R-3.2); `verify.sh` has about 8 read-only `gh pr view|api` lines, each classified `read-only` or `never-worker` with the reason "release is never-as-worker; read only". Contrast: a script that did the writes would add about 8 more. Check: the audit test passes and the stale-entry test (`:4320`) passes.

### 9.3 Sizes and the order of work

- **R-9.7 Size ceilings.** SKILL.md at most 120 lines (ceiling 127). Command file at most 100 (target 95). `scripts/verify.sh`: one file, about 200 lines, subcommands `state`, `before`, `merged`, `tagged`, `back`, all read-only (closeout's `settle.sh` is 1338 lines because it writes). Two templates, about 30 lines each. Tests: about 200 lines for the skill, about 60 for the command. Check: `wc -l` in the skill test.
- **R-9.8 Lowest-risk order: three small PRs, each green alone.**
  - **PR A, page and test (docs only).** Rewrite the page by R-9.1 and the test by R-9.2. Nothing installs; a person or agent can follow the page by hand at once, and the rehearsal (R-8.3) can run against the page before any skill exists. Rollback: revert one commit. Needs from brief 1 only the role words.
  - **PR B, the skill.** Command, SKILL.md, `verify.sh`, templates, tests, registration (R-9.5), and one sentence on the page: "An agent runs these steps with `/sc:release`". Rollback: delete the skill, the page still works. Needs the record shape from brief 2 (R-1.3) and the identity-file reader from brief 1; until it lands `verify.sh` reads three environment variables, removed when it does (UNVERIFIED how brief 1 delivers names to scripts).
  - **PR C, server rules (owner, admin).** `allowed_merge_methods` (R-3.3) and the STAGING ruleset (brief 1), applied by `gh api --method PUT`. Independent of A and B; M-SERVER is a bonus layer, not a dependency.
  Each PR is a normal PR into DAILY by `/sc:pr-submit --monitor 3`.
- **R-9.9 Dependencies the skill cannot fix.** (1) `test.yml` and the two path-filtered workflows list only the two current long-lived branches (`:4-7`); the release PR's base is RELEASE, which is listed, so this design needs no trigger change, but brief 2's STAGING PRs will run no CI until brief 1 adds STAGING. (2) The Coder monitor types the RELEASE name (R-7.3). (3) `/sc:post-release` assumes "the release gate tags the version" (`post-release.md:3,15`; brief 4).

## 10. File layout, command, flags, modelled skills

- **R-10.1 Command and flags.** `/sc:release <version> --record <issue> [--check]`.
  - `<version>`: `X.Y.Z`, no `v` (the tag is `v` plus this). A bad value prints usage only, before the skill starts, and no result block (closeout's rule).
  - `--record <issue>`: the number or URL of the release-testing parent issue on the fork. Required, because without a record there is nothing to start from (R-1.1).
  - `--check`: waves 0 and 1 only (R-8.1).
  - No `--unattended` (R-3.4), no `--repo` (the fork is fixed), no `--no-tag`, no `--dry-run`, no `--yes`. The name is `release` and no `/sc:release` exists today; `/sc:release-split` is a different command, so the HOW-WE-WORK row says "not the release-split assessment". Check: the command test pins the argument hint and that the usage block has exactly these three tokens.
- **R-10.2 File layout.** Skill directory `src/superclaude/skills/sc-release-protocol/`:

  | File | Lines | What it does |
  |---|---|---|
  | `SKILL.md` | at most 120 | Waves 0 to 6, who decides, the go sentence, stop codes, Will Do and Will Not Do. Frontmatter `allowed-tools: Read, Write, Bash`. Names `<skill base>` once with both the installed and the project path on one line (the dual-surface rule). |
  | `scripts/verify.sh` | about 200 | Read-only. `state`, `before`, `merged`, `tagged`, `back`: each prints `CHECK <name> pass\|fail\|stop key=value` lines and exits 1 on any `fail`. `before` runs C1 to C9. Roles come from the identity file (brief 1). No `gh pr merge`, no `git push`, no `git tag -a`. |
  | `templates/result.md` | about 30 | The fixed block of R-5.1, copied then filled. |
  | `templates/pr-body.md` | about 20 | Body of the release PR and the merge-back PR: version, record issue, reviewed head, `decided_by`, "merge commit only", the `fixes` list. |
  | command `commands/release.md` | about 95 | Frontmatter, usage, argument validation, "Activation: invoke skill `sc:release-protocol` first" (blocking), boundaries, result block. |

  Four files in the skill folder against closeout's 13, one script against its two. No `refs/` folder: the wave text fits in SKILL.md because the commands live on the page. Check: `find` count in the skill test (at most 4 files).
- **R-10.3 The waves, as SKILL.md will state them.** 0 intake (arguments, `gh auth status`, `jq`, `origin`), 1 `state` then `before` (stop at `--check`), 2 open the release PR (page lines), wait for CI, read the review state, ask for the go (R-4.3), 3 merge, then `merged` (R-2.7), 4 tag and release (page lines), then `tagged` (R-2.8), post the evidence comment, 5 merge-back (page lines) then `back`, 6 print the result block and the handoff `/sc:post-release vX.Y.Z`. The skill writes at most two local files, in a private temp directory outside the checkout: the filled result block and the PR body. Check: the skill test greps the seven wave headings in order.
- **R-10.4 Models, two and a half, and what is NOT copied.**
  - **`sc-closeout-protocol`** (127 lines): the truth-check script before any write (`branch-landed.sh` becomes `verify.sh merged`), the fixed result block printed last also after a stop, the STOP-code table, the "Will Not Do" list, the command capped at 100 lines. NOT copied: "scripts do every write". The writes here are five single commands, already pinned on the page; a write script would duplicate them and cost about 8 more classification entries (R-9.6).
  - **`sc-post-release-protocol`** (354 lines, no scripts): the next link in the chain. It takes the tag in `vX.Y.Z` form and re-derives everything from it (`post-release.md:13-30` for the input section; enrichment section 5 for the rest, not rechecked), so the handoff is one token. Its Wave 0 STOP and WARN idiom is the shape for ours. It proves a protocol can be text only.
  - **`sc-pr-submit-protocol`**, for ONE idea: resolve the target from `origin` and refuse a mismatch (`origin_ok`, `pr_target_ok`, `src/superclaude/pr_submit/fsm.py:543-559`), and its rule that nothing pushes to a protected head. NOT copied: its 377 lines, 8 scripts and round counter.
  - Not modelled: `sc-issue-protocol` (242 lines, 38 files, 12 Python scripts) is the ceiling, not a model; `sc-sweep-protocol` (66 lines) is the leanness target, not a structure.

## 11. Open questions

Each question has my recommendation (Rec) and one line per answer saying what that answer does. The coordinator asks the owner; I do not.

**Q1. Where does the Release Candidate Record live?** Rec: a fenced block in the body of release-testing's parent issue.
- Issue body: `release` reads it with one `gh issue view`, nothing enters the tested tree, and a rerun (R-4.6) or another agent can read it.
- Tracked file on STAGING: the file is a commit, so writing the go changes the commit the go names. Rejected.
- Untracked file under `.dev/`: works for one session; a second agent or a resumed run cannot see it.

**Q2. What happens to the owner's `--admin` bypass?** Rec: leave the ruleset as it is; the skill never uses it.
- Leave it: the owner can still unblock by hand outside the skill; the ban lives in text, tests and the stop `E-REVIEW`. The agent's own gh account cannot approve its own PR, so a second account must exist for every release (which accounts exist is UNVERIFIED).
- Remove the bypass actor from the RELEASE ruleset: the ban becomes mechanical, but with one approver account a release can never merge.
- Let the skill use `--admin` after a named go: contradicts brief 3 section 2 item 3. Rejected.

**Q3. Make the scratch repo public for the rehearsal?** Rec: yes, for the rehearsal only.
- Yes: rulesets become possible, so the one-review rule and `allowed_merge_methods` (R-3.3) are rehearsed; it holds stub text only (issue 826). UNVERIFIED that a public free repo accepts rulesets.
- No: those two stay unproven until the first real release, which the owner watches after a `--check` run.

**Q4. Add `allowed_merge_methods: ["merge"]` to the RELEASE and STAGING rulesets (R-3.3)?** Rec: yes, as PR C.
- Yes: the server refuses a squash or rebase for everyone the rule binds; the PR 658 mistake cannot repeat by habit. Whether the admin bypass skips it is UNVERIFIED (Q3 tests it).
- No: text, tests and the capture check remain; a squash is caught after it is on RELEASE, and the repair is a revert PR.
- DAILY too: not recommended; feature PRs may squash (UNVERIFIED).

**Q5. Is the candidate the prep PR's merge commit?** Rec: yes (R-2.3). Needs brief 2 to agree.
- Yes: the tested tree passes C6 and C7 by construction and nothing later rides along.
- Any later DAILY tip: later PRs leave entries under `[Unreleased]`, C7 fails, and prep must be redone.

**Q6. One go or two?** Rec: one go with a named scope, tag only if capture passes (R-4.3).
- One: fewer idle sessions; the tag is guarded by the deterministic capture, not by a second human look at the same facts.
- Two (another go just before the tag): adds a wait of minutes to hours for no new information.

**Q7. Is every merge into RELEASE a tagged release?** Rec: yes, no untagged mode.
- Yes: matches the shared context ("the tag goes on that merge commit"); costs two version edits and a changelog cut per promotion, and removes brief 4's untagged case.
- No (`--no-tag`, skipping C5 to C7 and the tag lines): keeps the six-untagged-promotions habit and the post-release "needs a tag" problem; one more flag and one more path to test.

**Q8. Plugin mirror for the new command and skill?** Rec: none.
- None: nothing extra to keep in sync (sweep, post-release, issue, pr-submit have none).
- Mirror: a byte-parity test and a copy for a skill that only runs in this repo.

**Q9. Land the page and test (PR A) before the skill (PR B)?** Rec: yes.
- Yes: the new model is usable by hand and rehearsable at once; a skill bug cannot block the page.
- One PR: one review, but any problem blocks both.

**Q10. Should the Coder monitor's sentence change from "should require" to "hold while red"?** Rec: yes, the owner's edit in the Coder repo.
- Yes: the last live part of the old bump rule sits where the bump PR is read.
- No: it stays advice, and a PR 601 repeat (merged while red) stays possible.

**Q11. Keep the retire-data leg of C7 (newest tag named in `SOURCE_TAGS`)?** Rec: yes. UNVERIFIED that every release must retire from its previous tag.
- Yes: a forgotten `gen_retired_install_data.py` run is caught before the merge; one `grep`.
- No: drop that leg and keep today's by-hand step.

**Asks to the other briefs.** Brief 1: how a script reads the three role names; a STAGING ruleset with `non_fast_forward` and merge-only; `test.yml` and the two path-filtered workflows listing STAGING. Brief 2: the record block of R-1.3; promote the prep PR's merge commit; run the ancestry check of R-1.5 at promotion; a fix PR that adds a changelog line puts it under `## [X.Y.Z]`, not `[Unreleased]`. Brief 4: the handoff is the tag `vX.Y.Z`; the tag's annotation names the release PR.

## 12. Deliberately left out

Considered and cut. Each line says why and what would bring it back.

- **A script that does the writes** (closeout's `settle.sh` style, 1338 lines). The five write commands are single lines already pinned on the page; a script duplicates them and adds about 8 `WRITE_VERB_RE` entries. Back if a typed mistake slips past M-SERVER and M-CHECK.
- **A PreToolUse hook for banned flags.** `launch-level-guard.sh` governs only claimed sessions (977 lines, own tests). Back if M-SERVER cannot be applied, or one incident shows typing slips past it.
- **A `--dry-run` that prints the writes.** A second code path; `--check` runs the read-only half for real.
- **The post-merge CI wait (old G2).** Never failed on a real release, 9 to 15 minutes each time; the tree equality of R-2.7 replaces it.
- **Re-running G5, G6, G7 and G8,** the 24-minute local suite, `uv build`, `update.sh`, the detached checkout and `make sync-dev`. CI or release-testing owns them.
- **The third version place** (`superclaude --version`): it prints `__version__` (`main.py:19`). Also left out: root `VERSION` and `package.json` (stale at 4.1.7; whether anything reads them is UNVERIFIED). Add one `grep` to C6 only if brief 4 finds a user harm.
- **A pytest test that `pyproject.toml` and `__init__.py` agree.** It would make C6 permanent in CI and is cheap, but no brief asks for it. A candidate follow-up issue.
- **Any Coder call, Coder PR merge helper or written four-part bump rule** (section 7).
- **`--unattended`, `--no-tag`, `--repo`, `--yes`, a polling loop for approval,** and an evidence file in the repo.
- **A revert or rollback helper.** Rollback is rare (one squash across the three tagged releases, v5.0.0 to v6.1.0) and person-led (section 6).
- **A result-block validator script** (closeout's `settle.sh check`). A test of the template's key set does the job.
- **A plugin mirror, a second template for the merge-back body, a `refs/` folder.**
- **A hotfix path straight into RELEASE.** Not in the brief, and the ruleset blocks direct pushes. Fixes go through STAGING.
- **Release calendar, approvals workflow, notifications, old-release maintenance, per-release branches, candidate tags, a freeze of DAILY** (brief 3 section 3 and the shared context).
- **Brief 1's reader design, brief 2's test catalogue and scorecard, brief 4's post-release edits.** Only the interfaces are fixed here.
