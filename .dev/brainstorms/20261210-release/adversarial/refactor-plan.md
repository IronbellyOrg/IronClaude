# Refactor plan: merge into the base (Variant 2, sonnet:refactorer)

Inputs: base `variant-2-sonnet-refactorer.md` (405 lines, 13 H2 sections numbered 0 to 12); non-base variants V1 and V3; `diff-analysis.md`; `debate/round1-*`, `debate/round2-*`, `debate/round2_5-response-*`; `invariant-probe.md`; `debate/emerging-consensus.md`; `debate/scoring-matrix.md`; `base-selection.md`. Path references below use V2's own ids (R-n.n are V2 requirement bullets, §n are its sections).

## Overview

- Base: V2. Incorporated from V3: the single script narrowed to two writers, record-pin, tag order, merge-back subset, record issue evidence, rollback default, the edge-case table and stop codes, handoff list. From V1: approval read before the go, why `/sc:pr-submit` is not used, idempotent writers, gate-verdict evidence, `last_good_pin`. From the debate and the invariant probe: the stateless SHAPE check, GO line, writers find the PR, allowlists, repository settings, `Test Summary` check, seven states, probe LOW items.
- Planned changes: 38 (listed below). Rejected alternatives: 24 (end of file). Overall risk: Medium. Highest risk is Change 1 (it turns V2's no-write-script design into a one-script design and touches sections 0, 2, 3, 4, 9 and 10), which is why Changes 2 to 9 fix the vocabulary first.
- The merged document keeps V2's outline (sections 0 to 12) so it answers the nine items of brief section 2 in order. It is a requirements spec, not code.

## Shared terms (use these exact words everywhere, so the merge reads as one document)

| Term | Meaning |
|---|---|
| `release.sh` | The one script, `scripts/release.sh` under the skill folder. Read-only subcommands `state`, `before`, `merged`, `tagged`, `back`; exactly two writers `merge` and `tag`. No other file writes git or GitHub state except the typed page lines in Change 4. |
| Writers' inputs | `<version>` and `--record <issue>` only. No sha, no PR number, no option. |
| `find_pr` | The writers find the release PR themselves with `gh pr list --repo IronbellyOrg/IronClaude --base <RELEASE> --head <STAGING> ... --json number,state,isDraft,isCrossRepository,headRefOid,mergeCommit`. `merge` needs exactly one open, non-draft, same-repository PR whose `headRefOid` equals the record commit. `tag` and `state` use `--state merged` and the one whose `headRefOid` equals the record commit. Stop `PR_SELECT` otherwise. |
| SHAPE | A stateless check of a candidate merge commit `M` against the record commit `C`: exactly two parents; `M^2` equals `C`; `M^1` is an ancestor of `C`; the tree of `M` equals the tree of `C`; `M` is reachable from the RELEASE tip. Needs no stored value. Run by `merge` after the merge (and again when `merge` finds the act already done), by `merged`, by `tag` before `git tag` (never skipped on a resume), and by `state`. Stop `MERGE_SHAPE`. |
| GO line | After the owner's go in chat, the agent posts one comment on the record issue: `GO <40-hex commit> merge,tag,release,merge-back` (narrower if the owner narrowed it), by the signed-in account. `merge` and `tag` need the newest GO line (newest `createdAt`) to name the record commit, and its scope to include the verb. Evidence and a consistency check, not the authority: the owner's chat go is the authority. Stop `NO_GO`. |
| Record | One comment on the record issue, first line the marker `RELEASE-CANDIDATE-RECORD`, newest by `createdAt` wins. Five keys: `version`, `commit` (40 hex), `decision` (`go` or `no-go`), `fixes` (full 40-hex commit shas added to STAGING after promotion, one per line, or `none`), `results` (free text, one line each for G5 and G7: pass, fail, or waived with the owner's reason; shown, never judged). Written by brief 2, never by this skill. `--record` must be an issue (not a PR) in this repository that carries the marker. |
| Final stop codes (14) | `RECORD`, `NO_GO`, `TIP_MOVED`, `NOT_ANCESTOR`, `TAG_EXISTS`, `PREP`, `SETTINGS`, `REVIEW`, `CHECKS`, `PR_SELECT`, `MERGE_SHAPE`, `TAG_PEEL`, `MB_FILES`, `ORIGIN`. Each has one failing case a stub `gh` and a temporary git repository can produce. |
| `state` words (7) | `NO_PR`, `PR_OPEN`, `MERGED`, `TAGGED`, `RELEASED`, `BACK_OPEN`, `DONE`, each read from git or GitHub, never from a file. |
| Role words | DAILY, STAGING, RELEASE only. The identity-file reader is brief 1; until it lands the script reads three environment variables (UNVERIFIED how brief 1 delivers names to scripts). |
| Model labels | `opus`, `sonnet`, `haiku` in the agent spec are labels only; no agent had a model set. |

## Planned changes

### A. Shape of the design (do first; the rest depends on these)

**Change 1. One script with two writers replaces "no write script".**
- Source: V3 R-3.1 and V1 R-3.1, narrowed by R2-A1 final stance 1, R2-A2 final stance 1, R2-A3 table row 1 (all three advocates, unanimous). Target: V2 §0 "the idea in one screen", §3 R-3.1 and R-3.2, §9.3 sizes, §10.1 and §10.2 file layout. Approach: restructure.
- Rationale: the two acts nobody can undo (the merge commit on RELEASE, the tag under the permanent `v*` rule) are where a typed sha and a sentence-order are the real exposure; the audit cost is small (`git tag` and `gh release` do not match `WRITE_VERB_RE`, `test_worker_contract.py:2822-2825`). Keep a plain statement that the script does not stop a raw banned command typed in a session; only the server settings and the capture do. Risk: High.

**Change 2. Writers take only `<version>` and `--record <issue>`; they find the PR.**
- Source: probe INV-006; R2.5-A1/A2/A3 cross-item 2. Target: V2 §2.4 command lines, R-4.1. Approach: replace. Drop V2's "PR number, digits only". Risk: Low.

**Change 3. Define SHAPE once and use it in four places.**
- Source: probe INV-001, INV-003, INV-018; R2.5-A1/A2/A3 responses (same check in three forms). Target: V2 R-2.7 (capture) and R-2.8 (tag proof). Approach: replace "`^1` equals the recorded RELEASE tip" with SHAPE. Add: the RELEASE tip before the merge is printed into the evidence for a person to read (`last_good_pin`, V1 U-007) but no check depends on a stored value. Risk: Medium.

**Change 4. What stays typed from the page.**
- Source: R2-A1 updated assessment item 4. Target: V2 §2.4. Approach: keep, edit. Typed and pinned by the existing page test: the release PR open, `gh pr checks --watch`, the notes line and `gh release create --verify-tag`, the merge-back PR open and its pinned merge, the GO line comment, the evidence comment. Add the reason the release PR is not opened with `/sc:pr-submit` (its fix loop pushes to the PR head, which is now STAGING; V1 U-006; `release-procedure.md:85`). Risk: Low.

**Change 5. `merge` writer, in order.**
- Source: V3 R-1.2, R-1.3; R2-A1 item 3; probe INV-019, INV-005, INV-007. Target: V2 R-1.4 and §2.4 Step 4. Approach: replace. Steps: read the record and the newest GO line (`NO_GO`); `git fetch`, fresh `git ls-remote` of the STAGING tip, `find_pr`; the STAGING tip, the PR `headRefOid` and the record `commit` must be equal 40-hex strings (`TIP_MOVED`); fresh RELEASE tip must be an ancestor of the record commit (`NOT_ANCESTOR`, checked again immediately before the merge, so the window is seconds; say plainly it is not zero because `gh pr merge` has no base pin); allowlist reads (Change 9); `gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <record commit>`; then SHAPE. If the act is already done, print `already_final` after running SHAPE. Risk: Medium.

**Change 6. `tag` writer, in order.**
- Source: V3 R-6.3; R2-A2 row 2; probe INV-018, INV-021, INV-003. Target: V2 R-2.8, §2.4 tag lines, §3 never-do row "tag". Approach: replace. Steps: read the GO line (needs `tag`); `TAG_EXISTS` reads the remote only (exact ref `refs/tags/vX.Y.Z`); find the merge commit two ways, by first-parent walk of RELEASE for the commit whose second parent is the record commit (`git rev-list --first-parent --parents`, capped, none or several is `MERGE_SHAPE`) and by `mergeCommit.oid` from `find_pr`; the two must be equal (`TAG_PEEL`); run SHAPE; if a local tag exists with the right peel push it, with another peel stop and tell the owner (never delete or move); create the annotated tag; compare `git rev-parse vX.Y.Z^{commit}`; only then `git push origin vX.Y.Z`. Risk: Medium.

### B. Record, go, stops, state

**Change 7. Record as one comment with five keys.**
- Source: V2 R-1.3 six keys, V3 R-1.5 comment form, R2-A3 final record fields (four), probe INV-017. Target: V2 R-1.2, R-1.3, R-1.7. Approach: replace. Rule used for the merge of the field lists: a key stays only if a check or the go prompt reads it. `version` stays (a record for another release stops `RECORD`); `decided_by` and `decided_at` go (GitHub gives the comment's author and creation time and the go prompt prints them); `results` is added (G5 and G7 lines, shown, not parsed). The record is evidence; the owner's chat go is authority. Flag: the field count was not settled in debate (V2 six, V3 four); brief 2 owns the record format, this is only what release needs. Risk: Low.

**Change 8. The GO line.**
- Source: probe INV-002, INV-005; R2.5-A1/A2/A3 cross-item 1. Target: V2 R-4.3, R-4.6, §5. Approach: insert. As defined in Shared terms. Author must be the signed-in account (A1, A2); an allowlist of record authors is not added (which accounts post records is UNVERIFIED; the go prompt prints the record's author and creation time so a mismatch is visible). Not adopted: a `--go <sha>` argument (not durable, breaks the "no sha argument" rule). Risk: Low.

**Change 9. Allowlists, not denylists.**
- Source: probe INV-007. Target: V2 R-2.4 rows for settings and review, R-3.3. Approach: replace. `squash`, `rebase`, `auto` must each equal `false`, `merge` must equal `true`; `reviewDecision` must equal `APPROVED`; `mergeStateStatus` must equal `CLEAN`. Anything else, including null or empty, stops with the value printed. Risk: Low.

**Change 10. The checks rule (G2 moved before the merge).**
- Source: V3 `NO_CHECKS`; probe INV-008. Target: V2 R-2.4 G2 row, §2.3 verdict. Approach: replace. `CHECKS` passes only if the aggregate check (today the job named `Test Summary`, `.github/workflows/test.yml:191-200`, which needs the other four jobs and runs `if: always()`) is listed for the exact head with bucket `pass`; `skipping`, `cancelled`, `fail` and `pending` are not a pass. The name is one constant; a one-line test asserts it exists in `test.yml`. Risk: Low.

**Change 11. Fourteen stop codes, one failing case each.**
- Source: R2.5-A3 final stop-code set (the fuller one; A1 asked for `PR`, A3's `PR_SELECT`). Target: V2 R-4.1. Approach: replace V2's 14 codes. Use the table in R2.5-A3 "Final stop-code set". `NOT_ANCESTOR` is skipped once `state` is past `NO_PR` (A-003). The first real run is expected to stop at `SETTINGS` and then at `REVIEW` until the owner acts. Risk: Low.

**Change 12. `state` has seven words and is the first call.**
- Source: probe INV-004; R2.5 all three. Target: V2 R-4.6. Approach: replace "five states". `SKILL.md` runs the typed line that belongs to the state and no other; it does not rely on a second `gh pr create` or `gh release create` refusing (never run: UNVERIFIED). Risk: Low.

**Change 13. One go, asked after the approval is read.**
- Source: V1 R-4.5, V2 R-4.3, V3 R-4.2 prompt content. Target: V2 R-4.2 to R-4.5. Approach: edit. The go prompt shows: the commit and the record URL, the record's author and creation time, `fixes`, the G5 and G7 `results` lines, the review state, the open-PR count into STAGING as an information line (what G9 becomes), what the go covers (merge, tag, release, merge-back). A bare "yes" does not count (worker contract rule on named scope). A change of the STAGING tip voids the go. Risk: Low.

**Change 14. Missing approval is a stop; the owner's way out.**
- Source: V2 R-4.5, V3 `REVIEW_REQUIRED`; probe INV-014. Target: V2 R-4.5. Approach: append one sentence: with no second approver the owner decides outside the skill (get an approval, or merge by hand with the pinned line and comment who, when and why, as `branch-protection.md` asks), then reruns; `state` accepts a hand merge only if SHAPE passes. The skill never types `--admin`. Whether the page keeps its owner-only `--admin` line is an owner question (section 11). Risk: Low.

### C. Gates, prep, checks

**Change 15. Gate verdicts G1 to G9, with evidence.**
- Source: V1 section 2.4 verdict table, V2 §2.3, V3 G table; X-007 outcome. Target: V2 §2.3. Approach: edit. G1 stays (version check); G2 moves before the merge (checks on the exact head, `CHECKS`, plus SHAPE tree equality after the merge); G3 and G4 stay as `PREP` at the record commit; G5 covered by release-testing and CI, with one result line in `results` shown at the go; G6 dropped; G7 covered by release-testing, one result line shown; G8 covered by release-testing; G9 becomes an information line. No demand that G5 or G7 be non-waivable (v6.0.0: the owner accepted a failed G5, ENR-H:59). Keep V1's catch history per gate. Risk: Low.

**Change 16. Release-prep placement (V2 R-2.1 to R-2.3 kept).**
- Source: V2 U-010, C-001 unanimous. Target: unchanged. Add: the promoted commit is the prep PR's merge commit, not a later DAILY tip (a later tip leaves `[Unreleased]` entries and G4 fails). Add (probe INV-015): a fix made on STAGING puts its changelog line under `[X.Y.Z]`, not `[Unreleased]` (one page sentence; brief 2 owns the fix instructions; the `changelog_maintenance.md:59` rule says always add to Unreleased, so the exception is written down). A `CHANGELOG.md` conflict in the merge-back PR is an expected owner step. Risk: Low.

**Change 17. Retire-data and version checks.**
- Source: V2 C-016, R2-A2 and R2-A3, probe INV-011, INV-024. Target: V2 R-2.4 C-row for retire data. Approach: edit. Version in two places (`pyproject.toml`, `__init__.py`; `--version` prints `__version__`, `src/superclaude/cli/main.py:19`); read at the record commit with `git show`, no checkout. `SOURCE_TAGS` (read by `git show <commit>:src/superclaude/cli/install_retired_data.py`) must name the newest `v*` tag, found with `git ls-remote --refs --tags origin 'v*'` and version sort; the argument must be `X.Y.Z` and above the newest tag; an empty tag list is a stop. Say on the page that the equality test (`tests/cli/test_install_retired_files.py:127-132`) is skipped where tags are absent (inferred for CI, no log read) and that the prep PR is where hashes are regenerated and checked. PR C tries `fetch-tags: true` on the test job (one ordinary PR first); ask release-testing to record whether its clone has tags and how many tests were skipped. No generator run in the preflight. Risk: Low.

**Change 18. Notes from the merge commit, in two fenced lines.**
- Source: X-008 unanimous; probe INV-022. Target: V2 §2.4. Approach: replace. `git show <merge-sha>:docs/releases/vX.Y.Z.md > <notes-file>` then a fenced `gh release create vX.Y.Z --verify-tag --repo IronbellyOrg/IronClaude ... --notes-file <notes-file>`, so `test_verify_tag_on_the_release_line` (`tests/docs/test_release_procedure.py:140-147`) still finds a fenced line starting `gh release create`. Risk: Low.

**Change 19. Long waits.**
- Source: R2-A3 section 5. Target: V2 R-4.6 and §10.3. Approach: append. The CI wait is the typed read-only `gh pr checks --watch` line, run in the background and repeated after a cut-off; `merge` reads the checks itself before it merges, so a cut-off wait cannot lead to a merge on a half-read result; a long wait for the second reviewer ends the run at `REVIEW` and the owner starts the same command again. No poll loop, timer or resume file. Risk: Low.

### D. Never-do list and enforcement

**Change 20. The never-do list is kept; the enforcement stack is rewritten.**
- Source: V2 R-3.1; debate C-009 outcome (unanimous after R2.5); probe INV-020, INV-023. Target: V2 R-3.1 to R-3.6. Approach: replace R-3.2, R-3.3, R-3.5, R-3.6. List unchanged: no squash, rebase, `--admin`, auto-merge, force push, tag move or delete, no push to the upstream parent; every `gh` names `--repo IronbellyOrg/IronClaude`. Stack, strongest first: (1) repository settings `allow_squash_merge`, `allow_rebase_merge` and `allow_auto_merge` off; the skill reads them as allowlists and never writes them; the owner switches them off (production has squash and rebase ON today per a GET on 10 Dec; `origin/integration` has 194 merge commits and 0 single-parent since 2026-11-27); one admin `--squash` attempt on the scratch repo (settings already off, account is admin there) tests that the setting binds an admin; fallback only if that attempt succeeds: a `["merge"]`-only key in its own ruleset with no bypass actor, plus the hook trigger. (2) The two writers. (3) SHAPE and the tag peel (they detect, they do not prevent). (4) Two text scans: the page's fenced-line scan stays; a second test reads every line of `release.sh` with the banned tuple extended by `--force`, `--delete`, `tag -d`, `tag -f`, and asserts only the two writer functions contain `git push` or `gh pr merge` (a tripwire; an option built in a variable escapes it; the tag rules are held by the server, `protect-release-tags.json`). (5) No hook now. Trigger to build one: the scratch admin squash succeeds, or a typed banned flag is ever seen. Correct V2's R-3.3: `scripts/apply_org_rulesets.py:123-130` lists `allowed_merge_methods` as a GitHub default and does not write it, so a `["merge"]` value would show as drift if that tool is pointed at this repository (UNVERIFIED whether it is). Admin bypass of a settings restriction is UNVERIFIED until the scratch attempt runs. Risk: Medium.

**Change 21. Worker contract.**
- Source: V2 R-3.4. Target: unchanged. `/sc:release` joins the never-as-worker list and takes no `--unattended`. Ask form: the last line starts `DECISION NEEDED:`; the coordinator relays it. Risk: Low.

### E. Merge-back, evidence, rollback, Coder

**Change 22. Merge-back rule.**
- Source: V3 R-2.5 and debate C-008 (unanimous after R2.5); probe INV-009, INV-012. Target: V2 R-2.6. Approach: replace "equal to the fixes list". The merge-back PR is RELEASE into DAILY as a merge commit pinned to its head. Its changed files, computed locally with `git diff --name-only origin/<DAILY>...origin/<RELEASE>` after a fetch (no 100-file cap; verified equal to the PR's file list on PR 1248, 137 files), must be a subset of the union of the files of the `fixes` commits, each read with `git diff --name-only --no-renames <sha>^1 <sha>` (right for merge commits and plain commits alike; `git show --name-only` on a merge commit lists 3 files where the first-parent diff lists 214); zero files when `fixes` is `none`; an unknown sha errors and stops. The merge-back is done only if RELEASE is not already an ancestor of DAILY (`DONE`). Risk: Medium.

**Change 23. Evidence on the record issue.**
- Source: S-004 unanimous (V3, V1); V2 R-5.1 fixed block; probe INV-017. Target: V2 R-5.1 to R-5.4. Approach: replace R-5.2 (PR comment). The block is the `CHECK name pass key=value` lines under one template (no facts file). Printed to chat first, also after a stop; the comment on the record issue is best-effort (a stop caused by an unreadable record cannot post). Contents: version, record commit and the record's author and time, the GO line, STAGING tip, PR number and `headRefOid`, settings read, review decision, checks, the merge commit and its parents, SHAPE result, the RELEASE tip before the merge (`last_good_pin`), the tag and its peel, the release URL, the merge-back PR number and result, the Coder sentence. Risk: Low.

**Change 24. Rollback by phase.**
- Source: V2 R-6.1 to R-6.5; V3 P1 to P4; V1 R-6.3 item 3. Target: V2 §6. Approach: edit R-6.2 only. Before the merge: stop, nothing to undo. After the merge, before the tag: fix forward by default (no tag, a fix PR into STAGING, a new record, a new release PR; the new run starts only after the merge-back has carried the bad merge to DAILY and a promotion has put it into STAGING, otherwise `NOT_ANCESTOR` refuses it; state that sequence); a revert (`git revert -m 1 <merge-sha>` as a PR into RELEASE) is the owner's separate decision, never automatic, with the warning that merging RELEASE back into DAILY then applies the revert to DAILY and that a reverted merge blocks the next merge of the same commits; keep the one exception that a one-parent squash got through needs a revert (PR 658 repaired by PR 662). After the tag: ship a new patch version; tags are permanent. Coder bump PR for a bad commit: the person does not merge the bump that pins it. Risk: Medium (fix-forward path is long, but it is stated honestly).

**Change 25. Coder.**
- Source: V2 R-7.1, R-7.2; R2-A3 C-012 sentence, accepted by all three in R2.5; V1 U-007. Target: V2 §7. Approach: edit. The skill only reports and makes no call to the Coder repo. One fixed result-block line with two values: `Coder: the bump for this release pins <merge-sha> (tag vX.Y.Z); this skill reports it and does not touch or judge the Coder bump PR.` Also print the RELEASE tip before the merge (`last_good_pin`). The four-part bump rule is dropped (it was never written into any IronClaude document; replayed on PR 601 it would have said hold). Owner handoff, never done by the skill: in the Coder monitor's PR text (`.github/workflows/ironclaude-upstream-monitor.yml`, about line 335) change "reviewers should require the AIDev02 contract build to pass before merging" to "do not merge while the AIDev02 contract build is red or has not been re-run by a person". Keep the dependency note (a bot-opened PR's first CI attempt is `action_required` until a person re-runs it; the Coder follows untagged promotions by design). Risk: Low.

### F. Rehearsal, docs, tests, registration, sizes

**Change 26. Rehearsal and dry-run.**
- Source: V2 R-8.1 to R-8.4; V3 R-8.3 seeded failures; debate C-013. Target: V2 §8. Approach: replace R-8.3 cycles. `--check` runs the real read half and writes nothing. No write dry run. Rehearse on a name-swapped copy of `clayphi/ironclaude-release-rehearsal-826` (private, `integration` and `master`, merge-commit only; cannot hold rulesets, HTTP 403; needs a third branch for STAGING, a stub record issue with a GO line, a seeded fix flowing back); no repo switch in the production script. Stub-`gh` and temporary-git-repository tests for the read-only stop codes; live cycles for the two writers, the merge-back, and one admin squash attempt. Cycle list: happy path; no-run-is-no-go and `CHECKS`; refusal (wrong record, moved STAGING tip); RELEASE moving after the go (`MERGE_SHAPE`); a hand one-parent squash then `tag` (no tag made); content-carrying merge-back (`MB_FILES`); resume from each of the seven states. Known findings to reuse from issue 826: `gh pr checks` seconds after opening can print `no checks reported`; a new repository may start no first runs; the release-prep PR merge line is still not written down (`release-procedure.md:73`). Risk: Low.

**Change 27. Docs and tests that change with it.**
- Source: V2 R-9.1 to R-9.4; probe INV-022. Target: V2 §9.1. Approach: edit. Page keeps nine H2 headings and eight anchors (`tests/docs/test_release_procedure.py:189-210`); only the text after "Step N" changes; role words used until brief 1 names the branches; the page says STAGING does not exist yet. PR A lists the test rows that change (`--base`, `--head`, `--branch`, `origin/master`, `origin/integration` tuples at `test_release_procedure.py:22, 30-31, 35, 44, 129`), and the notes lines of Change 18. Other docs: `CLAUDE.md:135` and `CONTRIBUTING.md:74` describe the model; `post-release.md:13` and its SKILL line 41 assume "the release gate tags the version" (brief 4); `/sc:release-split` already exists as a different job, so the routing row says so. Risk: Low.

**Change 28. Tests for the skill.**
- Source: V2 R-3.6, R-9.6; V3 R-9.4 page-equals-script test; probe INV-008, INV-023. Target: V2 R-3.6, R-9.2. Approach: replace. `tests/skills/test_release_protocol.py`: the raw-line scan of `release.sh` (Change 20); a substring check that the merge and push lines in `release.sh` equal the page's fenced lines (about 10 lines); `Test Summary` exists in `test.yml`; every one of the 14 stop codes appears in the script and in a stub test case; the GO stub test (a `go`, then a record for another commit, must refuse); SKILL.md and command contain no write verb; command file at most 100 lines (as `test_closeout_protocol.py` pins closeout's). Risk: Low.

**Change 29. Registration list.**
- Source: V2 R-9.5; seed-brief fact 2. Target: V2 R-9.5. Approach: keep, add: the command file, the protocol skill, one row in `HOW-WE-WORK.md` plus its byte copy in `plugins/superclaude/skills/sc-recommend/refs/`, `WORKER-CONTRACT.md` never-as-worker list and its test tuple, `docs/user-guide/commands.md`, the developer-guide mirror, `CHANGELOG.md`, `_OTHER_COMMANDS` in `tests/skills/test_how_we_work_routing_table.py`, `_POST_REFRESH_ADDITIONS` in `tests/skills/test_routing_refresh.py`, `tests/skills/test_worker_contract.py`; `make sync-dev` then `make verify-sync`; the plugin mirror is optional (sweep and post-release have none). Mark UNVERIFIED anything not opened. Risk: Low.

**Change 30. Write-verb audit cost, corrected.**
- Source: probe INV-022; R2.5-A1 correction 3, R2.5-A2, R2.5-A3. Target: V2 R-9.6. Approach: replace. "About two rows" was the delta against the no-script option, not the cost. The audit keys one row per distinct matching line in every file under skills, commands and agents, prose included (`test_worker_contract.py:2814-2825, 2879-2886`), and a stale row fails (`:4320-4325`); closeout's two scripts carry 15 rows (`:4236-4312`). Expect 10 to 25 rows for PR B (UNVERIFIED until the script exists); PR B lists them. `git tag`, `gh release` and `gh issue comment` lines are invisible to the audit. Risk: Low.

**Change 31. Sizes and the order of work.**
- Source: V2 R-9.7, R-9.8; R2.5 estimates. Target: V2 R-9.7, R-9.8. Approach: edit. `SKILL.md` at most 120 lines (ceiling 127); command at most 100; `release.sh` about 300 to 380 lines (estimates of the advocates, UNVERIFIED), against closeout's 1575 script lines; templates two (go prompt, result block). Three PRs, each green alone: A the page and its test (usable by hand, rehearsable; fixes the "two PRs" slip in V2 section 0 to "three"); B the skill, command, script and registration; C owner settings (squash, rebase and auto off), the optional `fetch-tags` try, the Coder text. PR C lands before the first real run. Risk: Low.

**Change 32. Files of the skill.**
- Source: V2 R-10.2; R2-A1 and R2-A2 file lists. Target: V2 §10. Approach: replace. `src/superclaude/commands/release.md`, `src/superclaude/skills/sc-release-protocol/SKILL.md`, `scripts/release.sh`, `templates/go-prompt.md`, `templates/result.md`. No refs folder, no second script, no facts file, no banned-options file. Models: the two skills it is modelled on, and what is NOT copied (V2 R-10.4): closeout (lean, scripts do the writes, fixed result block), pr-submit (the fork rule and the verified pin), sweep or post-release as they fit; not copied: closeout's adopted-code extras, issue's size. Risk: Low.

### G. Edge cases, handoffs, open questions, left out

**Change 33. Edge-case table, trimmed.**
- Source: V3 U-016; R2-A3 section 6. Target: new `### 4.x` under V2 §4 (no new H2). Approach: insert. Use the 15 rows with a "covered by" column from R2-A3 section 6 and three honest gaps (RELEASE moving is detect-only after the merge; a merge-back conflict on `CHANGELOG.md` is the owner's; typed lines are covered by the page test, not by code). Risk: Low.

**Change 34. Handoffs to the other briefs, in one table.**
- Source: V3 U-020 H1 to H5; V2 "asks"; debate. Target: V2 §11 (new `### 11.x`). Approach: insert. Brief 1: STAGING needs the workflow triggers (`test.yml:3-8` lists two branches), a `deletion` rule, the identity-file reader; ruleset inventory note that `["merge"]` shows as drift in `apply_org_rulesets.py`. Brief 2: the record format (marker line, five keys, newest wins), a staging fix's changelog line under `[X.Y.Z]`, run the "RELEASE is an ancestor of STAGING" check at promotion, G5 and G7 result lines, record whether the clone has tags and how many tests were skipped. Brief 4: post-release gets the tag, the merge commit and the version; exact tag match (its `git tag --list` substring fallback may match `v1.4.1` against `v1.4.10`, UNVERIFIED); `post-release.md:13` and its SKILL line 41. Risk: Low.

**Change 35. Open questions for the owner, each with a recommendation and one line per answer.**
- Source: V2 section 11, V1 section 11, V3 open questions, debate. Target: V2 §11. Approach: rewrite the list. At least: (1) is every promotion into RELEASE a tagged release (six untagged promotions since v6.1.0: PRs 854, 856, 876, 911, 1229, 1248); recommend yes, no `--no-tag` mode, say so on the page. (2) Which account can give the second approval (none known, UNVERIFIED), and does the page keep its owner-only `--admin` line; recommend a named second approver, the skill never types `--admin`. (3) Switch off squash, rebase and auto-merge on the repository (production has them on); recommend yes, DAILY has used merge commits only since 2026-11-27. (4) Try `fetch-tags: true` on the test job. (5) Edit the Coder monitor text. (6) Where a staging fix's changelog line goes (brief 2). (7) Should the Coder monitor follow the tag instead of the RELEASE branch (V3 Q7); recommend yes, as a Coder-repo change, outside this skill. Mark which need the owner and which are brief 2's or 1's. Risk: Low.

**Change 36. Deliberately left out: merge the three lists and add the debate's cuts.**
- Source: V2 §12, V1 §12, V3 "Deliberately left out"; debate. Target: V2 §12. Approach: merge, de-duplicate. Add the Rejected list below in short form. Risk: Low.

**Change 37. Fix the internal slips found by scoring.**
- Source: `scoring/quant.md` V2 items 1 to 3; base-selection K4 and L1 for V2. Target: V2 §0 and R-1.4 and R-1.6. Approach: edit. "Two PRs" becomes three PRs; R-1.6 says the scan finds no write verb in SKILL.md and the command, and that `release.sh` holds `git push` and `gh pr merge` only in the two writers; R-1.4 states that the PR head must equal the record commit BEFORE the merge (inside `merge`), not only after; R-6.2 and Q7 agree that untagged is a normal state today and that the answer to question 1 may end it. Risk: Low.

**Change 38. Provenance annotations and the reading guide.**
- Source: protocol provenance system. Approach: each section carries `<!-- Source: Base (original) -->`, `<!-- Source: Base (original, modified) - reason -->` or `<!-- Source: Variant N (agent-spec), Section ref - merged per Change #N -->`; a header with base, merge date. Add at the top a "How to read this" paragraph: the nine items of the brief map to sections 1 to 9; section 10 is the file layout, 11 the open questions and handoffs, 12 what was left out; an answers-first table "The nine answers in one screen" (one line per brief item). Risk: Low.

## Changes NOT being made (considered and rejected, with the debate evidence)

| # | Non-base approach | Where | Why the base or the consensus is better |
|---|---|---|---|
| 1 | `prep <X.Y.Z>` mode that edits files and opens the prep PR | V1 R-2.5 | X-009 unanimous: the skill checks and never edits; an ordinary prep PR via `/sc:pr-submit` is today's practice |
| 2 | `type` field and extension points for a future release type | V1 R-1.3, 0.3 | Traces to nothing in the brief (conceded by A1) |
| 3 | `ghr` wrapper and a shared `banned-options.txt` | V1 R-3.3, R-3.5 | The writers take no pass-through arguments, so there is nothing to refuse (conceded by A1) |
| 4 | `facts.env` that renders evidence | V1 R-5.1 | Pasted `CHECK` lines under one template are enough (conceded by A1) |
| 5 | `--dry-run` printing `WOULD` lines, and `--scratch` | V1 R-8.2, R-8.6 | Placeholder shas prove nothing; `--check` runs the real read half (X-005) |
| 6 | Twelve H2 headings, derived anchor count | V1 R-9.1 | Nine headings keep the structure test untouched (X-006) |
| 7 | Three scripts and 11 files | V1 R-10.2 | One script, five files (S-002) |
| 8 | Two owner goes | V3 R-4.2 | A second go lengthens the untagged window and changes nothing (conceded by A3) |
| 9 | Refusing on `scorecard` and `open_blockers` | V3 R-1.1 | Re-judges the owner's go (v6.0.0, ENR-H:59); results are shown not judged |
| 10 | A generator run (`gen_retired_install_data.py --check`) and `uv run` in the preflight | V3 R-2.4 | Needs a checkout and runs candidate code in a read-only step; the prep PR checks hashes |
| 11 | `RELEASE_SCRATCH_REPO` switch inside the script | V3 section 8 | A repo switch next to the writes; use a name-swapped copy |
| 12 | A 45-key evidence block and about 50 tests | V3 section 5, 9b | Over the size rule |
| 13 | The page's `git revert -m 1` as the default repair | V2 R-6.2 | Merge-back would carry the revert into DAILY; fix forward by default |
| 14 | "Changed files equal the fixes list" | V2 R-2.6 | False stop when a fix already reached DAILY; subset rule |
| 15 | `promoted_from` merge-back bound | V1/V3 | The PR file list is already a merge-base diff, so the bound never fires (A3, verified on PR 1248) |
| 16 | Evidence as a comment on the release PR | V2 R-5.2 | A stop before a PR exists has nowhere to write |
| 17 | A `["merge"]` ruleset key as the primary control | V1, V2 R-3.3 | May not bind the admin (`protect-master.json:8`); cannot be rehearsed on the scratch repo (HTTP 403); kept as a fallback only |
| 18 | `--go <sha>` argument on `merge` | probe INV-005 | Not durable across a new session and breaks "no sha argument" |
| 19 | An author allowlist for the record | A3 R2.5 | Which accounts post records is UNVERIFIED; GO author is the signed-in account; author and time are printed for a person |
| 20 | A PreToolUse hook for banned flags | V1 Q-4, V2 R-3.5 | Not now; trigger named |
| 21 | A lock for two concurrent sessions | V3 | Writers read before they write and end `already_final`; a lock is a second source of truth |
| 22 | Candidate tags, per-release branches, freeze of DAILY, calendar, approvals workflow, notifications, old-release maintenance | brief 3 section 3 | Out of scope by decision |
| 23 | Any call to the Coder repo, a Coder bump helper, the four-part bump rule | V1 R-7, V3 | Report only |
| 24 | A plugin mirror of the command and skill | V1, V2, V3 | Not needed by any test (sweep and post-release have none) |

## Risk summary

| Change | Risk | Impact if wrong | Rollback |
|---|---|---|---|
| 1 | High | The design shape changes in five sections; terms drift | Fall back to V2 as written plus three fixes (the floor all three advocates named); the page lines are unchanged |
| 3, 5, 6, 20, 22, 24 | Medium | A guard is worded too weakly or too strongly | Each is one bullet; the debate files give the alternative |
| All others | Low | Wording | Edit the bullet |

## Review status

Auto-approved (no `--interactive`). Approval: auto-approved, 2026-12-10. Overrides: none.
