start=7777779c6e38e8848c90d355b2268247857f0e89 tree=49369d6c9888d490f7f80a61822d0ddb649f18cb
T4.AC1 met .dev/issues/755/run-policy-open-items.md:7 (three Run ids), :21 (owner grant), :27-32 (six INV items)
T4.AC2 met .dev/issues/755/run-policy-open-items.md:36-39 (four items, each "Not built")
T4.AC3 unmet .dev/issues/755/run-policy-open-items.md:11 (F1.1)
F1.1 sev=blocking trigger=B4 ac=T4.AC3 at=.dev/issues/755/run-policy-open-items.md:11 anchor="It names no Orca command that creates or switches a Run in a live session." chk=n,n,n,y family=live-session-run-command fix=reword line 11 to say the coordinator is bound to the kept Run once the owner grants it, with no command name first=A1 origin=new: line 11 names `run-use` for the live coordinator rather than only in the disposable-project context.
