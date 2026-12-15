# Round 2.5: invariant probe (fault-finder)

Plan: `.dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-170234/TASK-WF-c1DPlanSource-20261215-170234.md`
Spec: `.dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-170234/source.md`

## Findings

Method: every entry was checked by reading the file and line it cites (Read or a ripgrep search through the Grep tool). No shell, no test run and no `rg` binary was used, so a statement about what an `rg` command prints is a reading of the files, not a run.

ID: INV-001
CATEGORY: state_variables
ASSUMPTION: Task 8 may overwrite the planning worktree's untracked `design-spec.md` because it is still byte-identical to the tracked copy as it was before Task 7 (hash `c81721a4...`).
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: plan line 126 (save hashes, then one `cp`), plan lines 129-130 (checks run only after the copy); `source.md:10` (the two copies "must stay byte-identical", hash `c81721a4...`). Task 8 never compares the planning copy's hash before the copy with `c81721a4...` (or with `git show HEAD:` of the tracked copy). If someone edited the planning copy since C-1c, the `cp` silently destroys that edit: the file is untracked there, and `t8-before.sha256` keeps only hashes, not content. Repair: before the `cp`, check that the planning copy's SHA-256 equals `c81721a4...`; stop and write the question into the result file if it does not.

ID: INV-002
CATEGORY: state_variables
ASSUMPTION: Task 2's checks and its sha256 demonstration rely on Task 1 having put the exact words `S3 text worker` once in the prose of the `handoff/features/*.md` block.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `refs/return-contract.md:95-100` holds no `S3 text worker` today (only the token "the feature's text for the S3 worker" at :98); plan line 38 makes Task 1 add the sentence "the S3 text worker is given the path ..."; plan line 42 requires `S3 text worker` in that block; plan line 62 has Task 2 change "S3 text worker" to "S3 worker" with the Edit tool, which needs the phrase to be unique in the file. The Task 1 acceptance holds the state Task 2 needs. Residual: if Task 1 writes the phrase twice, Task 2's demonstration Edit is refused for a non-unique match.

ID: INV-003
CATEGORY: state_variables
ASSUMPTION: The phrase set Task 5 leaves in the data equals the phrase set Task 6 bans, so Task 6's "no problem on the real data" can pass.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: plan line 90 lets Task 5 leave a banned phrase "that the audit records as backed by the code"; plan line 97 bans the phrases "that Task 5 removed ... or exactly the phrases the audit lists" in every `told` and `meaning`; plan line 100 requires no problem on the real data. The audit lists every claim sentence, including those it leaves (for example "Nothing is sent twice." of `E-CLK-WRITE-UNKNOWN`, `data/error-codes.json:240`). An executor who reads "the phrases the audit lists" as all listed phrases makes the real-data check fail. Task 6's own acceptance catches it, so the cost is a retry, not a wrong result. Repair: say "the phrases on the audit's to-change list".

ID: INV-004
CATEGORY: guard_conditions
ASSUMPTION: After Task 5, no `told` or `meaning` in `data/error-codes.json` still contains a phrase of Task 6's tuple, so the new check does not fire on the real data.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `data/error-codes.json` lines 158, 165-166, 207, 215, 222-223, 240, 248, 264. The tuple phrases occur only in the `told` of `E-CLK-READ` (166), `E-CLK-APPROVAL-STALE` (207), `E-CLK-NOT-APPROVED` (215) and `E-CLK-DELETE-REFUSED` (223), all four reworded by Task 5. The `meaning` "Nothing is sent." of `E-CLK-DELETE-REFUSED` (222) and "Nothing is sent twice." (240) do not contain "nothing was sent" (different tense and case), so a plain or case-insensitive substring test does not fire. `templates/build/status.md:3` ("Nothing was written to ClickUp or GitHub") is outside the data file, outside Task 4's audit list, and missed by Task 5's case-sensitive `rg`; it is true for the read-only `status` verb (`SKILL.md:62`, `:68`). Found no guard violation. The broad `meaning` "Nothing is sent." next to the narrowed told "no delete was sent" is the C-004 Note.

ID: INV-005
CATEGORY: guard_conditions
ASSUMPTION: `rg -n ... src/superclaude/skills/sc-iteration-clickup-protocol` (Task 3 and Task 5 acceptance) scans every text file of the skill folder, including `templates/build/`.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: `.gitignore:7` (`build/`) and `.gitignore:20` (re-include of `src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/`). Observed with the Grep tool (ripgrep): a search for "Nothing was written" scoped to the skill folder did not return `templates/build/status.md:3`, while the same search from the repository root did, and a search scoped to `templates/build/` did. So an `rg` scoped to the skill folder may skip `templates/build/` without saying so. Today `templates/build/` holds no "router", "after its retries" or lower-case "nothing was written/sent", so no check result changes; the checks are weaker than they look. I could not confirm with the `rg` binary itself (no shell).

ID: INV-006
CATEGORY: guard_conditions
ASSUMPTION: The retry rule Task 7 writes into the exit-code line 499 ("a 429 on a read is waited for and retried once; any other failure stops at once") is true for every read that line names.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: page `docs/designs/sc-iteration-clickup.md:499` reads "3 a read failed after its retries (ClickUp or GitHub), nothing written". GitHub reads make three tries, 1 and 2 seconds apart, on any failure (`scripts/lib/gh_read.py:10`, `:23-24`, `:87-93`), and a failed GitHub read is never a stop (`scripts/iterclick.py:1614-1620`, "or `read: failed` (never a stop)"; page `:1127`, "returns None after the third failure, which makes that story `unknown`"). Plan line 113 gives only the ClickUp rule and does not say to drop "(ClickUp or GitHub)". Kept, the new line states a ClickUp-only rule for GitHub and says a GitHub read failure gives exit 3: a new false sentence on a line R-3 (`source.md:18`) says must be made true. No acceptance check reads that part of the line. Neither advocate raised it. Repair: Task 7 drops "(ClickUp or GitHub)" from line 499 (copy 501) or says "a ClickUp read", and adds an `rg` check for it.

ID: INV-007
CATEGORY: guard_conditions
ASSUMPTION: Round 2 (advocate 1) says "nothing written" on line 499 is true against the code, so keeping it, or "limiting it to the step", is safe.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `scripts/iterclick.py:1008-1011` (on every stop the verb writes its result into the run folder and, on a `--plan-run` start, calls `_write_contract`), `:1035-1041` (the same on an unexpected end); `scripts/iterclick.py:934-951` and `scripts/lib/state.py:771-791` (the contract is written in the planning run folder). Page `:1062` ("appends one line to `record.md`, records its input and output SHA-256 in `state.json`" for every verb). So an exit 3 stop writes local files; "nothing written" is true only of ClickUp. Advocate 1's alternative "limit it to the step" is still false (the step writes `record.md`, `state.json` and the result). C-003 is in the consensus, but its repair wording does not guarantee a true line. Repair: "nothing is written to ClickUp", or drop the clause, and check it with `rg`.

ID: INV-008
CATEGORY: guard_conditions
ASSUMPTION: The spec-mandated told text "so this step wrote nothing" (`E-CLK-APPROVAL-STALE`, `E-CLK-NOT-APPROVED`) is literally true.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: `source.md:19` mandates the words; plan line 86 copies them. Page `:800` ("one line in `record.md`, then the matching `apply` step"; the refusal comes "before any call") and page `:1062` (every verb appends a line to `record.md` and writes `state.json`) back "wrote nothing to ClickUp", not "wrote nothing". The plan cannot change spec text, but the audit (Task 4) should record that the sentence means ClickUp writes, so the next verification does not flag it under the bar of `source.md:1`.

ID: INV-009
CATEGORY: count_divergence
ASSUMPTION: Task 7's named places (page 499, 843 and the row at 866) are every occurrence of "after its retries" in the two design files, and the page-to-copy offset is a constant +2.
STATUS: ADDRESSED
SEVERITY: HIGH
EVIDENCE: search of the page: "after its retries" at `docs/designs/sc-iteration-clickup.md:499`, `:843`, `:866`, `:1062`; of the tracked copy: `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md:501`, `:845`, `:868`, `:1064`; the planning worktree copy has the same 7 lines for the three Task 8 patterns as the tracked copy. Offset +2 holds at every line compared (71/73, 103/105, 125/127, 176/178, 239/241, 499/501, 536/538, 843/845, 864-866/866-868, 1062/1064, 1079/1081, 1101/1103). Plan line 113 names only 499 and 843, so without the repair Task 7's `rg 'after its retries'` (plan line 117) and Task 8's check (plan line 129) cannot pass. The consensus C-001 repair (add page 1062, copy 1064) closes it; no fifth occurrence exists outside `.dev/` (search of the repository: only the page, `refs/errors.md` and `data/error-codes.json`).

ID: INV-010
CATEGORY: count_divergence
ASSUMPTION: Task 7's router check "the two uses at lines 125 and 127" matches what `rg -n -i 'router'` prints on each file.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: page `:125` holds all three router words of that paragraph ("its router paragraph", "the router paragraph", "router would fit"); page `:127` holds none; copy `:127` is the same paragraph as page 125. After the edit the page prints 103, 125, 239 and the copy 105, 127, 241. The check is a "finds only" check, so it passes; the wording mixes a page line with a copy line. This is C-005 (Note).

ID: INV-011
CATEGORY: count_divergence
ASSUMPTION: The "about line" numbers Task 1 tells the executor to read are close to the real places.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: plan line 34 says `plan_hash` is "at about line 346" and the text step "at about line 2459"; the real places are `scripts/lib/inputs.py:334` and `scripts/iterclick.py:2464` (`found, omitted = _feature_files(facts, desired)`). `_files_under` (inputs.py:325), `_feature_files` (iterclick.py:2328) and `write_contract` (state.py:771) are where the plan says. The plan says to find by name, so this costs nothing; it is a count slip of the same kind the plan corrects for the verification.

ID: INV-012
CATEGORY: collection_boundaries
ASSUMPTION: The consensus C-002 repair (key the scan on "the full chain of joined constant names", table `iterclick.py: handoff/features/*`, `state.py: clickup/return-contract.yaml`) passes on the current driver.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `scripts/iterclick.py:2342` is one nested expression, `Path(plan_run) / "handoff" / "features" / f"{fid}.md"`: an AST walk that reports every `/` node also reports the prefixes `handoff` and `handoff/features`. `scripts/lib/state.py:776`, `:781`, `:786`, `:791` split the chain over two names: `base = Path(planning_run_dir)`, `folder = base / "clickup"`, then `folder / "return-contract.yaml"` twice; a scan that reports each join reports `clickup` (line 781) as well as `clickup/return-contract.yaml`. With the two-entry table of the repair, either way the scan fails on the current driver, unless the plan says the scan keeps only the longest chain of each path (outermost `/` node, and a name whose only use is a further join is not reported on its own). Neither the plan (line 55) nor the round-2 repair says this. Repair: state "each path is reported once, as its longest chain" and add a passing case for the two-step `state.py` chain.

ID: INV-013
CATEGORY: collection_boundaries
ASSUMPTION: The scan handles a use of the planning run folder that joins nothing, and an empty scan result is not a silent pass.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `scripts/iterclick.py:937` (`Path(plan_run).is_dir()`), `scripts/lib/state.py:777` (`base.is_dir()`), `:783-784` (`folder.mkdir`, `folder.is_dir()`) join nothing; Variant 1 raised line 937 (diff-analysis C-002, U-002). The scan must skip them or report an empty chain the table holds. An empty result is not a silent pass: plan line 55 compares the found set with a non-empty table for equality, so finding nothing fails. Residual: the repaired plan should say that a use with no join is not reported.

ID: INV-014
CATEGORY: collection_boundaries
ASSUMPTION: Task 2's behaviour test proves both halves of `_feature_files` (a found path and the omitted ids).
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: `scripts/iterclick.py:2336-2347`: `found` holds `str(path)` (2344), not a `Path`; a feature with no file, or an id that fails `_ID` (`iterclick.py:75`, `^[A-Za-z0-9_-]{1,64}$`), goes to `omitted`. Plan line 54 builds the run "holding `handoff/features/<feature id>.md` for one feature" and asserts "the other feature ids in `omitted`"; if `desired` holds only that one feature, `omitted` is `[]` and that half is never tested, and a comparison with a `Path` object fails. The existing test (`tests/skills/iteration_clickup/test_texts_verbs.py:336-348`) uses two features (`alpha` with a file, `beta` without) and compares strings. Repair: require at least two feature items, one without a file, and compare `str` paths.

ID: INV-015
CATEGORY: interaction_effects
ASSUMPTION: "Follow aliases" in the C-002 repair can be done by following the names `base` and `folder` (advocate 1's round-2 wording: "follows names bound to the folder variable (`base`, `folder` in `state.py`)").
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `scripts/lib/state.py:200-201`: `for folder in (real, *real.parents): if (folder / ".git").exists()`, a loop over the state root in another function, joins `.git` on a different `folder`. `scripts/iterclick.py:1812` and `:2824` join on a `base` that is the skill's template folder. A scan that follows the names `base` and `folder` reports `(state.py, .git)`, which is not in the table, so it fails on the current driver, or the executor "fixes" it by adding `.git` to the table, which hides a false entry. The alias must be followed by assignment inside one function (a name bound to `Path(planning_run_dir)` or to a join on such a name), not by name. This is the concrete falsifier of "the consensus repair alone makes Task 2's scan pass". Repair: say "follow a name only within the function where it is assigned from the folder variable or from a join on it", and add a passing case with a same-named unrelated variable.

ID: INV-016
CATEGORY: interaction_effects
ASSUMPTION: Task 5's data change keeps the protocol test that compares the Told column cell by cell passing, and no test pins an old told sentence by its text.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `tests/skills/test_iteration_clickup_protocol.py:326-345` compares code, exit, kind, steps and `told` of every row of `refs/errors.md` with the data. The mandated `E-CLK-READ` text (plan line 86) holds no `|`, so the table parse is safe. A search of `tests/` for "after its retries", "nothing was written", "nothing more was written" and "nothing was sent" finds no ClickUp test that pins an old sentence (the hits are comments in unrelated suites). `ERROR_CODE_BREAKS` (`tests/skills/iteration_clickup/test_data_files.py:304-337`) uses `.update(...)` lambdas that Task 6 can copy. No conflict found.

ID: INV-017
CATEGORY: interaction_effects
ASSUMPTION: Adding a module-level `iterclick = load_iterclick()` to `test_inputs_contract.py` (Task 2) does not disturb that file's `lib` isolation checks.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `tests/skills/iteration_clickup/test_inputs_contract.py:714-729` (the `real_run` fixture asserts the `lib` entries of `sys.modules` are the same before and after the child process); `tests/skills/iteration_clickup/loader.py:30-71` (`isolated()` removes this skill's `lib` modules after each load and puts the saved ones back); `test_finish.py:39` and `test_texts_verbs.py:33` already load the driver at module level. The load happens at import, before the fixture runs, and leaves `sys.modules` as it found it. No conflict found.

ID: INV-018
CATEGORY: interaction_effects
ASSUMPTION: The page and the tracked copy receive the same text change in Task 7, and the identical-copies rule is kept by Task 8.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: plan line 107 (each file "is patched with the same text change"); plan lines 117-119 check only banned phrases and diff scope; `source.md:10` (the page differs from the copies on purpose, names left out, lines 5 and 7). Task 8's `cmp` (plan line 129) proves tracked copy = planning copy, nothing proves page text = copy text on lines 499/501, 843/845, 865-866/867-868, 1062/1064 and 176/178. Two different rewordings pass every check. Repair: compare the changed lines of the page and the copy (for example the `git diff -U0` added lines of both files, ignoring the known name lines).

ID: INV-019
CATEGORY: sufficiency_challenge
ASSUMPTION: The plan's scan table carries out R-2(b) as the spec words it.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: `source.md:17` says the scan fails "when a folder or file name is joined that is not listed in a small table in the test (`DRIVER_USES`, one entry for `handoff/features/*.md` ...)". A scan against that one-entry table fails on the current driver's `state.py:781` join (`clickup`), which the spec also requires to pass. Plan line 55 uses a second table holding `state.py` with `clickup`: a needed departure from the spec's words, but plan line 140 lists as deviations only the router lines. Repair: name the second table as a deviation in Task 9's result file.

ID: INV-020
CATEGORY: sufficiency_challenge
ASSUMPTION: After the plan, no sentence of the skill misstates the ClickUp retry rule (the class of defect that R-3 and R-4 fix).
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `refs/read.md:35`: "`E-CLK-RATE-LIMITED`: ClickUp answered 429 and the helper's wait and one retry did not get past it." The code raises `rate_limited` on the first 429 with no wait and no retry when the wait is over 60 seconds (`scripts/lib/clickup_api.py:216-219`, `MAX_WAIT_SECONDS = 60` at `:36`), and raises it with no request at all when a pause set by an earlier answer is over 60 seconds (`:246-253`). Task 4 reads only `data/error-codes.json`, `refs/errors.md`, the `SKILL.md` table and the design matrix (plan line 76; `source.md:19` lists the same), so the plan cannot find this sentence. Design row 817 states the 60-second case correctly. Under the bar of `source.md:1` ("a rule text that misstates what the code does is Blocking") the next verification would flag it. Repair: add `refs/read.md` to Task 4's reading list, or record the sentence in the result file as out of scope.

ID: INV-021
CATEGORY: sufficiency_challenge
ASSUMPTION: The spec's replacement wording for the exit-code lines ("a 429 on a read is waited for and retried once; any other failure stops at once") is true in every case.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: `source.md:18` and plan line 113 give the wording. A 429 whose wait is over 60 seconds is not waited for and stops at once (`scripts/lib/clickup_api.py:218`), and a stored pause over 60 seconds stops before any request (`:252-253`); page row 817 already says "a second 429 on a read, or a wait over 60 seconds: the stop". The wording is spec text, so the plan follows it; adding "(when the wait is 60 seconds or less)" would keep lines 499, 843 and 1062 true and agree with row 817. Note: Task 9's pattern `at most [0-9]` (plan line 146) runs over the added page lines, so that clause must not be worded "at most 60".

ID: INV-022
CATEGORY: sufficiency_challenge
ASSUMPTION: The consensus repair alone makes every acceptance `rg` check of Tasks 1, 3, 5, 7 and 8 (and Task 9's diff and status checks) pass.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: each check run in my head against the files as they are and as the tasks leave them:
- Task 1 (plan line 42), `rg 'read, never written|never reads|does not use'` on `refs/return-contract.md`: today lines 50 and 52; after Task 1, none. Passes.
- Task 3 (plan line 69), `rg -i 'router'` on the skill folder and `src/superclaude/commands/iteration-clickup.md`: today only `refs/intake.md:25`; the command file has none; `templates/build/` has none (INV-005). After Task 3, none. Passes.
- Task 5 (plan line 90), `rg 'after its retries|nothing was written|nothing more was written|nothing was sent'` on the skill folder: today `refs/errors.md:26`, `:31`, `:32`, `:33` and `data/error-codes.json:166`, `:207`, `:215`, `:223`; `scripts/` holds only "Nothing is written"/"nothing is written" (iterclick.py:1633, 2481, 2954), which do not match. After Task 5, none. Passes.
- Task 7 (plan line 117), `rg 'in S9 a note only'`: today page 864-866, copy 866-868; after, page 864 and copy 866 (PAGE-CAP). Passes.
- Task 7, `rg 'after its retries'`: today page 499, 843, 866, 1062 and copy 501, 845, 868, 1064. As planned, 1062/1064 remain: FAILS. With the C-001 repair: none. Passes.
- Task 7 (plan line 118), `rg 'The router writes'`: today page 176, copy 178; after, none. `rg -i 'router'` after: page 103, 125, 239; copy 105, 127, 241. Passes.
- Task 8 (plan line 129), `rg 'in S9 a note only|after its retries|The router writes'` on the planning copy: today 7 lines, as in the tracked copy (178, 501, 845, 866, 867, 868, 1064); after the `cp`, only 866 (PAGE-CAP). Passes with the repair.
- Task 9 (plan line 146), added lines matching `at most [0-9]|MAX_LINES|<= [0-9]+ lines`: the edited page lines 499, 843, 866 and 1062 hold no such text (page 819 holds "at most `max_pages x 100`" but is not edited, and has no digit after "at most"). Passes, unless INV-021's clause is worded "at most 60". `git status --short` showing nothing under `scripts/`: pytest's `__pycache__` folders are ignored (`.gitignore:2`). Passes. The recorded base log exists (`.dev/tasks/done/TASK-WF-incrementC1Cv2-20261215-055028/artifacts/t11-tests.log`).
So every `rg` check passes after the consensus repair. What still falsifies "the consensus repair alone makes the plan's acceptance checks pass" is Task 2's scan (INV-012, INV-015), not an `rg` check. What still leaves a false sentence while every check passes is INV-006, INV-007 and INV-020.

## Summary

| Category | Findings | ADDRESSED | UNADDRESSED | HIGH | MEDIUM | LOW |
|---|---|---|---|---|---|---|
| state_variables | 3 | 1 | 2 | 0 | 1 | 2 |
| guard_conditions | 5 | 1 | 4 | 1 | 1 | 3 |
| count_divergence | 3 | 2 | 1 | 1 | 0 | 2 |
| collection_boundaries | 3 | 1 | 2 | 0 | 1 | 2 |
| interaction_effects | 4 | 2 | 2 | 0 | 1 | 3 |
| sufficiency_challenge | 4 | 1 | 3 | 0 | 1 | 3 |
| Total | 22 | 8 | 14 | 2 | 5 | 15 |

| Status | HIGH | MEDIUM | LOW |
|---|---|---|---|
| UNADDRESSED | 1 (INV-006) | 5 (INV-001, INV-007, INV-012, INV-015, INV-020) | 8 |
| ADDRESSED | 1 (INV-009, by C-001) | 0 | 7 |

What the consensus leaves open, in order of weight: line 499's "(ClickUp or GitHub)" becomes false under Task 7's ClickUp-only retry wording (INV-006); the C-002 scan repair still fails on the current driver unless it reports each path once as its longest chain and follows a name only by assignment inside one function (INV-012, INV-015); Task 8 overwrites the planning copy without first checking its hash (INV-001); the C-003 repair wording "limit it to the step" is still false, because a stop writes local files (INV-007); and `refs/read.md:35` keeps a false retry sentence that Task 4's reading list cannot reach (INV-020).
