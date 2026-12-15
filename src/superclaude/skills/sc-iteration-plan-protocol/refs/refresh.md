# Wave R: Refresh

Scaffolding: this wave is not built in this version. It is declared here so that the wave table and the result block stay complete.

What happens instead:

- The command flag `--refresh` is answered by the session with a not-built message; the driver has no verb for it. The flags `pull --refresh` and `pairs --new` need `--run` (without it: `E-ITER-USAGE`, exit 2) and the run lock; they print a not-built line and exit 2. They change no plan file, but the driver adds one line to `record.md` and one receipt.
- Wave R has no end check of its own and no record line. A run that has not been closed with `status --final` is resumed (`--resume <run-id>`): changed inputs make the waves they feed stale, and the waves run again from the first stale one. A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not). `live` compares GitHub now with the previous `live` read (with the wave 1 snapshot when there was none), needs the plan built and exits 1 on a difference.
- A refresh review (target `refresh`) is not built: `prepare qa --target refresh` and `check qa --target refresh` print a not-built line and exit 2.
- Wave 13 does not report wave R.

Do not rebuild a run by hand-copying files from an older snapshot.
