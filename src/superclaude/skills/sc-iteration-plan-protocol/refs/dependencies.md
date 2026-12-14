# Wave 3: The dependency lines

The `## Dependencies` section of `plan/buckets.md` holds one line per dependency, in one of two forms. Fields are separated by ` | `; the story on the left waits for the one on the right.

```
- <story> -> <prerequisite> | <kind> | <scope or -> | <condition or -> | <evidence>
- <story> | after-state | <predicate> | <resolver> | <evidence>
```

A story is a key of the form `<repository key>-<number>`. Every field is filled, with `-` where a scope or condition does not apply, and the evidence names where the worker saw the dependency (a card, a comment or a pull request).

| Kind | Meaning | Constrains order |
|---|---|---|
| `hard` | the story cannot start before the prerequisite is done | yes |
| `partial` | the story needs part of the prerequisite (the scope field says which) | yes |
| `conditional` | the story needs it only when the condition holds | no |
| `completion` | the story cannot be finished before the prerequisite is | yes |
| `planned-order` | the plan places the prerequisite first by choice | yes |
| `after-state` | the story waits on a state of the world, not on another story; the resolver says who settles it | no |

The word lists live in `data/vocabulary.json` (`dependency_kinds`) and are read by the checker; no ref repeats them as rules.

## What the checks do with them

- A line that does not parse, or names a key the snapshot does not know, fails `check buckets`.
- A cycle over the order-constraining kinds is `E-ITER-CYCLE` (exit 1, not a stop). The message names the keys on the cycle. Repair the lines in a rebuilt `plan/buckets.md`.
- Wave 5 puts a story out with `behind-left-out` when its open prerequisite is out, unless the owner added the story or it carried over (`refs/select.md`).
- Wave 7 builds lanes per owner from the order-constraining edges. An edge between two owners never shares a lane; it becomes a start check "between people".
- Wave 10 reads each planned story's open blockers live, so a prerequisite that is still open shows in the live check.

A dependency a person adds by hand is a `dependency` ruling, and the next `select` and `build map` read it.
