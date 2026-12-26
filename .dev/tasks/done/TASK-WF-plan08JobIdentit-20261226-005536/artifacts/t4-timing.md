# Step 4: time of one hook call, before and after part 08

Before = the script at HEAD (commit ccba5a81e), written to a file under the system temporary folder. After = the rebuilt script. Temporary home folder of the tests, made-up input, jq and the real uv, five runs each. No pass or fail limit.

| Input | Script | Times in seconds (five runs) | Exit statuses |
|---|---|---|---|
| unbound event of about 2 KiB | before | 0.224, 0.121, 0.191, 0.144, 0.168 | 0, 0, 0, 0, 0 |
| unbound event of about 2 KiB | after | 0.013, 0.012, 0.017, 0.023, 0.019 | 0, 0, 0, 0, 0 |
| unbound event of about 64 KiB | before | 0.137, 0.135, 0.202, 0.158, 0.141 | 0, 0, 0, 0, 0 |
| unbound event of about 64 KiB | after | 0.049, 0.057, 0.059, 0.055, 0.080 | 0, 0, 0, 0, 0 |
| text of 1 MiB plus one space | before | 0.132, 0.158, 0.176, 0.137, 0.143 | 0, 0, 0, 0, 0 |
| text of 1 MiB plus one space | after | 1.009, 1.059, 1.045, 0.987, 1.070 | 0, 0, 0, 0, 0 |
| full size, unrecorded session | before | 0.135, 0.138, 0.153, 0.156, 0.149 | 0, 0, 0, 0, 0 |
| full size, unrecorded session | after | 1.043, 0.894, 0.914, 0.854, 0.817 | 0, 0, 0, 0, 0 |
| full size, recorded session | before | 0.139, 0.128, 0.153, 0.160, 0.164 | 2, 2, 2, 2, 2 |
| full size, recorded session | after | 0.912, 1.046, 1.057, 0.976, 0.955 | 2, 2, 2, 2, 2 |
| full size, unrecorded session, session_id after the padding | before | 0.132, 0.127, 0.132, 0.137, 0.155 | 0, 0, 0, 0, 0 |
| full size, unrecorded session, session_id after the padding | after | 0.878, 0.788, 0.941, 0.824, 0.808 | 0, 0, 0, 0, 0 |

Longest single time: 1.070 seconds.

## An ordinary call over a pipe and over a local stream socket (review note F3.9)

Local sockets on this machine at the time: 547.

| Script | Input | Times in seconds (five runs) | Exit statuses |
|---|---|---|---|
| before | pipe | 0.174, 0.142, 0.115, 0.117, 0.126 | 0, 0, 0, 0, 0 |
| before | local stream socket | 0.105, 0.122, 0.120, 0.136, 0.131 | 0, 0, 0, 0, 0 |
| after | pipe | 0.009, 0.012, 0.010, 0.014, 0.008 | 0, 0, 0, 0, 0 |
| after | local stream socket | 0.035, 0.027, 0.033, 0.026, 0.030 | 0, 0, 0, 0, 0 |

## What the numbers show

For the ordinary call (a session with no launch record and an event of normal size) the hook now ends in about 0.01 to 0.02 seconds over a pipe and about 0.03 seconds over a local stream socket, against about 0.11 to 0.22 seconds before, because uv and Python are no longer started.

What the fast path costs: bash reads the input itself, so an input of the full size of 1 MiB takes about 0.8 to 1.1 seconds instead of about 0.13 to 0.18 seconds; the longest single time measured here is 1.070 seconds, well under the hook's limit of 5 seconds, so no time reaches the 5-second point. Over a local stream socket the script also reads the machine's list of local sockets (547 at the time), which is the difference between 0.01 and 0.03 seconds. The exit statuses of the three full-size events are the same before and after: 0 for the unrecorded session, 2 for the recorded session, 0 for the unrecorded session with session_id after the padding.
