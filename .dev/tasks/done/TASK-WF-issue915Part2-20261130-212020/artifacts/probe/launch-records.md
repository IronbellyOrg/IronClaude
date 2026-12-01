# Evidence that the three fresh sessions were started with `orca agent launch --surface terminal` (2026-11-30)

Each launch was `orca agent launch --agent claude --surface terminal --worktree <this worktree> --prompt "Read <path> and do exactly what it says." --json`.
The reply of each launch reported `outcome.kind: terminal` and `receipt.detail: "Started a terminal agent, as requested."`.

| Session | Started (local) | Terminal handle in the launch reply | Operation id | Record |
|---|---|---|---|---|
| Probe (six scratch types) | 21:17 | `term_41fdd3ae-849f-42ea-acaa-52c32ca3cc4f` | `1796073452403-7d9369fc656849c3a3212c2f3e7feee5` (launch id `3dcad864-d433-4fcb-8958-be9368846918`) | Copied by hand from the launch reply shown in the session transcript; no launch file was saved for this one. Corroborated by the live terminal list below and by `probe-evidence.md` (Fact 2). |
| Pilot run 1 | 21:40 | `term_763a05c2-35d5-4d67-95a8-57a30efdccc5` | `1796074852621-c4b154d2366040efafee436af0b7b4ef` | `../pilot/run1/launch.json` (saved launch reply) |
| Pilot run 2 | 21:44 | `term_39dd1212-ae14-4561-8fcb-df36043d9e85` | `1796075059257-92e455a2915a467fad9b0d7baeea7135` | `../pilot/run2/launch.json` (saved launch reply) |

Independent corroboration: `orca-terminal-list-20261130.json` is `orca terminal list --worktree <this worktree> --json` read after run 2. It lists the three handles above as Claude Code terminals titled `...-211732-04ff` (probe), `...-214053-7f87` (run 1) and `...-214419-2971` (run 2), beside the parent session's own terminal `...-210952-4a61`.

What this does not show: that no other Claude Code process ran any of the calls. The call-level evidence is the proxy log windows and `calls.jsonl` of each run.
