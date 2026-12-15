# Round 2.5 Fault-Finder Findings

## Findings

Repo paths are relative to `/home/coder/workspaces/worktrees/IronClaude/release-prep-docs-sync` at HEAD `7543a9b52`. "Prep" is `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`; "post-release" is `src/superclaude/skills/sc-post-release-protocol/SKILL.md`; debate files are in this folder. "Consensus N" is item N of the emerging consensus in the probe brief.

Owner correction applied: line counts and line budgets are not rules, so no finding below rests on one (see the note in the Summary).

ID: INV-001
CATEGORY: state_variables
ASSUMPTION: On a rerun of prep, the anchor (consensus 1) and the rerun-skip test (consensus 7) still point at the first sync.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Prep sends a run that ended with no PR back to Wave 2 (prep `SKILL.md:45`), and a closed, unmerged prep PR falls through `_pr_step` to the tree step and `PREP_IN_PROGRESS` (`scripts/release_prep.py:250-303`, `:448-458`). Consensus 1 resolves the anchor as `HEAD` when the sync is called, so on a rerun the anchor is the docs commit, or a pr-submit fix commit above it, not the prep commit. V3's qualified skip ("a completed result for the same version and saved anchor", `debate-round2-v3-haiku-backend.md:21`) can then never match, and V1's form ("skip `DOCS_SYNC` when `HEAD` is already `docs(release): sync the docs of X.Y.Z`", `debate-transcript.md:45`) misses whenever review-fix commits sit above the docs commit. The "skip the commit when nothing is staged" branch also never fires: every run writes the report and manifest and appends to `audit.log` in the output folder (post-release `SKILL.md:216-219`, `:227-229`). A missed skip therefore gives a second commit with the same subject and a manifest whose `anchor_commit` names the earlier docs commit.
FIX: Resolve the anchor as the first-parent commit whose subject is `chore(release): prepare X.Y.Z`, and skip the sync when `docs/testing/vX.Y.Z/post-release-manifest.json` exists at `HEAD` with that same `anchor_commit`.

ID: INV-002
CATEGORY: state_variables
ASSUMPTION: The tree at the anchor is the tree the prep merge commit ships.
STATUS: UNADDRESSED (listed as a STATED precondition in `diff-analysis.md:116`; no round turns it into a rule)
SEVERITY: MEDIUM
EVIDENCE: At `--monitor 3` pr-submit may merge the recorded base tip into the PR head to clear a conflict ("theirs is the recorded base tip", `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:10`; a merge commit whose parents are "the PR head and the recorded base tip" is allowed, pr-submit `SKILL.md:362`; only `--frozen-head` bans it, `:360`), and prep never uses a frozen head (prep `SKILL.md:16`). After such a merge, the prep merge commit holds code the sync never scanned. `check --pr` reads that merge tree (`scripts/release_prep.py:652-655`) but tests only changelog shape and version places (`:490-539`): a merged change with an `[Unreleased]` entry is caught by `unreleased_empty`; one without an entry ships with docs written before it.
FIX: In Wave 4, list `git diff --name-only <anchor> <merge sha>` outside the five paths and `docs/testing/vX.Y.Z/`, and name any hit in the sentences above the last line as "not covered by the docs sync".

ID: INV-003
CATEGORY: state_variables
ASSUMPTION: A failed or interrupted nested sync (consensus 4 `E-DOCS`, consensus 5 guard STOP) is retried by running `/sc:release-prep X.Y.Z` again.
STATUS: UNADDRESSED (V1 calls the later `dirty` refusal "the right answer", `variant-1-opus-architect.md:123`, but no round gives the person a step)
SEVERITY: MEDIUM
EVIDENCE: The sync creates `<output-dir>/audit.log` in Wave 0 and appends an `aborted` line on an abort (post-release `SKILL.md:227`, `:230`), so a `failed` or aborted run leaves untracked files in `docs/testing/vX.Y.Z/`. `_dirty` counts "every untracked file outside .dev/" and every tracked change outside the prep paths as dirty (`scripts/release_prep.py:307-318`), and `propose` refuses `dirty` with "commit or stash them, then rerun" (`:350-357`). So neither stop leads to a rerun that works. The return contract needs a `next:` sentence for every stop (prep `SKILL.md:32`), and none is defined for `E-DOCS`. A person who commits the output by hand under another subject also defeats the rerun skip of INV-001.
FIX: The `E-DOCS` `next:` sentence names the recovery: commit the output as `docs(release): sync the docs of X.Y.Z` to keep it, or discard the listed edits and the `docs/testing/vX.Y.Z/` folder, then rerun.

ID: INV-004
CATEGORY: guard_conditions
ASSUMPTION: The five-path byte guard (consensus 5) stops only on a mistake, so prep finishes in a normal run.
STATUS: UNADDRESSED (only one advocate keeps `--protect`; the majority call shape in consensus 4 has none)
SEVERITY: HIGH
EVIDENCE: Workstream A globs "top-level `*.md`", which includes `CHANGELOG.md` (`src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:33`; post-release `SKILL.md:117`); workstream C globs `pyproject.toml` (`refs/workstream-playbook.md:35`; `SKILL.md:119`) and must fix "install scripts/config that the run proved broken" (`refs/workstream-playbook.md:102`). V1's own overlap table names both (`variant-1-opus-architect.md:136-138`). Nothing in the agreed call line tells the sync to leave the five paths alone. When A or C edits one, the guard STOPs with the tree left as it is (`debate-transcript.md:144`, `:161`); the sync's other edits lie outside the prep paths, so the next `propose` refuses `dirty` (`scripts/release_prep.py:306-318`, `:350-357`); and discarding the edits and rerunning repeats the same scan and the same edit, so the guard stops again. Prep cannot finish unless a person completes the step by hand.
FIX: The `DOCS_SYNC` call tells the sync that the five paths are read-only for this run and that a change they need is reported as a gap (V2's `--protect`, or one sentence in the call line); keep the byte diff as the detector.

ID: INV-005
CATEGORY: guard_conditions
ASSUMPTION: The nested sync can spawn its scanner, consolidator and writer agents from inside prep (A-003).
STATUS: UNADDRESSED (every Round 2 verdict leaves A-003 at NONE: `debate-round2-v1-opus-architect.md:77`, `debate-round2-v3-haiku-backend.md:80`)
SEVERITY: MEDIUM
EVIDENCE: Prep's front matter is `allowed-tools: Read, Write, Edit, Bash, Skill`, with no `Task` (prep `SKILL.md:4`), pinned exactly by `tests/skills/test_release_prep_protocol.py:41`. The command prep would call lists `allowed-tools: Read, Glob, Grep, Skill` (`src/superclaude/commands/post-release.md:6`); only the protocol skill lists `Task` (post-release `SKILL.md:4`). How a nested skill's tool list combines with the caller's at run time was not verified by anyone. If agents cannot be spawned, the sync falls back to a direct pass and only notes the reduced rigor in its report (`SKILL.md:159`, `:304`), which prep never reads (consensus 4: prep reads only `status` and `report_path`).
FIX: Prove the nested chain in one dry run before the plan is built, or add `Task` to prep's tools and change the pin at `test_release_prep_protocol.py:41`.

ID: INV-006
CATEGORY: guard_conditions
ASSUMPTION: The Skill tool runs the new, untagged-capable copy of the sync (A-002).
STATUS: ADDRESSED (consensus 4; V1 Round 1 answer to A-002, `debate-transcript.md:54`; V2 Round 2 item 7, `debate-transcript.md:163`)
SEVERITY: LOW
EVIDENCE: The command has no stop for an unknown flag (its Options table only, `src/superclaude/commands/post-release.md:31-36`) and flags "are passed through" (post-release `SKILL.md:35`), so an older installed copy ignores `--anchor`, then STOPs at the tag lookup (`SKILL.md:71`) during input resolution, before Wave 0's output step opens `audit.log` (`:79`), and emits no RESULT block. Consensus 4 maps a missing RESULT to `E-DOCS`; nothing was written, so the rerun after an install works.
FIX: none needed; the `E-DOCS` sentence may add "install the current SuperClaude, then rerun".

ID: INV-007
CATEGORY: count_divergence
ASSUMPTION: The prep stop-code set and return contract take one new code.
STATUS: ADDRESSED (V1 pin list "Stop codes add `E-DOCS`", `variant-1-opus-architect.md:274`; V1 Round 2 adds an `E-DOCS` clause to the return contract, `debate-round2-v1-opus-architect.md:25`)
SEVERITY: LOW
EVIDENCE: `tests/skills/test_release_prep_protocol.py:64-69` pins the table set to exactly four codes and requires each code to appear both in the table and elsewhere in the text; the return contract names only "a stop of Wave 0 or `E-CHECK`" (prep `SKILL.md:32`). Consensus 4 adds `E-DOCS` and consensus 5 reuses it for the guard, so one code now has two causes with different recoveries (INV-003, INV-004).
FIX: none beyond the listed pin change; give the guard stop its own `next:` sentence.

ID: INV-008
CATEGORY: count_divergence
ASSUMPTION: The worker-contract table gains a known number of rows ("two new never-worker rows", C-015 at `diff-analysis.md:50`).
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Every line under `src/superclaude/{skills,commands,agents}` that matches a git or gh write verb needs an exact-text row (`tests/skills/test_worker_contract.py:3128-3139`, `:3193-3200`), and a row whose text changed goes stale (`:4962-4964`). V1's count of two rows assumed one stage line; consensus 6 leaves the mechanism open, and V2's proposal is three `git add` commands (`debate-transcript.md:162`), one to three rows depending on layout. A Will Do or Will Not bullet naming `git add` is copied into the command's Boundaries (`tests/commands/test_release_prep_command.py:92-96`), also an audit root. Consensus 12 rewrites the post-release paragraph keyed at `test_worker_contract.py:3739-3746`.
FIX: Fix the stage mechanism, keep it on one line, and list the exact new and removed keys in the plan.

ID: INV-009
CATEGORY: collection_boundaries
ASSUMPTION: The docs-commit stage line takes every file the sync wrote (consensus 6, "stage the exact paths the sync wrote and reviewed").
STATUS: UNADDRESSED (raised by V3 in Round 2, `debate-round2-v3-haiku-backend.md:25`; consensus 6 says the mechanism is still open)
SEVERITY: MEDIUM
EVIDENCE: Workstream B scans and may create "`.dev/**` tech notes" (`refs/workstream-playbook.md:34`; post-release `SKILL.md:118`). The proposed sequence takes tracked edits (`git add --update`), new files outside `.dev` (`':(exclude).dev'`) and `.dev/tasks` (`debate-transcript.md:162`), so a new B note elsewhere under `.dev/` is never staged. `_dirty` allows untracked files under `.dev/` (`scripts/release_prep.py:315-316`), so no later run flags it, and it is lost when the prep worktree is removed. The written paths do exist in one readable place: the manifest's per-workstream `updated` and `created` arrays (`src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json:30-47`), not the return contract, which carries counts (FC-1, `debate-transcript.md:134`).
FIX: Stage `docs/testing/vX.Y.Z/` plus the `updated` and `created` paths of the manifest the sync just wrote (read as a list of paths, never as a cleanliness permission), then `git add .dev/tasks`.

ID: INV-010
CATEGORY: collection_boundaries
ASSUMPTION: The next release finds the nested run's manifest as its baseline, given that every nested manifest has `"tag": null` (consensus 11).
STATUS: ADDRESSED in V1 section 6 (`variant-1-opus-architect.md:164-165`: the release key is `tag`, else `version` when it is exactly `vN.N.N`; `master-51f0c9a1` is skipped), but not carried into consensus item 11
SEVERITY: LOW
EVIDENCE: Today the baseline is chosen only "among prior manifests that name a `tag`", "never by a manifest's `version` field" (post-release `SKILL.md:74`), manifests that name no tag are skipped (`:95`), and the pin requires "name a `tag`" on that line (`tests/skills/test_post_release_base_branch.py:140-148`). Consensus 11 states only the base ref ("`anchor_commit` when it records one, else its tag"), not which manifest is chosen. Merged literally, the tag-only choice stays, and every later release diffs from the newest tagged manifest (today `docs/testing/v6.0.0/post-release-manifest.json:4-5`), so the additive run grows each release. The one untagged manifest on disk has `"version": "master-51f0c9a1"` (`docs/testing/master-51f0c9a1/post-release-manifest.json:4-5`), which V1's rule skips correctly.
FIX: Carry V1 section 6 lines 164-165 into the merged design, and change `SKILL.md:74` and the pin at `test_post_release_base_branch.py:140-148` together.

ID: INV-011
CATEGORY: interaction_effects
ASSUMPTION: Staging `.dev/tasks` in the docs commit (consensus 6) is harmless to `PR_OPEN` (consensus 3).
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The sync routes writers through the host's task tooling when it is loadable (post-release `SKILL.md:153-154`, `:167`); in IronClaude that tooling writes `.dev/tasks/to-do/TASK-WF-...` packages. pr-submit runs a plan gate before `gh pr create` at every level (`src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:307`): it reads every `TASK-WF` package the branch touches under `.dev/tasks/to-do` or `done` (`src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:43`, `:1179`, `:1239-1264`) and refuses a review verdict other than `PASS` or any open blocker (`:1404-1418`), halting with `plan_gate_refused` and no PR. Prep then ends with no PR (prep `SKILL.md:45`); the rerun skips the sync because the docs commit exists (consensus 7) and pr-submit refuses again, every time.
FIX: The `DOCS_SYNC` call asks the sync for its direct scan, consolidate and write pass (post-release `SKILL.md:159`) inside prep, so no plan package is created.

ID: INV-012
CATEGORY: interaction_effects
ASSUMPTION: Folding the sync into release page Step 2 item 6 (consensus 10) and running it from prep's own `DOCS_SYNC` line (consensus 3) describe one step, not two.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Prep runs the page's items "in the page's order, by title, and copy none of its lines", and the page owns "Step 1 and Step 2 items 1 to 6" (prep `SKILL.md:14`); item 6 today is the PR step that prep runs in Wave 3 (`docs/developer-guide/release-procedure.md:67-73`; prep `SKILL.md:27`). V1's fold makes item 6 "run `/sc:post-release vX.Y.Z --output docs/testing/vX.Y.Z/` on the prep branch and commit its output" (`variant-1-opus-architect.md:129`). Prep would then hold the step twice: its own `DOCS_SYNC` line in Wave 2 and the page's item 6 at Wave 3. The page also names the fixed command, so changing the `DOCS_SYNC` default does not change what the page tells prep to run.
FIX: Item 6 says the docs sync is done by `/sc:release-prep` (by hand only when prep cannot run), and prep's `SKILL.md:14` says it takes the sync from its own parameter, not from the page.

ID: INV-013
CATEGORY: interaction_effects
ASSUMPTION: Prep's own bans do not forbid what the nested sync does.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Prep's Will Not Do keeps "make a worktree or a checkout" (prep `SKILL.md:59`); V1's line plan changes only lines 58 and 61 (`variant-1-opus-architect.md:113-114`). The sync's Wave 1 reads the anchor through "a `git worktree add` / `git archive` checkout ... in a temporary directory" (post-release `SKILL.md:89`). The repo rule that permits a raw temporary worktree names only "the optional read-only release-tag checkout in `/sc:post-release`" (`CLAUDE.md:152`), and an untagged anchor is not a release tag; the seed bars editing `CLAUDE.md` (`seed-brief.md:35`).
FIX: The moved Wave 1 text says an anchor run reads only with `git show <anchor>:<path>` and `git ls-tree <anchor>`, with no checkout.

ID: INV-014
CATEGORY: interaction_effects
ASSUMPTION: Apart from the pins the rounds listed (C-015), the new prep, post-release and release-testing text keeps every text pin green.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Pins that natural wording of the new lines would break, which no round lists: the prep skill may not contain `integration` or `master`, or any `src/superclaude/` path but two (`tests/skills/test_release_prep_protocol.py:98-107`), so a Parameters row saying the docs "reach integration" fails; every slash command in the Waves must be in `{/sc:pr-submit, /sc:release-prep}` (`:92-95`), so a Wave line naming the `DOCS_SYNC` default fails; the prep command may not contain `src/superclaude/` (`tests/commands/test_release_prep_command.py:88-89`) while its Boundaries must equal the skill bullets (`:92-96`); the post-release skill may not contain "pre-tag" (`tests/skills/test_post_release_base_branch.py:137`). Consensus 13 rewords `refs/run.md:74`, which sits inside the HANDOFF block "kept word for word" (`src/superclaude/skills/sc-release-testing-protocol/refs/run.md:59-80`; `tests/skills/test_release_testing_protocol.py:25-26`); its copy in `docs/designs/sc-release-testing.md:324-337` would drift.
FIX: List these pins in the plan's acceptance criteria, and edit the design copy of the HANDOFF block in the same change.

ID: INV-015
CATEGORY: sufficiency_challenge
ASSUMPTION: "The shipped docs are current for the tagged code": nothing the docs describe changes between the anchor and the tag.
STATUS: UNADDRESSED (V3 states the limit in Round 2, "it does not prove they were documented before this release", `debate-round2-v3-haiku-backend.md:19`; no rule closes it)
SEVERITY: HIGH
EVIDENCE: Release testing promotes the prep merge commit, then runs a fix loop: each Blocking row becomes a fix PR into the staging branch, merged with `promote.sh merge`, up to 2 cycles (`src/superclaude/skills/sc-release-testing-protocol/SKILL.md:46`; `refs/run.md:40-42`). Rows run on "the live head of the staging branch ... never `X`" (`refs/run.md:3`), and the release merges that recorded head ("Merge only the sha you passed as --head", `refs/run.md:64-72`). A fix PR must add only a changelog line under `[X.Y.Z]` (`refs/promote.md:45`); the rerun rule reruns test rows only (`refs/run.md:36`); nothing reruns `DOCS_SYNC` or checks a doc. A fix to an install path, a flag or a command (what the test rows exercise and workstreams A and C document) is tagged with docs written before it. The next release's diff from `anchor_commit` (consensus 11) repairs it one release late, which is the issue's own failure in a smaller form.
FIX: Either narrow the claim to "docs current at the prep anchor", or add one line to release testing's fix rule (`refs/run.md:40`): a fix PR that changes a documented surface updates that doc in the same PR.

ID: INV-016
CATEGORY: sufficiency_challenge
ASSUMPTION: The tagged commit holds the prep merge commit and nothing else from `integration` (agreement G7, `diff-analysis.md:109`).
STATUS: UNADDRESSED (FC-2, `debate-transcript.md:135`, records that the page ties the shipped tree to the release PR head, not the anchor; consensus 10 edits only Step 2 item 6 and Step 6)
SEVERITY: HIGH
EVIDENCE: The release page, the only written release flow (no `/sc:release` file exists, `diff-analysis.md:168`), opens the release PR from `integration` itself (`docs/developer-guide/release-procedure.md:75-79`), records its live head (`:85`), requires the merge tree to equal that head's tree (`:121`) and says "Anything that merges before the release PR is opened rides along in the release" (`:104`). Its only content gate on such changes is G4, an empty `[Unreleased]` (`:128`). A change merged into `integration` after the prep merge with no changelog entry, or an internal change that makes a technical doc wrong, is tagged without matching docs. Release testing run without `--commit` also takes the development tip, not the prep merge (`src/superclaude/skills/sc-release-testing-protocol/SKILL.md:40`). The page flow (`integration` to `master`) and release testing's flow (staging to the release branch, `refs/promote.md:43`) disagree, and the consensus scopes its claim to neither.
FIX: Scope the claim to the release-testing flow run with `--commit <prep merge sha>`, and change Step 2 item 7 and the sentence at `release-procedure.md:104` to say that changes merged after the prep merge are not covered by the docs sync.

ID: INV-017
CATEGORY: sufficiency_challenge
ASSUMPTION: The docs commit passes every check between the prep branch and the tag without a check of its own.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Prep runs no test after the sync (consensus 5 drops even the second `check`), yet 63 test files mention `README.md`, `docs/user-guide`, `docs/developer-guide` or `docs/reference` (a `grep -l` over `tests/` in this run), for example the command pins of the release page (`tests/docs/test_release_procedure.py:18-50`), a page inside B's glob `docs/developer-guide/**` (`refs/workstream-playbook.md:34`). CI runs the full pytest suite on PRs into `integration` (`.github/workflows/test.yml:3-7`, `:47`), but `integration`'s ruleset requires no check (`docs/developer-guide/release-procedure.md:184`), so a red prep PR can be merged and is stopped only at the promotion PR (`REFUSE checks_not_green`, `src/superclaude/skills/sc-release-testing-protocol/refs/promote.md:24`), which turns a docs slip into a staging fix cycle. Negative evidence for one candidate gate: a search of `.github/` and `src/superclaude/skills/sc-pr-submit-protocol/` for "changelog" and "Unreleased" found no rule that requires a changelog entry for the prep PR, so that gate does not exist.
FIX: State in prep's Wave 3 line that the owner merges only after pr-submit's CI wait ends green, or run the docs-pinning tests after the sync and before the docs commit.

## Sufficiency gate enumeration

Two claims are tested. The weak form: "the docs of release X.Y.Z ship in the tagged release X.Y.Z" (the docs commit reaches the tagged tree). The strong form: "the shipped docs are current for the tagged code". Gates 1 to 19 run in order from the sync call to the tag; gate 20 is a candidate gate that does not exist.

| Gate | Where (path:line) | Shown passed by the consensus? | Evidence |
|---|---|---|---|
| 1. The nested sync returns a readable result | post-release `SKILL.md:71`, `:277`; consensus 4 | Yes for safety: a missing RESULT or `status` is `E-DOCS`. Not shown that the installed copy is the new one | INV-006 |
| 2. The sync asks the owner nothing inside prep (A-001) | prep `SKILL.md:60`; post-release `SKILL.md:73`, `:221`, `:336`, `:347` | Yes: `--output` closes the directory question and the call line names the prep run as the standing authorization | `debate-transcript.md:157` (V2 Round 2 item 1); consensus 4 |
| 3. The sync can spawn its agents (A-003) | prep `SKILL.md:4`; `commands/post-release.md:6`; post-release `SKILL.md:4`, `:304` | Not shown | INV-005 |
| 4. Version identity at the anchor | consensus 1 (`git show <anchor>:pyproject.toml`) | Yes by construction: the anchor is taken after the version bump commit | prep `SKILL.md:23-26` |
| 5. The five-path byte guard passes | consensus 5 | Not shown for any run in which A or C edits one of the five paths; such a run never passes and cannot be rerun | INV-004 |
| 6. The docs commit holds every file the sync wrote | consensus 6 | Not shown: new `.dev/` notes from B are dropped; the mechanism is open | INV-009 |
| 7. pr-submit's plan gate | pr-submit `SKILL.md:307`; `remediate.py:1404-1418` | Not shown: refuses when the sync made a `TASK-WF` package whose review is not `PASS` | INV-011 |
| 8. pr-submit pushes the branch and opens the PR | pr-submit `SKILL.md:306` (no rebase at L1 and up) | Yes for the weak form: the PR head is the local branch with the docs commit | pr-submit `SKILL.md:306` |
| 9. pr-submit review-fix pushes after the docs commit | prep `SKILL.md:16`; pr-submit `SKILL.md:320` | Weak form yes. A fix may edit the five paths or the docs after the one-time guard; only the shape-only check of Wave 4 follows (A-004), as today | `scripts/release_prep.py:652-655`, `:569-583` |
| 10. pr-submit merges the base tip into the PR head on a conflict | `refs/conflict-mechanical.md:10`; pr-submit `SKILL.md:360`, `:362` | Weak form yes. Strong form not shown: the merged tree is no longer the anchor tree | INV-002 |
| 11. CI on the prep PR | `.github/workflows/test.yml:3-7`, `:47`; `release-procedure.md:184` | Not shown: no test runs after the sync, and `integration` requires no check | INV-017 |
| 12. The owner merges the prep PR | `scripts/release_prep.py:286`, `:620-632` (any `mergeCommit` oid) | Yes for the weak form: merge, squash and rebase all put the PR tree on `integration`. A squash makes `anchor_commit` unreachable later, which consensus 11 sends to a ground-up run | `debate-transcript.md:167` |
| 13. `check X.Y.Z --pr` on the merge commit | `scripts/release_prep.py:586-595`, `:652-655` | Yes: the legs read only the five paths, which the docs commit does not touch | `scripts/release_prep.py:490-583` |
| 14. Release testing promotes the prep merge commit | `scripts/release_prep.py:682-688`; release-testing `SKILL.md:40` | Yes only when the owner passes `--commit <merge sha>`; without it, X is the development tip | INV-016 |
| 15. Release-testing readiness refusals at X | `promote.sh:204-246`; `refs/promote.md:12`, `:14` | Yes: they read only the version places, the tag and `[Unreleased]`, none of which the docs commit changes | `promote.sh:207-209`, `:231-245` |
| 16. Promotion PR checks and tree equality | `promote.sh:294-299`; `refs/promote.md:24-26` | Weak form yes; a red docs pin stops here and becomes a staging fix | INV-017 |
| 17. Staging fix PRs (release testing Wave 3) | release-testing `SKILL.md:46`; `refs/run.md:36`, `:40-42`; `refs/promote.md:45` | Weak form yes (fixes do not remove docs). Strong form not shown: fixes change code after the anchor and nothing re-syncs docs | INV-015 |
| 18. The release merge of the recorded staging head, or the page's release PR from `integration` | `refs/run.md:64-72`; `release-procedure.md:75-85`, `:104`, `:121`, `:128` | Weak form yes in both flows. Strong form not shown: in the page flow anything merged into `integration` before the release PR rides along undocumented | INV-016 |
| 19. Tag on the release merge commit | `release-procedure.md:143-154` | Yes, given gate 18 | `release-procedure.md:154` |
| 20. A rule that the prep PR carry an `[Unreleased]` entry | `.github/` and `sc-pr-submit-protocol/` searched for "changelog" and "Unreleased" | Not a gate: none exists (negative evidence) | INV-017 |

**Verdict on the claim.** The weak form holds only when gates 1, 3, 5, 6 and 7 pass, and gates 3, 5, 6 and 7 are not shown. The strong form is false as stated. Any one of these downstream conditions falsifies it: (a) a release-testing fix PR changes a surface the docs describe (INV-015); (b) in the page flow, a change with no `[Unreleased]` entry merges into `integration` after the prep merge and before the release PR opens (INV-016); (c) pr-submit merges a moved base into the prep PR head, or the prep PR merges onto a moved `integration` that carries a change with no entry (INV-002). Each condition is allowed by the current text (`refs/run.md:40-42`; `release-procedure.md:104`; pr-submit `SKILL.md:362`), and none is guarded by any gate in the table.

## Summary

17 findings, at least one per category.

| Count by | Values |
|---|---|
| Status | ADDRESSED 3 (INV-006, INV-007, INV-010); UNADDRESSED 14 |
| Severity | HIGH 3 (INV-004, INV-015, INV-016); MEDIUM 8 (INV-001, INV-002, INV-003, INV-005, INV-009, INV-011, INV-012, INV-017); LOW 6 (INV-006, INV-007, INV-008, INV-010, INV-013, INV-014) |
| Category | state_variables 3; guard_conditions 3; count_divergence 2; collection_boundaries 2; interaction_effects 4; sufficiency_challenge 3 |
| UNADDRESSED by severity | HIGH 3; MEDIUM 8; LOW 3 |

The three HIGH findings, in plain words:

- INV-004: the agreed byte guard has no matching instruction to the sync, so a normal run in which workstream A touches `CHANGELOG.md` or workstream C touches `pyproject.toml` stops prep, and a rerun stops again.
- INV-015: release-testing fix pull requests change code after the docs were written, and nothing updates the docs for them, so the tag can carry docs that describe pre-fix behaviour.
- INV-016: the release page still opens the release PR from `integration` and lets later merges ride along, so the tagged tree is not limited to the prep merge commit the docs were written for.

Sufficiency claim: the weak form ("the docs ship in the tag") holds only if the sync passes the byte guard, stages every file it wrote, and leaves pr-submit's plan gate clear (gates 5 to 7, not shown). The strong form ("the shipped docs are current for the tagged code") is false as stated; see the verdict under the gate table.

Note on the owner's correction (line counts are not rules): no finding here rests on a line count or line budget, and none was struck because none had been written. One related fact for the plan: two tests still assert the old caps, `tests/skills/test_release_prep_protocol.py:56-57` (prep skill at most 80 lines) and `tests/commands/test_release_prep_command.py:66-67` (prep command at most 70 lines). Since the owner struck the rule, the change must remove or relax both assertions.

Not checked in this run: runtime behaviour of nested `allowed-tools` (INV-005) and of the Skill tool's copy resolution (INV-006); no test, build, install or git write was run.
