sha256 of the file the reader was given: c57db48a2145144eaeea9b467ebf7999d66a15126936eaa4f6bbb55868deee58
reader prompt: ./artifacts/reader-prompts/final-review-read-1.md

TO: team-lead
Read of refs/review.md against the code: no sentence states something the code contradicts (A: none). Two small omissions (O), none complete-claiming. Details below.

DISAGREEMENTS (A and O)

A (text states something wrong): none found.

O1. Line 11, "Exit 0 is PASS." The code in ledger_cmd.py:13 and :109 gives exit 0 for PASS, 10 for REVISE and 11 for ESCALATE. The text names only exit 0. It does not read as the whole rule, but the two other exits are not stated.

O2. Line 13, "The driver counts a row at the strictest category among its members' reports". review.py:261-263 `strictest` falls back to the row's own stored category when a row has no members. The text omits the fallback. A row with no members is not produced by `merge_round` (ledger.py:202-232 gives every row members), so this is a code path only.

NOTES (N)

N1. Line 3, "At most three rounds run." The cap is the ledger's `cap_reviews` (qa.py:123-125). 3 is only the default: `merge --cap` defaults to 3 (merge_cmd.py:64-70), `qa.CAP` is the fallback (qa.py:27). The text's own merge command passes no --cap, so 3 holds as written.

N2. Line 19, the `accept-findings` token. `parse_line` (brief.py:451, 507-512) also refuses any token that is not `links:L<digits>` or `plan:L<digits>`, with E-ITER-APPROVAL-REFUSED, before `acceptance_problems` runs. The text covers this only under "approval-line format".

WHAT HELD (compared, equal)

Line 3: waves 4 for links and 9 for plan (qa.py:26); the cap (qa.py:27, 120-140); the driver only reads the ledger.
Line 5: all six E-ITER-LIVE-STALE conditions, exit 4, and no others (qa.py:62-81, iterplan.py:1905-1910). The condition list is complete.
Line 7: step order cap, plan staleness, candidate parts, preflight, overwrite check, then reads, candidate, fix map, stub, prompt, registration (iterplan.py:1896-1975). Link-side refusals, all exit 1 (qa.py:156-180). Missing PLAN.md is exit 1 (qa.py:146-155). E-ITER-OVERWRITE-REFUSED unless --rebuild (state.py:650-659). The result line carries ledger= and round= (iterplan.py:1983-1995). The fix map holds one `applied` line per open or regressed row named `<target>:L<n>` in a ruling in force (qa.py:191-210, rulings.py:82-101). The cap check runs before the staleness check. Exit 5.
Line 9: replacement, reset and `replaced` row semantics, all verified. The reset runs whenever the wave has any worker row, and abandons started and filled rows of wave 4 for links (workers.py:619-633, iterplan.py:1963-1964). The `replaced`-row stall comes at registration (workers.py:371-374). `worker --end-check` stalls only on a `replaced` row, else exit 1 (workers.py:589-596, iterplan.py:851-868). Its earlier exit-4 stops are E-ITER-OVERWRITE-REFUSED for an install change, a changed file or a new file (workers.py:499-536, state.py:687-705), and E-ITER-WORKER-STALLED for no start record (workers.py:479-481). `check qa` stalls when two or more worker ids have held the stub, in any state (iterplan.py:2055-2060, workers.py:636-642).
Line 11: merge flags --ledger --doc --round --report --out exist (merge_cmd.py:21-63). `ledger revise` flags --ledger --old --new --fixmap exist (ledger_cmd.py:36-60). The `ledger verdict` command exists.
Line 10: every refusal listed is in the code, in the same terms (review.py:31-33 FILL and HEADING, 38-98 parse_block, 105-142 check_finding, 152-197 check_report, 209-222 stub hashes, iterplan.py:2010-2094 for the exit-1 refusals and the flip).
Line 13: the unreadable cases, the ranking, `other` rows only accepted, and the accepted-at-cap rule with no PASS shown (review.py:233-264, 294-335).
Line 15: loop-hash inputs, so a ruling keeps the ledger (qa.py:89-99, state.py:296-317, PLAN_CONFIG_WAVE = 10).
Lines 17-19: the cap wait line and the `resolved_check` status (ledger.py:369-370, qa.py:111-140); `brief` and `ruling approve` check order (iterplan.py:2123-2164, 2242-2308); `refuse_while_blocking` format and exit 5 (review.py:399-411); `acceptance_problems` conditions and the order before the strict-row check (review.py:365-386); `E-ITER-REVIEW-STALE` for each state and the PASS-only staleness test (review.py:294-320, iterplan.py:2148-2164); plan-code checks present in `ruling approve` and absent in `brief`; `ledger defer` flags and no category check (ledger_cmd.py:74-91, ledger.py:385-395); `apply --approved` refuses while a strict row stands (apply.py:85).
Lines 21-23: `ends_4` and `ends_9` (state.py:809-847), the pass and accepted-at-cap definitions, and that an answered wait does not end the wave.

NOT VERIFIED / NOT READ

Gate labels G5 and G10 appear in code only in the `ledger_gate` docstring (review.py:324), so I confirmed only that the docstring matches. I did not read the `refs/cards.md` and `refs/links.md` content the text points to. I read tables.py, keys.py, panel.py, panel_cmd.py and findings.py only through their callers; the review verbs the text names do not call panel. live.py: only `stale_reason`, `_digest`, `reads_in_order` and `missing_plan_files`. I did not read the cards-path comparison on line 9 against the cards-side code beyond `_check_cards`, so "a restart after --take-over does not use up the one replacement" on the cards path is not verified.
-----
