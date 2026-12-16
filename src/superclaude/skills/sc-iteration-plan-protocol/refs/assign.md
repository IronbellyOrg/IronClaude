# Wave 6: Assignment

One verb, no worker: `assign --run <run dir>`. It gives every selected story one owner and proposes theme owners.

A story with no candidate is `E-ITER-NO-OWNER` (not a stop). Fix the input (the card's needs, the config's people or the light profile; a `person` ruling does not make anyone a candidate) and rerun from wave 5.

## Rulings that change it

A `person` ruling names one owner for one story and a `theme-owner` ruling one owner for one theme; each is recorded with `ruling add`, and `data/vocabulary.json` lists who may record it. `assign` ignores a `person` ruling whose person cannot take the story.
