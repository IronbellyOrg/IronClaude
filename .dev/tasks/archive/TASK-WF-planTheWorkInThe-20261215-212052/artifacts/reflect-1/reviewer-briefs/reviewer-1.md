# Reviewer brief 1 (persona: analyzer, model class: sonnet)

You are the analyzer reviewer of a pre-execution review (UC-1). Audit the tasklist (the plan) against its spec and against the real files it names. Be adversarial: find concrete defects (a claim about a file or number that is false, a required step that no task does, an acceptance check that cannot be satisfied or is circular, a wrong order of tasks, a safety problem). Do not confirm the plan. You are read-only: do not write files, do not run shell commands; Read, Grep and Glob are your tools. Return your card as your final message.
Grade each finding Blocking only if correcting it would change a named decision, required behaviour, acceptance check or quoted number the plan rests on, or a required step is missing, or following the plan would lose or expose data or act outside its declared scope. Wording, formatting, a wrong label on a true statement is a MINOR finding. A real weakness that nothing named rests on is a MAJOR finding that is not blocking.

## T1 card excerpt

# Tier 1 reflection card (UC-1, pre-execution)

Spec: ./source.md (snapshot of the brief). Tasklist: ./TASK-WF-planTheWorkInThe-20261215-212052.md (14 tasks, 6 phases).
Parsed requirement IDs (R-, REQ-, SPEC-, T-): 0. Inferred rows (Pass 2): 15. inferred_count > parsed_count, so coverage_degraded: parsed-sparse (table-wide pre-filter: no Tier 1 stop).

## Coverage matrix (all rows inferred, quote-pinned, containment by reading the matching task)

| Id | Quote (source.md) | Line | Task | Match |
|----|-------------------|------|------|-------|
| INF-001 | "Add one row per William story (the 24 of epic E4, closed ones included so counts stay whole) to `plan/person-overrides.tsv`" | 17 | Task 2 | covered |
| INF-002 | "Change `plan/theme-owner.tsv` rows 6 and 9 from William to Clay." | 17 | Task 2 | covered |
| INF-003 | "Make `scripts/split4.sh` stop giving William a share" | 18 | Task 6 | covered |
| INF-004 | "update the William checks in `scripts/check-workmap.py` (15 mentions)" | 18 | Task 8 | covered |
| INF-005 | "plus the single William mentions in `scripts/epic-files4.py`, `scripts/by-owner-table.py` and `scripts/work-map.sh`" | 18 | Task 9 | covered |
| INF-006 | "Re-run in the 6 Dec order" | 19 | Task 10 | covered |
| INF-007 | "then `check-workmap.py` until it prints ALL PASS" | 19 | Task 11 | covered in text, blocked in practice (finding F1) |
| INF-008 | "Delete the six William rows of `plan/assignee-exceptions.tsv`" | 19 | Task 11 | covered |
| INF-009 | "Append a dated entry to `PROCESS.md` and `apply-log.md`; never rewrite history files." | 19 | Task 13 | covered |
| INF-010 | "State the real counts you get" | 19 | Tasks 11, 13 | covered |
| INF-011 | "An independent review of the rebuilt files: a fresh reviewer who has not seen your notes" | 20 | Task 12 | covered |
| INF-012 | "open the pull request with `/sc:pr-submit --monitor 3 --head <branch> --base integration`" | 21 | Task 14 | covered |
| INF-013 | "Decide from how the scripts model iteration membership whether they leave the Iteration 4 handoff" | 13 | Tasks 4, 6, 7 | covered |
| INF-014 | "You write no GitHub issue, assignee, label or board field, and nothing in ClickUp." | 25 | Constraints | covered |
| INF-015 | "Result file (stub first)" | 26 | Tasks 1, 13, 14 | covered |

coverage_pct (parsed): null. coverage_pct_union: 1.0 by containment (15 of 15 have a task). Unmapped: none.

## Grounded findings from reading the files the tasks name

F1 (blocking, missing): the plan cannot reach ALL PASS. `scripts/check-workmap.py:60-83` (check 2) fails every story whose GitHub state is not OPEN (`it["state"] != "OPEN"`). `william-removal/evidence/plan-stories-live.tsv` lists 27 stories as CLOSED today, among them the closed William stories #825 and #1163 that the brief keeps "so counts stay whole". No task changes check 2, and Task 8 lists the edits to that script without it. Task 11 requires ALL PASS. Either check 2 must accept stories closed after the plan was published, or the closed stories must leave the set, which contradicts the brief.

F2 (blocking, decision): Task 2 acceptance says `william-removal/reassign-rows.tsv` lists "22 open issues". The file has 23 rows (18 Clay, 5 Ryan). Rows 376 and 1261 are not among the 24 William plan stories (#376 is already Clay's in `plan/SPLIT-ALL.tsv`, #1261 is not a plan story), and #313 and #825 are in the 24 but not in the file. The check as written cannot be satisfied.

F3 (blocking, decision): Task 10 acceptance names "the 17 Clay keys of Task 2". Task 2 has 18 Clay keys; after the five Iteration 5 moves 13 remain in Iteration 4.

F4 (medium): Task 3 says the raw file shows swill-ib on "seven issues" and clayphi on the two Coder stories. `jq` on `open-issues-raw.json` gives swill-ib on 5 issues (973, 961, 956, 927, 672; 7 was a line count) and Coder 10505 clayphi, 10569 no assignee. The acceptance (zero swill-ib) is unaffected.

F5 (note): Task 5 reads "ten xlink files"; ten are listed (04, 05, 08, 15, 16, 19 to 23). Correct.

## Verdict

Plan is complete in scope, with three blocking defects in its acceptance logic (F1 to F3). confidence_self_report: 0.78.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["INF-001"],"citations":[{"role":"plan","path":"TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=not_applicable (the files audited are in the IronFlow repository, which has no codegraph index; use Read, Grep and Glob only) checked_at=2026-12-15T21:21Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild

Paths in the IronFlow planning folder are relative to /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127 (read them with that prefix). The plan and spec paths are relative to /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052.

### scripts/check-workmap.py:60-83

```python
# 2 live state
# issues carried over from Iteration 3 on 4 Dec keep their release milestone (rel-7.0.0): the owner moved every open Iteration 3 issue into Iteration 4
carried = {int(l.split("\t")[0]) for l in rd("plan/in-set-additions.tsv").splitlines() if "carried over from Iteration 3" in l}
if LIVE:
    state, opened_since = {}, []
    pull = rd("PULL-TIME.txt").strip()
    planned = {(keymap[k][0], keymap[k][1]) for k in by}   # a story opened after the pull (carried over on 4 Dec) is planned (review of 4 Dec, F8)
    for repo in sorted({v[0] for v in keymap.values()}):
        out = gh(["issue", "list", "--repo", repo, "--state", "all", "--limit", "1000", "--json", "number,state,createdAt,milestone"])
        for it in json.loads(out or "[]"):
            state[(repo, it["number"])] = it
            if it["createdAt"] > pull and (repo, it["number"]) not in planned:
                opened_since.append(f"{repo}#{it['number']}")
    bad = []
    for k in by:
        repo, num, _ = keymap[k]
        it = state.get((repo, num))
        if not it:
            bad.append(f"{repo}#{num} not found")
        elif it["state"] != "OPEN":
            bad.append(f"{repo}#{num} is {it['state']}")
        elif it.get("milestone") and k not in carried:
            bad.append(f"{repo}#{num} has milestone {it['milestone']['title']}")
    check("2 every story is open now and not in a milestone", bad, f"{len(opened_since)} issues opened since the pull, not planned: {', '.join(opened_since[:30])}")
```

### scripts/check-workmap.py:202-233

```python
# 10 William and Leandro (owner ruling of 4 Dec: Leandro left the project and William takes most of his work, so William is no longer held to
# light work; the rules left are access: William pushes only to IronClaude, IronOrca and IronFlow (keys below 10000, 20000 to 29999, 80000 to 89999;
# read live on 4 Dec: write there, read or none elsewhere), and nothing on the not-for-William list)
wnot = {int(l.split("\t")[0]) for l in rd("plan/william-not.tsv").splitlines() if l.strip()}
bad = [f"#{s['issue']} is still planned for Leandro, who left the project" for s in stories if s["_owner"] == "Leandro"]
for s in stories:
    if s["_owner"] != "William": continue
    k = s["issue"]
    if k in wnot: bad.append(f"#{k} is on the not-for-William list")
    if not (k < 10000 or 20000 <= k < 30000 or 80000 <= k < 90000): bad.append(f"#{k} is in a repository William cannot push to")
check("10 no story is Leandro's; William holds only work in repositories he can push to", bad, f"{sum(1 for s in stories if s['_owner'] == 'William')} William stories")

# 11 GitHub assignees
nm = {"ironbelly": "Ryan", "clayphi": "Clay", "IB-Lea": "Leandro", "swill-ib": "William"}
raw = json.loads(rd("open-issues-raw.json"))
bad, lea = [], []
rawn = {}
for it in raw: rawn[it["number"]] = it
# known, documented differences that the owner's account cannot change (plan/assignee-exceptions.tsv: key, reason)
exc_file = R / "plan/assignee-exceptions.tsv"
exc = {int(l.split("\t")[0]) for l in exc_file.read_text().splitlines() if l.strip()} if exc_file.exists() else set()
for k, s in by.items():
    repo, num, _ = keymap[k]
    # open-issues-raw.json holds every repo: match by url
    for it in raw:
        if it.get("url", "").endswith(f"{repo}/issues/{num}"):
            # Leandro left on 4 Dec: an IB-Lea assignee is listed for the board update, never a failure
            if any(a["login"] == "IB-Lea" for a in it["assignees"]): lea.append(f"#{k}")
            who = [nm[a["login"]] for a in it["assignees"] if a["login"] in nm and a["login"] != "IB-Lea"]
            if who and s["_owner"] not in who and k not in exc: bad.append(f"#{k} is assigned on GitHub to {who} but planned for {s['_owner']}")
            if it["assignees"] and not who and not any(a["login"] == "IB-Lea" for a in it["assignees"]): bad.append(f"#{k} is assigned to someone outside the four: {[a['login'] for a in it['assignees']]}")
check("11 GitHub assignees keep their issues", bad, f"still assigned to IB-Lea on GitHub, to swap at the board update: {' '.join(sorted(set(lea)))}")
```

### scripts/split4.sh:22-30

```bash
SHARE=${WILLIAM_SHARE:-0.10}
awk 'BEGIN{FS="|"} /^## Bucket [0-9]+/{b=$0; sub(/^## Bucket /,"",b); sub(/:.*/,"",b)} /^\| *[0-9]+ *\| *#[0-9]+ *\|/{x=$3; gsub(/[ #]/,"",x); print x "\t" b}' plan/BUCKETS.md > /tmp/s4-bucket.tsv
# an IB-Lea assignee is ignored: Leandro left the project on 4 Dec 2026 (owner), so his issues follow overrides and themes
jq -r '.[]|[.assignees[].login|select(. != "IB-Lea")] as $a|[.number,(if ($a|length)==0 then "-" else ($a|join("+")) end),.author.login]|@tsv' open-issues-raw.json > /tmp/s4-people.tsv
awk -F'\t' '$2!="out"{print $1}' plan/min50/EXPANDED-S.tsv > /tmp/s4-inset.tsv
# issues the owner added to the Iteration 4 set by hand (plan/in-set-additions.tsv: issue<TAB>reason), for example verify-and-close chores for William
[ -f plan/in-set-additions.tsv ] && cut -f1 plan/in-set-additions.tsv >> /tmp/s4-inset.tsv || true
[ -f plan/person-overrides.tsv ] || : > plan/person-overrides.tsv
[ -f plan/excluded.tsv ] || : > plan/excluded.tsv   # issues taken out of the set (for example already in Iteration 3)
```

### scripts/split4.sh:36-47

```bash
awk -F'\t' -v share="$SHARE" '
  BEGIN { nm["ironbelly"]="Ryan"; nm["clayphi"]="Clay"; nm["swill-ib"]="William"; sz["XS"]=1; sz["S"]=2; sz["M"]=3; sz["L"]=4; sz["XL"]=5 }
  FILENAME=="/tmp/s4-bucket.tsv" { bucket[$1]=$2; next }
  FILENAME=="/tmp/s4-people.tsv" { asg[$1]=$2; next }
  FILENAME=="/tmp/s4-inset.tsv" { ins[$1]=1; next }
  FILENAME=="plan/theme-owner.tsv" { th[$1]=$2; next }
  FILENAME=="plan/person-overrides.tsv" { po[$1]=$2; por[$1]=$3; next }
  FILENAME=="/tmp/s4-needs.tsv" { hasneeds[$1]=1; next }
  FILENAME=="/tmp/s4-scope.tsv" { inscope[$1]=1; next }
  FILENAME=="/tmp/s4-cctheme.tsv" { cct[$1]=1; next }
  FILENAME=="plan/excluded.tsv" { exc[$1]=1; next }
  FILENAME=="plan/william-not.tsv" { wnot[$1]=1; next }
```

### scripts/mapinputs.sh:14-18

```bash
awk '/^## Issue [0-9]+:/{cur=$3; sub(/:$/,"",cur)} /^- \*\*Iteration fit:\*\*/{f=$0; sub(/^- \*\*Iteration fit:\*\* */,"",f); sub(/[ ,.:;].*$/,"",f); fit[cur]=f} /^- \*\*Fit reason:\*\*/{r=$0; sub(/^- \*\*Fit reason:\*\* */,"",r); rs[cur]=r} END{for (k in fit) print k "\t" fit[k] "\t" rs[k]}' cards/batch-*-cards.md > /tmp/mi-fit.tsv
awk -F'\t' 'FILENAME=="plan/SPLIT-ALL.tsv"{inn[$1]=$2; next} FILENAME=="plan/min50/EXPANDED-S.tsv"{why[$1]=$8; wave[$1]=$2; next}
  { k=$1; if (inn[k]=="Y") { note="In Iteration 4"; if (wave[k]=="Q") note=note " (an open question is answered inside the work)"; else if (wave[k]=="F") note=note " (after the issue it needs)" }
    else { r=$3; if (length(r)>170) r=substr(r,1,170) "..."; note="Later, not in Iteration 4 (" $2 "): " ((k in why && why[k]!="")?why[k] ". ":"") r }
    gsub(/\t/," ",note); print k "\t-\t-\t" note }' plan/SPLIT-ALL.tsv plan/min50/EXPANDED-S.tsv /tmp/mi-fit.tsv > /tmp/mi-over.tsv
```

Plan under review: /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md (read it whole; it is the tasklist).

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
|  INF-001 :  "Add one row per William story (the 24 of epic E4, closed ones includ |  Task 2  |  covered  | source.md: 17  |
|  INF-002 :  "Change `plan/theme-owner.tsv` rows 6 and 9 from William to Clay."  |  Task 2  |  covered  | source.md: 17  |
|  INF-003 :  "Make `scripts/split4.sh` stop giving William a share"  |  Task 6  |  covered  | source.md: 18  |
|  INF-004 :  "update the William checks in `scripts/check-workmap.py` (15 mentions |  Task 8  |  covered  | source.md: 18  |
|  INF-005 :  "plus the single William mentions in `scripts/epic-files4.py`, `scrip |  Task 9  |  covered  | source.md: 18  |
|  INF-006 :  "Re-run in the 6 Dec order"  |  Task 10  |  covered  | source.md: 19  |
|  INF-007 :  "then `check-workmap.py` until it prints ALL PASS"  |  Task 11  |  covered in text, blocked in practice (finding F1)  | source.md: 19  |
|  INF-008 :  "Delete the six William rows of `plan/assignee-exceptions.tsv`"  |  Task 11  |  covered  | source.md: 19  |
|  INF-009 :  "Append a dated entry to `PROCESS.md` and `apply-log.md`; never rewri |  Task 13  |  covered  | source.md: 19  |
|  INF-010 :  "State the real counts you get"  |  Tasks 11, 13  |  covered  | source.md: 19  |
|  INF-011 :  "An independent review of the rebuilt files: a fresh reviewer who has |  Task 12  |  covered  | source.md: 20  |
|  INF-012 :  "open the pull request with `/sc:pr-submit --monitor 3 --head <branch |  Task 14  |  covered  | source.md: 21  |
|  INF-013 :  "Decide from how the scripts model iteration membership whether they  |  Tasks 4, 6, 7  |  covered  | source.md: 13  |
|  INF-014 :  "You write no GitHub issue, assignee, label or board field, and nothi |  Constraints  |  covered  | source.md: 25  |
|  INF-015 :  "Result file (stub first)"  |  Tasks 1, 13, 14  |  covered  | source.md: 26  |
