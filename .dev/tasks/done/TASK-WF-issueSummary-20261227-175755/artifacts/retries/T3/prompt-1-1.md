375adf45e2461fd837d840637d9c9d27ca844eee
Review one task for spec compliance.

Task brief: ## Task 3: Check the values of the team file

In `scripts/lib/config.py` `validate` (C-0728), refuse with the key path: an `access` value outside `none`, `read`, `write` (the three the selection ranks); a `share` of an active person, or a `project_number`, that is not a positive whole number (F4); a `release.status_word` outside the status words of the release data file that `intake.py` loads; a `status` outside `person_status` and a `launch` outside `launch_routes` of `data/vocabulary.json`; a `load` other than `normal` or `light`; an empty or non-text `role`; a repeated person id or repository key; and a repository that is not `owner/name`. Refusing an unknown `load` or `launch` is on purpose (F4): both run today, but read as not `light` and not `watcher`. Update `templates/team.example.json` or the skill text only if it names another value.

Covers: REQ-1778002

Acceptance criteria:
- One test per rule above refuses with `E-ITER-CONFIG-INVALID` and the key path of the value, and fails on the unchanged code.
- `tests/skills/iteration_plan/fixtures/team-sample.json` and every team file the other tests build stay valid: `uv run pytest tests/skills/iteration_plan -q` passes.
- `intake`, `selection.effective_access`, `assignment.ratio` and `writeplan` read the same values as before.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253
AC ids: T3.AC1 onward, in the order of the acceptance criteria.
Global constraints: ## Constraints

- This plan is part 2 of 3 and delivers one pull request. Part 2 is C-0725, C-0727, C-0728, C-0729, C-0730, C-0731 and C-0825. Part 1 (the ClickUp skill) merged as pull request 2032.
- Part 3 (C-0726, C-0823, C-0824, C-0826, C-0827, C-0828, C-0829, C-0862, C-0863) stays inside issue 1778; no sub-issue and no follow-up issue is filed.
- The pull request refers to the issue with "Refs", never with a closing word.
- Edit under `src/superclaude/` only, then `make sync-dev`. Nothing under `.claude/` is staged. No new dependency; the skill scripts stay standard library only.
- Every error code is in both `data/error-codes.json` and the `SKILL.md` errors table, and every exit code keeps its meaning in the driver header.
- A team file and run files that are valid today stay valid: only values that already make a later step fail or misbehave are refused.
- The full `make test` is not run locally; the hosted checks are the full gate.

Paths below are under `src/superclaude/skills/sc-iteration-plan-protocol/`; tests are under `tests/skills/iteration_plan/`.
Start sha: 375adf45e2461fd837d840637d9c9d27ca844eee
Diff against the start snapshot: (paths are in the working tree at the repository root)
diff -ru -x __pycache__ /tmp/ic1778/snap/T3/sc-iteration-plan-protocol/scripts/lib/config.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/config.py
--- /tmp/ic1778/snap/T3/sc-iteration-plan-protocol/scripts/lib/config.py	2026-12-27 18:20:56.001339416 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/config.py	2026-12-27 18:20:56.056340638 +0000
@@ -23,7 +23,13 @@
     Path(__file__).resolve().parents[2] / "data" / "vocabulary.json", encoding="utf-8"
 ) as _fh:
     VOCAB = json.load(_fh)
-
+with open(
+    Path(__file__).resolve().parents[2] / "data" / "release-pieces.json",
+    encoding="utf-8",
+) as _fh:
+    STATUS_WORDS = tuple(json.load(_fh)["status_words"])
+ACCESS_WORDS = ("none", "read", "write")  # the words the selection ranks
+LOADS = ("normal", "light")
 WRITE_KINDS = VOCAB["write_kinds"]
 LINK_KINDS = VOCAB["write_kinds_default_off"]
 RE_LOGIN = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$")
@@ -149,6 +155,24 @@
     return v
 
 
+def _one_of(v, path, words):
+    if v not in words:
+        _bad(path, f"must be one of {', '.join(words)}")
+
+
+def _positive(v, path):
+    if isinstance(v, bool) or not isinstance(v, int) or v < 1:
+        _bad(path, "must be a positive whole number")
+
+
+def _no_repeat(rows: list, table: str, field: str):
+    seen: list = []
+    for i, r in enumerate(rows):
+        if r[field] in seen:
+            _bad(f"{table}[{i}].{field}", "is used twice")
+        seen.append(r[field])
+
+
 def validate(raw: dict) -> dict:
     """Validate a parsed team file and return it with every default filled. Refuses with the key path."""
     if not isinstance(raw, dict):
@@ -162,6 +186,7 @@
     if c["schema"] != SCHEMA:
         _bad("schema", f"must be exactly {SCHEMA}")
     org = _login(c["organization"], "organization")
+    _positive(c["project_number"], "project_number")
     try:
         zoneinfo.ZoneInfo(c["time_zone"])
     except Exception:
@@ -174,9 +199,12 @@
         ("key", "repo", "in_scope"),
     )
     for i, r in enumerate(repos):
+        if not re.fullmatch(r"[^/\s]+/[^/\s]+", str(r["repo"])):
+            _bad(f"repositories[{i}].repo", "must be owner/name")
         if str(r["repo"]).split("/")[0].lower() != org.lower():
             _bad(f"repositories[{i}].repo", "the owner must equal organization")
         r.setdefault("watched", False)
+    _no_repeat(repos, "repositories", "key")
     keys = {r["key"] for r in repos}
     people = _rows(
         c,
@@ -187,9 +215,19 @@
     for i, p in enumerate(people):
         _login(p["login"], f"people[{i}].login")
         _obj(p["access"], f"people[{i}].access", keys, keys)
+        for key, word in p["access"].items():
+            _one_of(word, f"people[{i}].access.{key}", ACCESS_WORDS)
         p.setdefault("load", "normal")
         p.setdefault("share", 1)
         p.setdefault("launch", "watcher")
+        if not isinstance(p["role"], str) or not p["role"].strip():
+            _bad(f"people[{i}].role", "must be a non-empty text")
+        _one_of(p["status"], f"people[{i}].status", VOCAB["person_status"])
+        _one_of(p["launch"], f"people[{i}].launch", VOCAB["launch_routes"])
+        _one_of(p["load"], f"people[{i}].load", LOADS)
+        if p["status"] == "active":  # only an active person's share divides
+            _positive(p["share"], f"people[{i}].share")
+    _no_repeat(people, "people", "id")
     approvers = [p for p in people if p["role"] == "approver"]
     if len(approvers) != 1 or approvers[0]["status"] != "active":
         _bad("people", "exactly one person must have role approver, and be active")
@@ -224,6 +262,7 @@
     if release is not None:
         _obj(release, "release", {*RELEASE_REQUIRED, "status_word"}, RELEASE_REQUIRED)
         release = {**release, "status_word": release.get("status_word", "ready")}
+        _one_of(release["status_word"], "release.status_word", STATUS_WORDS)
     elif any(r["watched"] for r in repos):
         _bad("release", "required when any repository has watched true")
     pattern = c.get("branch_issue_pattern")
diff -ru -x __pycache__ /tmp/ic1778/snap/T3/iteration_plan/test_config.py tests/skills/iteration_plan/test_config.py
--- /tmp/ic1778/snap/T3/iteration_plan/test_config.py	2026-12-27 18:20:56.006339527 +0000
+++ tests/skills/iteration_plan/test_config.py	2026-12-27 18:20:56.056340638 +0000
@@ -74,3 +74,38 @@
     )
     refused(lambda c: c["people"][0].update(login="not a login!"), "people[0].login")
     refused(lambda c: c.update(surprise=1), "surprise")
+
+
+def _person(field, value):
+    return lambda c: c["people"][1].update({field: value})
+
+
+@pytest.mark.parametrize(
+    "mut, path",
+    [
+        (_person("access", {"WEB": "admin", "DOCS": "none"}), "people[1].access.WEB"),
+        (_person("share", 0), "people[1].share"),
+        (_person("share", "2"), "people[1].share"),
+        (lambda c: c.update(project_number=0), "project_number"),
+        (lambda c: c["release"].update(status_word="done"), "release.status_word"),
+        (_person("status", "gone"), "people[1].status"),
+        (_person("launch", "robot"), "people[1].launch"),
+        (_person("load", "heavy"), "people[1].load"),
+        (_person("role", ""), "people[1].role"),
+        (_person("role", 3), "people[1].role"),
+        (_person("id", "kim"), "people[1].id"),
+        (lambda c: c["repositories"][1].update(key="WEB"), "repositories[1].key"),
+        (
+            lambda c: c["repositories"][1].update(repo="sample-org"),
+            "repositories[1].repo",
+        ),
+    ],
+)
+def test_a_value_a_later_step_cannot_use_is_refused(mut, path):
+    refused(mut, path)
+
+
+def test_the_share_of_a_person_who_is_not_active_is_not_judged():
+    cfg = sample()
+    cfg["people"][1].update(status="left", share=0)
+    assert config.validate(cfg)["people"][1]["share"] == 0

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
