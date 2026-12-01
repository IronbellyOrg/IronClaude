3431429f07be6e6c91eeb3971ca1dfa8471b555b
Review one task for spec compliance.

Task brief: ## Task 5: Build dataset records with start candidates, end and link channels

Depends on: Task 4

Create `.dev/estimation/tools/records.py` and `.dev/estimation/tools/test_records.py`. From the raw data it builds one record per closed issue in the field order of section 3.1 of ./source.md: schema version, record key, repository, number, URL, completion reason, issue type, the create-time Complexity field and the claim-time complexity, the claim-time effort estimate parsed from the claim comment's `Effort estimate` and `Complexity` lines with its source (and the summary file under `.dev/issues/<N>/issue-summary.md` of this checkout when it exists, as a cross-check only), claim comment `createdAt` and `updatedAt`, the claimant kind, the provisional start event with `start_kind` (claim comment or first commit of a linked pull request; Task 8 resolves the final start once transcript intervals exist), the merged pull requests with their link channel and changed paths, `closed_at`, the end event with `end_kind`, `elapsed_hours` from the provisional start, `subsystems` (null here; Task 11 fills it), quality flags and sources with content hashes. Rules: the earliest listed event is the start and the list order only names the event on a tie; a start before the claim comment carries the flag `pre-claim`; a claim comment whose `updatedAt` differs from `createdAt` is flagged; an issue with no linked merged pull request goes to the close-only population; an ambiguous link gives a null authoritative end; a record whose claim estimate exceeds its claim-to-close wall clock is flagged `estimate-exceeds-wallclock`; records that break the single-agent, pre-claim or re-claim assumptions are flagged, not dropped. Every exclusion and rejection gets exactly one reason from the policy list and a line in `rejects.jsonl` with its locator. A population guard fails the run with a named error when included plus excluded records are zero, or when, for any in-scope repository, a number of the list `claim_issue_numbers` is not among the claimed issues acquired by Task 4 (compared per repository by issue number; the list is read from `survey.json` for a public repository and from `survey-local.json` for a non-public one, both in the input folder of the build, which is `pending/` (dataset side) and `local/pending/` (local side) for the first build and `<dataset or local>/<first snapshot identifier>/` for the Task 11 rebuild, and a missing list of an in-scope repository stops the run with a named error) (N-2) (M-2); an acquired claimed issue that is not in the list is reported, not an error (C-007, N-3).

Acceptance criteria:
- T5.AC1: Tests cover: earliest-event start and tie naming; the `pre-claim`, `start=first-commit` and `updatedAt` flags; the three link channels; a close-only issue; an ambiguous link; the wall-clock flag; a claim comment with no parseable hours (rejected with a reason, never silently dropped); the population guard on an empty population, on a listed number that is not among the acquired claimed issues (fails) even when another claimed issue was acquired that is not listed, and on an acquired issue missing from the list (reported, no error) (C-007, N-3), on a non-public repository whose list is read from `survey-local.json`, and on a missing list (named error) (N-2).
- T5.AC2: Included plus excluded records equal the number of closed issues in the in-scope repositories for the run, and the test asserts the sum.
- T5.AC3: The schema test fails on a missing field, an unknown `schema_version` or a duplicate record key.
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
Start sha: 3431429f07be6e6c91eeb3971ca1dfa8471b555b
Diff against the start snapshot: diff --git a/.dev/estimation/tools/records.py b/.dev/estimation/tools/records.py
new file mode 100644
index 000000000..371e02b22
--- /dev/null
+++ b/.dev/estimation/tools/records.py
@@ -0,0 +1,330 @@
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
+from __future__ import annotations
+
+import hashlib
+import json
+import re
+import sys
+from datetime import datetime
+from decimal import Decimal
+from pathlib import Path
+
+try:
+    from tools import acquire
+except ImportError:  # run as a script
+    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+    from tools import acquire
+
+SCHEMA_VERSION = "1"
+FIELDS = (
+    "schema_version", "record_key", "repo", "issue_number", "issue_url", "completion_reason", "issue_type",
+    "create_time_complexity", "claim_complexity", "claim_estimate_hours", "claim_estimate_source",
+    "claim_created_at", "claim_updated_at", "claimant_kind", "start_at", "start_kind", "merged_prs",
+    "closed_at", "end_at", "end_kind", "elapsed_hours", "active_hours_by_threshold", "active_coverage",
+    "event_span_hours", "human_wait_hours_by_threshold", "interruption_hours_by_threshold",
+    "downtime_hours_by_threshold", "other_idle_hours_by_threshold", "subsystems", "quality_flags", "sources",
+)
+START_ORDER = ("claim_comment", "first_commit_of_linked_pull_request", "first_attributed_transcript_event",
+               "watcher_and_worker_events_where_a_source_exists")
+CLOSING_REFERENCE_WINDOW_SECONDS = 60
+
+_EFFORT = re.compile(r"^\s*[-*]\s*\*\*Effort estimate:\*\*\s*(.+?)\s*$", re.M | re.I)
+_COMPLEXITY = re.compile(r"^\s*[-*]\s*\*\*Complexity:\*\*\s*([A-Za-z-]+)", re.M | re.I)
+_HOURS = re.compile(r"(\d+(?:\.\d+)?)(?:\s*(?:-|to)\s*(\d+(?:\.\d+)?))?\s*hours?\b", re.I)
+_SUMMARY_EFFORT = re.compile(r"Effort estimate:\**\s*(\d+(?:\.\d+)?)\s*hours?", re.I)
+_BRANCH = re.compile(r"(?:^|[/_-])issue-(\d+)(?!\d)")
+_KEYWORD = re.compile(r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\b:?\s+(?:([\w.-]+/[\w.-]+))?#(\d+)", re.I)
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
+    return (Decimal((ts(b) - ts(a)).total_seconds()) / Decimal(3600)).quantize(Decimal("0.000001"))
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
+    for p in sorted((Path(folder) / kind).glob(f"{prefix}*.json")):
+        out.append((f"{kind}/{p.name}", p.with_name(p.name + ".sha256").read_text().strip()))
+    return out
+
+
+def reject(entry_list, repo, number, kind, reason, detail, locator, policy):
+    allowed = policy["rejection_reasons" if kind == "rejected" else "exclusion_reasons"]
+    if reason not in allowed:
+        raise RecordsError(f"reason not in policy.json: {reason}")
+    entry_list.append({"record_key": f"{repo}#{number}".lower(), "kind": kind, "reason": reason,
+                       "detail": detail, "locator": locator})
+
+
+def check_survey_list(repo, survey_numbers, claimed):
+    """Population guard against the survey list; returns the acquired claimed issues the list lacks."""
+    if survey_numbers is None:
+        raise PopulationGuardError(f"{repo}: the survey list of claimed issues is missing")
+    missing = sorted(set(survey_numbers) - set(claimed))
+    if missing:
+        raise PopulationGuardError(f"{repo}: listed claimed issues not acquired: {missing}")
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
+    issues = {i["number"]: i for i in acquire.load_pages(folder, "issues") if "pull_request" not in i}
+    merged = {p["number"]: p for p in acquire.load_pages(folder, "pulls") if p.get("merged_at")}
+    records, ledger = [], []
+    for number in closed_numbers:
+        issue = issues[number]
+        locator = f"issues/issues-p*.json#{number}"
+        reason = issue.get("state_reason")
+        if reason in ("not_planned", "duplicate"):
+            reject(ledger, repo, number, "excluded", reason.replace("_", "-"), f"state_reason {reason}", locator, policy)
+            continue
+        if number not in claimed_ids:
+            reject(ledger, repo, number, "excluded", "no-claim-comment", "no comment holds the claim marker",
+                   locator, policy)
+            continue
+        rec = build_record(repo, folder, issue, claimed_ids[number], merged, index, policy, summary_dir, ledger)
+        if rec is not None:
+            records.append(rec)
+    if not records and not ledger:
+        raise PopulationGuardError(f"{repo}: no included and no excluded records")
+    if len(records) + len(ledger) != len(closed_numbers):
+        raise PopulationGuardError(
+            f"{repo}: included {len(records)} + excluded {len(ledger)} != closed issues {len(closed_numbers)}")
+    keys = [r["record_key"] for r in records]
+    if len(keys) != len(set(keys)):
+        raise SchemaError("duplicate record key")
+    report = {"repository": repo, "closed_issues": len(closed_numbers), "included": len(records),
+              "excluded": len(ledger), "claimed_acquired_not_listed": unlisted}
+    return {"records": records, "ledger": ledger, "report": report}
+
+
+def build_record(repo, folder, issue, claim_ids, merged, index, policy, summary_dir, ledger):
+    number = issue["number"]
+    comments = acquire.load_pages(folder, "comments", f"comments-{number}-")
+    claims = sorted((c for c in comments if c["id"] in claim_ids), key=lambda c: (c["created_at"], c["id"]))
+    first = claims[0]
+    complexity, hours, rng, hours_text = parse_claim(first.get("body") or "")
+    flags = []
+    key = f"{repo}#{number}".lower()
+    comment_locator = f"comments/comments-{number}-p*.json#{first['id']}"
+    if hours is None and rng is None:
+        reject(ledger, repo, number, "rejected", "claim-estimate-unparseable",
+               f"no hours in the Effort estimate line: {hours_text!r}", comment_locator, policy)
+        return None
+    if rng is not None:
+        flags.append("estimate-range")
+    if len(claims) > 1:
+        flags.append("re-claim")
+    if first["updated_at"] != first["created_at"]:
+        flags.append("claim-comment-edited")
+    if issue["closed_at"] < issue["created_at"]:
+        reject(ledger, repo, number, "rejected", "impossible-event-order", "closed before created", comment_locator, policy)
+        return None
+    timeline = acquire.load_pages(folder, "timeline", f"timeline-{number}-")
+    timeline_prs = {e["source"]["issue"]["number"] for e in timeline
+                    if e.get("event") == "cross-referenced" and "pull_request" in (e.get("source") or {}).get("issue", {})}
+    assignees = {(e.get("assignee") or {}).get("login") for e in timeline if e.get("event") == "assigned"}
+    if len(assignees - {None}) > 1:
+        flags.append("multiple-assignees")
+    linked = {}
+    for n, pr in merged.items():
+        channels = link_channels(number, repo, pr, issue["closed_at"], timeline_prs)
+        if channels:
+            linked[n] = channels
+    known = set(index["closed_issues"])
+    shared = [n for n in linked if (_other_issue_numbers(merged[n], repo) & known) - {number}]
+    prs, first_commits, sources = [], [], []
+    for n in sorted(linked):
+        detail = acquire.load_pages(folder, "pull_detail", f"pull-{n}")[0]
+        files = acquire.load_pages(folder, "pull_files", f"files-{n}-")
+        commits = acquire.load_pages(folder, "pull_commits", f"commits-{n}-")
+        flag = index["pull_requests"][str(n)]["files_truncated"]
+        if flag and "files_truncated" not in flags:
+            flags.append("files_truncated")
+        dates = [c["commit"]["author"]["date"] for c in commits if (c.get("commit") or {}).get("author", {}).get("date")]
+        if dates:
+            first_commits.append(min(dates))
+        prs.append({"number": n, "url": detail.get("html_url"), "merged_at": merged[n]["merged_at"],
+                    "link_channel": linked[n], "changed_paths": sorted(f["filename"] for f in files)})
+        for kind, prefix in (("pull_detail", f"pull-{n}"), ("pull_files", f"files-{n}-"), ("pull_commits", f"commits-{n}-")):
+            sources += [{"kind": kind, "locator": loc, "content_hash": h} for loc, h in page_hashes(folder, kind, prefix)]
+    sources.insert(0, {"kind": "claim_comment", "locator": comment_locator,
+                       "content_hash": page_hashes(folder, "comments", f"comments-{number}-")[0][1]})
+    sources.insert(0, {"kind": "issue", "locator": f"issues/issues-p*.json#{number}",
+                       "content_hash": hashlib.sha256(json.dumps(issue, sort_keys=True).encode()).hexdigest()})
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
+        reject(ledger, repo, number, "rejected", "negative-duration",
+               f"end {end_at} is before start {start_at}", comment_locator, policy)
+        return None
+    if hours is not None and hours > hours_between(first["created_at"], issue["closed_at"]):
+        flags.append("estimate-exceeds-wallclock")
+    summary = cross_check_summary(summary_dir, number, hours)
+    if summary:
+        sources.append(summary["source"])
+        if summary["differs"]:
+            flags.append("summary-differs")
+    source_text = f"claim-comment:{first['id']}" if rng is None else \
+        f"claim-comment:{first['id']} range {rng[0]}-{rng[1]} hours"
+    rec = {
+        "schema_version": SCHEMA_VERSION, "record_key": key, "repo": repo, "issue_number": number,
+        "issue_url": issue.get("html_url"), "completion_reason": issue.get("state_reason") or "unspecified",
+        "issue_type": (issue.get("type") or {}).get("name"), "create_time_complexity": None,
+        "claim_complexity": complexity, "claim_estimate_hours": hours, "claim_estimate_source": source_text,
+        "claim_created_at": first["created_at"], "claim_updated_at": first["updated_at"],
+        "claimant_kind": ((first.get("user") or {}).get("type") or "unknown").lower(),
+        "start_at": start_at, "start_kind": start_kind, "merged_prs": prs, "closed_at": issue["closed_at"],
+        "end_at": end_at, "end_kind": end_kind,
+        "elapsed_hours": hours_between(start_at, end_at) if end_at else None,
+        "active_hours_by_threshold": None, "active_coverage": None, "event_span_hours": None,
+        "human_wait_hours_by_threshold": None, "interruption_hours_by_threshold": None,
+        "downtime_hours_by_threshold": None, "other_idle_hours_by_threshold": None, "subsystems": None,
+        "quality_flags": sorted(set(flags)), "sources": sources,
+    }
+    validate_record(rec)
+    return rec
+
+
+def _other_issue_numbers(pr, repo):
+    """Issue numbers the pull request names by keyword or branch (to detect a pull request shared by issues)."""
+    nums = {int(i) for t, i in _KEYWORD.findall(pr.get("body") or "") if not t or t.lower() == repo.lower()}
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
+    return {"differs": differs, "source": {"kind": "issue_summary_file", "locator": f".dev/issues/{number}/issue-summary.md",
+                                           "content_hash": hashlib.sha256(data).hexdigest()}}
+
+
+def validate_record(rec):
+    missing = [f for f in FIELDS if f not in rec]
+    extra = [k for k in rec if k not in FIELDS]
+    if missing or extra:
+        raise SchemaError(f"fields differ from the schema: missing {missing}, unknown {extra}")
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
diff --git a/.dev/estimation/tools/test_records.py b/.dev/estimation/tools/test_records.py
new file mode 100644
index 000000000..0902357ea
--- /dev/null
+++ b/.dev/estimation/tools/test_records.py
@@ -0,0 +1,269 @@
+import json
+from decimal import Decimal
+from pathlib import Path
+
+import pytest
+
+from tools import acquire, records
+
+REPO = "IronbellyOrg/IronClaude"
+POLICY = json.loads((Path(__file__).resolve().parents[1] / "policy.json").read_text())
+
+
+def claim_body(hours="8 hours", complexity="medium"):
+    return f"## Claimed\n\n- **Effort estimate:** {hours}\n- **Complexity:** {complexity}\n\n<!-- sc:issue:claim -->"
+
+
+def issue(n, created="2026-01-01T00:00:00Z", closed="2026-01-02T00:00:00Z", reason="completed", comments=1, typ="Feature"):
+    return {"number": n, "html_url": f"https://github.com/{REPO}/issues/{n}", "created_at": created,
+            "closed_at": closed, "state_reason": reason, "comments": comments, "type": {"name": typ}}
+
+
+def claim(cid, at="2026-01-01T10:00:00Z", body=None, updated=None, user="User"):
+    return {"id": cid, "created_at": at, "updated_at": updated or at, "body": body or claim_body(),
+            "user": {"type": user}}
+
+
+def pr(n, merged="2026-01-02T00:00:00Z", ref="x", body=""):
+    return {"number": n, "merged_at": merged, "head": {"ref": ref}, "body": body, "html_url": f"https://x/pull/{n}"}
+
+
+def make_raw(tmp_path, issues, comments=None, pulls=(), commits=None, files=None, timeline=None,
+             closed=None, truncated=()):
+    """Store a synthetic raw folder with acquire.Store (so pages carry their hashes)."""
+    root = tmp_path / "estimation"
+    store = acquire.Store(root, {REPO: "public"})
+    comments, commits, files, timeline = comments or {}, commits or {}, files or {}, timeline or {}
+    store.put(REPO, "issues", "issues-p001", issues)
+    for n, cs in comments.items():
+        store.put(REPO, "comments", f"comments-{n}-p001", cs)
+    store.put(REPO, "pulls", "pulls-list-p001", list(pulls))
+    for n, ev in timeline.items():
+        store.put(REPO, "timeline", f"timeline-{n}-p001", ev)
+    expanded = {}
+    for p in pulls:
+        n = p["number"]
+        store.put(REPO, "pull_detail", f"pull-{n}", {"number": n, "html_url": p["html_url"]})
+        store.put(REPO, "pull_files", f"files-{n}-p001", [{"filename": f} for f in files.get(n, ["a.py"])])
+        store.put(REPO, "pull_commits", f"commits-{n}-p001",
+                  [{"sha": "s", "commit": {"author": {"date": d}, "committer": {"date": d}}}
+                   for d in commits.get(n, ["2026-01-01T12:00:00Z"])])
+        expanded[str(n)] = {"files_truncated": n in truncated}
+    claimed = {str(n): [c["id"] for c in cs if "sc:issue:claim" in c["body"]]
+               for n, cs in comments.items() if any("sc:issue:claim" in c["body"] for c in cs)}
+    index = {"closed_issues": closed or sorted(i["number"] for i in issues), "claimed_issues": claimed,
+             "pull_requests": expanded}
+    store.put(REPO, "index", "index", index)
+    return store.folder(REPO)
+
+
+def run(folder, listed, **kw):
+    return records.build(REPO, folder, listed, POLICY, **kw)
+
+
+def simple(tmp_path, **kw):
+    """Issue 1: claimed 10:00, one merged PR (#10, branch issue-1), merged and closed on 2026-01-02."""
+    return make_raw(tmp_path, [issue(1)], comments={1: [claim(11)]}, pulls=[pr(10, ref="me/issue-1-x")], **kw)
+
+
+def test_start_is_the_earliest_event_and_a_tie_names_the_listed_first(tmp_path):
+    folder = simple(tmp_path, commits={10: ["2026-01-01T10:00:00Z"]})  # first commit == claim time
+    rec = run(folder, [1])["records"][0]
+    assert rec["start_kind"] == "claim_comment" and rec["start_at"] == "2026-01-01T10:00:00Z"
+    assert "pre-claim" not in rec["quality_flags"]
+
+
+def test_pre_claim_and_first_commit_start_flags(tmp_path):
+    folder = simple(tmp_path, commits={10: ["2026-01-01T08:00:00Z", "2026-01-01T09:00:00Z"]})
+    rec = run(folder, [1])["records"][0]
+    assert rec["start_kind"] == "first_commit_of_linked_pull_request" and rec["start_at"] == "2026-01-01T08:00:00Z"
+    assert {"pre-claim", "start=first-commit"} <= set(rec["quality_flags"])
+    assert rec["elapsed_hours"] == Decimal("16.000000")  # 08:00 to 00:00 next day
+    assert rec["claim_created_at"] == "2026-01-01T10:00:00Z"
+
+
+def test_claim_comment_with_a_changed_updated_at_is_flagged(tmp_path):
+    folder = make_raw(tmp_path, [issue(1)], comments={1: [claim(11, updated="2026-01-01T11:00:00Z")]})
+    rec = run(folder, [1])["records"][0]
+    assert "claim-comment-edited" in rec["quality_flags"] and rec["claim_updated_at"] == "2026-01-01T11:00:00Z"
+
+
+def test_three_link_channels(tmp_path):
+    issues = [issue(1), issue(2), issue(3, closed="2026-01-03T00:00:00Z")]
+    comments = {n: [claim(10 + n)] for n in (1, 2, 3)}
+    pulls = [pr(20, ref="issue-1"),                                   # branch
+             pr(21, body="This PR fixes #2 and more"),                # closing keyword
+             pr(22, merged="2026-01-02T23:59:30Z", ref="plain"),      # closing reference: 30 s before the close
+             pr(23, ref="unrelated", body="mentions #3 only")]        # no channel
+    timeline = {3: [{"event": "cross-referenced", "source": {"issue": {"number": 22, "pull_request": {}}}}]}
+    out = run(make_raw(tmp_path, issues, comments, pulls, timeline=timeline), [1, 2, 3])["records"]
+    by = {r["issue_number"]: r["merged_prs"] for r in out}
+    assert [(p["number"], p["link_channel"]) for p in by[1]] == [(20, ["branch"])]
+    assert [(p["number"], p["link_channel"]) for p in by[2]] == [(21, ["closing_keyword"])]
+    assert [(p["number"], p["link_channel"]) for p in by[3]] == [(22, ["closing_reference"])]
+
+
+def test_closing_reference_needs_the_timeline_and_the_close_time(tmp_path):
+    pulls = [pr(22, merged="2026-01-01T20:00:00Z", ref="plain")]  # merged 4 h before the close
+    timeline = {1: [{"event": "cross-referenced", "source": {"issue": {"number": 22, "pull_request": {}}}}]}
+    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}, pulls, timeline=timeline), [1])["records"][0]
+    assert rec["merged_prs"] == [] and "close-only" in rec["quality_flags"]
+
+
+def test_close_only_issue_is_its_own_population(tmp_path):
+    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}), [1])["records"][0]
+    assert rec["end_kind"] == "close" and rec["end_at"] == rec["closed_at"] and "close-only" in rec["quality_flags"]
+    assert rec["elapsed_hours"] == Decimal("14.000000")
+
+
+def test_end_is_the_last_linked_merge_and_paths_are_kept(tmp_path):
+    pulls = [pr(10, merged="2026-01-01T20:00:00Z", ref="issue-1"), pr(11, merged="2026-01-01T22:00:00Z", ref="issue-1-b")]
+    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}, pulls, files={10: ["b.py", "a.py"]}), [1])["records"][0]
+    assert rec["end_at"] == "2026-01-01T22:00:00Z" and rec["end_kind"] == "last-linked-pr-merge"
+    assert rec["merged_prs"][0]["changed_paths"] == ["a.py", "b.py"]
+    assert rec["elapsed_hours"] == Decimal("12.000000")
+
+
+def test_ambiguous_link_gives_a_null_authoritative_end(tmp_path):
+    issues = [issue(1), issue(2)]
+    pulls = [pr(10, ref="issue-1", body="Closes #1 and closes #2")]  # one pull request closes two issues
+    out = run(make_raw(tmp_path, issues, {1: [claim(11)], 2: [claim(12)]}, pulls), [1, 2])["records"]
+    assert all(r["end_at"] is None and r["end_kind"] == "ambiguous-link" and r["elapsed_hours"] is None for r in out)
+    assert all("ambiguous-link" in r["quality_flags"] for r in out)
+
+
+def test_estimate_longer_than_the_claim_to_close_wall_clock_is_flagged(tmp_path):
+    body = claim_body("40 hours")  # claim 10:00, close next day 00:00 = 14 h
+    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11, body=body)]}), [1])["records"][0]
+    assert "estimate-exceeds-wallclock" in rec["quality_flags"] and rec["claim_estimate_hours"] == Decimal("40")
+
+
+def test_claim_without_parseable_hours_is_rejected_with_a_reason_not_dropped(tmp_path):
+    comments = {1: [claim(11, body=claim_body("a few days"))]}
+    out = run(make_raw(tmp_path, [issue(1)], comments), [1])
+    assert out["records"] == []
+    assert [(e["kind"], e["reason"], e["record_key"]) for e in out["ledger"]] == \
+        [("rejected", "claim-estimate-unparseable", f"{REPO}#1".lower())]
+    assert "comments/comments-1-p*.json#11" == out["ledger"][0]["locator"]
+
+
+def test_an_estimate_range_is_kept_with_a_flag_and_no_single_hours_value(tmp_path):
+    comments = {1: [claim(11, body=claim_body("3-5 hours (research)"))]}
+    rec = run(make_raw(tmp_path, [issue(1)], comments), [1])["records"][0]
+    assert rec["claim_estimate_hours"] is None and "estimate-range" in rec["quality_flags"]
+    assert rec["claim_estimate_source"].endswith("range 3-5 hours")
+
+
+def test_exclusions_each_get_one_policy_reason_and_the_sum_holds(tmp_path):
+    issues = [issue(1), issue(2, reason="not_planned"), issue(3, reason="duplicate"), issue(4)]
+    comments = {1: [claim(11)], 4: [{"id": 14, "created_at": "2026-01-01T01:00:00Z", "updated_at": "x",
+                                     "body": "plain", "user": {"type": "User"}}]}
+    out = run(make_raw(tmp_path, issues, comments), [1])
+    assert len(out["records"]) + len(out["ledger"]) == 4 == out["report"]["closed_issues"]
+    assert sorted((e["reason"]) for e in out["ledger"]) == ["duplicate", "no-claim-comment", "not-planned"]
+    assert all(e["reason"] in POLICY["exclusion_reasons"] for e in out["ledger"])
+    assert {e["record_key"] for e in out["ledger"]} == {f"{REPO}#{n}".lower() for n in (2, 3, 4)}
+
+
+def test_re_claim_and_multiple_assignees_are_flagged_not_dropped(tmp_path):
+    comments = {1: [claim(11), claim(12, at="2026-01-01T12:00:00Z")]}
+    timeline = {1: [{"event": "assigned", "assignee": {"login": "a"}}, {"event": "assigned", "assignee": {"login": "b"}}]}
+    rec = run(make_raw(tmp_path, [issue(1)], comments, timeline=timeline), [1])["records"][0]
+    assert {"re-claim", "multiple-assignees"} <= set(rec["quality_flags"])
+    assert rec["claim_created_at"] == "2026-01-01T10:00:00Z"  # the first claim comment
+
+
+def test_files_truncated_pull_request_flags_the_record(tmp_path):
+    rec = run(simple(tmp_path, truncated=(10,)), [1])["records"][0]
+    assert "files_truncated" in rec["quality_flags"]
+
+
+def test_summary_file_cross_check(tmp_path):
+    summaries = tmp_path / "issues"
+    (summaries / "1").mkdir(parents=True)
+    (summaries / "1" / "issue-summary.md").write_text("- Effort estimate: 6 hours\n")
+    rec = run(simple(tmp_path), [1], summary_dir=summaries)["records"][0]
+    assert "summary-differs" in rec["quality_flags"]  # the claim comment says 8
+    assert [s["kind"] for s in rec["sources"]][-1] == "issue_summary_file"
+    (summaries / "1" / "issue-summary.md").write_text("- Effort estimate: 8 hours\n")
+    assert "summary-differs" not in run(simple(tmp_path / "again"), [1], summary_dir=summaries)["records"][0]["quality_flags"]
+
+
+def test_every_source_carries_a_content_hash(tmp_path):
+    rec = run(simple(tmp_path), [1])["records"][0]
+    assert rec["sources"] and all(len(s["content_hash"]) == 64 for s in rec["sources"])
+
+
+# ---- population guard ----
+
+def test_guard_fails_on_an_empty_population(tmp_path):
+    with pytest.raises(records.PopulationGuardError):
+        run(make_raw(tmp_path, [], {}, closed=[]), [])
+
+
+def test_guard_fails_on_a_listed_number_that_was_not_acquired_even_if_another_claim_was_acquired_unlisted(tmp_path):
+    folder = make_raw(tmp_path, [issue(1), issue(2)], {1: [claim(11)], 2: [claim(12)]})
+    with pytest.raises(records.PopulationGuardError, match="not acquired"):
+        run(folder, [1, 99])  # 99 is listed but absent; 2 is acquired but unlisted
+
+
+def test_an_acquired_claimed_issue_missing_from_the_list_is_reported_not_an_error(tmp_path):
+    folder = make_raw(tmp_path, [issue(1), issue(2)], {1: [claim(11)], 2: [claim(12)]})
+    out = run(folder, [1])
+    assert out["report"]["claimed_acquired_not_listed"] == [2] and len(out["records"]) == 2
+
+
+def test_missing_list_is_a_named_error(tmp_path):
+    with pytest.raises(records.PopulationGuardError, match="missing"):
+        run(simple(tmp_path), None)
+
+
+def test_list_is_read_from_survey_json_for_public_and_survey_local_json_for_non_public(tmp_path):
+    public = tmp_path / "survey.json"
+    local = tmp_path / "survey-local.json"
+    public.write_text(json.dumps({"repositories": [{"repository": REPO, "claim_issue_numbers": [1, 2]}]}))
+    local.write_text(json.dumps({"repositories": [{"repository": "IronbellyOrg/priv", "claim_issue_numbers": [9]}]}))
+    assert records.read_survey_numbers(REPO, "public", public, local) == [1, 2]
+    assert records.read_survey_numbers("IronbellyOrg/priv", "non_public", public, local) == [9]
+    with pytest.raises(records.PopulationGuardError, match="no claimed-issue list"):
+        records.read_survey_numbers("IronbellyOrg/other", "non_public", public, local)
+    with pytest.raises(records.PopulationGuardError, match="survey file missing"):
+        records.read_survey_numbers(REPO, "public", tmp_path / "none.json", local)
+
+
+# ---- schema ----
+
+def good(tmp_path):
+    return run(simple(tmp_path), [1])["records"][0]
+
+
+def test_schema_accepts_a_built_record_with_every_field_in_order(tmp_path):
+    rec = good(tmp_path)
+    assert tuple(rec) == records.FIELDS
+    assert records.validate_dataset([rec]) == 1
+
+
+def test_schema_fails_on_a_missing_field(tmp_path):
+    rec = good(tmp_path)
+    del rec["start_kind"]
+    with pytest.raises(records.SchemaError, match="missing"):
+        records.validate_record(rec)
+
+
+def test_schema_fails_on_an_unknown_field_and_an_unknown_version(tmp_path):
+    rec = good(tmp_path)
+    with pytest.raises(records.SchemaError, match="unknown"):
+        records.validate_record({**rec, "extra": 1})
+    with pytest.raises(records.SchemaError, match="schema_version"):
+        records.validate_record({**rec, "schema_version": "2"})
+
+
+def test_schema_fails_on_a_duplicate_record_key(tmp_path):
+    rec = good(tmp_path)
+    with pytest.raises(records.SchemaError, match="duplicate"):
+        records.validate_dataset([rec, dict(rec)])
+
+
+def test_a_reason_outside_policy_is_refused():
+    with pytest.raises(records.RecordsError):
+        records.reject([], REPO, 1, "excluded", "made-up-reason", "x", "y", POLICY)
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-test.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-test.log
new file mode 100644
index 000000000..9c76a2abe
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-test.log
@@ -0,0 +1,16 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-721
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 111 items
+
+.dev/estimation/tools/test_acquire.py ......................             [ 19%]
+.dev/estimation/tools/test_gh_calls.py ..........................        [ 43%]
+.dev/estimation/tools/test_records.py ..........................         [ 66%]
+.dev/estimation/tools/test_survey.py ...........                         [ 76%]
+.dev/estimation/tools/test_visibility.py ..........................      [100%]
+
+============================= 111 passed in 1.09s ==============================
+All checks passed!
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.txt b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.txt
new file mode 100644
index 000000000..096d170dc
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.txt
@@ -0,0 +1,3 @@
+IronbellyOrg/IronClaude {'repository': 'IronbellyOrg/IronClaude', 'closed_issues': 198, 'included': 55, 'excluded': 143, 'claimed_acquired_not_listed': []} {'estimate-exceeds-wallclock': 29, 'multiple-assignees': 3, 'claim-comment-edited': 1, 'close-only': 5, 'ambiguous-link': 2, 'pre-claim': 3, 'start=first-commit': 3, 're-claim': 1} {('excluded', 'no-claim-comment'): 61, ('excluded', 'not-planned'): 81, ('excluded', 'duplicate'): 1} Counter({'last-linked-pr-merge': 48, 'close': 5, 'ambiguous-link': 2})
+<non-public repository> {'repository': '<non-public repository>', 'closed_issues': 92, 'included': 7, 'excluded': 85, 'claimed_acquired_not_listed': []} {'estimate-exceeds-wallclock': 1, 'ambiguous-link': 1} {('excluded', 'no-claim-comment'): 78, ('excluded', 'not-planned'): 6, ('excluded', 'duplicate'): 1} Counter({'last-linked-pr-merge': 6, 'ambiguous-link': 1})
+<non-public repository> {'repository': '<non-public repository>', 'closed_issues': 1, 'included': 0, 'excluded': 1, 'claimed_acquired_not_listed': []} {} {('excluded', 'not-planned'): 1} Counter()
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.py b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.py
new file mode 100644
index 000000000..37177bbec
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.py
@@ -0,0 +1,15 @@
+import json, sys, collections
+from pathlib import Path
+sys.path.insert(0, ".dev/estimation")
+from tools import records
+policy = json.loads(Path(".dev/estimation/policy.json").read_text())
+E = Path(".dev/estimation")
+for repo, folder, listfile in (("IronbellyOrg/IronClaude", E/"dataset/pending/raw/IronbellyOrg__IronClaude", E/"dataset/pending/survey.json"),
+                               ("<non-public repository>", E/"local/pending/raw/<non-public repository>", E/"local/pending/survey-local.json"),
+                               ("<non-public repository>", E/"local/pending/raw/<non-public repository>", E/"local/pending/survey-local.json")):
+    survey = json.loads(listfile.read_text())
+    nums = [r for r in survey["repositories"] if r["repository"] == repo][0].get("claim_issue_numbers")
+    out = records.build(repo, folder, nums, policy, summary_dir=".dev/issues" if repo.endswith("IronClaude") else None)
+    flags = collections.Counter(f for r in out["records"] for f in r["quality_flags"])
+    reasons = collections.Counter((e["kind"], e["reason"]) for e in out["ledger"])
+    print(repo, out["report"], dict(flags), dict(reasons), collections.Counter(r["end_kind"] for r in out["records"]))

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
