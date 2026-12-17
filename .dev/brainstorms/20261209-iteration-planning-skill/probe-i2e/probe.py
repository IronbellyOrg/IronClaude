"""Mutation probe of the I-2e run (Task 10).

For every key phrase that this run added to a phrase list of the three doc test files (compared with the same file at the base
commit 5459518ef: a phrase that replaced an older one counts as added), and for the named extra sentences below, take the phrase
out of a SCRATCH COPY of its file (every occurrence), run the matching test file against the scratch copy and record the first
failing test, or "not caught". A mutation counts as caught only when the one test that owns the phrase list also fails (so a
phrase that happens to break some other test is still reported). Nothing in the working tree is touched: the scratch copy
lives in a private temporary folder outside the repository, and the last lines compare EVERY file of the scratch copy with
the working tree, byte for byte (the number of files compared and the number of differences, which must be 0), and look for
a backup file in the skill folder.

usage: uv run python probe.py <log file>
"""

from __future__ import annotations

import ast
import filecmp
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
BASE = "5459518ef"
SK_REL = "src/superclaude/skills/sc-iteration-plan-protocol"
CMD_REL = "src/superclaude/commands/iteration-plan.md"
GUIDE_REL = "docs/user-guide/commands.md"
PROTO = "tests/skills/test_iteration_plan_protocol.py"
CMDT = "tests/commands/test_iteration_plan_command.py"
RETT = "tests/skills/test_iteration_plan_return_contract.py"

REFS_TEST = "test_the_sentences_the_drift_sweep_corrected_are_still_in_their_refs"
# phrase list of the protocol test -> (file relative to the skill, the one test that checks the list)
PROTO_LISTS = {
    "SKILL_PHRASES": ("SKILL.md", REFS_TEST),
    "MAP_CONDITIONS": (
        "refs/map.md",
        "test_the_map_checks_of_the_ref_are_the_checks_of_the_code",
    ),
    "SELECT_CONDITIONS": (
        "refs/select.md",
        "test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code",
    ),
    "SELECT_RULING_PHRASES": (
        "refs/select.md",
        "test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code",
    ),
    "SELECT_TEXT_PHRASES": (
        "refs/select.md",
        "test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code",
    ),
    "ASSIGN_PHRASES": (
        "refs/assign.md",
        "test_the_assign_rules_of_the_ref_are_the_assign_rules_of_the_data",
    ),
}
CMD_TEST = "test_the_corrected_sentences_are_in_the_command_and_the_user_guide"
# phrase list of the command test -> the files the phrase is taken out of, one mutation each
CMD_LISTS = {
    "CORRECTED_SENTENCES": [CMD_REL, GUIDE_REL],
    "COMMAND_ONLY_SENTENCES": [CMD_REL],
    "GUIDE_ONLY_SENTENCES": [GUIDE_REL],
}
# sentences the verifications found unpinned or that the text must keep, whether or not they are new in a list
NAMED = [
    (
        "default run root sentence of refs/intake.md",
        "refs/intake.md",
        "`~/.local/state/superclaude/iteration-plan/runs` when the file names none",
    ),
    (
        "wait codes print no block, refs/return-contract.md",
        "refs/return-contract.md",
        "prints one `DECISION NEEDED:` line and no block",
    ),
]


def string_items(node: ast.AST) -> list[str]:
    """Every string constant of a list, tuple or dict of lists."""
    if isinstance(node, ast.Dict):
        return [s for v in node.values for s in string_items(v)]
    if isinstance(node, (ast.List, ast.Tuple)):
        return [
            e.value
            for e in node.elts
            if isinstance(e, ast.Constant) and isinstance(e.value, str)
        ]
    return []


def phrase_rows(source: str, kind: str) -> set[tuple[str, str, str]]:
    """(list name, file relative to the repository, phrase) for every phrase of every list of one test file."""
    out: set[tuple[str, str, str]] = set()
    for node in ast.parse(source).body:
        if not isinstance(node, (ast.Assign, ast.AnnAssign)):
            continue
        target = node.targets[0] if isinstance(node, ast.Assign) else node.target
        name = getattr(target, "id", "")
        value = node.value
        if value is None:
            continue
        if kind == "proto":
            if name == "REF_PHRASES":
                for key, items in zip(value.keys, value.values):
                    out |= {
                        (name, f"{SK_REL}/refs/{key.value}", s)
                        for s in string_items(items)
                    }
            elif name in PROTO_LISTS:
                out |= {
                    (name, f"{SK_REL}/{PROTO_LISTS[name][0]}", s)
                    for s in string_items(value)
                }
        elif kind == "cmd":
            if name in CMD_LISTS:
                for rel in CMD_LISTS[name]:
                    out |= {(name, rel, s) for s in string_items(value)}
        elif kind == "ret" and re.search(r"PHRASES|SENTENCES|CONDITIONS", name):
            out |= {
                (name, f"{SK_REL}/refs/return-contract.md", s)
                for s in string_items(value)
            }
    return out


def added_rows() -> list[tuple[str, str, str, str]]:
    """(list name, test file, file to mutate, phrase) for every phrase in a list now and not in the same list at the base."""
    rows: list[tuple[str, str, str, str]] = []
    for test, kind in ((PROTO, "proto"), (CMDT, "cmd"), (RETT, "ret")):
        base = subprocess.run(
            ["git", "show", f"{BASE}:{test}"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        now = (ROOT / test).read_text(encoding="utf-8")
        old = phrase_rows(base, kind)
        for name, rel, phrase in sorted(phrase_rows(now, kind) - old):
            rows.append((name, test, rel, phrase))
    return rows


def expected_test(test: str, name: str) -> str | None:
    if test == PROTO:
        return REFS_TEST if name == "REF_PHRASES" else PROTO_LISTS[name][1]
    if test == CMDT:
        return CMD_TEST
    return None


def main(log: Path) -> int:
    rows = [(n, t, rel, ph, expected_test(t, n)) for n, t, rel, ph in added_rows()]
    for label, rel, ph in NAMED:
        rows.append((f"NAMED {label}", PROTO, f"{SK_REL}/{rel}", ph, None))
    bk = Path(tempfile.mkdtemp(prefix="ironclaude-probe."))
    try:
        scr = bk / "tree"
        for rel in (
            SK_REL,
            "src/superclaude/agents/iterplan-worker.md",
            "src/superclaude/hooks/scripts/iterplan-worker-guard.sh",
            CMD_REL,
            GUIDE_REL,
            "tests/__init__.py",
            "tests/skills/__init__.py",
            PROTO,
            CMDT,
            RETT,
            "tests/skills/iteration_plan",
            "tests/skills/fixtures/iteration_plan_return",
            "tests/skills/test_coordinator_protocol.py",
        ):
            src, dst = ROOT / rel, scr / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            if src.is_dir():
                shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__"))
            else:
                shutil.copy2(src, dst)
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(scr)}

        def run(test: str, only: str | None) -> str | None:
            cmd = [
                "uv",
                "run",
                "--project",
                str(ROOT),
                "pytest",
                test,
                "-q",
                "--tb=no",
                "-p",
                "no:cacheprovider",
            ]
            cmd += ["-k", only] if only else ["-x"]
            r = subprocess.run(cmd, cwd=scr, env=env, capture_output=True, text=True)
            m = re.search(r"^FAILED (\S+)", r.stdout, re.M)
            if m:
                return m.group(1).split("::", 1)[1]
            return (
                None
                if r.returncode == 0
                else f"(run error, rc={r.returncode}) {r.stdout[-200:]!r}"
            )

        lines = []
        for test in (PROTO, CMDT, RETT):
            base = run(test, None)
            lines.append(
                f"baseline on the scratch copy, {test}: {'passes' if base is None else 'FAILS: ' + base}"
            )
            if base is not None:
                log.write_text("\n".join(lines) + "\n", encoding="utf-8")
                return 2
        ret = [r for r in rows if r[1] == RETT]
        lines.append(
            f"phrases added to a list of {RETT}: {len(ret)} (that file holds no phrase list of its own)"
        )
        touched: set[str] = set()
        per_list: dict[str, list[int]] = {}
        caught = missed = 0
        for name, test, rel, ph, only in rows:
            target = scr / rel
            original = target.read_text(encoding="utf-8")
            short = f"[{name}] {rel.removeprefix(SK_REL + '/')} :: {ph[:70]}"
            if ph not in original:
                lines.append(f"PHRASE NOT IN THE FILE  {short}")
                missed += 1
                per_list.setdefault(name, [0, 0])[1] += 1
                continue
            touched.add(rel)
            target.write_text(original.replace(ph, ""), encoding="utf-8")
            ret_note = ""
            try:
                # the one test that owns the list decides; a phrase with no single owner test (the named sentences) is judged by the whole file
                own = run(test, only) if only else "(no single owner test)"
                first = own if only else run(test, None)
                if rel.endswith("refs/return-contract.md"):
                    # the return-contract test file is run too, for every phrase of that ref (it holds no phrase list, so it only reports)
                    ret_fail = run(RETT, None)
                    ret_note = f"  [{RETT.rsplit('/', 1)[1]}: {'fails: ' + ret_fail if ret_fail else 'passes'}]"
            finally:
                target.write_text(original, encoding="utf-8")
            counts = per_list.setdefault(name, [0, 0])
            if first is None or (only and own is None):
                missed += 1
                counts[1] += 1
                lines.append(
                    f"NOT CAUGHT  first failing: {first}  owner test: {own}  {short}{ret_note}"
                )
            else:
                caught += 1
                counts[0] += 1
                lines.append(f"caught by {first}  {short}{ret_note}")
        lines.append(f"total={len(rows)} caught={caught} not_caught={missed}")
        for name, (c, m) in sorted(per_list.items()):
            lines.append(f"  {name}: caught={c} not_caught={m}")
        # every file of the scratch copy (not only the ones the loop changed) against the working tree, byte for byte
        every = sorted(
            p.relative_to(scr).as_posix() for p in scr.rglob("*") if p.is_file()
        )
        differ = [
            rel
            for rel in every
            if not (ROOT / rel).is_file()
            or not filecmp.cmp(scr / rel, ROOT / rel, shallow=False)
        ]
        lines.append(
            f"compared {len(every)} files of the scratch copy with the working tree byte for byte ({len(touched)} of them were changed during the run): {len(differ)} differences"
        )
        lines += [f"DIFFERS FROM THE WORKING TREE: {rel}" for rel in differ]
        backups = [
            str(p) for p in (ROOT / SK_REL).rglob("*") if p.suffix in (".orig", ".bak")
        ]
        lines.append(f"backup files in the skill folder: {len(backups)}")
        log.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return 0 if missed == 0 and not differ and not backups else 1
    finally:
        shutil.rmtree(bk, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
