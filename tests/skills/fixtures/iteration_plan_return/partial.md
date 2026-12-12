An I-1 run closed with `status --final`: three waves are not built in this version, so the outcome is partial.

```yaml
iteration_plan_return:
  run: "iteration-4-20261212-0600"
  wave: 12
  outcome: partial
  plan: "0a1b2c3d4e5f"
  board: {written: 0, unchanged: 0, closed: 0, restricted: 0, mismatches: 0}
  published: null
  escalations: ["wave 8 is not built: this version of the skill ends before it, so it waits for a later increment: install a later increment of the skill, then resume this run.", "wave 11 is not built: this version of the skill ends before it, so it waits for a later increment: install a later increment of the skill, then resume this run.", "wave 12 is not built: this version of the skill ends before it, so it waits for a later increment: install a later increment of the skill, then resume this run."]
  stop: null
  next: "install a later increment of the skill, then resume this run"
```
