c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7
Review one task for spec compliance.

Task brief: ## Task 4: Scan each text once, and stop reading pull requests past the iteration

C-0827: in `candidate_pairs` of `scripts/lib/links.py`, collect the keys and `#n` references of each text in one scan and look them up, keeping the same matching rules. C-0828: in `read_pulls` of `scripts/lib/snapshot.py`, read the open pull requests in one paginated call and the closed ones page by page, newest update first, stopping at the first page that is short or whose last update is before the start date, and merge the two by number with the closed copy winning. Teach the fake GitHub of `snapworld.py` the `state`, `page` and `per_page` of these calls and give its pull requests `updated_at`.

Covers: REQ-1778002

Acceptance criteria:
- A test compares the reference pairs for texts with a key, a longer number, a key inside a word, `#n`, `owner/repo#n` and `##n` before and after: the same pairs.
- A test with more than one page of old closed pull requests asks for no page after the first old one, and keeps every open and every recently merged one; it fails on the unchanged code.
- A pull request returned by both calls is kept once.
- `test_checks_cards_buckets_links.py`, `test_blocked_by_read.py` and `test_pull_and_refresh.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253
AC ids: T4.AC1 onward, in the order of the acceptance criteria.
Global constraints: ## Constraints

- This plan is part 3 of 3 and delivers one pull request. Part 3 is C-0726, C-0823, C-0824, C-0826, C-0827, C-0828, C-0829, C-0862 and C-0863. Parts 1 and 2 merged as pull requests 2032 and 2038.
- The security finding C-0861 stays open and documented; nothing is built for it.
- No sub-issue and no follow-up issue is filed. The pull request refers to the issue with "Refs", never with a closing word.
- Edit under `src/superclaude/` only, then `make sync-dev`. Nothing under `.claude/` is staged. No new dependency; the skill scripts stay standard library only.
- No file format a later step or another skill reads changes its meaning. A run folder made today stays usable; the only step it may have to repeat is `plan-writes`.
- Exit codes keep their meaning.
- The full `make test` is not run locally; the hosted checks are the full gate.

Paths below are under `src/superclaude/skills/sc-iteration-plan-protocol/`; tests are under `tests/skills/iteration_plan/`.
Start sha: c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7
Diff against the start snapshot: (paths are in the working tree at the repository root)
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T4/sc-iteration-plan-protocol/scripts/lib/links.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/links.py
--- /tmp/ic1778/p3/snap/T4/sc-iteration-plan-protocol/scripts/lib/links.py	2026-12-27 19:47:17.882700038 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/links.py	2026-12-27 19:47:18.447712018 +0000
@@ -62,6 +62,10 @@
     return m.group(1) if m else ""
 
 
+REF_KEY = re.compile(r"(?<![\w-])[A-Z][A-Z0-9]{1,7}-[0-9]+(?![0-9])")
+REF_NUMBER = re.compile(r"(?<![\w/#])#([0-9]+)(?![0-9])")
+
+
 def candidate_pairs(
     keys: list[str], titles: dict, texts: dict, cards_by_key: dict
 ) -> dict[tuple, set]:
@@ -82,16 +86,12 @@
                 item = item.split(":", 1)[0].strip()
                 if KEY.fullmatch(item):
                     add(k, item, "card")
-        prefix = keymod.parse_key(k)[0]
-        for other in keys:
-            if other == k:
-                continue
-            n = keymod.parse_key(other)[1]
-            if re.search(rf"(?<![\w-]){re.escape(other)}(?!\d)", texts.get(k, "")) or (
-                keymod.parse_key(other)[0] == prefix
-                and re.search(rf"(?<![\w/#])#{n}(?!\d)", texts.get(k, ""))
-            ):
-                add(k, other, "reference")
+        # one scan of the text, then a look-up: a search per pair grows with the square of the issue count
+        text, prefix = texts.get(k, ""), keymod.parse_key(k)[0]
+        for other in REF_KEY.findall(text):
+            add(k, other, "reference")
+        for number in REF_NUMBER.findall(text):
+            add(k, f"{prefix}-{number}", "reference")
     for i, a in enumerate(keys):
         for b in keys[i + 1 :]:
             if len(words[a] & words[b]) >= TITLE_WORDS:
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T4/sc-iteration-plan-protocol/scripts/lib/snapshot.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py
--- /tmp/ic1778/p3/snap/T4/sc-iteration-plan-protocol/scripts/lib/snapshot.py	2026-12-27 19:47:17.882700038 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py	2026-12-27 19:47:28.757930713 +0000
@@ -76,16 +76,28 @@
 
 def read_pulls(g: ghmod.Gh, repo: str, since: date) -> list[dict]:
     """Pull requests that are open, or merged on or after `since` (the day the ending iteration began)."""
-    rows = (
-        g.api_json(
-            f"repos/{repo}/pulls?state=all&sort=updated&direction=desc&per_page=100",
-            paginate=True,
-        )
-        or []
+    open_rows = (
+        g.api_json(f"repos/{repo}/pulls?state=open&per_page=100", paginate=True) or []
     )
+    by_number = {p["number"]: p for p in open_rows}
+    page = 1
+    while (
+        True
+    ):  # newest update first: a page ending before `since` is the last useful one
+        rows = (
+            g.api_json(
+                f"repos/{repo}/pulls?state=closed&sort=updated&direction=desc&per_page=100&page={page}"
+            )
+            or []
+        )
+        by_number.update({p["number"]: p for p in rows})  # the closed copy wins
+        oldest = str(rows[-1].get("updated_at") or "")[:10] if rows else ""
+        if len(rows) < 100 or oldest < since.isoformat():
+            break
+        page += 1
     keep = [
         p
-        for p in rows
+        for p in by_number.values()
         if p.get("state") == "open"
         or (p.get("merged_at") and str(p["merged_at"])[:10] >= since.isoformat())
     ]
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T4/iteration_plan/snapworld.py tests/skills/iteration_plan/snapworld.py
--- /tmp/ic1778/p3/snap/T4/iteration_plan/snapworld.py	2026-12-27 19:47:18.036703303 +0000
+++ tests/skills/iteration_plan/snapworld.py	2026-12-27 19:47:28.849932665 +0000
@@ -54,6 +54,7 @@
         "body": body,
         "state": "closed" if merged else state_,
         "merged_at": "2026-12-05T10:00:00Z" if merged else None,
+        "updated_at": "2026-12-05T10:00:00Z",
         "head": {"ref": head},
         "base": {"ref": base},
     }
@@ -236,12 +237,28 @@
             )
         path = next(a for a in args[1:] if not a.startswith("-"))
         paged = "--paginate" in args
-        m = re.match(r"repos/([^/]+/[^/?]+)/(issues|pulls|branches)\?", path)
+        m = re.match(r"repos/([^/]+/[^/?]+)/pulls\?(.*)$", path)
+        if m:
+            repo, query = (
+                m.group(1),
+                dict(p.split("=", 1) for p in m.group(2).split("&")),
+            )
+            rows = [
+                copy.deepcopy(p)
+                for p in self.pulls[repo]
+                if query.get("state") in (p["state"], "all")
+            ]
+            if query.get("sort") == "updated":
+                rows.sort(key=lambda p: p.get("updated_at", ""), reverse=True)
+            if paged:
+                return gh.Result(0, json.dumps([rows]))
+            size, page = int(query.get("per_page", 30)), int(query.get("page", 1))
+            return gh.Result(0, json.dumps(rows[size * (page - 1) : size * page]))
+        m = re.match(r"repos/([^/]+/[^/?]+)/(issues|branches)\?", path)
         if m and paged:
             repo, kind = m.groups()
             data = {
                 "issues": self.issues,
-                "pulls": self.pulls,
                 "branches": self.branches,
             }[kind][repo]
             payload = (
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T4/iteration_plan/test_checks_cards_buckets_links.py tests/skills/iteration_plan/test_checks_cards_buckets_links.py
--- /tmp/ic1778/p3/snap/T4/iteration_plan/test_checks_cards_buckets_links.py	2026-12-27 19:47:18.045703494 +0000
+++ tests/skills/iteration_plan/test_checks_cards_buckets_links.py	2026-12-27 19:47:18.564714499 +0000
@@ -650,3 +650,22 @@
         code, line = box.drive(capsys, "pairs")
         assert code == 0 and "reused=1" in line and "workers=0" in line, line
     assert box.run.p("plan/links/links-01.md").read_text().split("\n", 1)[1] == judged
+
+
+@pytest.mark.parametrize(
+    "text, referred",
+    [
+        ("see WEB-13.", True),
+        ("see WEB-130", False),
+        ("xWEB-13 and A-WEB-13", False),
+        ("needs #13", True),
+        ("needs #130", False),
+        ("other/repo#13", False),
+        ("##13", False),
+    ],
+)
+def test_a_reference_is_found_by_the_same_rules(text, referred):
+    keys = ["WEB-12", "WEB-13"]
+    titles = {"WEB-12": "a", "WEB-13": "b"}
+    found = links.candidate_pairs(keys, titles, {"WEB-12": text}, {})
+    assert bool(found) is referred
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T4/iteration_plan/test_pull_and_refresh.py tests/skills/iteration_plan/test_pull_and_refresh.py
--- /tmp/ic1778/p3/snap/T4/iteration_plan/test_pull_and_refresh.py	2026-12-27 19:47:18.046703515 +0000
+++ tests/skills/iteration_plan/test_pull_and_refresh.py	2026-12-27 19:47:28.789931392 +0000
@@ -435,3 +435,32 @@
     assert {n: run.p(f"{n}.tsv").read_bytes() for n in names} == before
     assert run.p("snapshot", "current").read_text() == current
     assert sorted(f.name for f in run.p("snapshot").iterdir()) == stamps
+
+
+def test_closed_pull_requests_are_read_no_further_than_the_first_old_page():
+    since = NOW.date()
+    old = {"state": "closed", "merged_at": None, "updated_at": "2020-01-01T00:00:00Z"}
+    new = {
+        "state": "closed",
+        "merged_at": NOW.isoformat(),
+        "updated_at": NOW.isoformat(),
+    }
+    pages = {
+        1: [{**new, "number": n} for n in range(100, 199)] + [{**new, "number": 5}],
+        2: [{**old, "number": n} for n in range(200, 300)],
+        3: [{**old, "number": 999}],
+    }
+    asked = []
+
+    class Fake:
+        def api_json(self, path, paginate=False):
+            if "state=open" in path:
+                return [{"number": 5, "state": "open"}, {"number": 7, "state": "open"}]
+            asked.append(int(path.rsplit("=", 1)[1]))
+            return pages[asked[-1]]
+
+    got = iterplan.snapshot.read_pulls(Fake(), "o/r", since)
+    assert asked == [1, 2]
+    numbers = [p["number"] for p in got]
+    assert numbers == [5, 7, *range(100, 199)]
+    assert got[0]["state"] == "closed"  # in both lists: kept once, the closed copy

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
