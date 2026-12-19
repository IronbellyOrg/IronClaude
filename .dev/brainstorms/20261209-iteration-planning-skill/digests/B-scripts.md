# B-scripts digest: scripts of Iteration 3 (20261124) and Iteration 4 (20261127)

Status: COMPLETE (all 7 sections filled; read-only research, no script was executed, no source file changed). Evidence: reads of the scripts and PROCESS.md files, `diff`/`cmp` between runs, `grep` for line numbers. Anything I did not see is marked UNVERIFIED.

Sources:
- I3 = /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261124/scripts/ (29 scripts, 1669 lines)
- I4 = /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/scripts/ (about 56 scripts, 4199 lines)
- Citations are `script:line`. Anything not seen is marked UNVERIFIED.

## 1. Script inventory

Legend.
- Run: I3 = Iteration 3 run (20261124), I4 = Iteration 4 run (20261127). "I3=I4" means the two files differ only in the `R=` run-folder line (checked with diff).
- Lang: every `.sh` is bash with embedded awk and jq (perl once: normalize-cards.sh:11). `.py` are python3.
- Kind: M = mechanical (same input, same output). J = judgment-adjacent (builds prompts for agent workers, encodes owner rulings, or writes judgment text).
- GH: what the script touches on GitHub. "none" = no `gh` call. R = read only. W = write.
- Idem: whether a re-run is safe or resumable.
- Test: whether I saw an own check or negative test. No script has a committed test file: `find -iname '*test*'` in both run folders found only `snapshots/neg-test-epic-files/` in I3. Negative tests are mentioned only in I3 PROCESS.md (see check-* rows).
- Every script hard-codes its run folder: `R=/home/coder/workspaces/IronFlow/.dev/research/release-planning-<date>` then `cd "$R"` (for example pull.sh:9, prepare.sh:10). Each run copied the scripts and edited that one line (I4 PROCESS.md:20).
- Shared temp files with fixed names are used by many scripts: `/tmp/cardfacts.tsv`, `/tmp/cur-open.txt`, `/tmp/bucketrows.tsv`, `/tmp/xl-*.tsv`, `/tmp/s4-*.tsv`, `/tmp/mi-*.tsv`. Two runs at once would collide. tiers.sh:12, bucket-rows.sh:13 and rec-fragments.sh:9 get `/tmp/cardfacts.tsv` only as a side effect of running `check-buckets.sh` (check-buckets.sh:19 writes it). cardfacts.sh:2-8 is a standalone copy of that same awk.

### 1a. Pull and snapshot

| Script | Run | Purpose | Inputs | Outputs | Kind | GH | Idem | Test |
|---|---|---|---|---|---|---|---|---|
| pull.sh | I4 only | Snapshot all open issues of 11 repositories into one list, one KEY per issue (offset + number), plus org issue fields and board items (pull.sh:1-7) | repo-and-offset list inline (pull.sh:14-24) | open-issues-raw.json, key-map.tsv, field-values-raw.json, board-items-raw.json, PULL-TIME.txt, snapshots/open-issues-raw-<stamp>.json (pull.sh:25-48) | M | R: `gh issue list` (33), `gh api graphql --paginate` for org issue fields (42), `gh project item-list 2` (47) | Re-run overwrites everything (truncates at 26-28). A repo that fails is only echoed and skipped (33), so a repo can silently drop out. Drops IronClaude issues in milestone rel-7.0.0 (34-36). | none |
| (I3 pull) | I3 | No pull script in I3 scripts/. I3 PROCESS.md:55 says it pulled twice by hand and recorded the time. I3 had one repo, so no key-map. | | | | | | |
| refresh-snapshot-6dec.sh | I4 only | Partial refresh: remove closed issues, add new open ones to the raw snapshot, key-map and field values, without dropping the 24 carried-over rel-7.0.0 issues (refresh-snapshot-6dec.sh:1-6) | /tmp/live-open.tsv from `/tmp/newcheck.sh` (header line 7); plan/excluded.tsv, key-map-excluded.tsv (line 20) | updated open-issues-raw.json, key-map.tsv, field-values-raw.json, snapshots/refresh-6dec/, snapshots/manifest-before-refresh.tsv (13-16, 52-53) | M | R: `gh issue view` (37), `gh api graphql` (48) | Not reproducible: it needs `/tmp/newcheck.sh` and `/tmp/live-open.tsv`; `ls /tmp/newcheck.sh` fails now, so the producer of its input is lost. | none |
| live-check.sh | I3=I4 | Check a list of issues against GitHub now: closed, edited since snapshot, opened since snapshot; exit 1 when any listed issue is closed (live-check.sh:1-9) | list file of issue numbers, PULL-TIME.txt, open-issues-raw.json | plan/live-check-<time>.md or the given out file; /tmp/live-all.json | M | R: `gh issue list --repo IronbellyOrg/IronClaude --state all --limit 1000` (16). IronClaude only: not made multi-repo in I4. | yes (read only) | none |
| ongoing-check.py | I4 only | Find stories already picked up by ongoing work: live state, assignees, closing PRs, open or recently merged PRs naming the issue, local worktree `issue-<n>` (ongoing-check.py:1-8) | stories-ordered.tsv (rows whose last column starts "In Iteration 4"); args `<run dir> <merged-since date>` | plan/ongoing-work-<stamp>.tsv (66-69), one summary line | M | R: `gh pr list` open and merged (43-46), `gh issue view` per story (53); the gh() helper retries 3 times | yes | one assert on row shape (71) |

### 1b. Prepare: inputs, batches, card stubs, worker prompts

| Script | Run | Purpose | Inputs | Outputs | Kind | GH | Idem | Test |
|---|---|---|---|---|---|---|---|---|
| prepare.sh | I3 -> I4 changed | Per-issue input files, manifest with batches (max 14 per batch: BATCH_MAX, prepare.sh:13), card stubs from template, batch manifests, filled worker prompts (prepare.sh:2-5). `REFRESH=1` keeps old batches and adds new ones (48-62) | open-issues-raw.json, field-values-raw.json, board-items-raw.json, templates/CARD-FILE-TEMPLATE.md, WORKER-PROMPT-TEMPLATE.md, and a subject-grouping file `ISSUES-BY-SUBJECT.md` of another research run (SUBJ, prepare.sh:11) | groups.tsv, fields.tsv, board.tsv, manifest-base.tsv, manifest.tsv, inputs/<key>.md, batches/batch-NN.md, cards/batch-NN-cards.md stubs, prompts/card-batch-NN.md | J (builds prompts; heuristic grouping by title words at 32) | none | Yes: skips a card file that is filled or started (83-84). REFRESH needs snapshots/manifest-before-refresh.tsv (49) | prints counts: inputs, placeholders vs 18 x N, unresolved `@@` (136-139) |
| card-set.sh | I3=I4 | Correct ONE judgment field of ONE card and log old, new and why (card-set.sh:1-4) | issue, field name, new value, why | edits cards/batch-*-cards.md in place; cards/corrections.md; copy in snapshots/before-corrections/ | J | none | yes | none |
| cardfacts.sh | I4 only | Dump card facts per issue: priority, kind, size, architecture, fit, hard deps | cards/batch-*-cards.md | /tmp/cardfacts.tsv (cardfacts.sh:8) | M | none | yes | none |
| normalize-cards.sh | I4 only | Write bare keys as `#KEY` in four dependency and overlap fields; logs changed cards (normalize-cards.sh:1-6) | card files as args | cards edited in place (perl -i, line 11), logs/normalize.log | M | none | yes | none |
| prepare-recheck.sh | I3=I4 | Change-log stub and worker prompt for re-checking existing issues edited after the first snapshot (prepare-recheck.sh:1-2) | issue numbers as args, snapshots/PULL-TIME-1.txt, open-issues-raw.json | cards/refresh-changes.md, a prompt | J | none | creates the log only if missing (prepare-recheck.sh:12) | none |

### 1c. Card checks

| Script | Run | Purpose | Inputs | Outputs | Kind | GH | Idem | Test |
|---|---|---|---|---|---|---|---|---|
| check-cards.sh | I3 -> I4 changed | Mechanical check of card files: 18 required fields filled, enumerated values (review-check, kind, still-relevant, size, architecture, priority, fit), evidence required for stale/hold/close-candidate, fit vs dependency consistency, every `#N` is a known number, overlap entry form (check-cards.sh:32-52) | cards/batch-*-cards.md, manifest.tsv, known.txt | one line per violation, exit 1; builds known.txt if missing (11-15) | M | R only when known.txt is missing: `gh issue list` and `gh pr list --state all --limit 3000` (12-13) | yes | I3 PROCESS.md:53: negative test on a stub and a synthetic fill was run; not kept as a file |
| check-decisions.sh | I3=I4 | Check plan/DECISIONS.md against the cards: each needs-decision issue on one "unlocks" line, tier-3 needs-dependency issues on an "also frees" line (check-decisions.sh:1-4) | plan/DECISIONS.md, plan/TIERS.tsv | violation lines | M | none | yes | none. Not used in I4 (decisions step skipped, I4 PROCESS.md:31). |

### 1d. Overlap and cross-issue analysis (xlink)

| Script | Run | Purpose | Inputs | Outputs | Kind | GH | Idem | Test |
|---|---|---|---|---|---|---|---|---|
| check-overlap.sh | I3 -> I4 changed | Three modes. `pairs` builds overlap/pairs.tsv (card-declared pairs, 3+ shared title words in one group, body links), report stubs and prompts. `merge` joins 4 chunk reports. `report` validates the merged report (check-overlap.sh:1-4, usage line at the end) | cards, open-issues-raw.json, templates/OVERLAP-REPORT-TEMPLATE.md; git `origin/master` of `/home/coder/workspaces/IronClaude` (line 18) | overlap/pairs.tsv, overlap/OVERLAP-REPORT-1..4.md, OVERLAP-REPORT.md, prompts | M (report), J (prompts) | none | I4 added a guard: `pairs` and `merge` refuse when OVERLAP-REPORT.md exists unless OVERLAP_FORCE=1 (I4 check-overlap.sh:12-16) | `report` mode is the check; I3 PROCESS.md:86 says it was changed to fail on missing headings |
| repair-overlap-headings.sh | I3=I4 (identical, whole file) | Restore `## Pair #A and #B` headings an overlap worker deleted, from the block's own Titles line; keeps `.orig` (repair-overlap-headings.sh:1-4) | one overlap report file | edited report + .orig | M | none | yes | none |
| xlink-pairs.sh | I4 only | Candidate pairs across ALL buckets and repositories from shared paths (3 points each), identifiers (2), title words (1), explicit reference (5); THRESH default 6 (xlink-pairs.sh:3-9, 11) | inputs/<key>.md, key-map.tsv, plan/BUCKETS.md, overlap/pairs.tsv | overlap/xpairs.tsv (a, b, score, known/new, buckets, tokens) | M | none | yes | none |
| prepare-xlink.sh | I4 only | Slices of whole buckets up to MAX=24 issues (env MAX), a report stub per slice (one ISSUE block per issue, a PAIR block per candidate pair), a filled worker prompt per slice (prepare-xlink.sh:1-4) | plan/BUCKETS.md, overlap/xpairs.tsv, key-map.tsv, templates/XLINK-PROMPT-TEMPLATE.md | xlink/slices.tsv, xlink/XLINK-NN.md stubs, prompts/xlink-NN.md | J | none | refuses to overwrite a started report (header line 4) | none |
| prepare-xlink-new.sh | I4 only | Same for issues added at a refresh: only new issues get ISSUE blocks, only pairs with a new issue get PAIR blocks (prepare-xlink-new.sh:1-6) | HAND file xlink/slices-new.tsv (key, slice, bucket) | rows appended to xlink/slices.tsv, xlink/XLINK-<slice>.md, prompts | J | none | refuses to overwrite a started report | none |
| check-xlink.sh | I4 only | Mechanical check of xlink/XLINK-NN.md: no placeholder, each issue block once, link type in an allowed list (needs, blocks, merge-scope, settle-together, conflicts, duplicate, related, none), adjustments only in the three exact forms `add-dependency`, `add-overlap`, `same-owner`, named keys exist (check-xlink.sh:1-4 and body) | xlink/*.md, slices.tsv, key-map.tsv, key-map-excluded.tsv, snapshots/key-map-first.tsv | violation lines, exit 1 | M | none | yes | none |
| apply-xlink.sh | I4 only | Apply checked adjustments to PLAN FILES (nothing goes to GitHub): dependency lines into plan/DEPENDENCIES.md and the card's Hard-depends-on (through card-set.sh); overlap pair blocks into overlap/OVERLAP-REPORT.md and pairs.tsv; same-owner list; decision context into plan/work-map/questions.tsv and connected.tsv (apply-xlink.sh:1-9) | xlink/XLINK-[0-9]*.md, key-map.tsv, plan/SPLIT-ALL.tsv, plan/DEPENDENCIES.md, scripts/connected-rows.awk | plan/DEPENDENCIES.md, overlap/OVERLAP-REPORT.md, overlap/pairs.tsv, plan/xlink-adjustments.tsv, plan/xlink-same-owner.tsv, plan/work-map/questions.tsv, connected.tsv | M | none | "Safe to re-run" (line 8); `--dry-run` (13). check-workmap.py check 12 runs it twice and compares hashes (check-workmap.py:294-296). It overwrites questions.tsv, so it must run after mapinputs.sh. | check-workmap.py check 12 |
| connected-rows.awk | I4 only | Turn the "Must take into account" field into one row per referenced issue; handles `#KEY:`, `Iteration 3 #KEY:`, key lists; skips `PR #12`; "Coder #12" gets its offset (connected-rows.awk:1-15) | tab file: issue, decisions, must-take-into-account, handling | rows: issue, referenced key, text | M | none | yes | I4 PROCESS.md:54, 59: mentions counted against rows (995, then 1219, 0 missing) |

### 1e. Buckets, dependencies, tiers

| Script | Run | Purpose | Inputs | Outputs | Kind | GH | Idem | Test |
|---|---|---|---|---|---|---|---|---|
| check-buckets.sh | I3=I4 | Check plan/BUCKETS.md and plan/DEPENDENCIES.md against the cards: each open issue in exactly one bucket, row fields equal the card, order inside a bucket (priority, kind, size), every card hard dependency present as `- #A needs #B`, no cycle; umbrella and self edges exempt (check-buckets.sh:1-3 and body) | cards, BUCKETS.md, DEPENDENCIES.md, parents.tsv | violation lines; side effects /tmp/cardfacts.tsv, /tmp/bucketrows.tsv | M | none | yes | I3 PROCESS.md:95: negative test (remove two lines of a chain) caught |
| bucket-rows.sh | I3=I4 | Rewrite BUCKETS.md table rows from the cards: drop closed, add issues of plan/bucket-additions.tsv, copy fields from the card, sort by rule 3.9.4 (bucket-rows.sh:1-8) | cards, manifest.tsv, plan/BUCKETS.md, plan/bucket-additions.tsv (HAND) | plan/BUCKETS.md; backup snapshots/before-refresh/plan/BUCKETS.before-rows.md | M | none | "Safe to run again" (line 8) | check-buckets.sh |
| deps-sync.sh | I3=I4 | Add to plan/DEPENDENCIES.md every hard edge a card names and the file lacks, under heading "Added at refresh (from the cards)" (deps-sync.sh:1-5) | check-buckets.sh output | lines appended to DEPENDENCIES.md | M | none | safe to repeat; but in I4 its heading sat after the Notes section and made apply-xlink.sh append after Notes on every run; fixed by hand (I4 PROCESS.md:70) | check-buckets.sh |
| tiers.sh | I3=I4 | Tiers from cards: 1 = fit ready; 2 = needs-dependency with every open dependency in tier 1 or 2; 3 = needs-decision; 4 = hold, too-large, close-candidate, stale (tiers.sh:1-9) | /tmp/cardfacts.tsv (via check-buckets.sh), manifest.tsv, parents.tsv, plan/dependency-overrides.tsv (HAND) | plan/TIERS.tsv (issue, fit, tier, size, priority, kind, arch, unmet deps, title) | M | none | yes | none. I4 PROCESS.md:75 (M3): line 20 puts every ready story in tier 1 whatever it depends on; known gap |

### 1f. Selection, split, assignment

| Script | Run | Purpose | Inputs | Outputs | Kind | GH | Idem | Test |
|---|---|---|---|---|---|---|---|---|
| expand.sh | I3 -> I4 changed | Build the iteration set from tiers: wave base (tier 1), D (tier 2), A / B / F (tier 3 by decision or dependency), Q (small issues with an open question), umbrella removal, fixpoint on hard dependencies, B2 labelling (expand.sh:1-18). Mode arg S, A or AB (13) | plan/DECISIONS.md, plan/TIERS.tsv, parents.tsv, plan/min50/not-now.tsv (HAND), plan/min50/prev-inset-6dec.txt (HAND), plan/umbrella-exempt.tsv (HAND) | plan/min50/issue-decision.tsv, plan/min50/EXPANDED-<mode>.tsv | M | none | yes | none; prints in/out counts (line 82) |
| expand-report.sh | I3=I4 | Write plan/min50/EXPANDED-PROPOSAL.md, the owner-facing proposal; refuses if a listed issue is closed (calls live-check.sh, line 17) | EXPANDED-S.tsv, SPLIT-S.tsv, BUCKETS.md, plan/fragments/decisions.md, plan/min50/theme-owner.tsv | EXPANDED-PROPOSAL.md | J | R via live-check.sh | rebuilds | none. Not used in I4: plan/min50 has no EXPANDED-PROPOSAL.md (directory listing). |
| split.sh | I3=I4 | Propose who takes each issue for Ryan, Clay, Leandro (targets 3/8, 3/8, 1/4). Rules: 0 ccsession to Clay, 1 already assigned, 2 author, 3 bucket default, 4 balance (split.sh:1-11) | TIERS.tsv, BUCKETS.md, open-issues-raw.json; env SETFILE, OUT, THEME | plan/SPLIT.tsv | J (owner rules in code; default bucket owners at split.sh:24-26) | none | yes | none. Replaced by split4.sh in I4, but rec-build.sh:9 and expand-report.sh:14 still call it. |
| split4.sh | I4 only | Split ALL issues among Ryan, Clay, William and "Other". Rules: 0 ccsession to Clay, IronOps / Ironeye / InfraDocs to Ryan, held by an outsider stays; O override; 1 assigned stays; T theme owner; W William's light-work quota WILLIAM_SHARE default 0.10 (split4.sh:1-18) | TIERS.tsv, BUCKETS.md, theme-owner.tsv, EXPANDED-S.tsv, open-issues-raw.json, person-overrides.tsv, in-set-additions.tsv, excluded.tsv, william-not.tsv, DEPENDENCIES.md, OVERLAP-REPORT.md, cards | plan/SPLIT-ALL.tsv (issue, in-iteration Y/N, person, rule, bucket, size, tier, title) | J (owner rulings, people and repo access are in the code) | none | yes; env WILLIAM_SHARE (I4 PROCESS.md:60: run once with 0) | none of its own; check-workmap.py checks 10, 16, 19, 20 test its result |

### 1g. Work map, epic and story files, overview

| Script | Run | Purpose | Inputs | Outputs | Kind | GH | Idem | Test |
|---|---|---|---|---|---|---|---|---|
| mapinputs.sh | I4 only | Writes the inputs work-map.sh reads that I3 wrote by hand: SPLIT-S.tsv, empty late-additions / row-notes / late-fields / cross-notes / questions / order-hints / feature-order, story-overrides.tsv (start, kind, note "In Iteration 4" or "Later (fit ...)"), ext-open.tsv (mapinputs.sh:1-6) | SPLIT-ALL.tsv, EXPANDED-S.tsv, cards, DEPENDENCIES.md, key-map.tsv, plan/excluded.tsv, in-set-additions.tsv, start-waits.tsv, progress-notes.tsv | plan/min50/SPLIT-S.tsv, plan/work-map/story-overrides.tsv, ext-open.tsv, cross-notes.tsv (from a heredoc, lines 39-71) | J (31 hand-written cross-notes live inside the script; also two sed edits that rewrite issue-specific wording, lines 28 and 72) | R: `gh issue view` per open prerequisite outside the set (34) | NOT idempotent for hand data: line 12 truncates questions.tsv, order-hints.tsv, feature-order.tsv, late-fields.tsv, late-additions.tsv, row-notes.tsv, cross-notes.tsv; line 39 rewrites cross-notes.tsv from the heredoc. Run it before apply-xlink.sh. | check-workmap.py |
| work-map.sh | I3 -> I4 rewritten (115 diff lines) | Build the epic / feature / story map: order, lanes (union-find over dependencies and merge-scope pairs), start conditions, overlaps, questions, gates, connected decisions; writes markdown and JSON (work-map.sh:1-12) | SPLIT-S.tsv, EXPANDED-S.tsv, TIERS.tsv, fields.tsv, DEPENDENCIES.md, OVERLAP-REPORT.md, key-map.tsv, epics.tsv, gates.tsv, questions.tsv, connected.tsv, story-overrides.tsv, start/ext-open files | plan/work-map/WORK-MAP.md, work-map.json, stories-ordered.tsv, lanes.tsv, starts.tsv | J (carries long instruction text for agents: "How an agent uses this map") | none | yes (rebuilds); exits 1 if a lane runs a prerequisite after its dependent (I4 work-map.sh:106-110) | check-workmap.py |
| overview.sh | I4 only | OVERVIEW-BY-PERSON.md from work-map.json and key-map.tsv: per person the epic, features, Iteration 4 stories, Later stories counted by reason (overview.sh:1-4) | work-map.json, key-map.tsv | OVERVIEW-BY-PERSON.md | M | none | yes | check-workmap.py check 14 |
| by-owner-table.py | I4 only | ITERATION-4-BY-OWNER.md, the shareable table: Epic, Feature, Story, Issue, What, Size, Origin (Iteration 3 / new 6 Dec / moved / planned) | plan/work-map/iteration-4/stories.json, snapshots/before-refresh-6dec/iteration-4-files/stories.json, cards batches 23-30 | ITERATION-4-BY-OWNER.md (by-owner-table.py:51) | M | none | yes | none |
| epic-files.sh | I3 -> I4 text edits only | Per-owner epic files and one story file per story for Iteration 3 (epic-files.sh:1-8). Output folder `plan/work-map/iteration-3/` is removed and rebuilt every run (OUT at line 14, `rm -rf` at 17) | work-map.json, questions.tsv, route-overrides.tsv, cross-notes.tsv, templates/EPIC-FILE-TEMPLATE.md, STORY-FILE-TEMPLATE.md | iteration-3/README.md, epics/, stories/, stories.json | J | none (the `gh` strings in it are text written into files for agents) | rebuild | check-epic-files.sh. NOT rerun in I4: "that script builds the Iteration 3 files, whose output folder does not exist now" (I4 PROCESS.md:78) |
| epic-files4.py | I4 only | Same for Iteration 4 across several repositories: epic files, story files (`<number>.md` for IronClaude, `<repo>-<number>.md` otherwise), features index, README, stories.json, RYAN-BOARD-ACTIONS.md (epic-files4.py:1-9, 207-273). Built-in self-check: a carried-over story needs a status note, a no-code story needs a route, an open-PR story needs a Scope line (111-125) | work-map.json, cross-notes.tsv, key-map.tsv, open-issues-raw.json, route-overrides-4.tsv, scope-4.tsv, templates/*-4.md | plan/work-map/iteration-4/** | J | R: `gh api repos/<repo> --jq .default_branch` once per repo (60) | rebuilds (`shutil.rmtree`, 207) | self-check in file; check-handoff-regressions.py |
| addendum-files.py | I4 only | One-off: Iteration 3 addendum, epic E2B and nine story files, for the nine issues Clay moved from Iteration 4 to Iteration 3 on 28 Nov (addendum-files.py:1-4) | /tmp/i3/E2-clay.md and /tmp/i3/story-313.md (copied from branch `integration` by hand, top of file), snapshots/before-iteration3-move/ | plan/work-map/iteration-3-addendum/ | J | none | one-off; reads /tmp files that may not exist | none |
| william-addendum-files.py | I4 only | One-off: Iteration 3 addenda for six issues moved on 30 Nov: William's E4B and Ryan's E1B (william-addendum-files.py:1-9). The per-story facts are typed inside the script (STORIES list) | env IRON = an IronClaude checkout of integration, default `/home/coder/workspaces/worktrees/IronClaude/william-addendum` | plan/work-map/iteration-3-william-addendum/ | J | none | one-off | none |

### 1h. QA preparation and checkers

| Script | Run | Purpose | Inputs | Outputs | Kind | GH | Idem | Test |
|---|---|---|---|---|---|---|---|---|
| prepare-qa.sh | I3=I4 | QA report stub and filled QA worker prompt; modes selection, decisions, expanded, workmap, epicfiles (prepare-qa.sh:1-5, 13-17). The checks come from templates/QA-CHECKS-<NAME>.txt, one check per line | templates/QA-CHECKS-*.txt, QA-PROMPT-TEMPLATE.md, QA-REPORT-TEMPLATE.md | qa/QA-<NAME>.md stub, prompts/qa-<name>.md | J | none | refuses to overwrite a report being filled (header line 5). In I4 its texts still say "Iteration 3" and `plan/work-map/iteration-3/` (stale). | none |
| check-workmap.py | I4 only | Producer's self-check before any independent review (check-workmap.py:1-7). 20 numbered checks (56-319): 1 story set = key-map minus excluded = split file; 2 live state of every story (open, no milestone, nothing new since the pull); 3 markdown equals json; 4 lane order; 5 start conditions; 6 no text makes the wrong person the actor; 7 every referenced issue survives; 8 gates shown; 9 no em or en dashes; 10 no Leandro story, William only in repos he can push to; 11 GitHub assignees keep their issues; 12 apply-xlink.sh repeat-safe; 13 page script parses (`node --check`); 14 overview counts; 15 owner statements true; 16 ccsession is Clay's; 17 recommendation vs gate; 18 no cut-off notes and every json story has repo, number, url; 19 Ironeye is Ryan's; 20 IronOps and InfraDocs are Ryan's | work-map.json, WORK-MAP.md, key-map.tsv, plan files | PASS/FAIL lines, exit 1 | M | R: `gh issue list` per repo (68); skipped with `--no-live` | runs apply-xlink.sh twice (294-296); check 12 fails the first time after a rebuild and passes the second (I4 PROCESS.md:84) | it is the test; I4 PROCESS.md:55: it caught two defects in its own first version |
| check-epic-files.sh | I3=I4 | Check the per-owner files against the work map: story set and order, start checks, decisions word for word, routes, links, lanes, dashes (check-epic-files.sh:1-4) | plan/work-map/iteration-3/ (default, line 9) | FAIL lines and a count | M | none | yes | I3 PROCESS.md:247: negative test with ten deliberate breaks, all caught (`snapshots/neg-test-epic-files/`). In I4 it still targets Iteration 3 and expects 4 epic files (line 14); I4 PROCESS.md:82: "R2-7 ... still targets Iteration 3" left unfixed |
| check-handoff-regressions.py | I4 only | Regression checks on the generated Iteration 4 handoff files: hard prerequisite gates kept, partial ones not in launch checks, mandatory brainstorm/design route text present, links resolve, three epic files each with the blocker preflight text (check-handoff-regressions.py:1-50) | `<out dir>` in argv 1 with stories.json, stories/, features/, epics/; key-map.tsv | assertion failure or one PASS line (50) | M | none | yes | it is itself assert based |

### 1i. Recommendation and protocol writing (I3 flow; copied but unused in I4)

| Script | Run | Purpose | Inputs | Outputs | Kind | GH | Idem | Test |
|---|---|---|---|---|---|---|---|---|
| prepare-plan.sh | I3 -> I4 text only | Stubs and prompts for steps 4 to 6: `merge` (BUCKETS.md stub, DEPENDENCIES.md header, merge prompt), `selection` (two selection plans), `qa` (prepare-plan.sh:2-6) | cards, manifest.tsv, templates | plan/BUCKETS.md, DEPENDENCIES.md, SELECTION-A/B.md stubs, prompts | J | none | `fresh()` guard refuses to overwrite a started file (14-17) | none |
| prepare-decisions.sh | I3=I4 | plan/DECISIONS.md header and the decisions-agent prompt | plan/TIERS.tsv, templates/DECISIONS-*.md | plan/DECISIONS.md stub, prompts/decisions.md | J | none | refuses to overwrite a started file | check-decisions.sh |
| prepare-recommendation.sh | I3=I4 | RECOMMENDATION.md stub from template (prepare-recommendation.sh:1) | PULL-TIME.txt, TIERS.tsv | RECOMMENDATION.md | J | none | skips a file being filled (9) | none |
| rec-fragments.sh | I3=I4 | Data-driven sections of the recommendation from checked files: set-now, split, duplicates, left-out, already-set, priority-changes (rec-fragments.sh:1-5) | cards, TIERS.tsv, SPLIT.tsv, overlap report | plan/fragments/*.md, plan/CARDS.tsv | M | none | yes | none |
| rec-decisions.sh | I3=I4 | plan/fragments/decisions.md from plan/DECISIONS.md (rec-decisions.sh:1-2) | DECISIONS.md | decisions.md | M | none | yes | check-decisions.sh |
| rec-fill.sh | I3=I4 | Replace one `{{RF_PLACEHOLDER:name}}` in RECOMMENDATION.md by a file's contents (rec-fill.sh:1-3) | placeholder name, fragment file | RECOMMENDATION.md | M | none | fails if the placeholder is gone | none |
| rec-build.sh | I3=I4 | Rebuild RECOMMENDATION.md from scratch: tiers, split, fragments, decisions, stub; keeps the old copy in snapshots (rec-build.sh:1-9) | all of the above | RECOMMENDATION.md | J | none | rebuild | none |
| protocol-fill.sh | I3=I4 | Fill PROTOCOL-RELEASE-PLANNING.md placeholders from plan/protocol-parts/section-N.md, N = 1 to 13 (protocol-fill.sh:1-7) | 13 part files | the protocol document | M | none | yes | none |

I4 did not produce RECOMMENDATION.md or DECISIONS.md (neither is in the I4 run folder listing; I4 PROCESS.md:31: "no decisions agent was run"). These eight scripts were copied but are unused in I4 as far as the listing and PROCESS.md show.

### 1j. Refresh

| Script | Run | Purpose | Inputs | Outputs | Kind | GH | Idem | Test |
|---|---|---|---|---|---|---|---|---|
| refresh-cards.sh | I3 -> I4 changed | After a new snapshot: move cards of closed issues to cards/archive-closed.md; drop closed issues from BUCKETS.md, DEPENDENCIES.md and the overlap report; back up every file it changes to snapshots/before-refresh/ (refresh-cards.sh:1-5) | new open-issues-raw.json, snapshots/manifest-before-refresh.tsv | edited plan files, cards/archive-closed.md | M | none | `cp -n` backups. I4 added `|| true` after two `set -e` failures on an empty batch (I4 PROCESS.md:84). Its output calls an issue that moved to Iteration 3 "closed" (I4 PROCESS.md:71). | prints counts only |

### 1k. Apply and board writes (details in section 2)

| Script | Run | Purpose | GH | Idem |
|---|---|---|---|---|
| apply-approved.sh | I3=I4 | Apply an APPROVED-LIST.tsv: Iteration, milestone, Priority | W: Project v2 item add, Iteration field, `gh issue edit --milestone`, REST issue-field-values POST. R: project item-list, issue view, issue-field-values | read before write; dry run by default |
| apply-iter4.sh | I4 only | Iteration 4 plan to the board: add items, set Iteration, add planned assignee | W: item add, Iteration field, REST POST assignees. R: issue view, GraphQL node reads | same |
| reassign-6dec.sh | I4 only | Swap the assignee on six moved stories (remove old, add new) | W: REST DELETE and POST assignees | same |
| apply-william-30nov.sh | I4 only | William's six into Iteration 3 and assign swill-ib | W: same as apply-iter4.sh | same |
| apply-orca-cluster-30nov.sh | I4 only | 14 Orca cluster issues into Iteration 4 and assign clayphi | W: same | same |

### 1l. Watchdog and supervisor

| Script | Run | Purpose | Inputs | Outputs | Kind | GH | Idem | Test |
|---|---|---|---|---|---|---|---|---|
| agent-watchdog.sh | I4 only (29 Nov) | Every 60 s read each E2B agent's terminal screen through `orca-ide`; after 3 idle polls nudge ("continue") on an API error, else print IDLE; stops after 55 minutes (agent-watchdog.sh:1-9, 13, 35) | worktree list hard-coded: `e2b-lead` plus `issue-(901\|354\|915\|922\|879\|761\|721\|877\|926)` (line 15) | stdout lines NUDGED / IDLE | M | none (Orca terminal CLI) | re-arm by hand | none |
| agent-supervisor.sh | I4 only (4 Dec) | Successor: reads watch list every cycle from `.dev/coordinator/live/watch.json`; classifies WORKING / FINISHED / WAITING / IDLE; types into a worker terminal only when safe (probe key, then Backspace); writes state.md, actions.log, logs/supervision.log; optional "SWEEP" order to a lead; stops after 55 minutes (agent-supervisor.sh:1-19, 29, 41) | watch.json | state.md, actions.log | J (decides when to type into a worker's terminal) | none (Orca terminal CLI) | re-arm; ONCE=1 runs one cycle (line 19) | none |

### 1m. Things with no script, or whose script is gone

- `/tmp/newcheck.sh` (builds /tmp/live-open.tsv for refresh-snapshot-6dec.sh) and `/tmp/cards-watch.sh` (card watchdog named in I4 PROCESS.md:25) were ad hoc scripts in /tmp. Both are gone (`ls` on /tmp failed).
- Removal of IB-Lea from 19 issues (apply-log.md:298-318; one 404 on Iroborus#104) has no script in scripts/ in either run. Mechanism UNVERIFIED. Log lines read `IronClaude#975: IB-Lea removal OK; assignees now: []`.
- The 16 GitHub blocked-by links of I3 (logs/blocked-by-apply-0203.txt) have no script in I3 scripts/. Mechanism UNVERIFIED (see section 2).
- `parents.tsv` (child, parent; 22 rows in I4, 45 in I3) has no writer script. I3 PROCESS.md:57 says parent and sub-issue links were pulled; I4 PROCESS.md:85 says "rebuilt from live sub-issue links (22 rows)". Builder UNVERIFIED.
- `project-ids.json` (Project node id, Iteration field id, three iteration ids with start dates) has no writer script and PROCESS.md does not say how it was made. Origin UNVERIFIED.
- `groups.tsv` is written by prepare.sh:22 from a grouping file of an older research run (prepare.sh:11); `known.txt` is written by check-cards.sh:14.

## 2. Board write scripts in detail

Scripts: apply-approved.sh (I3, I4 copy), apply-iter4.sh, apply-william-30nov.sh, apply-orca-cluster-30nov.sh, reassign-6dec.sh (I4 only). apply-xlink.sh writes plan files only (section 1d).

### 2a. Shared pattern

- Dry run is the default. Flag is `--apply`: `APPLY=0; [ "${1:-}" = "--apply" ] && APPLY=1` (apply-iter4.sh:13, apply-william-30nov.sh:13, apply-orca-cluster-30nov.sh:13, reassign-6dec.sh:9, apply-approved.sh:14). apply-xlink.sh uses `--dry-run` instead (apply-xlink.sh:13).
- A dry run still READS GitHub (issue state, board item, current values) and prints "would ..." lines. `log()` echoes always and appends to the log file only when APPLY=1 (apply-iter4.sh:32).
- Order inside one issue: read state, skip if not OPEN, find or add board item, read current Iteration, write Iteration if different, check assignee, add if missing, then a second pass that reads everything back.
- Retry: two tries per write. apply-iter4.sh:52 and apply-approved.sh:44 retry at once; apply-william-30nov.sh:46,53 and apply-orca-cluster-30nov.sh:54,61 add `sleep 3` between tries. reassign-6dec.sh has no retry.
- A failed write is logged and counted (`fails`), never stops the other issues. Exit code is `fails>0` (apply-iter4.sh:78, apply-william-30nov.sh:70, apply-orca-cluster-30nov.sh:78, reassign-6dec.sh:31, apply-approved.sh:81).
- Never closes, comments, labels, or removes an assignee (header of each; reassign-6dec.sh is the one that removes, and only the named old login).
- Constants repeated in each script: `PROJECT_NUM=2`, `OWNER=IronbellyOrg`, ITERATION text, ASSIGNEE login, and the run folder. Project node id, Iteration field id and Iteration option ids come from `project-ids.json` with jq: `PROJ=$(jq -r .project project-ids.json)`, `IFIELD=$(jq -r '.iter[0].field' project-ids.json)`, `ITID=$(jq -r --arg t "$ITERATION" '.iter[0].its[]|select(.title==$t)|.id' project-ids.json)` (apply-iter4.sh:15-17). Content of project-ids.json: iterations "Iteration 3" (start 2026-11-23), "Iteration 4" (2026-12-07), "Iteration 5" (2026-12-21).
- Logs: append to `apply-log.md` (apply-orca-cluster-30nov.sh uses `apply-log-orca-cluster.md`, line 14). Each run starts with a header line with a UTC time (`date -u +%FT%TZ`), for example `# Apply log, Iteration 4 plan to the board (Iteration field and planned assignee), 2026-12-07T17:26:41Z` (apply-log.md:319). The console output of the 7 Dec run is also kept in `logs/apply-iteration4-7dec.txt` and `logs/reassign-iteration4-7dec.txt` (files exist; how they were captured is not in the script).

### 2b. The GitHub mechanisms, quoted

1. Add an issue (any repository) to the org Project v2 board. GraphQL mutation by issue node id:
   - get node id: `node=$(gh api "repos/$full/issues/$n" --jq .node_id)` (apply-iter4.sh:41)
   - `gh api graphql -f query='mutation($p:ID!,$c:ID!){addProjectV2ItemById(input:{projectId:$p,contentId:$c}){item{id}}}' -f p="$PROJ" -f c="$node" --jq .data.addProjectV2ItemById.item.id` (apply-iter4.sh:45; same at apply-william-30nov.sh:38, apply-orca-cluster-30nov.sh:46, apply-approved.sh:42)
   - Cross-repository works with one project id because the content id is the issue node id; the board is the org project `IronbellyOrg` number 2.
2. Find the existing board item of an issue (so it is not added twice). GraphQL read from the issue side, not from the board list:
   - `gh api graphql -f query='query($id:ID!){node(id:$id){... on Issue{projectItems(first:20){nodes{id project{number owner{... on Organization{login}}}}}}}}' -f id="$node" --jq '.data.node.projectItems.nodes[]|select(.project.number=='"$PROJECT_NUM"' and .project.owner.login=="IronbellyOrg")|.id'` (apply-iter4.sh:42). william and orca scripts filter on number only (apply-william-30nov.sh:35).
   - apply-approved.sh instead lists the whole board once: `gh project item-list "$PROJECT_NUM" --owner "$OWNER" --limit 600 --format json` (line 22, again at 71). The limit of 600 is a ceiling; board.tsv of I4 has 443 rows. It matches items by `.content.number` and `.content.repository`, which only works for one repository.
3. Read current Iteration of an item: `gh api graphql -f query='query($id:ID!){node(id:$id){... on ProjectV2Item{fieldValueByName(name:"Iteration"){... on ProjectV2ItemFieldIterationValue{title}}}}}' -f id="$itemid" --jq '.data.node.fieldValueByName.title // "none"'` (apply-iter4.sh:49).
4. Write the Iteration field (Project v2 iteration field, by iteration option id):
   - `gh api graphql -f query='mutation($p:ID!,$i:ID!,$f:ID!,$v:String!){updateProjectV2ItemFieldValue(input:{projectId:$p,itemId:$i,fieldId:$f,value:{iterationId:$v}}){projectV2Item{id}}}' -f p="$PROJ" -f i="$itemid" -f f="$IFIELD" -f v="$ITID"` (apply-iter4.sh:53)
5. Assignee add (REST): `gh api -X POST "repos/$full/issues/$n/assignees" -f "assignees[]=$login" --jq '[.assignees[].login]|index("'"$login"'")' ... | grep -qv null` (apply-iter4.sh:60). It checks the login really appears in the response. The william and orca scripts only test the exit status (apply-william-30nov.sh:53, apply-orca-cluster-30nov.sh:61): REST add-assignees can return success while ignoring a user who cannot be assigned. The check "already assigned" is `gh issue view "$n" --repo "$full" --json assignees --jq '[.assignees[].login]|index("login")'` (apply-iter4.sh:57).
6. Assignee remove (REST), only in reassign-6dec.sh: `gh api -X DELETE "repos/$repo/issues/$n/assignees" -f "assignees[]=$old"` (line 26), then add the new one (27).
7. Milestone, only in apply-approved.sh (I3): `gh issue edit "$n" --repo "$REPO" --milestone "$ms"` (line 53), by title (`rel-7.0.0`). apply-iter4.sh, apply-william-30nov.sh and apply-orca-cluster-30nov.sh never touch the milestone (their headers say so; milestone rel-7.0.0 was kept as the release marker, I4 PROCESS.md:56, 62).
8. Priority (org issue field), only in apply-approved.sh: read `gh api "repos/$REPO/issues/$n/issue-field-values" --jq '.[]|select(.issue_field_id==34824002 or .field_id==34824002 or .name=="Priority")|(.single_select_option.name // .value // .name)'` (line 34); write `printf '{"issue_field_values":[{"field_id":%s,"value":"%s"}]}' ... | gh api -X POST "repos/$REPO/issues/$n/issue-field-values" --input -` (61-62). The field id 34824002 is a literal at line 11.
9. Blocked-by links: NO script in either scripts/ folder writes them. See 2e.

### 2c. Per-script detail

| Script | What it writes | Where the target list comes from | Skip rules | Read-back |
|---|---|---|---|---|
| apply-approved.sh (I3 and I4 copy) | Iteration, milestone, optional Priority for each row of APPROVED-LIST.tsv: `issue<TAB>iteration title<TAB>milestone title<TAB>priority or -` (header 2-5) | APPROVED-LIST.tsv (the owner's approved list; HAND/agent-built, format in header) | list file missing or empty: exit 1 (16); unknown iteration title: skip, count a failure (29); issue not OPEN (state read by `gh issue view --json state`, 31-32): skip, nothing written; writes only when the value differs | After all writes: re-read the whole board and each issue's Priority, compare, log `READBACK MISMATCH #n ...`, then `readback done: mismatches=.. write failures=.. changes attempted=..` (70-79). Mismatches do not change the exit code (81 tests only `fails`). I3 result: 116 writes, mismatches 0 (I3 logs/apply-run-0159.txt, I3 PROCESS.md:279) |
| apply-iter4.sh | Board item add, Iteration 4, planned assignee (add only) for every story of plan/work-map/stories-ordered.tsv whose last field starts "In Iteration 4" (apply-iter4.sh:20) | awk over stories-ordered.tsv maps key to repo and number with the offset table (22-27) and person name to login (28): Ryan = ironbelly, Clay = clayphi, William = swill-ib, Leandro = IB-Lea. A story with an unknown login stops the whole run (30). | not OPEN: skip (39-40); repos IronOps, InfraDocs, Ironeye skipped "read-only, Ryan's" (38, 69), because the writer account clayphi has read-only access there | Per issue, live: `state`, assignees, and the Iteration of its item on project 2, compared with the plan: `READBACK tag (OK\|MISMATCH\|SKIPPED, planned login): state=.. assignees=.. iteration=..` (66-75). Mismatch is logged but not counted in the exit code (77-78). I4 7 Dec result: 129 stories, 117 read back OK, 12 skipped, 59 Iteration changes, 62 assignees added, 8 items added (I4 PROCESS.md:7). Earlier 2 Dec run: 82 of 83 correct (PROCESS.md:77) |
| apply-william-30nov.sh | Board item add, Iteration 3, add assignee swill-ib for six listed issues | Inline LIST of `repo number` (19-24) | not OPEN: skip (32); in dry run an issue not yet on the board is only reported (40) | `READBACK repo#n: assignees=.. iteration=..` logged raw, with NO comparison (59-66). Run result: assignment FAILED on IronOps#3, IronOps#5, InfraDocs#26 (clayphi has read access only), visible only in the log lines (apply-log.md:1-23) |
| apply-orca-cluster-30nov.sh | Same for 14 issues: Iteration 4, assignee clayphi | Inline LIST (19-32) | same as william | same raw READBACK (67-75) |
| reassign-6dec.sh | Remove old assignee and add new for 6 rows | Inline ROWS `repo<TAB>number<TAB>old<TAB>new` (10-16) | not OPEN: skip (24) | Re-reads assignees with `gh issue view --json assignees`, requires new present and old absent; logs `... (read back OK)` or FAILED (28-29). Exit code counts these failures (31). 7 Dec: six lines read back OK (apply-log.md:691-697) |

### 2d. What these scripts do not do

- No check of repository write access before writing. The read-only repositories are hard-coded by name in apply-iter4.sh:38 and 69. apply-william-30nov.sh and apply-orca-cluster-30nov.sh have no such list and simply log "assignment FAILED".
- No Priority write in the I4 scripts.
- apply-approved.sh is single-repository (`REPO=IronbellyOrg/IronClaude`, line 8) and does not use the key offsets, so it cannot apply an Iteration 4 plan across repositories. apply-iter4.sh replaced it.
- The target lists of the three 30 Nov and 6 Dec scripts are literals inside the script (people, repos, numbers). They are one-off scripts per owner decision.
- No rollback. Before-state is saved by snapshot folders made by hand, for example `snapshots/before-leandro-removal-6dec/`, `snapshots/before-william-to-iteration3-30nov/`, `snapshots/before-orca-cluster-to-clay-30nov/` (snapshots/ listing).

### 2e. Blocked-by links (I3 only)

- I3 wrote 16 GitHub blocked-by links on the 58 Iteration 3 issues, 17 listed, one already set (I3 PROCESS.md:279). Input file `plan/work-map/blocked-by.tsv`, columns `blocked issue<TAB>blocking issue<TAB>reason` (first column is blocked by the second, I3 templates/QA-CHECKS-EPICFILES.txt:8), for example `339 <TAB> 534 <TAB> dependency`. Log `logs/blocked-by-apply-0203.txt`, lines `#339 blocked by #534: written (dependency)` or `#612 blocked by #611: already set`, last line `readback missing=0`.
- The script that wrote them is not in I3 scripts/ and is not named in PROCESS.md. Write command UNVERIFIED. The read side is documented: `gh api repos/IronbellyOrg/IronClaude/issues/<n>/dependencies/blocked_by` (QA-CHECKS-EPICFILES.txt:8).
- I3 PROCESS.md:248 says the blocked-by list was first only written to a file, "Not written to GitHub", and written at S28 (PROCESS.md:279).
- I4 wrote none. I4 PROCESS.md:76: "No GitHub blocked-by link was set on 546, since only part of it waits". I4 generated epic files tell the lead to read the actual GitHub blocker links before starting a worker (templates/EPIC-FILE-TEMPLATE-4.md:57, `gh api --paginate repos/IronbellyOrg/<repo>/issues/<n>/dependencies/blocked_by`), and check-handoff-regressions.py:43 asserts that sentence exists in each epic file. These are instructions to agents, not writes.

### 2f. Other writes

- Leandro (IB-Lea) removal: 19 successful removals, 1 failed with 404 on Iroborus#104 (apply-log.md:298-318). Script not found (see 1m).
- Local-only "apply": apply-xlink.sh (1d). Nothing from it reaches GitHub (I4 PROCESS.md:47: "The plan is local only; no GitHub writes").

## 3. Hard-coded team and repo values

Line numbers are from the I4 scripts (I3 has the same line unless noted). "Kind": run = changes every run; team = people, logins, access; org = organization, repository, project; rule = a business rule or threshold; text = wording written into outputs; path = file system.

### 3a. Run and path values

| Value | Where | Kind |
|---|---|---|
| Run folder `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127` as `R=` | 45 bash lines, first of each script: pull.sh:9, prepare.sh:10, apply-iter4.sh:11, work-map.sh:13, split4.sh:20, mapinputs.sh:8, expand.sh:20, check-cards.sh:6 and the rest of the list in the grep (45 of the 47 `.sh` files; not agent-watchdog.sh, which has `D=` only, and not repair-overlap-headings.sh, which takes a file argument). Also work-map.sh:217 (`source:"release-planning-20261127"` inside the JSON) and cardfacts.sh:2 (a bare `cd`). Python scripts use `Path(__file__).resolve().parent.parent` (epic-files4.py, check-workmap.py, by-owner-table.py), ongoing-check.py takes the folder as argv 1 | run, path |
| Another research run read as input: `SUBJ=/home/coder/workspaces/IronFlow/.dev/research/ic-issue-triage-20261123/ISSUES-BY-SUBJECT.md` | prepare.sh:11 | run, path |
| IronClaude checkout `IC=/home/coder/workspaces/IronClaude` (used for `origin/master` sha) | prepare.sh:12,17; prepare-plan.sh:12; check-overlap.sh:18 | path, org |
| Orca worktree root `/home/coder/workspaces/worktrees/IronClaude` | agent-supervisor.sh:23, agent-watchdog.sh:11; `~/workspaces/worktrees` in ongoing-check.py:17 | path, team |
| Coordinator state folder `/home/coder/workspaces/IronFlow/.dev/coordinator/live` | agent-supervisor.sh:22 | path |
| Default checkout for addenda `/home/coder/workspaces/worktrees/IronClaude/william-addendum` | william-addendum-files.py:15 | path, run |
| Fixed temp copies `/tmp/i3/E2-clay.md`, `/tmp/i3/story-313.md` | addendum-files.py (top of file) | path |
| Shared temp names `/tmp/cardfacts.tsv`, `/tmp/cur-open.txt` and others | check-buckets.sh:19, prepare.sh:51, refresh-cards.sh:10 and many | path |
| Time zone `America/Chicago` (output times "Central") | agent-supervisor.sh:30, card-set.sh:24, epic-files.sh:18, expand-report.sh:33, live-check.sh:14-15, prepare-decisions.sh:9, prepare-qa.sh:12, prepare-recheck.sh:9, prepare-recommendation.sh:8, rec-build.sh:8, work-map.sh:140, epic-files4.py:19 (ZoneInfo) | team |
| Log time in UTC (`date -u`) | apply-*.sh log headers, pull.sh:25 | rule |

### 3b. Organization, repositories, project

| Value | Where | Kind |
|---|---|---|
| Org `IronbellyOrg` and group `IronbellyGroup` (GFxAI only) | pull.sh:14-24; apply-iter4.sh:22-27; apply-approved.sh:8-9; apply-william-30nov.sh:7; apply-orca-cluster-30nov.sh:7; ongoing-check.py:13-17; by-owner-table.py:36-39 | org |
| Main repo `IronbellyOrg/IronClaude` in `gh --repo` and text | check-cards.sh:12-13; check-epic-files.sh:11,69; epic-files.sh:15,67; expand-report.sh:9,109; live-check.sh:16; mapinputs.sh:34; prepare.sh:26,33; rec-fragments.sh:37,67; work-map.sh:16,185; epic-files4.py:156,270; check-handoff-regressions.py (via epic text) | org |
| The 11 repositories with their key offsets: IronClaude 0, Coder 10000, IronOrca 20000, IronOps 30000, Ironeye 40000, orchestrator-sandbox 50000, InfraDocs 60000, Ironbrain 70000, IronFlow 80000, llm-workflows 90000, GFxAI 95000. The same table is typed out in 9 places | pull.sh:14-24; apply-iter4.sh:22-27; apply-xlink.sh:90 and :93; connected-rows.awk:11-15; work-map.sh:151; check-workmap.py:157; by-owner-table.py:36-39; ongoing-check.py:13-17; xlink-pairs.sh:24 (grep for 95000 and 10000) | org, rule |
| Excluded repository `Iroborus` (excluded by the owner on 27 Nov) | pull.sh:13 (comment); not in the list | org, team |
| Project board: org project number `2`, `--owner IronbellyOrg` | apply-approved.sh:10; apply-iter4.sh:9,42; apply-william-30nov.sh:8,35; apply-orca-cluster-30nov.sh:8,43; pull.sh:47 | org |
| Priority issue-field id `34824002` | apply-approved.sh:11,34 | org |
| Project node id, Iteration field id, iteration option ids | project-ids.json (read with jq at apply-iter4.sh:15-17) | org |
| Org issue field names `Priority`, `Complexity`, `Effort` and the GraphQL type `IssueFieldSingleSelectValue` | pull.sh:29,40; prepare.sh:25; refresh-snapshot-6dec.sh:12 | org |
| Marker of a bot comment "Backlog review" and its field labels `- **State:**`, `- **Complexity / size:**`, `- **Priority:**`, `#### Dependencies` | prepare.sh:67,105-111 | org, text |
| Repository where read-only for the writer account: IronOps, InfraDocs, Ironeye | apply-iter4.sh:38,69 (case list); split4.sh:54 (key ranges 30000-49999 and 60000-69999 go to Ryan) | org, team |
| Repositories William can push to: IronClaude (keys below 10000), IronOrca (20000-29999), IronFlow (80000-89999); light-work rule further limited to IronClaude and IronFlow | split4.sh:67-69 | team |
| Default branches: IronClaude `integration`, Coder `main`, IronOps `main`, InfraDocs `main` | william-addendum-files.py:24; read live in epic-files4.py:60 (`gh api repos/<repo> --jq .default_branch`) | org |
| Branch text `origin/integration`, `origin/master`, "after Clay merges the release", "Nobody needs to pull `integration`" | check-overlap.sh:18; prepare.sh:17; epic-files4.py:156; william-addendum-files.py:165,275,318; check-handoff-regressions.py:46-47 | org, text |
| Milestone `rel-7.0.0` as the Iteration 3 release marker (issues in it are dropped from the pull) | pull.sh:34,36; refresh-snapshot-6dec.sh:3; prepare-plan.sh:22 (text); apply-approved.sh header (list column); check-workmap.py:61 (comment) | org, run |
| Shared worker-contract file `src/superclaude/core/WORKER-CONTRACT.md` (rule: only one pull request at a time may edit it) | epic-files.sh:16,96; epic-files4.py:20; addendum-files.py:81 (SHARED dict) | org, rule |
| IronClaude paths in text for agents: `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, `/sc:` command names | epic-files4.py:137 (and ROUTES at 70-77) | org, text |

### 3c. People and access

| Value | Where | Kind |
|---|---|---|
| Names Ryan, Clay, Leandro, William and "Other (login)" | split.sh:24-27,43-68; split4.sh:37,53-62; expand-report.sh:69,75; rec-build.sh:16; rec-fragments.sh:43,47; apply-iter4.sh:28; epic-files4.py:21; check-workmap.py:215; by-owner-table.py:21 (`epics = {"E1": "Ryan", "E2": "Clay", "E4": "William"}`) | team |
| Logins: Ryan = `ironbelly`, Clay = `clayphi`, Leandro = `IB-Lea`, William = `swill-ib` | apply-iter4.sh:28; epic-files4.py:21 (`LOGIN`, no Leandro); check-workmap.py:215; split.sh:27; split4.sh:37; william-addendum-files.py:21,24-60; apply-william-30nov.sh:9 (`ASSIGNEE=swill-ib`); apply-orca-cluster-30nov.sh:9 (`ASSIGNEE=clayphi`) | team |
| "Leandro left the project on 4 Dec 2026": an IB-Lea assignee is ignored | split4.sh:3,24-25; check-workmap.py:202-206,228 | team, rule |
| Default bucket owner (theme) numbers: Ryan buckets 1-9, Clay 10,12,15,16,17, Leandro 11,13,14 | split.sh:24-26 (I4 uses plan/theme-owner.tsv instead) | team |
| Owner rules coded as `if`: ccsession to Clay (`tolower(title) ~ /ccsession/` or card theme); IronOps, Ironeye, InfraDocs keys to Ryan; Ironeye never to William; "light work" filter words `security|secret|token|credential|permission|ruleset|protection|unattended|worker contract`; William share 0.10; XS or S, tier 1, no architecture change | split4.sh:51-54,66-72,22 | team, rule |
| Epic ids per person: E1 Ryan, E2 Clay, E4 William (E3 Leandro removed) and count of epics | by-owner-table.py:21; epics.tsv (data); check-epic-files.sh:14 expects 4; check-handoff-regressions.py:38 expects 3 | team, rule |
| Orca-terminal worker watch list: `e2b-lead` and `issue-(901|354|915|922|879|761|721|877|926)` | agent-watchdog.sh:15; the SWEEP text names #922 after #915 and #926 after #922 (agent-supervisor.sh:29) and a progress file path (26) | team, run |
| People named inside text that agents read | epic-files4.py (owner-rule text), william-addendum-files.py (all STORIES text), addendum-files.py OWNER_NOTES (28 Nov instructions of the owner), mapinputs.sh:39-71 (cross-notes mentioning Ryan, Clay) | team, text |
| Iteration 3 handoff "Access" checks per login (`gh api repos/IronbellyOrg/Coder --jq .permissions`) | william-addendum-files.py:143,155 | team, text |

### 3d. Iteration names, flags, thresholds

| Value | Where | Kind |
|---|---|---|
| Iteration title `Iteration 4` (target) | apply-iter4.sh:10; apply-orca-cluster-30nov.sh:10; `Iteration 3` at apply-william-30nov.sh:10 | run |
| The string `In Iteration 4` as a DATA FLAG at the start of a story note; many scripts parse it with a regex | written by mapinputs.sh (4 places); read by work-map.sh (8 places, for example 60, 94, 136), apply-iter4.sh:20, overview.sh, check-workmap.py, ongoing-check.py (2), epic-files4.py (3), addendum-files.py (2). `Later` is the opposite flag | run, rule |
| Text prefix `Iteration 3 #N` for a prerequisite outside the set | check-cards.sh:52; connected-rows.awk header; apply-xlink.sh:83; mapinputs.sh:31-35 | run, rule |
| Epic goal texts for each owner (data, not code) | plan/work-map/epics.tsv | team |
| Card judgment fields: 18 names, and enumerations: review-check, kind (gap-closer, bug-fix, enhancement, docs, test, chore, decision), still-relevant, size XS to XL, architecture none/moderate/large, priority Urgent/High/Medium/Low, priority-change, iteration-fit (ready, needs-dependency, needs-decision, too-large, hold, stale, close-candidate) | check-cards.sh:32-41; prepare.sh:84,138 (`* 18`); check-buckets.sh (priority and size order); tiers.sh:20 | rule |
| Tier meanings and wave letters base, A, B, B2, D, F, Q | tiers.sh:1-9; expand.sh:1-18 | rule |
| Numbers: BATCH_MAX 14 (prepare.sh:13), REFRESH_CHUNK 9 (prepare.sh:56), xlink MAX 24 (prepare-xlink.sh:12), xlink THRESH 6 (xlink-pairs.sh:11, prepare-xlink-new.sh:15), WILLIAM_SHARE 0.10 (split4.sh:22), board `--limit 600` (apply-approved.sh:22,71), `--limit 3000` (check-cards.sh:12-13), `--limit 1000` (pull.sh:33, live-check.sh:16), 55-minute watch window `3300` s (agent-supervisor.sh:41, agent-watchdog.sh:13), 3 idle polls, 60 s poll | as listed | rule |
| Model line text in each story route: `claude-gw-tier2` for simple, `claude-gw-tier1b` for medium and complex | epic-files.sh:74-79; epic-files4.py:71-76; addendum-files.py:56-57; william-addendum-files.py:72,103 | team, text |
| Command route per type and complexity (`/sc:brainstorm --blind`, `/sc:design`, `/sc:workflow --depth ... --handoff none`, `/sc:implement`, `/sc:troubleshoot`); owner rule of 2 Dec that brainstorm and design are never skipped | epic-files.sh:74-79 (I4 copy), epic-files4.py:70-77 | rule, text |
| Dash policy (no em or en dashes) | check-workmap.py check 9 (line 200), work-map.sh:28 (`sed 's/ — / - /g'`) | rule |
| Issue-number-specific literals in code (one run only): cross-notes (31 lines), two sed edits, NEW_WORK, MOVED, STORIES, apply lists, reassign rows | mapinputs.sh:28,39-71,72; epic-files4.py:119-122; addendum-files.py:12; william-addendum-files.py:26+; apply-william-30nov.sh:19-24; apply-orca-cluster-30nov.sh:19-32; reassign-6dec.sh:10-16; agent-watchdog.sh:15 | run |

## 4. Iteration 3 to Iteration 4 changes

Method: `cmp` and `diff` of the same-named files (I3 `scripts/` against I4 `scripts/`), plus I3 and I4 PROCESS.md for the reason. I3 = 29 scripts, 1669 lines, all `.sh`. I4 = 55 files (47 `.sh`, 7 `.py`, 1 `.awk`), 4199 lines.

### 4a. Same name, no change except the `R=` run-folder line (20 files)

apply-approved.sh, bucket-rows.sh, card-set.sh, check-buckets.sh, check-decisions.sh, check-epic-files.sh, deps-sync.sh, expand-report.sh, live-check.sh, prepare-decisions.sh, prepare-qa.sh, prepare-recheck.sh, prepare-recommendation.sh, protocol-fill.sh, rec-build.sh, rec-decisions.sh, rec-fill.sh, rec-fragments.sh, split.sh, tiers.sh. Plus repair-overlap-headings.sh, byte for byte identical (it takes a file argument, no `R=`).

### 4b. Same name, changed

| Script | What changed (diff) | Why (source of the reason) |
|---|---|---|
| check-cards.sh | `known.txt` now also gets every KEY of key-map.tsv (check-cards.sh:13-14); an overlap entry may start with `Iteration 3 ` before `#N` (line 52) | other repositories' issues are offset + number (I4 PROCESS.md:26); workers named Iteration 3 issues that way |
| check-overlap.sh | `pairs` and `merge` refuse when overlap/OVERLAP-REPORT.md exists, unless `OVERLAP_FORCE=1` (check-overlap.sh:12-16) | running `pairs` overwrote the four chunk reports with empty stubs (I4 PROCESS.md:57 b, review N2 at :61) |
| prepare.sh | Other repositories get their own starting group "Other repository: <name>" with order 300 + offset/10000 (prepare.sh:33-35); `LC_ALL=C sort` before `comm` (50, 54); REFRESH puts new issues in batches of at most REFRESH_CHUNK=9 (55-58); batch count read from manifest (60) | keys have different widths so numeric order breaks `comm` (comment at 50); no worker should read more than it can hold |
| prepare-plan.sh | text only: DEPENDENCIES header says "of the open issues of the planning set" instead of "of the IronClaude open issues" (prepare-plan.sh:22) | multi-repository set |
| expand.sh | reads two more hand lists, prev-inset-6dec.txt and umbrella-exempt.tsv (31-32); a LARGE architecture change is never selected at tier 1 or 2 either (38); tier 2 becomes wave D (40); wave Q only for size XS, S, M unless already planned before (45-46); umbrella parent is not selected itself (56-57) and its sub-issue check respects the exempt list (68) | I4 PROCESS.md:35 ("expand.sh dropped tier 2"), :72 (B3, SPEC 3.2), :85 (M1: wave Q let in 8 L and 3 XL), :37 (umbrella rule 3.9.8, review B4) |
| refresh-cards.sh | `LC_ALL=C sort` (10-11); `|| true` on `cp -n`, a `grep|paste` and the final `cp -n` lines (17, 24, 29, 44, 48); the four chunk overlap reports are no longer cut one by one; the merged OVERLAP-REPORT.md is cut instead (comment lines 42-48) and the last line prints a pair count instead of calling `check-overlap.sh merge` (50) | `set -e` aborts on an empty batch (I4 PROCESS.md:84); the merged file also holds the pair blocks added by the cross-issue step, which are in no chunk file |
| epic-files.sh | route texts only: "feature simple" and three bug rows now start with `/sc:brainstorm --blind` and `/sc:design` (epic-files.sh:74-79) | owner rule of 2 Dec: no issue skips brainstorm and design (I4 PROCESS.md:78). The script was NOT rerun (its Iteration 3 output folder is gone). |
| work-map.sh (115 diff lines) | see 4c | |

### 4c. work-map.sh: what the rewrite added (all line numbers I4)

- Dashes in the set file are replaced (`sed 's/ — / - /g; s/—/-/g; s/–/-/g'`, line 28) to meet the no-dash rule.
- Overlap pair texts: both `merge-scope` and `close-as-duplicate` count as a conflict; one scope text per partner, joined with ` | ` (39-41); wording "(in this iteration)" became "(a story of this plan)".
- Sort key puts Iteration 4 stories before Later ones inside a feature (60).
- People and their order come from epics.tsv instead of the literal "Ryan|Clay|Leandro|Other (swill-ib)" (69, 75; I3 work-map.sh:75).
- Lanes are built only from Iteration 4 stories; a Later story gets lane `Later` (94-98, 105); `emit()` puts a prerequisite before the story that needs it even across features (101-104); a mechanical check exits 1 if a lane runs a prerequisite after its dependent (106-110).
- Start conditions are computed once into starts.tsv from lane position, open prerequisites outside the set (`ext-open.tsv`), partial links named from DEPENDENCIES.md (lines starting `- #A needs #B: partial: `), story-overrides and start-waits; a story with a gate says so in its Starts line (112-134).
- Instruction text for agents rewritten (items 2 to 7 and a new "Authority and connected decisions" paragraph, 144-153); "Open question" became "Decision context" (202); new lines "Connected decisions" and "Gate or status note (overrides any recommendation above)" (203-205).
- Overview table gets an Iteration 4 column and a row for every epic even with zero stories (156-164).
- Story header shows `Repo#number` with its link and key from key-map.tsv (185-187); JSON gets `connected_decisions`, `owner_gate`, repository, number, url (216-225); JSON `source` and the title say Iteration 4 (140, 217).
- The old `: > $W/starts.tsv` at the end and the per-story start computation were removed (I3 work-map.sh lines 139 and 150-153).

### 4d. New in I4 and why

| New script | Why it exists | Source of the reason |
|---|---|---|
| pull.sh | the plan covers 11 repositories, so one KEY per issue | I4 PROCESS.md:19-20 |
| cardfacts.sh, normalize-cards.sh | workers wrote bare keys (`10357 overlaps`) in dependency and overlap fields | :27 |
| xlink-pairs.sh, prepare-xlink.sh, check-xlink.sh, apply-xlink.sh, connected-rows.awk | owner asked whether cross-issue links and decisions were covered; the first overlap and dependency steps only compared pairs inside one group | :44-45 |
| prepare-xlink-new.sh | cross-issue analysis for issues added at a refresh | :56, :72 |
| split4.sh | four people, repository access rules, light-work quota for William | :32, :66, :69, :78-79 |
| mapinputs.sh | inputs that I3 wrote by hand are now generated | mapinputs.sh:2-3; :33 |
| overview.sh | owner wanted "an overview per person of categories, epics, features and stories" | :16 |
| check-workmap.py | producer's self-check "BEFORE any independent review"; 14 checks on 27 Nov (:55), 17 on 28 Nov (:59), 18 (:61), 19 on 30 Nov (:66), 20 on 1 Dec (:69) | check-workmap.py:1-7 |
| ongoing-check.py | find stories already under way before the plan is final | :77, :85 |
| apply-iter4.sh, apply-william-30nov.sh, apply-orca-cluster-30nov.sh, reassign-6dec.sh | board writes for owner decisions | :62, :67, :68, :77, :85 |
| addendum-files.py, william-addendum-files.py | handoff files for issues moved into Iteration 3 | :62, :67, :69 |
| epic-files4.py, check-handoff-regressions.py, by-owner-table.py | Iteration 4 handoff files across repositories; regression check after review of PR 1221 and 1222; shareable table | :79, :9, :85 |
| refresh-snapshot-6dec.sh | a full pull would drop the 24 carried-over rel-7.0.0 issues | refresh-snapshot-6dec.sh:3-4 |
| agent-watchdog.sh, agent-supervisor.sh | owner rule of 29 Nov: nothing may sit idle; 3 Dec: cover only my own work | agent-watchdog.sh:2; agent-supervisor.sh:2 |

### 4e. Defects the scripts had

Marked CONFIRMED when I saw the cause or the fix in the source, PROCESS-ONLY when only PROCESS.md says so.

| Defect | Status | Evidence |
|---|---|---|
| A bash comment with an apostrophe inside a single-quoted awk program broke the script (I3, first tiers.sh) and again in I4 mapinputs.sh | PROCESS-ONLY for the break; the workaround pattern is visible: split4.sh:54 writes `Ryan'"'"'s` | I3 PROCESS.md:111; I4 PROCESS.md:80 |
| A comment placed inside the awk program of mapinputs.sh commented out its `{print}`, so every story note was lost and the build said "0 in Iteration 4" | PROCESS-ONLY (fixed; current mapinputs.sh:22 has a trailing comment that ends at the line end) | I4 PROCESS.md:80 |
| `check-overlap.sh pairs` overwrote the four chunk reports | CONFIRMED fixed by the guard | check-overlap.sh:12-16; I4 PROCESS.md:57 |
| Build order dependency: mapinputs.sh empties questions.tsv, so it must come before apply-xlink.sh | CONFIRMED in source | mapinputs.sh:12 truncates questions.tsv; apply-xlink.sh:81 and 97 rewrite it; I4 PROCESS.md:57 c |
| `FILENAME==ARGV[1]` read the same file twice and treated two owners as one (#409 and #706 listed as same owner) | PROCESS-ONLY for the incident (fixed "now `FNR==NR`"). In the source both forms remain: I3 work-map.sh has `FILENAME==ARGV[k]` in 16 places and `FNR==NR` once (line 135); I4 has `FILENAME==ARGV[k]` in 24 places and `FNR==NR` at 163 and 173. Which line was the buggy one: UNVERIFIED | I3 PROCESS.md:231 |
| `apply-xlink.sh` and `check-workmap.py` read only `XLINK-0*.md`, so XLINK-10 and later were never applied or checked | CONFIRMED fixed: glob is `XLINK-[0-9]*.md` | apply-xlink.sh:20,74,85; check-workmap.py:163; I4 PROCESS.md:57 a |
| `refresh-cards.sh` aborted under `set -e` on an empty batch (`grep` or `cp -n` returning non-zero) | CONFIRMED fixed with `|| true` | refresh-cards.sh:17,24,29,44,48; I4 PROCESS.md:84 |
| `deps-sync.sh` added its lines after the Notes heading, and apply-xlink.sh then appended its own lines after Notes on every run | The mechanism is visible in source: apply-xlink.sh:43 computes `stop` for the Groups/Notes heading but prints `last`, the last dependency line anywhere in the file. The fix was a hand edit of DEPENDENCIES.md; neither script was changed | I4 PROCESS.md:70; apply-xlink.sh:43 |
| Tab separator collapsed empty fields in `read` | CONFIRMED fixed: unit separator `\u001f` | prepare.sh:97-99; I3 PROCESS.md:58 |
| Placeholder count off by 10 (template quoted the marker) | PROCESS-ONLY | I3 PROCESS.md:59 |
| pull.sh: an extra closing brace in the field-values query, and `gh` read the loop's standard input | CONFIRMED the stdin part is fixed with `</dev/null` | pull.sh:33,42; mapinputs.sh:34; refresh-snapshot-6dec.sh:37; I4 PROCESS.md:20 |
| `comm` needs text order, numeric sort broke it when keys have different widths | CONFIRMED fixed | prepare.sh:50-54; refresh-cards.sh:10-11 |
| expand.sh dropped tier 2 entirely; wave Q admitted any size; large changes admitted at tier 1 and 2; umbrella parents selected | CONFIRMED fixed | expand.sh:38,40,45-46,56-57; I4 PROCESS.md:35, :72, :85, :37 |
| Lanes chained Later stories before Iteration 4 stories; "start now" shown while an Iteration 3 prerequisite was open; a lane could run a prerequisite after its dependent | CONFIRMED fixed | work-map.sh:94-134; I4 PROCESS.md:37, :51 |
| apply-xlink.sh read an IronClaude number between 1000 and 9999 as a repository offset and dropped its connected row; check-workmap check 7 crashed on it | CONFIRMED fixed in apply-xlink.sh (comment at line 89, test `$2<10000` at 93); the crash fix is PROCESS-ONLY | I4 PROCESS.md:80 |
| connected-rows normalization lost 28 references (split on semicolons only) | CONFIRMED rewritten as connected-rows.awk (rules 1-2 in its header) | I4 PROCESS.md:54 |
| `known.txt` must be rebuilt at every refresh, and by hand for numbers above those known | PROCESS-ONLY (a hand addition of two numbers) | I3 PROCESS.md:129; I4 PROCESS.md:71, :79 |
| `tiers.sh` puts every ready story in tier 1 whatever it depends on | CONFIRMED, still open | tiers.sh:20; I4 PROCESS.md:75 M3 |
| check-workmap check 12 fails the first time after a rebuild and passes the second | PROCESS-ONLY, "known" | I4 PROCESS.md:84 |
| refresh-cards.sh reports a moved-to-Iteration-3 issue as "closed" | PROCESS-ONLY | I4 PROCESS.md:71 |
| `/tmp/newcheck.sh` and `/tmp/cards-watch.sh` were not saved in scripts/ | CONFIRMED (ls) | see 1m |

### 4f. Gaps visible in the I4 source (not recorded as defects in PROCESS.md)

- live-check.sh (16) and check-cards.sh known.txt (12-13) still query only IronClaude with `gh issue list`; in I4 the keyed set spans 11 repositories.
- apply-iter4.sh:77-78, apply-approved.sh:81: a READBACK or "readback mismatches" line does not change the exit code; only write failures do. apply-william-30nov.sh:65 and apply-orca-cluster-30nov.sh:73 print the read-back but compare nothing.
- apply-william-30nov.sh:53 and apply-orca-cluster-30nov.sh:61 accept any zero exit of the add-assignee call as success; apply-iter4.sh:60 checks the login is in the response.
- Stale Iteration 3 targets: check-epic-files.sh:5,9,14; prepare-qa.sh:14-17 (texts and paths); epic-files.sh:14 (OUT folder). expand-report.sh:14 and rec-build.sh:9 call the old split.sh, expand-report.sh reads `plan/min50/theme-owner.tsv` while I4 keeps the file at `plan/theme-owner.tsv` (split4.sh:41).
- mapinputs.sh overwrites cross-notes.tsv from a heredoc (39-71), so a hand edit of the file is lost on the next run; edit the script.
- mapinputs.sh:30 reads DEPENDENCIES.md for outside prerequisites before apply-xlink.sh adds dependency lines; effect on a dependency added in the same build is UNVERIFIED.

## 5. Build order as used

No script runs the whole pipeline: there is no driver script in either folder. The order comes from PROCESS.md entries, script headers and data flow. Agent steps (card workers, overlap workers, merge agent, xlink workers, QA reviewers) sit between the scripts; scripts only build their stubs and prompts and check their output.

### 5a. I3 (run of 24 to 26 Nov; I3 PROCESS.md step and line)

1. `prepare.sh` (S1, :50): inputs, manifest, card stubs, prompts. Card workers fill the cards (S2, :65). `check-cards.sh` (:53, :67).
2. `check-overlap.sh pairs` (S3, :79), overlap workers, `repair-overlap-headings.sh` when headings are lost (:86), `check-overlap.sh merge`, `check-overlap.sh report`.
3. `prepare-plan.sh merge`, merge agent writes BUCKETS.md and DEPENDENCIES.md, `check-buckets.sh` (S4, :91-95).
4. `prepare-plan.sh selection`, two blind plans, `tiers.sh` (S5, :99-107).
5. Refresh after a second snapshot (S6, :120-132): `refresh-cards.sh`, `REFRESH=1 prepare.sh`, `prepare-recheck.sh`, card workers, `check-cards.sh` (known.txt rebuilt), `bucket-rows.sh`, `deps-sync.sh`, `check-buckets.sh`, `check-overlap.sh report`.
6. `split.sh`, `prepare-decisions.sh`, decisions agent, `check-decisions.sh`, `rec-fragments.sh`, `rec-decisions.sh`, `prepare-recommendation.sh`, `rec-fill.sh`, `rec-build.sh`, `prepare-qa.sh selection|decisions` (S7-S8, :132-146); `protocol-fill.sh` (S9, :159).
7. `expand.sh S`, `split.sh` with THEME and SETFILE, `expand-report.sh` (calls `live-check.sh`), `prepare-qa.sh expanded` (S11-S13, :171-186).
8. `work-map.sh`, `prepare-qa.sh workmap` (S19-S22, :220-236).
9. `epic-files.sh`, `check-epic-files.sh`, `prepare-qa.sh epicfiles` (S23-S26, :246-247).
10. `apply-approved.sh` dry run, then `--apply` (S28, :279, 116 writes); blocked-by links written by an unrecorded command (:279); handoff folder pull request by an agent with `/sc:pr-submit --monitor 3` (:280).

### 5b. I4 (run of 27 Nov to 7 Dec; I4 PROCESS.md line)

1. `pull.sh` (R1, :20).
2. `prepare.sh`; card workers; `normalize-cards.sh` and `check-cards.sh` (:25-27).
3. `check-overlap.sh pairs`, overlap workers, `check-overlap.sh report` (:29-30).
4. Merge agent (BUCKETS.md, DEPENDENCIES.md); `check-buckets.sh`; `tiers.sh`; `expand.sh S` (:31).
5. `split4.sh`, then `mapinputs.sh`, then `work-map.sh`; rf-qa review rounds (:32-33).
6. Cross-issue step (R2, :45): `xlink-pairs.sh`, `prepare-xlink.sh`, workers, `check-xlink.sh`, `apply-xlink.sh`, then rebuild.
7. The rebuild order that PROCESS records as working: **`split4.sh`, `mapinputs.sh`, `apply-xlink.sh`, `work-map.sh`, `overview.sh`**, then `check-workmap.py` (I4 PROCESS.md:57 c, :60, :64, :66, :68, :69, :76, :80). Reason given at :57: mapinputs.sh empties questions.tsv. After a refresh, `tiers.sh` and `expand.sh S` run first and after `apply-xlink.sh` (:74, :84).
   - CONFLICT MARKER: I4 PROCESS.md:84 lists the refresh rebuild as "`tiers.sh`, `expand.sh S`, `split4.sh` ..., `apply-xlink.sh`, `mapinputs.sh`, `work-map.sh`, `overview.sh`": apply-xlink before mapinputs. :57, :60, :64, :66, :68, :69 list mapinputs before apply-xlink. The source supports mapinputs first (mapinputs.sh:12 empties questions.tsv that apply-xlink.sh:97 fills), so :84 is probably a prose order; not verified by running.
   - Data-flow dependencies read from source: apply-xlink.sh reads plan/SPLIT-ALL.tsv (81, 92) so `split4.sh` precedes it; work-map.sh reads questions.tsv, connected.tsv (apply-xlink output) and story-overrides.tsv, SPLIT-S.tsv (mapinputs output); overview.sh reads work-map.json; check-workmap.py reads all of these and runs apply-xlink.sh twice (294-296).
8. Refresh loop (28 Nov, 1 Dec, 6 Dec: :56, :70-75, :84): new snapshot (`pull.sh`, or `refresh-snapshot-6dec.sh` on 6 Dec), `refresh-cards.sh`, `REFRESH=1 prepare.sh`, card workers, `check-cards.sh`, bucketing by an agent into plan/bucket-additions.tsv, `bucket-rows.sh`, `deps-sync.sh`, `check-buckets.sh`, `prepare-xlink-new.sh`, xlink workers, `check-xlink.sh`, then the rebuild in item 7.
9. `ongoing-check.py <run dir> <date>` before the plan is final (:77, :85).
10. Handoff files: `epic-files4.py` (:79), `check-handoff-regressions.py`, `by-owner-table.py` (:85, :9); handoff folder published by pull request (:9).
11. Board: `apply-iter4.sh` dry run, then `--apply`; `reassign-6dec.sh` after it, because apply-iter4.sh only ADDS assignees (reassign-6dec.sh:2-3; I4 PROCESS.md:85 M3). One-off applies on 30 Nov: `apply-william-30nov.sh`, `apply-orca-cluster-30nov.sh` (:67-68).
12. Supervision of worker agents (`agent-watchdog.sh` from 29 Nov, `agent-supervisor.sh` from 4 Dec) runs beside the pipeline, not in it.

### 5c. Order-sensitive facts (so a driver can be tested)

- check-buckets.sh must run before tiers.sh, bucket-rows.sh and rec-fragments.sh in the same shell session or they read a stale `/tmp/cardfacts.tsv` (each of them calls it first itself: tiers.sh:12, bucket-rows.sh:13, rec-fragments.sh:9).
- `known.txt` must be rebuilt (delete it) after every refresh, before `check-cards.sh` (check-cards.sh:9-10).
- `split4.sh` before `mapinputs.sh` (SPLIT-ALL.tsv feeds SPLIT-S.tsv, mapinputs.sh:11).
- `expand.sh` reads plan/DECISIONS.md (expand.sh:23-27); with an absent or empty decision list wave Q takes the small ones (I4 PROCESS.md:31).
- `expand-report.sh` and `rec-build.sh` regenerate SPLIT files through the old split.sh: not used in I4.

## 6. Hand-made files with a script-shaped hole

"Writer" is who made the file according to PROCESS.md or the script header. In both runs the writer is the orchestrating Claude session on an owner instruction, or an `rf-analyst` worker; no file here is made by a script. "Hole" states only the mechanical fact that a script already detects or could compute from data the run already has; it is not a design. Formats are from `head` of the real files (I4 unless noted).

### 6a. Plan-level files (plan/)

| File | Records | Columns | Writer | Read by | Hole (what is already mechanical) |
|---|---|---|---|---|---|
| plan/excluded.tsv (85 rows) | issues taken out of the plan: closed, moved to Iteration 3, in a release milestone, claimed with agents running, held by a decision | key, reason | session, after live checks and owner moves (PROCESS I4:37, :51, :56, :62, :72, :77) | split4.sh:30,46; mapinputs.sh:32; check-workmap.py; check-xlink.sh; refresh-snapshot-6dec.sh:20 | check-workmap.py check 2 and ongoing-check.py already DETECT closed, milestoned and picked-up issues (PROCESS I4:77: "17 more found by check-workmap.py check 2"); the step from that output to a row is manual |
| plan/in-set-additions.tsv (30 rows) | issues the owner moved into Iteration 4 from Later, with a dated reason | key, reason starting "on <date>, ..." | session on owner instruction | split4.sh:27-28; mapinputs.sh:75; check-workmap.py ("carried over from Iteration 3") | the 24 carried-over Iteration 3 issues came from a live board read (PROCESS I4:79); reading the board for open Iteration 3 items has no script |
| plan/person-overrides.tsv (63 rows) | owner rulings that move one issue to one person | key, person, reason (with date) | session on owner instruction | split4.sh:29,42,56; split.sh | none (judgment) |
| plan/theme-owner.tsv (20 rows) | which person owns each bucket (theme) | bucket number, person | session on owner instruction; I3 file was plan/min50/theme-owner.tsv | split4.sh:41; expand-report.sh | none (judgment), but split.sh:24-26 also carries default owners per bucket number |
| plan/william-not.tsv (11 rows) | issues the light-work rule must skip | key, reason | session after cross-issue synthesis | split4.sh:47; check-workmap.py | none |
| plan/umbrella-exempt.tsv (1 row) | a parent issue that is real work, not a tracker | key, reason | session after a review finding | expand.sh:32 | parents.tsv has no writer script (see 1m) |
| plan/dependency-overrides.tsv (2 rows) | a parent link that is a real content dependency | child, parent | session after an independent check (I3 PROCESS.md:149) | tiers.sh:19 | none |
| plan/assignee-exceptions.tsv (7 rows) | documented cases where GitHub shows another assignee than the plan | key, text ("Delete this row once GitHub shows the planned owner") | session | check-workmap.py check 11 | assignee compare is already automated in check 11; the exceptions list is manual |
| plan/bucket-additions.tsv (149 rows) and plan/bucket-additions-<date>-reasons.md | bucket number for each issue added at a refresh | key, bucket | an `rf-analyst` worker reads the new cards (PROCESS I4:70, :84) or the session (:79) | bucket-rows.sh:13-14 | judgment |
| plan/min50/not-now.tsv (I3: 9 rows, I4 empty) | decisions whose suggested answer is "not now" | key, reason | I3: session reading each suggested answer (I3 PROCESS.md:178) | expand.sh:29 | I3 says "built by reading each suggested answer" |
| plan/min50/prev-inset-6dec.txt (118 rows) | every issue planned before the 6 Dec refresh | key | made by the session; command not in scripts/ (PROCESS I4:85) UNVERIFIED | expand.sh:31 | derivable from the previous EXPANDED-S.tsv |
| plan/min50/row-notes.tsv, late-additions.tsv (I3: 16 and 3 rows) | per-row owner-facing notes; issues opened after the snapshot with person, theme, size, priority, title, why | issue, note / issue, person, theme, size, priority, title, why | I3: session | expand-report.sh, work-map.sh, mapinputs.sh | I4: emptied by mapinputs.sh:12 |
| key-map-excluded.tsv (1 row) | key-map rows of excluded issues that reports may still name | same as key-map.tsv | UNVERIFIED (pull.sh brings #891 back into key-map.tsv, I4 PROCESS.md:57 d) | check-xlink.sh:11; refresh-snapshot-6dec.sh:20 | |
| xlink/slices-new.tsv (46 rows) | which slice each newly added issue joins | key, slice number, bucket | session "after the new cards are read" (prepare-xlink-new.sh:4) | prepare-xlink-new.sh | slice assignment of whole buckets is automatic in prepare-xlink.sh:13; new issues are hand-assigned |
| APPROVED-LIST.tsv (I3) | the approved Iteration, milestone and priority per issue | issue, iteration title, milestone title, priority or `-` | derived from the approved proposal; command UNVERIFIED | apply-approved.sh:16,26 | |

### 6b. Work-map inputs (plan/work-map/)

| File | Records | Columns | Writer | Read by | Run and hole |
|---|---|---|---|---|---|
| epics.tsv (3 rows I4, 4 I3) | one epic per person with its goal | person, epic id, goal | session, once ("goals are judgment", mapinputs.sh:6), reworded at each owner ruling (PROCESS I4:66, :68, :69, :79, :83) | work-map.sh, mapinputs.sh:79, check-epic-files.sh (count 4) | none |
| gates.tsv (32 rows) | an owner hold or status note that overrides any recommendation | key, text | session from the xlink synthesis and owner rulings (22 gates at PROCESS I4:49, 27 at :51, 29 at :56, 32 now) | work-map.sh:134,203; check-workmap.py check 8 (a gate with no story fails, PROCESS I4:70) | none |
| start-waits.tsv (9 rows) | a start condition that is a state of the world, not an issue (for example "after the watcher has run live for seven days") | key, text that must start with `after ` | session on owner ruling | mapinputs.sh:19-20; check-workmap.py check 5 | none |
| progress-notes.tsv (39 rows) | status of a carried-over story ("Status on 6 Dec 2026: claimed by ...") | key, note | worker or session from ongoing-check.py output (PROCESS I4:77, :85 B2) | mapinputs.sh:76-77; epic-files4.py:111 self-check requires "Status on 4 Dec" or "6 Dec" | ongoing-check.py produces the facts (state, PRs, worktrees); the sentence is written by hand |
| route-overrides-4.tsv (25 rows; I3 route-overrides.tsv 6 rows) | a route that replaces steps 5 to 10 for a story with no code to build (verify and close, closeout only, live run) | key, route text | session "by hand from the status notes" (epic-files4.py:31-32; read at 36-37) | epic-files4.py; I3: epic-files.sh, check-epic-files.sh | epic-files4.py:111-125 detects stories that NEED a route and stops; it cannot write it |
| scope-4.tsv (3 rows) | a Scope line naming an open pull request the story continues | key, text | session | epic-files4.py | epic-files4.py:114-115 detects the need by regex |
| cross-notes.tsv (31 rows I4; 5 I3) | between-people lines: same file, run in sequence, who goes first | one text line with `#KEY` numbers | I3: hand file. I4: typed in a heredoc inside mapinputs.sh:39-71 (rewritten every run) | work-map.sh:175; epic-files4.py; epic-files.sh; check-epic-files.sh | check-handoff-regressions.py and epic-files4.py:127 use "WORKER-CONTRACT" in these lines to find shared-file stories; same-file pairs are otherwise found by people (PROCESS I4:49, :53, :59 "more lines under Between people") |
| feature-order.tsv (I3: 21 rows; I4: empty) | feature order that serves the epic goal first | person, bucket number, reason | I3: hand | work-map.sh | I4 replaced by "best-ranked story of each feature" in code (I4 work-map.sh:217 order_rules text) |
| order-hints.tsv (I3: 1 row; I4 empty) | a story must follow another | issue, must-follow issue, reason | I3: hand | work-map.sh | I4 relies on dependencies |
| story-overrides.tsv (I3: 10 rows; I4 208 rows) | start condition, kind and note per story | issue, start, kind, note | I3: hand. I4: generated by mapinputs.sh:15-26 | work-map.sh | solved in I4 |
| questions.tsv (I3: 31 rows; I4 189 rows) | open question with recommended answer, or decision context | issue, question, recommended answer | I3: hand (S20, :227). I4: generated by apply-xlink.sh from XLINK reports | work-map.sh, epic-files | solved in I4, but the XLINK reports themselves were agent-written and then hand-edited at source for stale names (PROCESS I4:59, :60) |
| late-fields.tsv (I3 3 rows) | GitHub field values of issues opened after the snapshot | issue, priority, complexity, effort | I3: session from live reads | work-map.sh | I4 emptied |
| blocked-by.tsv (I3, 17 rows) | blocked-by links to write | blocked issue, blocking issue, reason | UNVERIFIED (QA-CHECKS-EPICFILES.txt:8 says it lists what dependencies, planned orders and same-lane sequences give) | no script reads it in scripts/ (only prepare-qa.sh:18 names it) | the writer of the GitHub links is also missing |
| issue-types.tsv (I3, 58 rows) | GitHub issue type per story | issue, type | UNVERIFIED (I3 PROCESS.md:253 "GitHub issue types read for all 58") | no script in scripts/ | I4 reads `issueType` from open-issues-raw.json (epic-files4.py:28) |

### 6c. Other hand inputs and jobs

- `templates/` (29 files: card, worker prompt, overlap, xlink, QA prompt and report, `QA-CHECKS-<NAME>.txt`, epic, story, feature, README, board-actions): written by hand per protocol; `QA-CHECKS-*.txt` has one check per line and is the single input of prepare-qa.sh (prepare-qa.sh:17).
- `.dev/coordinator/live/watch.json` for agent-supervisor.sh: list of `{worktree, path, item, result, started, brief}`; hand (agent-supervisor.sh:16-17).
- Edits of agent-written reports at their source after a person change (I4 PROCESS.md:53, :59, :60, :78): for example XLINK-04.md, XLINK-05.md, XLINK-09.md. check-workmap.py check 6 and 15 detect a wrong person name in a text; the fix is a hand edit.
- Hand edits of plan/DEPENDENCIES.md: 25 lines moved under the right heading (PROCESS I4:70), 13 more (:84), reworded dependencies, `conditional` links (:76).
- `known.txt` additions by hand (10544, 10545; nine real numbers above 1030): PROCESS I4:71, :79.
- Snapshots made by hand before each change: `snapshots/before-*` (listing of snapshots/). Only refresh-cards.sh, card-set.sh, bucket-rows.sh, deps-sync.sh, rec-build.sh make their own backups.
- Live reads with no script: the board read of open Iteration 3 items (`board-live.jsonl`, `live-state.json` in `snapshots/iter3-carryover-4dec/`, PROCESS I4:79); William's repository access read live (:79); parents.tsv; project-ids.json; IB-Lea removal; blocked-by writes.
- Copying handoff folders into the IronClaude repository (`.dev/iterations/iteration-3/` or `iteration-4/`) and opening the pull request (pull requests 853, 962, 1028, 1221, 1222): done by an agent or the session through git and `/sc:pr-submit`; no script in scripts/ (PROCESS I3:280; I4:62, :67, :69, :9).
- Launching card, overlap, xlink and QA workers: scripts build `prompts/*.md`; the launch itself is by the session (agent tool), not by a script. How workers were started is not in scripts/. UNVERIFIED.
- Messages to people: I3 `plan/work-map/messages/ryan.md`, `leandro.md` (PROCESS I3:281); I4 ready-to-send messages "delivered in chat" (I4 PROCESS.md:10).

## 7. Python versus bash

- I3 had no Python. I3 PROCESS.md:61: "Bare python is blocked by a hook in this workspace; all scripts use bash and jq." All 29 I3 scripts are `.sh` (directory listing). The hook itself was not read: its text and its exact rule are UNVERIFIED. The user's global rule is "use UV for all Python operations; never `python -m`, `pip install`, or `python script.py`" (the same rule, from the session instructions).
- I4 has 7 Python files, all invoked as `uv run --no-project python scripts/<name>.py`:

| File | Lines | Usage line | What it does |
|---|---|---|---|
| epic-files4.py | 282 | epic-files4.py:10 | builds the Iteration 4 epic, story, feature and README files (replaces the 157-line epic-files.sh, which was bash with one large jq program) |
| check-workmap.py | 323 | check-workmap.py:6 (`[--no-live]`) | 20 self-checks; calls `gh` and `bash scripts/apply-xlink.sh` and `node --check` through `subprocess` |
| check-handoff-regressions.py | 50 | none; `sys.argv[1]` is the output folder | assertions on generated handoff files |
| ongoing-check.py | 71 | ongoing-check.py:7 (`uv run --no-project python -I scripts/ongoing-check.py <run dir> <merged-since date>`) | read-only live check of stories against GitHub and local worktrees |
| by-owner-table.py | 52 | by-owner-table.py:4 | shareable owner table |
| addendum-files.py | 250 | addendum-files.py:5 | one-off addendum for nine moved issues |
| william-addendum-files.py | 363 | william-addendum-files.py:9 | one-off addenda for six moved issues |

- Only `ongoing-check.py` documents `-I` (isolated mode, no script-directory imports); the other six lack it in their usage lines.
- Python scripts find the run folder from their own location (`Path(__file__).resolve().parent.parent`: epic-files4.py, check-workmap.py, by-owner-table.py, addendum-files.py, william-addendum-files.py use `R = Path(__file__)...` or equivalents; check-handoff-regressions.py uses it only for key-map.tsv; ongoing-check.py takes the folder as argv 1). Every bash script instead hard-codes the folder (section 3a).
- What moved to Python and why it fits: generating many markdown files from JSON (epic-files4.py, the two addendum builders), assertions over many files (check-workmap.py, check-handoff-regressions.py), and a `gh` loop with retries and JSON (ongoing-check.py). The same work in I3 was bash with jq and awk (epic-files.sh, check-epic-files.sh).
- Python files have the longest embedded team-specific text: STORIES in william-addendum-files.py (the list starts at line 26 and the story prose runs to about line 130), OWNER_NOTES in addendum-files.py, ROUTES and NEW_WORK in epic-files4.py:70-77, 119-122.
- Dates: from `ls` (mtime) the first Python file is addendum-files.py (28 Nov); check-workmap.py is mentioned as an existing script on 27 Nov (I4 PROCESS.md:55), so Python was in use by then. When and why the hook allowed `uv run` is not recorded: UNVERIFIED.
- awk: `connected-rows.awk` is the only standalone awk file; all other awk is embedded in bash.
- Embedded perl: normalize-cards.sh:11 uses `perl -i -pe` (look-behind regex that ERE awk and sed cannot do).

## 8. Data formats the scripts read and write (from `head` of the real I4 files)

All TSV files have no header row unless noted. Keys: an IronClaude issue keeps its number; any other repository gets offset + number (pull.sh:14-24).

| File | Rows (I4) | Columns | Written by | Read by |
|---|---|---|---|---|
| key-map.tsv | 214 | key, repository (`owner/name`), issue number, url, title (pull.sh:39) | pull.sh, refresh-snapshot-6dec.sh | most scripts (labels, offsets, links, known keys) |
| open-issues-raw.json | JSON list | one object per open issue: gh fields `number,title,body,labels,issueType,assignees,milestone,createdAt,updatedAt,comments,author,url` (pull.sh:12) plus `repo`, `origNumber`, `number` (= key), `short` (pull.sh:37) | pull.sh | prepare.sh, split4.sh, check-overlap.sh, epic-files4.py |
| field-values-raw.json | JSON | `{"data":{"repository":{"issues":{"nodes":[{number (keyed), issueFieldValues:{nodes:[{name, field:{name}}]}}]}}}}` | pull.sh | prepare.sh:25 |
| board-items-raw.json | JSON | `gh project item-list 2` output: `.items[]` with `.content.number`, `.content.repository`, `.iteration`, `.milestone`, `.status`, `.size` | pull.sh:47 | prepare.sh:26 |
| board.tsv | 443 | IronClaude issue number, status (`Backlog`, `Done`), size, Iteration title, milestone title; `none` for empty (prepare.sh:26) | prepare.sh | prepare.sh (card stubs) |
| fields.tsv | 289 | key, Priority, Complexity, Effort; `unset` when empty (prepare.sh:25) | prepare.sh | prepare.sh, work-map.sh |
| groups.tsv | 98 | IronClaude issue number, group order, group name; from the 23 Nov subject-grouping file (prepare.sh:21-22) | prepare.sh | prepare.sh |
| manifest.tsv | 214 | key, batch (two digits), starting group, title; refresh adds rows with group "Added at refresh (opened after the first snapshot)" (prepare.sh:42, 58) | prepare.sh | check-cards.sh:19, tiers.sh, many |
| parents.tsv | 22 | child key, parent key | no script (1m) | check-buckets.sh, tiers.sh, expand.sh |
| known.txt | 1286 | one issue or PR number or key per line | check-cards.sh:14 | check-cards.sh |
| project-ids.json | JSON | `{"project":"PVT_…","iter":[{"field":"PVTIF_…","its":[{"id":"…","startDate":"2026-11-23","title":"Iteration 3"}, … Iteration 4, Iteration 5]}]}` | no script | apply-*.sh via jq |
| PULL-TIME.txt | 1 line | UTC time of the snapshot, `%Y-%m-%dT%H:%M:%SZ` | pull.sh:25, refresh-snapshot-6dec.sh:52 | prepare.sh, live-check.sh, prepare-qa.sh |
| cards/batch-NN-cards.md | markdown | per issue `## Issue <key>: <title>`, `### Machine data` (filled by prepare.sh), `### Judgment fields` with 18 lines `- **Field name:** value` (check-cards.sh:32: review-check, theme, kind, still-relevant, size, architecture-change, hard-depends-on, blocks, soft-related, overlap-candidates, hold-or-blocker, priority-proposal, priority-change, priority-evidence, iteration-fit, fit-reason, evidence-read, unverified) | prepare.sh stub, card worker fills | check-cards.sh, cardfacts, check-buckets.sh, mapinputs.sh, split4.sh |
| plan/BUCKETS.md | markdown | `## Bucket N: name` and table rows `\| rank \| #key \| title \| priority \| kind \| size \| arch \| fit \| hard depends \|` (check-buckets.sh awk, fields 2-9) | merge agent, bucket-rows.sh | check-buckets.sh, split4.sh, work-map.sh, prepare-xlink.sh |
| plan/DEPENDENCIES.md | markdown | lines `- #A needs #B: <reason>`; `partial:` or `conditional` after the colon; headings with "Groups" or "Notes" end the list (apply-xlink.sh:43; work-map.sh:132; PROCESS I4:76) | merge agent, deps-sync.sh, apply-xlink.sh | check-buckets.sh, split4.sh, work-map.sh, mapinputs.sh:30 |
| overlap/pairs.tsv | 220 now (235 after dedupe on 28 Nov per PROCESS I4:61; the file was rebuilt later) | a, b, source (`card-declared`, `shared-title-words`, `body-link`, joined with `+`, or `cross-issue`) | check-overlap.sh pairs, apply-xlink.sh | prepare-xlink.sh, xlink-pairs.sh |
| overlap/xpairs.tsv | 555 | a, b, score, `known` or `new`, bucketA/bucketB, shared tokens (xlink-pairs.sh:20) | xlink-pairs.sh | prepare-xlink.sh |
| overlap/OVERLAP-REPORT.md | markdown | `## Pair #A and #B` with fields Pair source, Titles, Verdict, Shared scope, Survivor, Proposed action, Evidence (apply-xlink.sh:64); allowed verdicts duplicate, overlaps, supersedes, superseded-by, related; actions close-as-duplicate, merge-scope, link-only, no-action (check-overlap.sh) | overlap workers, apply-xlink.sh | work-map.sh, split4.sh, check-overlap.sh |
| xlink/slices.tsv | 271 | key, slice number, bucket | prepare-xlink.sh, prepare-xlink-new.sh | check-xlink.sh, apply-xlink.sh |
| xlink/XLINK-NN.md | markdown | `### Issue <key>:` blocks (Decisions and open questions in this issue; Must take into account (other issues); Recommended handling; Link needed; Adjustment proposed) and `### Pair #A and #B` blocks (Decision context to carry); adjustments joined by ` ;; ` in exactly three forms: `add-dependency #A needs #B hard\|partial: why`, `add-overlap #A #B merge-scope\|link-only: scope`, `same-owner #A #B: why` (apply-xlink.sh:21,26; check-xlink.sh) | xlink workers | check-xlink.sh, apply-xlink.sh |
| plan/TIERS.tsv | 214 | key, fit, tier, size, priority, kind, architecture, unmet hard dependencies (`#N(tT)` list or `-`), title (tiers.sh, header) | tiers.sh | expand.sh, split4.sh |
| plan/min50/EXPANDED-S.tsv | 149 | key, wave (base, A, B, B2, D, F, Q, out), decision number or `-`, size, arch, priority, kind, why left out, title (expand.sh:18) | expand.sh | split4.sh, mapinputs.sh |
| plan/SPLIT-ALL.tsv | 208 | key, in-iteration `Y`/`N`, person, rule text, bucket, size, tier, title (split4.sh:18) | split4.sh | mapinputs.sh, apply-xlink.sh, ongoing-check |
| plan/min50/SPLIT-S.tsv | 208 | key, tier, person, rule, bucket, size, title (mapinputs.sh:3) | mapinputs.sh | work-map.sh |
| plan/work-map/story-overrides.tsv | 208 | key, start, kind, note; note starts `In Iteration 4` or `Later, not in Iteration 4 (fit ...)` | mapinputs.sh | work-map.sh |
| plan/work-map/stories-ordered.tsv | 208 | 24 columns on every row (checked with awk NF). Positions the scripts use: 1 epic id, 2 story id, 5 issue key, 6 owner person, 18 needs-first, 22 conflict-with partners, 24 note (`In Iteration 4 ...`); the rest UNVERIFIED | work-map.sh | apply-iter4.sh (last column), ongoing-check.py, overview, check-workmap.py |
| plan/work-map/lanes.tsv | 208 | key, lane id (`E1-L1`, or `Later`), lane size, lane sequence `#A then #B` | work-map.sh | work-map.sh, epic-files4.py |
| plan/work-map/starts.tsv | 208 | key, start text (`start now`, `after #N ...`, `Later: ...`) | work-map.sh | work-map.sh |
| plan/work-map/questions.tsv, connected.tsv | 189, 1605 | key, text, recommendation / key, `<Partner label> (<owner>, Iteration 4\|Later): text` | apply-xlink.sh | work-map.sh |
| plan/work-map/work-map.json | JSON | `{built, source, order_rules, epics:[{id, owner, goal, features:[{id, name, stories:[{issue, story_id, note, lane, starts, needs_first, unblocks, overlaps, conflict_in_iteration_with, connected_decisions, owner_gate, repository, number, url, ...}]}]}]}` | work-map.sh | overview.sh, epic-files4.py, check-workmap.py |
| plan/work-map/iteration-4/stories.json | JSON | one record per story: key, repo, short, num, url, title, base, file, epic, owner, login, feature, lane fields, waits `[[key, "hard"\|"partial"]]`, prev, next, route inputs (epic-files4.py:97-107) | epic-files4.py | check-handoff-regressions.py, by-owner-table.py |
| plan/ongoing-work-<stamp>.tsv | 130 | header row, then: story, issue (`repo#n`), planned_owner, state, assignees, closing_prs, naming_prs, worktrees, flag (`PICKED-UP` or `-`), title | ongoing-check.py | people |
| plan/xlink-adjustments.tsv | 625 | report file, block heading, outcome (`applied dependency`, `applied overlap`, `listed for a person (same owner)`, `already recorded`, `repeated proposal`, `context only: an issue is outside this set`, `skipped: ...`), adjustment text (apply-xlink.sh:27,36,52) | apply-xlink.sh | people |
| apply-log.md (and apply-log-orca-cluster.md) | text | `# Apply log, <what>, <UTC time>` header then `- <repo>#<n>: <what happened>` lines and `READBACK` lines | apply-*.sh, reassign-6dec.sh | people |
| APPROVED-LIST.tsv (I3) | 58 | key, iteration title, milestone title, priority or `-` | UNVERIFIED | apply-approved.sh |
| logs/*.heartbeat | | one file per worker named in the worker prompt (`@@HEARTBEAT@@`, prepare.sh:131) | workers | watchdogs (not in scripts/) |

## Summary of open questions (all UNVERIFIED in the sources I read)

1. How project-ids.json, parents.tsv, prev-inset-6dec.txt, issue-types.tsv, blocked-by.tsv and key-map-excluded.tsv were produced.
2. The command that wrote the 16 blocked-by links in I3, and the command that removed IB-Lea from 19 issues in I4.
3. The text of the hook that blocked bare python in I3.
4. Which `FILENAME==ARGV[1]` use in I3 work-map.sh was the buggy one.
5. Whether mapinputs.sh before apply-xlink.sh misses a dependency added in the same build (mapinputs.sh:30 reads DEPENDENCIES.md).
6. How the workers were launched (scripts build prompts only).
