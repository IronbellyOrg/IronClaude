model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: GPT spawn path none verified
outcome: ready
| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T12.AC1 | Not missed. Both reviews mark it met (review-1.md:3, review-2.md:4). Both attempts failed on scope, not on an AC (review-1.md:7, review-2.md:8 `ac=scope`). The same run-on shape that broke the credits also appears in a role row: one row gives the roles of two pull requests and lists their changes together (attempt-2.diff:192). | Give each of #901, #933, #949, #950 and #954 its own record or row: one source, one role, one deciding sentence read live in this run. Never state the roles of two pull requests in one sentence. |
| T12.AC2 | Not missed. Met (review-1.md:4, review-2.md:5). The K-1 queue record was kept through the repair. The minor findings were left open: the S-252 note was never added to the register-note queue (review-1.md:9), and the queue record still names only S-247 and S-248 (live read of change-feed.md line 649). | Keep the attempt 2 decision that the rule stands, with the quoted `WORKER-CONTRACT.md` text at the pin. Queue K-1 for Task 16. In the register-note queue record, name S-247, S-248 and S-252. |
| T12.AC3 | Not missed. Met at the gap 15 coverage text (review-2.md:6). But the sentence added to that coverage text also credits two pull requests jointly with "they add skip reasons and reads" (attempt-2.diff:164). The per-cycle reads are the exact claim that was wrongly credited (review-2.md:8). | Recompute the four roll-ups from the claim rows. In coverage text, credit only what the blame table supports, one pull request per sentence. Leave the per-cycle reads out of gap 15: no G15 sub-claim is about reads. |
| T12.AC4 | Not missed. Met (review-1.md:6, review-2.md:7). Each spot repair forced a rebuild of the T12 hash line (review-2.md:8 "rebuild the T12 hash line"). The edited register rows also still miss read times: S-203 has no 2026-11-30T23:06:16Z (attempt-2.diff:28), S-247 and S-248 have no 23:23:15Z (attempt-2.diff:38, :39), as review-1.md:8 asked. The bare `dispatch.py` is also still there (attempt-2.diff:217, review-1.md:10). | Fix all the review-1 minor findings in the first pass. Run the attribution check (step 7) before the single hash line, so the T12 line is written once and never rebuilt. |

differs-by: Who is credited with which change is decided before any text is written, from a `git blame` table at the pin (line, then commit, then pull request) recorded in the S-253 note. Each pull request's credit is written as its own sentence. Every changed sentence is checked against that table once, after the last edit. Earlier attempts took credits from the pull request text and evidence files, then patched single spots after each review (review-1.md:7, review-2.md:8).

steps:
1. Follow /tmp/impl761/exec-preamble.md: read PLAN lines 194 to 206 and 18 to 29, `A/change-feed.md`, `A/evidence-other.md` and `A/new-sources-screen.md`, and the gap-12, gap-13, gap-15 and gap-16 sections and the register. Run the start check against the last line of `A/draft-hashes.txt`.
2. Do the reads the task names, all with `date -u` read times:
   - the `WORKER-CONTRACT.md` text at the pin;
   - #901, PR #933, #949, #950 and #954 (body and comments);
   - `git diff 44e877319 02076ed80ce47ac078d15bfacec47827b6722953 -- src/superclaude/cli/issue_watch/audit.py src/superclaude/cli/issue_watch/cycle.py`;
   - the recorded searches of gaps 13 and 15, once each.
3. Before writing any text that credits a change to a pull request, build the blame table. Run `git blame -L <a>,<b> 02076ed80ce47ac078d15bfacec47827b6722953 -- <path>` for every line range the new text will credit, at least:
   - `src/superclaude/cli/issue_watch/audit.py` 86 to 90;
   - the `cycle.py` re-arm lines you cite (1027 to 1062);
   - `cycle.py` 1101 to 1108, if any read is mentioned;
   - the `WORKER-CONTRACT.md` lines 83, 124, 133, 157, 171 to 182 and 325.

   Map each commit to its pull request through the register rows: `92337992f`, `a7697c957` and `8a4d6046f` to #944 (S-243); `d50de8e6e` to #946 (S-245); `c48c786af` to #933 (S-174). Add the table (line ranges, commit, pull request, read time) to the Task 12 part of the S-253 note. It is the only source for any credit.
4. Writing rule for the draft and for the quoted text of feed records:
   - Each sentence that credits a change names exactly one pull request, and only lines the table puts on that pull request's commits. Example: "PR #944 (S-243) added four exit-0 skip reasons (`audit.py:86` to `:88` and `:90`)." then, as a separate sentence, "PR #946 (S-245) added `implement_mover_unauthorized` (`audit.py:89`)."
   - Never write a list like "X adds A and Y the B and C".
   - Leave facts that bear on no G15 sub-claim (the per-cycle reads, the Status-events read) out of gap 15 entirely, including the PR #944 and PR #946 cover-items row and the coverage sentence.
   - The source column of a feed record names the S-row of every pull request its text credits.
5. Fix the review-1 minor findings as you go:
   - The S-203 read-time column includes 2026-11-30T23:06:16Z.
   - The S-247 and S-248 read-time columns include 2026-11-30T23:23:15Z.
   - Every register row you edit has a read-time column that covers every read time the draft or its note cites for it.
   - The register-note queue record names S-247, S-248 and S-252.
   - New text names `src/superclaude/cli/issue_watch/dispatch.py` (S-186), never a bare `dispatch.py`. For any other new file name, check `git ls-tree -r --name-only 02076ed80ce47ac078d15bfacec47827b6722953` for more than one match, and write the folder if there is more than one.
6. Recompute the roll-ups of gaps 12, 13, 15 and 16 from their claim rows. Write the roles of #901, #933, #949, #950 and #954, each with its quoted deciding sentence. Write the K-1 queue record for Task 16. Append the `change`, `no change` and `queue` records.
7. After the last draft and feed edit, and before the hash line, run the attribution check:
   - Grep the four gap sections, the register rows you edited and the T12 feed records for `#9[0-9][0-9]|PR [0-9]|[0-9a-f]{9}`.
   - For each hit in a sentence you added or changed, split the sentence into clauses and list each pair (pull request, thing credited).
   - Confirm each pair against the step 3 table. A pair the table does not support is rewritten as its own one-pull-request sentence, or removed.
   - After any rewrite, re-run the whole check, not just the fixed spot.
8. Write the single `T12` hash line as the last action, then confirm the file has exactly one `T12 ` line and that it equals a fresh script run.

Files I read:
- /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/retries/T12/review-2.md
- /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/retries/T12/review-1.md
- /home/coder/workspaces/worktrees/IronClaude/issue-761/.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/retries/T12/attempt-2.diff

I could not run git, so the blame result for `cycle.py:1101` comes from review-2.md:8. Nothing I read contradicts it. The live draft line 1687 confirms the misleading wording, and the live change-feed.md record 596 repeats it.
