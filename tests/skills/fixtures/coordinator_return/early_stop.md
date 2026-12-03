Coordinator session for one issue, stopped early.

The loader of the Orca orchestration guide exited 3, so no worker was started.
The session stops and still prints the result block last:

```yaml
coordinator_return:
  issue: 1100
  pr: null
  outcome: stopped
  escalations: ["Orca guide: the guide command failed, so no worker started; check that the Orca CLI is installed, then start the coordinator again."]
  stop: E-COORD-NO-GUIDE
```
