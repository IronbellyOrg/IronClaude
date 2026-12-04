36b6ddff66ac8042debb86e0c138a3f19508a4b6
Review one task for spec compliance.

Task brief: ## Task 2: Add the watcher settings reader and the issue-side steps (issue read, approval read, assignee, label)

Depends on: Task 1

In `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` add `load_watcher_settings(config_dir, repo)` and the first steps of `prepare()`. Source section 2 decisions 3 (items 2 and 4), 5, 8, 9, section 4.2 steps 2 to 5, section 6.

Settings reader (read only, never raises, a bad or unreadable file is ignored and the built-in values are used): the defaults file `issue-watch-defaults.json` in the config directory (a regular file of at most 64 KiB holding a JSON object; read only `trigger_label`, validated like `src/superclaude/cli/issue_watch/defaults.py:66-76` (at most 50 characters, no comma, no control character, no leading dash), and `projects`, whose values must match `PVT_[A-Za-z0-9_-]{1,64}`); the per-repository configs `issue-watch.d/*.json` in the config directory (at most 50 files of at most 64 KiB each; keep those whose `repo` key equals the repository; read `project_id` and `labels.trigger`). It returns the trigger label (per-repo `labels.trigger`, else the defaults `trigger_label`, else `issue-watch:trigger`), the defaults project id for the repository, the watcher config project id (or none) and whether any watcher config was found (when none, the note line `note: watcher config: not found`).

Issue-side steps: read the issue with `gh issue view <N> --repo <R> --json state,assignees,labels` and the running login with the user read `gh api user --jq .login` (argument lists); a closed issue gives every requested item `not set: ... issue is closed` and no write. Only when `--status` or `--level` was given, read the approval with the call `gh api --method GET repos/<R>/issues/<N> --jq <projection>` whose projection is `{approved: ([.issue_field_values[]? | select(.issue_field_name == "Approved" and .single_select_option.name == "Yes")] | length > 0)}` (the watcher's own match, `src/superclaude/cli/issue_watch/github.py:82-87` and `argv_reread` at `:429-439`); a failed or unparseable read is the state `approval unreadable`. Assignee: running login already assigned is `already`, else `gh issue edit <N> --repo <R> --add-assignee @me`, then read the assignees back. Label: list the repository labels with `gh label list --repo <R> --json name --limit 500` (500 rows or more is `lookup failed`, as `src/superclaude/cli/issue_watch/repo_init.py:100-103`); the trigger label already on the issue is `already`; absent from the repository is `not set: label <name>: label missing in repo` and no create call; otherwise `gh issue edit <N> --repo <R> --add-label "<name>"` (name must match `[A-Za-z0-9 :._/-]{1,50}`), then read the labels back. A refused write is `write denied (<first stderr line>)`; a read-back that differs is `not applied after write`.

Acceptance criteria:
T2.AC1: With a fake runner, a first run on an unassigned, unlabeled, open issue makes exactly one assignee write and one label write and prints `prepared: assignee @<login>` and `prepared: label <name>`; a second run makes zero writes and prints `already:` for both.
T2.AC2: A trigger label missing from the repository prints `not set: label <name>: label missing in repo` and the runner never sees `label create`.
T2.AC3: A repository label list of 500 rows prints `not set: label <name>: lookup failed`.
T2.AC4: A closed issue makes no write and every requested item reads `issue is closed`.
T2.AC5: `--status` or `--level` absent: the runner sees no approval read and no Project read.
T2.AC6: A watcher config naming the repository with `labels.trigger` set makes the helper use that label; an unreadable, oversized or non-object settings file is ignored without an exception.
T2.AC7: Every `gh` argument list the fake sees names only the `--repo` value or `repos/<R>/` for that repository and never contains `{owner}`.
Global constraints: - Scope is the design in `./source.md` (sections 1 to 10). Edit only under `src/superclaude/`, `tests/` and `docs/`. Nothing under `src/superclaude/cli/`, `src/superclaude/hooks/` or `src/superclaude/core/WORKER-CONTRACT.md` changes; the watcher stays read-only and `complete.py` keeps its role (source section 1, section 7).
- Owner decisions already settled (source section 9.3 and 9.4): a missing Project item is reported, never added, so the helper stays at four writes; `--prepare-level full-submit` stays allowed.
- The helper never writes the `Approved` field, never records a grant row or any approval, never creates a label, a Project item, a Project field or a field option, and never prints an issue title, body or comment.
- The live trial of source section 9.1 is not part of this plan: it needs the owner's separate go. Task 16 only writes its procedure into the design doc.
- The helper file must contain no literal text `gh api` or `gh pr` (use argument lists such as `["gh", "api", ...]`), because `tests/skills/test_worker_contract.py` scans every file under the skills folder for those verbs.
- `src/superclaude/commands/issue.md` must not contain the text `src/superclaude/` (pinned by `tests/skills/test_issue_protocol.py::test_st11_no_source_tree_path_in_the_command_file`). The existing Will Not line `Write any issue field other than Complexity.` stays word for word in both `issue.md` and `SKILL.md`.
- Use `uv run` for every Python and pytest command. After the text edits run `make sync-dev` and `make verify-sync`; never stage anything under the synced copies or under `.dev/issues/`.
Start sha: 36b6ddff66ac8042debb86e0c138a3f19508a4b6
Diff against the start snapshot: --- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
@@ -66,6 +66,28 @@
 MAX_WAIT_S = 30
 _CONTROL = re.compile(r"[\x00-\x1f\x7f]")
 
+# The watcher's own values (cli/issue_watch/predicates.py, defaults.py); the drift
+# tests compare them. They are copied here because this script is standard library only.
+APPROVAL_FIELD_NAME = "Approved"
+APPROVAL_FIELD_VALUE = "Yes"
+BUILTIN_TRIGGER_LABEL = "issue-watch:trigger"
+DEFAULTS_FILE = "issue-watch-defaults.json"
+CONFIG_SUBDIR = "issue-watch.d"
+MAX_CONFIG_BYTES = 64 * 1024
+MAX_CONFIG_FILES = 50
+LABEL_LIMIT = 500
+NAME_MAX = 50
+_PROJECT_ID = re.compile(r"PVT_[A-Za-z0-9_-]{1,64}")
+_LOGIN = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}")
+_LABEL_NAME = re.compile(r"[A-Za-z0-9 :._/-]{1,50}")
+
+APPROVAL_JQ = (
+    "{approved: ([.issue_field_values[]? | select(.issue_field_name == "
+    f"{json.dumps(APPROVAL_FIELD_NAME)} and .single_select_option.name == "
+    f"{json.dumps(APPROVAL_FIELD_VALUE)})] | length > 0)}}"
+)
+"""The one read-only approval projection: ``{"approved": true|false}``."""
+
 Runner = Callable[[list[str]], "tuple[int, str, str]"]
 """One ``gh`` call: argument list in, ``(returncode, stdout, stderr)`` out."""
 
@@ -140,6 +162,7 @@
         self.fixes: list[str] = []
         self.project_id: str | None = None
         self.issue_read = False
+        self.approval: str | None = None  # yes | no | unreadable; None when not read
 
     def prepared(self, item: str, subject: str) -> None:
         self.rows[item] = Row(item, "prepared", subject)
@@ -245,12 +268,263 @@
     return None
 
 
+class Settings(NamedTuple):
+    """What the watcher's settings files say about this repository."""
+
+    trigger_label: str
+    defaults_project: str | None  # the defaults file's Project for this repository
+    config_project: str | None  # the generated watcher config's Project, if any
+    config_found: bool  # a watcher config names this repository
+
+
+class Issue(NamedTuple):
+    """The three facts read from the issue; no title, body or comment is read."""
+
+    state: str
+    assignees: tuple[str, ...]
+    labels: tuple[str, ...]
+
+
+def _loads(text: str) -> object | None:
+    """Parse JSON; None for text that is not JSON or is nested too deeply."""
+    try:
+        return json.loads(text)
+    except (ValueError, RecursionError):
+        return None
+
+
+def _read_json_object(path: Path) -> dict | None:
+    """A regular file of at most 64 KiB holding a JSON object, else None; never raises."""
+    try:
+        if not path.is_file() or path.stat().st_size > MAX_CONFIG_BYTES:
+            return None
+        data = _loads(path.read_text(encoding="utf-8"))
+    except (OSError, ValueError):
+        return None
+    return data if isinstance(data, dict) else None
+
+
+def _valid_name(value: object) -> bool:
+    """A short single-line name with no comma, no control character, no leading dash."""
+    return (
+        isinstance(value, str)
+        and 0 < len(value) <= NAME_MAX
+        and not value.startswith("-")
+        and "," not in value
+        and not _CONTROL.search(value)
+    )
+
+
+def load_watcher_settings(config_dir: Path, repo: str) -> Settings:
+    """Read the defaults file and the per-repository watcher configs; never raises.
+
+    A file that is missing, too big, not a regular file or not a JSON object is
+    ignored and the built-in values are used. The trigger label is the per-repository
+    config's ``labels.trigger``, else the defaults file's ``trigger_label``, else the
+    built-in label.
+    """
+    trigger = BUILTIN_TRIGGER_LABEL
+    defaults_project = None
+    defaults = _read_json_object(config_dir / DEFAULTS_FILE)
+    if defaults:
+        if _valid_name(defaults.get("trigger_label")):
+            trigger = defaults["trigger_label"]
+        projects = defaults.get("projects")
+        mapped = projects.get(repo) if isinstance(projects, dict) else None
+        if isinstance(mapped, str) and _PROJECT_ID.fullmatch(mapped):
+            defaults_project = mapped
+    config_project = None
+    found = False
+    try:
+        files = sorted((config_dir / CONFIG_SUBDIR).glob("*.json"))[:MAX_CONFIG_FILES]
+    except OSError:
+        files = []
+    for path in files:
+        data = _read_json_object(path)
+        if not data or data.get("repo") != repo:
+            continue
+        found = True
+        project_id = data.get("project_id")
+        if isinstance(project_id, str) and _PROJECT_ID.fullmatch(project_id):
+            config_project = project_id
+        labels = data.get("labels")
+        if isinstance(labels, dict) and _valid_name(labels.get("trigger")):
+            trigger = labels["trigger"]
+        break
+    return Settings(trigger, defaults_project, config_project, found)
+
+
+def read_issue(ctx: Context) -> Issue | None:
+    """The issue's state, assignee logins and label names, or None when unreadable."""
+    rc, out, _ = ctx.run(
+        ["gh", "issue", "view", str(ctx.issue), "--repo", ctx.repo]
+        + ["--json", "state,assignees,labels"]
+    )
+    if rc != 0:
+        return None
+    data = _loads(out)
+    if not isinstance(data, dict):
+        return None
+    state, assignees, labels = (data.get(k) for k in ("state", "assignees", "labels"))
+    if not (
+        isinstance(state, str)
+        and isinstance(assignees, list)
+        and isinstance(labels, list)
+    ):
+        return None
+    return Issue(
+        state.upper(),
+        tuple(
+            a["login"]
+            for a in assignees
+            if isinstance(a, dict) and isinstance(a.get("login"), str)
+        ),
+        tuple(
+            b["name"]
+            for b in labels
+            if isinstance(b, dict) and isinstance(b.get("name"), str)
+        ),
+    )
+
+
+def read_login(ctx: Context) -> str | None:
+    """The login the ``gh`` token runs as, or None."""
+    rc, out, _ = ctx.run(["gh", "api", "user", "--jq", ".login"])
+    login = out.strip()
+    return login if rc == 0 and _LOGIN.fullmatch(login) else None
+
+
+def read_approval(ctx: Context) -> str:
+    """``yes``, ``no`` or ``unreadable``: the one read of the approval field."""
+    rc, out, _ = ctx.run(
+        ["gh", "api", "--method", "GET", f"repos/{ctx.repo}/issues/{ctx.issue}"]
+        + ["--jq", APPROVAL_JQ]
+    )
+    if rc != 0:
+        return "unreadable"
+    data = _loads(out)
+    approved = data.get("approved") if isinstance(data, dict) else None
+    if not isinstance(approved, bool):
+        return "unreadable"
+    return "yes" if approved else "no"
+
+
+def label_state(ctx: Context, name: str) -> str:
+    """``present``, ``missing`` or ``failed``: reads the repository's labels, never creates."""
+    rc, out, _ = ctx.run(
+        ["gh", "label", "list", "--repo", ctx.repo, "--json", "name"]
+        + ["--limit", str(LABEL_LIMIT)]
+    )
+    if rc != 0:
+        return "failed"
+    rows = _loads(out)
+    if not isinstance(rows, list) or len(rows) >= LABEL_LIMIT:
+        return "failed"  # a full list may hide the label
+    if not all(isinstance(r, dict) and isinstance(r.get("name"), str) for r in rows):
+        return "failed"
+    wanted = name.casefold()
+    return "present" if any(r["name"].casefold() == wanted for r in rows) else "missing"
+
+
+def denied(report: Report, stderr: str) -> str:
+    """The reason for a refused write; adds the scope ``fix:`` line when it applies."""
+    report.fix(scope_fix(stderr))
+    line = first_error_line(stderr)
+    return f"write denied ({line})" if line else "write denied"
+
+
+def mark_closed(ctx: Context, report: Report, label: str) -> None:
+    """A closed issue gets no write: every requested item says so."""
+    subjects = {"assignee": "assignee", "label": _label_subject(label)}
+    if ctx.status:
+        subjects["Status"] = f"Status {ctx.status}"
+    if ctx.level:
+        subjects["Pipeline"] = f"Pipeline {ctx.level}"
+    for item, subject in subjects.items():
+        report.not_set(item, subject, "issue is closed")
+
+
+def _label_subject(name: str) -> str:
+    """Only a name that is safe to print appears in a line."""
+    return f"label {name}" if _LABEL_NAME.fullmatch(name) else "label"
+
+
+def sync_issue_side(
+    ctx: Context, report: Report, issue: Issue, login: str | None, label: str
+) -> None:
+    """Assign the running login and apply the trigger label; read both back once."""
+    subject = _label_subject(label)
+    added_assignee = added_label = False
+    if login is None:
+        report.not_set("assignee", "assignee", "lookup failed")
+    elif login.casefold() in (a.casefold() for a in issue.assignees):
+        report.already("assignee", f"assignee @{login}")
+    else:
+        rc, _, err = ctx.run(
+            ["gh", "issue", "edit", str(ctx.issue), "--repo", ctx.repo]
+            + ["--add-assignee", "@me"]
+        )
+        if rc == 0:
+            added_assignee = True
+        else:
+            report.not_set("assignee", "assignee", denied(report, err))
+    if not _LABEL_NAME.fullmatch(label):
+        report.not_set("label", subject, "label name not allowed")
+    elif label.casefold() in (name.casefold() for name in issue.labels):
+        report.already("label", subject)
+    else:
+        state = label_state(ctx, label)
+        if state == "failed":
+            report.not_set("label", subject, "lookup failed")
+        elif state == "missing":
+            report.not_set("label", subject, "label missing in repo")
+        else:
+            rc, _, err = ctx.run(
+                ["gh", "issue", "edit", str(ctx.issue), "--repo", ctx.repo]
+                + ["--add-label", label]
+            )
+            if rc == 0:
+                added_label = True
+            else:
+                report.not_set("label", subject, denied(report, err))
+    if not (added_assignee or added_label):
+        return
+    after = read_issue(ctx)
+    if added_assignee and login is not None:
+        if after is None:
+            report.not_set("assignee", "assignee", "lookup failed")
+        elif login.casefold() in (a.casefold() for a in after.assignees):
+            report.prepared("assignee", f"assignee @{login}")
+        else:
+            report.not_set("assignee", "assignee", "not applied after write")
+    if added_label:
+        if after is None:
+            report.not_set("label", subject, "lookup failed")
+        elif label.casefold() in (name.casefold() for name in after.labels):
+            report.prepared("label", subject)
+        else:
+            report.not_set("label", subject, "not applied after write")
+
+
 def prepare(ctx: Context, report: Report) -> None:
-    """Run the setup steps of the design (read, assign, label, Project) in order.
+    """Read the issue, then assign and label it (steps 2 to 5 of the design).
 
-    Added by the following tasks of the plan; until a step reads the issue the
-    report stays ``failed`` and nothing has been written.
+    ``report.issue_read`` stays False when the issue cannot be read, and nothing is
+    written then. A closed issue is read but gets no write. The approval is read only
+    when a Status or Pipeline was requested.
     """
+    settings = load_watcher_settings(ctx.config_dir, ctx.repo)
+    issue = read_issue(ctx)
+    if issue is None:
+        return
+    report.issue_read = True
+    if issue.state != "OPEN":
+        mark_closed(ctx, report, settings.trigger_label)
+        return
+    login = read_login(ctx)
+    if ctx.status or ctx.level:
+        report.approval = read_approval(ctx)
+    sync_issue_side(ctx, report, issue, login, settings.trigger_label)
 
 
 def write_out(path: str, report: Report, repo: str, issue: int) -> None:

Delta diff from the previous reviewed tree (empty on the first review): --- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
@@ -285,14 +285,20 @@
     labels: tuple[str, ...]
 
 
+def _loads(text: str) -> object | None:
+    """Parse JSON; None for text that is not JSON or is nested too deeply."""
+    try:
+        return json.loads(text)
+    except (ValueError, RecursionError):
+        return None
+
+
 def _read_json_object(path: Path) -> dict | None:
     """A regular file of at most 64 KiB holding a JSON object, else None; never raises."""
     try:
-        if path.is_symlink() or not path.is_file():
-            return None
-        if path.stat().st_size > MAX_CONFIG_BYTES:
+        if not path.is_file() or path.stat().st_size > MAX_CONFIG_BYTES:
             return None
-        data = json.loads(path.read_text(encoding="utf-8"))
+        data = _loads(path.read_text(encoding="utf-8"))
     except (OSError, ValueError):
         return None
     return data if isinstance(data, dict) else None
@@ -356,10 +362,7 @@
     )
     if rc != 0:
         return None
-    try:
-        data = json.loads(out)
-    except ValueError:
-        return None
+    data = _loads(out)
     if not isinstance(data, dict):
         return None
     state, assignees, labels = (data.get(k) for k in ("state", "assignees", "labels"))
@@ -399,10 +402,7 @@
     )
     if rc != 0:
         return "unreadable"
-    try:
-        data = json.loads(out)
-    except ValueError:
-        return "unreadable"
+    data = _loads(out)
     approved = data.get("approved") if isinstance(data, dict) else None
     if not isinstance(approved, bool):
         return "unreadable"
@@ -417,10 +417,7 @@
     )
     if rc != 0:
         return "failed"
-    try:
-        rows = json.loads(out)
-    except ValueError:
-        return "failed"
+    rows = _loads(out)
     if not isinstance(rows, list) or len(rows) >= LABEL_LIMIT:
         return "failed"  # a full list may hide the label
     if not all(isinstance(r, dict) and isinstance(r.get("name"), str) for r in rows):

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T2.AC6 at=src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:296 anchor="an unreadable, oversized or non-object settings file is ignored without an exception" chk=y,n,n,n family=settings-reader-recursion fix=catch RecursionError alongside OSError and ValueError, as the watcher does at src/superclaude/cli/issue_watch/defaults.py:136, and test a deeply nested 64 KiB file first=A1 origin=new: _read_json_object catches only OSError and ValueError, so a file of tens of thousands of "[" makes json.loads raise RecursionError and the helper crashes instead of using the built-in values.
Saved-probe re-check hit locations (may be empty): 123:        except subprocess.TimeoutExpired:
125:        except OSError as exc:
291:        return json.loads(text)
292:    except (ValueError, RecursionError):
302:    except (OSError, ValueError):
340:    except OSError:
545:    except SystemExit as exc:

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
