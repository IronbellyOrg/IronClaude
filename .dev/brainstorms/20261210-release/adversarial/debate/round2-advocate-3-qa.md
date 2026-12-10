# Round 2, Advocate 3 (V3, haiku:qa, QA lens)

Read-only debate file. Evidence tags: V1/V2/V3 = variant files; R1-A1/A2/A3 and R2-A1/A2 = the Round 1 and Round 2 advocate files; ENR-H = enrichment/history-and-coder-facts.md; "opened" = I opened or ran it this round (read-only commands and `gh api` GETs only); UNVERIFIED = I did not. ENR-H lines 11, 75 and 92 to 103 I opened; ENR-H:59, 65, 70 and 138 are quoted as the advocates cite them and were not re-opened. Repo root `/home/coder/workspaces/worktrees/IronClaude/release-skill`. Posted nothing, changed nothing outside this file.

## Steelman of the other positions

**Advocate 1, strongest form.** The person most likely to click squash is the owner, and the owner is also the admin: `.github/rulesets/protect-master.json:8` gives the Repository admin role a bypass in `pull_request` mode, and `branch-protection.md:20` says anything under the admin login can use it. PR 658 was exactly that (ENR-H:70). So a merge-only key placed in the SAME ruleset as that bypass may not bind the one account that needs binding. Advocate 1's fix, a separate ruleset with no bypass actor, is correct in principle, and his rule that an untested server control is not a control (rehearse one admin squash) is the right QA instinct. His merge-back rule is also right in spirit: bound the merge-back by what the staging fixes changed, not by "0 files".

**Advocate 2, strongest form.** A repository setting is not a ruleset, so there is no bypass actor to reason about, and the scratch repo already has both switched off. I confirmed that this round with a `gh api` GET: `clayphi/ironclaude-release-rehearsal-826` returns `squash false, rebase false, merge true`, and the current account has `admin: true` there. One admin `gh pr merge --squash` attempt on it therefore tests "does an admin get past the setting" today, with nothing to build. A ruleset cannot be rehearsed there (HTTP 403 on rulesets, ENR-H:11). He also saw that "may be merged once its CI is green" sits badly with the Coder monitor's own sentence, and that `fixes` is already a field brief 2 promises, so the merge-back rule can use it with no new field.

**Both, on the shape.** One script, five read-only subcommands, exactly two guarded writers, everything else typed from the page and pinned by the existing test. I proposed this shape in Round 1 as option (c) and both moved to it. Advocate 2 added two requirements I accept: the tag check must compare two independent sources, and a small page-equals-script check pins the merge and push lines.

**The point I take from each that I did not have in Round 1.** From Advocate 1: his Round 2 audit count. `WRITE_VERB_RE` (`tests/skills/test_worker_contract.py:2822-2825`) does not match `git tag` or `gh release`, so the two writers cost about two classification rows, and that settles the cost dispute between (a) and (c). From Advocate 2: the Coder monitor's own text says "A green proof is still necessary but not sufficient" (ENR-H:94, line 335 of the monitor), so a sentence that says "may be merged once its CI is green" contradicts the text the person reads next to it.

## Response to criticisms

Criticisms of V3 are taken from "Weaknesses found in V2 and V3" (R1-A1, items 6 to 12), "Weaknesses found in V1 and V3" (R1-A2, items 1, 5 to 8) and my own Round 1 concessions. I defend nothing out of loyalty.

| # | Criticism | Concede or rebut | Evidence |
|---|---|---|---|
| 1 | R1-A1 6, R1-A2 7: two goes (Go A before the merge, Go B before the tag) ask the owner twice, lengthen the window in which RELEASE holds an untagged commit, and change nothing | CONCEDE | V3 R-4.2 and the step table (variant lines 84 to 88, opened); V3's own P1 window (R-6.2) is the cost it did not price; ENR-H:138 says a scope decision after the merge changes no code. After the merge only the deterministic capture can change the outcome, so one go. |
| 2 | R1-A1 7: Go A is asked before the review state is read, so `REVIEW_REQUIRED` can void a go just given | CONCEDE | Variant step table lines 85 to 86: the review read is inside `merge`, after Go A. Fix: ask after `before` has printed `reviewDecision`, as both advocates now do. 6.0.0 waited about 10 hours for one approval (ENR-H:65, as cited by R1-A1; not re-opened). |
| 3 | R1-A1 8: refusing on `scorecard` and `open_blockers` is stricter than the owner's own decision (v6.0.0 accepted a failed G5) | CONCEDE | V3 R-1.1 `REC_NOT_GO` (variant line 57, opened); ENR-H:59. Final record has no `scorecard` and no `open_blockers`; G5 and G7 lines are shown, not judged. |
| 4 | R1-A1 9: the tag peel check in V3 R-6.3 is a tautology, because the tag is created at `<merge-sha>` and then compared with `<merge-sha>` | CONCEDE for V3 as written; the order is still right | V3 R-6.3 (variant line 232, opened) names one sha. The check only has value when creation uses a sha derived from git (RELEASE tip, `^2` equals the record commit) and the comparison uses GitHub's `mergeCommit.oid`, two sources. Advocate 2 states this requirement; I adopt it. |
| 5 | R1-A1 10, R1-A2 5: the preflight runs `uv run superclaude --version` and the generator on a detached checkout, so it builds an environment and runs candidate code in a step that claims to write nothing | CONCEDE | V3 R-2.4 (variant line 76, opened). `src/superclaude/cli/main.py:19` prints `__version__` (A1's fact, not re-opened), so the third version place adds nothing; `git show <commit>:<path>` reads need no checkout. |
| 6 | R1-A1 11: V3 has no merge-only server control (M4 "cannot catch squash") | CONCEDE, and the answer is not the one in the diff-analysis | Replaced by a repository-setting read in `before` (item 1 below). |
| 7 | R1-A1 12, my own concession 1: 350 to 450 script lines, about 50 tests, 45-key evidence block, ten subcommands | CONCEDE | Variant section 9d (lines 333 to 335, opened). Final: five read-only subcommands plus two writers, 12 stop codes (item 6), four record fields. |
| 8 | R1-A2 1: the single door gives argument accuracy, not never-do enforcement, because a typed `gh pr merge --squash` bypasses it | CONCEDE in general; REBUT only for the two permanent acts | A typed banned flag is stopped only by the server or by capture (V3 R-3.2, my Round 1). For the merge and the tag the door still does something a sentence cannot: it takes no sha, reads the record itself and runs check then act in one process. That is the whole reason I keep exactly those two. |
| 9 | R1-A2 6: release notes read from the working tree while prep-check uses a detached checkout | CONCEDE | My Round 1 concession 3; cited from the V3 step 7 `gh release create` line, not re-opened this round. Fix: `git show <merge-sha>:docs/releases/vX.Y.Z.md`. |
| 10 | R1-A2 8: `RELEASE_SCRATCH_REPO` is a runtime switch inside the script that holds the writes | CONCEDE | My Round 1 concession 6; the writers now sit in this script, so a repo switch would sit next to the merge. Final: name-swapped copy, no switch. |
| 11 | My Round 1 concession 2: the resume hole (after the merge RELEASE is not an ancestor of STAGING, so `PRE_ANCESTOR` refuses every rerun) | CONCEDE | V3 deliberately-left-out line 379 (opened) claims "a re-run resumes by itself"; it does not. A read-only `state` is the resume entry and the start refusal is skipped when `state` is past `NO_PR`. |
| 12 | Raised against V1 and V2, not V3, but it also hits V3: the merge-back subset rule uses `git diff --name-only <promoted_from> <candidate>` (V3 R-2.5) | CONCEDE (my own correction, new this round) | GitHub's changed-files list for a PR is a diff against the merge base with the base branch, so the PR can only contain what is on the RELEASE side since DAILY forked; a bound computed from `promoted_from` is almost always wider than that and rarely fires. `fixes` from the record is the non-vacuous bound (item 3). The three-dot behaviour is known GitHub behaviour; I did not run it, UNVERIFIED. |

## Settling the remaining differences

### 1. C-009 never-do stack

What I opened:
- `docs/developer-guide/release-procedure.md:97` already reads all four switches in one call: `gh api repos/IronbellyOrg/IronClaude --jq '{merge: .allow_merge_commit, squash: .allow_squash_merge, rebase: .allow_rebase_merge, auto: .allow_auto_merge}'`. Line 102 then requires only `merge` to be `true`. So the precondition on `allow_merge_commit` exists and the skill needs no new command, only a stricter reading of the same output.
- Live `gh api repos/IronbellyOrg/IronClaude` GET today: `merge true, squash true, rebase true, auto false`. So squash and rebase are on in production now, and a start check that refuses on them will refuse on day one until the owner switches them off.
- Scratch repo GET today: `merge true, squash false, rebase false, auto false`, my account `admin true`. One admin `gh pr merge --squash` attempt there is a real test of "does an admin get past a repository setting".
- `tests/docs/test_branch_protection_rulesets.py:83-96` pins each branch ruleset to exactly the rule types `deletion`, `non_fast_forward`, `pull_request` and to `bypass_actors == [_ADMIN_PR_BYPASS]`. A merge-only key would sit inside `pull_request` parameters next to that bypass; a separate no-bypass ruleset is a new JSON file, a new test, a new apply command in `branch-protection.md`, and cannot be rehearsed on the scratch repo (ENR-H:11, 403).
- DAILY practice: `git log --first-parent --since=2026-11-27 origin/integration` shows 194 merge commits and 0 single-parent commits (I ran it, same count as Advocate 2). Nothing under `src/superclaude` or `.github/workflows` calls a squash or rebase merge (grep). Orca and other outside tools: UNVERIFIED.

Answer. Repository settings, read by the skill, not a ruleset key. Reasons: no bypass actor exists to reason about (UNVERIFIED by test, which the scratch attempt settles), the page already reads them, nothing new to apply in a ruleset file, and the rehearsal can run today. The skill only READS and refuses (`SETTINGS`); it never writes a repository setting, because a settings change is an owner act that also reaches every DAILY feature PR. The owner's change is one line in the third PR (owner settings): "turn off squash and rebase merging on `IronbellyOrg/IronClaude`; DAILY has used merge commits only since 2026-11-27". `auto` is already false and rides in the same read.

The stack, in order: (i) the settings read in `before`, re-read by the `merge` writer; (ii) the two writers; (iii) capture (`^2` prints, `^3` empty) and the tag peel, which detect; (iv) the page's banned-option scan (`tests/docs/test_release_procedure.py:52,156-172`) pointed at `scripts/release.sh`, plus one assertion that only `merge` and `tag` contain `git push` or `gh pr merge`; (v) no hook now. Hook trigger: the scratch squash attempt succeeds as admin, or a typed banned flag is ever seen. I agree with Advocate 1 that a server control is only a control once tested, and I give him the test in its cheap form.

Final: repository settings `squash=false`, `rebase=false`, `auto=false` read by `before` (stop `SETTINGS`), owner switches them off, one admin squash attempt on the scratch repo as the test; no merge-only ruleset key.

### 2. C-012 Coder sentence

What I opened (ENR-H:92 to 103): the monitor runs daily at 06:00 UTC, pins `master` (the Coder follows untagged promotions by design: six since v6.1.0, PR 856), opens a bump PR it never merges, and its only merge sentence (line 335 of the monitor) reads "A green proof is still necessary but not sufficient - reviewers should require the AIDev02 contract build ... to pass before merging". A bot-opened PR's first CI attempt is `action_required` with zero jobs until a person re-runs it, and PR 601 merged with that check still red.

Judging the two candidate sentences:
- Advocate 1's clause 1, "may be merged once its CI is green": says green is enough. The monitor's own text says green is necessary, not sufficient, and a bot PR has no CI to be green. It contradicts the text beside it.
- Advocate 1's clause 2, "a bump to any other commit is not this release": reads as a hold rule on bumps the Coder is meant to follow, and it pre-judges A-001 (whether every promotion is a release).
- Advocate 2's values only: true, and nothing to evaluate.

Exact sentence (fixed text, one line in the result block, two values filled in): `Coder: the bump for this release pins <merge-sha> (tag vX.Y.Z); this skill reports it and does not touch or judge the Coder bump PR.`

Owner edit, listed as a handoff in PR 3 and never done by the skill: in the Coder monitor's PR text (line 335 of `.github/workflows/ironclaude-upstream-monitor.yml`), change "reviewers should require the AIDev02 contract build to pass before merging" to "do not merge while the AIDev02 contract build is red or has not been re-run by a person". That is the one place the hold rule can live, because it is the one text every bump PR carries.

Final: one fixed result-block line with the merge sha and tag as values and no condition; the hold rule goes into the Coder monitor text by an owner edit.

### 3. C-008 merge-back rule and the record

I changed my mind on this one, against my own Round 1 and against Advocate 1. Reasoning:

- The merge-back PR has head RELEASE and base DAILY. GitHub lists a PR's changed files as the diff from the merge base of the two branches, not from the base tip. So the list can only hold what the RELEASE side added since the branches forked, and that is already inside `git diff --name-only <promoted_from> <candidate>` (DAILY contains `promoted_from`, so the fork point is `promoted_from` or later). A bound built from `promoted_from` therefore passes almost everything and tells the person nothing. (Known GitHub behaviour; I did not run it, UNVERIFIED.)
- The page already reads that list: `release-procedure.md:178` is `gh pr view <m> ... --json files --jq '.files | length'`. The rule only changes what the number is compared with.
- A bound built from the record's `fixes` is not vacuous: it asks "does the merge-back carry only what release-testing wrote down". A fix that reached STAGING but was never recorded makes the merge-back change a file outside the list, and that is the right stop (`MB_FILES`: the record is incomplete or the merge-back carries something else).
- Advocate 2's subset (not "equal") fixes my Round 1 objection: a fix that already flowed to DAILY makes the PR smaller, never larger, so subset still passes. Empty `fixes` means the PR must change zero files, which is today's rule (`release-procedure.md:184`).
- Cost: `fixes` must be commit shas, not PR numbers, so the skill can run `git show --name-only` on each. A sha git does not know errors out and stops, so no separate `FIX_MISSING` code is needed.

What is asked of brief 2, in full: (1) the record is one comment on the record issue, first line a fixed marker, the newest such comment wins; (2) the four fields in the table below; (3) `fixes` lists the full sha of each commit added to STAGING after the promotion, empty when none; (4) `results` carries one line each for G5 and G7 (pass, fail, or waived with the owner's reason); (5) run the "RELEASE is an ancestor of STAGING" check at promotion time, so a test cycle is not spent before the release skill refuses (my Round 1 A-003). No `promoted_from`, `version`, `scorecard`, `open_blockers` or `type`.

Final: merge-back changed files must be a subset of the files changed by the recorded `fixes` commits, and zero files when `fixes` is empty; the record has four fields.

### 4. C-016 retire-data check

What I opened: `scripts/gen_retired_install_data.py:1-32`: names come from `git ls-tree` at each tag compared with the WORKING TREE, hashes from `git cat-file`, and `--check` exits 1 when the committed data differs; it needs every tag present and a checkout, and it runs through `uv run`. `src/superclaude/cli/install_retired_data.py:11` (read via the file head): `SOURCE_TAGS = ("v5.0.0", "v6.0.0", "v6.1.0",)`; `git ls-remote --tags origin 'v*'` today ends at `v6.1.0`. `tests/cli/test_install_retired_files.py:49-53`: `requires_tag` skips when `v5.0.0` is absent ("shallow clone or no tags fetched"); `:127-132` the equality test uses it. `.github/workflows/test.yml` has bare `actions/checkout@v4` steps (`:17`, `:62`, `:88`, `:156`) and a grep for `fetch-tags|fetch-depth` over the workflows finds only `boundary-guard.yml:43`. So the equality test very likely skips in CI (inferred from config, no CI log read). `requires_tag` and `_has_tag` appear in no other test file (grep), so `fetch-tags: true` would switch on only that one file's tag tests.

With no checkout in the preflight I withdraw the generator `--check`. It needs a working tree, all tags and the candidate's own code run through `uv run`, which is the "read-only preflight that is not read-only" problem I conceded in the criticisms table (item 5). The check that is left is the one the equality test cannot make: it regenerates from `SOURCE_TAGS` itself, so it can never see a missing NEWEST tag. In `before`: read `SOURCE_TAGS` with `git show <commit>:src/superclaude/cli/install_retired_data.py` and stop `PREP` unless the newest remote `v*` tag (exact refs, `^{}` lines dropped, version sort) is in it. Stale hashes are the prep PR's job: the page's prep step names `uv run python scripts/gen_retired_install_data.py --tag ... --check` for whoever prepares, and the data file header already says "Regenerate at release preparation" (file head, opened). The `fetch-tags: true` try is a cheap optional ask to the workflow slice (PR 3), not a skill requirement, and Advocate 2's own caveat applies: try it on one ordinary PR first.

Final: no generator run in the preflight; `before` requires the newest `v*` tag in `SOURCE_TAGS` by `git show`; hash equality is the prep PR's check, with `fetch-tags: true` as an optional workflow try.

### 5. Long waits

The page already types the wait twice as a read-only line: `gh pr checks <n> --repo IronbellyOrg/IronClaude --watch` (`release-procedure.md:82` for the release PR and `:179` for the merge-back PR, opened). The Bash tool in this session caps a foreground call at 600000 ms, and says a command run in the background keeps running across turns and re-invokes the session when it exits (tool description; not a repo file).

Answer, smallest form. The wait stays typed on the page, outside the script, because it is read-only and can be repeated at no cost. SKILL.md says one sentence: run the watch as a background command; if the session is cut off or the call times out, run `state` and then the same line again. Nothing hangs on the wait finishing, because the `merge` writer reads the checks itself before it merges and refuses (`CHECKS`) unless at least one check is listed and every listed check passed (the page already says to repeat until at least one check is listed, `:85`; the merge-back page line at `:184` deliberately accepts "no checks reported", and that difference stays). So a cut-off wait cannot lead to a merge on a half-read result. The same holds for a long wait on the second reviewer (6.0.0 waited about 10 hours for one approval, ENR-H:65 via R1-A1, not re-opened): the run stops at `REVIEW`, and the owner starts the same command again later; `state` says `PR_OPEN` and the run continues from there. No poll loop, no timer, no resume file.

Final: the CI wait is a typed read-only `--watch` line, run in the background and repeated after a cut-off; `state` is the resume entry and `merge` re-reads the checks itself.

### 6. Uncovered edge cases and stop codes

**My 15 Round 1 rows against design (c)** (rows from the V3 edge table, variant lines 341 to 357, opened). "Writer" means `merge` or `tag`; "state" means the read-only resume command.

| # | Edge case | Covered by | Not covered |
|---|---|---|---|
| 1 | Wrong-head merge | `merge` pins the record commit, refuses unless fresh `ls-remote` tip and `headRefOid` equal it | none |
| 2 | RELEASE moves between open and merge | `MERGE_SHAPE` (`^1` must equal the recorded tip) | detected after the merge, before the tag; not prevented; fix forward |
| 3 | Staging fix not yet in DAILY | `MB_FILES` subset rule | none |
| 4 | Merge-back conflicts on `CHANGELOG.md` | nothing in code | owner decides; one rehearsal case; no stop code (GitHub shows the conflict) |
| 5 | Tag exists | `TAG_EXISTS` in `before`; `state` reports `TAGGED` only if the peel matches | none |
| 6 | `v1.4.1` against `v1.4.10` | exact `refs/tags/` compare in `before` and `state` | post-release's substring fallback is brief 4 (my H3) |
| 7 | Prep typo after the go | `TIP_MOVED` | none |
| 8 | No CI on STAGING | the release PR has base RELEASE, so `Tests` runs (`test.yml:3-8`, opened); `CHECKS` stops an empty list | STAGING trigger is brief 1 (my H4) |
| 9 | `no checks reported` | `CHECKS` in `merge` | none |
| 10 | Tag created and pushed in one line | `tag` writer: create, compare two sources, push | none |
| 11 | `--delete-branch` with STAGING as head | writers never pass it; page scan bans it | STAGING needs a `deletion` rule from brief 1; `protect-master.json` already has one for RELEASE |
| 12 | Approval voided by a push | `REVIEW` read inside `merge` | none |
| 13 | Go given, then the tip moves | `TIP_MOVED` inside `merge`; the go prompt names the sha | none |
| 14 | `Closes #N` in the release PR | not this skill (closeout settles issues) | n/a |
| 15 | Two sessions at once | writers read before they write and end in `already_final`; `gh pr create` for the same head and base refuses a second open PR (known `gh` behaviour, I did not run it, UNVERIFIED) | no lock; left out |

Three gaps remain after (c): row 2 is detect-only, row 4 is an owner decision with no code, and every typed line (PR open, `gh release create`, merge-back merge, evidence comment) is covered by the page test and not by code. None is permanent: the first two happen before the tag, and the typed lines are recoverable or server-pinned (`--match-head-commit`, `--verify-tag`, `release-procedure.md:156`).

**Stop codes worth keeping: 12.** Each has one failing case that a stub `gh` and a temporary git repo can produce.

| Code | Stops when | The one failing case |
|---|---|---|
| `RECORD` | newest record comment missing, malformed or not `go` | a `go` comment followed by a `no-go` comment |
| `TIP_MOVED` | fresh STAGING tip or PR `headRefOid` differs from `commit` | a push to STAGING after the go |
| `NOT_ANCESTOR` | RELEASE tip is not an ancestor of STAGING (skipped once `state` is past `NO_PR`) | a commit on RELEASE that STAGING lacks |
| `TAG_EXISTS` | exact ref `refs/tags/vX.Y.Z` exists at the start | a tag left from a rehearsal; and `v1.4.10` present must NOT fire for `1.4.1` |
| `PREP` | `pyproject.toml` or `__init__.py` version differs from the argument, `[Unreleased]` not empty, notes file missing, or newest `v*` tag not in `SOURCE_TAGS` | pyproject says 6.2.0, `__init__` says 6.1.0 |
| `SETTINGS` | `squash`, `rebase` or `auto` is true, or `merge` is false | the live repo today (squash and rebase true) |
| `REVIEW` | `reviewDecision` not `APPROVED` or `mergeStateStatus` is `BLOCKED` | the author cannot approve (PRs 1229 and 1248 merged with no approving review, seed brief fact 10, opened) |
| `CHECKS` | no check listed, or any listed check not passed | `no checks reported` seconds after the PR opens |
| `MERGE_SHAPE` | after the merge: `^2` missing, `^3` present, `^1` not the recorded RELEASE tip, `^2` not the record commit, or trees differ | a one-parent squash on the scratch repo (PR 658 shape) |
| `TAG_PEEL` | local tag's peel differs from GitHub's `mergeCommit.oid`, or an existing tag points elsewhere; no push happens | a stub where the git-derived sha and the GitHub oid differ, and the stub log shows no push |
| `MB_FILES` | merge-back changed files not a subset of the `fixes` files | a content-carrying merge-back (the PR 1223 pattern) |
| `ORIGIN` | `origin` is not `IronbellyOrg/IronClaude`, or any remote names `SuperClaude-Org` | a second remote pointing at the upstream |

Cut from V3: `REC_VERSION`, `REC_SHA_FORM`, `FIX_MISSING`, `PROMO_BASE` (folded into `RECORD`, `TIP_MOVED` or git errors), `PRE_MERGE_SETTING` (into `SETTINGS`), the `VERIFY_*` codes (into `MERGE_SHAPE`), `MB_CONFLICT` (owner decision, no code), and `PRE_OPENPR`. G9 never caught anything on record (seed brief fact 7), so the count of open PRs into STAGING becomes one information line at the go prompt, not a stop. V3's R-1.1 and R-1.7 alone named 14 start codes (variant lines 56 to 68, opened); V2 named 14 in total (my Round 1 count from V2 R-4.1; not re-opened).

Final: the two writers plus `state` leave three small gaps (RELEASE moving is detect-only, a merge-back conflict is the owner's, typed lines are pinned by the page test); keep 12 stop codes, each with one failing case.

## Final record fields

Four fields, down from V3's seven and V2's six. The record is one comment on the record issue; its first line is a fixed marker; the newest such comment wins (so a late `no-go` after a `go` refuses). The skill never writes or edits it.

| Field | What it is | Used by |
|---|---|---|
| `commit` | the full 40-hex sha release-testing tested; the only value ever pinned | `before`: fresh `git ls-remote` STAGING tip must equal it (`TIP_MOVED`), RELEASE tip must be its ancestor (`NOT_ANCESTOR`), version, changelog, notes and `SOURCE_TAGS` are read at it with `git show` (`PREP`). `merge`: PR `headRefOid` must equal it, and it is the `--match-head-commit` value (`TIP_MOVED`). `merged`: `^2` of the merge commit must equal it (`MERGE_SHAPE`). The go prompt shows it. |
| `decision` | `go` or `no-go` | `before`: anything but `go` in the newest record stops (`RECORD`). |
| `fixes` | list of full commit shas added to STAGING after the promotion; empty when none | `back`: merge-back changed files must be a subset of the files these commits changed, and zero files when empty (`MB_FILES`). Shown at the go prompt. |
| `results` | free text, one line each for G5 (suite) and G7 (upgrade path): pass, fail, or waived with the owner's reason | The go prompt only. Never parsed, never a stop. Copied into the evidence comment. |

Dropped from V3 and why: `version` (the argument is the version, and `PREP` reads it at `commit`), `scorecard` and `open_blockers` (they re-judge the owner's go, criticism 3), `promoted_from_sha` (nothing uses it now, item 3).

## Where the three positions stand now

A1 and A2 columns are taken from their Round 2 files (R2-A1 final stance table, R2-A2 final stance table); A3 is this file.

| Point | A1 | A2 | A3 | Agreed? |
|---|---|---|---|---|
| S-002 / C-005 / X-001: who types the writes | (c): one script, five read-only subcommands, two writers `merge` and `tag`; fallback to (a) plus three fixes if the others settle there | (c), same; adds two-source tag check and a page-equals-script substring check | (c), same; accept both of A2's additions | YES, all three |
| C-009: never-do stack | merge-only key in its OWN ruleset with no bypass actor, plus one admin squash attempt on the scratch repo | repository settings `squash` and `rebase` off, read by the page's check; a ruleset key optional; no ruleset rehearsal (cannot run) | repository settings `squash`, `rebase`, `auto` off, read by `before` (`SETTINGS`); skill reads and refuses, never writes; no ruleset key; one admin squash attempt on scratch | NOT YET. A2 and A3 agree. A1 to answer. Note: the scratch repo cannot hold rulesets (ENR-H:11) and has both settings off, so A1's own rehearsal step, as it can run today, tests the repository setting, not his ruleset |
| C-012: Coder sentence | one sentence, values plus "may be merged once its CI is green; a bump to any other commit is not this release" | values only, both clauses cut; owner edits the monitor text | values plus a fixed tail ("reports it and does not touch or judge the Coder bump PR"); same owner edit | NEARLY. A2 and A3 agree. A1 to drop the two clauses; his first clause contradicts the monitor's own "necessary but not sufficient" text (ENR-H:94) |
| C-016: retire data | newest `v*` tag must be in `SOURCE_TAGS`; no generator run; page sentence that the equality test needs tags | same, plus ask the workflow slice to try `fetch-tags: true` | same check; withdraw my generator `--check`; `fetch-tags` is an optional try, not a skill requirement | YES on the check. `fetch-tags` is open but outside the skill |
| C-003 / X-007: G5 and G7 | record carries one result line each, shown at the go prompt, not judged | same | same (the `results` field) | YES |
| C-014: resume | read-only `state` with five states plus idempotent writers | same | same; the start refusals are skipped once `state` is past `NO_PR` | YES |
| C-008: merge-back rule | subset of `git diff --name-only <promoted_from> <candidate>` | subset of the files of `fixes`, unless brief 2 adds `promoted_from` | subset of the files of the recorded `fixes` commits, zero when empty; drop `promoted_from` | NOT YET. A2 and A3 agree; A1 to answer. My argument: the PR's file list is already a diff against the merge base, so the `promoted_from` bound passes almost everything |
| C-002: record fields | six fields, trust `decision: go`, show the scorecard | six fields, same trust | four fields: `commit`, `decision`, `fixes`, `results` | PARTLY. Same principle (trust the go, show the results); the count differs (6, 6, 4) |
| C-013: rehearsal | name-swapped scratch copy, no switch in production script; `--check` on the read half; one seeded failure per kept stop code | same copy; seeded refusal per writer; read-only codes by stub tests | same copy; stub tests for the read-only codes, live cycles for the two writers, the merge-back and the squash attempt | MOSTLY. The mechanism is shared; the live cycle count is not fixed |

## Updated assessment

1. Shape: `/sc:release <X.Y.Z> --record <issue> [--check]`. Five files: command file (about 100 lines), `SKILL.md` (at most 127), one `scripts/release.sh`, a go-prompt template and a result-block template. One mode, one read-only flag, nine H2 headings and eight anchors on the page unchanged.
2. `release.sh` has read-only `state`, `before`, `merged`, `tagged`, `back` and exactly two writers, `merge` and `tag`. Neither takes a sha or an option. Each reads before it writes and prints `already_final`, so a rerun repeats nothing. `state` is the first call and the resume entry.
3. `merge` reads the record `commit`, refuses unless a fresh `git ls-remote` STAGING tip and the PR `headRefOid` both equal it, re-reads settings, review and checks, runs the pinned `--merge --match-head-commit`, then the capture. `tag` derives the merge sha from git, creates the annotated tag, compares its peel with GitHub's `mergeCommit.oid` (a second source), and only then pushes.
4. Typed from the page and pinned by the existing test: release PR open, `gh pr checks --watch` (in the background, repeated after a cut-off), `gh release create --verify-tag` with notes from `git show <merge-sha>:...`, merge-back PR and its pinned merge, one evidence comment on the record issue.
5. Record: four fields (`commit`, `decision`, `fixes`, `results`), newest comment wins. Merge-back changed files must be a subset of the files of the `fixes` commits. One go, asked after the approval is read; G5 and G7 lines shown, not judged.
6. Never-do: repository settings `squash`, `rebase`, `auto` off, read by `before` (the skill never writes them; the owner switches them off, and one admin squash attempt on the scratch repo tests that it binds); the two writers; capture and tag peel; the page's banned-option scan extended to `release.sh`. No hook until a typed banned flag is seen or the scratch squash succeeds.
7. Checks read the candidate by `git show` and need no checkout. `PREP` also requires the newest `v*` tag in `SOURCE_TAGS`; hash equality is the prep PR's check.
8. Twelve stop codes, each with one failing case. Fix forward by default; a revert is the owner's separate decision, with the warning that the merge-back carries it into DAILY. Coder: one fixed line with the merge sha and tag as values, plus an owner edit of the Coder monitor text.
9. Three PRs, each green alone: page and test; skill, script and registration; owner settings (squash and rebase off, optional `fetch-tags`, Coder text). Rehearsal: name-swapped scratch copy, no switch in the production script, stub tests for the read-only codes, live cycles for the two writers, the merge-back and the squash attempt. Script size about 260 to 300 lines (Advocate 1's estimate, UNVERIFIED).

## Changed positions since Round 1

| Point | Round 1 | Round 2 | Why |
|---|---|---|---|
| C-009 never-do stack | V3 mechanisms plus an owner-applied `allowed_merge_methods: ["merge"]` key (conf 62) | Repository settings `squash`, `rebase`, `auto` off, read by `before`; no ruleset key (conf 66) | The key would sit beside the admin bypass (`protect-master.json:8`, `branch-protection.md:20`) and cannot be rehearsed on the scratch repo (ENR-H:11); a repository setting has no bypass actor, the page already reads it (`release-procedure.md:97`), and the scratch repo has it off with `admin: true` (GET today). Live production has squash and rebase on, so the owner must switch them off |
| C-008 merge-back rule | subset of `git diff --name-only <promoted_from> <candidate>` (conf 70) | subset of the files of the recorded `fixes` commits; `promoted_from` dropped (conf 68) | The PR file list is already a diff against the merge base, so the `promoted_from` bound almost never fires (UNVERIFIED by run). `fixes` is non-vacuous and brief 2 already promises it (brief 03 section 4, opened). `release-procedure.md:178` shows the page reads the file list |
| C-002 record fields | seven fields including `scorecard`, `open_blockers`, `promoted_from_sha`, `version` (conf 55) | four fields: `commit`, `decision`, `fixes`, `results` (conf 66) | Criticism 3 (re-judging the owner's go, ENR-H:59 as cited); `version` is read at `commit`; `promoted_from` unused after the C-008 change |
| C-016 retire data | run `gen_retired_install_data.py --check` (conf 60) | newest tag in `SOURCE_TAGS` by `git show`; no generator run (conf 66) | The generator needs a working tree, every tag and `uv run` of candidate code (script lines 16-21, opened), all of which the read-only preflight avoids; `requires_tag` skips in CI (`test_install_retired_files.py:49-53`, no `fetch-tags` in `test.yml`) so the prep PR carries the hash check |
| C-012 Coder sentence | two advisory page sentences including a tag condition (conf 55) | one fixed result-block line with sha and tag as values, plus an owner edit of the Coder text (conf 62) | The monitor's own text says green is "necessary but not sufficient" (ENR-H:94); a bot PR has no CI until a person re-runs it; the Coder follows untagged promotions (ENR-H:75) |
| S-002 / C-005 / X-001 | NEW hybrid H: read-only checks plus two guarded writers (conf 58 to 60) | the same, now agreed by all three (conf 62) | Audit cost of a writer script is about two rows (`test_worker_contract.py:2822-2825`, per A1 and A2, opened by both) |
| C-014 resume | `state` with five states (conf 72) | the same, plus start refusals skipped once `state` is past `NO_PR` (conf 72) | My Round 1 concession 2 (the resume hole) |
| Stop codes | 14 start codes in V3, a table of about 25 (conf 55) | 12 codes, each with one failing case (conf 64) | Criticism 7 (size); `PRE_OPENPR` becomes an information line because G9 never caught anything (seed brief fact 7) |
| Tag order and two sources | create, peel, push in one script (conf 85) | the same order, but the creation sha comes from git and the comparison sha from GitHub (conf 85) | Criticism 4: one source makes the check a tautology |
| Go count | two goes (V3) (conf 40) | one go, asked after the approval is read (conf 70) | Criticisms 1 and 2 |
| All others in my Round 1 table (S-001, S-003 to S-005, C-001, C-004, C-006, C-007, C-010, C-011, X-002 to X-010) | as in Round 1 | unchanged | No new fact this round touches them |

### Shared assumptions A-001 to A-005

- **A-001:** unchanged (QUALIFY). It is why the Coder sentence carries values and not a tag condition.
- **A-002:** unchanged (QUALIFY). One fact added: `SETTINGS` and `REVIEW` will both fire on the first real run (squash and rebase are on today, and the owner cannot approve their own release PR), so the owner should expect two stops before the first merge.
- **A-003:** unchanged (QUALIFY): keep the start refusal, skip it once `state` is past `NO_PR`, and ask brief 2 to run it at promotion.
- **A-004:** unchanged (QUALIFY), one condition added: a green release PR run does not cover tests marked `requires_tag` (the retire equality test and the 5.0.0 upgrade tests), because the checkout has no tags.
- **A-005:** unchanged (QUALIFY): open the PR from STAGING, pin from the record, never `--delete-branch`; STAGING needs a `deletion` rule from brief 1.

<!-- END -->
