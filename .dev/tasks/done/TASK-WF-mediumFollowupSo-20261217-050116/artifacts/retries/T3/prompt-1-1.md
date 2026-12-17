66f312c977d45704062d4609dd6bac31f95a1a1e
Review one task for spec compliance.

Task brief: ## Task 3: Drop prose that restates what a template or the driver decides

Depends on: Task 2

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md`, `refs/texts.md`, `refs/preview.md`, the Rules section of `SKILL.md`, and the paragraph "What it does" of the `/sc:iteration-clickup` section of `docs/user-guide/commands.md`. Source section: Part C. Keep what the session does or says; drop what the driver, a template or a data file already decides.

Changes, one per place:
- `refs/return-contract.md`, "The result block": keep the first sentence (which verbs print a block, last), the root key and the list of the ten key names with only a one-line meaning for `step`, `preview`, `waits`, `escalations`, `stop` and `next`; drop the explanation of `codes`, of the nine counts and of `reassign` and `leave`; keep the sentence that lists the five `outcome` words.
- `refs/return-contract.md`, "The contract file": replace the key list and the outcome table with two sentences: the driver writes `<planning run dir>/clickup/return-contract.yaml` on a `--plan-run` start and the session reads and writes nothing there; its fields are in `scripts/lib/state.py` and pinned by `tests/skills/test_iteration_clickup_return_contract.py`.
- `refs/texts.md`, "1. texts --prepare": keep the command and "On success it prints `ITERCLICK texts ok agent=<name>`. The step has not ended."; drop what the command writes and the clause about asking the planning skill's driver to guard the step. In "3. texts --check" keep the three result bullets and drop the clause "checks that the worker changed nothing but its stub and judges each block of text". Keep the paragraph about `E-CLK-NEEDS-PLAN-SKILL` and `missing=worker-form`.
- `refs/preview.md`: delete the section "## The parts of preview.md" and shorten "## What the person finds" to one sentence that names `preview.md`, `rollover.md` and `handmade.md`; keep the sentence that the session never Reads them and relays their paths, and keep the last paragraph about the approval-lines block.
- `SKILL.md`, the error table row for `E-CLK-AMBIGUOUS` (about line 96): replace "a finding in part 4 of the preview" with "a finding in the preview" (F4: no ref defines the parts any more).
- `SKILL.md`, Rules: the bullet "A verb with `--run` takes the folder ..." keeps its first sentence and the instruction to take the run id from `run=` of the first line that prints it (or the one the person gave); keep one short clause for the run folder, `<state root>/<key>/runs/<run id>`, saying to find it by globbing `<state root>/*/runs/<run id>` when no `key=` was printed (as after `--resume`, which prints no `key=`); drop only the rest of the description of how the key is built (F1).
- `docs/user-guide/commands.md`: replace the paragraph "What it does" with a shorter one that keeps only these facts: a driver script does every step that can be counted or checked (team file, token, planning run, live ClickUp and GitHub, the wanted items, the rollover review, the preview files); one guarded worker writes two short fields per item and scripts check them; the run ends with a preview and a result block, and on a `--plan-run` start the return contract file is written in the planning run folder; and the sentence "Until the planning skill's worker verb takes the request this skill makes, setup stops at the start with `E-CLK-NEEDS-PLAN-SKILL` (`missing=worker-form`)." in place of the old sentence about `E-CLK-WORKER-STALLED`.

Then search the three refs for any other sentence that only describes what a driver verb writes or decides, and drop it if it names nothing the session must do or say.

Acceptance criteria:
- T3.AC1: `grep -n "E-CLK-WORKER-STALLED" docs/user-guide/commands.md` prints nothing inside the `/sc:iteration-clickup` section, and the new sentence naming `E-CLK-NEEDS-PLAN-SKILL` and `missing=worker-form` is present there.
- T3.AC2: `refs/preview.md` has no heading "The parts of preview.md", `grep -n "part 4 of the preview" src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md` prints nothing (F4), and `refs/return-contract.md` has no table of `worker_status` values.
- T3.AC3: `uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/skills/test_iteration_clickup_return_contract.py tests/skills/iteration_clickup/test_data_files.py -q` passes, so every file of the skill is still listed in the SKILL.md files table and no test reads a removed sentence.
Global constraints: - Edit only under `src/superclaude/` (never `.claude/`), plus `docs/user-guide/commands.md`, `docs/designs/sc-iteration-clickup.md` and the result file `.dev/brainstorms/20261210-iteration-clickup-skill/result-strip-clickup.md`.
- The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), its data files and its templates are not changed.
- Plain English, no em dash and no en dash, and no size number written as a limit in any new text.
- Edit a file only after reading it; find each statement by its text and use the line numbers of the source only as a hint.
Start sha: 66f312c977d45704062d4609dd6bac31f95a1a1e
Diff against the start snapshot: the output of `git diff 66f312c977d45704062d4609dd6bac31f95a1a1e` for the touched files is in the file /tmp/clk-impl/T3-diff-1-1.patch (Read it; it holds 108 lines)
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
