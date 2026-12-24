af50105af1536ca8a84ccfc47e7cc313ddf8e843
Review one task for spec compliance.

Task brief: ## Task 2: Write the winner rule and the scorer

Depends on: Task 1

Write `.dev/issues/1731/research/jevscore.py`. It reads the study's saved records from a data folder given as an argument (read-only): `records/<freeze>/baseline/<set>/<pair>.json` (`attempts[-1].rulings`) and `records/<freeze>/jev/<set>/<pair>.json` (`existing`, `attempts[-1].jev_probabilities`, `jev_tokens`, `seconds.screen`), with cases in `cases/<set>/<pair>/` and pools `pools/s0.json` (set `s0`) and `pools/today.json` (set `holdout`).

The rules, fixed here:

- Checks: pairs with the same set and new issue form one check. There are 31.
- Protected issues of a pair: its target plus every issue its saved ruling calls Overlap or Duplicate, kept only where the present form keeps it (highest of its four saved answers 0.23 or more). A check protects the union over its pairs. A left-out secret-like line protects nothing, for every form, and is counted.
- Sample of a check: every target and every saved Overlap or Duplicate, plus 60 others from the same case list, taken in the order of `sha256("<set>:<new>:<number>")`.
- Limit of a form: its lowest protected score minus 0.08, never below 0.05; it may be above 0.23. Compute it with the study's `threshold_for` in `.dev/issues/1104/research/run.py`, margin 0.08, floor 0.05 and ceiling 1.0, applied to the protected scores (it cuts to a whole hundredth). The present form stays at 0.23.
- A form passes a step only if every check of that step has a complete record and every protected issue reaches the form's limit.
- Order of forms: drop any form whose total list is longer than the present form's (no 5 percent allowance here). Of the rest, every form whose total list is at most 1.05 times the shortest counts as equal to it, and among those the fewest Jev input tokens comes first. The next place is filled the same way from the forms left.
- From sample to full list: apply that order to the forms that pass the sample, taking as a form's list the share of the sample it keeps (the present form's share is counted on the same issues) and as its tokens the projected full-list tokens. The first goes, and then the second, each only while tokens already spent plus the projections of the forms sent stay within 40 million. Projected tokens (M7) are the sum over the 31 checks of sample tokens x N / S, where N is the length of the check's list and S of its sample. For `D` only pass one is scaled so; pass two adds its sample tokens per issue sent x (k + r x (N - K)), or nothing if none was sent, where K counts the check's targets and saved Overlap or Duplicate issues, k those of K that passed pass one, and r is the share of the 60 other sample issues that passed. At the full step each form's limit is worked out again from that step's scores.
- Winner: the first form in that order among those that pass the full list, with the total list counted over the 31 checks. If none is left, `A` at 0.23.

For every form and step it reports: labelled targets kept, saved Overlap or Duplicate issues kept, median and total list length, Jev input tokens, and summed screen seconds. The present form's figures come from its saved records, one record per check for tokens, time and length: that of the check's pair with the lowest existing-issue number.

Covers: REQ-1731002

Acceptance criteria:

- `tests/skills/test_issue_jev_forms_score.py` covers on small fixtures: union of pairs into one check, a protected set that excludes what the present form dropped, the fixed sample order giving the same members twice, a limit held at the 0.05 floor and one above 0.23, a failing form, a form dropped for a longer list than the present form's, the shortest list winning, two lists within 5 percent decided by tokens, a second form that fits inside 40 million and one that does not, the fallback to `A`, the record used for a check with several pairs, and the projected size of a one-pass form and of `D`.
- Run on the real data folder with no candidate records, it reports 43 pairs, 31 checks and 42 of 43 targets protected (the present form misses one), and writes nothing into that folder.

AC ids: T2.AC1 = bullet 1; T2.AC2 = bullet 2

(Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1731/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/TASK-WF-issueSummary-20261224-032925.md)

Explicit instructions on this task from the coordinator, also binding:
# Coordinator rulings received during implementation (2026-12-24, verbatim)

"Coordinator (issue 1731): two rulings on your open points, to apply in Task 2 with a test each. 1) If the first form's projection does not fit the 40 million, it is skipped and the next form in the order that does fit goes. 2) The present form takes part in the 5 percent tie: a form whose total list is within 5 percent of the present form's wins only with fewer Jev tokens than it; otherwise the present form stays. When Task 4 is done, send me the exact command for the first paid step and its size."

The plan text is unchanged (it is pinned). These rulings are instructions for Task 2.

Global constraints: ## Constraints

- Coordinator direction, 2026-12-24, which narrows ./source.md: "This issue changes no file of issue 1728. Its result is one file with the winning request form (questions, criteria, entry text, order, limit) and the measured figures. The issue 1728 worker, who is building jev_trial.py now, puts the form in and updates the test that pins the wording."
- Coordinator direction, 2026-12-24: the present form is the four-copy form measured by the study of issue 1104. Its saved results are the reference; it is never sent again.
- There are 57 pair runs but 43 different pairs. Tune on the 43 pairs (sets `s0` and `holdout`). Sets `s1k` and `s10k` are never read: they are larger than the real issue list and hold issues of another repository.
- Those 43 pairs are only 31 different checks (one new issue against one issue list: 14 in `s0`, 17 in `holdout`). Send each check once and score all its pairs from it.
- Allowed files: `.dev/issues/1731/research/`, `tests/skills/test_issue_jev_forms*.py`, and this package. The folder `.dev/issues/1104/research/` and the raw data folder of that study (named in ./source.md, "Relevant files and systems") are read-only.
- Paid calls are run only by the coordinator. A task that needs one asks the coordinator with the exact command and waits for the answer. The executor never sends a request to Jev.
- Limits: at most 5 million Jev input tokens per form in the sample step and 40 million in all. No made-up issues, nothing above the real issue list, no retry loop, stop on HTTP 402 or a rate limit.
- No large-model call of any kind, and no GLM model anywhere. Only the saved rulings are used.
- Issue text, raw replies and per-issue scores stay in `.dev/issues/1731/research/data/`, which ignores itself in git. Only counts and totals go into tracked files.
- The Jev address and key are read from the environment variables `JEV_API_URL` and `JEV_API_KEY`. Neither value is printed, logged or written anywhere.
- Results on these pairs are tuning results, never proof of accuracy on new filings.
- Coordinator direction, 2026-12-24, which replaces the winner rule the issue was filed with (reason given: "Jev costs a few cents a filing, the larger model that reads Jev's list is the real cost"): "New rule, before anything is frozen: 1) a form must keep every protected issue; 2) a form whose total list over the 31 checks is longer than the present form's cannot win; 3) among the rest the shortest total list wins; 4) lists within 5 percent of each other count as equal, and then the fewest Jev tokens win. The same order picks which form goes from the sample to the full list (use the kept share of the sample), inside the token limits. The limit of a form is its lowest protected score minus 0.08, the movement you measured on protected issues, never below 0.05; it may be above 0.23."
Start sha: af50105af1536ca8a84ccfc47e7cc313ddf8e843
Diff against the start snapshot: 
diff --git a/.dev/issues/1731/research/jevscore.py b/.dev/issues/1731/research/jevscore.py
new file mode 100644
index 000000000..28dd73dd4
--- /dev/null
+++ b/.dev/issues/1731/research/jevscore.py
@@ -0,0 +1,427 @@
+"""The winner rule and the scorer of the issue 1731 study. Reads saved files, writes nothing.
+
+``jevscore.py <study data folder>`` prints the present form's saved figures.
+``score`` also reads the candidate records that the runner of this issue saved.
+"""
+
+from __future__ import annotations
+
+import hashlib
+import importlib.util
+import json
+import statistics
+import sys
+from dataclasses import dataclass
+from pathlib import Path
+
+
+def _load_forms():
+    if "jev1731_forms" not in sys.modules:
+        path = Path(__file__).resolve().with_name("jevforms.py")
+        spec = importlib.util.spec_from_file_location("jev1731_forms", path)
+        module = importlib.util.module_from_spec(spec)
+        sys.modules[spec.name] = module
+        spec.loader.exec_module(module)
+    return sys.modules["jev1731_forms"]
+
+
+forms = _load_forms()
+study = forms.load("jev1731_study", forms.STUDY / "run.py")
+
+SETS = {"s0": "s0", "holdout": "today"}  # set -> pool; s1k and s10k are never read
+MARKS = ("Overlap", "Duplicate")
+PRESENT_LIMIT = 0.23
+LIMIT_RULE = {"margin": 0.08, "floor": 0.05, "ceiling": 1.0}
+OTHERS = 60
+SAMPLE_FORM_TOKENS = 5_000_000  # one form in the sample step
+ALL_STEPS_TOKENS = 40_000_000
+
+
+@dataclass(frozen=True)
+class Check:
+    """One new issue against one issue list, with what the saved runs say about it."""
+
+    set_name: str
+    new: int
+    records: tuple  # the case list's issue records
+    description: str
+    targets: tuple  # one per pair
+    marked: frozenset  # saved Overlap or Duplicate issues of any pair
+    protected: frozenset
+    withheld: frozenset  # secret-like lines: not sent, protect nothing
+    present: dict  # number -> highest of the four saved answers
+    tokens: int
+    seconds: float
+
+    @property
+    def key(self) -> str:
+        return f"{self.set_name}-{self.new}"
+
+    @property
+    def sendable(self) -> list[int]:
+        return sorted(
+            r["number"] for r in self.records if r["number"] not in self.withheld
+        )
+
+    @property
+    def known(self) -> set[int]:
+        """The targets and saved Overlap or Duplicate issues that can be sent."""
+        return set(self.sendable) & (set(self.targets) | self.marked)
+
+
+def _read(path: Path):
+    return json.loads(path.read_text(encoding="utf-8"))
+
+
+def records_root(data: Path) -> Path:
+    found = sorted(p for p in (data / "records").iterdir() if p.is_dir())
+    if len(found) != 1:
+        raise SystemExit(
+            f"expected one freeze folder in the records, found {len(found)}"
+        )
+    return found[0]
+
+
+def _attempt(root: Path, arm: str, set_name: str, pair: str) -> dict:
+    attempt = _read(root / arm / set_name / f"{pair}.json")["attempts"][-1]
+    if attempt["status"] != "ok":
+        raise SystemExit(f"saved {arm} record {set_name}/{pair} is not ok")
+    return attempt
+
+
+def load_checks(data: Path) -> list[Check]:
+    root = records_root(data)
+    checks = []
+    for set_name, pool_name in SETS.items():
+        pool = {r["number"]: r for r in _read(data / "pools" / f"{pool_name}.json")}
+        grouped: dict[int, list] = {}
+        for case in sorted((data / "cases" / set_name).iterdir()):
+            info = _read(case / "case.json")
+            grouped.setdefault(info["new"], []).append((info["existing"], case, info))
+        for new, pairs in sorted(grouped.items()):
+            pairs.sort()
+            descriptions = {
+                (case / "description.md").read_text(encoding="utf-8")
+                for _, case, _ in pairs
+            }
+            lists = {tuple(sorted(info["numbers"])) for _, _, info in pairs}
+            if len(descriptions) != 1 or len(lists) != 1:
+                raise SystemExit(f"the pairs of {set_name}-{new} differ in their input")
+            records = tuple(pool[n] for n in lists.pop())
+            withheld = frozenset(forms.issue_lines("B", list(records))[1])
+            marked, protected, scored = set(), set(), []
+            for existing, case, _ in pairs:
+                jev = _attempt(root, "jev", set_name, case.name)
+                rulings = _attempt(root, "baseline", set_name, case.name)["rulings"]
+                present = {int(n): max(p) for n, p in jev["jev_probabilities"].items()}
+                found = {int(n) for n, ruling in rulings.items() if ruling in MARKS}
+                marked |= found
+                protected |= {
+                    n
+                    for n in found | {existing}
+                    if present.get(n, 0) >= PRESENT_LIMIT and n not in withheld
+                }
+                scored.append((present, jev))
+            # pairs[0] has the lowest existing number: its record stands for the check
+            present, jev = scored[0]
+            checks.append(
+                Check(
+                    set_name,
+                    new,
+                    records,
+                    descriptions.pop(),
+                    tuple(existing for existing, _, _ in pairs),
+                    frozenset(marked),
+                    frozenset(protected),
+                    withheld,
+                    present,
+                    jev["jev_tokens"]["input"],
+                    jev["seconds"]["screen"],
+                )
+            )
+    return checks
+
+
+def sample(check: Check) -> list[int]:
+    """Every target and saved Overlap or Duplicate, plus 60 others in a fixed order."""
+
+    def place(n: int) -> str:
+        return hashlib.sha256(f"{check.set_name}:{check.new}:{n}".encode()).hexdigest()
+
+    known = check.known
+    others = sorted(set(check.sendable) - known, key=place)[:OTHERS]
+    return sorted(known | set(others))
+
+
+def step_numbers(check: Check, step: str) -> list[int]:
+    return sample(check) if step == "sample" else check.sendable
+
+
+def result_path(results: Path, form: str, step: str, check: Check) -> Path:
+    return results / form / step / f"{check.key}.json"
+
+
+def complete(form: str, record: dict, numbers: list[int]) -> bool:
+    for n in numbers:
+        answers = record["answers"].get(str(n), {})
+        if not set(forms.question_names(form)) <= set(answers):
+            return False
+        if form == "D" and answers["shared_work"] >= forms.GATE:
+            if not set(forms.question_names("D", 2)) <= set(answers):
+                return False
+    return True
+
+
+def load_results(
+    results: Path, form: str, step: str, checks: list[Check], freeze: str
+) -> dict[str, dict]:
+    """The complete records sent under this freeze, by check."""
+    found = {}
+    for check in checks:
+        path = result_path(results, form, step, check)
+        if not path.is_file():
+            continue
+        record = _read(path)
+        if record["freeze"] == freeze and complete(
+            form, record, step_numbers(check, step)
+        ):
+            found[check.key] = record
+    return found
+
+
+def _figures(checks: list[Check], scores: dict, limit: float) -> dict:
+    """Counts only. ``scores`` maps a check to the scores of the issues it was asked."""
+    kept = {
+        c.key: {n for n, s in scores[c.key].items() if s >= limit}
+        for c in checks
+        if c.key in scores
+    }
+    lengths = [len(numbers) for numbers in kept.values()]
+    return {
+        "targets_kept": sum(
+            t in kept.get(c.key, ()) for c in checks for t in c.targets
+        ),
+        "targets": sum(len(c.targets) for c in checks),
+        "marked_kept": sum(len(c.marked & kept.get(c.key, set())) for c in checks),
+        "marked": sum(len(c.marked) for c in checks),
+        "median": statistics.median(lengths),
+        "total": sum(lengths),
+        "limit": limit,
+    }
+
+
+def present_row(step: str, checks: list[Check]) -> dict:
+    """The present form's saved figures; tokens and seconds are those of the full list."""
+    scores = {
+        c.key: {n: c.present[n] for n in step_numbers(c, step) if n in c.present}
+        for c in checks
+    }
+    return _figures(checks, scores, PRESENT_LIMIT) | {
+        "checks": len(checks),
+        "tokens": sum(c.tokens for c in checks),
+        "seconds": round(sum(c.seconds for c in checks), 1),
+        "passed": True,
+    }
+
+
+def form_row(checks: list[Check], records: dict[str, dict]) -> dict:
+    scores = {
+        key: {int(n): max(answers.values()) for n, answers in r["answers"].items()}
+        for key, r in records.items()
+    }
+    protected = [
+        scores[c.key][n] for c in checks if c.key in scores for n in c.protected
+    ]
+    limit = study.threshold_for(protected, LIMIT_RULE) if protected else PRESENT_LIMIT
+    return _figures(checks, scores, limit) | {
+        "checks": len(records),
+        "tokens": sum(p["tokens"] for r in records.values() for p in r["passes"]),
+        "seconds": round(sum(r["seconds"] for r in records.values()), 1),
+        "passed": len(records) == len(checks) and all(s >= limit for s in protected),
+    }
+
+
+def project(form: str, checks: list[Check], records: dict[str, dict]) -> dict[str, int]:
+    """Tokens of the sample step and of the full list, from the sample records.
+
+    A check with a record is scaled from its own tokens; one without takes the
+    pooled rate of those that have one, with every known issue passing the gate.
+    """
+
+    def gate(check: Check, record: dict) -> tuple[int, int, int]:
+        """Known issues and other issues past form D's gate, and the others asked."""
+        passed = {
+            n
+            for n in sample(check)
+            if record["answers"][str(n)]["shared_work"] >= forms.GATE
+        }
+        others = set(sample(check)) - check.known
+        return len(passed & check.known), len(passed & others), len(others)
+
+    got = [(c, records[c.key]) for c in checks if c.key in records]
+
+    def pooled(stage: int, field: str) -> int:
+        return sum(
+            r["passes"][stage][field] for _, r in got if len(r["passes"]) > stage
+        )
+
+    rate = pooled(0, "tokens") / pooled(0, "issues")
+    per_second, share = 0.0, 0.0
+    if form == "D":
+        counts = [gate(c, r) for c, r in got]
+        share = sum(p for _, p, _ in counts) / max(1, sum(t for _, _, t in counts))
+        if pooled(1, "issues"):
+            per_second = pooled(1, "tokens") / pooled(1, "issues")
+
+    totals = {"sample": 0.0, "full": 0.0}
+    for check in checks:
+        record = records.get(check.key)
+        known = len(check.known)
+        first, again, k, r = rate, per_second, known, share
+        if record:
+            passes = record["passes"]
+            first = passes[0]["tokens"] / passes[0]["issues"]
+            if form == "D":
+                k, passed, others = gate(check, record)
+                r = passed / max(1, others)
+                again = (
+                    passes[1]["tokens"] / passes[1]["issues"]
+                    if len(passes) > 1
+                    else 0.0
+                )
+        for step in totals:
+            size = len(step_numbers(check, step))
+            totals[step] += first * size
+            if form == "D":
+                totals[step] += again * (k + r * (size - known))
+    return {step: round(value) for step, value in totals.items()}
+
+
+def order(entries: dict, present: tuple[int, int]) -> list[str]:
+    """Rank forms from ``{form: (list length, tokens)}``; ``present`` is the same pair.
+
+    A longer list than the present form's is out, and so is a list within 5 percent
+    of the present form's that does not use fewer tokens than it.
+    """
+    left = {
+        form: (length, tokens)
+        for form, (length, tokens) in entries.items()
+        if length <= present[0]
+        and not (present[0] * 100 <= length * 105 and tokens >= present[1])
+    }
+    ranked = []
+    while left:
+        shortest = min(length for length, _ in left.values())
+        tied = [f for f, (length, _) in left.items() if length * 100 <= shortest * 105]
+        best = min(tied, key=lambda f: (left[f][1], left[f][0], f))
+        ranked.append(best)
+        del left[best]
+    return ranked
+
+
+def advance(ranked: list[str], projected: dict[str, int], spent: int) -> list[str]:
+    """The first form that fits, and the next one in the order if both fit."""
+    for place, form in enumerate(ranked):
+        total = spent + projected[form]
+        if total <= ALL_STEPS_TOKENS:
+            after = ranked[place + 1 : place + 2]
+            return [form] + [
+                f for f in after if total + projected[f] <= ALL_STEPS_TOKENS
+            ]
+    return []
+
+
+def score(data: Path, results: Path, freeze: str, spent: int) -> dict:
+    """Every figure of both steps, which forms advance, and the winner."""
+    checks = load_checks(data)
+    out: dict = {
+        "pairs": sum(len(c.targets) for c in checks),
+        "checks": len(checks),
+        "targets_protected": sum(t in c.protected for c in checks for t in c.targets),
+        "withheld": sum(len(c.withheld) for c in checks),
+    }
+    for step in ("sample", "full"):
+        present = present_row(step, checks)
+        rows, records = {}, {}
+        for form in forms.FORMS:
+            records[form] = load_results(results, form, step, checks, freeze)
+            if records[form]:
+                rows[form] = form_row(checks, records[form])
+        out[step] = {"A": present} | rows
+        passed = [f for f, row in rows.items() if row["passed"]]
+        if step == "sample":
+            out["projected"] = {f: project(f, checks, records[f]) for f in rows}
+            tokens = {f: out["projected"][f]["full"] for f in passed}
+        else:
+            tokens = {f: rows[f]["tokens"] for f in passed}
+        ranked = order(
+            {f: (rows[f]["total"], tokens[f]) for f in passed},
+            (present["total"], present["tokens"]),
+        )
+        if step == "sample":
+            out["order"] = ranked
+            out["advance"] = advance(ranked, tokens, spent)
+            # A form is only left partly sampled when it would pass its sample limit.
+            unfinished = [
+                f
+                for f, row in rows.items()
+                if row["checks"] < len(checks)
+                and out["projected"][f]["sample"] <= SAMPLE_FORM_TOKENS
+            ]
+            none_goes = rows and not unfinished and not out["advance"]
+            out["winner"] = "A" if none_goes else None
+        elif rows:
+            out["winner"] = ranked[0] if ranked else "A"
+    return out
+
+
+def render(out: dict) -> str:
+    """The report as text: counts and totals only."""
+    lines = [
+        f"pairs={out['pairs']} checks={out['checks']} "
+        f"targets_protected={out['targets_protected']}/{out['pairs']} "
+        f"withheld_lines={out['withheld']}"
+    ]
+    for step in ("sample", "full"):
+        for form, row in out.get(step, {}).items():
+            lines.append(
+                f"{step} {form}: checks={row['checks']} "
+                f"targets={row['targets_kept']}/{row['targets']} "
+                f"marked={row['marked_kept']}/{row['marked']} "
+                f"list_median={row['median']} list_total={row['total']} "
+                f"tokens={row['tokens']} seconds={row['seconds']} "
+                f"limit={row['limit']:.2f} {'pass' if row['passed'] else 'fail'}"
+            )
+    for form, tokens in out.get("projected", {}).items():
+        lines.append(
+            f"projected {form}: sample={tokens['sample']} full={tokens['full']}"
+        )
+    for name in ("order", "advance", "winner"):
+        if name in out:
+            lines.append(f"{name}={out[name]}")
+    return "\n".join(lines)
+
+
+def main(argv: list[str]) -> int:
+    if len(argv) != 1:
+        print("usage: jevscore.py <study data folder>", file=sys.stderr)
+        return 2
+    checks = load_checks(Path(argv[0]))
+    print(
+        render(
+            {
+                "pairs": sum(len(c.targets) for c in checks),
+                "checks": len(checks),
+                "targets_protected": sum(
+                    t in c.protected for c in checks for t in c.targets
+                ),
+                "withheld": sum(len(c.withheld) for c in checks),
+                "full": {"A": present_row("full", checks)},
+            }
+        )
+    )
+    return 0
+
+
+if __name__ == "__main__":
+    sys.exit(main(sys.argv[1:]))
diff --git a/tests/skills/test_issue_jev_forms_score.py b/tests/skills/test_issue_jev_forms_score.py
new file mode 100644
index 000000000..5726b4ca9
--- /dev/null
+++ b/tests/skills/test_issue_jev_forms_score.py
@@ -0,0 +1,301 @@
+"""Offline tests of the winner rule and scorer of issue 1731: small made fixtures."""
+
+from __future__ import annotations
+
+import hashlib
+import importlib.util
+import json
+import sys
+from pathlib import Path
+
+import pytest
+
+ROOT = Path(__file__).resolve().parents[2]
+RESEARCH = ROOT / ".dev/issues/1731/research"
+
+
+def _load(name: str, path: Path):
+    if name in sys.modules:
+        return sys.modules[name]
+    spec = importlib.util.spec_from_file_location(name, path)
+    module = importlib.util.module_from_spec(spec)
+    sys.modules[name] = module
+    spec.loader.exec_module(module)
+    return module
+
+
+jevscore = _load("jev1731_score", RESEARCH / "jevscore.py")
+
+M = 1_000_000
+
+
+def write(path: Path, value) -> None:
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(json.dumps(value), encoding="utf-8")
+
+
+def add_pair(data, set_name, new, existing, numbers, scores, rulings, tokens=1000):
+    """One saved pair: its case, its present-form record and its saved rulings."""
+    name = f"p{new}-{existing}"
+    case = data / "cases" / set_name / name
+    write(case / "case.json", {"new": new, "existing": existing, "numbers": numbers})
+    (case / "description.md").write_text("Add a dark theme.\n", encoding="utf-8")
+    probabilities = {str(n): [0.01, scores.get(n, 0.01), 0.01, 0.01] for n in numbers}
+    attempts = {
+        "jev": {
+            "status": "ok",
+            "jev_probabilities": probabilities,
+            "jev_tokens": {"input": tokens},
+            "seconds": {"screen": 2.0},
+        },
+        "baseline": {
+            "status": "ok",
+            "rulings": {str(n): r for n, r in rulings.items()},
+        },
+    }
+    for arm, attempt in attempts.items():
+        write(
+            data / "records" / "F1" / arm / set_name / f"{name}.json",
+            {"existing": existing, "new": new, "attempts": [attempt]},
+        )
+
+
+def study_data(
+    tmp_path: Path, numbers=range(1, 101), bodies=None, second=False
+) -> Path:
+    """One check of two pairs (existing 2 and 10), and on request a second check."""
+    data = tmp_path / "data"
+    numbers = list(numbers)
+    pool = [
+        {"number": n, "state": "OPEN", "title": f"Title {n}", "body": "Some body."}
+        for n in numbers
+    ]
+    for record in pool:
+        record["body"] = (bodies or {}).get(record["number"], record["body"])
+    write(data / "pools" / "s0.json", pool)
+    write(data / "pools" / "today.json", pool)
+    for name in ("s0", "holdout"):
+        (data / "cases" / name).mkdir(parents=True)
+    # p500-10 sorts before p500-2 by name, so "lowest existing number" is not file order
+    add_pair(
+        data,
+        "s0",
+        500,
+        2,
+        numbers,
+        {2: 0.9, 3: 0.5, 10: 0.05, 6: 0.3, 7: 0.3},  # 6 and 7: kept, not marked
+        {2: "Overlap", 3: "Duplicate", 4: "Related"},
+        tokens=1111,
+    )
+    add_pair(
+        data,
+        "s0",
+        500,
+        10,
+        numbers,
+        {10: 0.4, 5: 0.1},
+        {10: "Duplicate", 5: "Overlap"},
+        tokens=9999,
+    )
+    if second:
+        add_pair(data, "holdout", 600, 1, numbers[:20], {1: 0.8}, {}, tokens=500)
+    return data
+
+
+def answers(numbers, form="B", stage_two=(), scores=None, other=0.01) -> dict:
+    names = jevscore.forms.question_names(form)
+    out = {}
+    for n in numbers:
+        value = (scores or {}).get(n, other)
+        out[str(n)] = dict.fromkeys(names, value)
+        if form == "D" and n in stage_two:
+            out[str(n)] |= dict.fromkeys(jevscore.forms.question_names("D", 2), value)
+    return out
+
+
+def result(numbers, form="B", tokens_per_issue=10, scores=None, freeze="f", **kwargs):
+    passed = [n for n in numbers if (scores or {}).get(n, 0.01) >= jevscore.forms.GATE]
+    passes = [{"issues": len(numbers), "tokens": tokens_per_issue * len(numbers)}]
+    if form == "D" and passed:
+        passes.append({"issues": len(passed), "tokens": 6 * len(passed)})
+    return {
+        "freeze": freeze,
+        "answers": answers(numbers, form, stage_two=passed, scores=scores, **kwargs),
+        "passes": passes,
+        "seconds": 1.5,
+    }
+
+
+def test_two_pairs_make_one_check_with_the_union_protected(tmp_path):
+    (check,) = jevscore.load_checks(study_data(tmp_path))
+    assert check.targets == (2, 10)
+    assert check.marked == {2, 3, 5, 10}
+    assert check.protected == {2, 3, 10}  # 5 is under 0.23 in the present form
+    # the record of the pair with the lowest existing number stands for the check
+    assert (check.tokens, check.seconds) == (1111, 2.0)
+    assert (check.present[2], check.present[10]) == (0.9, 0.05)
+
+
+def test_secret_like_line_protects_nothing_and_is_counted(tmp_path):
+    secretish = "pass" + "word: " + "abcd1234"  # built here so no file holds it
+    (check,) = jevscore.load_checks(study_data(tmp_path, bodies={3: secretish}))
+    assert check.withheld == {3}
+    assert check.protected == {2, 10}
+    assert 3 not in check.sendable and 3 not in jevscore.sample(check)
+
+
+def test_sample_keeps_the_known_issues_and_60_others_in_a_fixed_order(tmp_path):
+    (check,) = jevscore.load_checks(study_data(tmp_path))
+    members = jevscore.sample(check)
+    assert members == jevscore.sample(check)
+    ordered = sorted(
+        set(range(1, 101)) - {2, 3, 5, 10},
+        key=lambda n: hashlib.sha256(f"s0:500:{n}".encode()).hexdigest(),
+    )
+    assert members == sorted({2, 3, 5, 10, *ordered[:60]})
+
+
+@pytest.mark.parametrize(
+    ("lowest", "limit", "passes"),
+    [(0.06, 0.05, True), (0.50, 0.42, True), (0.02, 0.05, False)],
+)
+def test_limit_and_pass(tmp_path, lowest, limit, passes):
+    checks = jevscore.load_checks(study_data(tmp_path))
+    record = result(checks[0].sendable, scores={2: 0.9, 3: 0.9, 10: lowest})
+    row = jevscore.form_row(checks, {"s0-500": record})
+    assert row["limit"] == limit
+    assert row["passed"] is passes
+    assert row["targets_kept"] == (2 if passes else 1)
+    assert row["total"] == (3 if passes else 2)
+
+
+def test_a_check_without_a_complete_record_fails_the_form(tmp_path):
+    checks = jevscore.load_checks(study_data(tmp_path, second=True))
+    by_key = {c.key: c for c in checks}
+    record = result(by_key["s0-500"].sendable, scores={2: 0.9, 3: 0.9, 10: 0.9})
+    assert jevscore.form_row(checks, {"s0-500": record})["passed"] is False
+
+
+def test_only_complete_records_of_this_freeze_are_read(tmp_path):
+    checks = jevscore.load_checks(study_data(tmp_path))
+    results = tmp_path / "results"
+    path = jevscore.result_path(results, "B", "full", checks[0])
+    for record, found in [
+        (result(checks[0].sendable), 1),
+        (result(checks[0].sendable, freeze="old"), 0),
+        (result(checks[0].sendable[1:]), 0),
+    ]:
+        write(path, record)
+        assert len(jevscore.load_results(results, "B", "full", checks, "f")) == found
+    short = result([2, 3], "D", scores={2: 0.9})
+    assert jevscore.complete("D", short, [2, 3])
+    del short["answers"]["2"]["same_code"]  # past the gate, pass two missing
+    assert not jevscore.complete("D", short, [2, 3])
+
+
+PRESENT = (1000, 100)  # list length, tokens
+
+
+@pytest.mark.parametrize(
+    ("entries", "ranked"),
+    [
+        ({"B": (1001, 1)}, []),  # longer than the present form's: out
+        ({"B": (500, 90), "C": (600, 1)}, ["B", "C"]),  # shortest wins
+        ({"B": (500, 90), "C": (520, 40)}, ["C", "B"]),  # within 5 percent: tokens
+        # ruling 2: within 5 percent of the present form, only fewer tokens wins
+        ({"B": (970, 100)}, []),
+        ({"B": (970, 101)}, []),
+        ({"B": (970, 99)}, ["B"]),
+        ({"B": (1000, 99)}, ["B"]),
+        ({"B": (900, 500)}, ["B"]),  # more than 5 percent shorter: tokens do not count
+    ],
+)
+def test_order_of_forms(entries, ranked):
+    assert jevscore.order(entries, PRESENT) == ranked
+
+
+@pytest.mark.parametrize(
+    ("projected", "spent", "chosen"),
+    [
+        ({"B": 20 * M, "C": 15 * M, "D": 5 * M}, 0, ["B", "C"]),  # the second fits
+        ({"B": 30 * M, "C": 15 * M, "D": 5 * M}, 0, ["B"]),  # the second does not
+        # ruling 1: the first does not fit, so the next that does goes
+        ({"B": 39 * M, "C": 15 * M, "D": 5 * M}, 2 * M, ["C", "D"]),
+        ({"B": 39 * M, "C": 35 * M, "D": 5 * M}, 2 * M, ["C"]),
+        ({"B": 39 * M, "C": 39 * M, "D": 39 * M}, 2 * M, []),
+    ],
+)
+def test_forms_that_go_to_the_full_list(projected, spent, chosen):
+    assert jevscore.advance(["B", "C", "D"], projected, spent) == chosen
+
+
+def test_projection_of_a_one_pass_form(tmp_path):
+    checks = jevscore.load_checks(study_data(tmp_path, second=True))
+    first = next(c for c in checks if c.key == "s0-500")
+    record = result(jevscore.sample(first))
+    # the second check has no record: it takes the pooled 10 tokens an issue
+    assert jevscore.project("B", checks, {first.key: record}) == {
+        "sample": 10 * (len(jevscore.sample(first)) + 20),
+        "full": 10 * (100 + 20),
+    }
+
+
+def test_projection_of_the_two_pass_form(tmp_path):
+    (check,) = jevscore.load_checks(study_data(tmp_path))
+    members = jevscore.sample(check)
+    others = [n for n in members if n not in check.known]
+    # all four known issues and 15 of the 60 others pass the gate
+    scores = dict.fromkeys([*check.known, *others[:15]], 0.9)
+    record = result(members, "D", tokens_per_issue=4, scores=scores)
+    projected = jevscore.project("D", [check], {check.key: record})
+    assert projected == {
+        "sample": 4 * 64 + 6 * 19,
+        "full": 4 * 100 + round(6 * (4 + 0.25 * 96)),
+    }
+    none = result(members, "D", tokens_per_issue=4)
+    assert jevscore.project("D", [check], {check.key: none})["full"] == 400
+
+
+def save(results, form, step, checks, **kwargs):
+    for check in checks:
+        numbers = jevscore.step_numbers(check, step)
+        write(
+            jevscore.result_path(results, form, step, check),
+            result(numbers, form, **kwargs),
+        )
+
+
+def test_score_names_the_form_to_send_and_the_winner(tmp_path):
+    data = study_data(tmp_path)
+    checks = jevscore.load_checks(data)
+    results = tmp_path / "results"
+    good = {2: 0.9, 3: 0.9, 10: 0.9}
+    save(results, "B", "sample", checks, scores=good, tokens_per_issue=1)
+    out = jevscore.score(data, results, "f", 0)
+    assert out["advance"] == ["B"] and out["winner"] is None
+    save(results, "B", "full", checks, scores=good, tokens_per_issue=1)
+    out = jevscore.score(data, results, "f", 0)
+    assert out["winner"] == "B"
+    assert out["full"]["B"]["total"] == 3
+    assert "winner=B" in jevscore.render(out)
+    save(results, "B", "full", checks, scores={2: 0.9, 3: 0.9})  # one is lost
+    assert jevscore.score(data, results, "f", 0)["winner"] == "A"
+
+
+def test_the_present_form_wins_when_no_form_advances_from_the_sample(tmp_path):
+    data = study_data(tmp_path, second=True)
+    first, other = sorted(jevscore.load_checks(data), key=lambda c: c.key != "s0-500")
+    results = tmp_path / "results"
+    lost = {2: 0.9, 3: 0.9}  # issue 10 is protected and scores low
+    save(results, "B", "sample", [first], scores=lost, tokens_per_issue=1)
+    assert jevscore.score(data, results, "f", 0)["winner"] is None  # still sampling
+    save(results, "B", "sample", [other], scores={1: 0.9}, tokens_per_issue=1)
+    out = jevscore.score(data, results, "f", 0)
+    assert (out["advance"], out["winner"]) == ([], "A")
+
+
+def test_present_form_figures(tmp_path):
+    checks = jevscore.load_checks(study_data(tmp_path))
+    row = jevscore.present_row("full", checks)
+    assert (row["targets_kept"], row["targets"]) == (1, 2)
+    assert (row["total"], row["limit"], row["tokens"]) == (4, 0.23, 1111)

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/issues/1731/research/jevscore.py b/.dev/issues/1731/research/jevscore.py
index 2566a76e4..28dd73dd4 100644
--- a/.dev/issues/1731/research/jevscore.py
+++ b/.dev/issues/1731/research/jevscore.py
@@ -33,6 +33,7 @@ MARKS = ("Overlap", "Duplicate")
 PRESENT_LIMIT = 0.23
 LIMIT_RULE = {"margin": 0.08, "floor": 0.05, "ceiling": 1.0}
 OTHERS = 60
+SAMPLE_FORM_TOKENS = 5_000_000  # one form in the sample step
 ALL_STEPS_TOKENS = 40_000_000
 
 
@@ -319,13 +320,15 @@ def order(entries: dict, present: tuple[int, int]) -> list[str]:
 
 
 def advance(ranked: list[str], projected: dict[str, int], spent: int) -> list[str]:
-    """At most two forms for the full list; one that does not fit is skipped."""
-    chosen: list[str] = []
-    for form in ranked:
-        total = spent + sum(projected[f] for f in chosen) + projected[form]
-        if len(chosen) < 2 and total <= ALL_STEPS_TOKENS:
-            chosen.append(form)
-    return chosen
+    """The first form that fits, and the next one in the order if both fit."""
+    for place, form in enumerate(ranked):
+        total = spent + projected[form]
+        if total <= ALL_STEPS_TOKENS:
+            after = ranked[place + 1 : place + 2]
+            return [form] + [
+                f for f in after if total + projected[f] <= ALL_STEPS_TOKENS
+            ]
+    return []
 
 
 def score(data: Path, results: Path, freeze: str, spent: int) -> dict:
@@ -358,8 +361,17 @@ def score(data: Path, results: Path, freeze: str, spent: int) -> dict:
         if step == "sample":
             out["order"] = ranked
             out["advance"] = advance(ranked, tokens, spent)
-        else:
-            out["winner"] = (ranked[0] if ranked else "A") if rows else None
+            # A form is only left partly sampled when it would pass its sample limit.
+            unfinished = [
+                f
+                for f, row in rows.items()
+                if row["checks"] < len(checks)
+                and out["projected"][f]["sample"] <= SAMPLE_FORM_TOKENS
+            ]
+            none_goes = rows and not unfinished and not out["advance"]
+            out["winner"] = "A" if none_goes else None
+        elif rows:
+            out["winner"] = ranked[0] if ranked else "A"
     return out
 
 
diff --git a/tests/skills/test_issue_jev_forms_score.py b/tests/skills/test_issue_jev_forms_score.py
index 589475340..5726b4ca9 100644
--- a/tests/skills/test_issue_jev_forms_score.py
+++ b/tests/skills/test_issue_jev_forms_score.py
@@ -218,9 +218,10 @@ def test_order_of_forms(entries, ranked):
     ("projected", "spent", "chosen"),
     [
         ({"B": 20 * M, "C": 15 * M, "D": 5 * M}, 0, ["B", "C"]),  # the second fits
-        ({"B": 30 * M, "C": 15 * M, "D": 5 * M}, 0, ["B", "D"]),  # the second does not
+        ({"B": 30 * M, "C": 15 * M, "D": 5 * M}, 0, ["B"]),  # the second does not
         # ruling 1: the first does not fit, so the next that does goes
         ({"B": 39 * M, "C": 15 * M, "D": 5 * M}, 2 * M, ["C", "D"]),
+        ({"B": 39 * M, "C": 35 * M, "D": 5 * M}, 2 * M, ["C"]),
         ({"B": 39 * M, "C": 39 * M, "D": 39 * M}, 2 * M, []),
     ],
 )
@@ -281,6 +282,18 @@ def test_score_names_the_form_to_send_and_the_winner(tmp_path):
     assert jevscore.score(data, results, "f", 0)["winner"] == "A"
 
 
+def test_the_present_form_wins_when_no_form_advances_from_the_sample(tmp_path):
+    data = study_data(tmp_path, second=True)
+    first, other = sorted(jevscore.load_checks(data), key=lambda c: c.key != "s0-500")
+    results = tmp_path / "results"
+    lost = {2: 0.9, 3: 0.9}  # issue 10 is protected and scores low
+    save(results, "B", "sample", [first], scores=lost, tokens_per_issue=1)
+    assert jevscore.score(data, results, "f", 0)["winner"] is None  # still sampling
+    save(results, "B", "sample", [other], scores={1: 0.9}, tokens_per_issue=1)
+    out = jevscore.score(data, results, "f", 0)
+    assert (out["advance"], out["winner"]) == ([], "A")
+
+
 def test_present_form_figures(tmp_path):
     checks = jevscore.load_checks(study_data(tmp_path))
     row = jevscore.present_row("full", checks)

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1731/research/jevscore.py:324 anchor="The first goes, and then the second, each only while tokens already spent plus the projections of the forms sent stay within 40 million" chk=n,n,n,y family=full-list-selection fix=Skip non-fitting forms only to find the first one (the coordinator's ruling), then let only the next form in the order join if it fits; change the expected result at test line 221 to ["B"]. covers="The first goes, and then the second" first=A1 origin=new: If the second form does not fit, the code sends the third instead (test line 221 expects B and D). The plan names only the first two. The coordinator's ruling allows skipping ahead only when "the first form's projection does not fit".
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/issues/1731/research/jevscore.py:362 anchor="If none is left, `A` at 0.23." chk=n,n,n,y family=winner-fallback fix=Report winner A when no form advances from a finished sample step, and add a test for it. covers="If none is left, `A` at 0.23." first=A1 origin=new: If no form advances, nothing is sent on the full list, so there are no full records and the script prints winner=None instead of A.

Saved-probe re-check hit locations (may be empty): 
.dev/issues/1731/research/jevscore.py:322
.dev/issues/1731/research/jevscore.py:363
tests/skills/test_issue_jev_forms_score.py:218
tests/skills/test_issue_jev_forms_score.py:228
tests/skills/test_issue_jev_forms_score.py:229
.dev/issues/1731/research/jevscore.py:1
.dev/issues/1731/research/jevscore.py:335
.dev/issues/1731/research/jevscore.py:372
.dev/issues/1731/research/jevscore.py:374
.dev/issues/1731/research/jevscore.py:399
tests/skills/test_issue_jev_forms_score.py:1
tests/skills/test_issue_jev_forms_score.py:268
tests/skills/test_issue_jev_forms_score.py:275
tests/skills/test_issue_jev_forms_score.py:278
tests/skills/test_issue_jev_forms_score.py:280
tests/skills/test_issue_jev_forms_score.py:282
tests/skills/test_issue_jev_forms_score.py:291
tests/skills/test_issue_jev_forms_score.py:294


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
