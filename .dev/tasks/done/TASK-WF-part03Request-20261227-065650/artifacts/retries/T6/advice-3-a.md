model: claude-sonnet-5-6 family: claude rung: top launch: sonnet
outcome: ready
| AC | why earlier attempts missed it | change to make |
|---|---|---|
| T6.AC1 | Not missed: review-2.md:2 records it as met. | Leave `tests/test_arm_b_purity.py` as it is. Re-run it with the suite. |
| T6.AC2 | The last fix narrowed sentences one at a time, and the new capitals limit and the untouched "any line" sentence were still wider than the code (review-2.md:7, review-2.md:8, attempt-2.md:43, attempt-2.md:45). The reviewer's suggested wording is also still too wide: a lone `NO FINDINGS` is readable (reply.py:261-262). | Re-check the whole arm B section and apply the sentences in the steps below. |
| T6.AC3 | Not missed: review-2.md:4 records it as met. | After the edit, save the test, lint, verify-sync and ruff runs again. Keep the quoted `make test` answer. |
| T6.AC4 | Not missed: review-2.md:5 records it as met. | Recount the added, deleted and total lines and repeat the scope check. |
| T6.AC5 | Not missed: review-2.md:6 records it as met. | No change. Keep the saved failing run. |

differs-by: every sentence in the arm B section is treated as unproven, not only the flagged ones, and no wording (the reviewer's included) goes in until a made-up input has tried to break it.

steps:
1. In `LEFT-OUT-RULES.md`, replace the D2 line with: "D2: the find prompt asks for today's finding line with `safety=y` or `safety=n` directly after the `chk=` value. The record keeps a `safety_tag` only when the raw lines hold exactly one `safety=`, its value is `y` or `n`, and it is the next key after the first `chk=` on the finding's first line (a `chk=` after white space counts, also inside a quoted value). A record without it counts as tagged for protection; no true is stored for it."
2. Replace D4 with: "D4: blank lines and bare code-fence lines (three backticks, alone or followed by letters) are skipped. After a finding line, a further line that is no finding line is that finding's continuation, added to its raw lines and its text, unless it makes the reply unreadable. Unreadable are, among others: a line before the first finding (for a lone `NO FINDINGS` see D3); a continuation that starts with a finding id, or with a criterion id followed by a finding id, or that holds `chk=` followed by four readable answers; a repeated finding id; an empty reply; and `NO FINDINGS` with a finding."
3. Replace D5 with: "D5: each find record carries its raw lines. Protection scans them with two kinds of text taken out: the path that opens the `at=` value (a name with a slash or a dot in it, or `name:line`), and every `name:line` whose name holds a slash or a dot."
4. In D6, replace everything before "The words of a phrase" with: "D6: a word of the list matches, in either case: at the start of a word (`_` separates words); at a change from a small to a capital letter; directly after a capital letter when the word there starts with a capital followed by a small letter (`HTTPToken`); or directly after one of the prefixes `un`, `in`, `de`, `non`, `mis`, `over`, `re`, where the prefix starts a word (in either case) or is written `Un`, `In`, `De`, `Non`, `Mis`, `Over`, `Re` directly after a letter (`isUnauthorized`, `HTTPUnauthorized`). Letters may follow it." Keep the rest of D6.
5. Replace D11 with: "D11: arm B's outcome is `blocks` when a finding is `kept` or a protected finding is graded `blocking`; else `cannot-verify` when any finding, disproved ones included, cites a forbidden folder; else `does not block`."
6. Keep D1, D3, D7, D8, D9, D10 and D12 as they are.
7. Replace the first known limit with: "In a find reply, a line before the first finding that is not blank and not a bare code-fence line makes the reply unreadable, except a `NO FINDINGS` that is the only such line in the reply. In a disprove reply, every line that is not blank and not a bare code-fence line must be a readable ruling line; one that is not, for example an opening sentence, makes the reply unreadable."
8. Replace the safety tag limit with: "A safety tag written directly after the finding's own `chk=` value is dropped when an earlier quoted value holds `chk=` after white space. The finding is then protected."
9. Replace the word list limit with the text below. Do not write "all capitals behind capitals is not matched", because `UNAUTHORIZED` is matched through the prefix `un`.
   "The word list is English. A wording with no listed word, in English or another language, is not matched; neither is `DBPASSWORD` or `DBpassword`. A finding with no match is not protected unless the safety scan or the tag rules of D2 and D8 protect it."
10. Replace the remaining five limits with these, in order:
    - "A renamed file cited by its old name selects no block, unless the change also has a file now under that name."
    - "A `disproved` quote is only looked up. Nothing checks that it contradicts the finding, and two characters such as `==` are enough when they are found."
    - "A `kept` ruling needs a non-blank `trigger=`, `path=` and `wrong=`, and a line the change added. A path without a line, or whose line or range holds no added line, is `unproven`. Nothing else about the words of `trigger=` and `wrong=` is checked."
    - "A `kept` line that lacks a field and holds a quote mark inside `trigger=` or `wrong=` makes the reply unreadable instead of `unproven`."
    - "In `path=`, code marks around the file name alone (the name in backticks, then `:2`) make a disprove reply unreadable."
11. In `ftd/protect.py`, the comment above `_PREFIX` still says "a lower-case letter", but the pattern now accepts any letter. Change those words to "a letter".
12. Before committing the text, run each changed sentence on a made-up input, including the case that should break it, and save the output under `./artifacts/`. At least:
    - `UNAUTHORIZED` matches; `DBPASSWORD`, `DBpassword` and `HTTPunauthorized` do not.
    - A lone `NO FINDINGS` is readable; a fence line with extra text is not skipped.
    - `Dockerfile:3` in the claim stays in the scanned text.
    - A `kept` range holding one added and one unchanged line passes; a blank `trigger=` is `unproven`.
    - A quoted `chk=` before the real one drops the tag.
    - A renamed file cited by its old name selects nothing.
13. For the coordinator, not part of this task (no code change, no issue): `anchor="see chk=1" safety=n chk=n,n,n,n` keeps `safety_tag` false although the tag is not after the real `chk=` value (reply.py:249-251), which is looser than plan decision D2. I found this and everything above by reading the code; I ran nothing.
