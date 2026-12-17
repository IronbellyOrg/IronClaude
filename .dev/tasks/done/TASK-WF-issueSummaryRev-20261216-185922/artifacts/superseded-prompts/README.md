# Superseded saved review prompts (issue 1416 plan)

The first managed FINAL review of this package (see the `FINAL: issues evidence=...` line of `progress.md`) flagged two saved review prompts. Each had an inserted parenthetical on the template line `Diff against the start snapshot:` (a changed non-blank line outside the slots). Both were moved here unchanged and replaced by a template-exact prompt, and each task was reviewed again on that prompt with no blocking finding.

| Moved file | Old path (under `./artifacts/retries/`) | Flagged by | Replacing prompt |
|---|---|---|---|
| `T10-prompt-2-1.md` | `T10/prompt-2-1.md` | `FINAL: issues evidence=./artifacts/retries/T10/prompt-2-1.md:7,...` | `./artifacts/retries/T10/prompt-2-2.md` |
| `T13-prompt-3-1.md` | `T13/prompt-3-1.md` | `FINAL: issues evidence=...,./artifacts/retries/T13/prompt-3-1.md:7 state=a0cb3721...` | `./artifacts/retries/T13/prompt-3-2.md` |
