# Wave 3: The dependency lines

The `## Dependencies` section of `plan/buckets.md` holds one line per dependency, in one of two forms. Fields are separated by ` | `; the story on the left waits for the one on the right.

```
- <story> -> <prerequisite> | <kind> | <scope or -> | <condition or -> | <evidence>
- <story> | after-state | <predicate> | <resolver> | <evidence>
```

A story is a key of the form `<repository key>-<number>`. An after-state line fills every field. An arrow line may use `-` for the scope or the condition, except that a `partial` line needs its scope and a `conditional` line needs its condition. Every line needs its evidence: it names where the worker saw the dependency (a card line, a link report row, a live blocked-by link or a ruling; the checker only requires it to be non-empty). Every line that starts with `- ` must parse, so a sentence that says there are no dependencies must not start with a dash, and no field may contain `|`.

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

- the `hard-depends-on` field of the story's card (after any `card` ruling for that field has replaced it);
- the `hard` lines of the `## Dependencies` section of `plan/buckets.md`;
- the `hard` rows of `plan/link-dependencies.tsv`, which `apply links` writes at wave 4;
- the issue's open blockers read from GitHub (`blocked-by.tsv`), whose blocker is still open;
- a `dependency` ruling whose key is the story and whose value is exactly one story key (the session can record it with a cited source); a value that is not a single key is read as nothing and gives no error.

## What the checks do with them

- A line that does not parse, or names a key the snapshot does not know, fails `check buckets`. So does a line whose story waits for itself (`A -> A`): the problem is `a story cannot wait for itself`, and for a kind of the cycle check it also gives `E-ITER-CYCLE`.
- `check buckets` fails with `E-ITER-CYCLE` (exit 1, not a stop) when the lines of the `## Dependencies` section have a cycle over the kinds marked yes in the cycle check column; the message lists the keys along the cycle. Edges from cards, link rows, blocked-by links and rulings are not in that check. Repair the lines in a rebuilt `plan/buckets.md`.
- Wave 5 puts a story out with `behind-left-out` when one of its `hard` prerequisites is a row of the selection that is out and is not closed, unless the owner added the story or it carried over; this repeats until nothing changes (`refs/select.md`).
- Wave 7 builds lanes per owner from that owner's own `hard`, `partial` and `planned-order` edges and the `merge-scope` pairs of `plan/overlaps.tsv`; a merge-scope pair orders its two stories (by the sort key of `refs/map.md`) only when that closes no cycle, otherwise the pair is skipped without a message. The map keeps one edge for each story, prerequisite and kind: when two sources give the same edge, the first read wins (the cards, then `buckets.md`, the link rows, the blocked-by links and the rulings) and the scope, condition and evidence of a later copy are dropped, so a story with two `after-state` lines keeps only the first. An edge to another owner's story never shares a lane; it becomes a start check "between people". A `merge-scope` pair between two owners adds that start check for the later story of the pair only. A `hard` or `planned-order` prerequisite outside the plan is listed as an outside item the story waits for. A `completion` or `conditional` edge only adds a note to the story's start line, a `partial` edge adds the note "Only <scope> waits for <prerequisite>", and an edge whose prerequisite is closed adds nothing. When one owner's lane edges form a cycle, `build map` fails with exit 1 and the message `<person>: a cycle among <keys>`, with no `E-ITER-CYCLE` code.
- Wave 10 (`live`) reads the facts of each planned key (the stories of `plan/map.json`, or the selected rows of `plan/selection.tsv` when there is no map, every open issue assigned to a login whose person has left, and every key an effective `move` ruling sends to another iteration) into `live/plan-facts.tsv`: state, assignees, board value, milestone, open blockers, whether the blockers could be read, pull requests, carry-over and picked-up. It reports `E-ITER-LIVE-DRIFT` (exit 1) when any of those columns differs from the previous `live` read (from the wave 1 snapshot on the first one; only the evidence column is not compared), when a story is not in the earlier read (unless a `move` ruling added it), or when an issue of a repository in scope has opened since the snapshot. Each `live` rewrites `live/plan-facts.tsv` when it changed, so a changed column or a story missing from the earlier read is reported once; an issue opened since the snapshot is reported on every `live` until a new snapshot is pulled, because a live read does not update `keys.tsv`.

A dependency a person adds by hand is a `dependency` ruling, and the next `select` and `build map` read it.
