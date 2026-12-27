# Task 2: what Escape, the input box and the typed line really do

**Outcome: passed.** Every required observation was made. The first write-up ended the task blocked on O6 under the earlier bar (at most 2 s). The bar was then restated (decide run 20261227T085757Z-1264-1576, relayed by the coordinator; plan sha256 bfb64226215e7b2b1608b5e6273d89d20e9c2fd6d329cf73cb897b36e3e474d4): no measured call of the forms the sender uses may be over 4 s, and a call that times out stops the step and is never retried.

- Client: Claude Code 2.1.358. Terminal program: 1.4.295-aidev02.0e2feed56eb0.
- Who ran the harness: the coordinator, twice on 2026-12-27 (first run ended 08:32 UTC, second 08:47 UTC). Both exited 0.
- Captures: `tests/skills/fixtures/unstick_probe/` (second run). The first run had three harness faults; its files are outside git in `.dev/evidence/TASK-WF-planInput4-20261227-071225/trial-run-1/`.
- All observations below are from the second run, `probe-result.json` unless another file is named.

## Call times (O6)

Bar: no measured call of the forms the sender uses over 4 s. Met: the longest were 3.03 s (display read), 2.68 s (send without the enter option), 0.66 s (terminal show), 1.25 s (Run list) and 2.56 s (report send). The send of text with Enter is not a form the sender uses.

| Call | Run 1: count, median, longest, over 2 s | Run 2: count, median, longest, over 2 s |
|---|---|---|
| Display read | 49, 0.66 s, 2.11 s, 1 | 52, 1.12 s, 3.03 s, 6 |
| Send without the enter option, or Enter alone | 15, 0.66 s, 1.11 s, 0 | 17, 1.39 s, 2.68 s, 2 |
| Send of text with Enter to the running client | 10, 8.60 s, 8.92 s, 10 | 11, 9.00 s, 10.00 s, 11 |
| Report send (once per run of the harness) | not copied here | 2.56 s |
| Run list (once) | not copied here | 1.25 s |

The machine was loaded (load average 83 just after run 2, about 40 to 73 earlier that morning).

## Observations

Capture files are in `tests/skills/fixtures/unstick_probe/`.

| Id | Result | Capture file and line |
|---|---|---|
| O1 | Observed. `draft` is empty while busy with nothing typed and holds `typed while busy` after typing without Enter. Rule for an empty box: `draft` is empty or absent and `idle_prompt` accepts the display, or, while busy, `draft` is empty. | `probe-typed-busy-typed.json:80`, `probe-result.json:9` |
| O2 | Observed. After Escape the old request is back in the box: it matches for a request of several lines and for a single line. It does not match for a large paste (`[Pasted text #2 +59 lines]`) or a slash command (`/init`): the sender would stop there, and Task 9 names both as limits. | `probe-lines-after-escape.json:75`, `probe-paste-after-escape.json:70`, `probe-slash-after-escape.json:70`, `probe-two-step-after-escape.json:70` |
| O3 | Observed. One send of 50 Ctrl+U bytes leaves a prompt that `idle_prompt` accepts for several lines, a large paste, a slash command and a single line, and does nothing on the empty box. No Escape in the sequence. | `probe-result.json:159-160` (lines), `:256-257` (paste), `:353-354` (slash), `:450-451` (two-step) |
| O4 | Observed. Both ways recorded a `user` record equal to the fixed line. Text first: the read before Enter showed exactly the line (wrapped over three rows). | `probe-two-step-before-enter.json:70`, `probe-result.json:459` (text first), `:166` (one command) |
| O5 | Observed. One Escape byte, sent without the enter option, ended the busy state. | `probe-lines-busy.json:20` (busy before), `probe-lines-after-escape.json:16` (not busy after) |
| O6 | Observed: within the 4 s bar. See above. | `probe-result.json`, the `calls` list of each run; `:617` Run list, `:622` report send |
| O7 | Observed. With a message waiting in the queue, Escape does not stop the session: the queued message is submitted and the session is busy again. | `probe-result.json:75` (busy after Escape), `probe-queued.jsonl:13-14` |
| O8 | Observed. Escape on the request that carries a tool result writes one `user` record, the client's interrupt notice; the box stays empty. | `probe-tool.jsonl:17` |
| O9 | `terminal show` gave `agentIdentity` = `claude` for the throwaway client while it was running. Not observed: that the value changes when another program takes over the terminal. So check A would require it, and Task 6 counts the call. | `probe-typed-show.json:21` |

The busy check answered busy on a display read in all seven runs.

## The fixed sequence, in one sentence

One Escape byte; read; one send of 50 Ctrl+U bytes; read; the fixed line without Enter; read, and Enter alone only when the box holds exactly that line.

The one-command way (line with Enter) is out: it takes 8 to 10 s, above the 4 s limit.

## Capture scans (the two commands of the earlier capture scan, run on this folder)

- Credentials: `grep -rhoIiE -e 'sk-ant[A-Za-z0-9_-]*|api[_-]?key[^,]{0,40}|authorization[^,]{0,40}|bearer[^,]{0,30}|password[^,]{0,30}|secret[^,]{0,30}|[a-z_]*token[a-z_]*' tests/skills/fixtures/unstick_probe`: only token-count field names and `max_tokens`; no credential.
- Home folder paths: `grep -rnIc -e '/home/' tests/skills/fixtures/unstick_probe`: no matching line.
- Longest file: `probe-result.json`, 627 lines; none above 1000.
- `git diff --stat -- tests/skills/fixtures/api_retry_hang` printed nothing.

## Command list

`src/superclaude/cli/unstick/policy.py` now holds the observed terminal forms (display read, `terminal show`, Escape, 50 Ctrl+U bytes, the line without Enter, Enter alone) and the report send. The report send was timed once without the `--payload` argument that the listed form carries. The one-command form was removed.
