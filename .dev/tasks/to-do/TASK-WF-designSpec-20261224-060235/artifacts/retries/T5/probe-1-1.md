2ad469a964d72dfcea21da4feb5d51d26298644b

## family=vary-by-id

Defect form: a premise's vary mark is looked up by id in one set, so two rows that share an id share a mark.

Command:
grep -n -e 'in vary' -e '"id":' src/superclaude/cli/review/decide/pipeline/sensitivity.py

before:
src/superclaude/cli/review/decide/pipeline/sensitivity.py:49
src/superclaude/cli/review/decide/pipeline/sensitivity.py:138
src/superclaude/cli/review/decide/pipeline/sensitivity.py:146

Coupled sites: draft_cards, which builds the ids (premise ids from evidence entries, dependency ids from edges); the sentence on vary false in refs/stages.md.

after:
src/superclaude/cli/review/decide/pipeline/sensitivity.py:49
src/superclaude/cli/review/decide/pipeline/sensitivity.py:133
src/superclaude/cli/review/decide/pipeline/sensitivity.py:156
