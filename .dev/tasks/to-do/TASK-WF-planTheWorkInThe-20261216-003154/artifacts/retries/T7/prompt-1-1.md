8e6db00d4645fb823709473c851e81c1bc03f2bc
Review one task for spec compliance.

Task brief: ## Task 7: Update the checks in scripts/check-workmap.py and its reviewer checklist

Depends on: Task 5

Edit `scripts/check-workmap.py`. Check 2 (lines 60 to 83): a story whose live state is CLOSED passes (its milestone is not examined); a story whose state is OPEN keeps today's rules (not in a milestone unless carried over); a story missing from the live answer (the login cannot read it, as for the GFxAI keys 95079 and 95080) is listed in the check's info line as not verifiable and is not a failure; the check's info line also says how many stories are closed. Check 6 (`names` list) and the regexes of check 15: drop William from the alternatives (Leandro stays). Check 10: replace the William rules by "no story is Leandro's or William's" (fail for a story whose epic owner is Leandro or William; this check names William by design). Check 11: remove the swill-ib to William mapping; an OPEN story still assigned to swill-ib in `open-issues-raw.json` is a failure; a CLOSED story with swill-ib (the closing assignee) is listed as information only (when the script runs with `--no-live` the closed state is unknown, so the sub-check is skipped with a note). Header sentence (line 5): say William left on 15 Dec 2026. Add one new check 21 that reads every file of `plan/work-map/iteration-4/` and fails when william or swill-ib (case-insensitive) appears anywhere except line 3 of `README.md`, and fails when that line does not hold, exactly once and word for word, the text quoted in Task 9; the check counts lines, not mentions. Edit the lines of `templates/QA-CHECKS-WORKMAP.txt` that describe the William access rule and the light-work rule in the same sense. Do not run the script yet (it needs the rebuild).

Acceptance criteria:
T7.AC1: `grep -n -i william scripts/check-workmap.py` prints only these hits: the header sentence, the check 10 lines, the check 11 line that still names swill-ib and William in its failure message, the new check 21 (name, pattern and message); the output is saved to `./artifacts/t7-grep.log`. The check numbers 1 to 20 keep their numbers.
T7.AC2: `uv run --no-project python -c "import ast;ast.parse(open('scripts/check-workmap.py').read())"` exits 0, and the diff of check 2 against the snapshot copy (`./artifacts/t7-check2.diff`) shows only the CLOSED branch, the not-verifiable branch and the info line added, with the OPEN-with-milestone failure kept.
T7.AC3: `templates/QA-CHECKS-WORKMAP.txt` no longer describes a William access rule or a William light-work rule.
T7.AC4: Start state: none, launch path unchanged: scripts/check-workmap.py:6
Global constraints: ## Constraints

- Paths written as `plan/...`, `scripts/...`, `templates/...`, `xlink/...`, `snapshots/...`, `qa/...`, `william-removal/...`, `open-issues-raw.json`, `PROCESS.md` and `apply-log.md` are relative to the IronFlow planning folder (forensic path, prose only: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/). Run every script from that folder. Paths starting `.dev/` or `src/` are relative to the IronClaude worktree where this package lives. `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder (write there by the package's path in the worktree).
- Closed stories are kept in the plan (the brief: "closed ones included so counts stay whole"; a closed story keeps its closing assignee). The repair of the checks follows from that: check 2 accepts a CLOSED story, check 11 accepts the swill-ib closing assignee of a CLOSED issue, and a story the login cannot read at all is listed as not verifiable and never fails a check.
- Writes to GitHub and ClickUp are not done by this plan: no issue, assignee, label, comment, board field or ClickUp item is written. The only outward actions are the push of the topic branch, the opening of the pull request through `/sc:pr-submit --monitor 3`, and what that monitor itself does on that pull request (its replies, resolutions and fix pushes). Never merge; a person merges. Pull requests go to IronbellyOrg/IronClaude only.
- History files are never rewritten: `PROCESS.md` and `apply-log.md` get an appended dated entry only; `snapshots/`, `plan/william-not.tsv`, `plan/ongoing-work-*`, the Iteration 3 handoff files and the one-off scripts of earlier days (`apply-william-30nov.sh`, `william-addendum-files.py`, `reassign-6dec.sh`, `apply-iter4.sh`, `split.sh`, `addendum-files.py`, `expand-report.sh`) stay as they are.
- The counts in the result file are the real counts the rebuild produces. The counts the William plan expected (Clay 78, Ryan 51) are a reference to explain differences against, not a pass condition.
- The result file is created as a stub first and filled section by section. Plain English, no em dashes or en dashes in anything written, no size number given as a limit.
- The published handoff and the planning copy of it are identical today, and the repairs of commits 9b647e653, 44335ccd9 and c7b3d235b must still hold after the rebuild. A rebuilt page carries a build stamp, so a stamp-only difference is a class of its own when the rebuilt folder is compared with the published one.
Start sha: 8e6db00d4645fb823709473c851e81c1bc03f2bc
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-16T01:02:14Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild. Call codegraph only when index_state: fresh, never to widen scope. The files of this task are in the IronFlow planning folder R=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127 (no codegraph index, graph:not_initialized); Q2b ran on the Grep/Read floor.

NOTE: the product files of this task live outside the git repository of the worktree, so 'git diff' of the worktree is empty for them. Below, 'diff -u' of each touched file against the pre-edit copy in R/snapshots/before-handoff-rebuild-15dec (taken by Task 1 before any edit), then the tool trace of checks run. Read the live files yourself. Package artifacts are in /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/ (the retries folder is off limits).

== diff -u snapshot/scripts/check-workmap.py live/scripts/check-workmap.py ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/scripts/check-workmap.py	2026-12-04 18:30:59.562907662 +0000
+++ scripts/check-workmap.py	2026-12-16 01:01:22.448285810 +0000
@@ -2,7 +2,8 @@
 """Self-check of the work map, run by the producer BEFORE any independent review (a reviewer should find nothing a script can find).
 Every check that a review round found a defect with is here: set equals the live open issues, markdown equals json, lane order,
 start conditions, a person's name in a text that is not the story owner's, every reference survives, gates shown, dashes,
-William's rules, GitHub assignees, repeat-safe link script, the page. Exit 1 when any check fails. Read-only except that it runs
+the rule that no story is Leandro's or William's (William left on 15 Dec 2026), GitHub assignees, repeat-safe link script, the page,
+the published handoff folder. Exit 1 when any check fails. Read-only except that it runs
 apply-xlink.sh twice (which is repeat-safe) to prove it. Usage: uv run --no-project python scripts/check-workmap.py [--no-live]"""
 import glob, hashlib, json, re, subprocess, sys
 from pathlib import Path
@@ -70,17 +71,17 @@
             state[(repo, it["number"])] = it
             if it["createdAt"] > pull and (repo, it["number"]) not in planned:
                 opened_since.append(f"{repo}#{it['number']}")
-    bad = []
+    bad, closed, unreadable = [], [], []
     for k in by:
         repo, num, _ = keymap[k]
         it = state.get((repo, num))
         if not it:
-            bad.append(f"{repo}#{num} not found")
+            unreadable.append(f"{repo}#{num}")   # the login cannot read it (for example the GFxAI keys 95079 and 95080): not verifiable, not a failure
         elif it["state"] != "OPEN":
-            bad.append(f"{repo}#{num} is {it['state']}")
+            closed.append(f"{repo}#{num}")   # a closed story passes; its milestone is not examined
         elif it.get("milestone") and k not in carried:
             bad.append(f"{repo}#{num} has milestone {it['milestone']['title']}")
-    check("2 every story is open now and not in a milestone", bad, f"{len(opened_since)} issues opened since the pull, not planned: {', '.join(opened_since[:30])}")
+    check("2 every story is open now and not in a milestone", bad, f"{len(closed)} stories are closed (they pass); not verifiable, the login cannot read them: {', '.join(unreadable) or 'none'}; {len(opened_since)} issues opened since the pull, not planned: {', '.join(opened_since[:30])}")
 
 # 3 markdown equals json
 md = rd("plan/work-map/WORK-MAP.md")
@@ -142,7 +143,7 @@
 check("5 start conditions follow lane position and prerequisites", bad)
 
 # 6 a person's name in a text where that person is not the story owner and is made the actor
-names = ["Ryan", "Clay", "Leandro", "William"]
+names = ["Ryan", "Clay", "Leandro"]
 verb = r"(?:fixes|builds|writes|decides|posts|does|owns|takes|runs|adds|settles|records|starts|prepares|proposes|keeps|reads|lands)"
 bad = []
 for s in stories:
@@ -199,22 +200,15 @@
     for m in re.finditer("[—–]", t): bad.append(f"{p}: ...{t[max(0, m.start()-30):m.end()+20]!r}")
 check("9 no em or en dashes", bad)
 
-# 10 William and Leandro (owner ruling of 4 Dec: Leandro left the project and William takes most of his work, so William is no longer held to
-# light work; the rules left are access: William pushes only to IronClaude, IronOrca and IronFlow (keys below 10000, 20000 to 29999, 80000 to 89999;
-# read live on 4 Dec: write there, read or none elsewhere), and nothing on the not-for-William list)
-wnot = {int(l.split("\t")[0]) for l in rd("plan/william-not.tsv").splitlines() if l.strip()}
-bad = [f"#{s['issue']} is still planned for Leandro, who left the project" for s in stories if s["_owner"] == "Leandro"]
-for s in stories:
-    if s["_owner"] != "William": continue
-    k = s["issue"]
-    if k in wnot: bad.append(f"#{k} is on the not-for-William list")
-    if not (k < 10000 or 20000 <= k < 30000 or 80000 <= k < 90000): bad.append(f"#{k} is in a repository William cannot push to")
-check("10 no story is Leandro's; William holds only work in repositories he can push to", bad, f"{sum(1 for s in stories if s['_owner'] == 'William')} William stories")
+# 10 Leandro and William left the project (Leandro on 4 Dec, William on 15 Dec 2026; owner ruling of 15 Dec: all William's stories went to Clay and Ryan),
+# so no story may have either of them as its owner. This check names William by design.
+bad = [f"#{s['issue']} is still planned for {s['_owner']}, who left the project" for s in stories if s["_owner"] in ("Leandro", "William")]
+check("10 no story is Leandro's or William's", bad, f"{len(stories)} stories, owners: {', '.join(sorted({s['_owner'] for s in stories}))}")
 
 # 11 GitHub assignees
-nm = {"ironbelly": "Ryan", "clayphi": "Clay", "IB-Lea": "Leandro", "swill-ib": "William"}
+nm = {"ironbelly": "Ryan", "clayphi": "Clay", "IB-Lea": "Leandro"}
 raw = json.loads(rd("open-issues-raw.json"))
-bad, lea = [], []
+bad, lea, swill_closed, swill_skipped = [], [], [], False
 rawn = {}
 for it in raw: rawn[it["number"]] = it
 # known, documented differences that the owner's account cannot change (plan/assignee-exceptions.tsv: key, reason)
@@ -229,28 +223,36 @@
             if any(a["login"] == "IB-Lea" for a in it["assignees"]): lea.append(f"#{k}")
             who = [nm[a["login"]] for a in it["assignees"] if a["login"] in nm and a["login"] != "IB-Lea"]
             if who and s["_owner"] not in who and k not in exc: bad.append(f"#{k} is assigned on GitHub to {who} but planned for {s['_owner']}")
-            if it["assignees"] and not who and not any(a["login"] == "IB-Lea" for a in it["assignees"]): bad.append(f"#{k} is assigned to someone outside the four: {[a['login'] for a in it['assignees']]}")
-check("11 GitHub assignees keep their issues", bad, f"still assigned to IB-Lea on GitHub, to swap at the board update: {' '.join(sorted(set(lea)))}")
+            # the GitHub user swill-ib left on 15 Dec 2026: an OPEN story still assigned to that login fails; a CLOSED one keeps it as the closing assignee (information only);
+            # with --no-live the live state is unknown, so this sub-check is skipped
+            if any(a["login"] == "swill-ib" for a in it["assignees"]):
+                live = state.get((repo, num)) if LIVE else None
+                if not LIVE: swill_skipped = True
+                elif live and live["state"] == "OPEN": bad.append(f"#{k} is open and still assigned to swill-ib on GitHub, and William left on 15 Dec 2026")
+                elif live: swill_closed.append(f"#{k}")
+            others = [a["login"] for a in it["assignees"] if a["login"] not in nm and a["login"] != "swill-ib"]
+            if others and not who and not any(a["login"] == "IB-Lea" for a in it["assignees"]): bad.append(f"#{k} is assigned to someone outside the four: {others}")
+check("11 GitHub assignees keep their issues", bad, f"still assigned to IB-Lea on GitHub, to swap at the board update: {' '.join(sorted(set(lea)))}; closed stories whose closing assignee is swill-ib (information only): {' '.join(swill_closed) or 'none'}" + ("; the swill-ib sub-check was skipped because --no-live does not read the live state" if swill_skipped else ""))
 
 # 15 a statement about who owns what ("same owner (Clay)", "both are Clay's", "owners are both Clay's") must be true for the two stories
 # (review of 28 Nov, F8: the person changes of that day left such sentences untouched)
 bad = []
 for s in stories:
     for c in s.get("connected_decisions", []):
-        mp = re.match(r"\S+ \((Ryan|Clay|Leandro|William|Other[^,]*),", c)
-        for m in re.finditer(r"(?i)(?:owners are both|both are|both belong to|same owner \(?)\s*(Ryan|Clay|Leandro|William)", c):
+        mp = re.match(r"\S+ \((Ryan|Clay|Leandro|Other[^,]*),", c)
+        for m in re.finditer(r"(?i)(?:owners are both|both are|both belong to|same owner \(?)\s*(Ryan|Clay|Leandro)", c):
             if not mp or mp.group(1) != m.group(1) or s["_owner"] != m.group(1):
                 bad.append(f"#{s['issue']} ({s['_owner']}) says '{m.group(0)}' about a partner owned by {mp.group(1) if mp else '?'}")
-        for m in re.finditer(r"(?i)(?:different owners|owners differ)\s*\((?:#\d+ )?(Ryan|Clay|Leandro|William)(?:,| and)\s*(?:#\d+ )?(Ryan|Clay|Leandro|William)\)", c):
+        for m in re.finditer(r"(?i)(?:different owners|owners differ)\s*\((?:#\d+ )?(Ryan|Clay|Leandro)(?:,| and)\s*(?:#\d+ )?(Ryan|Clay|Leandro)\)", c):
             if not mp or {m.group(1), m.group(2)} != {mp.group(1), s["_owner"]}:
                 bad.append(f"#{s['issue']} ({s['_owner']}) says '{m.group(0)}' about a partner owned by {mp.group(1) if mp else '?'}")
     # "The owner (Name)" always means the owner of the story it is written in (review of 28 Nov, B1: #10391 and #20013 after their move to Ryan)
     for tag, t in [("recommended", s.get("recommended_answer")), ("question", s.get("open_question")), ("gate", s.get("owner_gate")), ("note", s.get("note"))] + [("connected", c) for c in s.get("connected_decisions", [])]:
-        for m in re.finditer(r"(?i)\b(?:the )?owner \((Ryan|Clay|Leandro|William)\)", t or ""):
+        for m in re.finditer(r"(?i)\b(?:the )?owner \((Ryan|Clay|Leandro)\)", t or ""):
             if m.group(1) != s["_owner"]:
                 bad.append(f"#{s['issue']} ({s['_owner']}) {tag} says '{m.group(0)}'")
         # "#N (owner Name)", "#N (coordinator skill, owner Name)", "#N is owned by Name", "#N is Name's": the name must be the owner of #N (review of 28 Nov round 3, M1)
-        for m in re.finditer(r"#(\d+) \((?:[^()]*?[ ,])?owner (Ryan|Clay|Leandro|William)\)|#(\d+) (?:is owned by|is) (Ryan|Clay|Leandro|William)(?:'s)?\b", t or ""):
+        for m in re.finditer(r"#(\d+) \((?:[^()]*?[ ,])?owner (Ryan|Clay|Leandro)\)|#(\d+) (?:is owned by|is) (Ryan|Clay|Leandro)(?:'s)?\b", t or ""):
             k, nmx = (int(m.group(1)), m.group(2)) if m.group(1) else (int(m.group(3)), m.group(4))
             if k in by and by[k]["_owner"] != nmx:
                 bad.append(f"#{s['issue']} ({s['_owner']}) {tag} says '{m.group(0)}' but #{k} is {by[k]['_owner']}'s")
@@ -318,6 +320,23 @@
     if got != exp: bad.append(f"{e['id']}: table {got} vs recomputed {exp}")
 check("14 overview counts equal the stories", bad)
 
+# 21 the handoff folder plan/work-map/iteration-4/: William left on 15 Dec 2026, so the words william and swill-ib (any case) may appear in
+# no file of it except one sentence on line 3 of README.md, which must hold the history sentence below exactly once, word for word.
+# This check names William by design and counts lines, not mentions.
+SENT = "on 4 Dec Leandro left the project and his stories went to William, Ryan and Clay, and on 15 Dec William left the iteration and all his stories went to Clay and Ryan"
+ALLOWED = ("plan/work-map/iteration-4/README.md", 3)
+bad, found = [], []
+folder = R / "plan/work-map/iteration-4"
+files = sorted(p for p in folder.rglob("*") if p.is_file()) if folder.is_dir() else []
+if not files: bad.append("plan/work-map/iteration-4/ is missing or empty")
+for p in files:
+    rel = p.relative_to(R).as_posix()
+    for n, line in enumerate(p.read_text(errors="replace").splitlines(), 1):
+        found += [(rel, n)] * line.count(SENT)
+        if re.search(r"(?i)william|swill-ib", line) and (rel, n) != ALLOWED: bad.append(f"{rel}:{n} names William or swill-ib: {line.strip()[:80]}")
+if found != [ALLOWED]: bad.append(f"the history sentence must stand exactly once, on line 3 of plan/work-map/iteration-4/README.md; found {found or 'nowhere'}")
+check("21 the handoff folder names William only in its one history sentence", bad, f"{len(files)} files read")
+
 print()
 print("ALL CHECKS PASS" if not fails else f"{len(fails)} CHECK(S) FAILED: {', '.join(fails)}")
 sys.exit(1 if fails else 0)

== diff -u snapshot/templates/QA-CHECKS-WORKMAP.txt live/templates/QA-CHECKS-WORKMAP.txt ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/templates/QA-CHECKS-WORKMAP.txt	2026-11-28 19:20:03.030487577 +0000
+++ templates/QA-CHECKS-WORKMAP.txt	2026-12-16 01:01:55.004060850 +0000
@@ -3,12 +3,12 @@
 Overlaps: for every story, recompute its overlaps from overlap/OVERLAP-REPORT.md (verdict other than related) and check the "Settle with" lines: every pair inside the set with proposed action merge-scope or close-as-duplicate is shown on both stories and in the overview list; nothing is shown that the report does not say.
 Order rules: inside each feature the order follows the stated rule (Iteration 4 stories before Later stories, same-feature prerequisite first, then priority High before Medium before Low, then more issues unblocked, then lower complexity, then smaller size, then lower key); feature order in each epic follows the first story key. List every place the order breaks the rule.
 Fields: priority, GitHub priority (shown only when different), size, complexity, kind, architecture change, start condition match plan/TIERS.tsv, fields.tsv and plan/min50/EXPANDED-S.tsv; every note equals plan/work-map/story-overrides.tsv (In Iteration 4, or Later with the card's fit and reason). Recompute the Iteration 4 set from TIERS and EXPANDED-S: tier 1, tier 2, and tier 3 issues that are not a large architecture change and do not wait on one; list any issue shown in Iteration 4 that should be Later, or Later that should be in, with the evidence. Large architecture changes and what waits on them must be Later.
-Split: the Iteration 4 set is split about 3 : 3 : 2 among Ryan, Clay and Leandro with William smallest (four stories on purpose, fewer than a tenth; the counts on disk are Ryan 29, Clay 31, Leandro 18, William 4 in Iteration 4, recount them; Ryan carries more large stories, so also report the size-weighted load; because padding him with unsafe work was rejected), and William holds only the lightest work: every William story is size XS or S, architecture change none, kind not decision, tier 1 or 2, no unmet dependency, and has no security, permission, secret or ruleset subject; report any William story that is not light, and any issue that fits the rule better than a story he holds. Report any story whose placement contradicts its issue text, reading the live issue for at least 15 stories across all epics (at least 5 from repositories other than IronClaude) and the epic goals in plan/work-map/epics.tsv. Any ccsession work must be Clay's (owner rule), by the files an issue edits and not only by the word in its title (round 1 of 28 Nov B1 was #926); an issue assigned on GitHub to Ryan, Clay or Leandro stays with them.
+Split: the Iteration 4 set is split between Ryan and Clay only: Leandro left on 4 Dec and William on 15 Dec 2026, and no story may be owned by either of them (all of William's stories went to Clay and Ryan by plan/person-overrides.tsv and plan/theme-owner.tsv, owner ruling of 15 Dec); recount the stories per person from plan/SPLIT-ALL.tsv, say why the counts differ from any earlier count you are given, and also report the size-weighted load. Report any story whose placement contradicts its issue text, reading the live issue for at least 15 stories across all epics (at least 5 from repositories other than IronClaude) and the epic goals in plan/work-map/epics.tsv. Any ccsession work must be Clay's (owner rule), by the files an issue edits and not only by the word in its title (round 1 of 28 Nov B1 was #926); an issue assigned on GitHub to Ryan, Clay or Leandro stays with them.
 Agent use: read the "How an agent uses this map" section as an agent would; report any instruction that is ambiguous, contradicts the data, or would make an agent start work it must not start (for example a story whose prerequisite is not done shown as ready, a "Settle with" pair shown without saying who settles it). An open question never makes a story wait. No time or capacity estimate may appear anywhere. Issue keys: every story shows its repository and number (Coder#533 style), a working link and its key; flag any wrong link or any key shown without its repository.
 Concurrency: recompute the lanes in plan/work-map/lanes.tsv: two stories share a lane exactly when one needs the other (hard, partial or planned order, from plan/DEPENDENCIES.md) or they are a merge-scope pair inside the set. Check every lane sequence runs in work order, every story shows its lane and "Runs" line, the overview lane counts and "can start now" counts are right, and the instruction on same-file collisions is present. List any two stories in different lanes that cannot in fact run at the same time according to their cards or issue text.
-Decision context: every one of the 160 stories must carry its own open choices and a recommended handling, and every reference in its xlink Issue block must survive in the markdown and JSON (including Iteration 3 and cross-repository references). Recompute the normalized connected-decision entries from the eleven xlink reports (XLINK-01 to XLINK-11; XLINK-10 and 11 were skipped by a glob until this run, check they are in now). Check the decision for the same subject agrees across consumers, existing owner holds remain, money/permissions/removals are not implicitly approved, safety restrictions are not relaxed, and no new issue filing is prescribed. Distinguish ordinary implementation choices from genuine owner authorization. Review the synthesis dispositions and all four same-owner suggestions, and verify William's entire issue scope is genuinely light, not only one sub-step.
-New links and gates: plan/work-map/gates.tsv holds 29 gates and status notes (held reflect and eval wrapper issues, identity options, pinned plugin, permission decisions, removals); verify each is shown on its story in the markdown and JSON and that none is contradicted by a recommendation text left on another story (read qa/XLINK-SYNTHESIS.md for the eight findings behind them). Verify the people changes in plan/person-overrides.tsv (786, 793, 734, 10505 to Clay; 857 to Ryan; 820, 867, 878 to William; 40009 to William, 922 to Clay, and 20013, 10514, 918, 10550, 10497, 10391 to Ryan by the cross-issue analysis and the load balance of 28 Nov) match the reasons in the file, no issue with a GitHub assignee moved, ccsession work still Clay's, and William holds only four light stories on purpose (below a tenth, not padded). Verify all ten accepted new dependency edges against their report and direct issue inputs; the rejected reverse #549-to-#550 start edge must remain an inventory-before-deletion completion check, not a cycle. Check apply-xlink.sh is idempotent for dependency and overlap sources and its parser cannot execute report text. Confirm every partial dependency names exactly the portion that waits and does not pretend that portion is already done.
+Decision context: every one of the 160 stories must carry its own open choices and a recommended handling, and every reference in its xlink Issue block must survive in the markdown and JSON (including Iteration 3 and cross-repository references). Recompute the normalized connected-decision entries from the eleven xlink reports (XLINK-01 to XLINK-11; XLINK-10 and 11 were skipped by a glob until this run, check they are in now). Check the decision for the same subject agrees across consumers, existing owner holds remain, money/permissions/removals are not implicitly approved, safety restrictions are not relaxed, and no new issue filing is prescribed. Distinguish ordinary implementation choices from genuine owner authorization. Review the synthesis dispositions and and all four same-owner suggestions.
+New links and gates: plan/work-map/gates.tsv holds 29 gates and status notes (held reflect and eval wrapper issues, identity options, pinned plugin, permission decisions, removals); verify each is shown on its story in the markdown and JSON and that none is contradicted by a recommendation text left on another story (read qa/XLINK-SYNTHESIS.md for the eight findings behind them). Verify the people changes in plan/person-overrides.tsv (786, 793, 734, 10505 to Clay; 857 to Ryan; 820, 867, 878 to William; 40009 to William, 922 to Clay, and 20013, 10514, 918, 10550, 10497, 10391 to Ryan by the cross-issue analysis and the load balance of 28 Nov) match the reasons in the file, no issue with a GitHub assignee moved, ccsession work still Clay's, and no story is William's (he left on 15 Dec 2026; the rows of that date in the same file move his stories to Clay and Ryan). Verify all ten accepted new dependency edges against their report and direct issue inputs; the rejected reverse #549-to-#550 start edge must remain an inventory-before-deletion completion check, not a cycle. Check apply-xlink.sh is idempotent for dependency and overlap sources and its parser cannot execute report text. Confirm every partial dependency names exactly the portion that waits and does not pretend that portion is already done.
 Retest of earlier findings (qa/QA-WORKMAP-xlink-round1.md, round2.md and round3.md; round 3 B1 was 28 references lost from the connected decisions, for example the 18-gap mapping of #761 and #10533 and #10497 on #20004): confirm round 3 B1 is fixed by recomputing, for every Must take into account list of the 11 xlink reports, that every issue it mentions has a row in its story (scripts/connected-rows.awk), and that no round 1 to 3 blocking finding has come back; the producer also ran scripts/check-workmap.py (18 mechanical checks, all pass; four were added after review rounds 1 and 2 of 28 Nov): read it, run it, and add any check it lacks that a reviewer would make. Also confirm the round 3 minors the producer says it fixed: M1 stray bar in Settle with, M2 broken clause in the #10546 note, M3 lane wording in instruction 2, M4 partial links (the Starts line now names the part that waits; #789 and #10391 are now partial in DEPENDENCIES.md), M5 the #722 recommendation, M9 the time in PROCESS.md, M12 two more pairs under Between people, M13 order text. William is GitHub user swill-ib (also in Iteration 3 with #540 and #555).
 New issues of the refresh of 28 Nov (19 issues opened after the first pull: 915 to 928 except 917 and 919 which are Later, 918, 10550, 10552, 10554, 60037, and 930, see cards/batch-12-cards.md, batch-13-cards.md, batch-14-cards.md and xlink/XLINK-08.md to XLINK-11.md): verify each has a story (930 is excluded on purpose), its placement (Iteration 4 or Later) follows the same tier and selection rules as the older issues (recompute from plan/TIERS.tsv and plan/min50/EXPANDED-S.tsv; umbrella rule: 915 and 916 are exempt through plan/umbrella-exempt.tsv, 917 and 919 are Later), its owner follows the split rules, and the new gates (927 reflect wrapper hold, 60037 disk not confirmed, 923 no live Jev call) are shown and not contradicted by a recommendation. Read the live issues for at least 6 of them. Verify the 17 adjustments of XLINK-10 and 11 (for example #921 needs #923, partial) reached plan/DEPENDENCIES.md and overlap/OVERLAP-REPORT.md exactly once, and that no text still says an issue of 28 Nov is owned by a person it no longer is (the rebalance moved 20013, 10514, 918, 10550, 10497, 10391 to Ryan and 922 to Clay). The producer also confirms: (1) the four weaknesses of round 4 are fixed (M2 no sentence prescribes filing new issues except as an owner-gate "propose, do not file"; M3 references behind a list that starts with "none" survive; M5 same-file pairs are under Between people; M8 the WC-6 sentence is written once, in #788, in every story that mentions it), (2) it overwrote the four chunk reports overlap/OVERLAP-REPORT-1.md to -4.md with empty stubs by running check-overlap.sh pairs (the merged overlap/OVERLAP-REPORT.md was not touched, 214 pairs, and overlap/pairs.tsv was rebuilt from it), say whether anything in the map depends on the chunk files.
-Retest of review round 1 of 28 Nov (qa/QA-WORKMAP-round1-28nov.md, FAIL, 1 blocking): confirm B1 is fixed (#926 is Clay's, by the card theme and by the files it edits; recount the split; scripts/split4.sh rule 0 reads the card theme; no other issue edits ccsession-tag, ccsession-models, ccsession-orca or bin/ccsession as its own change, search all 160 inputs yourself), and confirm the fixes the producer says it made to the minors: F8 no sentence says "same owner", "both are X's" or "owners are both X's" about stories whose owners differ or are not X (recompute from the owners of the two issues named, in every connected decision, recommendation and note, and also look for phrases the producer's check 15 does not match, such as "owned by", "one owner", "the same person"); F11 the 10 lost references now have rows (recount all references of all 11 reports yourself, including closed issues and keys written "Coder #10544"; scripts/connected-rows.awk and apply-xlink.sh line 92); F13 #678 and #927 recommendations agree with their gates and placement; F4 and F5 the epic goals; F7 the four wording changes and the label "(a story of this plan)"; F1 and F9 the eight new lines under Between people (check each against the issues' own text: do the files really overlap, and are the owners named right); N1 spacing; N3 the two DEPENDENCIES.md sentences. Re-run the checks that changed a number: counts per person (Ryan 29, Clay 31, Leandro 18, William 4), lanes (the Starts and Runs lines, overview "can start now" counts), and the one-line statement that no earlier blocking finding of rounds 1 to 4 of 27 Nov or round 1 of 28 Nov has come back. Report any new defect the fixes introduced.
-Retest of review round 2 of 28 Nov (qa/QA-WORKMAP-round2-28nov.md, FAIL, 1 blocking) and the producer's second fix pass: confirm B1 is fixed: no story says "The owner (Name)" with a name other than its own owner (the two it named were #10391 and #20013, both Ryan's; the sources are xlink/XLINK-05.md), and the replacement sentences are sensible (in #10391 the owner of the story answers the four questions with the design of #10546, which is Clay's story; in #20013 the owner of the decision, Clay, answers item 10 and the story owner, Ryan, informs the owners of #793, #791 and #80002: check that this does not move a decision that the gate keeps with the owner and does not make Ryan the owner of the permission decision). Then do your own full scan, with your own parsers, of every sentence in every story text (recommended, open question, note, gate, connected decisions) and every report for a person named as owner, actor, decider or "same owner" or "different owners" that disagrees with plan/SPLIT-ALL.tsv, for every story whose owner changed on 27 or 28 Nov (786, 793, 734, 10505, 857, 820, 867, 878, 40009, 922, 20013, 10514, 918, 10550, 10497, 10391, 926 and the other stories in the pairs with them) and in every pair they appear in; the producer fixed #812 with #918 and #918 with #924 and found nothing else, say whether you find more. Confirm the other minors the producer says it fixed: M2 (a Later partner in Settle with says so), M3, M4 (repository, number and url in every json story), M5 (no note ends with an ellipsis; recompute from story-overrides.tsv and the cards that the cut keeps the whole limit), M6 (the Coder rollout issue is proposed, not filed), M7 (no quotation marks left in the two dependency lines), M8 (the WC-6 sentence is written once, in #788, in every row that mentions it), M10, N1 (a story with a gate says so in its Starts line, and "start now" is still the first words). Open design choices that the producer left to the owner on purpose and that you should not count as defects unless the text is wrong: #921 Later as an umbrella, partial links on large Later issues keeping #770, #775, #776 and #10554 whole Later, the single 19-story lane E1-L1, #924 owner, William held to four. Report any new defect the fixes introduced, and say in one line that no earlier blocking finding has come back.
+Retest of review round 1 of 28 Nov (qa/QA-WORKMAP-round1-28nov.md, FAIL, 1 blocking): confirm B1 is fixed (#926 is Clay's, by the card theme and by the files it edits; recount the split; scripts/split4.sh rule 0 reads the card theme; no other issue edits ccsession-tag, ccsession-models, ccsession-orca or bin/ccsession as its own change, search all 160 inputs yourself), and confirm the fixes the producer says it made to the minors: F8 no sentence says "same owner", "both are X's" or "owners are both X's" about stories whose owners differ or are not X (recompute from the owners of the two issues named, in every connected decision, recommendation and note, and also look for phrases the producer's check 15 does not match, such as "owned by", "one owner", "the same person"); F11 the 10 lost references now have rows (recount all references of all 11 reports yourself, including closed issues and keys written "Coder #10544"; scripts/connected-rows.awk and apply-xlink.sh line 92); F13 #678 and #927 recommendations agree with their gates and placement; F4 and F5 the epic goals; F7 the four wording changes and the label "(a story of this plan)"; F1 and F9 the eight new lines under Between people (check each against the issues' own text: do the files really overlap, and are the owners named right); N1 spacing; N3 the two DEPENDENCIES.md sentences. Re-run the checks that changed a number: counts per person (on 28 Nov they were Ryan 29, Clay 31, Leandro 18, William 4; today only Ryan and Clay own stories, see check 6), lanes (the Starts and Runs lines, overview "can start now" counts), and the one-line statement that no earlier blocking finding of rounds 1 to 4 of 27 Nov or round 1 of 28 Nov has come back. Report any new defect the fixes introduced.
+Retest of review round 2 of 28 Nov (qa/QA-WORKMAP-round2-28nov.md, FAIL, 1 blocking) and the producer's second fix pass: confirm B1 is fixed: no story says "The owner (Name)" with a name other than its own owner (the two it named were #10391 and #20013, both Ryan's; the sources are xlink/XLINK-05.md), and the replacement sentences are sensible (in #10391 the owner of the story answers the four questions with the design of #10546, which is Clay's story; in #20013 the owner of the decision, Clay, answers item 10 and the story owner, Ryan, informs the owners of #793, #791 and #80002: check that this does not move a decision that the gate keeps with the owner and does not make Ryan the owner of the permission decision). Then do your own full scan, with your own parsers, of every sentence in every story text (recommended, open question, note, gate, connected decisions) and every report for a person named as owner, actor, decider or "same owner" or "different owners" that disagrees with plan/SPLIT-ALL.tsv, for every story whose owner changed on 27 or 28 Nov (786, 793, 734, 10505, 857, 820, 867, 878, 40009, 922, 20013, 10514, 918, 10550, 10497, 10391, 926 and the other stories in the pairs with them) and in every pair they appear in; the producer fixed #812 with #918 and #918 with #924 and found nothing else, say whether you find more. Confirm the other minors the producer says it fixed: M2 (a Later partner in Settle with says so), M3, M4 (repository, number and url in every json story), M5 (no note ends with an ellipsis; recompute from story-overrides.tsv and the cards that the cut keeps the whole limit), M6 (the Coder rollout issue is proposed, not filed), M7 (no quotation marks left in the two dependency lines), M8 (the WC-6 sentence is written once, in #788, in every row that mentions it), M10, N1 (a story with a gate says so in its Starts line, and "start now" is still the first words). Open design choices that the producer left to the owner on purpose and that you should not count as defects unless the text is wrong: #921 Later as an umbrella, partial links on large Later issues keeping #770, #775, #776 and #10554 whole Later, the single 19-story lane E1-L1, #924 owner. Report any new defect the fixes introduced, and say in one line that no earlier blocking finding has come back.

== tool trace and check output ==
--- T7 trace (run from R; the script itself was NOT run, as the task says) ---
$ grep -n -i william scripts/check-workmap.py   (saved as ./artifacts/t7-grep.log)
5:the rule that no story is Leandro's or William's (William left on 15 Dec 2026), GitHub assignees, repeat-safe link script, the page,
203:# 10 Leandro and William left the project (Leandro on 4 Dec, William on 15 Dec 2026; owner ruling of 15 Dec: all William's stories went to Clay an
204:# so no story may have either of them as its owner. This check names William by design.
205:bad = [f"#{s['issue']} is still planned for {s['_owner']}, who left the project" for s in stories if s["_owner"] in ("Leandro", "William")]
206:check("10 no story is Leandro's or William's", bad, f"{len(stories)} stories, owners: {', '.join(sorted({s['_owner'] for s in stories}))}")
231:                elif live and live["state"] == "OPEN": bad.append(f"#{k} is open and still assigned to swill-ib on GitHub, and William left on 15 
323:# 21 the handoff folder plan/work-map/iteration-4/: William left on 15 Dec 2026, so the words william and swill-ib (any case) may appear in
325:# This check names William by design and counts lines, not mentions.
326:SENT = "on 4 Dec Leandro left the project and his stories went to William, Ryan and Clay, and on 15 Dec William left the iteration and all his sto
336:        if re.search(r"(?i)william|swill-ib", line) and (rel, n) != ALLOWED: bad.append(f"{rel}:{n} names William or swill-ib: {line.strip()[:80]}
338:check("21 the handoff folder names William only in its one history sentence", bad, f"{len(files)} files read")
$ uv run --no-project python -c "import ast;ast.parse(open('scripts/check-workmap.py').read())"  -> exit 0
$ diff of check 2 (snapshot vs live), saved as ./artifacts/t7-check2.diff
14c14
<     bad = []
---
>     bad, closed, unreadable = [], [], []
19c19
<             bad.append(f"{repo}#{num} not found")
---
>             unreadable.append(f"{repo}#{num}")   # the login cannot read it (for example the GFxAI keys 95079 and 95080): not verifiable, not a failure
21c21
<             bad.append(f"{repo}#{num} is {it['state']}")
---
>             closed.append(f"{repo}#{num}")   # a closed story passes; its milestone is not examined
24c24
<     check("2 every story is open now and not in a milestone", bad, f"{len(opened_since)} issues opened since the pull, not planned: {', '.join(opened_since[:30])}")
---
>     check("2 every story is open now and not in a milestone", bad, f"{len(closed)} stories are closed (they pass); not verifiable, the login cannot read them: {', '.join(unreadable) or 'none'}; {len(opened_since)} issues opened since the pull, not planned: {', '.join(opened_since[:30])}")
$ uv run --no-project python /tmp/t7-check21-test.py  (own test of the check 21 block; saved as ./artifacts/t7-check21-test.log)
good folder -> no failure (expected)
extra mention -> 1 failure (expected 1)
sentence on line 4 -> 2 failures (expected 2: the mention on line 4 and the missing sentence)
sentence twice -> 1 failure (expected 1)
no mention at all -> 1 failure (expected 1)
$ grep -n -i "william" templates/QA-CHECKS-WORKMAP.txt | cut -c1-160
6:Split: the Iteration 4 set is split between Ryan and Clay only: Leandro left on 4 Dec and William on 15 Dec 2026, and no story may be owned by either of them (all of William's stories went to Clay a
10:New links and gates: plan/work-map/gates.tsv holds 29 gates and status notes (held reflect and eval wrapper issues, identity options, pinned plugin, permission decisions, removals); verify each is 
11:Retest of earlier findings (qa/QA-WORKMAP-xlink-round1.md, round2.md and round3.md; round 3 B1 was 28 references lost from the connected decisions, for example the 18-gap mapping of #761 and #10533
13:Retest of review round 1 of 28 Nov (qa/QA-WORKMAP-round1-28nov.md, FAIL, 1 blocking): confirm B1 is fixed (#926 is Clay's, by the card theme and by the files it edits; recount the split; scripts/sp
$ grep -o -i ".\{60\}william.\{60\}" templates/QA-CHECKS-WORKMAP.txt
split between Ryan and Clay only: Leandro left on 4 Dec and William on 15 Dec 2026, and no story may be owned by either of them
786, 793, 734, 10505 to Clay; 857 to Ryan; 820, 867, 878 to William; 40009 to William, 922 to Clay, and 20013, 10514, 918, 1055
ssignee moved, ccsession work still Clay's, and no story is William's (he left on 15 Dec 2026; the rows of that date in the sam
d, M12 two more pairs under Between people, M13 order text. William is GitHub user swill-ib (also in Iteration 3 with #540 and 
r person (on 28 Nov they were Ryan 29, Clay 31, Leandro 18, William 4; today only Ryan and Clay own stories, see check 6), lane
$ grep -c -i "light" templates/QA-CHECKS-WORKMAP.txt ; grep -o -i ".\{40\}lightest.\{40\}\|.\{40\}light stories.\{40\}\|.\{40\}genuinely light.\{40\}" templates/QA-CHECKS-WORKMAP.txt
(no output above means none left)

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
