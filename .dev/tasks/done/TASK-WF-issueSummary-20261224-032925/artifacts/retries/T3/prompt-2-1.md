cbc7d190ca6bf0a5f1f32c90701c3e51ce5f3832
Review one task for spec compliance.

Task brief: ## Task 3: Write the runner with size records, limits and a hard stop

Depends on: Task 2

Write `.dev/issues/1731/research/jevrun.py` with the commands `freeze`, `send` and `score`, each taking `--data <folder>` (the study's data folder). `send` also takes `--step sample|full`, `--forms <letters>`, `--first <N checks>` and `--dry-run`.

Reuse the study's sender: load `.dev/issues/1104/research/run.py` with its own `load_module` pattern, set `JEV_WAITS = ()` so that `call_jev` sends each request exactly once, and send a check's requests in waves of 8 with `send_jev`. The first call whose status is not `ok` (HTTP 402, 429, any other error, or an invalid reply) stops the run after that wave with a non-zero exit. A later run by a person skips checks already saved under the current freeze and sends the rest. Each saved check records its elapsed seconds from first request to last reply, which are its screen seconds (M8).

Before the first request of a `send`, print and append to `research/sizes.jsonl`: step, forms, checks, requests, estimated tokens (request bytes divided by 3.5; M3: for `D`, pass two is counted for every issue), and the decision the step can change. Refuse, sending nothing, when the estimate plus what the ledger in `data/` shows as spent would pass 5 million for one form in the sample step or 40 million in all. Check both limits again before every wave with that wave's estimate, and stop with a non-zero exit before a wave that would pass one (M3). Spent is the reported input tokens of every reply, and the estimate for a request that reported none.

`freeze` writes `research/freeze.json` with the sha256 of `jevforms.py`, `jevscore.py`, `jevrun.py`, the study's `run.py` and `manifest.json`, `fetch_candidates.py`, `comment_scan.py`, and every data file the scorer or the forms read. It refuses to overwrite once the ledger holds a request, except with `freeze --again` (M9): on a runner fault the executor stops and reports, and only the coordinator may order that command, which keeps the old freeze file under a numbered name and the spent total. Each saved check records the sha256 of the `freeze.json` it was sent under, and after `freeze --again` a check saved under an earlier freeze is refused: `send` sends it again and `score` does not read it. `send` and `score` refuse on any mismatch. Exception (M1): `send --dry-run` needs no freeze file and never refuses on a limit. Raw results go to `research/data/`, which gets a `.gitignore` holding `*` before anything is written there.

Covers: REQ-1731001

Acceptance criteria:

- `tests/skills/test_issue_jev_forms_run.py`, with a fake transport and no network, shows: an HTTP 402 and an HTTP 429 reply each stop the run after one wave with no request sent twice (the study's sender would have retried the 429); a rerun sends only the missing checks; a send over either limit sends nothing; a changed frozen file blocks `send`; `--dry-run` sends nothing and needs no freeze file; a wave that would pass a limit is never sent and the run exits non-zero; the estimate for `D` counts pass two for every issue (F1); no key or address appears in output or files; `score` reads what a fake-transport `send` saved (M6); a saved check holds its elapsed seconds; `freeze` refuses to overwrite once a request is logged; after `freeze --again` a check saved under the old freeze is sent again and is not scored.
- `uv run pytest tests/skills/` passes, and `uv run ruff check .dev/issues/1731/research tests/skills` is clean.
- Start state: none, reads no runtime id at start: .dev/issues/1104/research/run.py:470

AC ids: T3.AC1 = bullet 1; T3.AC2 = bullet 2; T3.AC3 = bullet 3

(Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1731/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/TASK-WF-issueSummary-20261224-032925.md)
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
Start sha: cbc7d190ca6bf0a5f1f32c90701c3e51ce5f3832
Diff against the start snapshot: 
diff --git a/.dev/issues/1731/research/jevrun.py b/.dev/issues/1731/research/jevrun.py
new file mode 100644
index 000000000..55651535d
--- /dev/null
+++ b/.dev/issues/1731/research/jevrun.py
@@ -0,0 +1,361 @@
+"""Runner of the issue 1731 study: freeze the inputs, send to Jev, score.
+
+jevrun.py freeze [--again] --data <study data folder>
+jevrun.py send --step sample|full --forms BCDEF [--first N] [--dry-run] --data <...>
+jevrun.py score --data <study data folder>
+
+``send`` spends money, so only the coordinator runs it. No request is retried within
+a run: the first call that is not ``ok`` stops the run after its wave of 8. A check is
+saved only when all its replies are in, so a later run sends an unsaved check again in
+full.
+"""
+
+from __future__ import annotations
+
+import argparse
+import importlib.metadata
+import importlib.util
+import json
+import sys
+import time
+import uuid
+from pathlib import Path
+
+sys.dont_write_bytecode = True  # the earlier study's folder is read-only
+
+
+def _load_score():
+    if "jev1731_score" not in sys.modules:
+        path = Path(__file__).resolve().with_name("jevscore.py")
+        spec = importlib.util.spec_from_file_location("jev1731_score", path)
+        module = importlib.util.module_from_spec(spec)
+        sys.modules[spec.name] = module
+        spec.loader.exec_module(module)
+    return sys.modules["jev1731_score"]
+
+
+jevscore = _load_score()
+forms, study = jevscore.forms, jevscore.study
+study.JEV_WAITS = ()  # call_jev then sends each request exactly once
+
+HERE = Path(__file__).resolve().parent
+WAVE = 8
+BYTES_PER_TOKEN = 3.5
+CONF = {"settings": study.read_json(forms.STUDY / "manifest.json")["settings"]}
+CONF["settings"]["parallel_calls"] = WAVE
+DECISIONS = {
+    "first": "which forms are worth sampling, and whether one or two forms can fit "
+    "on the full list inside 40 million tokens",
+    "sample": "which one or two forms go to the full list",
+    "full": "which form, if any, replaces the present one",
+}
+
+
+class Stop(Exception):
+    """The command cannot go on. ``code`` 2: nothing was sent; 1: stopped part way."""
+
+    def __init__(self, message: str, code: int = 2):
+        super().__init__(message)
+        self.code = code
+
+
+def estimate(requests: list) -> int:
+    return round(sum(forms.body_bytes(*r) for r in requests) / BYTES_PER_TOKEN)
+
+
+# --------------------------------------------------------------------------- freeze
+
+
+def inputs(data: Path) -> dict[str, Path]:
+    """Every file the forms and the scorer read, and the code that reads them."""
+    files = {
+        path.name: path
+        for path in (HERE / "jevforms.py", HERE / "jevscore.py", HERE / "jevrun.py")
+    }
+    for path in (
+        forms.STUDY / "run.py",
+        forms.STUDY / "manifest.json",
+        forms.SCRIPTS / "fetch_candidates.py",
+        forms.SCRIPTS / "comment_scan.py",
+    ):
+        files[path.name] = path
+    found = []
+    root = jevscore.records_root(data)
+    for set_name, pool in jevscore.SETS.items():
+        found += [data / "pools" / f"{pool}.json"]
+        found += (data / "cases" / set_name).glob("*/case.json")
+        found += (data / "cases" / set_name).glob("*/description.md")
+        found += (root / "jev" / set_name).glob("*.json")
+        found += (root / "baseline" / set_name).glob("*.json")
+    for path in found:
+        files[f"data/{path.relative_to(data).as_posix()}"] = path
+    return files
+
+
+def hashes(data: Path) -> dict[str, str]:
+    out = {name: study.sha256_file(path) for name, path in inputs(data).items()}
+    # form E reads code fences with this package
+    out["markdown-it-py"] = importlib.metadata.version("markdown-it-py")
+    return dict(sorted(out.items()))
+
+
+def protect(research: Path) -> Path:
+    """Issue text and scores stay out of git: data/ ignores itself before it holds any."""
+    data = research / "data"
+    data.mkdir(parents=True, exist_ok=True)
+    (data / ".gitignore").write_text("*\n", encoding="utf-8")
+    return data
+
+
+def cmd_freeze(research: Path, args) -> int:
+    path = research / "freeze.json"
+    number = 1
+    files = hashes(args.data)  # before anything moves: a wrong folder changes nothing
+    if path.is_file():
+        number = study.read_json(path)["number"]
+        if entries(research):
+            if not args.again:
+                raise Stop(
+                    "a request is logged: only the coordinator may order freeze --again"
+                )
+            path.replace(research / f"freeze-{number}.json")
+            number += 1
+    protect(research)
+    study.write_json(path, {"number": number, "files": files})
+    print(f"freeze {number}: {study.sha256_file(path)}")
+    return 0
+
+
+def check_freeze(research: Path, data: Path) -> str:
+    """The sha256 of freeze.json, once every frozen input still matches it."""
+    path = research / "freeze.json"
+    if not path.is_file():
+        raise Stop("no freeze.json: run freeze first")
+    frozen, now = study.read_json(path)["files"], hashes(data)
+    changed = sorted(n for n in set(frozen) | set(now) if frozen.get(n) != now.get(n))
+    if changed:
+        raise Stop(f"changed since the freeze: {', '.join(changed[:5])}")
+    return study.sha256_file(path)
+
+
+# --------------------------------------------------------------------------- ledger
+
+
+def entries(research: Path) -> list[dict]:
+    path = research / "data/ledger.jsonl"
+    if not path.is_file():
+        return []
+    return [json.loads(line) for line in path.read_text().splitlines() if line]
+
+
+def spent(research: Path, form: str | None = None, step: str | None = None) -> int:
+    """Reported input tokens; a wave with no settled line counts at its estimate."""
+    waves = {e["wave"]: e for e in entries(research)}  # the last line of a wave wins
+    return sum(
+        e["tokens"]
+        for e in waves.values()
+        if form in (None, e["form"]) and step in (None, e["step"])
+    )
+
+
+def log(path: Path, entry: dict) -> None:
+    with open(path, "a", encoding="utf-8") as handle:
+        handle.write(json.dumps(entry) + "\n")
+
+
+def check_limits(research: Path, step: str, by_form: dict[str, int]) -> None:
+    """Raise when the estimates on top of what is spent would pass a limit."""
+    if step == "sample":
+        for form, tokens in by_form.items():
+            if spent(research, form, "sample") + tokens > jevscore.SAMPLE_FORM_TOKENS:
+                raise Stop(
+                    f"form {form} would pass 5 million tokens in the sample step"
+                )
+    if spent(research) + sum(by_form.values()) > jevscore.ALL_STEPS_TOKENS:
+        raise Stop("this would pass 40 million tokens in all")
+
+
+# --------------------------------------------------------------------------- send
+
+
+def build(form: str, check, step: str, stage: int = 1, only=None) -> list:
+    numbers = set(jevscore.step_numbers(check, step) if only is None else only)
+    lines, _ = forms.issue_lines(
+        form, [r for r in check.records if r["number"] in numbers]
+    )
+    return forms.requests(form, check.description, lines, stage)
+
+
+def planned(form: str, check, step: str) -> list:
+    """Every request a check may need; form D's pass two is counted for every issue."""
+    requests = build(form, check, step)
+    if form == "D":
+        requests += build(form, check, step, stage=2)
+    return requests
+
+
+def send_waves(research: Path, form: str, step: str, requests: list) -> dict:
+    """Send in waves of 8; the answers, the reported tokens and the issue count."""
+    answers: dict[str, dict] = {}
+    total = issues = 0
+    ledger = research / "data/ledger.jsonl"
+    for start in range(0, len(requests), WAVE):
+        wave = requests[start : start + WAVE]
+        guess = estimate(wave)
+        try:
+            check_limits(research, step, {form: guess})
+        except Stop as stop:
+            raise Stop(f"stopped before a wave: {stop}", code=1) from None
+        entry = {"wave": uuid.uuid4().hex, "form": form, "step": step}
+        log(ledger, entry | {"tokens": guess})
+        calls = study.send_jev(CONF, wave)
+        used = [
+            call.tokens.get("input", estimate([request]))
+            for call, request in zip(calls, wave)
+        ]
+        log(ledger, entry | {"tokens": sum(used)})
+        failed = sorted({call.reason for call in calls if call.status != "ok"})
+        if failed:
+            raise Stop(f"Jev did not answer: {'; '.join(failed)}", code=1)
+        total += sum(used)
+        for call, (state, _) in zip(calls, wave):
+            issues += len(state["existing_issues"])
+            for qid, value in call.answers.items():
+                number, name = qid[1:].split("_", 1)
+                answers.setdefault(number, {})[name] = value
+    return {"answers": answers, "tokens": total, "issues": issues}
+
+
+def send_check(research: Path, form: str, check, step: str, freeze: str) -> None:
+    requests = build(form, check, step)
+    started = time.monotonic()  # first request to last reply
+    first = send_waves(research, form, step, requests)
+    answers, passes = first["answers"], [first]
+    if form == "D":
+        gate = forms.passed_gate({int(n): a for n, a in answers.items()})
+        if gate:
+            second = send_waves(
+                research, form, step, build(form, check, step, stage=2, only=gate)
+            )
+            passes.append(second)
+            for number, by_name in second["answers"].items():
+                answers[number] |= by_name
+    study.write_json(
+        jevscore.result_path(research / "data/results", form, step, check),
+        {
+            "freeze": freeze,
+            "answers": answers,
+            "passes": [{k: p[k] for k in ("issues", "tokens")} for p in passes],
+            "seconds": time.monotonic() - started,
+        },
+        indent=None,
+    )
+
+
+def cmd_send(research: Path, args) -> int:
+    letters = list(dict.fromkeys(args.forms))
+    if not letters or set(letters) - set(forms.FORMS):
+        raise Stop(f"--forms takes letters of {forms.FORMS}")
+    if args.first is not None and args.first < 1:
+        raise Stop("--first takes a number of checks from 1")
+    freeze = "" if args.dry_run else check_freeze(research, args.data)
+    checks = jevscore.load_checks(args.data)
+    wanted = checks[: args.first]
+    pending = {}
+    for form in letters:
+        saved = (
+            {}
+            if args.dry_run
+            else jevscore.load_results(
+                research / "data/results", form, args.step, checks, freeze
+            )
+        )
+        pending[form] = [c for c in wanted if c.key not in saved]
+
+    by_form, requests = {}, 0
+    for form in letters:
+        built = [r for c in pending[form] for r in planned(form, c, args.step)]
+        by_form[form] = estimate(built)
+        requests += len(built)
+        print(
+            f"form {form}: checks={len(pending[form])} requests={len(built)} "
+            f"estimated_tokens={by_form[form]}"
+        )
+    size = {
+        "step": args.step,
+        "forms": "".join(letters),
+        "checks": len({c.key for form in letters for c in pending[form]}),
+        "requests": requests,
+        "estimated_tokens": sum(by_form.values()),
+        "by_form": by_form,
+        "decision": DECISIONS["first" if args.first else args.step],
+    }
+    print(
+        f"step={size['step']} forms={size['forms']} checks={size['checks']} "
+        f"requests={requests} estimated_tokens={size['estimated_tokens']}"
+    )
+    print(f"decision this can change: {size['decision']}")
+    if args.dry_run or not requests:
+        return 0
+
+    check_limits(research, args.step, by_form)
+    flagged = [
+        c.key
+        for form in letters
+        for c in pending[form]
+        if forms.scan.kinds_found(forms.new_issue(c.description))
+    ]
+    if flagged:
+        raise Stop(f"a new issue holds a secret-like line: {flagged[0]}")
+    refusal = study.jev_refusal()
+    if refusal:
+        raise Stop(refusal)
+    protect(research)
+    log(research / "sizes.jsonl", size)
+    for form in letters:
+        for check in pending[form]:
+            send_check(research, form, check, args.step, freeze)
+            print(f"saved {form} {check.key} spent={spent(research)}", flush=True)
+    return 0
+
+
+# --------------------------------------------------------------------------- score
+
+
+def cmd_score(research: Path, args) -> int:
+    freeze = check_freeze(research, args.data)
+    total = spent(research)
+    out = jevscore.score(args.data, research / "data/results", freeze, total)
+    print(jevscore.render(out))
+    print(f"spent={total}")
+    return 0
+
+
+def main(argv: list[str] | None = None, research: Path = HERE) -> int:
+    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
+    commands = parser.add_subparsers(dest="command", required=True)
+    freeze = commands.add_parser("freeze")
+    freeze.add_argument("--again", action="store_true")
+    send = commands.add_parser("send")
+    send.add_argument("--step", choices=("sample", "full"), required=True)
+    send.add_argument("--forms", required=True)
+    send.add_argument("--first", type=int)
+    send.add_argument("--dry-run", action="store_true")
+    score = commands.add_parser("score")
+    for command, run in (
+        (freeze, cmd_freeze),
+        (send, cmd_send),
+        (score, cmd_score),
+    ):
+        command.add_argument("--data", type=Path, required=True)
+        command.set_defaults(run=run)
+    args = parser.parse_args(argv)
+    try:
+        return args.run(research, args)
+    except Stop as stop:
+        print(f"STOP: {stop}", file=sys.stderr)
+        return stop.code
+
+
+if __name__ == "__main__":
+    sys.exit(main())
diff --git a/tests/skills/test_issue_jev_forms_run.py b/tests/skills/test_issue_jev_forms_run.py
new file mode 100644
index 000000000..c05c97ef3
--- /dev/null
+++ b/tests/skills/test_issue_jev_forms_run.py
@@ -0,0 +1,227 @@
+"""Offline tests of the runner of issue 1731: a fake transport, no network."""
+
+from __future__ import annotations
+
+import importlib.util
+import io
+import json
+import sys
+import urllib.error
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
+runner = _load("jev1731_run", RESEARCH / "jevrun.py")
+made = _load(
+    "jev1731_score_fixtures",
+    Path(__file__).with_name("test_issue_jev_forms_score.py"),
+)
+jevscore, forms = runner.jevscore, runner.forms
+
+ADDRESS, KEY = "https://jev.invalid/v1", "made-up-key-value"
+
+
+class Jev:
+    """Answers high for the targets; records each body; can refuse with a status."""
+
+    def __init__(self, status: int | None = None, tokens: int = 100):
+        self.status, self.tokens, self.bodies = status, tokens, []
+
+    def __call__(self, url, headers, data, timeout):
+        self.bodies.append(data)
+        if self.status:
+            raise urllib.error.HTTPError(url, self.status, "no", {}, io.BytesIO(b""))
+        body = json.loads(data)
+        answers = {
+            qid: {"noul": 0.9 if qid.split("_")[0] in ("i2", "i3", "i10") else 0.01}
+            for qid in body["questions"]
+        }
+        return json.dumps(
+            {
+                "model": body["model"],
+                "usage": {"input_tokens": self.tokens, "output_tokens": 1},
+                "answers": answers,
+            }
+        ).encode()
+
+
+class Run:
+    def __init__(self, tmp_path, monkeypatch, **data):
+        self.research = tmp_path / "research"
+        self.data = made.study_data(tmp_path, **data)
+        self.monkeypatch = monkeypatch
+        monkeypatch.setenv("JEV_API_URL", ADDRESS)
+        monkeypatch.setenv("JEV_API_KEY", KEY)
+        self.jev = self.serve()
+
+    def serve(self, **kwargs) -> Jev:
+        self.jev = Jev(**kwargs)
+        self.monkeypatch.setattr(runner.study, "http_post", self.jev)
+        return self.jev
+
+    def __call__(self, *argv: str) -> int:
+        return runner.main([*argv, "--data", str(self.data)], research=self.research)
+
+    def send(self, *argv: str, step: str = "sample", letters: str = "B") -> int:
+        return self("send", "--step", step, "--forms", letters, *argv)
+
+    def saved(self, form="B", step="sample") -> list[Path]:
+        return sorted((self.research / "data/results" / form / step).glob("*.json"))
+
+
+@pytest.fixture
+def run(tmp_path, monkeypatch):
+    return Run(tmp_path, monkeypatch)
+
+
+@pytest.fixture
+def long_run(tmp_path, monkeypatch):
+    """400 issues: 13 requests on the full list, so two waves."""
+    return Run(tmp_path, monkeypatch, numbers=range(1, 401))
+
+
+@pytest.mark.parametrize("status", [402, 429])
+def test_a_refusal_stops_after_one_wave_and_nothing_is_sent_twice(long_run, status):
+    assert long_run("freeze") == 0
+    jev = long_run.serve(status=status)
+    assert long_run.send(step="full") == 1
+    assert len(jev.bodies) == 8 and len(set(jev.bodies)) == 8
+    assert long_run.saved(step="full") == []
+    assert runner.spent(long_run.research) > 0  # no usage reported: the estimates
+
+
+def test_a_rerun_sends_only_the_missing_checks(tmp_path, monkeypatch):
+    run = Run(tmp_path, monkeypatch, second=True)
+    assert run("freeze") == 0
+    assert run.send("--first", "1") == 0
+    first = len(run.jev.bodies)
+    assert [p.name for p in run.saved()] == ["s0-500.json"]
+    run.serve()
+    assert run.send() == 0
+    assert len(run.jev.bodies) == 1 and first == 2
+    assert [p.name for p in run.saved()] == ["holdout-600.json", "s0-500.json"]
+    run.serve()
+    assert run.send() == 0
+    assert run.jev.bodies == []
+
+
+@pytest.mark.parametrize("limit", ["SAMPLE_FORM_TOKENS", "ALL_STEPS_TOKENS"])
+def test_a_send_over_a_limit_sends_nothing(run, monkeypatch, limit):
+    assert run("freeze") == 0
+    monkeypatch.setattr(jevscore, limit, 10)
+    assert run.send() == 2
+    assert run.jev.bodies == [] and runner.entries(run.research) == []
+
+
+def test_a_wave_that_would_pass_a_limit_is_not_sent(long_run, monkeypatch):
+    assert long_run("freeze") == 0
+    jev = long_run.serve(tokens=10_000_000)  # far above the estimate
+    monkeypatch.setattr(jevscore, "ALL_STEPS_TOKENS", 80_000_001)
+    assert long_run.send(step="full") == 1
+    assert len(jev.bodies) == 8
+
+
+@pytest.mark.parametrize("changed", ["pools/s0.json", "cases/s0/p500-2/description.md"])
+def test_a_changed_frozen_file_blocks_a_send(run, capsys, changed):
+    assert run("freeze") == 0
+    path = run.data / changed
+    path.write_text(path.read_text() + "\n")
+    assert run.send() == 2
+    assert run.jev.bodies == []
+    assert f"data/{changed}" in capsys.readouterr().err
+
+
+def test_dry_run_sends_nothing_and_needs_no_freeze(run, monkeypatch, capsys):
+    monkeypatch.delenv("JEV_API_KEY")
+    monkeypatch.setattr(jevscore, "ALL_STEPS_TOKENS", 10)
+    assert run.send("--dry-run", letters="BCDEF") == 0
+    assert run.jev.bodies == [] and not run.research.exists()
+    out = capsys.readouterr().out
+    assert "form D: checks=1" in out and "estimated_tokens=" in out
+
+
+def test_the_estimate_of_d_counts_pass_two_for_every_issue(run):
+    (check,) = jevscore.load_checks(run.data)
+    both = [runner.build("D", check, "full", stage) for stage in (1, 2)]
+    assert [len(r[0][1]) for r in both] == [32, 96]
+    assert runner.estimate(runner.planned("D", check, "full")) == runner.estimate(
+        both[0] + both[1]
+    )
+
+
+def test_neither_key_nor_address_reaches_output_or_files(run, capsys):
+    assert run("freeze") == 0
+    assert run.send() == 0
+    run.serve(status=500)
+    assert run.send(step="full") == 1
+    seen = capsys.readouterr()
+    written = "".join(p.read_text() for p in run.research.rglob("*") if p.is_file())
+    for text in (seen.out, seen.err, written):
+        assert KEY not in text and "jev.invalid" not in text
+    assert (run.research / "data/.gitignore").read_text() == "*\n"
+
+
+def test_score_reads_what_send_saved(run, capsys):
+    assert run("freeze") == 0
+    assert run.send(letters="BD") == 0
+    sizes = (run.research / "sizes.jsonl").read_text().splitlines()
+    assert json.loads(sizes[0])["forms"] == "BD"
+    record = json.loads(run.saved("D")[0].read_text())
+    assert len(record["passes"]) == 2 and record["seconds"] >= 0
+    capsys.readouterr()
+    assert run("score") == 0
+    out = capsys.readouterr().out
+    assert "sample B: checks=1" in out and "sample D: checks=1" in out
+    assert f"spent={runner.spent(run.research)}" in out
+
+
+def test_freeze_again_keeps_the_spent_total_and_resends(run, capsys):
+    assert run("freeze") == 0
+    assert run("freeze") == 0  # nothing logged yet
+    assert run.send() == 0
+    total = runner.spent(run.research)
+    assert run("freeze") == 2
+    assert run("freeze", "--again") == 0
+    assert (run.research / "freeze-1.json").is_file()
+    assert runner.spent(run.research) == total
+    capsys.readouterr()
+    assert run("score") == 0
+    assert "sample B" not in capsys.readouterr().out
+    run.serve()
+    assert run.send() == 0
+    assert len(run.jev.bodies) == 2
+
+
+def test_freeze_again_with_a_wrong_folder_keeps_the_freeze(run, tmp_path):
+    assert run("freeze") == 0
+    assert run.send() == 0
+    before = (run.research / "freeze.json").read_bytes()
+    run.data = tmp_path / "wrong"
+    (run.data / "records").mkdir(parents=True)
+    with pytest.raises(SystemExit):
+        run("freeze", "--again")
+    assert (run.research / "freeze.json").read_bytes() == before
+    assert not (run.research / "freeze-1.json").exists()
+
+
+def test_a_new_issue_with_a_secret_like_line_sends_nothing(run):
+    secretish = "pass" + "word: " + "abcd1234"  # built here so no file holds it
+    for case in (run.data / "cases/s0").iterdir():
+        (case / "description.md").write_text(secretish, encoding="utf-8")
+    assert run("freeze") == 0
+    assert run.send() == 2
+    assert run.jev.bodies == []

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/issues/1731/research/jevrun.py b/.dev/issues/1731/research/jevrun.py
index 0deaeb955..55651535d 100644
--- a/.dev/issues/1731/research/jevrun.py
+++ b/.dev/issues/1731/research/jevrun.py
@@ -4,8 +4,10 @@ jevrun.py freeze [--again] --data <study data folder>
 jevrun.py send --step sample|full --forms BCDEF [--first N] [--dry-run] --data <...>
 jevrun.py score --data <study data folder>
 
-``send`` spends money, so only the coordinator runs it. No reply is asked for twice:
-the first call that is not ``ok`` stops the run after its wave of 8.
+``send`` spends money, so only the coordinator runs it. No request is retried within
+a run: the first call that is not ``ok`` stops the run after its wave of 8. A check is
+saved only when all its replies are in, so a later run sends an unsaved check again in
+full.
 """
 
 from __future__ import annotations
@@ -108,6 +110,7 @@ def protect(research: Path) -> Path:
 def cmd_freeze(research: Path, args) -> int:
     path = research / "freeze.json"
     number = 1
+    files = hashes(args.data)  # before anything moves: a wrong folder changes nothing
     if path.is_file():
         number = study.read_json(path)["number"]
         if entries(research):
@@ -118,7 +121,7 @@ def cmd_freeze(research: Path, args) -> int:
             path.replace(research / f"freeze-{number}.json")
             number += 1
     protect(research)
-    study.write_json(path, {"number": number, "files": hashes(args.data)})
+    study.write_json(path, {"number": number, "files": files})
     print(f"freeze {number}: {study.sha256_file(path)}")
     return 0
 
@@ -224,8 +227,9 @@ def send_waves(research: Path, form: str, step: str, requests: list) -> dict:
 
 
 def send_check(research: Path, form: str, check, step: str, freeze: str) -> None:
-    started = time.monotonic()
-    first = send_waves(research, form, step, build(form, check, step))
+    requests = build(form, check, step)
+    started = time.monotonic()  # first request to last reply
+    first = send_waves(research, form, step, requests)
     answers, passes = first["answers"], [first]
     if form == "D":
         gate = forms.passed_gate({int(n): a for n, a in answers.items()})
diff --git a/tests/skills/test_issue_jev_forms_run.py b/tests/skills/test_issue_jev_forms_run.py
index 4658f3fd6..c05c97ef3 100644
--- a/tests/skills/test_issue_jev_forms_run.py
+++ b/tests/skills/test_issue_jev_forms_run.py
@@ -206,6 +206,18 @@ def test_freeze_again_keeps_the_spent_total_and_resends(run, capsys):
     assert len(run.jev.bodies) == 2
 
 
+def test_freeze_again_with_a_wrong_folder_keeps_the_freeze(run, tmp_path):
+    assert run("freeze") == 0
+    assert run.send() == 0
+    before = (run.research / "freeze.json").read_bytes()
+    run.data = tmp_path / "wrong"
+    (run.data / "records").mkdir(parents=True)
+    with pytest.raises(SystemExit):
+        run("freeze", "--again")
+    assert (run.research / "freeze.json").read_bytes() == before
+    assert not (run.research / "freeze-1.json").exists()
+
+
 def test_a_new_issue_with_a_secret_like_line_sends_nothing(run):
     secretish = "pass" + "word: " + "abcd1234"  # built here so no file holds it
     for case in (run.data / "cases/s0").iterdir():

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B3 ac=scope at=.dev/issues/1731/research/jevrun.py:118 anchor=.dev/issues/1731/research/jevrun.py:118 chk=n,n,y,y family=freeze-again-order fix=in cmd_freeze, work out the hashes before path.replace, then write that value; add a test with a wrong data folder. covers="It refuses to overwrite once the ledger holds a request, except with `freeze --again`" first=A1 origin=new: freeze --again renames the old freeze file before it hashes the inputs; if hashing fails no freeze.json is left, a plain freeze then succeeds although requests are logged, and a later --again renames over freeze-1.json.
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/issues/1731/research/jevrun.py:227 anchor="Each saved check records its elapsed seconds from first request to last reply" chk=n,n,n,y family=screen-seconds fix=build the requests first, then start the clock first=A1 origin=new: the clock starts before the first set of requests is built.
F1.3 sev=blocking trigger=B2 ac=scope at=.dev/issues/1731/research/jevrun.py:7 anchor=.dev/issues/1731/research/jevrun.py:269 chk=n,y,n,n family=rerun-claim fix=say that no request is retried within a run and a later run sends an unsaved check again in full first=A1 origin=new: the opening text says no reply is asked for twice, which holds within one run only.

Saved-probe re-check hit locations (may be empty): 
.dev/issues/1731/research/jevrun.py:95
.dev/issues/1731/research/jevrun.py:113
.dev/issues/1731/research/jevrun.py:121
.dev/issues/1731/research/jevrun.py:134
.dev/issues/1731/research/jevrun.py:231
.dev/issues/1731/research/jevrun.py:249
.dev/issues/1731/research/jevrun.py:7
tests/skills/test_issue_jev_forms_run.py:98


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
