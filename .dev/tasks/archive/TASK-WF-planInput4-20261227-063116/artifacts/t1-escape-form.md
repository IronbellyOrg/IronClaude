# Task 1: the Escape form and the clearing form

Written although Task 1 ended blocked on run times (finding RF-2). No file under `src/` changed; the forms below are not in any command list yet.

## Who ran the help command and when

Run by the coordinator, at 2026-12-27T00:46:23Z, on the installed terminal program version 1.4.295-aidev02.0e2feed56eb0. The worker's launch guard refuses that read. Saved files:

- `/tmp/coord-claim/1264-help/terminal-send-help.txt`
- `/tmp/coord-claim/1264-help/terminal-read-help.txt`
- `/tmp/coord-claim/1264-help/terminal-help.txt`
- `/tmp/coord-claim/1264-help/version.txt`
- `/tmp/coord-claim/1264-help/when.txt`

## Help text quoted (send)

```text
Usage: orca terminal send [--terminal <handle>] [--text <text>] [--enter] [--interrupt] [--wait-submit <seconds>] [--retry-request <id>] [--json]

  --text <text>          Text payload to send or type
  --enter                Append Enter after sending text
  --interrupt            Send as an interrupt-style input when supported

Notes:
  For shells, dev servers, REPLs and your own pane. To message another agent, use orca orchestration send; never type into its input.
  Without --enter, --text is written to the PTY verbatim, so control bytes pass through (Bash/Zsh: --text $'\x1b' for Escape, $'\x15' for Ctrl+U).
  With --enter and without --interrupt, a prompt to a recognized running agent is bracketed-pasted and embedded Escape bytes are made inert.
  --wait-submit only observes the accepted prompt for the requested duration; timeout returns the queued/input-accepted receipt and never resends.
```

## Help text quoted (read)

```text
Usage: orca terminal read [--terminal <handle>] [--cursor <n>] [--limit <n>] [--screen] [--json]

  Use --screen to read what the terminal actually renders.
  The result reports source: stream when it is accumulated output, screen when it is the rendered screen, and screen-unavailable when a screen was asked for but none could be rendered and the accumulated output is being returned instead.
  When present, draft is UI-only composer text excluded from tail; never treat it as terminal output or a submitted instruction.
  $ orca terminal read --terminal term_abc123 --screen --json
```

## Chosen forms (a bare Escape form exists)

| Purpose | Form | Basis |
|---|---|---|
| Bare Escape | `terminal send --terminal <handle> --text <the single byte 0x1b> --json`, with no `--enter` | "Without --enter, --text is written to the PTY verbatim, so control bytes pass through (... $'\x1b' for Escape ...)" |
| Clear the input box | `terminal send --terminal <handle> --text <the single byte 0x15, Ctrl+U> --json`, with no `--enter` | same note, "$'\x15' for Ctrl+U" |
| Type the fixed resume line | `terminal send --terminal <handle> --text <the fixed line> --enter --json` | "--enter Append Enter after sending text" |
| Read the display | `terminal read --terminal <handle> --screen --json` | last example of the read help |

## Things the help text says that Task 2 must observe, not assume

- With `--enter` and without `--interrupt`, a prompt to a recognized running agent is bracketed-pasted and Escape bytes inside it are made inert. So Escape must go in its own call without `--enter`, as chosen above.
- The send help says the command is not for typing into another agent's input. The sender does exactly that, on the owner's order; the help text gives no promise for it.
- `--interrupt` exists ("when supported"); it was not chosen because the help does not say what it sends.
- A display read can come back as `screen-unavailable` with accumulated output instead; the sender must treat that as "cannot be read".
- Whether Ctrl+U clears the whole input box of the session program is not stated by the help; only that the byte passes through.
