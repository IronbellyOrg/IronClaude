"""Reviewer's reading of design T1-T4, run against the scratch copy."""
import json
import re
from pathlib import Path

_SRC = Path(__file__).resolve().parents[2] / "src" / "superclaude"
_SK = _SRC / "skills" / "sc-post-release-protocol"
_SKILL = _SK / "SKILL.md"
_CMD = _SRC / "commands" / "post-release.md"
_AD = _SK / "refs" / "additive-diff.md"
_T = _SK / "templates"


def test_t1():
    t = _SKILL.read_text(encoding="utf-8")
    for s in ["git check-ref-format refs/tags/<version>", "git tag --list -- <version>",
              "git ls-remote --tags origin refs/tags/<version>", "tag exists only locally",
              "origin could not be reached", "No tag `<version>` found locally or on origin",
              "The tag must be local after the fetch."]:
        assert s in t, s
    assert "whose name contains it" not in t and "pre-tag" not in t


def test_t2():
    t = _SKILL.read_text(encoding="utf-8")
    (line,) = [l for l in t.splitlines() if l.startswith("- **Detect previous release tag**")]
    for s in ["name a `tag`", "version numbers", "ground-up"]:
        assert s in line, s
    assert "newest first" not in t and "under the repo's version scheme" not in t
    assert "git show <tag>:CHANGELOG.md" in _AD.read_text(encoding="utf-8")


T1 = [r"\bfive[ -]workstreams?\b", r"\bA[-\N{EN DASH}\N{RIGHTWARDS ARROW}]E\b", r"A/B/C/D/E",
      r"\b[DE]_(?:user|sysop)_e2e_guides\b", r"(?:user|sysop)-test-guide", r"[Ww]orkstreams? [DE]\b",
      r"\([DE]\)", r"\bwhile D\b", r"\brelease gate\b", r'"[DE]":\{']
T2 = [r"[Tt]est guides?", r"[Ss]ysop[- ](?:guides?|surface|facing|only)", r"\bA/D\b", r"and/or E"]


def test_t3():
    assert not (_T / "user-test-guide.md").exists() and not (_T / "sysop-test-guide.md").exists()
    t1 = [p for p in _SK.rglob("*") if p.is_file()] + [_CMD]
    t2 = [_SKILL, _CMD, _SK / "refs/workstream-playbook.md", _AD] + [p for p in _T.iterdir()]
    hits = []
    for files, pats in ((t1, T1), (t2, T2)):
        for p in files:
            for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
                if p == _AD and "D_user_e2e_guides" in line:
                    continue
                for pat in pats:
                    if re.search(pat, line):
                        hits.append((p.name, n, pat))
    assert hits == []


def test_t4():
    d = json.loads((_T / "post-release-manifest.json").read_text(encoding="utf-8"))
    assert set(d["workstreams"]) == {"A_user_docs", "B_tech_docs", "C_install_deploy"}
    assert not [k for r in d["coverage_checklist"] for k in r if "guide" in k]
