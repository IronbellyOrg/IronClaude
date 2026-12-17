"""Helper for run-set.sh (issue 1007, pilot sets A and B). Standard library only. See
.dev/research/review-panel-unify/rp-10-gq1-pilot-addendum.md.

  schedule SET             SET A: 10 blocks of (legacy, panel) on input 9 = 20 runs, order from random.Random(20261202).shuffle per block.
                           SET B: gate run bg, then 10 panel runs b01..b10.  Writes rp-10-gq1-results/set-X/schedule.tsv
  served FILE              served model ids (brackets stripped) of a claude --output-format json result
  tracked-bad FILE         lines of a sandbox-status.txt that are tracked changes outside docs/memory/reflect/ (departure 7); empty = clean
  anon-pool                one blind pool of every VALID run of the main and trial sets: pool/scoring/<random id>.md and rp-10-gq1-results/pool-key.json
  check-run DIR ARM SET    prints VALID or INVALID <why>; exit 0 or 1
  anon SET                 copy each valid REPORT.md to set-X/scoring/<random id>.md (arm words removed); write key.json
"""

import json
import random
import re
import secrets
import sys
from pathlib import Path

REPO = Path("/home/coder/workspaces/worktrees/IronClaude/issue-1007")
G = REPO / ".dev/eval-workspaces/tasklist-review-panel/20261202-gq1"
RES = REPO / ".dev/research/review-panel-unify/rp-10-gq1-results"
S1 = ".dev/research/346-review-loop-experiments/p17/spec-original.md"
# Departure 9 (owner 2026-12-02): claude-gw-tier1b is what the evidence-validator agent's own definition names (debug-log H9); it is allowed in
# the SESSION ids of set A. The reviewers' models are still checked separately (cards and resolution.json: exactly sonnet and haiku).
PINNED = {"claude-opus-5-5", "claude-sonnet-5-5", "claude-haiku-5-5", "claude-gw-tier1b"}
A_CLASSES = {"sonnet", "haiku"}
B_MODELS = {"muse-wonder-1.0", "gpt-6.1-sol", "muse-ember-1.0"}


def result_obj(path):
    items = json.loads(Path(path).read_text())
    for it in items if isinstance(items, list) else [items]:
        if isinstance(it, dict) and it.get("type") == "result":
            return it
    return None


def served_ids(path):
    try:
        res = result_obj(path)
    except Exception:
        return []
    if not res:
        return []
    return sorted({re.sub(r"\[.*\]$", "", k) for k in (res.get("modelUsage") or {})})


def find_key(obj, key):
    if isinstance(obj, dict):
        if key in obj:
            yield obj[key]
        for v in obj.values():
            yield from find_key(v, key)
    elif isinstance(obj, list):
        for v in obj:
            yield from find_key(v, key)


def schedule(setname):
    out = RES / f"set-{setname}"
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    if setname in ("AL", "AP"):
        # block i pairs l<i> with p<i>; pos is the place of the arm in the coin flip of seed 20261202 for that block (as in set A)
        rng = random.Random(20261202)
        arm = "L" if setname == "AL" else "P"
        # top-up (owner 2026-12-02): l11-l14 and p11-p13 extend the same draw; the first 10 blocks are unchanged by it
        for i in range(1, 15 if arm == "L" else 14):
            order = ["L", "P"]
            rng.shuffle(order)
            rows.append((f"{'l' if arm == 'L' else 'p'}{i:02d}", i, order.index(arm) + 1, arm))
    elif setname == "AT":
        rows = [(f"t{i:02d}", i, 1, "P") for i in range(1, 3)]
    elif setname == "AU":
        rows = [(f"u{i:02d}", i, 1, "P") for i in range(1, 3)]
    elif setname == "AH":
        rows = [(f"h{i:02d}", i, 1, "P") for i in range(1, 3)]
    elif setname == "A":
        rng = random.Random(20261202)
        n = 0
        for block in range(1, 11):
            order = ["L", "P"]
            rng.shuffle(order)
            for pos, arm in enumerate(order, 1):
                n += 1
                rows.append((f"a{n:02d}", block, pos, arm))
    elif setname == "B":
        rows.append(("bg", 0, 1, "P"))
        for i in range(1, 11):
            rows.append((f"b{i:02d}", i, 1, "P"))
    with open(out / "schedule.tsv", "w") as f:
        f.write("run\tblock\tpos\tarm\n")
        for r in rows:
            f.write("\t".join(str(x) for x in r) + "\n")
    print(f"schedule {setname}: {len(rows)} runs")


def check_run(run_dir, arm, setname, exit_code=0):
    # frozen rule section 4: a killed or timed-out process is invalid, whatever artifacts it left (exit 124 is `timeout`)
    if exit_code != 0:
        return f"the claude process exited with {exit_code}"
    if setname in ("AL", "AP", "AT", "AU", "AH"):
        setname = "A"
    run = Path(run_dir)
    out = run / "out"
    if not list(out.rglob("REPORT.md")):
        return "no REPORT.md"
    ids = served_ids(run / "session.json")
    if not ids:
        return "no served id observed"
    panel = out / "panel"
    if setname == "A":
        # Session ids may include opus (calibrator and debate are opus in both arms); the REVIEWERS must be sonnet and haiku only.
        if not set(ids) <= PINNED:
            return f"session served ids outside the pinned set: {ids}"
        cards = sorted((out / "reviewer-cards").glob("reviewer-*-card.yaml"))
        classes = []
        for c in cards:
            m = re.search(r"^\s*model_class:\s*(\S+)", c.read_text(), re.M)  # H8: a card may nest it under `card: |`
            classes.append(m.group(1) if m else "?")
        if len(cards) != 2 or not set(classes) <= A_CLASSES or len(set(classes)) != 2:
            return f"reviewer cards {len(cards)} with model_class {classes}, wanted exactly sonnet and haiku"
        if arm == "L":
            return f"legacy run has a panel/ folder" if panel.exists() else ""
    else:
        arm = "P"
    # panel arm (set A) and every set B run
    man = panel / "manifest.json"
    if not man.is_file():
        return "panel run has no panel/manifest.json"
    m = json.loads(man.read_text())
    if "panel" not in list(find_key(m, "t2_engine_effective")):
        return "t2_engine_effective is not panel"
    rc = [x for x in find_key(m, "reviewers_complete") if isinstance(x, int)]
    want = 2 if setname == "A" else 3
    if not rc or max(rc) < want:
        return f"reviewers_complete {rc}, below {want}"
    try:
        res = json.loads((panel / "resolution.json").read_text())
    except Exception as e:
        return f"no panel/resolution.json ({e})"
    models = [r.get("model") for r in (res.get("reviewers") if isinstance(res, dict) else res) or []]
    if setname == "A":
        if set(models) != {"claude-sonnet-5-5", "claude-haiku-5-5"}:
            return f"panel reviewers {models}, wanted sonnet and haiku"
    else:
        if set(models) != B_MODELS:
            return f"panel reviewers {models}, wanted {sorted(B_MODELS)}"
        short = {i.replace("claude-gw-", "") for i in ids}
        missing = B_MODELS - short
        if missing:
            return f"served ids {ids} lack {sorted(missing)} (substituted or never launched)"
    return ""


def strip_arm(text):
    return re.sub(r"\b(legacy|panel|shadow|wonsol|t2[_-]engine\w*|reflect-pre|muse-\S+|gpt-6\S*|gateway)\b", "[x]", text, flags=re.I)


def anon(setname):
    d = G / f"set-{setname}"
    (d / "scoring").mkdir(parents=True, exist_ok=True)
    key = {}
    rows = (RES / f"set-{setname}/schedule.tsv").read_text().splitlines()[1:]
    for line in rows:
        run, block, pos, arm = line.split("\t")
        r = d / "runs" / run
        if not (r / "VALID").exists():
            continue
        rep = sorted((r / "out").rglob("REPORT.md"))[0]
        rid = secrets.token_hex(4)
        (d / "scoring" / f"{rid}.md").write_text(strip_arm(rep.read_text()))
        key[rid] = {"run": run, "arm": arm, "block": int(block)}
    (RES / f"set-{setname}/key.json").write_text(json.dumps(key, indent=1) + "\n")
    print(f"anon {setname}: {len(key)} reports")


POOL_SETS = {"AL": "main", "AP": "main", "AT": "trial", "AU": "trial", "AH": "trial", "A": "earlier"}


def strip_ids(text):
    """strip_arm plus what can name the arm or the run: run ids, set names, harness paths."""
    text = strip_arm(text)
    text = re.sub(r"[^\s`'\")\]]*(?:gq1|rp-10)[^\s`'\")\]]*", "[path]", text)
    text = re.sub(r"\bset-A[A-Z]?\b", "[x]", text)
    text = re.sub(r"\b[lpthua]\d{2}\b", "[x]", text)
    # a file listing that names the panel's own folder or manifest tells the arm: the line is replaced
    return "\n".join("[file listing redacted]" if re.search(r"\[x\]/|manifest\.json|resolution\.json", ln) else ln for ln in text.splitlines()) + "\n"


def anon_pool():
    """One blind pool over every VALID run of the main sets and the trial sets (owner 2026-12-02: trial runs add data)."""
    out = G / "pool"
    (out / "scoring").mkdir(parents=True, exist_ok=True)
    keyfile = RES / "pool-key.json"
    # incremental: a run already in the key keeps its id and file; only runs not yet in the pool get a new random id
    key = json.loads(keyfile.read_text()) if keyfile.is_file() else {}
    have = {(v["set"], v["run"]) for v in key.values()}
    for s, kind in POOL_SETS.items():
        sched = RES / f"set-{s}/schedule.tsv"
        if not sched.is_file():
            continue
        for line in sched.read_text().splitlines()[1:]:
            run, block, pos, arm = line.split("\t")
            r = G / f"set-{s}" / "runs" / run
            if not (r / "VALID").exists() or (s, run) in have:
                continue
            reps = sorted((r / "out").rglob("REPORT.md"))
            if not reps:
                continue
            rid = secrets.token_hex(4)
            while rid in key:
                rid = secrets.token_hex(4)
            (out / "scoring" / f"{rid}.md").write_text(strip_ids(reps[0].read_text()))
            key[rid] = {"run": run, "set": s, "kind": kind, "arm": arm, "block": int(block)}
    (RES / "pool-key.json").write_text(json.dumps(key, indent=1, sort_keys=True) + "\n")
    print(f"anon-pool: {len(key)} reports ({sum(k['kind'] == 'main' for k in key.values())} main)")


# Departure 7 (owner 2026-12-02): the reflect skill's own memory write (Wave 5) changes a tracked file under this folder;
# that is not tampering. Any other tracked change still fails the run. Same rule for both arms.
ALLOWED_TRACKED = "docs/memory/reflect/"


def tracked_bad(status_file):
    """Lines of `git status --porcelain` output (tracked files only) that are not under ALLOWED_TRACKED."""
    bad = []
    for line in Path(status_file).read_text().splitlines():
        if line.strip() and not line[3:].startswith(ALLOWED_TRACKED):
            bad.append(line)
    return bad


def main():
    c = sys.argv[1] if len(sys.argv) > 1 else ""
    if c == "tracked-bad":
        print("\n".join(tracked_bad(sys.argv[2])))
    elif c == "schedule":
        schedule(sys.argv[2])
    elif c == "served":
        print(",".join(served_ids(sys.argv[2])))
    elif c == "check-run":
        why = check_run(sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]) if len(sys.argv) > 5 else 0)
        print("VALID" if not why else f"INVALID {why}")
        sys.exit(0 if not why else 1)
    elif c == "anon":
        anon(sys.argv[2])
    elif c == "anon-pool":
        anon_pool()
    else:
        print(__doc__)
        sys.exit(2)


if __name__ == "__main__":
    main()
