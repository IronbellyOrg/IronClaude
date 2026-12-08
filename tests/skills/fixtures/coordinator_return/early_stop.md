Coordinator session for one issue, stopped early.

The loader of the Orca orchestration guide exited 3 at startup, before any issue was identified, so no worker was started.
The session stops and still prints the result block last, with a null issue:

```yaml
coordinator_return:
  issue: null
  pr: null
  outcome: stopped
  escalations: ["Orca guide: the guide command failed, so no worker started; check that the Orca CLI is installed, then start the coordinator again."]
  stop: E-COORD-NO-GUIDE
```
