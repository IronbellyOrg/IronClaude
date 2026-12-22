12385b22d9edf1817a148c7da96f3248c007964c
family: line-budget
defect form: the line budget drops of Constraints are not all done, or the count over 200 has no recorded reason
command: grep -n -E 'shlex|guard.log|stale' tests/skills/test_issue_estimate_claim_wiring.py
before:
17:import shlex
82:        "guard.log",
192:        tokens = shlex.split(span.replace('"<repository root>"', '"/a b/repo"'))
227:    for stale in ("no step derives it", "stays as the accuracy worker wrote it"):
630:    assert not (c.run / "guard.log").exists()
712:    """passes before and after: checkout A keeps a stale run pointer, B is the session."""
720:    stale = (a.root / ".dev/estimate-active-run.json").read_bytes()
726:    log = (b.run / "guard.log").read_text(encoding="utf-8")
728:    assert (a.root / ".dev/estimate-active-run.json").read_bytes() == stale
coupled sites: ./artifacts/line-count.md (the record and the reason), the Constraints waiver sentence for Task 3, Task 2 acceptance (the quoted-root test)
