c12533262957d07ebd0c0b2ded18be8f91217894
## review r1-1 (A1): blocking family at-marker-refusal (F1.1)
defect form: a check for a leftover marker looks only for one narrow spelling of it instead of the marker itself
command: grep -n -E 'UNFILLED|@@\[|"@@"' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
before-output:
cards.py:UNFILLED = re.compile(r"@@[A-Z_]+@@")
cards.py:    left = UNFILLED.findall(template)
## review r1-1 (A1): blocking family answered-link-any-url (F1.2)
defect form: a check accepts a link of the right shape that does not point where the rule says (a comment on this card's own issue)
command: grep -n -E 'ANSWERED|answered' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py
before-output:
cards.py:ANSWERED = re.compile(r"^answered https?://\S+$")
cards.py:            elif kind == "gate" and answer not in VOCAB["question_answers"] and not ANSWERED.match(answer):
coupled sites: fill_prompt, ANSWERED use in check_card, the answered test row, Box.fill in the test file
after:
89:    if "@@" in template:  # any @@ left, whatever is between the two signs
90:        bad = [ln.strip()[:80] for ln in template.split("\n") if "@@" in ln]
158:def answered_ok(answer: str, repo: str, key: str) -> bool:
159:    """`answered <link>` where the link is a comment on this card's own issue: <repository>/issues/<number>#issuecomment-<id>."""
161:    return re.fullmatch(rf"answered https://github\.com/{re.escape(repo)}/issues/{number}#issuecomment-[0-9]+", answer) is not None
224:            elif answer.startswith("answered") and not answered_ok(answer, card["Repository"], key):
225:                problems.append(f"{key} open-questions: {answer!r} is not `answered <link to a comment on this issue>`")
226:            elif kind == "gate" and answer not in VOCAB["question_answers"] and not answer.startswith("answered"):
227:                problems.append(f"{key} open-questions: a question of the kind gate is never answered inside the work ({answer!r}); "
228:                                f"use issue-owner-decides, not-now or an answered link")
