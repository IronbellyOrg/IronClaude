# Round 1: Variant 2 Advocate (sonnet:analyzer)

## Position
Variant 2 is the best-evidenced design and the safest on the existing tests: it proves the root cause from git, changes zero lines of `scripts/release_prep.py`, keeps the Waves test green, and gives the sync an explicit anchor. It is not the smallest everywhere, so the merged design should take V2 as the base and add V1's explicit `--output` and `anchor_commit` field name, an unconditional restore of the five paths, and V3's one-line rule for a rerun after the docs commit exists.

## Steelman of Variant 1
V1's strongest case is interface size. It adds no flag: the sync anchors to the tag if one exists, else to `HEAD`, so the command keeps `<version>` and `--output` only. It keeps workstream C's existing fresh-install smoke, so there is no new `--install` flag and no new `c_e2e_result` value. It declares both `DOCS_SYNC` and `PR_OPEN` in one table, which matches the seed rule of no fixed skill names. It passes `--output docs/testing/vX.Y.Z/` explicitly, which closes a real hole: the skill's default can fall back to `.dev/releases/current/<version>/` (post-release `SKILL.md:219`), a path the docs stage line excludes. It also reads the eval correctly: PRC2 greps only the opening markers `<!-- SC:POST-RELEASE:RUN` and `:RESULT` (`post_release_command_contract.yaml:89`), so the full header blocks can move to a ref. V1 and V2 agree on the rest: no script change, `_dirty` untouched (`release_prep.py:350-357`), a second commit in the same prep pull request.

## Steelman of Variant 3
V3 treats the nested run as an operations problem. A chat message saying "success" must not admit prep, so it saves a manifest with hashes and lets the script check it. It has the only retry table (interrupted docs, docs commit with no pull request, force push, `integration` moving), and a re-anchor rule when workstream C fixes an install script, which honors the playbook's "a change you didn't re-run to green is not done" (`refs/workstream-playbook.md:102`). It also spots a true conflict the others pass over: the skill says it is "invoked ONLY by" its command (`SKILL.md:30,37`). Its install proof is real, not deferred.

## Key strengths claimed
1. Root cause from data (V2 §1, point U-001). I re-ran it: `v6.0.0` is `3f3b34a26`, `git merge-base --is-ancestor v6.0.0 bc3d796aa` exits 1, and `git tag --contains bc3d796aa` lists `v6.1.0`. The cause is the tag-only anchor at post-release `SKILL.md:57,71,89`, not habit.
2. Zero script change with a leg-by-leg reason (V2 §5). The eight legs sit at `release_prep.py:586-595`, `test_check.py:90-91` pins them, and `test_script_rules.py:115` pins the script's imports. V2 touches none of these.
3. The Waves test stays green unchanged (V2 §4). `test_release_prep_protocol.py:90-95` wants exactly `{"/sc:pr-submit"}` backticked in Waves; `DOCS_SYNC` is named by parameter and its default lives outside Waves. The first-`git add` pins at `:80-82` and check-before-commit at `:72-77` also hold, since V2 adds lines after line 26 of the prep skill.
4. Landing options B to D are rejected with lines (V2 §8). Option C races the rule "Anything that merges later goes under the next `## [Unreleased]`" (`release-procedure.md:104`) and the release PR opening after prep merges (`:75`); option D hits `head_moved` (`run.md:70`). The readiness check reads only version places, tag and `[Unreleased]` (`promote.sh:205-246`), none of which the docs commit touches.
5. Standalone behavior is unchanged by default (V2 §6). With no `--anchor`, the tag lookup and the pinned strings at `test_post_release_base_branch.py:123-137` (including "No tag `<version>` found locally or on origin", `:132`) all stay. V3 changes the default to `HEAD`.
6. It names the reversal of #1270 as risk R1 and keeps the "pre-tag" and "whose name contains it" absence checks (`:136-137`).
7. Step 6 loses the false `SKILL.md` "line 74" citation (`release-procedure.md:195`; the warning is line 72) and the stale "human-run test guides" (`:201`), and no after-tag docs pull request is left to ship a release late.

## Weaknesses identified in Variant 1
- The after-tag run (V1 §7) is a docs pull request after the tag whose own text admits it "ships with the next release". That is issue 1374's bug in a smaller size, plus a Step 6 branch even when "nothing changed" ("open the PR anyway"). It is optional, so it is also dead weight under a "minimal" brief.
- Implicit tag-else-`HEAD` (V1 §2) means a standalone run on the wrong branch silently becomes an untagged run. V1 needs a new STOP to catch that (§6), and it deletes the sentence at `SKILL.md:71` that `test_post_release_base_branch.py:132` pins, so it rewrites that test.
- Moving `/sc:pr-submit` into `PR_OPEN` edits prep lines 16 and 27 and flips the assertion at `test_release_prep_protocol.py:91` to `set()`. The issue asks to nest post-release, not to re-plumb pr-submit.
- The second `check` is V1's only guard on the five paths. The `notes` leg only looks for template tokens (`release_prep.py:575-583`), so reworded notes pass (A-004).
- Its manifest rule needs a "same-version untagged ranks below tagged" tie-break (§6) that exists only because of the after-tag run.

## Weaknesses identified in Variant 3
- It breaks the seed's own limits (`seed-brief.md:31-32`: minimal, prep a thin command around a read-only script). It adds two check modes, a ninth leg, two success words, three refusal tokens, a `base_commit=` field and hashing. Pins that must change: the word set and `SHAPE` regex (`test_script_rules.py:13-27`, no `base_commit=`), the import whitelist (`:115`, no `hashlib`), and the eight-leg pin (`test_check.py:90-91`). V3 §10 lists these edits, so it widens a read-only safety pin to fit itself.
- Its `_dirty` rewrite (`release_prep.py:306-318`) lets a manifest written by the sync decide which paths count as clean. The check then trusts the thing it should check.
- Calling `sc:post-release-protocol` directly means editing the command-only trigger (`SKILL.md:30,37`); calling the command, as V1 and V2 do, needs no such edit. Defaulting `--commit` to `HEAD` also changes standalone behavior for every old-release run.
- Requiring a fresh green install inside prep cannot be done before commit: `e2e-install.sh` resolves only commits (`:70`). V3's answer is commit, re-anchor, rerun, so a normal prep needs three commits.
- Citation density is low (S-005); most decisions are INFERRED with no line.

## Concessions
- V2 does not pass `--output`. The default can land in `.dev/releases/current/<version>/` (`SKILL.md:219`) and the skill may ask the user (`:221`); V1's explicit `--output docs/testing/vX.Y.Z/` is right and V2 should add it to `DOCS_SYNC_ARGS`.
- V2's `git restore` runs only on `CHECK_FAILED` (V2 §4). A reworded release note passes the legs, so the restore must be unconditional.
- V2 adds three flags, a `deferred` value in the return contract (`SKILL.md:269,291`), and `E-SYNC`. V1's keep-C's-smoke route adds none of the first two, so on C (C-012, X-002) V1 is the smaller change. The prep return contract (`SKILL.md:32`) names only Wave 0 and `E-CHECK` stops; `E-SYNC` needs a clause there (V1's `E-DOCS` too).
- V2 over-reads PRC2: only the opening markers must stay in the skill (`yaml:89`), so the 24-line RUN and RESULT skeletons can move.
- V2 names the field `anchor`; the one earlier untagged manifest already uses `anchor_commit` (`docs/testing/master-51f0c9a1/post-release-manifest.json`), so V1's name is better.
- V2 has no rerun rule. Wave 2 skips finished page items (`SKILL.md:23`, `already_final`) but would run the sync again over an existing docs commit; V3's retry table is right on this.
- V2 §6 says `docs/testing/` holds only three folders. There is also `release/` (it holds `e2e-install.sh`), but the glob shows only three manifests, so the baseline claim stands.
- V2 reverses a one-day-old decision (#1270); the owner's reason is not in the repo.

## Shared-assumption responses
- **A-001: QUALIFY.** Prep bans asking the owner (prep `SKILL.md:60`); post-release can ask about the output directory (`SKILL.md:221`), about commits and pull requests (`:347`), and stops on partial tag names (`:69`). With `--anchor` the tag lookup at `:69` is skipped, the sync never commits (`:336`) and `--install defer` runs no install. It holds only if `--output docs/testing/vX.Y.Z/` is also passed.
- **A-002: QUALIFY.** The Skill tool reads the installed copy first and the project `.claude/` copy second, and `.claude/` is git-ignored sync output (project `CLAUDE.md`, Component Sync). A machine with the old copy still holds the STOP at `SKILL.md:71`. It holds if the new post-release is installed before prep is, and if prep treats a missing `status` as `failed` (`E-SYNC`).
- **A-003: QUALIFY.** Prep allows `Read, Write, Edit, Bash, Skill` (`SKILL.md:4`, pinned by `test_release_prep_protocol.py:41`); post-release allows `Task` (`SKILL.md:4`). I did not verify whether a nested skill's tools replace the caller's. If fan-out is unavailable, `SKILL.md:304` falls back to a direct scan "note the reduced rigor", which is acceptable only if prep prints that note.
- **A-004: REJECT.** The `notes` leg only looks for template tokens (`release_prep.py:575-583`), so reworded notes or entries pass. V2's `--protect` is a request to the sync, and `git restore` after a failed check does not run when the check passes. Make the restore unconditional before staging.

## Per-point verdicts
| ID | Superior | One-line evidence |
|---|---|---|
| S-001 | HYBRID V1+V2 | Both tag every claim; V3 tags per paragraph |
| S-002 | V2 | Titles name the risk and root-cause content |
| S-003 | V2 | H3 splits the long evidence sections |
| S-004 | V2 | Git proof and four tested hypotheses (bc3d796aa not under v6.0.0) |
| S-005 | HYBRID V1+V2 | Both cite lines per decision; V3 mostly does not |
| S-006 | HYBRID V1+V2 | V1's 15 flip rows plus V2's risks R1-R7 |
| C-001 | V2 | Explicit `--anchor` keeps standalone default and `SKILL.md:71` pins |
| C-002 | HYBRID V1+V2 | Skip in nested run (`not_from_development`, `release_prep.py:358-363`); V2 check for standalone `--anchor` |
| C-003 | V1 | STOP beats WARN when a version is named; prep's `version_files` leg guards nested case |
| C-004 | V2 | Parameter table in prep skill, Waves test untouched |
| C-005 | HYBRID V1+V2 | V2 `--anchor` and `--protect`; V1 `--output` (`SKILL.md:219`) |
| C-006 | V2 | `--protect` plus check plus restore (make restore unconditional) |
| C-007 | V2 | Options B-D rejected with lines (`release-procedure.md:75,104`) |
| C-008 | V2 | Names the stage-line risk R6; `-A` and `--all` are the same size |
| C-009 | V2 | `promote.sh:205-246` reads only version, tag, `[Unreleased]`; no edit |
| C-010 | HYBRID V1+V2 | Both leave `_dirty` (`:350-357`) alone |
| C-011 | HYBRID V1+V2 | Zero script lines; V3 breaks `test_script_rules.py:13-27,115` |
| C-012 | V1 | Keeps C's smoke; no flag, no new enum value |
| C-013 | V2 | Nothing required after the tag; V1's run reintroduces late docs |
| C-014 | HYBRID V1+V2 | V1's RUN/RESULT relocation (`yaml:89`), V2's per-block table |
| C-015 | HYBRID V1+V2 | Both give lines; V3 gives none |
| C-016 | V2 | Names the #1270 reversal as R1 and keeps pinned strings |
| C-017 | V2 | Drops the stale "line 74" and "guides" text; lands before 1269 |
| C-018 | HYBRID V1+V2 | Same fold into item 6; "item 9" refs at `:25,73,184` hold |
| C-019 | V2 | Version-number rule with tag, anchor fallback; needs no tie-break |
| C-020 | HYBRID V1+V2 | V1's `anchor_commit` (manifest line 7), V2's `previous_anchor` |
| C-021 | V2 | Repair path and default engine, nothing after the tag |
| C-022 | HYBRID V1+V2 | Only `failed` stops; honest gaps proceed |
| C-023 | HYBRID V2+V3 | V2 refusal plus V3's rule: skip the sync if the docs commit exists |
| C-024 | V1 | 72-line prep skill against V2's 76 |
| C-025 | HYBRID V1+V2 | Call the command; V3 must edit `SKILL.md:30,37` |
| X-001 | HYBRID V1+V2 | `test_check.py:90-91` and script-rule pins hold |
| X-002 | V1 | C keeps its own smoke; release testing keeps `e2e-install.sh` |
| X-003 | V2 | Keeps the `:132` string for the no-`--anchor` route |
| X-004 | V2 | With no after-tag run, `next: none` plus repair sentence fits |
| X-005 | V2 | Waves assertion at `test_release_prep_protocol.py:90-95` stays green |
| X-006 | V1 | STOP when a named version disagrees (concede V2's WARN) |
| X-007 | HYBRID V1+V2 | V3 conflicts with `seed-brief.md:31-32`; V1 and V2 list cuts |
| A-001 | HYBRID V1+V2 | V1's `--output`, V2's no-commit and install defer |
| A-002 | NONE | No variant covers a stale installed copy; add "missing status is failed" |
| A-003 | NONE | No variant says whether prep's tools (`SKILL.md:4`) reach `Task` |
| A-004 | V2 | `--protect` and restore beat check-only (V1) or reword-allowed (V3), once unconditional |
