# Wave 0: Intake

One verb does the whole wave: `intake [--config <path>] [--iteration "<title>"]`. It reads the team file and live GitHub, makes the run folder and records the facts in it. Nothing is written until every read that can stop the run has passed.

Tell the person, from the result line: the iteration, the number of repositories, and `run=` and `dir=`.

`--resume <run-id>` is a flag of the command; the driver takes the folder as `--run <run dir>`. The run folder is `<run root>/<run-id>`, where the run root is the `run_root` of the team file. `status --run <run dir>` prints the first wave not ended: that is where the run resumes.
