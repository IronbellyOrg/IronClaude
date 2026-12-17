# Debate 1 critique from C (2026-11-27)

What I ran to re-check (all read-only): `git show origin/master:` on `cycle.py` (975-1000, `STALE_AGE_S`), `predicates.py`, `WORKER-CONTRACT.md` (grep for "any level", "unknown", `src/superclaude`, `writes no worktree record`), `tests/issue_watch/test_cli.py` (test names and lines); `gh api .../issues/534/comments` filtered for the claim marker; `gh issue view` for #770 #773 #775 #776 #777 #816 #900; `gh issue view 534 --json projectItems`; `git log --oneline HEAD..origin/master | wc -l`; `ls -l` of the pre-push hook files.

## Critique of draft A

**Strengths over C**
- Found the live Project item for 534 (Status `Backlog`, Pipeline `Full Submit`, Approved empty). I confirmed Status is Backlog (`gh issue view 534 --json projectItems`). This kills C's fallback ("read the Project fields Pipeline and Status when the claim line is missing"). C missed it.
- Fix item 7 (retitle the bullet so it does not say "after a `--pipeline none` claim" only) is real: master line 300 says the duties apply to a claim at "(any level)", while the bullet's own title says `--pipeline none`. C missed this.
- Larger, correct overlap table (#770, #773, #775, #776, #777, #900 all exist and match the one-line descriptions I checked) and a "fresh reader test" acceptance check. Catches that the memory note `issue-pipeline-duties-accepted` ("duties deleted by PR 682") is stale (the section is on master line 298).
- Pass check `grep -c 'src/superclaude' WORKER-CONTRACT.md` prints 0: verified true on master.

**Weaknesses**
- Misses the self-heal path: A's 4.1 and Done-when item 6 say the watcher "never retries" `unknown` and treat it as final. False in part: `cycle.py` `_examine` (master 981-994) reads the issue's comments for the claim marker `<!-- sc:issue:claim -->` and moves an `unknown` entry to `claimed` (T-10) if one was posted after `pending_at`. 534 has 0 such comments, so it is stuck today, but the contract text A asks for ("will not retry it") would be wrong for a claim that finishes later. B has this; C and A do not.
- Does not say the 534 session is alive and doing other work as a decision input, only "NO until proven otherwise". Its Open option (b) ("owner runs reset ... also needs Status moved back") is fine but never mentions that `reset` while the terminal lives starts a second Full Submit agent as strongly as B does.
- Part B (status change) pass check says "existing keys unchanged" but does not name the three tests in `tests/issue_watch/test_cli.py` that pin the status JSON key set and the retry-only-with-operation-id rule (`test_status_json_has_exactly_the_design_fields` line 893, `..._retry_lists_only_unknown_entries_with_an_id_and_a_cwd__ac9_fr015` line 1036, `..._no_command_when_no_valid_prompt_is_kept__r23` line 1023, on master). A says "UNVERIFIED how strict that shape is". B settled it.
- Says the poll runs "every two minutes". The cron is every minute (`crontab -l`, flock, `run-all`); audit cycles are about 2 minutes apart. Ambiguous for a blind reader.
- Length and bloat: sections 2.3 and 2.4 list nine issues (#773, #775, #776, #777, #900) with weak relevance ("not read in detail", "peripheral"). A blind agent cannot tell which three matter (#819, #788, #772/#774).
- Item "claimed list: four stale" is right (517, 597, 703, 751; 703 closed 2026-11-26T19:05Z), better than B.

## Critique of draft B

**Strengths over C**
- The marker self-heal (1.5), verified by me: `_examine` lines 981-994, `CLAIM_MARKER` in `predicates.py:14`, 534 has 0 marker comments, 703 has one (2026-11-26T16:12:06Z). C wrote "INFERRED: it never retries", which is incomplete.
- Names the status tests that pin the JSON key set (lines 893, 1023, 1036 on master: verified) and says Part B changes pinned behavior on purpose. C marked this UNVERIFIED.
- Same Backlog finding as A; explicit rule "do not read live Project fields as launch values".
- Notes the 24 h stale window (`STALE_AGE_S = 86400`, master `cycle.py:46`, verified): 534 appears under `stale` only after about 2026-11-28T03:26Z, still without level or stage.
- Notes #816 (W8 alert after three bad cycles) would not catch this because every cycle exits 0. Good overlap C lacks.
- Verified the L2 hook files exist (`ls`: `pre-push` and `pre-push.launch-level`, both 2026-11-17). C and A left that UNVERIFIED.
- Step 0 (owner decision before any diff) is a good guardrail against an agent editing first.

**Weaknesses**
- "Section 'Issue pipeline duties' starts at line 292 ... lines 292-303" is wrong on master: the heading is line 298 and the adoption bullet is 302. Small but it is a citation a blind agent will use. A has 298 right.
- Pins bullet must keep the phrase `writes no worktree record`: true of the negative test on the checkout (line ~3254 text replace). Good, but B asserts it for master "about lines 3290-3302" with "about"; fine.
- B's "Must NOT" forbids editing the "Status to command" bullet, which is safe, but it never offers the contract-line fix for the "after a `--pipeline none` claim" title that A found. So B's edit would leave a bullet whose title says `none` only.
- Calls the 703 warning "a warning, not a block" and does not list 703 as a stale `claimed` entry (lists 517, 597, 751). 703 is CLOSED (verified), so B undercounts by one.
- Very long and several paragraphs repeat the same fact three times (1.4, 2.1 item 5, Pick-up "Do not trust a single source"). Costs a blind agent attention.
- Recommends (A) leave things and "(b) a person closes or redirects" 534's session. Fine, but does not mention that the Approved field being empty (A and B both found) may mean the go for Full Submit has lapsed, other than in "Broader implications". Acceptable.

## Disagreements between A, B and C (my evidence for which is right)

| Point | C said | A / B said | Who is right |
|---|---|---|---|
| Fallback source when the claim line is missing | Read Project fields Pipeline and Status read-only | A and B: never use live Status as the launched stage; ask the owner | A and B. `gh issue view 534 --json projectItems` shows Status Backlog now, launch used spec. C's contract wording would give a wrong stage. |
| Does the watcher ever retry `unknown` | "never retries" (INFERRED) | A: never. B: clears itself when the claim marker appears | B. `cycle.py` master 981-994 (T-10). A and C both overstate. The contract wording must not say "never leaves unknown". |
| Ship gate | Open (installed and master True) | A and B agree | All agree; C's line number for the installed file is verified; first-run.txt is stale in all three. |
| 534 session alive | Alive, reused for 409 work | A: alive and reused; B: alive, reused | All agree. |
| Bullet title | Not noticed | A: title says `none` only, section says any level | A. Master line 300 "(any level)". C and B miss it. |
| Stale `claimed` entries | 517, 597, 703, 751 | A: same four; B: three | A and C. 703 is CLOSED (gh) and `claimed` in `dispatch.json`. |
| Contract adoption bullet line | 296 checkout, 302 master | A same; B: section 292-303, bullet 302 | Bullet 302 correct everywhere; B's section start 292 is wrong (298). |
| Whether `status` change is safe | UNVERIFIED | A UNVERIFIED; B: it changes pinned tests | B. Three named tests in `tests/issue_watch/test_cli.py`. |
| Should the coordinator read the kept claim line first | Yes | A and B yes | Agreed. |
| Should the PR touch the adjacent "Status to command" bullet | Open (O3) | A silent; B forbids | B's rule is the safer default; C should have decided "do not touch it" (see #772). |
| Poll interval | Cron every minute | A says every two minutes | Both partly right: cron fires every minute, cycles appear about 2 minutes apart in `audit.jsonl`. Draft should say both. |
| Orca terminal still alive/doing other work: whether to type into it | Do not type into it | B same; A silent | C and B. |

## The 3 weakest points of my draft C that A or B handle better

1. **C's recommended fallback (read live Project fields) is wrong** for stage, as shown by 534's Backlog Status. A and B both found it by reading the live Project item; C never ran that query. This is a decision-changing error in C's "Done when" item 1(b).
2. **C says the watcher never relaunches or retries `unknown` and tells the agent to report it as stuck**, missing the marker self-heal (B 1.5). A contract sentence written from C would be partly false once a claim posts its marker.
3. **C leaves the `status` change risk as UNVERIFIED and misses the bullet-title mismatch** and the L2 hook file check. B names the three pinned tests and the 24 h stale window; A found the `any level` vs `--pipeline none` mismatch; B verified the hook files exist. C's optional Part B and Done-when item 6 are therefore less actionable than B's.

Also worth stealing: A's "fresh reader test" and B's "Step 0, owner decision before any diff". C's overlap table is the most compact but should add #816, #770 and drop nothing else.
