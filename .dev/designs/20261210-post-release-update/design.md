---
title: "Design: update /sc:post-release for the new branch model (release plan 20261208, piece 4)"
type: architecture
format: spec
status: draft for owner review (written unattended, no questions asked)
created: 2026-12-10
source: .dev/brainstorms/20261210-post-release-update/merged-requirements.md
tree: HEAD 8ba750f63 = the development branch tip (fetched 2026-12-10)
rechecked: 2026-12-10 against pieces 1 to 3 as pushed (piece 1 bf12b1481, piece 2 ae79e8ca6, piece 3 2841e9ea2); changed parts are sections 4.2, 4.3, 4.4, 5, 6 (row Q5), 7, 7.1, 8, 9 and 10, and the review of this re-check is `review/review-recheck.md`
---

Grounding: index_state: fresh (checked_at 2026-12-10T17:39:25Z, worktree_root `/home/coder/workspaces/worktrees/IronClaude/release-post-release-update`); codegraph tool used: `codegraph_status` only. Every target is Markdown, JSON or test text, which codegraph does not index (`~/.claude/CODEGRAPH.md` section 1), so each fact below was read with Read or `rg` on 2026-12-10 and the two regexes of section 3 were run with `rg` on the current tree.

Roles used for branches: development (today `integration`; a role is a location, not a branch), staging, release (today `master`). No branch name is typed in any new text. Short names: SKILL = `src/superclaude/skills/sc-post-release-protocol/SKILL.md`; AD = `refs/additive-diff.md` of that skill; CMD = `src/superclaude/commands/post-release.md`; PB = `refs/workstream-playbook.md`; "before" and "after" line numbers are those of the files as they stand before the edits. Plain summary for the owner: `summary.md` in this folder.

## 0. Result in one screen

No new command, skill, script, flag, agent or file. The existing skill gets three behaviour fixes (tag lookup, baseline, a fetch guard), one deletion (workstreams D and E) and the wording that follows from them, in one pull request of 16 files (14 edited, 2 deleted), most of it deletion.

| Change | What a person running `/sc:post-release` sees |
|---|---|
| Tag found by exact name, locally or on origin (E1, E2, E4) | The run stops with a clear sentence when there is no such tag. The "confirm a pre-tag run" route is gone |
| Diff baseline is the tag of a prior manifest (E5, E6, E9) | The delta starts from the last post-released tag, not from "the highest tag below" |
| Workstreams D and E are deleted (E8 and the file rows) | No hand-test guides are written; release-testing owns that ground |
| Wording follows the new order (E7, E19, E20, E23) | "The release step tags the version and merges it back", then post-release runs |

What is NOT edited: SKILL lines 74, 91 (the Anchor paragraph), 103, 105, 304, 347 to 349. Two tests read them by text and the branch model does not need them to change (section 2.6).

## 1. Shape, and what this is not

This is an edit to an installed primitive, not a new one. Following the repo's skill practice (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, the installed-path rule of `CLAUDE.md`): the new text names no `src/superclaude/...` path and no real branch name, the skill directory keeps the name `sc-post-release-protocol` (SKILL:354), and the command stays a thin pointer to the skill. Models for style: the skill's own existing wording, and `sc-closeout-protocol` only as the size ceiling (127 lines); SKILL.md goes from 354 to about 350 lines.

Piece 1's HANDOFF block (its section 4, as the owner worded it on 10 Dec), item 3, names post-release as an exception, "post-release (reads nothing)", so it reads nothing from the identity file. That stays true: the skill and the command type no branch (an `rg -w` for today's development, release and trunk branch names over the skill folder and the command finds nothing), and the only branch value the skill uses is the live default read at SKILL:91. **Precondition:** that default is the development branch. It is today (`git ls-remote --symref origin HEAD` and `gh repo view` both print it, 2026-12-10). If it ever moves to the release branch, the ancestry check passes without proving the merge-back and the docs PR base follows it; the trigger to act is in section 9.

## 2. The edits, made exact

Every row says what failure it prevents that nothing cheaper prevents. "Test" names the test that reads the text.

### 2.1 SKILL.md, behaviour edits (E1 to E7)

**E1. L71, resolve the tag by exact name.** Replace the whole bullet with:

```text
- **Required:** `<version>` (e.g. `v1.4.1`). Resolve its tag by exact name only, with the leading `v` if the tag has one: `git check-ref-format refs/tags/<version>` must pass, then run both lookups, `git tag --list -- <version>` and the read-only `git ls-remote --tags origin refs/tags/<version>`; a hit of either counts as found, and an `ls-remote` hit counts only when the printed ref is exactly `refs/tags/<version>` (the query matches by tail). A partial or substring name never counts: if only longer names start with it, list them and STOP, never pick one. Do not fetch in this wave.
```

Prevents: the fallback "else the tag whose name contains it" matching `v1.4.1` to `v1.4.10` (piece 3 asks for exact match); a tag made by the release session in another clone being reported "not tagged" because Wave 0 lists only local tags and the only fetch is at L91; a wildcard or a leading dash typed as the version; an `ls-remote` pattern that matches by tail (a probe repo printed both `refs/tags/v1.4.1` and `refs/tags/a/refs/tags/v1.4.1`). Nothing cheaper: the fallback is prose, only a text edit removes it. Test: T1.

**E2. L73, STOP when there is no tag.** Replace the bullet with:

```text
- **STOP** if `<version>` resolves to no tag locally or on origin: say "No tag `<version>` found locally or on origin (tags are matched by exact name, with the leading `v`). The release step creates the tag and merges it back; run this after it." If origin answered and lacks a tag that exists locally, STOP with "tag exists only locally"; if origin could not be reached and the tag is not local, STOP with "tag not found locally and origin could not be reached".
```

Prevents: the improvised untagged run of PR 1258 (SKILL:91 anchors every read to a tag, so the "confirmed pre-tag run" had no anchor); a rehearsal tag that exists only locally being treated as a release; an offline run reading as "not tagged"; a person who types `6.2.0` for `v6.2.0` being told the wrong thing. Test: T1.

**E3. L303, error row.** Replace `| \`<version>\` not tagged | STOP; confirm a pre-tag run before proceeding | none |` with `| \`<version>\` not tagged | STOP (no tag locally or on origin); run it after the release step | none |`. Prevents: the table contradicting E2. Test: T1 (no "pre-tag").

**E4. New paragraph after L91** (blank line, the line below, blank line; L91 itself is not edited):

```text
**The tag must be local after the fetch.** If `<version>` is not in `git tag --list` after the fetch above, STOP.
```

Prevents: `git show <tag>:<path>` running on a missing ref when the Wave 1 fetch failed after Wave 0 saw the tag on origin (L91 treats a failed fetch only as "ancestry unverified"). Test: T1.

**E5. L76, the baseline.** Replace the bullet with:

```text
- **Detect previous release tag** (for additive mode): among prior manifests that name a `tag` (searched as in Wave 1), take the highest tag strictly below `<version>`, compared as version numbers (never as text, never by file time, never by a manifest's `version` field). Read that manifest as the baseline state and record its tag as `<prev_tag>`; the diff uses `<prev_tag>..<this_tag>`. If none exists, there is no baseline and the run is ground-up.
```

Prevents: the silent loss of the v6.0.0 to v6.1.0 delta (v6.1.0 was never post-released; L76 and AD:13 diff from "the previous tag" while AD:7 and AD:52 treat the manifest as the baseline); the in-flight PR 1258 manifest (tag null) being picked as "newest"; v6.10.0 sorting before v6.9.0 as text; a re-run diffing a version against itself ("strictly below"). Over-scoping a delta is safe (SKILL:101), under-scoping is not. The label `Detect previous release tag` and the field name `previous_tag` stay (RUN header L252, manifest, report). Test: T2.

**E6. L95, L98, L99, the two modes.**

| Line | Replace | With | Prevents |
|---|---|---|---|
| 95 | `Search these locations, newest first:` | `Search these locations; rank manifests by their tag, highest first, and skip any manifest that names no tag when choosing the baseline:` | "newest" meaning file time, which a checkout makes equal for every file |
| 98 | `no prior manifest found` and `all five workstreams` | `no prior manifest names a tag below `<version>`` and `all three workstreams` | a tagless manifest making the run additive with no baseline |
| 99 | `a prior manifest exists. Compute the delta between the previous release tag and this one` | `a prior manifest names a tag below `<version>`. Compute the delta between that baseline tag and this one` | the mode line disagreeing with E5 |

Test: T2.

**E7. L41 and L3, wording.** L41: replace `The release gate tags the version.` with `The release step tags the version and merges the release back into the default branch.` (the words "user, operator, or sysop" in the same sentence are an audience list and stay). L3 (frontmatter description): replace `technical docs, install/deploy scripts (validated by real end-to-end runs), and human-run e2e test guides` with `technical docs and install/deploy scripts (validated by real end-to-end runs)`, and `fully documented, installable by a brand-new user, and hand-testable` with `fully documented and installable by a brand-new user`. Prevents: the skill telling a reader that a gate, not the release step, tags the version (piece 3 asked for the fix), and advertising guides it no longer writes. Test: T3 (`release gate` and `test guide` sweep).

### 2.2 SKILL.md, deleting workstreams D and E (E8)

| Line | Replace or delete | Prevents |
|---|---|---|
| 43 | `five workstreams` becomes `three workstreams` | a run believing it owes five |
| 48 to 49 | delete both bullets (D and E) | a run writing guides |
| 159, 179 | `five-workstream logic` becomes `three-workstream logic`; `The five workstreams` becomes `The three workstreams` | stale counts |
| 169, 332 | L169: `five-workstream` becomes `three-workstream` and the range A to E (written with a dash in the file) becomes `A-C` with a plain hyphen; L332: the same range becomes `A to C` | stale counts and ranges |
| 136, 321 | `A/B/C/D/E` becomes `A/B/C` | discovery for surfaces that no longer exist |
| 157 | `while D is a full tasklist` becomes `while C is a full tasklist` | a dangling reference to D |
| 189 to 192 | delete the D paragraph, the blank line, the E paragraph and the blank line after it (L189 to L192) | the playbook of a deleted workstream; no double blank line is left |
| 197, 220 | drop the `(D)` and `(E)` items from the two output lists, keep the A, B and C items | outputs nobody writes |
| 223 | replace the bullet with `- **The report and manifest** land in a discoverable location, default `docs/testing/<version>/` (fall back to `.dev/releases/current/<version>/` if the repo keeps release artifacts under `.dev/`) so the pair travels together.` | a path `test-guides/` that no run writes |
| 272 | delete `,"D":{...},"E":{...}` from the `workstream_results` example | the RESULT header listing keys that no longer exist |
| 294 | `per-workstream` and its range A to E (a dash in the file) become `per-workstream A-C` with a plain hyphen | header and contract disagreeing |
| 305 | `(no deploy assets, no sysop surface)` becomes `(no deploy assets)` | an absent-surface row naming E |
| 322 | the range A to E (written with an arrow in the file) becomes `A to C` | stale range |

The output folder `docs/testing/<version>/` keeps its name (mode detection globs it at L96 and two past runs live there). Test: T3.

### 2.3 Refs and templates (E9 to E18)

| # | File and lines | Change | Prevents |
|---|---|---|---|
| E9 | AD L14 | replace `plus the `<version>` section of `CHANGELOG.md`.` with `plus every `CHANGELOG.md` section above the baseline up to `<version>`, read from the file at the tag (`git show <tag>:CHANGELOG.md`; the headings may omit the leading `v`).` | losing the intent of a never-post-released middle tag; CHANGELOG headings are `## [6.1.0]` (CHANGELOG.md:74), so a search for `v6.1.0` finds nothing |
| E10 | AD Step 5, one new bullet after the "Mark removed capabilities" bullet | `- A manifest written before the guide workstreams were removed may carry `D_user_e2e_guides`, `E_sysop_e2e_guides` and the guide fields of its coverage checklist (any field whose name contains `guide`). Drop them when carrying entries forward; leave earlier guide folders in place as history.` | orphan guide fields carried into every later manifest (v5.0.0 and v6.0.0 carry them) |
| E11 | AD L24 to 27, L54 | L24: drop `D (test guide), `; L25: `A (update), D (update guide)` becomes `A (update)`; L26 `A/D` becomes `A`; L27 `B and/or E` becomes `B` (the words "sysop capability" stay); L54 `all five workstreams` becomes `all three workstreams` | the delta table mapping changes to workstreams that are gone |
| E12 | PB L3, L12 to 13, L40, L111 to 134 | L3 `five` becomes `three`; delete the two contents lines; L40 `(D)` becomes `(A)`; delete L111 (blank), L112 (`---`), L113 (blank) and the D and E sections L114 to L134, so the file ends after the C section (L110) | a playbook for deleted workstreams |
| E13 | `refs/golden-rule-evidence.md` L15, L18, L24 | L15 `In workstreams D and E, every "expected result" must trace to source` becomes `In every workstream, every claim about behavior (an expected result, a usage line) must trace to source`; L18 replace `Workstream E finding no sysop surface, or a repo having no-install-surface, are correct outcomes stated plainly` with `A repo having no-install-surface is a correct outcome stated plainly`; delete L24 (the sysop example). L7, L17, L26 stay (plain-word examples) | the honesty rules naming a deleted workstream |
| E14 | `templates/post-release-manifest.json` L27 to 29, L58 to 70 | L27 `"install": "n/a",` loses its comma; delete L28 and L29 (`user_guide`, `sysop_guide`); L58 `},` becomes `}`; delete L59 to L70 (the D and E objects) | a manifest template that still promises guide fields; JSON broken by a stray comma |
| E15 | `templates/post-release-report.md` L10, L18, L22 to 24, L64 to 76, L83, L89 | L10 `- **Previous release:** `<prev_tag>` (or `none ...`)` becomes `- **Baseline (last post-released tag):** `<prev_tag>` (or `none, ground-up run`)`; L18 drop `; no sysop surface` from the example; L22 to 24 drop the D and E columns (header, separator and row each lose two cells); delete L64 to L76 (D section, E section and the blank after them); L83 the placeholder range A to E (a dash in the file) becomes `<A-C>`; delete L89 (`Test guides`) | a report that labels the baseline "previous release" (what PR 1258 had to explain) and still has D and E sections |
| E16 | `templates/user-test-guide.md` | delete (`git rm`) | a second test set beside release-testing |
| E17 | `templates/sysop-test-guide.md` | delete (`git rm`) | same |
| E18 | `tests/unit/test_cli_install.py` L222 to 223 | delete the two list lines naming E16 and E17 | the shipped-resources snapshot failing on the deleted files (it is compared with the package, lines 166 to 295) |

### 2.4 Command, routing, fixture, docs, changelog (E19 to E24)

| # | File and lines | Change | Prevents |
|---|---|---|---|
| E19 | CMD L3, L15, L36, L40, L42, L77 | L3: `user docs, technical docs, install/deploy scripts (validated by real end-to-end runs), and human-run e2e test guides. Runs AFTER the release gate tags a version.` becomes `user docs, technical docs and install/deploy scripts (validated by real end-to-end runs). Runs AFTER the release step tags a version.` L15: `release gate` becomes `release step`. L36: `report, manifest, and test guides` becomes `report and manifest`. L40: `five workstreams` becomes `three workstreams`. L42: delete the `, **D ...**, **E ...**` items, keep A, B and C. L77: `five-workstream` becomes `three-workstream`. L3, L15 and L36 change in place, so piece 3's cite `post-release.md:15,35-36` stays true | the command advertising guides and a gate; `test_post_release_command_has_no_base_flag` stays green (no `--base` added) |
| E20 | `src/superclaude/core/HOW-WE-WORK.md` row `Tagged-release follow-through` (L237) and row `post-release` (L353) | L237: `docs, install/deploy surface and human test guides with real validation` becomes `docs and install/deploy surface with real validation`. L353: `docs/install/deploy/human-test surface current` becomes `docs/install/deploy surface current`; step 3 `stop at observed external-surface results, manifest and human test guides` becomes `stop at observed external-surface results and manifest`. Edit only those tokens: the row must still hold the six phrases of test S13 (`<existing release tag>`, `supplied output`, `tagged commit`, `consolidated-plan gate`, `separate outward-action approval`, `never fabricated success`; all six are present today) | the routing guide promising guides; breaking S13 (`tests/core/test_how_we_work_routing_table.py:606` to `617`) |
| E21 | `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | `cp` of E20, then `cmp` (equal today) | the byte-parity tests failing |
| E22 | `tests/recommend/fixtures/routing_refresh_cases.json` case S13 L227 and L234 | request: `Bring docs and install/deploy surface current for existing release tag {fixture:release-tag}.`; `stop`: `observed external-surface results and manifest`; `guide_phrases` (L237) untouched | a routing case that expects guides (only non-empty is tested, so this is a stale-text guard) |
| E23 | `docs/user-guide/commands.md` L471, L484 | L471: `After the release gate tags a version` becomes `After the release step tags a version`; `user docs, technical docs, install and deploy scripts (checked by real end-to-end runs), and human-run e2e test guides` becomes `user docs, technical docs and install and deploy scripts (checked by real end-to-end runs)`. L484: `Where the report, manifest and test guides go` becomes `Where the report and manifest go` | user docs promising guides and a gate |
| E24 | `CHANGELOG.md` under `## [Unreleased]` | a new first subsection `### Breaking: /sc:post-release no longer writes hand-test guides` (neighbouring removals use `### Breaking:`) with three bullets: guides D and E are no longer written (release-testing owns the pre-tag test set; earlier guide folders stay as history); a tag is matched by exact name and a missing tag stops the run (the "confirm a pre-tag run" route is removed); the additive baseline is the last post-released tag | an unreleased behaviour change with no note |

### 2.5 Tests (T1 to T4, plus E18)

All four go in the existing `tests/skills/test_post_release_base_branch.py` (no new file; move them to `tests/skills/test_post_release_update.py` only if a reviewer dislikes the name). No network. Each reads text, so each is a text pin; the behaviour itself needs a remote and is covered by section 4.3.

| Test | Asserts | Prevents (and why nothing cheaper does) |
|---|---|---|
| T1 `test_tag_resolution_is_exact_and_untagged_route_is_gone` | SKILL contains `git check-ref-format refs/tags/<version>`, `git tag --list -- <version>`, `git ls-remote --tags origin refs/tags/<version>`, `tag exists only locally`, `origin could not be reached`, ``No tag `<version>` found locally or on origin``, `The tag must be local after the fetch.`; contains no `whose name contains it` and no `pre-tag` | the substring fallback or the confirm-a-pre-tag route returning by a later edit; the skill is prose read by a model, so a text pin is the only mechanical guard |
| T2 `test_baseline_is_the_tag_of_a_prior_manifest` | the line starting `- **Detect previous release tag**` contains `name a `tag``, `version numbers` and `ground-up`; SKILL has no `newest first` and no `under the repo's version scheme`; AD contains `git show <tag>:CHANGELOG.md` | the diff reverting to "highest tag below", which silently drops a never-post-released release |
| T3 `test_guides_d_and_e_are_gone` | both guide templates are absent; the sweep of section 3 finds nothing | a half-deleted D or E (the likeliest silent defect: 17 lines of SKILL.md and 8 other files carry it) |
| T4 `test_manifest_template_has_only_a_b_c` | `json.loads` of the manifest template works; `workstreams` keys are exactly `A_user_docs`, `B_tech_docs`, `C_install_deploy`; no `coverage_checklist` row has a key containing `guide` | invalid JSON after hand-deleting 15 lines and fixing two commas; no code reads the template, so nothing else would notice |

Edits to existing tests: E18 only. Existing tests that must stay green with NO edit (each proves a pinned line was not disturbed): all of `test_post_release_base_branch.py` today (paragraph strings, the three-branch-name ban, Output and Exit prefixes, the WARN suffix, "offline fallback", "ask the user", no `--base` in the command); the two exact-text rows of `tests/skills/test_worker_contract.py:3394` to `3409`; eval suite PRC1 to PRC5 (`post_release_command_contract.yaml`).

### 2.6 What is not edited

SKILL L74, L91, L103, L105, L304, L347 to L349; workstreams A, B, C and the four install classes (SKILL:125 to 134, :183 to 187, :193 to 195); `refs/fan-out-pattern.md`; the eval suite file; `docs/developer-guide/release-procedure.md` and `tests/docs/test_release_procedure.py` (piece 3's); `docs/testing/v5.0.0/` and `v6.0.0/` (history); `.claude/` (a gitignored mirror, never staged). Reason for the SKILL lines: `test_post_release_base_branch.py` pins L91 (six strings, the branch-name ban), L103, L105, the WARN suffix of L74 and two words of L348; `test_worker_contract.py:3394` to `3409` keys two audit rows on the exact text of L91 and L349. The branch model needs none of them to change: L91 already resolves the default branch live and checks the tag is an ancestor of it, which after piece 3's merge-back is piece 3's own `DONE` test.

## 3. The sweep behind T3, and two traps

**Sweep (case-sensitive; a case-blind `A.E` pattern hit the word "are" 20 to 25 times).** In the test file write the en dash and the arrow as the Python escapes `\N{EN DASH}` and `\N{RIGHTWARDS ARROW}` so the file stays ASCII. It runs after the deletion, over the folder as it will exist.

- Tier one, over every text file of the skill folder and over CMD: `\bfive[ -]workstreams?\b`, `\bA[-\N{EN DASH}\N{RIGHTWARDS ARROW}]E\b`, `A/B/C/D/E`, `\b[DE]_(?:user|sysop)_e2e_guides\b`, `(?:user|sysop)-test-guide`, `[Ww]orkstreams? [DE]\b`, `\([DE]\)`, `\bwhile D\b`, `\brelease gate\b`, `"[DE]":\{`.
- Tier two, over SKILL.md, CMD, PB, AD and the templates (not `golden-rule-evidence.md` and not `fan-out-pattern.md`, which use "test guide" and "guide" as plain words): `[Tt]est guides?`, `[Ss]ysop[- ](?:guides?|surface|facing|only)`, `\bA/D\b`, `and/or E`, `\bupdate guide\b` (the last one catches AD L25, `D (update guide)`, which no other pattern sees). The bare word "sysop" is not swept: it is an audience word in SKILL:41, AD L14, L16 and L27.
- One named exception: lines of AD that contain `D_user_e2e_guides` (the Step 5 sentence of E10 names the old keys on purpose). T4 still checks the template itself.
- Scope is the skill folder and CMD. `docs/user-guide/commands.md:471` and `src/superclaude/core/WORKER-CONTRACT.md` also say "release gate" (the latter for an unrelated gate), so a repo-wide sweep would give false hits.

**Completeness cross-check (run 2026-12-10).** Both tiers were run with `rg` on today's tree. Every hit line is inside a row of section 2 (tier one: SKILL 17 lines, CMD 4, AD 1, golden-rule 3, PB 8, manifest template 2, report template 4, sysop template 1; tier two adds SKILL L3, L48, L49, L223, L305, CMD L36 and L42, AD L24, L25, L26, L27, PB L118, L132, L134, report L18, L73, L74, L89). The one gap this found, report L18 (`no sysop surface`), is in E15. Run on the new wording of E1, E2, E5 and E10 they hit only the E10 sentence (the named exception).

**Trap 1, the verb audit.** `tests/skills/test_worker_contract.py` scans every line of every skill, command and agent (`AUDIT_ROOTS`, L2814 to 2818) for `git add|commit|push|merge|stash|update-ref|worktree add|remove` and `gh pr|api` (`WRITE_VERB_RE`, L2822 to 2825; `git merge-base` is excluded) and keys one row per matching line; a stale row fails. Only SKILL L91 and L349 match today (their two rows are at L3394 to L3409). The new text uses only `git check-ref-format`, `git tag`, `git ls-remote` and `git show`, and says "merges it back" without `git`; the regex was run on it and printed no match. Never write `git commit` or `gh pr` in these sentences.

**Trap 2, one WARN line.** `test_warn_line_still_ends_with_the_tag` (`test_post_release_base_branch.py:73 to 75`) unpacks exactly one line containing "then continue, anchored to the tag" (SKILL L74). Do not repeat that phrase, and keep every `_line_starting` prefix unique (`**Anchor the scan to the tagged commit.**`, `**Output:** resolved tag`, `**Exit criteria:** tag anchored`, the baseline label). E4 starts with `**The tag must be local after the fetch.**`, which is new.

## 4. Delivery

**4.1 One pull request.** The parts interlock: deleting the templates needs E18 in the same PR (the install snapshot test fails otherwise); the routing row and its plugin copy must move together (byte-parity tests); T1 to T4 fail until the edits land. Three PRs would leave a red CI between them. The size is 16 files, mostly deletion. This work edits far more than five places across many files, so the repo's hard limit applies: it runs through a written plan. Next steps, none started here: `/sc:workflow @.dev/designs/20261210-post-release-update/design.md`, then `/sc:implement` on the plan it writes.

**4.2 Order inside the PR** (one commit each, or one commit; the order is what matters): (1) E16, E17, E18 (deletions and the snapshot); (2) E1 to E15 and E19 (skill, refs, templates, command); (3) T1 to T4; (4) E20 to E24, with `cp` then `cmp` for E21; (5) `make sync-dev`, then `make verify-sync` (never stage `.claude/`), then the run line below. Branch from the development tip (the tip of the development branch); the name follows the worktree and branch rule in `src/superclaude/core/HOW-WE-WORK.md` (the issue number is not known: UNVERIFIED). Open it with `/sc:pr-submit --monitor 3` into the development branch (section 4.4; repo `CLAUDE.md`, fork rule). Land after pieces 2 and 3 (Q5).

Run line: `uv run pytest tests/skills/test_post_release_base_branch.py tests/skills/test_worker_contract.py tests/unit/test_cli_install.py tests/recommend tests/core/test_how_we_work_routing_table.py tests/commands/test_routing_plugin_parity.py tests/docs/test_release_procedure.py -q`, then `uv run pytest tests/core/test_how_we_work_routing_table.py -k S13`. Last check, because T3 does not read the routing rows, the S13 fixture or `commands.md` (E20 to E23 have no absence test): `rg -n -i 'human[ -]test|test guides' src docs tests plugins CHANGELOG.md --glob '!docs/testing/**' --glob '!docs/memory/**'` is read hit by hit. The allowed hits are: the new E24 entry; piece 3's page, Step 6, while it still names guides (row 10 of section 7, a known stale line); and the text of pieces 2 and 3, which land first and say that release-testing does not write the guides (`docs/testing/**` is excluded because piece 2's step files and the old v5.0.0 and v6.0.0 folders live there). A hit on a line that names post-release as the writer, or links a guide, fails the check. Run before pieces 2 and 3 land, it prints only E24 and the page.

**4.3 For the PR body (not tests; they need a remote).** On the first tag released by piece 3, a reviewer checks: (1) from a clone with no local copy of the tag, Wave 0 finds it through the remote and does not say "not tagged"; (2) with the remote unreachable and the tag not local, the run prints the "origin could not be reached" STOP, not the "no tag found" one; (3) the ancestry line passes, or the finding lists the remote branches that contain the tag; (4) the mode is additive and the report's diff starts at the baseline tag (v6.0.0 if v6.1.0 has no run and PR 1258's manifest still has a null tag); (5) the output folder has no `user/` or `sysop/` folder, `workstream_results` has only A, B, C, and the new manifest has no `D_` or `E_` key although its baseline manifest has; (6) the report's Suggested next step for the docs pull request names `/sc:pr-submit --monitor 3` and not a bare `gh pr create` without `--repo IronbellyOrg/IronClaude` (section 4.4). Also in the PR body: "delete the two stale guide templates from a local `.claude/skills/sc-post-release-protocol/templates/` copy", because `make sync-dev` only copies and `make verify-sync` (`diff -rq`, Makefile L178) flags them.

**4.4 Every pull request goes through `/sc:pr-submit --monitor 3`, no exceptions (owner's rule, 10 Dec).** Two pull requests are concerned.

1. **This update's own pull request** (section 4.2): `/sc:pr-submit --monitor 3 --head <branch> --base <the development branch> --title "..." --body "..."`. No `--frozen-head`.
2. **The docs pull request a post-release run itself offers.** The skill never opens one unasked: its last wave only offers a commit and pull request as a next step (SKILL L324), and a person confirms first (L351). In this repo that pull request is opened the same way as item 1. The skill and the report template type no pull request command and stay that way: the report template's Suggested next step (L94) and the guardrail at L353 tell the run to follow the host repo's own rules, and this repo's `CLAUDE.md` names `/sc:pr-submit --monitor 3` as the mandatory way (its `gh pr create --repo IronbellyOrg/IronClaude` form is a fallback for when pr-submit cannot run). A generic skill that is installed in other repos must not carry this repo's command (L353: "never carry one project's rules into another's output"), and L348 (`--base <default-branch>`, target `origin`) stays: two of its phrases ("offline fallback", "ask the user") are pinned by tests.

**Does the docs pull request need anything from piece 2's `--frozen-head` (its section 19, item PS-1)? No, and neither does item 1.** The flag exists for a pull request whose head must stay exactly the commit that was tested: the promotion pull request, the release pull request and the merge-back. The head of both pull requests here is a branch of their own that holds only this work, and a fix commit that pr-submit pushes to it after a review finding is wanted; `--frozen-head` would stop it from fixing anything. So nothing in this design waits for PS-1 or uses the flag. The landing order (after pieces 2 and 3) stays for the shared files, not for PS-1.

Prevents: a docs pull request opened with a bare `gh pr create`, which the repo rule says silently lands on the public upstream. Nothing mechanical stops a model from writing that command in a generic report, so the cover is the manual check of section 4.3 item 6 at the first real run.

## 5. Registration

Nothing new is registered: no command, skill, agent, flag or script. To keep in step: `HOW-WE-WORK.md` rows and the plugin byte copy (E20, E21; cite rows by their text because pieces 2 and 3 add rows; run `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` after the last rebase); the S13 fixture text (E22); the install snapshot (E18); `docs/user-guide/commands.md` (E23); `CHANGELOG.md` (E24); `make sync-dev` then `make verify-sync`. The skill and command have no plugin copy (a grep of `plugins/` finds only the HOW-WE-WORK copy). Existing installs keep two orphan templates, harmless because no text names them; `src/superclaude/cli/install_retired_data.py` needs no change: its generator skips any skill name that still ships (`scripts/gen_retired_install_data.py:131` to 132), so single deleted files of a kept skill are never listed, and the one test that compares the committed data with the generator (`tests/cli/test_install_retired_files.py:128`) does not see them. If CI's Generator-Constraint check flags a touched file, the PR body needs its "## Generator-Constraint Considered" section (which files it lists: UNVERIFIED). Piece 3 owns `docs/developer-guide/release-procedure.md` and its test; piece 2 owns its catalogue, scripts and everything under `docs/testing/release/`. Which of the 16 files the other pieces also touch, and who edits which part, is in section 7.1.

## 6. Assumed answers (the owner may flip any)

The brief said not to ask. Each of the five open questions of the merged requirements (section 10) takes its recommendation as the working answer. The owner's answers of 10 Dec are folded in: every promotion is tagged (Q1, confirmed); there is no second approver and the owner merges the release PR and the merge-back PR by hand with his admin bypass (changes the reason in Q2); the staging branch has the same rules, checks and merge settings as the development and release branches and no repository setting changes (no effect here, section 7 row 13).

| # | Question | Assumed answer | If the owner flips it |
|---|---|---|---|
| Q1 | Is every promotion into the release branch tagged from now on? | Yes (the owner confirmed on 10 Dec; piece 3's own Q1) | The route comes back: three edits (the second sentence of L71, L73, L303), a commit anchor and a label rule, and T1 loses its "no pre-tag" assert. Runs like PR 1258 stay improvised until then |
| Q2 | Failed ancestry check: warn, stop or ask first? | Warn (no pinned line edited). The merge-back is the owner's by-hand merge with his admin bypass and there is no second approver (owner, 10 Dec), so it normally lands before post-release runs; the warning covers a person who runs post-release early | Stop: edit L74, L304 and the WARN-suffix test; with no second approver a stop costs one rerun after the owner's hand merge. Ask first: one new line after E4 that asks, writes nothing before the answer and also reports `git merge-base --is-ancestor <tag> HEAD` |
| Q3 | Delete D and E for every repo that installs the skill? | Yes (git history keeps the templates) | Keep for repos without release-testing: a new flag or gate, the templates and playbook sections stay, E8 and E12 to E17 shrink, and a run can still write a second test set where release-testing exists |
| Q4 | Keep workstream C unchanged? | Yes (only a run on the pushed tag proves the tag URL; AD:42 already allows an explicit carry-forward) | Shrink: one sentence in AD Step 4 and an edit of the C text in PB; the tag itself is then no longer proven by a fresh run |
| Q5 | Land after pieces 2 and 3? | Yes (for the shared files of section 7.1, not for PS-1: this PR does not use `--frozen-head`) | Land first: whichever PR lands second rebases and re-runs `cp` and `cmp`; the pieces edit other rows of the same files |

## 7. Mismatches with pieces 1 to 3

Compared against the CLOSED designs of pieces 1 to 3 as pushed, re-read on 2026-12-10 after the coordinator's re-check request, citing sections and row text, not line numbers (the pushed commits are in the front matter; piece 2 pushed one more commit while this re-check ran, ae79e8ca6, which only names the temporary checkouts of `promote.sh` and `release.sh open` under the repo worktree rule: its section 12 item 10 and D19.4; section 7.1 already lists that `CLAUDE.md` edit). What each piece looks like now:

- **Piece 1** (`.dev/designs/20261210-identity-file/design.md`): the identity file has three keys, development, staging and release, and `origin` is typed, not read. The HANDOFF block is its section 4, in the owner's wording of 10 Dec, and item 3 still says "post-release (reads nothing)". New since my last read: its slice 4 sets `staging` up completely (a ruleset copy and a read-only parity script that must end `PARITY_OK items=21`), and its test T1 scans `src/superclaude/` for typed branch names.
- **Piece 2** (`.dev/designs/20261210-release-testing/design.md`): scoring is findings graded Blocking, Medium or Note with a binary PASS or FAIL (no weights, no pass mark); the catalogue is one regression check for every shipped surface, with step text in `docs/testing/release/`; its section 19 defines `--frozen-head` and every pull request goes through `/sc:pr-submit --monitor 3`. Its section 10 about post-release is unchanged in substance (six items).
- **Piece 3** (`.dev/designs/20261210-release/design.md`): `scripts/release.sh` has 5 subcommands (`state`, `open`, `before`, `merge`, `tag`); every release and merge-back pull request is opened with `/sc:pr-submit --monitor 3 --frozen-head`; the owner merges both by hand with his bypass; its Report step prints `next: /sc:post-release vX.Y.Z`; its section 18 is the handoff to this piece.

No other piece's file is edited here. "Their side" is the change that piece's author would make; "this side" is the change here.

| # | Piece and text | Difference | Their side | This side |
|---|---|---|---|---|
| 1 | Piece 1, HANDOFF item 3: "post-release (reads nothing)" | None: this design adds no read of the identity file and types no branch | none | none |
| 2 | Piece 1, T1 (a name typed again) and its allowlist | None: the new text has no branch form (`origin` appears only as the git remote name in `git ls-remote --tags origin`: typed, as piece 1's HANDOFF item 2 says, not read) and post-release is not on the allowlist. Piece 1's explicit forms (`origin/<n>`, `refs/heads/<n>`, `--base <n>`, `<n> branch`, `branch <n>`, for the four names of its scan list) were run with `rg` over the skill folder and the command on 2026-12-10: no hit | none | none |
| 3 | Piece 1, default branch is "not a role" (section 3, assumed answer 2): GitHub's default is the development branch | A dependency piece 1 does not list: post-release's ancestry check and its docs-PR base both follow the live default | optional line in its rename steps: a move of the default branch also moves post-release's check and PR base | none now; trigger recorded in section 9 |
| 4 | Piece 2, section 10 item 3: files that name D and E (8 files; unchanged in its final text) | Short: this design touches 16. Missing from its list: CMD, `refs/additive-diff.md`, `refs/golden-rule-evidence.md`, the manifest template, `docs/user-guide/commands.md`, `tests/unit/test_cli_install.py`, the new tests, `CHANGELOG.md`; and it names HOW-WE-WORK row 237 only, while row 353 also says "human-test" | replace the list with a pointer to this design's section 2, or add the missing files | none |
| 5 | Piece 2, section 10 item 2: brief 4 "may shrink C" | Decided: C unchanged (Q4) | say "brief 4 kept C unchanged" | none |
| 6 | Piece 2, section 10 item 5: "if workstream C wants the record it reads the record URL from the closed parent" | Post-release does not (generic skill; `record.sh` is unbuilt) | delete the sentence or mark it "not used by post-release" | none |
| 7 | Piece 2, section 12 items 2 and 6 add one routing row after the post-release row, a row in `docs/user-guide/commands.md` and a `CHANGELOG.md` entry; piece 3 (its section 14) adds one row in each of two routing tables near the closeout row, a commands.md entry and a `CHANGELOG.md` entry | Same files as E20, E21, E23 and E24, different rows or sections, so no conflict of meaning, but two text conflicts: all three changelog entries go at the top of `## [Unreleased]`, and piece 2's new routing row sits on the line right after the post-release job row that E20 edits (an adjacent-line conflict, for the routing guide and then its plugin copy); each PR must redo `cp` and `cmp` (the full list is section 7.1) | none | land after both (Q5); the last PR to land keeps all three changelog subsections and recopies the routing guide |
| 8 | Piece 3, section 18 (the handoff block) asks (a) match the tag exactly, (b) fix "the release gate tags the version" (post-release.md:3,15 and SKILL line 41), (c) run after DONE from a branch cut from the development branch. The tag it hands over is annotated, pushed and proved | Done by E1, E7, E19, E23; (c) is already SKILL:347. The E1 lookup was run on two annotated tags of this repo (v6.0.0, v6.1.0, 2026-12-10): `git ls-remote --tags origin refs/tags/<tag>` prints one line, `refs/tags/<tag>`, and no peeled `^{}` line | none | none |
| 9 | Piece 3's command takes `X.Y.Z` with no `v`; post-release needs the tag with its `v` | None now: its section 1 names the handoff and its Report step (section 2, row 6) prints `next: /sc:post-release vX.Y.Z`; post-release does not call piece 2's `check` (no open parent exists after the tag) | none | E2's STOP sentence still names the leading `v`, for a person who types the version by hand |
| 10 | Piece 3, page `docs/developer-guide/release-procedure.md` Step 6: cites "SKILL.md line 74" and says the command writes "human-run test guides" (and `--output` "guides") | Wrong after this PR: deleting SKILL L48 to 49 moves the WARN bullet to line 72, and guides are gone. No test fails (the page test has no "guides" text) | PR A cites "the WARN bullet of Wave 0" and drops both guide phrases. Piece 3's final section 14 lists Steps 2 to 5 and the page lines 79, 85, 176 and 184, and does not name Step 6 (page lines 186 to 203 today), so Step 6 has to be added to its list | none; E19 keeps CMD L15 and L35 to 36 in place, so its other cite `post-release.md:15,35-36` still holds |
| 11 | Piece 3, Q1 "every promotion is tagged" (owner confirmed, 10 Dec) and its own flip column ("post-release keeps its needs-a-tag gap") | Consistent: E2 stops on a version with no tag | none | none |
| 12 | Piece 3's `DONE` is "the tag's commit is an ancestor of DEVELOPMENT"; this skill checks the tag against the live default branch (SKILL:91) | Same test while the default is the development branch (the precondition in section 1) | none | none |
| 13 | Piece 3, Q2 and Q3 (owner, 10 Dec): no second approver, the owner merges the release PR and the merge-back PR by hand with his admin bypass; staging has the same rules, checks and merge settings as the development and release branches, no repository setting change. Piece 2: its staging ruleset is a copy of the development branch's (its P1 to P3). Piece 1, section 13 (slice 4): staging gets everything the development and release branches have, proved by a parity script that must end `PARITY_OK items=21` and a proof pull request opened with `/sc:pr-submit --monitor 3` | No effect here: post-release opens no PR into staging and merges nothing; its own PR goes into the development branch under the development rules and the owner merges it by hand | none | none; the "second approver" reasons are removed from Q2 and section 9 |
| 14 | Piece 2, section 5, group G06: `/sc:post-release` and its skill are two of the shipped surfaces with a regression row; its step file holds `#### cmd: post-release` and `#### skill: sc-post-release-protocol`, and its floor for a command is a usage smoke that "prints its Usage block or its first STOP with no write" (D5.4). Its coverage test (D5.5) checks that every name sits in one row, exists, has a heading in the step file, and that the step files and path globs exist; it reads no behaviour | Nothing breaks: this design renames and removes no command or skill, so the coverage test stays green. The step text it writes for post-release must describe the command as it is after this lands (three workstreams, tag by exact name). The safe call is no argument: it stops at "no `<version>` argument" (SKILL L72, not edited) before anything is written; a made-up version stops at E2, which is in the input step before the `audit.log` line of the Wave 0 output (SKILL L81, L231), but E2's text does not promise that nothing was written | write the G06 entry for post-release after this design (or against it) and call the command with no argument | none |
| 15 | Piece 2, section 19, and piece 3, sections 1 and 14: `--frozen-head` for the promotion, release and merge-back pull requests | None for post-release (section 4.4): its pull requests are not frozen | none | none |
| 16 | Piece 2, section 5 (D5.2, D5.7): its step files may point into the old guides with `reuse: docs/testing/v5.0.0/user/D09-...md Steps 4 to 15` | The old guide folders `docs/testing/v5.0.0/user/` and `sysop/` are now referenced, so keeping them is a requirement, not only history. This design deletes nothing under `docs/testing/` | none | none; keep them |

### 7.1 The boundary with piece 2, and who edits which file

**The boundary, as it stands after piece 2's final text.** Post-release still does three things on the pushed tag: user docs (A), technical docs (B) and the install and deploy run (C, the only check that proves the tag URL), and it writes the report and manifest. Piece 2 owns everything that must pass before the tag: a regression check for every shipped command, skill, agent, hook and CLI command, step text under `docs/testing/release/` (a README, 18 group files, `plugin-drift.md`, `a6-baseline.md`), findings graded Blocking, Medium or Note, and a PASS or FAIL verdict. This design leaves piece 2's grading alone: post-release has no score, no verdict and no waiver, and it does not call piece 2's `check` or read its record (piece 2, section 10 item 5, still holds). Where a surface has no check, the fix is a new catalogue row in piece 2, never a guide here (piece 2, section 10 item 6).

**Overlap with piece 2's `docs/testing/release/` files: none.** None of the 16 files is under that folder, and this design edits nothing under `docs/testing/`. The one coupling is row 14 of section 7: piece 2 writes a G06 step entry about post-release, so that entry has to match this design.

**Overlap with piece 2's and piece 3's routing and registration edits.** Rows are cited by their text, not by line number, because all three pull requests move line numbers.

| File | Piece 2 edits | Piece 3 edits | This design edits | Conflict and how to avoid it |
|---|---|---|---|---|
| `src/superclaude/skills/sc-post-release-protocol/**` (the 9 skill files: SKILL, four refs, manifest and report templates, the two guide templates; `refs/fan-out-pattern.md` is not edited) and `src/superclaude/commands/post-release.md` | nothing (it lists them as brief 4's, section 10 item 3) | nothing | all of E1 to E17 and E19 | none; this design is the only editor |
| `src/superclaude/core/HOW-WE-WORK.md` | adds one job row after the post-release row (section 12 item 2) | adds a row in the "Other commands" table and one in the lifecycle table, near closeout | edits tokens inside the two post-release rows only (E20) | different rows, but piece 2's new row goes right after the post-release job row that E20 edits, so git sees an adjacent-line conflict; whoever lands last rebases, resolves it by keeping both, re-runs `cp` then `cmp` and keeps the six S13 phrases |
| `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | byte copy | byte copy | byte copy (E21) | same; the file stays byte-equal, so piece 2's plugin-drift list (row P1) never lists it |
| `tests/recommend/fixtures/routing_refresh_cases.json` | nothing (it edits `_POST_REFRESH_ADDITIONS` in `tests/recommend/test_routing_refresh.py`) | nothing (same set and `_OTHER_COMMANDS` in `tests/core/test_how_we_work_routing_table.py`) | case S13 text (E22) | none; S13's test function reads only the post-release row, and the other two edits are in other functions |
| `docs/user-guide/commands.md` | a release-testing section; its own `--frozen-head` PS-1 pull request adds a pr-submit usage line | a release section | the post-release section only (E23) | different sections; no overlap expected |
| `CHANGELOG.md` | a release-testing entry under `## [Unreleased]` | a release entry under `## [Unreleased]` | E24, a `### Breaking:` subsection under `## [Unreleased]` | the one real text conflict: all three go at the top of the same section. Each is its own subsection; the last to land keeps all three |
| `tests/unit/test_cli_install.py` | nothing | nothing | E18, delete two lines | none. The snapshot is a presence check (`_assert_present` fails only on a listed file that is missing), so the new skills of pieces 2 and 3 need no entry there and only the deletion of a listed file breaks it |
| `tests/skills/test_post_release_base_branch.py` | nothing | nothing | T1 to T4 | none |
| `tests/skills/test_worker_contract.py` | adds its command to `NEVER_AS_WORKER` (section 12 item 4) | the same, plus write-verb audit rows for `release.sh` (its section 14) | nothing; two rows of it stay keyed on the text of SKILL L91 and L349 | none: rows are keyed on line text, so new rows beside them change nothing |
| `CLAUDE.md`, the paragraph on internal temporary checkouts | adds `promote.sh` | adds `release.sh open` | nothing | none: that paragraph already names post-release's own read-only tag checkout as one of its cases, and L91 (the paragraph that allows it) is not edited |
| `docs/developer-guide/release-procedure.md` and `tests/docs/test_release_procedure.py` | nothing | edits | nothing | none, except the open Step 6 text (row 10 of section 7) |
| `docs/testing/release/**` | creates it | nothing | nothing | none |
| `docs/testing/v5.0.0/user/`, `sysop/`, and the v6.0.0 folder | reuses steps from them by `reuse:` lines | nothing | nothing; they are kept | none (row 16 of section 7) |

## 8. Changes from the merged requirements

1. Report template L18 is now edited (the merged spec left it): the narrowed sweep token matches `sysop surface` there (E15).
2. Four tests, not five: exact tag and "no untagged route" are one test (T1), because both pin lines 71, 73 and 303 and fail for one reason.
3. The Step 5 sentence says "any field whose name contains `guide`" instead of naming the `v5_` fields (generic and shorter); the sweep exception is keyed on `D_user_e2e_guides` (E10).
4. The playbook deletion starts at L111, so the blank line and the `---` before D go with it (the merged spec said L114).
5. L98 is handled once (E6); the merged edit table listed it twice.
6. Exact before and after wording is fixed for E1 to E7, E9, E10, E14, E15, E19 to E23, and the new Wave 1 paragraph (E4) is placed.
7. No "operator" rename anywhere (already settled in the merge review).
8. Re-check of 2026-12-10 against the closed pieces 1 to 3 (coordinator's request): section 4.4 says every pull request here goes through `/sc:pr-submit --monitor 3` and that none needs `--frozen-head`; the last `rg` check of section 4.2 is read hit by hit because pieces 2 and 3 land first; section 4.3 gets item 6; section 7 is rewritten against the pushed commits and gets rows 14 to 16; section 7.1 lists the boundary with piece 2 and every shared file; two rows of section 9 gain a reason. The 16 files, E1 to E24 and T1 to T4 are unchanged.

## 9. Cut or deferred

Each line says what was considered and why it is out. "Trigger" says when to bring it back.

| Cut or deferred | Why | Trigger |
|---|---|---|
| A fifth test for the untagged route, and a separate test for the RESULT keys | T1 and T3 cover them (the sweep has the `"[DE]":\{` alternative) | none |
| A behaviour test of the tag lookup and the ancestry check | They need a remote; text pins plus section 4.3 are the cheap cover | a mock-remote fixture exists |
| Carrying a green install forward from the release-testing record, reading the record, the tag message or `merge_commit` | IronClaude-only facts in a generic skill; `record.sh` is unbuilt; AD:42 already allows an explicit carry-forward | a second repo adopts release-testing and `record.sh` exists |
| Shrinking workstream C | Q4: only a run on the pushed tag proves the tag URL | Q4 flipped |
| A formal untagged mode (named commit, `<version>@<sha7>` label, `tag: none`) | New machinery; SKILL:91 anchors every read to a tag | Q1 flipped |
| Making a failed ancestry check a STOP, or asking first | The scan is tag-anchored, so content is right either way; the merge-back is the owner's by-hand merge and can lag the tag, but the docs are read from the tag either way | Q2 flipped |
| An `schema_version` bump, renumbering workstreams, renaming manifest keys | Nothing reads the field; old manifests keep reading | something starts to read `schema_version` |
| "D and E are retired" lines left in the skill | Beside live "five workstreams" wording they are a trap | the sweep passes and the owner wants a history note |
| Rewording `golden-rule-evidence.md` L7, L17, L26 and `fan-out-pattern.md` | Plain words and examples, not workstream D (named exceptions of the sweep) | the words start to mean workstream D |
| A shape STOP on the tag (for example `^v[0-9]+(\.[0-9]+)+$`) | The skill is generic; some repos have no `v` prefix | a non-release tag is passed in a real run |
| Leading-`v` tolerance, prefix listing, a Wave 0 `git fetch` of the tag | An extra lookup path, and a write before the plan gate | a clone cannot see tags through `ls-remote` |
| A tie-break for two manifests with one tag | Rare | two such manifests exist |
| A `_comment` edit for `previous_tag`, a `tag_commit` baseline, a report-header `<tag> at <40 hex>` line | AD:52 already defines `previous_tag` as the baseline diffed against; PR 1258's manifest has no `tag_commit`; the tag peels to the merge commit | a reader misreads the field, or a tagless manifest with a commit must count |
| A "tagged tree" wording at SKILL:74 | "tree" is also at L59, L91 (pinned) and L304; editing one contradicts the rest | the owner wants it; then all four and the pins move together |
| A line-neutral rule for SKILL.md edits | The only cite of "line 74" is prose on piece 3's page, which it rewrites | a test pins a line number |
| Opening `audit.log` only after the tag check | E2's STOP text no longer claims "nothing was written"; the open order is unchanged | an aborted-line in `audit.log` for a typo proves a problem |
| Reading the identity file | Piece 1 exempts post-release (HANDOFF item 3) | the GitHub default moves off the development branch |
| Editing `post_release_command_contract.yaml`; deleting `docs/testing/v5.0.0/user/` and `sysop/` | The suite names neither D nor E; those folders are history, and piece 2's step files now point into them with `reuse:` lines (row 16 of section 7) | the suite starts to name D or E |
| Edits to `docs/developer-guide/release-procedure.md` and its test | Piece 3's (row 10 in section 7) | none |
| Naming `/sc:pr-submit` in the skill or the report template, and using `--frozen-head` for post-release's own pull requests | The skill is generic and installed in other repos (L353); this repo's `CLAUDE.md` already names the command; the flag is for a head that must not change, which neither pull request has (section 4.4) | a first real run shows a bare `gh pr create` in this repo (section 4.3 item 6) |
| A post-release step file or guide under `docs/testing/release/` | Piece 2 writes the G06 entry for post-release; a second copy here would be a second test set | none |
| The fixture edit E22 is kept but is the lowest-value edit (only "non-empty" is tested) | Cheapest way to avoid a case that expects guides | a reviewer objects: cut it first |

## 10. Not checked (UNVERIFIED)

- Nothing was edited or run. T1 to T4 do not exist, `uv run pytest` was not run, and the sweep was run on today's tree only; the state after the edits is predicted from the new wording (which was run through both regexes and the verb audit).
- That `git check-ref-format refs/tags/<version>` accepts every tag form of a generic repo; exactness of `git tag --list --` and `git ls-remote` was run in this clone only (the brainstorm's probe also ran bad cases).
- Whether any test beyond those named compares HOW-WE-WORK row text or the S13 `stop` text: the S13 test (L606 to 617) was read and the six phrases checked; the rest of that file was only grepped.
- Which files CI's Generator-Constraint check lists.
- How piece 3's PR A will word Step 6 of the release page (not written yet), and whether it accepts mismatch rows 9 and 10.
- The sibling designs are closed but unbuilt: none of `.github/branch-roles.conf`, `scripts/release.sh`, `record.sh`, `--frozen-head` or `docs/testing/release/` exists yet, so every statement about them is read from their designs, as pushed (piece 1 bf12b1481, piece 2 ae79e8ca6, piece 3 2841e9ea2). This design cites them by section and row text.
- What piece 2's G06 step entry for post-release will say (unwritten), and whether piece 3's Step 6 page edit lands (row 10 of section 7).
- That a post-release run in this repo writes `/sc:pr-submit --monitor 3` in its Suggested next step (a model's choice, section 4.3 item 6); no test can pin it.
- The PR 1258 manifest values (null `tag` and `tag_commit`, `previous_tag` v6.1.0, baseline v6.0.0) were read read-only from its branch with `gh` during the brainstorm and not re-fetched in this run; the v5.0.0 and v6.0.0 manifests (including the `guide` fields) were re-read with `jq` here.
- Line counts after the edits (SKILL.md 354 to about 350, and the other sizes) are estimates.
- The issue number for the branch name.

## 11. Independent review

A fresh agent that did not write this design (`review/review-design.md`) checked every E-row against the real files, applied E1 to E19 and the two deletions to a scratch copy (`review/apply.py`, `review/scratch/`), and ran the sweep, the JSON load of the manifest template, the verb audit and the existing pinned assertions plus a transcription of T1 to T4 on that copy (17 tests passed). Verdict on the first draft: FAIL, one blocking finding and eight minor ones. All nine are handled in this version:

| Finding | Grade | Handling |
|---|---|---|
| R1 the sweep could not see `D (update guide)` at AD L25, so T3 passed with that D remnant left | Blocking | `\bupdate guide\b` added to tier two (section 3); AD L25 added to the tier-two hit list |
| R2 E1 could be read as "stop at a local hit" while E2's local-only STOP needs the origin answer | Minor | E1 now says run both lookups |
| R5 `ls-remote` matches by tail (a probe printed `refs/tags/a/refs/tags/v1.4.1` for `v1.4.1`) | Minor | E1 requires the printed ref to equal `refs/tags/<version>` |
| R3 golden-rule rule 3 would say "expected result" for workstreams that write none | Minor | E13 rewords it to "every claim about behavior" |
| R4 the E7 description lost its "and" | Minor | E7 replaces the whole list fragment |
| R6 E20 to E23 have no absence test | Minor | final `rg` check added to section 4.2 |
| R7 branch names appeared more than once in the header | Minor | front matter and the section 1 grep wording no longer name them |
| R8 the `install_retired_data.py` question was resolvable | Minor | answered in section 5 with its two cites; removed from section 10 |
| R9 `### Changed:` is used nowhere in CHANGELOG.md | Minor | E24 uses `### Breaking:` like its neighbours |

The post-review edits were checked with `rg` only (the new E1 wording through the verb audit and the sweep: no hit; the dash check on both files: none); they were not given a second independent review.

### 11.1 Review of the re-check (2026-12-10)

A second fresh agent (`review/review-recheck.md`, with the diff it read in `review/recheck-changes.diff`) checked only the changed parts against the pushed designs of pieces 1 to 3 and the real tree. Verdict: PASS, no blocking finding, one Medium and eight Notes. The Medium (M1: piece 2's new routing row sits on the line right after the post-release row that E20 edits, so git shows an adjacent-line conflict, not "no text conflict") is fixed in section 7 row 7, section 7.1 and the summary. The Notes are fixed or reworded: the `CLAUDE.md` fallback form and the two pinned phrases of L348 (section 4.4), the skill file count and piece 2's audit-row claim (section 7.1), the front matter list, row 2's name list, row 14's two statements, and the wording of the last `rg` check (section 4.2). The diff file shows the text before those small fixes.
