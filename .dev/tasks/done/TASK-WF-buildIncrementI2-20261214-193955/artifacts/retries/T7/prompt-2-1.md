6cdde4c7ee590e7909ed7267b658d7e5fc48f7a5
Review one task for spec compliance.

Task brief: ## Task 7: Add a closed set of write calls to `lib/gh.py`

Today `Gh.validate` and `_validate_api` in `<skill>/scripts/lib/gh.py` refuse every write; keep them for `Gh.read`. Add `Gh.write(call_name, args, input_text=None, tmp_dir=None)`, a separate validator that accepts only the named calls of a new `write_calls` table in `<skill>/data/release-pieces.json` and refuses anything else with `E-ITER-REPO-REFUSED` (exit 4). The calls: Project item add (`gh project item-add <number> --owner <organization> --url <issue url>`; the issue url must be `https://github.com/<configured repository>/issues/<n>`, so the existing refusal of `://` does not apply to this call alone), Project item edit for an Iteration or a single-select field (`gh project item-edit --id <item> --project-id <project> --field-id <field> --iteration-id <id>` or `--single-select-option-id <id>`), assignee add and remove (`gh api -X POST|DELETE repos/<owner>/<name>/issues/<number>/assignees --input <file>`), trigger label add (`gh api -X POST repos/<owner>/<name>/issues/<number>/labels --input <file>`; the caller reads `repos/<owner>/<name>/labels/<name>` first and refuses when the label does not exist, because GitHub's add-labels call may create a missing label, and the validator refuses `repos/<owner>/<name>/labels`) and the single `Approved` call `gh api -X POST repos/<owner>/<name>/issues/<number>/issue-field-values --input <file>`, which only `set_approved()` (Task 14) may reach. An `item-edit` is refused unless its `--project-id` equals the Project id that `apply` resolved live from the configured organization and Project number and handed to `Gh.set_project_id`; `apply` also compares that id with the one in `facts.json` and refuses on a difference, so the check never compares a value with itself; the organization and number are checked on every `item-add`. The `--input` file must sit directly in `tmp_dir`, the run's `tmp/` folder, which the caller passes in. A write is tried once and never retried by `Gh` (the caller re-reads, section 11); a token is scrubbed from the result as in `scrub`; the repository must be configured; the issue number is an integer; no Orca call.

Add `Gh.read_with_date(args)`: `gh api -i <path>` for an issue events path (or a read-only issue path) that returns the body and the `Date` header and refuses any other path; `_validate_api` already ignores `-i`, so only this method's path refusal is new.

Rewrite the text scan in `<tests>/test_gh.py` (lines 182 to 189), which today fails when `lib/gh.py` contains `POST`, `PATCH`, `PUT`, `DELETE` or `set_approved`: it must say that only `Gh.write` (and, after Task 14, `set_approved`) hold write text and that `Gh.read` and `Gh.validate` still hold none (checked by AST function name).

Tests in `<tests>/test_gh.py` (extend the existing denial cases): each write call is accepted exactly in its one form; a call with another repository, another organization, another `--project-id`, a bare `gh pr`, `gh issue edit`, `gh repo set-default`, `gh label create`, `POST repos/<owner>/<name>/labels`, a GraphQL `mutation`, an `--input` path outside `tmp_dir` and an `--input` path that is a symlink is refused; `Gh.write` makes exactly one transport call even when it fails; a failing write's error text has the token scrubbed; the existing read denials still pass unchanged (a read still refuses `-X` and `--input`).

Acceptance criteria:
- `<skill>/data/release-pieces.json` holds `write_calls`; `<nolive> uv run pytest <tests>/test_gh.py <tests>/test_names_match_watcher.py -q` passes with the rewritten scan.
- Every new `gh api` or `gh project` text line in `lib/gh.py` and in `release-pieces.json` has a row in the write-verb table of `tests/skills/test_worker_contract.py` (never-worker, as the 7 lines of I-1); `<nolive> uv run pytest tests/skills/test_worker_contract.py -q` passes.

Depends on: Task 6

AC ids (source order):
T7.AC1: `<skill>/data/release-pieces.json` holds `write_calls`; `<nolive> uv run pytest <tests>/test_gh.py <tests>/test_names_match_watcher.py -q` passes with the rewritten scan.
T7.AC2: Every new `gh api` or `gh project` text line in `lib/gh.py` and in `release-pieces.json` has a row in the write-verb table of `tests/skills/test_worker_contract.py` (never-worker, as the 7 lines of I-1); `<nolive> uv run pytest tests/skills/test_worker_contract.py -q` passes.
Global constraints: ## Constraints

- Short names used in every task: `<skill>` is `src/superclaude/skills/sc-iteration-plan-protocol`, `<tests>` is `tests/skills/iteration_plan`, `<design>` is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, `<nolive>` is `env -u ITERPLAN_LIVE_CONFIG -u ITERPLAN_LIVE_WRITE_ITEM -u ITERPLAN_LIVE_WRITE_APPROVED_OK`. Section numbers are those of `<design>`; "REQ" is `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md` (its section 7.8 describes `apply` row by row).
- Every test command in this plan is run as `<nolive> uv run pytest ...`, so no inherited setting can turn the opt-in live smoke test on. No live GitHub write of any kind while building. Every test uses `FakeGh` from `<tests>/conftest.py` (its autouse fixture makes a test that forgets a transport fail instead of reaching `gh`) and the recorded fixtures. The live smoke test of I-2 is built as an opt-in test that is skipped by default and is never run by this plan.
- `approved` starts agents on a watched repository. Conditions (a) to (g) of section 11.1, the writer account check, the approvals row for the current plan hash and the `without approved` drop each need a paired negative test that refuses and writes nothing, beside a passing case.
- Security rule of I-1 stands: every GitHub-supplied string (titles, logins, label names, field values, error text from `gh`) that reaches a file or prompt an agent reads goes through `render.untrusted_title`, `render.fenced` or the data fence, and `<tests>/test_untrusted_sites.py` must keep passing and cover every new file the write path produces (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `ready-check.md`). Machine columns that a later write needs (action id, repository, issue number, real field values) keep the real value.
- Build nothing of I-3 and nothing of the ClickUp skill: waves 8, 12 and R, handoff generators, `publish-prep`, messages, `--refresh`, the `move` addendum and the two blocked-by write kinds stay unbuilt, and a config that switches a blocked-by kind on stays `E-ITER-CONFIG-INVALID`.
- Standing assumptions, built as designed: the approver's `move` ruling stays and its `iteration` row is the one write that may replace a set Iteration (section 11, "Moves, messages, status"); any already-set Status other than empty, Backlog or the planned word is a `left-alone` value that blocks `Approved` (result-r3g, choice 2).
- Departure recorded in `<skill>/refs/apply.md` (Task 23): `apply` does not run `live` itself (REQ 7.8 says it does). The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses (`E-ITER-LIVE-STALE`) unless the newest live read is later than the approval and the write plan is current, and each row is read again right before its write, so an issue that closed or changed since the live read is `skipped-closed` or `drift`. A repeat of `apply --approved` runs without a new `live` (a new `live` shows the approved issue and changes the plan).
- Never touch `~/.claude`, other worktrees or any real board. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`; never stage a path under `.claude/` (the mirrors come from `make sync-dev`).
- Every Python command is `uv run ...`; lint with `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `... ruff format --check src/ tests/`. A test that also fails on the base commit is named in the result and not fixed; two are known: the two ruff tests in `tests/cli/eval/test_claude_process_adapter.py` and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`.
- Line caps of section 13: `SKILL.md` 127 lines, a built ref 60 lines, an unbuilt ref 25 lines, the command file 100 lines. Plain English, no em dashes.
Start sha: 6cdde4c7ee590e7909ed7267b658d7e5fc48f7a5
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json
index 196cd508b..51876ffb3 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json
@@ -85,5 +85,31 @@
     "approved"
   ],
   "approvers_dir": ".github/issue-watch-approvers",
-  "approvers_suffix": ".txt"
+  "approvers_suffix": ".txt",
+  "write_calls": {
+    "board-add": {
+      "command": "project",
+      "sub": "item-add"
+    },
+    "item-edit": {
+      "command": "project",
+      "sub": "item-edit"
+    },
+    "assignee-add": {
+      "method": "POST",
+      "path": "repos/{repo}/issues/{n}/assignees"
+    },
+    "assignee-remove": {
+      "method": "DELETE",
+      "path": "repos/{repo}/issues/{n}/assignees"
+    },
+    "trigger-label": {
+      "method": "POST",
+      "path": "repos/{repo}/issues/{n}/labels"
+    },
+    "approved": {
+      "method": "POST",
+      "path": "repos/{repo}/issues/{n}/issue-field-values"
+    }
+  }
 }
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
index 5f281294f..fab4aa439 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
@@ -1,9 +1,10 @@
-"""Every GitHub call of the skill (design section 8, REQ 7.4). Increment I-1 has read calls only.
+"""Every GitHub call of the skill (design section 8, REQ 7.4).
 
 Each call carries `--repo <configured owner/name>`, or a `repos/<owner>/<name>/...` path of a configured repository, or the
 configured organization and Project number. A read is tried three times, then E-ITER-GH-READ (exit 3) and nothing is written.
 A token is never printed. No Orca call. The transport is injectable, so tests use a fake and never reach GitHub.
-There is no write call of any kind in this module; the one guarded `Approved` write arrives in increment I-2.
+`Gh.read` and `Gh.validate` refuse every write. The writes of increment I-2 are a closed set: `Gh.write` accepts only the named calls of
+`write_calls` in `data/release-pieces.json`, each in its one exact form (`validate_write`), tries each once and never retries it.
 """
 
 from __future__ import annotations
@@ -15,9 +16,20 @@ import shutil
 import subprocess
 import time
 from dataclasses import dataclass
+from email.utils import parsedate_to_datetime
+from pathlib import Path
 
 TRIES = 3
 TIMEOUT_SECONDS = 60
+with open(
+    Path(__file__).resolve().parents[2] / "data" / "release-pieces.json",
+    encoding="utf-8",
+) as _fh:
+    WRITE_CALLS = json.load(_fh)["write_calls"]
+_ID = re.compile(r"^[A-Za-z0-9_=-]{1,200}$")
+_READ_PATH = re.compile(
+    r"^repos/([^/]+/[^/]+)/issues/[1-9][0-9]*(/events)?(\?per_page=[0-9]+)?$"
+)
 _TOKEN = re.compile(
     r"(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|(?i:bearer)\s+[A-Za-z0-9._-]{20,})"
 )
@@ -73,12 +85,14 @@ def default_transport():
 
 
 class Gh:
-    """Read-only GitHub access for one team config (a validated config dict from lib/config.py)."""
+    """GitHub access for one team config (a validated config dict from lib/config.py): reads by `read`, the closed writes by `write`."""
 
     def __init__(self, cfg: dict, transport=None, tries: int = TRIES, sleep=time.sleep):
         self.cfg = cfg
         self.org = cfg["organization"]
         self.project = cfg["project_number"]
+        self.project_id = None  # the id `apply` resolved live for that organization and number (set_project_id)
+        self.trigger_label = (cfg.get("release") or {}).get("trigger_label")
         self.repos = {r["key"]: r["repo"] for r in cfg["repositories"]}
         self.transport = transport if transport is not None else default_transport()
         self.tries = tries
@@ -345,3 +359,230 @@ class Gh:
 
     def issue(self, key: str, number: int) -> dict:
         return self.api_json(f"repos/{self.repos[key]}/issues/{int(number)}")
+
+    def read_with_date(self, path: str):
+        """(the parsed body, the `Date` header of the answer as an aware datetime) of one read of an issue or its events.
+
+        The headers are asked for with -i. `apply` measures the whole second that must pass after a label by GitHub's clock, not the local one."""
+        m = _READ_PATH.match(path)
+        if not m or m.group(1) not in self.repos.values():
+            raise GhError(
+                "E-ITER-REPO-REFUSED",
+                f"{path} is not an issue or an issue's events of a configured repository",
+                4,
+            )
+        out = self.read(["api", "-i", path])
+        parts = re.split(r"\r?\n\r?\n", out, maxsplit=1)
+        head, body = parts[0], (parts[1] if len(parts) > 1 else "")
+        date = re.search(r"^date:\s*(.+?)\s*$", head, re.IGNORECASE | re.MULTILINE)
+        if not date:
+            raise GhError("E-ITER-GH-READ", "the answer has no Date header", 3)
+        return (json.loads(body) if body.strip() else None), parsedate_to_datetime(
+            date.group(1)
+        )
+
+    # ------------------------------------------------------------ the closed writes
+    def set_project_id(self, project_id: str) -> None:
+        """The id of the configured Project, resolved live by `apply`; an item edit is refused for any other."""
+        self.project_id = project_id
+
+    def validate_write(
+        self, args: list[str], tmp_dir=None, must_exist: bool = True
+    ) -> str:
+        """The name (a key of `write_calls`) of the one closed write that `args` is exactly, else E-ITER-REPO-REFUSED (exit 4).
+
+        `must_exist=False` leaves out the check that the input file is already there: `write` uses it before it writes that file."""
+
+        def refuse(why: str):
+            raise GhError("E-ITER-REPO-REFUSED", f"a write call is refused: {why}", 4)
+
+        if not args or not all(isinstance(a, str) for a in args):
+            refuse("empty or not text")
+        joined = " ".join(args)
+        if _PLACEHOLDER.search(joined) or "--hostname" in joined or "GH_HOST" in joined:
+            refuse("a placeholder or a host")
+        if "orca" in joined.lower():
+            refuse("this skill makes no Orca call")
+        if args[0] == "project":
+            return self._validate_project_write(args, refuse)
+        if (
+            args[0] != "api"
+            or len(args) != 6
+            or args[1] != "-X"
+            or args[4] != "--input"
+        ):
+            refuse("only the closed Project and issue writes are allowed")
+        method, path, file = args[2], args[3], args[5]
+        for name, entry in WRITE_CALLS.items():
+            if "path" not in entry or entry["method"] != method:
+                continue
+            pattern = re.escape(entry["path"]).replace(
+                r"\{repo\}", r"(?P<repo>[^/]+/[^/]+)"
+            )
+            m = re.fullmatch(pattern.replace(r"\{n\}", r"(?P<n>[1-9][0-9]*)"), path)
+            if m:
+                break
+        else:
+            refuse("the method and path are not one of the closed writes")
+        if m.group("repo") not in self.repos.values():
+            refuse(f"{m.group('repo')} is not a configured repository")
+        if tmp_dir is None or os.path.islink(file):
+            refuse("the input file must be a plain file in the run's tmp folder")
+        if must_exist and not os.path.isfile(file):
+            refuse("the input file must be a plain file in the run's tmp folder")
+        if os.path.realpath(os.path.dirname(file)) != os.path.realpath(tmp_dir):
+            refuse("the input file must sit directly in the run's tmp folder")
+        return name
+
+    def _validate_project_write(self, args: list[str], refuse) -> str:
+        if args[1:2] == ["item-add"]:
+            url = args[6] if len(args) == 7 else ""
+            m = re.fullmatch(
+                r"https://github\.com/([^/]+/[^/]+)/issues/[1-9][0-9]*", url
+            )
+            if args[:6] != [
+                "project",
+                "item-add",
+                str(self.project),
+                "--owner",
+                self.org,
+                "--url",
+            ] or not (m and m.group(1) in self.repos.values()):
+                refuse(
+                    "an item add names the configured organization, Project and a configured issue"
+                )
+            return "board-add"
+        if args[1:2] == ["item-edit"]:
+            ok = (
+                len(args) == 10
+                and args[2] == "--id"
+                and args[4] == "--project-id"
+                and args[6] == "--field-id"
+                and args[8] in ("--iteration-id", "--single-select-option-id")
+                and all(_ID.match(args[i]) for i in (3, 5, 7, 9))
+            )
+            if not ok:
+                refuse(
+                    "an item edit has exactly an item, a Project, a field and one value"
+                )
+            if self.project_id is None or args[5] != self.project_id:
+                refuse("an item edit names another Project than the configured one")
+            return "item-edit"
+        refuse("only an item add and an item edit are allowed")
+
+    def build_write(
+        self,
+        call: str,
+        *,
+        url=None,
+        item_id=None,
+        project_id=None,
+        field_id=None,
+        iteration_id=None,
+        option_id=None,
+        repo=None,
+        number=None,
+        body=None,
+        tmp_dir=None,
+    ) -> tuple[list[str], str | None]:
+        """(the arguments, the input text) of one closed write, ready for `write`. It writes nothing."""
+        if call == "board-add":
+            return [
+                "project",
+                "item-add",
+                str(self.project),
+                "--owner",
+                self.org,
+                "--url",
+                str(url),
+            ], None
+        if call == "item-edit":
+            flag, value = (
+                ("--iteration-id", iteration_id)
+                if iteration_id
+                else ("--single-select-option-id", option_id)
+            )
+            return [
+                "project",
+                "item-edit",
+                "--id",
+                str(item_id),
+                "--project-id",
+                str(project_id),
+                "--field-id",
+                str(field_id),
+                flag,
+                str(value),
+            ], None
+        if call in WRITE_CALLS and "path" in WRITE_CALLS[call]:
+            if repo not in self.repos.values() or tmp_dir is None:
+                raise GhError(
+                    "E-ITER-REPO-REFUSED",
+                    "a write call needs a configured repository and the run's tmp folder",
+                    4,
+                )
+            n = int(number)
+            file = Path(tmp_dir) / f"{call}-{repo.replace('/', '_')}-{n}.json"
+            entry = WRITE_CALLS[call]
+            return [
+                "api",
+                "-X",
+                entry["method"],
+                entry["path"].format(repo=repo, n=n),
+                "--input",
+                str(file),
+            ], json.dumps(body or {})
+        raise GhError(
+            "E-ITER-REPO-REFUSED", f"{call!r} is not one of the closed writes", 4
+        )
+
+    def write(
+        self, call_name: str, args: list[str], input_text=None, tmp_dir=None
+    ) -> Result:
+        """One closed write, tried once and never retried: the caller reads the value again and decides (design section 11).
+
+        `args` must be exactly the call `call_name` names. An API write also needs `input_text`, which is written to the file args[5] (mode 0600, directly in `tmp_dir`) before the call.
+        Returns the transport's Result with any token removed from its text; a transport that raises gives rc 125."""
+        entry = WRITE_CALLS.get(call_name)
+        if entry is None:
+            raise GhError(
+                "E-ITER-REPO-REFUSED",
+                f"{call_name!r} is not one of the closed writes",
+                4,
+            )
+        if "path" in entry:
+            if input_text is None or tmp_dir is None:
+                raise GhError(
+                    "E-ITER-REPO-REFUSED",
+                    "an API write needs its input text and the run's tmp folder",
+                    4,
+                )
+            if self.validate_write(args, tmp_dir, must_exist=False) != call_name:
+                raise GhError(
+                    "E-ITER-REPO-REFUSED",
+                    f"the arguments are not a {call_name} call",
+                    4,
+                )
+            if call_name == "trigger-label":
+                try:
+                    labels = json.loads(input_text).get("labels")
+                except (ValueError, AttributeError):
+                    labels = None
+                if not self.trigger_label or labels != [self.trigger_label]:
+                    raise GhError(
+                        "E-ITER-REPO-REFUSED",
+                        "the label write adds the configured trigger label and nothing else",
+                        4,
+                    )
+            file = Path(args[5])
+            file.write_text(input_text, encoding="utf-8")
+            os.chmod(file, 0o600)
+        if self.validate_write(args, tmp_dir) != call_name:
+            raise GhError(
+                "E-ITER-REPO-REFUSED", f"the arguments are not a {call_name} call", 4
+            )
+        try:
+            res = self.transport.run(list(args))
+        except Exception as exc:  # a transport that raises is a failed write: the caller reads the value again
+            return Result(125, "", exc.__class__.__name__)
+        return Result(res.rc, scrub(res.out), scrub(res.err))
diff --git a/tests/skills/iteration_plan/test_gh.py b/tests/skills/iteration_plan/test_gh.py
index e5d094406..966fcc034 100644
--- a/tests/skills/iteration_plan/test_gh.py
+++ b/tests/skills/iteration_plan/test_gh.py
@@ -219,15 +219,322 @@ def test_write_calls_counts_no_read(call):
     assert fake.write_calls() == []
 
 
-# ---------------------------------------------------------------- the module has no write call, tests never reach gh
-def test_gh_py_holds_no_write_verb_or_issue_field_write():
-    text = (SKILL / "scripts" / "lib" / "gh.py").read_text()
-    assert not re.search(r"\b(POST|PATCH|PUT|DELETE)\b", text)
-    assert not re.search(
-        r"set_approved|addProjectV2|updateProjectV2|createIssue|updateIssue|setIssueField|IssueFieldValue",
-        text,
+# ---------------------------------------------------------------- the closed set of write calls (design section 11, D27)
+WEB = "sample-org/web"
+LABEL = "issue-watch:trigger"
+
+
+def bound(team_config, fake):
+    g = make(team_config, fake)
+    g.set_project_id("PVT_sample")
+    return g
+
+
+def do(g, call, **kw):
+    """Build the arguments of one closed write and send them through `Gh.write`."""
+    args, text = g.build_write(call, **kw)
+    return g.write(call, args, text, kw.get("tmp_dir"))
+
+
+def write_refused(g, args, tmp_path):
+    with pytest.raises(gh.GhError) as ei:
+        g.validate_write(args, tmp_path)
+    assert ei.value.code == "E-ITER-REPO-REFUSED" and ei.value.exit_code == 4
+    return ei.value
+
+
+def test_each_write_call_is_accepted_in_exactly_its_one_form(team_config, tmp_path):
+    fake = FakeGh()
+    fake.on("", ok("done"))
+    g = bound(team_config, fake)
+    url = f"https://github.com/{WEB}/issues/12"
+    edit = dict(item_id="PVTI_1", project_id="PVT_sample", field_id="PVTF_1")
+    assert do(g, "board-add", url=url).rc == 0
+    assert do(g, "item-edit", iteration_id="it1", **edit).rc == 0
+    assert do(g, "item-edit", option_id="opt1", **edit).rc == 0
+    body = lambda **kw: dict(repo=WEB, number=12, tmp_dir=tmp_path, **kw)  # noqa: E731
+    assert do(g, "assignee-add", body={"assignees": ["lou-sample"]}, **body()).rc == 0
+    assert (
+        do(g, "assignee-remove", body={"assignees": ["max-sample"]}, **body()).rc == 0
+    )
+    assert do(g, "trigger-label", body={"labels": [LABEL]}, **body()).rc == 0
+    assert do(g, "approved", body={"issue_field_values": []}, **body()).rc == 0
+    calls = fake.calls
+    assert calls[0] == [
+        "project",
+        "item-add",
+        "3",
+        "--owner",
+        "sample-org",
+        "--url",
+        url,
+    ]
+    assert calls[1][:2] == ["project", "item-edit"] and calls[1][-2:] == [
+        "--iteration-id",
+        "it1",
+    ]
+    assert calls[2][-2:] == ["--single-select-option-id", "opt1"]
+    paths = [(c[2], c[3]) for c in calls[3:]]
+    assert paths == [
+        ("POST", f"repos/{WEB}/issues/12/assignees"),
+        ("DELETE", f"repos/{WEB}/issues/12/assignees"),
+        ("POST", f"repos/{WEB}/issues/12/labels"),
+        ("POST", f"repos/{WEB}/issues/12/issue-field-values"),
+    ]
+    assert len(fake.write_calls()) == 7  # one transport call for each write, no retry
+    assert all(c[0] == "api" and c[4] == "--input" for c in calls[3:])
+    for c in calls[3:]:
+        f = (tmp_path / c[5].split("/")[-1]).resolve()
+        assert f.parent == tmp_path.resolve() and f.stat().st_mode & 0o077 == 0
+
+
+@pytest.mark.parametrize(
+    "args",
+    [
+        ["pr", "merge", "1", "--repo", WEB],
+        ["pr", "view", "1", "--repo", WEB],
+        ["issue", "edit", "1", "--repo", WEB, "--add-label", "x"],
+        ["repo", "set-default", WEB],
+        ["label", "create", "x", "--repo", WEB],
+        [
+            "project",
+            "item-add",
+            "3",
+            "--owner",
+            "other-org",
+            "--url",
+            f"https://github.com/{WEB}/issues/1",
+        ],
+        [
+            "project",
+            "item-add",
+            "9",
+            "--owner",
+            "sample-org",
+            "--url",
+            f"https://github.com/{WEB}/issues/1",
+        ],
+        [
+            "project",
+            "item-add",
+            "3",
+            "--owner",
+            "sample-org",
+            "--url",
+            "https://github.com/other-org/web/issues/1",
+        ],
+        [
+            "project",
+            "item-edit",
+            "--id",
+            "I",
+            "--project-id",
+            "PVT_other",
+            "--field-id",
+            "F",
+            "--iteration-id",
+            "x",
+        ],
+        ["project", "item-delete", "3", "--owner", "sample-org"],
+        ["api", "graphql", "-f", "query=mutation { addProjectV2ItemById }"],
+    ],
+)
+def test_a_write_outside_the_closed_set_is_refused_before_any_call(
+    team_config, tmp_path, args
+):
+    write_refused(bound(team_config, FakeGh()), args, tmp_path)
+
+
+def test_an_api_write_is_refused_unless_its_method_path_and_input_file_are_exact(
+    team_config, tmp_path
+):
+    g = bound(team_config, FakeGh())
+    f = tmp_path / "in.json"
+    f.write_text("{}")
+    good = ["api", "-X", "POST", f"repos/{WEB}/issues/5/labels", "--input", str(f)]
+    assert g.validate_write(good, tmp_path) == "trigger-label"
+    for bad in (
+        [
+            "api",
+            "-X",
+            "POST",
+            f"repos/{WEB}/labels",
+            "--input",
+            str(f),
+        ],  # never creates a label
+        ["api", "-X", "PUT", f"repos/{WEB}/issues/5/labels", "--input", str(f)],
+        [
+            "api",
+            "-X",
+            "POST",
+            "repos/sample-org/unknown/issues/5/labels",
+            "--input",
+            str(f),
+        ],
+        ["api", "-X", "POST", "repos/other-org/web/issues/5/labels", "--input", str(f)],
+        [
+            "api",
+            "-X",
+            "POST",
+            f"repos/{WEB}/issues/5/labels",
+            "--input",
+            "/tmp/elsewhere.json",
+        ],
+        [
+            "api",
+            "-X",
+            "POST",
+            f"repos/{WEB}/issues/5/labels",
+            "--input",
+            str(f),
+            "-f",
+            "a=b",
+        ],
+        ["api", "-X", "POST", f"repos/{WEB}/issues/5/comments", "--input", str(f)],
+        ["api", "-X", "POST", f"repos/{WEB}/issues/x/labels", "--input", str(f)],
+    ):
+        write_refused(g, bad, tmp_path)
+    sub = tmp_path / "sub"
+    sub.mkdir()
+    inner = sub / "in.json"
+    inner.write_text("{}")  # a real file, but not directly in the run's tmp folder
+    write_refused(
+        g,
+        ["api", "-X", "POST", f"repos/{WEB}/issues/5/labels", "--input", str(inner)],
+        tmp_path,
+    )
+    link = tmp_path / "link.json"
+    link.symlink_to(f)
+    write_refused(
+        g,
+        ["api", "-X", "POST", f"repos/{WEB}/issues/5/labels", "--input", str(link)],
+        tmp_path,
+    )
+
+
+def test_an_item_edit_is_refused_for_any_project_but_the_one_resolved_live(
+    team_config, tmp_path
+):
+    g = make(team_config, FakeGh())  # no project id resolved yet: refuse every edit
+    edit = [
+        "project",
+        "item-edit",
+        "--id",
+        "I",
+        "--project-id",
+        "PVT_sample",
+        "--field-id",
+        "F",
+        "--iteration-id",
+        "x",
+    ]
+    write_refused(g, edit, tmp_path)
+    g.set_project_id("PVT_sample")
+    assert g.validate_write(edit, tmp_path) == "item-edit"
+
+
+def test_the_trigger_label_call_adds_only_the_configured_label(team_config, tmp_path):
+    g = bound(team_config, FakeGh())
+    for body in ({"labels": ["other"]}, {"labels": [LABEL, "x"]}, {"labels": []}, {}):
+        with pytest.raises(gh.GhError):
+            do(g, "trigger-label", repo=WEB, number=5, body=body, tmp_dir=tmp_path)
+
+
+def test_a_write_is_tried_once_and_its_error_text_loses_any_token(
+    team_config, tmp_path
+):
+    fake = FakeGh()
+    fake.on("", fail("denied gho_" + "a" * 30 + " for the caller", rc=1))
+    res = do(
+        bound(team_config, fake),
+        "assignee-add",
+        repo=WEB,
+        number=5,
+        body={"assignees": ["lou-sample"]},
+        tmp_dir=tmp_path,
     )
+    assert res.rc == 1 and len(fake.calls) == 1
+    assert "gho_" not in res.err and "[token removed]" in res.err
+
+
+def test_write_takes_the_call_name_the_arguments_and_the_input_text(
+    team_config, tmp_path
+):
+    fake = FakeGh()
+    fake.on("", ok("done"))
+    g = bound(team_config, fake)
+    args, text = g.build_write(
+        "assignee-add",
+        repo=WEB,
+        number=5,
+        body={"assignees": ["lou-sample"]},
+        tmp_dir=tmp_path,
+    )
+    assert args[5].startswith(str(tmp_path)) and text == '{"assignees": ["lou-sample"]}'
+    for name, a, t in (
+        ("trigger-label", args, text),  # the arguments are another call
+        ("assignee-add", args, None),  # an API write has its input text
+        ("assignee-add", [*args[:3], f"repos/{WEB}/issues/5/labels", *args[4:]], text),
+        ("not-a-call", args, text),
+    ):
+        with pytest.raises(gh.GhError) as ei:
+            g.write(name, a, t, tmp_path)
+        assert ei.value.code == "E-ITER-REPO-REFUSED"
+    with pytest.raises(gh.GhError):  # no tmp folder given
+        g.write("assignee-add", args, text)
+    assert fake.calls == []
+    assert (
+        g.write("assignee-add", args, text, tmp_path).rc == 0 and len(fake.calls) == 1
+    )
+
+
+def test_the_date_of_an_events_read_comes_from_the_response_header(team_config):
+    fake = FakeGh()
+    fake.on(
+        "events",
+        ok(
+            'HTTP/2.0 200 OK\r\nDate: Mon, 14 Dec 2026 10:00:03 GMT\r\n\r\n[{"event": "labeled"}]'
+        ),
+    )
+    g = make(team_config, fake)
+    body, when = g.read_with_date(f"repos/{WEB}/issues/5/events")
+    assert (
+        body == [{"event": "labeled"}]
+        and when.isoformat() == "2026-12-14T10:00:03+00:00"
+    )
+    assert fake.calls == [["api", "-i", f"repos/{WEB}/issues/5/events"]]
+    for path in (f"repos/{WEB}/pulls/5", "repos/other-org/web/issues/5/events", "user"):
+        with pytest.raises(gh.GhError):
+            g.read_with_date(path)
+
+
+# ---------------------------------------------------------------- the module's write text sits only in the write functions, tests never reach gh
+WRITE_TEXT = re.compile(
+    r"\b(POST|PATCH|PUT|DELETE)\b|set_approved|addProjectV2|updateProjectV2|createIssue|updateIssue|setIssueField|IssueFieldValue"
+)
+WRITE_FUNCTIONS = {"write"}  # `set_approved` joins it in Task 14
+
+
+def test_gh_py_holds_write_text_only_in_the_write_functions():
+    import ast
+
+    path = SKILL / "scripts" / "lib" / "gh.py"
+    text = path.read_text()
+    tree = ast.parse(text)
+    lines = text.splitlines()
+    inside = set()
+    for node in ast.walk(tree):
+        if isinstance(node, ast.FunctionDef) and node.name in WRITE_FUNCTIONS:
+            inside |= set(range(node.lineno, node.end_lineno + 1))
+    outside = [
+        (n, ln)
+        for n, ln in enumerate(lines, 1)
+        if n not in inside and WRITE_TEXT.search(ln)
+    ]
+    assert outside == []  # Gh.read, Gh.validate and the module text hold no write verb
     assert not re.search(r"\.(post|patch|put|delete)\(", text)
+    names = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
+    assert WRITE_FUNCTIONS <= names
 
 
 def test_the_fake_transport_is_the_default_in_every_test(


Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): `Gh(` is constructed in iterplan.py and lib/closeout.py (read calls only; none of them is in the diff and none calls `write`). `WRITE_CALLS` is read only by lib/gh.py. The new text in lib/gh.py and data/release-pieces.json contains no `gh api` or `gh pr` text line (a Grep shows only the four I-1 lines, which keep their rows in tests/skills/test_worker_contract.py), so the worker-contract table needs no new row. The acceptance command passes (1321 passed: test_gh.py, test_names_match_watcher.py and tests/skills/test_worker_contract.py). `Gh.write` is not yet called by any module: apply.py arrives in tasks 10 to 13, and set_approved() with its caller restriction in task 14 (this task's `approved` entry only exists in the table).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
index dfe22241b..fab4aa439 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
@@ -386,8 +386,12 @@ class Gh:
         """The id of the configured Project, resolved live by `apply`; an item edit is refused for any other."""
         self.project_id = project_id
 
-    def validate_write(self, args: list[str], tmp_dir=None) -> str:
-        """The name (a key of `write_calls`) of the one closed write that `args` is exactly, else E-ITER-REPO-REFUSED (exit 4)."""
+    def validate_write(
+        self, args: list[str], tmp_dir=None, must_exist: bool = True
+    ) -> str:
+        """The name (a key of `write_calls`) of the one closed write that `args` is exactly, else E-ITER-REPO-REFUSED (exit 4).
+
+        `must_exist=False` leaves out the check that the input file is already there: `write` uses it before it writes that file."""
 
         def refuse(why: str):
             raise GhError("E-ITER-REPO-REFUSED", f"a write call is refused: {why}", 4)
@@ -422,7 +426,9 @@ class Gh:
             refuse("the method and path are not one of the closed writes")
         if m.group("repo") not in self.repos.values():
             refuse(f"{m.group('repo')} is not a configured repository")
-        if tmp_dir is None or os.path.islink(file) or not os.path.isfile(file):
+        if tmp_dir is None or os.path.islink(file):
+            refuse("the input file must be a plain file in the run's tmp folder")
+        if must_exist and not os.path.isfile(file):
             refuse("the input file must be a plain file in the run's tmp folder")
         if os.path.realpath(os.path.dirname(file)) != os.path.realpath(tmp_dir):
             refuse("the input file must sit directly in the run's tmp folder")
@@ -464,7 +470,7 @@ class Gh:
             return "item-edit"
         refuse("only an item add and an item edit are allowed")
 
-    def write(
+    def build_write(
         self,
         call: str,
         *,
@@ -478,12 +484,10 @@ class Gh:
         number=None,
         body=None,
         tmp_dir=None,
-    ) -> Result:
-        """One closed write, tried once and never retried: the caller reads the value again and decides (design section 11).
-
-        Returns the transport's Result with any token removed from its error text; a transport that raises gives rc 125."""
+    ) -> tuple[list[str], str | None]:
+        """(the arguments, the input text) of one closed write, ready for `write`. It writes nothing."""
         if call == "board-add":
-            args = [
+            return [
                 "project",
                 "item-add",
                 str(self.project),
@@ -491,14 +495,14 @@ class Gh:
                 self.org,
                 "--url",
                 str(url),
-            ]
-        elif call == "item-edit":
+            ], None
+        if call == "item-edit":
             flag, value = (
                 ("--iteration-id", iteration_id)
                 if iteration_id
                 else ("--single-select-option-id", option_id)
             )
-            args = [
+            return [
                 "project",
                 "item-edit",
                 "--id",
@@ -509,47 +513,76 @@ class Gh:
                 str(field_id),
                 flag,
                 str(value),
-            ]
-        elif call in WRITE_CALLS and "path" in WRITE_CALLS[call]:
-            entry = WRITE_CALLS[call]
+            ], None
+        if call in WRITE_CALLS and "path" in WRITE_CALLS[call]:
             if repo not in self.repos.values() or tmp_dir is None:
                 raise GhError(
                     "E-ITER-REPO-REFUSED",
                     "a write call needs a configured repository and the run's tmp folder",
                     4,
                 )
-            if call == "trigger-label" and (
-                not self.trigger_label
-                or (body or {}).get("labels") != [self.trigger_label]
-            ):
-                raise GhError(
-                    "E-ITER-REPO-REFUSED",
-                    "the label write adds the configured trigger label and nothing else",
-                    4,
-                )
             n = int(number)
             file = Path(tmp_dir) / f"{call}-{repo.replace('/', '_')}-{n}.json"
-            if file.is_symlink():
-                raise GhError(
-                    "E-ITER-REPO-REFUSED", "the input file is a symbolic link", 4
-                )
-            file.write_text(json.dumps(body or {}), encoding="utf-8")
-            os.chmod(file, 0o600)
-            args = [
+            entry = WRITE_CALLS[call]
+            return [
                 "api",
                 "-X",
                 entry["method"],
                 entry["path"].format(repo=repo, n=n),
                 "--input",
                 str(file),
-            ]
-        else:
+            ], json.dumps(body or {})
+        raise GhError(
+            "E-ITER-REPO-REFUSED", f"{call!r} is not one of the closed writes", 4
+        )
+
+    def write(
+        self, call_name: str, args: list[str], input_text=None, tmp_dir=None
+    ) -> Result:
+        """One closed write, tried once and never retried: the caller reads the value again and decides (design section 11).
+
+        `args` must be exactly the call `call_name` names. An API write also needs `input_text`, which is written to the file args[5] (mode 0600, directly in `tmp_dir`) before the call.
+        Returns the transport's Result with any token removed from its text; a transport that raises gives rc 125."""
+        entry = WRITE_CALLS.get(call_name)
+        if entry is None:
+            raise GhError(
+                "E-ITER-REPO-REFUSED",
+                f"{call_name!r} is not one of the closed writes",
+                4,
+            )
+        if "path" in entry:
+            if input_text is None or tmp_dir is None:
+                raise GhError(
+                    "E-ITER-REPO-REFUSED",
+                    "an API write needs its input text and the run's tmp folder",
+                    4,
+                )
+            if self.validate_write(args, tmp_dir, must_exist=False) != call_name:
+                raise GhError(
+                    "E-ITER-REPO-REFUSED",
+                    f"the arguments are not a {call_name} call",
+                    4,
+                )
+            if call_name == "trigger-label":
+                try:
+                    labels = json.loads(input_text).get("labels")
+                except (ValueError, AttributeError):
+                    labels = None
+                if not self.trigger_label or labels != [self.trigger_label]:
+                    raise GhError(
+                        "E-ITER-REPO-REFUSED",
+                        "the label write adds the configured trigger label and nothing else",
+                        4,
+                    )
+            file = Path(args[5])
+            file.write_text(input_text, encoding="utf-8")
+            os.chmod(file, 0o600)
+        if self.validate_write(args, tmp_dir) != call_name:
             raise GhError(
-                "E-ITER-REPO-REFUSED", f"{call!r} is not one of the closed writes", 4
+                "E-ITER-REPO-REFUSED", f"the arguments are not a {call_name} call", 4
             )
-        self.validate_write(args, tmp_dir)
         try:
             res = self.transport.run(list(args))
         except Exception as exc:  # a transport that raises is a failed write: the caller reads the value again
             return Result(125, "", exc.__class__.__name__)
-        return Result(res.rc, res.out, scrub(res.err))
+        return Result(res.rc, scrub(res.out), scrub(res.err))
diff --git a/tests/skills/iteration_plan/test_gh.py b/tests/skills/iteration_plan/test_gh.py
index 9ffdcab39..966fcc034 100644
--- a/tests/skills/iteration_plan/test_gh.py
+++ b/tests/skills/iteration_plan/test_gh.py
@@ -230,6 +230,12 @@ def bound(team_config, fake):
     return g
 
 
+def do(g, call, **kw):
+    """Build the arguments of one closed write and send them through `Gh.write`."""
+    args, text = g.build_write(call, **kw)
+    return g.write(call, args, text, kw.get("tmp_dir"))
+
+
 def write_refused(g, args, tmp_path):
     with pytest.raises(gh.GhError) as ei:
         g.validate_write(args, tmp_path)
@@ -243,16 +249,16 @@ def test_each_write_call_is_accepted_in_exactly_its_one_form(team_config, tmp_pa
     g = bound(team_config, fake)
     url = f"https://github.com/{WEB}/issues/12"
     edit = dict(item_id="PVTI_1", project_id="PVT_sample", field_id="PVTF_1")
-    assert g.write("board-add", url=url).rc == 0
-    assert g.write("item-edit", iteration_id="it1", **edit).rc == 0
-    assert g.write("item-edit", option_id="opt1", **edit).rc == 0
+    assert do(g, "board-add", url=url).rc == 0
+    assert do(g, "item-edit", iteration_id="it1", **edit).rc == 0
+    assert do(g, "item-edit", option_id="opt1", **edit).rc == 0
     body = lambda **kw: dict(repo=WEB, number=12, tmp_dir=tmp_path, **kw)  # noqa: E731
-    assert g.write("assignee-add", body={"assignees": ["lou-sample"]}, **body()).rc == 0
+    assert do(g, "assignee-add", body={"assignees": ["lou-sample"]}, **body()).rc == 0
     assert (
-        g.write("assignee-remove", body={"assignees": ["max-sample"]}, **body()).rc == 0
+        do(g, "assignee-remove", body={"assignees": ["max-sample"]}, **body()).rc == 0
     )
-    assert g.write("trigger-label", body={"labels": [LABEL]}, **body()).rc == 0
-    assert g.write("approved", body={"issue_field_values": []}, **body()).rc == 0
+    assert do(g, "trigger-label", body={"labels": [LABEL]}, **body()).rc == 0
+    assert do(g, "approved", body={"issue_field_values": []}, **body()).rc == 0
     calls = fake.calls
     assert calls[0] == [
         "project",
@@ -388,6 +394,15 @@ def test_an_api_write_is_refused_unless_its_method_path_and_input_file_are_exact
         ["api", "-X", "POST", f"repos/{WEB}/issues/x/labels", "--input", str(f)],
     ):
         write_refused(g, bad, tmp_path)
+    sub = tmp_path / "sub"
+    sub.mkdir()
+    inner = sub / "in.json"
+    inner.write_text("{}")  # a real file, but not directly in the run's tmp folder
+    write_refused(
+        g,
+        ["api", "-X", "POST", f"repos/{WEB}/issues/5/labels", "--input", str(inner)],
+        tmp_path,
+    )
     link = tmp_path / "link.json"
     link.symlink_to(f)
     write_refused(
@@ -422,7 +437,7 @@ def test_the_trigger_label_call_adds_only_the_configured_label(team_config, tmp_
     g = bound(team_config, FakeGh())
     for body in ({"labels": ["other"]}, {"labels": [LABEL, "x"]}, {"labels": []}, {}):
         with pytest.raises(gh.GhError):
-            g.write("trigger-label", repo=WEB, number=5, body=body, tmp_dir=tmp_path)
+            do(g, "trigger-label", repo=WEB, number=5, body=body, tmp_dir=tmp_path)
 
 
 def test_a_write_is_tried_once_and_its_error_text_loses_any_token(
@@ -430,7 +445,8 @@ def test_a_write_is_tried_once_and_its_error_text_loses_any_token(
 ):
     fake = FakeGh()
     fake.on("", fail("denied gho_" + "a" * 30 + " for the caller", rc=1))
-    res = bound(team_config, fake).write(
+    res = do(
+        bound(team_config, fake),
         "assignee-add",
         repo=WEB,
         number=5,
@@ -441,6 +457,37 @@ def test_a_write_is_tried_once_and_its_error_text_loses_any_token(
     assert "gho_" not in res.err and "[token removed]" in res.err
 
 
+def test_write_takes_the_call_name_the_arguments_and_the_input_text(
+    team_config, tmp_path
+):
+    fake = FakeGh()
+    fake.on("", ok("done"))
+    g = bound(team_config, fake)
+    args, text = g.build_write(
+        "assignee-add",
+        repo=WEB,
+        number=5,
+        body={"assignees": ["lou-sample"]},
+        tmp_dir=tmp_path,
+    )
+    assert args[5].startswith(str(tmp_path)) and text == '{"assignees": ["lou-sample"]}'
+    for name, a, t in (
+        ("trigger-label", args, text),  # the arguments are another call
+        ("assignee-add", args, None),  # an API write has its input text
+        ("assignee-add", [*args[:3], f"repos/{WEB}/issues/5/labels", *args[4:]], text),
+        ("not-a-call", args, text),
+    ):
+        with pytest.raises(gh.GhError) as ei:
+            g.write(name, a, t, tmp_path)
+        assert ei.value.code == "E-ITER-REPO-REFUSED"
+    with pytest.raises(gh.GhError):  # no tmp folder given
+        g.write("assignee-add", args, text)
+    assert fake.calls == []
+    assert (
+        g.write("assignee-add", args, text, tmp_path).rc == 0 and len(fake.calls) == 1
+    )
+
+
 def test_the_date_of_an_events_read_comes_from_the_response_header(team_config):
     fake = FakeGh()
     fake.on(
@@ -465,7 +512,7 @@ def test_the_date_of_an_events_read_comes_from_the_response_header(team_config):
 WRITE_TEXT = re.compile(
     r"\b(POST|PATCH|PUT|DELETE)\b|set_approved|addProjectV2|updateProjectV2|createIssue|updateIssue|setIssueField|IssueFieldValue"
 )
-WRITE_FUNCTIONS = {"write", "validate_write"}  # `set_approved` joins them in Task 14
+WRITE_FUNCTIONS = {"write"}  # `set_approved` joins it in Task 14
 
 
 def test_gh_py_holds_write_text_only_in_the_write_functions():
Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py:467 anchor="def write(self, call, *, url=None" chk=y,n,n,y family=write-signature fix=Give Gh.write the signature write(call_name, args, input_text=None, tmp_dir=None): Gh.write has not the signature the task names
F1.2 ac=scope at=tests/skills/iteration_plan/test_gh.py:468 anchor="WRITE_FUNCTIONS = {\"write\", \"validate_write\"}" chk=y,n,n,y family=scan-allowlist fix=Allow write text in Gh.write only (and set_approved after Task 14): the scan allows validate_write too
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
