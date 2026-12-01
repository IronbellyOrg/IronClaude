c079273fff3c9d5be88199c1d7e171b6c74e1417
Review one task for spec compliance.

Task brief: ## Task 7: Build the transcript adapter

Depends on: Task 3

Create `.dev/estimation/tools/adapters.py`, `.dev/estimation/tools/transcripts.py` and `.dev/estimation/tools/test_transcripts.py`. `adapters.py` defines one interval record (`source`, `issue_key`, `start`, `end`, `session_id`, `agent_kind`; each record also carries `prev_type` and `next_type`, the `type` values of its two end events, and the session identifier of both ends, `prev_session_id` and `next_session_id` (R2-2)) and a registry of adapters, so a stub adapter added in a test is aggregated without any change to the aggregation code. `transcripts.py` scans `~/.claude/projects/*/*.jsonl` and the subagent transcripts one level deeper, `~/.claude/projects/*/*/subagents/*.jsonl`, reads only each line's `timestamp`, `sessionId`, `cwd`, `gitBranch` and `type` keys (never message content), and emits intervals between consecutive events; subagent intervals carry `agent_kind: subagent` and count towards summed agent-hours. It attributes a session to an issue when a path component of `cwd` equals `issue-<N>` or starts with `issue-<N>-` (so a worded worktree folder such as `issue-834-clean` and a session started in a subfolder of the worktree count; `issue-72` does not match `issue-721`) (C-006) or `gitBranch` ends in `issue-<N>` or contains `issue-<N>-`, and derives the repository from the worktree folder name (the component before `issue-<N>`, for example `IronClaude` in `.../worktrees/IronClaude/issue-721`) or, when `cwd` is absent, from the transcript project folder name; the repository name is mapped to `<owner>/<repo>` through the in-scope list of Task 3, and a name that maps to zero or to two repositories is recorded as `ambiguous` and not attributed. The two existing parsers `.dev/tasks/done/TASK-WF-writeTheP0LivePl-20261103-215902/artifacts/lc1-session-analysis-hb.py` and `session-hbcover.py` are read as models and are not modified. The scan runs once and writes one interval file, `.dev/estimation/local/pending/transcript-intervals.jsonl`; Task 8 reads only that file, and its hash is one of the snapshot sources. Output goes under `.dev/estimation/local/` only, because transcripts are private to the host.

Acceptance criteria:
- T7.AC1: Tests with synthetic JSONL lines show: attribution by `cwd` component, by branch, and non-attribution of an unrelated session; a session started in a subfolder of the worktree is attributed; a worktree folder `issue-834-clean` is attributed to issue 834; `issue-72` is not attributed to issue 721 (C-006); two repositories that share an issue number are kept apart by the derived repository; an ambiguous repository name is not attributed; a subagent transcript is read and marked `agent_kind: subagent`; a line without a timestamp is skipped; a stub adapter is aggregated unchanged; a fixture of an assistant event followed after 20 minutes by a user event gives an interval with `prev_type: assistant`, `next_type: user` (R2-2).
- T7.AC2: A grep of the stored output finds no message text: a fixture transcript containing a marker sentence in a message body leaves that sentence out of every output file.
- T7.AC3: A first run prints the coverage figures that answer the open questions of the source: the oldest transcript timestamp found, the number of transcript files and of subagent files, the number of issues with at least one attributed session, and the number of attributed sessions per repository, and writes them to `.dev/estimation/local/pending/transcript-coverage.json`.
Global constraints: ## Constraints

- This plan covers phase P0 only (section 1 and build steps 1 to 3 of ./source.md). Phases P1, P2 and P3 (build steps 4 to 9: the lookup script, filter, estimate agent, guard hook, Wave 4 and Wave 5 edits, the switch commit, adoption, and the promotion of the P0 tools into `src/superclaude/cli/estimate/`) are deferred on purpose, not dropped. The source (section 1, requirement FR-66) forbids any change under `src/` before Clay approves the snapshot and the proposal, and `/sc:implement` cannot wait for an approval. After Clay approves, a second `/sc:workflow` run on ./source.md, with the approval recorded and with the owner revision of 29 Nov 2026 (the last Constraint below) as additional input, plans P1 to P3 (Q-1).
- Every file this plan creates lands under `.dev/estimation/` (tools, tests, policy, registry draft, pre-registration draft, dataset, evidence) or under this package's `./artifacts/`. The only other paths that may change are written by the review tooling, not by a task: `.dev/reflect/` and `docs/memory/reflect/`. No file under `src/`, `tests/`, `plugins/`, `docs/` (except `docs/memory/reflect/`) or `.claude/` changes.
- Tools are stdlib-only Python 3.10 run with `uv run python <script>`. Tests live beside the tools under `.dev/estimation/tools/` and run with `uv run pytest .dev/estimation/tools -q` (the project's `testpaths` is `tests`, so `make test` does not collect them). Step 1 of section 8 of ./source.md names `tests/estimate/`; this plan departs from it for the reason just given, and Task 14 lists the departure as a decision for Clay.
- GitHub access is read-only. Every `gh` call names its repository explicitly (`--repo <owner>/<repo>` or a `repos/<owner>/<repo>/...` path), with two exceptions: `gh repo list IronbellyOrg`, which names the owner, and `gh api graphql`, whose query text names the owner and the repository. Every `gh api repos/...` call carries `--method GET`. No GraphQL text contains `mutation`. No write, no comment, no label, no issue-field change. Only `IronbellyOrg` repositories are queried; no repository of `SuperClaude-Org` is touched.
- Private data stays local. `gh` lists `IronbellyOrg/IronClaude` as PUBLIC while the project instructions call it a private fork; the plan trusts `gh` and treats any repository that is not PUBLIC as private. Per-record data, raw JSON and transcript-derived figures of a non-public repository are written only under `.dev/estimation/local/`, which an added `.dev/estimation/.gitignore` excludes; committed outputs for such repositories hold counts and distributions only.
- No transcript body, prompt text, tool output or credential is read into any stored file; only timestamps, session identifiers, `cwd`, `gitBranch` and `type` values are used (requirement FR-71) (Q-4).
- Effort is active working time, never wall-clock time; wall-clock figures are reported only as labelled upper bounds. A projection is working time plus an allowance for overhead (human reply wait, interruptions, downtime); the overhead is measured separately and never folded into the active-time figures, and the allowance is Clay's owner value (R2-2).
- No value that Clay owns (idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound (A-4), standard allowance (A-5)) is chosen. Each is stored in `policy.json` as an object that holds its illustration value next to `"owner_value": true`, and is reported at the illustration value or at several values, labelled as illustration; the acceptance margin, the confusion cap, the minimum evaluable coverage (owner decision O-9) and the standard allowance (A-5) have no illustration chosen here: each is stored with `"owner_value": true`, `illustration: null` and a `reason` ("no source proposes a value") (C-005); the standard allowance also holds an `illustration_rule` (its one `reason` is the one just named) (Q-5), and its illustration is computed by Task 10 from the measured data and shown in the proposal, not chosen here (R2-2). No acceptance line of any task fixes such a value.
- Every stored file ends with exactly one newline and has no trailing spaces, and every stored page is under 1000 KB, so the repository's pre-commit hooks leave it unchanged after its hash is written.
- No live Jev call and no external model service is used in any step.
- The pull request goes to the fork only through `/sc:pr-submit --monitor 3`; nothing is merged; nothing under `.claude/` or `.dev/issues/` is staged.
- Owner revision of 29 Nov 2026 (Clay): R2-1, the evidence and the proposal show how projected time varies by complexity (per-class figures, and the decision on how the claim estimate scales with complexity, added decision A-6, a proposal decision); R2-2, the evidence phase measures from session timestamps only separate overhead components (time waiting for a human reply, interruptions, downtime between sessions), reported per class with sample sizes, and the proposal states a standard allowance for them, Clay's owner value with an illustration (added decision A-5; the interruption bound is added decision A-4), so that a projection is working time plus that allowance. The spec snapshot ./source.md does not contain this revision; this bullet and Tasks 7, 8, 10, 12, 13 and 14 are its record (Q-1).
Start sha: c079273fff3c9d5be88199c1d7e171b6c74e1417
Diff against the start snapshot: diff --git a/.dev/estimation/tools/adapters.py b/.dev/estimation/tools/adapters.py
new file mode 100644
index 000000000..9e3523e89
--- /dev/null
+++ b/.dev/estimation/tools/adapters.py
@@ -0,0 +1,65 @@
+"""Interval records and a registry of time-source adapters.
+
+Every adapter turns one kind of source (session transcripts today; Orca worker records, watcher audit records
+later) into the same interval record, so the aggregation code never changes when a source is added:
+
+    interval = {source, issue_key, start, end, session_id, agent_kind,
+                prev_type, next_type, prev_session_id, next_session_id}
+
+``issue_key`` is ``<owner>/<repo>#<number>`` in lower case, the same as a dataset ``record_key``. ``start`` and
+``end`` are the ISO timestamps of the two events that bound the interval; ``prev_type`` and ``next_type`` are the
+``type`` values of those two events and ``prev_session_id`` / ``next_session_id`` their session identifiers.
+"""
+from __future__ import annotations
+
+from datetime import datetime
+
+FIELDS = ("source", "issue_key", "start", "end", "session_id", "agent_kind",
+          "prev_type", "next_type", "prev_session_id", "next_session_id")
+
+ADAPTERS = {}  # name -> callable(context) returning a list of interval dicts
+
+
+class AdapterError(Exception):
+    """An adapter returned a malformed interval."""
+
+
+def register(name, fn):
+    """Add an adapter; a later call with the same name replaces it."""
+    ADAPTERS[name] = fn
+    return fn
+
+
+def unregister(name):
+    ADAPTERS.pop(name, None)
+
+
+def seconds(text):
+    return datetime.fromisoformat(text.replace("Z", "+00:00")).timestamp()
+
+
+def make_interval(source, issue_key, start, end, session_id, agent_kind, prev_type, next_type,
+                  prev_session_id=None, next_session_id=None):
+    return {"source": source, "issue_key": issue_key, "start": start, "end": end, "session_id": session_id,
+            "agent_kind": agent_kind, "prev_type": prev_type, "next_type": next_type,
+            "prev_session_id": prev_session_id if prev_session_id is not None else session_id,
+            "next_session_id": next_session_id if next_session_id is not None else session_id}
+
+
+def check(interval):
+    missing = [f for f in FIELDS if f not in interval]
+    if missing:
+        raise AdapterError(f"interval lacks {missing}: {interval!r}")
+    if seconds(interval["end"]) < seconds(interval["start"]):
+        raise AdapterError(f"interval ends before it starts: {interval!r}")
+    return interval
+
+
+def collect(context, names=None):
+    """Run every registered adapter (or the named ones) and return all intervals, sorted and checked."""
+    out = []
+    for name in (names if names is not None else sorted(ADAPTERS)):
+        out.extend(check(i) for i in ADAPTERS[name](context))
+    out.sort(key=lambda i: (i["issue_key"], seconds(i["start"]), seconds(i["end"]), i["source"],
+                            str(i["session_id"]), i["agent_kind"]))
+    return out
diff --git a/.dev/estimation/tools/transcripts.py b/.dev/estimation/tools/transcripts.py
new file mode 100644
index 000000000..ed11c96f1
--- /dev/null
+++ b/.dev/estimation/tools/transcripts.py
@@ -0,0 +1,171 @@
+"""Read session transcripts for timestamps only and turn them into per-issue intervals.
+
+Run from the repository root: ``uv run python .dev/estimation/tools/transcripts.py``.
+
+Privacy: a transcript line is parsed, but only its ``timestamp``, ``sessionId``, ``cwd``, ``gitBranch`` and ``type``
+values are ever kept. No message text is stored or written. Output goes under ``.dev/estimation/local/`` only,
+because transcripts are private to this host.
+
+Events: the intervals run between consecutive *conversation* events, lines of type ``user`` or ``assistant``. Other
+line types (system turn markers, attachments, queue records, mode records) are bookkeeping written around the
+conversation; counting them would put a ``system`` line between almost every assistant line and the user line that
+answers it and hide every human reply wait (long gaps in the data: 1339 ``system``-to-``user`` and 229
+``assistant``-to-``user`` out of 4421 over 15 minutes).
+
+Attribution: a line belongs to issue N of repository R when a component of its ``cwd`` equals ``issue-<N>`` or
+starts with ``issue-<N>-`` (R is the component before it), else when its ``gitBranch`` ends in ``issue-<N>`` or
+contains ``issue-<N>-`` (R comes from the transcript folder name). A line without ``cwd`` and ``gitBranch`` keeps the
+attribution of the line before it. The repository name must match exactly one in-scope repository; zero or two
+matches are recorded as ``ambiguous`` and not attributed. An interval is kept only when both of its ends carry the
+same attribution.
+"""
+from __future__ import annotations
+
+import json
+import re
+import sys
+from pathlib import Path
+
+try:
+    from tools import adapters, build_dataset, visibility
+except ImportError:  # run as a script
+    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+    from tools import adapters, build_dataset, visibility
+
+CONVERSATION_TYPES = ("user", "assistant")
+_CWD_ISSUE = re.compile(r"^issue-(\d+)(?:-.*)?$")
+_BRANCH_ISSUE = re.compile(r"(?:^|[/_-])issue-(\d+)(?:-|$)")
+PROJECTS = Path.home() / ".claude" / "projects"
+
+
+def match_repo(name, repos):
+    """The full ``owner/repo`` whose repository part equals ``name`` exactly, or None for zero or several."""
+    hits = sorted({r for r in repos if r.split("/", 1)[1] == name})
+    return hits[0] if len(hits) == 1 else None
+
+
+def repo_from_folder(folder_name, repos):
+    """Repository named in a transcript folder (the project path with '/' turned into '-'), or None."""
+    names = sorted({r.split("/", 1)[1] for r in repos})
+    found = {n for n in names if re.search(rf"-{re.escape(n)}(?:-|$)", folder_name)}
+    return match_repo(next(iter(found)), repos) if len(found) == 1 else None
+
+
+def attribute(cwd, branch, folder_name, repos):
+    """Return (issue_key or None, ambiguous repository name or None) for one line's cwd and branch."""
+    number = repo_name = None
+    if cwd:
+        parts = [p for p in cwd.split("/") if p]
+        for i, part in enumerate(parts):
+            m = _CWD_ISSUE.match(part)
+            if m:
+                number, repo_name = int(m.group(1)), (parts[i - 1] if i > 0 else None)
+                break
+    if number is None and branch:
+        m = _BRANCH_ISSUE.search(branch)
+        if m:
+            number = int(m.group(1))
+    if number is None:
+        return None, None
+    repo = match_repo(repo_name, repos) if repo_name else None
+    if repo is None and repo_name is None:
+        repo = repo_from_folder(folder_name, repos)
+    if repo is None:
+        return None, repo_name or folder_name
+    return f"{repo}#{number}".lower(), None
+
+
+def read_events(path):
+    """Yield (timestamp, session_id, cwd, branch, type) for each line that has a timestamp; nothing else is kept."""
+    with open(path, encoding="utf-8", errors="replace") as fh:
+        for line in fh:
+            if '"timestamp"' not in line:
+                continue
+            try:
+                row = json.loads(line)
+            except ValueError:
+                continue
+            if not isinstance(row, dict) or not isinstance(row.get("timestamp"), str):
+                continue
+            yield (row["timestamp"], row.get("sessionId"), row.get("cwd"), row.get("gitBranch"), row.get("type"))
+
+
+def transcript_files(projects):
+    """(path, agent_kind, folder name) for each main and each subagent transcript.
+
+    Names that start with a dot are skipped, as a shell glob does: macOS AppleDouble files (``._x.jsonl``) are
+    not transcripts and must not be counted.
+    """
+    projects = Path(projects)
+    for p in sorted(projects.glob("*/*.jsonl")):
+        if not p.name.startswith("."):
+            yield p, "main", p.parent.name
+    for p in sorted(projects.glob("*/*/subagents/*.jsonl")):
+        if not p.name.startswith("."):
+            yield p, "subagent", p.parent.parent.parent.name
+
+
+def scan(projects, repos):
+    """Return (intervals, coverage) for every transcript under ``projects``."""
+    intervals, ambiguous = [], set()
+    oldest, files, sub_files = None, 0, 0
+    sessions = {}  # issue_key -> set of session ids
+    for path, kind, folder in transcript_files(projects):
+        files += 1
+        sub_files += kind == "subagent"
+        cur_cwd = cur_branch = None
+        prev = None  # (timestamp, session, type, issue_key)
+        for ts, session, cwd, branch, typ in read_events(path):
+            if oldest is None or adapters.seconds(ts) < adapters.seconds(oldest):
+                oldest = ts
+            if cwd or branch:
+                cur_cwd, cur_branch = cwd or cur_cwd, branch or cur_branch
+            if typ not in CONVERSATION_TYPES:
+                continue
+            key, amb = attribute(cur_cwd, cur_branch, folder, repos)
+            if amb:
+                ambiguous.add(amb)
+            if prev is not None and key is not None and prev[3] == key and adapters.seconds(ts) > adapters.seconds(prev[0]):
+                intervals.append(adapters.make_interval("transcript", key, prev[0], ts, session, kind, prev[2], typ,
+                                                        prev[1], session))
+            if key is not None:
+                sessions.setdefault(key, set()).add(session)
+            prev = (ts, session, typ, key)
+    per_repo = {}
+    for key, ids in sessions.items():
+        repo = key.split("#")[0]
+        per_repo[repo] = per_repo.get(repo, 0) + len(ids)
+    coverage = {"oldest_transcript_timestamp": oldest, "transcript_files": files - sub_files,
+                "subagent_files": sub_files, "issues_with_attributed_sessions": len(sessions),
+                "attributed_sessions_per_repository": dict(sorted(per_repo.items())),
+                "ambiguous_repository_names": sorted(ambiguous), "intervals": len(intervals)}
+    return intervals, coverage
+
+
+def adapter(context):
+    """Registry entry: ``context`` carries ``projects`` and ``repos``."""
+    return scan(context["projects"], context["repos"])[0]
+
+
+adapters.register("transcript", adapter)
+
+
+def run(root=visibility.ROOT, projects=PROJECTS, survey_path=None):
+    """Scan the transcripts for the in-scope repositories and write the interval and coverage files."""
+    root = Path(root)
+    survey_path = Path(survey_path or root / "dataset" / "pending" / "survey.json")
+    repos = json.loads(survey_path.read_text(encoding="utf-8"))["in_scope"]
+    intervals, coverage = scan(projects, repos)
+    intervals.sort(key=lambda i: (i["issue_key"], adapters.seconds(i["start"]), adapters.seconds(i["end"]),
+                                  str(i["session_id"]), i["agent_kind"]))
+    pending = visibility.pending_root(visibility.NON_PUBLIC, root)
+    visibility.write_record(visibility.NON_PUBLIC, pending / "transcript-intervals.jsonl",
+                            build_dataset.jsonl(intervals, adapters.FIELDS), root)
+    visibility.write_record(visibility.NON_PUBLIC, pending / "transcript-coverage.json",
+                            json.dumps(coverage, indent=2, sort_keys=True) + "\n", root)
+    return coverage
+
+
+if __name__ == "__main__":
+    for key, value in run().items():
+        print(f"{key}: {value}")
diff --git a/.dev/estimation/tools/test_transcripts.py b/.dev/estimation/tools/test_transcripts.py
new file mode 100644
index 000000000..7ebf96d49
--- /dev/null
+++ b/.dev/estimation/tools/test_transcripts.py
@@ -0,0 +1,212 @@
+import json
+from pathlib import Path
+
+import pytest
+
+from tools import adapters, transcripts
+
+REPOS = ["IronbellyOrg/IronClaude", "<non-public repository>", "<non-public repository>"]
+MARKER = "SECRET-MESSAGE-SENTENCE-XYZ"
+WT = "/home/coder/workspaces/worktrees"
+
+
+def line(ts, typ="user", cwd=None, branch=None, session="s1", **extra):
+    row = {"timestamp": ts, "type": typ, "sessionId": session, "message": {"content": MARKER}}
+    if cwd:
+        row["cwd"] = cwd
+    if branch:
+        row["gitBranch"] = branch
+    row.update(extra)
+    return json.dumps(row)
+
+
+def write(projects, folder, name, lines, sub=None):
+    base = Path(projects) / folder
+    if sub:
+        base = base / sub / "subagents"
+    base.mkdir(parents=True, exist_ok=True)
+    path = base / name
+    path.write_text("\n".join(lines) + "\n")
+    return path
+
+
+def two_events(cwd, branch=None, folder="-home-coder-workspaces-worktrees-IronClaude-issue-721", **kw):
+    return [line("2026-01-01T10:00:00Z", "user", cwd, branch, **kw), line("2026-01-01T10:05:00Z", "assistant", None, None, **kw)]
+
+
+def keys(projects, repos=REPOS):
+    intervals, coverage = transcripts.scan(projects, repos)
+    return sorted({i["issue_key"] for i in intervals}), intervals, coverage
+
+
+def test_attribution_by_a_cwd_component(tmp_path):
+    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721"))
+    assert keys(tmp_path)[0] == ["ironbellyorg/ironclaude#721"]
+
+
+def test_attribution_by_branch_with_the_repository_from_the_folder_name(tmp_path):
+    write(tmp_path, "-home-coder-workspaces-IronClaude", "a.jsonl",
+          two_events("/home/coder/workspaces/IronClaude", branch="clayphi/issue-721-estimate"))
+    assert keys(tmp_path)[0] == ["ironbellyorg/ironclaude#721"]
+
+
+def test_an_unrelated_session_is_not_attributed(tmp_path):
+    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/other-folder", branch="main"))
+    found, intervals, coverage = keys(tmp_path)
+    assert found == [] and intervals == [] and coverage["issues_with_attributed_sessions"] == 0
+
+
+def test_a_session_started_in_a_subfolder_of_the_worktree_is_attributed(tmp_path):
+    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721/.dev/estimation/tools"))
+    assert keys(tmp_path)[0] == ["ironbellyorg/ironclaude#721"]
+
+
+def test_a_worded_worktree_folder_is_attributed_to_its_issue(tmp_path):
+    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/<non-public repository>/issue-834-clean"))
+    assert keys(tmp_path)[0] == ["<non-public repository>#834"]
+
+
+def test_issue_72_is_not_issue_721(tmp_path):
+    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-72"))
+    found = keys(tmp_path)[0]
+    assert found == ["ironbellyorg/ironclaude#72"] and "ironbellyorg/ironclaude#721" not in found
+    write(tmp_path, "-q", "b.jsonl", two_events(f"{WT}/IronClaude/issue-721x"))  # no separator after the number: not issue-721-
+    assert "ironbellyorg/ironclaude#721" not in keys(tmp_path)[0]
+
+
+def test_two_repositories_that_share_an_issue_number_are_kept_apart(tmp_path):
+    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-5"))
+    write(tmp_path, "-q", "b.jsonl", two_events(f"{WT}/<non-public repository>/issue-5"))
+    assert keys(tmp_path)[0] == ["<non-public repository>#5", "ironbellyorg/ironclaude#5"]
+
+
+def test_an_ambiguous_repository_name_is_not_attributed_and_is_recorded(tmp_path):
+    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/GFxAI/issue-9"))  # in no in-scope repository
+    found, _, coverage = keys(tmp_path)
+    assert found == [] and coverage["ambiguous_repository_names"] == ["GFxAI"]
+    twin = REPOS + ["Other/IronClaude"]  # the same repository name in two owners: two matches
+    found, _, coverage = keys(tmp_path, repos=twin)
+    write(tmp_path, "-q", "b.jsonl", two_events(f"{WT}/IronClaude/issue-9"))
+    found, _, coverage = keys(tmp_path, repos=twin)
+    assert found == [] and "IronClaude" in coverage["ambiguous_repository_names"]
+
+
+def test_a_subagent_transcript_is_read_and_marked(tmp_path):
+    write(tmp_path, "-p", "agent-1.jsonl", two_events(f"{WT}/IronClaude/issue-721", session="s9"), sub="s9")
+    _, intervals, coverage = keys(tmp_path)
+    assert [i["agent_kind"] for i in intervals] == ["subagent"] and coverage["subagent_files"] == 1
+    assert coverage["transcript_files"] == 0
+
+
+def test_dot_files_are_not_transcripts_and_are_not_counted(tmp_path):  # macOS AppleDouble files: ._x.jsonl
+    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721"))
+    write(tmp_path, "-p", "._a.jsonl", ["\x00\x05\x16\x07 not a transcript"])
+    write(tmp_path, "-p", "._agent-1.jsonl", ["junk"], sub="s1")
+    _, intervals, coverage = keys(tmp_path)
+    assert coverage["transcript_files"] == 1 and coverage["subagent_files"] == 0 and len(intervals) == 1
+
+
+def test_a_line_without_a_timestamp_or_not_json_is_skipped(tmp_path):
+    rows = [json.dumps({"type": "user", "cwd": f"{WT}/IronClaude/issue-721"}), "not json", "[1, 2]",
+            *two_events(f"{WT}/IronClaude/issue-721")]
+    write(tmp_path, "-p", "a.jsonl", rows)
+    _, intervals, _ = keys(tmp_path)
+    assert len(intervals) == 1
+
+
+def test_a_twenty_minute_wait_keeps_the_types_and_sessions_of_its_two_ends(tmp_path):
+    rows = [line("2026-01-01T10:00:00Z", "assistant", f"{WT}/IronClaude/issue-721"),
+            line("2026-01-01T10:00:01Z", "system"),             # bookkeeping line: not an event
+            line("2026-01-01T10:20:00Z", "user")]
+    write(tmp_path, "-p", "a.jsonl", rows)
+    (i,) = keys(tmp_path)[1]
+    assert (i["prev_type"], i["next_type"]) == ("assistant", "user")
+    assert (i["start"], i["end"]) == ("2026-01-01T10:00:00Z", "2026-01-01T10:20:00Z")
+    assert i["prev_session_id"] == i["next_session_id"] == i["session_id"] == "s1"
+    assert set(i) == set(adapters.FIELDS) and i["source"] == "transcript"
+
+
+def test_a_line_without_cwd_keeps_the_attribution_of_the_line_before(tmp_path):
+    rows = [line("2026-01-01T10:00:00Z", "user", f"{WT}/IronClaude/issue-721"),
+            line("2026-01-01T10:01:00Z", "assistant"), line("2026-01-01T10:02:00Z", "user")]
+    write(tmp_path, "-p", "a.jsonl", rows)
+    assert len(keys(tmp_path)[1]) == 2
+
+
+def test_an_interval_across_a_change_of_issue_is_dropped(tmp_path):
+    rows = [line("2026-01-01T10:00:00Z", "user", f"{WT}/IronClaude/issue-721"),
+            line("2026-01-01T10:10:00Z", "assistant", f"{WT}/IronClaude/issue-5"),
+            line("2026-01-01T10:11:00Z", "user")]
+    write(tmp_path, "-p", "a.jsonl", rows)
+    _, intervals, _ = keys(tmp_path)
+    assert [(i["issue_key"], i["start"]) for i in intervals] == [("ironbellyorg/ironclaude#5", "2026-01-01T10:10:00Z")]
+
+
+def test_a_stub_adapter_is_aggregated_without_changing_the_aggregation(tmp_path):
+    def stub(context):
+        return [adapters.make_interval("stub", "ironbellyorg/ironclaude#1", "2026-01-01T00:00:00Z",
+                                       "2026-01-01T00:10:00Z", "w1", "worker", "dispatch", "worker_done")]
+    adapters.register("stub", stub)
+    try:
+        write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721"))
+        out = adapters.collect({"projects": tmp_path, "repos": REPOS})
+        assert {i["source"] for i in out} == {"transcript", "stub"}
+        assert out[0]["issue_key"] == "ironbellyorg/ironclaude#1"
+        assert adapters.collect({}, names=["stub"])[0]["agent_kind"] == "worker"
+    finally:
+        adapters.unregister("stub")
+    assert "stub" not in adapters.ADAPTERS
+
+
+def test_a_malformed_interval_is_refused():
+    with pytest.raises(adapters.AdapterError):
+        adapters.check({"source": "x"})
+    with pytest.raises(adapters.AdapterError):
+        adapters.check(adapters.make_interval("x", "k", "2026-01-01T01:00:00Z", "2026-01-01T00:00:00Z", "s", "main", "a", "b"))
+
+
+def test_no_message_text_reaches_any_output_file(tmp_path):
+    projects = tmp_path / "projects"
+    write(projects, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721"))
+    root = tmp_path / "estimation"
+    (root / "dataset" / "pending").mkdir(parents=True)
+    (root / "dataset" / "pending" / "survey.json").write_text(json.dumps({"in_scope": REPOS}))
+    coverage = transcripts.run(root=root, projects=projects)
+    outputs = [p for p in root.rglob("*") if p.is_file()]
+    assert {p.name for p in outputs} == {"survey.json", "transcript-intervals.jsonl", "transcript-coverage.json"}
+    assert all(MARKER not in p.read_text() for p in outputs)
+    assert all("local" in p.parts for p in outputs if p.name.startswith("transcript"))
+    assert coverage["intervals"] == 1
+
+
+def test_the_first_run_prints_the_coverage_figures_and_writes_them_under_local(tmp_path):
+    projects = tmp_path / "projects"
+    write(projects, "-p", "a.jsonl", [line("2025-12-01T09:00:00Z", "user", f"{WT}/IronClaude/issue-721"),
+                                       line("2025-12-01T09:10:00Z", "assistant")], sub=None)
+    write(projects, "-p", "b.jsonl", two_events(f"{WT}/<non-public repository>/issue-5", session="s2"))
+    write(projects, "-p", "agent-1.jsonl", two_events(f"{WT}/<non-public repository>/issue-5", session="s2"), sub="s2")
+    root = tmp_path / "estimation"
+    (root / "dataset" / "pending").mkdir(parents=True)
+    (root / "dataset" / "pending" / "survey.json").write_text(json.dumps({"in_scope": REPOS}))
+    transcripts.run(root=root, projects=projects)
+    stored = json.loads((root / "local" / "pending" / "transcript-coverage.json").read_text())
+    assert stored["oldest_transcript_timestamp"] == "2025-12-01T09:00:00Z"
+    assert (stored["transcript_files"], stored["subagent_files"]) == (2, 1)
+    assert stored["issues_with_attributed_sessions"] == 2
+    assert stored["attributed_sessions_per_repository"] == {"<non-public repository>": 1, "ironbellyorg/ironclaude": 1}
+    data = (root / "local" / "pending" / "transcript-intervals.jsonl").read_bytes()
+    assert data.endswith(b"\n") and not data.endswith(b"\n\n")
+    assert all(not ln.endswith((b" ", b"\t")) for ln in data.split(b"\n"))
+
+
+def test_the_scan_is_deterministic(tmp_path):
+    projects = tmp_path / "projects"
+    for i in range(3):
+        write(projects, f"-p{i}", "a.jsonl", two_events(f"{WT}/IronClaude/issue-{700 + i}", session=f"s{i}"))
+    root = tmp_path / "estimation"
+    (root / "dataset" / "pending").mkdir(parents=True)
+    (root / "dataset" / "pending" / "survey.json").write_text(json.dumps({"in_scope": REPOS}))
+    transcripts.run(root=root, projects=projects)
+    first = (root / "local/pending/transcript-intervals.jsonl").read_bytes()
+    transcripts.run(root=root, projects=projects)
+    assert (root / "local/pending/transcript-intervals.jsonl").read_bytes() == first
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-test.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-test.log
new file mode 100644
index 000000000..92cfd69c0
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-test.log
@@ -0,0 +1,19 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-721
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 154 items
+
+.dev/estimation/tools/test_acquire.py ......................             [ 14%]
+.dev/estimation/tools/test_build_dataset.py ..............               [ 23%]
+.dev/estimation/tools/test_gh_calls.py ..........................        [ 40%]
+.dev/estimation/tools/test_records.py .................................. [ 62%]
+..                                                                       [ 63%]
+.dev/estimation/tools/test_survey.py ...........                         [ 70%]
+.dev/estimation/tools/test_transcripts.py ...................            [ 83%]
+.dev/estimation/tools/test_visibility.py ..........................      [100%]
+
+============================= 154 passed in 1.77s ==============================
+All checks passed!
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-first-run.txt b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-first-run.txt
new file mode 100644
index 000000000..f5e103f07
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-first-run.txt
@@ -0,0 +1,7 @@
+oldest_transcript_timestamp: 2026-04-23T23:48:37.970000+00:00
+transcript_files: 311
+subagent_files: 2919
+issues_with_attributed_sessions: 40
+attributed_sessions_per_repository: {'<non-public repository>': 2, 'ironbellyorg/ironclaude': 65, '<non-public repository>': 1}
+ambiguous_repository_names: []
+intervals: 176501
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-coverage.json b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-coverage.json
new file mode 100644
index 000000000..282a89eb5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-coverage.json
@@ -0,0 +1,13 @@
+{
+  "ambiguous_repository_names": [],
+  "attributed_sessions_per_repository": {
+    "<non-public repository>": 2,
+    "ironbellyorg/ironclaude": 65,
+    "<non-public repository>": 1
+  },
+  "intervals": 176501,
+  "issues_with_attributed_sessions": 40,
+  "oldest_transcript_timestamp": "2026-04-23T23:48:37.970000+00:00",
+  "subagent_files": 2919,
+  "transcript_files": 311
+}

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/estimation/tools/adapters.py b/.dev/estimation/tools/adapters.py
deleted file mode 100644
index 9e3523e89..000000000
--- a/.dev/estimation/tools/adapters.py
+++ /dev/null
@@ -1,65 +0,0 @@
-"""Interval records and a registry of time-source adapters.
-
-Every adapter turns one kind of source (session transcripts today; Orca worker records, watcher audit records
-later) into the same interval record, so the aggregation code never changes when a source is added:
-
-    interval = {source, issue_key, start, end, session_id, agent_kind,
-                prev_type, next_type, prev_session_id, next_session_id}
-
-``issue_key`` is ``<owner>/<repo>#<number>`` in lower case, the same as a dataset ``record_key``. ``start`` and
-``end`` are the ISO timestamps of the two events that bound the interval; ``prev_type`` and ``next_type`` are the
-``type`` values of those two events and ``prev_session_id`` / ``next_session_id`` their session identifiers.
-"""
-from __future__ import annotations
-
-from datetime import datetime
-
-FIELDS = ("source", "issue_key", "start", "end", "session_id", "agent_kind",
-          "prev_type", "next_type", "prev_session_id", "next_session_id")
-
-ADAPTERS = {}  # name -> callable(context) returning a list of interval dicts
-
-
-class AdapterError(Exception):
-    """An adapter returned a malformed interval."""
-
-
-def register(name, fn):
-    """Add an adapter; a later call with the same name replaces it."""
-    ADAPTERS[name] = fn
-    return fn
-
-
-def unregister(name):
-    ADAPTERS.pop(name, None)
-
-
-def seconds(text):
-    return datetime.fromisoformat(text.replace("Z", "+00:00")).timestamp()
-
-
-def make_interval(source, issue_key, start, end, session_id, agent_kind, prev_type, next_type,
-                  prev_session_id=None, next_session_id=None):
-    return {"source": source, "issue_key": issue_key, "start": start, "end": end, "session_id": session_id,
-            "agent_kind": agent_kind, "prev_type": prev_type, "next_type": next_type,
-            "prev_session_id": prev_session_id if prev_session_id is not None else session_id,
-            "next_session_id": next_session_id if next_session_id is not None else session_id}
-
-
-def check(interval):
-    missing = [f for f in FIELDS if f not in interval]
-    if missing:
-        raise AdapterError(f"interval lacks {missing}: {interval!r}")
-    if seconds(interval["end"]) < seconds(interval["start"]):
-        raise AdapterError(f"interval ends before it starts: {interval!r}")
-    return interval
-
-
-def collect(context, names=None):
-    """Run every registered adapter (or the named ones) and return all intervals, sorted and checked."""
-    out = []
-    for name in (names if names is not None else sorted(ADAPTERS)):
-        out.extend(check(i) for i in ADAPTERS[name](context))
-    out.sort(key=lambda i: (i["issue_key"], seconds(i["start"]), seconds(i["end"]), i["source"],
-                            str(i["session_id"]), i["agent_kind"]))
-    return out
diff --git a/.dev/estimation/tools/test_transcripts.py b/.dev/estimation/tools/test_transcripts.py
deleted file mode 100644
index 37d9ca218..000000000
--- a/.dev/estimation/tools/test_transcripts.py
+++ /dev/null
@@ -1,204 +0,0 @@
-import json
-from pathlib import Path
-
-import pytest
-
-from tools import adapters, transcripts
-
-REPOS = ["IronbellyOrg/IronClaude", "<non-public repository>", "<non-public repository>"]
-MARKER = "SECRET-MESSAGE-SENTENCE-XYZ"
-WT = "/home/coder/workspaces/worktrees"
-
-
-def line(ts, typ="user", cwd=None, branch=None, session="s1", **extra):
-    row = {"timestamp": ts, "type": typ, "sessionId": session, "message": {"content": MARKER}}
-    if cwd:
-        row["cwd"] = cwd
-    if branch:
-        row["gitBranch"] = branch
-    row.update(extra)
-    return json.dumps(row)
-
-
-def write(projects, folder, name, lines, sub=None):
-    base = Path(projects) / folder
-    if sub:
-        base = base / sub / "subagents"
-    base.mkdir(parents=True, exist_ok=True)
-    path = base / name
-    path.write_text("\n".join(lines) + "\n")
-    return path
-
-
-def two_events(cwd, branch=None, folder="-home-coder-workspaces-worktrees-IronClaude-issue-721", **kw):
-    return [line("2026-01-01T10:00:00Z", "user", cwd, branch, **kw), line("2026-01-01T10:05:00Z", "assistant", None, None, **kw)]
-
-
-def keys(projects, repos=REPOS):
-    intervals, coverage = transcripts.scan(projects, repos)
-    return sorted({i["issue_key"] for i in intervals}), intervals, coverage
-
-
-def test_attribution_by_a_cwd_component(tmp_path):
-    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721"))
-    assert keys(tmp_path)[0] == ["ironbellyorg/ironclaude#721"]
-
-
-def test_attribution_by_branch_with_the_repository_from_the_folder_name(tmp_path):
-    write(tmp_path, "-home-coder-workspaces-IronClaude", "a.jsonl",
-          two_events("/home/coder/workspaces/IronClaude", branch="clayphi/issue-721-estimate"))
-    assert keys(tmp_path)[0] == ["ironbellyorg/ironclaude#721"]
-
-
-def test_an_unrelated_session_is_not_attributed(tmp_path):
-    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/other-folder", branch="main"))
-    found, intervals, coverage = keys(tmp_path)
-    assert found == [] and intervals == [] and coverage["issues_with_attributed_sessions"] == 0
-
-
-def test_a_session_started_in_a_subfolder_of_the_worktree_is_attributed(tmp_path):
-    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721/.dev/estimation/tools"))
-    assert keys(tmp_path)[0] == ["ironbellyorg/ironclaude#721"]
-
-
-def test_a_worded_worktree_folder_is_attributed_to_its_issue(tmp_path):
-    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/<non-public repository>/issue-834-clean"))
-    assert keys(tmp_path)[0] == ["<non-public repository>#834"]
-
-
-def test_issue_72_is_not_issue_721(tmp_path):
-    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-72"))
-    found = keys(tmp_path)[0]
-    assert found == ["ironbellyorg/ironclaude#72"] and "ironbellyorg/ironclaude#721" not in found
-    write(tmp_path, "-q", "b.jsonl", two_events(f"{WT}/IronClaude/issue-721x"))  # no separator after the number: not issue-721-
-    assert "ironbellyorg/ironclaude#721" not in keys(tmp_path)[0]
-
-
-def test_two_repositories_that_share_an_issue_number_are_kept_apart(tmp_path):
-    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-5"))
-    write(tmp_path, "-q", "b.jsonl", two_events(f"{WT}/<non-public repository>/issue-5"))
-    assert keys(tmp_path)[0] == ["<non-public repository>#5", "ironbellyorg/ironclaude#5"]
-
-
-def test_an_ambiguous_repository_name_is_not_attributed_and_is_recorded(tmp_path):
-    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/GFxAI/issue-9"))  # in no in-scope repository
-    found, _, coverage = keys(tmp_path)
-    assert found == [] and coverage["ambiguous_repository_names"] == ["GFxAI"]
-    twin = REPOS + ["Other/IronClaude"]  # the same repository name in two owners: two matches
-    found, _, coverage = keys(tmp_path, repos=twin)
-    write(tmp_path, "-q", "b.jsonl", two_events(f"{WT}/IronClaude/issue-9"))
-    found, _, coverage = keys(tmp_path, repos=twin)
-    assert found == [] and "IronClaude" in coverage["ambiguous_repository_names"]
-
-
-def test_a_subagent_transcript_is_read_and_marked(tmp_path):
-    write(tmp_path, "-p", "agent-1.jsonl", two_events(f"{WT}/IronClaude/issue-721", session="s9"), sub="s9")
-    _, intervals, coverage = keys(tmp_path)
-    assert [i["agent_kind"] for i in intervals] == ["subagent"] and coverage["subagent_files"] == 1
-    assert coverage["transcript_files"] == 0
-
-
-def test_a_line_without_a_timestamp_or_not_json_is_skipped(tmp_path):
-    rows = [json.dumps({"type": "user", "cwd": f"{WT}/IronClaude/issue-721"}), "not json", "[1, 2]",
-            *two_events(f"{WT}/IronClaude/issue-721")]
-    write(tmp_path, "-p", "a.jsonl", rows)
-    _, intervals, _ = keys(tmp_path)
-    assert len(intervals) == 1
-
-
-def test_a_twenty_minute_wait_keeps_the_types_and_sessions_of_its_two_ends(tmp_path):
-    rows = [line("2026-01-01T10:00:00Z", "assistant", f"{WT}/IronClaude/issue-721"),
-            line("2026-01-01T10:00:01Z", "system"),             # bookkeeping line: not an event
-            line("2026-01-01T10:20:00Z", "user")]
-    write(tmp_path, "-p", "a.jsonl", rows)
-    (i,) = keys(tmp_path)[1]
-    assert (i["prev_type"], i["next_type"]) == ("assistant", "user")
-    assert (i["start"], i["end"]) == ("2026-01-01T10:00:00Z", "2026-01-01T10:20:00Z")
-    assert i["prev_session_id"] == i["next_session_id"] == i["session_id"] == "s1"
-    assert set(i) == set(adapters.FIELDS) and i["source"] == "transcript"
-
-
-def test_a_line_without_cwd_keeps_the_attribution_of_the_line_before(tmp_path):
-    rows = [line("2026-01-01T10:00:00Z", "user", f"{WT}/IronClaude/issue-721"),
-            line("2026-01-01T10:01:00Z", "assistant"), line("2026-01-01T10:02:00Z", "user")]
-    write(tmp_path, "-p", "a.jsonl", rows)
-    assert len(keys(tmp_path)[1]) == 2
-
-
-def test_an_interval_across_a_change_of_issue_is_dropped(tmp_path):
-    rows = [line("2026-01-01T10:00:00Z", "user", f"{WT}/IronClaude/issue-721"),
-            line("2026-01-01T10:10:00Z", "assistant", f"{WT}/IronClaude/issue-5"),
-            line("2026-01-01T10:11:00Z", "user")]
-    write(tmp_path, "-p", "a.jsonl", rows)
-    _, intervals, _ = keys(tmp_path)
-    assert [(i["issue_key"], i["start"]) for i in intervals] == [("ironbellyorg/ironclaude#5", "2026-01-01T10:10:00Z")]
-
-
-def test_a_stub_adapter_is_aggregated_without_changing_the_aggregation(tmp_path):
-    def stub(context):
-        return [adapters.make_interval("stub", "ironbellyorg/ironclaude#1", "2026-01-01T00:00:00Z",
-                                       "2026-01-01T00:10:00Z", "w1", "worker", "dispatch", "worker_done")]
-    adapters.register("stub", stub)
-    try:
-        write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721"))
-        out = adapters.collect({"projects": tmp_path, "repos": REPOS})
-        assert {i["source"] for i in out} == {"transcript", "stub"}
-        assert out[0]["issue_key"] == "ironbellyorg/ironclaude#1"
-        assert adapters.collect({}, names=["stub"])[0]["agent_kind"] == "worker"
-    finally:
-        adapters.unregister("stub")
-    assert "stub" not in adapters.ADAPTERS
-
-
-def test_a_malformed_interval_is_refused():
-    with pytest.raises(adapters.AdapterError):
-        adapters.check({"source": "x"})
-    with pytest.raises(adapters.AdapterError):
-        adapters.check(adapters.make_interval("x", "k", "2026-01-01T01:00:00Z", "2026-01-01T00:00:00Z", "s", "main", "a", "b"))
-
-
-def test_no_message_text_reaches_any_output_file(tmp_path):
-    projects = tmp_path / "projects"
-    write(projects, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721"))
-    root = tmp_path / "estimation"
-    (root / "dataset" / "pending").mkdir(parents=True)
-    (root / "dataset" / "pending" / "survey.json").write_text(json.dumps({"in_scope": REPOS}))
-    coverage = transcripts.run(root=root, projects=projects)
-    outputs = [p for p in root.rglob("*") if p.is_file()]
-    assert {p.name for p in outputs} == {"survey.json", "transcript-intervals.jsonl", "transcript-coverage.json"}
-    assert all(MARKER not in p.read_text() for p in outputs)
-    assert all("local" in p.parts for p in outputs if p.name.startswith("transcript"))
-    assert coverage["intervals"] == 1
-
-
-def test_the_first_run_prints_the_coverage_figures_and_writes_them_under_local(tmp_path):
-    projects = tmp_path / "projects"
-    write(projects, "-p", "a.jsonl", [line("2025-12-01T09:00:00Z", "user", f"{WT}/IronClaude/issue-721"),
-                                       line("2025-12-01T09:10:00Z", "assistant")], sub=None)
-    write(projects, "-p", "b.jsonl", two_events(f"{WT}/<non-public repository>/issue-5", session="s2"))
-    write(projects, "-p", "agent-1.jsonl", two_events(f"{WT}/<non-public repository>/issue-5", session="s2"), sub="s2")
-    root = tmp_path / "estimation"
-    (root / "dataset" / "pending").mkdir(parents=True)
-    (root / "dataset" / "pending" / "survey.json").write_text(json.dumps({"in_scope": REPOS}))
-    transcripts.run(root=root, projects=projects)
-    stored = json.loads((root / "local" / "pending" / "transcript-coverage.json").read_text())
-    assert stored["oldest_transcript_timestamp"] == "2025-12-01T09:00:00Z"
-    assert (stored["transcript_files"], stored["subagent_files"]) == (2, 1)
-    assert stored["issues_with_attributed_sessions"] == 2
-    assert stored["attributed_sessions_per_repository"] == {"<non-public repository>": 1, "ironbellyorg/ironclaude": 1}
-    data = (root / "local" / "pending" / "transcript-intervals.jsonl").read_bytes()
-    assert data.endswith(b"\n") and not data.endswith(b"\n\n")
-    assert all(not ln.endswith((b" ", b"\t")) for ln in data.split(b"\n"))
-
-
-def test_the_scan_is_deterministic(tmp_path):
-    projects = tmp_path / "projects"
-    for i in range(3):
-        write(projects, f"-p{i}", "a.jsonl", two_events(f"{WT}/IronClaude/issue-{700 + i}", session=f"s{i}"))
-    root = tmp_path / "estimation"
-    (root / "dataset" / "pending").mkdir(parents=True)
-    (root / "dataset" / "pending" / "survey.json").write_text(json.dumps({"in_scope": REPOS}))
-    transcripts.run(root=root, projects=projects)
-    first = (root / "local/pending/transcript-intervals.jsonl").read_bytes()
-    transcripts.run(root=root, projects=projects)
-    assert (root / "local/pending/transcript-intervals.jsonl").read_bytes() == first
diff --git a/.dev/estimation/tools/transcripts.py b/.dev/estimation/tools/transcripts.py
deleted file mode 100644
index bd96eb8bb..000000000
--- a/.dev/estimation/tools/transcripts.py
+++ /dev/null
@@ -1,165 +0,0 @@
-"""Read session transcripts for timestamps only and turn them into per-issue intervals.
-
-Run from the repository root: ``uv run python .dev/estimation/tools/transcripts.py``.
-
-Privacy: a transcript line is parsed, but only its ``timestamp``, ``sessionId``, ``cwd``, ``gitBranch`` and ``type``
-values are ever kept. No message text is stored or written. Output goes under ``.dev/estimation/local/`` only,
-because transcripts are private to this host.
-
-Events: the intervals run between consecutive *conversation* events, lines of type ``user`` or ``assistant``. Other
-line types (system turn markers, attachments, queue records, mode records) are bookkeeping written around the
-conversation; counting them would put a ``system`` line between almost every assistant line and the user line that
-answers it and hide every human reply wait (long gaps in the data: 1339 ``system``-to-``user`` and 229
-``assistant``-to-``user`` out of 4421 over 15 minutes).
-
-Attribution: a line belongs to issue N of repository R when a component of its ``cwd`` equals ``issue-<N>`` or
-starts with ``issue-<N>-`` (R is the component before it), else when its ``gitBranch`` ends in ``issue-<N>`` or
-contains ``issue-<N>-`` (R comes from the transcript folder name). A line without ``cwd`` and ``gitBranch`` keeps the
-attribution of the line before it. The repository name must match exactly one in-scope repository; zero or two
-matches are recorded as ``ambiguous`` and not attributed. An interval is kept only when both of its ends carry the
-same attribution.
-"""
-from __future__ import annotations
-
-import json
-import re
-import sys
-from pathlib import Path
-
-try:
-    from tools import adapters, build_dataset, visibility
-except ImportError:  # run as a script
-    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
-    from tools import adapters, build_dataset, visibility
-
-CONVERSATION_TYPES = ("user", "assistant")
-_CWD_ISSUE = re.compile(r"^issue-(\d+)(?:-.*)?$")
-_BRANCH_ISSUE = re.compile(r"(?:^|[/_-])issue-(\d+)(?:-|$)")
-PROJECTS = Path.home() / ".claude" / "projects"
-
-
-def match_repo(name, repos):
-    """The full ``owner/repo`` whose repository part equals ``name`` exactly, or None for zero or several."""
-    hits = sorted({r for r in repos if r.split("/", 1)[1] == name})
-    return hits[0] if len(hits) == 1 else None
-
-
-def repo_from_folder(folder_name, repos):
-    """Repository named in a transcript folder (the project path with '/' turned into '-'), or None."""
-    names = sorted({r.split("/", 1)[1] for r in repos})
-    found = {n for n in names if re.search(rf"-{re.escape(n)}(?:-|$)", folder_name)}
-    return match_repo(next(iter(found)), repos) if len(found) == 1 else None
-
-
-def attribute(cwd, branch, folder_name, repos):
-    """Return (issue_key or None, ambiguous repository name or None) for one line's cwd and branch."""
-    number = repo_name = None
-    if cwd:
-        parts = [p for p in cwd.split("/") if p]
-        for i, part in enumerate(parts):
-            m = _CWD_ISSUE.match(part)
-            if m:
-                number, repo_name = int(m.group(1)), (parts[i - 1] if i > 0 else None)
-                break
-    if number is None and branch:
-        m = _BRANCH_ISSUE.search(branch)
-        if m:
-            number = int(m.group(1))
-    if number is None:
-        return None, None
-    repo = match_repo(repo_name, repos) if repo_name else None
-    if repo is None and repo_name is None:
-        repo = repo_from_folder(folder_name, repos)
-    if repo is None:
-        return None, repo_name or folder_name
-    return f"{repo}#{number}".lower(), None
-
-
-def read_events(path):
-    """Yield (timestamp, session_id, cwd, branch, type) for each line that has a timestamp; nothing else is kept."""
-    with open(path, encoding="utf-8", errors="replace") as fh:
-        for line in fh:
-            if '"timestamp"' not in line:
-                continue
-            try:
-                row = json.loads(line)
-            except ValueError:
-                continue
-            if not isinstance(row, dict) or not isinstance(row.get("timestamp"), str):
-                continue
-            yield (row["timestamp"], row.get("sessionId"), row.get("cwd"), row.get("gitBranch"), row.get("type"))
-
-
-def transcript_files(projects):
-    """(path, agent_kind, folder name) for each main and each subagent transcript."""
-    projects = Path(projects)
-    for p in sorted(projects.glob("*/*.jsonl")):
-        yield p, "main", p.parent.name
-    for p in sorted(projects.glob("*/*/subagents/*.jsonl")):
-        yield p, "subagent", p.parent.parent.parent.name
-
-
-def scan(projects, repos):
-    """Return (intervals, coverage) for every transcript under ``projects``."""
-    intervals, ambiguous = [], set()
-    oldest, files, sub_files = None, 0, 0
-    sessions = {}  # issue_key -> set of session ids
-    for path, kind, folder in transcript_files(projects):
-        files += 1
-        sub_files += kind == "subagent"
-        cur_cwd = cur_branch = None
-        prev = None  # (timestamp, session, type, issue_key)
-        for ts, session, cwd, branch, typ in read_events(path):
-            if oldest is None or adapters.seconds(ts) < adapters.seconds(oldest):
-                oldest = ts
-            if cwd or branch:
-                cur_cwd, cur_branch = cwd or cur_cwd, branch or cur_branch
-            if typ not in CONVERSATION_TYPES:
-                continue
-            key, amb = attribute(cur_cwd, cur_branch, folder, repos)
-            if amb:
-                ambiguous.add(amb)
-            if prev is not None and key is not None and prev[3] == key and adapters.seconds(ts) > adapters.seconds(prev[0]):
-                intervals.append(adapters.make_interval("transcript", key, prev[0], ts, session, kind, prev[2], typ,
-                                                        prev[1], session))
-            if key is not None:
-                sessions.setdefault(key, set()).add(session)
-            prev = (ts, session, typ, key)
-    per_repo = {}
-    for key, ids in sessions.items():
-        repo = key.split("#")[0]
-        per_repo[repo] = per_repo.get(repo, 0) + len(ids)
-    coverage = {"oldest_transcript_timestamp": oldest, "transcript_files": files - sub_files,
-                "subagent_files": sub_files, "issues_with_attributed_sessions": len(sessions),
-                "attributed_sessions_per_repository": dict(sorted(per_repo.items())),
-                "ambiguous_repository_names": sorted(ambiguous), "intervals": len(intervals)}
-    return intervals, coverage
-
-
-def adapter(context):
-    """Registry entry: ``context`` carries ``projects`` and ``repos``."""
-    return scan(context["projects"], context["repos"])[0]
-
-
-adapters.register("transcript", adapter)
-
-
-def run(root=visibility.ROOT, projects=PROJECTS, survey_path=None):
-    """Scan the transcripts for the in-scope repositories and write the interval and coverage files."""
-    root = Path(root)
-    survey_path = Path(survey_path or root / "dataset" / "pending" / "survey.json")
-    repos = json.loads(survey_path.read_text(encoding="utf-8"))["in_scope"]
-    intervals, coverage = scan(projects, repos)
-    intervals.sort(key=lambda i: (i["issue_key"], adapters.seconds(i["start"]), adapters.seconds(i["end"]),
-                                  str(i["session_id"]), i["agent_kind"]))
-    pending = visibility.pending_root(visibility.NON_PUBLIC, root)
-    visibility.write_record(visibility.NON_PUBLIC, pending / "transcript-intervals.jsonl",
-                            build_dataset.jsonl(intervals, adapters.FIELDS), root)
-    visibility.write_record(visibility.NON_PUBLIC, pending / "transcript-coverage.json",
-                            json.dumps(coverage, indent=2, sort_keys=True) + "\n", root)
-    return coverage
-
-
-if __name__ == "__main__":
-    for key, value in run().items():
-        print(f"{key}: {value}")
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-coverage.json b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-coverage.json
deleted file mode 100644
index bb16d1a90..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-coverage.json
+++ /dev/null
@@ -1,13 +0,0 @@
-{
-  "ambiguous_repository_names": [],
-  "attributed_sessions_per_repository": {
-    "<non-public repository>": 2,
-    "ironbellyorg/ironclaude": 65,
-    "<non-public repository>": 1
-  },
-  "intervals": 176428,
-  "issues_with_attributed_sessions": 40,
-  "oldest_transcript_timestamp": "2026-04-23T23:48:37.970000+00:00",
-  "subagent_files": 2918,
-  "transcript_files": 316
-}
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-first-run.txt b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-first-run.txt
deleted file mode 100644
index 7f40b1f9e..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-first-run.txt
+++ /dev/null
@@ -1,7 +0,0 @@
-oldest_transcript_timestamp: 2026-04-23T23:48:37.970000+00:00
-transcript_files: 316
-subagent_files: 2918
-issues_with_attributed_sessions: 40
-attributed_sessions_per_repository: {'<non-public repository>': 2, 'ironbellyorg/ironclaude': 65, '<non-public repository>': 1}
-ambiguous_repository_names: []
-intervals: 176428
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-test.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-test.log
deleted file mode 100644
index db3540560..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t7-test.log
+++ /dev/null
@@ -1,19 +0,0 @@
-============================= test session starts ==============================
-platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
-SuperClaude: 6.1.0
-rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-721
-configfile: pyproject.toml
-plugins: anyio-4.16.0, superclaude-6.1.0
-collected 153 items
-
-.dev/estimation/tools/test_acquire.py ......................             [ 14%]
-.dev/estimation/tools/test_build_dataset.py ..............               [ 23%]
-.dev/estimation/tools/test_gh_calls.py ..........................        [ 40%]
-.dev/estimation/tools/test_records.py .................................. [ 62%]
-..                                                                       [ 64%]
-.dev/estimation/tools/test_survey.py ...........                         [ 71%]
-.dev/estimation/tools/test_transcripts.py ..................             [ 83%]
-.dev/estimation/tools/test_visibility.py ..........................      [100%]
-
-============================= 153 passed in 1.59s ==============================
-All checks passed!

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T7.AC3 at=.dev/estimation/tools/transcripts.py:96 anchor="the number of transcript files and of subagent files" chk=y,n,n,n family=transcript-glob-dotfiles fix=exclude names starting with "." from both transcript globs, rerun the scan and refresh t7-first-run.txt and t7-coverage.json first=A1 origin=new: the glob also matches 5 macOS AppleDouble files (._*.jsonl), so transcript_files 316 overstates the real 311

Saved-probe re-check hit locations (may be empty): probe-1-1 transcript-glob-dotfiles:
tools/transcripts.py:100:    for p in sorted(projects.glob("*/*.jsonl")):
tools/transcripts.py:101:        if not p.name.startswith("."):
tools/transcripts.py:103:    for p in sorted(projects.glob("*/*/subagents/*.jsonl")):
tools/transcripts.py:104:        if not p.name.startswith("."):
tools/test_transcripts.py:175:    outputs = [p for p in root.rglob("*") if p.is_file()]
tools/test_transcripts.py:178:    assert all("local" in p.parts for p in outputs if p.name.startswith("transcript"))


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
