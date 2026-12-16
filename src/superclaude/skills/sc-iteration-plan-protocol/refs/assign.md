# Wave 6: Assignment

One verb, no worker: `assign --run <run dir>`. It refuses unless wave 5 ended. It gives every selected story one owner and proposes theme owners, by the rules in `scripts/lib/assignment.py` and the closed lists `assign_rules` and `split_rules` of `data/vocabulary.json`, and writes `plan/assignment.tsv` and `plan/themes.tsv`, both only when every story has a candidate.

A story with no candidate is `E-ITER-NO-OWNER` (not a stop). Fix the input (the card's needs, the config's people or the light profile; a `person` ruling does not make anyone a candidate) and rerun from wave 5.

## Rulings that change it

A `person` ruling names one owner for one story and a `theme-owner` ruling one owner for one theme; each is recorded with `ruling add`, and `data/vocabulary.json` lists who may record it. `assign` ignores a `person` ruling whose person cannot take the story.
