# Step 3 rebuilt: times and exit statuses (made-up input, temporary home folder)

Before = the script of commit ccba5a81e (before part 08). After = the rebuilt script. uv is the real one.

| Input | Script | Times in seconds (five runs) | Exit statuses |
|---|---|---|---|
| unbound event of about 2 KiB | before | 0.165, 0.113, 0.133, 0.419, 0.126 | 0, 0, 0, 0, 0 |
| unbound event of about 2 KiB | after | 0.012, 0.010, 0.009, 0.012, 0.011 | 0, 0, 0, 0, 0 |
| unbound event of about 64 KiB | before | 0.133, 0.167, 0.125, 0.121, 0.171 | 0, 0, 0, 0, 0 |
| unbound event of about 64 KiB | after | 0.037, 0.044, 0.035, 0.037, 0.034 | 0, 0, 0, 0, 0 |
| text of 1 MiB plus one space | before | 0.134, 0.144, 0.128, 0.134, 0.111 | 0, 0, 0, 0, 0 |
| text of 1 MiB plus one space | after | 0.815, 0.894, 0.858, 0.796, 0.843 | 0, 0, 0, 0, 0 |
| full size, unrecorded session | before | 0.169, 0.130, 0.176, 0.155, 0.152 | 0, 0, 0, 0, 0 |
| full size, unrecorded session | after | 0.883, 0.759, 0.737, 0.680, 0.666 | 0, 0, 0, 0, 0 |
| full size, recorded session | before | 0.121, 0.139, 0.147, 0.206, 0.135 | 2, 2, 2, 2, 2 |
| full size, recorded session | after | 1.100, 0.900, 0.911, 0.920, 0.944 | 2, 2, 2, 2, 2 |
| full size, unrecorded session, session_id after the padding | before | 0.124, 0.119, 0.151, 0.138, 0.142 | 0, 0, 0, 0, 0 |
| full size, unrecorded session, session_id after the padding | after | 0.817, 0.712, 0.794, 0.726, 0.806 | 0, 0, 0, 0, 0 |

Longest single time: 1.100 seconds.

## Reset socket and input full of NUL bytes (first block: before part 08; second block: rebuilt)

```
old-script.sh reset socket, no data 2 b'launch job: invalid invocation or unavailable private state\n'
old-script.sh reset socket, half event 2 b'launch job: invalid invocation or unavailable private state\n'
old-script.sh utf-16 event 600252 2 0.12s
old-script.sh NUL bytes 1 MiB 1048576 0 0.12s
launch-job-identity.sh reset socket, no data 2 b'launch job: invalid invocation or unavailable private state\n'
launch-job-identity.sh reset socket, half event 2 b'launch job: invalid invocation or unavailable private state\n'
launch-job-identity.sh utf-16 event 600252 2 0.12s
launch-job-identity.sh NUL bytes 1 MiB 1048576 0 0.14s
```

The byte-for-byte hand-over of input that bash leaves partly unread is proved by the test
`test_p08_input_passed_on_partly_unread_reaches_python_whole` in
`tests/hooks/test_launch_job_identity_stdin.py` (pipe and ordinary file), not by this table.
