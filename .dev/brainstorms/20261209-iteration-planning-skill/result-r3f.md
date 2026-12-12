Status: complete

# Result, revision 3f: the reuse review applied to the planning design

Written 10 December 2026, 8:45 PM Central. Design only: nothing built, committed, pushed, or written to GitHub or ClickUp. The planning design is `design-spec.md` (now 1,221 lines) in `.dev/brainstorms/20261209-iteration-planning-skill/`. The edit log is `review-r3f/revise-log.md`, the brief for the edit is `review-r3f/revise-brief-3f.md`, the text before the edit is `review-r3f/design-spec-before-r3f.md`, and the trials are `review-r3f/trials.md` (with the two scripts that ran them).

| Status | Result |
|---|---|
| DONE | All four of Clay's decisions on the reuse review are applied: the shared review engine, no use of `issue_prepare.py`, report items 3 to 7 (item 8 not), and a setting for the publish step. |
| DONE | The trials of the review engine ran: it takes the planning skill's files; two things it does not do are now done by the design. |
| DONE | The name check prints PASS (48 config fields, 37 error codes, 33 verbs, 26 templates, no dashes, "epic" only on allowed lines). |
| NEXT | Your yes or no on the five choices in section 4, and a decision whether the changed passages get a small independent review (none has been done). |

## 1. What changed, per decision

1. **The review loop now runs on the shared review engine** (`superclaude review merge`, `review ledger revise|defer|verdict`, findings-v1). The independent reviewer's stub ends with the engine's `## Findings block`; the driver builds a joined candidate file per target and round (for the plan: `PLAN.md` plus `apply-plan.tsv`); one ledger holds each loop's findings and the cap of 3 reviews; a finding's grade maps to the engine's category (Safety to `safety` or `data-loss`, Missing to `missing-requirement`, Decision to `other`). `qa/counts.tsv`, the finding-id counting and the `capped-accepted` arithmetic are gone. The engine's model picking (`panel resolve`) is not used: reviewers inherit the session model, and the approval brief's first line says so. A new check at wave 0 stops the run with a new code, `E-ITER-NO-REVIEW-ENGINE`, when `superclaude` or its review commands are missing.
2. **`/sc:issue --prepare` (`issue_prepare.py`) is neither called nor changed.** The design keeps its own trigger-label, Pipeline and Status writes, copies the helper's word lists (with the line ranges read) and its ten-row partial-failure table, and keeps the drift test. One gap the copying exposed: an approval that cannot be read now means "approved", so nothing is written for that story, because a label added after an approval would void it.
3. **Report items 3 to 7 are adopted; item 8 is not.**
   - 3: the worker guard's secret and path lists are copied (not moved) from the estimator's guard; a new drift test fails when they differ.
   - 4: carry-over reads `/sc:closeout`'s marked "not done" note, so the card worker only judges; the `blocked-by` call and its error mapping are copied from `/sc:issue --create` step 6a.
   - 5: each owner's message tells them to run `superclaude issue-watch once --dry-run` on their own machine after the writes; the watcher drift test now also checks the watcher's skip words.
   - 6: the approval brief's first line states the reviewer-model choice.
   - 7: `check handoffs` also runs `superclaude review fixcheck` (pipe counts, row counts, relative links).
   - 8: the design keeps its own short approval line, with the reason (the two grammars differ on purpose).
4. **The publish step calls its skill through settings.** New config fields `publish_skill` (default `pr-submit`, called as `/sc:<value>` exactly as `clickup_skill` is; `none` means call nothing) and `publish_monitor` (0 to 3, default 3, passed as `--monitor`). The planning session calls the skill with the Skill tool only after the person answers "who publishes" that the session should, and names the branch; otherwise it prints the command. The test that fails on any other `Skill` call now allows exactly these two calls (publish and ClickUp), and a new test fails when any skill name is written fixed in a wave step or reference.

Decisions D23 to D26 and departures DV10 to DV12 record all of this. The ten release write kinds and their safety design, the levels, the worker guard (except the copied lists), and the ClickUp call are unchanged.

## 2. What the trials showed (read-only, on the published Iteration 4 files)

I ran `superclaude review merge` and the ledger commands on a candidate built like the design's joined plan file (the Iteration 4 `WORK-MAP.md` plus a TSV of 40 stories), with reviewer reports written in the engine's format.

- It works: findings anchor on a plan line, on a TSV row (tabs inside), and a missing item can be anchored on the sentence that promised it. A filled stub whose first line is `Status: incomplete` merges (so does a stub with `Status: complete` or without a "review" line). The fix, revise, re-review cycle clears a finding as described (`resolved_check`, then cleared; `ledger verdict` exit codes 0, 10, 11).
- It refuses what it should: a report with no findings block, and a stub with the fill marker still in place, are both refused with a clear error and the ledger unchanged.
- **Two things it does not do** (so the design does them, no change to the engine needed): (a) it does not check that an anchor occurs in the candidate (an invented anchor was accepted with no warning), so the new `check qa` verb checks it before every merge; (b) it does not refuse deferring a `safety` or `missing-requirement` finding (a defer of both was accepted), so the session refuses any accept-at-the-cap for a row that is not category `other`, and `ruling approve` refuses such an `accept-findings` line.
- The report's open question about extending `issue_prepare.py` is now moot (decision 2).

## 3. Where I departed from the wording of the brief, and why

These are in the edit log; each is small and each needs your yes or no (section 4).

1. **A new verb `check qa`.** The brief says the anchor check goes "inside the existing `check qa`", but the design had no such verb. The anchor check must run before the merge, so it is a verb of its own; it also does the fill-marker check and flips the stub's first line. Verbs 32 to 33.
2. **One ledger per loop, not a new ledger at every input change.** Read literally, every fix (a ruling plus a rebuild) changes the inputs and would start a fresh ledger at round 1, so the cap of 3 could never bind. The ledger's name carries the input hash from when the loop's first round started; rulings and rebuilds that answer the loop's findings continue that ledger; a change from outside the loop (a refresh, an amended config, live drift) starts a new one.
3. **The fix map is built by a script, not written by the session.** Every fix is already a ruling that names its finding, so `prepare qa` builds the `fixmap-v1` file from a new template `fixmap.md`; the session runs `ledger revise` with it. This keeps the rule that the session writes no file.
4. **Reviewers may use only four categories** (`other`, `missing-requirement`, `safety`, `data-loss`). Otherwise a Decision-type finding filed as `contradiction` could never be accepted at the cap. `check qa` refuses the other two categories and refuses a non-blocking Safety, Missing or `data-loss` finding.
5. **`publish_skill` `none` calls nothing and the publish brief gives the steps**, because with no skill named there is no command to print. `/sc:pr-submit` also needs a checkout on the pull request's head branch, so the session calls it only when you name that branch.

## 4. Questions for you (each with what yes or no does)

1. **Accept the new verb `check qa` and the four-category rule (items 1 and 4 of section 3)?** Recommendation: yes. Yes: the anchor and category checks run before every engine merge. No: the engine takes whatever anchors and categories the reviewer writes, and a Decision finding could slip past the cap rule.
2. **Accept one ledger per loop (item 2)?** Recommendation: yes. Yes: the cap of 3 binds as designed. No: every fix restarts the count, so a loop could run for ever.
3. **Accept the script-built fix map (item 3)?** Recommendation: yes. Yes: the session still writes no file. No: the session writes the fix map by hand, which breaks the "session writes no file" rule.
4. **Accept `publish_skill` default `pr-submit` and `publish_monitor` default 3, with `none` calling nothing?** Recommendation: yes. Yes: the publish step names the skill only through config. No: tell me the name and default you want.
5. **Should the changed passages get a small independent review?** They touch waves 0, 4, 9, 12 and R, sections 8 to 11 and 14, and add one verb, one code, one template and two config fields; no release-write safety text changed, and no review has judged them. Recommendation: yes, one review of those passages. Yes: I run one fresh review and report the verdict. No: the changes stand as edited, with the name check as the only check.

## 5. Not verified

- Whether `review ledger revise` moves a row whose anchored text the rebuild did not touch is recorded in the design (section 18) and is settled by a test case before the first build increment ships.
- Nothing was built or installed. Line numbers cited from files outside the design were read on 11 December 2026 and may drift.
