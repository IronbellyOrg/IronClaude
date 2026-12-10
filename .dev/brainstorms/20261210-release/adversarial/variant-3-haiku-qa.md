# /sc:release requirements specification, variant 3 (QA lens)

Persona: QA (haiku:qa is a label only; no model was set). Written 2026-12-10, read only, for Brief 3 of the release plan. Lens: every requirement says how it is proven. Every stop, refusal and never-do item names the failing case and the check that catches it.

**Conventions.** Roles are DAILY, STAGING, RELEASE. In command lines `<DAILY>`, `<STAGING>`, `<RELEASE>` are filled by the script from the identity file of brief 1 (its format is not decided, UNVERIFIED); until it ships, one function in the script holds the three names and a test fails if they appear anywhere else in the skill. `<tag>` is `vX.Y.Z`. A requirement is `R-<item>.<n>` and ends with `Check:`.

**Facts I read in the files this session** (each cited again where used): `.github/workflows/test.yml:3-8` runs `Tests` on pushes and PRs for the two current branches only; `docs/developer-guide/release-procedure.md:148-154` creates and pushes the tag in one line and checks the tag commit only after the push; `tests/skills/test_worker_contract.py:2822-2825` `WRITE_VERB_RE` matches `git add|commit|push|merge|stash|update-ref|worktree add|remove` and `gh pr|api`, and does not match `git tag`, `git rebase` or `gh release`; `src/superclaude/skills/sc-post-release-protocol/SKILL.md:71` falls back to "the tag whose name contains it"; `src/superclaude/cli/install_retired_data.py:11` lists `SOURCE_TAGS`; `tests/docs/test_release_procedure.py:194` and `:208` pin 8 Contents anchors and 9 H2 headings by prefix only (`:197-210`); closeout is 127 lines (skill) and 99 lines (command). Everything taken from the two enrichment files and not re-read is marked UNVERIFIED where it carries weight.

**Stale version holders (checked).** Besides `pyproject.toml:7` and `src/superclaude/__init__.py:8` (both `6.1.0`), `package.json:3` says `4.1.7`, `.claude-plugin/plugin.json:3` says `4.3.0` and `VERSION` says `3.7`. The procedure never touches them. See open question 8.

## Shape of the skill

**Command.** `/sc:release <X.Y.Z> --record <N> [--preflight]`
- `<X.Y.Z>` is the bare version. The script adds the `v`.
- `--record <N>` is the issue on the origin repo that holds the Release Candidate Record. Required, so a go is never found by guessing.
- `--preflight` runs steps 0 and 1 (read only), prints the result block and stops. That is the dry run (item 8).
- Not offered: `--unattended` (a release is all outward actions, worker contract WC-9), `--repo`, `--base`, `--force`, `--admin`, `--tag`. The repo is always `origin`, which must be the fork.

**File layout** (all under `src/superclaude/`):

| Path | What it does |
|---|---|
| `commands/release.md` (about 95 lines) | Frontmatter, usage, boundary list, "never as a worker", points at the skill |
| `skills/sc-release-protocol/SKILL.md` (at most 127 lines) | The waves, the two owner goes, the result block, the Will Not Do list |
| `skills/sc-release-protocol/refs/stops.md` | One table: stop code, check, who decides, what to ask (item 4) |
| `skills/sc-release-protocol/refs/rollback.md` | Item 6 by phase, loaded only on a stop |
| `skills/sc-release-protocol/scripts/release.sh` | Subcommands `roles`, `record`, `preflight`, `open`, `merge`, `verify`, `tag`, `mergeback`, `evidence`, `check`. The only place a write command is typed. Each prints one line `<STEP> <status> key=value ...` like `settle.sh` |
| `skills/sc-release-protocol/templates/evidence.md` | The fixed evidence block (stub first, "every key stays, none is added") |
| `skills/sc-release-protocol/templates/pr-release.md`, `pr-mergeback.md` | PR bodies |

No LICENSE or PROVENANCE file: nothing is adopted. No second script: one script with subcommands, as `settle.sh` does.

**Skills modelled.**
1. `sc-closeout-protocol`: lean SKILL.md under 127 lines, scripts do every write as read, write, read back, one fixed result block printed even after a STOP, never as a worker, a test caps the command file at 100 lines.
2. `sc-pr-submit-protocol`: its `finish-merge.sh` shows the shape of a merge-adjacent script (one stdout line, a `FAIL <reason>` token, exit code, no hidden writes), and its `origin_ok` family (`src/superclaude/pr_submit/fsm.py:543-650`, UNVERIFIED beyond the enrichment note) is the model for the fork check. Not modelled: its poll loop and fix loop (release must never push fixes).
3. `sc-sweep-protocol` only for the shape of `--preflight`: run once, print counts, change nothing.

## 1. Refusal rule and the exact-commit check

**Where the record lives.** One comment on the record issue `<N>` (the parent issue of release-testing), a fenced block whose first line is `RELEASE-CANDIDATE-RECORD v1`. The newest such comment wins. It is a comment, not a file, because a file committed to STAGING would change the tip it describes. Brief 2 settles the real form; if it chooses a file elsewhere, only `release.sh record` changes. This is handoff point H1 in the list at the end of item 9.

**Fields the skill reads** (seven; the rest of the record is release-testing's business, so it may add fields freely):

| Field | Form | Used for |
|---|---|---|
| `version` | `X.Y.Z` | must equal the argument |
| `candidate_sha` | 40 hex | the exact commit; the only value ever pinned |
| `decision` | `go` or `no-go` | refusal |
| `scorecard` | `PASS` or `FAIL` | stands in for G5, G6, G7, G8 (item 2) |
| `open_blockers` | integer | refusal when above 0 |
| `promoted_from_sha` | 40 hex | DAILY commit that was promoted |
| `fixes` | list of `<PR>:<sha>` | fixes merged into STAGING after promotion; may be empty; drives the merge-back check |

**Requirements**
- R-1.1 The run refuses, writes nothing anywhere and prints status `refused` with one code, when any of these fails. Check: `test_release_script_refuses[<code>]`, one case per code, run against a temporary git repo and a stub `gh` (item 9).
  - `REC_MISSING` no record comment on `<N>`; `REC_BAD` a field is absent or malformed.
  - `REC_NOT_GO` newest record has `decision` other than `go`, or `scorecard` other than `PASS`, or `open_blockers` above 0.
  - `REC_VERSION` record `version` differs from the argument.
  - `REC_SHA_FORM` `candidate_sha` is not 40 hex (an abbreviated sha is refused, because an abbreviation can match a different commit).
  - `TIP_MOVED` `git ls-remote origin refs/heads/<STAGING>` first column differs from `candidate_sha`. This is a fresh remote read, never the local `origin/<STAGING>` ref.
  - `FIX_MISSING` a sha in `fixes` is not an ancestor of `candidate_sha` (`git merge-base --is-ancestor`).
  - `PROMO_BASE` `promoted_from_sha` is not an ancestor of `candidate_sha`.
- R-1.2 "Exact commit" means: the remote STAGING tip, the record's `candidate_sha` and the release PR's `headRefOid` are the same 40 characters. The skill re-reads the remote tip immediately before each outward step (open, merge, tag). Failing case: a fix PR merges into STAGING after the go. Check: `test_tip_reread_before_each_outward_step` moves the stub remote between steps and expects `TIP_MOVED` at the next step, with the earlier steps' writes untouched.
- R-1.3 The merge pin is `candidate_sha` from the record. It is never read back from the PR. Failing case: the PR head moved, the agent reads the new head and pins it, and the guard is void. Check: `test_merge_pin_comes_from_record` (the script's `merge` subcommand takes no sha argument) and rehearsal cycle C (seeded push after the PR is opened).
- R-1.4 A newer `no-go` comment after a `go` refuses. Failing case: a late finding. Check: `test_newest_record_wins`.
- R-1.5 The record is evidence, not authority. A merge still needs the owner's go (R-4.2). The go prompt shows `candidate_sha` and the record comment URL so the owner sees what the agent read. Cannot catch: a forged record comment. Check: `test_go_prompt_names_sha_and_record` pins the prompt text.
- R-1.6 The skill never writes or edits the record. Its only GitHub writes are the PRs, the merge, the release and the one evidence comment. Check: `test_script_write_verbs_allowlist` (item 3).
- R-1.7 Start-time refusals that do not concern the record, same form as R-1.1: `PRE_ORIGIN` (origin is not `IronbellyOrg/IronClaude`, or any remote URL contains `SuperClaude-Org`), `PRE_ANCESTOR` (RELEASE is not an ancestor of STAGING: a change landed on RELEASE that STAGING lacks, or the previous release was not merged back), `PRE_TAG` (tag exists locally or on origin, compared as the exact ref `refs/tags/<tag>`), `PRE_PREP` (prep-check fails, item 2), `PRE_OPENPR` (an open PR has base STAGING), `PRE_MERGE_SETTING` (`allow_merge_commit` is not true). Check: one `test_release_script_refuses[<code>]` case each, and rehearsal cycle A (item 8).

## 2. The steps in order, verdicts on G1 to G9, and where release-prep lands

**Where release-prep lands (the decision everything else hangs on).** A change after release-testing's go changes the tested commit, so the rule is: release-prep (version in three places, changelog cut, release notes, retire data) is in the candidate commit before the go. The release skill edits no file. It only checks (`prep-check`, below).
- R-2.1 Prep lands as an ordinary PR before `decision=go`: preferably into DAILY before the promotion (the promoted commit then carries it), otherwise as the first PR into STAGING before the tests start. Brief 2 owns which. This skill's contract is only "prep is in `candidate_sha`". Check: `test_prep_check_*` (below) and rehearsal cycle B (seeded prep fix after the go).
- R-2.2 A fix PR into STAGING after prep adds its changelog line to the `[X.Y.Z]` section, never to `[Unreleased]`. Failing case: the v5.0.0 PR 350 pattern (entry under `[Unreleased]`, caught only because G4 ran after it). Check: prep-check requires `[Unreleased]` empty on the candidate.
- R-2.3 Any push to STAGING after the go, even one prep typo, gives a new tip, so `TIP_MOVED` refuses and release-testing must issue a new record. No "narrow re-check" path exists. Check: `test_prep_change_after_go_refuses`.
- R-2.4 `release.sh preflight` runs `prep-check` on a detached checkout of `candidate_sha`: `pyproject.toml` version, `__init__.py` version and `uv run superclaude --version` all equal `X.Y.Z` (no test compares the first two today; this is the check); `## [Unreleased]` is empty and `## [X.Y.Z] - <date>` follows it; `docs/releases/vX.Y.Z.md` exists and is non-empty; `uv run python scripts/gen_retired_install_data.py --tag vPREVIOUS --check` exits 0 for the previous tag and every older tag in `SOURCE_TAGS` (`install_retired_data.py:11`). Check: `test_prep_check_version_mismatch`, `test_prep_check_unreleased_not_empty`, `test_prep_check_notes_missing`, `test_prep_check_retire_stale`.

**Steps in order** (each ends in one script line; the session never types a write command):

| # | Step | Writes? |
|---|---|---|
| 0 | `roles`, `record`: read names and the record; apply R-1.1 | no |
| 1 | `preflight`: R-1.7, prep-check, G1, G9. `--preflight` stops here | no |
| 2 | `open`: PR from STAGING into RELEASE with `templates/pr-release.md`; record `candidate_sha` and the RELEASE tip; wait for checks (G2) | PR |
| 3 | Go A (owner, in chat): merge scope (R-4.2) | no |
| 4 | `merge`: re-read tip, merge setting, review state; the one merge command | merge |
| 5 | `verify`: capture block, parents, trees. Stop before the tag on any mismatch | no |
| 6 | Go B (owner, in chat): tag, push tag, GitHub release, merge-back PR | no |
| 7 | `tag`: create locally, verify the peeled commit, push, GitHub release | tag, release |
| 8 | `mergeback`: RELEASE into DAILY by PR, merged as a merge commit | PR, merge |
| 9 | `evidence`, `check`: post the block, check its shape, print the handoff to post-release | comment |

**Verdicts on G1 to G9** (history from the enrichment file: G4, G5, G7 each caught something once; G2 never failed on a real release and cost 9 to 15 minutes after the merge; G1, G3, G6, G9 caught nothing on record):

| Gate | Verdict | What replaces it, and the failing case |
|---|---|---|
| G1 fork target | stays; script constant checked in `preflight` | `PRE_ORIGIN`. Failing case: a second remote pointing at the upstream parent. Check: `test_preflight_refuses_upstream_remote` |
| G2 CI on the exact commit | moves before the merge | Step 2: `gh pr checks` lists at least one check and every check passes, on the recorded head. No run is no-go (`NO_CHECKS`), the newest attempt decides, a run for another sha or a `workflow_dispatch` run is no pass, wait at most 30 minutes. The merge commit's own push run is not awaited: the tree equality in step 5 ties it to the tested tree. Check: `test_checks_*` (none, empty-then-some, failed, other sha) |
| G3 version consistency | moves before the merge (it already was); becomes part of prep-check | R-2.4. Failing case: pyproject says 6.2.0, `__init__` says 6.1.0 |
| G4 changelog cut | same | R-2.4, R-2.2 |
| G5 full local suite and gates | now covered by release-testing | Release reads `scorecard=PASS` and re-runs nothing. Gap if brief 2 does not list the suite as non-waivable: handoff H2 |
| G6 package builds | dropped from release | Never caught anything. Brief 2 may list `uv build`; release neither runs nor checks it |
| G7 upgrade path | now covered by release-testing | Same as G5; it caught a real defect at v6.0.0, so H2 requires it as a non-waivable check |
| G8 release-specific checks | now covered by release-testing | They become tests in the scorecard; release has no G8 |
| G9 no open PR meant for this release | stays; mechanical; before the merge | `PRE_OPENPR`: any open PR with base STAGING is a fix in flight. A PR into DAILY is by definition not this release. Check: `test_preflight_refuses_open_pr_into_staging_role` |

**Exact command lines** (adapted from `release-procedure.md:77-102,141-184`; the script holds them, the page shows them; `<c>` is `candidate_sha`):

```bash
# step 0 and 1 (read only)
git fetch origin --tags --prune
git ls-remote origin refs/heads/<STAGING>
git merge-base --is-ancestor origin/<RELEASE> origin/<STAGING>
git ls-remote --tags origin refs/tags/<tag>
git tag --list <tag>
gh pr list --repo IronbellyOrg/IronClaude --state open --base <STAGING> --json number --jq length
gh api repos/IronbellyOrg/IronClaude --jq '{merge: .allow_merge_commit, squash: .allow_squash_merge, rebase: .allow_rebase_merge, auto: .allow_auto_merge}'
# step 2
gh pr create --repo IronbellyOrg/IronClaude --base <RELEASE> --head <STAGING> --title "chore(release): X.Y.Z" --body-file <body-file>
gh pr view <n> --repo IronbellyOrg/IronClaude --json headRefOid --jq .headRefOid      # must equal <c>
git rev-parse origin/<RELEASE>                                                          # <release-tip>
gh pr checks <n> --repo IronbellyOrg/IronClaude --watch                                 # repeat until it lists a check
# step 4
gh pr view <n> --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateStatus --jq '{reviewDecision, mergeStateStatus}'
gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <c>
# step 5
gh pr view <n> --repo IronbellyOrg/IronClaude --json state,baseRefName,headRefName,headRefOid,mergeCommit
git fetch origin --tags
git rev-parse --verify -q <merge-sha>^2 ; git rev-parse --verify -q <merge-sha>^3     # hash ; nothing, exit 1
git rev-parse <merge-sha>^1 <merge-sha>^2                                               # <release-tip> <c>
git rev-parse <merge-sha>^{tree} <c>^{tree}                                             # equal
# step 7 (the local create and check come BEFORE the push; the page does it after)
git tag -a <tag> <merge-sha> -m "Release <tag> - <short description>"
git rev-parse <tag>^{commit}                                                            # must print <merge-sha>
git push origin refs/tags/<tag>
git ls-remote origin 'refs/tags/<tag>^{}'                                               # must print <merge-sha>
gh release create <tag> --verify-tag --repo IronbellyOrg/IronClaude --title "<tag> - <short description>" --notes-file docs/releases/vX.Y.Z.md
# step 8
git merge-base --is-ancestor <merge-sha> origin/<DAILY>                                 # exit 0: already merged back, stop here
gh pr create --repo IronbellyOrg/IronClaude --base <DAILY> --head <RELEASE> --title "chore(release): merge <RELEASE> into <DAILY> after X.Y.Z" --body-file <body-file>
gh pr view <m> --repo IronbellyOrg/IronClaude --json headRefOid,files --jq '{head: .headRefOid, files: [.files[].path]}'
gh pr checks <m> --repo IronbellyOrg/IronClaude --watch
gh pr view <m> --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateStatus --jq '{reviewDecision, mergeStateStatus}'
gh pr merge <m> --repo IronbellyOrg/IronClaude --merge --match-head-commit <head-sha>
git fetch origin && git merge-base --is-ancestor origin/<RELEASE> origin/<DAILY>        # exit 0
```

- R-2.5 Merge-back file rule (this changes the old "zero files" rule, `release-procedure.md:184`): the files the merge-back PR changes must be a subset of the files changed by the staging fixes (`git diff --name-only <promoted_from_sha> <c>`, computed in the script) and must be empty when `fixes` is empty. Anything else is stop `MB_FILES`. Failing case: a content-carrying sync done as a plain merge (PR 1223 pattern). Check: `test_mergeback_files_subset`, rehearsal cycle D.
- R-2.6 The merge-back PR head is RELEASE and its base is DAILY, merged with `--merge --match-head-commit`. Check: `test_script_merge_lines_are_exact`.
- R-2.7 Handoff to post-release is the printed line `/sc:post-release <tag>` plus `tag`, `merge_sha`, `version` in the evidence block. It runs only after merge-back is confirmed (`origin/<RELEASE>` ancestor of `origin/<DAILY>`), because post-release cuts its branch from DAILY, and a branch without the merge-back carries old version metadata and raises a false release-integrity finding (`release-procedure.md:195`; PR 866 reported the same for a missed merge-back, UNVERIFIED at source). Check: `test_handoff_only_after_mergeback`.

## 3. The never-do list and its enforcement

**Mechanisms** (each is named so a failing case can point at one):
- **M1 Single-door script.** `release.sh` is the only file that types a write command. It builds each one from constants and takes no pass-through arguments, so the session cannot add `--squash`. Catches: a session that follows the skill. Cannot catch: a session or person that types a command outside the script.
- **M2 Source-scan tests** in `tests/skills/test_release_protocol.py`, copying the pattern of `test_banned_merge_options` (`tests/docs/test_release_procedure.py:156-174`) and `test_settle_script_source_scan`. They scan SKILL.md, refs, templates, the command file and the script for banned text. Catches: wording and script drift at test time. Cannot catch: runtime behaviour.
- **M3 Capture checks** (detective, step 5 and step 7): merge parents, tree equality, tag peel. Catches: a merge or tag that went wrong by any route, even outside the skill. Cannot catch: anything after the tag.
- **M4 Server rules** (preventive): rulesets on DAILY and RELEASE refuse force push and deletion; `protect-release-tags` refuses tag update, delete and move with no bypass actor (`.github/rulesets/`, per the enrichment file; live state UNVERIFIED here). Cannot catch: squash or rebase (all three merge methods are allowed by repo settings, UNVERIFIED live), anything on STAGING until brief 1 adds a ruleset for it, and an admin who turns the ruleset off.
- **M5 Worker-contract tests**: the never-as-worker tuple and `test_every_write_verb_hit_is_classified` (`test_worker_contract.py:2822-2825`, test near `:4316`). Catches: an unreviewed new write verb in a skill line. Cannot catch: `git tag`, `git rebase`, `gh release` (not in the regex) or any flag.
- **M6 Owner go** (R-4.2): a recorded, scoped go before merge and before tag. Cannot catch a model that claims a go it did not get; the evidence block quotes the go so a person can compare.

| # | Never | Mechanism | Failing case | Check that catches it |
|---|---|---|---|---|
| N-1 | squash or rebase merge | M1 builds `--merge`; M2 bans the words; M3 `^2` present and `^3` absent; M4 cannot | PR 658 was squash-merged by hand (v6.1.0 history) | `test_banned_options_absent_from_skill_files`; `test_verify_stops_on_single_parent_merge` (stub merge commit with one parent) |
| N-2 | `--admin` | M2 bans it with no prose exception inside the skill; M1 never passes it | review is `REVIEW_REQUIRED` and the owner is the author | `test_merge_stops_on_review_required_and_never_retries_admin`; the owner may use it by hand outside the skill (page prose only) |
| N-3 | auto-merge | M1, M2 | `--auto` appended to the merge line | same scan test |
| N-4 | `--delete-branch` | M1, M2 | release PR head is STAGING, which has no ruleset: the merge would delete it | `test_script_merge_lines_are_exact` (exact string equality of both merge lines) |
| N-5 | force push, or any push other than the tag | M2 allowlist: the only `git push` line is `git push origin refs/tags/<tag>`; M4 for DAILY and RELEASE | `git push --force origin <STAGING>` | `test_script_write_verbs_allowlist` (every `git push|commit|add|reset|rebase|tag -d|tag -f|tag --force|push --delete` line is on a fixed list) |
| N-6 | tag move or delete | M4 (strongest); M2 bans `tag -d`, `tag -f`, `--force`, `push --delete`, `:refs/tags`; M1 refuses an existing tag (`PRE_TAG`) | tag re-created on a later commit | `test_preflight_refuses_existing_tag`; `test_tag_exact_ref_not_substring` (item edge table) |
| N-7 | push to or open anything on the upstream parent | M1 refuses `PRE_ORIGIN`; M2 bans the string `SuperClaude-Org` in skill files except a negative fixture; every `gh` call goes through one function that appends `--repo IronbellyOrg/IronClaude` | a `gh pr create` with no `--repo` (the 25 May PR 558 pattern in CLAUDE.md) | `test_every_gh_line_names_the_fork` (script and page); `test_preflight_refuses_upstream_remote` |
| N-8 | direct push to DAILY, STAGING or RELEASE | M4 for DAILY and RELEASE; M2 allowlist for STAGING | script writes a file and pushes it | `test_script_has_no_commit_or_add` |
| N-9 | change any file after the go | M1 (no commit, no add); M1 re-reads the tip before each outward step | prep edited at tag time | `test_tip_reread_before_each_outward_step` |
| N-10 | run as a worker, or unattended | M5 | coordinator dispatches `/sc:release` to a worker | `test_worker_contract.py` tuple and text line; `test_release_command_has_no_unattended_section` |

- R-3.1 The skill's Will Not Do list names N-1 to N-10 in one line each, and `refs/rollback.md` never suggests a force push, a tag move or a tag delete. Check: `test_release_protocol_names_every_never_item` (each N-id's key phrase is present) and `test_no_forbidden_suggestion_in_refs`.
- R-3.2 What none of this stops: a person or an improvising model that types `gh pr merge --squash` in Bash. Only a PreToolUse Bash hook would. `launch-level-guard.sh` governs only sessions a claim script launched (enrichment, UNVERIFIED here) and names none of these options, so a hook is new work (open question 2). Until then M3 is the real safety net for N-1, and M4 for N-6.

## 4. Stops, who decides, and how the agent asks

**Who decides.** The owner decides only: the two goes (A before the merge, B before the tag and merge-back), and anything outside the rules. Go or no-go on the candidate itself was already decided by release-testing. A refusal at the start is not a decision: there is nothing to ask, the fix is elsewhere.

| Code | Stop | Decides | What the agent does |
|---|---|---|---|
| `REC_*`, `TIP_MOVED`, `FIX_MISSING`, `PROMO_BASE`, `PRE_*` | refusal at start (R-1) | nobody; the fix is release-testing's, brief 1's or the person's | print the code and what is missing; no ask |
| `NO_CHECKS`, `CHECK_FAIL` | no check listed after 30 minutes, or a check failed | owner | report, ask: wait longer, or no-go |
| `REVIEW_REQUIRED` | `reviewDecision` is not `APPROVED` on the recorded head, or `mergeStateStatus` is `BLOCKED` | owner | ask: get a second reviewer, or merge by hand outside the skill with the admin bypass and a comment (the skill resumes at step 5) |
| `HEAD_MOVED` | `--match-head-commit` refused | owner | report; STAGING changed after the go; ask for a new record |
| `VERIFY_*` | state, parents, `^3`, `^1` or tree mismatch after the merge | owner | stop before the tag; item 6 phase 2 |
| `TAG_FAIL` | local peel not `<merge-sha>`, push refused, remote peel differs | owner | stop; item 6 phase 3 |
| `REL_FAIL` | `gh release create` failed after the tag exists | agent retries the release command only | never retag |
| `MB_*` | merge-back conflicts, files outside the fix set, checks fail, review missing | owner | content-carrying sync goes to a branch and `/sc:pr-submit`, outside this skill |

- R-4.1 Every stop prints its code and the evidence so far, posts the partial evidence block (R-5.3) and ends with the result block, status `stopped`. Check: `test_every_stop_code_has_a_row_in_stops_md` and `test_stop_prints_result_block`.
- R-4.2 Go A names the scope "merge release PR #n at head `<c>`". Go B names "tag `<tag>` on `<merge-sha>`, push the tag, create the GitHub release, open and merge the merge-back PR". Per the worker contract (lines 60-62 per the enrichment, UNVERIFIED here) only the person's own chat message, an authenticated dashboard answer or a coordinator relay that quotes the person and names the scope counts. A pr-submit "Full Submit" go never covers a merge. A change of the STAGING tip after Go A voids it. Check: `test_go_prompts_name_scope_and_sha` pins both prompt texts; rehearsal cycle C.
- R-4.3 How it asks: plain English in chat, last line `DECISION NEEDED: <question and options>` (WC-20). A coordinator relays it as `[ASK-RELAY] <id>`. No pop-up tool, no worker `ask`, because the skill is never a worker. Check: `test_ask_form_marker_present` pins the marker line in `refs/stops.md`.
- R-4.4 No silent retry: a refused merge or a failed check is never retried by the agent, except the "repeat until a check is listed" wait of step 2. Check: `test_merge_not_retried_after_refusal`.

## 5. The evidence record

**Where it is stored.** One comment on the record issue `<N>`, posted by `release.sh evidence` at the end of the run and also at every STOP (partial). A comment keeps it next to the go it relies on and writes nothing into the repo, so the tested commit never changes. The same block is printed in chat. If a session dies before posting, the chat copy is the only record: accepted (open question 3 asks whether to post after each phase instead).

**Fields** (fixed shape, stub first; `release.sh check` rejects a missing key, a `PASS` with no value, or a stop with no code):

| Group | Keys |
|---|---|
| identity | `version`, `tag`, `record_issue`, `record_comment_url`, `candidate_sha`, `status` (`complete`, `partial`, `stopped`, `refused`), `stop_code` |
| before merge | `candidate_tip_at_start`, `release_tip_before`, `pr_number`, `reviewed_head`, `checks_listed`, `checks_all_pass`, `review_decision`, `merge_setting`, `prep_check` |
| merge | `merge_sha`, `parent1`, `parent2`, `parent3_absent`, `tree_merge`, `tree_head`, `tree_equal` |
| tag | `tag_object_type`, `tag_peeled_local`, `tag_peeled_remote`, `release_url` |
| merge-back | `mergeback_pr`, `mergeback_files`, `mergeback_head`, `ancestor_after` |
| owner | `go_a_quote`, `go_a_time`, `go_b_quote`, `go_b_time` (the owner's words and scope, copied) |
| handoff | `post_release_line`, `coder_note` |

- R-5.1 Every pass condition in item 2 maps to one key, and a key is `PASS` only when the script read the value back (read, write, read back, as closeout does). Check: `test_evidence_keys_cover_every_gate_row`.
- R-5.2 A person reads it as a list of `key: value` lines, each with `PASS` or `FAIL`; `status: complete` means all keys pass. The release page (item 9) has a "Read the evidence" paragraph with the three comparisons a person makes: `parent1 == release_tip_before`, `parent2 == reviewed_head == candidate_sha`, `tag_peeled_remote == merge_sha`. Check: `test_page_explains_evidence_reading`.
- R-5.3 A stop posts the keys known so far with `status: stopped`. Check: rehearsal cycles B and C each end with a posted partial block.
- R-5.4 The block contains no secret and no model name. Check: scan in `test_evidence_template_shape`.

## 6. Abort and rollback

**Principle.** Nothing is ever undone with force. Before the merge there is nothing to undo. After the merge and before the tag, fix forward. After the tag, ship a new version. The owner decides every rollback; the skill only reports and prepares.

| Phase | State | What to do | Never |
|---|---|---|---|
| P0 before the merge | release PR open or approved | Do nothing to the branches. If the owner says no-go, the owner closes the PR by hand (the script has no close command, so the one-door rule M1 holds) and leaves STAGING as it is; release-testing decides what happens to the candidate. | touching STAGING from here |
| P1 after the merge, before the tag | RELEASE holds an untagged merge commit; Coder's daily monitor will pin it within 24 hours | Stop. Default is fix forward: no tag, a fix PR into STAGING, release-testing issues a new record, a new release PR merges on top, the tag goes on that newer merge commit. Report the bad `<merge-sha>` in the stop output (R-6.2). A revert (`git revert -m 1 <merge-sha>` as a PR into RELEASE) is the owner's separate decision, never automatic, because reverting a merge commit blocks the next merge of the same commits until the revert is reverted. | force push, reset of RELEASE, a tag on this commit |
| P2 after the tag | tag and maybe the GitHub release exist; the tag cannot be moved or deleted | Ship the next patch version through the whole flow (`vX.Y.(Z+1)`). Say in the stop output which tag is bad and which commit it names. If only `gh release create` failed, run that command again (the tag already exists); never re-tag. A wrong-commit tag is prevented by the local peel check before the push (R-6.3). | delete, move or re-push the tag; break glass is `branch-protection.md`'s, the owner's alone |
| P3 merge-back stuck | tag exists, DAILY lacks RELEASE | Not a rollback. Retry the script (it is idempotent: exit 0 on the ancestor check ends it). A conflict goes to the owner (`MB_*`). | merging DAILY into RELEASE |

- R-6.1 `refs/rollback.md` is the table above and is loaded only on a stop. Check: `test_rollback_ref_has_four_phases_and_no_force`.
- R-6.2 A stop in P1 prints the exact `<merge-sha>` and the line "Coder follows RELEASE: do not merge a bump PR that pins this sha". Check: `test_p1_stop_names_merge_sha_and_coder_warning`.
- R-6.3 The tag is created locally, its peeled commit is compared with `<merge-sha>`, and only then pushed. Failing case: `git tag -a <tag> <wrong-sha>` followed by a push in one line, as the page does today (`release-procedure.md:148` pushes first and checks at `:149-150`); after the push the `v*` ruleset makes the mistake permanent. Check: `test_tag_peel_checked_before_push` (stub repo: tag created on a different commit, expect `TAG_FAIL` and no push call in the stub log); rehearsal cycle C.
- R-6.4 **Coder bump PR for a bad commit.** The skill cannot see or close it (it never touches the Coder repo). It tells the owner: for P1, do not merge any `auto/ironclaude-bump-*` PR whose pin is `<merge-sha>`; for P2, the next patch tag's bump supersedes it. Check: R-6.2 test and `test_handoff_block_has_coder_note`.

## 7. Coder: report or help, and the earlier bump rule

**Decision: report only.** Coder's main template follows RELEASE through a daily monitor (06:00 UTC, `ironclaude-upstream-monitor.yml` per the enrichment file, UNVERIFIED here) and a person merges the bump PR. The release skill cannot add a gate there (Coder cannot take rulesets, HTTP 403 per the enrichment file), and any `gh` call on the Coder repo would break the "every `gh` line names `IronbellyOrg/IronClaude`" scan (`test_every_gh_line_names_the_fork`) and the never-touch-Coder rule of this plan. So the skill prints one fixed note in the handoff block and does nothing else.

- R-7.1 The handoff block carries `coder_note`: "Coder follows RELEASE. A bump PR for `<merge-sha>` opens at the next daily run. A person merges it. The pin is IronClaude `<merge-sha>`, tagged `<tag>`." The skill makes no call to the Coder repo. Check: `test_handoff_block_has_coder_note`, `test_script_makes_no_call_on_other_repos` (every `gh` line has `--repo IronbellyOrg/IronClaude` or `repos/IronbellyOrg/IronClaude`).
- R-7.2 In the stop output of P1 and P2 the note changes to the warnings of R-6.4. Check: same tests, stop variant.

**Verdict on the earlier four-part bump rule** (from the 8 Dec brainstorm; never written into any IronClaude doc, per the enrichment file):

| Part of the old rule | Verdict now |
|---|---|
| (1) CI green on the merge commit | Obsolete. CI and the tests ran on the exact commit on STAGING before the merge; the tree equality in step 5 ties the merge commit to it |
| (2) bumped tree equals the tested tree | Kept, but already proved by the release evidence (`tree_equal`). A person does not recompute it; they check the pin is the tagged commit |
| (3) the record says PASS for that commit | Kept in one form: the pin must equal a commit that carries a `v*` tag (`git tag --points-at <pin>` prints a tag; checked here for an annotated tag on `64dfc0e86`, which prints `v6.1.0`). The tag exists only after the whole evidence passed |
| (4) a person re-ran the bump PR's CI and it passed | Kept as advice, because it is the only real test of the Coder contract. It cannot be enforced; PR 601 merged with that check red (enrichment, cause UNVERIFIED) |

- R-7.3 The page (item 9) gets two sentences in Step 6 in place of a rule: "Do not merge a Coder bump PR whose pin has no release tag. Merge it only when the Coder contract check passed on a run a person started." It is advice for people. Check: `test_page_coder_sentence_present`.
- R-7.4 Not decided here (Coder repo work, brief 2 item 6): whether the monitor should follow the tag instead of the RELEASE branch. That removes the P1 window completely. Listed in open question 7.

## 8. Rehearsal and dry run

**Dry run: worth it, and free.** `--preflight` is steps 0 and 1, which are read only already, so it needs no second code path. It proves the refusals and the prep-check, nothing else. Its output goes stale the moment STAGING moves, so every outward step re-reads (R-1.2). It does not replace the rehearsal. No `--dry-run` for the write steps: a mode that prints "would merge" proves nothing about the merge, and a second path in the script is a place for bugs. Check: `test_preflight_writes_nothing` (stub `gh` log has no write verb; `git status` clean; no tag; no PR).

**Three layers of proof, cheapest first.**
1. **Script tests on a temporary git repo and a stub `gh`** (runs in `make test`, no GitHub). The test builds a bare "origin" with DAILY, STAGING, RELEASE, runs `release.sh` with a `gh` shim on `PATH` that returns fixtures and logs every call. This covers every refusal and stop code, the exact merge lines and the tag-peel guard, with real git for parents, trees and ancestry. It cannot cover GitHub behaviour.
2. **Rehearsal on the scratch repository** (below), by hand, once before first use and again after any change to `release.sh`.
3. **First real use** is a normal release with the owner watching; the evidence block is the review.

**Scratch repository.** Reuse `clayphi/ironclaude-release-rehearsal-826` (private, exists, merge commits only; per the enrichment file, read on 10 Dec). It needs: a third branch for the STAGING role; the `Tests` workflow triggering on all three branches (touch it with a push first, because GitHub started none of the first runs in 826); a stub record issue; tag prefix `rehearsal-` so no `v*` tag is made. The script reads `RELEASE_SCRATCH_REPO` (name must start `clayphi/ironclaude-release-rehearsal`); when set, the repo and the tag prefix change, and only then. Failing cases: variable set to `IronbellyOrg/IronClaude` or to the upstream parent must refuse. Check: `test_scratch_override_refuses_real_repos`, `test_scratch_override_changes_tag_prefix`. Every rehearsal command still goes through the 826 guard helper (refuse any command naming the real repository) and prints the remote and top folder in the same shell call as every tag and push.

**Cycles.** Each stop has a seeded failure; each seeded failure has an expected output line.

| Cycle | Path | Seeded failures (one per run, in this order) | Expected |
|---|---|---|---|
| A refusals | `--preflight` only | no record; `no-go` record; abbreviated sha; version typo; STAGING moved after the record; existing tag `rehearsal-0.0.1`; open PR into STAGING; RELEASE has an extra commit; merge-commit setting switched off | each prints its code, status `refused`, no PR, no tag |
| B prep | happy path to step 2, then stop | version file edited on STAGING after the go (release-prep voiding the go); then a new record | first run `TIP_MOVED`; second proceeds |
| C full path | steps 0 to 9 | after the PR is opened push one commit to STAGING (wrong-head merge); with checks removed from the workflow trigger (no run is no-go); RELEASE gets a direct commit after the tip is recorded (RELEASE moving); a hand-made squash merge in place of step 4 (scratch has squash off, so switch it on for this one run); a local tag on the wrong commit | `HEAD_MOVED`, `NO_CHECKS`, `VERIFY_PARENT1`, `VERIFY_PARENT2_ABSENT`, `TAG_FAIL`; then one clean run: tag, release, evidence complete |
| D merge-back | after C's clean run | a fix on STAGING not yet in DAILY (files subset: pass); the same fix with DAILY editing the same lines (`MB_CONFLICT`); a merge-back PR with an extra file (`MB_FILES`); re-run after the merge-back (`already merged back`) | each as named |

- R-8.1 Cycles A to D each end with the evidence block posted on the stub record issue and `release.sh check` passing (or the stop block with the right code). The rehearsal log lists for each seeded failure the command run, the output line and PASS or FAIL. Check: the log is attached to the PR that adds the skill; the PR cannot merge without it (a reviewer step, not a test).
- R-8.2 Cannot be rehearsed, and written down as untested: rulesets and the one-approval rule (HTTP 403 on a private free repo; making it public is untried, UNVERIFIED), the `v*` tag lock, `REVIEW_REQUIRED` against real GitHub, `--admin`, the Coder side, and the real G5 to G7 (release-testing's). The review-state stop is covered by the stub test `test_merge_stops_on_review_required_and_never_retries_admin` instead.
- R-8.3 One seeded failure per stop code is the coverage rule. Check: `test_every_stop_code_has_a_seeded_case`, which compares the codes in `refs/stops.md` with the codes used in the script tests and the rehearsal log table in the design.

## 9. Docs, tests, registration and sizes

### 9a. `docs/developer-guide/release-procedure.md`

The page stays the human reference and the fallback when the command cannot run; the script and the page must show the same command lines (R-9.4). The page moves to role words with one table at the top of "What a release is here" that maps each role to today's name (brief 1 may generate it).

New structure, chosen so the pinning test's structure checks pass unchanged (`test_release_procedure.py:194` wants 8 anchors, `:208` wants 9 H2 headings, `:209-210` compares each heading only by its prefix `Contents`, `What a release is here`, `Step 1` to `Step 6`, `Sources`; so titles after the prefix may change):

| H2 | New title and content |
|---|---|
| Contents | 8 anchors, regenerated from the titles below |
| What a release is here | three branches by role and the role-to-name table; tags permanent; the one-approval rule; `--repo` on every `gh`; an agent runs it with `/sc:release`, a person decides |
| Step 1: Choose the version | unchanged rule, plus: the version is fixed before the promotion, and release-prep (R-2.1) is in the candidate before the go |
| Step 2: Check the go record and open the release PR | R-1.1 and R-1.7, prep-check, G1, G9, the PR, the check wait (G2) |
| Step 3: Merge and verify the merge | review state, merge with the recorded sha, capture block, and the table of verdicts for G1 to G9 |
| Step 4: Tag and publish | local tag, peel check, push, release (R-6.3) |
| Step 5: Merge RELEASE back into DAILY | R-2.5 file rule, replaces "zero files" |
| Step 6: Post-release follow-through | post-release line, Coder two sentences (R-7.3), "Read the evidence" paragraph (R-5.2) |
| Sources | as now, plus the skill and the record |

- R-9.1 Changes to `_REQUIRED_COMMANDS` (the 29-entry tuple at `:19-50`). Remove: `git switch --detach <reviewed-head-sha>`, the `gh run list ... --commit <merge-sha>` line (G2 after the merge is gone), `git rev-parse origin/master`, `git push origin vX.Y.Z`. Change to role words: the two `gh pr create` lines (`--base <RELEASE> --head <STAGING>`, `--base <DAILY> --head <RELEASE>`), the release-prep line (`--base <DAILY>`), `git merge-base --is-ancestor <merge-sha> origin/<DAILY>`, `git switch -c post-release-vX.Y.Z origin/<DAILY>`, and the merge line (`--match-head-commit <candidate-sha>`). Add: `git ls-remote origin refs/heads/<STAGING>`, `git merge-base --is-ancestor origin/<RELEASE> origin/<STAGING>`, `gh pr list ... --state open --base <STAGING>`, `git rev-parse origin/<RELEASE>`, `git push origin refs/tags/vX.Y.Z`, and the merge-back `--json headRefOid,files` line. Check: the parametrized `test_required_command_is_on_the_page`.
- R-9.2 Other edits to the existing tests: `test_step2_has_its_own_commands` drops `make sync-dev` and requires the STAGING ancestry line inside Step 2; `test_merge_steps_read_the_review_state_before_the_merge` takes `("Step 3", "<n>")` instead of Step 2; `test_removed_text_is_gone` adds `--commit <merge-sha>` and `git switch --detach` so the post-merge wait and the old checkout cannot return. `test_banned_merge_options`, `test_every_gh_line_names_the_fork`, `test_verify_tag_on_the_release_line`, `test_contents_links_resolve` need no edit.
- R-9.3 New page tests: `test_tag_peel_before_push` (in Step 4 the fenced order is `git tag -a`, then `git rev-parse <tag>^{commit}`, then `git push`), `test_page_merge_pin_is_candidate_sha` (no `reviewed-head-sha` left), `test_page_has_g1_to_g9_verdicts` (nine rows, each with one of `stays`, `moves before the merge`, `covered by release-testing`, `dropped`), `test_page_says_prep_before_go`, `test_page_explains_evidence_reading`, `test_page_coder_sentence_present`, `test_page_never_gives_admin_to_the_skill` (the one prose line about `--admin` says "release owner" and "outside the skill").
- R-9.4 Page and script agree. `test_script_merge_commands_equal_page` extracts the two `gh pr merge` lines, the tag lines and the `gh release create` line from the page and from `release.sh` and compares them after replacing placeholders. Failing case: the page is fixed after a rehearsal and the script is not (or the reverse). The command lines then live in exactly two places and a test ties them; they are never copied into SKILL.md, refs or the command file, which also keeps `WRITE_VERB_CLASSIFICATION` entries to the script lines.

### 9b. Acceptance tests

| File | Test | What it pins |
|---|---|---|
| `tests/skills/test_release_script.py` (stub `gh`, temp git repo) | `test_release_script_refuses[<code>]` | each R-1.1 and R-1.7 code, status `refused`, stub log has no write call |
| | `test_tip_reread_before_each_outward_step`, `test_merge_pin_comes_from_record`, `test_newest_record_wins`, `test_prep_change_after_go_refuses` | R-1.2 to R-1.4, R-2.3 |
| | `test_prep_check_*` (version mismatch, `[Unreleased]` not empty, notes missing, retire stale) | R-2.4 |
| | `test_checks_*` (none then some, failed, other sha, `workflow_dispatch` only) | G2 rules; the "no checks reported" repeat |
| | `test_merge_stops_on_review_required_and_never_retries_admin`, `test_merge_not_retried_after_refusal` | N-2, R-4.4 |
| | `test_verify_stops_on_single_parent_merge`, `test_verify_stops_when_release_tip_moved`, `test_verify_stops_on_tree_mismatch` | N-1, step 5 (the three stub merge commits) |
| | `test_tag_peel_checked_before_push`, `test_tag_exact_ref_not_substring` | R-6.3; tags `v1.4.10` present, releasing `1.4.1` must not report "tag exists" |
| | `test_mergeback_files_subset`, `test_mergeback_idempotent` | R-2.5; re-run exits at the ancestor check |
| | `test_preflight_writes_nothing`, `test_scratch_override_refuses_real_repos` | R-8 |
| `tests/skills/test_release_protocol.py` (text scans) | `test_banned_options_absent_from_skill_files`, `test_script_write_verbs_allowlist`, `test_script_has_no_commit_or_add`, `test_every_gh_line_names_the_fork`, `test_script_merge_lines_are_exact`, `test_no_branch_names_in_skill_files` | N-1 to N-9, role words only (the one function in the script is the exception) |
| | `test_release_protocol_names_every_never_item`, `test_every_stop_code_has_a_row_in_stops_md`, `test_every_stop_code_has_a_seeded_case`, `test_go_prompts_name_scope_and_sha`, `test_ask_form_marker_present`, `test_evidence_keys_cover_every_gate_row`, `test_evidence_template_shape` | R-3.1, R-4.1 to R-4.3, R-5.x |
| `tests/commands/test_release_command.py` | frontmatter, "Activation names the skill", boundary list, at most 100 lines, no `--unattended` section, no plugin mirror | as `test_closeout_command.py` |
| `tests/docs/test_release_procedure.py` | R-9.1 to R-9.4 | the page |
| `tests/skills/test_worker_contract.py` | edited, not new: `NEVER_AS_WORKER` (`:978`) gains `/sc:release`, its text line, and `WRITE_VERB_CLASSIFICATION` (`:2915`) gains an entry (`never-worker`) per script or skill line the regex hits | N-10 |

### 9c. Files that must be registered for a new command and skill

(From the enrichment file's list of closeout's 25-file commit; I re-checked only the test lines named here, the rest are UNVERIFIED.)
1. `src/superclaude/commands/release.md`; `src/superclaude/skills/sc-release-protocol/` (SKILL.md, refs, scripts, templates).
2. `src/superclaude/core/HOW-WE-WORK.md`: one row in the "Other commands" table, whose text says `/sc:release-split` is a different job (the name collision, rows at `:71`, `:236`, `:352` checked); then the byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. The level table is untouched, so `core/CLAUDE.md` is not.
3. `tests/core/test_how_we_work_routing_table.py:27` `_OTHER_COMMANDS` gains `sc:release`; `tests/recommend/test_routing_refresh.py:37` `_POST_REFRESH_ADDITIONS` gains `release` (`:662` fails otherwise).
4. `src/superclaude/core/WORKER-CONTRACT.md` never-as-worker list (line 24, UNVERIFIED), its mirror line in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, and `test_worker_contract.py` as in 9b.
5. `docs/user-guide/commands.md`, `CHANGELOG.md`, and the docs that name the procedure: `CLAUDE.md:135` (says "a person merges"; reword to "an agent runs `/sc:release`, a person decides"), `CONTRIBUTING.md:74`, `docs/developer-guide/documentation-index.md`, `README.md:58`, `git-standards-protocols.md:595`, `branch-protection.md`. Not mine: `post-release.md:13` and its SKILL line 41 (brief 4).
6. `tests/skills/test_primitive_dual_surface_lookup.py` if the skill names an installed path (`~/.claude/skills/sc-release-protocol/scripts/release.sh` needs its `.claude/skills/...` twin on the same line).
7. `make sync-dev`, then `make verify-sync` before committing; stage only the `src/` side. No plugin mirror: sweep and post-release have none and no test needs one.

### 9d. Sizes

SKILL.md at most 127 lines, command file about 95 and at most 100 (test), `release.sh` roughly 350 to 450 lines (closeout's `settle.sh` is 1338, so this is the small end of the model), `refs/stops.md` and `refs/rollback.md` under 60 lines each, three templates. Scripts only where a step must be deterministic: the refusal, the pin, the capture and the tag guard. Everything a model must judge (a stop's wording, the ask) is in SKILL.md. Check: `test_skill_md_at_most_127_lines`, `test_command_file_at_most_100_lines`.

## Edge cases the written procedure misses

Each row: what the current procedure does, the failing case, and the requirement and check that now catches it.

| Edge case | Today (procedure) | Failing case | Caught by |
|---|---|---|---|
| Wrong-head merge | pins `headRefOid` read from the PR (`release-procedure.md:80,99`) | head moves, agent re-reads and pins the new head; the pin guards nothing | R-1.3 pins the record's sha. `test_merge_pin_comes_from_record`, cycle C |
| RELEASE moves | `^1` equals the recorded tip, checked after the merge (`:121`) | a PR lands on RELEASE between recording and merging; the merge succeeds, the trees differ, the tag must not be made | step 5 `VERIFY_PARENT1`. `test_verify_stops_when_release_tip_moved`, cycle C. P1 rollback, R-6.2 |
| Staging fix not yet in DAILY | no such concept; merge-back must change 0 files (`:184`) | the merge-back carries the fix and is wrongly stopped, or carries other content and is wrongly passed | R-2.5 subset rule. `test_mergeback_files_subset`, cycle D |
| Merge-back conflicts on `CHANGELOG.md` | none | a fix adds a line to the `[X.Y.Z]` section while DAILY adds lines to `[Unreleased]` next to it | `MB_CONFLICT`, owner decides. Cycle D |
| Tag exists | two empty-output commands (`:146-147`) | tag left from a rehearsal or a failed run; or a substring match | `PRE_TAG`, exact ref compare. `test_preflight_refuses_existing_tag`, `test_tag_exact_ref_not_substring` |
| Substring tag match, `v1.4.1` and `v1.4.10` | the page uses exact `git tag --list vX.Y.Z`; post-release falls back to "the tag whose name contains it" (`sc-post-release-protocol/SKILL.md:71`) | the release skill reports "tag exists" for `v1.4.1` because `v1.4.10` is there; or post-release anchors to `v1.4.10` when `v1.4.1` is missing | this skill compares exact refs and hands post-release a tag that it just verified exists, so post-release's exact match wins first. The fallback itself is brief 4's: handoff H3 asks for a test that `v1.4.1` does not resolve to `v1.4.10` |
| Release-prep voids the go | prep PR is before the release PR, no go record exists | a typo fixed on STAGING after the go; the release goes out untested | R-2.3. `test_prep_change_after_go_refuses`, cycle B |
| Workflow does not run on STAGING | `test.yml:3-8` lists two branches; a PR into STAGING or a push to it starts nothing | release-testing's fix PRs and the STAGING head have no CI, and "tested" means nothing | the release PR into RELEASE does run `Tests` today (its base is RELEASE), and `NO_CHECKS` stops it if not; the STAGING trigger is brief 1's slice 1: handoff H4 and a cross-check `test_every_long_lived_branch_in_workflow_triggers` there |
| `no checks reported` | repeat until a check is listed (`:85`) | read as "no checks needed" and merged | `NO_CHECKS` after 30 minutes. `test_checks_none_then_some`, `test_checks_none_is_no_go` |
| Tag created and pushed in one line | verify after the push (`:148-154`) | tag on the wrong commit becomes permanent | R-6.3. `test_tag_peel_checked_before_push`, cycle C |
| `--delete-branch` with STAGING as the head | banned in prose | the release PR head is a long-lived branch; STAGING has no ruleset, so it would be deleted | `test_script_merge_lines_are_exact`; STAGING ruleset is brief 1's (H4) |
| Approval voided by a push | one approving review needed (`:25`) | approval given on an older head | `mergeStateStatus` and `reviewDecision` read just before the merge; `REVIEW_REQUIRED` stop |
| Go A given, then the tip moves | n/a | the owner approved a different commit | R-4.2 voids Go A on any tip change. Cycle C |
| `Closes #N` in the release PR | issue 571: does not close issues on a non-default branch | the issues of the fixes stay open | not this skill's job; closeout settles issues per merged PR. Noted so nobody adds it here |
| Two sessions run `/sc:release` at once | n/a | two release PRs | `PRE_OPENPR` does not cover it (the PR is into RELEASE). Not covered: left out, see below |

## Open questions

**Cross-brief handoffs this spec depends on** (settled afterwards; a mismatch is compared then): H1 the Release Candidate Record form and the seven fields (brief 2); H2 the record's scorecard must list the suite (G5), the build (G6, optional) and the upgrade path (G7) as checks that cannot be waived, or G5 to G7 are dropped by accident (brief 2); H3 post-release exact tag match, with a `v1.4.1` versus `v1.4.10` test (brief 4); H4 `test.yml`, `boundary-guard.yml` and the STAGING ruleset (brief 1, slice 1); H5 the identity file's format so `roles` reads it (brief 1).

Each question: my recommendation first, then one line per answer saying what it does.

1. **Record in an issue comment, or a file?** Recommend the comment. Comment: no repo write, the tested commit never changes, the skill reads one issue. File on a records branch: easier to diff, but needs a branch and a read path, and a file on STAGING is impossible (it would change the tip).
2. **Add a PreToolUse Bash hook that blocks `gh pr merge --squash|--rebase|--admin|--auto`, `git tag -d|-f` and `git push --force|--delete`?** Recommend no for now. No: M1 to M5 stay the whole story, a person or an improvising model can still type a banned command and only M3 and M4 catch it afterwards. Yes: a runtime block for any session, but a new hook and test suite next to the 977-line `launch-level-guard.sh`, and it can wrongly block legitimate work.
3. **Post the evidence once at the end, or after each phase?** Recommend once, plus on every stop. Once: simplest, one comment. Per phase: survives a dead session, three comments, three places to be wrong.
4. **Does this skill or release-testing write release-prep?** Recommend release-testing (before the go) and this skill only checks. Release-testing writes it: the tested commit is final. This skill writes it: it must edit a branch it must never edit, and a second go is needed.
5. **When the review is missing, may the owner use the admin bypass?** Recommend: the skill never does; the owner may merge by hand outside it and comment who, when and why, then resume at step 5. Skill-only second reviewer: slower, safest. Allow in the skill: breaks N-2 and the brief's never-do list.
6. **Should a merge-back with content be allowed inside the skill?** Recommend no (stop `MB_FILES`). No: fix files that are already in DAILY go through R-2.5; anything else goes to `/sc:pr-submit`. Yes: one more path to test, and a content decision made by an agent.
7. **Should the Coder monitor follow the tag, not the RELEASE branch?** Recommend yes, as a Coder-repo change, not here. Yes: the P1 window closes and R-7.3 becomes unnecessary. No: R-6.2 and R-7.3 stay as the guard.
8. **Add `package.json` (4.1.7), `.claude-plugin/plugin.json` (4.3.0) and `VERSION` (3.7) to prep-check?** Recommend no. No: they are stale already, nobody reads them (UNVERIFIED), and a new check fails every release until someone fixes them. Yes: one honest version everywhere, plus a one-time cleanup PR.
9. **Is the scratch rehearsal worth repeating on every change to `release.sh`?** Recommend yes for any change to a write step, no for text-only changes. Yes: catches GitHub-only behaviour. No: only the stub tests run, which cannot see GitHub.
10. **One go for merge and tag, or two?** Recommend two. Two: the evidence block shown before the permanent step. One: one ask fewer, but the tag go is given before the merge result is known.

## Deliberately left out

- **A write-step dry-run mode.** It would print "would merge" and prove nothing. `--preflight` plus the stub tests plus the rehearsal cover it.
- **A second script, a Python port, a state file or resume files.** One bash script with subcommands; every step re-reads the remote, so a re-run resumes by itself (the ancestor check ends merge-back, `PRE_TAG` ends a finished tag).
- **Re-running G5, G6, G7, G8 in release.** release-testing's job; reading `scorecard=PASS` is enough.
- **The post-merge wait for G2 (9 to 15 minutes).** Cut: tested before the merge, tree equality after.
- **A PreToolUse hook** (open question 2). New machinery with its own test suite; kept as an option only.
- **Any call on the Coder repo**, a Coder bump helper, or a four-part bump rule. Report only.
- **Auto revert of a bad merge, auto patch release, deleting or moving a tag.** The owner decides; tags are permanent.
- **A lock against two concurrent release runs.** One owner, one release at a time by convention; a lock file would be a second source of truth.
- **A release calendar, approvals workflow, notification system, old-release maintenance.** Out by the brief.
- **Checking stale `package.json`, `plugin.json`, `VERSION`** (open question 8).
- **Changelog-to-PR cross-check.** Nothing compares merged PRs with the changelog (v6.0.0 retro, per the enrichment file); a real gap, but a different tool.
- **A plugin mirror** of the command and skill. Not needed by any test.
- **Rewriting post-release, the identity file, or release-testing.** Their briefs. Only handoffs H1 to H5 are listed.
- **A `--repo`, `--base` or `--tag` flag.** The fork is fixed; the roles come from the identity file.
