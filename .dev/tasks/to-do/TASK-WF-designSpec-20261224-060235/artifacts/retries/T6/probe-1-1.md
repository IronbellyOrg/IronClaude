22c2d0ee173b1251af08fe3ef929770a4be119ed

## family=flips-none-ignores-dependencies

Defect form: text gives "nothing can be varied" as the reason a card may leave out its tested changes, while uncertain dependencies are varied too.

Command:
grep -n -e 'nothing can be varied' -e 'nothing to vary' -e 'varies no such premise' src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md src/superclaude/skills/sc-decide-protocol/refs/stages.md src/superclaude/cli/review/decide/pipeline/cards.py src/superclaude/cli/review/decide/pipeline/sensitivity.py tests/review/decide/test_cards.py tests/review/decide/test_documented_formats.py

before:
src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:12
src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:43
src/superclaude/cli/review/decide/pipeline/cards.py:290
src/superclaude/cli/review/decide/pipeline/cards.py:399

Coupled sites: nothing_to_vary and its docstring in cards.py; the comment on the filtered coverage message in cards.gate; the judge rule that a dependency named in a flip row is an Inference premise.

after:
src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:12
src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:43
src/superclaude/cli/review/decide/pipeline/cards.py:290
