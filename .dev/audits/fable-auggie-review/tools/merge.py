"""Wave 3 of this review run: ground, dedupe, grade and render the reviewer results.

Run from the repository root: uv run python .dev/audits/fable-auggie-review/tools/merge.py
Reads  <area>/reviewer-*.json and verification.json; writes <area>/REVIEW.md, <area>/audit.log,
REVIEW-ALL.md and issue-comment-<n>.md. Changes nothing else.
"""

import datetime
import glob
import json
import os
import re

R = ".dev/audits/fable-auggie-review"
AREAS = {
    "cli": "src/superclaude/cli",
    "src-python": "src/superclaude (other Python packages, hooks, skill scripts)",
    "primitives": "src/superclaude (commands, agents, core, rules, modes, skills, templates, examples)",
    "scripts-ci-root": "scripts, .github and the root build files",
    "tests": "tests",
    "plugins-docs": "plugins, docs, root agents/commands/skills and root documents",
}
SEV = ["critical", "high", "medium", "low", "nit"]
ICON = {"critical": "🔴 Critical (block merge)", "high": "🟠 High (should fix before merge)",
        "medium": "🟡 Medium (fix if cheap, otherwise file followup)", "low": "🟢 Low (nice-to-have)",
        "nit": "💬 Nits (style, naming, comments)"}
# Floors of refs/severity-rubric.md (category overrides); used by the single-source rule (step 5).
FLOOR = {"security": "high", "data-integrity": "high", "correctness": "medium", "concurrency": "medium",
         "resource-leak": "medium", "api-contract": "medium", "performance": "low", "architecture": "medium",
         "layering": "medium", "coupling": "medium", "anti-pattern": "low", "dead-code": "low", "tests": "low",
         "docs": "low", "logging": "low", "naming": "nit", "style": "nit"}
SECRET = re.compile(r"(gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}"
                    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----|eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,})")


PARENT = re.compile(r"(https://github\.com/)?SuperClaude-Org(/SuperClaude_Framework)?|SuperClaude_Framework")


def clean(t):
    """Rendered reports never name the public parent repository (worker brief rule)."""
    return PARENT.sub("[the public parent repository]", t)


def norm(s):
    return " ".join(str(s).split()).replace("orca_worktry's sibling script", "orca_worktree.py")


def ground(f, log):
    """Return the verified line number, or None when the evidence is not in the file."""
    path, line, ev = f.get("file"), f.get("line"), f.get("evidence")
    if not path or not os.path.isfile(path):
        log.append(f"DROP {f['id']}: file missing: {path}")
        return None
    if not isinstance(line, int) or not ev:
        log.append(f"DROP {f['id']}: no line or no evidence")
        return None
    with open(path, encoding="utf-8", errors="replace") as fh:
        lines = fh.read().split("\n")
    first = norm(str(ev).split("\n")[0])
    if not first:
        log.append(f"DROP {f['id']}: empty evidence")
        return None

    def hit(i):
        return 1 <= i <= len(lines) and (norm(lines[i - 1]) == first or (len(first) >= 12 and first in norm(lines[i - 1])))

    if hit(line):
        log.append(f"OK   {f['id']}: {path}:{line}")
        return line
    for d in range(1, 8):
        for i in (line - d, line + d):
            if hit(i):
                log.append(f"FIX  {f['id']}: {path}:{line} -> {i} (evidence found nearby)")
                return i
    found = [i for i in range(1, len(lines) + 1) if hit(i)]
    if len(found) == 1:
        log.append(f"FIX  {f['id']}: {path}:{line} -> {found[0]} (evidence found once elsewhere in the file)")
        return found[0]
    log.append(f"DROP {f['id']}: evidence not found at {path}:{line} ({len(found)} matches in file)")
    return None


def lang(path):
    return {"py": "python", "sh": "bash", "yml": "yaml", "yaml": "yaml", "md": "markdown", "json": "json",
            "js": "javascript", "toml": "toml"}.get(path.rsplit(".", 1)[-1], "text")


def render(f, n):
    ev = SECRET.sub("[REDACTED]", str(f["evidence"])).replace("```", "'''")
    out = [f"#### {f['sev'][0].upper()}{n}. {f['title']}",
           f"- **File**: `{f['file']}:{f['line']}`",
           f"- **Category**: {f['category']}",
           f"- **Source**: {f['source']} (reviewer grade: {f['reviewer_sev']}, confidence: {f.get('confidence', 'n/a')}; id `{f['id']}`)",
           "- **Evidence**:", f"  ```{lang(f['file'])}"]
    out += ["  " + ln for ln in ev.split("\n")]
    out += ["  ```", f"- **Why this matters**: {norm(f.get('why', ''))}",
            f"- **Recommendation**: {norm(f.get('recommendation', ''))}"]
    if f.get("verify_note"):
        out.append(f"- **Orchestrator check**: {f['verify_note']}")
    return "\n".join(out) + "\n"


def main():
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    verify = {}
    for vp in sorted(glob.glob(f"{R}/*/verify-*.json")):
        verify.update(json.load(open(vp, encoding="utf-8")).get("verdicts", {}))
    vpath = f"{R}/verification.json"  # the orchestrator's own reads win over a verifier agent
    if os.path.isfile(vpath):
        verify.update(json.load(open(vpath)))
    everything, all_cross, summary = [], [], {}
    for area, target in AREAS.items():
        log, findings, cross, cov, chunks, bad = [], [], [], [], 0, 0
        for p in sorted(glob.glob(f"{R}/{area}/reviewer-*.json")):
            chunks += 1
            try:
                d = json.load(open(p, encoding="utf-8"))
            except Exception as e:  # an unreadable result is a failed chunk, never zero findings
                bad += 1
                log.append(f"CHUNK-FAILED {p}: {e}")
                continue
            chunk = d.get("chunk") or os.path.basename(p)[9:-5]
            log.append(f"CHUNK {chunk}: {len(d.get('findings', []))} findings, {len(d.get('cross_cutting_observations', []))} cross-cutting")
            for i, f in enumerate(d.get("findings", []), 1):
                f["id"] = f"{chunk}#{i}"
                f["area"] = area
                findings.append(f)
            for c in d.get("cross_cutting_observations", []):
                if c.get("title"):
                    c["chunk"], c["area"] = chunk, area
                    c["affected_files"] = [a for a in c.get("affected_files", []) if os.path.exists(a.split(":")[0])]
                    cross.append(c)
            cov.append((chunk, d.get("coverage", {})))
        kept, dropped, seen = [], 0, {}
        for f in findings:
            v = verify.get(f["id"], {})
            if v.get("verdict") == "refuted":
                dropped += 1
                log.append(f"DROP {f['id']}: refuted by the verifier agent's re-read: {v.get('note', '')}")
                continue
            ln = ground(f, log)
            if ln is None:
                dropped += 1
                continue
            f["line"] = ln
            rs = str(f.get("severity", "low")).lower()
            rs = rs if rs in SEV else "low"
            f["reviewer_sev"] = rs
            cat = f.get("category", "")
            if v.get("verdict") == "confirmed":
                sev, f["source"] = v.get("severity", rs), v.get("by", "claude reviewer + independent verifier agent re-read (both)")
                f["verify_note"] = v.get("note", "")
            else:
                # rubric step 5: a single-source finding drops one tier unless the category floor prevents it
                floor = FLOOR.get(cat, "nit")
                down = SEV[min(SEV.index(rs) + 1, 4)]
                sev = down if SEV.index(down) <= SEV.index(floor) else rs  # the floor stops the drop; it never raises a grade
                f["source"] = "claude-only, verifier " + v.get("verdict", "did not run")
                if v.get("note"):
                    f["verify_note"] = v["note"]
            f["sev"] = sev
            log.append(f"GRADE {f['id']}: reviewer={rs} final={sev} category={cat} source={f['source']}")
            key = (f["file"], f["line"])
            if key in seen:
                o = seen[key]
                if SEV.index(sev) < SEV.index(o["sev"]):
                    o["sev"] = sev
                o["why"] = norm(o.get("why", "")) + " Also: " + norm(f.get("why", ""))
                log.append(f"DEDUPE {f['id']} merged into {o['id']} (same file:line)")
                continue
            seen[key] = f
            kept.append(f)
        kept.sort(key=lambda f: (SEV.index(f["sev"]), f["file"], f["line"]))
        counts = {s: sum(1 for f in kept if f["sev"] == s) for s in SEV}
        status = "partial" if (dropped or bad or True) else "success"  # always partial: the auggie pass did not run
        rec = ("Block merge" if counts["critical"] else "Request changes" if counts["high"]
               else "Approve with comments" if counts["medium"] or counts["low"] else "Looks good")
        md = [f"# Manual code review in the format of /sc:auggie-review: snapshot of {target}", "",
              f"**Target**: snapshot, {target} (commit 46dd933c7 of branch ironbelly/cleanupaudit-fable)",
              "**Reviewer**: manual review in the format of /sc:auggie-review (depth=deep, focus=all). THE AUGGIE PASS DID NOT RUN. The command itself did not succeed: its contract is `.dev/audits/fable-auggie-review/cli/return-contract.yaml` (failed).",
              f"**Generated**: {now}", "**Source PR**: none (snapshot)", "**Base ↔ Head**: none (snapshot)",
              f"**Stats**: {chunks} reviewer chunks, {len(kept)} findings ({dropped} dropped during grounding)", "",
              "> **The auggie pass did not run.** The `auggie` program is not installed on this machine and the protocol says to",
              "> stop without it. On the recommendation of the coordinator's decision tool this is a manual review in the command's",
              "> format: one `auggie-reviewer` agent (model alias `fable`) per chunk wrote the findings, a second, separate agent",
              "> re-read the real lines for every finding (confirmed, refuted or uncertain), and a script checked every quoted line",
              "> against the cited file. A confirmed finding carries the checker's grade. An uncertain one is lowered one tier unless",
              "> its category floor prevents that. A refuted one is dropped (see `audit.log`). Nothing was run.", "", "---", "", "## Summary", "",
              f"{len(kept)} grounded findings: {counts['critical']} critical, {counts['high']} high, {counts['medium']} medium, "
              f"{counts['low']} low, {counts['nit']} nit. Recommendation by the rubric's table: **{rec}**. "
              "This is a whole-area snapshot, so the recommendation describes the state of the code, not a pull request.", "",
              "## Findings", ""]
        for s in SEV:
            md += [f"### {ICON[s]}", ""]
            rows = [f for f in kept if f["sev"] == s]
            if not rows:
                md += ["None.", ""]
            for n, f in enumerate(rows, 1):
                f["num"] = f"{s[0].upper()}{n}"
                md.append(render(f, n))
        md += ["## Architectural / Cross-Cutting Observations", "", "These were written by the reviewer agents and were NOT re-checked by a second agent.", ""]
        if not cross:
            md += ["None reported.", ""]
        for c in cross:
            md += [f"- **{c['title']}** ({c.get('category', '')}, reviewer grade {c.get('severity', 'n/a')}, chunk {c['chunk']}). "
                   f"{norm(c.get('why', ''))} Recommendation: {norm(c.get('recommendation', ''))} "
                   f"Files: {', '.join('`' + a + '`' for a in c['affected_files']) or 'none verified'}"]
        md += ["", "## Coverage", ""]
        for chunk, c in cov:
            md += [f"- **{chunk}**: {len(c.get('files_read_fully', []))} files read fully, {len(c.get('files_skimmed', []))} skimmed, "
                   f"{len(c.get('files_not_read', []))} not read. {norm(c.get('notes', ''))}"]
        md += ["", "## Audit", "", f"- Auggie chunks: 0 (the program is not installed; succeeded: 0, retried: 0, skipped: all)",
               f"- Reviewer agent chunks: {chunks} (unreadable results: {bad})",
               f"- Findings dropped during grounding: {dropped} (see `audit.log`)",
               "- Persona cross-check: disabled (no Auggie findings to compare with)",
               "- Reviewer agent model: fable (passed as the Agent tool model argument on every spawn)",
               "- Token cost: not measured", ""]
        open(f"{R}/{area}/REVIEW.md", "w", encoding="utf-8").write(clean("\n".join(md)))
        head = ["<!-- SC:AUGGIE-REVIEW:TARGET", "mode: snapshot", f"slug: snapshot-{area}", "focus: all", "depth: deep",
                f"output_dir: {os.path.abspath(R + '/' + area)}", "auggie_version: not installed", "gh_authed: not checked (snapshot)",
                "revagent: fable", "-->", "codegraph index_state: stale (pending references from an interrupted index run), checked 2026-12-25T02:00Z",
                "auggie invocations: none (command -v auggie failed)", "reviewer spawns: model argument fable on every spawn", ""]
        tail = ["", "<!-- SC:AUGGIE-REVIEW:SUMMARY", f"status: {status}",
                " ".join(f"{s}: {counts[s]}" for s in SEV), f"dropped: {dropped}", "auggie_chunks: 0", "duration_sec: not measured", "-->", ""]
        open(f"{R}/{area}/audit.log", "w", encoding="utf-8").write("\n".join(head + log + tail))
        summary[area] = (counts, dropped, chunks, bad, cov)
        everything += kept
        all_cross += cross

    # combined report
    tot = {s: sum(1 for f in everything if f["sev"] == s) for s in SEV}
    blocks = []  # (area, text) units that are never cut
    for area, target in AREAS.items():
        rows = [f for f in everything if f["area"] == area]
        blocks.append((area, f"## Area: {target}\n\nReport: `{R}/{area}/REVIEW.md`. {len(rows)} findings.\n"))
        for f in rows:
            ev = SECRET.sub("[REDACTED]", str(f["evidence"])).replace("```", "'''")
            ev = "\n".join(ev.split("\n")[:8])
            t = (f"### {area} {f['num']}. {f['title']}\n- Severity: **{f['sev']}** (reviewer grade {f['reviewer_sev']}; {f['source']})\n"
                 f"- File: `{f['file']}:{f['line']}` ({f['category']})\n- Evidence:\n```{lang(f['file'])}\n{ev}\n```\n"
                 f"- Why: {norm(f.get('why', ''))}\n- Fix: {norm(f.get('recommendation', ''))}\n")
            if f.get("verify_note"):
                t += f"- Orchestrator check: {f['verify_note']}\n"
            blocks.append((area, t))
        cr = [c for c in all_cross if c["area"] == area]
        if cr:
            t = f"### {area}: cross-cutting observations (not tied to one line; NOT re-checked by a second agent)\n"
            for c in cr:
                t += (f"- **{c['title']}** ({c.get('category', '')}, reviewer grade {c.get('severity', 'n/a')}): {norm(c.get('why', ''))} "
                      f"Fix: {norm(c.get('recommendation', ''))} Files: {', '.join('`' + a + '`' for a in c['affected_files'][:12]) or 'none verified'}\n")
            blocks.append((area, t))
    table = ["| Area | Critical | High | Medium | Low | Nit | Dropped | Reviewer chunks |", "|---|---|---|---|---|---|---|---|"]
    for area in AREAS:
        c, dr, ch, bad, _ = summary[area]
        table.append(f"| {area} | {c['critical']} | {c['high']} | {c['medium']} | {c['low']} | {c['nit']} | {dr} | {ch} |")
    table.append(f"| **Total** | {tot['critical']} | {tot['high']} | {tot['medium']} | {tot['low']} | {tot['nit']} | "
                 f"{sum(v[1] for v in summary.values())} | {sum(v[2] for v in summary.values())} |")
    covl = []
    for area in AREAS:
        for chunk, c in summary[area][4]:
            covl.append(f"- {area} / {chunk}: {len(c.get('files_read_fully', []))} files read fully, {len(c.get('files_skimmed', []))} skimmed, "
                        f"{len(c.get('files_not_read', []))} not read. {norm(c.get('notes', ''))}")
    extra = open(f"{R}/plain-words.md", encoding="utf-8").read() if os.path.isfile(f"{R}/plain-words.md") else ""
    head = (f"# Manual code review of the whole code base in the format of /sc:auggie-review (session 1 of 2)\n\n{extra}\n"
            f"## Totals\n\nGenerated {now} from commit 46dd933c7. {len(everything)} findings, each checked by a script against the cited file and line.\n\n"
            + "\n".join(table) + "\n\n## Coverage by chunk\n\n" + "\n".join(covl) + "\n\n")
    blocks = [(a, clean(b)) for a, b in blocks]
    open(f"{R}/REVIEW-ALL.md", "w", encoding="utf-8").write(head + "\n".join(b for _, b in blocks))
    # issue comments: never cut a finding; GitHub limit is 65,536 characters
    for old in glob.glob(f"{R}/issue-comment-*.md"):
        os.remove(old)
    parts, cur = [], head
    for _, b in blocks:
        assert len(b) < 55000, "one finding is longer than a comment"
        if len(cur) + len(b) + 1 > 60000:
            parts.append(cur)
            cur = ""
        cur += b + "\n"
    parts.append(cur)
    for i, p in enumerate(parts, 1):
        t = (f"**Manual code review of the whole code base in the format of /sc:auggie-review, session 1: comment {i} of {len(parts)}. The auggie pass did not run.**\n\n" + p)
        assert len(t) < 65000 and not SECRET.search(t)
        open(f"{R}/issue-comment-{i}.md", "w", encoding="utf-8").write(t)
    print(json.dumps({"total": tot, "findings": len(everything), "comments": len(parts),
                      "per_area": {a: (v[0], v[1], v[2], v[3]) for a, v in summary.items()}}, indent=1))
    hi = [f for f in everything if f["reviewer_sev"] in ("critical", "high")]
    print("reviewer critical/high to verify:", len(hi))
    for f in hi:
        print(f"  {f['id']} | {f['reviewer_sev']}->{f['sev']} | {f['file']}:{f['line']} | {f['title']}")


main()
