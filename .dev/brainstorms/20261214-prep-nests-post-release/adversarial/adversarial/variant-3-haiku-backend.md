# Design proposal: release preparation includes documentation synchronization

Persona: backend, with emphasis on contracts, saved evidence, safe retries and operations.

Evidence labels: VERIFIED means read directly in this checkout. INFERRED means a proposed design or a consequence of verified code. UNVERIFIED means not established by a direct check.

## 1. Summary and thesis
[INFERRED] Put the existing documentation pass inside release preparation, after its metadata commit and before its single pull request.
[INFERRED] Freeze a full commit ID instead of requiring a tag, and save that ID with every proof.
[INFERRED] Keep the install runner, the three workstreams and the person's merge decisions; add no pipeline command.
[INFERRED] Thesis: preparation is complete only when the saved documentation pass matches the candidate's code, not merely its version number.

## 2. Anchor and saved schema
[INFERRED] Use the prep branch's committed version bump, not the future merge commit and not a moving `integration` tip.
Freeze `HEAD^{commit}` immediately after the five metadata files are committed.
Pass its full 40-character commit ID as `--commit <sha>` to the nested pass.
Resolve an explicitly supplied ref once with `git rev-parse --verify <ref>^{commit}`; reject missing, ambiguous or option-shaped input.
Read code, feature lists and changelog content from that resolved commit throughout the pass.
Never resolve `HEAD` again halfway through a run.

[INFERRED] Add `--commit <ref>` to the standalone command, default `HEAD`.
The version remains required, accepts `vX.Y.Z` or `X.Y.Z`, and is saved canonically as `vX.Y.Z`.
The version at the anchor must agree with the requested version; disagreement stops rather than silently documenting another release.
A tag is optional information, not a fallback lookup or a condition for starting.
When supplied as the commit ref, `refs/tags/vX.Y.Z` is resolved like any other ref.

[INFERRED] Change the existing manifest template to schema version 2, with these exact field rules.

| Field | Meaning and constraint |
|---|---|
| `schema_version` | Integer `2`; readers reject unknown newer schemas. |
| `version` | Canonical release name, such as `v6.4.0`, never a branch name. |
| `tag` | Exact matching published tag name or JSON `null`; never put a commit ID here. |
| `anchor_ref` | Original input, `HEAD` for the default, for explanation only. |
| `anchor_commit` | Resolved full commit ID, required and authoritative. |
| `base_commit` | Frozen `origin/integration` commit for nested prep, otherwise JSON `null`. |
| `previous_version`, `previous_tag` | Existing baseline labels; either may be `null` as applicable. |
| `previous_commit` | Resolved baseline commit, or `null` for a full first pass. |
| `status` | `in-progress`, `success`, `partial` or `failed`; only success satisfies prep. |
| `write_paths` | Exact repository-relative paths approved by the consolidated plan, including generated evidence. |
| `verified_files` | Map of final A/B document paths to SHA-256 content hashes; excludes manifest, report and audit log to avoid self-reference. |
| `workstreams.C_install_deploy.e2e.commit` | Commit actually installed, not the current branch tip. |
| `workstreams.C_install_deploy.e2e.baseline_commit` | Actual upgrade baseline, or `null`. |

[INFERRED] Keep the existing inventories, coverage checklist and three workstream objects.
Keep `ran`, `result`, `target`, `transcript` and `carried_forward_from` in the install evidence object.
Save a real US Central timestamp with its numeric offset in `generated_at`, using America/Chicago daylight-saving rules.
Do not rewrite a successful manifest merely to refresh that timestamp.
The report header names version, optional tag, anchor ref, anchor commit, base commit, baseline commit and completion status.
The run and result headers also carry `anchor_commit`, so a caller can reject results for another candidate.

[VERIFIED] The current manifest has schema version 1, `tag`, `previous_tag` and no anchor commit.
Its report header identifies the version and tag, and the baseline only by tag.
Sources: `src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json:1-11` and `templates/post-release-report.md:7-14` in that same skill folder.

## 3. What the three workstreams prove
[INFERRED] These limits apply even when a pre-tag pass is fully green.

| Workstream | What the pre-tag pass proves | What it cannot prove | After the tag |
|---|---|---|---|
| A, user documentation | Examples, features and options match the frozen candidate; missing coverage is recorded. | That the final tag exists, or that a tag URL already works. | Check published links when needed; do not rerun all writing by default. |
| B, technical documentation | Described interfaces, data rules and call paths match source at the anchor. | That a later merge introduced no code change, or that production operations succeeded. | Release gates compare the tested tree with the shipped tree; investigate any difference. |
| C, install and deployment | A real clean install and upgrade work for the saved commit, with real transcripts. | Downloading the not-yet-published tag; publication or release-merge integrity. | Verify publication and the tagged merge separately; optionally run the same runner on that tag. |

[INFERRED] A and B retain their current evidence rules and justified gap lists.
A known missing user instruction or contradicted technical claim keeps prep incomplete.
C may truthfully finish its report with a red result, but prep must not mistake an honest report for release readiness.
For this installable repository, prep requires a fresh green candidate run, not a previous release's carried-forward green.
A dry run does not count, even when its output contains the word GREEN.

[VERIFIED] The existing playbook requires source-backed user examples, reconciled technical claims and rerunning changed install scripts.
The install runner accepts a commit, resolves it, and can install from a local archive when the remote cannot expose that commit.
It prints both the resolved candidate and whether the source was a remote URL or local archive.
Sources: `src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:44-68,89-108`; `docs/testing/release/e2e-install.sh:6-16,70-73,118-119,244-273`.

## 4. Nesting and script contract
[INFERRED] Declare one shared dependency-default table in the existing release page, next to its prep items.
The prep skill and command point to this table instead of copying defaults.
Only the table names substitute skills; the prep body invokes parameter values and describes inputs and outputs, not their internals.

| Parameter | Default | Public contract used by prep |
|---|---|---|
| `DOCS_SYNC_SKILL` | `sc:post-release-protocol` | Version, full commit ID, base commit and output directory in; saved manifest and existing result block out. |
| `PR_SUBMIT_SKILL` | `sc:pr-submit-protocol` | Existing pull request arguments, with monitoring level 3 and base `integration`. |

[INFERRED] These are internal shared values, not new command-line override flags.
The docs skill accepts both the command and a parent skill as callers; its current command-only trigger must change.
Prep invokes `DOCS_SYNC_SKILL` after a metadata-only check and metadata commit, and before the final check and docs commit.
Default output remains `docs/testing/vX.Y.Z/`; nested prep requires that exact directory.
The input `base_commit` is internal to the nested call, not a standalone `--base` option.
Prep never invokes release testing or release publication inside this call.

[INFERRED] Extend the existing read-only script, not a new helper or writable state service.
Add `check X.Y.Z --metadata-only`, incompatible with `--pr`, to run the existing eight legs before the metadata commit.
Default `check` runs those eight legs plus `docs_sync`; only the default complete check admits the prep PR.
`propose` keeps the existing version, role, previous-release and unrelated-change refusals.
Add two successful routing words: `DOCS_REQUIRED` means metadata is committed but docs are absent or incomplete; `DOCS_READY` means saved docs are complete and need the final check/commit/PR step.
Keep `PREP_IN_PROGRESS` for unfinished metadata, and bare no-version proposals read-only.

[INFERRED] Extend the last-line grammar by one optional saved-base field; brackets mean optional fields, not printed characters.
```text
RELEASE_PREP <WORD> [version=X.Y.Z] [base=<branch>] [pr=<n>] [commit=<40hex>] [base_commit=<40hex>] [token=<t>|leg=<l>] next: <text>
```
The new docs words use `commit=` for the frozen scan anchor and `base_commit=` for the resolved development base; `PREP_MERGED` still uses `commit=` for the prep PR merge commit.
The script supplies both IDs before the nested call, so prep does not become a second reader of branch state.
Fields retain the displayed order; parse the word and fields, never the human sentence after `next:`.
All existing success words and both new words exit 0; `REFUSED` and `CHECK_FAILED` exit 1; usage errors exit 2.
Default check failure emits `CHECK_FAILED leg=docs_sync`, not a new family of check statuses.
Add refusal tokens `docs_manifest_invalid`, `docs_anchor_changed` and `base_moved` for unreadable/malformed saved data, changed candidate lineage/code, and an outdated prep base respectively.
An absent or honestly incomplete manifest routes to `DOCS_REQUIRED`, not malformed-data refusal.
Script diagnostics precede exactly one final line; the script writes no manifest and invokes no other skill.

[INFERRED] For open PRs, fetch the recorded head ID through the existing PR reader and validate the saved pass before printing `PREP_PR_OPEN`.
If the PR head differs from local HEAD, refuse `docs_anchor_changed` rather than validating the wrong checkout.
A merged PR is still found before checking local dirt; validate its saved manifest and source from the merge commit.
No broad failure-to-success fallback is permitted.

## 5. Release-prep changes
[VERIFIED] Prep currently forbids both running post-release and writing outside its five files; its dirty-tree check would reject nested docs.
The eight legs and merge-commit reading already exist and should remain intact.
Sources: `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:15,23-28,58-61`; `scripts/release_prep.py:306-318,586-595,648-658`.

[INFERRED] Keep all eight legs, in their current order: `version_format`, `version_files`, `unreleased_empty`, `section_ok`, `entries_kept`, `tag_absent`, `source_tags`, `notes`.
They check version shape, agreeing version files, empty pending changelog, one release section, retained entries, no premature tag, retire-data source tags and finished release notes respectively.
Append `docs_sync`, which checks schema, version, status, anchor ancestry, allowed suffix changes and the real candidate install evidence.
Read the report, manifest and referenced transcript from the checked tree, not a nearby working copy, in merged-PR mode.
Missing evidence, `ran=false`, a dry-run transcript, or the wrong candidate makes this leg fail.

[INFERRED] Change `_dirty`, the unrelated-change detector, to accept its existing paths plus exact `write_paths` from the validated current-version manifest.
Read status with `--untracked-files=all` so new evidence directories are checked file by file, not as collapsed directory names.
Permit only the exact report, manifest and audit paths before the consolidated plan exists.
Reject absolute paths, parent traversal, symlinks, duplicate normalized paths and protected/generated output paths.
A plan can add documentation files and discovered install assets, not arbitrary source modules or unrelated configuration.
Both sides of a rename must be planned; an unplanned deletion remains dirty.
Do not permit every file under `docs/`, and do not permit another version's evidence directory.
The script validates permissions to resume, not the truth of prose; code review still owns that judgment.

[INFERRED] Keep prep at 80 lines: retain intake, state routing, bounded repairs, stage/commit ownership and the person's merge stop.
Replace the five-files-only boundary with five metadata paths plus the validated docs plan; replace the post-release ban with the parameterized call.
Keep bans on release testing, publication, branch creation and automatic merging.
Its command mirrors those boundary changes and lists the new routing words, without copying nested internals.

[INFERRED] Step 2 adds documentation synchronization between retire data and opening the prep PR.
It explains two commits in that one PR and requires the complete check before submission.
Version bump and retire data remain prep-owned; the nested pass reads them but does not regenerate them.
Changelog cutting must precede the pass, since the pass reads that section for release intent.
Release notes are the only direct writing overlap: workstream A may correct wording, but must preserve the finished notes and current version section.
Any release-specific fix goes under the candidate's version section, never under `[Unreleased]`.
Step 6 drops the mandatory docs branch/run, stale line-number explanation and removed guide promises; it becomes publication verification and optional targeted follow-up.

## 6. Post-release changes and size budget
[VERIFIED] Wave 0 currently refuses a missing tag, and the baseline procedure skips manifests without tags.
The existing audit log appends run/result records and records aborted runs.
Sources: `src/superclaude/skills/sc-post-release-protocol/SKILL.md:69-74,95-101,223-231`.

[INFERRED] Wave 0 validates version, frozen commit, optional tag information, output writability and saved-run compatibility.
Replace the missing-tag stop with missing-commit and version-mismatch stops.
An absent tag is expected before release, not an integrity warning.
A candidate not yet on `integration` is also expected; nested prep checks that its saved base is in its ancestry instead.
Keep the published-tag ancestry warning only when the operator explicitly targets a published tag.
Report an unreachable remote as unverified, never as proof of tag absence or publication.
A dirty working copy does not change the scan anchor and must not be installed as though it were that anchor.

[INFERRED] Select the highest lower numeric release version with a successful same-repository manifest whose commit is an ancestor of the new anchor.
For schema version 2, use `anchor_commit` even if `tag` is null.
For legacy schema version 1, resolve its exact tag to a commit and inspect the accompanying report for incomplete/RED evidence; exclude uncertain baselines.
Skip legacy tag-null records without a recorded anchor, incomplete runs and the current version as previous-release baselines.
Duplicate conflicting baseline records stop selection; do not pick by file time.
If no valid baseline remains, run the existing full first pass and explain why.
Use `previous_commit..anchor_commit` for the delta and read release intent from `anchor_commit:CHANGELOG.md`.
A same-version saved pass is a retry checkpoint, not the previous-release baseline.

[INFERRED] Keep all existing files and move duplicated detail into them, with no new ref directory or helper service.
Put discovery, classification, warnings and install instructions in `refs/workstream-playbook.md`.
Put baseline compatibility, schema rules and retry rules in `refs/additive-diff.md`.
Put team roles and the consolidated-plan gate in `refs/fan-out-pattern.md`.
Put safety, failed writes and secret handling in `refs/golden-rule-evidence.md`.
Make `templates/post-release-report.md` the one source for full run/result header shapes and report layout; retain marker names in the skill's reference instructions.
Keep the manifest template the single field-name source; the report explains those fields without defining another schema.

[INFERRED] Target a 120-line skill: 12 input/caller lines, 12 guardrail lines, 54 wave lines, 22 return/error lines and 20 headings/reference lines.
Enforce the hard 127-line ceiling; the prep ceiling remains 80 and the post-release command ceiling becomes 100.
Delete repeated purpose essays, discovery tables, workstream recaps, execution overview and repeated header explanations rather than compressing them into unreadable long lines.
The roughly 100-line command owns required version, `--commit` default `HEAD`, existing `--output`, examples and activation only.

## 7. Standalone command and after-tag work
[INFERRED] Keep `/sc:post-release`, the standalone documentation synchronization command.
Its name is compatibility, not a timing restriction: it now works before or after a tag.
An operator documenting an old release must supply `--commit refs/tags/vX.Y.Z`; the default HEAD deliberately means the current committed candidate.
The command still does not commit, push or open a PR without authorization; nested prep owns those actions for its own branch.

[INFERRED] No mandatory second full documentation pass runs after tagging.
The release owner still verifies the published tag, GitHub release, exact merge commit and merge-back.
If a tag-download defect appears, run the existing install runner against `refs/tags/vX.Y.Z` and save separate evidence, without overwriting the pre-tag proof.
If docs need correction, use a fresh branch from `integration` and an ordinary reviewed PR into `integration`.
State plainly that this correction did not ship in the immutable tag; never imply that a later docs commit repaired an already-published release.
Do not fill in `tag` inside an already-merged pre-tag manifest merely to make it look post-tag.

## 8. Landing changes and safe retries
[INFERRED] Use one prep PR into `integration`, normally with a metadata commit followed by a docs/evidence commit.
The prep person commits metadata only after the eight-leg check; commits docs only after the complete check; opens or updates the same PR through `PR_SUBMIT_SKILL` with monitoring level 3.
The release owner merges it by hand, with a merge commit, and reruns preparation to get the checked merge ID for promotion to `staging`.
No docs-only PR is normally opened after that merge.

[INFERRED] A successful record is reusable only when its anchor is an ancestor of the candidate and every later change is approved documentation or evidence.
For this repository, the documentation-only allowance is Markdown under `docs/`, root `README*.md` and `KNOWLEDGE.md`, plus the exact evidence directory.
It never includes installed command/skill Markdown under `src/`, executable files or arbitrary files merely because they live under `docs/`.
Validate actual document bytes against `verified_files`, not just names in `write_paths`.
Check document hashes from the merge tree in merged-PR mode; hash UTF-8 file bytes with the standard library, adding only `hashlib` to the current imports.
A missing or changed verified document fails `docs_sync`; the pass must reverify it before updating its hash.

[INFERRED] If C changes an install script, stop success publication, let prep check and commit that source fix, then start a new anchored pass on the resulting HEAD.
Rerun C against that new commit and reconsider the affected A/B claims before writing success.
Do not claim that an install of the old commit proves an uncommitted fix.
The final docs/evidence commit therefore contains no untested executable change.

[INFERRED] Retry behavior is explicit.

| Situation | Required behavior |
|---|---|
| Interrupted before metadata commit | Recheck existing metadata, skip finished items and commit only remaining differences. |
| Interrupted during docs | Read the in-progress manifest and existing plan; preserve edits and transcripts; resume unfinished checks at the same anchor. |
| Result printed but manifest not complete | Treat as incomplete; a chat success alone cannot admit prep. |
| Docs commit exists, PR absent | Validate hashes and anchor, skip writing and install, then open the one prep PR. |
| PR open with matching evidence | Print its merge instruction without a new commit, audit entry or install run. |
| PR merged | Read every leg from its merge commit, skip all writing and return the existing testing handoff. |
| Prep branch force-pushed/rebased | If the saved anchor is absent or no longer an ancestor, refuse `docs_anchor_changed`; explicitly re-anchor and reverify, never silently reuse. |
| `integration` moves before merge | Refuse `base_moved`; the person updates the prep branch, then reruns the pass on its new committed candidate and records the new base. |
| `integration` moves after merge | Validate the historical prep merge, not the present tip; later source changes require their own candidate pass before being promoted. |

[INFERRED] When validating a merge, compare the recorded base with the merge's first parent, not today's `integration`.
Any unexpected code added by that merge fails the anchor-to-candidate allowance and needs a fix PR before promotion.
Read remote state again before PR submission; no check eliminates the need to validate the actual merged tree afterward.
Write `status=in-progress` before writers begin and `status=success` last, after report and transcript writes succeed.
Keep append-only audit history for real attempts; a validated no-op does not start another attempt.
A malformed saved manifest refuses with its path and preserves all files for explicit recovery; do not overwrite it with invented empty state.

## 9. Install proof ownership and handoffs
[INFERRED] Workstream C owns proving its documentation and install changes before the prep PR.
It calls `docs/testing/release/e2e-install.sh`, the existing clean-install runner, for fresh install, upgrade and repeated update scenarios, using the frozen candidate and an explicit upgrade baseline.
It saves scenario exit codes, complete scrubbed transcripts, source selection and the resolved candidate/baseline IDs.
It checks that the candidate's printed version matches the requested version; the runner's exit status alone does not establish that equality.
No new install runner, wrapper script or second set of installation instructions is introduced.

[VERIFIED] Release testing owns promotion to `staging`, the release regression rows and the person's go/no-go record.
Its handoff already requires a successful record check on the exact staging head; safety rows are not waived.
Sources: `src/superclaude/commands/release-testing.md:14-21`; `src/superclaude/skills/sc-release-testing-protocol/refs/run.md:15-18,59-79`.

[INFERRED] Change the handoff for issue 1267, the release-testing work, to say prep includes the saved docs pass before promotion.
Keep its existing readiness checks and candidate record shape; add a docs-evidence check before promotion, reusing the prep script's read-only validation logic rather than a second parser.
Expose that same `docs_sync` validation through `check X.Y.Z --docs-only --commit <sha>`, incompatible with metadata-only, base and PR modes; it reads committed evidence, checks anchor/hash/install rules without comparing today's development tip, and emits the existing `CHECKED_OK` or `CHECK_FAILED leg=docs_sync` grammar.
Release testing runs it at the chosen `integration` commit and again at each changed staging head before GO; no new success word or writable subcommand is needed.
Testing still runs all its required install/safety rows against the staging head and honors its own rerun rules.
A prep transcript is useful context, not a row PASS for a different commit; identical trees do not authorize forging the row's evidence commit.

[INFERRED] Change the handoff for issue 1269, the future release-publication work: a passing docs manifest is part of the candidate, not a command to run after shipping.
Keep its exact-head record check, tested-tree integrity checks, publication and merge-back responsibilities.
Replace the proposed mandatory next-docs command with completion/publication status and optional tagged-download verification guidance.
The release owner promotes tested `staging` content into `master`; the page's older direct `integration` promotion text must be reconciled by that existing work, not a new alternate flow here.
All ordinary content PRs for this change and for prep target `integration` through the shared PR-submit dependency with monitoring level 3.

[VERIFIED] A direct glob for `src/superclaude/commands/release.md`, the proposed release command file, found no file in this checkout.
[UNVERIFIED] No live GitHub issue state was queried in this read-only design run; the issue numbers identify coordination targets, not verified current implementation promises.

## 10. Tests, documentation and cuts
[VERIFIED] Current tests pin the exact five-file stage line, prohibit the nested command, and require the old tag-only stop.
The installed file inventory already includes exactly the existing post-release refs and two templates, so moving prose between them need not change installation packaging.
Sources: `tests/skills/test_release_prep_protocol.py:56-95`; `tests/skills/test_post_release_base_branch.py:123-148`; `tests/unit/test_cli_install.py:217-222`.

[INFERRED] Update existing tests, not a new test harness.

| Existing location | Required change |
|---|---|
| `tests/release_prep/test_check.py` | Keep eight metadata failures; add complete docs, missing docs, wrong anchor, modified verified doc, RED/dry transcript and merged-tree cases. |
| `tests/release_prep/test_propose.py` | Cover the two new words, three new tokens, interrupted planned writes, open PR head changes and merged no-op retries. |
| `tests/release_prep/test_script_rules.py` | Pin all words and exits, the optional saved-base field, new read-only modes and `hashlib`; retain the subprocess/write restrictions. |
| `tests/skills/test_release_prep_protocol.py` | Keep the 80-line limit; replace fixed nested-call prohibition with shared-parameter invocation and both check/commit order assertions. |
| `tests/commands/test_release_prep_command.py` | Keep the existing 70-line command limit and matching boundaries; add docs states without new user flags. |
| `tests/skills/test_post_release_base_branch.py` | Replace tag-only assertions with commit/default resolution, optional-tag behavior, baseline compatibility, schema fields and 127/100-line limits. |
| `tests/skills/test_worker_contract.py` | Update exact moved/changed lines; do not weaken writer restrictions merely to get a pass. |
| `tests/docs/test_release_procedure.py` | Replace mandatory Step 6 branch/run expectations; pin docs-before-prep-PR and the optional after-tag route. |
| `tests/core/test_how_we_work_routing_table.py` | Replace existing-tag/tagged-commit wording while retaining consolidated planning and outward-action approval. |

[INFERRED] Add one regression named `test_complete_prep_without_docs_manifest_fails_docs_sync` in the existing prep check test file.
Build today's valid five-file fixture with no docs manifest, run default `check`, and require exit 1 with `CHECK_FAILED leg=docs_sync`.
It fails on today's behavior because that fixture currently passes every leg and returns `CHECKED_OK`.
Also test `--metadata-only` accepts that same fixture, so the first commit remains possible without a circular prerequisite.

[INFERRED] Update the routing guide and its existing plugin mirror, command examples, manifest/report templates, shared install documentation and the release-testing closeout test steps.
Keep the install runner's existing regression tests and command-wiring eval; they are not substitutes for a real install transcript.
During later implementation, run focused tests and sync/installation checks, then the existing full gates; none runs in this design task.
Cut new guide workstreams, a new install runner, a new release coordinator, a second normal docs PR, automatic merging and automatic after-tag documentation rewrites.

## 11. Existing tools reused by role
[INFERRED] Reuse these components with their current jobs; names below identify dependency defaults, not hardcoded nested calls.

| Role | Existing component | Boundary retained |
|---|---|---|
| Read prep state and check files | `scripts/release_prep.py`, prep's read-only state/check script | Add only saved-evidence validation and routing; no source writes or skill execution. |
| Edit metadata and commit the prep work | `/sc:release-prep`, the person's release-preparation command | One branch, explicit staged paths, one PR and a person merging. |
| Scan user/technical docs and install assets | `DOCS_SYNC_SKILL`, defaulting to the existing post-release protocol | Existing A/B/C workstreams, consolidated plan and source-backed claims. |
| Split scanning and consolidate findings | Existing `refs/fan-out-pattern.md` inside the docs skill | Read-only scanners; serialize writers sharing one file. |
| Make the next run incremental | Existing `refs/additive-diff.md` inside the docs skill | Complete inventory plus a commit-based delta, not full regeneration. |
| Prove installation | `docs/testing/release/e2e-install.sh`, the shared scenario runner | Throwaway HOME, exact commit, archive fallback and real transcript. |
| Regenerate retired install data | `scripts/gen_retired_install_data.py`, the existing tag-based generator | Previous shipped tags remain inputs; dropping the new-tag requirement does not remove old tags. |
| Submit and review prep/content PRs | `PR_SUBMIT_SKILL`, defaulting to the existing PR-submit protocol | Monitoring level 3, origin fork, base `integration`; never merge for the person. |
| Promote and grade the release candidate | `/sc:release-testing`, the existing staging test command | Exact staging head, existing safety rows and the owner's decision record. |

[INFERRED] The future release command remains a separate handoff, not a new dependency nested in prep.

## 12. Assumed owner answers and operational risks
[INFERRED] These are recommended answers, not owner approvals.

| Owner question | My answer | What flipping it changes |
|---|---|---|
| Which pre-tag anchor? | Frozen prep HEAD after metadata commit. | An `integration` anchor needs an earlier merge; a future release merge cannot be known before prep. |
| Same PR or second PR? | Metadata and docs commits in the same prep PR. | A second PR adds another merge stop and a release gate ensuring both landed. |
| Keep the standalone command? | Yes, with explicit commit selection and HEAD default. | Removing it loses targeted retries and old-release maintenance. |
| Mandatory after-tag docs step? | No; publication proof remains with the release owner. | Requiring a tagged install adds a runner invocation and distinct evidence, not another full docs rewrite. |
| Who owns install proof? | C owns prep proof; release testing owns staging proof; both use the same runner. | Letting C defer all proof makes pre-tag prep incomplete and needs a new pending-proof state. |
| Which prep checks stay? | All eight, plus one docs-evidence leg. | Omitting the ninth makes completeness prose-only and permits stale/missing evidence. |
| Where do long instructions go? | Existing refs and templates only. | A new ref changes installed-file inventory and adds another place to maintain. |
| How strict is retry reuse? | Match anchor ancestry, permitted suffix changes and document hashes. | Matching version alone risks reusing proof after code changes or a force push. |
| What if C fixes an install script? | Commit the fix, choose a new anchor and rerun before success. | Testing uncommitted files breaks the exact-commit claim. |
| Where are dependency defaults declared? | One table on the existing release page. | A separate shared registry adds a new installed resource and lookup contract. |
| Should a red report unblock prep? | No; honest RED is useful evidence, not readiness. | Allowing it moves an explicit blocking decision to release testing and weakens prep's result. |

[INFERRED] Operational risks and limits are explicit.
Concurrent runs on one prep branch can overwrite each other's manifest; use one writing session per branch and reject a changed HEAD before each commit.
No distributed lock or new attempt database is introduced; the PR and existing Git history remain the recovery record.
A force push can strand the old anchor; keep old transcripts/audit history and never silently relabel their commit IDs.
A moving `integration` base can require another scan/install; that cost protects the claim about the actual candidate.
The script can verify saved structure, hashes and transcript markers, not whether an author fabricated evidence; review and real execution remain necessary.
Published-tag download availability is deliberately not claimed by an archive-based prep install.

[VERIFIED] This task wrote only this proposal and ran no builds, tests, installs, Git changes or release commands.
[UNVERIFIED] Real nesting, all proposed modes and the final line budgets remain implementation acceptance work; they are not current capabilities.
Skipped: a new orchestrator, new install machinery, automatic merging and routine after-tag rewrites.
Risk: exact-commit evidence must be regenerated when candidate source changes; a matching version number is never enough.
