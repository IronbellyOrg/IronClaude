# Diff Analysis: spec comparison for `/sc:release`

## Metadata

- Generated: 2026-12-10
- Variants compared: 3 (V1 = opus:architect, 417 lines; V2 = sonnet:refactorer, 405 lines; V3 = haiku:qa, 391 lines). Model names are labels only; no agent had a model set.
- Source brief: `.dev/brainstorms/20261210-release/seed-brief.md` (Brief 3 of the release plan).
- Categories: structural (5), content (16), contradictions (10), unique (22), shared assumptions (6: 5 UNSTATED and promoted, 1 STATED)
- Total diff points that count for convergence (S + C + X + A promoted): 36
- Facts re-checked by the orchestrator while writing this file: `src/superclaude/cli/main.py:19` wires `--version` to `__version__`; `package.json:3` says `4.1.7`, `.claude-plugin/plugin.json:3` says `4.3.0`, `VERSION` says `3.7`; `.github/workflows/test.yml:3-8` triggers on `master` and `integration` only; `scripts/apply_org_rulesets.py:125` already writes `"allowed_merge_methods": ["merge", "rebase", "squash"]` (so the ruleset key V1 and V2 want to set to `["merge"]` exists in this repo's own tooling; V2 called it UNVERIFIED). No `staging` branch on `origin`.

## Structural Differences

| # | Area | V1 architect | V2 refactorer | V3 QA | Severity |
|---|---|---|---|---|---|
| S-001 | Command shape | `/sc:release prep <X.Y.Z>` and `/sc:release cut <X.Y.Z> --record <issue> [--dry-run] [--scratch <owner/repo>]` (two modes, three flags) | `/sc:release <version> --record <issue> [--check]` (one mode, two flags) | `/sc:release <X.Y.Z> --record <N> [--preflight]` (one mode, two flags) | High |
| S-002 | Skill file layout | 11 files, 3 scripts (`common.sh`, read-only `verify.sh`, writing `act.sh`), `banned-options.txt`, 2 refs, 4 templates | 4 files: `SKILL.md`, one read-only `verify.sh` (about 200 lines), 2 templates, no refs | about 8 files: `SKILL.md`, 2 refs, one script `release.sh` that does every write (350 to 450 lines), 3 templates | High |
| S-003 | Shape of the new procedure page | 12 H2 headings (adds "Stops, abort and rollback", "After the tag: the Coder bump PR"), 7 steps, anchor count assertion changed to `len(expected)-1` | Keeps exactly 9 H2 headings and 8 anchors; only text after "Step N" changes, structure test stays byte-identical | Keeps 9 H2 headings and 8 anchors with new titles; adds a G1-G9 verdict table inside Step 3 | Medium |
| S-004 | Where evidence is stored | one comment on the record issue, rendered from `facts.env` | one comment on the release PR (`gh pr comment`), tag message names the PR | one comment on the record issue, posted by `release.sh evidence`, also on every stop | Medium |
| S-005 | Delivery order | skill and page together after brief 1's first slice (Q-10) | three PRs: A page and test, B skill and registration, C server rules; each green alone (R-9.8) | no order given; rehearsal log attached to the skill PR | Medium |

## Content Differences

| # | Topic | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| C-001 | Where release-prep lands and who does it | On DAILY before promotion, done by `/sc:release prep` (R-2.1); `check-prep --at <commit>` is the contract with brief 2 | On DAILY before promotion, as today's ordinary prep PR through `/sc:pr-submit`; the skill does not do it (R-2.1); promote the prep PR's merge commit, not a later DAILY tip | Before the go: "preferably into DAILY before promotion, otherwise the first PR into STAGING"; brief 2 owns which; the skill only runs `prep-check` | High |
| C-002 | Record form and fields | Issue comment with marker `<!-- release-candidate-record v1 -->` and a JSON block; about 12 fields (`type`, `version`, `commit`, `tree`, `verdict`, `scorecard`, `blocking_open`, `decided_*`, `promoted_from`, `fixes` as `{pr, merge_sha}`) | Fenced block in the body of the parent issue; 6 fields; `fixes` is a list of file paths | Issue comment headed `RELEASE-CANDIDATE-RECORD v1`, newest wins; 7 fields; `fixes` is `<PR>:<sha>` | Medium |
| C-003 | Gate verdicts G1, G5, G8 | G1 stays (automatic); G5 and G8 covered by release-testing | G1 dropped as a gate, folded into check C1; G5 dropped because CI runs it; G8 dropped | G1 stays; G5 and G8 covered by release-testing; asks brief 2 to make the suite and G7 non-waivable | Medium |
| C-004 | Gate verdicts G2, G3, G4, G6, G7, G9 | G2 moves before the merge plus tree equality; G3, G4 stay in `check-prep`; G6 dropped; G7 covered; G9 stays retargeted at STAGING | Same verdicts (G9 as C8) | Same verdicts | Low |
| C-005 | Who types the write commands | `act.sh` is the only writer; the session says "run `act.sh <verb>`"; skill text holds no raw write line | The agent types the page's fenced lines one at a time; no write script; the page is the only home of merge, tag and push text | `release.sh` is the only place a write command is typed; it takes no pass-through arguments | High |
| C-006 | Number of owner goes | One go before the merge, naming merge, tag, release, merge-back (approval is read first) | One go, same scope; tag only if the capture passes | Two goes: Go A before the merge, Go B before the tag and merge-back | Medium |
| C-007 | Tag step order | `git tag -a ... && git push` in one line, then `tag-proof` after the push (C7); R-3.2 says `act.sh` checks the peel "BEFORE the push" | Same one-line create-and-push, then `verify.sh tagged` | Create locally, compare `git rev-parse <tag>^{commit}` with `<merge-sha>`, and only then push (R-6.3); calls the page's current order a flaw | High |
| C-008 | Merge-back file rule | Files must belong to PRs in `record.fixes` (read with `gh pr view <fix> --json files`); `mergeable` must be `MERGEABLE` | Changed files must equal the record's `fixes` file list (zero when `none`) | Changed files must be a subset of `git diff --name-only <promoted_from_sha> <candidate_sha>`, empty when no fixes | Medium |
| C-009 | Never-do enforcement mechanisms | `ghr` wrapper adds `--repo` and refuses banned options; shared `banned-options.txt`; `act.sh` closed verb list; one `git push` line; text scans; ruleset `allowed_merge_methods ["merge"]` on RELEASE and STAGING (owner applies) | Page lines plus a read-only `verify.sh`; capture check; text scans that ban write verbs in skill files; same ruleset key as a separate PR C | `release.sh` single door; scan tests with write-verb allowlist; capture checks; server rules as they exist (no merge-only key proposed) | High |
| C-010 | Hook for banned flags | Not built (Q-4), trigger not named | Not built; triggers named: M-SERVER cannot be applied, or one incident | Not built; listed as open question 2 | Low |
| C-011 | Rollback after the merge, before the tag | Forward fix only; no revert recipe because a revert applied to RELEASE then merged back would undo content on DAILY (R-6.3 item 3) | Wrong shape: revert PR into RELEASE (`git revert -m 1 <merge-sha>`); right shape and no tag wanted: leave untagged, do the merge-back | Default fix forward with a new record; a revert is the owner's separate decision, never automatic, with the same blocked-next-merge warning | High |
| C-012 | Coder bump rule | Keep two parts as written advice: (a) pinned commit carries a release tag, (b) a person re-ran the PR's CI and it passed | Drop the four parts; one fixed sentence in the result block; owner edits the Coder monitor text from "should require" to "hold while red" | Keep as advice: two sentences on the page; asks whether the monitor should follow the tag (Q7) | Medium |
| C-013 | Dry run and scratch rehearsal switch | `--dry-run` runs the read-only half and prints `WOULD <command>` for every write (one `run` function); `--scratch` flag; 11 rehearsal cases | `--check` (read-only half only); no write dry run; a helper copies the page lines and `verify.sh` with the fork name swapped, no code change; 6 cycles | `--preflight` (read-only half only); no write dry run; env var `RELEASE_SCRATCH_REPO` that refuses real repos and switches the tag prefix; 4 cycles with a seeded failure per stop code | Medium |
| C-014 | Resume and state | `verify.sh phase` prints 7 states; every `act.sh` verb prints `already_final` when done | `verify.sh state` prints 5 states; rerun resumes at that wave | No state command; every step re-reads the remote; ancestor check and tag-exists check end finished steps | Low |
| C-015 | Owner action when the second approval is missing | Stop `E-NEEDS-APPROVAL`; owner may run the bypass by hand outside the skill and rerun; the skill resumes at merge-proof | Stop `E-REVIEW`; no polling, no `--admin`; owner unblocks by hand | Stop `REVIEW_REQUIRED`: owner asks for a second reviewer or merges by hand outside the skill with the bypass and a comment, skill resumes at step 5 | Low |
| C-016 | Version, retire-data and notes checks | Three places in `prep` (third place needs an installed checkout); `check-prep` reads `git show <commit>:<path>`; notes read from the merge commit; retire check only in `prep` | Two places (`--version` prints `__version__`); `SOURCE_TAGS` must name the newest tag; notes read from the merge commit | Three places on a detached checkout; runs `gen_retired_install_data.py --check` for every tag in `SOURCE_TAGS`; release notes read from `docs/releases/vX.Y.Z.md` in the working tree | Medium |

## Contradictions

| # | Point of Conflict | V1 | V2 | V3 | Impact |
|---|---|---|---|---|---|
| X-001 | Who types write commands | A script does every write; the model never types one | The agent types the page's lines; no write script ("duplicates them") | A script does every write; "the session never types a write command" | High |
| X-002 | Number of owner goes | One go before the merge; holding after the merge cannot change RELEASE | One go; a second go "adds a wait of minutes to hours for no new information" | Two goes; the tag go is given after the merge result is known | Medium |
| X-003 | Order of tag creation and tag proof | Table says the peel is checked BEFORE the push (R-3.2) but the step line creates and pushes in one command, proof after (C7): inconsistent inside V1 | Create and push in one line, proof after the push | Create, check, then push; the one-line form lets a wrong tag become permanent | High |
| X-004 | Whether to document a revert after a bad merge | No revert recipe: a revert merged back into DAILY would apply the revert to DAILY (R-6.3 item 3) | Gives `git revert -m 1 <merge-sha>` as the repair path, with no word on the merge-back consequence | Revert only as the owner's separate decision with the "blocks the next merge of the same commits" warning | High |
| X-005 | Does a dry run that shows the writes earn its place | Yes: `--dry-run` prints `WOULD` lines, about eight lines of code | No: a second code path; `--check` runs the read-only half for real | No: "would merge" proves nothing about the merge | Medium |
| X-006 | Whether the page structure may change | 12 H2 headings; the test's fixed anchor count becomes derived | Keep 9 H2 headings and 8 anchors so the structure test is unchanged | Keep 9 H2 headings and 8 anchors | Low |
| X-007 | Verdict on G5 (full suite) | Covered by release-testing and by CI's lint job | Dropped; CI already runs the same commands; policy belongs to brief 2's scorecard | Covered by release-testing; handoff H2 requires it as a non-waivable check or G5 to G7 vanish by accident | Medium |
| X-008 | Where release notes are read for `gh release create` | From the merge commit (`git show <merge-sha>:docs/releases/vX.Y.Z.md`) | From the merge commit | `--notes-file docs/releases/vX.Y.Z.md`, relative to the working tree, though its own prep-check runs on a detached checkout | Medium |
| X-009 | Is prep part of this skill | Yes: `/sc:release prep` is a mode of the command | No: an ordinary prep PR through pr-submit, before the skill | No: the skill edits no file and only checks | Medium |
| X-010 | Shape of `fixes` in the record | list of `{pr, merge_sha}` | list of repo paths | list of `<PR>:<sha>` | Medium |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | V1 | `ghr` wrapper: the only way scripts call `gh`; it adds `--repo`, refuses any option in `banned-options.txt` | High |
| U-002 | V1 | One shared `banned-options.txt` read by the wrapper, the skill tests and the docs test (replaces the private tuple at `test_release_procedure.py:52`) | Medium |
| U-003 | V1 | Facts file: every script step records `key=value` plus the literal command and exit code; evidence and result block render from it so the model types no value | High |
| U-004 | V1 | `--dry-run` prints `WOULD <command>` for every write with known shas filled in | Medium |
| U-005 | V1 | `type` field in the record and extension points (one `case`, one check array entry) for a future release type | Low |
| U-006 | V1 | Explains why the release PR is not opened with `/sc:pr-submit`: its fix loop pushes to the PR head, which is now STAGING | Medium |
| U-007 | V1 | Records `last_good_pin` (the RELEASE tip before the merge) in the Coder report block | Medium |
| U-008 | V2 | Three-PR delivery: page and test first (usable by hand and rehearsable), then skill, then server rules | High |
| U-009 | V2 | Fact that six promotions since v6.1.0 are untagged merge commits, so "untagged is a normal state" and the question whether every merge into RELEASE must be a tagged release (Q7) | High |
| U-010 | V2 | Promote the prep PR's merge commit, not a later DAILY tip (later PRs leave entries under `[Unreleased]`, G4 fails) | High |
| U-011 | V2 | Keeps the structure test untouched by changing only the text after "Step N" | Medium |
| U-012 | V2 | Owner edit in the Coder monitor text: "should require" becomes "hold while red" | Medium |
| U-013 | V2 | Minimal write-verb audit: the skill and command name no write verb, so `WRITE_VERB_CLASSIFICATION` stays short | Medium |
| U-014 | V2 | Question whether to make the scratch repo public so rulesets can be rehearsed (UNVERIFIED that it works) | Medium |
| U-015 | V3 | Fresh `git ls-remote` read of the STAGING tip before every outward step, never the local ref; merge pin comes from the record and never from the PR | High |
| U-016 | V3 | 15-row edge-case table: wrong-head merge, RELEASE moving, staging fix not in DAILY, conflict on `CHANGELOG.md`, tag exists, substring tag match `v1.4.1` against `v1.4.10`, release-prep voiding the go, workflow not running on STAGING, `no checks reported`, approval voided by a push, two concurrent runs | High |
| U-017 | V3 | Named stop codes `TIP_MOVED`, `FIX_MISSING`, `PROMO_BASE`, `REC_SHA_FORM`, `PRE_*`, with one seeded rehearsal failure per code and a test that every code has a case | High |
| U-018 | V3 | Page-versus-script equality test (`test_script_merge_commands_equal_page`) so command lines live in exactly two places | Medium |
| U-019 | V3 | Checked stale version holders (`package.json` 4.1.7, `plugin.json` 4.3.0, `VERSION` 3.7) and decided not to add them | Medium |
| U-020 | V3 | Cross-brief handoff list H1 to H5 (record form, non-waivable G5 to G7, exact tag match in post-release, STAGING workflow triggers and ruleset, identity file format) | Medium |
| U-021 | V3 | Owner go prompt pins the sha and the record URL; a change of the STAGING tip voids Go A | Medium |
| U-022 | V3 | `PRE_OPENPR`, `PRE_ANCESTOR`, `PRE_MERGE_SETTING` as start-time refusals, plus a merge-back "already merged back" short exit | Low |

## Shared Assumptions

| A-NNN | Assumption | Source agreement | Classification | Promoted |
|---|---|---|---|---|
| A-001 | Every promotion into RELEASE is a tagged, versioned release (a version bump, changelog cut, notes and tag each time). Six promotions since v6.1.0 were untagged (PRs 854, 856, 876, 911, 1229, 1248) and the shared context says "the tag goes on that merge commit" without saying "every time". | All three variants write one version and one tag per run; only V2 raises it (Q7) | UNSTATED | Yes |
| A-002 | A second person can approve both the release PR and the merge-back PR on every release (the author cannot approve, and each variant bans `--admin` inside the skill). PRs 1229 and 1248 merged with no approving review. Which accounts can approve is UNVERIFIED (V2 says so). | All three bans and all three stops on a missing approval | UNSTATED | Yes |
| A-003 | The next promotion into STAGING carries the last merge-back, so RELEASE is an ancestor of STAGING when the next release starts. The skill's start check needs this, but nothing says how STAGING advances (merge or fast-forward) or that the promoted DAILY commit descends from the merge-back. | V1 R-1.4(4), V2 R-1.5, V3 `PRE_ANCESTOR` all refuse otherwise; V2 alone asks brief 2 to check it at promotion | UNSTATED | Yes |
| A-004 | Because `test.yml` triggers only on the two current long-lived branches, the release PR into RELEASE is the first CI run the exact tree sees; "tested on STAGING" is manual or by release-testing only. A green PR run therefore counts as the pre-merge G2 and replaces the post-merge wait. | All three move G2 before the merge and rely on tree equality | UNSTATED | Yes |
| A-005 | The release PR's head is the STAGING branch itself, so a push to STAGING after the go is a push into the open PR; the only protection is the pin `--match-head-commit <sha>` plus the voided approval. Nobody discusses whether to open the release PR from a short-lived copy of the tested commit. | All three open the PR from STAGING | UNSTATED | Yes |
| A-006 | A record held in an issue body or comment is trusted input: any person or agent with write access can edit it. The skill treats it as evidence, the owner's own chat go as authority. | V1 R-1.6, V2 R-1.7, V3 R-1.5 | STATED | No |

## Summary

- Total structural differences: 5
- Total content differences: 16
- Total contradictions: 10
- Total unique contributions: 22
- Total shared assumptions surfaced: 6 (UNSTATED: 5, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: S-001, S-002, C-001, C-005, C-007, C-009, C-011, X-001, X-003, X-004
- Counted diff points for convergence: S (5) + C (16) + X (10) + A promoted (5) = 36
- Similarity check: well above the 10 percent threshold, so the debate runs.
