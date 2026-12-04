7f0db9cfda7bae4302e83cc83fb9d3bcf26749ac
# Probe for review r1-1 (Task 26)

## family uref (F1.1, F1.3): U-number references
command: grep -n -F -e 'U-06' -e 'U-07' -e 'U-08' -e 'U-09' -e 'U-10' .dev/issues/761/gap-coverage-761.draft.md
before:
2175:- Out of reach: the contents of the 18 IronbellyGroup repositories, their Projects an
2181:- Out of reach: as I-15; a writer of the file in a Coder file that the path filter di
2191:- Out of reach: the host logs; the labelled counts of the other three repositories (U
2233:| U-06 | ClickUp: the destination "A ClickUp message" of #816's alert (`E1-ryan.md:12
2234:| U-07 | IronOrca issue bodies: the 8 open issues were read by title; #10 and #13 onl
2235:| U-08 | IronbellyGroup repositories: pull requests, file contents, Projects, the `Ap
2236:| U-09 | whether another file of the Coder tree writes `issue-watch-defaults.json` (t
2237:| U-10 | the owner's other hosts: `owner_account_id`, the approvers files, `approval_
command: grep -n -F -e 'none of them raises' .dev/issues/761/gap-coverage-761.draft.md
2224:Every fact the draft leaves unverified, each with the check that would settle it. Col

## family ulist (F1.2)
command: grep -n -F -e 'UNVERIFIED' .dev/issues/761/gap-coverage-761.draft.md (count of lines; the list is the U table in search-scope)
before: 146 lines

## family prior (F2.1)
command: grep -n -F -e 'PASS1' -e 'COVERAGE.md' .dev/issues/761/gap-coverage-761.draft.md (lines 2100 to 2270 only)
before:
2154:- Planning documents read: the Iteration 3 stories and epics (Grep for `pace|per day|
2174:- Planning documents read: the Iteration 3 stories and epics (Grep, entry), `.dev/rel
2190:- Planning documents read: PASS1 (S-25) and COVERAGE.md scope (S-24), the findings fi
2220:The earlier research of 24 Nov 2026 is used as `prior scope reused` for what was sear

## family gap4-stale (F3.1) and timestamp (F3.2)
command: grep -n -F -e 'One precedent exists' -e 'precedent of #805' -e '01:00:36Z' .dev/issues/761/gap-coverage-761.draft.md
before:
565:- "716 also asks to build parts of the 655 design while requirement R38 says none of i
604:| #796 (C15, S-154), #798 (C17, S-155), #803 (C22), #804 (C23), #805 (C24, S-111), #80
629:- Options, from the review on #716 (S-100, 2026-11-24T14:23:00Z) and the precedent of 

coupled sites: the lines listed above; the gap 13 and gap 14 entries hold PASS1 call wording but are outside the sections this task may change, so they stay

## after (fix pass 1, appended; the lines above are unchanged)

### family uref (F1.1, F1.3)
command: grep -n -F -e 'U-06' -e 'U-07' -e 'U-08' -e 'U-09' -e 'U-10' .dev/issues/761/gap-coverage-761.draft.md
after:
2175: ... Orca registration (U-08); other files of the Coder tree (U-09); other hosts (U-10).   (was U-09, U-10, none)
2181: ... a Coder file that the path filter did not select (U-09).   (was U-10)
2191: ... the host logs (U-11); the labelled counts ... (U-26); the ClickUp destination of #816's alert (U-06).   (was U-07)
2233 to 2237: the U-06 to U-10 rows, unchanged (ClickUp, IronOrca bodies, IronbellyGroup, Coder tree writer, other hosts)
command: grep -n -F -e 'none of them raises' .dev/issues/761/gap-coverage-761.draft.md
after: no match (the header at 2224 now reads "no unverified fact raises a verdict in the final entries; U-21 records one that did before this task corrected it")
Every other U-nn reference of the section re-checked against the table: U-01 (2146), U-03 and U-04 (2155), U-03 (2161), U-13 (2187, 2215), U-26 (2191), U-05 (2200), U-24 (2207), U-27 (2220), U-14 and U-02 (spot check): all point at the row that holds the fact.

### family ulist (F1.2)
command: grep -n -F -e 'UNVERIFIED' .dev/issues/761/gap-coverage-761.draft.md (count of lines)
after: 152 lines (146 before; the new rows and the reworded header use the word); the U table now runs U-01 to U-45. Rows added: U-29 gap 18 search for the step that makes the one local commit; U-30 which reading #790's author meant; U-31 where "decision 1" is written; U-32 #788 and WC-6; U-33 who gave the #727 answer; U-34 the #698 assignee branch; U-35 `escalation.py:137` and the #757 mailbox line; U-36 live all-stage run and the #717 overlap; U-37 `result.md` of #895 and #611; U-38 unread GraphQL and `github.py`/`generate.py` lines; U-39 issue template text; U-40 #776 re-approval step; U-41 which role gets the closeout hand-back; U-42 #816 and `day_cap` skips; U-43 owner of Coder#515; U-44 XLINK-01 line 20 on the launch prompt; U-45 #823 and #900 section 3. Extended rows (same fact, same check): U-01 (sleeping coordinator wake), U-10 (merge automation), U-11 (#891 host store), U-12 (#891 board state), U-13 (more title-only reads, I-09 hits, register rows with a partial read), U-14 (#571), U-20 (PR #432), U-24 (findings of #775 and #776).

### family prior (F2.1)
command: grep -n -F -e 'PASS1' -e 'COVERAGE.md' .dev/issues/761/gap-coverage-761.draft.md (lines 2100 to 2270 only)
after:
2154: ... PASS1 (S-25, line 21; `prior scope reused`) ... COVERAGE.md lines 259 to 273 (S-24; `prior scope reused`)
2174: ... COVERAGE.md lines 275 to 289 (`prior scope reused`) and PASS1 line 22 (`prior scope reused`)
2190: ... PASS1 (S-25; `prior scope reused`) and COVERAGE.md scope (S-24; `prior scope reused`)
2220: `COVERAGE.md` (S-24, `prior scope reused`; ...) and `PASS1-comments-and-new-issues.md` (S-25, `prior scope reused`; ...); the four 24 Nov verdict words are gone: "No verdict word of either file is copied (FR-4.7)"
command: grep -n -F -e 'Fully covered' -e 'Not covered' .dev/issues/761/gap-coverage-761.draft.md
after: no match

### family gap4-stale (F3.1) and timestamp (F3.2)
command: grep -n -F -e 'One precedent exists' -e 'precedent of #805' -e '01:00:36Z' .dev/issues/761/gap-coverage-761.draft.md
after: no match. 565 now reads "Six items of #716 carry an item-level owner ruling ... (#796, #798, #803, #804, #805, #806 ...); #805 (C24) is one of them"; 629 reads "and the six closed items that carry owner rulings (#796, #798, #803, #804, #805, #806)"; 632 reads "as six items were (#796, #798, #803, #804, #805 on 2026-11-25, and #806)"; 604 reads "#803 2026-11-25T01:00:35Z".
command: gh api repos/IronbellyOrg/IronClaude/issues/803 --jq .closed_at
after: 2026-11-25T01:00:35Z
