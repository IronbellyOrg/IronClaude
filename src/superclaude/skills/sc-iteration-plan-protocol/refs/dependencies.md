# Wave 3: The dependency lines

The `## Dependencies` section of `plan/buckets.md` holds one line per dependency, in one of two forms. Fields are separated by ` | `; the story on the left waits for the one on the right.

```
- <story> -> <prerequisite> | <kind> | <scope or -> | <condition or -> | <evidence>
- <story> | after-state | <predicate> | <resolver> | <evidence>
```

A story is a key of the form `<repository key>-<number>`. Every field is filled, with `-` where a scope or condition does not apply, and the evidence names where the worker saw the dependency (a card, a comment or a pull request).

| Kind | Meaning | In the cycle check | In lanes (wave 7) |
|---|---|---|---|
| `hard` | the story cannot start before the prerequisite is done | yes | yes |
| `partial` | the story needs part of the prerequisite (the scope field says which) | yes | yes |
| `conditional` | the story needs it only when the condition holds | no | no (a note: "If <condition>: after <prerequisite>") |
| `completion` | the story cannot be finished before the prerequisite is | yes | no (a note: "Finish after <prerequisite>") |
| `planned-order` | the plan places the prerequisite first by choice | yes | yes |
| `after-state` | the story waits on a state of the world, not on another story; the resolver says who settles it | no | no (a start line that names the resolver) |

The word lists live in `data/vocabulary.json` (`dependency_kinds`) and are read by the checker.

## Where the hard edges come from

Only the kind `hard` puts a story behind another at wave 5. Five sources feed it:

- the `hard-depends-on` field of the story's card;
- the `hard` lines of the `## Dependencies` section of `plan/buckets.md`;
- the `hard` rows of `plan/link-dependencies.tsv`, which `apply links` writes at wave 4;
- the issue's open blockers read from GitHub (`blocked-by.tsv`), whose blocker is still open;
- a `dependency` ruling (the session can record it with a cited source).

## What the checks do with them

- A line that does not parse, or names a key the snapshot does not know, fails `check buckets`.
- A cycle over the kinds marked yes in the cycle check column is `E-ITER-CYCLE` (exit 1, not a stop). The message names the keys on the cycle. Repair the lines in a rebuilt `plan/buckets.md`.
- Wave 5 puts a story out with `behind-left-out` when one of its `hard` prerequisites is open and is out, unless the owner added the story or it carried over (`refs/select.md`).
- Wave 7 builds lanes per owner from the `hard`, `partial` and `planned-order` edges. An edge between two owners never shares a lane; it becomes a start check "between people". A `completion` or `conditional` edge only adds a note to the story's start line.
- Wave 10 reads each planned story's open blockers live, so a prerequisite that is still open shows in the live check.

A dependency a person adds by hand is a `dependency` ruling, and the next `select` and `build map` read it.
