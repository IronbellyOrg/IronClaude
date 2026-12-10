---
title: "Design: update /sc:post-release for the new branch model (release plan 20261208, piece 4)"
type: architecture
format: spec
status: draft for owner review (written unattended, no questions asked)
created: 2026-12-10
source: .dev/brainstorms/20261210-post-release-update/merged-requirements.md
tree: HEAD 8ba750f63 = the development branch tip (fetched 2026-12-10)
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

Piece 1's HANDOFF item 3 names post-release as an exception, "post-release (reads nothing)", so it reads nothing from the identity file. That stays true: the skill and the command type no branch (an `rg -w` for today's development, release and trunk branch names over the skill folder and the command finds nothing), and the only branch value the skill uses is the live default read at SKILL:91. **Precondition:** that default is the development branch. It is today (`git ls-remote --symref origin HEAD` and `gh repo view` both print it, 2026-12-10). If it ever moves to the release branch, the ancestry check passes without proving the merge-back and the docs PR base follows it; the trigger to act is in section 9.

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

**4.2 Order inside the PR** (one commit each, or one commit; the order is what matters): (1) E16, E17, E18 (deletions and the snapshot); (2) E1 to E15 and E19 (skill, refs, templates, command); (3) T1 to T4; (4) E20 to E24, with `cp` then `cmp` for E21; (5) `make sync-dev`, then `make verify-sync` (never stage `.claude/`), then the run line below. Branch from the development tip (the tip of the development branch); the name follows the worktree and branch rule in `src/superclaude/core/HOW-WE-WORK.md` (the issue number is not known: UNVERIFIED). Open with `/sc:pr-submit --monitor 3` into the development branch (repo `CLAUDE.md`, fork rule). Land after pieces 2 and 3 (Q5).

Run line: `uv run pytest tests/skills/test_post_release_base_branch.py tests/skills/test_worker_contract.py tests/unit/test_cli_install.py tests/recommend tests/core/test_how_we_work_routing_table.py tests/commands/test_routing_plugin_parity.py tests/docs/test_release_procedure.py -q`, then `uv run pytest tests/core/test_how_we_work_routing_table.py -k S13`. Last check, because T3 does not read the routing rows, the S13 fixture or `commands.md` (E20 to E23 have no absence test): `rg -n -i 'human[ -]test|test guides' src docs tests plugins CHANGELOG.md --glob '!docs/testing/**' --glob '!docs/memory/**'` must print only `CHANGELOG.md` (the new E24 entry) and `docs/developer-guide/release-procedure.md` (piece 3's page).

**4.3 For the PR body (not tests; they need a remote).** On the first tag released by piece 3, a reviewer checks: (1) from a clone with no local copy of the tag, Wave 0 finds it through the remote and does not say "not tagged"; (2) with the remote unreachable and the tag not local, the run prints the "origin could not be reached" STOP, not the "no tag found" one; (3) the ancestry line passes, or the finding lists the remote branches that contain the tag; (4) the mode is additive and the report's diff starts at the baseline tag (v6.0.0 if v6.1.0 has no run and PR 1258's manifest still has a null tag); (5) the output folder has no `user/` or `sysop/` folder, `workstream_results` has only A, B, C, and the new manifest has no `D_` or `E_` key although its baseline manifest has. Also in the PR body: "delete the two stale guide templates from a local `.claude/skills/sc-post-release-protocol/templates/` copy", because `make sync-dev` only copies and `make verify-sync` (`diff -rq`, Makefile L178) flags them.

## 5. Registration

Nothing new is registered: no command, skill, agent, flag or script. To keep in step: `HOW-WE-WORK.md` rows and the plugin byte copy (E20, E21; cite rows by their text because pieces 2 and 3 add rows; run `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` after the last rebase); the S13 fixture text (E22); the install snapshot (E18); `docs/user-guide/commands.md` (E23); `CHANGELOG.md` (E24); `make sync-dev` then `make verify-sync`. The skill and command have no plugin copy (a grep of `plugins/` finds only the HOW-WE-WORK copy). Existing installs keep two orphan templates, harmless because no text names them; `src/superclaude/cli/install_retired_data.py` needs no change: its generator skips any skill name that still ships (`scripts/gen_retired_install_data.py:131` to 132), so single deleted files of a kept skill are never listed, and the one test that compares the committed data with the generator (`tests/cli/test_install_retired_files.py:128`) does not see them. If CI's Generator-Constraint check flags a touched file, the PR body needs its "## Generator-Constraint Considered" section (which files it lists: UNVERIFIED). Piece 3 owns `docs/developer-guide/release-procedure.md` and its test; piece 2 owns its catalogue and scripts.

## 6. Assumed answers (the owner may flip any)

The brief said not to ask. Each of the five open questions of the merged requirements (section 10) takes its recommendation as the working answer. The owner's answers of 10 Dec are folded in: every promotion is tagged (Q1, confirmed); there is no second approver and the owner merges the release PR and the merge-back PR by hand with his admin bypass (changes the reason in Q2); the staging branch has the same rules, checks and merge settings as the development and release branches and no repository setting changes (no effect here, section 7 row 13).

| # | Question | Assumed answer | If the owner flips it |
|---|---|---|---|
| Q1 | Is every promotion into the release branch tagged from now on? | Yes (the owner confirmed on 10 Dec; piece 3's own Q1) | The route comes back: three edits (the second sentence of L71, L73, L303), a commit anchor and a label rule, and T1 loses its "no pre-tag" assert. Runs like PR 1258 stay improvised until then |
| Q2 | Failed ancestry check: warn, stop or ask first? | Warn (no pinned line edited). The merge-back is the owner's by-hand merge with his admin bypass and there is no second approver (owner, 10 Dec), so it normally lands before post-release runs; the warning covers a person who runs post-release early | Stop: edit L74, L304 and the WARN-suffix test; with no second approver a stop costs one rerun after the owner's hand merge. Ask first: one new line after E4 that asks, writes nothing before the answer and also reports `git merge-base --is-ancestor <tag> HEAD` |
| Q3 | Delete D and E for every repo that installs the skill? | Yes (git history keeps the templates) | Keep for repos without release-testing: a new flag or gate, the templates and playbook sections stay, E8 and E12 to E17 shrink, and a run can still write a second test set where release-testing exists |
| Q4 | Keep workstream C unchanged? | Yes (only a run on the pushed tag proves the tag URL; AD:42 already allows an explicit carry-forward) | Shrink: one sentence in AD Step 4 and an edit of the C text in PB; the tag itself is then no longer proven by a fresh run |
| Q5 | Land after pieces 2 and 3? | Yes | Land first: whichever PR lands second rebases and re-runs `cp` and `cmp`; the pieces edit other rows of the same files |

## 7. Mismatches with pieces 1 to 3

Compared against the FINAL designs, re-read on 2026-12-10 after the owner's answers (piece 1: 277 lines, unchanged; piece 2: 355 lines, changed at 18:24 UTC: its staging ruleset is a copy of the development branch's and a fix PR waits for a reviewer or the owner's bypass; its section 10 about post-release is unchanged and now starts at line 229; piece 3: 309 lines, changed at 18:28 UTC: the owner's Q2 and Q3 answers are in, the result block prints `next: /sc:post-release vX.Y.Z`, and its section 18 is unchanged, now at lines 285 to 298). No other piece's file is edited here. "Their side" is the change that piece's author would make; "this side" is the change here.

| # | Piece and text | Difference | Their side | This side |
|---|---|---|---|---|
| 1 | Piece 1, HANDOFF item 3: "post-release (reads nothing)" | None: this design adds no read of the identity file and types no branch | none | none |
| 2 | Piece 1, T1 (a name typed again) and its allowlist | None: the new text has no branch form (`origin` appears only as the git remote name in `git ls-remote --tags origin`: typed, as piece 1's HANDOFF item 2 says, not read) and post-release is not on the allowlist | none | none |
| 3 | Piece 1, default branch is "not a role" (section 3, assumed answer 2): GitHub's default is the development branch | A dependency piece 1 does not list: post-release's ancestry check and its docs-PR base both follow the live default | optional line in its rename steps: a move of the default branch also moves post-release's check and PR base | none now; trigger recorded in section 9 |
| 4 | Piece 2, section 10 item 3: files that name D and E (8 files) | Short: this design touches 16. Missing from its list: CMD, `refs/additive-diff.md`, `refs/golden-rule-evidence.md`, the manifest template, `docs/user-guide/commands.md`, `tests/unit/test_cli_install.py`, the new tests, `CHANGELOG.md`; and it names HOW-WE-WORK row 237 only, while row 353 also says "human-test" | replace the list with a pointer to this design's section 2, or add the missing files | none |
| 5 | Piece 2, section 10 item 2: brief 4 "may shrink C" | Decided: C unchanged (Q4) | say "brief 4 kept C unchanged" | none |
| 6 | Piece 2, section 10 item 5: "if workstream C wants the record it reads the record URL from the closed parent" | Post-release does not (generic skill; `record.sh` is unbuilt) | delete the sentence or mark it "not used by post-release" | none |
| 7 | Piece 2, section 12 item 2 adds one routing row after the post-release row; piece 3 adds rows near the closeout row | Same files as E20, E21, E24, different rows: no text conflict, but each PR must redo `cp` and `cmp` | none | land after both (Q5) |
| 8 | Piece 3, section 18 asks (a) match the tag exactly, (b) fix "the release gate tags the version" (post-release.md:3,15 and SKILL line 41), (c) run after DONE from a branch cut from the development branch | Done by E1, E7, E19, E23; (c) is already SKILL:347 | none | none |
| 9 | Piece 3's command takes `X.Y.Z` with no `v`; post-release needs the tag with its `v` | None now: its section 1 ends with the handoff `/sc:post-release vX.Y.Z` and its section 2 (row 6, Report) prints `next: /sc:post-release vX.Y.Z` | none | E2's STOP sentence still names the leading `v`, for a person who types the version by hand |
| 10 | Piece 3, page `docs/developer-guide/release-procedure.md` Step 6: cites "SKILL.md line 74" and says the command writes "human-run test guides" (and `--output` "guides") | Wrong after this PR: deleting SKILL L48 to 49 moves the WARN bullet to line 72, and guides are gone. No test fails (the page test has no "guides" text) | PR A cites "the WARN bullet of Wave 0" and drops both guide phrases | none; E19 keeps CMD L15 and L35 to 36 in place, so its other cite `post-release.md:15,35-36` still holds |
| 11 | Piece 3, Q1 "every promotion is tagged" (owner confirmed, 10 Dec) and its own flip column ("post-release keeps its needs-a-tag gap") | Consistent: E2 stops on a version with no tag | none | none |
| 12 | Piece 3's `DONE` is "the tag's commit is an ancestor of DEVELOPMENT"; this skill checks the tag against the live default branch (SKILL:91) | Same test while the default is the development branch (the precondition in section 1) | none | none |
| 13 | Piece 3, Q2 and Q3 (owner, 10 Dec): no second approver, the owner merges the release PR and the merge-back PR by hand with his admin bypass; staging has the same rules, checks and merge settings as the development and release branches, no repository setting change. Piece 2: its staging ruleset is a copy of the development branch's | No effect here: post-release opens no PR into staging and merges nothing; its own PR goes into the development branch under the development rules and the owner merges it by hand | none | none; the "second approver" reasons are removed from Q2 and section 9 |

## 8. Changes from the merged requirements

1. Report template L18 is now edited (the merged spec left it): the narrowed sweep token matches `sysop surface` there (E15).
2. Four tests, not five: exact tag and "no untagged route" are one test (T1), because both pin lines 71, 73 and 303 and fail for one reason.
3. The Step 5 sentence says "any field whose name contains `guide`" instead of naming the `v5_` fields (generic and shorter); the sweep exception is keyed on `D_user_e2e_guides` (E10).
4. The playbook deletion starts at L111, so the blank line and the `---` before D go with it (the merged spec said L114).
5. L98 is handled once (E6); the merged edit table listed it twice.
6. Exact before and after wording is fixed for E1 to E7, E9, E10, E14, E15, E19 to E23, and the new Wave 1 paragraph (E4) is placed.
7. No "operator" rename anywhere (already settled in the merge review).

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
| Editing `post_release_command_contract.yaml`; deleting `docs/testing/v5.0.0/user/` and `sysop/` | The suite names neither D nor E; those folders are history | the suite starts to name D or E |
| Edits to `docs/developer-guide/release-procedure.md` and its test | Piece 3's (row 10 in section 7) | none |
| The fixture edit E22 is kept but is the lowest-value edit (only "non-empty" is tested) | Cheapest way to avoid a case that expects guides | a reviewer objects: cut it first |

## 10. Not checked (UNVERIFIED)

- Nothing was edited or run. T1 to T4 do not exist, `uv run pytest` was not run, and the sweep was run on today's tree only; the state after the edits is predicted from the new wording (which was run through both regexes and the verb audit).
- That `git check-ref-format refs/tags/<version>` accepts every tag form of a generic repo; exactness of `git tag --list --` and `git ls-remote` was run in this clone only (the brainstorm's probe also ran bad cases).
- Whether any test beyond those named compares HOW-WE-WORK row text or the S13 `stop` text: the S13 test (L606 to 617) was read and the six phrases checked; the rest of that file was only grepped.
- Which files CI's Generator-Constraint check lists.
- How piece 3's PR A will word Step 6 of the release page (not written yet), and whether it accepts mismatch rows 9 and 10.
- The sibling designs can still change: this design cites them by section and row text where it can; line numbers into them were re-read on 2026-12-10.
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
