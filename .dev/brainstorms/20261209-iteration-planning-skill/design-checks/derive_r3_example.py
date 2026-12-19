"""Derive the revision-3c worked example (feature, task, theme, story) from published Iteration 4 files.

Read-only on the published files. Rules applied, as the design states them:
- theme = the fine category (a published per-person feature entry's title, e.g. E1-F2 "Issue watcher follow-ups ...");
- feature = a theme group: config features[].themes lists the themes of each feature (closed reason `listed`),
  a theme on no list goes to the fixed `other` feature;
- task = one person's stories inside one feature, id <feature id>-<person id>, derived from the assignment;
- story = one story row.
Usage: uv run --no-project python derive_r3_example.py <iteration-4 folder>
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

OWNER = {"E1": "ironbelly", "E2": "clayphi", "E4": "swill-ib"}
PERSON = {"ironbelly": "Ryan", "clayphi": "Clay", "swill-ib": "William"}
FEATURES = [  # config shape: features[] of {id, name, meaning, themes[]}
    ("coordinators-and-watchers", "Coordinators and watchers",
     ["Coordinator skill build", "Issue watcher follow-ups and sandbox test fixtures",
      "Coordinator operation: sweep, wake and restart in workspaces",
      "Claim, approval and hand-off pipeline"]),
    ("worker-safety-and-review-quality", "Worker safety and review quality",
     ["Worker safety: launch guard, worktree boundary and unattended running",
      "Review panel unification and spec-panel variants",
      "Reflect and workflow review quality",
      "Troubleshoot, Jev preflight and confidence check"]),
    ("platform-orca-and-infrastructure", "Platform, Orca and infrastructure",
     ["Workspace platform: storage, backup, builds, runtime and delivery",
      "Orca product and the IronOrca repository",
      "Upstream monitoring and Orca upstream currency",
      "Proxmox infrastructure and the claude-pve wrapper"]),
    ("developer-tooling-release-and-harness", "Developer tooling, release and harness",
     ["Closeout, worktrees, agent roster and local tooling",
      "IronFlow repository, CI and harness packaging",
      "Release process and 6.0.0 leftovers", "Eval framework and experiment queue"]),
    ("company-knowledge-and-reporting", "Company knowledge and reporting",
     ["Person-facing views: dashboard, work report and contact agents",
      "Ironeye team AI-activity reporting", "Ironbrain company knowledge base"]),
]
THEME_TO_FEATURE = {t: (fid, name) for fid, name, ts in FEATURES for t in ts}


def theme_of(title: str) -> str:
    return re.sub(r"\s*\(issue #\d+.*\)$", "", title).strip()


def main(root: Path) -> None:
    entries = []  # (published file id, theme, person, stories)
    for f in sorted((root / "features").glob("E*-F*.md")):
        text = f.read_text()
        title = text.splitlines()[0].split(": ", 1)[1]
        n = len(re.findall(r"^\| \[E\d+-F\d+-S", text, re.M))
        entries.append((f.stem, theme_of(title), OWNER[f.stem.split("-")[0]], n))
    other = sorted({t for _, t, _, _ in entries if t not in THEME_TO_FEATURE})
    tasks = defaultdict(lambda: defaultdict(int))  # (feature id, person) -> theme -> stories
    for _, t, p, n in entries:
        fid = THEME_TO_FEATURE.get(t, ("other", "Other"))[0]
        tasks[(fid, p)][t] += n
    themes = {t for _, t, _, _ in entries}
    total = sum(n for *_, n in entries)
    story_files = len(list((root / "stories").glob("*.md")))
    nfeat = len({fid for fid, _ in tasks})
    print(f"Published per-person feature entries read: {len(entries)}; themes: {len(themes)}; "
          f"features: {nfeat}; tasks: {len(tasks)}; stories: {total}; story files: {story_files}; "
          f"ClickUp items (features + tasks): {nfeat + len(tasks)}")
    print(f"Themes on no feature list (go to Other, reason none): {other or 'none'}\n")
    per_person = defaultdict(lambda: [0, 0])
    for (_, p), th in tasks.items():
        per_person[p][0] += 1
        per_person[p][1] += sum(th.values())
    print("| Person | Tasks | Stories |\n|---|---|---|")
    for p, (t, s) in sorted(per_person.items(), key=lambda kv: PERSON[kv[0]]):
        print(f"| {PERSON[p]} ({p}) | {t} | {s} |")
    print("\n| Feature (stories) | Themes inside it (reason `listed`) | Ryan | Clay | William |\n|---|---|---|---|---|")
    grand = 0
    for fid, name, ts in FEATURES:
        cells = {p: sum(sum(th.values()) for (f2, p2), th in tasks.items() if f2 == fid and p2 == p)
                 for p in PERSON}
        tot = sum(cells.values())
        grand += tot
        print(f"| {name} ({tot}) | {'; '.join(ts)} | {cells['ironbelly']} | {cells['clayphi']} | {cells['swill-ib']} |")
    print(f"\nGrand total: {grand}")
    print("\n| Task id | Stories | Themes (stories) | Tiny (under 3) |\n|---|---|---|---|")
    for (fid, p), th in sorted(tasks.items()):
        s = sum(th.values())
        print(f"| `{fid}-{p}` | {s} | {'; '.join(f'{t} ({n})' for t, n in th.items())} | {'yes' if s < 3 else ''} |")
    print("\n| Published entry | Becomes theme heading in task |\n|---|---|")
    for old, t, p, n in entries:
        print(f"| {old} ({n}) | `{THEME_TO_FEATURE.get(t, ('other',))[0]}-{p}` : {t} |")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
