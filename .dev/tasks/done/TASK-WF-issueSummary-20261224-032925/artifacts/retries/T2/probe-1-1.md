af50105af1536ca8a84ccfc47e7cc313ddf8e843
family full-list-selection: the second full-list slot skips ahead past a form that does not fit
search: grep -n -E "def advance|chosen|advance\(" .dev/issues/1731/research/jevscore.py tests/skills/test_issue_jev_forms_score.py
.dev/issues/1731/research/jevscore.py:321:def advance(ranked: list[str], projected: dict[str, int], spent: int) -> list[str]:
.dev/issues/1731/research/jevscore.py:323:    chosen: list[str] = []
.dev/issues/1731/research/jevscore.py:325:        total = spent + sum(projected[f] for f in chosen) + projected[form]
.dev/issues/1731/research/jevscore.py:326:        if len(chosen) < 2 and total <= ALL_STEPS_TOKENS:
.dev/issues/1731/research/jevscore.py:327:            chosen.append(form)
.dev/issues/1731/research/jevscore.py:328:    return chosen
.dev/issues/1731/research/jevscore.py:360:            out["advance"] = advance(ranked, tokens, spent)
tests/skills/test_issue_jev_forms_score.py:218:    ("projected", "spent", "chosen"),
tests/skills/test_issue_jev_forms_score.py:227:def test_forms_that_go_to_the_full_list(projected, spent, chosen):
tests/skills/test_issue_jev_forms_score.py:228:    assert jevscore.advance(["B", "C", "D"], projected, spent) == chosen
coupled: the advance test rows
family winner-fallback: no winner is named when the sample step advances no form
search: grep -n -E "winner" .dev/issues/1731/research/jevscore.py tests/skills/test_issue_jev_forms_score.py
.dev/issues/1731/research/jevscore.py:1:"""The winner rule and the scorer of the issue 1731 study. Reads saved files, writes nothing.
.dev/issues/1731/research/jevscore.py:332:    """Every figure of both steps, which forms advance, and the winner."""
.dev/issues/1731/research/jevscore.py:362:            out["winner"] = (ranked[0] if ranked else "A") if rows else None
.dev/issues/1731/research/jevscore.py:387:    for name in ("order", "advance", "winner"):
tests/skills/test_issue_jev_forms_score.py:1:"""Offline tests of the winner rule and scorer of issue 1731: small made fixtures."""
tests/skills/test_issue_jev_forms_score.py:267:def test_score_names_the_form_to_send_and_the_winner(tmp_path):
tests/skills/test_issue_jev_forms_score.py:274:    assert out["advance"] == ["B"] and out["winner"] is None
tests/skills/test_issue_jev_forms_score.py:277:    assert out["winner"] == "B"
tests/skills/test_issue_jev_forms_score.py:279:    assert "winner=B" in jevscore.render(out)
tests/skills/test_issue_jev_forms_score.py:281:    assert jevscore.score(data, results, "f", 0)["winner"] == "A"
coupled: render prints the winner line
after full-list-selection:
.dev/issues/1731/research/jevscore.py:322:def advance(ranked: list[str], projected: dict[str, int], spent: int) -> list[str]:
.dev/issues/1731/research/jevscore.py:363:            out["advance"] = advance(ranked, tokens, spent)
tests/skills/test_issue_jev_forms_score.py:218:    ("projected", "spent", "chosen"),
tests/skills/test_issue_jev_forms_score.py:228:def test_forms_that_go_to_the_full_list(projected, spent, chosen):
tests/skills/test_issue_jev_forms_score.py:229:    assert jevscore.advance(["B", "C", "D"], projected, spent) == chosen
after winner-fallback:
.dev/issues/1731/research/jevscore.py:1:"""The winner rule and the scorer of the issue 1731 study. Reads saved files, writes nothing.
.dev/issues/1731/research/jevscore.py:335:    """Every figure of both steps, which forms advance, and the winner."""
.dev/issues/1731/research/jevscore.py:372:            out["winner"] = "A" if none_goes else None
.dev/issues/1731/research/jevscore.py:374:            out["winner"] = ranked[0] if ranked else "A"
.dev/issues/1731/research/jevscore.py:399:    for name in ("order", "advance", "winner"):
tests/skills/test_issue_jev_forms_score.py:1:"""Offline tests of the winner rule and scorer of issue 1731: small made fixtures."""
tests/skills/test_issue_jev_forms_score.py:268:def test_score_names_the_form_to_send_and_the_winner(tmp_path):
tests/skills/test_issue_jev_forms_score.py:275:    assert out["advance"] == ["B"] and out["winner"] is None
tests/skills/test_issue_jev_forms_score.py:278:    assert out["winner"] == "B"
tests/skills/test_issue_jev_forms_score.py:280:    assert "winner=B" in jevscore.render(out)
tests/skills/test_issue_jev_forms_score.py:282:    assert jevscore.score(data, results, "f", 0)["winner"] == "A"
tests/skills/test_issue_jev_forms_score.py:291:    assert jevscore.score(data, results, "f", 0)["winner"] is None  # still sampling
tests/skills/test_issue_jev_forms_score.py:294:    assert (out["advance"], out["winner"]) == ([], "A")
