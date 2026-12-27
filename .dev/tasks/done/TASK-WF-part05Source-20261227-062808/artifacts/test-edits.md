# Old assertions of tests/test_sides.py changed in part 05

None is removed or made weaker. Line numbers are those of the file at the start of Task 2.

## Task 2

- line 151, new prompt
  old: `assert [p.name for p in files] == ["adviser.md", "brief.md", "executor.md", "helper.md", *PASSAGES]`
  new: `assert [p.name for p in files] == ["adviser.md", "brief.md", "executor.md", "helper.md", "review.md", *PASSAGES]`
- line 649, stand-in default answer (no assertion)
  old: `"adviser_b": READY.format(one=2, two=2, differs="b new decision"), "adviser_c": "", "executor": deliver,`
  new: `"adviser_b": READY.format(one=2, two=2, differs="b new decision"), "adviser_c": "", "executor": deliver, "reviewer": "verdict: pass",`
- line 684, extra call
  old: `assert sides.STEPS_A == ["advise", "pick", "brief", "execute"] and sides.STEPS_B == ["remove_first"] + sides.STEPS_A`
  new: `assert sides.STEPS_A == ["advise", "pick", "brief", "execute", "review"] and sides.STEPS_B == ["remove_first"] + sides.STEPS_A`
- line 685, extra call
  old: `assert side(made, monkeypatch, "A")[1].roles == [["adviser_a", "adviser_b"], ["executor"]]`
  new: `assert side(made, monkeypatch, "A")[1].roles == [["adviser_a", "adviser_b"], ["executor"], ["reviewer"]]`
- line 686, extra call
  old: `assert side(made, monkeypatch, "B", code="c0df")[1].roles == [["helper"], ["adviser_a", "adviser_b"], ["executor"]]`
  new: `assert side(made, monkeypatch, "B", code="c0df")[1].roles == [["helper"], ["adviser_a", "adviser_b"], ["executor"], ["reviewer"]]`
- line 689, extra call
  old: `@pytest.mark.parametrize("which, count", [("A", 3), ("B", 4)])`
  new: `@pytest.mark.parametrize("which, count", [("A", 4), ("B", 5)])`
- line 698, extra call
  old: `assert got["calls"][-1] == {"role": "executor", "requested": "m-exec", "served": "m-exec", "tokens": TOKENS,`
  new: `assert got["calls"][-2] == {"role": "executor", "requested": "m-exec", "served": "m-exec", "tokens": TOKENS,`
- line 737, extra call: the reviewer gets no rulings
  old: `assert got["rulings"] == {"not_keep": 3} and all("RULINGS" in p and "B3 remove | nothing" in p for p in models.prompts[1:])`
  new: `assert got["rulings"] == {"not_keep": 3} and all("RULINGS" in p and "B3 remove | nothing" in p for p in models.prompts[1:-1])`
- line 741, extra call: the reviewer gets no rulings
  old: `assert all(line in prompt for prompt in models.prompts[1:] for line in ruled)`
  new: `assert all(line in prompt for prompt in models.prompts[1:-1] for line in ruled)`
- line 763, extra call
  old: `assert got["tokens"]["input"] == 5`
  new: `assert got["tokens"]["input"] == 6`
- line 773, extra call
  old: `assert got["rulings"] == {"not_keep": 2} and models.roles[0] == ["helper"] and len(models.roles) == 3`
  new: `assert got["rulings"] == {"not_keep": 2} and models.roles[0] == ["helper"] and len(models.roles) == 4`
- line 774, extra call
  old: `assert "Here are my rulings" not in models.prompts[1] and "B3 replace | smaller: one line" in models.prompts[-1]`
  new: `assert "Here are my rulings" not in models.prompts[1] and "B3 replace | smaller: one line" in models.prompts[-2]`
- line 800, extra call
  old: `assert models.prompts[-1].endswith(text + "\n") and "RULINGS" not in text`
  new: `assert models.prompts[-2].endswith(text + "\n") and "RULINGS" not in text`
- line 825, extra call
  old: `assert got["state"] == "valid" and "accepted" not in got and [c["role"] for c in got["calls"]][2:] == ["adviser_c", "executor"]`
  new: `assert got["state"] == "valid" and "accepted" not in got and [c["role"] for c in got["calls"]][2:] == ["adviser_c", "executor", "reviewer"]`
- line 858, extra call
  old: `assert got["state"] == "valid" and "accepted" not in got and models.roles[-1] == ["executor"]`
  new: `assert got["state"] == "valid" and "accepted" not in got and models.roles[-2] == ["executor"]`
- line 871, extra call
  old: `assert models.exports == [("failed", True, "", False)] * 3 + [("start", True, "", False)]`
  new: `assert models.exports == [("failed", True, "", False)] * 3 + [("start", True, "", False)] * 2`
- line 872, extra call
  old: `assert models.calls[-1][0]["tools"] == "default" and models.calls[-1][0]["cwd"] == work / "xsf-c0de/start"`
  new: `assert models.calls[-2][0]["tools"] == "default" and models.calls[-2][0]["cwd"] == work / "xsf-c0de/start"`
- line 876, new saved file
  old: `assert sorted(p.name for p in saved.iterdir()) == ["advice-3-a.md", "advice-3-b.md", "brief.md", "deleted.json", "final", "rulings.txt"]`
  new: `assert sorted(p.name for p in saved.iterdir()) == ["advice-3-a.md", "advice-3-b.md", "brief.md", "deleted.json", "final", "review-3.md", "rulings.txt"]`
- line 939, extra call
  old: `assert got["state"] == "valid" and got["rulings"] == {"not_keep": 0} and len(got["calls"]) == 4`
  new: `assert got["state"] == "valid" and got["rulings"] == {"not_keep": 0} and len(got["calls"]) == 5`

## Task 3

- the list of prompt files (new prompt)
  old: `["adviser.md", "brief.md", "executor.md", "helper.md", "review.md", *PASSAGES]`
  new: `["adviser.md", "brief.md", "executor.md", "fixer.md", "helper.md", "review.md", *PASSAGES]`
- the step list of side A (new step)
  old: `assert sides.STEPS_A == ["advise", "pick", "brief", "execute", "review"] and sides.STEPS_B == ["remove_first"] + sides.STEPS_A`
  new: `assert sides.STEPS_A == ["advise", "pick", "brief", "execute", "review", "repair"] and sides.STEPS_B == ["remove_first"] + sides.STEPS_A`

## Task 4 (every side B line now carries `came_back`)

- line 701
  old: `assert (got.get("rulings"), "rulings" in got) == (({"not_keep": 0}, True) if which == "B" else (None, False))`
  new: `assert (got.get("rulings"), "rulings" in got) == (({"not_keep": 0, "came_back": 0}, True) if which == "B" else (None, False))`
- line 737
  old: `assert got["rulings"] == {"not_keep": 3} and all("RULINGS" in p and "B3 remove | nothing" in p for p in models.prompts[1:-1])`
  new: `assert got["rulings"] == {"not_keep": 3, "came_back": 0} and all("RULINGS" in p and "B3 remove | nothing" in p for p in models.prompts[1:-1])`
- line 766
  old: `assert got["added"] == {"total": 0, "code": 0, "tests": 0, "chars": 0} and got["rulings"] == {"not_keep": 0}`
  new: `assert got["added"] == {"total": 0, "code": 0, "tests": 0, "chars": 0} and got["rulings"] == {"not_keep": 0, "came_back": 0}`
- line 773
  old: `assert got["rulings"] == {"not_keep": 2} and models.roles[0] == ["helper"] and len(models.roles) == 4`
  new: `assert got["rulings"] == {"not_keep": 2, "came_back": 0} and models.roles[0] == ["helper"] and len(models.roles) == 4`
- line 939
  old: `assert got["state"] == "valid" and got["rulings"] == {"not_keep": 0} and len(got["calls"]) == 5`
  new: `assert got["state"] == "valid" and got["rulings"] == {"not_keep": 0, "came_back": 0} and len(got["calls"]) == 5`
