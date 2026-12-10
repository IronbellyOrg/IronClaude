#!/usr/bin/env python3
"""Deterministic quantitative scoring of the three /sc:release variants.

quant = RC*0.30 + IC*0.25 + SR*0.15 + DC*0.15 + SC*0.15
Read-only on the variants. Prints one JSON document. No clock, no randomness.
Run: uv run python B/adversarial/scoring/quant.py
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ADV = os.path.dirname(HERE)
FILES = {
    "V1": "variant-1-opus-architect.md",
    "V2": "variant-2-sonnet-refactorer.md",
    "V3": "variant-3-haiku-qa.md",
}
WEIGHTS = {"RC": 0.30, "IC": 0.25, "SR": 0.15, "DC": 0.15, "SC": 0.15}

FENCE = re.compile(r"^\s*```")
HEAD = re.compile(r"^(#{1,6})\s+(.*)$")
TSEP = re.compile(r"^\s*\|[\s:|-]+\|?\s*$")


# ---------------------------------------------------------------- parsing
def parse(path):
    raw = open(path, encoding="utf-8").read().split("\n")
    lines = []
    in_fence = False
    front = bool(raw) and raw[0].strip() == "---"
    sec = None
    for no, t in enumerate(raw, 1):
        if front:
            lines.append(dict(no=no, t=t, kind="front", sec=None, header=False))
            if no > 1 and t.strip() == "---":
                front = False
            continue
        if FENCE.match(t):
            in_fence = not in_fence
            lines.append(dict(no=no, t=t, kind="fence_marker", sec=sec, header=False))
            continue
        if in_fence:
            kind = "fence"
        else:
            m = HEAD.match(t)
            if m:
                kind = "heading"
                if len(m.group(1)) == 2:
                    mm = re.match(r"(\d+)\.\s", m.group(2))
                    sec = int(mm.group(1)) if mm else m.group(2).strip()
            elif not t.strip():
                kind = "blank"
            elif TSEP.match(t):
                kind = "table_sep"
            elif t.lstrip().startswith("|"):
                kind = "table"
            else:
                kind = "text"
        lines.append(dict(no=no, t=t, kind=kind, sec=sec, header=False))
    for i, l in enumerate(lines[:-1]):
        if l["kind"] == "table" and lines[i + 1]["kind"] == "table_sep":
            l["header"] = True
    return lines


def h2_list(lines):
    return [l["t"] for l in lines if l["kind"] == "heading" and l["t"].startswith("## ")]


# ---------------------------------------------------------------- RC
GATE_VERB = r"stays?|moves?|covered|dropped?|folded|retarget|obsolete"
SUBASKS = [
    # (item, id, [all-of regexes]) ; scope = the variant's section numbered like the item
    (1, "1a record required", [r"release[- ]candidate[- ]record|go record|RELEASE-CANDIDATE-RECORD"]),
    (1, "1b exact commit check", [r"exact[- ]commit"]),
    (1, "1c refuses before any write", [r"refus", r"no write|writes nothing|makes no write|no `?act\.sh`? verb|no write line"]),
    (2, "2a version choice", [r"choose the version|version choice|choose version|check-version|semver"]),
    (2, "2b release-prep", [r"release-prep|release prep|prep-check|check-prep"]),
    (2, "2c release PR merge pinned to head", [r"match-head-commit"]),
    (2, "2d G1 verdict", ("gate", 1)),
    (2, "2e G2 verdict", ("gate", 2)),
    (2, "2f G3 verdict", ("gate", 3)),
    (2, "2g G4 verdict", ("gate", 4)),
    (2, "2h G5 verdict", ("gate", 5)),
    (2, "2i G6 verdict", ("gate", 6)),
    (2, "2j G7 verdict", ("gate", 7)),
    (2, "2k G8 verdict", ("gate", 8)),
    (2, "2l G9 verdict", ("gate", 9)),
    (2, "2m tag and GitHub release", [r"gh release create"]),
    (2, "2n merge-back", [r"merge-?back"]),
    (2, "2o hand to post-release", [r"post-release"]),
    (2, "2p cut what staging makes redundant", [r"redundant|dropped|folded|obsolete"]),
    (3, "3a squash and rebase", [r"squash", r"rebase"]),
    (3, "3b --admin", [r"--admin"]),
    (3, "3c auto-merge", [r"auto-merge|--auto"]),
    (3, "3d force push", [r"force[- ]push|--force"]),
    (3, "3e tag move or delete", [r"tag move|move or delete|tag -d|tag delete"]),
    (3, "3f push to the upstream parent", [r"upstream"]),
    (3, "3g --repo on every gh", [r"every `?gh|--repo IronbellyOrg|`gh` without"]),
    (3, "3h named enforcement mechanism", [r"\bM-[A-Z]+\b|\bM[1-6]\b"]),
    (4, "4a which failures stop", [r"\bSTOP\b|stop code|E-[A-Z]{2}|REC_|TIP_MOVED"]),
    (4, "4b owner decides go and approval", [r"owner", r"approv"]),
    (4, "4c how the agent asks", [r"DECISION NEEDED"]),
    (4, "4d coordinator relay", [r"ASK-RELAY|coordinator"]),
    (5, "5a reviewed head", [r"reviewed[-_ ]head|headRefOid"]),
    (5, "5b release branch tip", [r"release[-_ ]tip|release_tip_before"]),
    (5, "5c merge parents", [r"parent"]),
    (5, "5d tree equality", [r"tree"]),
    (5, "5e where the evidence is stored", [r"capture|comment on|one comment"]),
    (6, "6a before the merge", [r"before the merge|Path A|\bP0\b"]),
    (6, "6b after merge before tag", [r"before the tag|Path B|\bP1\b"]),
    (6, "6c after the tag, new patch version", [r"new patch|next patch|patch version|Z\+1"]),
    (6, "6d tags are permanent", [r"permanent|cannot be moved"]),
    (6, "6e Coder bump PR for a bad commit", [r"bump PR"]),
    (7, "7a decision report or help", [r"report(?:s)? only|reports and does not help|only reports|decision: report"]),
    (7, "7b earlier four-part bump rule reconsidered", [r"four-part|four parts|old rule|bump rule"]),
    (7, "7c a person re-ran the CI", [r"re-ran|re-run|rerun"]),
    (7, "7d tested tree equals / CI green on merge commit", [r"tested tree|tree equals|green on the merge|CI green"]),
    (8, "8a scratch repository rehearsal", [r"ironclaude-release-rehearsal|scratch"]),
    (8, "8b dry-run decision", [r"dry-run|dry run|--check|--preflight"]),
    (8, "8c rehearsal cases", [r"cycle|\bC1\b"]),
    (8, "8d what cannot be rehearsed", [r"cannot (?:be )?(?:rehearsed|prove)|403"]),
    (9, "9a release-procedure.md changes", [r"release-procedure\.md"]),
    (9, "9b pinning test", [r"test_release_procedure\.py"]),
    (9, "9c H2 headings and anchors", [r"\bH2\b", r"anchor"]),
    (9, "9d registration", [r"HOW-WE-WORK", r"WORKER-CONTRACT"]),
    (9, "9e new tests for the skill", [r"test_release_(?:protocol|command|script)"]),
    # seed brief (whole document scope)
    (10, "S1 deliberately left out list", [r"(?m)^## .*deliberately left out"]),
    (10, "S2 models closeout", [r"sc-closeout-protocol"]),
    (10, "S3 registration list", [r"registration|must be registered"]),
    (10, "S4 size cap 127 lines", [r"127"]),
    (10, "S5 open questions with recommendation", [r"(?m)^## .*open questions", r"recommend|Rec:"]),
]


def rc(lines):
    sec_lines = {}
    for l in lines:
        sec_lines.setdefault(l["sec"], []).append(l)
    whole = "\n".join(l["t"] for l in lines)
    in_sec, anywhere, missed = 0, 0, []
    for item, sid, spec in SUBASKS:
        if item == 10:
            scope_lines = lines
        else:
            scope_lines = sec_lines.get(item, [])
        scope_text = "\n".join(l["t"] for l in scope_lines)

        def hit(lns, text):
            if isinstance(spec, tuple):  # gate: id and a verdict word on the same line
                g = spec[1]
                return any(
                    re.search(rf"\bG{g}\b", l["t"]) and re.search(GATE_VERB, l["t"], re.I)
                    for l in lns
                )
            return all(re.search(p, text, re.I) for p in spec)

        a = hit(scope_lines, scope_text)
        b = hit(lines, whole)
        in_sec += a
        anywhere += b
        if not a:
            missed.append(sid + (" (found elsewhere in the document)" if b else " (not found)"))
    total = len(SUBASKS)
    return dict(
        score=in_sec / total,
        matched_in_section=in_sec,
        matched_anywhere=anywhere,
        total=total,
        score_whole_document=anywhere / total,
        missed_in_section=missed,
    )


# ---------------------------------------------------------------- IC
CLAIM_KW = re.compile(r"\b(must|shall|never|refus\w*|stops?|stopped)\b", re.I)
CLAIM_ID = re.compile(r"\bR-\d+\.\d+\b")

# Intra-variant contradictions found by reading. (lineA, anchorA, lineB, anchorB, text)
CONTRADICTIONS = {
    "V1": [
        (109, r"git tag -a .*&& git push", 158, r"BEFORE the push",
         "C7 creates and pushes the tag in one command and proves it after the push (also X-003), but R-3.2 says act.sh checks the peeled commit BEFORE the push."),
        (65, r"gh pr list .*--base <STAGING>", 219, r"E-OPEN-PR` until a person closes it",
         "E-OPEN-PR is defined as an open PR with base STAGING (R-1.4 item 5), but path A uses it for a stale release PR, whose base is RELEASE."),
        (43, r"no `act\.sh` verb runs", 195, r"On a stop the evidence is still written",
         "R-1.1 says a refusal at preflight runs no act.sh verb and has no write line, but R-5.2 says on every stop the evidence comment is written, and only act.sh evidence posts it."),
        (241, r"one and a half parts", 250, r"Merge a Coder bump PR only when \(a\)",
         "The R-7.2 heading keeps one and a half parts of the old rule, but the rule it then writes (and R-9.1 row 10, line 294) has two parts, (a) and (b)."),
    ],
    "V2": [
        (53, r"other than the tag push form", 155, r"no `gh pr merge`, `git tag -a`, `git push`",
         "R-1.6 lets the scan of SKILL.md, the command and verify.sh find a tag-push form of git push, but R-3.2 and R-3.6 say those files contain no git push at all."),
        (223, r"Right shape, but no tag wanted", 365, r"Rec: yes, no untagged mode",
         "R-6.2 (and line 218) treat an untagged merge on RELEASE as a normal, owner-chosen outcome, but Q7 recommends no untagged mode."),
        (18, r"Land it in two PRs", 302, r"three small PRs",
         "Section 0 says the work lands in two PRs (A and B); R-9.8 says three PRs (A, B and C)."),
    ],
    "V3": [
        (76, r"detached checkout of", 137, r"--notes-file docs/releases",
         "R-2.4 reads everything on a detached checkout of candidate_sha, but the release command reads the notes from the working tree path (also X-008)."),
        (180, r"The owner decides only", 185, r"NO_CHECKS.*owner",
         "Section 4 says the owner decides only the two goes and anything outside the rules, but the stop table makes the owner decide wait-longer or no-go on a missing or failed check."),
        (17, r"The repo is always `origin`", 263, r"RELEASE_SCRATCH_REPO",
         "The shape section says the repo is always origin (the fork) and no repo switch exists, but item 8 adds RELEASE_SCRATCH_REPO, which changes the repo."),
        (68, r"PRE_ANCESTOR", 226, r"a new release PR merges on top",
         "P1 fixes forward with a new release PR on top of the bad untagged merge, but PRE_ANCESTOR refuses any run where RELEASE holds a commit STAGING lacks, and P1 has no merge-back or promotion step to fix that."),
        (55, r"writes nothing anywhere", 274, r"Cycles A to D each end with the evidence block posted",
         "R-1.1 says a refusal writes nothing anywhere, but R-8.1 says cycle A (refusals only) ends with the evidence block posted on the issue."),
    ],
}


def ic(variant, lines):
    claims = set()
    for l in lines:
        if l["kind"] in ("front", "blank", "heading", "fence", "fence_marker", "table_sep"):
            continue
        if l["kind"] == "table":
            if l["header"]:
                continue
            if isinstance(l["sec"], int) and 1 <= l["sec"] <= 9:
                claims.add(l["no"])
                continue
        if CLAIM_KW.search(l["t"]) or CLAIM_ID.search(l["t"]):
            claims.add(l["no"])
    by_no = {l["no"]: l["t"] for l in lines}
    checked = []
    failed = []
    for la, pa, lb, pb, text in CONTRADICTIONS[variant]:
        ok_a = re.search(pa, by_no.get(la, "")) is not None
        ok_b = re.search(pb, by_no.get(lb, "")) is not None
        if not (ok_a and ok_b):
            failed.append(f"ANCHOR_FAIL {variant} lines {la}/{lb} (a={ok_a}, b={ok_b})")
            continue
        checked.append(dict(line_a=la, line_b=lb, text=text))
    if failed:
        print("\n".join(failed), file=sys.stderr)
        sys.exit(1)
    n = len(claims)
    c = len(checked)
    return dict(score=1 - c / n, claims=n, contradictions=c, items=checked)


# ---------------------------------------------------------------- SR
STOPCODE = [r"\bE-[A-Z][A-Z-]+\b", r"\b[A-Z]{2,5}(?:_[A-Z0-9*]+)+\b"]
PATH = [
    r"[\w./<>*-]+\.(?:md|py|sh|yml|yaml|json|txt|toml)\b",
    r"`?(?:src|tests|docs|scripts|plugins|\.github)/[\w./<>*-]*`?",
]
CMD = [
    r"\bgit\s+(?:fetch|rev-parse|merge-base|ls-remote|tag|push|merge|revert|show|switch|diff|cat-file|add|commit|stash|init)\b",
    r"\bgh\s+(?:pr|api|run|release|issue|repo|auth)\b",
    r"\buv\s+run\b",
    r"\bmake\s+(?:sync-dev|verify-sync|test|lint|verify-deps|lint-architecture|install)\b",
    r"/sc:[a-z-]+",
]
REFNUM = [r"\b(?:PRs?|issues?)\s*#?\d+(?:,\s*\d+)*", r"#\d+"]
IDS = [r"\bR-\d+\.\d+\b", r"\bQ-?\d+\b", r"\bC\d+\b", r"\bG\d\b", r"\bM\d\b", r"\bN-\d+\b", r"\bP\d\b", r"\bH\d\b"]
NUMBER = r"\b\d+(?:\.\d+)*\b"
VAGUE = re.compile(
    r"\b(?:appropriate(?:ly)?|as needed|properly|adequate(?:ly)?|should consider|might|various|best practices?|industry standard)\b|\betc\b\.?",
    re.I,
)


def sr(lines):
    conc = {"stop_codes": 0, "paths": 0, "commands": 0, "pr_issue_numbers": 0, "numbers": 0}
    vague = 0
    for l in lines:
        if l["kind"] not in ("text", "table"):
            continue
        s = l["t"]
        vague += len(VAGUE.findall(s))
        for key, pats in (("stop_codes", STOPCODE), ("paths", PATH), ("commands", CMD), ("pr_issue_numbers", REFNUM)):
            for p in pats:
                found = list(re.finditer(p, s))
                conc[key] += len(found)
                s = re.sub(p, " ", s)
        for p in IDS:
            s = re.sub(p, " ", s)
        conc["numbers"] += len(re.findall(NUMBER, s))
    total = sum(conc.values())
    return dict(score=total / (total + vague), concrete=total, vague=vague, concrete_breakdown=conc)


# ---------------------------------------------------------------- DC
EXTERNAL_CTX = re.compile(r"history|enrichment|codebase-context|brief\b|\.md`", re.I)


def dc(lines):
    defs = {"R": set(), "Q": set(), "C": set(), "M": set(), "N": set(), "section": set()}
    stripped = {}
    in_open_q = False
    for l in lines:
        if l["kind"] == "front":
            continue
        t = l["t"]
        if l["kind"] == "heading":
            m = re.match(r"#{2,3}\s+(\d+(?:\.\d+)?)[a-z]?[.\s]", t + " ")
            if m:
                defs["section"].add(m.group(1))
            in_open_q = bool(re.match(r"##\s+open questions", t, re.I))
            stripped[l["no"]] = ""
            continue
        s = t
        m = re.match(r"^\s*(?:[-*]\s+)?\*{0,2}(R-\d+\.\d+)\b", s)
        if m:
            defs["R"].add(m.group(1))
            s = s[: m.start(1)] + " " * len(m.group(1)) + s[m.end(1):]
        m = re.match(r"^\s*(?:[-*]\s+)?\*{0,2}(Q-?(\d+))\b", s)
        if m:
            defs["Q"].add(int(m.group(2)))
            s = s[: m.start(1)] + " " * len(m.group(1)) + s[m.end(1):]
        if in_open_q:
            m = re.match(r"^(\d+)\.\s+\*\*", s)
            if m:
                defs["Q"].add(int(m.group(1)))
        for m in re.finditer(r"^[\s|*-]*C(\d+)\b(?=\s*\||\s{2}|\s+`)", s):
            defs["C"].add(int(m.group(1)))
        for m in re.finditer(r"\bC(\d+)\s+`[a-z_]+`", s):
            defs["C"].add(int(m.group(1)))
        for m in re.finditer(r"\*\*(M-[A-Z]+|M[1-6])\b", s):
            defs["M"].add(m.group(1))
        m = re.match(r"^\|\s*(N-\d+)\s*\|", s)
        if m:
            defs["N"].add(m.group(1))
            s = s[: m.start(1)] + " " * len(m.group(1)) + s[m.end(1):]
        stripped[l["no"]] = s
    refs = {k: [0, 0] for k in ("R", "Q", "C", "M", "N", "section")}  # [total, resolved]
    unresolved = []

    def add(kind, key, ok, no):
        refs[kind][0] += 1
        if ok:
            refs[kind][1] += 1
        else:
            unresolved.append(f"line {no}: {kind} {key}")

    for l in lines:
        if l["kind"] == "front":
            continue
        s = stripped.get(l["no"], l["t"])
        no = l["no"]
        for m in re.finditer(r"\bR-(\d+\.\d+)\b", s):
            add("R", "R-" + m.group(1), "R-" + m.group(1) in defs["R"], no)
        for m in re.finditer(r"\bQ-?(\d+)\b", s):
            add("Q", m.group(0), int(m.group(1)) in defs["Q"], no)
        for m in re.finditer(r"\bopen question (\d+)\b", s, re.I):
            add("Q", m.group(0), int(m.group(1)) in defs["Q"], no)
        for m in re.finditer(r"\bC(\d+)\b", s):
            add("C", m.group(0), int(m.group(1)) in defs["C"], no)
        for m in re.finditer(r"\bM-[A-Z]+\b|\bM[1-6]\b", s):
            add("M", m.group(0), m.group(0) in defs["M"], no)
        for m in re.finditer(r"\bN-\d+\b", s):
            add("N", m.group(0), m.group(0) in defs["N"], no)
        for m in re.finditer(r"\bsection\s+(\d+(?:\.\d+)?)\b|\(see\s+(\d+)[,)]", s, re.I):
            ctx = s[max(0, m.start() - 60): m.start()]
            if EXTERNAL_CTX.search(ctx):
                continue
            key = m.group(1) or m.group(2)
            add("section", "section " + key, key in defs["section"], no)
    total = sum(v[0] for v in refs.values())
    ok = sum(v[1] for v in refs.values())
    return dict(
        score=(ok / total) if total else 1.0,
        references=total,
        resolved=ok,
        by_type={k: dict(total=v[0], resolved=v[1]) for k, v in sorted(refs.items())},
        unresolved=sorted(set(unresolved)),
    )


# ---------------------------------------------------------------- main
def main():
    data = {}
    h2 = {}
    for v, fn in FILES.items():
        lines = parse(os.path.join(ADV, fn))
        h2[v] = len(h2_list(lines))
        data[v] = dict(RC=rc(lines), IC=ic(v, lines), SR=sr(lines), DC=dc(lines))
    mx = max(h2.values())
    result = {}
    for v in FILES:
        d = data[v]
        sc = h2[v] / mx
        scores = {"RC": d["RC"]["score"], "IC": d["IC"]["score"], "SR": d["SR"]["score"], "DC": d["DC"]["score"], "SC": sc}
        quant = sum(scores[k] * WEIGHTS[k] for k in WEIGHTS)
        result[v] = dict(
            scores={k: round(x, 4) for k, x in scores.items()},
            quant_score=round(quant, 4),
            raw=dict(
                h2_count=h2[v],
                h2_max=mx,
                RC=d["RC"],
                IC=d["IC"],
                SR=d["SR"],
                DC=d["DC"],
            ),
        )
    ranking = sorted(result, key=lambda k: (-result[k]["quant_score"], k))
    out = dict(weights=WEIGHTS, ranking=ranking, variants=result)
    print(json.dumps(out, indent=2, sort_keys=True, ensure_ascii=True))


if __name__ == "__main__":
    main()
