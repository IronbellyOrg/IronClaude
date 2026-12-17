305a5d77bed5ab0af066137c02f3b1f5fa606466
Review one task for spec compliance.

Task brief: ## Task 5: Build the GitHub read module and the fake `gh`

Depends on: Task 3

Create `<skill>/scripts/lib/gh.py` with read calls only: every call carries `--repo <configured repo>` or the configured organization and Project number, three read tries then `E-ITER-GH-READ` (exit 3), no token ever printed, no Orca call, and an injectable fake transport. It has no write call of any kind. Create `tests/skills/iteration_plan/conftest.py` with the fake `gh` transport and recorded-fixture loader (fixtures in `tests/skills/iteration_plan/fixtures/recorded/`, each with a provenance line and scrubbed of tokens and real names), and `test_gh.py`.

Acceptance criteria:
- `test_gh.py` shows every repository call carries `--repo <config repo>`, every Project call carries the configured organization and Project number, and the test denies a bare `gh pr`, `gh issue` and `gh repo set-default` and any host or repository other than the configured one.
- A read that fails three times raises `E-ITER-GH-READ` and nothing is written; a scan of `gh.py` finds no `POST`, `PATCH`, `PUT`, `DELETE` or issue-field mutation.
- The fake transport is the only transport any test in `tests/skills/iteration_plan/` uses by default.

AC ids (source order):
T5.AC1: `test_gh.py` shows every repository call carries `--repo <config repo>`, every Project call carries the configured organization and Project number, and the test denies a bare `gh pr`, `gh issue` and `gh repo set-default` and any host or repository other than the configured one.
T5.AC2: A read that fails three times raises `E-ITER-GH-READ` and nothing is written; a scan of `gh.py` finds no `POST`, `PATCH`, `PUT`, `DELETE` or issue-field mutation.
T5.AC3: The fake transport is the only transport any test in `tests/skills/iteration_plan/` uses by default.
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
Start sha: 305a5d77bed5ab0af066137c02f3b1f5fa606466
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
new file mode 100644
index 000000000..239cf826a
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
@@ -0,0 +1,224 @@
+"""Every GitHub call of the skill (design section 8, REQ 7.4). Increment I-1 has read calls only.
+
+Each call carries `--repo <configured owner/name>`, or a `repos/<owner>/<name>/...` path of a configured repository, or the
+configured organization and Project number. A read is tried three times, then E-ITER-GH-READ (exit 3) and nothing is written.
+A token is never printed. No Orca call. The transport is injectable, so tests use a fake and never reach GitHub.
+There is no write call of any kind in this module; the one guarded `Approved` write arrives in increment I-2.
+"""
+from __future__ import annotations
+
+import json
+import os
+import re
+import shutil
+import subprocess
+import time
+from dataclasses import dataclass
+
+TRIES = 3
+TIMEOUT_SECONDS = 60
+_TOKEN = re.compile(r"(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|(?i:bearer)\s+[A-Za-z0-9._-]{20,})")
+_PLACEHOLDER = re.compile(r"\{owner\}|\{repo\}|:owner|:repo")
+_QUERY_WRITE = re.compile(r"\bmutation\b", re.IGNORECASE)
+_API_OK = [re.compile(p) for p in (r"^user$", r"^graphql$", r"^rate_limit$")]
+
+
+class GhError(Exception):
+    def __init__(self, code: str, message: str, exit_code: int):
+        self.code = code
+        self.message = scrub(message)
+        self.exit_code = exit_code
+        super().__init__(f"{code}: {self.message}")
+
+
+def scrub(text: str) -> str:
+    return _TOKEN.sub("[token removed]", text or "")
+
+
+@dataclass
+class Result:
+    rc: int
+    out: str
+    err: str = ""
+
+
+class SubprocessTransport:
+    """Runs the real `gh`. Tests never use it: conftest replaces `default_transport`."""
+
+    def run(self, args: list[str]) -> Result:
+        exe = shutil.which("gh")
+        if exe is None:
+            return Result(127, "", "gh is not installed")
+        env = {**os.environ, "GH_PROMPT_DISABLED": "1", "NO_COLOR": "1"}
+        try:
+            p = subprocess.run([exe, *args], capture_output=True, text=True, timeout=TIMEOUT_SECONDS, env=env, check=False)
+        except subprocess.TimeoutExpired:
+            return Result(124, "", "gh timed out")
+        return Result(p.returncode, p.stdout, p.stderr)
+
+
+def default_transport():
+    return SubprocessTransport()
+
+
+class Gh:
+    """Read-only GitHub access for one team config (a validated config dict from lib/config.py)."""
+
+    def __init__(self, cfg: dict, transport=None, tries: int = TRIES, sleep=time.sleep):
+        self.cfg = cfg
+        self.org = cfg["organization"]
+        self.project = cfg["project_number"]
+        self.repos = {r["key"]: r["repo"] for r in cfg["repositories"]}
+        self.transport = transport if transport is not None else default_transport()
+        self.tries = tries
+        self.sleep = sleep
+
+    # ------------------------------------------------------------ what a call may be
+    def validate(self, args: list[str]) -> None:
+        """Refuse any call that is not a read of the configured organization, repositories or Project."""
+        if not args or not all(isinstance(a, str) for a in args):
+            raise GhError("E-ITER-CONFIG-INVALID", "an empty or non-text gh call", 2)
+        joined = " ".join(args)
+        if _PLACEHOLDER.search(joined):
+            raise GhError("E-ITER-REPO-REFUSED", "a gh call uses the {owner}/{repo} placeholder form", 4)
+        if "://" in joined or "--hostname" in joined or "GH_HOST" in joined:
+            raise GhError("E-ITER-REPO-REFUSED", "a gh call names a host; only the default GitHub host is used", 4)
+        if "orca" in joined.lower():
+            raise GhError("E-ITER-REPO-REFUSED", "a gh call names Orca; this skill makes no Orca call", 4)
+        cmd = args[0]
+        rest = args[1:]
+        if cmd == "api":
+            self._validate_api(rest)
+        elif cmd == "auth":
+            if rest[:1] != ["status"]:
+                raise GhError("E-ITER-REPO-REFUSED", "only `gh auth status` is allowed", 4)
+        elif cmd in ("issue", "pr"):
+            if not rest or rest[0] not in ("list", "view"):
+                raise GhError("E-ITER-REPO-REFUSED", f"gh {cmd} {rest[:1]} is not a read this skill makes", 4)
+            self._need_repo_flag(args)
+        elif cmd == "repo":
+            if rest[:1] != ["view"]:
+                raise GhError("E-ITER-REPO-REFUSED", "only `gh repo view` is allowed (never set-default)", 4)
+            self._need_repo_flag(args, positional_ok=True)
+        elif cmd == "project":
+            if not rest or rest[0] not in ("view", "field-list", "item-list"):
+                raise GhError("E-ITER-REPO-REFUSED", "only the project read commands are allowed", 4)
+            self._need_org_and_number(rest)
+        else:
+            raise GhError("E-ITER-REPO-REFUSED", f"gh {cmd} is not a command this skill uses", 4)
+
+    def _repo_values(self, args: list[str]) -> list[str]:
+        vals = []
+        for i, a in enumerate(args):
+            if a in ("--repo", "-R") and i + 1 < len(args):
+                vals.append(args[i + 1])
+            elif a.startswith("--repo="):
+                vals.append(a.split("=", 1)[1])
+        return vals
+
+    def _need_repo_flag(self, args: list[str], positional_ok: bool = False) -> None:
+        vals = self._repo_values(args)
+        if positional_ok and not vals and len(args) >= 3 and "/" in args[2] and not args[2].startswith("-"):
+            vals = [args[2]]
+        if len(vals) != 1:
+            raise GhError("E-ITER-REPO-REFUSED", "a gh call must carry exactly one --repo <configured repository>", 4)
+        if vals[0] not in self.repos.values():
+            raise GhError("E-ITER-REPO-REFUSED", f"{vals[0]} is not a configured repository", 4)
+
+    def _need_org_and_number(self, rest: list[str]) -> None:
+        owners = [rest[i + 1] for i, a in enumerate(rest) if a == "--owner" and i + 1 < len(rest)]
+        if owners != [self.org]:
+            raise GhError("E-ITER-REPO-REFUSED", "a Project call must carry --owner <configured organization>", 4)
+        numbers = [a for a in rest[1:] if re.fullmatch(r"\d+", a)]
+        if numbers != [str(self.project)]:
+            raise GhError("E-ITER-REPO-REFUSED", "a Project call must name the configured Project number", 4)
+
+    def _validate_api(self, rest: list[str]) -> None:
+        takes_value = {"-f", "-F", "--field", "--raw-field", "-H", "--header", "--jq", "-q", "-t", "--template", "--cache"}
+        path, skip = None, False
+        for a in rest:
+            if skip:
+                skip = False
+            elif a in takes_value:
+                skip = True
+            elif not a.startswith("-"):
+                path = a
+                break
+        if path is None:
+            raise GhError("E-ITER-REPO-REFUSED", "a gh api call has no path", 4)
+        for flag in ("-X", "--method", "--input"):
+            if flag in rest or any(a.startswith(flag + "=") for a in rest):
+                raise GhError("E-ITER-REPO-REFUSED", f"gh api {flag} is refused: this skill reads only", 4)
+        has_fields = any(a in ("-f", "-F", "--field", "--raw-field") or a.startswith(("-f", "-F", "--field=", "--raw-field=")) for a in rest)
+        bare = path.split("?", 1)[0].strip("/")
+        if bare == "graphql":
+            for a in rest:
+                if _QUERY_WRITE.search(a):
+                    raise GhError("E-ITER-REPO-REFUSED", "a GraphQL query that writes is refused: this skill reads only", 4)
+            return
+        if has_fields:
+            raise GhError("E-ITER-REPO-REFUSED", "field flags turn a gh api call into a write; only graphql reads use them", 4)
+        if any(p.match(bare) for p in _API_OK):
+            return
+        m = re.match(r"^repos/([^/]+)/([^/?]+)(/|$)", bare)
+        if m:
+            if f"{m.group(1)}/{m.group(2)}" not in self.repos.values():
+                raise GhError("E-ITER-REPO-REFUSED", f"{m.group(1)}/{m.group(2)} is not a configured repository", 4)
+            return
+        m = re.match(r"^orgs/([^/]+)(/|$)", bare)
+        if m and m.group(1) == self.org:
+            return
+        raise GhError("E-ITER-REPO-REFUSED", f"gh api {bare} is not a path this skill reads", 4)
+
+    # ------------------------------------------------------------ reads
+    def read(self, args: list[str]) -> str:
+        """Run one validated read, three tries, then E-ITER-GH-READ (exit 3). Nothing is written."""
+        self.validate(args)
+        last = ""
+        for attempt in range(self.tries):
+            try:
+                res = self.transport.run(list(args))
+            except Exception as exc:  # a transport that raises counts as a failed try
+                last = f"{exc.__class__.__name__}"
+            else:
+                if res.rc == 0:
+                    return res.out
+                last = scrub(res.err.strip().splitlines()[-1] if res.err.strip() else f"exit {res.rc}")
+            if attempt + 1 < self.tries:
+                self.sleep(min(2 ** attempt, 4))
+        raise GhError("E-ITER-GH-READ", f"a GitHub read failed {self.tries} times: gh {args[0]} ({last})", 3)
+
+    def api_text(self, path: str, *extra: str) -> str:
+        return self.read(["api", path, *extra])
+
+    def api_json(self, path: str, paginate: bool = False):
+        out = self.read(["api", *(["--paginate", "--slurp"] if paginate else []), path])
+        data = json.loads(out) if out.strip() else None
+        if paginate and isinstance(data, list):  # --slurp gives a list of pages
+            flat = []
+            for page in data:
+                flat.extend(page if isinstance(page, list) else [page])
+            return flat
+        return data
+
+    def graphql(self, query: str, **variables) -> dict:
+        args = ["api", "graphql", "-f", f"query={query}"]
+        for k, v in variables.items():
+            args += ["-F" if isinstance(v, (int, bool)) else "-f", f"{k}={v}"]
+        return json.loads(self.read(args))
+
+    def login(self) -> str:
+        return self.read(["api", "user", "--jq", ".login"]).strip()
+
+    def auth_status(self) -> bool:
+        try:
+            self.read(["auth", "status"])
+            return True
+        except GhError:
+            return False
+
+    def repo(self, key: str) -> dict:
+        return self.api_json(f"repos/{self.repos[key]}")
+
+    def issue(self, key: str, number: int) -> dict:
+        return self.api_json(f"repos/{self.repos[key]}/issues/{int(number)}")
diff --git a/tests/skills/iteration_plan/conftest.py b/tests/skills/iteration_plan/conftest.py
new file mode 100644
index 000000000..cd1940a19
--- /dev/null
+++ b/tests/skills/iteration_plan/conftest.py
@@ -0,0 +1,93 @@
+"""Shared fixtures for the iteration-plan tests: the fake `gh` transport, the recorded-fixture loader and the team sample.
+
+The fake transport is the only transport any test in this folder uses by default: `lib.gh.default_transport` is replaced
+for every test, so a test that forgets to pass a transport still never reaches GitHub.
+"""
+import copy
+import json
+import sys
+from pathlib import Path
+
+import pytest
+
+SKILL = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+FIXTURES = Path(__file__).parent / "fixtures"
+sys.path.insert(0, str(SKILL / "scripts"))
+from lib import config, gh  # noqa: E402
+
+
+class FakeGh:
+    """A scripted `gh`: rules map a substring (or a predicate) of the joined arguments to a list of results."""
+
+    def __init__(self):
+        self.calls: list[list[str]] = []
+        self.rules: list[list] = []  # [matcher, [responses], index]
+
+    def on(self, matcher, *responses):
+        """Answer calls whose joined arguments contain `matcher` (or for which matcher(args) is true), in order; the last repeats."""
+        self.rules.append([matcher, list(responses), 0])
+        return self
+
+    def run(self, args):
+        self.calls.append(list(args))
+        text = " ".join(args)
+        for rule in self.rules:
+            matcher, responses, i = rule
+            hit = matcher(args) if callable(matcher) else matcher in text
+            if hit:
+                rule[2] = min(i + 1, len(responses) - 1)
+                resp = responses[i]
+                if isinstance(resp, Exception):
+                    raise resp
+                return resp
+        return gh.Result(1, "", f"fake gh: no rule for: {text}")
+
+    def write_calls(self) -> list[list[str]]:
+        """Calls that look like a write: a method flag, an input flag, a field flag outside graphql, or a mutation query."""
+        out = []
+        for c in self.calls:
+            text = " ".join(c)
+            if any(f in c for f in ("-X", "--method", "--input")) or "mutation" in text.lower():
+                out.append(c)
+            elif c[:1] == ["api"] and "graphql" not in c and any(a in ("-f", "-F", "--field", "--raw-field") for a in c):
+                out.append(c)
+        return out
+
+
+def ok(text: str) -> "gh.Result":
+    return gh.Result(0, text, "")
+
+
+def fail(err: str = "boom", rc: int = 1) -> "gh.Result":
+    return gh.Result(rc, "", err)
+
+
+@pytest.fixture
+def fake_gh():
+    return FakeGh()
+
+
+@pytest.fixture(autouse=True)
+def _fake_is_the_default_transport(monkeypatch):
+    """Every Gh built without a transport gets an empty fake that answers every call with a failure."""
+    default = FakeGh()
+    monkeypatch.setattr(gh, "default_transport", lambda: default)
+    monkeypatch.setattr(gh.SubprocessTransport, "run", lambda self, args: (_ for _ in ()).throw(AssertionError("a test reached the real gh")))
+    return default
+
+
+@pytest.fixture
+def team_config():
+    """The validated sample team (design section 6), a fresh copy per test."""
+    raw = json.loads((FIXTURES / "team-sample.json").read_text())
+    return config.validate(copy.deepcopy(raw))
+
+
+@pytest.fixture
+def recorded():
+    """Load a recorded, scrubbed fixture from fixtures/recorded/<name>.json; it must carry a provenance line."""
+    def load(name):
+        data = json.loads((FIXTURES / "recorded" / f"{name}.json").read_text())
+        assert data.get("_provenance"), f"{name}.json has no provenance line"
+        return data
+    return load
diff --git a/tests/skills/iteration_plan/fixtures/recorded/issue-web-12.json b/tests/skills/iteration_plan/fixtures/recorded/issue-web-12.json
new file mode 100644
index 000000000..b38237560
--- /dev/null
+++ b/tests/skills/iteration_plan/fixtures/recorded/issue-web-12.json
@@ -0,0 +1,4 @@
+{"_provenance": "Shape of the GitHub issue read (gh api repos/<owner>/<name>/issues/<number>) recorded 2026-12-12 and scrubbed: title, body and logins replaced by sample values; no token.",
+ "id": 5012, "node_id": "I_12", "number": 12, "state": "open", "title": "Sample issue about the login page",
+ "body": "Sample body text.", "assignees": [{"login": "kim-sample"}], "labels": [{"name": "bug"}],
+ "milestone": null, "user": {"login": "lou-sample"}, "created_at": "2026-12-01T10:00:00Z", "updated_at": "2026-12-10T10:00:00Z"}
diff --git a/tests/skills/iteration_plan/fixtures/recorded/repo-web.json b/tests/skills/iteration_plan/fixtures/recorded/repo-web.json
new file mode 100644
index 000000000..c45fb6eae
--- /dev/null
+++ b/tests/skills/iteration_plan/fixtures/recorded/repo-web.json
@@ -0,0 +1,4 @@
+{"_provenance": "Shape of the GitHub repository read (gh api repos/<owner>/<name>) recorded 2026-12-12 and scrubbed: names, ids and URLs replaced by sample values; no token, no login of a real person.",
+ "id": 1001, "node_id": "R_web", "name": "web", "full_name": "sample-org/web", "private": true, "fork": false,
+ "default_branch": "trunk", "owner": {"login": "sample-org", "type": "Organization"},
+ "permissions": {"admin": false, "maintain": false, "push": true, "triage": true, "pull": true}}
diff --git a/tests/skills/iteration_plan/test_gh.py b/tests/skills/iteration_plan/test_gh.py
new file mode 100644
index 000000000..492d06473
--- /dev/null
+++ b/tests/skills/iteration_plan/test_gh.py
@@ -0,0 +1,144 @@
+"""gh.py: read calls only, every call tied to the configured repositories, organization and Project, three tries."""
+import json
+import re
+
+import pytest
+from lib import gh
+
+from .conftest import FIXTURES, SKILL, FakeGh, fail, ok
+
+
+def make(team_config, fake):
+    return gh.Gh(team_config, transport=fake, sleep=lambda s: None)
+
+
+def refused(g, args):
+    with pytest.raises(gh.GhError) as ei:
+        g.validate(args)
+    assert ei.value.code in ("E-ITER-REPO-REFUSED", "E-ITER-CONFIG-INVALID") and ei.value.exit_code in (2, 4)
+    return ei.value
+
+
+# ---------------------------------------------------------------- every repository call carries --repo <config repo>
+def test_repository_calls_carry_the_configured_repo(team_config, fake_gh):
+    g = make(team_config, fake_gh)
+    g.validate(["issue", "list", "--repo", "sample-org/web", "--state", "open"])
+    g.validate(["pr", "view", "7", "--repo", "sample-org/docs"])
+    g.validate(["repo", "view", "sample-org/web"])
+    refused(g, ["issue", "list", "--state", "open"])                                   # no --repo
+    refused(g, ["pr", "list"])                                                         # a bare gh pr
+    refused(g, ["issue", "view", "3", "--repo", "other-org/web"])                      # another organization
+    refused(g, ["issue", "view", "3", "--repo", "sample-org/unknown"])                 # not a configured repository
+    refused(g, ["issue", "view", "3", "--repo", "sample-org/web", "--repo", "sample-org/docs"])  # two repositories
+    refused(g, ["repo", "set-default", "sample-org/web"])                              # never a default repository
+
+
+def test_api_paths_are_the_configured_repositories_or_organization(team_config, fake_gh):
+    g = make(team_config, fake_gh)
+    for ok_path in ("repos/sample-org/web/issues/12", "repos/sample-org/docs", "orgs/sample-org/issue-fields", "user", "rate_limit"):
+        g.validate(["api", ok_path])
+    g.validate(["api", "--paginate", "--slurp", "repos/sample-org/web/issues?state=open"])
+    g.validate(["api", "user", "--jq", ".login"])
+    refused(g, ["api", "repos/other-org/web/issues"])
+    refused(g, ["api", "repos/sample-org/elsewhere/issues"])
+    refused(g, ["api", "orgs/other-org/members"])
+    refused(g, ["api", "gists"])
+    refused(g, ["api", "repos/{owner}/{repo}/issues"])           # never the placeholder form
+    refused(g, ["api", "repos/:owner/:repo/issues"])
+    refused(g, ["api", "https://api.example.invalid/repos/sample-org/web"])  # a host
+    refused(g, ["api", "--hostname", "example.invalid", "user"])
+    refused(g, [])
+
+
+def test_project_calls_carry_the_configured_organization_and_number(team_config, fake_gh):
+    g = make(team_config, fake_gh)
+    g.validate(["project", "item-list", "3", "--owner", "sample-org", "--format", "json"])
+    g.validate(["project", "field-list", "3", "--owner", "sample-org"])
+    refused(g, ["project", "item-list", "3", "--owner", "other-org"])
+    refused(g, ["project", "item-list", "4", "--owner", "sample-org"])
+    refused(g, ["project", "item-list", "3"])
+    refused(g, ["project", "item-add", "3", "--owner", "sample-org", "--url", "x"])
+
+
+def test_nothing_that_writes_is_accepted(team_config, fake_gh):
+    g = make(team_config, fake_gh)
+    for args in (["api", "-X", "PATCH", "repos/sample-org/web/issues/1"], ["api", "--method", "x", "repos/sample-org/web/issues/1"],
+                 ["api", "repos/sample-org/web/issues/1/labels", "-f", "labels[]=x"],
+                 ["api", "repos/sample-org/web/issues", "--input", "body.json"],
+                 ["api", "graphql", "-f", "query=mutation { addProjectV2ItemById(input: {}) { clientMutationId } }"],
+                 ["issue", "create", "--repo", "sample-org/web"], ["issue", "edit", "1", "--repo", "sample-org/web"],
+                 ["pr", "create", "--repo", "sample-org/web"], ["auth", "login"], ["release", "list"], ["orca", "x"]):
+        refused(g, args)
+    g.validate(["api", "graphql", "-f", "query=query { viewer { login } }"])   # a read query is fine
+    assert fake_gh.calls == []
+
+
+# ---------------------------------------------------------------- three tries, then E-ITER-GH-READ, nothing written
+def test_a_read_that_fails_three_times_raises_gh_read_and_writes_nothing(team_config):
+    fake = FakeGh().on("repos/sample-org/web", fail("HTTP 502"))
+    g = make(team_config, fake)
+    with pytest.raises(gh.GhError) as ei:
+        g.api_json("repos/sample-org/web")
+    assert ei.value.code == "E-ITER-GH-READ" and ei.value.exit_code == 3
+    assert len(fake.calls) == 3 and fake.write_calls() == []
+
+
+def test_a_read_that_succeeds_on_the_third_try_returns_it(team_config, recorded):
+    fake = FakeGh().on("repos/sample-org/web", fail("HTTP 502"), fail("HTTP 502"), ok(json.dumps(recorded("repo-web"))))
+    g = make(team_config, fake)
+    assert g.repo("WEB")["node_id"] == "R_web" and len(fake.calls) == 3
+
+
+def test_a_transport_that_raises_counts_as_a_failed_try(team_config):
+    fake = FakeGh().on("user", OSError("no network"), ok("kim-sample\n"))
+    assert make(team_config, fake).login() == "kim-sample" and len(fake.calls) == 2
+
+
+def test_no_token_is_ever_printed(team_config):
+    secret = "ghp_" + "A1b2C3d4E5f6G7h8I9j0K1l2"
+    fake = FakeGh().on("user", fail(f"401 token {secret} rejected"))
+    with pytest.raises(gh.GhError) as ei:
+        make(team_config, fake).login()
+    assert secret not in str(ei.value) and secret not in ei.value.message and "[token removed]" in ei.value.message
+    assert secret not in gh.scrub(f"Authorization: bearer {secret}")
+
+
+# ---------------------------------------------------------------- the reads the later verbs use
+def test_pagination_is_flattened_and_helpers_read(team_config, recorded):
+    fake = FakeGh()
+    fake.on("--paginate", ok(json.dumps([[{"n": 1}, {"n": 2}], [{"n": 3}]])))
+    fake.on("issues/12", ok(json.dumps(recorded("issue-web-12"))))
+    fake.on("auth status", ok("Logged in"))
+    fake.on("graphql", ok(json.dumps({"data": {"viewer": {"login": "x"}}})))
+    g = make(team_config, fake)
+    assert [r["n"] for r in g.api_json("repos/sample-org/web/issues?state=open", paginate=True)] == [1, 2, 3]
+    assert g.issue("WEB", 12)["number"] == 12 and g.auth_status() is True
+    assert g.graphql("query { viewer { login } }", first=5)["data"]["viewer"]["login"] == "x"
+    assert fake.write_calls() == []
+
+
+# ---------------------------------------------------------------- the module has no write call, tests never reach gh
+def test_gh_py_holds_no_write_verb_or_issue_field_write():
+    text = (SKILL / "scripts" / "lib" / "gh.py").read_text()
+    assert not re.search(r"\b(POST|PATCH|PUT|DELETE)\b", text)
+    assert not re.search(r"set_approved|addProjectV2|updateProjectV2|createIssue|updateIssue|setIssueField|IssueFieldValue", text)
+    assert not re.search(r"\.(post|patch|put|delete)\(", text)
+
+
+def test_the_fake_transport_is_the_default_in_every_test(team_config, _fake_is_the_default_transport):
+    g = gh.Gh(team_config, sleep=lambda s: None)
+    assert g.transport is _fake_is_the_default_transport and isinstance(g.transport, FakeGh)
+    with pytest.raises(gh.GhError):          # the empty default fake answers with a failure, never with GitHub
+        g.login()
+    with pytest.raises(AssertionError, match="real gh"):
+        gh.SubprocessTransport().run(["api", "user"])
+
+
+def test_recorded_fixtures_carry_provenance_and_no_token_or_real_name():
+    files = sorted((FIXTURES / "recorded").glob("*.json"))
+    assert files
+    for f in files:
+        text = f.read_text()
+        data = json.loads(text)
+        assert data.get("_provenance"), f.name
+        assert not re.search(r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_|ironbelly|clayphi", text, re.I), f.name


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
