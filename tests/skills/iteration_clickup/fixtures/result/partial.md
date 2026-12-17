iteration_clickup_return:
  run: icu-demo-iteration-run-a
  step: S9
  outcome: partial
  preview: "/state/demo-iteration/runs/icu-demo-iteration-run-a/preview.md"
  codes: {"push": null, "rollover": "9d484e60b603", "handmade": null}
  counts: {"create": 0, "unchanged": 5, "update": 0, "close": 2, "comment": 1, "reassign": 0, "leave": 0, "handmade": 0, "unknown": 1}
  waits: ["preview approval"]
  escalations: ["Approvals are not built in this version, so this preview is a report only", "E-CLK-DUPLICATE-FOUND: task alpha ceri exists 2 times (https://app.example.test/t/task0001 and https://app.example.test/t/task0002). Close one of them with a comment; do not delete it, because it may hold logged time."]
  stop: null
  next: "/sc:iteration-clickup --resume icu-demo-iteration-run-a (read /state/demo-iteration/runs/icu-demo-iteration-run-a/preview.md first)"
