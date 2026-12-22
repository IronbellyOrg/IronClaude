79f9f9fe09ded6fa92812d3de011c466f6c3153f
Review one task for spec compliance.

Task brief: Task 1: Add the current-shape worker-list fixture and record its source. Create `tests/sweep/fixtures/captured-worker-list-concise.json`, a worker-list reply of the same envelope as `tests/sweep/fixtures/captured-worker-list.json` (`id`, `ok`, `result` with `workers`, `counts`, `page` and `scope`) whose worker rows have the concise shape of Orca 1.4.295-aidev02 described in `./source.md` and in issue 1614 (fact F2): the keys `agent`, `attention`, `dispatchId`, `host`, `liveness`, `state`, `taskId`, `terminal`, `terminalState` and `workspace`, with no `resource` and no `projection`, and `workspace` a string `<uuid>::<absolute worktree path>`. Hold exactly three rows (M-2): two whose `workspace` path lies in a worktree folder of the project and one whose `workspace` is missing. Follow the sanitize rules of `tests/sweep/fixtures/SOURCES.md` (home prefix `/home/user`, fake UUIDs of the form `00000000-0000-4000-8000-<12 digits>` numbered from 62 because 61 is the highest used, free text replaced by `<text removed>`). Edit `tests/sweep/fixtures/SOURCES.md`: add the new file to its Files table with the command as issued (`orca orchestration worker-list --run <run> --json`), and state plainly that the live capture was not possible from the worker session (the launch-level guard blocked Orca calls), so the file is shaped from issue 1614 fact F2 and is to be replaced by a real sanitized capture when one is taken. Update the sentence in Notes that counts the files of the folder (it says 20) to the new count and keep its other statements true.
Acceptance criteria:
T1.AC1: `tests/sweep/fixtures/captured-worker-list-concise.json` parses as JSON, has the envelope keys above, and every worker row has a top-level `workspace` string or lacks the key, and has neither a `resource` nor a `projection` key.
T1.AC2: The fixture holds no real home path, no real account name and no real UUID (only `/home/user` paths and `00000000-0000-4000-8000-` ids).
T1.AC3: `tests/sweep/fixtures/SOURCES.md` lists the new file, labels it as shaped from issue 1614 fact F2 and not captured live, and its file count statement equals the number of `captured-*.json` files in the folder.
T1.AC4: No test in `tests/` that lists the fixtures folder breaks: `uv run pytest tests/sweep -q` still passes with only the fixture added.

Global constraints: (plan `## Constraints`, `/home/coder/workspaces/worktrees/IronClaude/issue-1614/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-180812/TASK-WF-remediationSourc-20261222-180812.md` lines 17-24): the change is limited to the five files named under Files in `./source.md` (probes.py, test_probes_allowlist.py, test_cli_contract.py, captured-worker-list-concise.json, SOURCES.md) with fewer than 200 changed lines in all; line budget (M-2): `probes.py` 12, `SOURCES.md` 6, the fixture 56, `test_cli_contract.py` 55, `test_probes_allowlist.py` 60, 189 in all, the fixture is indent-2 JSON with exactly three rows and is never minified; do not change the sweep's classes, the classifier, `coord_watch`, `path_of_ident` in `scope.py`, or the allowed Orca command templates; another project's Run id, worker id or path must never reach the report; three other modules (ledger.py, owned.py, parse.py) stay unchanged.

Start sha: 79f9f9fe09ded6fa92812d3de011c466f6c3153f

Diff against the start snapshot: Changed paths (git status, `.dev` excluded): ` M tests/sweep/fixtures/SOURCES.md` and untracked `tests/sweep/fixtures/captured-worker-list-concise.json` (56 lines; read it in full from that path). SOURCES.md diff: line 3 gains ", except `captured-worker-list-concise.json` (shaped by hand, see its row)" after "Hand-made fixtures carry `synthetic` in the file name"; one new Files-table row after the `captured-worker-list.json` row: "| `captured-worker-list-concise.json` | not in the step 1.0a probe | `orca-ide orchestration worker-list --run <run> --json` | n/a | Shaped by hand from issue 1614 fact F2 (concise rows: top-level `workspace` string, no `resource`, no `projection`), not captured live: the launch-level guard blocked Orca calls in the worker session. Replace it with a real sanitized capture. Fake ids numbered 62 to 67. |"; the Notes sentence "(20 files) and the folder holds only those and this file" becomes "(21 files, one of them hand-shaped) and the folder holds only those, the synthetic transcripts below and this file". Verified by the orchestrator: `ls tests/sweep/fixtures | grep -c '^captured-.*\.json$'` prints 21; `uv run pytest tests/sweep -q` prints "1563 passed" (log: ./artifacts/t1-sweep.log, last line before rc). Codegraph context: index_state: fresh, checked_at: 2026-12-22T18:13:08Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1614, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1614; call codegraph only when index_state: fresh, never to widen scope; this task changes no code symbol, so Q2b found no dependents (Grep/Read floor).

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
