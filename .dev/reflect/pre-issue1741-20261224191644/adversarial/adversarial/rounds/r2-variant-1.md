#### Response to Criticisms

1. **Trailing asterisk (V1-F2 fix): conceded, and their fix needs one more condition.** Stripping any trailing mark quiets a password shaped as two letters, comma, letters, asterisk. "Only when the same mark stands unclosed before the name" cures the plain case. It still fails when the line is a Markdown bullet that starts with an asterisk: the bullet counts as the unclosed mark, and the same password passes. Add: the opening mark must touch the text after it (no space). With that, the list in a code span or in bold stays quiet and every asterisk case I ran is flagged.
2. **V1-F4 grade: conceded, Blocking.** My side's Round 1 fix is withdrawn. Limiting the spaced-value rule to double and single quotes does not end the conflict: `the token is "in use"` is quiet today and flagged by the planned rule. It would also stop catching spaced passwords in backticks, which plan:43 requires. A quoted phrase and a spaced password have the same shape, so I accept their route: keep plan:43 in all three marks, write the limit down, reword plan:45 to match, and ask the coordinator.
3. **V1-F5 grade: conceded, Blocking.** source.md:46 requires early-comma values to be caught, and rule-trace.md:29 shows one that is not. But "exempt only when the whole value is one reference", taken literally, breaks plan:64 (see New Evidence 3). The fix needs a reading rule as well.
4. **Digit-bearing lists: conceded on both parts.** Variant 1 has no such case. "Letters then optional trailing digits" is also the wrong fix: it quiets a value shaped as two letters, comma, letters, digits, plain and quoted. That is a very ordinary password shape and the fault this issue reports. A fixed list of names keeps it flagged. The cost is that `id,col1` stays a false alarm, which must be a stated limit.
5. **V1-F1 cost: conceded that it was understated; the digit-or-symbol test is withdrawn.** It still flags prose such as `the access_token is read-only` and `is single-use`. A digit-only test still flags `is base64-encoded`. Only colon and equals adds no flags on prose with "is", which is what source.md:46 asks. The price is real: an underscore name plus "is" plus a real password stays missed, as today. plan:20 names no joining word for underscore names, so this narrows it and the coordinator should be told.
6. **S-001 and X-001: conceded, merge both.** Round 1 already asked to keep Variant 2's full paths, which is a merge. On X-001 both statements are true of different things: the five criteria are mapped, and the matrix (reviewer-2.md:8-20) has no row for source.md:7, 11, 30-31 or 38.

#### Updated Assessment of Variant 2

- **Stronger than Round 1 said.** V2-F1 is a real Blocking finding that Variant 1 cannot replace, and its advocate's fixed list is the better fix. Its concern for new misses is right and applies to every exemption.
- **Unchanged.** The card itself misses F1, F2, F4, F5 and the grouped numbers of F3. V2-F2 is Medium, which its own advocate now accepts. The "Drift" labels do not apply before execution.
- **Correct about a citation.** V1-F3 cites source.md:22, a blank line. The merged card should cite source.md:21 and 46.
- **Still open in its fixes.** The bullet case (1 above) and the whole-reference rule (3 above) are not safe as written.

#### New Evidence

I ran a throwaway inline prototype of the plan's rule and of the competing fixes. It is my reading of the plan, not finished code. It wrote no file and printed only made-up shapes and counts. The reading rule at the end of item 3 was not run.

1. **Saved issues cannot settle any of this.** 687 issues, 51,902 lines by my split: 11 lines held by the old scanner, by the planned rule and by each of the five fix combinations I ran. No line has an underscore name followed by "is"; 5 have one followed by a colon or equals sign. Made-up tests must carry the proof.
2. **Mark stripping.** Bullet asterisk plus a password ending in an asterisk: quiet under "strip any" and under "unclosed before the name", flagged once the mark must touch the following text.
3. **Whole-reference rule.** Taken literally, it newly flags `DB_PASSWORD=$(cat file)` and `API_TOKEN=<your token>`, because an unquoted value ends at the first space (plan:33), and `DB_PASSWORD="$PREFIX$SUFFIX"`, which is two references. It also flags `DB_PASSWORD=$DB_PASS` inside a code span unless the closing mark is stripped first. So: strip marks first, read an unquoted `$(`, `${` or `<` to its closing mark on the same line, and exempt a value made only of one or more references.
4. **Code after underscore names.** `access_token = get_token()`, `access_token: string` and `max_token = 4096` are also new flags. Neither debated card lists them; the first-tier card notes the function-result case (reviewer-2.md:35). They look like real assignments, so exempting null and None covers only part of the class. State the rest as a limit.
5. **Local file for issue numbers.** plan:82 says the package is pushed, and the project rules always stage `.dev/tasks/`, artifacts included. A "local file" under `./artifacts/` would therefore not stay local. Print the numbers to the screen only.

#### Final Position per Point

Every new exemption below needs a quiet test and a catching test beside it. "Limit" means a sentence added to plan Task 4 (plan:96).

| Point | Superior variant | Grade | Final fix |
|---|---|---|---|
| S-001 | merge both | | Variant 1's example and fix per row, Variant 2's full paths and evidence. |
| S-002 | 1 | | Drop the class column; keep the scope record as a Note. |
| C-001 | 1 | Blocking (Decision) | Quoted and underscore-joined names: colon and equals only. Limit: underscore name plus "is" stays missed; tell the coordinator. |
| C-002 | 1 | Blocking (Decision) | Before the list test, strip a trailing quote, backtick or asterisk mark (and punctuation after it) only if the same mark stands unclosed before the name and touches the text after it. |
| C-003 | merge both | Blocking (Decision) | Keep strictly grouped numbers quiet after removing end punctuation. Allow a short fixed list of digit-bearing names, also as a piece of a joined name. Limit: other names with digits, such as `id,col1`, are flagged. |
| C-004 | 1 | Blocking (Decision) | Exempt a whole unquoted null, none, true or false. Keep plan:43 in all three marks, reword plan:45, and put the quoted phrase or command to the coordinator as a limit. Limit: code assigned to underscore names is flagged. |
| C-005 | 1 | Blocking (Decision) | Exempt only a value made wholly of references or placeholders, read to the closing mark on the same line, after mark stripping. Add a catching test for a value that only starts like one. |
| C-006 | 2 | Medium | The log holds counts and verdict totals only; issue numbers go to the screen, not to a file in the package (plan:74, 82). |
| C-007 | 2 | Note | True of the first-tier matrix; no plan change. |
| C-008 | merge both | Note | Authorised by plan:20. Keep the caveat that the comment was not checked on GitHub, and record that "is" after a quoted name goes past its words. |
| X-001 | merge both | | Five criteria mapped; some body instructions not in the matrix. Mapped does not mean met. |
| X-002 | 1 | | Classes are for finished work (sc-reflect-protocol/SKILL.md:39-40). Do not carry over the "Drift" counts. |
| A-001 | merge both | | Qualify: fix what can be told apart by shape; otherwise a written limit, with the coordinator's yes where it narrows a requirement. |
| A-002 | merge both | | Reject: two proposed fixes (strip any mark, trailing digits) each opened a miss when run. |
| A-003 | merge both | | Qualify: numbers, field lists and commands in sentences rest on source.md:46; code literals rest only on plan:20. |
