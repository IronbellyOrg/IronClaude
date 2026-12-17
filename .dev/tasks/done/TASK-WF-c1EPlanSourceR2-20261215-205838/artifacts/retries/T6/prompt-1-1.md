b9a24e7141811c21c1c67a858fd63505169b9ede
Review one task for spec compliance.

Task brief: ## Task 6: Pin the first sentence of the planning-run read section against the false "read, never written"

Depends on: Task 5

In `tests/skills/iteration_clickup/test_inputs_contract.py` (the verification's Note-1) add a check so that a copy of `SKILL/refs/return-contract.md` whose first sentence of `## What this skill reads of a planning run` says the planning run folder is "read, never written" is reported, and that the real sentence names the one file this skill writes there, `clickup/return-contract.yaml` (`lib/state.py` `write_contract`, :770-791). Follow the style of `check_read_section` and its failing-case test `test_the_read_section_check_fails_on` (a paired negative that puts the old sentence back and expects a report). Do not change the ref's meaning.

Acceptance criteria:
- `uv run pytest tests/skills/iteration_clickup/test_inputs_contract.py -q` passes and the new failing case reports the sentence "read, never written".
- `uvx ruff@0.15.20 check` and `format --check` on `tests/skills/iteration_clickup/test_inputs_contract.py` pass; no em dash, no en dash, no size number as a limit.

AC ids, in source order:
T6.AC1: `uv run pytest tests/skills/iteration_clickup/test_inputs_contract.py -q` passes and the new failing case reports the sentence "read, never written".
T6.AC2: `uvx ruff@0.15.20 check` and `format --check` on `tests/skills/iteration_clickup/test_inputs_contract.py` pass; no em dash, no en dash, no size number as a limit.
Global constraints: - Text only. Do not change `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` (driver and libraries), the planning skill or its tests, or any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`. Where a true sentence disagrees with the driver's `next` field, make the sentence true and record the driver defect in the result file. The skill folder is called SKILL below: `src/superclaude/skills/sc-iteration-clickup-protocol`. The design page is `docs/designs/sc-iteration-clickup.md`; its tracked copy is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (the copy's line numbers are the page's plus 2 after line 17; the two differ on purpose only in names and ids; make the same text edit in both and check with `diff`). The planning worktree's copy of the design is not touched.
- Evidence: the two lists `.dev/brainstorms/20261210-iteration-clickup-skill/c1e-list-a.md` (exit codes and steps; Part 3 entries "D-n" are called list A D-n here) and `.dev/brainstorms/20261210-iteration-clickup-skill/c1e-list-b.md` (told sentences and `next`; list B D-n), and the verification `../iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup-3.md` (a read-only sibling checkout; the two lists carry the content a task needs, R2-F2) section 6 (B-1, B-2, Med-1, Med-2, Note-1 to Note-5). Each entry names the code lines it relies on. Before writing a sentence, read the entry and re-read every cited code line in `scripts/`; the lists are leads and may be wrong, the code decides. A sentence the code cannot back is not written.
- Code facts that every task relies on (all in `scripts/iterclick.py` and `scripts/lib/clickup_api.py`, re-read them): a stop's exit value is `_CODES[code]["exit"] or 2` (iterclick.py:973); an exception no rule names is exit 1 with no code (:973, :1047); usage is exit 2; `finish` ends 0 for `complete`, 5 for `awaiting-approval`, 1 for `partial` (:3658-3663). By exit value in this version: exit 1 is `partial` and the unexpected stop; exit 2 is usage, E-CLK-RUN-NOT-FOUND, E-CLK-CONFIG-MISSING, E-CLK-CONFIG-INVALID, E-CLK-NO-TOKEN, E-CLK-PLAN-SHAPE, E-CLK-NEEDS-PLAN-SKILL, E-CLK-LIST, E-CLK-NO-DUE-DATE, E-CLK-PREVIOUS-MISSING; exit 3 is E-CLK-PAGE-CAP, E-CLK-RATE-LIMITED, E-CLK-READ; exit 4 is E-CLK-RUN-LOCKED, E-CLK-PLAN-NOT-READY, E-CLK-AUTH, E-CLK-WRITER, E-CLK-STATE-INVALID, E-CLK-IMPORT-UNMATCHED, E-CLK-WORKER-STALLED, E-CLK-TEXT-CHECK, E-CLK-APPROVAL-REFUSED, E-CLK-APPROVAL-STALE; exit 5 is the two waits and `awaiting-approval`. A 401 or 403 is E-CLK-AUTH, except that a 401 or 403 on a task read where `GET /user` still works is recorded as `inaccessible` and is never a stop (clickup_api.py:315-322, iterclick.py:1585-1599); a 4xx other than 401, 403, 429 (or an answer that is not a JSON object) on the S0 list read is E-CLK-LIST; a task that is not found or hidden is recorded as `missing` or `inaccessible` and never a stop; a 429 on a GET whose wait is within the maximum wait is waited for and tried once more; every other failed read (a second 429, a wait or a rate-limit pause over the maximum wait, a 5xx, another 4xx, a lost connection, an answer that is not JSON) stops at once as E-CLK-READ or E-CLK-RATE-LIMITED (clickup_api.py:164-166, :172, :186-195, :214-224, :241-256, :315-325).
- Step facts: ClickUp is read at S0 (`intake`, `import`), S1 (`read`), S2 (`derive`, only the read-back of an adopted create), S9 (`finish`, one listing) and by `--status`; `texts`, `preview` and `resume` send no request. E-CLK-PAGE-CAP stops only `read` and `--status` (a note at S9, never raised by `derive`). E-CLK-APPROVAL-STALE is raised in this version by `preview` (S4). E-CLK-IMPORT-UNMATCHED is raised only at S0. E-CLK-PREVIOUS-MISSING is raised at S0 and at S2. In a `--plan-run` start E-CLK-AMBIGUOUS and E-CLK-UNMAPPED-MATCH make the outcome `awaiting-approval` (exit 5), not `partial`. `RESUMABLE` (iterclick.py:652-660) holds exactly E-CLK-RATE-LIMITED, E-CLK-READ, E-CLK-WORKER-STALLED, E-CLK-TEXT-CHECK, E-CLK-AMBIGUOUS. A run is blocked only by `texts --check` with the cause `install-changed` (`_block_run`, :2578-2584, called at :2628-2629): it then refuses every later verb including `resume` (`refuse_if_blocked` :826-834, :3006) and its `next` is the start command. `texts --prepare` raises a plain stop and `lib/texts.py` returns any cause word the planning driver prints.
- The two shared cells of the error data: `data/error-codes.json` holds `code`, `exit`, `kind`, `steps`, `meaning` and `told` for each code; `refs/errors.md` has five columns (Code, Exit, Kind, Steps, Told) and no Meaning column, and the protocol test compares exactly those five (tests/skills/test_iteration_clickup_protocol.py:336-345). So only `told` and `steps` (with `exit` and `kind`) are kept equal between the data and `refs/errors.md`; `meaning` lives in the data only and is checked by reading it against the code. Do not add a Meaning column.
- Bans for every task: no live ClickUp call and no ClickUp token printed anywhere; no GitHub write of any kind (the one allowed write, a normal push of the branch, is made by the supervising session after the executor ends); no pull request; any file that is reported is created as a header stub first and filled section by section (the result file is already such a stub).
- Not done by any task here: after the executor ends, the supervising session stages `.dev/tasks` (`git add .dev/tasks`; never anything under `.claude/`), runs the independent reads and pushes the branch normally. The independent reads: each changed file is given to a separate fresh reviewer that has not seen the edit notes; that reviewer reads every sentence against the whole function it names; edit and review repeat until a reviewer finds none that matter, within three attempts per file; then the supervising session stops and writes down what is left, and records per file what changed and how many disagreements each independent read found.
- Rules of the house for every task: no size number is a limit anywhere (no new "at most N", no count of lines or files as a rule); plain English; no em dash or en dash (in Python tests write them as escapes, as the existing files do); the told and meaning cells of `data/error-codes.json` may not contain the phrases of `TOLD_CLAIMS_THE_SKILL_CANNOT_BACK` in `tests/skills/iteration_clickup/test_data_files.py` ("after its retries", "nothing was written", "nothing more was written", "nothing was sent"), so write "wrote nothing to ClickUp" and not "nothing was written"; `uv run` for Python; ruff pinned `0.15.20` (`uvx ruff@0.15.20 check` and `format --check` on every changed Python file); never stage anything under `.claude/`; run `make sync-dev` then `make verify-sync` after a change under `src/superclaude/`.
Start sha: b9a24e7141811c21c1c67a858fd63505169b9ede
Diff against the start snapshot: diff --git a/tests/skills/iteration_clickup/test_inputs_contract.py b/tests/skills/iteration_clickup/test_inputs_contract.py
index 9a5690dc8..cbc246655 100644
--- a/tests/skills/iteration_clickup/test_inputs_contract.py
+++ b/tests/skills/iteration_clickup/test_inputs_contract.py
@@ -457,6 +457,9 @@ RETURN_CONTRACT_REF = (
     / "src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md"
 )
 READ_SECTION = "## What this skill reads of a planning run"
+# the one file this skill writes in a planning run folder (``state.write_contract``); the first paragraph of the section
+# names it and never says the folder is "never written"
+WRITTEN_FILE = "clickup/return-contract.yaml"
 
 
 def _read_section(text):
@@ -490,6 +493,11 @@ def check_read_section(text, contract):
     if section is None:
         return [f"no section {READ_SECTION!r}"]
     found = []
+    first = section.strip().split("\n\n", 1)[0]
+    if "never written" in first.lower():
+        found.append("the first paragraph says the planning run is never written")
+    if WRITTEN_FILE not in first:
+        found.append(f"the first paragraph does not name the file {WRITTEN_FILE}")
     if contract["schema"] not in section:
         found.append(f"the schema word {contract['schema']} is not named")
     blocks = _read_blocks(section)
@@ -517,6 +525,15 @@ READ_SECTION_BREAKS = {
         "- read: `waves.<n>.status`, `qa.plan`, `waves.<n>.ended`",
     ),
     "the schema word is gone": lambda t: t.replace("iteration-plan-read/1", "x"),
+    # the false sentence of C-1c, put back
+    "the sentence says never written": lambda t: t.replace(
+        "The planning run folder is read, except for the one file this skill writes there, "
+        "`clickup/return-contract.yaml` (see `## The contract file`).",
+        "The planning run folder is read, never written.",
+    ),
+    "the written file is not named": lambda t: t.replace(
+        "there, `clickup/return-contract.yaml` (see", "there, one file (see"
+    ),
     "the section is gone": lambda t: t.replace(READ_SECTION, "## Something else"),
 }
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
