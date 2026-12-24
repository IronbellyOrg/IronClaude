"""Size of one filing on today's list in the four-copy form. Builds requests, sends none."""
import importlib.util
import json
import math
import pathlib
import sys

sys.dont_write_bytecode = True
R = pathlib.Path("/home/coder/workspaces/worktrees/IronClaude/issue-1731/.dev/issues/1731/research")
spec = importlib.util.spec_from_file_location("jev1731_score", R / "jevscore.py")
m = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = m
spec.loader.exec_module(m)
forms, study = m.forms, m.study
data = pathlib.Path("/home/coder/workspaces/worktrees/IronClaude/issue-1104/.dev/issues/1104/research/data")
pool = json.loads((data / "pools/today.json").read_text())
conf = {"settings": study.read_json(forms.STUDY / "manifest.json")["settings"]}
lines, withheld = forms.issue_lines("B", pool)
checks = m.load_checks(data)
descs = sorted((forms.new_issue(c.description) for c in checks), key=len)
dumps = lambda v: json.dumps(v, ensure_ascii=False).encode()  # the trial script's
est = lambda n: math.ceil(n / 3.5)  # the trial script's


def body(state, questions):
    return len(dumps({"model": forms.MODEL, "state": state, "questions": questions}))


print("issues", len(pool), "sent", len(lines), "withheld", len(withheld))
print("description chars median", len(descs[len(descs) // 2]), "max", len(descs[-1]))
for label, d in (("median", descs[len(descs) // 2]), ("longest", descs[-1])):
    for how in ("fixed 32", "study batches"):
        if how == "fixed 32":
            batches = [lines[i : i + 32] for i in range(0, len(lines), 32)]
        else:
            batches = list(study.jev_batches(conf, d, lines))
        bodies, longest = [], 0
        for batch in batches:
            state, q = study.jev_request(conf, d, batch)
            bodies.append(body(state, q))
            longest = max(longest, est(len(dumps(state)) + max(len(dumps(x)) for x in q.values())))
        print(label, how, "requests", len(batches), "issues_per_request", sorted({len(b) for b in batches}),
              "filing_estimate", sum(map(est, bodies)), "max_request", max(map(est, bodies)),
              "max_state_plus_question", longest)
    print(label, "one-copy filing_estimate", sum(est(body(*r)) for r in forms.requests("B", d, lines)))
held = [c for c in checks if c.set_name == "holdout"]
rate = sum(c.tokens for c in held) / sum(len(c.records) for c in held)
sizes = [len(c.records) for c in held]
print("measured tokens per issue", round(rate, 1), "checks", len(held), "list sizes", min(sizes), max(sizes),
      "scaled to today's list", round(rate * len(lines)))
