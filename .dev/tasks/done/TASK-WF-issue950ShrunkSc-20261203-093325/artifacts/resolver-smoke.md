# Task 5 by-hand smoke (resolver result read from the log row)

Command: `bash /tmp/smoke5.sh` (fake `orca` scripts first on PATH; real timeout, head and jq; the fixture tests/hooks/fixtures/worker_stop/orca-worker-list.json). Run 2026-12-03. Output:

```text
open handle: rc=0 stdout=[] ms=57
{"identity":"yes","task_id":"task_aaaaaaaaaaaa","dispatch_id":"ctx_bbbbbbbbbbbb","identity_reason":"open_dispatch","orca_exit":0,"reason_code":"ok","decision":"allow"}
closed handle: rc=0 stdout=[] ms=60
{"identity":"unknown","task_id":null,"dispatch_id":null,"identity_reason":"row_not_open","orca_exit":0,"reason_code":"ok","decision":"allow"}
no row (hasMore true, no cursor loop): rc=0 stdout=[] ms=118
{"identity":"unknown","task_id":null,"dispatch_id":null,"identity_reason":"no_row","orca_exit":0,"reason_code":"ok","decision":"allow"}
orca exits 3: rc=0 stdout=[] ms=50
{"identity":"unknown","task_id":null,"dispatch_id":null,"identity_reason":"orca_exit_nonzero","orca_exit":3,"reason_code":"ok","decision":"allow"}
garbage output: rc=0 stdout=[] ms=50
{"identity":"unknown","task_id":null,"dispatch_id":null,"identity_reason":"orca_json_bad","orca_exit":0,"reason_code":"ok","decision":"allow"}
sleeper obeys TERM: rc=0 stdout=[] ms=2541
{"identity":"unknown","task_id":null,"dispatch_id":null,"identity_reason":"orca_timeout","orca_exit":124,"reason_code":"ok","decision":"allow"}
sleeper ignores TERM: rc=0 stdout=[] ms=3033
{"identity":"unknown","task_id":null,"dispatch_id":null,"identity_reason":"orca_timeout","orca_exit":137,"reason_code":"ok","decision":"allow"}
```

Reasons seen: open handle gives identity yes with open_dispatch; a handle with no row gives no_row; a closed row gives row_not_open; exit 3 gives orca_exit_nonzero (orca_exit 3); garbage gives orca_json_bad; a sleeper that obeys TERM gives orca_timeout (orca_exit 124) in 2.5 s; a sleeper that ignores TERM gives orca_timeout (orca_exit 137) in 3.0 s. Every run exits 0 with empty stdout and decision allow.
