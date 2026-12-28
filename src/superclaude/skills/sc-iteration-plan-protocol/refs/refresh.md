# Refresh: when the issues change during the run

A run takes hours, and issues close, open and change meanwhile. Refresh after wave 1 has ended, and again before approval when `live` reports drift.

1. `pull --refresh --run <run dir>`: takes a new snapshot (a new stamp, the old one stays on disk) and reads `carryover.tsv` and `ongoing.tsv` again from it. It writes `refresh.md`: the issues closed since, opened since and changed since (a later `updated_at`), the default branch of each repository read again, and the live state of every pull request a card names. It marks waves 2 and later not ended; wave 1 is marked not ended while it writes and ended again once both tables are rebuilt.
2. Rerun from `prepare` (`refs/cards.md`). The card key makes this cheap: a card whose issue did not change is copied, a closed issue drops out, and workers start only for the opened and the changed issues. Read `refresh.md` for pull requests that merged or closed since a card was written, and for a default branch that changed: a card is judged again only when its issue changed, so tell the approver what `refresh.md` shows about pull requests.
3. `check cards`, then `prepare place` and `check buckets` (`refs/themes.md`): new issues go into existing or new themes, and no earlier theme line changes. When no theme file exists yet, use `prepare merge`.
4. Run waves 4 to 8 again (`pairs` to `check handoffs`). `pairs` keeps the judgment of a pair whose two issues did not change (and of an issue's `touches` line) and starts workers only for the slices that still hold a new or changed pair (`refs/links.md`). Then the review and the approval. A change of the plan makes an earlier approval refuse.

A refresh makes no write to GitHub.
