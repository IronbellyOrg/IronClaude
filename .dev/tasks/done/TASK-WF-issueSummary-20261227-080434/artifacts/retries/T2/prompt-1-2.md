429496790222ba2c78f56e1866c0777c99b342a9
Review one task for spec compliance.

Task brief: T2 Measure the real library on a small fake-secret fixture. Create `tests/commands/test_auggie_review_secret_scan.py` with a fixture generator that writes fake secrets and harmless examples at run time: two hits on one line, a multiline private key, a hit after non-ASCII text, a hit in a CRLF file, and harmless look-alikes. Measure `kingfisher_sdk.Scanner` directly, before any review integration, and record which finding fields give rule, line and byte span. Check network and process use below Python, with `strace -f -e trace=%network,execve` around the scan. AC: T2.AC1 `./artifacts/t2-measurement.md` lists, by case label only, expected hits, actual hits, misses, mistaken findings, elapsed time and library version, with the result of the traced run. It holds no planted value. T2.AC2 The real-library test is skipped when the library is not importable, and the evidence comes from a run where it was not skipped. T2.AC3 The run stops and reports when the library gives no exact span, the trace shows a network connection or a started program, or tracing cannot be run. (`./` is /home/coder/workspaces/worktrees/IronClaude/issue-1854/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-080434/)
Global constraints: Never run the Kingfisher program, validate or revoke a found credential, make a scanner network call, or import or run reviewed code. No detected value is printed, logged, saved, or written into a task or evidence file. Fake values in tests are built at run time from parts.
Start sha: 429496790222ba2c78f56e1866c0777c99b342a9
Diff against the start snapshot: new files tests/commands/test_auggie_review_secret_scan.py, artifacts/t2-measurement.md and the captured summaries artifacts/t2-test-3.md and artifacts/t2-measure-1.md. Read them in full.
Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review): F1.1 (T2.AC3: spans only overlap-checked, line never compared); F1.2 (T2.AC1: traced scan had no finding); F1.3 (T2.AC1: no captured run showed time and mistaken counts)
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
