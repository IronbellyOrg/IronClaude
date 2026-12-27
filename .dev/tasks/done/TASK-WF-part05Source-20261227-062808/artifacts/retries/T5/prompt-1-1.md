550d7320c85b917eebe82262988d96cda9ef97c5

Review one task for spec compliance.

Task brief: ## Task 5: Write the two line counts and the gate record of part 05

Depends on: Task 4

Write `./artifacts/t5-lines.md` with the count of the code files (per file and sum, `wc -l`), the lines this plan added, the limit in force with the owner's words, and the count of the whole folder (every file under `X` without `private/` and compiled files). Write `./artifacts/t5-gate.md` with the summary of the four gate commands. In `X/PLAN.md` add under "Limits of the runner" one line: the in-run review and the repair were tried with a stand-in for the models only, no real run of the executor or fixer seat was made in part 05, and the reviewer's folder also holds the two earlier reviews under `.replay/`. Add three more lines there: the reviewer gets the list of changed files and no diff; a required outcome that is missing does not bar a repair, unlike `retry.md` line 159; after a fixer limit `came_back` is counted in the folder the fixer left half done, while `final/` holds the files saved before the repair.

Acceptance criteria:
T5.AC1 `./artifacts/t5-lines.md` holds both counts, and the code-file sum is at or under the limit in force.
T5.AC2 `./artifacts/t5-gate.md` shows the experiment tests and `make test` passing with their numbers, `make lint` passing and `make verify-sync` in sync.
T5.AC3 `PLAN.md` holds the new lines under "Limits of the runner".
Global constraints: ## Constraints

- No real or scored run of the executor seat starts before the owner has ruled on the security comment 5064062947. The fixer has the same tools, so the same holds for the fixer seat. This plan starts no model at all: every test uses the stand-in `Models` of `X/tests/test_sides.py`.
- Line limit: the code files of `X` (the `.py` files directly in it, tests not counted, `wc -l`) stay at or under 2,450. Today: 1,969. The owner's earlier number was 2,000. Basis of the change: owner, chat, 2026-12-27: "have that agent invoke /sc:decide to make the decisions"; Decide result `.dev/decide/20261227T062024Z-1670-owner-queue/result.json`, question q05: "Raise the limit to 2,450 and finish the experiment with nothing cut." The same file says the owner has to approve a new number; approving this plan confirms it.
- Stop rule: no task starts before this plan is approved and `./artifacts/owner-line-answer.md` holds the owner's words and the Decide result named above. A task that would take the count past 2,450 stops and reports the count; it cuts no code on its own.
- Experiment only: nothing outside `X` and this package changes. No installed command, skill, agent or hook changes, no file under `src/`. Tests run only in throwaway repositories.
- Model rules of the experiment: no GLM 5.4; no large model in two seats; seat ids are those of `PLAN.md` and this plan changes none.
- The in-run review decides only whether the repair runs; it never sets `accepted`. A turn or time limit of the reviewer or the fixer is a different thing: like every seat's limit it ends the side "not accepted" (`X/sides.py` lines 454 to 456), and that is intended. There is never a second repair and never a fourth or fifth attempt.
- Every test is written first and seen to fail; the failing run is kept as a Markdown summary under `./artifacts/`.
- Regression gate before the one change record: `uv run pytest X/ -q`, `make lint`, `make verify-sync`, and the full `make test` once. The change record ends with "Refs IronbellyOrg/IronClaude#1670 (part 05)" and uses no closing word.
- Carried to later plans, not built here: part 06 gets the acceptance check, with its own failing-first test, "the runner asks the stop test after each judged pair and starts no further side when PASS is out of reach" (also on the check list of part 08); part 07 gets "one Makefile target for the experiment's tests before the freeze".
- Line budget (parts 05 to 07): 1,969 today, estimated 395 more (part 05 115, part 06 200, part 07 80), about 2,364, about 86 spare. The estimates are not measured.
- Base: line numbers below are those of commit 2372f7e0f1, except the `run.py:437` citations, which are those of the base. The follow-up fix (commit 745b49a09d, pull request 1967) added lines to `sides.py`, `run.py` and `tests/test_sides.py`, so find each place by name. This plan is built on a base that holds that commit.
Start sha: 550d7320c85b917eebe82262988d96cda9ef97c5
Diff against the start snapshot: diff --git a/.dev/eval-workspaces/exp-subtract-first/PLAN.md b/.dev/eval-workspaces/exp-subtract-first/PLAN.md
index 7cda158c62..46b2a87066 100644
--- a/.dev/eval-workspaces/exp-subtract-first/PLAN.md
+++ b/.dev/eval-workspaces/exp-subtract-first/PLAN.md
@@ -147,6 +147,12 @@ What the runner does not claim:
   `__pycache__`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`, `node_modules`, `.tox`) is not counted.
 - The freeze text of a pilot never changes. A person who repeats a pilot after a prompt change, or reruns a
   superseded pair, also removes the held records of those runs under `private/held/<kind>/`.
+- The in-run review and the repair were tried with a stand-in for the models only; no real run of the executor or
+  fixer seat was made in part 05. The reviewer's folder also holds the two earlier reviews under `.replay/`.
+- The in-run reviewer gets the list of changed files and no diff.
+- A required outcome that is missing does not bar a repair, unlike `retry.md` line 159.
+- After a fixer limit `came_back` is counted in the folder the fixer left half done, while `final/` holds the files
+  saved before the repair.
 
 ## Rerun rule
 

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
