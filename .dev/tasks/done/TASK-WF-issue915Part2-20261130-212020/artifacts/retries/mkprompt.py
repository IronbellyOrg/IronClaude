"""Fill the closed reviewer template of /sc:implement (refs/qa.md) for one task.

uv run python mkprompt.py <task number> <start sha> <diff file> <out file> [delta file] [prior findings file]
Reads the plan next to this package; prints the prompt path. The template text is not edited here.
"""
import re
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parents[2]
PLAN = next(PKG.glob("TASK-WF-*.md"))

TEMPLATE = """Review one task for spec compliance.

Task brief: {task_brief}
Global constraints: {global_constraints}
Start sha: {start_sha}
Diff against the start snapshot: {diff}
Delta diff from the previous reviewed tree (empty on the first review): {delta_diff}
Earlier blocking findings of this start (empty on the first review): {prior_findings}
Saved-probe re-check hit locations (may be empty): {recheck_list}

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
"""


def section(text, heading_re):
    m = re.search(rf"^{heading_re}.*?(?=^## |\Z)", text, re.S | re.M)
    return m.group(0).strip() if m else ""


def task_brief(text, n):
    body = section(text, rf"## Task {n}:")
    out, k, in_ac = [], 0, False
    for line in body.splitlines():
        if line.startswith("Acceptance criteria:"):
            in_ac = True
        elif in_ac and line.startswith("- "):
            k += 1
            line = f"{line} [T{n}.AC{k}]"
        out.append(line)
    return "\n".join(out)


def read(p):
    return Path(p).read_text() if p else ""


def main(argv):
    n, start, diff, out = argv[:4]
    delta = argv[4] if len(argv) > 4 else None
    prior = argv[5] if len(argv) > 5 else None
    text = PLAN.read_text()
    prompt = TEMPLATE.format(
        task_brief=task_brief(text, n),
        global_constraints=section(text, "## Constraints"),
        start_sha=start,
        diff=read(diff),
        delta_diff=read(delta),
        prior_findings=read(prior),
        recheck_list="",
    )
    Path(out).write_text(f"{start}\n{prompt}")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1:])
