# Merge Execution Log

## Metadata
- Base: Variant 2 (sonnet:analyzer), `variant-2-sonnet-analyzer.md`
- Executor: merge-executor agent
- Changes applied: 20 of 20 planned
- Status: success
- Timestamp: 2026-12-14T18:20:44-06:00 (US Central)
- Plan: `refactor-plan.md` (auto-approved 2026-12-14T18:07:00-06:00; the orchestrator corrected this timestamp after the merge, because the plan first carried a UTC clock time with a Central offset)
- Output: `../merged-output.md`

## Changes Applied

Changes are logged section by section, in the order the merged document was filled (sections 1 to 12). A change that targets several sections gets one entry per section it touches ("part"); the per-change status table in the Summary rolls the parts up.

### Front matter, provenance header and title (structural, no plan change)
- **Status**: Applied
- **Source**: task shape rules
- **Target**: document head
- **Before**: base front matter with `variant: 2`, title "Variant 2 (analyzer): release-prep nests the docs sync, the sync stops needing a tag"
- **After**: front matter with `merged: true`, `base:`, `sources:` and `refactor_plan:` lines (other base lines kept); the three provenance comments placed right after the front matter, because YAML front matter must open the file and a `---` block placed after comments would render as a setext H2 and break the heading hierarchy; title reworded to "Release-prep nests the docs sync, the sync stops needing a tag (merged design)" because the base title names one variant; reading guide kept verbatim
- **Provenance tag**: `<!-- Provenance: ... -->`, `<!-- Base: Variant 2 (sonnet:analyzer) -->`, `<!-- Merge date: 2026-12-14T18:20:44-06:00 -->`, `<!-- Source: Base (original) -->` on the reading guide
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Section 1 (Summary, root cause, thesis)

#### Change 20: Section 1 summary and thesis follow the merged decisions
- **Status**: Applied
- **Source**: all changes (plan Change 20 integration point, five lines given)
- **Target**: Base §1 "Summary (5 lines)" and "Thesis"
- **Before**: line 2 "passed as `--anchor`; the tag stays the default anchor of a standalone run"; line 3 one parameter `DOCS_SYNC`; line 4 "a second run of `check` after the sync is the guard"; line 5 "from 350 to about 120 lines ... its command from 85 to about 97"
- **After**: line 1 (root cause) kept; line 2 anchor found by subject, bare run still needs the tag; line 3 `DOCS_SYNC` and `PR_OPEN`, `--protect` plus five-path byte diff, second commit of the same prep PR; line 4 no script change, C keeps its own smoke, release testing keeps the proof plus one fix-PR rule; line 5 docs current at the prep anchor, later merges named as not covered and documented by the next release's diff from `anchor_commit`. Root-cause H3 and hypothesis table kept verbatim
- **Provenance tag**: `<!-- Source: Base (original, modified) - summary lines 2 to 5 rewritten to follow the merged decisions, Change #20 (summary item 5 line plan removed per Change #1) -->`
- **Validation**: Structural integrity ✅ | References ✅ (section 3, 8, 9, 10 refs resolve) | Contradictions ✅

#### Change 1 (part 1 of 6): Owner size correction, §1 summary item 5
- **Status**: Applied (through Change 20)
- **Source**: owner coordinator correction, 14 Dec 2026, 5:50 PM Central
- **Target**: Base §1 summary item 5
- **Before**: "The post-release skill goes from 350 to about 120 lines ...; its command from 85 to about 97"
- **After**: replaced by Change 20's line 5 (docs current at the prep anchor); no line count left in §1
- **Provenance tag**: inside the Change 20 tag above
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 14 (part 1 of 2): thesis narrowed
- **Status**: Applied
- **Source**: invariant probe INV-015 (HIGH)
- **Target**: Base §1 thesis
- **Before**: "Move the docs sync ... and change nothing else that does not have to change."
- **After**: same sentence with "so that the shipped docs are current at the prep anchor plus every release-testing fix that follows the fix rule of section 9"
- **Provenance tag**: `<!-- Source: Base (original, modified) - thesis narrowed to "current at the prep anchor" plus the release-testing fix rule, Change #20 and Change #14 -->`
- **Validation**: Structural integrity ✅ | References ✅ (section 9 holds the rule) | Contradictions ✅

#### Change 19 (part 1 of 2): evidence for the reversal, §1 paragraph
- **Status**: Applied
- **Source**: `diff-analysis.md`, orchestrator verification log (`docs/testing/master-51f0c9a1/post-release-manifest.json:6`, `tag_note`); executor re-read the line at HEAD `7543a9b52`
- **Target**: Base §1 paragraph "A deliberate step I am reversing"
- **Before**: ended with "[I read the test name] as a cleanup of fuzzy matching, not a ban on untagged runs [I]"
- **After**: one appended `[V]` sentence: six days before #1270 the owner accepted an untagged run, recorded in that manifest's `tag_note` as a pre-tag run confirmed by the owner on 8 December 2026; issue 1374 asks for untagged runs again. The manifest names the person; the merged text says "the owner"
- **Provenance tag**: `<!-- Source: Base (original, modified) - one [V] sentence appended with the manifest evidence from the orchestrator's verification log, Change #19 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Section 2 (Anchor: what replaces the tag)

#### Change 4 (part 1 of 2): Anchor found by subject, not by `HEAD`
- **Status**: Applied
- **Source**: invariant probe INV-001 (MEDIUM), not debated
- **Target**: Base §2 "How it is resolved" paragraph
- **Before**: "prep runs `git rev-parse --verify --quiet "HEAD^{commit}"` once, right after the prep commit"
- **After**: `<anchor>` is the newest first-parent commit whose subject is exactly `chore(release): prepare X.Y.Z`, resolved with `git rev-parse --verify --quiet "<sha>^{commit}"`; `HEAD` in a first run; reason given (prep `SKILL.md:45` sends a run with no PR back to Wave 2; executor re-read the line, tagged [V]). Base explanation that `--anchor` takes a tag name or a sha kept
- **Provenance tag**: `<!-- Source: Invariant probe INV-001 - merged per Change #4 (not debated); base explanation of the `--anchor` value kept -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 5 (part 1 of 2): STOP when the version at an untagged anchor is wrong
- **Status**: Applied
- **Source**: Variant 1, §2 item 3 and §6 new STOP row; V2 advocate concession, Round 2 item 4
- **Target**: Base §2 lineage paragraph, last two sentences ("Both stay WARN, never STOP")
- **Before**: the version check on the anchor read `git show <anchor>:pyproject.toml` and stayed a WARN
- **After**: on the `--anchor` route a version that is not `<version>` is STOP ("the anchor holds version A, not `<version>`"); the lineage check stays WARN; the tagged route keeps today's WARN and its line ending, cited as `test_post_release_base_branch.py:107-109` (plan's citation; executor re-read: the test function spans 107-109, line 106 is blank)
- **Provenance tag**: `<!-- Source: Base (original, modified) - version check on the anchor route turned from WARN into STOP, Change #5 (Variant 1, Section 2 item 3); one sentence appended on running the lineage check on every anchor run, Change #11 (C-002 merge) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 11 (part 1 of 2): Manifest and report fields; one lineage check
- **Status**: Applied
- **Source**: Variant 1 §2 (field names, `Needs the tag:` line) and §6 (RUN header `anchor_commit:`); C-002 merge as stated in the plan
- **Target**: Base §2 manifest-and-report table (rows replaced) and §2 lineage paragraph (one sentence appended)
- **Before**: new fields `anchor`, `anchor_kind` (`commit` or `tag`), `previous_anchor`; report line `Version / anchor: <version> (<tag>, or "commit <sha12>, untagged")`; RUN header "add `anchor: <sha12 or tag>`"
- **After**: fields `anchor_commit` (40-hex), `anchor_kind` (`commit` or `tag`), `previous_anchor_commit`, with the reuse citation `docs/testing/master-51f0c9a1/post-release-manifest.json:5,7`; `schema_version` stays 1; report line `Version / anchor: <version> at <anchor_commit> (<tag>, or "untagged")`; new row `Needs the tag: <what this run could not prove, or none>` cited to REQ-1374002 at `.dev/issues/1374/issue-summary.md:70` (citation taken from the debate transcript, V1 Round 1 strength 6); RUN header adds `anchor_commit:` (V1 §6). The RUN-header row is a consequential rename so that only the three plan field names appear. Lineage paragraph gains one sentence: the one check runs on every `--anchor` run, passes in a normal nested run (`release_prep.py:358-363`), warns when `integration` moved
- **Provenance tag**: `<!-- Source: Base (original, modified) - manifest and report rows replaced with Variant 1 field names, the `Needs the tag:` line and the `anchor_commit:` RUN field, Change #11 (Variant 1, Sections 2 and 6) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 10 (part 1 of 2): `<previous_anchor>` paragraph kept with the renamed field
- **Status**: Applied
- **Source**: plan Change 10 ("base §2 paragraph on `<previous_anchor>` (keep, renamed field)")
- **Target**: Base §2 "What the anchor does not promise"
- **Before**: "the next release's diff `<previous_anchor>..<this_anchor>` still covers every commit"
- **After**: the next release's diff from this release's `anchor_commit` (recorded there as `previous_anchor_commit`) to its own anchor; "(risk R3)" kept and still resolves (new R3 item c, later merges)
- **Provenance tag**: `<!-- Source: Base (original, modified) - next-release diff named by the new field names `anchor_commit` and `previous_anchor_commit`, Change #10 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Section 3 (What each workstream can and cannot prove before a tag)

#### Change 6 (part 1 of 7): Workstream C keeps its own smoke; drop `--install defer`
- **Status**: Applied
- **Source**: Variant 1, §3 C row and §9 ownership table ("C's smoke covers its own uncommitted edits"; result values unchanged, `SKILL.md:291`)
- **Target**: Base §3 table (C column), the "real end-to-end run" paragraph, and the "Statements ... break without a tag" row for `workstream-playbook.md:93-95`
- **Before**: C "can prove" cell said the anchor installs through `e2e-install.sh`; paragraph added "`--install run|defer` (default `run`; prep passes `defer`)" and the `c_e2e_result: deferred` value; statements row said "with `--install defer`, do not run it"
- **After**: C cell names C's own throwaway smoke (post-release `SKILL.md:131`, `workstream-playbook.md:95`) and keeps the base's `e2e-install.sh` citations (`:7-9`, `:252-260`) as what release testing's runner can do with the anchor; paragraph keeps the base's first three sentences and replaces the option sentences with the smoke, the golden rule (`workstream-playbook.md:102`), the honesty rule (`:106`) and the four existing result values; statements row reads "Build the anchor; C's package-class smoke installs the working tree". Executor re-read `SKILL.md:131,291` and `workstream-playbook.md:93-106`, so these carry [V]
- **Provenance tag**: `<!-- Source: Base (original, modified) - workstream C "can prove" cell names C's own throwaway smoke, Change #6 (Variant 1, Sections 3 and 9) -->`; `<!-- Source: Base (original, modified) - the `--install run|defer` option and its result value removed; C keeps its own smoke, Change #6 (Variant 1, Sections 3 and 9) -->`; `<!-- Source: Base (original, modified) - install-anchor row no longer names a deferral flag, Change #6 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Section 4 (How prep nests the sync)

#### Change 2 (part 1 of 2): `PR_OPEN` next to `DOCS_SYNC`
- **Status**: Applied
- **Source**: Variant 1, §4 Parameters table; V1 §10 (`:91` becomes `set()`)
- **Target**: Base §4 parameter table (row appended), "Why this keeps the Waves test green" paragraph (replaced), nesting-rule paragraph (consequential: "kept to two rows" becomes "one table of three rows")
- **Before**: two rows (`DOCS_SYNC`, `DOCS_SYNC_ARGS`); paragraph said the Waves test stays green unchanged
- **After**: third row `PR_OPEN` = `/sc:pr-submit --monitor 3`, "the command Wave 3 runs to open the prep pull request", with the prep `SKILL.md:16,27` citation from V1 (executor re-read both lines); paragraph "What this does to the Waves test": first assertion of `test_release_prep_protocol.py:90-95` (line 91) becomes `set()`, second stays
- **Provenance tag**: `<!-- Source: Base (original, modified) - ... `PR_OPEN` row from Variant 1, Section 4, merged per Change #2 -->`; `<!-- Source: Variant 1, Section 4 and Section 10 (`PR_OPEN`, assertion becomes `set()`) - merged per Change #2; replaces the base paragraph "Why this keeps the Waves test green" -->`; `<!-- Source: Base (original, modified) - "kept to two rows" now three rows after the `PR_OPEN` row, Change #2 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 3: The call shape, the standing authorization and no plan package
- **Status**: Applied
- **Source**: Variant 1 §4 (`--output`, citing `post-release.md:33-36` and `SKILL.md:219`); V2 Round 2 item 1 (standing authorization, post-release `SKILL.md:336`); invariant probe INV-011 (not debated)
- **Target**: Base §4 `DOCS_SYNC` and `DOCS_SYNC_ARGS` rows, the callee paragraph, and the first call-point line
- **Before**: `DOCS_SYNC_ARGS` = `v<X.Y.Z> --anchor <anchor> --protect <the five paths> --install defer`; `DOCS_SYNC` row said "The value `none` skips the step"; callee paragraph declared three flags including `--install run|defer`; call line began "Unless `DOCS_SYNC` is `none`"
- **After**: `DOCS_SYNC_ARGS` = `v<X.Y.Z> --anchor <anchor> --output docs/testing/vX.Y.Z/ --protect <the five paths>`; no `none` value; callee paragraph declares `--anchor` and `--protect`, notes `--output` already exists and closes the `:219` fallback and the `:221` question (prep may not ask, prep `SKILL.md:60`), states the callee's half (direct write per post-release `SKILL.md:159`, no task package under `.dev/tasks/` because of pr-submit's plan gate at `SKILL.md:307`, `--protect` paths read-only with a gap recorded); call line says the prep run is the sync's standing authorization and the sync asks nothing. "The shared names are the three flags" now means `--anchor`, `--output`, `--protect`
- **Provenance tag**: `<!-- Source: Base (original, modified) - `DOCS_SYNC_ARGS` takes `--output` and drops `--install defer`, the `none` value is removed, Change #3 and Change #6; ... -->`; `<!-- Source: Base (original, modified) - callee half rewritten: `--output` passed, no `--install`, direct write with no task package, `--protect` paths read-only, Change #3 (Variant 1, Section 4; debate A-001; invariant probe INV-011, not debated) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 4 (part 2 of 2): call-point anchor line
- **Status**: Applied
- **Source**: invariant probe INV-001
- **Target**: Base §4 call-point block, first line
- **Before**: "Set `<anchor>` to `git rev-parse --verify --quiet "HEAD^{commit}"`"
- **After**: "Set `<anchor>` to the newest first-parent commit whose subject is exactly `chore(release): prepare X.Y.Z`, resolved with `git rev-parse --verify --quiet "<sha>^{commit}"`"; the same line also records the status listing used by Change 8
- **Provenance tag**: inside the call-point block tag (see Change 9 entry below)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 6 (part 2 of 7): `--install` removed from §4
- **Status**: Applied
- **Source**: Variant 1 §4 and §9
- **Target**: Base §4 `DOCS_SYNC_ARGS` row and callee paragraph
- **Before**: `--install defer` in the call shape; `--install run|defer` (default `run`) in the callee's options
- **After**: neither appears
- **Provenance tag**: inside the Change 3 tags above
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 7 (part 1 of 2): Five-path byte guard that STOPs, with `--protect` kept
- **Status**: Applied
- **Source**: V1 Round 2 item 4; V3 Round 2 ("Five protected paths: accept"); V2 Round 2 item 5; invariant probe INV-004 (HIGH, not debated)
- **Target**: Base §4 call-point block second line; "Why a second `check` is the guard" paragraph
- **Before**: "Run `check X.Y.Z --base origin/<base>` again ... On `CHECK_FAILED` run `git restore -- <the five paths>` and check again once, else STOP `E-CHECK`"; paragraph argued the second `check` guards the five paths and the docs commit is covered twice
- **After**: line "Run `git diff --quiet HEAD -- <the five paths>`. On any difference STOP `E-SYNC` and leave the tree as it is."; paragraph "Why a byte diff is the guard and no new leg is needed" keeps the base's `release_prep.py:647`, `:586-595`, `:648-658` citations, adds the shape-not-bytes fact (`release_prep.py:575-583`), no `git restore` (post-release `SKILL.md:119`), `--protect` as prevention and the diff as detector (INV-004, playbook `:33`, `:35`), and states prep does not run `check` a second time (prep `SKILL.md:24-26`). The base's claim "A sync that touched `CHANGELOG.md` ... trips one of them" and "covered twice" were dropped because the debate showed them false (A-004)
- **Provenance tag**: `<!-- Source: Base (original, modified) - "Why a second `check` is the guard" replaced by the byte diff with `--protect` kept as prevention, Change #7 (...; invariant probe INV-004, not debated) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 8 (part 1 of 2): Stage exactly what the sync changed or created
- **Status**: Applied
- **Source**: V3 §5 principle and Round 2; invariant probe INV-008 and INV-009; FC-1; plan's caller-side rule (new mechanism, flagged for the owner)
- **Target**: Base §4 call-point block, third line
- **Before**: "Stage with `git add --all -- . ':(exclude).dev'` and commit with `git commit -m "docs(release): sync the docs for X.Y.Z"`"
- **After**: the anchor line records `git status --porcelain --untracked-files=all` before the sync; after the diff passes, one stage line `git add -- <paths>` (paths listed after and not before) and one commit line `git commit -m "docs(release): sync the docs of X.Y.Z"`, written as two bullets in the shape of prep's existing stage and commit lines (prep `SKILL.md:25-26`), so the worker-contract table gains exactly two rows. The base never had "skip the commit when nothing is staged" (that was V1), so there was nothing to drop; the "always something to stage" reason is given in risk R6 (section 12)
- **Provenance tag**: inside the call-point block tag
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 9 (part 1 of 2): Rerun rule
- **Status**: Applied
- **Source**: V3 §8 retry rows "Docs commit exists, PR absent" and "Interrupted during docs"; V3 Round 2 qualification; invariant probe INV-001, INV-003
- **Target**: Base §4 call-point block (line inserted first)
- **Before**: no rerun rule
- **After**: first line: "Unless a commit with the subject `docs(release): sync the docs of X.Y.Z` already sits on the first-parent chain after the prep commit, run the lines below; otherwise skip them and go to Wave 3." The plan says "after the anchor"; the line says "after the prep commit" because the anchor is resolved on the next line and the two name the same commit (section 2), which avoids using `<anchor>` before it is set
- **Provenance tag**: `<!-- Source: Base (original, modified) - Wave 2 call-point lines: rerun skip line inserted first (Variant 3, Section 8, with invariant probe INV-001 and INV-003, Change #9); anchor found by subject (invariant probe INV-001, Change #4); standing authorization and no `none` value (Change #3); five-path byte diff that stops (Variants 1 and 3 Round 2, invariant probe INV-004, Change #7); status-difference stage line and commit subject "of" (Change #8, a caller-side rule not debated in this form) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 15 (part 1 of 2): Wave 3 and Wave 4 name what the sync did not cover
- **Status**: Applied
- **Source**: invariant probe INV-002 and INV-017 (not debated)
- **Target**: Base §4, one paragraph after the call-point block
- **Before**: none
- **After**: Wave 3 line: the owner merges only after pr-submit's CI wait ends green (`release-procedure.md:184`, re-read: `integration`'s ruleset requires no check); Wave 4 line: after `check --pr`, list `git diff --name-only <anchor> <merge sha>` outside the five paths and `docs/testing/vX.Y.Z/` and name hits as "not covered by the docs sync" (`refs/conflict-mechanical.md:10`; pr-submit `SKILL.md:362`)
- **Provenance tag**: `<!-- Source: Invariant probe INV-002 and INV-017 - merged per Change #15 (not debated) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 16 (part 1 of 2): Stale installed copy and nested tools
- **Status**: Applied
- **Source**: debate A-002 and A-003; invariant probe INV-005 and INV-006 (not debated)
- **Target**: Base §4 "What prep reads back" paragraph (appended)
- **Before**: paragraph ended with "The new test (section 10) greps the prep skill for those words."
- **After**: appended: a missing RESULT block or `status` counts as `failed` (STOP `E-SYNC`, first `next:` sentence of section 5); an older installed copy ignores `--anchor` and STOPs at the tag lookup before opening `audit.log` (post-release `SKILL.md:35,71,79`, re-read [V]); prep has no `Task` (prep `SKILL.md:4`, pin `:41`), runtime effect [U]; the implementation's first step is a dry run of the nested chain; the direct pass (post-release `SKILL.md:304`) is acceptable only with the reduced-rigor note printed by prep
- **Provenance tag**: `<!-- Source: Base (original, modified) - appended: a missing result counts as failed, and the nested agent tools are proved once in a dry run, Change #16 (debate A-002 and A-003; invariant probe INV-005 and INV-006, not debated) -->`
- **Validation**: Structural integrity ✅ | References ✅ (section 5 holds the `next:` sentences) | Contradictions ✅

### Section 5 (What is removed or changed in release-prep)

#### Change 1 (part 2 of 6): line counts dropped from §5
- **Status**: Applied
- **Source**: owner correction (14 Dec 2026, 5:50 PM Central)
- **Target**: Base §5 prep skill lead-in, the "Lines" column of the prep edit table, the prep command paragraph
- **Before**: "61 lines now, cap 80 ... Planned size 76"; a "Lines" column (0, +1, +6, +3 ...); command "69 lines, cap 70 ... adds 1 line (70, exactly at the cap)"
- **After**: lead-in "Prep skill (`SKILL.md`); its cap assertion at `test_release_prep_protocol.py:56-57` is removed (section 10)"; table has only "Edit" and "Note"; command paragraph keeps the Boundaries equality rule (`:92-96`) and says its cap assertion at `test_release_prep_command.py:66-67` is removed
- **Provenance tag**: `<!-- Source: Base (original, modified) - line counts, cap and planned size removed, Change #1 (owner correction 2026-12-14); ... -->`; `<!-- Source: Base (original, modified) - line counts and the cap removed, Change #1; the `none` skip value removed, Change #3 (...) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 2 (part 2 of 2): prep lines 16 and 27
- **Status**: Applied
- **Source**: Variant 1, §5 rows for lines 16 and 27
- **Target**: Base §5 prep edit table (rows appended)
- **Before**: no rows for `:16` or `:27`
- **After**: row `:16` (`/sc:pr-submit --monitor 3` becomes `PR_OPEN`, no-frozen-head rule stays) and row Wave 3 `:27` (same rename, plus Change 15's CI sentence)
- **Provenance tag**: inside the §5 table tag
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 3 (consequential part): the `none` skip in the command paragraph
- **Status**: Applied
- **Source**: V2 Round 2 item 7 ("a parameter swaps the skill, it does not switch the step off")
- **Target**: Base §5 prep command paragraph, last sentence
- **Before**: "The way to skip the sync is the parameter value `none`, not a flag."
- **After**: "There is no way to skip the sync: a parameter swaps the skill, it does not switch the step off."
- **Provenance tag**: inside the command paragraph tag
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ (no `none` value left)

#### Change 7 (part 2 of 2): leg table and overlap closing sentence
- **Status**: Applied
- **Source**: plan Change 7 (§5 overlap table closing sentence); leg-table row edited as a consequence so no text calls the legs the post-sync guard
- **Target**: Base §5 leg table second row and the overlap table's closing sentence
- **Before**: "They are the guard for the second `check` run (section 4)"; "All four are one rule: `--protect` carries the five paths."
- **After**: "They are the check before the prep commit and, through `check --pr`, on the merge commit. They test shape, not bytes, so after the sync the byte diff of section 4 guards their files"; "`--protect` carries the five paths so the sync does not edit them, and the byte diff of section 4 stops prep if one of them changed anyway"
- **Provenance tag**: `<!-- Source: Base (original, modified) - leg table: the shape legs are no longer described as a post-sync guard, Change #7 -->`; `<!-- Source: Base (original, modified) - closing sentence names the byte diff next to `--protect`, Change #7 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 9 (part 2 of 2): `_dirty` paragraph, `next:` sentences, return contract
- **Status**: Applied
- **Source**: V3 §8; invariant probe INV-003 (recovery sentence) and INV-007 (own `next:` per cause)
- **Target**: Base §5 `_dirty` paragraph (appended) and the prep edit table row "Return contract"
- **Before**: paragraph ended "Rejected as not minimal (flip row F4)"; table row "Return contract: the last line is unchanged"
- **After**: flip reference renumbered to F5 (the `_dirty` row of the new flip table); appended: why the docs commit stands for a completed sync, the two `next:` sentences word for word from the plan, and that prep `SKILL.md:32` names `E-SYNC` next to the Wave 0 stops and `E-CHECK`; table row "Return contract `:32`: names `E-SYNC` next to the Wave 0 stops and `E-CHECK`"
- **Provenance tag**: `<!-- Source: Base (original, modified) - flip ID renumbered (F5); rerun meaning, the two `next:` sentences and the return-contract clause appended from Variant 3, Section 8 and invariant probe INV-003 and INV-007, merged per Change #9 -->`
- **Validation**: Structural integrity ✅ | References ✅ (F5 is the `_dirty` row) | Contradictions ✅

#### Change 12: Release page Step 2 item 6 and prep's page rule describe one step
- **Status**: Applied
- **Source**: invariant probe INV-012 (not debated); V1 §5 and base §5 fold into item 6
- **Target**: Base §5 release page row "Step 2 item 6"; §5 prep edit table (row for prep `SKILL.md:14`)
- **Before**: item 6 "Gains a first paragraph: run the sync after the prep commit and before opening the pull request"
- **After**: item 6 gains one sentence: the docs sync is part of `/sc:release-prep`; by hand only when prep cannot run, with `/sc:post-release vX.Y.Z --anchor <prep commit> --output docs/testing/vX.Y.Z/`; no renumbering, "item 9" references kept; prep table row for `:14` adds "the docs sync comes from `DOCS_SYNC`, not from the page"
- **Provenance tag**: inside the §5 table tag and the release page table tag
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 13 (part 1 of 2): Step 6 repair path, Step 2 item 7 and `:104`
- **Status**: Applied
- **Source**: V1 Round 2 item 1 (keep `tests/docs/test_release_procedure.py:41-42`); base §5 Step 6 row; invariant probe INV-016 (HIGH, not debated)
- **Target**: Base §5 release page rows "Step 6" and "Contents list" (replaced); new row "Step 2 item 7 (`:75`) and the sentence at `:104`"
- **Before**: Step 6 renamed "Step 6: After the tag", the `git switch -c` block dropped, `/sc:post-release vX.Y.Z` as the repair path only; contents list "Link text follows the heading"
- **After**: Step 6 keeps its title and both pinned commands as the repair path, drops the "line 74" sentence (`:195`), the "human-run test guides" claim and "It runs only after the tag exists" (`:201`), `_REQUIRED_COMMANDS` unchanged (executor re-read `release-procedure.md:186-203`); contents list unchanged because the title stays; new row: changes merged into `integration` after the prep merge are not covered by the docs sync and are documented by the next release's diff from `anchor_commit` (`:104` re-read)
- **Provenance tag**: `<!-- Source: Base (original, modified) - item 6 sentence says prep holds the sync (invariant probe INV-012, Change #12); row added for Step 2 item 7 and `:104` (invariant probe INV-016, Change #13); Step 6 kept as a repair path with its two pinned commands (Variant 1 Round 2 item 1, Change #13); contents row follows -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 15 (part 2 of 2): prep edit table rows
- **Status**: Applied
- **Source**: invariant probe INV-002 and INV-017
- **Target**: Base §5 prep edit table (two rows)
- **Before**: none
- **After**: Wave 3 `:27` row carries the CI sentence; Wave 4 `:28` row carries the `git diff --name-only <anchor> <merge sha>` listing
- **Provenance tag**: inside the §5 table tag
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Section 6 (What changes in post-release)

#### Change 1 (part 3 of 6): the §6 line plan replaced
- **Status**: Applied
- **Source**: owner correction; plan Change 1 replacement sentence (used word for word) and the follow-up sentence
- **Target**: Base §6 H3 "Plan to go from 350 to at most 127 lines (no new file)", its block table, the estimate paragraph, and the command paragraph's "about 97 lines"
- **Before**: a 13-row block table planning 350 to about 122 lines, an estimate paragraph, "Command `post-release.md` (85 lines now) ... about 97 lines, 'about 100'"
- **After**: H3 retitled "Text moves and the command" (kept as an H3 so the command paragraph stays under a heading in §6); first paragraph is the plan's sentence word for word; second paragraph: in-place edits of the anchor, warning, baseline, install-anchor and field text, and any moved text keeps the literal RUN and RESULT markers (`post_release_command_contract.yaml:89`); command paragraph has no line count
- **Provenance tag**: `<!-- Source: Owner correction 2026-12-14 - merged per Change #1; replaces the base subsection "Plan to go from 350 to at most 127 lines (no new file)", its block table and its estimate paragraph -->`; `<!-- Source: Base (original, modified) - line count removed (Change #1); two option rows instead of three because `--install` is gone (Change #6) -->`
- **Validation**: Structural integrity ✅ (H3 under the §6 H2) | References ✅ | Contradictions ✅

#### Change 5 (part 2 of 2): warnings row
- **Status**: Applied
- **Source**: Variant 1 §6 new STOP row
- **Target**: Base §6 behavior row "The two warnings"
- **Before**: "Commit route: the two checks of section 2, as a second line" (both WARN)
- **After**: tagged route unchanged (base citation `:106-109` kept); `--anchor` route: lineage stays WARN, version mismatch is STOP
- **Provenance tag**: inside the §6 behavior-table tag
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 6 (part 3 of 7): Wave 0 inputs, install-anchor and report rows
- **Status**: Applied
- **Source**: Variant 1 §6 and §9
- **Target**: Base §6 rows "Wave 0 inputs", "Install anchor", "Report and manifest"; command paragraph ("+3 rows")
- **Before**: `--install run|defer` among the new options; "with `--install defer` workstream C reports `deferred` and runs nothing"; "RESULT `c_e2e_result` gains the value `deferred`"; options table +3 rows
- **After**: options `--anchor` and `--protect` (plus the existing `--output`); install anchor "for the anchor" with C's throwaway smoke (`SKILL.md:131`); `c_e2e_result` keeps its four values; options table gains two rows
- **Provenance tag**: inside the §6 behavior-table tag and the command paragraph tag
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 10 (part 2 of 2): Baseline from the recorded anchor; manifest key
- **Status**: Applied
- **Source**: Variant 3 §6 principle; Variant 1 §6 (`variant-1-opus-architect.md:164-165`, manifest key); V2 Round 2 item 8 and the missing-object fallback; invariant probe INV-010
- **Target**: Base §6 rows "Additive baseline" (replaced) and "Why the tag-name lookup is safe" (deleted)
- **Before**: key = `version` parsed as `vN.N.N`; `<prev_ref>` = the tag if it exists, else the manifest's `anchor`, else its `tag`; not-an-ancestor gives "unverified" and ground-up; a separate row claimed the next diff "sees the same code" either way
- **After**: key = `tag`, else `version` when exactly `vN.N.N` (others such as `master-51f0c9a1` skipped); compared as version numbers, highest strictly below `<version>`; diff base = `anchor_commit` when recorded, else the tag; missing base object locally means that workstream runs ground-up (`SKILL.md:101`, re-read); the anchor-to-tag delta reason (`refs/additive-diff.md:61`); base's `[U]` on the "never by `version`" rule and the three-folder fact kept; the pin at `test_post_release_base_branch.py:140-148` changes with `SKILL.md:74`. The "sees the same code" row is gone
- **Provenance tag**: inside the §6 behavior-table tag
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ (no "tag first" left)

#### Change 11 (part 2 of 2): §6 Wave 0 inputs and report rows
- **Status**: Applied
- **Source**: invariant probe INV-013 (not debated); Variant 1 §6 report rows
- **Target**: Base §6 "Wave 0 inputs" row (one sentence appended) and "Report and manifest" row
- **Before**: no statement on how the anchor route reads code; report row named "Fields of section 2" only
- **After**: on the `--anchor` route the sync reads only with `git show <anchor>:<path>` and `git ls-tree <anchor>`, never a checkout (prep `SKILL.md:59`, re-read [V]; the repo's worktree exception); report row lists the field names and keeps the return contract unchanged
- **Provenance tag**: inside the §6 behavior-table tag
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Section 7 (Standalone future of `/sc:post-release`)

No planned change targets §7 directly. Three sentences were edited only because planned changes elsewhere would otherwise leave them wrong (no new content):

#### Change 6 (part 4 of 7), consequential: "three new flags"
- **Status**: Applied
- **Source**: plan Change 6 ("Remove the `deferred` value and the `--install` flag everywhere")
- **Target**: Base §7 first paragraph
- **Before**: "the defaults of the three new flags are the old behavior"
- **After**: "the defaults of the two new flags, `--anchor` and `--protect`, are the old behavior"
- **Provenance tag**: `<!-- Source: Base (original, modified) - "three new flags" becomes the two new flags `--anchor` and `--protect` (Change #6); the substitute's interface names the three flags of `DOCS_SYNC_ARGS` (Change #3) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 3, consequential: the substitute's interface
- **Status**: Applied
- **Source**: plan Change 3 (`DOCS_SYNC_ARGS` now carries `--anchor`, `--output`, `--protect`)
- **Target**: Base §7 use 3
- **Before**: "A substitute skill needs only the three flags and the two return fields." (the base's three flags included `--install`)
- **After**: "... only the three flags of `DOCS_SYNC_ARGS` (`--anchor`, `--output`, `--protect`) and the two return fields"
- **Provenance tag**: same tag as above
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 13 (part 2 of 2, first half), consequential: Step 6 sentence
- **Status**: Applied
- **Source**: plan Change 13 (Step 6 keeps its title and both pinned commands)
- **Target**: Base §7 "What still runs after the tag"
- **Before**: "The release page's Step 6 says so in two lines."
- **After**: "The release page's Step 6 says so and keeps its two pinned commands as the repair path (section 5)."
- **Provenance tag**: `<!-- Source: Base (original, modified) - Step 6 sentence follows the repair path that keeps its two pinned commands, Change #13 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Section 8 (How the docs changes land)

No planned change targets §8 directly. Option A's row cited two things that planned changes removed, so two clauses were edited to point at their replacements (no new content):

#### Change 10, consequential: orphaned anchor
- **Status**: Applied
- **Source**: plan Change 10 (missing base object locally means that workstream runs ground-up)
- **Target**: Base §8 option A, "What breaks"
- **Before**: "the tag fallback of section 6 covers it"
- **After**: "the missing-object rule of section 6 covers it (that workstream of the next release runs ground-up)"
- **Provenance tag**: `<!-- Source: Base (original, modified) - option A row: the orphaned-anchor case points at the missing-object rule (Change #10) and the proof points at the byte diff (Change #7) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ (no tag-first fallback left)

#### Change 7, consequential: the proof that the docs commit leaves the readiness inputs alone
- **Status**: Applied
- **Source**: plan Change 7 (second `check` removed)
- **Target**: Base §8 option A, "Evidence"
- **Before**: "and the second `check` proves it (section 4)"
- **After**: "and the byte diff of section 4 proves it"
- **Provenance tag**: same tag as above
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Section 9 (Install proof ownership and the handoffs)

#### Change 6 (part 5 of 7): §9 first paragraph
- **Status**: Applied
- **Source**: Variant 1, §9 ownership table and the paragraph "Why C does not call `e2e-install.sh`"; base §9 release-testing ownership text kept
- **Target**: Base §9 first paragraph
- **Before**: "Workstream C does not run a second copy before the tag: prep passes `--install defer` (section 3) ... An early green run in prep would be at a different commit than the one tested and would be run twice [I]; flip row F2 if the owner wants the early feedback."
- **After**: release testing owns the proof of record (base sentences and citations kept); C keeps its own throwaway smoke (`SKILL.md:131`, `workstream-playbook.md:95`), three commands, never `e2e-install.sh` (`:70`); the base's "an early green run ... run twice" sentence dropped because it argues against the smoke the plan adopts; flip reference renumbered to F4 (the workstream C row of the new table) and reworded to the VM-class deferral the plan keeps as the flip
- **Provenance tag**: `<!-- Source: Base (original, modified) - workstream C keeps its own smoke instead of deferring; smoke description from Variant 1, Section 9; flip reference renumbered (F4), Change #6 -->`
- **Validation**: Structural integrity ✅ | References ✅ (F4) | Contradictions ✅

#### Change 14 (part 2 of 2): release-testing fix rule
- **Status**: Applied
- **Source**: invariant probe INV-015 (HIGH, not debated)
- **Target**: Base §9 `/sc:release-testing` paragraph
- **Before**: "no edit of the skill, the catalogue or `e2e-install.sh` [I]. What differs is only its input"
- **After**: one line added next to `refs/run.md:40`, outside the HANDOFF block at `:59-80` (kept word for word), quoted from the plan; reason with release-testing `SKILL.md:46` and `refs/run.md:40-42` (executor re-read both, [V]) and `refs/run.md:64-72`; "No edit of the catalogue or `e2e-install.sh` [I]"; the rest of the base paragraph kept
- **Provenance tag**: `<!-- Source: Base (original, modified) - "no edit of the skill" replaced by one fix-rule line outside the HANDOFF block, Change #14 (invariant probe INV-015, not debated) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Section 10 (Test and doc changes, and what is cut)

#### Change 17: The test and pin list
- **Status**: Applied
- **Source**: Variant 1, §10 table; invariant probe INV-008 and INV-014; owner correction; orchestrator facts (`test_worker_contract.py:3169-3200,4958-4967`)
- **Target**: Base §10 "Existing tests that change" table and the new-test paragraph
- **Before**: nine rows (prep protocol `:64-69` with a list of lines that "stay green"; prep command `:92-96` with "The 70-line cap holds at exactly 70"; worker contract `:4943-4954` with "and `git restore`" and `:3739-3754` scope [U]; post-release base-branch test reading moved text in refs; release procedure dropping both pinned commands; routing; install; eval); new test with four assertions including the 127/100 cap and `--install`
- **After**: rows for prep protocol `:56-57` (removed or relaxed, F18), `:64-69` (`E-SYNC`), `:90-95` (`:91` becomes `set()`), `:98-107` (role words), `:41`/`:60-61`/`:72-77`/`:80-83` (stay green; base citations kept); prep command `:66-67` (removed or relaxed), `:88-89` and `:92-96`; post-release base-branch test (`:123` renamed, `:137` respected, `:140-148` changes; base citations `:56-62`, `:81-82`, `:95-97`, `:106-109`, `:158-176`, `:179-187` kept, with the locator rows now "change only if the `:89` paragraph text changes" [I], because Change 1 removed the moves the base assumed); worker contract (two never-worker rows, exact-text keys and refs scanned, `:3742` changes only with its paragraph; `git restore` dropped per Change 7; the base's [U] resolved by the orchestrator's read); release procedure unchanged except optional removed-text checks (Change 13); routing, install and eval rows kept from the base. New test: base test name kept, four plan assertions (parameters with defaults; no post-release internals; command options `--anchor` and `--protect`; stage line after the byte-diff line)
- **Provenance tag**: `<!-- Source: Variant 1, Section 10 (pin list), invariant probe INV-008 and INV-014, the owner correction and the orchestrator's re-read of `test_worker_contract.py` - merged per Change #17; ... -->`; `<!-- Source: Variant 1, Section 10 item 3 and invariant probe INV-014 - merged per Change #17; base test name kept; ... -->`
- **Validation**: Structural integrity ✅ | References ✅ (F17, F18) | Contradictions ✅

#### Change 1 (parts 4 and 5 of 6): cap rows, new-test assertion (1), "What is cut" first bullet
- **Status**: Applied
- **Source**: owner correction
- **Target**: Base §10 (new rows, assertion (1), first "What is cut" bullet)
- **Before**: assertion (1) "the post-release skill is at most 127 lines and its command at most 100"; bullet "232 lines of the post-release skill (350 to about 118) ..."
- **After**: rows saying `test_release_prep_protocol.py:56-57` ("at most 80 lines") and `test_release_prep_command.py:66-67` ("at most 70 lines") are removed or relaxed (flip row F18); assertion (1) dropped; first bullet now names the two cap assertions as cut. The quoted "at most 80 lines" and "at most 70 lines" are the plan's own quotations of the assertions being removed, not targets
- **Provenance tag**: inside the Change 17 tags and `<!-- Source: Base (original, modified) - first bullet replaced (Change #1); Step 6 bullet keeps the branch cut (Change #13); "Not built" list follows Changes #6 and #14 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 6 (part 6 of 7): new-test assertion (2) and the "Not built" list
- **Status**: Applied
- **Source**: plan Change 6 target "§10 new-test assertion (2)"
- **Target**: Base §10 new-test paragraph and "Not built" bullet
- **Before**: assertion (2) "the command's options table names `--anchor`, `--protect` and `--install`"
- **After**: assertion (3) names `--anchor` and `--protect` only; "Not built" adds "no install-deferral option and no new `c_e2e_result` value" (V1 §10 cut list)
- **Provenance tag**: inside the §10 tags
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 13 (part 2 of 2, second half): `test_release_procedure.py` row and the Step 6 cut bullet
- **Status**: Applied
- **Source**: V1 Round 2 item 1; plan Change 13 (§10 row replaced)
- **Target**: Base §10 row for `tests/docs/test_release_procedure.py` and the second "What is cut" bullet
- **Before**: "`_REQUIRED_COMMANDS` drops `git switch -c post-release-vX.Y.Z origin/integration` and `/sc:post-release vX.Y.Z` (`:41-42`)"; cut bullet "The branch cut and the false-finding workaround in Step 6, ..."
- **After**: test unchanged except optional removed-text checks, both pinned commands kept; cut bullet no longer cuts the branch, and adds "It runs only after the tag exists"
- **Provenance tag**: inside the §10 tags
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 14, consequential: "Docs changed" and "Not built"
- **Status**: Applied
- **Source**: plan Change 14 (one release-testing line) and Change 1 (text edited in place, so no third ref)
- **Target**: Base §10 "Docs changed" paragraph and "Not built" bullet
- **Before**: "the post-release command and skill and its three refs and the report template"; "no change to the `/sc:release-testing` skill"
- **After**: the two refs edited in place (`refs/additive-diff.md`, `refs/workstream-playbook.md`, both named in base §3 and §6) and the manifest and report templates (base §3 statements table); "the one fix-rule line of release testing (section 9)"; "no change to the `/sc:release-testing` skill beyond its one fix-rule line"
- **Provenance tag**: `<!-- Source: Base (original, modified) - edited files follow the in-place edits (Change #1) and the release-testing line (Change #14) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Section 11 (Existing skills and scripts reused, by role)

No planned change targets §11 directly. Two rows named things that planned changes replaced:

#### Change 7, consequential: the script row
- **Status**: Applied
- **Source**: plan Change 7
- **Target**: Base §11 row "State, refusals, guard of the five paths"
- **Before**: "`propose` and `check` (second run of `check` as guard)"
- **After**: role "State, refusals, the check before the prep commit"; "`propose` and `check` (one run of `check`; after the sync the five paths are guarded by `git diff --quiet HEAD -- <the five paths>`)"; citations `:410`, `:635-693` kept
- **Provenance tag**: `<!-- Source: Base (original, modified) - the script row no longer names a second `check` as the guard (Change #7); the pull request row goes through `PR_OPEN` (Change #2) -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 2, consequential: the pull request row
- **Status**: Applied
- **Source**: plan Change 2
- **Target**: Base §11 row "Open the pull request and handle reviews"
- **Before**: "`/sc:pr-submit --monitor 3`"
- **After**: "`/sc:pr-submit --monitor 3`, behind the `PR_OPEN` parameter"
- **Provenance tag**: same tag as above
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Section 12 (Assumed answers the owner may flip)

#### Change 18: Section 12 restructure and the risks
- **Status**: Applied
- **Source**: base §12; Variant 1 §12 rows; invariant probe HIGH items; owner correction
- **Target**: Base §12 (restructured)
- **Before**: H2 "12. Assumed answers the owner may flip, and risks"; flip table F1 to F9 first, then the risk list R1 to R7 as the last element of the document
- **After**: H2 exactly "12. Assumed answers the owner may flip"; first the plain lead-in "Risks the owner should know, with evidence:" and the list R1, R2, R3 (three sub-items a to c for INV-004, INV-015, INV-016), R4, R6, R7 (R5 deleted; IDs kept stable rather than renumbered, so "risk R3" in section 2 still points at the later-merges item c); then the flip table as the last element of the document, 18 rows F1 to F18 in the order the plan lists them (anchor, version mismatch, where docs land, C, `_dirty`, ninth leg, standalone, after the tag, parameters, `--protect`, staging, rerun, baseline, `partial`, Step 6, fix rule, nested `Task`, cap assertions). Base row F7 ("Where is the parameter declared?") is not in the plan's list; its answer and its flip text were folded into F9 rather than dropped. Flip IDs are renumbered to the plan's order; the two body references were updated (section 5 `_dirty` to F5, section 9 workstream C to F4)
- **Provenance tag**: `<!-- Source: Base (original, modified) - section retitled and the risks moved above the flip table, Change #18; ... -->`; `<!-- Source: Base (original, modified) - flip table rebuilt with the rows listed in Change #18: ... -->`
- **Validation**: Structural integrity ✅ (document ends with the table) | References ✅ | Contradictions ✅

#### Change 19 (part 2 of 2): R1
- **Status**: Applied
- **Source**: orchestrator verification log (`docs/testing/master-51f0c9a1/post-release-manifest.json:6`)
- **Target**: Base R1
- **Before**: ended "The owner's reason for #1270 is not in the repo [U]."
- **After**: appended `[V]` sentence: six days before #1270 the owner confirmed an untagged pre-tag run, recorded in that manifest's `tag_note`; the person is named only as "the owner"
- **Provenance tag**: inside the risks tag
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Change 1 (part 6 of 6): R5 deleted; F18 added
- **Status**: Applied
- **Source**: owner correction
- **Target**: Base R5; flip table
- **Before**: "R5. The 127-line plan is an estimate by block (section 6); no test enforces it today, the new one will [V]."
- **After**: R5 removed; F18 records the cap assertions as removed, with "relaxed" as the flip
- **Provenance tag**: inside the risks and flip-table tags
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ (no line budget left)

#### Change 8 (part 2 of 2): R6 rewritten
- **Status**: Applied
- **Source**: plan Change 8 (rationale: `CLAUDE.md:35-37`, post-release `SKILL.md:118`, `release_prep.py:315-316`; FC-1; INV-001 for "every sync writes report, manifest and `audit.log`"); base R6's G5 sentence kept
- **Target**: Base R6
- **Before**: "`git add --all` in the docs commit stages anything the sync wrote that is tracked and not ignored, such as a generated mirror; ... G5 ... catches a mirror that disagrees [V], but only after the pull request exists [I]."
- **After**: the status-difference rule, named as new and not debated in this form; what it takes that the `.dev` exclusion dropped; "always something to stage" because every sync writes report, manifest and `audit.log` (`SKILL.md:216-219`, `:227-229`, re-read); the base's mirror and G5 sentence kept; flip row F11
- **Provenance tag**: inside the risks tag
- **Validation**: Structural integrity ✅ | References ✅ (F11) | Contradictions ✅

#### Change 6 (part 7 of 7): F2 becomes F4
- **Status**: Applied
- **Source**: plan Change 6 ("Keep 'defer for classes that need a VM' as a flip row"); V2 Round 2 item 2 (`workstream-playbook.md:93` for the VM class)
- **Target**: Base F2
- **Before**: "Does nested C run the install? | No, `--install defer`; release testing proves it | `run`: prep runs a second install ..."
- **After**: F4 "Does workstream C run an install inside prep? | Yes, its own throwaway smoke ... | Defer C's install for classes that need a VM ...: C runs nothing for them and needs a new result value ..."; neither the flag name nor the value name is used
- **Provenance tag**: inside the flip-table tag
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

#### Changes 2, 5, 7, 9, 10, 13, 14, 16 (flip rows)
- **Status**: Applied
- **Source**: each change's "flip row" clause in the plan
- **Target**: flip table
- **Before**: no rows for these decisions (base F8 baseline row said "Version number, then tag, then anchor")
- **After**: F9 (only `DOCS_SYNC`), F2 (WARN), F10 (drop `--protect`), F12 (always rerun), F13 (tag-only, base F8 flip text plus the missed-delta reason), F15 (drop the two Step 6 commands), F16 (no release-testing edit), F17 (add `Task` to prep)
- **Provenance tag**: inside the flip-table tag
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

## Post-Merge Validation

Checks run on the finished `merged-output.md` (388 lines) with heading and pattern searches; the variants and every other input were only read.

### Structural Integrity
- Heading hierarchy: ✅ One H1 (line 18, after the front matter and the three provenance header comments). Twelve H2 sections numbered 1 to 12 in the base order, with the base titles; only section 12 is retitled, exactly "## 12. Assumed answers the owner may flip". H3 headings appear only under an H2: section 1 (Root cause, with evidence; Alternative explanations tested against the code; Thesis), section 3 (Statements of the current skill that break without a tag), section 6 (Behavior changes; Text moves and the command). No H4 and no orphan heading. The front matter is a valid block at the top of the file; placing it after the comments would have turned its last line into a setext H2.
- Section ordering: ✅ Same order as the base. Section 12 holds the risk list first (lead-in "Risks the owner should know, with evidence:", items R1, R2, R3 with sub-items a to c, R4, R6, R7) and the flip table F1 to F18 last; the last line of the file is row F18.
- Document flow: ✅ 49 `<!-- Source: ... -->` comments (one above every section body and every changed block) plus the three header comments. Every planned change carries "Change #N" in at least one tag; probe-derived parts say "invariant probe INV-NNN ... not debated"; the owner correction is tagged "Owner correction 2026-12-14 - merged per Change #1".
- Shape rules: ✅ claim tags `[V]`, `[I]`, `[U]` kept; every base citation kept unless its sentence was removed by a planned change (the §6 block table, the "Why the tag-name lookup is safe" row, R5); new facts carry citations from the plan, a source variant or the supporting artifacts. Where the executor re-read a cited line at HEAD `7543a9b52` (prep `SKILL.md` in full; post-release `SKILL.md:28-37,69-101,115-132,150-169,214-231,283-307,333-337`; `refs/workstream-playbook.md:91-107`; `test_post_release_base_branch.py:100-149`; the `master-51f0c9a1` manifest lines 1-10; release-testing `SKILL.md:44-46` and `refs/run.md:36-45`; pr-submit `SKILL.md:305-307,360-362`; `release-procedure.md:64-105,182-203`), the claim is tagged `[V]`; probe-only claims are tagged `[I]` or `[U]`.

### Internal References
- Total references: 58 inside the document (51 "section N" references, 6 flip-row references, 1 risk reference), plus 13 references to invariant-probe IDs and the "Change #N" tags inside provenance comments
- Resolved: 58 of 58. Sections 2 to 10 all exist. Flip references: F4 (section 9, workstream C row), F5 (section 5, `_dirty` row), F11 (R6, staging row), F17 (section 10, nested `Task` row), F18 twice (section 10, cap assertions row); all six rows exist. "risk R3" (section 2) resolves to R3 item (c), later merges. Probe IDs INV-002, 004, 011, 012, 013, 015, 016, 017 all exist in `invariant-probe.md`. "Change #1" to "#20" in comments all exist in `refactor-plan.md`. No "Change N" text appears outside comments. "review row R1" in section 9 is a release-testing catalogue row kept from the base, not the risk R1 (a naming overlap already noted in `base-selection.md`, Clarity 4)
- Broken: 0

### Contradiction Re-Scan
- New contradictions introduced: 0
- Pattern checks (whole file, comments included): em or en dashes 0; `--install` 0; `deferred` 0; "second `check`" 0 (section 4 says the opposite: "Prep does not run `check` a second time"); "tag first" or "tag-first" 0 (section 6 states the rejected rule as "Diffing from the tag instead would skip ..."); `E-DOCS` 0 (the only new stop code is `E-SYNC`; `E-CHECK` and the Wave 0 codes are existing ones); `` `anchor` `` or `previous_anchor` as a field name 0 (fields are only `anchor_commit`, `anchor_kind`, `previous_anchor_commit`, next to the existing `tag`, `previous_tag`, `version`); the `none` skip value 0; "docs for X.Y.Z" 0 (commit subject is "docs(release): sync the docs of X.Y.Z" throughout); the person's name 0 ("the owner" only).
- Size checks: no line budget, size target or planned line count remains. "127" occurs only inside citations (`#1270`, `:123-137`, `XC-cross-cutting.md:127`). "at most 80 lines" and "at most 70 lines" occur once each, in section 10, as quotations of the two existing assertions (`test_release_prep_protocol.py:56-57`, `test_release_prep_command.py:66-67`) that the change removes; this is the plan's own wording in Change 1.
- Semantic re-scan: four base passages would have contradicted the planned changes and were edited only as far as needed, each logged above as "consequential": section 5 leg table (legs no longer called the post-sync guard), section 7 (two new flags; the substitute's three flags; Step 6 keeps its commands), section 8 option A (missing-object rule instead of the tag fallback; byte diff instead of the second check), section 11 (script row and `PR_OPEN`). Also section 9's "an early green run in prep would be ... run twice" was dropped because it argued against the smoke the plan adopts.
- Pre-existing looseness carried from the base, not new: section 4 says the new test greps the prep skill for "those words" (a list of seven names), while the new test in section 10 checks four of them (`workstream`, `manifest`, `audit.log`, `baseline`); the base had the same gap with a five-word list.

## Summary
- Total changes planned: 20
- Successfully applied: 20
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS

| Change | Status | Sections of the merged document touched |
|---|---|---|
| 1 Owner size correction | Applied | 1 (via 20), 5, 6, 10, 12 (R5 deleted, F18) |
| 2 `PR_OPEN` | Applied | 4, 5, 11 (consequential), 12 (F9) |
| 3 Call shape, standing authorization, no plan package | Applied | 4, 5 (no skip value), 7 (consequential) |
| 4 Anchor found by subject | Applied | 2, 4 |
| 5 STOP on a wrong version at an untagged anchor | Applied | 2, 6, 12 (F2) |
| 6 C keeps its own smoke; no install deferral | Applied | 3, 4, 6, 7, 9, 10, 12 (F4) |
| 7 Five-path byte diff with `--protect` | Applied | 4, 5, 8 and 11 (consequential), 12 (F10) |
| 8 Stage what the sync changed or created | Applied | 4, 12 (R6, F11) |
| 9 Rerun rule | Applied | 4, 5, 12 (F12) |
| 10 Baseline from the recorded anchor | Applied | 2, 6, 8 (consequential), 12 (F13) |
| 11 Fields, read-only anchor reads, one lineage check | Applied | 2, 6 |
| 12 Step 2 item 6 and prep's page rule | Applied | 5 |
| 13 Step 6 repair path; ride-along sentence | Applied | 5, 7 (consequential), 10, 12 (F15) |
| 14 Release-testing fix rule | Applied | 1, 9, 10 (consequential), 12 (F16) |
| 15 Wave 3 and Wave 4 coverage lines | Applied | 4, 5 |
| 16 Stale installed copy and nested tools | Applied | 4, 12 (F17) |
| 17 Test and pin list | Applied | 10 |
| 18 Section 12 restructure | Applied | 12 |
| 19 Evidence for the reversal | Applied | 1, 12 (R1) |
| 20 Section 1 summary and thesis | Applied | 1 |

Executor decisions the orchestrator should know (no plan item overridden):
1. The rerun line says "after the prep commit" instead of the plan's "after the anchor", because the anchor is set on the next line; both name the same commit (section 2).
2. Base flip row F7 (where the parameters are declared) is not in Change 18's row list; its answer and flip text were folded into F9 instead of being dropped.
3. Flip rows were renumbered F1 to F18 in the plan's order; risk IDs were kept stable, so the list skips R5.
4. Section 6's replaced H3 was retitled "Text moves and the command" rather than removed, so the command paragraph stays under a heading.
5. The front matter is placed before the provenance header comments (YAML front matter must open the file).
6. Two citations of the same test coexist: section 2 uses the plan's `test_post_release_base_branch.py:107-109`, section 6 keeps the base's `:106-109`; line 106 is blank, so both cover the test.

Changes not debated by the advocates (from the plan's Review Status, marked in the merged document's provenance comments): 4, 7 in part, 8, 9 in part, 11 in part, 12, 13, 14, 15 and 16.

Orchestrator acceptance check (after the executor returned): the orchestrator re-ran the shape and leftover checks on `merged-output.md` (12 H2 sections in base order, section 12 titled exactly and the file ending with flip row F18, no em or en dash, no `--install` or `deferred`, `E-SYNC` the only new stop code, only `anchor_commit`, `anchor_kind`, `previous_anchor_commit` as new fields, the owner's sentence present word for word, 49 provenance comments, no person's name) and read the document in full. Result: accepted. Two cosmetic points left as they are: the risk list skips R5 (deleted with the line budget), and "(risk R3)" in section 2 now resolves to R3 item (c).
