d849b0c199616381fcc9702d2e6054240d3848e8
Review one task for spec compliance.

Task brief: ## Task 4: Audit every told sentence and matrix row for claims the driver cannot back (R-4 audit)

Create the stub `.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md` first (a heading, the method in two sentences and an empty table header: code, claim, driver site or "not built in this version", verdict, what changes), then fill it one row at a time. Read the `told` and `meaning` of every code in `src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json`, its row in `refs/errors.md`, the Error handling table of `SKILL.md` (about lines 105 to 115) and the code table and failure matrix of `docs/designs/sc-iteration-clickup.md` (rows about 817 to 880). For every sentence that claims one of: retries ("after its retries"), that nothing was written or sent ("nothing was written", "nothing more was written", "nothing was sent", "nothing is sent twice"), that something is "marked incomplete", that "the other changes went on", or "after the time shown", find the driver site (`scripts/iterclick.py`, `scripts/lib/clickup_api.py`, `scripts/lib/journal.py`, `scripts/lib/approvals.py`) that makes it true or false, and write the verdict. Expected verdicts, to be confirmed by reading, not copied: `E-CLK-READ` "after its retries" is false (only a GET 429 is retried once; `clickup_api.py` about lines 172, 186 to 195 and 216 to 223); `E-CLK-RATE-LIMITED` "after the time shown" is true (`iterclick.py` about lines 801 to 802 adds `retry_after`); `E-CLK-APPROVAL-STALE`, `E-CLK-NOT-APPROVED` ("so nothing was written") and `E-CLK-DELETE-REFUSED` ("nothing was sent") belong to steps S5 to S8 and the C-0 probe that this version does not build (`SKILL.md` lines 29 to 30 and 77 to 80), so the driver cannot confirm them; the design (page lines 751, 755, 800, 838) says the refusal comes before that step's first call, which backs "this step wrote nothing" and "no delete was sent" but not "nothing was written" for the whole run (a stop at S7 comes after S6 wrote); `E-CLK-WRITE-UNKNOWN`, `E-CLK-WRITE-FAILED`, `E-CLK-DRIFT` and `E-CLK-DUPLICATE-FOUND` get their verdict from the design or the driver, whichever builds them. Record the audit's open items (a sentence that the driver cannot confirm and that the plan leaves) as "design-backed, driver not built".

Acceptance criteria:
T4.AC1: `.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md` has no placeholder marker left, a row for every code whose told sentence or matrix row carries one of the claim words above (each row names a driver file and line, or "not built in this version" with the design line that backs it), and a final list "to change" naming each sentence that Task 5 will reword and each that is left.
T4.AC2: No file other than the audit is changed by this task.
Global constraints: - The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1d.md`; its evidence is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup-2.md`, section 5. Verify each cited line against the file before editing it: the verification's line numbers for `refs/return-contract.md` (151 to 156, 170 to 183) do not exist in the 127-line file; the real places are lines 50 and 52 and the blocks `handoff/features/*.md`, `cards/*`, `plan/*` and `handoff/*` (found by heading, not by line number).
- The driver is the truth: nothing under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` is edited, and neither is the planning skill (`src/superclaude/skills/sc-iteration-plan-protocol/`, `tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, or the history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md`, the new audit and the new result file.
- No size number is a limit anywhere: a count may appear only as a measured fact, and a closed list is compared by name. No em dash or en dash; plain English.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Both design copies stay byte-identical to each other (the tracked `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` and the untracked copy in the planning worktree); the public page `docs/designs/sc-iteration-clickup.md` differs from them on purpose (names left out) and receives the same text edits.
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`).
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch (Task 9). Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the project's pinned ruff (`uvx ruff@0.15.20`). No pull request is opened.
- Tasks 1 to 8 leave their edits uncommitted, so no task undoes an edit with `git checkout`, `git restore` or `git stash`; a temporary edit is made and undone with the Edit tool only, with `sha256sum` before and after.
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1d.md`.
- The plan review of C-1c fell back to one reviewer (finding M-5); the result file records that (Task 9). This plan's own review runs with full reviewers.
Start sha: d849b0c199616381fcc9702d2e6054240d3848e8
Diff against the start snapshot: diff --git a/.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md b/.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md
new file mode 100644
index 000000000..14ef2d7fc
--- /dev/null
+++ b/.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md
@@ -0,0 +1,63 @@
+# Audit of the told sentences and matrix rows (C-1d, Task 4)
+
+Method: every `told` and `meaning` of `src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json`, its row in `refs/errors.md`, the Error handling table of `SKILL.md` and the code table and failure matrix of `docs/designs/sc-iteration-clickup.md` (rows about 806 to 880) were read for a claim about retries, about nothing being written or sent, about something marked incomplete, about "the other changes went on" or about "after the time shown". Each claim was compared with the driver (`scripts/iterclick.py`, `scripts/lib/clickup_api.py`, `scripts/lib/gh_read.py`, `scripts/lib/state.py`, `scripts/lib/approvals.py`); where this version builds no verb that raises the code (S5 to S8 and the C-0 probe: `SKILL.md` lines 29 to 30, 62 and 77 to 80) the row says "not built in this version" and names the design line that backs the claim.
+
+| Code or place | Claim | Driver site, or "not built in this version" with the design line | Verdict | What changes |
+|---|---|---|---|---|
+| `E-CLK-READ`, told | "failed after its retries, so nothing more was written" | `scripts/lib/clickup_api.py:172` (a GET has two attempts), `:216-221` (only a 429 within `MAX_WAIT_SECONDS`, line 36, sleeps and retries once), `:186-195` and `:222-224` (a timeout, a network error, an unreadable answer and a 5xx raise on the first failure); on any stop the verb still writes its own result files (`iterclick.py:1008-1011`) | false: only a 429 within the maximum wait is retried; "nothing more was written" is true of ClickUp only | told becomes "A ClickUp read failed, so the run stopped there; run resume when ClickUp answers again." in the data and in `refs/errors.md` |
+| `E-CLK-READ`, meaning | "the run stops, at S9 as at every other step" | `iterclick.py:799-803` (`_as_stop`: a ClickUp error becomes a stop), `:3328-3340` (`_duplicate_scan` has no catch) | true (corrected in C-1c) | none |
+| `E-CLK-RATE-LIMITED`, told | "run resume after the time shown" | `iterclick.py:801-802` adds `retry_after` from `error.retry_at`; every raise of `rate_limited` in `clickup_api.py` (`:219`, `:253`) carries the retry time | true | none |
+| `E-CLK-WORKER-STALLED`, meaning | "failed twice, or the planning skill's worker verb refused" | `iterclick.py:2548-2573` (`_give_back`: the first failure of a job is given back once, the second stops; a refusal stops at once) | true | none |
+| `E-CLK-TEXT-CHECK`, told and meaning | "failed the rule shown twice" | `iterclick.py:2548-2557` (job 2 and `cause == "check"` raises the code with the first failure's item and rule) | true | none |
+| `E-CLK-PAGE-CAP` and its S9 note | "marked incomplete" in `SKILL.md:111` and design rows 493 and 819; "stop (in S9 a note only)" in design row 864 | `iterclick.py:3328-3335` (`_duplicate_scan`: a listing stopped by the page cap is not a stop; `scan` says it was incomplete) | true | none |
+| `E-CLK-RATE-LIMITED` code-table row, design row 865 | "stop (in S9 a note only)" | `iterclick.py:799-803` (`_as_stop`) and `:3328-3340` (`_duplicate_scan` has no catch): a 429 at S9 is a stop; `data/error-codes.json` has no `note_in_s9` on this code; `SKILL.md:111` says the same | false | Task 7 changes the kind cell to `stop` in the page and the tracked copy |
+| `E-CLK-READ` code-table row, design row 866 | "a GET failed after its retries; in S9 the duplicate scan is marked incomplete instead" | same sites as the row above, and `clickup_api.py:172, :186-195, :216-224` for the retries | false (retries; S9) | Task 7 rewrites the meaning cell and the kind cell in the page and the tracked copy |
+| Design failure-matrix row 817 (rate limit, HTTP 429) | "a read waits once ... and retries once; a `PUT` is not retried"; "a wait over 60 seconds: the stop" | `clickup_api.py:172` (writes get one attempt), `:216-221` (a GET waits and retries once), `:218` and `:253` (a wait over `MAX_WAIT_SECONDS` raises at once) | true | none |
+| `E-CLK-DRIFT`, told and matrix row 822 | "so it was left alone"; "that change is not written"; design lines 536, 698 and 1101 "drift and nothing is sent" | not built in this version (S6 to S8); design section 11.1 "Finding" (page 810) and matrix row 822 | design-backed, driver not built | none |
+| `E-CLK-DUPLICATE-FOUND`, told | "Nothing is deleted" | `iterclick.py:3242` ("deletes nothing"); `finish` only lists; no `DELETE` entry exists outside the C-0 probe | true | none |
+| `E-CLK-APPROVAL-STALE`, told | "so nothing was written" | the told sentence is about the approve-time check (S6 to S8), which is not built in this version (S5 to S8). `lib/approvals.py:35` holds the code, and `:59` (`_strip_bytes`: no block, two blocks or an end before its begin) and `:125` (`digest`: an owner file cannot be read) raise it; the built `preview` verb reaches both (`iterclick.py:2856` `approvals.digest`, `:2871` `check_codes_only_in_block` through `strip_block`) after it wrote `preview.json` and the owner files (`:2847`, `:2852`), so that path is a defensive refusal of a malformed own file and its step is not "nothing written"; design page 751 ("before its first call") backs "this step wrote nothing", not a whole-run claim (a stop at S7 comes after S6 wrote) | false as a whole-run reading; the sentence means no ClickUp write (a stop also writes `record.md` and `state.json`, page 1062); on the built `preview` path the sentence ("the files you approved have changed") does not describe the refusal at all (open item below) | told becomes "... so this step wrote nothing; ..." in the data and in `refs/errors.md` |
+| `E-CLK-NOT-APPROVED`, told | "so nothing was written" | not built in this version; design page 800 ("before any call") | same as above | told becomes "... so this step wrote nothing; ..." |
+| `E-CLK-DELETE-REFUSED`, told | "nothing was sent" | not built in this version (C-0 probe); design page 755 ("all before the `DELETE` is sent") backs "no delete was sent", not "nothing" (the probe's earlier reads and its create were sent) | false as worded | told becomes "... no delete was sent, so remove it by hand." |
+| `E-CLK-DELETE-REFUSED`, meaning, and design row 873 | "Nothing is sent." / "nothing is sent" | not built in this version; the subject of both sentences is the `DELETE` (page 755 and 873) | true as scoped | none (a different tense from "nothing was sent", so Task 6's phrases do not match it) |
+| `E-CLK-WRITE-UNKNOWN`, told and meaning | "Nothing is sent twice." / "never resent automatically" | not built in this version (S6 to S8, C-0 probe); design page 820 (no answer after a POST: "stops the write step; on resume the reconcile settles it") and 837 (`reason=unexpected`: "nothing is sent twice") | design-backed, driver not built | none |
+| `E-CLK-WRITE-FAILED`, told | "the other changes went on" | not built in this version; design page 810 ("Finding. Not a stop: the run goes on") and 816 (a refused call: "that row is not done") | design-backed, driver not built | none |
+| `SKILL.md:106` usage row | "nothing is written and no block is printed" | `iterclick.py:3723-3724` (`_check_usage`: "each one prints usage and writes nothing") | true | none |
+| `SKILL.md:111` read row | "when `read` stops, no `live/` file is written"; S9 sentence | `iterclick.py:1632-1633` ("Nothing is written when a read stops the verb"); S9 sentence as for `E-CLK-PAGE-CAP` and `E-CLK-READ` above | true | none |
+| `templates/build/status.md:3` | "Nothing was written to ClickUp or GitHub" | the `status` verb is read only (`READ_ONLY = ("status",)` in `iterclick.py`; `SKILL.md:62`, `:68`) | true | none |
+| Design page 808 (stop definition) | "nothing more is written in this run" | the next sentences of that paragraph name the result block and, on a `--plan-run` start, the contract that a stop still writes (page 808 and section 12) | loose but qualified by the same paragraph; the design's own definition, not a told sentence | none (not in the plan's edit list) |
+| Design page 499, 843, 866 and 1062 (exit code 3, `E-CLK-READ` row) | "after its retries" (and, at 499, "(ClickUp or GitHub), nothing written") | `clickup_api.py:172, :186-195, :216-224`; GitHub reads: `gh_read.py:80-93` (three tries, None after the third), `iterclick.py:1613-1620` ("never a stop"); `iterclick.py:1008-1011` | false (retries, GitHub, "nothing written") | Task 7 rewords the four places and the row |
+| `refs/read.md:35` | "ClickUp answered 429 and the helper's wait and one retry did not get past it" | `clickup_api.py:216-219` (a 429 over `MAX_WAIT_SECONDS` raises at once with no wait), `:246-253` | false when the wait is over the maximum; outside the plan's edit list (Task 5 edits the data and `refs/errors.md`; plan review finding M5) | not changed here; recorded as an open item in the result file |
+
+## To change
+
+Sentences that Task 5 rewords, in `data/error-codes.json` and `refs/errors.md` together:
+
+- `E-CLK-READ` told: "A ClickUp read failed, so the run stopped there; run resume when ClickUp answers again."
+- `E-CLK-APPROVAL-STALE` told: "so nothing was written" becomes "so this step wrote nothing".
+- `E-CLK-NOT-APPROVED` told: "so nothing was written" becomes "so this step wrote nothing".
+- `E-CLK-DELETE-REFUSED` told: "nothing was sent" becomes "no delete was sent".
+
+Design text that Task 7 corrects (not Task 5): the exit-code sentences at page 499, 843 and 1062, and the code-table rows 865 (`E-CLK-RATE-LIMITED`) and 866 (`E-CLK-READ`), each in the page and in the tracked copy.
+
+Sentences and rows that stay, each with the row above that gives its reason. The driver backs them:
+
+- `E-CLK-READ` meaning (the told sentence of the same code is the one reworded above)
+- `E-CLK-RATE-LIMITED` told
+- `E-CLK-WORKER-STALLED` meaning
+- `E-CLK-TEXT-CHECK` told and meaning
+- `E-CLK-PAGE-CAP` and its S9 note (`SKILL.md:111`, design rows 493 and 819)
+- `E-CLK-DUPLICATE-FOUND` told
+- design failure-matrix row 817 (rate limit, HTTP 429)
+- `SKILL.md:106` (usage row), `SKILL.md:111` (read row) and `templates/build/status.md:3`
+
+The design backs them and this version builds no verb that raises them (the C-0 write half and S5 to S8):
+
+- `E-CLK-DRIFT` told and matrix row 822 (design page 810; nothing in the driver names the code)
+- `E-CLK-WRITE-UNKNOWN` and `E-CLK-WRITE-FAILED` told and meaning
+- `E-CLK-DELETE-REFUSED` meaning and design row 873 (they are about the delete)
+
+Design page 808 (the stop definition) stays because its own paragraph qualifies it.
+
+Note on the sentence "so this step wrote nothing": it means nothing was written to ClickUp. A stop also writes the run folder's own files (`record.md`, `state.json`, `result.md`, and the contract on a `--plan-run` start; `iterclick.py:1008-1011`, design page 1062). The words are the ones the C-1d spec orders (`source.md`, R-4).
+
+Not changed, recorded as open: the `E-CLK-APPROVAL-STALE` refusal that the built `preview` verb can raise through `lib/approvals.py:59` and `:125`, which its told sentence and its `steps` field ("S6 to S8, probe --cleanup") do not describe (outside the plan's edit list); `refs/read.md:35` (see the last row); the second scan table of Task 2 (`state.py` with `clickup/return-contract.yaml`) differs from the spec's one-entry table because the spec's table fails on `state.py:781` (a deviation for the result file).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md b/.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md
index 1cb9ad998..14ef2d7fc 100644
--- a/.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md
+++ b/.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md
@@ -15,7 +15,7 @@ Method: every `told` and `meaning` of `src/superclaude/skills/sc-iteration-click
 | Design failure-matrix row 817 (rate limit, HTTP 429) | "a read waits once ... and retries once; a `PUT` is not retried"; "a wait over 60 seconds: the stop" | `clickup_api.py:172` (writes get one attempt), `:216-221` (a GET waits and retries once), `:218` and `:253` (a wait over `MAX_WAIT_SECONDS` raises at once) | true | none |
 | `E-CLK-DRIFT`, told and matrix row 822 | "so it was left alone"; "that change is not written"; design lines 536, 698 and 1101 "drift and nothing is sent" | not built in this version (S6 to S8); design section 11.1 "Finding" (page 810) and matrix row 822 | design-backed, driver not built | none |
 | `E-CLK-DUPLICATE-FOUND`, told | "Nothing is deleted" | `iterclick.py:3242` ("deletes nothing"); `finish` only lists; no `DELETE` entry exists outside the C-0 probe | true | none |
-| `E-CLK-APPROVAL-STALE`, told | "so nothing was written" | not built in this version (S5 to S8); `lib/approvals.py:35` holds the code, no verb raises it; design page 751 ("before its first call") backs "this step wrote nothing", not a whole-run claim (a stop at S7 comes after S6 wrote) | false as a whole-run reading; the sentence means no ClickUp write (a stop also writes `record.md` and `state.json`, page 1062) | told becomes "... so this step wrote nothing; ..." in the data and in `refs/errors.md` |
+| `E-CLK-APPROVAL-STALE`, told | "so nothing was written" | the told sentence is about the approve-time check (S6 to S8), which is not built in this version (S5 to S8). `lib/approvals.py:35` holds the code, and `:59` (`_strip_bytes`: no block, two blocks or an end before its begin) and `:125` (`digest`: an owner file cannot be read) raise it; the built `preview` verb reaches both (`iterclick.py:2856` `approvals.digest`, `:2871` `check_codes_only_in_block` through `strip_block`) after it wrote `preview.json` and the owner files (`:2847`, `:2852`), so that path is a defensive refusal of a malformed own file and its step is not "nothing written"; design page 751 ("before its first call") backs "this step wrote nothing", not a whole-run claim (a stop at S7 comes after S6 wrote) | false as a whole-run reading; the sentence means no ClickUp write (a stop also writes `record.md` and `state.json`, page 1062); on the built `preview` path the sentence ("the files you approved have changed") does not describe the refusal at all (open item below) | told becomes "... so this step wrote nothing; ..." in the data and in `refs/errors.md` |
 | `E-CLK-NOT-APPROVED`, told | "so nothing was written" | not built in this version; design page 800 ("before any call") | same as above | told becomes "... so this step wrote nothing; ..." |
 | `E-CLK-DELETE-REFUSED`, told | "nothing was sent" | not built in this version (C-0 probe); design page 755 ("all before the `DELETE` is sent") backs "no delete was sent", not "nothing" (the probe's earlier reads and its create were sent) | false as worded | told becomes "... no delete was sent, so remove it by hand." |
 | `E-CLK-DELETE-REFUSED`, meaning, and design row 873 | "Nothing is sent." / "nothing is sent" | not built in this version; the subject of both sentences is the `DELETE` (page 755 and 873) | true as scoped | none (a different tense from "nothing was sent", so Task 6's phrases do not match it) |
@@ -39,8 +39,25 @@ Sentences that Task 5 rewords, in `data/error-codes.json` and `refs/errors.md` t
 
 Design text that Task 7 corrects (not Task 5): the exit-code sentences at page 499, 843 and 1062, and the code-table rows 865 (`E-CLK-RATE-LIMITED`) and 866 (`E-CLK-READ`), each in the page and in the tracked copy.
 
-Sentences that stay (each with its reason above): the `E-CLK-READ`, `E-CLK-DUPLICATE-FOUND`, `E-CLK-TEXT-CHECK`, `E-CLK-WORKER-STALLED`, `E-CLK-RATE-LIMITED` and `E-CLK-PAGE-CAP` sentences that the driver backs; `E-CLK-WRITE-UNKNOWN` and `E-CLK-WRITE-FAILED` (design-backed, driver not built); the `E-CLK-DELETE-REFUSED` meaning and design row 873 (about the delete); design page 808 (qualified by its own paragraph).
+Sentences and rows that stay, each with the row above that gives its reason. The driver backs them:
+
+- `E-CLK-READ` meaning (the told sentence of the same code is the one reworded above)
+- `E-CLK-RATE-LIMITED` told
+- `E-CLK-WORKER-STALLED` meaning
+- `E-CLK-TEXT-CHECK` told and meaning
+- `E-CLK-PAGE-CAP` and its S9 note (`SKILL.md:111`, design rows 493 and 819)
+- `E-CLK-DUPLICATE-FOUND` told
+- design failure-matrix row 817 (rate limit, HTTP 429)
+- `SKILL.md:106` (usage row), `SKILL.md:111` (read row) and `templates/build/status.md:3`
+
+The design backs them and this version builds no verb that raises them (the C-0 write half and S5 to S8):
+
+- `E-CLK-DRIFT` told and matrix row 822 (design page 810; nothing in the driver names the code)
+- `E-CLK-WRITE-UNKNOWN` and `E-CLK-WRITE-FAILED` told and meaning
+- `E-CLK-DELETE-REFUSED` meaning and design row 873 (they are about the delete)
+
+Design page 808 (the stop definition) stays because its own paragraph qualifies it.
 
 Note on the sentence "so this step wrote nothing": it means nothing was written to ClickUp. A stop also writes the run folder's own files (`record.md`, `state.json`, `result.md`, and the contract on a `--plan-run` start; `iterclick.py:1008-1011`, design page 1062). The words are the ones the C-1d spec orders (`source.md`, R-4).
 
-Not changed, recorded as open: `refs/read.md:35` (see the last row); the second scan table of Task 2 (`state.py` with `clickup/return-contract.yaml`) differs from the spec's one-entry table because the spec's table fails on `state.py:781` (a deviation for the result file).
+Not changed, recorded as open: the `E-CLK-APPROVAL-STALE` refusal that the built `preview` verb can raise through `lib/approvals.py:59` and `:125`, which its told sentence and its `steps` field ("S6 to S8, probe --cleanup") do not describe (outside the plan's edit list); `refs/read.md:35` (see the last row); the second scan table of Task 2 (`state.py` with `clickup/return-contract.yaml`) differs from the spec's one-entry table because the spec's table fails on `state.py:781` (a deviation for the result file).
Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B1 ac=T4.AC1 at=.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:31-44 anchor="and each that is left" chk=y,n,n,n family=audit-coverage fix=name the E-CLK-DRIFT told sentence on the list; list the other audited sentences left unchanged (SKILL.md:106, SKILL.md:111, templates/build/status.md:3, matrix row 817); separate the E-CLK-READ meaning (stays) from its told sentence (reworded) first=A1 origin=late: the list text is in the A1 tree and the A1 review did not flag it
F2.2 sev=blocking trigger=B2 ac=T4.AC1 at=.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:18 anchor=lib/approvals.py:59 chk=n,y,n,n family=audit-false-claim fix=say that lib/approvals.py:59 and :125 raise E-CLK-APPROVAL-STALE and that the built preview verb reaches them (iterclick.py:2856, :2871) after it wrote preview.json and the owner files (:2847, :2852); the told sentence is about the approve-time check, which is the unbuilt part first=A1 origin=late: the row text is in the A1 tree and the A1 review did not flag it
Saved-probe re-check hit locations (may be empty): .dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:12
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:13
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:15
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:16
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:24
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:25
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:26
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:48
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:50
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:51
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:55
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:63

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
