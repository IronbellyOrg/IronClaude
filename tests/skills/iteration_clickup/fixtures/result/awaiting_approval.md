iteration_clickup_return:
  run: icu-demo-iteration-run-a
  step: S9
  outcome: awaiting-approval
  preview: "/state/demo-iteration/runs/icu-demo-iteration-run-a/preview.md"
  codes: {"push": "a1b2c3d4e5f6", "rollover": null, "handmade": null}
  counts: {"create": 5, "unchanged": 2, "update": 0, "close": 0, "comment": 0, "reassign": 0, "leave": 0, "handmade": 0, "unknown": 0}
  waits: ["preview approval"]
  escalations: ["Approvals are not built in this version, so this preview is a report only"]
  stop: null
  next: "/sc:iteration-clickup --resume icu-demo-iteration-run-a (read /state/demo-iteration/runs/icu-demo-iteration-run-a/preview.md first)"
