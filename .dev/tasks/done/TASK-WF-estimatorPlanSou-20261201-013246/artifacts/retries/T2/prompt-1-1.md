5d1556b8bb14bc48ae8af054cc08ba452a77f23c
Review one task for spec compliance.

Task brief: ## Task 2: Promote `records` and `active_time`

Depends on: Task 1

Move `records.py` (imports `acquire`) and `active_time.py` (imports `adapters` and `records`) from `.dev/estimation/tools/` into `src/superclaude/cli/estimate/`, with the same behaviour, package imports and ruff at line length 88. Move `test_records.py` and `test_active_time.py` to `tests/estimate/` with explicit repository-root anchors (`test_active_time.py:8` reads `policy.json` through `parents[1]`). Leave the stubs under `.dev/estimation/tools/` for `records` and `active_time` as in Task 1. `test_records.py` provides the helpers `REPO`, `claim`, `issue`, `make_raw` and `pr` that other test files import (`tools.test_records`): rewrite those imports in the tests that stay (`test_build_dataset.py:10` and `test_classify_paths.py:15` of `.dev/estimation/tools/`) to `from tests.estimate.test_records import ...`. Create a new `.dev/estimation/tools/conftest.py` (the old harness file of that name moved in Task 1) that holds only code putting the repository root on `sys.path` (`Path(__file__).resolve().parents[3]`, inserted once), so `tests.estimate` is importable when the folder runs alone.

Acceptance criteria:
- T2.AC1: `uv run pytest tests/estimate -q` passes for the files of Task 1 and Task 2, and `uv run pytest .dev/estimation/tools -q` still passes (the not yet moved tests reach `records` and `active_time` through the stubs).
- T2.AC2: `uv run ruff check src/superclaude/cli/estimate tests/estimate` passes, and `uv run python -I .dev/estimation/tools/findings_figures.py check` still reports 0 problems.
- T2.AC3: The sha256 check of Task 1 over `.dev/estimation/evidence/` and `.dev/estimation/dataset/4ee616f7a807/` still shows no change.
- T2.AC4: `uv run pytest .dev/estimation/tools -q` run alone passes after the rewritten imports.
Global constraints: ## Constraints

- This plan builds design phase P1 only. The design is the file `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md` (sections 2 to 9, build steps 4 to 7 of its section 8), written on the requirements in `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (FR-1 to FR-71, O-1 to O-21). The evidence it rests on is in `.dev/estimation/evidence/` and in the snapshot `.dev/estimation/dataset/4ee616f7a807/`. Clay's approval to build (his message of 30 Nov 2026, relayed by the supervising session) satisfies requirement FR-66 for the work named here.
- Phase 2 (the switch commit: flip `phase` to 2, move the new definitions into the launch inputs, remove the guess from the accuracy worker, change the 16-hour cutoff text and every restated copy of it, edit `tests/skills/test_issue_protocol.py:878-927`) is deferred on purpose, not dropped. Its design precondition is that issue 772 has merged, and issue 772 is open (read-only read of `IronbellyOrg/IronClaude` on 1 Dec 2026); it also needs Clay's approval of a before-and-after route table (FR-48). Phase 3 (adoption) needs prospective shadow records that do not exist yet. Task 18 records both as blocked, with what unblocks each.
- Clay's two requirements hold in every task that touches a figure or a line of output. Projected time varies with complexity: the lookup is per class (issue type plus the structural complexity word) and carries the class step ratios. The projection allows for human reply wait, interruptions and downtime, measured separately: the three components stay apart everywhere, and the standard allowance and its form are owner values stored as `null` in the constants block of `refs/estimate.md` (never chosen by the build, changeable by Clay without a code change). These two requirements are met in the structure and shown working on fixtures that set the owner values. Under the shipped constants every class is thin (FR-23), so no figure is produced; the evidence does not show projected time growing with complexity for every issue type (the Bug class `complex` has a lower median than the class `medium`, ratio 0.669, thin, in `.dev/estimation/dataset/4ee616f7a807/table-report.md`). No task may say otherwise.
- No value that Clay owns is chosen: idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound, standard allowance and its form. Each is stored as `null` or as a labelled illustration.
- Everything a claim runs is a stdlib-only script in the skill folder, called as `uv run --no-project python "<skill base>/scripts/<name>.py"`. Installed primitives (files under `src/superclaude/skills`, `agents`, `commands`, `core`, `hooks`) never name a `src/superclaude/...` path; the new files must pass the existing checks `tests/skills/test_issue_protocol.py:972-983` and `tests/skills/test_worker_contract.py:1886-1948` (no write verbs such as `git add`, `git commit`, `git push`, `gh pr` or `gh api` in new text files of the skill or agent folders). Every task that changes a file under `src/superclaude/` ends with `make sync-dev`, `make verify-sync` and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`, whose hits are checked against the allowed list of the repository `CLAUDE.md`.
- Python only through `uv run`. Edit under `src/superclaude/` and `tests/`; never stage `.claude/` contents (only `.claude/settings.json` is tracked). New package code under `src/superclaude/cli/estimate/` and new tests must pass `make lint` (ruff rules E, F, I, N, W, TID, line length 88, Python 3.10 target).
- The table and every new document hold public-repository data only; non-public repositories contribute counts only; `.dev/estimation/local/` is never committed. The folder `.dev/estimation/` is untracked today and its tests and documents are committed with the pull request (everything except `local/`, `shadow/` and `dataset/*/raw/`, which Task 1 sets in `.dev/estimation/.gitignore`; the manifest of the raw pages, `dataset/4af79006e845/raw-manifest.json`, is committed too, and the committed derived records, the snapshot `dataset/4ee616f7a807/` and the non-raw files of `dataset/4af79006e845/`, are not ignored); every test that reads data kept only on this host (`local/`, `raw/`) skips when that data is absent; every check that "nothing changed" compares file hashes or `git status --porcelain`, never `git diff --stat`, which cannot see untracked files.
- A test that pins unchanged text pins literals written in the test, never the text of an earlier commit (`git show HEAD:` is green only until the commit).
- Work stays on the feature branch `clayphi/issue-721`. Nothing merges and nothing goes to `master` or `integration`; `SuperClaude-Org/SuperClaude_Framework` is never touched; the Orca link flags `--issue` and `--pr` are never passed for this repository. The pull request is opened later by `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`. `.dev/tasks/` is always staged (`git add .dev/tasks`); no task commits.
Start sha: 5d1556b8bb14bc48ae8af054cc08ba452a77f23c
Diff against the start snapshot: diff --git a/.dev/estimation/tools/active_time.py b/.dev/estimation/tools/active_time.py
index 58fd63ac6..5cf644884 100644
--- a/.dev/estimation/tools/active_time.py
+++ b/.dev/estimation/tools/active_time.py
@@ -1,148 +1,9 @@
-"""Resolve each record's start and compute active working time and overhead from attributed intervals.
+"""Stub: the module moved to ``superclaude.cli.estimate.active_time``.
 
-Everything is computed in whole seconds (an event time is floored to its second) and printed as hours with six
-decimals, so the identity below holds exactly in seconds (an hour value rounded to six decimals is within 0.004 s
-of its seconds; compare in whole seconds, never in rounded hours).
-
-For a record with ``active_coverage`` ``complete``, at each idle threshold T, over the sorted event stream of the
-union of all sessions between the resolved start and the end:
-
-- ``union_hours``: the sum over consecutive events of ``min(gap, T)``;
-- ``summed_hours``: the same over each session's own intervals, added up (agent-hours; overlap counts twice);
-- the excess ``max(gap - T, 0)`` goes to exactly one bucket: ``downtime`` when the two events belong to different
-  sessions; else ``interruption`` when the gap is longer than the interruption bound B (policy A-4); else
-  ``human_wait`` when the earlier event has type ``assistant`` and the later ``user``; else ``other_idle``;
-- ``event_span_hours`` (same for every T) = last event minus first event, and always equals
-  union + human_wait + interruption + downtime + other_idle.
-
-UNVERIFIED: a ``user`` line can also be a tool result, so a long wait for a tool counts as a human wait (message
-content may not be read). When sessions overlap, a gap in one session that holds an event of another session is a
-gap between sessions (downtime), so downtime can be overstated and human wait understated for such records.
-
-Coverage is judged at the smallest idle threshold of the policy: ``complete`` when the first attributed event is
-within T of the start and the last within T of the end; ``partial`` when some attributed event lies in the window;
-``unavailable`` when none does (or the end is unknown). Partial or unavailable leaves every active and overhead
-field null; nothing is substituted.
+``tools.active_time`` is the same module object, so ``from tools import active_time``
+keeps working for the tools and tests that stay in this folder.
 """
-from __future__ import annotations
-
-import json
+import importlib
 import sys
-from datetime import datetime, timezone
-from decimal import Decimal
-from pathlib import Path
-
-try:
-    from tools import adapters, records
-except ImportError:  # run as a script
-    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
-    from tools import adapters, records
-
-BUCKETS = ("human_wait", "interruption", "downtime", "other_idle")
-TRANSCRIPT_START = "first_attributed_transcript_event"
-
-
-def whole(text):
-    """Seconds since the epoch of an ISO timestamp, floored to the second."""
-    return int(adapters.seconds(text))
-
-
-def iso(sec):
-    return datetime.fromtimestamp(sec, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
-
-
-def hours(sec):
-    return (Decimal(sec) / Decimal(3600)).quantize(Decimal("0.000001"))
-
-
-def to_seconds(value):
-    """Whole seconds of an hours value (a Decimal with six decimals); the way identities are compared."""
-    return int((Decimal(value) * 3600).to_integral_value())
-
-
-def load_intervals(path):
-    """Group the interval file (jsonl) by issue key."""
-    by_issue = {}
-    for line in Path(path).read_text(encoding="utf-8").splitlines():
-        if line.strip():
-            row = json.loads(line)
-            by_issue.setdefault(row["issue_key"], []).append(row)
-    return by_issue
-
-
-def event_stream(intervals, start, end):
-    """Sorted, de-duplicated events (second, session, type) of the intervals that fall in [start, end]."""
-    events = set()
-    for i in intervals:
-        events.add((whole(i["start"]), i["prev_session_id"], i["prev_type"]))
-        events.add((whole(i["end"]), i["next_session_id"], i["next_type"]))
-    return sorted(e for e in events if start <= e[0] <= end)
-
-
-def coverage_of(events, start, end, smallest):
-    if not events:
-        return "unavailable"
-    return "complete" if events[0][0] - start <= smallest and end - events[-1][0] <= smallest else "partial"
-
-
-def measure(intervals, start, end, thresholds, bound):
-    """Active hours and overhead buckets of a complete record, one entry per threshold."""
-    events = event_stream(intervals, start, end)
-    own = [(whole(i["start"]), whole(i["end"])) for i in intervals if start <= whole(i["start"]) and whole(i["end"]) <= end]
-    out = {"active": [], **{b: [] for b in BUCKETS}}
-    for cap in thresholds:
-        union = sum(min(b[0] - a[0], cap) for a, b in zip(events, events[1:]))
-        summed = sum(min(e - s, cap) for s, e in own)
-        sums = dict.fromkeys(BUCKETS, 0)
-        for a, b in zip(events, events[1:]):
-            excess = max(b[0] - a[0] - cap, 0)
-            if not excess:
-                continue
-            gap = b[0] - a[0]
-            if a[1] != b[1]:
-                sums["downtime"] += excess
-            elif gap > bound:
-                sums["interruption"] += excess
-            elif a[2] == "assistant" and b[2] == "user":
-                sums["human_wait"] += excess
-            else:
-                sums["other_idle"] += excess
-        out["active"].append({"idle_seconds": cap, "union_hours": hours(union), "summed_hours": hours(summed)})
-        for b in BUCKETS:
-            out[b].append({"idle_seconds": cap, "hours": hours(sums[b])})
-    span = events[-1][0] - events[0][0] if events else 0
-    return out, hours(span)
-
 
-def apply(record, intervals, policy):
-    """Resolve the final start and fill the active-time fields of one record (in place)."""
-    thresholds = list(policy["idle_thresholds_seconds"]["illustration"])
-    bound = policy["interruption_bound_seconds"]["illustration"]
-    flags = {f for f in record["quality_flags"] if f not in ("pre-claim", "start=first-commit", "start=transcript")}
-    first = min((whole(i["start"]) for i in intervals), default=None)
-    if first is not None and first < whole(record["start_at"]):
-        record["start_at"], record["start_kind"] = iso(first), TRANSCRIPT_START
-    if whole(record["start_at"]) < whole(record["claim_created_at"]):
-        flags.add("pre-claim")
-    if record["start_kind"] == "first_commit_of_linked_pull_request":
-        flags.add("start=first-commit")
-    if record["start_kind"] == TRANSCRIPT_START:
-        flags.add("start=transcript")
-    end = record["end_at"]
-    record["elapsed_hours"] = records.hours_between(record["start_at"], end) if end else None
-    null_list = [{"idle_seconds": T, "union_hours": None, "summed_hours": None} for T in thresholds]
-    null_buckets = [{"idle_seconds": T, "hours": None} for T in thresholds]
-    result = {"active_hours_by_threshold": null_list, "event_span_hours": None,
-              **{f"{b}_hours_by_threshold": null_buckets for b in BUCKETS}}
-    coverage = "unavailable"
-    if end is not None:
-        s, e = whole(record["start_at"]), whole(end)
-        coverage = coverage_of(event_stream(intervals, s, e), s, e, min(thresholds)) if e >= s else "unavailable"
-        if coverage == "complete":
-            measured, span = measure(intervals, s, e, thresholds, bound)
-            result = {"active_hours_by_threshold": measured["active"], "event_span_hours": span,
-                      **{f"{b}_hours_by_threshold": measured[b] for b in BUCKETS}}
-    record.update(result)
-    record["active_coverage"] = coverage
-    record["quality_flags"] = sorted(flags)
-    return record
+sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.active_time")
diff --git a/.dev/estimation/tools/conftest.py b/.dev/estimation/tools/conftest.py
new file mode 100644
index 000000000..6d8f43719
--- /dev/null
+++ b/.dev/estimation/tools/conftest.py
@@ -0,0 +1,7 @@
+"""Put the repository root on sys.path so the tests here can import ``tests.estimate``."""
+import sys
+from pathlib import Path
+
+_ROOT = str(Path(__file__).resolve().parents[3])
+if _ROOT not in sys.path:
+    sys.path.insert(0, _ROOT)
diff --git a/.dev/estimation/tools/records.py b/.dev/estimation/tools/records.py
index 7713d1708..4b9f0e7b6 100644
--- a/.dev/estimation/tools/records.py
+++ b/.dev/estimation/tools/records.py
@@ -1,358 +1,9 @@
-"""Build one dataset record per closed issue from the raw pages stored by acquire.py.
+"""Stub: the module moved to ``superclaude.cli.estimate.records``.
 
-``build(...)`` returns the included records, one ledger entry for every issue that is
-excluded or rejected (exactly one reason from policy.json each), and a report. It reads
-only stored pages (hash checked) and, as a cross-check, the claim summary files of this
-checkout. It writes nothing; build_dataset.py (Task 6) serialises the result.
-
-Link channels of a merged pull request to a closed issue (recomputed from the raw pages):
-
-- ``closing_keyword``: the pull request body says close/fix/resolve plus ``#<issue>``.
-- ``branch``: the head branch name holds ``issue-<issue>``.
-- ``closing_reference``: the pull request is a timeline cross reference of the issue and was
-  merged within 60 seconds before the issue was closed (GitHub closes an issue at the merge
-  of a pull request that carries a closing reference). UNVERIFIED: GitHub's own link record
-  is not in the REST timeline, so this is an inference from the two times.
+``tools.records`` is the same module object, so ``from tools import records``
+keeps working for the tools and tests that stay in this folder.
 """
-from __future__ import annotations
-
-import hashlib
-import json
-import re
+import importlib
 import sys
-from datetime import datetime
-from decimal import Decimal
-from pathlib import Path
-
-try:
-    from tools import acquire
-except ImportError:  # run as a script
-    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
-    from tools import acquire
-
-SCHEMA_VERSION = "1"
-FIELDS = (
-    "schema_version", "record_key", "repo", "issue_number", "issue_url", "completion_reason", "issue_type",
-    "create_time_complexity", "claim_complexity", "claim_estimate_hours", "claim_estimate_source",
-    "claim_created_at", "claim_updated_at", "claimant_kind", "start_at", "start_kind", "merged_prs",
-    "closed_at", "end_at", "end_kind", "elapsed_hours", "active_hours_by_threshold", "active_coverage",
-    "event_span_hours", "human_wait_hours_by_threshold", "interruption_hours_by_threshold",
-    "downtime_hours_by_threshold", "other_idle_hours_by_threshold", "subsystems", "quality_flags", "sources",
-)
-START_ORDER = ("claim_comment", "first_commit_of_linked_pull_request", "first_attributed_transcript_event",
-               "watcher_and_worker_events_where_a_source_exists")
-CLOSING_REFERENCE_WINDOW_SECONDS = 60
-CREATE_FIELD_WINDOW_SECONDS = 60  # issue field events name no field; gaps at creation seen in the data: 1 to 12 s
-
-_EFFORT = re.compile(r"^\s*[-*]\s*\*\*Effort estimate:\*\*\s*(.+?)\s*$", re.M | re.I)
-_COMPLEXITY = re.compile(r"^\s*[-*]\s*\*\*Complexity:\*\*\s*([A-Za-z-]+)", re.M | re.I)
-_HOURS = re.compile(r"(\d+(?:\.\d+)?)(?:\s*(?:-|to)\s*(\d+(?:\.\d+)?))?\s*hours?\b", re.I)
-_SUMMARY_EFFORT = re.compile(r"Effort estimate:\**\s*(\d+(?:\.\d+)?)\s*hours?", re.I)
-_BRANCH = re.compile(r"(?:^|[/_-])issue-(\d+)(?!\d)")
-_KEYWORD = re.compile(r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\b:?\s+(?:([\w.-]+/[\w.-]+))?#(\d+)", re.I)
-
-
-class RecordsError(Exception):
-    """Base class of named record-building stops."""
-
-
-class PopulationGuardError(RecordsError):
-    """The population cannot be accounted for; no dataset is produced."""
-
-
-class SchemaError(RecordsError):
-    """A record does not match the schema."""
-
-
-def ts(text):
-    return datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ")
-
-
-def hours_between(a, b):
-    return (Decimal((ts(b) - ts(a)).total_seconds()) / Decimal(3600)).quantize(Decimal("0.000001"))
-
-
-def parse_claim(body):
-    """Return (complexity word or None, hours Decimal or None, range (lo, hi) or None, hours text or None)."""
-    complexity = None
-    m = _COMPLEXITY.search(body)
-    if m:
-        complexity = m.group(1).lower()
-    e = _EFFORT.search(body)
-    if not e:
-        return complexity, None, None, None
-    h = _HOURS.search(e.group(1))
-    if not h:
-        return complexity, None, None, e.group(1)
-    if h.group(2):
-        return complexity, None, (Decimal(h.group(1)), Decimal(h.group(2))), e.group(1)
-    return complexity, Decimal(h.group(1)), None, e.group(1)
-
-
-def link_channels(number, repo, pr, issue_closed_at, timeline_prs):
-    """Channels by which merged pull request ``pr`` links to issue ``number`` (sorted names)."""
-    found = set()
-    for target, issue in _KEYWORD.findall(pr.get("body") or ""):
-        if int(issue) == number and (not target or target.lower() == repo.lower()):
-            found.add("closing_keyword")
-    m = _BRANCH.search((pr.get("head") or {}).get("ref") or "")
-    if m and int(m.group(1)) == number:
-        found.add("branch")
-    if pr["number"] in timeline_prs and issue_closed_at and pr.get("merged_at"):
-        gap = (ts(issue_closed_at) - ts(pr["merged_at"])).total_seconds()
-        if 0 <= gap <= CLOSING_REFERENCE_WINDOW_SECONDS:
-            found.add("closing_reference")
-    return sorted(found)
-
-
-def page_hashes(folder, kind, prefix):
-    """(relative locator, sha256) of each stored page of one kind whose name starts with ``prefix``."""
-    out = []
-    pattern = prefix if prefix.endswith(".json") else f"{prefix}*.json"  # a prefix ending in .json is one exact page
-    for p in sorted((Path(folder) / kind).glob(pattern)):
-        out.append((f"{kind}/{p.name}", p.with_name(p.name + ".sha256").read_text().strip()))
-    return out
-
-
-def reject(entry_list, repo, number, kind, reason, detail, locator, policy):
-    allowed = policy["rejection_reasons" if kind == "rejected" else "exclusion_reasons"]
-    if reason not in allowed:
-        raise RecordsError(f"reason not in policy.json: {reason}")
-    entry_list.append({"record_key": f"{repo}#{number}".lower(), "kind": kind, "reason": reason,
-                       "detail": detail, "locator": locator})
-
-
-def check_survey_list(repo, survey_numbers, claimed):
-    """Population guard against the survey list; returns the acquired claimed issues the list lacks."""
-    if survey_numbers is None:
-        raise PopulationGuardError(f"{repo}: the survey list of claimed issues is missing")
-    missing = sorted(set(survey_numbers) - set(claimed))
-    if missing:
-        raise PopulationGuardError(f"{repo}: listed claimed issues not acquired: {missing}")
-    return sorted(set(claimed) - set(survey_numbers))
-
-
-def read_survey_numbers(repo, repo_visibility, public_survey, local_survey):
-    """The survey's list of closed claimed issues of ``repo``.
-
-    A public repository's list is in survey.json, a non-public one's in survey-local.json (both in the
-    input folder of the build). A missing file or list stops the run with a named error.
-    """
-    if repo_visibility == "public":
-        path, rows = Path(public_survey), "repositories"
-    else:
-        path, rows = Path(local_survey), "repositories"
-    if not path.is_file():
-        raise PopulationGuardError(f"{repo}: survey file missing: {path}")
-    for row in json.loads(path.read_text(encoding="utf-8")).get(rows, []):
-        if row.get("repository") == repo and row.get("claim_issue_numbers") is not None:
-            return list(row["claim_issue_numbers"])
-    raise PopulationGuardError(f"{repo}: no claimed-issue list in {path.name}")
-
-
-def build(repo, folder, survey_numbers, policy, summary_dir=None):
-    """Build records for one repository from its raw folder (the ``raw/<owner>__<repo>`` directory)."""
-    folder = Path(folder)
-    index = acquire.load_pages(folder, "index")[0]
-    closed_numbers = index["closed_issues"]
-    claimed_ids = {int(k): v for k, v in index["claimed_issues"].items()}
-    unlisted = check_survey_list(repo, survey_numbers, claimed_ids)
-    issues = {i["number"]: i for i in acquire.load_pages(folder, "issues") if "pull_request" not in i}
-    merged = {p["number"]: p for p in acquire.load_pages(folder, "pulls") if p.get("merged_at")}
-    records, ledger = [], []
-    for number in closed_numbers:
-        issue = issues[number]
-        locator = f"issues/issues-p*.json#{number}"
-        reason = issue.get("state_reason")
-        if reason in ("not_planned", "duplicate"):
-            reject(ledger, repo, number, "excluded", reason.replace("_", "-"), f"state_reason {reason}", locator, policy)
-            continue
-        if number not in claimed_ids:
-            reject(ledger, repo, number, "excluded", "no-claim-comment", "no comment holds the claim marker",
-                   locator, policy)
-            continue
-        rec = build_record(repo, folder, issue, claimed_ids[number], merged, index, policy, summary_dir, ledger)
-        if rec is not None:
-            records.append(rec)
-    if not records and not ledger:
-        raise PopulationGuardError(f"{repo}: no included and no excluded records")
-    if len(records) + len(ledger) != len(closed_numbers):
-        raise PopulationGuardError(
-            f"{repo}: included {len(records)} + excluded {len(ledger)} != closed issues {len(closed_numbers)}")
-    keys = [r["record_key"] for r in records]
-    if len(keys) != len(set(keys)):
-        raise SchemaError("duplicate record key")
-    report = {"repository": repo, "closed_issues": len(closed_numbers), "included": len(records),
-              "excluded": len(ledger), "claimed_acquired_not_listed": unlisted}
-    return {"records": records, "ledger": ledger, "report": report}
-
-
-def build_record(repo, folder, issue, claim_ids, merged, index, policy, summary_dir, ledger):
-    number = issue["number"]
-    comments = acquire.load_pages(folder, "comments", f"comments-{number}-")
-    claims = sorted((c for c in comments if c["id"] in claim_ids), key=lambda c: (c["created_at"], c["id"]))
-    first = claims[0]
-    complexity, hours, rng, hours_text = parse_claim(first.get("body") or "")
-    flags = []
-    key = f"{repo}#{number}".lower()
-    comment_locator = f"comments/comments-{number}-p*.json#{first['id']}"
-    if hours is None and rng is None:
-        reject(ledger, repo, number, "rejected", "claim-estimate-unparseable",
-               f"no hours in the Effort estimate line: {hours_text!r}", comment_locator, policy)
-        return None
-    if rng is not None:
-        flags.append("estimate-range")
-    if len(claims) > 1:
-        flags.append("re-claim")
-    if first["updated_at"] != first["created_at"]:
-        flags.append("claim-comment-edited")
-    if issue["closed_at"] < issue["created_at"]:
-        reject(ledger, repo, number, "rejected", "impossible-event-order", "closed before created", comment_locator, policy)
-        return None
-    timeline = acquire.load_pages(folder, "timeline", f"timeline-{number}-")
-    timeline_prs = {e["source"]["issue"]["number"] for e in timeline
-                    if e.get("event") == "cross-referenced" and "pull_request" in (e.get("source") or {}).get("issue", {})}
-    assignees = {(e.get("assignee") or {}).get("login") for e in timeline if e.get("event") == "assigned"}
-    if len(assignees - {None}) > 1:
-        flags.append("multiple-assignees")
-    linked = {}
-    for n, pr in merged.items():
-        channels = link_channels(number, repo, pr, issue["closed_at"], timeline_prs)
-        if channels:
-            linked[n] = channels
-    known = set(index["closed_issues"])
-    shared = [n for n in linked if (_other_issue_numbers(merged[n], repo) & known) - {number}]
-    prs, first_commits, sources = [], [], []
-    for n in sorted(linked):
-        detail = acquire.load_pages(folder, "pull_detail", f"pull-{n}.json")[0]
-        files = acquire.load_pages(folder, "pull_files", f"files-{n}-")
-        commits = acquire.load_pages(folder, "pull_commits", f"commits-{n}-")
-        flag = index["pull_requests"][str(n)]["files_truncated"]
-        if flag and "files_truncated" not in flags:
-            flags.append("files_truncated")
-        dates = [c["commit"]["author"]["date"] for c in commits if (c.get("commit") or {}).get("author", {}).get("date")]
-        if dates:
-            first_commits.append(min(dates))
-        prs.append({"number": n, "url": detail.get("html_url"), "merged_at": merged[n]["merged_at"],
-                    "link_channel": linked[n], "changed_paths": sorted(f["filename"] for f in files)})
-        for kind, prefix in (("pull_detail", f"pull-{n}.json"), ("pull_files", f"files-{n}-"), ("pull_commits", f"commits-{n}-")):
-            sources += [{"kind": kind, "locator": loc, "content_hash": h} for loc, h in page_hashes(folder, kind, prefix)]
-    sources.insert(0, {"kind": "claim_comment", "locator": comment_locator,
-                       "content_hash": page_hashes(folder, "comments", f"comments-{number}-")[0][1]})
-    sources.insert(0, {"kind": "issue", "locator": f"issues/issues-p*.json#{number}",
-                       "content_hash": hashlib.sha256(json.dumps(issue, sort_keys=True).encode()).hexdigest()})
-    events = {"claim_comment": first["created_at"]}
-    if first_commits:
-        events["first_commit_of_linked_pull_request"] = min(first_commits)
-    start_kind = min(events, key=lambda k: (events[k], START_ORDER.index(k)))
-    start_at = events[start_kind]
-    if start_at < first["created_at"]:
-        flags.append("pre-claim")
-    if start_kind == "first_commit_of_linked_pull_request":
-        flags.append("start=first-commit")
-    if not prs:
-        flags.append("close-only")
-        end_at, end_kind = issue["closed_at"], "close"
-    elif shared:
-        flags.append("ambiguous-link")
-        end_at, end_kind = None, "ambiguous-link"
-    else:
-        end_at, end_kind = max(p["merged_at"] for p in prs), "last-linked-pr-merge"
-    if end_at is not None and end_at < start_at:
-        reject(ledger, repo, number, "rejected", "negative-duration",
-               f"end {end_at} is before start {start_at}", comment_locator, policy)
-        return None
-    if hours is not None and hours > hours_between(first["created_at"], issue["closed_at"]):
-        flags.append("estimate-exceeds-wallclock")
-    field_complexity, field_flag = create_time_complexity(issue, timeline)
-    if field_flag:
-        flags.append(field_flag)
-    summary = cross_check_summary(summary_dir, number, hours)
-    if summary:
-        sources.append(summary["source"])
-        if summary["differs"]:
-            flags.append("summary-differs")
-    source_text = f"claim-comment:{first['id']}" if rng is None else \
-        f"claim-comment:{first['id']} range {rng[0]}-{rng[1]} hours"
-    rec = {
-        "schema_version": SCHEMA_VERSION, "record_key": key, "repo": repo, "issue_number": number,
-        "issue_url": issue.get("html_url"), "completion_reason": issue.get("state_reason") or "unspecified",
-        "issue_type": (issue.get("type") or {}).get("name"), "create_time_complexity": field_complexity,
-        "claim_complexity": complexity, "claim_estimate_hours": hours, "claim_estimate_source": source_text,
-        "claim_created_at": first["created_at"], "claim_updated_at": first["updated_at"],
-        "claimant_kind": ((first.get("user") or {}).get("type") or "unknown").lower(),
-        "start_at": start_at, "start_kind": start_kind, "merged_prs": prs, "closed_at": issue["closed_at"],
-        "end_at": end_at, "end_kind": end_kind,
-        "elapsed_hours": hours_between(start_at, end_at) if end_at else None,
-        "active_hours_by_threshold": None, "active_coverage": None, "event_span_hours": None,
-        "human_wait_hours_by_threshold": None, "interruption_hours_by_threshold": None,
-        "downtime_hours_by_threshold": None, "other_idle_hours_by_threshold": None, "subsystems": None,
-        "quality_flags": sorted(set(flags)), "sources": sources,
-    }
-    validate_record(rec)
-    return rec
-
-
-def create_time_complexity(issue, timeline):
-    """The Complexity field value as of issue creation, or None when the timeline cannot prove it.
-
-    Returns ``(value or None, flag or None)``. The stored value is the one read at acquisition. It counts as
-    the create-time value only when every current issue field has an ``issue_field_added`` event within
-    CREATE_FIELD_WINDOW_SECONDS of the issue's ``created_at`` and no field event of any kind (changed, removed,
-    added later) exists. The events name no field, so every field must be accounted for.
-    """
-    values = issue.get("issue_field_values") or []
-    stored = next(((v.get("single_select_option") or {}).get("name") for v in values
-                   if v.get("issue_field_name") == "Complexity"), None)
-    if not stored:
-        return None, None
-    events = [e for e in timeline if str(e.get("event", "")).startswith("issue_field_")]
-    created = ts(issue["created_at"])
-    proven = len(events) >= len(values) and all(
-        e["event"] == "issue_field_added" and 0 <= (ts(e["created_at"]) - created).total_seconds()
-        <= CREATE_FIELD_WINDOW_SECONDS for e in events)
-    if proven:
-        return stored.lower(), None
-    return None, "complexity-field-not-proven-at-create"
-
-
-def _other_issue_numbers(pr, repo):
-    """Issue numbers the pull request names by keyword or branch (to detect a pull request shared by issues)."""
-    nums = {int(i) for t, i in _KEYWORD.findall(pr.get("body") or "") if not t or t.lower() == repo.lower()}
-    m = _BRANCH.search((pr.get("head") or {}).get("ref") or "")
-    if m:
-        nums.add(int(m.group(1)))
-    return nums
-
-
-def cross_check_summary(summary_dir, number, hours):
-    """Compare the claim estimate with .dev/issues/<N>/issue-summary.md of this checkout, when it exists."""
-    if summary_dir is None:
-        return None
-    path = Path(summary_dir) / str(number) / "issue-summary.md"
-    if not path.is_file():
-        return None
-    data = path.read_bytes()
-    m = _SUMMARY_EFFORT.search(data.decode("utf-8", "replace"))
-    differs = bool(m) and hours is not None and Decimal(m.group(1)) != hours
-    return {"differs": differs, "source": {"kind": "issue_summary_file", "locator": f".dev/issues/{number}/issue-summary.md",
-                                           "content_hash": hashlib.sha256(data).hexdigest()}}
-
-
-def validate_record(rec):
-    missing = [f for f in FIELDS if f not in rec]
-    extra = [k for k in rec if k not in FIELDS]
-    if missing or extra:
-        raise SchemaError(f"fields differ from the schema: missing {missing}, unknown {extra}")
-    if rec["schema_version"] != SCHEMA_VERSION:
-        raise SchemaError(f"unknown schema_version {rec['schema_version']!r}")
-
 
-def validate_dataset(records):
-    seen = set()
-    for rec in records:
-        validate_record(rec)
-        if rec["record_key"] in seen:
-            raise SchemaError(f"duplicate record key {rec['record_key']}")
-        seen.add(rec["record_key"])
-    return len(seen)
+sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.records")
diff --git a/.dev/estimation/tools/test_build_dataset.py b/.dev/estimation/tools/test_build_dataset.py
index ba13247a7..59ac0a574 100644
--- a/.dev/estimation/tools/test_build_dataset.py
+++ b/.dev/estimation/tools/test_build_dataset.py
@@ -7,7 +7,7 @@ import pytest
 
 from tools import acquire, adapters, records
 from tools import build_dataset as bd
-from tools.test_records import REPO, claim, issue, make_raw, pr
+from tests.estimate.test_records import REPO, claim, issue, make_raw, pr
 
 POLICY_SRC = Path(__file__).resolve().parents[1] / "policy.json"
 PLAIN = {"id": 12, "created_at": "2026-01-01T01:00:00Z", "updated_at": "2026-01-01T01:00:00Z", "body": "hello",
diff --git a/.dev/estimation/tools/test_classify_paths.py b/.dev/estimation/tools/test_classify_paths.py
index 331c0abd2..2e832d3c6 100644
--- a/.dev/estimation/tools/test_classify_paths.py
+++ b/.dev/estimation/tools/test_classify_paths.py
@@ -12,7 +12,7 @@ from tools import build_dataset as bd
 from tools import classify_paths as cp
 from tools import per_claim, rebuild, records, visibility
 from tools import table as tb
-from tools.test_records import claim, issue, make_raw, pr
+from tests.estimate.test_records import claim, issue, make_raw, pr
 
 ESTIMATION = Path(__file__).resolve().parents[1]
 REGISTRY_FILE = ESTIMATION / "subsystems.json"
diff --git a/src/superclaude/cli/estimate/active_time.py b/src/superclaude/cli/estimate/active_time.py
new file mode 100644
index 000000000..181a43da1
--- /dev/null
+++ b/src/superclaude/cli/estimate/active_time.py
@@ -0,0 +1,177 @@
+"""Resolve each record's start and compute active working time and overhead from attributed intervals.
+
+Everything is computed in whole seconds (an event time is floored to its second) and printed as hours with six
+decimals, so the identity below holds exactly in seconds (an hour value rounded to six decimals is within 0.004 s
+of its seconds; compare in whole seconds, never in rounded hours).
+
+For a record with ``active_coverage`` ``complete``, at each idle threshold T, over the sorted event stream of the
+union of all sessions between the resolved start and the end:
+
+- ``union_hours``: the sum over consecutive events of ``min(gap, T)``;
+- ``summed_hours``: the same over each session's own intervals, added up (agent-hours; overlap counts twice);
+- the excess ``max(gap - T, 0)`` goes to exactly one bucket: ``downtime`` when the two events belong to different
+  sessions; else ``interruption`` when the gap is longer than the interruption bound B (policy A-4); else
+  ``human_wait`` when the earlier event has type ``assistant`` and the later ``user``; else ``other_idle``;
+- ``event_span_hours`` (same for every T) = last event minus first event, and always equals
+  union + human_wait + interruption + downtime + other_idle.
+
+UNVERIFIED: a ``user`` line can also be a tool result, so a long wait for a tool counts as a human wait (message
+content may not be read). When sessions overlap, a gap in one session that holds an event of another session is a
+gap between sessions (downtime), so downtime can be overstated and human wait understated for such records.
+
+Coverage is judged at the smallest idle threshold of the policy: ``complete`` when the first attributed event is
+within T of the start and the last within T of the end; ``partial`` when some attributed event lies in the window;
+``unavailable`` when none does (or the end is unknown). Partial or unavailable leaves every active and overhead
+field null; nothing is substituted.
+"""
+
+from __future__ import annotations
+
+import json
+from datetime import datetime, timezone
+from decimal import Decimal
+from pathlib import Path
+
+from superclaude.cli.estimate import adapters, records
+
+BUCKETS = ("human_wait", "interruption", "downtime", "other_idle")
+TRANSCRIPT_START = "first_attributed_transcript_event"
+
+
+def whole(text):
+    """Seconds since the epoch of an ISO timestamp, floored to the second."""
+    return int(adapters.seconds(text))
+
+
+def iso(sec):
+    return datetime.fromtimestamp(sec, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
+
+
+def hours(sec):
+    return (Decimal(sec) / Decimal(3600)).quantize(Decimal("0.000001"))
+
+
+def to_seconds(value):
+    """Whole seconds of an hours value (a Decimal with six decimals); the way identities are compared."""
+    return int((Decimal(value) * 3600).to_integral_value())
+
+
+def load_intervals(path):
+    """Group the interval file (jsonl) by issue key."""
+    by_issue = {}
+    for line in Path(path).read_text(encoding="utf-8").splitlines():
+        if line.strip():
+            row = json.loads(line)
+            by_issue.setdefault(row["issue_key"], []).append(row)
+    return by_issue
+
+
+def event_stream(intervals, start, end):
+    """Sorted, de-duplicated events (second, session, type) of the intervals that fall in [start, end]."""
+    events = set()
+    for i in intervals:
+        events.add((whole(i["start"]), i["prev_session_id"], i["prev_type"]))
+        events.add((whole(i["end"]), i["next_session_id"], i["next_type"]))
+    return sorted(e for e in events if start <= e[0] <= end)
+
+
+def coverage_of(events, start, end, smallest):
+    if not events:
+        return "unavailable"
+    return (
+        "complete"
+        if events[0][0] - start <= smallest and end - events[-1][0] <= smallest
+        else "partial"
+    )
+
+
+def measure(intervals, start, end, thresholds, bound):
+    """Active hours and overhead buckets of a complete record, one entry per threshold."""
+    events = event_stream(intervals, start, end)
+    own = [
+        (whole(i["start"]), whole(i["end"]))
+        for i in intervals
+        if start <= whole(i["start"]) and whole(i["end"]) <= end
+    ]
+    out = {"active": [], **{b: [] for b in BUCKETS}}
+    for cap in thresholds:
+        union = sum(min(b[0] - a[0], cap) for a, b in zip(events, events[1:]))
+        summed = sum(min(e - s, cap) for s, e in own)
+        sums = dict.fromkeys(BUCKETS, 0)
+        for a, b in zip(events, events[1:]):
+            excess = max(b[0] - a[0] - cap, 0)
+            if not excess:
+                continue
+            gap = b[0] - a[0]
+            if a[1] != b[1]:
+                sums["downtime"] += excess
+            elif gap > bound:
+                sums["interruption"] += excess
+            elif a[2] == "assistant" and b[2] == "user":
+                sums["human_wait"] += excess
+            else:
+                sums["other_idle"] += excess
+        out["active"].append(
+            {
+                "idle_seconds": cap,
+                "union_hours": hours(union),
+                "summed_hours": hours(summed),
+            }
+        )
+        for b in BUCKETS:
+            out[b].append({"idle_seconds": cap, "hours": hours(sums[b])})
+    span = events[-1][0] - events[0][0] if events else 0
+    return out, hours(span)
+
+
+def apply(record, intervals, policy):
+    """Resolve the final start and fill the active-time fields of one record (in place)."""
+    thresholds = list(policy["idle_thresholds_seconds"]["illustration"])
+    bound = policy["interruption_bound_seconds"]["illustration"]
+    flags = {
+        f
+        for f in record["quality_flags"]
+        if f not in ("pre-claim", "start=first-commit", "start=transcript")
+    }
+    first = min((whole(i["start"]) for i in intervals), default=None)
+    if first is not None and first < whole(record["start_at"]):
+        record["start_at"], record["start_kind"] = iso(first), TRANSCRIPT_START
+    if whole(record["start_at"]) < whole(record["claim_created_at"]):
+        flags.add("pre-claim")
+    if record["start_kind"] == "first_commit_of_linked_pull_request":
+        flags.add("start=first-commit")
+    if record["start_kind"] == TRANSCRIPT_START:
+        flags.add("start=transcript")
+    end = record["end_at"]
+    record["elapsed_hours"] = (
+        records.hours_between(record["start_at"], end) if end else None
+    )
+    null_list = [
+        {"idle_seconds": T, "union_hours": None, "summed_hours": None}
+        for T in thresholds
+    ]
+    null_buckets = [{"idle_seconds": T, "hours": None} for T in thresholds]
+    result = {
+        "active_hours_by_threshold": null_list,
+        "event_span_hours": None,
+        **{f"{b}_hours_by_threshold": null_buckets for b in BUCKETS},
+    }
+    coverage = "unavailable"
+    if end is not None:
+        s, e = whole(record["start_at"]), whole(end)
+        coverage = (
+            coverage_of(event_stream(intervals, s, e), s, e, min(thresholds))
+            if e >= s
+            else "unavailable"
+        )
+        if coverage == "complete":
+            measured, span = measure(intervals, s, e, thresholds, bound)
+            result = {
+                "active_hours_by_threshold": measured["active"],
+                "event_span_hours": span,
+                **{f"{b}_hours_by_threshold": measured[b] for b in BUCKETS},
+            }
+    record.update(result)
+    record["active_coverage"] = coverage
+    record["quality_flags"] = sorted(flags)
+    return record
diff --git a/src/superclaude/cli/estimate/records.py b/src/superclaude/cli/estimate/records.py
new file mode 100644
index 000000000..b8c00c52b
--- /dev/null
+++ b/src/superclaude/cli/estimate/records.py
@@ -0,0 +1,567 @@
+"""Build one dataset record per closed issue from the raw pages stored by acquire.py.
+
+``build(...)`` returns the included records, one ledger entry for every issue that is
+excluded or rejected (exactly one reason from policy.json each), and a report. It reads
+only stored pages (hash checked) and, as a cross-check, the claim summary files of this
+checkout. It writes nothing; build_dataset.py (Task 6) serialises the result.
+
+Link channels of a merged pull request to a closed issue (recomputed from the raw pages):
+
+- ``closing_keyword``: the pull request body says close/fix/resolve plus ``#<issue>``.
+- ``branch``: the head branch name holds ``issue-<issue>``.
+- ``closing_reference``: the pull request is a timeline cross reference of the issue and was
+  merged within 60 seconds before the issue was closed (GitHub closes an issue at the merge
+  of a pull request that carries a closing reference). UNVERIFIED: GitHub's own link record
+  is not in the REST timeline, so this is an inference from the two times.
+"""
+
+from __future__ import annotations
+
+import hashlib
+import json
+import re
+from datetime import datetime
+from decimal import Decimal
+from pathlib import Path
+
+from superclaude.cli.estimate import acquire
+
+SCHEMA_VERSION = "1"
+FIELDS = (
+    "schema_version",
+    "record_key",
+    "repo",
+    "issue_number",
+    "issue_url",
+    "completion_reason",
+    "issue_type",
+    "create_time_complexity",
+    "claim_complexity",
+    "claim_estimate_hours",
+    "claim_estimate_source",
+    "claim_created_at",
+    "claim_updated_at",
+    "claimant_kind",
+    "start_at",
+    "start_kind",
+    "merged_prs",
+    "closed_at",
+    "end_at",
+    "end_kind",
+    "elapsed_hours",
+    "active_hours_by_threshold",
+    "active_coverage",
+    "event_span_hours",
+    "human_wait_hours_by_threshold",
+    "interruption_hours_by_threshold",
+    "downtime_hours_by_threshold",
+    "other_idle_hours_by_threshold",
+    "subsystems",
+    "quality_flags",
+    "sources",
+)
+START_ORDER = (
+    "claim_comment",
+    "first_commit_of_linked_pull_request",
+    "first_attributed_transcript_event",
+    "watcher_and_worker_events_where_a_source_exists",
+)
+CLOSING_REFERENCE_WINDOW_SECONDS = 60
+CREATE_FIELD_WINDOW_SECONDS = (
+    60  # issue field events name no field; gaps at creation seen in the data: 1 to 12 s
+)
+
+_EFFORT = re.compile(r"^\s*[-*]\s*\*\*Effort estimate:\*\*\s*(.+?)\s*$", re.M | re.I)
+_COMPLEXITY = re.compile(r"^\s*[-*]\s*\*\*Complexity:\*\*\s*([A-Za-z-]+)", re.M | re.I)
+_HOURS = re.compile(
+    r"(\d+(?:\.\d+)?)(?:\s*(?:-|to)\s*(\d+(?:\.\d+)?))?\s*hours?\b", re.I
+)
+_SUMMARY_EFFORT = re.compile(r"Effort estimate:\**\s*(\d+(?:\.\d+)?)\s*hours?", re.I)
+_BRANCH = re.compile(r"(?:^|[/_-])issue-(\d+)(?!\d)")
+_KEYWORD = re.compile(
+    r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\b:?\s+(?:([\w.-]+/[\w.-]+))?#(\d+)",
+    re.I,
+)
+
+
+class RecordsError(Exception):
+    """Base class of named record-building stops."""
+
+
+class PopulationGuardError(RecordsError):
+    """The population cannot be accounted for; no dataset is produced."""
+
+
+class SchemaError(RecordsError):
+    """A record does not match the schema."""
+
+
+def ts(text):
+    return datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ")
+
+
+def hours_between(a, b):
+    return (Decimal((ts(b) - ts(a)).total_seconds()) / Decimal(3600)).quantize(
+        Decimal("0.000001")
+    )
+
+
+def parse_claim(body):
+    """Return (complexity word or None, hours Decimal or None, range (lo, hi) or None, hours text or None)."""
+    complexity = None
+    m = _COMPLEXITY.search(body)
+    if m:
+        complexity = m.group(1).lower()
+    e = _EFFORT.search(body)
+    if not e:
+        return complexity, None, None, None
+    h = _HOURS.search(e.group(1))
+    if not h:
+        return complexity, None, None, e.group(1)
+    if h.group(2):
+        return complexity, None, (Decimal(h.group(1)), Decimal(h.group(2))), e.group(1)
+    return complexity, Decimal(h.group(1)), None, e.group(1)
+
+
+def link_channels(number, repo, pr, issue_closed_at, timeline_prs):
+    """Channels by which merged pull request ``pr`` links to issue ``number`` (sorted names)."""
+    found = set()
+    for target, issue in _KEYWORD.findall(pr.get("body") or ""):
+        if int(issue) == number and (not target or target.lower() == repo.lower()):
+            found.add("closing_keyword")
+    m = _BRANCH.search((pr.get("head") or {}).get("ref") or "")
+    if m and int(m.group(1)) == number:
+        found.add("branch")
+    if pr["number"] in timeline_prs and issue_closed_at and pr.get("merged_at"):
+        gap = (ts(issue_closed_at) - ts(pr["merged_at"])).total_seconds()
+        if 0 <= gap <= CLOSING_REFERENCE_WINDOW_SECONDS:
+            found.add("closing_reference")
+    return sorted(found)
+
+
+def page_hashes(folder, kind, prefix):
+    """(relative locator, sha256) of each stored page of one kind whose name starts with ``prefix``."""
+    out = []
+    pattern = (
+        prefix if prefix.endswith(".json") else f"{prefix}*.json"
+    )  # a prefix ending in .json is one exact page
+    for p in sorted((Path(folder) / kind).glob(pattern)):
+        out.append(
+            (f"{kind}/{p.name}", p.with_name(p.name + ".sha256").read_text().strip())
+        )
+    return out
+
+
+def reject(entry_list, repo, number, kind, reason, detail, locator, policy):
+    allowed = policy["rejection_reasons" if kind == "rejected" else "exclusion_reasons"]
+    if reason not in allowed:
+        raise RecordsError(f"reason not in policy.json: {reason}")
+    entry_list.append(
+        {
+            "record_key": f"{repo}#{number}".lower(),
+            "kind": kind,
+            "reason": reason,
+            "detail": detail,
+            "locator": locator,
+        }
+    )
+
+
+def check_survey_list(repo, survey_numbers, claimed):
+    """Population guard against the survey list; returns the acquired claimed issues the list lacks."""
+    if survey_numbers is None:
+        raise PopulationGuardError(
+            f"{repo}: the survey list of claimed issues is missing"
+        )
+    missing = sorted(set(survey_numbers) - set(claimed))
+    if missing:
+        raise PopulationGuardError(
+            f"{repo}: listed claimed issues not acquired: {missing}"
+        )
+    return sorted(set(claimed) - set(survey_numbers))
+
+
+def read_survey_numbers(repo, repo_visibility, public_survey, local_survey):
+    """The survey's list of closed claimed issues of ``repo``.
+
+    A public repository's list is in survey.json, a non-public one's in survey-local.json (both in the
+    input folder of the build). A missing file or list stops the run with a named error.
+    """
+    if repo_visibility == "public":
+        path, rows = Path(public_survey), "repositories"
+    else:
+        path, rows = Path(local_survey), "repositories"
+    if not path.is_file():
+        raise PopulationGuardError(f"{repo}: survey file missing: {path}")
+    for row in json.loads(path.read_text(encoding="utf-8")).get(rows, []):
+        if row.get("repository") == repo and row.get("claim_issue_numbers") is not None:
+            return list(row["claim_issue_numbers"])
+    raise PopulationGuardError(f"{repo}: no claimed-issue list in {path.name}")
+
+
+def build(repo, folder, survey_numbers, policy, summary_dir=None):
+    """Build records for one repository from its raw folder (the ``raw/<owner>__<repo>`` directory)."""
+    folder = Path(folder)
+    index = acquire.load_pages(folder, "index")[0]
+    closed_numbers = index["closed_issues"]
+    claimed_ids = {int(k): v for k, v in index["claimed_issues"].items()}
+    unlisted = check_survey_list(repo, survey_numbers, claimed_ids)
+    issues = {
+        i["number"]: i
+        for i in acquire.load_pages(folder, "issues")
+        if "pull_request" not in i
+    }
+    merged = {
+        p["number"]: p
+        for p in acquire.load_pages(folder, "pulls")
+        if p.get("merged_at")
+    }
+    records, ledger = [], []
+    for number in closed_numbers:
+        issue = issues[number]
+        locator = f"issues/issues-p*.json#{number}"
+        reason = issue.get("state_reason")
+        if reason in ("not_planned", "duplicate"):
+            reject(
+                ledger,
+                repo,
+                number,
+                "excluded",
+                reason.replace("_", "-"),
+                f"state_reason {reason}",
+                locator,
+                policy,
+            )
+            continue
+        if number not in claimed_ids:
+            reject(
+                ledger,
+                repo,
+                number,
+                "excluded",
+                "no-claim-comment",
+                "no comment holds the claim marker",
+                locator,
+                policy,
+            )
+            continue
+        rec = build_record(
+            repo,
+            folder,
+            issue,
+            claimed_ids[number],
+            merged,
+            index,
+            policy,
+            summary_dir,
+            ledger,
+        )
+        if rec is not None:
+            records.append(rec)
+    if not records and not ledger:
+        raise PopulationGuardError(f"{repo}: no included and no excluded records")
+    if len(records) + len(ledger) != len(closed_numbers):
+        raise PopulationGuardError(
+            f"{repo}: included {len(records)} + excluded {len(ledger)} != closed issues {len(closed_numbers)}"
+        )
+    keys = [r["record_key"] for r in records]
+    if len(keys) != len(set(keys)):
+        raise SchemaError("duplicate record key")
+    report = {
+        "repository": repo,
+        "closed_issues": len(closed_numbers),
+        "included": len(records),
+        "excluded": len(ledger),
+        "claimed_acquired_not_listed": unlisted,
+    }
+    return {"records": records, "ledger": ledger, "report": report}
+
+
+def build_record(
+    repo, folder, issue, claim_ids, merged, index, policy, summary_dir, ledger
+):
+    number = issue["number"]
+    comments = acquire.load_pages(folder, "comments", f"comments-{number}-")
+    claims = sorted(
+        (c for c in comments if c["id"] in claim_ids),
+        key=lambda c: (c["created_at"], c["id"]),
+    )
+    first = claims[0]
+    complexity, hours, rng, hours_text = parse_claim(first.get("body") or "")
+    flags = []
+    key = f"{repo}#{number}".lower()
+    comment_locator = f"comments/comments-{number}-p*.json#{first['id']}"
+    if hours is None and rng is None:
+        reject(
+            ledger,
+            repo,
+            number,
+            "rejected",
+            "claim-estimate-unparseable",
+            f"no hours in the Effort estimate line: {hours_text!r}",
+            comment_locator,
+            policy,
+        )
+        return None
+    if rng is not None:
+        flags.append("estimate-range")
+    if len(claims) > 1:
+        flags.append("re-claim")
+    if first["updated_at"] != first["created_at"]:
+        flags.append("claim-comment-edited")
+    if issue["closed_at"] < issue["created_at"]:
+        reject(
+            ledger,
+            repo,
+            number,
+            "rejected",
+            "impossible-event-order",
+            "closed before created",
+            comment_locator,
+            policy,
+        )
+        return None
+    timeline = acquire.load_pages(folder, "timeline", f"timeline-{number}-")
+    timeline_prs = {
+        e["source"]["issue"]["number"]
+        for e in timeline
+        if e.get("event") == "cross-referenced"
+        and "pull_request" in (e.get("source") or {}).get("issue", {})
+    }
+    assignees = {
+        (e.get("assignee") or {}).get("login")
+        for e in timeline
+        if e.get("event") == "assigned"
+    }
+    if len(assignees - {None}) > 1:
+        flags.append("multiple-assignees")
+    linked = {}
+    for n, pr in merged.items():
+        channels = link_channels(number, repo, pr, issue["closed_at"], timeline_prs)
+        if channels:
+            linked[n] = channels
+    known = set(index["closed_issues"])
+    shared = [
+        n for n in linked if (_other_issue_numbers(merged[n], repo) & known) - {number}
+    ]
+    prs, first_commits, sources = [], [], []
+    for n in sorted(linked):
+        detail = acquire.load_pages(folder, "pull_detail", f"pull-{n}.json")[0]
+        files = acquire.load_pages(folder, "pull_files", f"files-{n}-")
+        commits = acquire.load_pages(folder, "pull_commits", f"commits-{n}-")
+        flag = index["pull_requests"][str(n)]["files_truncated"]
+        if flag and "files_truncated" not in flags:
+            flags.append("files_truncated")
+        dates = [
+            c["commit"]["author"]["date"]
+            for c in commits
+            if (c.get("commit") or {}).get("author", {}).get("date")
+        ]
+        if dates:
+            first_commits.append(min(dates))
+        prs.append(
+            {
+                "number": n,
+                "url": detail.get("html_url"),
+                "merged_at": merged[n]["merged_at"],
+                "link_channel": linked[n],
+                "changed_paths": sorted(f["filename"] for f in files),
+            }
+        )
+        for kind, prefix in (
+            ("pull_detail", f"pull-{n}.json"),
+            ("pull_files", f"files-{n}-"),
+            ("pull_commits", f"commits-{n}-"),
+        ):
+            sources += [
+                {"kind": kind, "locator": loc, "content_hash": h}
+                for loc, h in page_hashes(folder, kind, prefix)
+            ]
+    sources.insert(
+        0,
+        {
+            "kind": "claim_comment",
+            "locator": comment_locator,
+            "content_hash": page_hashes(folder, "comments", f"comments-{number}-")[0][
+                1
+            ],
+        },
+    )
+    sources.insert(
+        0,
+        {
+            "kind": "issue",
+            "locator": f"issues/issues-p*.json#{number}",
+            "content_hash": hashlib.sha256(
+                json.dumps(issue, sort_keys=True).encode()
+            ).hexdigest(),
+        },
+    )
+    events = {"claim_comment": first["created_at"]}
+    if first_commits:
+        events["first_commit_of_linked_pull_request"] = min(first_commits)
+    start_kind = min(events, key=lambda k: (events[k], START_ORDER.index(k)))
+    start_at = events[start_kind]
+    if start_at < first["created_at"]:
+        flags.append("pre-claim")
+    if start_kind == "first_commit_of_linked_pull_request":
+        flags.append("start=first-commit")
+    if not prs:
+        flags.append("close-only")
+        end_at, end_kind = issue["closed_at"], "close"
+    elif shared:
+        flags.append("ambiguous-link")
+        end_at, end_kind = None, "ambiguous-link"
+    else:
+        end_at, end_kind = max(p["merged_at"] for p in prs), "last-linked-pr-merge"
+    if end_at is not None and end_at < start_at:
+        reject(
+            ledger,
+            repo,
+            number,
+            "rejected",
+            "negative-duration",
+            f"end {end_at} is before start {start_at}",
+            comment_locator,
+            policy,
+        )
+        return None
+    if hours is not None and hours > hours_between(
+        first["created_at"], issue["closed_at"]
+    ):
+        flags.append("estimate-exceeds-wallclock")
+    field_complexity, field_flag = create_time_complexity(issue, timeline)
+    if field_flag:
+        flags.append(field_flag)
+    summary = cross_check_summary(summary_dir, number, hours)
+    if summary:
+        sources.append(summary["source"])
+        if summary["differs"]:
+            flags.append("summary-differs")
+    source_text = (
+        f"claim-comment:{first['id']}"
+        if rng is None
+        else f"claim-comment:{first['id']} range {rng[0]}-{rng[1]} hours"
+    )
+    rec = {
+        "schema_version": SCHEMA_VERSION,
+        "record_key": key,
+        "repo": repo,
+        "issue_number": number,
+        "issue_url": issue.get("html_url"),
+        "completion_reason": issue.get("state_reason") or "unspecified",
+        "issue_type": (issue.get("type") or {}).get("name"),
+        "create_time_complexity": field_complexity,
+        "claim_complexity": complexity,
+        "claim_estimate_hours": hours,
+        "claim_estimate_source": source_text,
+        "claim_created_at": first["created_at"],
+        "claim_updated_at": first["updated_at"],
+        "claimant_kind": ((first.get("user") or {}).get("type") or "unknown").lower(),
+        "start_at": start_at,
+        "start_kind": start_kind,
+        "merged_prs": prs,
+        "closed_at": issue["closed_at"],
+        "end_at": end_at,
+        "end_kind": end_kind,
+        "elapsed_hours": hours_between(start_at, end_at) if end_at else None,
+        "active_hours_by_threshold": None,
+        "active_coverage": None,
+        "event_span_hours": None,
+        "human_wait_hours_by_threshold": None,
+        "interruption_hours_by_threshold": None,
+        "downtime_hours_by_threshold": None,
+        "other_idle_hours_by_threshold": None,
+        "subsystems": None,
+        "quality_flags": sorted(set(flags)),
+        "sources": sources,
+    }
+    validate_record(rec)
+    return rec
+
+
+def create_time_complexity(issue, timeline):
+    """The Complexity field value as of issue creation, or None when the timeline cannot prove it.
+
+    Returns ``(value or None, flag or None)``. The stored value is the one read at acquisition. It counts as
+    the create-time value only when every current issue field has an ``issue_field_added`` event within
+    CREATE_FIELD_WINDOW_SECONDS of the issue's ``created_at`` and no field event of any kind (changed, removed,
+    added later) exists. The events name no field, so every field must be accounted for.
+    """
+    values = issue.get("issue_field_values") or []
+    stored = next(
+        (
+            (v.get("single_select_option") or {}).get("name")
+            for v in values
+            if v.get("issue_field_name") == "Complexity"
+        ),
+        None,
+    )
+    if not stored:
+        return None, None
+    events = [e for e in timeline if str(e.get("event", "")).startswith("issue_field_")]
+    created = ts(issue["created_at"])
+    proven = len(events) >= len(values) and all(
+        e["event"] == "issue_field_added"
+        and 0
+        <= (ts(e["created_at"]) - created).total_seconds()
+        <= CREATE_FIELD_WINDOW_SECONDS
+        for e in events
+    )
+    if proven:
+        return stored.lower(), None
+    return None, "complexity-field-not-proven-at-create"
+
+
+def _other_issue_numbers(pr, repo):
+    """Issue numbers the pull request names by keyword or branch (to detect a pull request shared by issues)."""
+    nums = {
+        int(i)
+        for t, i in _KEYWORD.findall(pr.get("body") or "")
+        if not t or t.lower() == repo.lower()
+    }
+    m = _BRANCH.search((pr.get("head") or {}).get("ref") or "")
+    if m:
+        nums.add(int(m.group(1)))
+    return nums
+
+
+def cross_check_summary(summary_dir, number, hours):
+    """Compare the claim estimate with .dev/issues/<N>/issue-summary.md of this checkout, when it exists."""
+    if summary_dir is None:
+        return None
+    path = Path(summary_dir) / str(number) / "issue-summary.md"
+    if not path.is_file():
+        return None
+    data = path.read_bytes()
+    m = _SUMMARY_EFFORT.search(data.decode("utf-8", "replace"))
+    differs = bool(m) and hours is not None and Decimal(m.group(1)) != hours
+    return {
+        "differs": differs,
+        "source": {
+            "kind": "issue_summary_file",
+            "locator": f".dev/issues/{number}/issue-summary.md",
+            "content_hash": hashlib.sha256(data).hexdigest(),
+        },
+    }
+
+
+def validate_record(rec):
+    missing = [f for f in FIELDS if f not in rec]
+    extra = [k for k in rec if k not in FIELDS]
+    if missing or extra:
+        raise SchemaError(
+            f"fields differ from the schema: missing {missing}, unknown {extra}"
+        )
+    if rec["schema_version"] != SCHEMA_VERSION:
+        raise SchemaError(f"unknown schema_version {rec['schema_version']!r}")
+
+
+def validate_dataset(records):
+    seen = set()
+    for rec in records:
+        validate_record(rec)
+        if rec["record_key"] in seen:
+            raise SchemaError(f"duplicate record key {rec['record_key']}")
+        seen.add(rec["record_key"])
+    return len(seen)
diff --git a/.dev/estimation/tools/test_active_time.py b/tests/estimate/test_active_time.py
similarity index 52%
rename from .dev/estimation/tools/test_active_time.py
rename to tests/estimate/test_active_time.py
index f9a8d894a..c4af7220e 100644
--- a/.dev/estimation/tools/test_active_time.py
+++ b/tests/estimate/test_active_time.py
@@ -2,10 +2,11 @@ import json
 from decimal import Decimal
 from pathlib import Path
 
-from tools import active_time as at
-from tools import adapters
+from superclaude.cli.estimate import active_time as at
+from superclaude.cli.estimate import adapters
 
-POLICY = json.loads((Path(__file__).resolve().parents[1] / "policy.json").read_text())
+REPO_ROOT = Path(__file__).resolve().parents[2]
+POLICY = json.loads((REPO_ROOT / ".dev" / "estimation" / "policy.json").read_text())
 KEY = "ironbellyorg/ironclaude#1"
 THRESHOLDS = POLICY["idle_thresholds_seconds"]["illustration"]  # 300, 900, 1800
 B = POLICY["interruption_bound_seconds"]["illustration"]  # 7200
@@ -16,12 +17,31 @@ def t(hms, day="2026-01-01"):
 
 
 def iv(start, end, session="s1", prev="user", nxt="assistant"):
-    return adapters.make_interval("transcript", KEY, t(start), t(end), session, "main", prev, nxt, session, session)
-
-
-def rec(start="10:00:00", end="10:15:00", kind="claim_comment", claim="10:00:00", flags=()):
-    return {"start_at": t(start), "start_kind": kind, "claim_created_at": t(claim), "end_at": t(end) if end else None,
-            "quality_flags": list(flags), "elapsed_hours": None}
+    return adapters.make_interval(
+        "transcript",
+        KEY,
+        t(start),
+        t(end),
+        session,
+        "main",
+        prev,
+        nxt,
+        session,
+        session,
+    )
+
+
+def rec(
+    start="10:00:00", end="10:15:00", kind="claim_comment", claim="10:00:00", flags=()
+):
+    return {
+        "start_at": t(start),
+        "start_kind": kind,
+        "claim_created_at": t(claim),
+        "end_at": t(end) if end else None,
+        "quality_flags": list(flags),
+        "elapsed_hours": None,
+    }
 
 
 def run(record, intervals):
@@ -29,48 +49,84 @@ def run(record, intervals):
 
 
 def sec(entries, field):
-    return {e["idle_seconds"]: (None if e[field] is None else at.to_seconds(e[field])) for e in entries}
+    return {
+        e["idle_seconds"]: (None if e[field] is None else at.to_seconds(e[field]))
+        for e in entries
+    }
 
 
 def test_two_overlapping_sessions_give_the_union_as_active_time_and_the_sum_as_agent_hours():
     r = run(rec(), [iv("10:00:00", "10:10:00", "A"), iv("10:05:00", "10:15:00", "B")])
     assert r["active_coverage"] == "complete"
     by = {e["idle_seconds"]: e for e in r["active_hours_by_threshold"]}
-    assert at.to_seconds(by[900]["union_hours"]) == 900   # events 0, 300, 600, 900: three gaps of 300
-    assert at.to_seconds(by[900]["summed_hours"]) == 1200  # 600 + 600, the overlap counted twice
-    assert by[900]["union_hours"] == Decimal("0.250000") and by[900]["summed_hours"] == Decimal("0.333333")
+    assert (
+        at.to_seconds(by[900]["union_hours"]) == 900
+    )  # events 0, 300, 600, 900: three gaps of 300
+    assert (
+        at.to_seconds(by[900]["summed_hours"]) == 1200
+    )  # 600 + 600, the overlap counted twice
+    assert by[900]["union_hours"] == Decimal("0.250000") and by[900][
+        "summed_hours"
+    ] == Decimal("0.333333")
 
 
 def test_a_gap_longer_than_t_adds_exactly_t_and_a_gap_equal_to_t_adds_t():
     long = run(rec(end="10:33:20"), [iv("10:00:00", "10:33:20")])  # one gap of 2000 s
-    assert sec(long["active_hours_by_threshold"], "union_hours") == {300: 300, 900: 900, 1800: 1800}
-    equal = run(rec(end="10:15:00"), [iv("10:00:00", "10:15:00")])  # one gap of exactly 900 s
+    assert sec(long["active_hours_by_threshold"], "union_hours") == {
+        300: 300,
+        900: 900,
+        1800: 1800,
+    }
+    equal = run(
+        rec(end="10:15:00"), [iv("10:00:00", "10:15:00")]
+    )  # one gap of exactly 900 s
     assert sec(equal["active_hours_by_threshold"], "union_hours")[900] == 900
     assert sec(equal["active_hours_by_threshold"], "union_hours")[300] == 300
 
 
 def test_thresholds_in_the_record_equal_the_policy_list():
-    for r in (run(rec(), [iv("10:00:00", "10:15:00")]), run(rec(), []), run(rec(end=None), [])):
-        for field in ("active_hours_by_threshold", "human_wait_hours_by_threshold", "interruption_hours_by_threshold",
-                      "downtime_hours_by_threshold", "other_idle_hours_by_threshold"):
+    for r in (
+        run(rec(), [iv("10:00:00", "10:15:00")]),
+        run(rec(), []),
+        run(rec(end=None), []),
+    ):
+        for field in (
+            "active_hours_by_threshold",
+            "human_wait_hours_by_threshold",
+            "interruption_hours_by_threshold",
+            "downtime_hours_by_threshold",
+            "other_idle_hours_by_threshold",
+        ):
             assert [e["idle_seconds"] for e in r[field]] == THRESHOLDS
 
 
 def test_partial_coverage_keeps_every_authoritative_value_null():
-    r = run(rec(start="09:00:00", end="12:00:00", claim="09:00:00"), [iv("10:00:00", "10:05:00")])
+    r = run(
+        rec(start="09:00:00", end="12:00:00", claim="09:00:00"),
+        [iv("10:00:00", "10:05:00")],
+    )
     assert r["active_coverage"] == "partial"
-    assert all(e["union_hours"] is None and e["summed_hours"] is None for e in r["active_hours_by_threshold"])
+    assert all(
+        e["union_hours"] is None and e["summed_hours"] is None
+        for e in r["active_hours_by_threshold"]
+    )
     for field in ("human_wait", "interruption", "downtime", "other_idle"):
         assert all(e["hours"] is None for e in r[f"{field}_hours_by_threshold"])
     assert r["event_span_hours"] is None
 
 
 def test_coverage_needs_the_events_within_one_threshold_of_both_ends():
-    ok = run(rec(start="10:00:00", end="10:20:00"), [iv("10:04:00", "10:15:00")])  # 240 s and 300 s from the ends
+    ok = run(
+        rec(start="10:00:00", end="10:20:00"), [iv("10:04:00", "10:15:00")]
+    )  # 240 s and 300 s from the ends
     assert ok["active_coverage"] == "complete"
-    late_start = run(rec(start="10:00:00", end="10:20:00"), [iv("10:05:01", "10:15:00")])  # 301 s after the start
+    late_start = run(
+        rec(start="10:00:00", end="10:20:00"), [iv("10:05:01", "10:15:00")]
+    )  # 301 s after the start
     assert late_start["active_coverage"] == "partial"
-    early_end = run(rec(start="10:00:00", end="10:20:00"), [iv("10:04:00", "10:14:59")])  # 301 s before the end
+    early_end = run(
+        rec(start="10:00:00", end="10:20:00"), [iv("10:04:00", "10:14:59")]
+    )  # 301 s before the end
     assert early_end["active_coverage"] == "partial"
 
 
@@ -78,7 +134,9 @@ def test_a_record_with_no_sessions_is_unavailable_and_no_value_is_substituted():
     r = run(rec(), [])
     assert r["active_coverage"] == "unavailable" and r["event_span_hours"] is None
     assert all(e["union_hours"] is None for e in r["active_hours_by_threshold"])
-    assert r["elapsed_hours"] == Decimal("0.250000")  # elapsed time is its own field, not an active figure
+    assert r["elapsed_hours"] == Decimal(
+        "0.250000"
+    )  # elapsed time is its own field, not an active figure
 
 
 def test_an_unknown_end_is_unavailable_and_elapsed_is_null():
@@ -87,77 +145,131 @@ def test_an_unknown_end_is_unavailable_and_elapsed_is_null():
 
 
 def test_a_first_transcript_event_before_the_claim_becomes_the_start():
-    r = run(rec(start="10:00:00", claim="10:00:00", end="12:00:00"), [iv("09:00:00", "09:05:00"), iv("11:55:00", "12:00:00")])
-    assert r["start_at"] == t("09:00:00") and r["start_kind"] == "first_attributed_transcript_event"
+    r = run(
+        rec(start="10:00:00", claim="10:00:00", end="12:00:00"),
+        [iv("09:00:00", "09:05:00"), iv("11:55:00", "12:00:00")],
+    )
+    assert (
+        r["start_at"] == t("09:00:00")
+        and r["start_kind"] == "first_attributed_transcript_event"
+    )
     assert r["elapsed_hours"] == Decimal("3.000000")
     assert {"pre-claim", "start=transcript"} <= set(r["quality_flags"])
 
 
 def test_a_transcript_event_after_the_provisional_start_does_not_move_it_and_a_tie_keeps_the_listed_first():
-    r = run(rec(), [iv("10:00:00", "10:15:00")])  # the transcript starts exactly at the claim
+    r = run(
+        rec(), [iv("10:00:00", "10:15:00")]
+    )  # the transcript starts exactly at the claim
     assert r["start_kind"] == "claim_comment" and "pre-claim" not in r["quality_flags"]
     later = run(rec(), [iv("10:02:00", "10:15:00")])
     assert later["start_at"] == t("10:00:00") and later["start_kind"] == "claim_comment"
 
 
 def test_no_transcript_and_a_first_commit_before_the_claim_gives_start_first_commit():
-    r = run(rec(start="09:00:00", kind="first_commit_of_linked_pull_request", claim="10:00:00", end="11:00:00"), [])
+    r = run(
+        rec(
+            start="09:00:00",
+            kind="first_commit_of_linked_pull_request",
+            claim="10:00:00",
+            end="11:00:00",
+        ),
+        [],
+    )
     assert r["start_kind"] == "first_commit_of_linked_pull_request"
     assert {"pre-claim", "start=first-commit"} <= set(r["quality_flags"])
     assert r["active_coverage"] == "unavailable"
 
 
 def test_stale_start_flags_are_recomputed():
-    r = run(rec(flags=["pre-claim", "start=first-commit", "close-only"]), [iv("10:00:00", "10:15:00")])
+    r = run(
+        rec(flags=["pre-claim", "start=first-commit", "close-only"]),
+        [iv("10:00:00", "10:15:00")],
+    )
     assert r["quality_flags"] == ["close-only"]
 
 
 # ---- overhead buckets ----
 
+
 def buckets(record):
     return {b: sec(record[f"{b}_hours_by_threshold"], "hours") for b in at.BUCKETS}
 
 
 def test_a_gap_in_another_session_goes_to_downtime():
-    r = run(rec(end="12:01:00"), [iv("10:00:00", "10:01:00", "s1"), iv("12:00:00", "12:01:00", "s2")])
+    r = run(
+        rec(end="12:01:00"),
+        [iv("10:00:00", "10:01:00", "s1"), iv("12:00:00", "12:01:00", "s2")],
+    )
     assert r["active_coverage"] == "complete"
     b = buckets(r)
-    assert b["downtime"][300] == 7140 - 300 and b["human_wait"][300] == b["interruption"][300] == 0
+    assert (
+        b["downtime"][300] == 7140 - 300
+        and b["human_wait"][300] == b["interruption"][300] == 0
+    )
 
 
 def test_a_gap_longer_than_the_bound_goes_to_interruption():
-    r = run(rec(end="13:01:00"), [iv("10:00:00", "10:01:00", nxt="assistant"), iv("13:00:00", "13:01:00")])
+    r = run(
+        rec(end="13:01:00"),
+        [iv("10:00:00", "10:01:00", nxt="assistant"), iv("13:00:00", "13:01:00")],
+    )
     gap = 3 * 3600 - 60
-    assert gap > B and buckets(r)["interruption"][900] == gap - 900 and buckets(r)["human_wait"][900] == 0
+    assert (
+        gap > B
+        and buckets(r)["interruption"][900] == gap - 900
+        and buckets(r)["human_wait"][900] == 0
+    )
 
 
 def test_an_assistant_event_followed_by_a_user_event_within_the_bound_is_human_wait():
-    r = run(rec(end="10:21:00"), [iv("10:00:00", "10:01:00", prev="user", nxt="assistant"),
-                                  iv("10:01:00", "10:21:00", prev="assistant", nxt="user")])
+    r = run(
+        rec(end="10:21:00"),
+        [
+            iv("10:00:00", "10:01:00", prev="user", nxt="assistant"),
+            iv("10:01:00", "10:21:00", prev="assistant", nxt="user"),
+        ],
+    )
     b = buckets(r)
     assert b["human_wait"] == {300: 1200 - 300, 900: 1200 - 900, 1800: 0}
     assert b["other_idle"][300] == 0 and b["downtime"][300] == 0
 
 
 def test_any_other_excess_goes_to_other_idle():
-    r = run(rec(end="10:21:00"), [iv("10:00:00", "10:01:00", prev="assistant", nxt="user"),
-                                  iv("10:01:00", "10:21:00", prev="user", nxt="assistant")])
-    assert buckets(r)["other_idle"][300] == 1200 - 300 and buckets(r)["human_wait"][300] == 0
+    r = run(
+        rec(end="10:21:00"),
+        [
+            iv("10:00:00", "10:01:00", prev="assistant", nxt="user"),
+            iv("10:01:00", "10:21:00", prev="user", nxt="assistant"),
+        ],
+    )
+    assert (
+        buckets(r)["other_idle"][300] == 1200 - 300
+        and buckets(r)["human_wait"][300] == 0
+    )
 
 
 def test_a_gap_of_at_most_t_adds_nothing_to_any_bucket():
-    r = run(rec(end="10:15:00"), [iv("10:00:00", "10:15:00", prev="assistant", nxt="user")])
-    assert all(buckets(r)[b][900] == 0 for b in at.BUCKETS)  # the gap is exactly 900 s at T = 900
+    r = run(
+        rec(end="10:15:00"), [iv("10:00:00", "10:15:00", prev="assistant", nxt="user")]
+    )
+    assert all(
+        buckets(r)[b][900] == 0 for b in at.BUCKETS
+    )  # the gap is exactly 900 s at T = 900
     assert buckets(r)["human_wait"][300] == 600
 
 
 def fixture_with_everything():
     return rec(start="10:00:00", end="16:30:00", claim="10:00:00"), [
         iv("10:00:00", "10:01:00", "s1", "user", "assistant"),
-        iv("10:01:00", "10:25:41", "s1", "assistant", "user"),   # a human wait
+        iv("10:01:00", "10:25:41", "s1", "assistant", "user"),  # a human wait
         iv("10:25:41", "10:26:00", "s1", "user", "assistant"),
-        iv("11:00:07", "11:03:33", "s2", "user", "assistant"),   # another session: downtime in between
-        iv("14:00:00", "14:00:29", "s2", "user", "assistant"),   # a long gap: an interruption
+        iv(
+            "11:00:07", "11:03:33", "s2", "user", "assistant"
+        ),  # another session: downtime in between
+        iv(
+            "14:00:00", "14:00:29", "s2", "user", "assistant"
+        ),  # a long gap: an interruption
         iv("16:29:31", "16:30:00", "s2", "user", "assistant"),
     ]
 
@@ -170,7 +282,8 @@ def test_event_span_equals_active_plus_the_four_buckets_in_whole_seconds_at_each
     assert span == 6 * 3600 + 30 * 60
     for i, cap in enumerate(THRESHOLDS):
         total = at.to_seconds(r["active_hours_by_threshold"][i]["union_hours"]) + sum(
-            at.to_seconds(r[f"{b}_hours_by_threshold"][i]["hours"]) for b in at.BUCKETS)
+            at.to_seconds(r[f"{b}_hours_by_threshold"][i]["hours"]) for b in at.BUCKETS
+        )
         assert total == span, cap
 
 
@@ -182,23 +295,38 @@ def test_the_identity_is_not_checked_in_rounded_hours_because_that_can_fail_on_c
 
 
 def test_partial_and_unavailable_records_have_null_event_span_and_buckets():
-    for r in (run(rec(start="09:00:00", end="12:00:00", claim="09:00:00"), [iv("10:00:00", "10:05:00")]), run(rec(), [])):
+    for r in (
+        run(
+            rec(start="09:00:00", end="12:00:00", claim="09:00:00"),
+            [iv("10:00:00", "10:05:00")],
+        ),
+        run(rec(), []),
+    ):
         assert r["event_span_hours"] is None
         for b in at.BUCKETS:
             assert all(e["hours"] is None for e in r[f"{b}_hours_by_threshold"])
 
 
 def test_an_interval_straddling_the_window_edge_is_not_counted_in_summed_hours():
-    r = run(rec(start="10:00:00", end="10:20:00"), [iv("10:00:00", "10:10:00"), iv("10:19:00", "10:25:00")])
+    r = run(
+        rec(start="10:00:00", end="10:20:00"),
+        [iv("10:00:00", "10:10:00"), iv("10:19:00", "10:25:00")],
+    )
     by = {e["idle_seconds"]: e for e in r["active_hours_by_threshold"]}
     assert r["active_coverage"] == "complete"
-    assert at.to_seconds(by[1800]["summed_hours"]) == 600  # only the first interval lies inside the window
-    assert at.to_seconds(by[1800]["union_hours"]) == 600 + 540  # events at 10:00, 10:10 and 10:19
+    assert (
+        at.to_seconds(by[1800]["summed_hours"]) == 600
+    )  # only the first interval lies inside the window
+    assert (
+        at.to_seconds(by[1800]["union_hours"]) == 600 + 540
+    )  # events at 10:00, 10:10 and 10:19
 
 
 def test_load_intervals_groups_the_file_by_issue(tmp_path):
     path = tmp_path / "i.jsonl"
     other = dict(iv("10:00:00", "10:01:00"), issue_key="x/y#2")
-    path.write_text("\n".join(json.dumps(i) for i in (iv("10:00:00", "10:01:00"), other)) + "\n")
+    path.write_text(
+        "\n".join(json.dumps(i) for i in (iv("10:00:00", "10:01:00"), other)) + "\n"
+    )
     grouped = at.load_intervals(path)
     assert sorted(grouped) == [KEY, "x/y#2"] and len(grouped[KEY]) == 1
diff --git a/.dev/estimation/tools/test_records.py b/tests/estimate/test_records.py
similarity index 51%
rename from .dev/estimation/tools/test_records.py
rename to tests/estimate/test_records.py
index e3a6f7169..2e2e76823 100644
--- a/.dev/estimation/tools/test_records.py
+++ b/tests/estimate/test_records.py
@@ -4,36 +4,76 @@ from pathlib import Path
 
 import pytest
 
-from tools import acquire, records
+from superclaude.cli.estimate import acquire, records
 
+REPO_ROOT = Path(__file__).resolve().parents[2]
 REPO = "IronbellyOrg/IronClaude"
-POLICY = json.loads((Path(__file__).resolve().parents[1] / "policy.json").read_text())
+POLICY = json.loads((REPO_ROOT / ".dev" / "estimation" / "policy.json").read_text())
 
 
 def claim_body(hours="8 hours", complexity="medium"):
     return f"## Claimed\n\n- **Effort estimate:** {hours}\n- **Complexity:** {complexity}\n\n<!-- sc:issue:claim -->"
 
 
-def issue(n, created="2026-01-01T00:00:00Z", closed="2026-01-02T00:00:00Z", reason="completed", comments=1, typ="Feature"):
-    return {"number": n, "html_url": f"https://github.com/{REPO}/issues/{n}", "created_at": created,
-            "closed_at": closed, "state_reason": reason, "comments": comments, "type": {"name": typ}}
+def issue(
+    n,
+    created="2026-01-01T00:00:00Z",
+    closed="2026-01-02T00:00:00Z",
+    reason="completed",
+    comments=1,
+    typ="Feature",
+):
+    return {
+        "number": n,
+        "html_url": f"https://github.com/{REPO}/issues/{n}",
+        "created_at": created,
+        "closed_at": closed,
+        "state_reason": reason,
+        "comments": comments,
+        "type": {"name": typ},
+    }
 
 
 def claim(cid, at="2026-01-01T10:00:00Z", body=None, updated=None, user="User"):
-    return {"id": cid, "created_at": at, "updated_at": updated or at, "body": body or claim_body(),
-            "user": {"type": user}}
+    return {
+        "id": cid,
+        "created_at": at,
+        "updated_at": updated or at,
+        "body": body or claim_body(),
+        "user": {"type": user},
+    }
 
 
 def pr(n, merged="2026-01-02T00:00:00Z", ref="x", body=""):
-    return {"number": n, "merged_at": merged, "head": {"ref": ref}, "body": body, "html_url": f"https://x/pull/{n}"}
-
-
-def make_raw(tmp_path, issues, comments=None, pulls=(), commits=None, files=None, timeline=None,
-             closed=None, truncated=()):
+    return {
+        "number": n,
+        "merged_at": merged,
+        "head": {"ref": ref},
+        "body": body,
+        "html_url": f"https://x/pull/{n}",
+    }
+
+
+def make_raw(
+    tmp_path,
+    issues,
+    comments=None,
+    pulls=(),
+    commits=None,
+    files=None,
+    timeline=None,
+    closed=None,
+    truncated=(),
+):
     """Store a synthetic raw folder with acquire.Store (so pages carry their hashes)."""
     root = tmp_path / "estimation"
     store = acquire.Store(root, {REPO: "public"})
-    comments, commits, files, timeline = comments or {}, commits or {}, files or {}, timeline or {}
+    comments, commits, files, timeline = (
+        comments or {},
+        commits or {},
+        files or {},
+        timeline or {},
+    )
     store.put(REPO, "issues", "issues-p001", issues)
     for n, cs in comments.items():
         store.put(REPO, "comments", f"comments-{n}-p001", cs)
@@ -43,16 +83,38 @@ def make_raw(tmp_path, issues, comments=None, pulls=(), commits=None, files=None
     expanded = {}
     for p in pulls:
         n = p["number"]
-        store.put(REPO, "pull_detail", f"pull-{n}", {"number": n, "html_url": p["html_url"]})
-        store.put(REPO, "pull_files", f"files-{n}-p001", [{"filename": f} for f in files.get(n, ["a.py"])])
-        store.put(REPO, "pull_commits", f"commits-{n}-p001",
-                  [{"sha": "s", "commit": {"author": {"date": d}, "committer": {"date": d}}}
-                   for d in commits.get(n, ["2026-01-01T12:00:00Z"])])
+        store.put(
+            REPO, "pull_detail", f"pull-{n}", {"number": n, "html_url": p["html_url"]}
+        )
+        store.put(
+            REPO,
+            "pull_files",
+            f"files-{n}-p001",
+            [{"filename": f} for f in files.get(n, ["a.py"])],
+        )
+        store.put(
+            REPO,
+            "pull_commits",
+            f"commits-{n}-p001",
+            [
+                {
+                    "sha": "s",
+                    "commit": {"author": {"date": d}, "committer": {"date": d}},
+                }
+                for d in commits.get(n, ["2026-01-01T12:00:00Z"])
+            ],
+        )
         expanded[str(n)] = {"files_truncated": n in truncated}
-    claimed = {str(n): [c["id"] for c in cs if "sc:issue:claim" in c["body"]]
-               for n, cs in comments.items() if any("sc:issue:claim" in c["body"] for c in cs)}
-    index = {"closed_issues": closed or sorted(i["number"] for i in issues), "claimed_issues": claimed,
-             "pull_requests": expanded}
+    claimed = {
+        str(n): [c["id"] for c in cs if "sc:issue:claim" in c["body"]]
+        for n, cs in comments.items()
+        if any("sc:issue:claim" in c["body"] for c in cs)
+    }
+    index = {
+        "closed_issues": closed or sorted(i["number"] for i in issues),
+        "claimed_issues": claimed,
+        "pull_requests": expanded,
+    }
     store.put(REPO, "index", "index", index)
     return store.folder(REPO)
 
@@ -63,112 +125,222 @@ def run(folder, listed, **kw):
 
 def simple(tmp_path, **kw):
     """Issue 1: claimed 10:00, one merged PR (#10, branch issue-1), merged and closed on 2026-01-02."""
-    return make_raw(tmp_path, [issue(1)], comments={1: [claim(11)]}, pulls=[pr(10, ref="me/issue-1-x")], **kw)
+    return make_raw(
+        tmp_path,
+        [issue(1)],
+        comments={1: [claim(11)]},
+        pulls=[pr(10, ref="me/issue-1-x")],
+        **kw,
+    )
 
 
 def test_start_is_the_earliest_event_and_a_tie_names_the_listed_first(tmp_path):
-    folder = simple(tmp_path, commits={10: ["2026-01-01T10:00:00Z"]})  # first commit == claim time
+    folder = simple(
+        tmp_path, commits={10: ["2026-01-01T10:00:00Z"]}
+    )  # first commit == claim time
     rec = run(folder, [1])["records"][0]
-    assert rec["start_kind"] == "claim_comment" and rec["start_at"] == "2026-01-01T10:00:00Z"
+    assert (
+        rec["start_kind"] == "claim_comment"
+        and rec["start_at"] == "2026-01-01T10:00:00Z"
+    )
     assert "pre-claim" not in rec["quality_flags"]
 
 
 def test_pre_claim_and_first_commit_start_flags(tmp_path):
-    folder = simple(tmp_path, commits={10: ["2026-01-01T08:00:00Z", "2026-01-01T09:00:00Z"]})
+    folder = simple(
+        tmp_path, commits={10: ["2026-01-01T08:00:00Z", "2026-01-01T09:00:00Z"]}
+    )
     rec = run(folder, [1])["records"][0]
-    assert rec["start_kind"] == "first_commit_of_linked_pull_request" and rec["start_at"] == "2026-01-01T08:00:00Z"
+    assert (
+        rec["start_kind"] == "first_commit_of_linked_pull_request"
+        and rec["start_at"] == "2026-01-01T08:00:00Z"
+    )
     assert {"pre-claim", "start=first-commit"} <= set(rec["quality_flags"])
     assert rec["elapsed_hours"] == Decimal("16.000000")  # 08:00 to 00:00 next day
     assert rec["claim_created_at"] == "2026-01-01T10:00:00Z"
 
 
 def test_claim_comment_with_a_changed_updated_at_is_flagged(tmp_path):
-    folder = make_raw(tmp_path, [issue(1)], comments={1: [claim(11, updated="2026-01-01T11:00:00Z")]})
+    folder = make_raw(
+        tmp_path, [issue(1)], comments={1: [claim(11, updated="2026-01-01T11:00:00Z")]}
+    )
     rec = run(folder, [1])["records"][0]
-    assert "claim-comment-edited" in rec["quality_flags"] and rec["claim_updated_at"] == "2026-01-01T11:00:00Z"
+    assert (
+        "claim-comment-edited" in rec["quality_flags"]
+        and rec["claim_updated_at"] == "2026-01-01T11:00:00Z"
+    )
 
 
 def test_three_link_channels(tmp_path):
     issues = [issue(1), issue(2), issue(3, closed="2026-01-03T00:00:00Z")]
     comments = {n: [claim(10 + n)] for n in (1, 2, 3)}
-    pulls = [pr(20, ref="issue-1"),                                   # branch
-             pr(21, body="This PR fixes #2 and more"),                # closing keyword
-             pr(22, merged="2026-01-02T23:59:30Z", ref="plain"),      # closing reference: 30 s before the close
-             pr(23, ref="unrelated", body="mentions #3 only")]        # no channel
-    timeline = {3: [{"event": "cross-referenced", "source": {"issue": {"number": 22, "pull_request": {}}}}]}
-    out = run(make_raw(tmp_path, issues, comments, pulls, timeline=timeline), [1, 2, 3])["records"]
+    pulls = [
+        pr(20, ref="issue-1"),  # branch
+        pr(21, body="This PR fixes #2 and more"),  # closing keyword
+        pr(
+            22, merged="2026-01-02T23:59:30Z", ref="plain"
+        ),  # closing reference: 30 s before the close
+        pr(23, ref="unrelated", body="mentions #3 only"),
+    ]  # no channel
+    timeline = {
+        3: [
+            {
+                "event": "cross-referenced",
+                "source": {"issue": {"number": 22, "pull_request": {}}},
+            }
+        ]
+    }
+    out = run(
+        make_raw(tmp_path, issues, comments, pulls, timeline=timeline), [1, 2, 3]
+    )["records"]
     by = {r["issue_number"]: r["merged_prs"] for r in out}
     assert [(p["number"], p["link_channel"]) for p in by[1]] == [(20, ["branch"])]
-    assert [(p["number"], p["link_channel"]) for p in by[2]] == [(21, ["closing_keyword"])]
-    assert [(p["number"], p["link_channel"]) for p in by[3]] == [(22, ["closing_reference"])]
+    assert [(p["number"], p["link_channel"]) for p in by[2]] == [
+        (21, ["closing_keyword"])
+    ]
+    assert [(p["number"], p["link_channel"]) for p in by[3]] == [
+        (22, ["closing_reference"])
+    ]
 
 
 def test_closing_reference_needs_the_timeline_and_the_close_time(tmp_path):
-    pulls = [pr(22, merged="2026-01-01T20:00:00Z", ref="plain")]  # merged 4 h before the close
-    timeline = {1: [{"event": "cross-referenced", "source": {"issue": {"number": 22, "pull_request": {}}}}]}
-    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}, pulls, timeline=timeline), [1])["records"][0]
+    pulls = [
+        pr(22, merged="2026-01-01T20:00:00Z", ref="plain")
+    ]  # merged 4 h before the close
+    timeline = {
+        1: [
+            {
+                "event": "cross-referenced",
+                "source": {"issue": {"number": 22, "pull_request": {}}},
+            }
+        ]
+    }
+    rec = run(
+        make_raw(tmp_path, [issue(1)], {1: [claim(11)]}, pulls, timeline=timeline), [1]
+    )["records"][0]
     assert rec["merged_prs"] == [] and "close-only" in rec["quality_flags"]
 
 
 def test_close_only_issue_is_its_own_population(tmp_path):
     rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}), [1])["records"][0]
-    assert rec["end_kind"] == "close" and rec["end_at"] == rec["closed_at"] and "close-only" in rec["quality_flags"]
+    assert (
+        rec["end_kind"] == "close"
+        and rec["end_at"] == rec["closed_at"]
+        and "close-only" in rec["quality_flags"]
+    )
     assert rec["elapsed_hours"] == Decimal("14.000000")
 
 
 def test_end_is_the_last_linked_merge_and_paths_are_kept(tmp_path):
-    pulls = [pr(10, merged="2026-01-01T20:00:00Z", ref="issue-1"), pr(11, merged="2026-01-01T22:00:00Z", ref="issue-1-b")]
-    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}, pulls, files={10: ["b.py", "a.py"]}), [1])["records"][0]
-    assert rec["end_at"] == "2026-01-01T22:00:00Z" and rec["end_kind"] == "last-linked-pr-merge"
+    pulls = [
+        pr(10, merged="2026-01-01T20:00:00Z", ref="issue-1"),
+        pr(11, merged="2026-01-01T22:00:00Z", ref="issue-1-b"),
+    ]
+    rec = run(
+        make_raw(
+            tmp_path, [issue(1)], {1: [claim(11)]}, pulls, files={10: ["b.py", "a.py"]}
+        ),
+        [1],
+    )["records"][0]
+    assert (
+        rec["end_at"] == "2026-01-01T22:00:00Z"
+        and rec["end_kind"] == "last-linked-pr-merge"
+    )
     assert rec["merged_prs"][0]["changed_paths"] == ["a.py", "b.py"]
     assert rec["elapsed_hours"] == Decimal("12.000000")
 
 
 def test_ambiguous_link_gives_a_null_authoritative_end(tmp_path):
     issues = [issue(1), issue(2)]
-    pulls = [pr(10, ref="issue-1", body="Closes #1 and closes #2")]  # one pull request closes two issues
-    out = run(make_raw(tmp_path, issues, {1: [claim(11)], 2: [claim(12)]}, pulls), [1, 2])["records"]
-    assert all(r["end_at"] is None and r["end_kind"] == "ambiguous-link" and r["elapsed_hours"] is None for r in out)
+    pulls = [
+        pr(10, ref="issue-1", body="Closes #1 and closes #2")
+    ]  # one pull request closes two issues
+    out = run(
+        make_raw(tmp_path, issues, {1: [claim(11)], 2: [claim(12)]}, pulls), [1, 2]
+    )["records"]
+    assert all(
+        r["end_at"] is None
+        and r["end_kind"] == "ambiguous-link"
+        and r["elapsed_hours"] is None
+        for r in out
+    )
     assert all("ambiguous-link" in r["quality_flags"] for r in out)
 
 
 def test_estimate_longer_than_the_claim_to_close_wall_clock_is_flagged(tmp_path):
     body = claim_body("40 hours")  # claim 10:00, close next day 00:00 = 14 h
-    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11, body=body)]}), [1])["records"][0]
-    assert "estimate-exceeds-wallclock" in rec["quality_flags"] and rec["claim_estimate_hours"] == Decimal("40")
+    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11, body=body)]}), [1])[
+        "records"
+    ][0]
+    assert "estimate-exceeds-wallclock" in rec["quality_flags"] and rec[
+        "claim_estimate_hours"
+    ] == Decimal("40")
 
 
 def test_claim_without_parseable_hours_is_rejected_with_a_reason_not_dropped(tmp_path):
     comments = {1: [claim(11, body=claim_body("a few days"))]}
     out = run(make_raw(tmp_path, [issue(1)], comments), [1])
     assert out["records"] == []
-    assert [(e["kind"], e["reason"], e["record_key"]) for e in out["ledger"]] == \
-        [("rejected", "claim-estimate-unparseable", f"{REPO}#1".lower())]
+    assert [(e["kind"], e["reason"], e["record_key"]) for e in out["ledger"]] == [
+        ("rejected", "claim-estimate-unparseable", f"{REPO}#1".lower())
+    ]
     assert "comments/comments-1-p*.json#11" == out["ledger"][0]["locator"]
 
 
 def test_an_estimate_range_is_kept_with_a_flag_and_no_single_hours_value(tmp_path):
     comments = {1: [claim(11, body=claim_body("3-5 hours (research)"))]}
     rec = run(make_raw(tmp_path, [issue(1)], comments), [1])["records"][0]
-    assert rec["claim_estimate_hours"] is None and "estimate-range" in rec["quality_flags"]
+    assert (
+        rec["claim_estimate_hours"] is None and "estimate-range" in rec["quality_flags"]
+    )
     assert rec["claim_estimate_source"].endswith("range 3-5 hours")
 
 
 def test_exclusions_each_get_one_policy_reason_and_the_sum_holds(tmp_path):
-    issues = [issue(1), issue(2, reason="not_planned"), issue(3, reason="duplicate"), issue(4)]
-    comments = {1: [claim(11)], 4: [{"id": 14, "created_at": "2026-01-01T01:00:00Z", "updated_at": "x",
-                                     "body": "plain", "user": {"type": "User"}}]}
+    issues = [
+        issue(1),
+        issue(2, reason="not_planned"),
+        issue(3, reason="duplicate"),
+        issue(4),
+    ]
+    comments = {
+        1: [claim(11)],
+        4: [
+            {
+                "id": 14,
+                "created_at": "2026-01-01T01:00:00Z",
+                "updated_at": "x",
+                "body": "plain",
+                "user": {"type": "User"},
+            }
+        ],
+    }
     out = run(make_raw(tmp_path, issues, comments), [1])
-    assert len(out["records"]) + len(out["ledger"]) == 4 == out["report"]["closed_issues"]
-    assert sorted((e["reason"]) for e in out["ledger"]) == ["duplicate", "no-claim-comment", "not-planned"]
+    assert (
+        len(out["records"]) + len(out["ledger"]) == 4 == out["report"]["closed_issues"]
+    )
+    assert sorted((e["reason"]) for e in out["ledger"]) == [
+        "duplicate",
+        "no-claim-comment",
+        "not-planned",
+    ]
     assert all(e["reason"] in POLICY["exclusion_reasons"] for e in out["ledger"])
-    assert {e["record_key"] for e in out["ledger"]} == {f"{REPO}#{n}".lower() for n in (2, 3, 4)}
+    assert {e["record_key"] for e in out["ledger"]} == {
+        f"{REPO}#{n}".lower() for n in (2, 3, 4)
+    }
 
 
 def test_re_claim_and_multiple_assignees_are_flagged_not_dropped(tmp_path):
     comments = {1: [claim(11), claim(12, at="2026-01-01T12:00:00Z")]}
-    timeline = {1: [{"event": "assigned", "assignee": {"login": "a"}}, {"event": "assigned", "assignee": {"login": "b"}}]}
-    rec = run(make_raw(tmp_path, [issue(1)], comments, timeline=timeline), [1])["records"][0]
+    timeline = {
+        1: [
+            {"event": "assigned", "assignee": {"login": "a"}},
+            {"event": "assigned", "assignee": {"login": "b"}},
+        ]
+    }
+    rec = run(make_raw(tmp_path, [issue(1)], comments, timeline=timeline), [1])[
+        "records"
+    ][0]
     assert {"re-claim", "multiple-assignees"} <= set(rec["quality_flags"])
     assert rec["claim_created_at"] == "2026-01-01T10:00:00Z"  # the first claim comment
 
@@ -186,7 +358,12 @@ def test_summary_file_cross_check(tmp_path):
     assert "summary-differs" in rec["quality_flags"]  # the claim comment says 8
     assert [s["kind"] for s in rec["sources"]][-1] == "issue_summary_file"
     (summaries / "1" / "issue-summary.md").write_text("- Effort estimate: 8 hours\n")
-    assert "summary-differs" not in run(simple(tmp_path / "again"), [1], summary_dir=summaries)["records"][0]["quality_flags"]
+    assert (
+        "summary-differs"
+        not in run(simple(tmp_path / "again"), [1], summary_dir=summaries)["records"][
+            0
+        ]["quality_flags"]
+    )
 
 
 def test_every_source_carries_a_content_hash(tmp_path):
@@ -196,21 +373,28 @@ def test_every_source_carries_a_content_hash(tmp_path):
 
 # ---- population guard ----
 
+
 def test_guard_fails_on_an_empty_population(tmp_path):
     with pytest.raises(records.PopulationGuardError):
         run(make_raw(tmp_path, [], {}, closed=[]), [])
 
 
-def test_guard_fails_on_a_listed_number_that_was_not_acquired_even_if_another_claim_was_acquired_unlisted(tmp_path):
+def test_guard_fails_on_a_listed_number_that_was_not_acquired_even_if_another_claim_was_acquired_unlisted(
+    tmp_path,
+):
     folder = make_raw(tmp_path, [issue(1), issue(2)], {1: [claim(11)], 2: [claim(12)]})
     with pytest.raises(records.PopulationGuardError, match="not acquired"):
         run(folder, [1, 99])  # 99 is listed but absent; 2 is acquired but unlisted
 
 
-def test_an_acquired_claimed_issue_missing_from_the_list_is_reported_not_an_error(tmp_path):
+def test_an_acquired_claimed_issue_missing_from_the_list_is_reported_not_an_error(
+    tmp_path,
+):
     folder = make_raw(tmp_path, [issue(1), issue(2)], {1: [claim(11)], 2: [claim(12)]})
     out = run(folder, [1])
-    assert out["report"]["claimed_acquired_not_listed"] == [2] and len(out["records"]) == 2
+    assert (
+        out["report"]["claimed_acquired_not_listed"] == [2] and len(out["records"]) == 2
+    )
 
 
 def test_missing_list_is_a_named_error(tmp_path):
@@ -218,13 +402,29 @@ def test_missing_list_is_a_named_error(tmp_path):
         run(simple(tmp_path), None)
 
 
-def test_list_is_read_from_survey_json_for_public_and_survey_local_json_for_non_public(tmp_path):
+def test_list_is_read_from_survey_json_for_public_and_survey_local_json_for_non_public(
+    tmp_path,
+):
     public = tmp_path / "survey.json"
     local = tmp_path / "survey-local.json"
-    public.write_text(json.dumps({"repositories": [{"repository": REPO, "claim_issue_numbers": [1, 2]}]}))
-    local.write_text(json.dumps({"repositories": [{"repository": "IronbellyOrg/priv", "claim_issue_numbers": [9]}]}))
+    public.write_text(
+        json.dumps(
+            {"repositories": [{"repository": REPO, "claim_issue_numbers": [1, 2]}]}
+        )
+    )
+    local.write_text(
+        json.dumps(
+            {
+                "repositories": [
+                    {"repository": "IronbellyOrg/priv", "claim_issue_numbers": [9]}
+                ]
+            }
+        )
+    )
     assert records.read_survey_numbers(REPO, "public", public, local) == [1, 2]
-    assert records.read_survey_numbers("IronbellyOrg/priv", "non_public", public, local) == [9]
+    assert records.read_survey_numbers(
+        "IronbellyOrg/priv", "non_public", public, local
+    ) == [9]
     with pytest.raises(records.PopulationGuardError, match="no claimed-issue list"):
         records.read_survey_numbers("IronbellyOrg/other", "non_public", public, local)
     with pytest.raises(records.PopulationGuardError, match="survey file missing"):
@@ -233,6 +433,7 @@ def test_list_is_read_from_survey_json_for_public_and_survey_local_json_for_non_
 
 # ---- schema ----
 
+
 def good(tmp_path):
     return run(simple(tmp_path), [1])["records"][0]
 
@@ -275,8 +476,13 @@ FLAG = "complexity-field-not-proven-at-create"
 
 
 def with_field(i, name="Medium", extra_fields=("Priority",)):
-    values = [{"issue_field_name": f, "single_select_option": {"name": "High"}} for f in extra_fields]
-    values.append({"issue_field_name": "Complexity", "single_select_option": {"name": name}})
+    values = [
+        {"issue_field_name": f, "single_select_option": {"name": "High"}}
+        for f in extra_fields
+    ]
+    values.append(
+        {"issue_field_name": "Complexity", "single_select_option": {"name": name}}
+    )
     return {**i, "issue_field_values": values}
 
 
@@ -285,36 +491,72 @@ def field_event(kind="issue_field_added", at="2026-01-01T00:00:05Z"):
 
 
 def field_record(tmp_path, events, **kw):
-    folder = make_raw(tmp_path, [with_field(issue(1), **kw)], {1: [claim(11)]}, timeline={1: events})
+    folder = make_raw(
+        tmp_path, [with_field(issue(1), **kw)], {1: [claim(11)]}, timeline={1: events}
+    )
     return run(folder, [1])["records"][0]
 
 
-def test_field_values_added_within_a_minute_of_creation_are_the_create_time_value(tmp_path):
-    rec = field_record(tmp_path, [field_event(at="2026-01-01T00:00:02Z"), field_event(at="2026-01-01T00:00:06Z")])
-    assert rec["create_time_complexity"] == "medium" and FLAG not in rec["quality_flags"]
-
-
-def test_a_field_first_set_a_month_later_is_not_a_create_time_value(tmp_path):  # the issue 289 shape
-    rec = field_record(tmp_path, [field_event(at="2026-01-31T00:00:00Z"), field_event(at="2026-01-31T00:00:00Z")])
+def test_field_values_added_within_a_minute_of_creation_are_the_create_time_value(
+    tmp_path,
+):
+    rec = field_record(
+        tmp_path,
+        [
+            field_event(at="2026-01-01T00:00:02Z"),
+            field_event(at="2026-01-01T00:00:06Z"),
+        ],
+    )
+    assert (
+        rec["create_time_complexity"] == "medium" and FLAG not in rec["quality_flags"]
+    )
+
+
+def test_a_field_first_set_a_month_later_is_not_a_create_time_value(
+    tmp_path,
+):  # the issue 289 shape
+    rec = field_record(
+        tmp_path,
+        [
+            field_event(at="2026-01-31T00:00:00Z"),
+            field_event(at="2026-01-31T00:00:00Z"),
+        ],
+    )
     assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]
 
 
-def test_a_later_change_remove_or_second_add_defeats_the_proof(tmp_path):  # the issue 517 shape
-    at_creation = [field_event(at="2026-01-01T00:00:02Z"), field_event(at="2026-01-01T00:00:03Z")]
-    for later in (field_event("issue_field_changed", "2026-01-05T00:00:00Z"),
-                  field_event("issue_field_removed", "2026-01-05T00:00:00Z"),
-                  field_event("issue_field_added", "2026-01-05T00:00:01Z")):
-        rec = field_record(tmp_path / later["event"] / later["created_at"][-9:-1].replace(":", ""),
-                           at_creation + [later])
-        assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"], later
+def test_a_later_change_remove_or_second_add_defeats_the_proof(
+    tmp_path,
+):  # the issue 517 shape
+    at_creation = [
+        field_event(at="2026-01-01T00:00:02Z"),
+        field_event(at="2026-01-01T00:00:03Z"),
+    ]
+    for later in (
+        field_event("issue_field_changed", "2026-01-05T00:00:00Z"),
+        field_event("issue_field_removed", "2026-01-05T00:00:00Z"),
+        field_event("issue_field_added", "2026-01-05T00:00:01Z"),
+    ):
+        rec = field_record(
+            tmp_path / later["event"] / later["created_at"][-9:-1].replace(":", ""),
+            at_creation + [later],
+        )
+        assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"], (
+            later
+        )
 
 
 def test_a_change_inside_the_first_minute_is_still_not_an_add(tmp_path):
-    rec = field_record(tmp_path, [field_event(at="2026-01-01T00:00:02Z"), field_event("issue_field_changed")])
+    rec = field_record(
+        tmp_path,
+        [field_event(at="2026-01-01T00:00:02Z"), field_event("issue_field_changed")],
+    )
     assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]
 
 
-def test_fewer_adds_than_current_fields_is_not_proven(tmp_path):  # the issue 326 shape: one field came later
+def test_fewer_adds_than_current_fields_is_not_proven(
+    tmp_path,
+):  # the issue 326 shape: one field came later
     rec = field_record(tmp_path, [field_event(at="2026-01-01T00:00:01Z")])
     assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]
 
@@ -325,7 +567,13 @@ def test_a_value_with_no_field_events_at_all_is_not_proven(tmp_path):
 
 
 def test_an_event_before_creation_is_not_a_create_time_event(tmp_path):
-    rec = field_record(tmp_path, [field_event(at="2025-12-31T23:59:59Z"), field_event(at="2026-01-01T00:00:02Z")])
+    rec = field_record(
+        tmp_path,
+        [
+            field_event(at="2025-12-31T23:59:59Z"),
+            field_event(at="2026-01-01T00:00:02Z"),
+        ],
+    )
     assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]
 
 
@@ -335,20 +583,34 @@ def test_no_complexity_field_leaves_it_null_without_a_flag(tmp_path):
     assert not [f for f in rec["quality_flags"] if f.startswith("complexity-field")]
 
 
-_RAW = sorted((Path(__file__).resolve().parents[1] / "dataset").glob("*/raw/IronbellyOrg__IronClaude"))
-STORED = _RAW[0] if _RAW else Path("/nonexistent")  # the pending folder or the finalized snapshot folder
+_RAW = sorted(
+    (REPO_ROOT / ".dev" / "estimation" / "dataset").glob(
+        "*/raw/IronbellyOrg__IronClaude"
+    )
+)
+STORED = (
+    _RAW[0] if _RAW else Path("/nonexistent")
+)  # the pending folder or the finalized snapshot folder
 
 
-@pytest.mark.skipif(not (STORED / "index").is_dir(), reason="the stored raw data is not present")
+@pytest.mark.skipif(
+    not (STORED / "index").is_dir(), reason="the stored raw data is not present"
+)
 def test_stored_issue_289_is_not_proven_at_create():
-    issue_289 = next(i for i in acquire.load_pages(STORED, "issues") if i.get("number") == 289)
+    issue_289 = next(
+        i for i in acquire.load_pages(STORED, "issues") if i.get("number") == 289
+    )
     timeline = acquire.load_pages(STORED, "timeline", "timeline-289-")
     assert records.create_time_complexity(issue_289, timeline) == (None, FLAG)
 
 
-def test_source_pages_of_a_pull_request_are_not_mixed_with_one_that_shares_its_number_prefix(tmp_path):
+def test_source_pages_of_a_pull_request_are_not_mixed_with_one_that_shares_its_number_prefix(
+    tmp_path,
+):
     pulls = [pr(9, ref="issue-1"), pr(90, ref="unrelated")]
-    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}, pulls), [1])["records"][0]
+    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}, pulls), [1])["records"][
+        0
+    ]
     detail = [s["locator"] for s in rec["sources"] if s["kind"] == "pull_detail"]
     assert detail == ["pull_detail/pull-9.json"]
     assert [p["number"] for p in rec["merged_prs"]] == [9]

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t2-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.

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
