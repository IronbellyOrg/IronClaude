# Round 2, advocate 1 (rebuttals on the open items only)

Roles: daily, staging, release. SKILL = `src/superclaude/skills/sc-post-release-protocol/SKILL.md`; AD = `refs/additive-diff.md`. Round 1 convergences are not re-argued. Read or run this round: SKILL:59, :71-76, :91, :95-101, :272, :294, :299-306; `tests/skills/test_post_release_base_branch.py` (all); `test_worker_contract.py:2814-2837`; `git ls-remote --tags` (read-only); a throwaway regex script (deleted after). PR 1258 manifest facts are the lead's, not re-read by me.

## 1. C-002 untagged version
**I move from V1 (leave) to V2 (delete the route).** Reason: the route cannot be run correctly as written. SKILL:91 begins "Anchor the scan to the tagged commit. Once the tag is resolved, read the release's code surface at that tag", so a confirmed pre-tag run has nothing to read; PR 1258's label `master-51f0c9a1` and null tag are the improvisation that follows. V1's "zero edits" keeps a contradiction, so it is not the smallest correct state.
- Smallest correct: SKILL:71 (already edited for exact tag) drops its second sentence "If the version isn't tagged yet, say so and confirm before proceeding"; SKILL:73 becomes "STOP if `<version>` resolves to no tag (local or remote): run it after the release step has tagged it and merged it back; nothing is written"; the :303 row becomes "STOP, nothing written". Marginal cost beyond the exact-tag edit: two lines, no test pins them (the pins are :74 by suffix, :91, :103, :105, :349).
- V3's formal route costs more and still needs the same baseline clause, so it is not smaller. Keep it out unless the owner flips piece 3's Q1; the trigger is already in V1 section 7.
- **The baseline wording does not depend on this choice.** PR 1258's manifest (tag null) will sit in `docs/testing/` once merged, so any rule must skip it. SKILL:76 must say: "Detect the baseline tag (for additive mode): among the prior manifests whose `tag` is not null, take the highest `tag` under the repo's version scheme that is strictly below `<version>` (never file time, never a manifest's `version` field, which can be a label); if there is none, take the highest tag strictly below `<version>` in git. Record it as `<prev_tag>`." SKILL:95 changes "newest first" to "highest `tag` first, manifests without a tag are skipped for the baseline" (a manifest without a tag still proves the mode is additive).
- Why skipping is safe: it can only pick an older baseline, which over-scopes the delta; SKILL:101 already says a full pass is safe and a skipped delta is a silent gap. With PR 1258 merged and a 6.2.0 run, the baseline is v6.0.0 (v6.1.0 has no run, 1258's tag is null) and the diff covers both.

FINAL POSITION C-002: V2, delete the route, with the baseline clause above. Confidence 68. Remaining disagreement: V3 (keep and formalize) if the owner answers Q1 "untagged stays normal".

## 2. C-003 mechanism
Pick **read-only `git ls-remote --tags origin refs/tags/<version>`**, not `git fetch origin tag <version>` and not `git fetch origin --tags`.
- Both fetch forms write local refs in Wave 0 before the user may STOP; `--tags` writes every tag. The ls-remote form answers the only Wave 0 question (does the remote have it), matches the live-read style of SKILL:91 (`git ls-remote --symref`), and SKILL:91's own `git fetch ... --tags` (pinned by the test at `test_post_release_base_branch.py:40`) brings the ref local in Wave 1.
- Run now: `refs/tags/v6.1` prints nothing, `refs/tags/6.1.0` prints nothing, `refs/tags/v6.1.0` prints the tag. The fully qualified pattern is needed: a bare pattern matches the tail of any ref path, so `v6.1.0` would also match `refs/tags/x/v6.1.0`.
- SKILL:71 must say: "Resolve its tag by exact name only: `git tag --list <version>` and `git ls-remote --tags origin refs/tags/<version>`; a hit in either counts, and a partial or substring name never does (if only longer names start with it, STOP and list them, never pick one). If the remote cannot be reached, say so and use the local result."
- Audit check: ran the `WRITE_VERB_RE` (`test_worker_contract.py:2822-2825`) over that wording: no hit (`git tag`, `git ls-remote` are not in the verb list; `git merge-base` is excluded by the lookahead). Do not write `git fetch ... merge` or any `gh pr` in the new sentences.

FINAL POSITION C-003: ls-remote plus local list, exact only. Confidence 80. Remaining disagreement: V3 and V2 chose `git fetch`; a fetch also works, only less read-only.

## 3. C-005 "tagged tree" at SKILL:74
**Reverse: no edit** (I argued optional in round 1; V2 and V3 now accept it). The same comparison is stated in four places: SKILL:59 ("When the tree and tag diverge, that divergence is itself a finding worth surfacing"), :74, :91 (pinned, "the tree's version metadata disagrees with the tag") and the :304 row ("tree version disagrees"). Editing only :74 makes it say "tagged tree" while :91 and :304 still say "tree": a contradiction between the line that is read and the paragraph that executes. A daily that has moved ahead raises a WARN finding that names the divergence and the run continues anchored to the tag, which is the designed outcome (:59). The documented false-finding (`docs/developer-guide/release-procedure.md:195`) is piece 3's page to explain.
FINAL POSITION C-005: no edit. Confidence 70. Remaining disagreement: V2 and V3 would edit :74 alone; if the owner wants it, :304 and the :91 test pins must change with it.

## 4. C-009 final test list
All in `tests/skills/test_post_release_base_branch.py` (no new file), plus the one edit at `tests/unit/test_cli_install.py:222-223`.
| Id | One line |
|---|---|
| `test_tag_resolution_is_exact` | SKILL has no "whose name contains it" and names both `git tag --list <version>` and `git ls-remote --tags origin refs/tags/<version>` |
| `test_no_untagged_route` | SKILL has no "pre-tag" and the :73 STOP line says no tag, local or remote |
| `test_baseline_skips_manifests_without_a_tag` | the line starting "- **Detect" says "manifest" and "not null", and no longer says "newest first" |
| `test_guides_d_and_e_are_gone` | the two guide templates do not exist and the sweep regex finds nothing in SKILL, the command, `refs/*.md` and the report and manifest templates |
| `test_manifest_template_has_only_a_b_c` | `json.loads` works, `workstreams` keys are exactly `A_user_docs`, `B_tech_docs`, `C_install_deploy`, checklist rows have no guide fields |
Sweep regex (case-sensitive, so "are" cannot match; the round 1 `(?i)\bA.E\b` hit 20 times in SKILL.md alone):
`\bfive[ -]workstreams?\b|\bA[-–→]E\b|A/B/C/D/E|\b[DE]_(?:user|sysop)_e2e_guides\b|(?:user|sysop)-test-guide|[Ww]orkstreams? [DE]\b|\brelease gate\b|"[DE]":\{`
Run on today's tree (counts taken before I added the last alternative, which is untested alone) it hits 14 times in SKILL.md, 4 in the command, 7 in the playbook, 3 in golden-rule-evidence, 1 in AD, 3 in the report template, 2 in the manifest template (so it is red now, and must be 0 after); the last alternative covers the `"D":{...},"E":{...}` keys at SKILL:272, which the first draft missed. It does not ban "test guide" or "sysop" as plain words, so it forces no edit to `golden-rule-evidence.md:7` or `:26`. It folds V1's "no release gate wording" check into one test. I drop the six acceptance checks (put them in the PR body) and the report-header hash test.
FINAL POSITION C-009: the five tests above. Confidence 65. Remaining disagreement: V3 wants a separate RESULT-key test and the header-hash check; the `"[DE]":\{` alternative covers the first.

## Not checked
- The 8 Dec to 10 Dec PR 1258 manifest values (lead's reads, not mine). The regex counts are from today's tree before any edit. I did not run the new tests (they do not exist). `uv run` created an ignored `.venv` in this worktree (`git check-ignore` says ignored).
