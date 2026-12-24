0653c7d2190673fd042ae776fb3d41ddd320f974

family: sync-dev-not-run
defect: a file under src/superclaude/skills changed while its .claude copy did not
search: grep -c glm .claude/skills/sc-decide-protocol/panels/golden-resolution.json src/superclaude/skills/sc-decide-protocol/panels/golden-resolution.json
before:
  .claude/skills/sc-decide-protocol/panels/golden-resolution.json: the old content (differs from src)
  src/superclaude/skills/sc-decide-protocol/panels/golden-resolution.json: the new content
coupled: none (make sync-dev copies every changed primitive)

family: docstring-overclaim
defect: a docstring that names one error for every unfilled seat
search: grep -n -E "seat that cannot be filled|raises ExclusionExhausted|raise NoModelAvailable" src/superclaude/cli/review/panel.py
before:
  src/superclaude/cli/review/panel.py:622 "seat that cannot be filled raises ExclusionExhausted"
  src/superclaude/cli/review/panel.py:575 and 711 raise NoModelAvailable
coupled: the resolve_slot docstring ("when nothing else is left that also raises ExclusionExhausted"), which holds
after: grep -c glm prints 0 for both golden-resolution.json copies after make sync-dev
