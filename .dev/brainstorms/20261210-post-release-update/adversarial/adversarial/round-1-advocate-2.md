# Round 1 advocate 2 (Variant 2, refactorer): post-release update

Status: sections appended as verified. Roles only: daily, staging, release. Short names: SKILL = `src/superclaude/skills/sc-post-release-protocol/SKILL.md`; V1 = architect, V2 = refactorer (mine), V3 = qa; REL = release design. Re-read this run: SKILL:66-105 and :300-353, `refs/additive-diff.md:5-54`, `tests/skills/test_post_release_base_branch.py:20-87`, `tests/skills/test_worker_contract.py:2820-2825`, and greps of `tests/`, `src/superclaude/cli/`, `scripts/` for the manifest, the guide templates and "human test guides". Not re-read by me: `test_worker_contract.py:3394-3409` (cited from the variants).

## Position summary
V2 stays the smallest correct set: one behaviour fix (exact tag, no untagged route, baseline = last post-released tag), one deletion (guides D and E), no edit to the two pinned lines (SKILL:91, :349). I adopt three things from the others (V3's tag fetch, V1's "tagged tree" phrase, V3's JSON parse check) and drop one of my own edits (`additive-diff.md:13`), because each traces to a real need.

## Steelman
**V1 (architect).** Strongest case: post-release is a generic installed skill, so any change to workstream C must name no IronClaude fact. V1 does that: it reuses the existing `carried-forward` result and `carried_forward_from` field (SKILL:273, :295; `additive-diff.md:42`), and it compares trees (`<tag>^{tree}`), not commits, because the tag sits on a merge commit that differs from the tested staging commit. It also notices SKILL:74 compares the working tree, which stops being the tagged tree once daily moves on, and that "newest first" (SKILL:95) never says by what. It keeps the pre-tag route because Q1 is the owner's to flip. All true and well observed.

**V3 (qa).** Strongest case: V3 found the one real behaviour bug the others missed. Wave 0 lists local tags (SKILL:71, `git tag --list`) and the only fetch with `--tags` is in Wave 1 (SKILL:91), so a tag made by the release session is invisible when the skill decides "not tagged". V3 also gives a mechanical acceptance list for the first real release, says what becomes untested, and warns that new text must avoid the write-verb audit (`test_worker_contract.py:2822-2825`: `git add|commit|push|merge|stash|update-ref|worktree add|remove`, `gh pr|api`). `git fetch` is not in that regex. All verified.

## Strengths claimed
1. **Few semantic edits.** The behaviour change is four places: SKILL:71, :73, :76 and the :303 row. The rest is the mechanical D and E sweep. SKILL goes 354 to about 344; two templates (153 lines) go.
2. **Pins untouched.** SKILL:91 is read by `test_post_release_base_branch.py:27-63`; :349 by two exact-text rows (`test_worker_contract.py:3394-3409`, per the variants); :74 is found by its suffix (`:73-75`). V2 edits none of the three, so no pin is rewritten.
3. **The untagged route cannot work as written.** SKILL:91 starts "Anchor the scan to the tagged commit. Once the tag is resolved...", and every read is `git show <tag>:<path>` or `git ls-tree <tag>`. With no tag there is nothing to read. Deleting the route (SKILL:71 second sentence, :73, :303) removes a path with no anchor; V3 adds a label, a report field and a test to give it one; V1 leaves it broken.
4. **Delete beats retire.** SKILL says "five workstreams" or "A-E" in about 15 lines (V1 S6 lists 15, V3 lists 15). A retirement note beside them needs all of them edited anyway plus a test exception (V3 Q5 reaches the same answer).
5. **C needs no edit.** `additive-diff.md:42` already says: re-run only if the install surface changed, else carry the prior green forward "but must say so explicitly". Zero edit means no new rule that nothing feeds.
6. **No schema bump.** No code reads the manifest: the only hits in `tests/`, `src/superclaude/cli/`, `scripts/` are the installed-files list (`tests/unit/test_cli_install.py:220-223`).

## Weaknesses identified in the others
1. **V1 S8 (carry-forward from a cited record) is a rule with no producer.** It keys on "the tag message or release notes cite a pre-release test record". V1's own section 9 says `record.sh` is unbuilt and S8 is "idle text until then". It also adds a tree-equality computation to a generic skill and changes what C runs. That is speculative machinery against brief rule 1.
2. **V1 keeps the untagged route unchanged** (D4a), so the PR 1258 improvisation (invented label, manifest baseline) stays possible, and it contradicts SKILL:91 as in strength 3.
3. **V1's line-neutral rule (S-002) buys a cite that is rewritten anyway.** The only cite of "line 74" is prose at `docs/developer-guide/release-procedure.md:195`, piece 3's page; grep of `tests/` finds no pin on a line number. Keeping numbers stable forces filler where the D and E paragraphs go, or a retirement note (C-008).
4. **V3 D4a is the largest new machinery in the round.** The user must name a commit; a `<version>@<sha7>` label; `tag: none` in the report; a rule that "that commit stands for `<tag>`" without editing :91 (which runs `git merge-base --is-ancestor <tag> ...`); plus test T2. It serves a case piece 3 removes (REL Q1).
5. **V3 T4 (broad regex over the skill folder) multiplies edits.** It bans "test guide", so V3 edits six lines of `golden-rule-evidence.md` (L7, L15, L17, L18, L24, L26) where L7 and L26 use the phrase as a generic word. The extra edits trace to its own regex, not to a need.
6. **V3 C-006 (`<tag> at <40 hex>` in the report header)** is a template change with no need in brief 4: the tag is the one input and it peels to the merge commit.

## Concessions
1. **A-003 is a real hole in V2.** My D4 turns "not tagged" into a STOP. With a tag made in another session and not yet fetched, SKILL:71 would stop a correct run, and deleting the confirm route makes it worse (a false STOP instead of a question). Fix: add "run `git fetch origin --tags` first" in the same SKILL:71 line (V3's U-001). One phrase; I now count it in my edit list.
2. **`additive-diff.md:13` needs no edit** if SKILL:76 defines `<prev_tag>` as the baseline; `additive-diff.md:52` already says "the baseline you diffed against". Drop that edit. Keep `:14` (CHANGELOG range): V3 misses it, and without it the intent of a never-post-released middle tag is lost.
3. **V1's "tagged tree" phrase at SKILL:74** is one phrase, traces to the new model (daily is never frozen), and `release-procedure.md:195` shows the false finding is already a known pain. Accept; the test on the suffix (`:73-75`) still passes.
4. **JSON parse and checklist.** Add a json-load of the manifest template inside my second new test (hand-removing 12 lines with a comma fix is a real slip risk). Put V3's acceptance checks in the PR body, not in the repo.
5. **My own weaknesses.** (a) Deleting the route means post-release cannot run before a tag, and `v*` tags are permanent, so nobody can tag early to try it. (b) If REL Q1 flips, three edits come back and an anchor rule must be added. (c) My net -10 lines excludes the fetch phrase. (d) L74 moves to about 72, so the "line 74" cite on piece 3's page rots; I must ask piece 3 to cite the phrase. (e) Nothing was run; all test claims are reads.

## Shared assumptions
- **A-001 QUALIFY.** True today (CC section 1). The check follows the live default (SKILL:91), so it adjusts itself, but if the default ever moved to the release branch the ancestry check would pass without proving the merge-back. Do not add an identity read (piece 1 exempts post-release); state the risk in the PR body.
- **A-002 QUALIFY.** Brief 4 item 2 asks us to decide what stays, and piece 2 owns "what must pass before the tag", so deleting is right for IronClaude. But the skill is generic, and a repo without release-testing loses the guides. That is owner question 3, with `git revert` as the undo.
- **A-003 REJECT.** The tag is not guaranteed local in Wave 0: SKILL:71 lists local tags and the only `--tags` fetch is SKILL:91. Add the fetch (concession 1).
- **A-004 ACCEPT.** Grep of `tests/`, `src/superclaude/cli/`, `scripts/` finds the manifest only in the installed-files list, and "human test guides" only in the routing fixture (`routing_refresh_cases.json:227,234`); no test compares the HOW-WE-WORK row words. Still run the named test files; a hidden pin shows on the first run.

## Per-point verdicts
| Point | Preferred | Conf. | One-line reason |
|---|---|---|---|
| S-001 | V2/V3 per-file rows | 60 | One row per file is shorter to review than ids per concern; low stakes |
| S-002 | V3 (ask piece 3 to cite the phrase) | 70 | No test pins line numbers; a line-neutral rule forces filler for one prose cite |
| C-001 | V2/V3 (keep C, no edit) | 75 | `additive-diff.md:42` already carries forward; V1's rule has no producer yet |
| C-002 | V2 (delete the route) | 70 | SKILL:91 needs a tag; V3 adds the most new machinery, V1 leaves it broken |
| C-003 | V3 (fetch first, exact), without V1's leading-v tolerance | 80 | Fixes a real hidden-tag bug; leading-v is an extra rule |
| C-004 | V3's SKILL:76 plus V2's `additive-diff.md:14` range | 70 | `<prev_tag>` flows from :76 so :13 needs no edit; the CHANGELOG range does |
| C-005 | V1 (tagged tree) | 65 | One phrase, traces to daily moving on; only a WARN, so low value either way |
| C-006 | V1/V2 (skip) | 65 | No need in brief 4; the tag is the single input |
| C-007 | V2 (keep schema 1) | 70 | No reader exists; one read-and-drop sentence covers old keys |
| C-008 | V2/V3 (delete) | 80 | 15 live "five workstreams" lines make a retirement note a trap |
| C-009 | V2's 3 tests plus a JSON parse | 65 | V3's regex adds edits for itself; the parse guards a real slip |
| C-010 | V3 (cite the phrase) plus V2 (drop guides text) | 70 | V1's record line only matters if C-001 is adopted |
