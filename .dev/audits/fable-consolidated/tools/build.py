"""Render the consolidated report from catalog.json (parse.py), areas.py, verified.py and areadata.py.

Run from the repository root:  uv run python .dev/audits/fable-consolidated/tools/build.py [<commit the issue bodies link>] [<commit the comments link>]
Writes CONSOLIDATED.md, areas/*.md, issues/*.md and raw-records.md beside the tools folder. Reads the issue numbers
from issues/numbers.json when that file exists ({"<area key>": <number>}).
"""
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
sys.path.insert(0, str(HERE))
from areadata import INFO  # noqa: E402
from areas import AREAS, BY_NUMBER, NOT_FINDINGS, S, area_of  # noqa: E402
from verified import FILES, HIGH_A2  # noqa: E402

SHA = sys.argv[1] if len(sys.argv) > 1 else "ironbelly/cleanupaudit-fable"
REPO = "IronbellyOrg/IronClaude"
BASE = f"https://github.com/{REPO}/blob/{SHA}/.dev/audits/fable-consolidated"
# the comments are posted after the issues exist, so they may link a later commit than the issue bodies do
BASE2 = f"https://github.com/{REPO}/blob/{sys.argv[2] if len(sys.argv) > 2 else SHA}/.dev/audits/fable-consolidated"
DATE = "2026-12-25"
NUMF = OUT / "issues" / "numbers.json"
NUMS = json.loads(NUMF.read_text()) if NUMF.exists() else {}

PARENT = re.compile(r"(https://github\.com/)?SuperClaude-Org(/SuperClaude_Framework)?|SuperClaude_Framework")
SECRET = re.compile(r"(gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}"
                    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----|eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,})")


def scrub(t):
    t = PARENT.sub("[the public parent repository]", t)
    t = SECRET.sub("[removed: looked like a secret]", t)
    t = t.replace("sc:issue:claim", "sc-issue claim marker").replace("sc:issue:accuracy-check", "sc-issue accuracy-check marker")
    return t.replace(" \u2014 ", ": ").replace("\u2014", ", ").replace("\u2013", "-")


def nomention(t):
    """GitHub notifies the owner of any @name outside a code span; break those."""
    parts = t.split("`")
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r"(^|[^\w`/.])@(?=[A-Za-z0-9])", r"\1(at)", parts[i])
    return "`".join(parts)


def one(t):
    return re.sub(r"\s+", " ", str(t or "")).strip()


def short(t, n):
    t = one(t)
    if len(t) <= n:
        return t
    t = t[:n].rsplit(" ", 1)[0]
    if t.count("`") % 2:
        t += "`"
    return t + " ..."


def cell(t):
    return one(t).replace("|", "\\|")


RANK = ["high", "delete candidate", "move", "merge candidate", "medium", "broken reference", "low", "look at", "nit", "note"]
AUD = {"A1": "audit 1", "A2": "audit 2", "A3": "audit 3"}


def grade(e):
    s = e["sev"].split(" (")[0]
    if not s:
        s = {"delete": "delete candidate", "move": "move", "merge": "merge candidate", "broken-ref": "broken reference"}.get(e["kind"], "note")
    return s


def cid(e):
    return f"C-{e['n']:04d}"


def assign(e):
    n = e["n"]
    f = (e.get("file") or "").split(":")[0]
    if n in NOT_FINDINGS or e["kind"] == "wiring-note":
        return "notf", f
    if n in BY_NUMBER:
        a, p = BY_NUMBER[n]
        return a, (p or f)
    if e["audit"] == "A1" and e["kind"] == "merge":
        fs = e["files"]
        pl = [x for x in fs if x.startswith("plugins/")]
        ot = [x for x in fs if not x.startswith("plugins/")]
        if pl and any(x.startswith(S) for x in ot):
            return "plugin", pl[0]
        if pl:
            return area_of(ot[0]), ot[0]
        for x in fs:
            if "anti_sycophancy" in x or x.startswith(S + "templates/"):
                return area_of(x), x
        return area_of(fs[0]), fs[0]
    assert f, e
    return area_of(f), f


def tag(e, pf):
    if e["n"] in HIGH_A2:
        return HIGH_A2[e["n"]][0]
    if e["audit"] == "A2":
        return "N"
    if e["audit"] == "A1" and e["kind"] == "merge":
        return "V"  # all 93 identical sets were compared again byte for byte
    if grade(e) in RANK[:4]:
        v = FILES.get(pf) or FILES.get((e.get("file") or "").split(":")[0])
        return v[0] if v else "U"
    return "N"


TAGW = {"V": "VERIFIED", "U": "UNVERIFIED", "N": "NOT RE-READ"}
CURATED = {
    S + "rules/core/anti_sycophancy.md": "same fault seen two ways: audit 1 saw two identical files and proposed a merge; audit 3 and the code review found that this file ships the wrong text. Restore the right text; do not merge",
    "SECURITY.md": "audit 3 and the code review name the same fault (the policy of another project); audit 1 only asked for a look",
    S + "commands/validate-tests.md": "the audits name the same fault: the default folder `tests/sc-task/` does not exist",
    S + "skills/sc-validate-tests-protocol/SKILL.md": "the audits name the same fault: the skill describes a test suite that is not in the repository",
    S + "skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh": "same fault from two sides: the code review found it by reading, and audit 3 hit it while it ran",
    "docs/swarm/lens-contribution-policy.md": "the audits disagree: audit 1 would delete this pointer page; audit 3 would keep the path and move the real document onto it",
}


def kindword(e):
    return {"delete": "delete", "move": "move", "merge": "merge"}.get(e["kind"], "look at")


def agreement(pf, es):
    auds = sorted({e["audit"] for e in es})
    if pf in CURATED:
        return CURATED[pf]
    if len(auds) == 1:
        return f"only {AUD[auds[0]]} names this file"
    parts = []
    k1 = sorted({kindword(e) for e in es if e["audit"] == "A1"})
    k3 = sorted({kindword(e) for e in es if e["audit"] == "A3"})
    if k1 and k3:
        strong1, strong3 = [k for k in k1 if k != "look at"], [k for k in k3 if k != "look at"]
        if strong1 == ["merge"] and not strong3:
            parts.append("audit 1 found an identical copy of this file; audit 3 raises another point about it; no conflict")
        elif strong1 == strong3:
            parts.append("audits 1 and 3 agree (" + (" and ".join(strong1) if strong1 else "both ask for a look") + ")")
        else:
            parts.append(f"audits 1 and 3 disagree: audit 1 says {' and '.join(strong1 or ['look at'])}, audit 3 says {' and '.join(strong3 or ['look at'])}")
    if "A2" in auds:
        if any(kindword(e) != "look at" for e in es if e["audit"] != "A2"):
            parts.append("the code review lists defects in a file that a cleanup audit would remove, move or merge: decide the file first, then fix only what stays")
        else:
            parts.append("the code review and the cleanup audit name different faults here; no conflict")
    return "; ".join(parts)


def disagree(es):
    k1 = {kindword(e) for e in es if e["audit"] == "A1"} - {"look at"}
    k3 = {kindword(e) for e in es if e["audit"] == "A3"} - {"look at"}
    return bool({e["audit"] for e in es} >= {"A1", "A3"} and k1 != k3 and not (k1 == {"merge"} and not k3))


def src_label(e):
    if e["audit"] == "A2":
        if e["kind"] == "cross":
            return f"audit 2 (code review, cross-cutting observation, {e.get('category', 'general')})"
        return f"audit 2 (code review, {e['area2']} {e['num']})"
    return f"{AUD[e['audit']]} ({one(e.get('src', ''))})"


def where(e):
    f = e.get("file") or ""
    if e["audit"] == "A2" and e["kind"] == "defect" and e.get("line"):
        f = f"{f.split(':')[0]}:{e['line']}"
    return f


def full_line(e, pf):
    """One statement with everything the audit said about it."""
    t = tag(e, pf)
    if e["audit"] == "A2" and e["kind"] == "defect":
        body = f"{one(e['title'])}. Evidence: `{one(e['ev']).replace('`', chr(39))}`. Why: {one(e.get('why')) or one(e.get('check'))} Fix: {one(e.get('fix')) or 'none given by the review.'}"
        note = f"VERIFIED for this report: {HIGH_A2[e['n']][1]}" if e["n"] in HIGH_A2 else f"NOT RE-READ by this report; checked in the code review by: {one(e.get('by')) or 'the reviewer only'}"
    elif e["audit"] == "A2":
        body = f"{one(e['title'])}. {one(e['text'])}"
        note = "NOT RE-READ; one reviewer, no second reader"
    else:
        body = one(e["text"])
        if e.get("files") and len(e["files"]) > 1:
            body += " Files: " + ", ".join(f"`{x}`" for x in e["files"]) + "."
        note = {"V": "VERIFIED for this report (see the re-read line above)" if e["kind"] != "merge" or e["audit"] != "A1" else "VERIFIED for this report: the files are still byte-identical",
                "U": "UNVERIFIED: " + ("see the re-read line above" if (FILES.get(pf) or FILES.get((e.get('file') or '').split(':')[0])) else "in the re-read set, but this report did not get to it"),
                "N": "NOT RE-READ by this report"}[t]
    w = where(e)
    return f"- **{cid(e)}** · {src_label(e)} · {grade(e)} · " + (f"`{w}` · " if w else "") + f"{body} *[{note}]*"


def brief_line(e, pf, T):
    if e["audit"] == "A2" and e["kind"] == "defect":
        body = short(e["title"], T) + (f" Evidence: `{short(e['ev'], max(40, T // 3)).replace('`', chr(39))}`" if T >= 120 else "")
    elif e["audit"] == "A2":
        body = short(e["title"], T)
    else:
        body = short(e["text"], T)
    w = where(e)
    return f"  - {cid(e)} · {AUD[e['audit']]} · {grade(e)} · " + (f"`{w}` · " if w and w.split(':')[0] != pf or ':' in w else "") + f"{body} [{TAGW[tag(e, pf)]}]"


# ---------------------------------------------------------------- load and group
CAT = json.loads((HERE / "catalog.json").read_text())
by_area = collections.defaultdict(lambda: collections.defaultdict(list))
for e in CAT:
    a, pf = assign(e)
    by_area[a][pf].append(e)
KEYS = [a[0] for a in AREAS]
assert set(by_area) <= set(KEYS) | {"notf"}, set(by_area) - set(KEYS)


def entries(k):
    out = []
    for pf, es in by_area[k].items():
        es = sorted(es, key=lambda e: (RANK.index(grade(e)), e["n"]))
        out.append(dict(pf=pf, es=es, top=grade(es[0]), auds=sorted({e["audit"] for e in es}), agree=agreement(pf, es)))
    return sorted(out, key=lambda x: (RANK.index(x["top"]), x["pf"]))


NEW = [a for a in AREAS if not a[0].startswith("x")]
OLD = [a for a in AREAS if a[0].startswith("x")]
NN = {a[0]: f"{i:02d}" for i, a in enumerate(NEW, 1)}
for a in OLD:
    NN[a[0]] = "9" + str(OLD.index(a) + 1)
NAME = {a[0]: a[1] for a in AREAS}
TITLE = {a[0]: a[2] for a in AREAS}
ENT = {k: entries(k) for k in KEYS}


def afile(k):
    return f"areas/{NN[k]}-{NAME[k]}.md"


def issue_title(k):
    return f"Audit follow-up {NN[k]}: {TITLE[k]}"


def counts(es_list):
    c = collections.Counter(e["audit"] for x in es_list for e in x["es"])
    return c["A1"], c["A2"], c["A3"]


def write(rel, text):
    text = scrub(text).rstrip() + "\n"
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    return text


# ---------------------------------------------------------------- area files
def area_md(k):
    ents = ENT[k]
    a1, a2, a3 = counts(ents)
    n = a1 + a2 + a3
    L = [f"# Area {NN[k]}: {TITLE[k]}", "",
         f"Part of the consolidated report `.dev/audits/fable-consolidated/CONSOLIDATED.md` (written {DATE}). "
         f"This file holds {n} statements of the three audits about {len(ents)} files or subjects: audit 1 (cleanup audit of 2026-12-23) {a1}, "
         f"audit 2 (code review of 2026-12-25) {a2}, audit 3 (three-pass cleanup audit of 2026-12-25) {a3}. Each statement appears here and nowhere else in the report.", ""]
    if k in INFO:
        num = NUMS.get(k)
        L += [f"Sub-issue: {'#' + str(num) if num else 'see CONSOLIDATED.md'} ({INFO[k]['prio']}, {INFO[k]['type']}). Issue text: `.dev/audits/fable-consolidated/issues/{NN[k]}-{NAME[k]}.md`.", ""]
    else:
        L += [f"No new issue: these statements were added to the existing open issue {k[1:]} as one comment (`.dev/audits/fable-consolidated/issues/{NAME[k]}-comment.md`).", ""]
    L += ["Tags: VERIFIED = this report read the file and line again on 2026-12-25 and the claim holds. UNVERIFIED = the claim is a high finding or a delete, move or merge "
          "recommendation that this report could not confirm. NOT RE-READ = taken from the audit as written. Statements are sorted by grade inside each file.", ""]
    for x in ents:
        pf = x["pf"]
        L.append(f"### `{pf}`")
        L.append(f"Audits: {', '.join(a[1] for a in x['auds'])} · statements: {len(x['es'])} · strongest grade: {x['top']} · Agreement: {x['agree']}.")
        v = FILES.get(pf)
        if v:
            L.append(f"Re-read for this report ({TAGW[v[0]]}): {v[1]}")
        L += [full_line(e, pf) for e in x["es"]]
        L.append("")
    return "\n".join(L)


def notf_md():
    es = sorted((e for pf in by_area["notf"].values() for e in pf), key=lambda e: e["n"])
    L = ["# Statements that are not findings", "",
         f"{len(es)} statements of the audits say that nothing was found, or are notes the audit itself marks as 'not a recommendation'. "
         "They are listed here once so that every statement of the three audits has a place; they belong to no work area and no issue.", "",
         "## Audit 3: 'nothing found' lines of the file-to-file comparison", ""]
    L += [f"- **{cid(e)}** · {one(e.get('src'))} · {one(e['text'])}" for e in es if e["audit"] == "A3"]
    L += ["", "## Audit 1: wiring notes (the audit marks them 'not a recommendation')", ""]
    L += [f"- **{cid(e)}** · `{e['file']}` · {one(e['text'])}" for e in es if e["audit"] == "A1"]
    return "\n".join(L), len(es)


# ---------------------------------------------------------------- issue bodies
def findings_md(k, T):
    ents = ENT[k]
    a1, a2, a3 = counts(ents)
    L = ["## Findings", "",
         f"{a1 + a2 + a3} statements about {len(ents)} files or subjects (audit 1, the cleanup audit of 2026-12-23: {a1}; audit 2, the code review of 2026-12-25: {a2}; "
         f"audit 3, the three-pass cleanup audit of 2026-12-25: {a3}). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in "
         f"[{afile(k)}]({BASE}/{afile(k)}); find a statement there by its C-number.", "",
         "Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. "
         "NOT RE-READ = taken from the audit as written; read the line before you rely on it.", ""]
    same = [x for x in ents if all(e["audit"] == "A1" and e["kind"] == "merge" for e in x["es"])] if k == "plugin" else []
    for x in ents:
        if x in same:
            continue
        L.append(f"- `{x['pf']}` (strongest grade: {x['top']}; {x['agree']})")
        v = FILES.get(x["pf"])
        if v:
            L.append(f"  - Re-read ({TAGW[v[0]]}): {short(v[1], max(T, 200))}")
        L += [brief_line(e, x["pf"], T) for e in x["es"]]
    if same:
        ids = [cid(e) for x in same for e in x["es"]]
        L.append(f"- {len(same)} plugin files that audit 1 found byte-identical to their source under `src/superclaude/` and that no other statement names "
                 f"(merge candidates, VERIFIED: still identical on 2026-12-25; the file names are in the area file): {', '.join(ids)}")
    return "\n".join(L)


def dec_rows(d):
    rows = []
    for i, (q, opts, pick, why, auth) in enumerate(d["decisions"], 1):
        o = " ".join(f"`D{i}-{l}`: {t}." for l, t in opts)
        rows.append(f"| D{i} | {cell(q)} | {cell(o)} | `D{i}-{pick}`, because {cell(why)} ({auth}) | OPEN. N/A: no dependency |")
    return rows


def plain_words(d):
    L = ["## In plain words", "", f"Background: {d['problem']} Three audits of the code base found this; they changed no source file.", ""]
    if d["decisions"]:
        L.append("What each answer does:")
        for i, (q, opts, pick, why, auth) in enumerate(d["decisions"], 1):
            L += [f"- `D{i}-{l}`: {t}." for l, t in opts]
    else:
        L.append("What each answer does: No answer needed. A worker can plan and do this work from the steps below.")
    L += ["", f"Risks: if nothing is done, this stays true: {d['why']}. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, "
          "so every removal starts with a reference search.", "",
          "Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: "
          f"[CONSOLIDATED.md]({BASE}/CONSOLIDATED.md)."]
    return L


PRWORD = ("the owner's order of 2026-12-25 for these sub-issues was \"claiming each of them with full pipeline and the submit flag\"")


def done_lines(d):
    return [
        "- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. "
        f"Check: one line per C-number in `gh pr view <number> --repo {REPO} --json body`.",
        f"- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `{d['tests'][0]}`.",
        "- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), "
        "every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.",
    ] + [f"- [ ] {x}" for x in d["done"]] + [
        "- [ ] Tests, lint and sync pass: " + ", ".join(f"`{t}`" for t in d["tests"]) + ", `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.",
        f"- [ ] The pull request goes through `/sc:pr-submit --monitor 3` ({PRWORD}), and its URL starts with `https://github.com/{REPO}/pull/`.",
    ]


def issue_standard(k, T):
    d = INFO[k]
    nd = len(d["decisions"])
    L = [f"**Priority:** {d['prio']}", ""] + plain_words(d) + ["", "## [HUMAN]", ""]
    ask = (f"**The owner is asked to answer the {nd} decision{'s' if nd > 1 else ''} in the table below**" if nd
           else "**Nobody is asked to decide anything: a worker is asked to plan and fix the findings listed at the end**")
    L += [f"**TL;DR.** {d['problem']} {ask}. Nothing is built or changed yet: the findings come from three audits that changed no source file.", "",
          f"**Priority.** {d['prio']}: {d['why']}.", ""]
    if nd:
        L += [f"**Decisions: {nd} open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, "
              "and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.", "",
              "| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |", "|---|---|---|---|---|"] + dec_rows(d)
    else:
        L += ["**Decisions: 0 open.** N/A: no open decision"]
    L += ["", f"*Written {DATE} by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*", "", "## [/HUMAN]", "", "## [AGENT]", "",
          f"**Tags.** VERIFIED (read the line or ran the read-only command beside it, {DATE}, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), "
          "INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.", "",
          "**Goals and non-goals.**", ""]
    L += [f"- G{i}: {g}" for i, g in enumerate(d["goals"], 1)]
    L += [f"- N{i}: {g}" for i, g in enumerate(d["nongoals"], 1)]
    L += ["", "**Facts** (re-run the command; add \"volatile\" to the tag when it can change within hours). The full list of findings is at the end of this issue, under \"Findings\".", "",
          "| ID | Fact | Tag | Re-check (read-only) |", "|---|---|---|---|"]
    L += [f"| F{i} | {cell(f)} | VERIFIED | `{cell(c)}` |" for i, (f, c) in enumerate(d["facts"], 1)]
    L += ["", "## What was tried", "",
          "- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.",
          "- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section \"Work areas\").",
          f"- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: {d['size']}. Drawback: most statements below grade high were not re-read for the consolidated report, "
          "so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.",
          "- **Steps (the fix approach; a proposal until the owner answers).**"]
    L += [f"  - Step {i}: {s}" for i, s in enumerate(d["steps"], 1)]
    L += ["", "## Test plan", ""]
    L += [f"- Run before and after the change: `{t}`." for t in d["tests"]]
    L += ["- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.",
          "- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.",
          "- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.", "",
          "## Relevant files and links", "",
          f"- Repo: {REPO}. Base branch: integration. Allowed files: {d['allowed']}; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.",
          f"- [{afile(k)}]({BASE}/{afile(k)}): every statement of this area in full, with evidence. Read only; do not edit the report.",
          f"- [CONSOLIDATED.md]({BASE}/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.",
          f"- Related issues and pull requests: #1703 (the cleanup audit this follows up). {d['related']}", "",
          "## Done when", ""] + done_lines(d)
    pick = ("Your first output is a recommendation to the owner (`ironbelly`) on the open decisions, in plain English, with evidence from the facts and findings here. Change no file until the owner answers in chat."
            if nd else "There is no open decision, so your first output is the plan for the steps above (`/sc:workflow`), then the work itself.")
    L += ["", "## Pick-up note", "",
          f"You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. {pick} Do not redo the audits; re-verify only what you rely on.", "",
          "**Re-check first** (read-only; if an output differs from the fact list, say so and stop).", "",
          "1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number."]
    L += [f"{i}. `{c}`: must still show fact F{i - 1}." for i, (f, c) in enumerate(d["facts"][:3], 2)]
    L += ["", "**Forbidden, and stop and ask the owner when:**", "",
          "- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.",
          "- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.",
          "- Do not fix findings of another work area, even in a file you already have open: " + " ".join(d["nongoals"]),
          "- No secrets, tokens or personal data in the body, a diff or a comment.", "",
          f"**Not verified (do not state as facts).** {d['unverified']}", "", findings_md(k, T), "", "## [/AGENT]", "", "<!-- issue-template: standard -->"]
    return "\n".join(L)


def issue_full_plugin(T):
    k = "plugin"
    d = INFO[k]
    q, opts, pick, why, auth = d["decisions"][0]
    a1, a2, a3 = counts(ENT[k])
    L = [f"**Priority:** {d['prio']}", ""] + plain_words(d) + [
        "", "---", "", "## 👤 [HUMAN]", "", "> [!IMPORTANT]",
        f"> ⚡ **TL;DR.** `plugins/superclaude/` is a **second copy** of the source that is **kept by hand**: 48 of its 149 files differ from `src/superclaude/`, its **build cannot run**, and every built package carries it. "
        "Anyone who installs the plugin gets stale and partly broken files. **The owner is asked to answer one question: retire the plugin copy, or repair its build and regenerate it.** "
        "Nothing is built or changed yet; the normal install path (`superclaude install`, which reads `src/superclaude/`) is not changing.", "",
        "| | |", "|---|---|",
        f"| 🎫 **Case** | [Issue 1703](https://github.com/{REPO}/issues/1703), \"the cleanup audit\"; this is work area {NN[k]} of its consolidated report |",
        "| 🚀 **Its session** | N/A: no session |",
        "| 🔴 **Risk** | Stale agents, commands and hook scripts reach whoever installs the plugin, and nothing shows it: no test compares the copy with its source, and the build that would regenerate it fails. A careless removal breaks the installer fallback and about 60 test lines |",
        "| 🛠️ **Fix** | N/A: no fix proposed until the owner answers D1 |", "",
        "```mermaid", "flowchart LR",
        '    A["📄 src/superclaude: the source"] --> B["🤖 copied by hand, no working build"]',
        '    B --> C["⚠️ plugins/superclaude: 48 of 149 files differ"]',
        '    C --> D["❌ make build-plugin fails: manifest folder missing"]',
        '    C --> E["⚠️ every built package carries the copy"]',
        '    A -. "true values" .-> F["✅ superclaude install reads src only"]', "```", "",
        "| | ❌ Assumed | ✅ True |", "|---|---|---|",
        "| **The plugin copy** | It mirrors the source | 100 files identical, 48 different, 1 without a source (measured 2026-12-25) |",
        "| **The build** | `make build-plugin` regenerates it | The script needs `plugins/superclaude/manifest`, which does not exist; the Makefile itself calls the target broken |",
        "| **The hook settings** | They point inside the plugin | 14 command lines point at `~/.claude/hooks` |",
        "| **The package** | It ships only what is used | `pyproject.toml:82` puts `plugins/` into every built package; no code reads it |", "",
        "### 🗳️ Decisions: 🟡 1 open, ✅ 0 answered (answer in chat; no file needed)", "",
        "**None is decided.** Every card stays `OPEN` until you answer in chat, and every \"pick\" is the AI agents' suggestion, not yours. 📎 The 1 card is in the **first comment on this issue**, headed "
        "\"🗳️ Decision cards D1 to D1\"; agents must read it before answering. Answer by its code (for example `D1-a`). Silence changes nothing. Suggested order: N/A: one card. "
        "When the card is answered, update the heading counts, this index and the settled table.", "",
        "| ID | The question, in plain English | Status | Needs first | Reply with |", "|---|---|---|---|---|",
        f"| **D1** | {cell(q)} | 🟡 OPEN, awaiting you | nothing | `D1-a` `D1-b` `D1-c` |", "",
        "🅿️ **Parked, not asked here** (owner-only; an agent may only recommend): N/A: nothing parked", "",
        "<details>", "<summary>🏷️ Labels and classes: what they mean</summary>", "",
        "Each premise carries one authority label. **Only these may be reported as \"decided\":** *Owner answer* (you answered that exact question), *Owner ruling* (you settled a disputed rule), "
        "*Owner direction* (you stated a goal; for that goal only). **Never:** *Agent-accepted default* (a reversible default agents picked), *Agent triage* (an agent narrowed, deferred or moved work), "
        "*Inference* (reasoned from facts), *Unverified* (nobody checked; never build on it). Class: **Open** needs your answer; **Decided** you answered; **Locked in** follows from a decision of yours; "
        "**Moved** another issue owns it. `N/A: reason` means the source holds nothing for that field; it is never a guess.", "", "</details>", "",
        "<details>", "<summary>✅ Already settled: 0 decided by you, 0 locked (provisional), 2 not yet your decision, 2 fact. Open to see who decided what.</summary>", "",
        "| ID | What is settled | Class | Label | Your words found? | What was checked |", "|---|---|---|---|---|---|",
        "| S1 | The source of truth for agents, commands, skills and hooks is `src/superclaude/` | N/A: a fact | N/A | Not found | Read the project file `CLAUDE.md`, section \"Component Sync\" |",
        "| S2 | The routing guide must be copied byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, and tests check it | N/A: a fact | N/A | Not found | Read the project file `CLAUDE.md`, section \"Key Documentation Files\"; the tests were not run |",
        "| S3 | Single plugin files are not edited by hand to match their source | 🟡 OPEN (default you can lift) | Agent-accepted default | Not found | Nothing beyond the audits |",
        "| S4 | The three root folders `agents/`, `commands/`, `skills/` are decided in their own sub-issue | 🟡 OPEN | Agent triage | Not found | The split into work areas in the consolidated report |", "",
        "</details>", "", "", "### ✅ Check an agent's answer", "",
        "- [ ] Does the answer name D1 and one of `D1-a`, `D1-b`, `D1-c`, and keep the options as written on the card?",
        "- [ ] Does it show a reference search for `plugins/superclaude` before any removal?",
        "- [ ] Does it keep or deliberately replace the routing-guide copy that the project file requires (S2)?",
        "- [ ] Does it change release test row P1 (issue 1532) and `docs/testing/release/plugin-drift.md` together with the tree?",
        "- [ ] Edits nothing under `~/.claude/`, stages nothing under `.claude/`, opens a pull request only through `/sc:pr-submit --monitor 3`", "",
        "> [!CAUTION]",
        "> 🚫 No GitHub write, push or merge without **your typed go in chat**. Do not run `make sync-plugin-repo` (it copies into another repository). Do not edit plugin files one by one to match their source.", "",
        f"🔎 *Written {DATE} by one AI agent (Claude Fable 5.2) from three audits. Facts tagged VERIFIED in the `[AGENT]` record were re-run by that agent, not by a second reader. Not verified: {d['unverified']}*", "",
        "<details>", "<summary>📖 Glossary</summary>", "", "| Term | Meaning |", "|---|---|",
        "| **Plugin copy** | The folder `plugins/superclaude/`: agents, commands, skills and hooks packaged so that Claude Code can load them as a plugin |",
        "| **Source** | The folder `src/superclaude/`, which `superclaude install` reads |",
        "| **Manifest** | The small files that tell Claude Code what a plugin contains; the build script expects them in `plugins/superclaude/manifest` |",
        "| **Retire** | Remove the copy and everything that only exists for it, after searching for references |",
        "| **Regenerate** | Rebuild the whole copy from the source with one command, so no file is kept by hand |", "", "</details>", "",
        "## 👤 [/HUMAN]", "", "---", "", "## 🤖 [AGENT]", "",
        "**Read order.** 🔴 REQUIRED: this quick reference, \"Done when\", the Pick-up note (Forbidden), the settled table in the `[HUMAN]` block, and the decision card D1 in the first comment, headed "
        "\"🗳️ Decision cards D1 to D1\". 🟡 OPTIONAL, read only for evidence: \"What was tried\" and the Findings list at the end. N/A: no follow-up part.", "",
        f"**Tags.** **VERIFIED** (the source line was read or the read-only command beside it was run, {DATE}, between 02:00 and 05:00 UTC), **INFERRED** (reasoned from verified facts), "
        f"**UNVERIFIED** (not checked; never build on it). No judge was used. Fact IDs F1 to F{len(d['facts'])} below are stable: cite them in your answer. Decision ID D1 is the one open decision.", "",
        "### Quick reference (REQUIRED)", "",
        f"**Metadata.** Component: the plugin copy `plugins/superclaude/` and its build. Projects affected: N/A: one project. Base branch: integration. Effort in hours: N/A: not known: no estimate was run. "
        f"Written {DATE} by one AI agent (Claude Fable 5.2).", "",
        f"**Priority.** {d['prio']}: {d['why']}.", "", "| | Goals | Non-goals (do not do here) |", "|---|---|---|"]
    for i in range(max(len(d["goals"]), len(d["nongoals"]))):
        g = f"G{i + 1}: {d['goals'][i]}" if i < len(d["goals"]) else ""
        n = f"N{i + 1}: {d['nongoals'][i]}" if i < len(d["nongoals"]) else ""
        L.append(f"| {i + 1} | {cell(g)} | {cell(n)} |")
    L += ["", f"**Preflight.** Before anything else run the {len(d['facts'])} commands in the Pick-up note under \"Re-check these first\". If any output differs from the fact register, say so in your first message and stop.", "",
          "**Stop and ask the owner** when: you need D1; a step would write to GitHub, push, merge or run a forbidden command; a diff would leave the allowed files (guardrails G-a below); "
          "a test that pins the plugin tree must change in a way the card does not name; or a recheck contradicts the register.", "",
          f"**Guardrails for the change.** (a) Allowed files: {d['allowed']}, plus N/A: none. (b) Keep the diff small: for D1-a the removal of the tree and of the lines that name it, "
          "with no other edit, at most 400 changed lines outside deleted files; for D1-b the build repair and one regenerated tree; a larger diff needs the owner's word. "
          "(c) No secrets, tokens or personal data in the body, the diff or any comment.", "",
          "**Fact register** (re-run the command; \"volatile\" facts change within hours).", "", "| ID | Fact | Recheck | Kind |", "|---|---|---|---|"]
    L += [f"| F{i} | {cell(f)} | `{cell(c)}` | stable |" for i, (f, c) in enumerate(d["facts"], 1)]
    L += ["", "## What was tried", "", "### 1. Summary for a human", "", "Moved to the `[HUMAN]` block at the top of this body (it was section 1 here).", "",
          "### 2. Timeline (UTC)", "", "| Time | Event | Tag and source |", "|---|---|---|",
          "| 2026-12-23 | Audit 1 finds 88 plugin files byte-identical to their source and lists them as merge candidates | VERIFIED: all 88 pairs compared again on 2026-12-25 |",
          "| 2026-12-25 | Audit 2 (code review) and audit 3 (three-pass cleanup audit) find the broken build, the hook paths and the drift | VERIFIED for F1 to F4; the other statements were not re-read |",
          "| 2026-12-25 | The consolidated report measures the tree again: 100 identical, 48 different, 1 without a source | VERIFIED: the command of F1 |", "",
          "### 3. Where the plugin copy really comes from (VERIFIED)", "",
          "- **No generator runs.** `scripts/build_superclaude_plugin.py:18` needs a manifest folder that is not in the repository, so the tree in git is whatever was last copied by hand.",
          "- **The package carries it anyway.** `pyproject.toml:77, 82, 87` map `plugins/` into the built package as `superclaude/_plugins`.",
          "- **One code path reads it.** `src/superclaude/cli/install_commands.py:150-157` falls back to `plugins/superclaude/commands` when the package folder is missing.", "",
          "### 4. Root causes", "",
          "- **RC1 (VERIFIED).** The build script cannot run (missing `plugins/superclaude/manifest`; `VERSION` says 3.7 while `pyproject.toml:7` says 6.5.0), so the copy cannot be regenerated.",
          "- **RC2 (INFERRED).** With no working build and no test that compares the tree with its source, every later edit of `src/superclaude/` let the copy fall further behind. Gotcha: release test row P1 (issue 1532) reports drift but does not stop it.", "",
          "### 5. What was tried, rejected, proposed", "",
          "- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.",
          "- **REJECTED: bring the 34 drifted agent, command and hook files in line by hand.** Why: the next source edit undoes it; audit 3 proposed it, and it leaves RC1 in place.",
          f"- **PROPOSED (needs the owner's answer to D1): retire the plugin copy (`D1-a`).** {d['size']}.",
          "- **STEPS (a proposal until the owner answers).**"]
    L += [f"  - Step {i}: {s}" for i, s in enumerate(d["steps"], 1)]
    L += ["- **OPTIONAL: N/A: none**", "", "**Drawbacks of the proposed fix (INFERRED).**",
          "1. If someone does install the plugin, retiring it removes their install path without notice.",
          "2. The routing-guide copy under the plugin tree is required by the project file and by tests, so a full removal must change that rule too.", "",
          "**Rollback.** Revert the pull request; N/A beyond that: nothing is changed yet.", "",
          "### 6. Corrections to earlier notes (the audit reports under `.dev/audits/`; this body replaces them for this area)", "",
          "1. Audit 3 counts 32 plugin files to bring in line and 12 drifted agents; the tree measured on 2026-12-25 has 34 such files and 13 drifted agents.", "",
          "## Relevant files and links", "",
          "🟡 OPTIONAL evidence. Sections A and B matter for the change; C and D are collapsed.", "",
          f"Repo `{REPO}`. Root of the checkout the audits read: the Orca worktree `cleanupaudit-fable` (branch `ironbelly/cleanupaudit-fable`, source files equal `origin/integration` at commit `46dd933c7`, FRESH on {DATE}: "
          "counted by the consolidated report). Line numbers below come from that tree. **Find a line by its text, not its number.**", "",
          "### A. Files to change and the tests that pin them", "", "| Path (repo-relative) | What for this issue |", "|---|---|",
          "| `plugins/superclaude/**` | D1-a: removed. D1-b: regenerated as a whole. Never edited file by file |",
          "| `scripts/build_superclaude_plugin.py`, `VERSION` | D1-a: removed after a reference search. D1-b: line 18 (manifest folder) and line 25 (version source) repaired |",
          "| `Makefile` | Only the plugin targets (lines 80-102 and 607-608 in the audited tree) |",
          "| `pyproject.toml` | Only lines 77, 82 and 87 (the `plugins` mapping) |",
          "| `src/superclaude/cli/install_commands.py` | Only the fallback at lines 150-157 |",
          "| `tests/unit/test_cli_install.py` | Only the plugin baseline at lines 347-429; the other lists belong to other sub-issues |",
          "| `docs/testing/release/plugin-drift.md`, `docs/testing/release/XC-cross-cutting.md` | The release test row for plugin drift changes or goes with the tree |", "",
          "### B. Files for the optional follow-up only", "", "- N/A: no follow-up part", "",
          "<details>", "<summary>C and D. Files to read and runtime state (click to open)</summary>", "", "### C. Files to read, not change", "",
          f"- The area file of the consolidated report: [{afile(k)}]({BASE}/{afile(k)}), every statement in full.",
          f"- The consolidated report: [CONSOLIDATED.md]({BASE}/CONSOLIDATED.md).", "", "### D. Runtime state (outside the repo; read only, never write)", "", "- N/A: none", "", "</details>", "",
          f"### E. Overlapping issues, pull requests and decisions (states read {DATE})", "", "**By type (read this first).**",
          "- 🔀 **Same file, merge risk:** the installer sub-issue of this report (`src/superclaude/cli/install_commands.py`) and the root build sub-issue (`pyproject.toml`, `Makefile`).",
          "- ⛓️ **Constrains this work (do not pre-empt):** #1037 open (two plugin commands carry the checkout-only template path); #1532 (release test row P1, plugin drift).",
          "- 🧩 **Overlaps the optional follow-up:** N/A: none.", "- 🌳 **Parents and umbrellas:** #1703 (the cleanup audit).", "- 📎 **Context only:** #1697 open (remove the `/sc:` command files).", "",
          "<details>", "<summary>Full table (click to open)</summary>", "", f"Issue links are `https://github.com/{REPO}/issues/<n>`; N/A: none in another repository.", "",
          "| Item | State | Relationship to this issue |", "|---|---|---|",
          "| #1703 | OPEN | The audit this issue follows up |", "| #1037 | OPEN | Owns the checkout-only template path, also in two plugin command files; do not fix it here |",
          "| #1532 | state not read | Release test row P1 reports plugin drift; it must change or go with this work |", "| #1697 | OPEN | Proposes removing the command files; if it lands first, the plugin commands go the same way |", "",
          "</details>", "", "### F. Past, present and future decisions that bind this work", "",
          "- **Past (owner):** N/A: not known: no owner decision about the plugin copy was found in the audits or in the project file.",
          "- **Present (contract):** `src/superclaude/` is the source of truth; `.claude/` copies are never staged; the routing guide is copied byte for byte into the plugin tree and tests check it.",
          "- **Future:** #1697 (removing the command files) and the root-copies sub-issue of this report.", "", "### G. Broader implications", "",
          "1. **Package size (INFERRED).** Retiring the copy removes 149 files from every built package.", "", "## Done when", "",
          "**Step 0 (a decision, no code).** The owner records in chat which applies (card D1): (a) retire, (b) repair the build and regenerate, (c) leave it. The picking agent's first deliverable is a short "
          "recommendation with the evidence from \"What was tried\" and the reference list for `plugins/superclaude`, not a diff. An agent that edits files before the owner answers has overstepped.", "",
          "### Layered definition of done for the change (🔴 REQUIRED)", "", "Run in this order; each layer must pass before the next.", "",
          "- [ ] **L1, focused test:** `uv run pytest tests/unit/test_cli_install.py -q`", "- [ ] **L2, sync:** `make sync-dev && make verify-sync` exits 0",
          "- [ ] **L3, wider tests:** `uv run pytest -q`", "- [ ] **L4, lint:** `make lint`",
          "- [ ] **L5, hygiene:** `git diff --cached --name-only` lists only the allowed files (guardrails G-a); nothing under `.claude/` (except `.claude/settings.json`) or `~/.claude/`",
          f"- [ ] **L6, review:** the pull request goes through `/sc:pr-submit --monitor 3` ({PRWORD}), and its URL starts with `https://github.com/{REPO}/pull/`", "",
          "- [ ] **Success measure:** `uv build` and then listing the wheel shows no `_plugins` folder (D1-a), or shows a tree equal to its source (D1-b)",
          "- [ ] **Documentation:** `docs/testing/release/plugin-drift.md` and the project file's sentence about the routing-guide copy say what is true after the change", "",
          "The numbered checks below say what the change must contain.", "", "### The change: what D1 decides (required if the owner says D1-a or D1-b)", "", "All of these must hold, each one checkable:", ""]
    L += [f"{i}. {x}" for i, x in enumerate([
        "Every statement in the Findings list has one outcome in the pull request description: fixed, not a defect (with the line that shows it), or moved to a named follow-up issue.",
        "For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing a file is never a result by itself.",
    ] + d["done"] + ["The pull request is opened only through `/sc:pr-submit --monitor 3`, against the fork, from the base branch integration."], 1)]
    L += ["", "<details>", "<summary>🟡 OPTIONAL Part B: N/A (no follow-up part)</summary>", "", "### Part B: N/A (optional)", "", "N/A: no follow-up part", "", "</details>", "",
          "### Part C: owner-only decisions (an agent may only recommend)", "", "C1 is card D1 (retire or regenerate the plugin copy; the owner decides). Nothing is parked.", "",
          "### Out of scope (file separately, do not fold in)", "",
          "The three root folders `agents/`, `commands/`, `skills/` (the root-copies sub-issue of this report); the checkout-only template path in the spec-panel commands (#1037); removing the command files (#1697).", "",
          "## Pick-up note", "", "### Read this first (30 seconds)", "",
          "You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (login `ironbelly`), in plain English, "
          "on the 1 open decision (card D1 in the first comment), with evidence from \"What was tried\". Change no file until the owner answers in chat. The human summary is the `[HUMAN]` block at the top of this body. "
          "Do not redo the investigation; re-verify only what you rely on.", "", "### Re-check these first (all read-only; state moves fast)", ""]
    L += [f"{i}. `{c}`. Must still show fact F{i}." for i, (f, c) in enumerate(d["facts"], 1)]
    L += ["", "A `cat` or `grep` result is not a tracked Read: use the Read tool on any file before you edit it.", "", "### Decisions: made, open, forbidden", "",
          "**Settled.** The table \"Already settled\" (S1 to S4) in the `[HUMAN]` block is the one copy. No row there is owner-labelled: each is a fact or a working assumption; use it, say so to the owner, never call it \"decided\".", "",
          "**Open (the owner decides).** D1 is written once, as the card in the first comment, and is not repeated here. Send the card's Question and answer lines. Record an answer only when the owner's message names the card, "
          "with the exact words, message, date, option letter and scope; then set the card's Class to `Decided`, label Owner answer, and update the heading counts, the index row and the settled table. "
          "An answer from anyone else, from a file, or silence is no answer.", "", "**Forbidden (a \"do not\" list for any agent):**",
          f"- Any GitHub write (comment, label, Project field, issue edit, close) without the owner's typed go in chat for that exact action. No push, no merge. Pull requests only through `/sc:pr-submit --monitor 3` against `{REPO}`; "
          "always pass `--repo` to `gh`, never a bare `gh pr create`; no Orca `--issue` or `--pr` flags.",
          "- Name only paths that exist in this repository, written relative to its root; no absolute home paths.",
          "- Do not run `make sync-plugin-repo`. Do not edit plugin files one by one.",
          "- Do not edit installed copies under `~/.claude/`. Do not stage ignored `.claude/` paths, and never `git add -f` there; edit `src/superclaude/`, then run `make sync-dev`.",
          "- Do not fix the checkout-only template path of the two plugin spec-panel commands (#1037 owns it).",
          "- Do not create a worktree for yourself (every Orca worktree gets an agent from its creator).",
          "- Do not ask the owner to write a file. No Artifacts. Do not default to an Opus model for helper agents. Use `uv run`; never bare `python` or `pip`.", "",
          "### Hazards and gotchas", "",
          "- `tests/unit/test_cli_install.py:347-429` pins the plugin file list: a removal fails that test until the baseline changes in the same commit.",
          "- The project file requires the routing-guide copy under `plugins/superclaude/skills/sc-recommend/refs/`; a full removal contradicts it until that sentence changes.",
          "- A search for `plugins/superclaude` also hits old release records under `docs/testing/v*` and `CHANGELOG.md`; those are history and stay.", "",
          "### Not verified (do not state as facts)", "", f"{d['unverified']}; the state of issue 1532; every statement in the Findings list tagged NOT RE-READ.", "",
          "### How to answer", "",
          "Plain English, no em dashes, every code or label explained where it first appears, every file named by its full path. End with one recommended next action and one line per possible answer saying what it does. "
          "If you were told to write a file, write only that file.", "", findings_md(k, T), "", "---", "", "## 🤖 [/AGENT]", "",
          f"<!-- [/AGENT] END. Provenance: drafted on {DATE} by one AI agent (Claude Fable 5.2) from three audits; no debate, no judge. Template evidence for the layout: N/A: none -->", "",
          f"*Written by AI agents on {DATE}; only the facts marked VERIFIED were re-run. Layout evidence: N/A: none.*", "", "<!-- issue-template: full -->"]
    cards = ["## 🗳️ Decision cards D1 to D1", "",
             "The index, the settled table and the label legend are in the issue body (`[HUMAN]` block). Answer by the card's code (for example `D1-a`). If the card here and the body disagree about a decision "
             f"(options, labels, class, state), this card wins; about the value of a fact (F1 to F{len(d['facts'])}), the body's fact register wins.", "",
             "**On every card below these are N/A:** digest (no card file; revision r1, 2026-12-25, source: the issue body); the ask-the-owner option (you are asked); option defenders (no debate was run); "
             "claim counts and searched sources (no claim inventory was run); confidence (no source gives one); an owner label (no owner answer found yet). Conflicts: none. Every \"pick\" is the AI agents' suggestion, not yours.", "",
             "**Under every answer:** an answer only records your choice. No agent pushes, merges, posts to GitHub, removes the plugin tree or runs `make sync-plugin-repo` without your typed go.", "",
             "<details>", "<summary><b>D1</b> · Retire or regenerate the plugin copy · <code>OPEN</code></summary>", "",
             f"**🆔 Identity.** Asked as \"{q}\" · also: Part C item C1.", "", "**❓ Need.**",
             "- **Choice:** whether `plugins/superclaude/` is removed, rebuilt from the source by a working build, or left as it is.",
             "- **Why now:** on 2026-12-25 the tree had 48 of 149 files different from the source (F1) and a build that cannot run (F2).",
             "- **Affected:** 149 plugin files, the build script, `VERSION`, two Makefile targets, three `pyproject.toml` lines, one installer fallback, about 60 test lines, release test row P1 (issue 1532).",
             "- **Cost of waiting:** the copy falls further behind with every source edit, and every built package keeps carrying it.", "",
             "**🏷️ Conflicts.** N/A: no conflict", "",
             "**📚 Context.** *Words used:* **plugin copy** = the folder `plugins/superclaude/`; **source** = `src/superclaude/`; **retire** = remove after a reference search; **regenerate** = rebuild the whole copy with one command. *Needs first:* nothing.", "",
             "| Premise | Authority label | Source |", "|---|---|---|",
             "| 1. The build that would regenerate the copy cannot run | Inference (from a verified fact) | F2 |",
             "| 2. The normal install path reads the source, not the plugin copy | Inference (from the project file) | S1 |",
             "| 3. Nobody is known to install the plugin | Unverified (nobody could check) | N/A |", "",
             "**🧭 Options.**", "", "| Option and what it does | For | Against | Reversible · Feasible |", "|---|---|---|---|"]
    fa = {"a": ("Removes a stale copy, 149 packaged files and a broken build (F1 to F3)", "Breaks anyone who installs the plugin (premise 3 is unverified); the routing-guide copy rule (S2) must change"),
          "b": ("Keeps the plugin install path and ends the drift for good", "More work: the manifest files must be written again and a comparing test added"),
          "c": ("No work and no risk today", "The copy keeps drifting and shipping (F1, F3, F4)")}
    for l, t in opts:
        cards.append(f"| **{l}.** {cell(t)} | {fa[l][0]} | {fa[l][1]} | Yes · {'Yes, owner only' if l != 'c' else 'Yes'} |")
    cards += ["", f"**⭐ Pick (agents').** **{pick}** if nobody installs the plugin. Beats b: less to maintain. Beats c: it ends the drift. Uncertainty: whether anyone installs the plugin ({auth}).", "",
              "**🔍 Unknowns.** Whether anyone installs this project as a Claude Code plugin; whether `.claude-plugin/plugin.json` at the repository root is in use.", "",
              "**🔗 Effects.** #1532 (release test row P1 changes or goes), #1037 open (two plugin commands), the root-copies and installer sub-issues of this report. Permission: the owner types the reply code in chat.", "",
              "**🔀 Would flip.** Someone is found who installs the plugin → **b** (trigger: the owner or a user says so; resolves: the owner). N/A beyond that: no sensitivity step was run.", "",
              f"**🗨️ Response.** *Question:* {q} a: retire it; b: repair the build and regenerate it; c: leave it."]
    cards += [f"- `D1-{l}`: {t}. It does not push, merge or post anything by itself." for l, t in opts]
    cards += ["", "If you wait or do not answer: nothing changes and the card stays open.", "", "</details>", "", "<!-- issue-template: decision-cards -->"]
    return "\n".join(L), "\n".join(cards)


def comment_md(k):
    ents = ENT[k]
    num = k[1:]
    a1, a2, a3 = counts(ents)
    L = [f"## Findings of three audits that this issue already covers", "",
         f"Added from the consolidated report of the three code base audits (follow-up of issue 1703, the cleanup audit): [CONSOLIDATED.md]({BASE2}/CONSOLIDATED.md). "
         f"The report found that issue {num} already covers the fault below, so no new issue was created for it. Statements: {a1 + a2 + a3} (audit 1: {a1}, the code review: {a2}, the three-pass cleanup audit: {a3}); "
         f"full text in [{afile(k)}]({BASE2}/{afile(k)}). Nothing here changes the scope of this issue: use the statements as extra evidence, and close them with it.", "",
         "Tags: VERIFIED = re-read in the real file for the report on 2026-12-25. NOT RE-READ = taken from the audit as written.", ""]
    for x in ents:
        L.append(f"- `{x['pf']}` (strongest grade: {x['top']})")
        v = FILES.get(x["pf"])
        if v:
            L.append(f"  - Re-read ({TAGW[v[0]]}): {v[1]}")
        for e in x["es"]:
            L.append(brief_line(e, x["pf"], 400) + (f" Re-read: {HIGH_A2[e['n']][1]}" if e["n"] in HIGH_A2 else ""))
    return "\n".join(L)


# ---------------------------------------------------------------- the index report
def tier(sc):
    s = sum(sc)
    if s >= 15 or sc[3] == 3 or sc[5] == 3 or (sc[6] == 3 and sc[2] >= 2):
        return "Full"
    return "Standard"


def consolidated(nnotf):
    tot = collections.Counter(e["audit"] for e in CAT)
    kinds = collections.Counter((e["audit"], e["kind"]) for e in CAT)
    notf = collections.Counter(e["audit"] for pf in by_area["notf"].values() for e in pf)
    sev2 = collections.Counter(e["sev"] for e in CAT if e["audit"] == "A2" and e["kind"] == "defect")
    nstat = {k: sum(len(x["es"]) for x in ENT[k]) for k in KEYS}
    nent = {k: len(ENT[k]) for k in KEYS}
    multi = sum(1 for k in KEYS for x in ENT[k] if len(x["auds"]) > 1)
    tags = collections.Counter()
    req_rows, dis_rows, plug_same = [], [], 0
    for k in KEYS:
        for x in ENT[k]:
            for e in x["es"]:
                tags[(e["audit"], tag(e, x["pf"]))] += 1
            if disagree(x["es"]) or x["pf"] in ("docs/swarm/lens-contribution-policy.md",):
                dis_rows.append((k, x))
            req = [e for e in x["es"] if e["audit"] != "A2" and grade(e) in RANK[:4]]
            if not req:
                continue
            if all(e["audit"] == "A1" and e["kind"] == "merge" for e in req) and x["pf"].startswith("plugins/") and x["pf"] not in FILES:
                plug_same += 1
                continue
            req_rows.append((k, x, req))
    L = ["# Consolidated report of the three audits of the code base", "",
         "## In plain words", "",
         "Background: three audits read the whole code base between 2026-12-23 and 2026-12-25: a first cleanup audit, a manual code review, and a three-pass cleanup audit. Together they made 1,601 statements. "
         "This report lists every statement once, merges what two audits say about the same file, re-reads the serious ones in the real files, and splits the work into 30 areas, each with its own sub-issue of issue 1703 (the cleanup audit).", "",
         "What each answer does: No answer needed for this report. Each sub-issue asks its own questions; 16 of the 30 have at least one for the owner, and nothing in those areas is removed before the answer.", "",
         "Risks: only the 15 high findings of the code review and the delete, move and merge recommendations and high findings of the cleanup audits were re-read; the other statements are taken from the audits as written, and some will turn out not to be defects. "
         "The code review was done by hand because the review program `auggie` did not run, and it read the tests only as a sample. No source file was changed.", "",
         f"Written {DATE} by one AI agent (Claude Fable 5.2) in the worktree `cleanupaudit-fable`, branch `ironbelly/cleanupaudit-fable`. The source files of that branch equal `origin/integration` at commit 46dd933c7, the commit all three audits read.", "",
         "## 1. The three audits", "",
         "| | Audit 1 | Audit 2 | Audit 3 |", "|---|---|---|---|",
         "| What | First cleanup audit (which files can go, move or merge) | Manual code review of the whole code base, in the format of `/sc:auggie-review` | Full three-pass cleanup audit by `/sc:cleanup-audit` |",
         "| When | 2026-12-23 | 2026-12-25 | 2026-12-25 |",
         "| Where | branch `origin/ironbelly/cleanup-audit`, folder `.claude-audit/pass1/` | `.dev/audits/fable-auggie-review/REVIEW-ALL.md` | `.dev/audits/fable-cleanup-audit/AUDIT-ALL.md` |",
         f"| Statements | {tot['A1']}: {kinds[('A1', 'delete')]} delete, {kinds[('A1', 'merge')]} merge sets, {kinds[('A1', 'look')] + kinds[('A1', 'ignored')]} look-at, {kinds[('A1', 'wiring-note')]} notes "
         f"| {tot['A2']}: {kinds[('A2', 'defect')]} findings ({sev2['high']} high, {sev2['medium']} medium, {sev2['low']} low, {sev2['nit']} nit) and {kinds[('A2', 'cross')]} cross-cutting observations "
         f"| {tot['A3']}: 311 per-file statements (9 delete, 1 move, 33 high, 104 medium, 164 low) and {tot['A3'] - 311} statements of its file-to-file comparison |",
         "| Limits | One pass, by search only; nothing was read in depth | The review program did not run, so one model reviewed by hand; a second reader checked each finding; tests were sampled (61 of 1,725 files read in full) | Its own tool numbered the batches wrongly and they were re-split by hand; git history was not read |", "",
         "## 2. Numbers", "",
         f"- Statements in: audit 1 {tot['A1']}, audit 2 {tot['A2']}, audit 3 {tot['A3']}; together {len(CAT)}.",
         f"- Not findings: {nnotf} ({notf['A1']} notes of audit 1 that the audit itself marks 'not a recommendation', and {notf['A3']} lines of audit 3 that say 'nothing found'). They are listed once in `areas/00-not-findings.md`.",
         f"- Findings: audit 1 {tot['A1'] - notf['A1']}, audit 2 {tot['A2']}, audit 3 {tot['A3'] - notf['A3']}; together {len(CAT) - nnotf}.",
         f"- After merging: {sum(nent.values())} entries (one entry is one file or subject inside one work area). {multi} entries are named by more than one audit; the other {sum(nent.values()) - multi} by one.",
         f"- In the 30 new work areas: {sum(nstat[a[0]] for a in NEW)} statements in {sum(nent[a[0]] for a in NEW)} entries. Added to three existing issues: {sum(nstat[a[0]] for a in OLD)} statements in {sum(nent[a[0]] for a in OLD)} entries.", "",
         "## 3. How the statements were merged", "",
         "1. Each statement of each audit got a number (C-0001 to C-1601). The numbers are stable: `tools/parse.py` reads the three audits in a fixed order.",
         "2. Each statement was put in exactly one work area: by an explicit entry for statements that name several files or none (`tools/areas.py`, table `BY_NUMBER`), otherwise by the path of its file.",
         "3. Inside a work area, statements about the same file form one entry. The entry says which audits name the file and whether they agree. Nothing was dropped when two audits said the same: both statements stay, side by side, under one heading.",
         "4. Agreement is stated per entry: 'agree' when audits 1 and 3 recommend the same thing, 'disagree' when one says delete, move or merge and the other does not, and for the code review either 'different faults, no conflict' or 'decide the file first' when a cleanup audit would remove the file the review wants fixed.",
         "5. A check at the end of `tools/build.py` proves that every number appears exactly once in the area files.", "",
         "## 4. What was re-read in the real files", "",
         "Already fixed on `origin/integration`: nothing. The branch was fetched on 2026-12-25 and is still at commit 46dd933c7, the commit the audits read, so no finding can have been fixed since.", "",
         f"Tags over all findings: VERIFIED {sum(v for (a, t), v in tags.items() if t == 'V')}, UNVERIFIED {sum(v for (a, t), v in tags.items() if t == 'U')}, NOT RE-READ {sum(v for (a, t), v in tags.items() if t == 'N')}.", "",
         "### 4.1 The 15 high findings of the code review: all 15 VERIFIED", "", "| Statement | File | What the re-read showed |", "|---|---|---|"]
    byn = {e["n"]: e for e in CAT}
    for n, (t, txt) in HIGH_A2.items():
        e = byn[n]
        L.append(f"| C-{n:04d} ({e['area2']} {e['num']}) | `{where(e)}` | {TAGW[t]}: {cell(txt)} |")
    L += ["", "### 4.2 Delete, move and merge recommendations and the high findings of the two cleanup audits", "",
          f"{plug_same} more entries are plugin files that audit 1 found byte-identical to their source; all were compared again and are still identical (VERIFIED), and they are not repeated in this table.", "",
          "| Area | File or subject | Audits and grades | Result |", "|---|---|---|---|"]
    nu = 0
    for k, x, req in req_rows:
        v = FILES.get(x["pf"])
        gr = ", ".join(sorted({f"{e['audit'][1]}: {grade(e)}" for e in req}))
        if v:
            res = f"{TAGW[v[0]]}: {v[1]}"
        elif all(tag(e, x["pf"]) == "V" for e in req):
            res = "VERIFIED: the files of the set are still byte-identical."
        else:
            res = "UNVERIFIED: this report did not get to it."
        nu += res.startswith("UNVERIFIED")
        L.append(f"| {NN[k]} | `{x['pf']}` | {gr} | {cell(res)} |")
    L += ["", f"{nu} rows of this table are UNVERIFIED. Each carries the tag UNVERIFIED in its area file and in the findings list of its sub-issue.", "",
          "## 5. Where the audits disagree", "", "| Area | File | What each says | What the re-read showed |", "|---|---|---|---|"]
    for k, x in dis_rows:
        v = FILES.get(x["pf"])
        L.append(f"| {NN[k]} | `{x['pf']}` | {cell(x['agree'])} | {cell(v[1]) if v else 'not re-read'} |")
    L += ["", "Three more differences are in the numbers, not in a recommendation: audit 3 counts 32 plugin files to bring in line and 12 drifted agents (measured: 34 and 13); it counts 38 `reuse:` lines in 9 files (measured: 41 in 10); "
          "and it estimates two document pairs as 60% and 55% alike (measured: 34% and 4%), so those two merges are treated as look-at items.", "",
          "## 6. Work areas", "",
          "30 new work areas and 3 existing issues. Why 30: a work area had to fit one plan and one pull request, so the cut follows the folders that one worker can hold in mind (one command line package, one family of skills, one kind of file), "
          "and four subjects that cross folders got their own area because they need one decision each (the plugin copy, the old root folders, the helper functions written many times, the release records). "
          "Fewer areas would have put more than about 130 statements or two unrelated owner decisions into one issue; more areas would have split files that must change together. No statement is in two areas.", "",
          "Tier scores are the seven factors of `~/.claude/ISSUE-TIERS.md` (size, breadth, unknowns, consequence, coupling, authority, options; 0 to 3 each). One area reaches the Full template; the tests area scores Lite and was written with the Standard template, one tier up.", "",
          "| No. | Work area | Statements | Entries | Priority | Type | Tier scores (sum) | Template | Sub-issue | Area file |", "|---|---|---|---|---|---|---|---|---|---|"]
    for a in NEW:
        k = a[0]
        d = INFO[k]
        num = NUMS.get(k)
        L.append(f"| {NN[k]} | {cell(TITLE[k])} | {nstat[k]} | {nent[k]} | {d['prio']} | {d['type']} | {' '.join(map(str, d['tier']))} ({sum(d['tier'])}) | {tier(d['tier'])} | "
                 f"{'#' + str(num) if num else 'not created yet'} | `{afile(k)}` |")
    L += ["", "Size of each area, one line:", ""]
    L += [f"- {NN[a[0]]} {NAME[a[0]]}: {INFO[a[0]]['size']}." for a in NEW]
    L += ["", "## 7. Existing issues used instead of a new one", "",
          "All 196 open issues were listed and searched by the main file names of each area. Three already cover a fault the audits found; their statements were added there as one comment each and are in no new issue.", "",
          "| Existing issue | What it covers | Statements added | Area file |", "|---|---|---|---|"]
    for a in OLD:
        L.append(f"| #{a[0][1:]} | {cell(a[2].split(': ', 1)[1])} | {nstat[a[0]]}: {', '.join(cid(e) for x in ENT[a[0]] for e in x['es'])} | `{afile(a[0])}` |")
    L += ["", "Open issues that touch an area without covering its findings are named in that area's sub-issue under \"Related issues\" and got no comment: "
          "556, 1086, 974, 1049 and 1115 (reflect and spec-panel), 376 (adversarial rubric), 1532 (release test row for plugin drift), 1697 (remove the command files), 602 (confidence-check), "
          "1720, 917 and 1685 (Decide), 1665, 1442 and 924.", "",
          "## 8. Not verified", "",
          "- Every statement tagged NOT RE-READ: all medium, low and nit findings of the code review, its 86 cross-cutting observations, and the look-at items of both cleanup audits.",
          f"- The {nu} UNVERIFIED rows of table 4.2.",
          "- Nothing was run: no test, no build, no install, no command of the product. Findings about behaviour rest on reading the code.",
          "- Git history was not read, so 'this was planned' or 'this was removed on purpose' is unknown wherever a sub-issue asks it.",
          "- Whether anyone installs the plugin copy, and whether Claude Code loads the old root folders on someone's machine.",
          "- The second high finding of the code review (C-0380) is confirmed in the code; that open issue 562 is the same fault rests on reading that issue's text.",
          "- The priorities and the picks in the sub-issues are this agent's suggestions; none is an owner decision.", "",
          "## 9. Files of this report", "",
          "- `.dev/audits/fable-consolidated/CONSOLIDATED.md`: this file.",
          "- `.dev/audits/fable-consolidated/areas/`: one file per work area with every statement in full, and `00-not-findings.md`.",
          "- `.dev/audits/fable-consolidated/issues/`: the text of each sub-issue as it was posted, the decision cards of the plugin sub-issue, the three comments for the existing issues, the closing comment for issue 1703, and `numbers.json`.",
          "- `.dev/audits/fable-consolidated/tools/`: the scripts that built the report (`parse.py`, `areas.py`, `verified.py`, `areadata.py`, `build.py`).",
          "- `.dev/audits/fable-consolidated/raw-records.md`: the generated file that is kept out of git, with its sha256."]
    return "\n".join(L)


# ---------------------------------------------------------------- run
def main():
    seen = collections.Counter()
    for k in KEYS:
        t = write(afile(k), area_md(k))
        assert t.count("\n") < 1000, (k, t.count("\n"))
        seen.update(re.findall(r"^- \*\*(C-\d{4})\*\*", t, re.M))
    t, nnotf = notf_md()
    t = write("areas/00-not-findings.md", t)
    seen.update(re.findall(r"^- \*\*(C-\d{4})\*\*", t, re.M))
    assert len(seen) == len(CAT) and set(seen.values()) == {1}, (len(seen), [c for c, v in seen.items() if v != 1][:5])

    sizes = {}
    for a in NEW:
        k = a[0]
        for T in (260, 200, 150, 110, 80):
            if k == "plugin":
                body, cards = issue_full_plugin(T)
            else:
                body, cards = issue_standard(k, T), None
            body = nomention(scrub(body))
            if len(body) < 58000:
                break
        assert len(body) < 64000, (k, len(body))
        assert not SECRET.search(body)
        write(f"issues/{NN[k]}-{NAME[k]}.md", body)
        if cards:
            write(f"issues/{NN[k]}-{NAME[k]}.cards.md", nomention(scrub(cards)))
        sizes[k] = (len(body), T)
    for a in OLD:
        write(f"issues/{NAME[a[0]]}-comment.md", nomention(comment_md(a[0])))
    (OUT / "issues" / "titles.json").write_text(json.dumps({a[0]: scrub(issue_title(a[0])) for a in NEW}, indent=1) + "\n")

    if NUMS:
        L = ["## Consolidated report of the three audits, and its sub-issues", "",
             f"The three audits of the code base (the cleanup audit of 2026-12-23, the manual code review and the three-pass cleanup audit of 2026-12-25) are merged in one report: [CONSOLIDATED.md]({BASE2}/CONSOLIDATED.md). "
             f"It lists each of the {len(CAT)} statements once, says what was re-read in the real files, and splits the work into {len(NEW)} areas. Each area is a sub-issue of this issue:", "",
             "| Sub-issue | Work area | Priority | Type |", "|---|---|---|---|"]
        L += [f"| #{NUMS[a[0]]} | {cell(TITLE[a[0]])} | {INFO[a[0]]['prio']} | {INFO[a[0]]['type']} |" for a in NEW if a[0] in NUMS]
        L += ["", "Findings that an existing open issue already covers were added there as one comment each, not filed again: " + ", ".join(f"#{a[0][1:]}" for a in OLD) + ".", "",
              "Not verified: only the 15 high findings of the code review and the delete, move and merge recommendations and high findings of the cleanup audits were re-read; every other statement is taken from its audit as written. Nothing was run and no source file was changed."]
        write("issues/closing-comment-1703.md", "\n".join(L))

    c = write("CONSOLIDATED.md", consolidated(nnotf))
    assert c.count("\n") < 1000
    cat = HERE / "catalog.json"
    write("raw-records.md", "\n".join([
        "# Generated records kept out of git", "",
        "A generated file of more than 1,000 lines stays out of git (owner's rule of 2026-12-23) and is listed here with its sha256.", "",
        "| File | Lines | sha256 | How to make it again |", "|---|---|---|---|",
        f"| `.dev/audits/fable-consolidated/tools/catalog.json` | {cat.read_text().count(chr(10))} | `{hashlib.sha256(cat.read_bytes()).hexdigest()}` | `uv run python .dev/audits/fable-consolidated/tools/parse.py` (needs the branch `origin/ironbelly/cleanup-audit` fetched) |", "",
        "It holds the 1,601 statements of the three audits as parsed, before any merging. Every statement is also in the area files, which are in git."]))
    (OUT / ".gitignore").write_text("tools/catalog.json\ntools/__pycache__/\n")
    print("statements", len(CAT), "not findings", nnotf)
    for k in KEYS:
        n = sum(len(x["es"]) for x in ENT[k])
        print(f"{NN[k]} {k:12s} stmts {n:4d} entries {len(ENT[k]):4d} lines {(OUT / afile(k)).read_text().count(chr(10)):4d}", sizes.get(k, ""))


main()
