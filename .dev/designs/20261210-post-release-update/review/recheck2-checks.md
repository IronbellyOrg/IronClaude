# Check of the second re-check (mechanical, edited lines only)

Date: 2026-12-12. Scope: `design.md` and `summary.md` of this folder, compared with the commit before this re-check (1fb3fd70e). The owner asked for a mechanical diff check of the edited lines only, not a new independent review, so nobody other than the author read these edits as a reviewer. Every check below was run by the author; the commands are given so anyone can rerun them.

## 1. What changed, by count

`git diff --numstat HEAD` before the commit: `design.md` 116 added, 44 removed; `summary.md` 18 added, 12 removed. The E-rows E1 to E24 and tests T1 to T4 are untouched except for the three E-row remarks named in section 2 below.

## 2. Every removed line maps to an intended edit

The removed lines were listed with `git diff -U0 HEAD -- <file> | grep -E '^-'` (the bullet lines start with two dashes, so they need their own filter). Each one was replaced by a line that carries the same statement plus the new fact.

| File | Removed line (start) | Why it changed |
|---|---|---|
| design.md | front matter `tree:` | later tip named, `rechecked-2` added |
| design.md | E5 "Prevents" | PR 1258 manifest is now merged (`docs/testing/master-51f0c9a1/`) |
| design.md | E10 "Prevents" | the third manifest also carries the guide keys |
| design.md | E18 row | line numbers moved at the later tip (cite by text) |
| design.md | section 2.6, history folders | `master-51f0c9a1/` added |
| design.md | 4.2 order and landing | prep joins the landing peers; "builds last" |
| design.md | run line, `rg` allowed hits | prep joins the pull requests that land first |
| design.md | 4.3 first sentence and item 4 | named `/sc:release`; baseline wording with the merged manifest |
| design.md | 4.4 PS-1 question and its answer | `--frozen-head` has landed |
| design.md | section 5, first sentence of the routing text | four editors |
| design.md | section 6 intro, Q5 | Q6 added, Q5 reworded |
| design.md | section 7 heading, intro, rows 4, 7, 10, 14, 16 | final designs of pieces 2 and 3, packaging |
| design.md | section 7.1 heading, boundary paragraph, overlap paragraph, table (14 rows) and the three piece bullets | prep as a fourth editor, five new rows, final text |
| design.md | section 10 bullets (3) | stale statements corrected |
| summary.md | intro, section 1, step 1, "Stays untouched", assumed answer 5, section 6 bullets (4), section 7 (2 lines), section 8 | same facts as above in plain English |

No other line of either file was removed.

## 3. Style and role words (added lines only)

| Check | Command | Result |
|---|---|---|
| No em dash, en dash or arrow character | `grep -nP '\x{2014}\|\x{2013}\|\x{2192}'` on design.md, summary.md, this file and progress.md | none |
| The retired role name "daily" and the key form `roles.` | `rg -n -i '\bdaily\b\|roles\.'` on design.md and summary.md | none |
| The word "remote" | `rg -n -i remote` | every hit is `git ls-remote`, "mock-remote", or the generic nouns "needs a remote" and "remote branches"; no hit is a role |
| Real branch names in added lines | `rg -w 'integration\|master\|main'` over the added lines | only the history folder name `master-51f0c9a1` (a path). One `origin/integration` in section 4.5 was replaced by the commit id 1b5ece8be |

## 4. Facts added in this re-check, re-run on the tree or the final commits

| Claim | Command (read-only) | Result |
|---|---|---|
| Skill folder, command, S13 fixture, the post-release test, the parity test and the page test did not change between 8ba750f63 and the later tip | `git diff --stat 8ba750f63 1b5ece8be -- <those paths>` | no output |
| Install snapshot lines for the two guide templates are at L223 to 224 | `git show 1b5ece8be:tests/unit/test_cli_install.py \| rg -n 'test-guide'` | L223, L224 |
| The two audit rows keyed on SKILL L91 and L349 | `git show 1b5ece8be:tests/skills/test_worker_contract.py \| rg -n 'post-release'` | rows at L3406 and L3414, text at L3408 and L3419 |
| Commands page lines | `git show 1b5ece8be:docs/user-guide/commands.md \| rg -n 'release gate tags\|human-run e2e test guides\|test guides go'` | L507, L520 |
| HOW-WE-WORK rows 237 and 353 unchanged and all six S13 phrases present | `git diff 8ba750f63 1b5ece8be -- src/superclaude/core/HOW-WE-WORK.md`; `sed -n 353p` with `rg -o` for the six phrases | the diff touches other rows only; 6 of 6 phrases |
| Release page Step 6 still has the stale text | `git show 1b5ece8be:docs/developer-guide/release-procedure.md \| rg -n 'human-run test guides\|line 74'` | L195, L201 |
| PR 1258 run is merged and its manifest has no tag | `git show 1b5ece8be:docs/testing/master-51f0c9a1/post-release-manifest.json \| jq -c '{version,tag,tag_commit,previous_tag,previous_version,keys:(.workstreams\|keys)}'` | `tag` null, `tag_commit` null, `previous_tag` v6.1.0, `previous_version` v6.0.0, keys A to E; the folder also holds `user/` and `sysop/` guide files |
| Identity file and staging parity script exist; release scripts do not | `git cat-file -e 1b5ece8be:<path>` for 9 paths | `.github/branch-roles.conf` and `scripts/staging_parity.py` exist; `scripts/release.sh`, `record.sh`, `release_prep.py`, the three command files and `docs/testing/release/README.md` are absent |
| `--frozen-head` landed | `git grep -c -- '--frozen-head' 1b5ece8be -- src/superclaude/commands/pr-submit.md src/superclaude/pr_submit/fsm.py` | 5 and 4 matches |
| Exact tag lookup on annotated tags prints one line, no peeled line | `git ls-remote --tags origin refs/tags/v6.0.0 refs/tags/v6.1.0` | one line each |
| Wave 0 has two WARN bullets | `rg -n '^- \*\*WARN\*\*'` on SKILL.md | L74 and L75 |
| Final commits are on their remote branches | `git branch -r --contains <sha>` | 7130e21d2 on `origin/clayphi/release-testing-skill`; 1e492a085 on `origin/clayphi/release-skill`; e53994de3 on `origin/clayphi/release-packaging` |
| Piece 2's shared-file paragraph is in its section 12, and it cites this design's section 7.1 | `grep -n '^## '` and `grep -n 'shared-file conflict'` on the extracted design | section 12 spans L360 to 381; the paragraph is L369 |
| Piece 3 names this piece as an editor and puts the order sentence in its lifecycle row | `rg 'fourth editor'` on the extracted design | yes (section 14, registration) |
| The 12 files of piece 2's section 10 item 3 | counted by hand from its text | 12; four short of 16 (golden-rule reference, commands page, changelog, new tests) |
| Prep writes `## [X.Y.Z] - YYYY-MM-DD`, which E9's wording matches | `rg` in piece 3's `prep-facts.md` and the packaging design | yes |
| The numbers other designs cite (E2, row 13, section 7.1) are unchanged | `rg -n '^\| E2 \|\|^\*\*E2\.\|^\| 13 \|\|^### 7\.1'` on design.md | present under the same numbers |

## 5. Not checked

- No independent reader reviewed these edits (the owner asked for the mechanical check). The first re-check had one, and its report is `review-recheck.md`.
- Piece 2's `design.md` in its own worktree was read from the commit 7130e21d2, because that worktree now sits on a build branch at the later tip.
- The prep issue has no number; nothing here cites one.
- Nothing was built or run: no test of this design exists yet.
