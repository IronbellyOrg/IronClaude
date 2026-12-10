# Variant 1 (ARCHITECT lens): requirements for `/sc:release`

Persona label: opus:architect (label only; no model was set on any agent). Lens: one place per fact, extension scaffolding, smallest design that does the job. Written 2026-12-10. Role words DAILY, STAGING, RELEASE are used everywhere a skill file would carry them.

## 0. Reading guide, shape of the design, facts it stands on

### 0.1 Shape in six lines

1. One command, `/sc:release`, two modes: `prep <X.Y.Z>` (before testing) and `cut <X.Y.Z> --record <issue>` (after a go). Only `cut` is subject to the refusal rule.
2. The human procedure stays in `docs/developer-guide/release-procedure.md` (the page). The machine procedure is three shell scripts. Tests tie them together. The page is the fallback if the skill breaks.
3. Readers and writers are separate files: `verify.sh` only reads; `act.sh` is the only file that writes (create PR, merge, tag, push tag, GitHub release, comment). Its short list of write lines is the whole write surface.
4. State lives in git and GitHub, never in a state file. Every `act.sh` verb reads first and prints `already_final` when the world is already there, so a rerun after any interruption resumes.
5. One home per fact: role names (`common.sh` function `roles`), banned options (`scripts/banned-options.txt`), stop codes (`common.sh` function `stop`, mirrored by one page table, tied by a test), record fields (`refs/record.md`).
6. The contract with release-testing is a predicate over a commit ("this commit is the STAGING tip, passes `verify.sh check-prep X.Y.Z`, and the record says GO for it"), not a shared process. Either skill can change inside that predicate.

### 0.2 Facts checked in this session (file:line, or live read on 2026-12-10)

| Fact | Where |
|---|---|
| The page is 220 lines, 6 steps; G1 to G9 table lines 123-133; merge command line 99; capture block lines 110-119; the prep-PR merge has no command (line 73) | `docs/developer-guide/release-procedure.md`, read in full |
| The test pins 30 commands (lines 19-50), the banned-option tuple (line 52), exactly 8 contents anchors (line 194) and the exact H2 list (lines 197-210) | `tests/docs/test_release_procedure.py`, read in full |
| Live ruleset on the release branch: `allowed_merge_methods ["merge","squash","rebase"]`, one required approving review | `gh api repos/IronbellyOrg/IronClaude/rulesets/28081845` (read-only) |
| The ruleset JSON files in the repo carry no `allowed_merge_methods` key, so the live list is a default and the key can be set to `["merge"]` per ruleset. A repo-wide setting cannot do this, because feature PRs may squash | `grep -rn allowed_merge_methods .github` printed nothing; key shape from the live read above |
| Repo settings: merge true, squash true, rebase true, auto-merge false, default branch is DAILY | `gh api repos/IronbellyOrg/IronClaude --jq ...` (read-only) |
| CI `Tests` already runs ruff, `make verify-deps`, `make sync-dev`, `make verify-sync`, `make lint-architecture` (lint job) and a `test` job. The `test` job's exact command was not read: UNVERIFIED that it is `make test` | `.github/workflows/test.yml:11-135` |
| The never-as-worker list is one line; `/sc:release` must join it | `src/superclaude/core/WORKER-CONTRACT.md:24` |
| The write-verb audit regex matches `git add\|commit\|push\|merge\|stash\|update-ref\|worktree` and `gh pr\|api`, not `git tag`, `git rebase`, `gh release` | `tests/skills/test_worker_contract.py:2822-2824` |
| `origin_ok` and `pr_target_ok` are pure string checks | `src/superclaude/pr_submit/fsm.py:543,559` |
| `/sc:release-split` exists and is a different job | `src/superclaude/core/HOW-WE-WORK.md:71,236,352` |
| `/sc:closeout`: SKILL.md 127 lines, command 99 lines, "never a worker", prints one fixed result block also after a STOP | `src/superclaude/skills/sc-closeout-protocol/SKILL.md`, `commands/closeout.md` |
| No STAGING branch exists on the remote yet | `git ls-remote --heads origin staging` printed nothing |

Everything from the two enrichment files (rehearsal repo state, Coder facts, release history) is cited as "enrichment" and was not re-read by me unless stated. Anything not checked is marked UNVERIFIED.

### 0.3 What a future release type would need (scaffolding only, not built)

- A fourth role (for example a hotfix line): one line in `roles` in `common.sh` and one in the identity file. Skill text never changes, because it only says role words.
- A new check (gate): one `check_<name>` function in `verify.sh`, one entry in the `PREFLIGHT_CHECKS` array, one row in the page's verdict table. A test fails if the array and the table disagree.
- A different record `type` (for example `hotfix`, skipping STAGING): `refs/record.md` says the skill reads a `type` field and refuses any value but `normal`. A future type changes one `case` in `verify.sh preflight` and adds one ref file.

## 1. Refusal rule and the exact-commit check

- **R-1.1 Refuse before any write.** `cut` first runs `verify.sh preflight <X.Y.Z> --record <issue>`. Until it prints `PREFLIGHT ok`, no `act.sh` verb runs. A refusal prints `STOP <code>` and the result block with status `stopped`. Check: a script test with a stub `gh` and `git` that logs every call; with no record, or a record that says NO_GO, the log has no write line.
- **R-1.2 Where the record lives.** A comment on the parent issue that release-testing creates, found by the marker line `<!-- release-candidate-record v1 -->` followed by one fenced `json` block. The newest marker comment wins. `--record <issue>` names the issue. Why not a file: a file committed on STAGING changes the tree of the very commit it describes, so the exact-commit rule could never hold; a file on DAILY is not tied to one candidate. Check: `refs/record.md` states this and `verify.sh record` fails with `E-NO-RECORD` on a comment without the marker. HANDOFF to brief 2: confirm location, marker and JSON (see 11, Q-1).
- **R-1.3 Fields the skill reads** (all required; a missing or wrongly typed one is `E-RECORD-FIELD`). `refs/record.md` is the one place this list lives.

| Field | Type | Used for |
|---|---|---|
| `type` | `"normal"` | any other value is refused (scaffolding for a future type) |
| `version` | `"X.Y.Z"` | must equal the command argument |
| `commit` | 40 hex | the tested STAGING tip; the exact-commit check |
| `tree` | 40 hex, optional | when present, must equal `<commit>^{tree}` |
| `verdict` | `"GO"` or `"NO_GO"` | only GO passes |
| `scorecard` | `"PASS"` or `"FAIL"` | only PASS passes (issue 429's gate, owned by brief 2) |
| `blocking_open` | integer | must be 0 |
| `decided_by`, `decision_quote`, `decided_at` | strings | copied into the evidence record, never judged |
| `promoted_from` | 40 hex | the DAILY commit that went into STAGING; evidence only |
| `fixes` | list of `{pr, merge_sha}` | the fixes made on STAGING; used by the merge-back check (R-2.9) |

- **R-1.4 The exact-commit check** is these predicates, all of which must hold, each by one read-only command:
  1. `git fetch origin <DAILY> <STAGING> <RELEASE> --tags`, then `git rev-parse origin/<STAGING>` equals `record.commit`. Once the release PR exists, the PR's `headRefOid` must equal `record.commit` instead (`gh pr view <n> --repo IronbellyOrg/IronClaude --json headRefOid --jq .headRefOid`).
  2. `verdict` is GO, `scorecard` is PASS, `blocking_open` is 0, `type` is normal, `version` equals the argument.
  3. `verify.sh check-prep <X.Y.Z> --at <commit>` passes (R-2.4): the version, changelog and notes are in the tested commit, so release-prep cannot have changed it after the go.
  4. `git merge-base --is-ancestor origin/<RELEASE> origin/<STAGING>` exits 0 (the previous release reached STAGING; this is the old Step 2 precondition, `release-procedure.md:44-51`, moved to the new pair).
  5. `gh pr list --repo IronbellyOrg/IronClaude --base <STAGING> --state open --json number` prints `[]` (G9, verdict in 2.4).
  6. The tag does not exist: `git tag --list vX.Y.Z` and `git ls-remote --tags origin vX.Y.Z` both print nothing, and `X.Y.Z` is greater than the newest existing tag (`git tag --list 'v*' --sort=-v:refname`).
  Check: one script test per predicate with a stub; each flips one input and expects its own code (`E-STAGING-MOVED`, `E-NOT-GO`, `E-PREP`, `E-NOT-BACK`, `E-OPEN-PR`, `E-TAG-EXISTS`).
- **R-1.5 If STAGING moves after the check passes**, nothing can slip through: `open-pr` repeats predicate 1, and `merge` pins `--match-head-commit <record.commit>`, so GitHub refuses a different head ("Head branch was modified", seen in the 826 rehearsal, enrichment). A push to STAGING also voids the approval (`dismiss_stale_reviews_on_push`, live ruleset read). Check: rehearsal case C5 (section 8).
- **R-1.6 What the check cannot prove** (stated in `refs/record.md` so nobody trusts it too far): that the tests really ran; that a person, not an agent using the owner's login, wrote GO. The second gap is why R-4.3 requires the owner's own chat go before the merge.

## 2. The steps in order, G1 to G9 verdicts, and where release-prep lands

### 2.1 Where release-prep lands (the answer first)

- **R-2.1 Release-prep lands on DAILY, before promotion, and the promoted commit is the prep merge commit or a descendant.** Version in three places, changelog cut, release notes and retire data go in one prep PR into DAILY, run by `/sc:release prep <X.Y.Z>`. Release-testing then promotes that commit into STAGING and tests it. So the tested commit already contains the release content, and nothing in `cut` edits a file. Reason: the exact-commit rule (R-1.4) breaks if content changes after the go. A prep PR into STAGING after promotion would also work, but it makes the first tested commit differ from the promoted one and puts an STAGING-only change on the flow-back list. A "narrow re-check after go" is rejected: any content change after the go is a new commit and needs a new record (see R-2.2). Check: R-1.4 predicate 3 passes on `record.commit`.
- **R-2.2 After the go, content never changes.** A defect found in testing is a fix PR into STAGING; it makes a new STAGING tip; release-testing writes a new record for it; the old record no longer matches (R-1.4 predicate 1). A fix adds its own changelog line under the already cut `## [X.Y.Z]` section; `check-prep` checks structure, not line counts, so it still passes. Check: rehearsal case C7.
- **R-2.3 Handoff to brief 2.** The only contract is the predicate in R-1.4. Release-testing may promote any commit that passes `verify.sh check-prep X.Y.Z --at <commit>`; it can run that command itself before promoting. Brief 2 must not edit version, changelog or notes files.

### 2.2 Mode `prep <X.Y.Z>` (before testing)

- **R-2.4 `check-prep`** is one read-only function used twice (here on the prep branch, and in R-1.4 predicate 3 on any commit through `--at`). It reads files with `git show <commit>:<path>`, so it needs no checkout:
  - `version = "X.Y.Z"` in `pyproject.toml` and `__version__ = "X.Y.Z"` in `src/superclaude/__init__.py` agree with the argument (old G3). The third place, `uv run superclaude --version` printing `SuperClaude, version X.Y.Z`, needs an installed checkout, so it runs only in `prep`.
  - `CHANGELOG.md` has an empty `## [Unreleased]` directly followed by `## [X.Y.Z] - YYYY-MM-DD` (old G4).
  - `docs/releases/vX.Y.Z.md` exists and is not empty.
  - `install_retired_data.py` names the previous release tag (UNVERIFIED shape: enrichment says line 11 is `SOURCE_TAGS = ("v5.0.0","v6.0.0","v6.1.0",)`); in `prep` only, also `uv run python scripts/gen_retired_install_data.py --tag vPREVIOUS --check` exits 0.
  Check: script test on a temp git repo, one failing input per bullet.
- **R-2.5 `prep` steps, in order.** (1) `verify.sh check-version X.Y.Z` (semver form, newer than the newest tag, tag free). The version rule table stays on the page (Step 1); the agent applies it and says why in one sentence, and asks the owner only when two rows fit (R-4.1). (2) RELEASE tip is an ancestor of DAILY: `git merge-base --is-ancestor origin/<RELEASE> origin/<DAILY>` (exit 1 means the last release was not merged back: run the merge-back first). (3) On a branch cut from `origin/<DAILY>`, make the edits of page Step 2. (4) `verify.sh check-prep X.Y.Z`. (5) Open the PR with `/sc:pr-submit --monitor 3 --head <branch> --base <DAILY> --title "chore(release): prepare X.Y.Z"` (as today, `release-procedure.md:67`). `prep` ends there and prints the merge command for a person or a named go, closing the 826 rehearsal finding 3 (`release-procedure.md:73` has no command): `gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <head-sha>`. It prints `<promote-commit>`, the commit release-testing should promote. `prep` never merges anything itself.

### 2.3 Mode `cut` (after the go), in order

```
C1  verify.sh preflight          roles, fork check (G1), record, exact commit (R-1.4), settings, G9
C2  --dry-run stops here and prints C3 to C9 with the real shas filled in
C3  act.sh open-pr               gh pr create --repo IronbellyOrg/IronClaude --base <RELEASE> --head <STAGING> --title "chore(release): X.Y.Z" --body-file <body>
                                 gh pr view <n> --repo IronbellyOrg/IronClaude --json headRefOid --jq .headRefOid     (must equal record.commit)
                                 git rev-parse origin/<RELEASE>                                                       (<release-tip>)
C4  verify.sh checks <n>         gh pr checks <n> --repo IronbellyOrg/IronClaude --watch   (repeat until at least one check is listed; all must pass)
C5  ask the owner (R-4.3)        one go naming merge, tag, GitHub release and merge-back; plus reviewDecision APPROVED on the recorded head
C6  act.sh merge <n>             gh api repos/IronbellyOrg/IronClaude --jq '{merge: .allow_merge_commit, squash: .allow_squash_merge, rebase: .allow_rebase_merge, auto: .allow_auto_merge}'
                                 gh pr view <n> --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateStatus --jq '{reviewDecision, mergeStateStatus}'
                                 gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <reviewed-head-sha>
    verify.sh merge-proof <n>    gh pr view <n> --repo IronbellyOrg/IronClaude --json state,baseRefName,headRefName,headRefOid,mergeCommit
                                 git fetch origin <RELEASE> <STAGING> --tags
                                 git rev-parse --verify -q <merge-sha>^2        (prints a hash)
                                 git rev-parse --verify -q <merge-sha>^3        (prints nothing, exit 1)
                                 git rev-parse <merge-sha>^1 <merge-sha>^2      (^1 = <release-tip>, ^2 = <reviewed-head-sha>)
                                 git rev-parse <merge-sha>^{tree} <reviewed-head-sha>^{tree}   (equal)
C7  act.sh tag                   git tag --list vX.Y.Z ; git ls-remote --tags origin vX.Y.Z     (both print nothing)
                                 git tag -a vX.Y.Z <merge-sha> -m "Release vX.Y.Z - <short description>" && git push origin vX.Y.Z
    verify.sh tag-proof          git ls-remote origin 'refs/tags/vX.Y.Z^{}' ; git rev-parse vX.Y.Z^{commit}     (both print <merge-sha>)
    act.sh release               git show <merge-sha>:docs/releases/vX.Y.Z.md > <tmp-notes>
                                 gh release create vX.Y.Z --verify-tag --repo IronbellyOrg/IronClaude --title "vX.Y.Z - <short description>" --notes-file <tmp-notes>
                                 git cat-file -t vX.Y.Z   (prints tag) ; gh release view vX.Y.Z --repo IronbellyOrg/IronClaude
C8  act.sh mergeback             git fetch origin <DAILY> <RELEASE> --tags ; git merge-base --is-ancestor <merge-sha> origin/<DAILY>   (exit 0: already_final)
                                 gh pr create --repo IronbellyOrg/IronClaude --base <DAILY> --head <RELEASE> --title "chore(release): merge <RELEASE> into <DAILY> after X.Y.Z" --body-file <body>
    verify.sh mergeback-check <m> gh pr view <m> --repo IronbellyOrg/IronClaude --json headRefOid,files,mergeable,reviewDecision,mergeStateStatus ; gh pr checks <m> --repo IronbellyOrg/IronClaude --watch
    act.sh mergeback-merge <m>   gh pr merge <m> --repo IronbellyOrg/IronClaude --merge --match-head-commit <head-sha>
    verify.sh flowback           git merge-base --is-ancestor origin/<RELEASE> origin/<DAILY> ; and for every record.fixes[].merge_sha: git merge-base --is-ancestor <sha> origin/<DAILY>
C9  act.sh evidence ; print the result block ; print the handoff line for post-release
```

- **R-2.6 Order is fixed and each step is idempotent.** Check: a script test runs each `act.sh` verb twice against a stub that reports the finished state and expects `already_final` and no write on the second run.
- **R-2.7 The release PR is opened by `act.sh open-pr`, not by `/sc:pr-submit`**, because pr-submit's fix loop pushes to the PR head branch and that branch is now STAGING, a protected long-lived branch (`release-procedure.md:85`, quoting `conflict-mechanical.md:192-195`). The PR body carries no content: it lists the version, the record link and the commit.
- **R-2.8 `--delete-branch` is never passed** on C6 or C8, because both PR heads are long-lived branches (STAGING, RELEASE). The branch ruleset `deletion` rule is the second guard.
- **R-2.9 Merge-back and flow-back.** The release merge commit contains the STAGING tip, so every fix made on STAGING reaches DAILY through the merge-back. The old rule "the merge-back changes 0 files" (`release-procedure.md:184`) becomes: every changed file in the merge-back PR belongs to a PR listed in `record.fixes` (read with `gh pr view <fix> --json files`), and `mergeable` is `MERGEABLE`. Fixes already flowed back earlier (brief 2's choice) make it 0 files again. A file outside that set is `E-MERGEBACK-CONTENT`; a conflict is `E-MERGEBACK-CONFLICT` and goes to the ordinary branch route of the page (a branch from DAILY that merges RELEASE, then `/sc:pr-submit`). Check: script tests with a stub for each of the three outcomes; rehearsal cases C7 and C8.
- **R-2.10 The release notes come from the merge commit**, not the working tree (`git show <merge-sha>:...`), because the agent's checkout may be on another commit. Check: script test where the working tree notes differ from the committed notes.
- **R-2.11 Handoff to post-release.** C9 prints and records `tag=vX.Y.Z`, `merge_commit=<merge-sha>`, `version=X.Y.Z` and the line `/sc:post-release vX.Y.Z`, to run from a branch cut from DAILY after the merge-back (page Step 7, as today). Post-release re-derives everything from the tag, so the tag is the contract; the merge commit and version are informational (enrichment). The skill does not start post-release. Check: result-block test asserts the three keys. HANDOFF to brief 4: the tag is annotated and on the merge commit, and `git tag --points-at <merge-sha>` prints it.
- **R-2.12 When the go-sentence lists acts.** On a resume from phase `merged` or later, `go-text` lists only the acts not yet done, so the owner is never asked to approve a merge that already happened (for example after the owner used the bypass by hand, R-4.5).

### 2.4 Verdict for each of G1 to G9

| Gate | Verdict | Where it lands now | Reason (evidence) |
|---|---|---|---|
| G1 fork target | **Stays**, now automatic | `check_fork` in preflight: `origin` equals `IronbellyOrg/IronClaude` (`origin_ok`, `fsm.py:559`), `origin` is the only remote, every `gh` goes through one wrapper that adds `--repo` (R-3.3) | cheap, no catch on record, but the failure it prevents (PR 558 on the upstream) is the worst one |
| G2 CI on the exact commit | **Moves before the merge**; the post-merge wait is **dropped** | C4 (all checks of the PR on the exact head pass, at least one listed) plus C6 merge-proof (tree of merge commit equals tree of the head). If the trees are equal, a post-merge run could only repeat C4 | enrichment: G2 never failed on a real release and cost 9 to 15 minutes after the merge, while the bad merge was already on RELEASE (failure 9) |
| G3 version | **Stays**, moved to `prep`, re-run in preflight | `check-prep` (R-2.4) | cheap, read-only; catches a hand-edited version after the go |
| G4 changelog | **Stays**, same as G3 | `check-prep` | caught a real defect at 5.0.0 (PR 351, enrichment) |
| G5 full suite and lint targets | **Now covered by release-testing**, and by CI | Release-testing's catalogue and the PR checks of C4. The `lint` job runs `ruff`, `verify-deps`, `verify-sync`, `lint-architecture` (`test.yml:100-135`) | not re-run by this skill; HANDOFF: brief 2 lists the full suite |
| G6 package builds | **Dropped** from this skill | Release-testing's install row (users install from git, `release-procedure.md:22`) | no catch on record; `uv build` is not a user path |
| G7 upgrade path | **Now covered by release-testing** | its catalogue (throwaway HOME, Coder test template) | the one gate that found real defects at 6.0.0 (enrichment); it is testing, not release |
| G8 release-specific checks | **Now covered by release-testing** | each owner-named check is a test sub-issue; `blocking_open` must be 0 | an ad hoc check list has no place in a skill that refuses on a record |
| G9 no open PR for this release | **Stays**, retargeted | preflight predicate 5, repeated right before C6: no open PR with base STAGING | a pending fix PR would be left behind |

## 3. The never-do list and its enforcement

Named mechanisms (used in the table): **M-RULESET** server rules; **M-ACT** `act.sh` is the only writer and builds a closed set of commands with no pass-through flags; **M-GHR** the one `ghr` wrapper in `common.sh` (adds `--repo`, refuses any argument listed in `scripts/banned-options.txt`); **M-PRE** preflight reads the repo merge settings; **M-PROOF** `verify.sh merge-proof` and `tag-proof` detect after the fact; **M-SCAN** tests that scan skill text and script source; **M-CLASS** the `WRITE_VERB_CLASSIFICATION` audit (`test_worker_contract.py:2822`), which forces a reviewed entry for every new write line; **M-CONTRACT** the never-as-worker list and the confirmation rules (`WORKER-CONTRACT.md:24,60-62`).

- **R-3.1 One closed write surface.** `act.sh` has these verbs and no others: `open-pr`, `merge`, `tag`, `release`, `mergeback`, `mergeback-merge`, `evidence`. Each builds its command from values it reads itself (`<n>`, `<merge-sha>`, `<reviewed-head-sha>` come from `verify.sh` output, never from the model). The skill text says "run `act.sh <verb>`" and contains no raw `git push`, `git merge` or `gh pr` line. Check: M-SCAN asserts the verb list equals the pinned list and that `SKILL.md`, `refs/` and the command file contain none of the write verbs of `WRITE_VERB_RE`. That keeps every `WRITE_VERB_CLASSIFICATION` entry inside `act.sh`, one place.
- **R-3.2 The never-do list, each with its mechanism.**

| Never | Mechanisms | What they can catch | What they cannot catch |
|---|---|---|---|
| squash merge | M-RULESET (`allowed_merge_methods: ["merge"]` on RELEASE, R-3.4); M-ACT (`--merge`); M-PRE (`merge` true); M-PROOF (`^2` prints, `^3` prints nothing); M-SCAN | a click in the web page and a raw command, both refused by the server once the key is set; a squash that got through is seen before the tag | the server rule does not help while the key is unset (today the live list is all three methods). Whether the owner's bypass overrides the list is UNVERIFIED |
| rebase merge | same as squash | same | same |
| `--admin` | M-GHR refuses the flag; M-SCAN (fenced lines never; prose only with "release owner", the rule in `test_release_procedure.py:169`) | the skill and its text | the owner's own bypass by hand outside the skill (the ruleset has an admin bypass actor, enrichment); a raw command typed by a model |
| auto-merge | repository setting `allow_auto_merge` is false today (live read); M-PRE refuses if it is true; M-GHR refuses `--auto` | a setting turned on before the run | a setting turned on during the run |
| force push | M-RULESET (`non_fast_forward` on RELEASE and DAILY; STAGING needs the same, HANDOFF to brief 1); M-ACT has exactly one `git push` line (the tag); M-SCAN counts push lines in `act.sh` and fails on 2 | everything aimed at a protected branch | a raw force push to a branch with no ruleset |
| tag move or delete | M-RULESET `protect-release-tags` (`deletion`, `non_fast_forward`, `update`, no bypass actor: enrichment, ruleset 28081842); M-ACT refuses when the tag exists locally or on the remote and checks `git rev-parse vX.Y.Z^{commit}` equals `<merge-sha>` BEFORE the push; M-SCAN bans `git tag -d` and `-f` | any later change of a pushed tag | creating a wrong new `v*` name: creation is open on purpose (`branch-protection.md`, enrichment), so the check before the push is the only guard |
| push to the upstream parent | M-PRE: `origin` is the only remote and equals the fork (`origin_ok`); M-ACT pushes to the literal `origin` only; M-SCAN: no `upstream` remote word and no parent repo name in skill files (a negative fixture is exempt) | a wrong `origin`, an extra remote | a raw `git push` to a remote someone adds after preflight; the CLAUDE.md rule is text only |
| a `gh` without `--repo IronbellyOrg/IronClaude` | M-GHR (only way to call `gh` in scripts; `gh api` paths are built as `repos/$REPO/...`); M-SCAN (page: existing `test_every_gh_line_names_the_fork`; scripts: the word `gh` appears only inside the wrapper) | every call the skill makes | a raw command typed by a model in its own Bash call |
| `--delete-branch` | M-GHR refuses it; M-SCAN; `deletion` rules on RELEASE and STAGING (STAGING's must exist, HANDOFF to brief 1) | the skill and a stray flag | a raw command on an unprotected head |
| run as a worker, or unattended | M-CONTRACT (list at `WORKER-CONTRACT.md:24`, test tuple at `test_worker_contract.py:978`); the command has no `--unattended` flag | an agent started as a worker | a person starting the skill in a worker session by hand |

- **R-3.3 `ghr` is the one wrapper.** `ghr() { refuse_banned "$@"; gh "$@" --repo "$REPO"; }` plus `ghapi() { gh api "repos/$REPO/$1" "${@:2}"; }`. `$REPO` is read from `git remote get-url origin` and must equal the constant `REAL_REPO=IronbellyOrg/IronClaude` in `common.sh`, unless `--scratch <owner/repo>` is given and then it must NOT equal `REAL_REPO` (R-8.2). Check: script test with `--scratch IronbellyOrg/IronClaude` is refused; a banned flag in the arguments exits 2 and calls nothing.
- **R-3.4 Ruleset change (new, small, server side).** Add `allowed_merge_methods: ["merge"]` to the pull-request rule of the RELEASE ruleset file (`.github/rulesets/protect-master.json`; for brief 1 this file is rename-able) and to the STAGING ruleset that brief 1 creates. A branch-wide repo setting is wrong because feature PRs into DAILY may squash (enrichment: closeout handles squash). Applying a ruleset is an owner/admin act (`branch-protection.md`, "Apply"); the skill never applies it. Check: `tests/docs/test_branch_protection_rulesets.py` gains an assertion that the RELEASE ruleset's pull-request rule lists exactly `["merge"]` (UNVERIFIED how that file pins the JSON today: not read).
- **R-3.5 The banned list has one home.** `scripts/banned-options.txt` holds `--admin`, `--auto`, `--squash`, `--rebase`, `--delete-branch`, `--force`, `-f`, `--no-verify`. It is read by `ghr`, by the skill's tests and by `tests/docs/test_release_procedure.py` (which replaces its private tuple at line 52). Same pattern as closeout's `scripts/deny-names.txt`. Check: the docs test and the skill test both fail when the file gains an entry that appears in a fenced line.
- **R-3.6 Honest limit.** No hook is built (Q-4). A model that types a raw command in its own Bash call is stopped by M-RULESET only for the actions a ruleset covers, and otherwise by the owner reading the session. That is why the two outward decisions (merge, tag) need the owner's own chat go (R-4.3).

## 4. Stops, who decides, how the agent asks

- **R-4.1 No override flag exists.** Every stop below is final for this run. The way past a failed check is to remove its cause (a new STAGING commit means a new record), then rerun the same command, which resumes (R-2.6). The skill never decides a go or no-go itself. Check: no `--force`, `--skip` or `--yes` in the command file (command test).
- **R-4.2 Stop table.** Scripts print `STOP <code> who=<refuse|owner|wait> ask="<one sentence>"` from one `stop` function in `common.sh`; the page's table "Stops, abort and rollback" lists the same codes with the human next step. A test asserts the two code sets are equal (R-9.4 item 9). `refuse` means nobody decides: fix the cause and rerun (usually release-testing's agent). `owner` means the owner decides. `wait` means a person's act on GitHub is missing.

| Code | When | Who | What the owner or person decides |
|---|---|---|---|
| `E-NO-ORIGIN`, `E-FOREIGN-REPO`, `E-GH-AUTH`, `E-NO-JQ`, `E-NO-ROLES` | start | refuse | nothing; fix the checkout or the identity file |
| `E-NO-RECORD`, `E-RECORD-FIELD`, `E-NOT-GO`, `E-STAGING-MOVED` | preflight | refuse | nothing here; release-testing writes a new record or a go |
| `E-PREP`, `E-NOT-BACK`, `E-OPEN-PR`, `E-TAG-EXISTS`, `E-SETTINGS` | preflight | refuse | nothing; fix the version files, finish the last merge-back, merge or close the PR, pick a new version, restore the repo setting |
| `E-CI-RED`, `E-CI-WAIT` (no check, or not finished in 30 minutes) | C4 | owner | nothing to override: the fix is a PR into STAGING, which makes a new record (R-4.1); the owner only decides whether to fix or drop the candidate |
| `E-NEEDS-APPROVAL` | before C6, C8 | wait | a second reviewer approves the recorded head; rerun |
| `E-MERGE-REFUSED` (head moved, review missing, not mergeable) | C6 | owner | the PR is left open; re-check from C1 |
| `E-MERGE-PROOF` (no `^2`, a `^3`, `^1` not `<release-tip>`, trees differ) | after C6 | owner | RELEASE already holds the merge. Do not tag. Choose rollback path B of section 6 |
| `E-TAG-PROOF` | C7 | owner | the tag object is pushed and permanent; follow path C of section 6 |
| `E-RELEASE-FAILED` (`gh release create` failed after the tag) | C7 | refuse | rerun `act.sh release`; it is idempotent. Nobody decides |
| `E-MERGEBACK-CONTENT`, `E-MERGEBACK-CONFLICT`, `E-FIX-NOT-BACK` | C8 | owner | take the branch route of the page; the tag stays |

- **R-4.3 One owner go, before the irreversible merge.** After C4 passes and the PR is `APPROVED` on the recorded head (R-4.5), the skill prints the exact scope sentence from `verify.sh go-text` and ends its message with a `DECISION NEEDED:` line. The sentence names five acts: merge PR `#<n>` into RELEASE at head `<sha>`; tag `vX.Y.Z` on its merge commit and push that tag; create the GitHub release; open the merge-back PR into DAILY; merge it. Only these count as the go: the owner's own chat message in this conversation that names the scope; a coordinator relay that quotes the owner's words and names the scope; an authenticated dashboard answer to that question id (`WORKER-CONTRACT.md:60`, enrichment cite). Never: another agent's message, the coordinator's own summary, a generic "go ahead", a file, silence, or a go for another scope (`WORKER-CONTRACT.md:62`). The go is bound to the head sha; a different head asks again. Why one go and not two: holding the tag after the merge cannot change the code on RELEASE (v6.0.0 retrospective, enrichment), so every hold belongs before the merge. Check: skill text test that the go sentence names all five acts; a script test that `go-text` changes when the head changes.
- **R-4.4 How the agent asks.** In plain English in the chat, one question, options named, last line starts exactly `DECISION NEEDED:` (WC-20, `WORKER-CONTRACT.md:73` per enrichment). Never the pop-up question tool (memory: no AskUserQuestion). `/sc:release` is never a worker, so there is no Orca ask; a coordinator that sees the marker relays it as `[ASK-RELAY] <id>` to the owner within 10 minutes (enrichment, `WORKER-CONTRACT.md:145-151`). The agent ends its turn after the ask. If the session is gone when the answer arrives, the owner reruns the same command and the skill asks again.
- **R-4.5 Order inside C5.** Approval first, go second. The agent reads `reviewDecision` and `mergeStateStatus` (`gh pr view <n> --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateStatus --jq '{reviewDecision, mergeStateStatus}'`). `REVIEW_REQUIRED` or `BLOCKED` is `E-NEEDS-APPROVAL` and the run ends, so a go never goes stale while a person is away (6.0.0 waited about 10 hours for one approval, enrichment). The author cannot approve, and the skill never uses `--admin` (R-3.2); if the owner wants the bypass they run it by hand outside the skill and rerun, which then sees the PR merged and resumes at C6 merge-proof.
- **R-4.6 Who decides what, in one line each.** Release-testing's go or no-go: the owner, recorded in the record. Approving the release PR and the merge-back PR: a second reviewer on GitHub. Merge, tag, GitHub release, merge-back: the owner, by the one go of R-4.3. Anything outside the rules (an override, a bypass, a different merge method, a moved tag): the owner, by hand, outside this skill.

## 5. The evidence record

- **R-5.1 One facts file, two outputs.** Every script step appends `key=value` lines to one private file (`$WORK/facts.env`, `$WORK` made by `mktemp -d` under `/tmp`, mode 077, removed on exit) through one function `fact key value` in `common.sh`, together with the literal command it ran and its exit code. `act.sh evidence` renders `templates/evidence.md` from that file and posts it; the same file renders the printed result block (`templates/result.md`). The model types no value into either. Adding a field is one `fact` call plus one template line. Check: script test that every `{{key}}` in both templates has a `fact` call in the scripts, and the reverse.
- **R-5.2 Where it is stored.** One comment on the record issue (the issue of `--record`), marker `<!-- release-evidence vX.Y.Z -->`, written by read, write, read back (post, then re-read and find the marker), the pattern of closeout's `post_note` (`settle.sh:700-723`, enrichment). Not a file in the repo: a file needs its own PR and would add a commit after the tested tree; the record and the evidence then sit side by side where a person already looks. If the post fails the run prints the whole block in chat and sets status `partial` (`E-EVIDENCE`, not a stop). On a stop the evidence is still written with the steps that ran. Check: script test with a stub that fails the post; another that stops at `E-MERGE-PROOF` and expects an evidence comment with status `stopped`.
- **R-5.3 Fields** (each filled from a script line; every command-derived field also carries the command text in the "Commands run" block, at most 100 lines):

| Group | Fields |
|---|---|
| run | version, mode (`real` or `scratch`), repo, role names as resolved (DAILY, STAGING, RELEASE), start and end time UTC, status (`complete`, `partial`, `stopped`), stop code |
| record | issue, comment id, `commit`, verdict, scorecard, `decided_by`, `decision_quote` |
| before | origin URL, the four merge settings, open PRs into STAGING (0), tag absent (local and remote), `<release-tip>`, `check-prep` result |
| release PR | number, URL, `<reviewed-head-sha>`, review decision and the approver's login, each check with its conclusion |
| go | the owner's quoted words, time, the scope sentence |
| merge | `<merge-sha>`, `^1`, `^2`, `^3` absent, the two tree ids and "equal", merge method `merge` |
| tag | name, object type `tag`, tag object id, `^{commit}` local and remote, release URL |
| merge-back | PR number, head, changed files and "within fixes", merge sha, ancestry of RELEASE tip and of each fix |
| handoff | the tag, the merge commit, the version, the post-release line (R-2.11) |
| coder | the report block of R-7.1 |

- **R-5.4 How a person reads it.** The comment starts with a one-sentence verdict ("Release vX.Y.Z complete: tag on `<sha>`, merge-back merged" or "stopped at E-xxx after step C6, RELEASE holds the merge, no tag"), then an ordered table `Step | Result | Value` for C1 to C9, then the fields, then "Commands run". Check: a docs test renders the template with fixture facts and asserts the first line and the nine step rows exist.
- **R-5.5 What the evidence does not claim.** It never says "deployed" or "tested"; testing evidence is the record's. It names people by login only as recorded by GitHub. No token or secret is printed (the scripts never run `gh auth token`).

## 6. Abort and rollback

The page's new section "Stops, abort and rollback" holds the human text; the skill reads that section on any STOP. The rules, by phase:

- **R-6.1 `verify.sh phase` is the resume rule.** It prints where the world is, from git and GitHub only: `fresh` (no release PR), `pr_open`, `merged` (PR merged, no tag), `tagged` (tag pushed, no GitHub release), `released`, `mergeback_open`, `done` (RELEASE tip is an ancestor of DAILY). Wave 0 runs it and starts at the matching step, so a rerun after any crash or stop continues and repeats no write. Check: script test, one stub world per phase.
- **R-6.2 Path A, before the merge (C1 to C5).** Nothing on DAILY, STAGING or RELEASE has changed. Abort means: stop, write the evidence as `stopped`, leave the release PR open or let a person close it. A STAGING push voids the approval and the next preflight refuses (`E-STAGING-MOVED`); a stale release PR whose head is not `record.commit` is `E-OPEN-PR` until a person closes it. The skill closes nothing and deletes no branch. Check: rehearsal C2, C3, C5.
- **R-6.3 Path B, after the merge, before the tag.** RELEASE now holds the merge commit and no tool can remove it (no force push, no squash). The rule is forward only:
  1. The merge is correct (trees equal, parents right) and something else failed, such as the tag step: fix the cause and rerun `cut`; phase `merged` resumes at C7.
  2. The merge is not correct (`E-MERGE-PROOF`): do not tag. The skill ends. `act.sh tag` refuses unless `merge-proof` passed in the same run, and a rerun from phase `merged` repeats `merge-proof` first, so a rerun cannot tag a bad merge. The owner joins DAILY and RELEASE by the page's merge-back commands (they need no tag), fixes the cause with a PR into STAGING, gets a new record, and runs `cut` again with the same version, which is still free because nothing was tagged. The new merge commit has the bad one as its first parent, the way the six untagged promotions since v6.1.0 already sit in history (enrichment).
  3. A revert of the merge is not part of the skill or the page. Reason: reverting a merge commit and then merging RELEASE back into DAILY would apply the revert to DAILY, and merging the same content later needs a "revert of the revert". If the owner wants it, it is outside the rules (R-4.6, Q-6).
  Check: script test that after a stub `E-MERGE-PROOF` no `tag` verb runs, also on a rerun.
- **R-6.4 Path C, after the tag.** The tag is permanent (`protect-release-tags`, no bypass actor). A bad release is replaced by the next patch version through the whole normal path (prep, testing, cut); the bad tag's number is never reused. A failed `gh release create` after a good push is `E-RELEASE-FAILED` and a rerun finishes it (`act.sh release` first runs `gh release view vX.Y.Z --repo IronbellyOrg/IronClaude`). A tag pushed on a wrong commit is `E-TAG-PROOF`: same rule, and the evidence records the wrong tag so nobody reuses its number. By hand and outside the skill, the owner may edit the bad GitHub release's notes to say "Superseded by vX.Y.Z+1"; the skill never edits or deletes a release. Check: script test for the idempotent `release` verb.
- **R-6.5 Path D, a Coder bump PR for a bad commit.** The skill cannot stop the Coder monitor from opening a bump PR for the new RELEASE commit (it runs daily at 06:00 UTC and never merges, enrichment). It reports what a person needs and does nothing in the Coder repo (R-7.1). Rollback is by person, in the Coder repo: (a) bump PR open: close it unmerged; the monitor never closes older ones (enrichment), so close superseded ones too; (b) bump PR already merged: open a new bump PR that pins the last good commit, which the report prints as `last_good_pin` (the `<release-tip>` recorded in C3), and merge it only under the rule of R-7.2.
- **R-6.6 What no phase can undo, stated once on the page:** a merge on RELEASE, a pushed tag, a published GitHub release's tag. Everything else is a stop with a fresh start.

## 7. Coder: report only, and the bump rule

- **R-7.1 Decision: `release` reports and does not help.** It prints and records one block, and touches nothing in the Coder repo (no read, no write, no `gh` that names it):

```
coder:
  expect_bump_to: <merge-sha>        # tagged vX.Y.Z, the new RELEASE tip
  last_good_pin: <release-tip>       # the RELEASE tip recorded in C3, the sha to pin back to
  rule: docs/developer-guide/release-procedure.md, section "After the tag: the Coder bump PR"
```

  Reasons: the bump PR is made by Coder's own monitor, not by this skill, and a person merges it (shared context, decision 4); every `gh` call of this skill must name the fork (R-3.2), and a Coder call would break that and the rule that nothing touches the Coder repo; Coder cannot take rulesets or required checks (HTTP 403, enrichment), so the skill could not make a rule bite there anyway; helping would add a second repository to the write surface for no need in the brief. Check: M-SCAN fails if `Coder` appears in any `gh` or `git` line of the scripts. HANDOFF: the monitor types the RELEASE branch name at `ironclaude-upstream-monitor.yml:41` (enrichment); brief 1 owns that edit.
- **R-7.2 Verdict on the earlier four-part bump rule: keep one and a half parts, drop the rest.** The old rule was never written into any IronClaude doc (enrichment). Staging changes what each part buys:

| Old part | Under staging | Verdict |
|---|---|---|
| (1) G2 green on the merge commit | C4 plus the tree proof happen before the tag exists | Replaced: a tag on the pinned commit means this was proved |
| (2) tested tree equals bumped tree | `merge-proof` checks it for every merge commit `cut` makes | Replaced by the tag |
| (3) the record says PASS for the commit | R-1.4 refuses to merge without it | Replaced by the tag |
| (4) a person re-ran the bump PR's CI and it passed | Coder's own AIDev02 contract build is not covered by anything here; a bot PR's first CI attempt has zero jobs until a person re-runs it (PR 601, enrichment) | **Stays**, and is the only Coder-side check |

  The written rule (on the page, one short section): "Merge a Coder bump PR only when (a) the pinned commit carries a release tag (`git tag --points-at <sha>` in an IronClaude clone prints `vX.Y.Z`) and (b) a person re-ran the PR's CI and every check passed, including the AIDev02 contract check." Rule (a) also holds the bump for a merge commit that `cut` left untagged (path B). Neither part can be enforced by a server rule on Coder today; it is a written rule. Replayed on PR 601, part (b) says hold (a red contract check, cause UNVERIFIED), which is what the old rule said. Check: a docs test asserts the section exists, names `git tag --points-at` and says "re-ran".

## 8. Rehearsal and dry-run

- **R-8.1 Two layers, in this order.** (1) Script tests with a stub `gh` and temp git repos, run in CI on every PR, one test per stop code and per phase (R-9.5). Free, no GitHub. (2) One rehearsal on the scratch repository before the first real use, using `clayphi/ironclaude-release-rehearsal-826`. Enrichment (read 10 Dec, not re-read by me because the shared rule limits my `gh` to the IronClaude repo) says it still exists: private, branches for DAILY and RELEASE roles only, merge commits only, no rulesets (HTTP 403 on a private repo on this plan), a `Tests` workflow that triggers on one branch. Check: the PR that adds the skill links the scratch evidence comment of a passing C1 to C11 run; a person reads it.
- **R-8.2 `--scratch <owner/repo>` is the only way to run against another repo.** In real mode, `origin` must equal the constant `REAL_REPO`. In scratch mode, `origin` must equal the named repo and must NOT equal `REAL_REPO`; tags become `rehearsal-X.Y.Z` (one function `tag_name` in `common.sh`, never a `v` tag, because real `v*` tags are permanent); `ghr` refuses any argument containing `REAL_REPO` (the helper the 826 rehearsal used, now built in); the evidence says `mode: scratch`. Check: script tests for all four refusals (real origin in scratch mode, scratch origin in real mode, `--scratch` naming the real repo, a `v` tag in scratch mode).
- **R-8.3 What the scratch repo needs beyond 826's.** A third long-lived branch for STAGING; an identity file in the scratch repo with its own three names (so `roles.sh` reads a real file, which also rehearses brief 1's mechanism); the workflow triggers listing all three branches (a push first, because a new repo started no first runs in 826); a stub record issue holding the JSON block; stub version files, changelog, notes and `install_retired_data.py` so `check-prep` has something to read; a seeded fix PR into the scratch STAGING branch. This is a numbered list in `refs/rehearsal.md` that a person or agent runs once, not a setup script (smallest).
- **R-8.4 The cases** (`refs/rehearsal.md` holds the table; 826 already covered C1 and the shape of C6 and C9 in cycles 1 to 4, enrichment):

| Case | Setup | Expected |
|---|---|---|
| C1 | happy path, full | tag `rehearsal-0.0.1`, release, merge-back merged, evidence `complete` |
| C2 | no record, or `NO_GO` | `E-NO-RECORD` or `E-NOT-GO`, no write |
| C3 | record commit differs from STAGING tip | `E-STAGING-MOVED` |
| C4 | an open PR into STAGING | `E-OPEN-PR` |
| C5 | STAGING gets a push after the release PR opened | merge refused by `--match-head-commit`, `E-MERGE-REFUSED` |
| C6 | RELEASE moves after C3 | `E-MERGE-PROOF`, no tag |
| C7 | a fix PR on STAGING listed in `fixes`; then an unlisted file in the merge-back | first passes with only fix files; second `E-MERGEBACK-CONTENT` |
| C8 | a conflicting change on DAILY | `E-MERGEBACK-CONFLICT`, tag stays |
| C9 | run `checks` seconds after the PR opens | repeats until a check is listed; no "no checks reported" pass |
| C10 | kill the session after the tag push, rerun | phase `tagged`, finishes the release, no second tag |
| C11 | tag name already exists | `E-TAG-EXISTS` |

- **R-8.5 Cannot be rehearsed, said plainly in `refs/rehearsal.md`:** rulesets, the one-approval rule, the `v*` tag lock and the `allowed_merge_methods` list (a free private repo cannot hold rulesets; whether a public scratch repo would accept them is UNVERIFIED); `/sc:pr-submit`, `/sc:post-release`; the Coder monitor. The approval stop is covered by layer (1) only.
- **R-8.6 Dry-run is worth it.** `--dry-run` runs C1 (all read-only), then prints C3 to C9 as `WOULD <command>` lines with every sha already known filled in and the rest as `<placeholder>`, and exits with no write. Cost: every write in `act.sh` already goes through one function `run`; in dry-run it prints instead of executing, about eight lines. Value: the owner sees which refusal would hit, and which exact commands would run, before giving the go; and the first real run starts with a dry run. Check: stub test that `--dry-run` on a good world logs zero write calls and prints the nine step labels.

## 9. Docs, tests, registration, sizes

### 9.1 The page: new structure of `docs/developer-guide/release-procedure.md`

- **R-9.1 The exact H2 list** (the test pins it, so this is the new `expected`). Commands use the placeholders `<DAILY>`, `<STAGING>`, `<RELEASE>` (the page says once: replace them with the names in the identity file; `verify.sh roles` prints them). The remote stays the literal `origin` until brief 1 decides whether the remote is a role.

| # | H2 heading | Holds |
|---|---|---|
| 0 | `Contents` | 11 anchors, one per heading below |
| 1 | `What a release is here` | the three roles, two promotions, tags permanent, merge-only, fork flag; says `/sc:release` runs this page |
| 2 | `Step 1: Choose the version` | the semver table, unchanged |
| 3 | `Step 2: Prepare the release` | `prep`: precondition, three version places, changelog, notes, retire data, `check-prep`, the prep PR and its merge command (new line, closes 826 finding 3) |
| 4 | `Step 3: Check the record and open the release PR` | preflight (the exact-commit predicates), the G1 to G9 verdict table, open PR, record the two shas, watch checks |
| 5 | `Step 4: Merge and prove the merge` | merge settings read, review read, the pinned merge, the capture block and its pass rule |
| 6 | `Step 5: Tag and publish` | the tag block of C7 |
| 7 | `Step 6: Merge back into DAILY` | the C8 block with the new "files within fixes" rule |
| 8 | `Step 7: Post-release follow-through` | unchanged in shape, branch cut from DAILY |
| 9 | `Stops, abort and rollback` | the stop code table (R-4.2) and paths A to C of section 6 |
| 10 | `After the tag: the Coder bump PR` | R-7.1 report, R-7.2 two-part rule |
| 11 | `Sources` | updated rows |

- **R-9.2 What leaves the page:** the old G2 `gh run list ... --branch master --commit` command, the detached-checkout block for G5 to G7 and `make sync-dev` (now release-testing's), the G5 to G8 rows as commands (they stay as verdict rows with no command), and the admin-bypass paragraph (replaced by: the skill never uses `--admin`; only the release owner, by hand, and the use is recorded as `branch-protection.md` asks).
- **R-9.3 The page stays complete without the skill.** Every command in C1 to C8 appears on the page, so a person can cut a release by hand if the skill is broken. The skill's scripts and the page must not drift: R-9.5 test 6 compares them.

### 9.2 `tests/docs/test_release_procedure.py`, exact changes

- **R-9.4 Changes, each a small edit:**
  1. Add constants `_DAILY = "<DAILY>"`, `_STAGING = "<STAGING>"`, `_RELEASE = "<RELEASE>"`, `_REMOTE = "origin"` and build `_REQUIRED_COMMANDS` from them with f-strings, so a future role or remote change is one edit.
  2. `_REQUIRED_COMMANDS`: remove the `gh run list ... --branch master` entry and `git switch --detach <reviewed-head-sha>`; change every `master`/`integration` string to the role constants; add `git rev-parse origin/<STAGING>`, `git merge-base --is-ancestor origin/<RELEASE> origin/<STAGING>`, `gh pr list --repo IronbellyOrg/IronClaude --base <STAGING> --state open`, `git show <merge-sha>:docs/releases/vX.Y.Z.md`, the prep merge line `gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <head-sha>`, `/sc:release prep X.Y.Z`, `/sc:release cut X.Y.Z --record <issue>`, `git tag --points-at <sha>`.
  3. Replace the private `_BANNED_MERGE_OPTIONS` tuple (line 52) with a read of `src/superclaude/skills/sc-release-protocol/scripts/banned-options.txt` (R-3.5). The prose rules at lines 169-174 stay as they are; they already say `--admin` needs "release owner" on the line.
  4. `test_merge_steps_read_the_review_state_before_the_merge`: parametrize with `("Step 4", "<n>")` and `("Step 6", "<m>")`.
  5. `test_step2_has_its_own_commands` becomes two checks: Step 2 has `git merge-base --is-ancestor origin/<RELEASE> origin/<DAILY>` as a whole fenced line; Step 3 has `... origin/<RELEASE> origin/<STAGING>`. `make sync-dev` is no longer required. `test_step2_warns_that_checks_may_not_be_registered_yet` reads Step 3.
  6. `test_removed_text_is_gone`: keep the three entries; add `git switch --detach`, `--event push --branch`, `Run the go/no-go gate`.
  7. `test_contents_links_resolve`: set `expected` to the 12 headings of R-9.1 and replace `assert len(anchors) == 8` with `assert len(anchors) == len(expected) - 1`, so adding a section is one edit.
  8. New `test_gate_verdict_table_has_g1_to_g9`: nine rows G1 to G9 in Step 3, each holding exactly one of `Stays`, `Moves before merge`, `Covered by release-testing`, `Dropped`.
  9. New `test_stop_codes_match_the_scripts`: the `E-...` codes in the section "Stops, abort and rollback" equal the codes the three scripts pass to `stop`.
  10. New `test_coder_rule_section`: the section exists, names `git tag --points-at` and the words "re-ran".

### 9.3 New and changed tests

- **R-9.5 New files and what they pin.**
  - `tests/commands/test_release_command.py`: frontmatter (name, argument-hint), at most 100 lines, the activation line `Skill sc:release-protocol`, the flag set equals `--record`, `--dry-run`, `--scratch`, no `--unattended`, `--force`, `--yes`, the Will and Will Not lists, no plugin mirror expected (modelled on `tests/commands/test_closeout_command.py`).
  - `tests/skills/test_release_protocol.py`: `SKILL.md` at most 127 lines; files table lists every file; text scan against `banned-options.txt` over SKILL.md, refs, templates, command; no `WRITE_VERB_RE` verb outside `act.sh`; the `act.sh` verb list is pinned; exactly one `git push` line in `act.sh`; the word `gh` appears only inside `ghr` and `ghapi`; no lowercase `integration`, `master` or `staging` in any skill or command file (role words only; brief 1's own scan replaces this one); no `Coder` in a `gh` or `git` line; the go sentence names five acts; every `{{key}}` of the templates has a `fact` call and the reverse.
  - `tests/skills/test_release_scripts.py`: stub `gh` and temp git repos, one test per stop code and per phase, idempotency of each verb, dry-run writes nothing, scratch refusals (R-8.2), the notes-from-merge-commit case (R-2.10), the evidence is written on a stop (R-5.2).
  - Test 6 (in `test_release_protocol.py`): every `git` and `gh` command shape in C1 to C8 of R-2.3 appears on the page; the drift guard of R-9.3.
- **R-9.6 Existing tests that must change** (from the closeout commit pattern, enrichment; none of them I re-ran): `tests/core/test_how_we_work_routing_table.py` (`_OTHER_COMMANDS`, lines 26-37), `tests/recommend/test_routing_refresh.py` (`_POST_REFRESH_ADDITIONS`, line 37), `tests/skills/test_worker_contract.py` (`NEVER_AS_WORKER` line 978, the list text at line 89, and `WRITE_VERB_CLASSIFICATION` entries for each `git push|merge|add|commit` and `gh pr|api` line of `act.sh` and `verify.sh`, category `never-worker` or `read-only`), `tests/docs/test_branch_protection_rulesets.py` (merge-only key, R-3.4), and `tests/skills/test_primitive_dual_surface_lookup.py` only if SKILL.md names an installed skill path.

### 9.4 Registration for a new command and skill

- **R-9.7 The list** (closeout's commit touched 25 files; this is the subset that applies, enrichment unless a line says I checked):
  1. `src/superclaude/commands/release.md` (new, about 100 lines).
  2. `src/superclaude/skills/sc-release-protocol/` (SKILL.md, refs, templates, scripts).
  3. `src/superclaude/core/HOW-WE-WORK.md`: one row in the "Other commands" table, beside the closeout row at line 297 (checked), saying it is not `/sc:release-split` (that command is at lines 71, 236, 352, checked); the byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. The level table in `core/CLAUDE.md` is untouched.
  4. `src/superclaude/core/WORKER-CONTRACT.md:24` never-as-worker list, and the mirror line in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`.
  5. `docs/user-guide/commands.md` (table row near line 103, section near line 381, checked), `CHANGELOG.md`.
  6. Docs that name the procedure and must be re-read with the page: `CLAUDE.md:135`, `CONTRIBUTING.md:74`, `docs/developer-guide/documentation-index.md` (lines 32, 104, 170), `docs/developer-guide/README.md:58`, `docs/developer-guide/git-standards-protocols.md:595`, `docs/developer-guide/branch-protection.md`. `post-release.md:13` and `sc-post-release-protocol/SKILL.md:41` belong to brief 4.
  7. The tests of R-9.5 and R-9.6; `make sync-dev` then `make verify-sync`; never stage anything under `.claude/` except `settings.json`.
  8. No plugin mirror of the command or skill (sweep and post-release have none, enrichment). Add one later only with a byte-parity test.
  9. Server side, by the owner: the merge-only ruleset key (R-3.4).

### 9.5 Sizes

- **R-9.8 Ceilings and targets.** `SKILL.md` at most 127 lines (target 100: waves, call rules, a pointer to the page for stops, Will and Will Not). Command file about 100 (target 85; closeout's is 99). Scripts only where a step must be deterministic: `common.sh` about 120 lines, `verify.sh` about 300, `act.sh` about 200 (my estimates, UNVERIFIED; closeout's `settle.sh` is 1338 and `branch-landed.sh` 237, enrichment). Files: 11 in the skill directory (R-10.2), closeout has 13. Check: `test_release_protocol.py` asserts the two line caps and the file count at most 13.

## 10. File layout, command, modelled skills

- **R-10.1 Command.** `/sc:release`, file `src/superclaude/commands/release.md`. Usage:

```text
/sc:release prep <X.Y.Z>
/sc:release cut <X.Y.Z> --record <issue> [--dry-run] [--scratch <owner/repo>]
```

  Three flags, all on `cut`. `<X.Y.Z>` is bare semver (no `v`). `--record` is the parent issue number that holds the record (required for `cut`). No `--unattended` (WC-9), no override or skip flag (R-4.1), no `--resume` (a rerun resumes, R-6.1). STOP rules before activation print usage for: a missing mode word, a bad version, `cut` without `--record`, an unknown, repeated or valueless flag. Name check: `/sc:release-split` is a different job; the usage line and the routing row say so. Check: command test (R-9.5).
- **R-10.2 Skill directory** `src/superclaude/skills/sc-release-protocol/` (allowed tools `Read, Bash`; the session writes no file):

| File | What it does |
|---|---|
| `SKILL.md` (at most 127 lines) | Waves 0 to 3 (intake and preflight, open PR and checks, ask and merge, tag and merge-back and evidence), the call rules, the pointer to the page for stops, Will and Will Not |
| `refs/record.md` | the one place for the record: marker, JSON fields (R-1.3), why it is an issue comment, what the check cannot prove |
| `refs/rehearsal.md` | scratch setup list, cases C1 to C11, what cannot be rehearsed; read only with `--scratch` |
| `templates/release-pr-body.md`, `templates/mergeback-pr-body.md` | stubs `act.sh` fills for the two PR bodies |
| `templates/evidence.md`, `templates/result.md` | the evidence comment and the printed result block, rendered from `facts.env` |
| `scripts/common.sh` | sourced by both scripts: `roles` (the only reader of the identity file), `target_repo` and `REAL_REPO`, `ghr`, `ghapi`, `fact`, `stop`, `run` (executes or, in dry-run, prints), `tag_name`, the private `$WORK` directory and its exit trap |
| `scripts/verify.sh` | read-only. Subcommands: `roles`, `preflight`, `check-version`, `check-prep`, `record`, `checks`, `approval`, `go-text`, `merge-proof`, `tag-proof`, `mergeback-check`, `flowback`, `phase`. `PREFLIGHT_CHECKS` is the array of `check_*` functions preflight runs |
| `scripts/act.sh` | the only writer. Verbs: `open-pr`, `merge`, `tag`, `release`, `mergeback`, `mergeback-merge`, `evidence`. Each reads first and prints `already_final` when done |
| `scripts/banned-options.txt` | R-3.5 |

  Eleven files. Every script step prints one line `STEP <name> <ok|already_final|STOP> key=value ...`, so the model reads results, never raw command output. Check: file list pinned by `test_release_protocol.py`.
- **R-10.3 Models.** (1) `sc-closeout-protocol`, for the shape: a lean SKILL.md, scripts do every write as read, write, read back, one fixed result block printed last even after a STOP, a Will Not list, never a worker. Difference: release must ask the owner, closeout never asks. (2) `sc-pr-submit-protocol`, for the fork guard and the bounded check wait: `origin_ok` and `pr_target_ok` (`fsm.py:543,559`) are the model of `target_repo`, and its small single-purpose scripts are the model of one verb per write. Difference: no FSM, because the world is the state (R-6.1). (3) `sc-sweep-protocol`, for the read-only half: it shows a skill can be a thin reader over a deterministic command, which is `verify.sh`. I do not model `sc-issue-protocol` (242 lines, 38 files): the ceiling, not the model.

## 11. Open questions (recommendation and one line per answer)

- **Q-1 Where does the Release Candidate Record live?** Recommend: a comment on the parent issue, marker line plus one JSON block (R-1.2).
  - Issue comment: the skill reads it with one `gh issue view`; the evidence sits beside it; nothing changes the tested tree.
  - A file on a records branch: needs a branch and a PR per release and a second read path; the tested tree is still untouched.
  - Brief 2 chooses another form: only the `record` function in `verify.sh` and `refs/record.md` change; the field list stays the contract.
- **Q-2 Where does release-prep land?** Recommend: on DAILY before promotion, by `/sc:release prep` (R-2.1).
  - DAILY before promotion: the tested commit already holds the release content; nothing flows back.
  - A PR into STAGING after promotion: the first tested commit is not the promoted one, and the prep change has to flow back to DAILY.
  - After the go with a narrow re-check: voids the exact-commit rule, because the content changes after testing. Not recommended.
- **Q-3 One go or two?** Recommend one, before the merge, naming merge, tag, release and merge-back (R-4.3).
  - One go: the owner is asked once; every hold belongs before the merge, because after it RELEASE cannot change.
  - Two gos (second before the tag): one more ask after the merge proof; it can only delay the tag, not change the code.
- **Q-4 Build a runtime hook that refuses banned `gh` and `git` flags in a release session?** Recommend: not in v1.
  - No: the server rule (Q-5), `act.sh` and the tests carry the list; a raw command typed by a model is stopped only where a ruleset covers it.
  - Yes: adds about 60 lines plus tests and a session marker (the existing `launch-level-guard.sh` governs only claim-launched sessions, enrichment, so a new hook must avoid blocking ordinary squash merges of feature PRs); it would catch a raw `--admin` or `--squash` typed in a release session.
- **Q-5 Set `allowed_merge_methods: ["merge"]` on the RELEASE ruleset, and on the STAGING ruleset?** Recommend: yes for both, applied by the owner (R-3.4).
  - Yes: squash and rebase are refused for every client, including a click in the web page, which is how v6.1.0's PR 658 happened.
  - No: only the skill path and the written rule stop a squash, and the 658 mistake can recur by hand.
  - Fix PRs into STAGING may squash or not: brief 2's choice; a squash there still reaches DAILY through the merge-back.
- **Q-6 Write a revert recipe for a bad merge on RELEASE?** Recommend: no, forward fix only (R-6.3).
  - No: a bad untagged merge is replaced by the next candidate; no revert-of-a-merge hazard on the merge-back.
  - Yes: the page gets `git revert -m 1` steps plus a rule that the merge-back must then be skipped or reversed; more text, more risk.
- **Q-7 If the identity file is missing, fail or use defaults?** Recommend: fail loudly (`E-NO-ROLES`).
  - Fail: the skill ships only after brief 1's first slice, and no branch name is typed anywhere.
  - Defaults in `roles`: the skill works today, and one block of names exists in a script until brief 1 lands.
- **Q-8 Add root `VERSION`, `package.json` and `plugin.json` to `check-prep`?** Recommend: no (the brief says three places).
  - No: the same three places the page has always named.
  - Yes: one array entry each, but `package.json` says 4.1.7 today (enrichment), so the check fails until someone fixes it; that is its own issue.
- **Q-9 Keep a post-merge `Tests` push run before the tag (old G2) as a belt?** Recommend: no (R-2.4 table).
  - No: tag within a minute of the proof; equal trees mean the PR run already tested this tree.
  - Yes: 9 to 15 minutes more per release and one more stop code, for a case that never failed on a real release (enrichment).
- **Q-10 Order of work.** Recommend: brief 1's first slice first (STAGING exists, its ruleset, workflow triggers on it, the identity file), then this skill and the page together, then the Coder pin text.
  - That order: the page and the rehearsal can use real files.
  - Skill first with the temporary names block (Q-7 yes): faster, with one typed name list to remove later.

## 12. Deliberately left out

- A release calendar, an approvals workflow, a notification or reviewer-pinging system, and old-release maintenance (the brief rules them out).
- Running G5 (full suite), G6 (build), G7 (upgrade path) or G8 (owner-named checks) inside this skill: testing is release-testing's job; CI already runs the lint and sync targets.
- The post-merge `Tests` push-run wait (old G2): replaced by checks on the exact head plus tree equality (Q-9).
- A state file, a resume flag or an FSM: git and GitHub are the state and `verify.sh phase` reads them.
- A runtime PreToolUse hook for the banned flags (Q-4) and a revert recipe for a bad merge (Q-6).
- Any read or write in the Coder repo, and any Coder-side enforcement (report only; Coder cannot take rulesets).
- Flags: `--unattended`, `--force`, `--yes`, `--skip-*`, `--resume`, `--branch`, `--tag-only`. Three flags exist.
- A plugin mirror of the command and skill, a design doc under `docs/designs/`, a loader library or schema validator for the record (jq field checks only).
- A generic release-type framework: only the `type` field refusal and the three extension points of 0.3 exist.
- Merging the prep PR from the skill (it prints the command); closing issues named by the release; editing or deleting a GitHub release; generating release notes.
- Extra version places beyond the three (Q-8); candidate tags, per-release branches, a freeze of DAILY (shared rules).
- Fixing post-release's tag lookup, which may match `v1.4.1` against `v1.4.10` (UNVERIFIED, enrichment): brief 4.
- Applying or editing rulesets and repository settings: the owner does it; the skill only reads them.
