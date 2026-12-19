model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no GPT spawn path is verified on this install (refs/retry.md Model ladder)
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | The rows were picked by reading and by the plan's exact phrases ("nothing was written", "nothing was sent"). The review instead judges coverage by kind of claim: review-2.md:4 says SKILL.md:110 "is a nothing-written claim, the category the AC names". So reworded forms slipped through. The audit has rows for SKILL.md:106 and :111 (attempt-2.diff:30-31) but none for SKILL.md:110, "when `preview` stops, it writes none of its files". That sentence is false. iterclick.py:2847 and :2852 write the machine files and the owner files, and only after that can :2856 (`approvals.digest`) and :2871 (`check_codes_only_in_block`) raise. The same gap is still open in the design's failure matrix. These rows carry claims of the named kinds and have no row of their own. Row 821: "no write follows a failed read". Row 823: "the `update-text` row is never sent". Row 832: "makes no run folder and no index line". Row 833: "no write for that iteration ... goes on". Row 834: "creates nothing". Row 837: "nothing is sent twice". Row 838: "sends nothing". Row 839: "nothing is deleted". Line 804: "writes nothing". The diff only cites 816, 820 and 837 as backing for other rows (attempt-2.diff:28-29), and its method limits the design to "rows about 806 to 880" (attempt-2.diff:9). Separately, the minor note F2.7 at review-2.md:12 is still open in the diff: "every raise" (attempt-2.diff:15) should read "every reachable raise". | Replace reading by eye with a fixed list of the lines in scope, one literal-pattern Grep per file over that list, and a "Search hits" section in the audit. That section lists every hit by file:line and settles each one: either the audit row that covers it, or "not one of the five claim kinds", with the reason. Then check every row that stays against the driver lines it cites. |
| T4.AC2 | Not missed. review-2.md:3 marks it met, and the diff adds only the audit file (attempt-2.diff:1-5). | No change. Write only `.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md`, and confirm with `git status --short` before and after that no other path changed. |

differs-by: Coverage is proven by a written record of every search hit. Every hit of one fixed pattern, run over a fixed list of lines in scope, gets a row or a written reason for leaving it out. Earlier attempts chose the rows by reading and phrase-matching, and no list showed which sentences had been looked at.

steps:
1. Write the stub audit file: a heading, the method in two sentences, the empty table header (code or place, claim, driver site or "not built in this version" with the design line, verdict, what changes), and an empty "## Search hits" heading. Use no TODO-style marker.
2. Fix the scope by name before searching. Search these lines in full and do not trim them to "about 817":
   - In `src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json`: every `"told"` and `"meaning"` line. List them with the Grep pattern `"(told|meaning)":`.
   - In `refs/errors.md`: every row of the code table.
   - In `SKILL.md`: lines 103-115, the Error handling table.
   - In `docs/designs/sc-iteration-clickup.md`: lines 804 and 808-810 (the stop, wait and finding definitions), the failure matrix rows 816-839, the exit-code line 843, and the code-table rows 847-878.
3. Run this one case-insensitive Grep on each of the four files (output_mode content, -n). Keep only the hits whose line falls inside the step 2 scope:
   `(?i)retr(y|ies|ied)|nothing|none of|wrote nothing|writes? no(ne|thing)?\b|no (write|call|run folder|index line|delete|[a-z/`]+ file)|not (written|sent|deleted|resent|attempted)|never (sent|resent|written|removed|deleted)|(creates|sends|deletes) nothing|incomplete|went on|go(es)? on|time shown|retry time|left alone|twice`
   Then read every line in scope once in full, so a claim the pattern misses still gets checked. Add any such claim to the ledger with the note "found by reading".
4. For every hit, add one line to "Search hits": the file:line, then either "row: <code or place>" or "excluded: <reason>". Use "excluded" only when the line has none of the five claim kinds. Example: "failed twice" in `E-CLK-WORKER-STALLED` is a count, not a retry claim, but say so in writing. A line that holds two claims gets two entries. These hits must each get a row: SKILL.md:110 (both halves), and design lines 804, 821, 823, 832, 833, 834, 836, 837, 838 and 839. Keep the rows attempt 2 already had, with their sites checked again.
5. For each row, Read the driver lines before writing its verdict.
   - Decide first whether the verb or step is built: `SKILL.md` lines 29-30 and 77-80 say S5 to S8 and the C-0 probe are not built. If it is not built, write "not built in this version" and give the design line.
   - If the path is built, look for a raise that happens after the verb's first write, which is how SKILL.md:110 fails (iterclick.py:2847 and :2852, then :2856 and :2871).
   - For design 832 and 833, find the intake site that raises `E-CLK-ITERATION-KEY` and the `E-CLK-STATE-INVALID` sites in `scripts/lib/state.py` and `iterclick.py` with Grep on the code name. Then Read those lines and check whether a run folder, an index line, or a write for that iteration comes before the raise.
   - Change "every raise of `rate_limited`" to "every reachable raise" (review-2.md:12).
6. Write "To change": every row whose verdict is false or "design-backed, driver not built", marked either "Task 5 rewords" (the four told sentences in the data and `refs/errors.md`) or "left, open item". SKILL.md:110 and any false design matrix rows go under "left" or Task 7 by name, with the reason.
7. Self-check before handing back:
   - Run the same Grep again and compare its in-scope hits by file:line with the "Search hits" entries. The two lists must match one for one.
   - Grep the audit for `TODO|TBD|\{\{` and get no match.
   - Run `git status --short` and confirm the only new or changed path is the audit file.

I checked these myself: the sentence at SKILL.md:110 and iterclick.py:2840-2875 (the finding holds), the matrix and code-table rows at design 804-880, and the claim lines in errors.md and error-codes.json. I did not open the driver sites behind design rows 832 and 833 (the intake and state.py lines), so their verdicts still need the reading in step 5.
