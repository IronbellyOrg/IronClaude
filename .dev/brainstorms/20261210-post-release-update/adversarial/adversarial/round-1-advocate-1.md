# Round 1, advocate 1 (Variant 1, architect lens: maintainability and extension scaffolding)

Roles: daily, staging, release. Short names: SKILL = `src/superclaude/skills/sc-post-release-protocol/SKILL.md`; AD = `refs/additive-diff.md`; PB = `refs/workstream-playbook.md`; V1, V2, V3 = the variants. Re-read this round: SKILL.md 38-101, 186-197, 344-351; AD 1-62; PB 72-111; `git tag --list` and `git ls-remote --tags` run read-only; greps of `tests/` and the docs for the cites below.

## Position summary
V1, V2 and V3 agree on D1, D2, D5, exact tag and a prior-manifest baseline, so the debate is about extras. By the brief's smallest-edit rule, V1 should lose its carry-forward rule (S8), schema bump, retirement lines and line-neutral rule, and gain V3's tag-visibility fix (A-003). V1 keeps its edge on baseline completeness (AD:14 CHANGELOG range, the `newest first` sort rule at SKILL:95) and on reversal triggers.

## Steelman
- **V2 (refactorer).** Strongest case: every rule added to a generic installed skill is upkeep in every repo that installs it, so delete before add. Its net -10 lines on SKILL.md, no rename of `previous_tag`, deletion of the untagged route (one anchor, no label rule) and zero edit to C are each the smaller correct state, and P3 hands over only a tag. It is right that D and E must go as a whole (a "retired" note would sit beside 15 live "five workstreams" lines), and right that PB:97 already makes the package class one fresh scenario.
- **V3 (qa).** Strongest case: a 15-site sweep fails silently, so a broad grep test is the cheapest guard; the skill resolves the tag with local `git tag --list` (SKILL:71) before its only fetch (SKILL:91), so a tag the release session just made is invisible; and acceptance must be checkable by a reviewer on the first real release (its six checks). It is right that the untagged route names no anchor today, and right that C's package path is already one scenario (PB:97).

## Strengths claimed (V1)
1. D1 no edit, WARN kept: SKILL:91 reads the default live and SKILL:348 reuses that value for `--base`, so check and PR target stay one value; SKILL:74 ends "then continue, anchored to the tag". All three converge, so this is safe, but V1 states the failure meaning most precisely (merge-back not landed, or the GitHub default moved off daily).
2. Baseline is complete: V1 and V2 edit AD:14 (release intent is only "the `<version>` section of `CHANGELOG.md`" today), so a skipped tag's intent is read. V3 leaves AD:14 alone and keeps only the code diff, which breaks the "cross the two" rule at AD:16 for skipped releases.
3. V1 puts the "newest first" fix on the right line: the phrase ends SKILL:95 (V3 cites :96, which is the path list). File time is useless after a checkout, so "highest `tag` in the manifests" is a real need.
4. Documented symptom behind S4: `docs/developer-guide/release-procedure.md:195` already records a false release-integrity finding from SKILL:74's "working tree's version metadata". A moving daily makes it more frequent.
5. Every decision has a one-line reversal and every cut has a trigger (V1 sections 1 and 7): the only variant where the next maintainer can see when to revisit.
6. Exact tag is evidence-backed: `git tag --list 'v6.1'` prints nothing, `git tag --list 'v6.1.0'` prints `v6.1.0` (run now); only the prose "else the tag whose name contains it" (SKILL:71) is the bug.

## Weaknesses identified in the others
1. V2 D3: "the existing carry-forward covers the overlap" is wrong as stated. AD:42 lets C carry forward only when the install surface is unchanged since the previous tag and cites the prior post-release transcript; with a changed surface C reruns. The conclusion (no edit) still stands because PB:97 makes package C one scenario.
2. V2 D4a deletes the pre-tag route. P3's Q1 is owner-flippable (as V1 and V3 cite from `release/design.md:272`; not re-read by me), and V2 itself says restoring costs three edits plus a new anchor rule. Zero edits is smaller than three.
3. V2 does not see A-003 (tag resolved from local tags only) and has no test that the manifest template stays valid JSON after 12 lines are hand-deleted (no test reads it: `tests/` hits only `tests/unit/test_cli_install.py:220-223`).
4. V3 D4a formalizes the untagged route with a `<version>@<sha7>` label, `tag: none` and a user-named commit standing in for `<tag>`. That is new machinery for the case P3's Q1 removes, and SKILL:91 would still say `git merge-base --is-ancestor <tag>`.
5. V3 D3 rejects a Wave 0 network read for C, yet D4b adds `git fetch origin tag` in Wave 0. Read-only `git ls-remote --tags origin <version>` (run now, prints `refs/tags/v6.1.0`) answers the same question without writing a ref.
6. V3 adds six tests, six acceptance checks and a report-header hash (C-006). The manifest template has `previous_tag` (manifest:8) but no `tag_commit`, so C-006 is a new field in practice; its T4 regex `\bA.E\b` is brittle.

## Concessions
1. S8 (C-001) is the weakest-traced edit: PB:97 already limits the package class to one fresh install plus entry point, S8 is idle until `record.sh` exists (V1 section 9), and it needs P3 to name the record location. Drop S8.
2. The line-neutral rule (S-002) is a weaker fix than my own ask that P3's page drop the "line 74" cite; that cite (`release-procedure.md:195`) is the only one in the docs. Drop the rule.
3. Retirement lines (C-008), `schema_version` bump (C-007), leading-`v` tolerance and renaming `<prev_tag>` to `<baseline_tag>` add edits no need requires; the one read-and-drop sentence that all three variants put in AD Step 5 already covers old manifests. Drop all four.
4. S4 (C-005) is optional and stays an owner question; its false finding is WARN only.
5. I missed A-003 and V3's T4 and T5 guards; both are worth taking.

## Shared assumptions
| Id | Verdict | Reason |
|---|---|---|
| A-001 | QUALIFY | Holds today, and the live read (SKILL:91, :348) is the right design. But it is owned by piece 1 (the GitHub default is not a role). Record it as a plan precondition with a trigger (default moves off daily, then the PR base must come from the daily role); no skill edit now. |
| A-002 | QUALIFY | Accept the loss: v6.0.0 skipped D and E by owner decision 6.6, P2 row H1 replaces them, and git history restores them. But the skill is installed in other repos, so put it to the owner as one explicit question in the plan rather than leave it implied. |
| A-003 | REJECT | SKILL:71 resolves with local `git tag --list`; the only tag fetch is in Wave 1 (SKILL:91). The release runs in another session, so the tag can be absent locally and the user is asked to confirm a "pre-tag run" for a tagged release. Fix in Wave 0 with a check against the remote tags. |
| A-004 | QUALIFY | First half verified now: no test reads `templates/post-release-manifest.json` (`tests/` hits only the install list at `tests/unit/test_cli_install.py:220-223`). Second half (no test compares routing-row text with fixture text) is not verified by me; the gate is running the named test files. Because nothing parses the template, add a small JSON-parse test. |

## Per-point verdicts
| Point | Preferred approach | Conf. | Reason |
|---|---|---|---|
| S-001 | V1 (per concern, ids) slightly | 55 | Ids let a reviewer trace each edit to a decision (brief rule 7); per-file rows suit the executor. Low stakes. |
| S-002 | V3 (no freeze rule; ask P3 to drop the line cite) | 65 | Only one cite exists (`release-procedure.md:195`) and P3's page is being rewritten; a freeze rule adds a constraint on every edit. |
| C-001 | V2/V3 (zero edit to C) | 75 | PB:97 already makes package C one fresh scenario; S8 depends on an unbuilt `record.sh` and a repo-specific record location. |
| C-002 | V1 (leave the route, no edit) | 60 | Zero edits beats three (V2) or eight plus a label rule (V3); P3's Q1 can flip. Trigger to formalize: owner says untagged promotions stay normal. |
| C-003 | V3 (resolve against the remote tag first), using read-only `ls-remote`; no leading-`v` tolerance | 80 | Fixes the A-003 hole; V1's `v` tolerance and V2's omission both lose. |
| C-004 | V2 core plus V1 `:95` fix | 65 | Keep `previous_tag` and `<prev_tag>` (no rename), redefine at SKILL:76, fix AD:14 (CHANGELOG range) and the "newest first" rule at :95. V3 skips AD:14. |
| C-005 | V2/V3 (no edit), owner may opt in | 55 | Real symptom (`release-procedure.md:195`) but WARN-only and not required by the brief. |
| C-006 | V1/V2 (not proposed) | 60 | The template has no `tag_commit`; this adds a field for a check the release result block already supports. |
| C-007 | V2 (keep schema 1) | 70 | Nothing reads the schema number; AD Step 5's drop sentence covers old manifests. |
| C-008 | V2/V3 (delete outright) | 70 | A retirement note sits beside live "five" wording and duplicates the Step 5 sentence. |
| C-009 | V3 trimmed (take T4 sweep test and T5 JSON parse, plus exact-tag and baseline pins) | 58 | The sweep is the likeliest silent defect; V1's four tests would not catch a leftover "five workstreams". Drop the six acceptance checks and C-006 test. |
| C-010 | V2/V3 asks (drop guides text and the "line 74" cite; re-copy plugin HOW-WE-WORK; land after P2 and P3) | 65 | V1's ask (b) existed only for S8; it goes with S8. |

