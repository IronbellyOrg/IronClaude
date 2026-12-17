# Wave 5: Selection

One verb, no worker: `select --run <run dir>`. It puts every open in-scope issue in or out of the plan with one closed reason from `data/vocabulary.json`.

## Rulings that change it

A selection changes by a ruling, recorded with `ruling add` and read by the next `select`. `data/vocabulary.json` lists the kinds that bear on it and who may record each kind (a `person` ruling is listed under wave 6 and is read here too). A `person` ruling marks wave 6 stale and not this wave, so run `select` again by hand after one is recorded. A `move` ruling to an iteration takes the story out of the plan and writes the Iteration of that one issue at `apply`.
