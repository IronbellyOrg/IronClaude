# Run 2 result (2026-12-01, owner yes)
Setup: no armed all-types wait; inbox monitor only; unfiltered `check --peek` every 60 s into peek-log-run2.jsonl (60 samples, 00:08Z to 01:08Z).
Prompts "You have N orchestration message(s)" in the coordinator transcript from 00:07Z: 4 (00:09, 00:12, 00:40, 01:09). Each carried a real message: a worker question, a worker status acknowledgement, and two worker finished-work messages. None was heartbeat-only.
Reading: no heartbeat-only prompt in this hour, so the heartbeat-only exemption is not supported by this capture.
Limits: workers mostly idle or finished (few heartbeats sent); one hour, one session; the coordinator read and acked some messages itself.
