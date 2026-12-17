"""Task 2 (attempt 4) step 6: rewrite the credit clauses of the evidence file from the blame table (writes only the output file).

Usage: uv run python -I credit-rewrite.py <base evidence-moved.md> <blame-credit.tsv> <out file> <spec.py> [<spec.py> ...]

Every spec file is Python text that is executed here; it appends to RULES:
    ("g", old, new, count)        replace `old` by `new` on every line of the file (the count of occurrences must equal `count`)
    ("l", line, old, new)         replace `old` by `new` on evidence line `line` (old must occur exactly once on that line)
and may call the generators below. The generators build a credit only from the TSV (git blame at pin 2), so a wrong
pull request or a pre-pin 1 line makes the run fail instead of printing a false credit:
    C(alias, "86-95,97-99")       -> `PR #977 (<full path>:86-95, <full path>:97-99)`   (all lines must have one pull request)
    CM((alias, lines), ...)       -> the same for lines of several paths (one pull request for all of them)
    CP(alias, "329")              -> `pin 1 text (<full path>:329)`                     (all lines must be older than pin 1)
    N(968)                        -> `PR #968 (S-258)` or `PR #960 (merge b3e78e55b)`   (a name only, no credit)
The line count of the file never changes (a replacement may not contain a newline).
"""
import re
import sys

BASE, TSV, OUT = sys.argv[1:4]
SPECS = sys.argv[4:]

PATHS = {
    "core": "src/superclaude/core/WORKER-CONTRACT.md",
    "claim": "src/superclaude/skills/sc-issue-protocol/refs/claim.md",
    "labels": "src/superclaude/skills/sc-issue-protocol/refs/labels.md",
    "chains": "src/superclaude/skills/sc-issue-protocol/refs/chains.md",
    "skill": "src/superclaude/skills/sc-issue-protocol/SKILL.md",
    "launch": "src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md",
    "orca": "src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py",
    "issue": "src/superclaude/commands/issue.md",
    "brief": "src/superclaude/cli/issue_pipeline/templates/worker-brief.txt",
    "briefpy": "src/superclaude/cli/issue_pipeline/brief.py",
    "cli": "src/superclaude/cli/issue_pipeline/cli.py",
    "hooks": "src/superclaude/hooks/hooks.json",
    "guard": "src/superclaude/hooks/scripts/launch-level-guard.sh",
    "tbrief": "tests/issue_pipeline/test_brief.py",
    "tproto": "tests/skills/test_issue_protocol.py",
    "twc": "tests/skills/test_worker_contract.py",
    "torca": "tests/skills/test_issue_orca_worktree.py",
    "tguard": "tests/hooks/test_launch_level_guard_worker.py",
    "ref": "docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md",
    "setup": "docs/designs/issue-watcher-setup.md",
    "statuspipe": "docs/designs/issue-watcher-status-pipelines.md",
    "zero": "docs/designs/issue-watcher-zero-setup-coder-handoff.md",
    "flag": "docs/designs/sc-issue-claim-pipeline-flag.md",
    "cmd": "docs/designs/sc-issue-command.md",
    "hookdoc": "docs/designs/sc-issue-launch-level-hook.md",
}
ROWS = {  # register rows of pull requests (S-255 to S-264 are added by Task 2; S-252 exists)
    "#959": "S-252", "#965": "S-255", "#966": "S-256", "#967": "S-257", "#968": "S-258", "#977": "S-259",
    "#978": "S-260", "#981": "S-261", "#987": "S-262", "#988": "S-263", "#990": "S-264",
}
MERGE9 = {"#960": "b3e78e55b", "#964": "d6ce621bd", "#972": "3e9d48633", "#979": "5cc7a263a", "#969": "2f94f7e8c",
          "#983": "2a73fb8f4", "#986": "2ca358630", "#962": "29fee6151"}

tsv = {}
for l in open(TSV, encoding="utf-8"):
    p, ln, c, pr = l.rstrip("\n").split("\t")
    tsv[(p, int(ln))] = pr


def parse(spec):
    out = []
    for part in spec.replace(" ", "").split(","):
        a, _, b = part.partition("-")
        a = int(a)
        b = int(b) if b else a
        out.extend(range(a, b + 1))
    return out


def runs(nums):
    nums = sorted(set(nums))
    out = []
    for n in nums:
        if out and n == out[-1][1] + 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return out


def items(path, nums):
    return [f"{path}:{a}" if a == b else f"{path}:{a}-{b}" for a, b in runs(nums)]


def owners(pairs):
    s = {}
    for alias, spec in pairs:
        path = PATHS[alias]
        for n in parse(spec):
            pr = tsv.get((path, n))
            if pr is None:
                raise SystemExit(f"no blame row for {path}:{n}")
            s.setdefault(pr, []).append((path, n))
    return s


def CM(*pairs):
    s = owners(pairs)
    if len(s) != 1 or "pin1" in s:
        raise SystemExit(f"CM{pairs}: owners {sorted((k, len(v)) for k, v in s.items())}: not one pull request")
    pr = next(iter(s))
    parts = []
    for alias, spec in pairs:
        parts += items(PATHS[alias], parse(spec))
    return f"PR {pr} ({', '.join(parts)})"


def C(alias, spec):
    return CM((alias, spec))


def CP(alias, spec):
    s = owners([(alias, spec)])
    if set(s) != {"pin1"}:
        raise SystemExit(f"CP({alias},{spec}): owners {sorted((k, len(v)) for k, v in s.items())}: not all pin 1 text")
    return f"pin 1 text ({', '.join(items(PATHS[alias], parse(spec)))})"


def N(num):
    k = f"#{num}"
    if k in ROWS:
        return f"PR {k} ({ROWS[k]})"
    return f"PR {k} (merge {MERGE9[k]})"


def LN(alias, pr):
    """Spec string of every line of the file that the blame table gives to `pr` (for example '#967')."""
    path = PATHS[alias]
    nums = sorted(n for (p, n), v in tsv.items() if p == path and v == pr)
    return ",".join(f"{a}-{b}" if a != b else str(a) for a, b in runs(nums))


def OWN(alias, spec):
    """Debug helper for spec writing: the owners of the lines (not used in a replacement)."""
    return {k: len(v) for k, v in owners([(alias, spec)]).items()}


RULES = []


def L(line, old, new):
    RULES.append(("l", line, old, new))


def G(old, new, n=None):
    RULES.append(("g", old, new, n))


ns = {k: v for k, v in globals().items() if k in ("C", "CM", "CP", "N", "OWN", "LN", "L", "G", "RULES", "PATHS")}
for sp in SPECS:
    exec(compile(open(sp, encoding="utf-8").read(), sp, "exec"), ns)

lines = open(BASE, encoding="utf-8").read().split("\n")
n0 = len(lines)
fails = 0
for r in RULES:
    if r[0] == "l":
        _, ln, old, new = r
        if "\n" in new:
            raise SystemExit(f"rule for line {ln}: newline in the replacement")
        c = lines[ln - 1].count(old)
        if c != 1:
            print(f"RULE FAIL line {ln}: {c} occurrences of {old[:70]!r}")
            fails += 1
            continue
        lines[ln - 1] = lines[ln - 1].replace(old, new)
    else:
        _, old, new, count = r
        if "\n" in new:
            raise SystemExit("newline in a global replacement")
        c = sum(l.count(old) for l in lines)
        if (count is None and c < 1) or (count is not None and c != count):
            print(f"RULE FAIL global: {c} occurrences (expected {count}) of {old[:70]!r}")
            fails += 1
            continue
        lines = [l.replace(old, new) for l in lines]
assert len(lines) == n0
if fails:
    print(f"rules failed={fails}; output NOT written")
    sys.exit(1)
open(OUT, "w", encoding="utf-8").write("\n".join(lines))
print(f"rules applied={len(RULES)} lines={len(lines)} written {OUT}")
