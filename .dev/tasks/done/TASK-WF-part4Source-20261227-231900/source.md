# Issue 1764, part 4: `reflect run` flags that have no effect must say so

Coordinator task, 2026-12-27. Pull request 2058 is merged (878f176c7), but
finding C-0451 names "`--fix` and other flags", and four more flags are still
silently ignored in a real run: `--depth` (both values behave the same),
`--promote` / `--no-promote` (on by default; this route never promotes),
`--reachability` / `--no-reachability`, and `--max-fix-iterations` (only the
help text says so). The help for `--promote` and `--reachability` still
describes them as working.

Plan the smallest honest outcome, like `--fix`: tell the user plainly when a
flag they set has no effect, and correct the help texts and current documents.
Do not warn for a default the user did not set. Do not change behaviour or exit
codes. Do not edit pinned document sections. No follow-up issues. The
coordinator merges.

## Checked on origin/integration (878f176c7)

- Every command-line run takes the review route for both depth values
  (`runner.py`, `_uses_ensemble_route`); the dry-run previews for `standard`
  and `deep` differ only in the `depth=` header line.
- `config.promote` reaches the single-process prompt and `derive_verdict`,
  where it only removes two skip reasons from an exemption list; the review
  route always records `no-verification-stage`, which stays exempt. Previews
  with `--promote`, `--no-promote` and no flag are identical.
- `config.reachability` reaches only the single-process prompt; the preview
  already lists `--no-reachability` as carried by no prompt.
- `config.max_fix_iterations` only bounds the apply loop, which never runs.
- With `--tmux`, the outer run starts an inner run in a window and passes
  `--depth`, `--promote` or `--no-promote` and `--max-fix-iterations` on every
  time, whether or not the user set them.
- `--tmux` opens no window, without saying so, when tmux is missing or the
  run is already inside it (`commands.py`, `_is_tmux_available`); the stub
  transport forces the Tier 2 fallback off (`config.py`). Both are flags a
  user can set that then have no effect.
