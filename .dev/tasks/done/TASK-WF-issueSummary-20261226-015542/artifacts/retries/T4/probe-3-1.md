abaa3f3ce58fb12b41eba561c2fe1af47129e2d2
family: same-stop-both-files
defect form: a command entry that the shared-stop table lists, whose "File and step" line names no file of the skill that the table row gives, although the section says "its command entry names the skill's file as well"
command: grep -n -e 'The skill holds the same stop' docs/designs/decide-call-sites.md
before:
21 hits, lines 118, 148, 158, 168, 188, 198, 208, 218, 228, 238, 258, 268, 278, 288, 338, 348, 358, 368, 378, 388, 1326: the entries P-1, P-4, P-5, P-6, P-8 to P-13, P-15 to P-18, P-23 to P-28 (20 command entries) and P-114 name the skill's file with this sentence
the shared-stop table (lines 506 to 531) has 24 rows for 23 entry ids; the three ids without a hit are P-14, P-33 and P-29
P-14 (line 248): its "File and step" line names `src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md`, a file of the skill of its table row: not a site
P-33 (line 438): its "File and step" line names `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, a file of the skill of its table row: not a site
P-29 (line 398): it names `src/superclaude/commands/troubleshoot.md` and the issue skill's `chains.md` (table row at line 516), but no file of the troubleshoot skill, which the table row at line 530 gives (SKILL.md line 588, which reads "Present the remediation offer" and "Ask one yes/no question. Wait."). SITE
coupled sites: none; the table row at line 530 already holds the line the entry will name
family: missed-stop
defect form: a line of the pull request skill's conflict handling that shows a person two or more ways on, or leaves a named decision to the person, and has no ledger row and no entry
command: grep -n -i -e ' yourself' -e 'human decision' -e 'stops here' src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md src/superclaude/skills/sc-pr-submit-protocol/SKILL.md src/superclaude/commands/pr-submit.md
before:
14 hits. The file src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md was also read in full (337 lines) for this probe.
src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:53: the message for a conflict the run will not resolve: the merge "needs a human decision", then one way to continue by hand. A named decision left to the person; no ledger row. SITE (same halt family as entry P-118; line 306 of the halt table points to it and has no row either)
src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:91: the halt of the lock check reuses the template of line 53 with other sentences; no ledger row. SITE (same stop as line 53)
src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:109: step 8 of the merge cycle stops a level L2 run and prints two ways on ("Review it, then run `git commit` yourself and push; or `git merge --abort`"); no ledger row. SITE (its own stop, not one of the halt reasons of section 12)
src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:248: says the merge is left in progress at L2 step 8; the same stop as line 109; no ledger row. SITE (row only)
src/superclaude/commands/pr-submit.md:81: "A monitor-2 result leaves the merge resolved and validated but uncommitted: review and finish it yourself, or abort it." The command file names the stop of line 109; no ledger row. SITE
src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:301, 305, 308, 312, 316, 325 and line 194, 320, 326: rows exist, entry P-118: not sites
src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:361, 362 and 440: rows exist, entries P-119 (361, 362) and P-118 (440): not sites
src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:395: the report adds one instruction ("run the repository's own checks and every required GitHub check yourself, and record that you did"): one instruction, no ways on: not a site
read in full and judged not sites, each by its own words: line 55 (says a halt ends the run: a fact); line 307 (`late_conflict`: reports what was not pushed and what each level does: no ways on for the person); line 309 ("Re-run in a few minutes": one instruction); line 310 and 311 (report why nothing ran or was pushed); lines 313 to 315, 317 to 319 and 321 to 323 (report the guard, the state or the output: no ways on); line 324 (says what a later run with the resume option does: one path); line 327 (reports an internal error); line 333 (prints one command for undoing a pushed merge: one instruction)
src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:360 ("the ceiling stops here"): says a level L2 run of the fix cycle halts with the changes left in the working tree; it reports a state and shows no ways on: not a site
coupled sites: entry P-118 ("File and step" and "What is asked"), a new entry for the stop of line 109, the coverage row of `src/superclaude/skills/sc-pr-submit-protocol`, the command table row of `src/superclaude/commands/pr-submit.md` and the sentence above that table about entries that stand in the section on skills, the places ledger, artifacts/t4-claims.md, artifacts/t4-dispositions-r3.tsv
after (both families, same commands, run after the fix):
same-stop-both-files: 22 hits; the new hit is the "File and step" line of entry P-29, which now names `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md`, line 588, the line its table row gives.
missed-stop: the same 14 hits (no source file changed). The places ledger now has rows for conflict-mechanical.md lines 53, 91 and 306 (entry P-118) and lines 109 and 248 (new entry P-125), and for `src/superclaude/commands/pr-submit.md` line 81 (P-125). Entry P-118 names section 4 and line 53; entry P-125 names both files; the coverage row of the skill folder and the command table row of `pr-submit.md` hold P-125.
