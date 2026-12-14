# Wave R: Refresh

Scaffolding: this wave is not built in this version. It is declared here so that the wave table and the result block stay complete.

What happens instead:

- The command flag `--refresh`, the flag `pull --refresh` and the flag `pairs --new` print a not-built line and exit 2. They change nothing in the run folder.
- Wave R has no end check of its own and no record line. A run that needs fresh facts is resumed (`--resume <run-id>`): changed inputs make the waves they feed stale, and the waves run again from the first stale one. `live` shows what changed on GitHub since the plan was built.
- A refresh review (target `refresh`) is not built: `prepare qa --target refresh` prints a not-built line and exits 2.
- Wave 13 does not report wave R.

Do not rebuild a run by hand-copying files from an older snapshot.
