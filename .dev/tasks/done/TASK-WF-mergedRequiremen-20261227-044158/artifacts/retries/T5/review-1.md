072d9ae9087cc9fba77fec91f23a16169a2f2f67 tree=none
T5.AC1 unmet (F1.1) ./artifacts/t5-history.md:19
T5.AC2 met ./artifacts/t5-history.md:32
T5.AC3 met .dev/eval-workspaces/exp-readiness-verdict/plan.md:20
T5.AC4 met ./artifacts/t5-history.md:46
F1.1 sev=blocking trigger=B1 ac=T5.AC1 at=./artifacts/t5-history.md:19 anchor="for each time the rules use whether it was present" chk=y,n,n,n family=clean-summary-time fix=add a clean summary row first=start origin=unknown: the clean summary's time is not recorded.
F1.2 sev=blocking trigger=B2 ac=scope at=.dev/eval-workspaces/exp-readiness-verdict/plan.md:20 anchor=.dev/eval-workspaces/exp-readiness-verdict/raw/probe/pr-1952.json:419 chk=n,y,n,n family=clean-summary-time fix=an unedited clean summary takes its createdAt first=start origin=unknown: the rule gives an unedited clean summary no time.
F1.3 sev=blocking trigger=B2 ac=scope at=./artifacts/t5-history.md:41 anchor=src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md:140 chk=n,y,n,n family=codex-decline fix=remove the decline claim first=start origin=unknown: Codex has no decline state.
