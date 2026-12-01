"""Apply the evidence validator's drops to the merged card and the probe table.

Each rule is (old, new). The script prints how many times each rule matched in
each file and exits 1 if a rule matched nowhere. Stdlib only.
"""
import sys

R = ".dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/adversarial/"
FILES = [R + "merged-output.md", R + "adversarial/invariant-probe.md"]
RULES = [
    ("HEAD equals `origin/integration`, so the check lists nothing",
     "HEAD equalled `origin/integration` at review time (44e877319), so the check listed nothing"),
    ('refs of the main checkout `heads/clayphi/issue-721` and `remotes/origin/integration` both "44e87731900b9f092110659e434603a23dafc869"',
     "orchestrator command output at review time (2026-11-28 23:20 UTC): `git rev-parse` printed 44e877319 for both `HEAD` and `origin/integration`, and `git diff --name-only origin/integration` listed 0 files; `origin/integration` has since moved to 42d9639bb after a fetch by another session (a live case of INV-001 (a))"),
    ("(c) `.claude/` is gitignored, so the check's `.claude/` prong can never fire",
     "(c) `.claude/*` is gitignored except the tracked `.claude/settings.json`, so new files under `.claude/` are invisible to the diff and to the untracked list, and the check's `.claude/` prong can fire only for a change to `settings.json`"),
    ('`.gitignore:127` ".claude/*"',
     '`.gitignore:127-128` ".claude/*" ... "!.claude/settings.json"'),
    ("The router refuses writes anywhere else, so the plan never says where the files go before the identifier exists.",
     "The router refuses per-record writes anywhere else and the plan names no other destination, so it never says where these files go before the identifier exists."),
]


def main():
    missing = [True] * len(RULES)
    for path in FILES:
        text = open(path, encoding="utf-8").read()
        for i, (old, new) in enumerate(RULES):
            n = text.count(old)
            if n:
                missing[i] = False
                text = text.replace(old, new)
            print("%s rule %d matched %d" % (path.rsplit("/", 1)[-1], i + 1, n))
        open(path, "w", encoding="utf-8").write(text)
    return 1 if any(missing) else 0


if __name__ == "__main__":
    sys.exit(main())
