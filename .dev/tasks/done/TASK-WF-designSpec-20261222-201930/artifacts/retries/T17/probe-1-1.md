bb852619c64cfafa85f90a02fb8a587676db0812
family: authorized-continuation-no-request
defect: a test builds its own string and asserts a fact about that string, so it cannot fail, and a stated outcome ("no privilege request") is not asserted against shipped text.
command: grep -nE 'E-SKC-STEP-FAILED|permission request|privilege' tests/skills/test_skill_creator_script.py
before: 960:        goes on: ``E-SKC-STEP-FAILED`` naming the wave and the missing link."""
before: 964:        return Result(f"coverage: refused E-SKC-STEP-FAILED {n} {link}\n", "", 1)
before: 1610:        # The script prints wave 1's unfinished states as `refused ... E-SKC-STEP-FAILED
before: 1628:            refusal(res, "wave-check", f"1 E-SKC-STEP-FAILED {status}")
before: 1642:            "wave-check: refused 4 E-SKC-STEP-FAILED package_"
before: 1970:    refusal(check, "wave-check", f"2 E-SKC-STEP-FAILED {expect}")
before: 2006:    refusal(check, "wave-check", f"4 E-SKC-STEP-FAILED {expect}")
before: 2039:    refusal(check, "wave-check", f"5 E-SKC-STEP-FAILED {expect}")
before: 2736:    assert "stop at that step with `E-SKC-STEP-FAILED`" in submit_ref
before: 2808:    # restricted step with E-SKC-STEP-FAILED; it performed nothing and asked for no right
before: 2813:    stop = f"E-SKC-STEP-FAILED wave {handed.wave} {','.join(handed.missing)}"
before: 2814:    assert "E-SKC-STEP-FAILED" in stop
before: 3313:    "empty_added_row": "wave-check: refused 3 E-SKC-STEP-FAILED template_use_incomplete added_none_unreasoned" (and 3314, 3329 the same kind: expected script output of wave-check, not shipped-text claims)
coupled: lines 2736 (STEP-FAILED sentence checked against the shipped ref) and the other no-coordinator assertions around 2809-2820. Found by the search: no other self-built string asserted against itself; the other hits are expected script output of wave-check/coverage, which come from the script under test, not from a string the test built.
after: 2736:    assert "stop at that step with `E-SKC-STEP-FAILED`" in submit_ref
after: 2808:    # restricted step with E-SKC-STEP-FAILED; it performed nothing and asked for no right
after: 2815:        assert "There is no permission request, no worker flag" in shipped
after: 2817:            "stop at that step with `E-SKC-STEP-FAILED`, the reason and the resume line"
after: (lines 960 to 3329 other than those above unchanged apart from a shift of +4 lines after 2814; the self-built `stop` string and its assert are gone)
family: evidence-count
defect: the evidence file gives counts (three more, five fixes) that differ from its own lists (four gaps C to F, six edits).
command: grep -nE 'three more|five fixes|the five|six edits|four ' .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t17-ownership-cases.md
before: 3:Plain summary. Two gaps the coordinator named were real, and so were three more that the new tests
before: 38:`SKC_CREATOR_SCRIPT=/tmp/impl/before/all.sh uv run python /tmp/impl/cases.py` (the script with the five
before: 144:### Before (the five fixes taken out)
coupled: lines 3, 38, 144 and the section 4 list at 262-271. No other count in the file disagrees (grep of five|three|four|six over the whole file found only these three lines); the "Fix names" line lists six names, matching six.
after: 3:Plain summary. Two gaps the coordinator named were real, and so were four more that the new tests
