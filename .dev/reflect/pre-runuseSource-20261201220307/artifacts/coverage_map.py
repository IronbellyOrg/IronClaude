"""Wave 1B: Pass 1 (regex) and Pass 2 (quote-pinned inferred rows) + containment matching.
Deterministic: pure string arithmetic. Run: uv run python -I coverage_map.py"""
import json, re, os

ROOT = "/home/coder/workspaces/worktrees/IronClaude/issue-755-runuse"
PKG = ROOT + "/.dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551"
OUT = ROOT + "/.dev/reflect/pre-runuseSource-20261201220307/artifacts"
SPEC = PKG + "/source.md"
PLAN = PKG + "/TASK-WF-runuseSource-20261201-215551.md"
SPEC_REL = ".dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md"

# (id, line, verbatim quote). A row whose quote is not a substring of its cited line is DROPPED.
ROWS = [
 ("INF-001", 9, "Answer one open question with a recorded test: can `orca orchestration run-use` switch a bound terminal to another Run and back without losing queued messages?"),
 ("INF-002", 11, "This plan delivers (a) a written manual procedure, (b) an isolation design that cannot touch live Runs, (c) a result file that starts as \"NOT RUN\" and is filled in when someone runs the procedure"),
 ("INF-003", 11, "It does not run the live test in the suite and does not change the Run rule."),
 ("INF-004", 24, "the test runs against a second, separate Orca runtime with its own data directory, started and driven only from a scrubbed environment."),
 ("INF-005", 26, "Disposable workspace: `mktemp -d /tmp/runuse-test.XXXXXXXX` holds a private HOME, a private data directory, a throwaway `git init` repository and the log."),
 ("INF-006", 27, "Every later `orca` call also uses `env -i` with the same HOME and data path."),
 ("INF-007", 28, "Disposable workers: plain shell terminals in the second runtime, not Claude agents"),
 ("INF-008", 29, "Guard before every mutating step, read-only: (a) `orca status --json` must show a runtime id different from `d5218d1b-e81d-43a0-ac24-d8d966aedc74` and a data path under the temporary directory"),
 ("INF-009", 29, "`orca orchestration run-list --json` must be empty or hold only Runs created by this test, and must contain none of the four live Run ids above."),
 ("INF-010", 30, "If a second runtime cannot be proved separate (same runtime id, same data path, or `orca serve` exits 3), the live test is not run."),
 ("INF-011", 31, "Cleanup: stop the second runtime (its own process only, by the pid printed at start), then remove the temporary directory."),
 ("INF-012", 38, "In the second runtime, the test coordinator terminal creates Run A (`run-create`), then Run B."),
 ("INF-013", 40, "Without acknowledging, `run-use --id <Run B>`. Record `run-current`."),
 ("INF-014", 41, "`run-use --id <Run A>` again. Record `run-current`, then `check` (plain) and `check --peek`, and compare with step 3."),
 ("INF-015", 42, "Acknowledge the batch with `--ack` and confirm the next batch and the end of the queue."),
 ("INF-016", 43, "Fenced caller: from a terminal that is not the bound coordinator (a worker terminal), run `check` and `run-use` against Run A and record the exact error shape"),
 ("INF-017", 44, "Repeat steps 3 to 5 once with a restart of the second runtime in between"),
 ("INF-018", 48, "Does `run-use` switch a bound terminal to another Run and back"),
 ("INF-019", 49, "Are queued messages lost: message ids and texts visible before the switch, after switching back, and whether any batch was replayed or reordered."),
 ("INF-020", 50, "What `check` says right after each switch (the Delivery id, the batch contents, empty or not, which Run it reads)."),
 ("INF-021", 51, "What a fenced caller sees: the exact error text and code, and whether it changes any Run state."),
 ("INF-022", 52, "Whether anything in the live runtime changed: `run-list` of the live runtime read before and after (read-only, from the live session), identical or not."),
 ("INF-023", 54, "`PASS` (no loss, switch and return work, no live change), `FAIL` (loss, reorder or replay found, or any live change), `INCONCLUSIVE` (isolation could not be proved, or a step could not be completed), `NOT RUN`."),
 ("INF-024", 58, "Manual procedure, tracked: `docs/developer-guide/orca-run-use-test.md`."),
 ("INF-025", 59, "Result file, tracked: `docs/developer-guide/orca-run-use-test-result.md`. Ships now with verdict `NOT RUN` and an empty observation table"),
 ("INF-026", 60, "The suite must not start Orca, call `orca`, or need network."),
 ("INF-027", 60, "a verdict of `PASS` or `FAIL` requires a filled disposable runtime id that differs from the live runtime id and no live Run id anywhere in the file"),
 ("INF-028", 60, "the WORKER-CONTRACT.md second-Run sentence still names this test"),
 ("INF-029", 61, "Nothing else: no new hook, no sweep change, no change to the Run rule text"),
 ("INF-030", 71, "Never create, switch, close or reset a Run, worker or terminal in the live runtime or in Run `run_194a4f5c4a71`"),
 ("INF-031", 73, "the live run itself waits for the coordinator's go after `/sc:implement`"),
]

STOP = set("a an the and or but of to in on at by for with from as is are was were be been being it its this that these those not no do does did has have had will would should can could may must into than then so if when which who whom what up out over under after before again also only own same such too very".split())

def words(s):
    return [w for w in re.findall(r"[a-z0-9_]+", s.casefold()) if w not in STOP and len(w) > 1]

spec_lines = open(SPEC).read().split("\n")
# Pass 1: ID_REGEX outside fenced code
ID = re.compile(r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b")
parsed, fence = [], False
for i, l in enumerate(spec_lines, 1):
    if l.strip().startswith("```"):
        fence = not fence
        continue
    if not fence:
        parsed += [(m.group(1), i) for m in ID.finditer(l)]

# tasks of the plan
plan = open(PLAN).read()
tasks = re.split(r"(?m)^## Task (\d+):", plan)
task_txt = {int(tasks[i]): tasks[i + 1] for i in range(1, len(tasks), 2)}
task_words = {k: set(words(v)) for k, v in task_txt.items()}

matrix, dropped = [], []
for rid, line, q in ROWS:
    if q not in spec_lines[line - 1]:
        dropped.append((rid, line)); continue
    w = set(words(q))
    best = max(((len(w & tw) / len(w), -k, k) for k, tw in task_words.items()), key=lambda x: (x[0], x[1]))
    ratio, task = best[0], best[2]
    ok = ratio >= 0.6
    matrix.append({"id": rid, "source": "inferred", "cite": f"{SPEC_REL}:{line}", "quote": q,
                   "best_task": task, "ratio": round(ratio, 3),
                   "match_method": "containment" if ok else "none",
                   "matched_task_ids": [task] if ok else []})

total = len(matrix)
matched = sum(1 for r in matrix if r["match_method"] == "containment")
unm = [r["id"] for r in matrix if r["match_method"] == "none"]
summary = {"parsed_count": len(parsed), "inferred_count": total, "dropped_rows": dropped,
           "coverage_pct": None, "coverage_pct_union": round(matched / total, 4) if total else None,
           "unmapped_requirements_union": unm, "S_dev_density": round(len(unm) / total, 4) if total else None,
           "coverage_degraded": "parsed-sparse" if total > len(parsed) else None, "task_count": len(task_txt)}
json.dump({"summary": summary, "matrix": matrix}, open(OUT + "/coverage-matrix.json", "w"), indent=1)
print(json.dumps(summary, indent=1))
for r in matrix:
    print(r["id"], "T%d" % r["best_task"], r["ratio"], r["match_method"])
