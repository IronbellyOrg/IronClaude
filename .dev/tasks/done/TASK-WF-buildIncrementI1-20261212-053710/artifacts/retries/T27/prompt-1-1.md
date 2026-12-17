30ca6d28b2db87994b5ed38b5084e6b6777fc6d3
Review one task for spec compliance.

Task brief: ## Task 27: Build the replay and the opt-in live tests

Depends on: Task 12, Task 19, Task 22, Task 26

Create recorded, scrubbed fixtures for an Iteration-4-shaped team and iteration (about 129 stories in 19 themes over 3 people and 5 features, as design section 7.3, with provenance lines) under `tests/skills/iteration_plan/fixtures/recorded/`, a worker-output fixture set for the card, merge, links and qa jobs, `tests/skills/iteration_plan/test_replay_fixture.py` and `tests/skills/iteration_plan/test_live_smoke.py`. The replay drives the driver through waves 0 to 10 offline with the fake `gh` until `approval-brief.md` exists with every check green and a PASS plan review, then `status --final` on it. To satisfy the worker preflight and the guard checks without a real worker (Task 12), the replay points `HOME` at a temporary home folder in which the shipped guard script and agent file are installed, runs the real guard script on a payload for each worker read and edit so that its `guard/<worker id>.log` lines are real, and has a test helper insert each fixture's text into the run's own stubs (a stub's text outside the fill markers stays unchanged, so the end-of-wave check passes). The test plays the session role: it runs `live` and `plan-writes` before each review round, takes the ledger path and round from the `prepare qa` result line (Task 23), and calls the real `superclaude review merge`, `ledger verdict`, `ledger revise` and `ledger defer` commands (Task 24). The live smoke test is opt-in: skipped unless an environment variable named in the test is set, and when run it only reads GitHub and writes only a run folder; it is never run by this plan.

Acceptance criteria:
- `uv run pytest tests/skills/iteration_plan/test_replay_fixture.py` passes: the run reaches `approval-brief.md`, `check map` and every `check` verb exit 0, the plan ledger verdict is PASS with no `deferred` row, the derived counts equal the section 7.3 totals (129 stories, 19 themes, 5 features, 12 tasks), `apply-plan.tsv` rows are planned only, none written, and `record.md` carries the three unbuilt-wave lines.
- The replay run folder and the temporary home are temporary directories, nothing outside them changes, and the fake transport records zero write calls.
- `test_live_smoke.py` is collected and reported as skipped by default.

AC ids (source order):
T27.AC1: `uv run pytest tests/skills/iteration_plan/test_replay_fixture.py` passes: the run reaches `approval-brief.md`, `check map` and every `check` verb exit 0, the plan ledger verdict is PASS with no `deferred` row, the derived counts equal the section 7.3 totals (129 stories, 19 themes, 5 features, 12 tasks), `apply-plan.tsv` rows are planned only, none written, and `record.md` carries the three unbuilt-wave lines.
T27.AC2: The replay run folder and the temporary home are temporary directories, nothing outside them changes, and the fake transport records zero write calls.
T27.AC3: `test_live_smoke.py` is collected and reported as skipped by default.
Global constraints: ## Constraints

- Scope is increment I-1 only: the I-1 row of the table in section 15 of the design, plus "What an unbuilt wave reports" and "Registration in I-1" of that section. Not built here: wave 11 (`apply`, `ready-check`, `set_approved()`, the action journal, `restricted-writes.md`, `test_ready_check.py`, `test_approved_guard.py`, the write cases of `test_never_overwrite.py` and `test_release_order.py`), waves 8, 12 and R, the owner, feature and story generators, handoff templates, `check handoffs`, `publish-prep`, messages, `--refresh`, `prs`, `prepare place`, the blocked-by write kinds, the handoff and refresh review targets and their check lists, the `move` ruling's Iteration row and addendum, and the nested ClickUp skill.
- Shorthand used by every task. Design means `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, the governing file (where REQ and the design disagree, the design wins). REQ means `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md`, which holds the row-by-row detail the design cites as `[REQ n.n]`. The skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/` (written `<skill>/`); its library is `<skill>/scripts/lib/`; its driver is `<skill>/scripts/iterplan.py`; its tests live in `tests/skills/iteration_plan/` unless a task names another path. The design's line numbers for repository files were taken at an earlier commit: re-read the cited range before relying on it.
- Source of truth is `src/superclaude/` and `tests/`. Edit there, then run `make sync-dev`; never edit, stage or commit anything under the project's `.claude/` mirror folders other than its one tracked settings file, and never use `git add -f`.
- The driver and every library module use the Python standard library only and run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>`; no shell scripts except the one guard hook script. Run tests with `uv run pytest`.
- No literal in skill text, refs, templates, data or scripts: no person, login, organization, repository, Project number, iteration title, branch name or branch-name pattern (the design's `check_no_literals`, section 6). The base branch of the pull request is resolved from configuration at pull-request time and is never typed into any skill, template or test; a test fixture builds any branch string it needs from the fixture config's pattern.
- I-1 writes nothing to GitHub. No code path built here posts, patches, labels, assigns or sets a field; `lib/gh.py` has read calls only and the `Approved` write function does not exist yet. All tests use a fake `gh` transport and recorded, scrubbed fixtures; the live smoke test is opt-in and skipped by default. No test or script calls ClickUp, Orca, or a real board.
- An unbuilt wave reports itself as the design says: `intake` writes the line `wave <n> not built in this version` into `record.md` for waves 8, 11 and 12 (from a data list in `data/vocabulary.json`), so `ends_8()`, `ends_11()` and `ends_12()` hold from the start; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built` for each. A verb that belongs only to an unbuilt wave is not registered in the driver and exits 2 naming the verb as not built in this version.
- Order of the release read side and the plan review (design sections 5 and 10): `live` and `plan-writes` run before, and again before every round of, the review of the `plan` target, because that review's candidate holds `apply-plan.tsv`; the review tasks therefore come after them in this plan.
- Stays as designed: any already-set Status other than empty, `Backlog` or the planned word gives the story no `approved` row. Decision for the `move` ruling (the request both keeps it and lists it among the I-3 items): the `move` kind stays a valid approver-only ruling that `rulings.tsv` records and the `moved` selection reason stays, but no Iteration row for it and no Iteration write over a set value is planned in I-1 (design section 15, I-3 row); the result file records this reading for the coordinator to confirm.
- All edits are made by the implementing session itself; no general-purpose agent edits files. Plain English in every owner-facing string, no em dashes.
Start sha: 30ca6d28b2db87994b5ed38b5084e6b6777fc6d3
Diff against the start snapshot: diff --git a/tests/skills/iteration_plan/fixtures/recorded/iteration4-shape.json b/tests/skills/iteration_plan/fixtures/recorded/iteration4-shape.json
new file mode 100644
index 000000000..2427be227
--- /dev/null
+++ b/tests/skills/iteration_plan/fixtures/recorded/iteration4-shape.json
@@ -0,0 +1,37 @@
+{"_provenance": "The shape of the published Iteration 4 plan of 2026-12 (design section 7.3: 129 stories in 19 themes, 5 features, 3 people) and nothing else: theme names are the shortened published titles, every issue title, body, login and number is generated by replay_data.py and invented, so no issue text, person or token of the real run is in it. Per-theme story counts were chosen so the per-person, per-feature counts are the ones of the design table (Ryan 45, Clay 60, William 24; 12 tasks).",
+ "people": [
+  {"id": "clay", "name": "Clay", "login": "clay-sample", "role": "approver"},
+  {"id": "ryan", "name": "Ryan", "login": "ryan-sample", "role": "member"},
+  {"id": "william", "name": "William", "login": "william-sample", "role": "member"}],
+ "features": [
+  {"id": "coordinators", "name": "Coordinators and watchers", "meaning": "Coordinator skills and the issue watcher run claimed work end to end.",
+   "themes": [
+    {"name": "coordinator skill build", "owner": "ryan", "stories": 16},
+    {"name": "issue watcher follow-ups and sandbox fixtures", "owner": "clay", "stories": 18},
+    {"name": "coordinator operation: sweep, wake, restart", "owner": "william", "stories": 3},
+    {"name": "claim, approval and hand-off pipeline", "owner": "william", "stories": 3}]},
+  {"id": "worker-safety", "name": "Worker safety and review quality", "meaning": "Workers stay inside their limits and reviews find real defects.",
+   "themes": [
+    {"name": "worker safety", "owner": "clay", "stories": 11},
+    {"name": "review panel and spec-panel variants", "owner": "clay", "stories": 10},
+    {"name": "reflect and workflow review", "owner": "william", "stories": 4},
+    {"name": "troubleshoot, Jev preflight, confidence check", "owner": "william", "stories": 3}]},
+  {"id": "platform", "name": "Platform, Orca and infrastructure", "meaning": "The workspace platform and the machines under it.",
+   "themes": [
+    {"name": "workspace platform", "owner": "ryan", "stories": 8},
+    {"name": "Orca and the IronOrca repo", "owner": "ryan", "stories": 8},
+    {"name": "upstream monitoring and Orca currency", "owner": "clay", "stories": 9},
+    {"name": "Proxmox and the claude-pve wrapper", "owner": "clay", "stories": 9}]},
+  {"id": "tooling", "name": "Developer tooling, release and harness", "meaning": "Local tooling, CI, releases and the evaluation harness.",
+   "themes": [
+    {"name": "closeout, worktrees, agent roster, local tooling", "owner": "ryan", "stories": 4},
+    {"name": "IronFlow repo, CI and harness packaging", "owner": "ryan", "stories": 4},
+    {"name": "release process and 6.0.0 leftovers", "owner": "clay", "stories": 2},
+    {"name": "eval framework", "owner": "william", "stories": 11}]},
+  {"id": "knowledge", "name": "Company knowledge and reporting", "meaning": "What people see and the knowledge base behind it.",
+   "themes": [
+    {"name": "person-facing views", "owner": "ryan", "stories": 3},
+    {"name": "Ironeye reporting", "owner": "ryan", "stories": 2},
+    {"name": "Ironbrain knowledge base", "owner": "clay", "stories": 1}]}],
+ "related_pair": [5, 6],
+ "totals": {"stories": 129, "themes": 19, "features": 5, "tasks": 12, "by_owner": {"ryan": 45, "clay": 60, "william": 24}}}
diff --git a/tests/skills/iteration_plan/replay_data.py b/tests/skills/iteration_plan/replay_data.py
new file mode 100644
index 000000000..9b727265a
--- /dev/null
+++ b/tests/skills/iteration_plan/replay_data.py
@@ -0,0 +1,137 @@
+"""The data of the replay (test_replay_fixture.py): an invented team and iteration with the shape of the published Iteration 4 (design section 7.3), and
+the answers the four worker jobs give for it.
+
+Nothing here is recorded text: `fixtures/recorded/iteration4-shape.json` holds only the shape (theme names, counts, owners) and its provenance line;
+every issue title, body and login is generated below, from the issue number alone, so a rerun gives the same files byte for byte.
+"""
+import json
+import re
+from pathlib import Path
+
+from .snapworld import issue, item
+
+SHAPE = json.loads((Path(__file__).parent / "fixtures" / "recorded" / "iteration4-shape.json").read_text(encoding="utf-8"))
+REPO = "sample-org/web"
+ITERATION = "Iteration 4"
+LOGIN = {p["id"]: p["login"] for p in SHAPE["people"]}
+CONSONANTS, VOWELS = "bdfgklmnprstvz", "aeiou"
+SYLLABLES = [c + v for c in CONSONANTS for v in VOWELS]
+KINDS = ["enhancement", "bug-fix", "chore"]
+SIZES = ["S", "M", "S", "XS"]
+
+
+def stories() -> list[dict]:
+    """Every story, numbered from 1 in the order of the shape: key, number, theme, feature id, feature name, owner id."""
+    out, n = [], 0
+    for feature in SHAPE["features"]:
+        for theme in feature["themes"]:
+            for _ in range(theme["stories"]):
+                n += 1
+                out.append({"n": n, "key": f"WEB-{n}", "theme": theme["name"], "feature": feature["id"], "owner": theme["owner"]})
+    return out
+
+
+def word(m: int) -> str:
+    """A distinct invented word per number (two or three syllables), so no two titles share a meaningful word."""
+    base = len(SYLLABLES)
+    m += base
+    parts = []
+    while m:
+        parts.append(SYLLABLES[m % base])
+        m //= base
+    return "".join(parts)
+
+
+def title(n: int) -> str:
+    return " ".join(word(n * 3 + k) for k in range(3))
+
+
+def related() -> tuple:
+    return tuple(SHAPE["related_pair"])
+
+
+def team_edit(raw: dict) -> None:
+    """The sample team file turned into this team: three people, the five features with their themes, one approver who is the writer."""
+    raw["people"] = [{"id": p["id"], "name": p["name"], "login": p["login"], "role": p["role"], "status": "active", "access": {"WEB": "write", "DOCS": "none"},
+                     "capabilities": [], "launch": "watcher"} for p in SHAPE["people"]]
+    raw["writer"] = "clay"
+    raw["capability_tags"] = []
+    raw["areas"] = []
+    raw["light_profile"] = {"sizes": ["XS", "S"], "max_share_percent": 100, "max_stories": 999, "exclude": []}
+    raw["features"] = [{"id": f["id"], "name": f["name"], "meaning": f["meaning"], "themes": [t["name"] for t in f["themes"]]} for f in SHAPE["features"]]
+
+
+def issue_payloads() -> list:
+    out = []
+    for s in stories():
+        body = f"Invented body of story {s['n']}."
+        if s["n"] == related()[0]:
+            body += f" It relates to #{related()[1]}."
+        p = issue(s["n"], [LOGIN[s["owner"]]], title=title(s["n"]))
+        p["body"] = body
+        p["issue_field_values"] = []
+        out.append(p)
+    return out
+
+
+def board_items() -> list:
+    return [item(s["n"], REPO, ITERATION) for s in stories()]
+
+
+# ---------------------------------------------------------------- the card job
+def card_values(s: dict) -> dict:
+    n = s["n"]
+    return {
+        "review-check": "confirmed", "theme": s["theme"], "kind": KINDS[n % 3], "still-relevant": "yes", "size": SIZES[n % 4], "architecture-change": "none",
+        "hard-depends-on": "none", "blocks": "none", "soft-related": "none", "overlap-candidates": "none", "gate": "none", "priority-proposal": "Medium",
+        "priority-change": "same", "priority-evidence": "no change seen", "iteration-fit": "ready", "fit-reason": "small and clear",
+        "evidence-read": "the issue body", "unverified": "none", "area": "none", "needs": "none", "open-questions": "none"}
+
+
+def fill_cards(text: str) -> str:
+    """What a card worker does to its stub: every judgment marker of every block replaced."""
+    by_key = {s["key"]: s for s in stories()}
+    out = []
+    for block in re.split(r"(?m)^(?=## )", text):
+        head = re.match(r"## (\S+)", block)
+        if head and head.group(1) in by_key:
+            for name, value in card_values(by_key[head.group(1)]).items():
+                block = block.replace("{{RF_PLACEHOLDER:%s}}" % name, value)
+        out.append(block)
+    return "".join(out)
+
+
+# ---------------------------------------------------------------- the merge job
+def buckets() -> tuple:
+    """(the themes text, the dependencies text) of the merge worker: every theme with its feature and its stories in order."""
+    by_theme: dict = {}
+    for s in stories():
+        by_theme.setdefault((s["theme"], s["feature"]), []).append(s["key"])
+    lines = []
+    for (theme, feature), keys in by_theme.items():
+        lines += [f"### Theme: {theme}", f"feature: {feature}", "feature_reason: listed"]
+        lines += [f"- {k} | {i} | in the theme by its card" for i, k in enumerate(keys, 1)]
+    return "\n".join(lines) + "\n", "none\n"
+
+
+def fill_buckets(text: str) -> str:
+    themes, deps = buckets()
+    return text.replace("{{RF_PLACEHOLDER:themes}}", themes.rstrip("\n")).replace("{{RF_PLACEHOLDER:dependencies}}", deps.rstrip("\n"))
+
+
+# ---------------------------------------------------------------- the links job
+def fill_links(text: str) -> str:
+    """One touches line per issue, and the one candidate pair judged related."""
+    answers = {"touches": "unknown", "type": "related", "evidence": "the body of one story names the other",
+               "adjustment": "none", "recommended-answer": "none"}
+    for name, value in answers.items():
+        text = text.replace("{{RF_PLACEHOLDER:%s}}" % name, value)
+    return text
+
+
+# ---------------------------------------------------------------- the review job
+def fill_review(text: str, checked: str = "Read the candidate and the live files and recounted what each check names.") -> str:
+    """A reviewer that finds nothing: it says what it checked, answers each check row and leaves the findings block empty."""
+    text = text.replace("{{RF_PLACEHOLDER:checked}}", checked)
+    text = re.sub(r"\{\{RF_PLACEHOLDER:result\}\}", "recounted from the run files, no difference", text)
+    return text.replace("{{RF_PLACEHOLDER:findings}}", "")
diff --git a/tests/skills/iteration_plan/test_live_smoke.py b/tests/skills/iteration_plan/test_live_smoke.py
new file mode 100644
index 000000000..b9d2f6fcf
--- /dev/null
+++ b/tests/skills/iteration_plan/test_live_smoke.py
@@ -0,0 +1,40 @@
+"""Opt-in live smoke test: the read verbs of the driver against the real GitHub, in a subprocess.
+
+Skipped unless ITERPLAN_LIVE_CONFIG names a team file (the same file `intake --config` takes) and the machine's `gh` is signed in.
+It only reads GitHub (intake, pull, carryover, ongoing) and writes only a run folder under a temporary run_root; nothing in the
+checkout, the home folder or any board changes. A subprocess is used so the fake transport of conftest.py does not apply.
+"""
+import json
+import os
+import shutil
+import subprocess
+import sys
+from pathlib import Path
+
+import pytest
+
+ENV_VAR = "ITERPLAN_LIVE_CONFIG"
+DRIVER = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol" / "scripts" / "iterplan.py"
+
+pytestmark = pytest.mark.skipif(not os.environ.get(ENV_VAR), reason=f"opt-in: set {ENV_VAR} to a team file to read the real GitHub")
+
+
+def _driver(*argv, cwd):
+    res = subprocess.run([sys.executable, "-I", str(DRIVER), *argv, "--session", "live-smoke"], cwd=cwd, capture_output=True, text=True, timeout=300)
+    lines = [ln for ln in res.stdout.splitlines() if ln.startswith("ITERPLAN ")]
+    assert res.returncode == 0 and len(lines) == 1, f"{argv[0]} exited {res.returncode}\n{res.stdout[-1500:]}\n{res.stderr[-1500:]}"
+    return lines[0]
+
+
+def test_the_read_verbs_run_against_the_real_github(tmp_path):
+    assert shutil.which("gh"), "gh is not installed"
+    team = json.loads(Path(os.environ[ENV_VAR]).read_text(encoding="utf-8"))
+    team["run_root"] = str(tmp_path / "runs")
+    config = tmp_path / "team.json"
+    config.write_text(json.dumps(team), encoding="utf-8")
+    assert " intake ok " in _driver("intake", "--config", str(config), cwd=tmp_path)
+    (run,) = sorted((tmp_path / "runs").iterdir())
+    for verb in ("pull", "carryover", "ongoing"):
+        _driver(verb, "--run", str(run), cwd=tmp_path)
+    # nothing but the run folder was written
+    assert sorted(p.name for p in tmp_path.iterdir()) == ["runs", "team.json"]
diff --git a/tests/skills/iteration_plan/test_replay_fixture.py b/tests/skills/iteration_plan/test_replay_fixture.py
new file mode 100644
index 000000000..2a18640a7
--- /dev/null
+++ b/tests/skills/iteration_plan/test_replay_fixture.py
@@ -0,0 +1,198 @@
+"""The replay: the driver, offline, from `intake` to `approval-brief.md` and `status --final`, on an invented team and iteration shaped like the published Iteration 4
+(design section 7.3: 129 stories in 19 themes, 5 features, 3 people, 12 tasks).
+
+The test plays the session. A fake `gh` answers every read and records every call. The four worker jobs are played by this file: the shipped guard script runs
+on a payload for each worker read and edit (so each `guard/<worker id>.log` line is real), then the job's answer (`replay_data.py`) is written into the run's own
+stub, which keeps its text outside the fill markers, so the end-of-wave check passes for real. The review rounds run the real `superclaude review` engine. Everything
+lives in temporary folders (the run folder, the home that holds the installed guard and agent file, the checkout folder).
+"""
+import json
+import os
+import re
+import shutil
+import subprocess
+import time
+from pathlib import Path
+
+import iterplan  # noqa: E402
+from click.testing import CliRunner
+from lib import gh, state, tables, workers  # noqa: E402
+
+from superclaude.cli.review import ledger_cmd, merge_cmd
+
+from . import replay_data as data
+from .snapworld import World as SnapWorld
+from .snapworld import install_home
+from .test_intake import World as IntakeWorld
+from .test_intake import team
+
+GUARD = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "hooks" / "scripts" / "iterplan-worker-guard.sh"
+BASH = shutil.which("bash") or "/bin/bash"
+SNAP_PATHS = re.compile(r"^repos/[^/]+/[^/?]+/(?:(?:issues|pulls|branches)\?|issues/\d+/(?:comments\?|dependencies/blocked_by$|events\?)|(?:issues|pulls)/\d+$|"
+                        r"collaborators/[^/]+/permission$)")
+
+
+class ReplayWorld:
+    """One fake GitHub for the whole run: the intake reads (project, repositories, labels, approvers) and the snapshot reads (issues, board, comments), and a record of every call."""
+
+    def __init__(self):
+        self.calls = []
+        self.intake = IntakeWorld()
+        self.intake.answers["user"] = gh.Result(0, json.dumps({"login": "clay-sample", "id": 4242, "type": "User"}))
+        self.snap = SnapWorld()
+        self.snap.issues["sample-org/web"] = data.issue_payloads()
+        self.snap.board = data.board_items()
+
+    def run(self, args):
+        self.calls.append(list(args))
+        text = " ".join(args)
+        if "graphql" in args:
+            return self.intake.run(args) if "fields(" in text else self.snap.run(args)
+        path = next((a for a in args[1:] if not a.startswith("-")), "") if args[0] == "api" else ""
+        return self.snap.run(args) if SNAP_PATHS.match(path) else self.intake.run(args)
+
+    def write_calls(self):
+        return [c for c in self.calls if any(f in c for f in ("-X", "--method", "--input", "-f", "-F")) and "graphql" not in c or "mutation" in " ".join(c).lower()]
+
+
+class Replay:
+    """The session of the replay: the driver verbs, the guard, the workers' answers and the engine."""
+
+    def __init__(self, tmp_path, monkeypatch, capsys):
+        self.tmp, self.capsys, self.monkeypatch = tmp_path, capsys, monkeypatch
+        self.world = ReplayWorld()
+        monkeypatch.setattr(gh, "default_transport", lambda: self.world)
+        real = gh.Gh
+        monkeypatch.setattr(iterplan.ghmod, "Gh", lambda cfg: real(cfg, sleep=lambda s: None))
+        self.home, self.root = install_home(tmp_path, monkeypatch)
+        self.team = team(tmp_path, data.team_edit)
+        self.run = None
+        self.agents = 0
+
+    # ---- the driver
+    def drive(self, *argv, code=0):
+        argv = list(argv)
+        if self.run is not None and argv[0] not in ("intake",):
+            argv += ["--run", str(self.run.path)]
+        got = iterplan.main([*argv, "--session", "s1"])
+        out = self.capsys.readouterr().out
+        lines = [ln for ln in out.splitlines() if ln.startswith("ITERPLAN ")]
+        assert len(lines) == 1, out
+        assert got == code, f"{' '.join(argv)} exited {got}, wanted {code}: {out[-1500:]}"
+        return lines[0], out
+
+    def intake(self):
+        line, _ = self.drive("intake", "--config", str(self.team))
+        self.run = state.open_run(sorted((self.tmp / "runs").iterdir())[0])
+        return line
+
+    # ---- the guard and the workers
+    def pointer(self, worker_id):
+        return json.loads((workers.pointer_dir() / f"{self.run.id}-{worker_id}.json").read_text(encoding="utf-8"))
+
+    def guard(self, agent, tool, tool_input):
+        payload = {"hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": tool_input, "cwd": str(self.tmp), "agent_id": agent}
+        env = {**os.environ, "HOME": str(self.home)}
+        res = subprocess.run([BASH, str(GUARD)], input=json.dumps(payload).encode(), capture_output=True, env=env, timeout=30)
+        assert res.returncode == 0, res.stderr.decode()
+
+    def play_workers(self, wave, fill):
+        """Every started worker of the wave: the guard sees its prompt read (which binds it), its reads and its edit; the answer is written into its stub; then the
+        wave-end check runs and the stubs are left quiet."""
+        started = [r for r in workers._workers(self.run) if r["wave"] == str(wave) and r["state"] == "started"]
+        assert started, f"no worker is started in wave {wave}"
+        for wid in sorted({r["worker_id"] for r in started}):
+            ptr = self.pointer(wid)
+            self.agents += 1
+            agent = f"A{self.agents}"
+            self.guard(agent, "Read", {"file_path": str(self.run.p(ptr["prompt"]))})
+            for rel in ptr["inputs"][:3]:
+                self.guard(agent, "Read", {"file_path": str(self.run.p(rel))})
+            for rel in ptr["stubs"]:
+                self.guard(agent, "Read", {"file_path": str(self.run.p(rel))})
+                stub = self.run.p(rel)
+                filled = fill(stub.read_text(encoding="utf-8"))
+                self.guard(agent, "Edit", {"file_path": str(stub), "old_string": "{{RF_PLACEHOLDER", "new_string": "filled"})
+                stub.write_text(filled, encoding="utf-8")
+        self.drive("worker", "--wave", str(wave), "--end-check", "--root", str(self.root))
+        for r in started:
+            old = time.time() - 600
+            os.utime(self.run.p(r["stub"]), (old, old))
+
+    # ---- the review engine, run from the run folder with run-relative paths
+    def engine(self, command, *args):
+        self.monkeypatch.chdir(self.run.path)
+        res = CliRunner().invoke(command, list(args))
+        assert res.exit_code == 0, res.output
+        return res.output
+
+    def review_round(self, target, fill):
+        """`prepare qa`, the reviewer's answer, `check qa`, then merge and verdict with the engine; returns the verdict text."""
+        if target == "plan":
+            self.drive("live")                                                  # a plan round needs a live read and a write plan that are current
+            self.drive("plan-writes")
+        line, _ = self.drive("prepare", "qa", "--target", target, "--root", str(self.root))
+        ledger, n = re.search(r"ledger=(\S+)", line).group(1), int(re.search(r"round=(\d+)", line).group(1))
+        self.play_workers(4 if target == "links" else 9, fill)
+        self.drive("check", "qa", "--target", target)
+        self.engine(merge_cmd.command, "--ledger", ledger, "--doc", f"qa/candidate-{target}-r{n}.md", "--round", str(n), "--report", f"qa=qa/{target}-r{n}.md",
+                    "--out", f"qa/{target}-r{n}-merged.md")
+        return json.loads(self.engine(ledger_cmd.command, "verdict", "--ledger", ledger)), ledger
+
+
+def test_the_replay_reaches_the_approval_brief_offline(tmp_path, monkeypatch, capsys):
+    from . import replay_data as d
+    rp = Replay(tmp_path, monkeypatch, capsys)
+    assert " intake ok " in rp.intake()
+    # wave 1
+    for verb in ("pull", "carryover", "ongoing"):
+        rp.drive(verb)
+    # wave 2: the cards
+    line, _ = rp.drive("prepare", "--root", str(rp.root))
+    assert "issues=129" in line and "batches=10" in line
+    rp.play_workers(2, d.fill_cards)
+    rp.drive("check", "cards")
+    # wave 3: the themes
+    rp.drive("prepare", "merge", "--root", str(rp.root))
+    rp.play_workers(3, d.fill_buckets)
+    rp.drive("check", "buckets")
+    # wave 4: the cross-issue analysis
+    line, _ = rp.drive("pairs", "--root", str(rp.root))
+    assert "pairs=1" in line
+    rp.play_workers(4, d.fill_links)
+    rp.drive("check", "links")
+    rp.drive("apply", "links", "--dry-run")
+    rp.drive("apply", "links")
+    verdict, _ = rp.review_round("links", d.fill_review)
+    assert verdict["verdict"] == "PASS"
+    # waves 5 to 7
+    rp.drive("select")
+    rp.drive("assign")
+    rp.drive("build", "map")
+    rp.drive("check", "map")
+    # waves 9 and 10
+    verdict, ledger = rp.review_round("plan", d.fill_review)
+    assert verdict["verdict"] == "PASS"
+    code_line, out = rp.drive("brief", "--root", str(rp.root), code=5)
+    assert rp.run.p("approval-brief.md").is_file() and "DECISION NEEDED:" in out
+    _, final = rp.drive("status", "--final")
+    run = rp.run
+    assert state.ENDS[13](run) and "iteration_plan_return:" in final and final.rstrip().endswith("```")
+    # what the replay derived: the totals of design section 7.3
+    plan = json.loads(run.p("plan", "map.json").read_text(encoding="utf-8"))
+    assert len(plan["stories"]) == 129 and len(plan["themes"]) == 19 and len({s["feature"] for s in plan["stories"].values()}) == 5 and len(plan["tasks"]) == 12
+    assert {p: sum(1 for s in plan["stories"].values() if s["owner"] == p) for p in ("ryan", "clay", "william")} == {"ryan": 45, "clay": 60, "william": 24}
+    assert {p: sum(1 for t in plan["tasks"] if t["person"] == p) for p in ("ryan", "clay", "william")} == {"ryan": 4, "clay": 5, "william": 3}
+    assert sorted(t["id"] for t in plan["tasks"]) == sorted({f"{s['feature']}-{s['owner']}" for s in plan["stories"].values()})
+    # both ledgers hold PASS with no deferred row, and the write plan is planned only
+    for target in ("links", "plan"):
+        ledger_file = json.loads(run.p(state.load_state(run)["qa"][target]["ledger"]).read_text(encoding="utf-8"))
+        assert ledger_file["rounds"][-1]["verdict"] == "PASS" and not [r for r in ledger_file["rows"] if r["status"] == "deferred"]
+    rows = tables.read(run.p("apply-plan.tsv"))
+    assert rows and not run.p("apply-journal.tsv").exists() and rp.world.write_calls() == []
+    # the record, the guard logs and the folders
+    record = run.p("record.md").read_text(encoding="utf-8").splitlines()
+    assert record[0] == "Status: complete" and all(f"wave {w} not built in this version" in record for w in (8, 11, 12))
+    logs = sorted(run.p("guard").glob("*.log"))
+    assert len(logs) >= 14 and all("agent=A" in ln for f in logs for ln in f.read_text(encoding="utf-8").splitlines())
+    assert tmp_path in run.path.parents and tmp_path in rp.home.parents


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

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
